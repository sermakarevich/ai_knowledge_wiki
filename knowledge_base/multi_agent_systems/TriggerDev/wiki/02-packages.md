[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# packages
**In one sentence:** Public `packages/` holds the customer-facing SDKs, CLI, and shared core runtime for defining, triggering, and executing durable TypeScript tasks.
## Key points
- `@trigger.dev/core` is the shared foundation (types, Zod schemas, protocol/message types, utilities) consumed by the SDK, CLI, and webapp, with a strict subpath-import rule (`@trigger.dev/core/v3`, never the root) (`packages/core/CLAUDE.md:5-7`).
- `@trigger.dev/sdk` is the customer-facing task API exposing `task`, `schedules.task`, `batch`, `runs`, `wait`, `retry`, `queue`, `metadata`, and `logger` from `@trigger.dev/sdk` (not `@trigger.dev/sdk/v3`) (`packages/trigger-sdk/CLAUDE.md:3-10`).
- `trigger.dev` CLI (executable `trigger`) runs tasks locally in dev mode (`src/dev/`, no containers) and bundles/builds/pushes Docker images in deploy mode (`src/build/`, `src/deploy/archiveContext.ts`, `src/deploy/buildImage.ts`) (`packages/cli-v3/CLAUDE.md:3-11`).
- `trigger.config.ts` resolution (`loadConfig`/`watchConfig` with `cwd`, `overrides`, `configFile`, `warn`) drives project ref, task dirs, ignore patterns, runtime, telemetry, and build settings (`packages/cli-v3/src/config.ts:33-47`).
- `@trigger.dev/redis-worker` is the Redis-backed background job system for the webapp and run engine, built around `src/worker.ts`, `src/queue.ts`, and `src/fair-queue/` (`packages/redis-worker/CLAUDE.md:3-9`).
- `@trigger.dev/react-hooks` exposes realtime/frontend React bindings (`useRun`, `useRealtime`, `useTaskTrigger`, `useWaitToken`, `useInputStreamSend`, `useSessionStream`, `useSessionStreamChannel`) (`packages/react-hooks/src/index.ts:1-10`).
- `@trigger.dev/schema-to-json` converts Zod/Yup/ArkType/TypeBox/Effect schemas to JSON Schema Draft 7 via `schemaToJsonSchema(schema, options?)` with `ConversionOptions.useReferences` (`packages/schema-to-json/src/index.ts:12-41`).
- Supporting packages are `plugins` (RBAC/SSO/API-key policy plugin types), `python` (`python.run(scriptArgs, options)` subprocess bridge), and `rsc` (`rscExtension(options?)` build extension) (`packages/plugins/src/index.ts:1-31`, `packages/python/src/index.ts:16-20`, `packages/rsc/src/build.ts:5-11`).
---
## @trigger.dev/core — shared types, schemas, and runtime APIs
The package declares itself as "shared types, schemas, and utilities used across the SDK, CLI, and webapp" with cross-cutting impact on "both the customer-facing SDK and the server-side webapp" (`packages/core/CLAUDE.md:3-12`).

Import rule (verbatim, `packages/core/CLAUDE.md:5-12`):
```typescript
import { ... } from "@trigger.dev/core/v3";
import { ... } from "@trigger.dev/core/v3/utils";
import { ... } from "@trigger.dev/core/logger";
import { ... } from "@trigger.dev/core/schemas";
```

`packages/core/src/v3/index.ts:1-24` re-exports the public surface:
```ts
export * from "./apiClient/index.js";
export * from "./apiClient/types.js";
export * from "./apiClient/pagination.js";
export type { ApiPromise, OffsetLimitPagePromise, CursorPagePromise } from "./apiClient/core.js";
export * from "./apiClient/errors.js";
export * from "./apiClient/refreshAccessToken.js";
export * from "./clock-api.js";
export * from "./errors.js";
export * from "./externalDeploymentId.js";
export * from "./limits.js";
export * from "./logger-api.js";
export * from "./runtime-api.js";
export * from "./task-context-api.js";
export * from "./trace-context-api.js";
export * from "./apiClientManager-api.js";
export * from "./sdkScope-api.js";
export * from "./usage-api.js";
export * from "./run-metadata-api.js";
export * from "./wait-until-api.js";
export * from "./timeout-api.js";
export * from "./run-timeline-metrics-api.js";
export * from "./lifecycle-hooks-api.js";
export * from "./locals-api.js";
export * from "./heartbeats-api.js";
```
It further exports `SemanticInternalAttributes`, `links`, `jwt`, `apiKeys`, `workloadDeploymentToken`, `idempotencyKeys`, IO-packet helpers (`stringifyIO`, `parsePacket`, `packetRequiresOffloading`), duration helpers, and `TriggerConfig` (`packages/core/src/v3/index.ts:30-86`).

`TriggerConfig` (`packages/core/src/v3/config.ts:22-60`) key fields:

| Field | Meaning |
|---|---|
| `project: string` | Project ref from the dashboard |
| `runtime?: ConfigRuntime` | Task runtime, default `"node"` |
| `dirs?: string[]` | Task directories (auto-detects `trigger` dirs) |
| `ignorePatterns?: string[]` | Globs skipped during detection (default `*.test.*`/`*.spec.*`) |
| `telemetry?.instrumentations/exporters/logExporters/metricExporters` | OpenTelemetry wiring (replaces deprecated top-level `instrumentations`) |
| `CompatibilityFlag = "run_engine_v2"` | Opt-in engine compatibility flag |

Task typing (`packages/core/src/v3/types/tasks.ts:30-56`) centers on `Task`, `TaskOptions`, `TaskPayload`, `TaskOutput`, `TriggerOptions`, `RunHandle`, `BatchItem`/`BatchResult`, queue types, and `SubtaskUnwrapError{ taskId, runId, cause? }` plus `TaskRunPromise<TIdentifier, TOutput>.unwrap(): Promise<TOutput>`. Lifecycle params (`RunFnParams`, `MiddlewareFnParams{ ctx, next, signal }`, `HandleErrorModificationOptions{ skipRetrying?, retryAt?, retryDelayInMs?, retry?, error? }`) all carry `ctx: TaskRunContext` and an `AbortSignal` (`packages/core/src/v3/types/tasks.ts:58-108`).

Execution/runtime modules: `src/v3/workers/taskExecutor.ts` (1441 lines), `runEngineWorker/` supervisor + workload queues, `lifecycleHooks/`, `usage/` (`devUsageManager`, `prodUsageManager`, `noopUsageManager`), `sessionStreams/` router + wire protocol, `realtimeStreams/`, `inputStreams/`, `runMetadata/`, `waitpoints/`, `webhooks/`, `otel/tracingSDK.ts`, `schemas/api.ts` (2608 lines), and zod IPC/socket helpers (`packages/core` file list).

## @trigger.dev/sdk — task authoring surface
Key exports per `packages/trigger-sdk/CLAUDE.md:6-10`: `task`, `schedules.task`, `batch`, `runs`, `wait`, `retry`, `queue`, `metadata`, `logger`.

Entry point (`packages/trigger-sdk/src/v3/index.ts:1-22`):
```ts
export * from "./cache.js";
export * from "./config.js";
export { retry, type RetryOptions } from "./retry.js";
export { queue, concurrencyLimit, BatchTriggerError } from "./shared.js";
export * from "./tasks.js";
export * from "./batch.js";
export * from "./wait.js";
export * from "./waitUntil.js";
export * from "./usage.js";
export * from "./idempotencyKeys.js";
export * from "./tags.js";
export * from "./metadata.js";
export * from "./timeout.js";
export * from "./webhooks.js";
export * from "./locals.js";
export * from "./streams.js";
export * from "./sessions.js";
export * from "./query.js";
```
It also namespaces `schedules`, `envvars`, `queues`, `concurrencyLimits`, `prompts`, `skills`, plus `deployments`, `runs`, `configure`/`auth`, and `TriggerClient` (`packages/trigger-sdk/src/v3/index.ts:50-75`).

`task` is an alias for `createTask`, with `schemaTask = createSchemaTask` and `toolTask = createToolTask` (`packages/trigger-sdk/src/v3/tasks.ts:72-80`):
```ts
export const task = createTask;
export const schemaTask = createSchemaTask;
export const toolTask = createToolTask;
```
Example from the docstring (`packages/trigger-sdk/src/v3/tasks.ts:54-70`):
```ts
import { task } from "@trigger.dev/sdk/v3";

export const helloWorld = task({
  id: "hello-world",
  run: async (payload: { url: string }) => {
    return { hello: "world" };
  },
});
```
The `tasks` namespace bundles `trigger`, `batchTrigger`, `triggerAndWait`, `triggerAndSubscribe`, `batchTriggerAndWait` with hooks `onStart`, `onStartAttempt`, `onFailure`, `onSuccess`, `onComplete`, `onWait`, `onResume`, `onCancel`, `catchError` (and deprecated `handleError`), and `middleware` (`packages/trigger-sdk/src/v3/tasks.ts:82-116`).

Scheduled tasks add `ScheduleOptions.cron` as either a pattern string (`"0 0 * * *"`) or `{ pattern, timezone?, window?, environments? }` where `window` is a whole duration (`"30m"`, `"2h"`) or percentage (`"30%"`) and `environments` is a subset of `["DEVELOPMENT", "STAGING", "PRODUCTION", "PREVIEW"]` (`packages/trigger-sdk/src/v3/schedules/index.ts:21-76`). Creation helpers take `{ task, cron, timezone?, externalId?, deduplicationKey? }` (`packages/trigger-sdk/src/v3/schedules/index.ts:88-97`).

## trigger.dev CLI (`packages/cli-v3`)
Published as `trigger.dev` on npm, executable `trigger`; v3-only (older projects use `@trigger.dev/cli`) (`packages/cli-v3/CLAUDE.md:3`, `packages/cli-v3/README.md:25-27`).

| Command | Description |
|---|---|
| `login` / `logout` / `whoami` / `list-profiles` / `switch` | Auth and profile management |
| `init` | Scaffold existing project, incl. org/plan/project creation |
| `dev` | Run tasks locally |
| `deploy` | Bundle, build image, push, register with webapp API |
| `promote` | Promote a previously deployed version |
| `preview archive` | Archive a preview branch |
| `update` | Align `@trigger.dev/*` versions with CLI |

(From `packages/cli-v3/README.md:31-41`; command sources in `packages/cli-v3/src/commands/`: `dev.ts`, `deploy.ts` (2520 lines), `init.ts`, `login.ts`, `promote.ts`, plus `orgs/`, `projects/`, `runs/`, `env.ts`.)

Dev vs deploy (`packages/cli-v3/CLAUDE.md:5-11`): dev runs in the user's Node.js process via `src/dev/` (supervisor, session, watchdog, process pool) coordinated with the webapp; deploy bundles via `src/build/`, archives via `src/deploy/archiveContext.ts`, builds via `src/deploy/buildImage.ts`, then pushes and registers. `src/entryPoints/` code runs inside customer containers, i.e. a different runtime from the CLI itself (`packages/cli-v3/CLAUDE.md:13-16`).

Config loading (`packages/cli-v3/src/config.ts:33-47`):
```ts
export type ResolveConfigOptions = {
  cwd?: string;
  overrides?: Partial<TriggerConfig>;
  configFile?: string;
  warn?: boolean;
};
export async function loadConfig({ cwd = process.cwd(), overrides, configFile, warn = true }: ResolveConfigOptions = {}): Promise<LoadedConfig>
```
with `watchConfig({ cwd, onUpdate, debounce = 100, ignoreInitial = true, overrides, configFile })` for live reload (`packages/cli-v3/src/config.ts:49-65`).

MCP server (`packages/cli-v3/src/mcp/`, `packages/cli-v3/src/commands/mcp.ts`) exposes agent tools (`agentChat`, `agents`, `dashboards`, `deploys`, `devServer`, `docs`, `feedback`/`submit_feedback`, `orgs`, `runs`, `tasks`, `webhooks`, `query`, `report`, prompts, profiles, session channels) with telemetry off-switch `--skip-telemetry` / `TRIGGER_TELEMETRY_DISABLED` (`packages/cli-v3/CHANGELOG.md:44-50` excerpt). E2E coverage builds fixture projects locally with vitest (`MOD=<fixture>`, `PM=npm|pnpm|yarn`), calling `buildWorker({ target: "deploy", ... })` then `indexWorkerManifest(...)` without login, Docker, or real project refs (`packages/cli-v3/e2e/README.md:7-22`, `packages/cli-v3/e2e/e2e.test.ts:198-215`).

## redis-worker, react-hooks, schema-to-json, and small packages
`@trigger.dev/redis-worker` "pulls tasks from a Redis queue" with "concurrency and pull speed" settings, job payloads, a Zod catalog schema, and future-dated jobs (`packages/redis-worker/README.md:3-10`). Core types: `MessageCatalogSchema{ [key: string]: AnyZodSchema }`, `QueueItem{ id, job, item, visibilityTimeoutMs, attempt, timestamp, deduplicationKey? }`, `SimpleQueue({ name, schema, redisOptions, logger? })` with `{queue:<name>:}` key prefix (`packages/redis-worker/src/queue.ts:9-55`). `WorkerCatalog` entries carry `{ schema, visibilityTimeoutMs, retry?, cron?, jitterInMs?, logErrors?, batch?: { maxSize, maxWaitMs } }` and handlers receive `{ id, payload, visibilityTimeoutMs, attempt, deduplicationKey? }` (`packages/redis-worker/src/worker.ts:22-52`). Fair-queueing lives in `src/fair-queue/` (DRR/round-robin/weighted schedulers, tenant dispatch, visibility, telemetry); batching/buffering in `src/mollifier/` (`packages/redis-worker/CLAUDE.md:5-9`).

`@trigger.dev/react-hooks` (`"use client"`) subscribes to runs: `UseRealtimeRunOptions{ id?, enabled?, throttleInMs? default 16 }`, `stopOnCompletion` default `true`, `skipColumns?`, returning `{ run, error, stop }` (`packages/react-hooks/src/hooks/useRealtime.ts:20-58`).

`@trigger.dev/schema-to-json` (`packages/schema-to-json/src/index.ts:12-51`):
```ts
export interface ConversionOptions { useReferences?: boolean; }
export interface ConversionResult { jsonSchema: JSONSchema; }
export function schemaToJsonSchema(schema: Schema, options?: ConversionOptions): ConversionResult | undefined
```
handling Zod (incl. Zod 4), ArkType `toJsonSchema()`, TypeBox (`TypeBox.Kind`), Yup, and Effect (`packages/schema-to-json/src/index.ts:1-14`, `28-51`).

Small packages: `plugins` re-exports RBAC/SSO/API-key-policy plugin contracts (`RoleBasedAccessControlPlugin`, `SsoPlugin`, `buildJwtAbility`, `buildScope`, `signUserActorToken`, …) (`packages/plugins/src/index.ts:1-45`); `python` bridges Node to Python via `python.run(scriptArgs = [], options: PythonExecOptions = {})` using `PYTHON_BIN_PATH || "python"` and propagating traceparent/OTEL attributes (`packages/python/src/index.ts:16-45`); `rsc` provides `rscExtension(options?: RSCExtensionOptions{ resolveDir?, reactDomEnvironment?: "node" | "worker" | "bun" })` registering a `react-server` layer/condition and jsx-runtime resolvers (`packages/rsc/src/build.ts:5-30`).

Truncation note: the chunk excerpt cuts the bodies of large vendored/generated files, so claims above use only visible lines — cut files include `packages/cli-v3/CHANGELOG.md`, e2e fixture `package-lock.json`/`pnpm-lock.yaml` files, `packages/core/package.json`, `packages/core/src/v3/apiClient/index.ts`, `packages/core/src/v3/schemas/api.ts`, `packages/core/src/v3/workers/taskExecutor.ts`, `packages/trigger-sdk/src/v3/shared.ts`, and `packages/trigger-sdk/src/v3/chat*.ts` suites.

**Covers:** `packages/core/`, `packages/trigger-sdk/`, `packages/cli-v3/`, `packages/redis-worker/`, `packages/react-hooks/`, `packages/schema-to-json/`, `packages/plugins/`, `packages/python/`, `packages/rsc/`
