[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# internal-packages
**In one sentence:** `internal-packages/` is the set of private shared libraries — run lifecycle, persistence, analytics, auth, and platform services — that back the public `packages/` SDKs and the deployed `apps/`.
## Key points
- `billing` (`@trigger.dev/billing`) and `sso` (`@trigger.dev/sso`) are lazy plugin loaders with an OSS fallback: `LazyController` imports `@triggerdotdev/plugins/billing` (internal-packages/billing/src/index.ts:95) and `@triggerdotdev/plugins/sso` (internal-packages/sso/src/index.ts:671), and `forceFallback` skips the importer entirely (internal-packages/billing/src/loader.test.ts:325).
- `run-engine` (`@internal/run-engine`) owns ALL new run-lifecycle logic via the `RunEngine` class (`src/engine/index.ts`) orchestrating Batch, Checkpoint, Debounce, DelayedRun, Dequeue, Enqueue, ExecutionSnapshot, PendingVersion, RunAttempt, TTL, and Waitpoint systems (internal-packages/run-engine/CLAUDE.md:27).
- `run-store` (`@internal/run-store`) persists run snapshots across Postgres (`PostgresRunStore`), Redis (`redisSnapshotStore`), and the run-ops DB (`runOpsStore`), re-exported from a single index (internal-packages/run-store/src/index.ts:1).
- `clickhouse` (`@internal/clickhouse`) stores time-series analytics (task runs, events, metrics, LLM usage, queue metrics, sessions, webhooks, errors) behind goose SQL migrations in `schema/` and a typed client (`ClickhouseClient` / `NoopClient`) (internal-packages/clickhouse/src/index.ts:3).
- `database` (`@trigger.dev/database`) re-exports generated Prisma plus `boundedIn`, `infraError`, `infraRetry`, and `transaction` helpers (internal-packages/database/src/index.ts:1), while `run-ops-database` exposes only `PrismaClient as RunOpsPrismaClient` to avoid a class-name clash (internal-packages/run-ops-database/src/index.ts:3).
- `cache` (`@internal/cache`) wraps `@unkey/cache` with Redis (`RedisCacheStore`), `MemoryStore`, and an O(1) `LRUMemoryStore` keyed as `${namespace}::${key}` with lazy `staleUntil` expiry (internal-packages/cache/src/stores/lruMemory.ts:53).
- `webhook-engine` / `schedule-engine` encapsulate delivery (`WebhookEngine`, `parseFilter`, `signWithVerifierConfig`, `verify`) (internal-packages/webhook-engine/src/index.ts:1) and scheduling (`ScheduleEngine`, `calculateNextNominalTimestamp`, schedule-window helpers) (internal-packages/schedule-engine/src/index.ts:1); `tsql` (TriggerSQL, derived from HogQL) compiles a tenant-safe DSL to ClickHouse SQL (internal-packages/tsql/README.md:3).
---
## billing and sso (plugin loaders with fallback)
Both packages follow the same pattern: a `BillingCreateOptions` / `SsoCreateOptions` object with `forceFallback?`, `importer?`, and `database?` fields (internal-packages/billing/src/index.ts:89) (internal-packages/sso/src/index.ts:642), a `LazyController implements BillingController|SsoController`, and a fallback controller for OSS deployments.

```ts
export type BillingCreateOptions = {
  forceFallback?: boolean;
  importer?: (moduleName: string) => Promise<{ default: BillingPlugin }>;
  database?: PluginDatabaseConfig;
}; // internal-packages/billing/src/index.ts:89
const MODULE_NAME = "@triggerdotdev/plugins/billing"; // internal-packages/billing/src/index.ts:95
```

```ts
export class BillingFallback {
  create(): BillingController {
    return new BillingFallbackController();
  } // internal-packages/billing/src/fallback.ts:45
}
getCustomer(_organizationId: string) { return okAsync(null); } // internal-packages/billing/src/fallback.ts:56
provisionCustomer() { return errAsync("feature_disabled"); } // internal-packages/billing/src/fallback.ts:60
```

| Option | Meaning (billing, internal-packages/billing/src/index.ts:89) |
|---|---|
| `forceFallback` | skip the importer, use `BillingFallback` (also tested at internal-packages/billing/src/loader.test.ts:325) |
| `importer` | injectable `(m: string) => import(m)`; default uses `/* @vite-ignore */` dynamic import (internal-packages/billing/src/index.ts:115) |
| `database` | `PluginDatabaseConfig` passed to `plugin.create({ database })` (internal-packages/billing/src/loader.test.ts:262) |

Loader behavior: on `ERR_MODULE_NOT_FOUND`/`MODULE_NOT_FOUND` whose message contains the module name it quietly uses the fallback (OSS case, gated log via `BILLING_LOG_FALLBACK=1|true`) (internal-packages/billing/src/index.ts:138); any other load/init failure logs via `console.error` and still falls back (internal-packages/billing/src/index.ts:131). `SSO` mirrors this with `moduleName = "@triggerdotdev/plugins/sso"` and `SSO_LOG_FALLBACK=1` gating (internal-packages/sso/src/index.ts:671).

## rbac (roles, bearer auth, user-actor tokens)
`@trigger.dev/rbac` (internal-packages/rbac/src/index.ts:1) layers a host-side `LazyController` over `RoleBaseAccessFallback` plus an optional `RoleBasedAccessControlPlugin`, re-exporting bearer, ability, and user-actor helpers:

```ts
export { CAPLESS_USER_ACTOR_SCOPES } from "./fallback.js"; // internal-packages/rbac/src/index.ts:474
export type HostBearerAuthResult = BearerAuthResult & { resolution: BearerResolution }; // internal-packages/rbac/src/index.ts:498
export type RbacPrismaInput = PrismaClient | { primary: PrismaClient; replica: PrismaClient }; // internal-packages/rbac/src/index.ts:520
```

| Export | Source |
|---|---|
| `buildJwtAbility`, `scopesWithinAbility` | `./ability.js` (internal-packages/rbac/src/index.ts:504) |
| `FULL_ACCESS_PRESET_ID`, `scopesGrantFullAccess` | `@trigger.dev/plugins` (internal-packages/rbac/src/index.ts:505) |
| `isUserActorToken`, `signUserActorToken`, `verifyUserActorToken`, `USER_ACTOR_TOKEN_PREFIX` | `@trigger.dev/plugins` (internal-packages/rbac/src/index.ts:509) |
| `RbacCreateOptions.forceFallback`, `userActorSecret` | (internal-packages/rbac/src/index.ts:522) |

## cache and redis
`@internal/cache` (internal-packages/cache/package.json:2) re-exports `createCache`, `Namespace`, `UnkeyCache`, `CacheError`, `Ok/Err`, plus three stores (internal-packages/cache/src/index.ts:1):

```ts
export { RedisCacheStore } from "./stores/redis.js";
export { createMemoryStore, type MemoryStore } from "./stores/memory.js";
export { LRUMemoryStore, createLRUMemoryStore, type LRUMemoryStoreConfig } from "./stores/lruMemory.js";
```

| Store | Constructor / config |
|---|---|
| `RedisCacheStore` | `{ connection: RedisOptions; name?: string; useModernCacheKeyBuilder?: boolean }` (internal-packages/cache/src/stores/redis.ts:980); key is `[namespace, key].join("::")`, or `":"` when `useModernCacheKeyBuilder` (internal-packages/cache/src/stores/redis.ts:1000); `set` uses `"PXAT", entry.staleUntil` with superjson (internal-packages/cache/src/stores/redis.ts:1052) |
| `createMemoryStore(maxItems, frequency = 0.01)` | wraps `@unkey/cache` `MemoryStore` with `unstableEvictOnSet: { frequency, maxItems }` (internal-packages/cache/src/stores/memory.ts:960) |
| `LRUMemoryStore({ max, name = "lru-memory" })` / `createLRUMemoryStore(maxItems, name?)` | hard `max`, `ttlAutopurge: false`, `allowStale: true`, per-item TTL from `staleUntil - Date.now()` (internal-packages/cache/src/stores/lruMemory.ts:823); key `${namespace}::${key}` (internal-packages/cache/src/stores/lruMemory.ts:838); `get` deletes entries past `staleUntil` (internal-packages/cache/src/stores/lruMemory.ts:856) |

`@internal/redis` (internal-packages/redis/package.json:2) re-exports ioredis and adds `createRedisClient(options, handlers?)` with `retryStrategy: min(times*50, 1000)`, `maxRetriesPerRequest: 20` (5 under VITEST, 50 under GITHUB_ACTIONS), and `reconnectOnError: defaultReconnectOnError` mapping `READONLY|LOADING|UNBLOCKED` to reconnect-and-retry (`2`) (internal-packages/redis/src/index.ts:185).

## clickhouse (analytics store)
Per `CLAUDE.md`, `@internal/clickhouse` is the ClickHouse client for task-run analytics, event streams, and performance metrics, separate from PostgreSQL for high-volume writes (internal-packages/clickhouse/CLAUDE.md:1186). Migration rules are load-bearing: number new goose files `max+1` and keep DDL idempotent (`IF [NOT] EXISTS`) (internal-packages/clickhouse/CLAUDE.md:1137). Naming: `raw_` inputs, `_v1/_v2` versions, `_mv_v1` materialized views, `_per_day/_per_month` aggregates (internal-packages/clickhouse/CLAUDE.md:1175).

```ts
import { ClickhouseClient } from "./client/client.js";
import { NoopClient } from "./client/noop.js"; // internal-packages/clickhouse/src/index.ts:6012
export { msToClickHouseInterval } from "./intervals.js"; // internal-packages/clickhouse/src/index.ts:6092
```

| Area | Entry points (internal-packages/clickhouse/src/index.ts:6015) |
|---|---|
| task runs | `insertTaskRunsCompactArrays`, `getTaskRunsQueryBuilder`, `getTaskActivityQueryBuilder`, `getCurrentRunningStats`, `getTaskRunTagsQueryBuilder` |
| task events | `insertTaskEvents`, `insertTaskEventsV2`, `getTraceSummaryQueryBuilder[V2]`, `getTraceChunkQueryBuilder[V2]`, `getLogsSearchListQueryBuilder` |
| search | `insertTaskEventsSearchV2`, `projectTaskEventsSearchV2Window` |
| metrics | `insertMetrics`, `insertLlmMetrics`, `insertQueueMetricsRaw`, `getQueueRanking`, `getConcurrencyKeyRanking` |
| sessions/webhooks/errors | `insertSessionsCompactArrays`, `insertWebhookDeliveriesCompactArrays`, `insertWebhookEndpointsCompactArrays`, `getErrorGroups`, `getErrorOccurrencesListQueryBuilder` |
| LLM aggregates | `getGlobalModelMetrics`, `getGlobalModelComparison`, `getPopularModels` |

Schema highlights: `trigger_dev` database (internal-packages/clickhouse/schema/001_create_databases.sql:1328); `task_runs_v1` (`ReplacingMergeTree(_version, _is_deleted)`, `PARTITION BY toYYYYMM(created_at)`, tokenbf tag index) (internal-packages/clickhouse/schema/003_create_task_runs_v1.sql:1420); `task_runs_v2` re-sorts to `(organization_id, project_id, environment_id, created_at, run_id)` (internal-packages/clickhouse/schema/004_create_task_runs_v2.sql:1533); later alters add `concurrency_key`, `worker_queue`, `trigger_source`/`warm_start`, `region`, `plan_type` (internal-packages/clickhouse/schema/005_add_task_runs_v2_concurrency_bulkactions.sql:1561) (internal-packages/clickhouse/schema/006_add_task_runs_v2_workerqueue.sql:1578) (internal-packages/clickhouse/schema/028_add_trigger_source_and_warm_start_to_task_runs_v2.sql:2507).

## tsql (TriggerSQL)
`TriggerSQL is a DSL that is safely converted into ClickHouse SQL queries with protection against SQL injection and it's tenant-safe` (internal-packages/tsql/README.md:3); derived from PostHog HogQL (internal-packages/tsql/README.md:812), grammar in `src/grammar/*.g4`, rebuilt with `pnpm run grammar:build` (internal-packages/tsql/README.md:822). Entry parses via ANTLR (`TSQLLexer`, `TSQLParser`, `TSQLErrorListener` reporting `Syntax error at line ${line}:${charPositionInLine}`) then prints with `printToClickHouse` under `createPrinterContext` / `createSchemaRegistry` (internal-packages/tsql/src/index.ts:158).

## database and run-ops-database
`@trigger.dev/database` (internal-packages/database/package.json:2) exports generated Prisma plus `boundedIn`, `infraError`, `infraRetry`, `transaction` (internal-packages/database/src/index.ts:49855); `isInfrastructureError` treats `P1001/P1002/P1008/P1017`, init/panic errors, and `ECONNRESET`-style connectivity signals as infra errors, while `P2025`/`P2002` are not (internal-packages/database/src/infraError.test.ts:49877). `run-ops-database` holds the run-graph schema on its own migration history with a `schemaParity` test enforcing double-authoring against the control-plane schema (`RUN_OPS_ONLY_MODELS = CompletedWaitpoint, WaitpointRunConnection`) (internal-packages/run-ops-database/src/schemaParity.test.ts:12470).

## run-engine (run lifecycle)
`The RunEngine process runs from triggering, to executing, retrying, and completing them`, owning run creation/completion, queue + concurrency, heartbeats, and checkpoints (internal-packages/run-engine/README.md:72772). Systems listed in `CLAUDE.md` (internal-packages/run-engine/CLAUDE.md:72729): `BatchSystem` (DRR), `CheckpointSystem`, `DebounceSystem`, `DelayedRunSystem`, `DequeueSystem`, `EnqueueSystem`, `ExecutionSnapshotSystem`, `PendingVersionSystem`, `RunAttemptSystem` (retries/heartbeats), `TTLSystem`, `WaitpointSystem`; queue/locking via Redis-backed `RunQueue`, `BatchQueue`, `RunLocker` (internal-packages/run-engine/CLAUDE.md:72744); event-driven via EventBus with OTel tracer/meter and `readOnlyPrisma` replica support (internal-packages/run-engine/CLAUDE.md:72750).

```ts
export { RunEngine } from "./engine/index.js"; // internal-packages/run-engine/src/index.ts:113286
export { BatchQueue, BatchCompletionTracker } from "./batch-queue/index.js"; // internal-packages/run-engine/src/index.ts:113331
export { WaitpointStoreCoordinator, WaitpointFanoutWorker } from "./engine/waitpointCoordinator/..."; // internal-packages/run-engine/src/index.ts:113347
export { FANOUT_PARTITION_COUNT } from "./engine/waitpointCoordinator/keys.js"; // internal-packages/run-engine/src/index.ts:113397
```

## run-store (snapshot persistence)
`@internal/run-store` (internal-packages/run-store/src/index.ts:131752) re-exports `types`, `PostgresRunStore`, `runOpsStore`, `readReplicaClient`, `redisSnapshotStore`, `snapshotKeys`, `pendingIndex`, `pendingRecoveryWorker`, `delegatingRunStore`, and snapshot-residency/task-run-execution modules — Postgres + Redis + run-ops triple persistence with `PendingIndex`/`PendingRecoveryWorker` recovery over Redis streams (`pendingStreamKey`, `RECOVERY_CONSUMER_GROUP`) (internal-packages/run-store/src/pendingIndex.autoclaimCursor.test.ts:131771).

## schedule-engine and webhook-engine
`@internal/schedule-engine encapsulates all scheduling logic … clean API boundary` with centralized management, Redis distributed scheduling (thundering-herd windows), e.g. `new ScheduleEngine({ prisma, redis, distributionWindow: { seconds: 30 } })`, `registerNextTaskScheduleInstance`, `upsertTaskSchedule` (internal-packages/schedule-engine/README.md:156869); index exports `ScheduleEngine`, `calculateNextNominalTimestamp`, and `scheduleTiming` helpers (`MAX_SCHEDULE_PHASE`, `parseScheduleWindow`, `resolveScheduleWindowMs`, `validateScheduleWindow`) (internal-packages/schedule-engine/src/index.ts:158450).

```ts
export { bootstrapPartitions } from "./engine/partitions.js";
export { WebhookEngine } from "./engine/index.js";
export { parseFilter, FilterParseError } from "./engine/filter/index.js";
export { signWithVerifierConfig } from "./engine/signing/index.js";
export { verify } from "./engine/verification.js"; // internal-packages/webhook-engine/src/index.ts:182460
```
Webhook engine types: `WebhookEngineOptions`, `TriggerWebhookTaskParams`, `IngestInput/IngestResult`, `ReplayResult`, `WebhookWaitpointPorts` (internal-packages/webhook-engine/src/index.ts:182470).

## compute, replication, metrics-pipeline
`@internal/compute` exports `ComputeClient`, `ComputeClientError`, `stripImageDigest`, and zod schemas for machines/templates/instances/snapshots (`MachineConfigSchema`, `TemplateCreateRequestSchema`, `InstanceCreateRequestSchema`, `SnapshotRestoreRequestSchema`, `SnapshotCallbackPayloadSchema` discriminated on `status: completed|failed`) (internal-packages/compute/src/index.ts:10718). `replication` exposes `client`, `errors`, and `pgoutput` logical-decoding types (`PgoutputOptions { protoVersion: 1|2; publicationNames }`, `PgoutputMessage = begin|commit|insert|update|delete|...`) (internal-packages/replication/src/index.ts:72175). `metrics-pipeline` exposes `CachedRedisFlag/Number/Value`, `MetricsStreamEmitter/Consumer` (`probeShardStates`), Lua gauge builder (`createMetricsGaugeComputeLua` with `GaugeComputeLuaParams.enabledArg/queued/queueLimit/...`), and stream keys (`streamKey`, `shardFor`, `fnv1a32`, `dedupTokenFromEntryIds`) (internal-packages/metrics-pipeline/src/index.ts:58065).

## dashboard-agent family
`@internal/dashboard-agent` is the in-dashboard agent; webapp imports must stay `type`-only (internal-packages/dashboard-agent/src/index.ts:14458). `@internal/dashboard-agent-contracts` (zod-only) holds shared message-id prefixes (`wake:`, `investigate:`, `investigation-settlement:`, `:settled`) and helpers (`wakeMessageId`, `investigateMessageId`, `settledMessageId`) (internal-packages/dashboard-agent-contracts/src/agent-records.ts:26373). `@internal/dashboard-agent-db` is the isolated Drizzle/postgres-js conversation store in schema `trigger_dashboard_agent` (cloud: `DASHBOARD_AGENT_DATABASE_URL` pooled + `DASHBOARD_AGENT_DIRECT_URL` for migrations; OSS: main `DATABASE_URL`), foreign-key-free, with tables `chats`, `chat_messages` (ordered by `position` from `next_message_position`), `chat_sessions`, `chat_turn_evals` (internal-packages/dashboard-agent-db/README.md:29621).

## emails, llm-model-catalog, otlp-importer, observability-map, sso-adjacent infra
`emails` builds React-email templates behind `DeliverEmailSchema` (discriminated on `email`: `magic_link`, invite, confirm-email-change, run/attempt failure, error-group, watch, deployment success/failure, mfa enabled/disabled, bulk-action-complete) plus `to` (internal-packages/emails/src/index.tsx:52933), sent via `constructMailTransport` (`MailTransport`) (internal-packages/emails/src/index.tsx:52923). `llm-model-catalog` exports `ModelPricingRegistry`, `seedLlmPricing`, `syncLlmCatalog`, `defaultModelPrices`, `modelCatalog` (internal-packages/llm-model-catalog/src/index.ts:55029). `otlp-importer` ingests OTLP trace/log/metric protobufs (`ExportTraceServiceRequest`, `ResourceSpans`, `LogRecord`, `ResourceMetrics`, …) (internal-packages/otlp-importer/src/index.ts:68737); setup needs `protoc` plus the `protos` submodule pinned to `c451441d...` (internal-packages/otlp-importer/README.md:65936). `observability-map` scores every Remix `loader`/`action` under `apps/webapp/app/routes` (427 entry points, score 19/100; only 11 of 412 name tenant identity on failure paths), run via `pnpm --filter @internal/observability-map run map [--json] [route]`, report-only sticky PR comments (internal-packages/observability-map/README.md:58639). `tracing` re-exports OTel API (`trace`, `metrics`, `context`, `propagation`, `SpanKind`, `ValueType`) with `getTracer`/`getMeter`/`startSpan` helpers (internal-packages/tracing/src/index.ts:164582); `testcontainers` provides `containerTest`/`redisTest`/`postgresTest` harnesses (used at internal-packages/schedule-engine/test/scheduleEngine.test.ts:158486); `webhook-sources` ships a provider registry with picker-safe `sampleManifest()` (metadata only) and `getSample(provider, eventType)` (bodies on selection) (internal-packages/webhook-sources/src/index.ts:192257).

## Truncated files in the chunk (contents cut, not guessed)
The chunk truncates long file bodies with `... (truncated, N more characters)`. 274 markers total; affected files whose full contents were NOT available include, inter alia: `cache/src/stores/lruMemory.test.ts`, `clickhouse/src/client/client.ts`, `clickhouse/src/client/tsql.ts`, `clickhouse/src/errors.ts`, `clickhouse/src/index.ts`, `clickhouse/src/taskEvents.ts`, `clickhouse/src/taskRuns.ts`, `clickhouse/src/tsql.test.ts`, `dashboard-agent/GUIDEBOOK.md`, `dashboard-agent/src/agent-runtime.ts`, `dashboard-agent/src/dashboard-agent.ts`, `dashboard-agent/src/tool-api.ts`, `dashboard-agent/src/tool-schemas.ts`, `dashboard-agent/src/watch-actions.ts`, `dashboard-agent-contracts/src/blocks.ts`, `dashboard-agent-contracts/src/watch.ts`, `dashboard-agent-db/src/queries.ts`, `database/prisma/schema.prisma`, `llm-model-catalog/src/model-catalog.json`, `observability-map/src/scan.ts`, `run-engine/src/engine/index.ts`, `run-engine/src/engine/systems/*`, `run-store/src/PostgresRunStore.ts`, `run-store/src/runOpsStore.ts`, `run-store/src/redisSnapshotStore.ts`, `tsql/src/query/printer.ts`, `webhook-engine/src/engine/index.ts`, and `webhook-sources/catalog/providers.json` (full marker list verified by scanning the chunk for `(truncated,`).

**Covers:** `internal-packages/billing`, `internal-packages/cache`, `internal-packages/clickhouse` (+ `schema/`), `internal-packages/compute`, `internal-packages/dashboard-agent`, `internal-packages/dashboard-agent-contracts`, `internal-packages/dashboard-agent-db`, `internal-packages/database`, `internal-packages/emails`, `internal-packages/llm-model-catalog`, `internal-packages/metrics-pipeline`, `internal-packages/observability-map`, `internal-packages/otlp-importer`, `internal-packages/rbac`, `internal-packages/redis`, `internal-packages/replication`, `internal-packages/run-engine`, `internal-packages/run-ops-database`, `internal-packages/run-store`, `internal-packages/schedule-engine`, `internal-packages/sdk-compat-tests`, `internal-packages/sso`, `internal-packages/testcontainers`, `internal-packages/tracing`, `internal-packages/tsql`, `internal-packages/webhook-engine`, `internal-packages/webhook-sources`
