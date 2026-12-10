[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# PubSub and Scripts
**In one sentence:** This component provides Mastra's durable cross-process event transports (`GoogleCloudPubSub`, `RedisStreamsPubSub`, `ValkeyStreamsPubSub`) plus the repo-level `scripts/` automation (test selection, import checks, docs generation, CI gates, peer-dep validation).
## Key points
- `GoogleCloudPubSub` (`pubsub/google-cloud-pubsub/src/index.ts:1`) delivers Mastra events through Google Cloud Pub/Sub topics/subscriptions for durable cross-host delivery instead of the in-process emitter (`pubsub/google-cloud-pubsub/README.md:3`).
- `RedisStreamsPubSub` (`pubsub/redis-streams/src/index.ts:1`) implements the `PubSub` + `LeaseProvider` contracts on Redis Streams with pull-mode delivery (`supportedModes: ['pull']`), per-topic stream keys `<prefix>:<topic>`, consumer-group competing consumers, and shared-reader fan-out (`pubsub/redis-streams/src/index.ts:140`).
- `ValkeyStreamsPubSub` (`pubsub/valkey-streams/src/index.ts:1`) is the Valkey/Glide-client mirror of the Redis adapter with the same topic→stream, group vs fan-out, and nack-republish model (`pubsub/valkey-streams/src/index.ts:40`).
- All three adapters honor `localOnly` publishes that fan out by reference to same-process subscribers without touching the broker, preserving live payloads such as `MastraModelOutput`, `Date`, `Map`, and `Error` (`pubsub/google-cloud-pubsub/src/index.ts:120`).
- All three normalize `workflow.events.<runId>.v2/v1` topics to the shared `workflow.events.v2` / `workflow.events.v1` streams before publish/subscribe/unsubscribe (`pubsub/google-cloud-pubsub/src/index.ts:112`).
- Grouped (`{ group }`) subscriptions get competing-consumer semantics with exactly-once delivery enabled, while ungrouped subscriptions get per-instance fan-out subscriptions (`pubsub/google-cloud-pubsub/src/index.ts:32`).
- `scripts/` owns repo automation: `affected-tests.mjs` (reverse-dependency test selection), `check-core-imports.ts` (core import/floor validation), `generate-package-docs.ts` (embedded docs), `pr-test-gate` + `release-issue-notification` (CI bots), and `validate-peerdeps.mjs` (peer-range validation) (`scripts/affected-tests.mjs:1`).
---
## GoogleCloudPubSub
Verbatim shape (`pubsub/google-cloud-pubsub/src/index.ts:1`):
```ts
export class GoogleCloudPubSub extends PubSub {
  private instanceId: string;
  private pubsub: PubSubClient;
  private ackBuffer: Record<string, Promise<any>> = {};
  private activeSubscriptions: Record<string, Subscription> = {};
  private activeCbs: Record<string, Set<EventCallback>> = {};
  private localCallbacks: Map<string, Set<EventCallback>> = new Map();
  private inFlightInit: Record<string, Promise<Subscription | undefined>> = {};
  private messageListeners: Record<string, (message: Message) => void> = {};
  constructor(config: ClientConfig) {
    super();
    this.pubsub = new PubSubClient(config);
    this.instanceId = crypto.randomUUID();
  }
```
Setup (`pubsub/google-cloud-pubsub/README.md:10`): `npm install @mastra/google-cloud-pubsub`, authenticate via Application Default Credentials or `GOOGLE_APPLICATION_CREDENTIALS`, then `new Mastra({ pubsub: new GoogleCloudPubSub({ projectId: process.env.GCP_PROJECT_ID! }) })`.

Subscription naming (`pubsub/google-cloud-pubsub/src/index.ts:30`):
```ts
getSubscriptionName(topic: string, group?: string) {
  if (group) return `${topic}-${group}`;
  return `${topic}-${this.instanceId}`;
}
```
So a group subscription shares `${topic}-${group}` across processes (competing consumers), while fan-out uses a per-instance `${topic}-${instanceId}` subscription so every instance receives every message (`pubsub/google-cloud-pubsub/src/group.test.ts:200`).

`init(topicName, group?)` (`pubsub/google-cloud-pubsub/src/index.ts:48`): coalesces concurrent `init()` calls via `inFlightInit[subscriptionKey]` (key is `${topic}:${group}` or `topic`), `createTopic` (ignoring already-exists), then `createSubscription(subscriptionName, { enableMessageOrdering: true, enableExactlyOnceDelivery: topicName === 'workflows' || !!group })`. On gRPC code `6` (`ALREADY_EXISTS`) — or whenever `group` is set — it attaches to the existing subscription via `this.pubsub.subscription(subscriptionName)` instead of throwing, fixing the producer-`stream()` vs consumer-`observe()` race on fresh run topics (`pubsub/google-cloud-pubsub/src/index.ts:70`).

`publish(topicName, event, options?: { localOnly?: boolean })` (`pubsub/google-cloud-pubsub/src/index.ts:107`): normalizes workflow-events topics, short-circuits `localOnly` through `deliverLocal`, else `topic.publishMessage({ data: Buffer.from(JSON.stringify(event)), orderingKey: 'workflows' })`, creating the topic on demand when the error code is `5` (NOT_FOUND) and retrying once.

`subscribe(topic, cb, options?: SubscribeOptions)` (`pubsub/google-cloud-pubsub/src/index.ts:149`): normalizes the topic, registers `cb` in `localCallbacks` for local delivery, resolves `activeSubscriptions[subscriptionKey] ?? await init(topic, group)`, throws `Failed to subscribe to topic` when init returns `undefined`, tracks `activeCbs[subscriptionKey]`, skips re-attaching when `subscription.isOpen`, else parses `JSON.parse(message.data.toString())`, stamps `event.id = message.id`, `event.createdAt = message.publishTime`, `event.deliveryAttempt = message.deliveryAttempt ?? 1`, and fans out to every tracked callback with ack (`ackMessage`) / nack (`message.nack()`) closures.

`unsubscribe(topic, cb)` (`pubsub/google-cloud-pubsub/src/index.ts:230`): removes `cb` from `localCallbacks` (deleting the bucket when empty), scans both `topic` and `${topic}:*` group keys in `activeCbs`, removes the message listener, closes the subscription, and deletes `activeSubscriptions/activeCbs/messageListeners` when the last callback leaves. `flush()` awaits all buffered acks; `deliverLocal` builds `{ ...event, id: crypto.randomUUID(), createdAt: new Date(), deliveryAttempt: 1 }` and invokes same-process callbacks by reference with no-op ack/nack (`pubsub/google-cloud-pubsub/src/index.ts:275`).

Package facts (`pubsub/google-cloud-pubsub/package.json:1`): name `@mastra/google-cloud-pubsub`, deps `@google-cloud/pubsub ^5.3.1`, `@inngest/realtime`, `@opentelemetry/api`, `inngest`, `zod`; peer `@mastra/core >=1.13.2-0 <2.0.0-0`; engines `node >=22.13.0`.

## RedisStreamsPubSub
Verbatim contract comment (`pubsub/redis-streams/src/index.ts:140`):
```ts
/**
 * Mastra PubSub backed by Redis Streams.
 * - Each topic maps to a Redis stream key `<prefix>:<topic>`.
 * - Subscriptions with `options.group` use a real Redis consumer group, so
 *   competing subscribers in the same group share the work (round-robin).
 * - Subscriptions without a group get fan-out semantics (every subscriber sees
 *   every event). All fan-out subscribers to one topic in this instance share
 *   one private consumer group and one reader connection; each extra callback
 *   is dispatched locally, so it costs no Redis connection.
 * - Nack triggers redelivery by re-publishing the event with an incremented
 *   `deliveryAttempt` field, then XACK-ing the original.
 */
```

Config (`pubsub/redis-streams/src/index.ts:150`) — `RedisStreamsPubSubConfig`:

| Parameter | Default / meaning |
|---|---|
| `url?` | Standalone Redis URL (default via `REDIS_URL` / `redis://localhost:6381` in tests) |
| `keyPrefix?` | Stream-key prefix, default `mastra:topic`; stream key is `<prefix>:<topic>` |
| `blockMs?` | `XREADGROUP BLOCK` ms for readers |
| `redisOptions?` | Options forwarded to `createClient()` |
| `cluster?` | `RedisClusterOptions` for `createCluster()`; mutually exclusive with `url`/`redisOptions`/`client` |
| `client?` | Pre-configured UNCONNECTED standalone/cluster client used as shared writer; readers come from `client.duplicate()`; pubsub owns lifecycle; mutually exclusive with the other three; must not already be connected |
| `maxStreamLength?` | `MAXLEN ~ N` per publish, default `10_000`, `0` disables |
| `streamIdleTtlMs?` | Sliding `PEXPIRE` refreshed on every write, default `0` (disabled); production should set e.g. 7 days so abandoned run/conversation streams are reclaimed |
| `reclaimIntervalMs?` | Reclaim (`XPENDING`+`XCLAIM`) period, default `30_000`, `0` disables |
| `reclaimIdleMs?` | Min idle before reclaim, default `60_000` |
| `maxDeliveryAttempts?` | Nack redelivery cap, default `5`; `Infinity` disables; `0` treated as `Infinity` with a warning |
| `inFlightTimeoutMs?` | Hung-handler timeout, default `0` (disabled); expiry nacks on the handler's behalf with incremented `deliveryAttempt` |
| `logger?` | `{ debug?, warn? }` for suppressed `BUSYGROUP`/malformed-payload/close-race diagnostics |

Transport identity (`pubsub/redis-streams/src/index.ts:200`): `supportedModes` returns `['pull']` (consumers issue `XREADGROUP`; Mastra reads this to require an `OrchestrationWorker`); `supportsOffsets` is `false`, and numeric replay offsets fall back to full replay with a warning. Every `MULTI`/`EVAL` is single-key and each `XREADGROUP` reads one stream so commands never cross hash slots on Cluster (`pubsub/redis-streams/src/index.ts:215`).

Lua scripts (`pubsub/redis-streams/src/index.ts:10`): `EXTEND_IF_OWNED_SCRIPT` (heartbeat via `XPENDING` ownership check + `XCLAIM ... JUSTID`) and `NACK_IF_OWNED_SCRIPT` (`XPENDING` check, optional `XADD` republish + `PEXPIRE`, then `XACK`); both return `1` on ownership, `0` otherwise. `RECLAIM_PAGE_SIZE = 100`, `TRIM_PAGE_SIZE = 500`.

Key methods: `acquireLease/renewLease/releaseLease` (single-key `EVAL`, lease key `<keyPrefix>:lease:<threadKey>`), `publish` (single `XADD` + `MAXLEN` + `PEXPIRE`), `subscribe` (fan-out shares one reader/consumer group per topic with local dispatch; `{ group }` gets its own group/reader; `{ startFrom: 'earliest' | 'latest' }` controls replay), `unsubscribe` (last-leaver tears down reader + group), `trimTopic(topic, { runId })` (paged `XRANGE` + delete of one run's entries), `clearTopic(topic)` (deletes the stream), `close()` (drains in-flight publishes, destroys reconnecting clients instead of hanging `quit()`) (`pubsub/redis-streams/src/connection-and-cleanup.test.ts:1`, `pubsub/redis-streams/src/close-drain.test.ts:1`).

Local delivery: `#localCallbacks: Map<string, Set<EventCallback>>` mirrors the GCP adapter — `localOnly` publishes bypass Redis so `MastraModelOutput` methods survive (`pubsub/redis-streams/src/index.ts:280`).

Infra (`pubsub/redis-streams/docker-compose.yaml:1`): `redis:8-alpine` on `6381:6379` plus a single-node cluster-mode `redis-cluster` on `6382`/`16382` with all slots assigned for `cluster`-option tests. Test scripts use `pretest: docker compose up -d --wait` / `posttest: docker compose down` (`pubsub/redis-streams/package.json:25`).

## ValkeyStreamsPubSub
Verbatim contract (`pubsub/valkey-streams/src/index.ts:40`): same topic→`<prefix>:<topic>` stream mapping, real consumer groups for `{ group }` (round-robin), one shared private group + one reader connection for ungrouped fan-out with local dispatch, and nack-via-republish with incremented `deliveryAttempt` (`pubsub/valkey-streams/src/index.ts:40`).

Config (`pubsub/valkey-streams/src/index.ts:60`) — `ValkeyStreamsPubSubConfig`: `url?` (default `valkey://localhost:6379`), `keyPrefix?` (default `mastra:topic`), `blockMs?` (default `1000`), `valkeyOptions?: ValkeyClientOptions`, `maxStreamLength?` (default `10_000`), `streamIdleTtlMs?` (default `0`, must be a non-negative integer or the constructor throws), `reclaimIntervalMs?` (default `30_000`), `reclaimIdleMs?` (default `60_000`), `maxDeliveryAttempts?` (default `5`, same `0`-means-`Infinity` rule), `inFlightTimeoutMs?` (default `0`), `logger?`. No cluster/client injection — the writer is always built from `valkeyOptions.url` via the Glide wrapper (`pubsub/valkey-streams/src/index.ts:170`).

Glide shim (`pubsub/valkey-streams/src/client.ts:1`): `ValkeyStreamsClient` wraps `@valkey/valkey-glide` `GlideClient` behind a node-redis-like surface — `xAdd` (with `MAXLEN ~` trim), `pExpire`, `xGroupCreate/xGroupDestroy`, `xReadGroup(group, consumer, [{ key, id }], { COUNT, BLOCK })`, `multi()` batching (`ValkeyMulti` with `Batch(true)`), and `command()` via `customCommand(..., { decoder: Decoder.String })`. `isOpen` reflects whether the lazy `#client` promise exists; `on('error', …)` is a no-op stub; `quit()` closes the Glide client (`pubsub/valkey-streams/src/client.ts:60`).

Transport identity matches Redis: `supportedModes: ['pull']`, `supportsOffsets: false` with full-replay fallback warning (`pubsub/valkey-streams/src/index.ts:120`); same `EXTEND_IF_OWNED` / `NACK_IF_OWNED` Lua scripts and `RECLAIM_PAGE_SIZE = 100` / `REPLAY_PAGE_SIZE = 500` constants (`pubsub/valkey-streams/src/index.ts:10`); `#localCallbacks` + `#closed` state with identical `localOnly`-bypass semantics (`pubsub/valkey-streams/src/index.ts:160`).

## Test fixtures and harness
`pubsub/redis-streams/test-fixtures/harness.ts:1` exports `PACKAGE_DIR`, `TSX_BIN`, `REDIS_URL` (default `redis://localhost:6381`), `getFreePort()`, `spawnFixture({ entry, env, label, binary? })` (spawns via `tsx`, captures stdout/stderr), `waitForLine(managed, marker, timeoutMs = 30_000)`, `waitFor(predicate, timeoutMs = 15_000)`, `countMarker(managed, marker)`, `killProcess(managed, signal = 'SIGTERM')` (SIGKILL after 5 s), `makeStorageDir(prefix)` (mkdtemp + `file:<dir>/mastra.db` + cleanup), `flushRedis()` (`flushAll`), and `waitForServerHttp(serverUrl)` (polls `/api` until ok/404/405).

`pubsub/redis-streams/test-fixtures/shared.ts:1` provides cross-process fixtures: `echoTool` (`id: 'echo-tool'`, returns `{ echoed: inputData.text }`), `cross-process-greet` workflow (single `greet` step → `hello, <name>`), and `cross-process-pipeline` (`normalize → greet-pipeline → shout` → `HELLO, WORLD!`). Fixture entries `app.server.entry.ts` (HTTP server, `MASTRA_WORKERS=false`, logs `server-ready`) and `app.worker.entry.ts` (standalone worker logging `worker-ready`/`scheduler-ready`/`background-ready`) plus `agent-thread-worker.entry.ts` (per-worker `ThreadStreamRuntime` + stub agent over a shared `RedisStreamsPubSub`) drive the split-process, auth, scheduler, background-task, and lease suites (`pubsub/redis-streams/test-fixtures/harness.ts:40`).

Coverage highlights (all against real Redis/emulator): agentic-loop round-trip of `Date`/`Map`/`Error` tool results through the evented engine (`pubsub/redis-streams/src/agentic-loop-pubsub.test.ts:1`, `pubsub/google-cloud-pubsub/src/agentic-loop-pubsub.test.ts:1`); group fan-out vs competing-consumer naming plus `ALREADY_EXISTS` re-attach (`pubsub/google-cloud-pubsub/src/group.test.ts:100`); fan-out reader/group sharing, replay, and nack redelivery (`pubsub/redis-streams/src/fanout-sharing.test.ts:1`); PEL-drain audits for thread-stream subscribers including filtered events and cross-agent waiters (`pubsub/redis-streams/src/agent-thread-ack.test.ts:1`); thread-history trimming and suspended-run approval redelivery (`pubsub/redis-streams/src/agent-thread-history.test.ts:1`); connection sever/backoff `close()` settlement and `trimTopic`/`clearTopic` paging (`pubsub/redis-streams/src/connection-and-cleanup.test.ts:1`); Cluster cold-start and single-key Lua paths (`pubsub/redis-streams/src/cluster.test.ts:1`); cross-process workflow/scheduler/background/auth end-to-end suites (`pubsub/redis-streams/src/cross-process.test.ts:1`).

## Repo scripts
`scripts/affected-tests.mjs:1` — given changed files, finds transitively affected test files. Usage `node scripts/affected-tests.mjs <file> [file…]`, `--git` (staged+unstaged+untracked+vs-`main` via `merge-base`), `--json`, `--verbose` (dependency chain), `--symbol-aware` (default barrel traversal) vs `--file-level` (legacy), `--compare-symbols`, `--include-type-only-symbols` / `--ignore-type-only-symbols` (default ignore), `--no-type-only-type-tests`. Discovers `*.test.ts(x)` / `*.spec.ts(x)` / `*.test-d.ts(x)` via `git ls-files` (excluding `__fixtures__`/`/fixtures/`/`node_modules`), builds the module graph with `madge` plus `workspace-source-aliases.cjs`, inverts it, and reverse-BFS walks each changed file; default output is newline-separated paths pipeable to vitest (`scripts/affected-tests.mjs:10`).

`scripts/check-core-imports.ts:1` — validates that every non-private package with an `@mastra/core` peer dep imports only values present at its declared core floor (resolving `workspace:` ranges via the core `package.json` version, `minVersion` floor, `-0` pack strip), skipping `.git/.pnpm/build/dist/docs/e2e-tests/examples/explorations/node_modules` (`scripts/check-core-imports.ts:10`).

`scripts/generate-package-docs.ts:1` — generates embedded docs per package from `docs/build/llms-manifest.json`: copies `llms.txt` entries to flat `dist/docs/references/<category>-<folder-path>.md` names (`generateFlatFileName`), builds a `SourceMap` (`version/package/exports[name → { types, implementation, line }]/modules`) by parsing `dist/<mod>/index.js` re-export regexes and locating `class`/`function`/`const` definitions in chunk files, plus a `SKILL.md` per package; wired as `build:docs: pnpm tsx ../../scripts/generate-package-docs.ts` (`scripts/generate-package-docs.ts:5`).

`scripts/validate-peerdeps.mjs:1` — reads every `package.json` (skipping `node_modules/dist/build/.pnpm`), checks each `@mastra/core` peer range satisfies the current core version with `semver.satisfies(..., { includePrerelease: true })`, and checks each package's range is a `semver.subset` of every runtime Mastra dependency's core range (transitive propagation); prints valid/invalid lists and exits `1` with fix instructions on failure (`scripts/validate-peerdeps.mjs:60`).

`scripts/workspace-source-aliases.cjs:1` — builds workspace source aliases for madge/affected-tests by walking `package.json` files (skipping `node_modules/dist/build/.pnpm/.turbo/.git/.next/.mastra/.claude/.mastracode/.agents` and fixture dirs) across `EXTENSIONS = ['.ts', '.tsx', '.js', '.jsx', '.mjs', '.cjs']` (`scripts/workspace-source-aliases.cjs:5`).

CI bots: `scripts/pr-test-gate/index.ts:1` labels PRs `tests: green ✅` (changed tests failed against base as expected) / `tests: failing ❌` / `tests: no tests added` via Octokit (`OWNER/REPO/GITHUB_TOKEN/PR_NUMBER/PHASE=label`, `TEST_RESULT` input), detecting test files by `(test|tests|__tests__)/` or `.(test|spec).*` / `.test-d.ts` (`scripts/pr-test-gate/index.ts:70`); `scripts/release-issue-notification/index.ts:1` posts release notifications; `scripts/gh-dane-command` and `scripts/gh-issue-triage` are small GitHub-automation CLIs with their own `package.json` files (`scripts/gh-dane-command/package.json:1`, `scripts/gh-issue-triage/package.json:1`).

Small utilities: `scripts/EMBEDDED_DOCS.md:1` (how to add/generate embedded docs), `scripts/README-template.md:1` (standard package README scaffold), `scripts/commonjs-tsc-fixer.js:1`, `scripts/ignore-example.js:1` / `install-example.js:1` (example-project helpers), `scripts/madge.webpack.config.cjs:1` (madge bundling config), `scripts/test-migration-e2e.sh:1` (migration E2E runner), `scripts/test-observability.cjs:1` (observability smoke test).

**Covers:** `pubsub/google-cloud-pubsub`, `pubsub/redis-streams`, `pubsub/valkey-streams`, `scripts/`
