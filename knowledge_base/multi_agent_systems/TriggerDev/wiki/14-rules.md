[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# rules
**In one sentence:** Versioned coding-agent rule files that prescribe how to define, trigger, configure, schedule, and realtime-monitor Trigger.dev v4 tasks.
## Key points
- Basic tasks MUST use `task`, `schemaTask`, or `schedules.task` from `@trigger.dev/sdk` and NEVER `client.defineJob` (rules/4.0.0/basic-tasks.md:3).
- `triggerAndWait()` returns a `Result` object with `ok`/`output`/`error`, not the direct output, and must be checked via `if (result.ok)` or `.unwrap()` (rules/4.0.0/basic-tasks.md:169).
- `triggerAndWait`, `batchTriggerAndWait`, and `wait.*` calls must never be wrapped in `Promise.all`/`Promise.allSettled` (rules/4.0.0/basic-tasks.md:132).
- Advanced rules add tags (max 10 per run), shared/per-trigger `queue({ concurrencyLimit })`, `machine: { preset }`, `idempotencyKeys.create()`, `metadata` progress, `logger.trace`, and `usage.measure` (rules/4.0.0/advanced-tasks.md:24).
- `trigger.config.ts` uses `defineConfig({ project, dirs, runtime, logLevel, retries, build, onStart/onSuccess/onFailure })` plus build extensions for Prisma, Python, Playwright/Puppeteer/Lightpanda, FFmpeg, apt-get, and env sync (rules/4.0.0/config.md:7).
- Scheduled tasks use `schedules.task({ id, cron, run })` with no-seconds cron, declarative `cron`/`cron: { pattern, timezone, environments }` or imperative `schedules.create()`, and only fire when the dev CLI runs or from the latest Staging/Production deployment (rules/4.0.0/scheduled-tasks.md:25).
- Realtime uses `auth.createPublicToken`/`createTriggerPublicToken`, backend `runs.subscribeToRun/subscribeToRunsWithTag/subscribeToBatch`, and React hooks `useTaskTrigger/useRealtimeRun/useRealtimeStream/useWaitToken/useRun`, with v2 typed streams (`streams.define().pipe().read()`) from 4.1.0 (rules/4.1.0/realtime.md:18).
- `rules/manifest.json` pins `currentVersion: "4.3.0"` with versions `4.0.0`/`4.1.0`/`4.3.0` each exposing `basic`, `advanced-tasks`, `config`, `scheduled-tasks`, `realtime`, `claude-code-agent` options with token budgets 780–3500 (rules/manifest.json:3).
---
## Basic tasks (`basic-tasks.md`)
Mandates v4 SDK and documents `task`, `schemaTask`, triggering, and `wait` (rules/4.0.0/basic-tasks.md:1).

Verbatim basic task (rules/4.0.0/basic-tasks.md:7):
```ts
import { task } from "@trigger.dev/sdk";

export const processData = task({
  id: "process-data",
  retry: {
    maxAttempts: 10,
    factor: 1.8,
    minTimeoutInMs: 500,
    maxTimeoutInMs: 30_000,
    randomize: false,
  },
  run: async (payload: { userId: string; data: any[] }) => {
    console.log(`Processing ${payload.data.length} items for user ${payload.userId}`);
    return { processed: payload.data.length };
  },
});
```

Verbatim schema task (rules/4.0.0/basic-tasks.md:29):
```ts
import { schemaTask } from "@trigger.dev/sdk";
import { z } from "zod";

export const validatedTask = schemaTask({
  id: "validated-task",
  schema: z.object({
    name: z.string(),
    age: z.number(),
    email: z.string().email(),
  }),
  run: async (payload) => {
    return { message: `Hello ${payload.name}, age ${payload.age}` };
  },
});
```

Triggering rules (rules/4.0.0/basic-tasks.md:67):
- From backend: `tasks.trigger<typeof processData>("process-data", {...})` with type-only `import type { processData }` (rules/4.0.0/basic-tasks.md:73).
- From inside tasks: `childTask.trigger()`, `childTask.triggerAndWait()` returning `Result`, `.unwrap()` to throw on error, `childTask.batchTriggerAndWait([...])` iterated with `run.ok` checks (rules/4.0.0/basic-tasks.md:92).
- Batch trigger up to 1,000 items with 3MB per payload in 4.3.0 (rules/4.3.0/basic-tasks.md:62).
- Debounced trigger option `debounce: { key, delay, mode }` where `leading` (default) keeps the first payload and `trailing` uses the most recent; idempotency keys take precedence (rules/4.3.0/basic-tasks.md:69).

Waits (rules/4.0.0/basic-tasks.md:136):
```ts
await wait.for({ seconds: 30 });
await wait.for({ minutes: 5 });
await wait.until({ date: new Date("2024-12-25") });
await wait.forToken({ token: "user-approval-token", timeoutInSeconds: 3600 });
```
- Waits over 5 seconds are automatically checkpointed and do not count toward compute usage (rules/4.0.0/basic-tasks.md:171).
- Deprecated v2 `client.defineJob({ id, run: async (payload, io) => {} })` BREAKS APPLICATION (rules/4.0.0/basic-tasks.md:177).

## Advanced tasks (`advanced-tasks.md`)
Covers tags, batch v2, debounce, queues, retries, machines, idempotency, metadata, logging, hidden tasks, run management (rules/4.0.0/advanced-tasks.md:1).

Tags (rules/4.0.0/advanced-tasks.md:5):
```ts
await tags.add(`user_${payload.userId}`);
await processUser.trigger({ userId: "123", orgId: "abc" }, { tags: ["priority", "user_123"] });
for await (const run of runs.subscribeToRunsWithTag("user_123")) {}
```
| Rule | Value (rules/4.0.0/advanced-tasks.md:33) |
|---|---|
| Max tags per run | 10 |
| Length | 1–64 chars each |
| Propagation | Tags don't propagate to child tasks automatically |
| Convention | Prefixes like `user_123`, `org_abc`, `video:456` |

Batch trigger v2, 4.3.0-only (rules/4.3.0/advanced-tasks.md:41):
| Limit | Value |
|---|---|
| Max batch size | 1,000 items (rules/4.3.0/advanced-tasks.md:47) |
| Payload per item | 3MB; >512KB offloads to object storage (rules/4.3.0/advanced-tasks.md:48) |

| Tier | Bucket size | Refill rate (rules/4.3.0/advanced-tasks.md:52) |
|---|---|---|
| Free | 1,200 runs | 100 runs/10 sec |
| Hobby | 5,000 runs | 500 runs/5 sec |
| Pro | 5,000 runs | 500 runs/5 sec |

Debounce, 4.3.0-only (rules/4.3.0/advanced-tasks.md:109):
```ts
await myTask.trigger({ userId: "123" }, { debounce: { key: "user-123-update", delay: "5s" } });
await myTask.trigger({ data: "latest-value" }, { debounce: { key: "trailing-example", delay: "10s", mode: "trailing" } });
```
- Leading (default) uses first trigger's payload/options; trailing uses most recent (rules/4.3.0/advanced-tasks.md:134).
- Trailing updates `payload`, `metadata`, `tags`, `maxAttempts`, `maxDuration`, `machine` (rules/4.3.0/advanced-tasks.md:164).
- Debounce key is scoped to the task; idempotency keys take precedence; compatible with `triggerAndWait()` (rules/4.3.0/advanced-tasks.md:172).

Queues (rules/4.0.0/advanced-tasks.md:40):
```ts
const emailQueue = queue({ name: "email-processing", concurrencyLimit: 5 });
export const oneAtATime = task({ id: "sequential-task", queue: { concurrencyLimit: 1 }, run: async (payload) => {} });
await childTask.trigger(payload, { queue: { name: `user-${payload.userId}`, concurrencyLimit: 2 } });
```

Retries (rules/4.0.0/advanced-tasks.md:83):
```ts
retry: { maxAttempts: 10, factor: 1.8, minTimeoutInMs: 500, maxTimeoutInMs: 30_000, randomize: false }
catchError: async ({ error, ctx }) => { throw new AbortTaskRunError("Cannot retry this error"); }
await retry.onThrow(async () => unstableApiCall(payload), { maxAttempts: 3 });
await retry.fetch("https://api.example.com", { retry: { maxAttempts: 5, condition: (response, error) => response?.status === 429 || response?.status >= 500 } });
```

| Machine preset | vCPU | RAM (rules/4.0.0/advanced-tasks.md:157) |
|---|---|---|
| `micro` | 0.25 | 0.25 GB |
| `small-1x` (default) | 0.5 | 0.5 GB |
| `small-2x` | 1 | 1 GB |
| `medium-1x` | 1 | 2 GB |
| `medium-2x` | 2 | 4 GB |
| `large-1x` | 4 | 8 GB |
| `large-2x` | 8 | 16 GB |

Full trigger options (rules/4.0.0/advanced-tasks.md:308):
```ts
await myTask.trigger(payload, {
  delay: "2h30m", ttl: "24h", priority: 100, tags: ["urgent", "user_123"],
  metadata: { source: "api", version: "v2" },
  queue: { name: "priority-queue", concurrencyLimit: 10 },
  idempotencyKey: "unique-operation-id", idempotencyKeyTTL: "1h",
  machine: { preset: "large-1x" }, maxAttempts: 5,
});
```
- Idempotency: `await idempotencyKeys.create(\`payment-${payload.orderId}\`)` scoped to the task run across retries; payload-hash via `createHash("sha256")` for dedup (rules/4.0.0/advanced-tasks.md:170).
- Metadata: `metadata.set("progress", 0).set("totalItems", n)`, `.increment("processedItems", 1)`, `.append("logs", ...)`, plus `metadata.parent.set()` and `metadata.root.increment()` from children (rules/4.0.0/advanced-tasks.md:211).
- Logging: `logger.info/debug/error`, `logger.trace("fetch-user", async (span) => { span.setAttribute("user.id", ...); })` (rules/4.0.0/advanced-tasks.md:357).
- Usage: `usage.getCurrent()` returns `costInCents`/`durationMs`; `usage.measure(async () => expensiveOperation(payload))` (rules/4.0.0/advanced-tasks.md:399).
- Hidden tasks: non-exported `const internalProcessor = task({...})` used via `internalProcessor.triggerAndWait()` inside an exported workflow (rules/4.0.0/advanced-tasks.md:327).
- Runs: `runs.cancel("run_123")`, `runs.replay("run_123")`, `runs.retrieve("run_123")` with `costInCents`/`durationMs` (rules/4.0.0/advanced-tasks.md:428).

## Configuration (`config.md`)
Complete guide to `trigger.config.ts` with build extensions; 4.1.0 differs only by renaming the global hook `onStart` to `onStartAttempt` (rules/4.0.0/config.md:1, rules/4.1.0/config.md:37).

```ts
export default defineConfig({
  project: "<project-ref>", dirs: ["./trigger"], runtime: "node", logLevel: "info",
  retries: { enabledInDev: false, default: { maxAttempts: 3, minTimeoutInMs: 1000, maxTimeoutInMs: 10000, factor: 2, randomize: true } },
  build: { autoDetectExternal: true, keepNames: true, minify: false, extensions: [] },
  onStart: async ({ payload, ctx }) => {},
  onSuccess: async ({ payload, output, ctx }) => {},
  onFailure: async ({ payload, error, ctx }) => {},
});
```
(rule: rules/4.0.0/config.md:7)

| Extension import | Usage (rules/4.0.0/config.md:51) |
|---|---|
| `prismaExtension({ schema, version, migrate, directUrlEnvVarName, typedSql })` | Prisma ORM, optional migrate/TypedSQL |
| `emitDecoratorMetadata()` | TypeORM decorator metadata |
| `pythonExtension({ scripts, requirementsFile, devPythonBinaryPath })` + `python.runInline`/`runScript` | Python scripts |
| `playwright({ browsers, headless })` / `puppeteer()` (`PUPPETEER_EXECUTABLE_PATH`) / `lightpanda({ version, disableTelemetry })` | Browser automation |
| `ffmpeg({ version: "7" })` (sets `FFMPEG_PATH`/`FFPROBE_PATH`) / `audioWaveform()` | Media processing |
| `aptGet({ packages })` / `additionalPackages({ packages })` (CLI tools only) / `additionalFiles({ files })` (glob) | System/packages/files |
| `syncEnvVars(async (ctx) => [{ name, value }])` where ctx has `environment, projectRef, env` | Dynamic secrets |
| `esbuildPlugin(sentryEsbuildPlugin({...}), { placement: "last", target: "deploy" })` | Build plugins |
| Custom `{ name, externalsForTarget(target), onBuildStart(context), onBuildComplete(context, manifest) }` + `context.addLayer({ id, files, commands })` | Custom layers |

Telemetry: `telemetry: { instrumentations: [new PrismaInstrumentation(), new OpenAIInstrumentation()], exporters: [customExporter] }` (rules/4.0.0/config.md:279). Perf defaults: `defaultMachine: "large-1x"`, `maxDuration: 300`, `enableConsoleLogging: true` (rules/4.0.0/config.md:294). Extensions affect deployment only, not local dev (rules/4.0.0/config.md:346).

## Scheduled tasks (`scheduled-tasks.md`)
Cron recurring tasks; one-off futures use `delay` (rules/4.0.0/scheduled-tasks.md:1).

```ts
export const task = schedules.task({
  id: "first-scheduled-task",
  run: async (payload) => {
    payload.timestamp; payload.lastTimestamp; payload.timezone;
    payload.scheduleId; payload.externalId; payload.upcoming;
  },
});
```
- Payload fields: `timestamp: Date` (UTC), `lastTimestamp: Date | undefined`, `timezone` IANA default `"UTC"`, `scheduleId: string`, `externalId: string | undefined`, `upcoming: Date[]` (rules/4.0.0/scheduled-tasks.md:9).
- Declarative: `cron: "0 */2 * * *"` (UTC) or `cron: { pattern: "0 5 * * *", timezone: "Asia/Tokyo", environments: ["PRODUCTION", "STAGING"] }` (rules/4.0.0/scheduled-tasks.md:31).
- Imperative: `schedules.create({ task: task.id, cron, timezone, externalId, deduplicationKey })`; multi-tenant example uses `deduplicationKey: \`${data.userId}-reminder\`` (rules/4.0.0/scheduled-tasks.md:47).
- Cron has no seconds: `minute hour day-of-month month day-of-week` with `L` support (rules/4.0.0/scheduled-tasks.md:87).
- Management: `schedules.retrieve/list/update/deactivate/activate/del/timezones()` (rules/4.0.0/scheduled-tasks.md:105).

## Realtime (`realtime.md`)
Real-time monitoring of run status, metadata, and streams (rules/4.0.0/realtime.md:1).

```ts
const publicToken = await auth.createPublicToken({ scopes: { read: { runs: ["run_123"], tasks: ["my-task-1"] } }, expirationTime: "1h" });
const triggerToken = await auth.createTriggerPublicToken("my-task", { expirationTime: "30m" });
for await (const run of runs.subscribeToRun<typeof myTask>(handle.id)) {}
for await (const run of runs.subscribeToRunsWithTag("user-123")) {}
for await (const run of runs.subscribeToBatch(batchId)) {}
```
(rule: rules/4.0.0/realtime.md:14)

- 4.0.0 streams use `metadata.stream("openai", completion)` in-task and `runs.subscribeToRun(runId).withStreams<STREAMS>()` with `part.type === "run" | "openai"` (rules/4.0.0/realtime.md:68).
- 4.1.0 recommended v2: `streams.define<string>({ id: "ai-output" })`, `aiStream.pipe(completion)` + `waitUntilComplete()`, backend `aiStream.read(runId, { timeoutInSeconds: 300, startIndex: 0 })` (rules/4.1.0/realtime.md:68).
- React: `npm add @trigger.dev/react-hooks`; `useTaskTrigger`/`useRealtimeTaskTrigger`, `useRealtimeRun`/`useRealtimeRunsWithTag`, v1 `useRealtimeRunWithStreams` vs v2 `useRealtimeStream(aiStream, runId, { accessToken, timeoutInSeconds: 300, throttleInMs: 50 })`, `useWaitToken(tokenId).complete({ approved: true })`, SWR `useRun(runId, { accessToken, refreshInterval: 0 })` (rules/4.1.0/realtime.md:110).
- Run properties: `id`, `status` (`QUEUED`, `EXECUTING`, `COMPLETED`, `FAILED`, `CANCELED`), `payload`, `output`, `metadata`, `createdAt`/`updatedAt`, `costInCents` (rules/4.1.0/realtime.md:100).
- Best practice: Realtime over SWR due to rate limits; scope tokens; type hooks with `typeof myTask` (rules/4.1.0/realtime.md:112).

## Claude Code agent (`claude-code-agent.md`)
Frontmatter declares `name: trigger-dev-expert`, `model: inherit`, `color: green` with an agent description covering background jobs, AI workflows, scheduled jobs, subtask hierarchies, ffmpeg/Puppeteer/Playwright build extensions, and Zod validation (rules/4.0.0/claude-code-agent.md:1).
- Design principles: prefer `schemaTask` with Zod `schema`; split into independently retried idempotent subtasks but avoid over-splitting (use `Promise.allSettled` in-task to save per-task process cost); always set `retry`; choose `trigger` vs `triggerAndWait` by whether the parent needs results; consider `idempotencyKey` on inner triggers; use `logger`; co-locate single-parent subtasks unexported in the parent file (rules/4.0.0/claude-code-agent.md:12).
- Never wrap `triggerAndWait`/`batchTriggerAndWait` in `Promise.all`/`Promise.allSettled` (rules/4.0.0/claude-code-agent.md:24).
- Outside-task triggering uses type-only imports (`import type { processData }`) with `tasks.trigger`; same-file inner triggers use the instance (`processData.trigger`); options cover `delay`, `ttl`, `idempotencyKey`/`idempotencyKeyTTL`, `queue`, `machine`, `maxAttempts`, `tags`, `region` (rules/4.0.0/claude-code-agent.md:28).
- `RunHandle.id` feeds `runs.retrieve(handle.id)`; `triggerAndWait` returns `Result` checked via `result.ok` or `.unwrap()`; batch variant iterates `batchResult.runs` (rules/4.0.0/claude-code-agent.md:91).
- Idempotency keys via `idempotencyKeys.create()` are run-scoped; raw strings are global; keys are also scoped to the triggered task's identifier (rules/4.0.0/claude-code-agent.md:137).
- Machine table with disk: all presets carry 10GB disk; `small-1x` (0.5 vCPU/0.5GB) default, overridable in `trigger.config.ts`, task definition, or trigger options (rules/4.0.0/claude-code-agent.md:165).
- Build-extension example wires `playwright()`, `ffmpeg()`, `aptGet({ packages: ["curl"] })`, `prismaExtension`, `pythonExtension()`, `lightpanda()`, `esbuildPlugin(sentryEsbuildPlugin(...), { placement: "last", target: "deploy" })` (rules/4.0.0/claude-code-agent.md:188).
- Quality bar: strict TypeScript, `unknown`-typed catch handling via `error instanceof Error`, `domain.action.target` task IDs (rules/4.0.0/claude-code-agent.md:229).
- Note: the chunk truncates one long frontmatter `description` line at 2000 chars, so the full example list is not visible.

## Manifest (`manifest.json`)
```json
{ "name": "trigger.dev", "description": "Trigger.dev coding agent rules", "currentVersion": "4.3.0" }
```
(rules/manifest.json:1).

| Version | Reused path | New path (rules/manifest.json:5) |
|---|---|---|
| `4.0.0` | — | `4.0.0/basic-tasks.md`, `4.0.0/advanced-tasks.md`, `4.0.0/config.md`, `4.0.0/scheduled-tasks.md`, `4.0.0/realtime.md`, `4.0.0/claude-code-agent.md` |
| `4.1.0` | `4.0.0/basic-tasks.md`, `4.0.0/advanced-tasks.md`, `4.0.0/scheduled-tasks.md`, `4.0.0/claude-code-agent.md` | `4.1.0/config.md`, `4.1.0/realtime.md` |
| `4.3.0` | `4.1.0/config.md`, `4.0.0/scheduled-tasks.md`, `4.1.0/realtime.md`, `4.0.0/claude-code-agent.md` | `4.3.0/basic-tasks.md`, `4.3.0/advanced-tasks.md` |

| Option `name` | Tokens | `applyTo`/`client` (rules/manifest.json:6) |
|---|---|---|
| `basic` | 1200 (4.0.0/4.1.0), 1400 (4.3.0) | — |
| `advanced-tasks` | 3000 (4.0.0/4.1.0), 3500 (4.3.0) | — |
| `config` | 1900 | `applyTo: "**/trigger.config.ts"` |
| `scheduled-tasks` | 780 | — |
| `realtime` | 1700 | — |
| `claude-code-agent` | 2700 | `client: "claude-code"`, `installStrategy: "claude-code-subagent"` |

Note: the chunk truncates the tail of `rules/4.3.0/advanced-tasks.md` (351 chars); contents beyond the best-practices list are not stated.

**Covers:** `rules/4.0.0/advanced-tasks.md`, `rules/4.0.0/basic-tasks.md`, `rules/4.0.0/claude-code-agent.md`, `rules/4.0.0/config.md`, `rules/4.0.0/realtime.md`, `rules/4.0.0/scheduled-tasks.md`, `rules/4.1.0/config.md`, `rules/4.1.0/realtime.md`, `rules/4.3.0/advanced-tasks.md`, `rules/4.3.0/basic-tasks.md`, `rules/manifest.json`
