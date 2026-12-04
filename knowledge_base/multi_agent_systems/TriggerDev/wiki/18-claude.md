[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .claude
**In one sentence:** The `.claude/` directory is the repo's agent-operating system — review severity rules, path-scoped coding rules, read-only/writer agent definitions, per-PR review guides, and task-oriented skills for Drizzle, errors API, span timelines, and Trigger.dev tasks.

## Key points
- `.claude/REVIEW.md` reserves 🔴 for paging/rollback faults including rolling-deploy breakage, Prisma backward-incompatible migrations, ClickHouse ordering/idempotency faults, and queue/concurrency changes (`.claude/REVIEW.md:14-30`).
- The same review policy treats `TaskRun`-family Postgres tables and `task_events_v1/v2` ClickHouse tables as billion-row scale, banning scans, `COUNT`/`GROUP BY`, and unbounded fetches (`.claude/REVIEW.md:36-39`).
- Three agent definitions split duties: `code-reviewer` is read-only adversarial verification (`.claude/agents/code-reviewer.md:7-8`), `code-writer` implements exactly one packet with minimal diff and own-paths-only commits (`.claude/agents/code-writer.md:6-9`), and `software-architect` resolves contested design questions without writing code (`.claude/agents/software-architect.md:6-8`).
- The `chat-agent-sessions-row-agnostic` review guide makes `chatId` the universal address and stream/append/wait routes row-optional via `canonicalSessionAddressingKey(row, paramSession)` as `row.externalId ?? row.friendlyId` (`.claude/review-guides/chat-agent-sessions-row-agnostic.md:42-46`).
- Path-scoped rules in `.claude/rules/` enforce `CREATE INDEX CONCURRENTLY IF NOT EXISTS` in its own migration file, Mintlify MDX docs format, V1-engine removal boundaries, direct `package.json` editing plus root `pnpm i`, and changesets vs `.server-changes/` routing (`.claude/rules/database-safety.md:9-14`, `.claude/rules/docs-writing.md:7-11`, `.claude/rules/legacy-v3-code.md:8-14`, `.claude/rules/package-installation.md:7-14`, `.claude/rules/sdk-packages.md:6-9`, `.claude/rules/server-apps.md:7-14`).
- The `drizzle` skill restricts Drizzle ORM to `internal-packages/dashboard-agent-db` with `pgSchema("trigger_dashboard_agent")`, FK-free id-only references, and `prepare: false` for transaction-mode poolers (`.claude/skills/drizzle/SKILL.md:8-14`).
- The `trigger-dev-tasks` skill family mandates `import { task } from "@trigger.dev/sdk"`, forbids `node-fetch` and `client.defineJob`, forbids wrapping `triggerAndWait`/`batchTriggerAndWait`/`wait.*` in `Promise.all`, and requires exporting tasks (`.claude/skills/trigger-dev-tasks/SKILL.md:11-16`).

---
## Review policy — `.claude/REVIEW.md`
Calibrates PR review: what is 🔴, what to always check, what to skip (`.claude/REVIEW.md:1-5`).

🔴 findings include (`.claude/REVIEW.md:14-30`):
- Rolling-deploy breakage: Lua behavior change without versioning (rename with behavior-descriptive suffix like `Tracked`, never `V2`), Redis shape change in place (needs new key namespace), non-backward-compatible migration.
- Schema safety: adding `NOT NULL` without default, dropping a column an old image reads, renaming a column.
- ClickHouse: Goose strict mode refuses a missing version below current; new files MUST use `max(files in internal-packages/clickhouse/schema/) + 1`; DDL must be idempotent (`ADD COLUMN IF NOT EXISTS`, `DROP COLUMN IF EXISTS`, `CREATE TABLE IF NOT EXISTS`, `ADD INDEX IF NOT EXISTS`).
- Queue/concurrency: `RunQueue`, MarQS (V1, legacy), `redis-worker` enqueue/dequeue/locking semantics.
- Missing index on hot tables (`TaskRun`, `TaskRunExecutionSnapshot`, `JobRun`, `Project` — check `@@index` in `internal-packages/database/prisma/schema.prisma`).
- Recovery-path `TaskRun.findFirst`/`findMany` in schedule/recovery/restart loops (🔴 even if indexed).
- `COUNT`/`GROUP BY` on `TaskRun` or billion-row tables (use Redis or ClickHouse).
- Prod Redis `SCAN` with broad `*foo*` patterns or `EVAL` Lua with `SCAN` loops.
- `@trigger.dev/core` direct import outside the SDK package (always import from `@trigger.dev/sdk`).
- Heavy execute-deps (e.g. `chat.handover`) imported into request-handler bundles.
- V1 engine code (`triggerTaskV1`, `cancelTaskRunV1`, `MarQS`) touched in a "V2 only" PR.

Performance pass on every PR weighs (a) table size, (b) hot path, (c) deep/wide data (`.claude/REVIEW.md:32-54`):
- Large: Postgres `TaskRun`, `TaskRunExecutionSnapshot`, `Waitpoint`, `BatchTaskRun` plus join tables; ClickHouse `task_events_v1`/`task_events_v2` partitioned by `toDate(inserted_at)`, `ORDER BY (environment_id, toUnixTimestamp(start_time), trace_id)` where `span_id`/`parent_span_id` are NOT in the sort key.
- Hot paths: trigger + batch trigger (`triggerTask.server.ts`, `batchTriggerV3.server.ts` — do not add DB queries), dequeue/RunQueue, execution-snapshot creation per state transition, OTEL ingestion (`otel.v1.traces.ts`, `otel.v1.logs.ts`), trace/run-list reads.
- Deep/wide: trace span subtrees, batch/parent-child fan-out, waitpoint chains, tag/attribute many-to-many joins.

Anti-patterns (`.claude/REVIEW.md:56-62`):

| Pattern | Severity |
|---|---|
| Per-level BFS fan-out re-scanning a large table once per tree depth (`parent_span_id IN {thisLevel}`); prefer one windowed query + in-memory build | 🔴 |
| Dropping partition-pruning predicate (`inserted_at` / `createdAt` window) | 🔴 |
| Unbounded `IN (...)` from a result set (cap/chunk to ≤1–2k; `MAXIMUM_TRACE_SUMMARY_VIEW_COUNT` defaults to 25k) | 🟡 |
| Sequential per-level round-trips where one recursive/windowed query would do | 🟡 |
| Replacing a single bounded query with a multi-query walk for every call | 🔴 on hot read path, 🟡 elsewhere |

Always check (`.claude/REVIEW.md:64-72`):
- Tests use testcontainers (`redisTest`/`postgresTest`/`containerTest` from `@internal/testcontainers`); new `vi.mock(...)` on Redis/Postgres/BullMQ/infra is 🔴 on production paths, 🟡 isolated.
- Public-package changes need a changeset via `pnpm run changeset:add` (`.changeset/*.md`); missing on user-facing change → 🟡, on breaking change → 🔴.
- User-facing server-only `apps/webapp/`/`apps/supervisor/` changes need `.server-changes/*.md` (1–2 sentences) when no changeset applies.
- Lua naming: `Tracked`-style suffix, never `V2`.
- RunQueue V2 payload must keep `projectId` (consumed by `workerQueueResolver`).
- `safeSend` only on loop/interval/handler contexts, not one-shot terminal sends (🟡).
- Zod pinned to `3.25.76` monorepo-wide (🔴 on mismatch).

Skip (`.claude/REVIEW.md:74-82`): oxfmt/oxlint findings, `type` vs `interface`, generic coverage exhortations, `agentcrumbs` markers (`// @crumbs`, `// #region @crumbs`), removed-code comment cleanups, vague "add error handling", `docs/*` prose nitpicks unless factually wrong. V1/legacy under `apps/webapp/app/v3/` (`MarQS`, `triggerTaskV1`, `cancelTaskRunV1`) is frozen — do not demand V2 refactors (`.claude/REVIEW.md:84-86`). Confidence rule: do not speculate races without file:line evidence for each interleaving step (`.claude/REVIEW.md:88-90`).

## Agents — `.claude/agents/`
Three frontmatter-defined agents (`name`, `description`, `model: opus`) (`.claude/agents/code-reviewer.md:1-5`, `.claude/agents/code-writer.md:1-5`, `.claude/agents/software-architect.md:1-5`):

```md
---
name: code-reviewer
description: Adversarially verifies one landed packet against its requirement; read-only.
model: opus
---
```

- `code-reviewer`: READ-ONLY — never modify/commit/push/post; refute the change against its requirement, check for drift/dead code/neighbor breakage, verify tests prove the invariant, verify correct PR/branch, cite file:line (`.claude/agents/code-reviewer.md:7-8`).
- `code-writer`: implement exactly one packet, minimal diff, max 2-line comments only on non-obvious constraints, verify diagnosis first (STOP if wrong), run only targeted vitest/typecheck, `pnpm run format`, stage/commit ONLY own files with Conventional message, no Claude attribution, push only if told (`.claude/agents/code-writer.md:6-9`).
- `software-architect`: READ-ONLY decision on exactly the contested question, grounded in code plus GUIDEBOOK/Linear specs, weighing stack boundaries, smallest unblocking decision; returns decision, rationale, rejected alternatives, dependent-packet action (`.claude/agents/software-architect.md:6-8`).

## Review guides — `.claude/review-guides/`
`chat-agent-sessions-row-agnostic.md` covers 12 uncommitted files with no new behaviour beyond the branch's public surface: eliminate transport session-creation, make `chatId` universal, make stream/append/wait routes row-agnostic (`.claude/review-guides/chat-agent-sessions-row-agnostic.md:1-5`).

Two design moves (`.claude/review-guides/chat-agent-sessions-row-agnostic.md:7-28`):
- Move 1 — agent owns session lifecycle: `chat.agent`/`chat.customAgent` upsert `Session` at bind fire-and-forget keyed on `externalId = payload.chatId`; transport, server `AgentChat`, and `chat.createTriggerAction` no longer create sessions; `POST /api/v1/sessions` becomes secret-key-only.
- Move 2 — `chatId` is the only address: transport, `AgentChat`, JWT scopes, S2 paths use `chatId`; three stream routes derive canonical key `row.externalId ?? row.friendlyId` with URL-param fallback.

Load-bearing helpers (`.claude/review-guides/chat-agent-sessions-row-agnostic.md:33-46`):
- `isSessionFriendlyIdForm(value)` — `value.startsWith("session_")`; decides hard 404 vs soft "row will land later".
- `canonicalSessionAddressingKey(row, paramSession)` — `row.externalId ?? row.friendlyId` else `paramSession`.

Route/SDK mechanics cited in the guide:
- `realtime.v1.sessions.$session.$io.ts` builds `resource: ({ row, addressingKey })` with `ids = new Set([addressingKey, row.friendlyId, row.externalId])` for any-match JWT auth; PUT checks `maybeSession?.closedAt` null-safely (`.claude/review-guides/chat-agent-sessions-row-agnostic.md:55-70`).
- Append (`$session.$io.append.ts`) and wait (`api.v1.runs.$runFriendlyId.session-streams.wait.ts`) both key S2/waitpoint on the same `addressingKey` so cross-form callers converge (`.claude/review-guides/chat-agent-sessions-row-agnostic.md:72-90`).
- `POST /api/v1/sessions` drops `allowJWT: true` and `corsStrategy: "all"`; only `chat.createTriggerAction` (server secret key) remains browser-adjacent (`.claude/review-guides/chat-agent-sessions-row-agnostic.md:92-101`).
- SDK bind is fire-and-forget (`.claude/review-guides/chat-agent-sessions-row-agnostic.md:103-129`):
```ts
locals.set(chatSessionHandleKey, sessions.open(payload.chatId));
void sessions
  .create({ type: "chat.agent", externalId: payload.chatId })
  .catch(() => { /* best effort */ });
```
- `chat.ts` deletes `ensureSession`, its lazy-upsert branches, and the throw-if-no-sessionId guard; `chatId?` becomes required `chatId`; `state.sessionId` stays optional/informational (`.claude/review-guides/chat-agent-sessions-row-agnostic.md:131-165`).
- Test consequences in `chat.test.ts`: stream URL asserts `chat-1` (chatId) not friendlyId, `renewRunAccessToken` gets `sessionId: undefined`, token resolve count `1` (was `2`), one `onSessionChange` matchObject loses `sessionId` (`.claude/review-guides/chat-agent-sessions-row-agnostic.md:367-376`).

> Truncation note: the chunk truncates the tail of this guide after "Out of scop" (`... (truncated, 1653 more characters)` at `03-claude.md:403`); contents beyond that marker are not covered here.

## Path-scoped rules — `.claude/rules/`
Each file carries `paths` frontmatter scoping its enforcement (`.claude/rules/database-safety.md:1-5`, `.claude/rules/docs-writing.md:1-5`, `.claude/rules/legacy-v3-code.md:1-5`, `.claude/rules/package-installation.md:1-5`, `.claude/rules/sdk-packages.md:1-5`, `.claude/rules/server-apps.md:1-5`).

| Rule file | Paths | Verbatim requirement |
|---|---|---|
| `database-safety.md` | `internal-packages/database/**`, `internal-packages/run-ops-database/**` | Existing-table indexes use `CREATE INDEX CONCURRENTLY IF NOT EXISTS` in their own file, one index per file |
| `docs-writing.md` | `docs/**` | Mintlify MDX; frontmatter `title`, `description`, `sidebarTitle` (optional); add new page to `docs.json`; import from `@trigger.dev/sdk`, never `@trigger.dev/sdk/v3` |
| `legacy-v3-code.md` | `apps/webapp/app/v3/**` | v3 engine (`V1`: MarQS + Graphile) is EOL/removed; `V1` arm only rejects/finalizes gracefully, never runs V1 work |
| `package-installation.md` | `**/package.json` | `pnpm view <package-name> version`, edit `package.json` directly (never `pnpm add`), then `pnpm i` from repo root |
| `sdk-packages.md` | `packages/**` | `pnpm run changeset:add` (default patch; minor needs approval; never major); `@trigger.dev/core` only via subpath (e.g. `@trigger.dev/core/v3`) |
| `server-apps.md` | `apps/**` | `.server-changes/` file with `area: webapp \| supervisor`, `type: feature \| fix \| improvement \| breaking`, 1–2 non-technical sentences |

Details:
- New-table indexes (same migration as `CREATE TABLE`) need `IF NOT EXISTS` but not `CONCURRENTLY`; new-column-on-existing-table splits into `ADD COLUMN IF NOT EXISTS` then a separate `CREATE INDEX CONCURRENTLY IF NOT EXISTS` file; Prisma-generated `_BackgroundWorkerToBackgroundWorkerFile`, `_BackgroundWorkerToTaskQueue`, `_TaskRunToTaskRunTag`, `_WaitpointRunConnections`, `_completedWaitpoints`, `SecretStore_key_idx` lines are stripped; every statement idempotent (`CREATE TABLE IF NOT EXISTS`, `ADD COLUMN IF NOT EXISTS`, `ADD VALUE IF NOT EXISTS`, `DROP ... IF EXISTS`, `CREATE TYPE`/`ADD CONSTRAINT`/`RENAME` wrapped in `DO $$ ... $$` with `pg_type`/`pg_constraint`/`pg_attribute` guard or `EXCEPTION WHEN duplicate_object`, `INSERT ... ON CONFLICT`); CI guard is `pnpm --filter webapp run guard:migrations` with cutoff pinned in `apps/webapp/package.json` (`migrationSafetyGuard.core.ts`); escape hatch `-- migration-guard: allow <reason>`; never drop columns/tables without approval; target `RunEngineVersion.V2` only (`.claude/rules/database-safety.md:9-24`).
- Docs components: `<Note>`, `<Warning>`, `<Info>`, `<Tip>`, `<CodeGroup>`, `<Expandable>`, `<Steps>`/`<Step>`; short paragraphs, headers, relative links like `[Tasks](/tasks/overview)` (`.claude/rules/docs-writing.md:7-15`).
- Deprecation boundary keeps `engineDeprecation.server.ts` (`V3_TRIGGER_DEPRECATION_MESSAGE`/`V3_DEV_DEPRECATION_MESSAGE`/`V3_MIGRATION_URL`), `engineVersion.server.ts` (`determineEngineVersion()`), V1 arms in `triggerTask.server.ts`/`cancelTaskRun.server.ts`/`rescheduleTaskRun.server.ts`, `initializeDeployment.server.ts` (`DEPRECATE_V3_CLI_DEPLOYS_ENABLED`), `handleWebsockets.server.ts` legacy close; V2 stack is `@internal/run-engine` (`runEngine.server.ts`, `runEngineHandlers.server.ts`), `@trigger.dev/redis-worker` (`commonWorker.server.ts`, `alertsWorker.server.ts`, `batchTriggerWorker.server.ts`), RunQueue in `runQueue.server.ts` not MarQS (`.claude/rules/legacy-v3-code.md:16-27`).
- `.server-changes/` template (`.claude/rules/server-apps.md:10-20`):
```bash
cat > .server-changes/descriptive-name.md << 'EOF'
---
area: webapp
type: fix
---
Fix pages occasionally loading unstyled during deploys. The dashboard now recovers automatically.
EOF
```

## Skills — `.claude/skills/`
### drizzle (`drizzle/SKILL.md`)
`allowed-tools: Read, Write, Edit, Glob, Grep, Bash`; use only for `@internal/dashboard-agent-db` (the dashboard agent's conversation datastore); Drizzle is NOT the main DB — that is Prisma (`.claude/skills/drizzle/SKILL.md:1-8`).
Critical rules (`.claude/skills/drizzle/SKILL.md:10-18`): no Prisma/ClickHouse access from the agent task or package; FK-free (`organizationId`, `userId` by id only, never `.references()`); one schema `pgSchema("trigger_dashboard_agent")`; postgres.js with `prepare: false`; Node16 `.js`-suffixed relative imports; every user query via `src/queries.ts` scoped by `organizationId`/`userId`. Pinned `drizzle-orm ^0.45`, `drizzle-kit ^0.31`, `postgres ^3.4` (`.claude/skills/drizzle/SKILL.md:9-9`). Layout: `drizzle.config.ts`, `drizzle/` migrations, `src/schema.ts`, `src/client.ts` (`createDashboardAgentDb(connectionString, opts?: { max?: number })`), `src/queries.ts`, `src/index.ts` barrel; `main`/`types` point at `./src/index.ts` (`.claude/skills/drizzle/SKILL.md:19-32`).
Verbatim schema/client/query excerpts (`.claude/skills/drizzle/SKILL.md:34-90`):
```ts
export const dashboardAgentSchema = pgSchema("trigger_dashboard_agent");
export const chats = dashboardAgentSchema.table("chats", { /* id, organizationId, userId, title, messages jsonb, metadata jsonb, deletedAt, lastMessageAt, createdAt */ },
  (t) => [index("chats_org_user_last_msg_idx").on(t.organizationId, t.userId, t.lastMessageAt.desc()).where(sql`${t.deletedAt} is null`)]);
export function createDashboardAgentDb(connectionString: string, opts: { max?: number } = {}) {
  const sql: Sql = postgres(connectionString, { max: opts.max ?? 5, idle_timeout: 20, prepare: false });
  return { db: drizzle(sql, { schema }), sql, close: () => sql.end() };
}
```
`drizzle.config.ts` must set `schemaFilter: ["trigger_dashboard_agent"]`, `schema: "./src/schema.ts"`, `out: "./drizzle"`, `dialect: "postgresql"`; `db:generate` is offline (reads only `schema.ts`), `db:migrate` needs a real URL; committed migrations keep random suffixes (`0000_magenta_lilandra.sql`) — never regenerate to refresh (`.claude/skills/drizzle/SKILL.md:95-123`).

### errors-api-e2e (`errors-api-e2e/SKILL.md`)
`allowed-tools: Read, Bash`; smoke-tests the public Errors HTTP API against the running webapp with real HTTP, no mocks; data plane is ClickHouse `errors_v1` + `error_occurrences_v1` (MV-fed from `task_runs_v2`) plus Postgres `ErrorGroupState`; seeds into `task_runs_v2` and lets MVs populate (`.claude/skills/errors-api-e2e/SKILL.md:1-12`). Code under test: `api.v1.errors.ts` (list), `api.v1.errors.$errorId.ts` (detail), `...{resolve,ignore,unresolve}.ts`, `ApiErrorListPresenter`/`ApiErrorGroupPresenter`, `ApiRunListPresenter` `filter[error]`, `errorGroupActions.server.ts`, JWT `act:{sub}` attribution via `api.v1.projects.$projectRef.$env.jwt.ts` + `@trigger.dev/rbac`; `errorId` is `error_<fingerprint>` (`.claude/skills/errors-api-e2e/SKILL.md:14-18`). Seed constraints: `error` JSON must wrap `{"data": {"type": ..., "message": ..., "stack": ...}}`, statuses limited to `SYSTEM_FAILURE | CRASHED | INTERRUPTED | COMPLETED_WITH_ERRORS | TIMED_OUT` with non-empty `error_fingerprint`, `filter[error]` leg needs paired Postgres `TaskRun` with `id` equal to ClickHouse `run_id` (`.claude/skills/errors-api-e2e/SKILL.md:26-30`).

> Truncation note: the chunk truncates this skill mid-negatives at `READJWT=$(curl -` (`... (truncated, 1895 more characters)` at `03-claude.md:928`); steps beyond list/filter/retrieve/resolve/ignore/unresolve/runs-filter/attribution setup are not covered here.

### span-timeline-events (`span-timeline-events/SKILL.md`)
`allowed-tools: Read, Write, Edit, Glob, Grep, Bash`; covers OTel span timeline events in the trace view (`.claude/skills/span-timeline-events/SKILL.md:1-6`). Pipeline: events stored as `kind: "SPAN_EVENT"` rows sharing parent `span_id`, reassembled by `#mergeRecordsIntoSpanDetail`; only `name` starting with `trigger.dev/` renders; display name from `properties.event` via `getFriendlyNameForEvent()`; events show on their own span (`.claude/skills/span-timeline-events/SKILL.md:8-13`). Storage constraint: `spanEventsToTaskEventV1Input()` drops events with `start_time` not strictly after parent `startTimeUnixNano` (`.claude/skills/span-timeline-events/SKILL.md:15-17`). `SpanTimeline` in `app/components/run/RunTimeline.tsx` renders thin 1px event line + thick "Started"/duration-bar/"Finished" markers; siblings sort by `start_time ASC`, event timestamps do not affect sort (`.claude/skills/span-timeline-events/SKILL.md:19-28`).

| Event | Admin-only | Friendly name |
|---|---|---|
| `dequeue` | No | Dequeued |
| `fork` | No | Launched |
| `import` | No (if no fork event) | Importing task file |
| `create_attempt` | Yes | Attempt created |
| `lazy_payload` | Yes | Lazy attempt initialized |
| `pod_scheduled` | Yes | Pod scheduled |
| (default) | Yes | (raw event name) |

Adding an event: OTLP event `name: "trigger.dev/<scope>"` + `properties.event: "<type>"`, timestamp strictly after parent start, friendly name in `getFriendlyNameForEvent()`, visibility in `getAdminOnlyForEvent()`, optional `getHelpTextForEvent()`; key files `app/utils/timelineSpanEvents.ts`, `app/components/run/RunTimeline.tsx`, `SpanPresenter.server.ts`, `clickhouseEventRepository.server.ts` (`.claude/skills/span-timeline-events/SKILL.md:67-79`).

### trigger-dev-tasks (`trigger-dev-tasks/`)
Root `SKILL.md` (`allowed-tools: Read, Write, Edit, Glob, Grep, Bash`) plus `basic-tasks.md`, `advanced-tasks.md`, `scheduled-tasks.md`, `realtime.md`, `config.md` references (`.claude/skills/trigger-dev-tasks/SKILL.md:1-7`, `.claude/skills/trigger-dev-tasks/SKILL.md:78-83`).
Basic pattern (`.claude/skills/trigger-dev-tasks/SKILL.md:18-33`):
```ts
import { task } from "@trigger.dev/sdk";
export const processData = task({
  id: "process-data",
  retry: { maxAttempts: 10, factor: 1.8, minTimeoutInMs: 500, maxTimeoutInMs: 30_000 },
  run: async (payload: { userId: string; data: any[] }) => { return { processed: payload.data.length }; },
});
```
Trigger options verbatim: `delay: "1h"`, `ttl: "10m"`, `idempotencyKey`, `idempotencyKeyTTL: "24h"`, `queue: "my-queue"`, `machine: "large-1x"`, `maxAttempts: 3`, `tags: ["user_123"]` (max 10), `debounce: { key, delay: "5s", mode: "trailing" }` (`.claude/skills/trigger-dev-tasks/SKILL.md:43-60`). `triggerAndWait` returns `Result` (`result.ok`, `result.output`, `result.error`) or `.unwrap()`; batch up to 1,000 items at 3MB each; waits via `wait.for({ seconds/minutes/hours/days })`, `wait.until({ date })`, `wait.forToken({ token, timeoutInSeconds })`; waits >5s checkpoint and skip compute (`.claude/skills/trigger-dev-tasks/SKILL.md:61-76`).

| Machine preset | vCPU | Memory |
|---|---|---|
| micro | 0.25 | 0.25GB |
| small-1x | 0.5 | 0.5GB |
| small-2x | 1 | 1GB |
| medium-1x | 1 | 2GB |
| medium-2x | 2 | 4GB |
| large-1x | 4 | 8GB |
| large-2x | 8 | 16GB |

Advanced (`advanced-tasks.md`): tags (`tags.add("user_123")`, max 10 tags of 1–64 chars, no auto-propagation, `runs.subscribeToRunsWithTag()`); batch rate limits per env (Free 1,200 runs bucket / 100 per 10s / 1 concurrent batch; Hobby/Pro 5,000 / 500 per 5s / 10); debounce leading (default, first payload wins) vs trailing (last payload/metadata/tags/maxAttempts/maxDuration/machine win), idempotency keys take precedence; queues (`queue({ name, concurrencyLimit })`); retries (`retry.onThrow`, `retry.fetch` with `condition` on `429`/`>=500`, `catchError` returning `{ retryAt }` or throwing `AbortTaskRunError`); metadata (`metadata.set/increment/append`, `metadata.parent`, `metadata.root`); logging (`logger.info/debug/error`, `logger.trace(name, fn, attrs)`) (`.claude/skills/trigger-dev-tasks/advanced-tasks.md:6-90`).

> Truncation note: the chunk truncates `advanced-tasks.md` after the best-practices list (`... (truncated, 351 more characters)` at `03-claude.md:1702`); content past that point is not covered here.

Config (`config.md`): `defineConfig({ project, dirs: ["./trigger"], runtime: "node" | "node-22" | "bun", logLevel, retries: { enabledInDev, default: { maxAttempts, minTimeoutInMs, maxTimeoutInMs, factor, randomize } }, build: { autoDetectExternal, keepNames, minify, extensions }, onStartAttempt/onSuccess/onFailure, telemetry: { instrumentations, exporters }, defaultMachine, maxDuration, enableConsoleLogging })`; extensions `prismaExtension({ schema, version, migrate, directUrlEnvVarName, typedSql })`, `emitDecoratorMetadata()`, `pythonExtension({ scripts, requirementsFile, devPythonBinaryPath })` + `python.runInline/runScript`, `playwright({ browsers, headless })`, `puppeteer()`, `lightpanda({ version, disableTelemetry })`, `ffmpeg({ version: "7" })`, `audioWaveform()`, `aptGet({ packages })`, `additionalPackages({ packages })` (CLI tools only), `additionalFiles({ files })`, `syncEnvVars(ctx => [{ name, value }])`, `esbuildPlugin(plugin, { placement, target })`, custom `{ name, externalsForTarget, onBuildStart, onBuildComplete }` with `context.addLayer({ id, files: [{ source, destination }], commands })` (`.claude/skills/trigger-dev-tasks/config.md:4-80`).
Realtime (`realtime.md`): `auth.createPublicToken({ scopes: { read: { runs, tasks } }, expirationTime })`, `auth.createTriggerPublicToken(task, { expirationTime })`; backend `runs.subscribeToRun/subscribeToRunsWithTag/subscribeToBatch`, `streams.define<string>({ id })` + `aiStream.pipe(completion)` + `aiStream.read(runId, { timeoutInSeconds, startIndex })`; React `@trigger.dev/react-hooks` (`useTaskTrigger`, `useRealtimeTaskTrigger`, `useRealtimeRun`, `useRealtimeRunsWithTag`, `useRealtimeStream`, `useWaitToken`) (`.claude/skills/trigger-dev-tasks/realtime.md:9-75`).
Scheduled (`scheduled-tasks.md`): `schedules.task({ id, cron, run })` with payload `timestamp/lastTimestamp/timezone/scheduleId/externalId/upcoming`; declarative `cron: "0 */2 * * *"` or `cron: { pattern, timezone, environments }`; imperative `schedules.create({ task, cron, timezone, externalId, deduplicationKey })` + `retrieve/list/update/deactivate/activate/del/timezones()`; cron has no seconds; dev needs dev CLI, staging/prod only latest deployment triggers (`.claude/skills/trigger-dev-tasks/scheduled-tasks.md:6-48`).

**Covers:** `.claude/REVIEW.md`, `.claude/agents/code-reviewer.md`, `.claude/agents/code-writer.md`, `.claude/agents/software-architect.md`, `.claude/review-guides/chat-agent-sessions-row-agnostic.md`, `.claude/rules/database-safety.md`, `.claude/rules/docs-writing.md`, `.claude/rules/legacy-v3-code.md`, `.claude/rules/package-installation.md`, `.claude/rules/sdk-packages.md`, `.claude/rules/server-apps.md`, `.claude/skills/drizzle/SKILL.md`, `.claude/skills/errors-api-e2e/SKILL.md`, `.claude/skills/span-timeline-events/SKILL.md`, `.claude/skills/trigger-dev-tasks/SKILL.md`, `.claude/skills/trigger-dev-tasks/advanced-tasks.md`, `.claude/skills/trigger-dev-tasks/basic-tasks.md`, `.claude/skills/trigger-dev-tasks/config.md`, `.claude/skills/trigger-dev-tasks/realtime.md`, `.claude/skills/trigger-dev-tasks/scheduled-tasks.md`
