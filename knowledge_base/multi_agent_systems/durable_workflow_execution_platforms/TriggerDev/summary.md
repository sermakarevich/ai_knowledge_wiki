# Technical Analysis: triggerdotdev/trigger.dev

**Repository:** https://github.com/triggerdotdev/trigger.dev
**Version analyzed:** 4.3.0 (rules/manifest.json:3, `currentVersion: "4.3.0"`)
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: TypeScript teams need background work that outlives serverless timeouts, survives crashes, supports retries, queues, cron, human approval, and remains observable, without operating queue, worker, and tracing infrastructure per use case. Serverless platforms (AWS Lambda, Vercel) impose timeouts; raw queues (Redis, BullMQ) leave durability, scheduling, concurrency, and trace UI to the user (chunks/01-overview.md:35).

What the repo does: Trigger.dev is a self-hostable open-source platform plus TypeScript SDK for defining long-running durable tasks in the application codebase and executing them on managed or self-hosted compute with no timeouts, automatic retries, checkpointed resume, queues, and full run tracing (chunks/01-overview.md:27, chunks/01-overview.md:33, chunks/01-overview.md:65). Tasks are exported functions (`task({ id, run })`) with version control, localhost run, and review as ordinary code (chunks/01-overview.md:80). The platform adds environments (`Development`, `Staging`, `Preview`, `Production`), atomic versioning that does not disturb running tasks, preview branches, concurrency/queue rules, machine sizing, tags, run metadata, realtime subscriptions, LLM streaming, and error alerts (chunks/01-overview.md:53, chunks/01-overview.md:60, chunks/01-overview.md:62, chunks/01-overview.md:63, chunks/01-overview.md:68, chunks/01-overview.md:71, chunks/01-overview.md:72).

Primary user: a TypeScript backend or AI-workflow developer who writes `trigger/` tasks and deploys them via the CLI, and a platform operator who self-hosts the webapp plus supervisor plane via Docker Compose or Helm (hosting/docker/webapp/docker-compose.yml:12, hosting/k8s/helm/Chart.yaml:1).

## 2. High-Level Architecture

```text
SDK task code (trigger/*.ts)
  │  task({ id, run }) / schemaTask / schedules.task
  ▼
trigger.dev CLI ──► webapp API (Remix + Express server.ts) ──► RunEngine (@internal/run-engine)
  │                          │                                            │
  │ bundle/build/push        │ trigger/batchTrigger                      │ Enqueue / Batch / Debounce / DelayedRun / TTL
  ▼                          ▼                                            ▼
container images      Postgres (run graph) + Redis (queues)         Redis sorted sets + fair queues
(triggerdotdev/node)         │                                            │
                             ▼                                            ▼
                   ClickHouse (traces/metrics) + S2/Redis (realtime)  supervisor (Docker/K8s/compute)
                                                                              │  dequeue + WorkloadManager
                                                                              ▼
                                                                     task container (runner entryPoints)
                                                                              │  heartbeats / checkpoints / snapshots
                                                                              ▼
                                                                     run-store (Postgres + Redis + run-ops DB)
```

Data-flow narrative:

1. Author and register: developer exports `task({ id, run })` from `@trigger.dev/sdk` (packages/trigger-sdk/src/v3/tasks.ts:72-80) and configures `trigger.config.ts` via `loadConfig`/`watchConfig` (packages/cli-v3/src/config.ts:33-47). `trigger dev` runs in-process via `src/dev/`; `trigger deploy` bundles via `src/build/`, archives via `src/deploy/archiveContext.ts`, builds via `src/deploy/buildImage.ts`, pushes, and registers with the webapp (packages/cli-v3/CLAUDE.md:5-11).
2. Trigger: backend or in-task callers invoke `tasks.trigger` / `batchTrigger` / `triggerAndWait`; webapp `triggerTask.server.ts` (1075 lines) and `batchTriggerV3.server.ts` form the highest-throughput path and apply a two-stage resolution rule — TTL only at trigger time, full task defaults (retry, machine, maxDuration) at dequeue time (chunks/10-apps.md:12166-12173).
3. Orchestrate: the `RunEngine` singleton in `app/v3/runEngine.server.ts` delegates to `@internal/run-engine` systems — Batch, Checkpoint, Debounce, DelayedRun, Dequeue, Enqueue, ExecutionSnapshot, PendingVersion, RunAttempt, TTL, Waitpoint — with queue/locking via Redis `RunQueue`/`BatchQueue`/`RunLocker` and EventBus plus OTel tracer/meter (internal-packages/run-engine/CLAUDE.md:72729, internal-packages/run-engine/CLAUDE.md:72744).
4. Dequeue and execute: `apps/supervisor` dequeues over Socket.io/HTTP, selects a backend (`ComputeWorkloadManager` if `COMPUTE_GATEWAY_URL` set, else `RunCrd`/`Kubernetes`/`Docker`), starts a container from `triggerdotdev/node` or `triggerdotdev/bun` base images, monitors via `ResourceMonitor`, and enforces dequeue backpressure as a fail-open gate (`BackpressureMonitor` reading `{ engaged, ts? }`) (chunks/10-apps.md:3024-3115, chunks/10-apps.md:730-744).
5. Observe and recover: execution emits heartbeats, checkpoints, and snapshots persisted by `@internal/run-store` (`PostgresRunStore`, `redisSnapshotStore`, `runOpsStore`) with `PendingIndex`/`PendingRecoveryWorker` recovery over Redis streams; analytics go to ClickHouse (`task_runs_v1/v2`, `task_events`, `llm_metrics`, queue metrics) and realtime to Socket.io plus Electric SQL or S2 streams (internal-packages/run-store/src/index.ts:131752, internal-packages/clickhouse/src/index.ts:6015).
6. Serve: Remix dashboard and public/management APIs expose runs, batches, schedules, webhooks, errors, and dashboard-agent endpoints; background work uses `@trigger.dev/redis-worker` (`commonWorker`, `alertsWorker`, `batchTriggerWorker`) (chunks/10-apps.md:12156-12162).

Persistent state lives in Postgres (control-plane run graph via `@trigger.dev/database`, run-ops graph via `run-ops-database`, dashboard-agent conversations in schema `trigger_dashboard_agent`), Redis (queues, concurrency sets, snapshots, schedule distribution, cache), ClickHouse (task runs/events, metrics, LLM usage, sessions, webhooks, errors), and object storage (payload offload above 512KB, packets bucket) (internal-packages/database/src/index.ts:49855, hosting/docker/webapp/docker-compose.yml:57, docs/ai/observability.mdx via chunk 13-docs.md:156-256).

## 3. The Durable Task

Representation: a plain exported value created by `createTask` (aliased `task`), `createSchemaTask` (aliased `schemaTask`), or `createToolTask`, executed by `taskExecutor.ts` (1441 lines) and typed in `packages/core/src/v3/types/tasks.ts:30-108` around `Task`, `TaskOptions`, `TaskPayload`, `TaskOutput`, `TriggerOptions`, `RunHandle`, `BatchItem`/`BatchResult`, queue types, and `TaskRunPromise.unwrap()` (packages/trigger-sdk/src/v3/tasks.ts:72-80, packages/core/src/v3/types/tasks.ts:30-56).

Named kinds/types with file:line:

- `task = createTask` — unvalidated payload task (packages/trigger-sdk/src/v3/tasks.ts:72-80).
- `schemaTask = createSchemaTask` — Zod/Yup/ArkType/TypeBox/Effect schema with runtime payload validation via `schemaToJsonSchema(schema, options?)` (packages/trigger-sdk/src/v3/tasks.ts:72-80, packages/schema-to-json/src/index.ts:12-41).
- `toolTask = createToolTask` — LLM-tool-shaped task (packages/trigger-sdk/src/v3/tasks.ts:72-80).
- `schedules.task({ id, cron, run })` with `ScheduleOptions.cron` as pattern string or `{ pattern, timezone?, window?, environments? }` where `window` is `"30m"`/`"2h"`/`"30%"` and `environments` subsets `["DEVELOPMENT","STAGING","PRODUCTION","PREVIEW"]` (packages/trigger-sdk/src/v3/schedules/index.ts:21-76).
- Trigger handles: `tasks.trigger`, `batchTrigger`, `triggerAndWait`, `triggerAndSubscribe`, `batchTriggerAndWait` plus hooks `onStart`, `onStartAttempt`, `onFailure`, `onSuccess`, `onComplete`, `onWait`, `onResume`, `onCancel`, `catchError`, `middleware` (packages/trigger-sdk/src/v3/tasks.ts:82-116).
- Runtime controls: `retry`, `queue`/`concurrencyLimit`, `machine: { preset }`, `maxDuration`, `idempotencyKeys.create()`, `metadata`, `tags` (max 10 per run), `logger.trace`, `usage.measure`, `wait.for/until/forToken`, `streams.define()`, `chat.agent()` sessions (rules/4.0.0/basic-tasks.md:7, rules/4.0.0/advanced-tasks.md:5, rules/4.1.0/realtime.md:68).

Key queries (verbatim snippet, packages/trigger-sdk/src/v3/tasks.ts:54-70):

```ts
import { task } from "@trigger.dev/sdk/v3";

export const helloWorld = task({
  id: "hello-world",
  run: async (payload: { url: string }) => {
    return { hello: "world" };
  },
});
```

Config entry (`packages/core/src/v3/config.ts:22-60`): `project: string`, `runtime?: ConfigRuntime` default `"node"`, `dirs?: string[]` (auto-detects `trigger` dirs), `ignorePatterns?: string[]` (default `*.test.*`/`*.spec.*`), `telemetry?.instrumentations/exporters`, `CompatibilityFlag = "run_engine_v2"`. Import rule is strict: `import { ... } from "@trigger.dev/core/v3"` and subpaths, never the root (packages/core/CLAUDE.md:5-7); docs and tasks import from `@trigger.dev/sdk`, never `@trigger.dev/sdk/v3` (docs/CLAUDE.md, chunk 13-docs.md:54-58).

## 4. LLM / External Service Integration

The core run engine calls no LLM itself; LLM calls originate in user task code and in two platform assistants. Bring-your-own-model is the rule.

- User tasks: any Vercel AI SDK provider (OpenAI-compatible, Anthropic, Bedrock via patched `@ai-sdk/anthropic`) with opt-in observability via `experimental_telemetry: { isEnabled: true }` on `generateText`/`streamText`/`generateObject`, rendering model, provider, tokens, cost, latency spans in the run trace; AI SDK 7 requires `registerTelemetry(new OpenTelemetry())`; `chat.agent()` registers automatically; prompt versions link via `...resolved.toAISDKTelemetry()` and usage is queryable from `llm_metrics` with TRQL (`response_model`, `gen_ai_system`, `total_tokens`, `total_cost`, `prompt_slug`, `prompt_version`) (chunk 13-docs.md:100-131, chunk 13-docs.md:133-144, chunk 13-docs.md:156-256).
- Dashboard agent: in-dashboard agent (`@internal/dashboard-agent`, type-only webapp imports) whose provider wire depends on a patched `@ai-sdk/anthropic@3.0.125` mapping `toolChoice: "none"` to `{ tools: anthropicTools2, toolChoice: { type: "none" } }` to preserve thinking blocks; `@ai-sdk/amazon-bedrock/anthropic` inherits it; `provider-wire.test.ts` fails if the patch is lost (patches/@ai-sdk__anthropic@3.0.125.patch:18, patches/README.md:809).
- Model catalog and prompts: `@internal/llm-model-catalog` (`ModelPricingRegistry`, `seedLlmPricing`, `syncLlmCatalog`, `defaultModelPrices`) backs cost computation; `prompts.define({ id, description, model, config, variables, content })` with Mustache `{{variable}}` plus `prompts.list/versions/resolve/promote/createOverride/updateOverride/removeOverride/reactivateOverride` (internal-packages/llm-model-catalog/src/index.ts:55029, chunk 13-docs.md:291-636).
- Required vs optional: no LLM key is required to run the platform or non-AI tasks; LLM provider keys, `BASELIME_API_KEY`-style observability keys, and Linear MCP (`https://mcp.linear.app/mcp`) are optional and scoped to the task or agent that needs them (.cursor/mcp.json:3-5, docker/.env.example:1).
- Env vars: task-level provider keys flow through `syncEnvVars(async (ctx) => [{ name, value }])` where ctx carries `environment, projectRef, env`, or build-time `additionalPackages`/`aptGet` images; platform OTel uses `OTEL_EXPORTER_OTLP_ENDPOINT` defaulting to `${APP_ORIGIN}/otel` in supervisor and `DEV_OTEL_EXPORTER_OTLP_ENDPOINT` default `http://localhost:8030` in hosting (rules/4.0.0/config.md:51, chunks/10-apps.md:27-38, hosting/docker/.env.example:47).

## 5. The Trigger-to-Execution Pipeline

Step by step (one file:line per function):

1. Define: `createTask({ id, run, retry, queue, machine })` in `packages/trigger-sdk/src/v3/tasks.ts:72-80` returns a typed task handle; `createSchemaTask` adds Zod validation converted by `schemaToJsonSchema(schema, options?)` in `packages/schema-to-json/src/index.ts:12-51`.
2. Configure: `loadConfig({ cwd, overrides, configFile, warn })` in `packages/cli-v3/src/config.ts:33-47` resolves project ref, dirs, runtime, telemetry, and build extensions; `watchConfig({ cwd, onUpdate, debounce = 100, ... })` in `packages/cli-v3/src/config.ts:49-65` reloads on edit.
3. Trigger (hot path): `triggerTask.server.ts` (1075 lines, at chunks/10-apps.md:220781) validates `TriggerTaskRequestBody`, checks idempotency (`idempotencyKeys.server.ts`, 667 lines), resolves queue/concurrency, and enqueues; `batchTriggerV3.server.ts` handles up to 1,000 items with per-item 3MB limit and 512KB object-storage offload (rules/4.3.0/advanced-tasks.md:41). Rule: no new DB queries here; extend the existing `backgroundWorkerTask.findFirst()` select or defer to dequeue (chunks/10-apps.md:12166-12173).
4. Schedule or delay: `ScheduleEngine` (`new ScheduleEngine({ prisma, redis, distributionWindow: { seconds: 30 } })`, `registerNextTaskScheduleInstance`, `upsertTaskSchedule`) computes `calculateNextNominalTimestamp` with schedule-window helpers in `internal-packages/schedule-engine/src/index.ts:158450`; `DelayedRunSystem` and `DebounceSystem` hold future/debounced triggers.
5. Enqueue and gate: `EnqueueSystem`/`BatchSystem` (DRR) write Redis sorted sets (`engine:runqueue:{org:..}:proj:..:env:..:queue:..` with optional `:ck:` concurrency key, plus `engine:batch:master/inflight` shards 0–11); `dequeueGate` and `BackpressureMonitor.isEngaged()/shouldSkipDequeue()` (synchronous, no I/O, interval refresh with in-flight guard) skip dequeues while engaged (chunks/10-apps.md:788-818, scripts/batch-concurrency-cleaner.sh:82-83).
6. Dequeue and assign: `DequeueSystem` plus `RunQueue`/`BatchQueue`/`RunLocker` pop work; `queues.server.ts` (625 lines, at chunks/10-apps.md:217018) resolves full task defaults (retry, machine, maxDuration) at dequeue; worker-queue assignment/split/subscription logic picks the supervisor group.
7. Execute: supervisor `SupervisorSession` dequeue loop (EWMA scaling via `TRIGGER_DEQUEUE_MIN/MAX_CONSUMER_COUNT`, strategy `none|smooth|aggressive`) hands to `WorkloadManager.create(opts)` (`packages/core` contract with `image`, `machine: MachinePreset`, `runId`, `snapshotId`, trace context) which starts Docker/Kubernetes/Compute/RunCRD containers from pinned `triggerdotdev/node:22-bookworm@sha256:...` images; `taskExecutor.ts` (1441 lines, `packages/core/src/v3/workers/taskExecutor.ts`) runs `run(payload, ctx)` with middleware (`MiddlewareFnParams{ ctx, next, signal }`), `wait.for/until/forToken` checkpointing (waits over 5s checkpoint and skip compute), heartbeats, and `retry.onThrow`/`retry.fetch` (chunks/10-apps.md:11113-11175, rules/4.0.0/basic-tasks.md:171).
8. Snapshot and complete: `ExecutionSnapshotSystem`/`CheckpointSystem`/`RunAttemptSystem` persist via `PostgresRunStore`/`redisSnapshotStore`/`runOpsStore` (internal-packages/run-store/src/index.ts:131752); `WaitpointSystem` (`WaitpointStoreCoordinator`, `WaitpointFanoutWorker`, `FANOUT_PARTITION_COUNT` in internal-packages/run-engine/src/index.ts:113331) resumes `wait.forToken` and webhook waits; `TTLSystem`/`PendingVersionSystem` expire or pin versions; results fan out to ClickHouse (`insertTaskRunsCompactArrays`, `insertTaskEvents`, `insertMetrics`, `insertLlmMetrics`), S2/Realtime streams, and Socket.io/Electric SQL dashboard sync (internal-packages/clickhouse/src/index.ts:6015).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `packages/trigger-sdk/src/v3/tasks.ts` | ~116 (exports at 72-80, namespace at 82-116) | Public `task`/`schemaTask`/`toolTask` factory and `tasks.*` trigger namespace |
| `packages/core/src/v3/index.ts` | ~86 | Re-exports apiClient, clock/errors/limits/logger/runtime/task-context/trace/usage/metadata/wait/timeout/heartbeat APIs |
| `packages/core/src/v3/config.ts` | ~60 (22-60 fields) | `TriggerConfig`: project, runtime, dirs, ignorePatterns, telemetry, compat flags |
| `packages/core/src/v3/workers/taskExecutor.ts` | 1441 | In-container run executor: middleware, retries, checkpoints, heartbeats |
| `packages/cli-v3/src/config.ts` | ~65 (33-65) | `loadConfig`/`watchConfig` resolution for `trigger.config.ts` |
| `packages/cli-v3/src/commands/deploy.ts` | 2520 | Bundle, archive, build image, push, register deployment |
| `apps/webapp/app/runEngine/services/triggerTask.server.ts` | 1075 | Hot-path single trigger: validation, idempotency, enqueue |
| `apps/webapp/app/v3/runEngine.server.ts` | singleton factory | Instantiates `RunEngine` with prisma/replica, runStore, control-plane resolver, worker/queue/OTel wiring |
| `internal-packages/run-engine/src/engine/index.ts` | large (truncated) | `RunEngine` orchestration of Batch/Checkpoint/Debounce/Dequeue/Enqueue/Snapshot/Attempt/TTL/Waitpoint |
| `internal-packages/run-store/src/index.ts` | triple-store barrel | Re-exports Postgres/Redis/run-ops snapshot persistence plus recovery worker |
| `internal-packages/clickhouse/src/index.ts` | large (truncated) | Typed analytics client: runs, events, metrics, LLM, queue, sessions, errors |
| `internal-packages/schedule-engine/src/index.ts` | barrel | `ScheduleEngine`, `calculateNextNominalTimestamp`, window helpers |
| `internal-packages/webhook-engine/src/index.ts` | barrel | `WebhookEngine`, `parseFilter`, `signWithVerifierConfig`, `verify` |
| `apps/supervisor/src/env.ts` | 494 | Dequeue scaling, backpressure, backend, workload, registry env schema |
| `apps/supervisor/src/workloadServer/index.ts` | 1121 | Coordinator/workload HTTP+Socket.io API: heartbeats, snapshots, suspend, tokens |
| `apps/webapp/app/db.server.ts` | 1281 | Prisma client plus `$replica` and `$transaction` helpers |
| `apps/webapp/app/env.server.ts` | 2737 | Sole env accessor (`env`, never `process.env` in app code) |
| `trigger.config.ts` (user repo) | variable | Project ref, dirs, runtime, retries, build extensions, lifecycle hooks |
| `docs/docs.json` | 962 | Mintlify site definition: theme, colors, `navigation.dropdowns` page tree |
| `hosting/docker/webapp/docker-compose.yml` | 315 | Self-host webapp stack: webapp, postgres, redis, electric, clickhouse, registry, minio, s2 |

## 7. Dependencies

Required first (exact constraint strings as recorded in wiki):

| Package | Version constraint | Purpose |
|---|---|---|
| `pnpm` | `10.33.2` | Monorepo package manager (corepack-pinned in Dockerfile stages) |
| `node` | `v24.18.0` (`node:24.18.0-bookworm-slim@sha256:…`) | Runtime for webapp, supervisor, CLI |
| `turbo` | `2.10.0` (`turbo@2.10.0 prune`) | Monorepo build orchestration |
| `typescript` | `7.0.2` (pnpm catalog) | Type-checking across `apps/*`, `packages/*`, `internal-packages/*` |
| `remix` | `2.17.4` | Webapp API plus dashboard framework (Express `server.ts` front) |
| `prisma` | `6.14.0` (`prisma@6.14.0 generate`) | Control-plane and run-ops Postgres clients |
| `zod` | `4.5.4` (lockfile) / `3.25.76` (review pin; import as `zod/v4`) | Schema validation; payload and config schemas |
| `postgres` | `postgres:14` (control plane) / `postgres:17` (run-ops) + `postgresql-*-partman` | Durable run graph, idempotency, schedules |
| `redis` | `redis:7` (pinned sha256) / `ioredis` client | Queues, concurrency sets, snapshots, schedule distribution, cache |
| `clickhouse` | `clickhouse/clickhouse-server:26.2` | Analytics: runs, events, metrics, LLM usage, errors |
| `electric` | `electricsql/electric:1.2.4` | Realtime dashboard sync |
| `s2` | `ghcr.io/s2-streamstore/s2:latest` (`lite --init-file`) | Realtime stream backend v2 (basin `trigger-realtime` / `trigger-local`) |
| `dockerode` | (supervisor dep) | Docker backend for `DockerWorkloadManager` |
| `@kubernetes/client-node` | `1.0.0` (patched with `fieldSelector`, `HEADERS_TIMEOUT_MS`) | Kubernetes backend and informers |
| `socket.io` / `engine.io` | (supervisor + webapp) | Supervisor dequeue protocol and realtime fan-out |
| `goose` | `v3.27.1` (`go install github.com/pressly/goose/v3/cmd/goose@v3.27.1`) | ClickHouse migrations |
| `open-telemetry/opentelemetry-proto` | `c451441d...` (git submodule) | OTLP trace/log/metric ingestion (`otlp-importer` needs `protoc`) |

Supporting/optional:

| Package | Version constraint | Purpose |
|---|---|---|
| `oven/bun` | `1.3.3-slim` / `1.3.14-slim` / `1.4.2-slim` (digest-pinned) | Bun task-container base (`triggerdotdev/bun:*-bookworm`) |
| `debian` | `bookworm` snapshot e.g. `20260812-000000` | Reproducible base-image apt state |
| `minio` | `chainguard/minio` + client | Local object storage (`packets` bucket; payload offload) |
| `@unkey/cache` | (via `@internal/cache`) | `RedisCacheStore` / `MemoryStore` / `LRUMemoryStore` backends |
| `@ai-sdk/anthropic` | `3.0.125` (patched) | Dashboard-agent model provider preserving `tool_choice: none` with tools |
| `drizzle-orm` / `drizzle-kit` / `postgres` | `^0.45` / `^0.31` / `^3.4` | Dashboard-agent conversation store only (not main DB) |
| `mintlify` | `npx mintlify@latest dev --port 3050` | Docs site local preview |

## 8. CLI / Usage Surface

Entry points: `trigger.dev` npm package exposing executable `trigger` (v3-only; older projects use `@trigger.dev/cli`) (packages/cli-v3/README.md:25-27); SDK entry `import { task } from "@trigger.dev/sdk"` (never `@trigger.dev/sdk/v3` in docs/tasks) with `schedules.task`, `batch`, `runs`, `wait`, `retry`, `queue`, `metadata`, `logger` (packages/trigger-sdk/CLAUDE.md:3-10); React entry `@trigger.dev/react-hooks` (`useRun`, `useRealtime`, `useTaskTrigger`, `useWaitToken`, `useInputStreamSend`, `useSessionStream`) (packages/react-hooks/src/index.ts:1-10); MCP server in `packages/cli-v3/src/mcp/` (`agentChat`, `runs`, `tasks`, `deploys`, `query`, prompts, session channels) with `--skip-telemetry` / `TRIGGER_TELEMETRY_DISABLED` opt-out (packages/cli-v3/CHANGELOG.md:44-50).

| Command | Description |
|---|---|
| `trigger login` / `logout` / `whoami` / `list-profiles` / `switch` | Auth and profile management |
| `trigger init` | Scaffold project incl. org/plan/project creation |
| `trigger dev` | Run tasks locally in-process (`src/dev/`, no containers) |
| `trigger deploy` | Bundle, build image, push, register with webapp API |
| `trigger promote` | Promote a previously deployed version |
| `trigger preview archive` | Archive a preview branch |
| `trigger update` | Align `@trigger.dev/*` versions with CLI |

Sources: packages/cli-v3/README.md:31-41; implementations in `packages/cli-v3/src/commands/`: `dev.ts`, `deploy.ts`, `init.ts`, `login.ts`, `promote.ts`, plus `orgs/`, `projects/`, `runs/`, `env.ts`.

Env-var table (supervisor/operator surface, chunks/10-apps.md:27-38, chunks/10-apps.md:2084-2141, hosting/docker/.env.example:8):

| Variable | Default | Meaning |
|---|---|---|
| `TRIGGER_WORKER_TOKEN` | (required) | Worker-group token (`tr_wgt_…`); or `file:///home/node/shared/worker_token` in bootstrap |
| `MANAGED_WORKER_SECRET` | (required) | Managed-worker secret; must match webapp |
| `TRIGGER_API_URL` | `${APP_ORIGIN}` / `http://webapp:3000` | Platform API URL |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | `${APP_ORIGIN}/otel` | OTLP endpoint |
| `TRIGGER_DEQUEUE_INTERVAL_MS` | `1000` (schema) / `250` (env.ts) | Dequeue tick; idle `1000` |
| `TRIGGER_DEQUEUE_MIN/MAX_CONSUMER_COUNT` | `1` / `10` | Dequeue concurrency bounds |
| `TRIGGER_DEQUEUE_SCALING_STRATEGY` | `none` (`none`\|`smooth`\|`aggressive`) | EWMA scaling strategy |
| `TRIGGER_DEQUEUE_BACKPRESSURE_ENABLED` / `..._DRY_RUN` | `false` / `true` | Backpressure gate and dry-run |
| `COMPUTE_GATEWAY_URL` | unset | When set selects `ComputeWorkloadManager` |
| `SESSION_SECRET` / `MAGIC_LINK_SECRET` / `ENCRYPTION_KEY` / `PROVIDER_SECRET` / `COORDINATOR_SECRET` | (required, no defaults) | Webapp secrets; generated by `generate-secrets.sh` via `openssl rand -hex 16` |
| `DATABASE_URL` / `DIRECT_URL` | derived from `POSTGRES_PASSWORD` | Postgres DSNs |
| `REALTIME_STREAMS_DEFAULT_VERSION` | `v2` | `v1` selects Redis-backed streams; `v2` uses S2 |

Config table (`trigger.config.ts` via `defineConfig`, rules/4.0.0/config.md:7):

| Key | Purpose |
|---|---|
| `project` | Dashboard project ref |
| `dirs` | Task directories (default auto-detects `trigger`) |
| `runtime` | `"node"` / `"node-22"` / `"bun"` |
| `retries` | `{ enabledInDev, default: { maxAttempts, minTimeoutInMs, maxTimeoutInMs, factor, randomize } }` |
| `build.extensions` | `prismaExtension`, `pythonExtension`, `playwright`/`puppeteer`/`lightpanda`, `ffmpeg`, `aptGet`, `syncEnvVars`, `esbuildPlugin`, custom layers |
| `onStart` / `onStartAttempt` / `onSuccess` / `onFailure` | Global lifecycle hooks (4.1.0 renames `onStart` to `onStartAttempt`) |
| `telemetry` | `{ instrumentations, exporters }` (replaces deprecated top-level `instrumentations`) |
| `defaultMachine` / `maxDuration` / `enableConsoleLogging` | Perf defaults (`large-1x`, `300`, `true` in examples) |

## 9. Extensibility Points

- New task capability: extend `packages/trigger-sdk/src/v3/` (`tasks.ts`, `shared.ts` for `queue`/`concurrencyLimit`, `wait.ts`, `streams.ts`, `sessions.ts`) and re-export from `packages/trigger-sdk/src/v3/index.ts:1-22`; shared types go in `packages/core/src/v3/types/tasks.ts:30-108` and wire protocol in `packages/core/src/v3/` (`runtime-api`, `wait-until-api`, `heartbeats-api`, `run-metadata-api`).
- New build extension: implement `{ name, externalsForTarget(target), onBuildStart(context), onBuildComplete(context, manifest) }` with `context.addLayer({ id, files, commands })`, or wrap `esbuildPlugin(plugin, { placement, target })`; register in `trigger.config.ts` `build.extensions` (rules/4.0.0/config.md:51). Reference implementations: `packages/rsc/src/build.ts:5-30` (`rscExtension`), `packages/python/src/index.ts:16-45` (`python.run`).
- New run-engine behavior: add or modify a system under `internal-packages/run-engine/src/engine/systems/` (Batch, Checkpoint, Debounce, DelayedRun, Dequeue, Enqueue, ExecutionSnapshot, PendingVersion, RunAttempt, TTL, Waitpoint) and export from `internal-packages/run-engine/src/index.ts:113286`; queue/locking changes go through `RunQueue`/`BatchQueue`/`RunLocker`.
- New schedule or webhook logic: `ScheduleEngine` in `internal-packages/schedule-engine/src/index.ts:1` (`registerNextTaskScheduleInstance`, `upsertTaskSchedule`); `WebhookEngine` in `internal-packages/webhook-engine/src/index.ts:1` (`parseFilter`, `signWithVerifierConfig`, `verify`).
- New analytics query: add goose migration numbered `max+1` with idempotent DDL (`IF [NOT] EXISTS`) under `internal-packages/clickhouse/schema/`, then typed accessor in `internal-packages/clickhouse/src/index.ts:3` (`ClickhouseClient`/`NoopClient`); tenant-safe filtering DSL via `internal-packages/tsql/` (`printToClickHouse`, grammar rebuilt with `pnpm run grammar:build`).
- New workload backend: implement `WorkloadManager` (`WorkloadManagerOptions`/`WorkloadManagerCreateOptions` in chunks/10-apps.md:11113-11175) under `apps/supervisor/src/workloadManager/` and wire selection in env-driven factory (`COMPUTE_GATEWAY_URL`, `KUBERNETES_RUN_CRD_ENABLED`); workload-API surface in `apps/supervisor/src/workloadServer/index.ts`.
- New realtime/dashboard surface: backend subscription in `runs.subscribeToRun/subscribeToRunsWithTag/subscribeToBatch` plus typed `streams.define()`; frontend via `packages/react-hooks/src/hooks/useRealtime.ts:20-58` (`useRealtimeRun`, `useRealtimeStream`, `useTaskTrigger`, `useWaitToken`).
- New auth/billing capability: implement `BillingPlugin`/`SsoPlugin`/`RoleBasedAccessControlPlugin` behind `LazyController` with `forceFallback` + `importer` injection (`@triggerdotdev/plugins/billing`, `@triggerdotdev/plugins/sso`); fallback lives in `internal-packages/billing/src/fallback.ts:45` and `internal-packages/sso/src/index.ts:671`.

## 10. Limitations and Gotchas

- **Hot-path query freeze blocks naive extensions:** `triggerTask.server.ts` and `batchTriggerV3.server.ts` forbid new DB queries; extend the existing `backgroundWorkerTask.findFirst()` select or resolve defaults at dequeue time, else throughput regresses (chunks/10-apps.md:12166-12173).
- **Core import path is load-bearing:** importing `@trigger.dev/core` root instead of `@trigger.dev/core/v3` (or `/v3/utils`, `/logger`, `/schemas`) breaks the shared-type contract and is flagged in review; likewise tasks must import from `@trigger.dev/sdk`, never `@trigger.dev/sdk/v3`, and never use `client.defineJob` (packages/core/CLAUDE.md:5-12, rules/4.0.0/basic-tasks.md:177).
- **Never wrap durable waits in `Promise.all`:** `triggerAndWait`, `batchTriggerAndWait`, and `wait.*` must not be wrapped in `Promise.all`/`Promise.allSettled`; doing so breaks checkpoint/resume accounting and is called out in both rules and agent skills (rules/4.0.0/basic-tasks.md:132, .claude/skills/trigger-dev-tasks/SKILL.md:11-16).
- **No-timeout tasks shift cost control to the user:** waits over 5s checkpoint and skip compute, but otherwise long runs bill by `usage.measure`/`costInCents`/`durationMs`; missing `maxDuration`, `maxAttempts`, or machine preset selection (`micro` through `large-2x`, default `small-1x`) leaves runaway spend unbounded (rules/4.0.0/basic-tasks.md:171, rules/4.0.0/advanced-tasks.md:157).
- **Self-hosting bootstrap does not compose:** `TRIGGER_BOOTSTRAP_ENABLED: 1` with shared `worker_token` works for combined webapp+worker compose only, not split deployments; split setups must mint a worker-group token via `POST $api_url/admin/api/v1/workers` and set `TRIGGER_WORKER_TOKEN` explicitly (hosting/docker/webapp/docker-compose.yml:81, chunks/10-apps.md:147-189).
- **Prisma list-filter and scale review gates bite at billion-row scale:** unbounded `in:`/`notIn:` under `where:`/`having:`/`cursor:` mints one prepared statement per list length — use inline fixed-arity literals or `boundedIn()`; `TaskRun`-family Postgres tables and `task_events_v1/v2` ClickHouse tables ban scans, `COUNT`/`GROUP BY`, unbounded fetches, and recovery-path `findFirst`/`findMany` without windowing (oxlint-plugins/prisma-in-filter.mjs:20, .claude/REVIEW.md:14-30, .claude/REVIEW.md:36-39).
- **Secret rotation is destructive:** `generate-secrets.sh --force` overwrites all secrets and warns it breaks encrypted data, sessions, and initialised volumes; registry password additionally requires Docker for bcrypt htpasswd generation (hosting/docker/generate-secrets.sh:10, hosting/docker/generate-secrets.sh:93).

## 11. How It Compares to Alternatives

- **Inngest:** closest durable-functions alternative (step functions, retries, waits, realtime) with a focus on event-driven serverless functions; Trigger.dev differentiates on container-level runtime freedom (browsers, Python, FFmpeg via system packages/build extensions), machine presets, and self-hostable supervisor plane rather than function-only hosting (chunks/01-overview.md:39, chunks/01-overview.md:55).
- **Temporal (TypeScript SDK):** workflow/activity model with strong exactly-once and history semantics for long sagas; Trigger.dev trades workflow DSL rigor for familiar single-file `task({ id, run })` authoring, cron/schedule primitives, and built-in dashboard trace/streaming aimed at AI and media workloads over multi-service orchestration.
- **AWS Step Functions + Lambda / Vercel Cron:** managed state machines and scheduled functions with per-step timeouts and vendor lock-in; Trigger.dev positions directly against Lambda/Vercel timeouts by offering no-timeout execution, checkpointed resume, and atomic versioning, at the cost of operating (or renting) the webapp/supervisor/ClickHouse/Redis stack (chunks/01-overview.md:35, chunks/01-overview.md:65).
- **BullMQ / Graphile Worker (incl. legacy MarQS):** Redis/Postgres job queues embedded in the app; Trigger.dev builds on the same primitives (`@trigger.dev/redis-worker` with fair-queue DRR/round-robin/weighted schedulers, `RunQueue`/`BatchQueue`) but adds deployment, environments, concurrency governance, idempotency residency, OTel ingestion, and a hosted dashboard, which plain queues leave to the operator (packages/redis-worker/CLAUDE.md:3-9). V1 MarQS/Graphile is removed; everything serves engine V2 (chunks/10-apps.md:12164).

Positioning sentence: Trigger.dev sits between developer-ergonomic job helpers and heavyweight workflow engines — it keeps authoring as ordinary TypeScript tasks while absorbing durable execution, scaling, and observability that teams would otherwise assemble from queues, containers, cron, and tracing systems.

## Appendix: Selected Code Snippets

1. Task definition with retry (rules/4.0.0/basic-tasks.md:7-35):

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

2. Core public-surface barrel (packages/core/src/v3/index.ts:1-24):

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

3. CLI config resolution signature (packages/cli-v3/src/config.ts:33-47):

```ts
export type ResolveConfigOptions = {
  cwd?: string;
  overrides?: Partial<TriggerConfig>;
  configFile?: string;
  warn?: boolean;
};
export async function loadConfig({ cwd = process.cwd(), overrides, configFile, warn = true }: ResolveConfigOptions = {}): Promise<LoadedConfig>
```

4. RunEngine singleton wiring (chunks/10-apps.md:282785-283060, apps/webapp/app/v3/runEngine.server.ts):

```ts
export const engine = singleton("RunEngine", createRunEngine);
function createRunEngine() {
  const engine = new RunEngine({ prisma, readOnlyPrisma: $replica, store: runStore, controlPlaneResolver: runEngineControlPlaneResolver, /* ... */ });
}
```
