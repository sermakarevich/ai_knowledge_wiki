> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# apps
**In one sentence:** `apps/` holds the two deployed runtime apps — `supervisor` (the Node.js agent that dequeues work and runs task containers on Docker/Kubernetes/compute) and `webapp` (the Remix + Express API, dashboard, and run-orchestration engine).
## Key points
- `apps/supervisor` is a Node.js app that manages task execution containers: it receives work from the platform, starts Docker/Kubernetes containers, monitors execution, and reports results (`chunks/10-apps.md:61`).
- `SupervisorSession` manages the dequeue loop with EWMA-based dynamic scaling, `WorkloadManager` abstracts Docker vs Kubernetes execution, and `ResourceMonitor` tracks CPU/memory during execution (`chunks/10-apps.md:73-76`).
- The supervisor talks to the platform via Socket.io and HTTP and receives task assignments through the dequeue protocol from the webapp (`chunks/10-apps.md:78`).
- Dequeue backpressure is a fail-open gate: a `BackpressureMonitor` reads a verdict (`{ engaged, ts? }`) from a signal source on a refresh tick and skips dequeues / freezes scale-up while engaged, releasing past `maxVerdictAgeMs` or on explicit `null` (`chunks/10-apps.md:730-744`, `chunks/10-apps.md:825-859`).
- `apps/webapp` is a Remix 2.17.4 app serving as the main API, dashboard, and orchestration engine, fronted by an Express server (`server.ts`) (`chunks/10-apps.md:12094-12096`).
- The webapp integrates `@internal/run-engine` via a `RunEngine` singleton (`app/v3/runEngine.server.ts`) whose services in `app/v3/services/` and `app/runEngine/` perform all run-lifecycle operations, with new code targeting engine V2 (`chunks/10-apps.md:12150-12154`, `chunks/10-apps.md:282785-283010`).
- Triggering is the highest-throughput path (`triggerTask.server.ts` / `batchTriggerV3.server.ts`) and follows a two-stage resolution pattern: TTL only at trigger time, full task defaults (retry, machine, maxDuration) at dequeue time (`chunks/10-apps.md:12166-12173`).
- Background execution uses `@trigger.dev/redis-worker` (`commonWorker`, `alertsWorker`, `batchTriggerWorker`) and realtime uses Socket.io plus Electric SQL dashboard sync (`chunks/10-apps.md:12156-12162`).
---
## supervisor — task execution agent
`apps/supervisor/CLAUDE.md` defines the component verbatim (`chunks/10-apps.md:59-79`):
```
Node.js app that manages task execution containers. Receives work from the platform, starts Docker/Kubernetes containers, monitors execution, and reports results.
```
Key directories (`chunks/10-apps.md:63-69`): `src/services/`, `src/workloadManager/`, `src/workloadServer/`, `src/clients/`, `src/env.ts`.

Runtime: `package.json` name `supervisor`, `type: module`, `main: dist/index.js`, scripts `build: tsc`, `dev: varlock run --inject vars -- tsx --watch src/index.ts`, `start: node dist/index.js`, `test:run: vitest --no-file-parallelism --run` (`chunks/10-apps.md:253-269`). Deps include `@internal/compute`, `@trigger.dev/core`, `dockerode`, `@kubernetes/client-node`, `ioredis`, `p-limit`, `prom-client`, `socket.io`, `std-env`, `zod` (`chunks/10-apps.md:270-282`). Pinned runtime is Node `v24.18.0` with a multi-stage `Containerfile` (prune via turbo, pnpm fetch/install, `pnpm run generate`, `pnpm run --filter supervisor... build`, `pnpm deploy --filter=supervisor --prod`) exposing port `8000` and starting via `dumb-init pnpm run --filter supervisor start` (`chunks/10-apps.md:50-54`, `chunks/10-apps.md:84-139`).

Dev setup joins a worker group: `POST $api_url/admin/api/v1/workers -d '{"name": "$wg_name"}'` returns a `token` for new groups only, then `TRIGGER_WORKER_TOKEN=tr_wgt_...` in `.env` and `pnpm dev`; deploy with `pnpm exec trigger deploy --self-hosted` (`chunks/10-apps.md:147-189`).

## supervisor config (`env.ts`, `.env.schema`)
Required identity/plumbing (`chunks/10-apps.md:27-38`, `chunks/10-apps.md:2030-2043`):
| Variable | Meaning |
|---|---|
| `TRIGGER_WORKER_TOKEN` | Token of the worker group to connect to (required) |
| `MANAGED_WORKER_SECRET` | Managed-worker secret (required) |
| `TRIGGER_API_URL` | Platform API URL, defaults to `${APP_ORIGIN}` |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | OTLP endpoint, defaults to `${APP_ORIGIN}/otel` |
| `TRIGGER_DEQUEUE_INTERVAL_MS` | Dequeue tick, default `1000` in schema / `250` in `env.ts` with idle `1000` |
| `SUPERVISOR_TELNET_LOGS_PORT` | Optional local TCP log stream port |

Dequeue scaling knobs (`chunks/10-apps.md:2084-2094`): `TRIGGER_DEQUEUE_MIN_CONSUMER_COUNT` (default `1`), `TRIGGER_DEQUEUE_MAX_CONSUMER_COUNT` (default `10`), `TRIGGER_DEQUEUE_SCALING_STRATEGY` (`none` \| `smooth` \| `aggressive`, default `none`), up/down cooldowns (`5000`/`30000` ms), `TRIGGER_DEQUEUE_SCALING_TARGET_RATIO` (`1.0`), `TRIGGER_DEQUEUE_SCALING_EWMA_ALPHA` (`0.3`), `BATCH_WINDOW_MS` (`1000`), `DAMPING_FACTOR` (`0.7`). Queue selection is either legacy `TRIGGER_WORKER_QUEUE_CLASS` (`default` \| `scheduled`) or a JSON array `TRIGGER_WORKER_QUEUE_SUBSCRIPTIONS` (mutually exclusive), validated in `env.test.ts` (`chunks/10-apps.md:2064-2083`, `chunks/10-apps.md:1847-1943`).

Backpressure flags, all off/dry-run by default (`chunks/10-apps.md:2096-2141`): `TRIGGER_DEQUEUE_BACKPRESSURE_ENABLED` (default `false`), `..._DRY_RUN` (default `true`), `..._REDIS_KEY` (`engine:dequeue:backpressure`), `..._REFRESH_MS` (`1000`), `..._RAMP_MS` (`30000`), `..._MAX_VERDICT_AGE_MS` (`120000`), optional `..._REDIS_HOST/PORT/USERNAME/PASSWORD/TLS_DISABLED`, plus the pod-count variant `..._POD_COUNT_ENABLED`/`..._DRY_RUN`/`..._ENGAGE` (`10000`)/`..._RELEASE` (`5000`)/`..._REFRESH_MS` (`5000`)/`..._SCRAPE_TIMEOUT_MS` (`10000`).

Backend selection (`chunks/10-apps.md:3024-3115`): `COMPUTE_GATEWAY_URL` set → `ComputeWorkloadManager` (backend `compute`); else Kubernetes + `KUBERNETES_RUN_CRD_ENABLED` → `RunCrdWorkloadManager` (backend `run-crd`); else Kubernetes → `KubernetesWorkloadManager`; else `DockerWorkloadManager`. Other env groups: workload API (`TRIGGER_WORKLOAD_API_ENABLED/PROTOCOL/DOMAIN/HOST_INTERNAL/PORT_INTERNAL/PORT_EXTERNAL`), runner (`RUNNER_HEARTBEAT_INTERVAL_SECONDS`, `RUNNER_SNAPSHOT_POLL_INTERVAL_SECONDS`, `RUNNER_ADDITIONAL_ENV_VARS`, `RUNNER_PRETTY_LOGS`), Docker registry/network (`DOCKER_REGISTRY_*`, `DOCKER_RUNNER_NETWORKS` default `host`, `DOCKER_AUTOREMOVE_EXITED_CONTAINERS`, `DOCKER_ENFORCE_MACHINE_PRESETS`), compute snapshots (`COMPUTE_SNAPSHOTS_ENABLED`, `COMPUTE_SNAPSHOT_DELAY_MS` default `5000`, `COMPUTE_SNAPSHOT_DISPATCH_LIMIT` default `10`), Kubernetes placement (`KUBERNETES_RUNNER_RUNTIME` `container` \| `microvm`, poll/restore timeouts, tolerations, node selectors, org placement overrides) (`chunks/10-apps.md:2045-2227`).

Env parsing helpers in `envUtil.ts` (`chunks/10-apps.md:2577-2844`): `BoolEnv` accepts `"true"`/`"1"` (case/whitespace-insensitive); `AdditionalEnvVars` parses CSV `FOO=bar,BAZ=qux`; `NodeLabelValue` trims and enforces Kubernetes label-value rules; `Tolerations` parses `key=value:effect` / `key:effect` with effects `NoSchedule`/`NoExecute`/`PreferNoSchedule`; `OrgPlacementOverrides` parses JSON `{"<orgId>": {"nodeSelector": {...}, "tolerations": "<csv>"}}`.

## supervisor backpressure (`src/backpressure/`)
`BackpressureMonitor` options (verbatim names, `chunks/10-apps.md:746-772`): `enabled`, `source`, `refreshIntervalMs` (default `1000`), `maxVerdictAgeMs`, `rampMs`, `random`, `dryRun`, `logger`, `metrics`. Hot-path reads (`isEngaged()`, `shouldSkipDequeue()`) are synchronous and perform no I/O; refreshes run on the interval tick with an in-flight guard so hung reads cannot stack (`chunks/10-apps.md:788-818`, `chunks/10-apps.md:844-878`). Failure semantics: thrown read errors hold the previous verdict until `maxVerdictAgeMs`, explicit `null` means "no pressure" and releases immediately, engaged verdicts without a fresh `ts` fail open when staleness is enforced, and a post-release ramp skips a linearly-decaying fraction (`1 - elapsed/rampMs`) of dequeues (`chunks/10-apps.md:880-923`). Prometheus metrics (`chunks/10-apps.md:294-335`): `<prefix>_engaged` gauge, `<prefix>_dry_run` gauge, `<prefix>_skipped_dequeues_total{ dry_run }` counter, `<prefix>_read_failures_total` counter.

Signal sources: `K8sPodCountSignalSource({ fetchPodCount, engageThreshold, releaseThreshold, reportPodCount? })` with hysteresis (engage at `count >= engageThreshold`, release only at `count < releaseThreshold`) (`chunks/10-apps.md:1029-1056`); `RedisBackpressureSignalSource(redis, key)` reads a Redis key written by the cluster aggregator, zod-validating `{ engaged: boolean, ts?: number }` and returning `null` (fail-open) for absent/malformed/wrong-shape values (`chunks/10-apps.md:1136-1166`). Pod counts come from a single `limit=1` namespaced pod list using `remainingItemCount` as an estimate (no selectors, no cached `resourceVersion`, quorum read), with `podCountFromList` throwing on truncated-without-count and `withTimeout` bounding hung requests (`chunks/10-apps.md:1236-1323`).

## supervisor clients (`src/clients/`)
`createK8sApi()` builds CoreV1/BatchV1/AppsV1/CustomObjects clients plus `makeInformer`, loading kubeconfig from cluster (`KUBERNETES_PORT` set) or default local file (`chunks/10-apps.md:1181-1232`). `ReconnectingInformer` wraps a `ListWatch` with capped-backoff reconnect (`MAX_RECONNECT_BACKOFF_MS 30000`), a stall check (quiet longer than `watchTimeout + 30000` ms reconnects), and 410/relist handling (`chunks/10-apps.md:1509-1740`). `resolveResponseSchema` returns precompiled (`z.compile`) schemas for the nine worker-API bodies (`WorkerApiConnectResponseBody`, `...Dequeue...`, `...Heartbeat...`, `...RunAttemptComplete...`, `...RunHeartbeat...`, `...RunLatestSnapshot...`, `...RunSnapshotsSince...`, `...SuspendRun...`, `...ContinueRunExecution...`), falling back to the raw schema for unfamiliar inputs (`chunks/10-apps.md:1800-1818`).

## supervisor workload managers (`src/workloadManager/`)
Common contract (`chunks/10-apps.md:11113-11175`):
```ts
export interface WorkloadManagerOptions {
  workloadApiProtocol: "http" | "https";
  workloadApiDomain?: string;
  workloadApiPort: number;
  warmStartUrl?: string;
  metadataUrl?: string;
  imagePullSecrets?: string[];
  heartbeatIntervalSeconds?: number;
  snapshotPollIntervalSeconds?: number;
  additionalEnvVars?: Record<string, string>;
  dockerAutoremove?: boolean;
  checkpointsEnabled?: boolean;
}
export interface WorkloadManager {
  create: (opts: WorkloadManagerCreateOptions) => Promise<unknown>;
}
```
`WorkloadManagerCreateOptions` carries `image`, `machine: MachinePreset`, `version`, `nextAttemptNumber?`, `dequeuedAt`, `placementTags?`, timing fields (`dequeueResponseMs?`, `pollingIntervalMs?`, `warmStartCheckMs?`), identifiers (`envId`, `envType`, `orgId`, `projectId`, `deploymentFriendlyId`, `deploymentVersion`, `runtime?`, `deploymentToken?`, `runId`, `runFriendlyId`, `snapshotId`, `snapshotFriendlyId`), `traceContext?`, `annotations?`, `hasPrivateLink?` (`chunks/10-apps.md:11113-11175`). Backends: `docker.ts` (308 lines), `kubernetes.ts` (641 lines) + `kubernetesPodSpec.ts`, `compute.ts` (514 lines, gateway + snapshots + tracing + create-retries), `runCrd.ts` (1395 lines, Runner CRD + `RunnerRestoreInformer`, `settleRestoreFailure`), `ecrAuth.ts`, `imageRegistry.ts` (chunk headers `chunks/10-apps.md:8934-11176`).

## supervisor workload server (`src/workloadServer/`) and services
`WorkloadServer` (`index.ts`, 1121 lines) serves the coordinator/workload API over HTTP + Socket.io: heartbeat, attempt start/complete, suspend, snapshots-since/latest, debug logs, snapshot callbacks, checkpoint delete/cancel counters, deployment-token verification (`verifyDeploymentIdHeader`, `workloadTokenEnforced`), and a `legacifyCheckpointType` rewrite (`COMPUTE` → `KUBERNETES`) for pre-CLI-v4.4.4 runners (`chunks/10-apps.md:11176-11290`). Deployment tokens are minted with `mintDeploymentToken` and modes `disabled` \| `log` \| `enforce` (`chunks/10-apps.md:2034-2042`, `chunks/10-apps.md:11929-12027`).

Services (`chunks/10-apps.md:3427-7440`): `computeSnapshotService.ts` (delayed snapshots via `TimerWheel`, `p-limit` dispatch, HMAC callback tokens, suspend recovery every 60s, exactly one of `computeManager`/`runnerSnapshotter`); `dequeueDrain.ts` (shutdown drain tracking in-flight dequeues and handlers, `tracked()` logs handler failures); `failedPodHandler.ts` + `podCleaner.ts` (Kubernetes failed-pod deletion/cleanup); `restoreWatcher.ts` (restore outcome heartbeats/failure reports); `warmStartVerificationService.ts` (post-warm-start probe + cold-start fallback, `TRIGGER_WARM_START_VERIFY_ENABLED/DELAY_MS`); `otlpTraceService.ts`; `timerWheel.ts`; `resourceMonitor.ts` (`DockerResourceMonitor` via `docker.info()`/container inspect, `KubernetesResourceMonitor` via node allocatable minus pod requests, `NoopResourceMonitor` with `Infinity` availability, 5s cache, CPU/memory overrides); `metrics.ts` (shared prom-client `Registry`); `wideEvents/` (baggage, traceparent, emit, middleware, record, state, truncate).

## webapp — Remix API, dashboard, orchestration engine
`apps/webapp/CLAUDE.md` (139 lines, `chunks/10-apps.md:12090-12231`): Remix 2.17.4 + Express `server.ts`; verify with `pnpm run typecheck --filter webapp`, never `build`; local dashboard via `pnpm run dev --filter webapp` and seeded login `local@trigger.dev`; key locations `app/routes/api.v1.tasks.$taskId.trigger.ts`, `app/routes/api.v1.tasks.batch.ts`, `app/routes/otel.v1.logs.ts`, `app/routes/otel.v1.traces.ts`, `app/db.server.ts`, `app/v3/runEngine.server.ts`, `app/v3/services/**/*.server.ts`, `app/v3/presenters/**/*.server.ts`; flat-file route convention (`api.v1.tasks.$taskId.trigger.ts` → `/api/v1/tasks/:taskId/trigger`); abort via `getRequestAbortSignal()` from `app/services/httpAsyncStorage.server.ts` (never `request.signal`); env via `env` from `app/env.server.ts` (never `process.env`); Prisma via `$transaction` helper from `~/db.server` with string isolation levels, and `findFirst` instead of `findUnique`.

Build/dev scripts (`chunks/10-apps.md:12048-12080`): `build: build:remix (remix vite:build) + build:server (esbuild server.ts) + build:otlpworker + build:sentry + upload:sourcemaps`; `dev: NODE_ENV=development PORT=3030 varlock … tsx ./server.ts`; `start: node --max-old-space-size=8192 ./build/server.js`; guards `guard:runops-legacy`, `guard:fk-cascade-index`, `guard:migrations`; seeds `db:seed`, `db:seed:ai-spans`, `db:seed:queue-metrics`, `db:seed:webhooks`. `server.ts` (361 lines, `chunks/10-apps.md:319113`) wires Remix Express handler + compression/morgan + engine.io/Socket.io/ws, cluster mode via `ENABLE_CLUSTER`/`WEB_CONCURRENCY`/`CLUSTER_WORKERS`, and `HTTP_KEEPALIVE_TIMEOUT_MS` default `65s` to outlive LB idle timeouts.

## webapp routes (`app/routes/`, 618 files)
Public API families visible in the file list: `api.v1.artifacts`, `api.v1.auth.*` (jwt, public-tokens, user-actor-token), `api.v1.authorization-code`, `api.v1.batches.*`, `api.v1.bulk-actions.*`, `api.v1.concurrency-limits.*`, `api.v1.dashboard-agent.*` (alerts, eval-policy, feedback, queues grounding, run trace, watches), `api.v1.deployments.*` (artifact-url, background-workers, build-env-vars), plus task trigger/batch, OTEL log/trace ingestion, and dashboard routes under `orgs/{orgSlug}/projects/{projectSlug}/env/{envSlug}/{section}` (route headers sampled `chunks/10-apps.md:12248-12748`ff; dashboard URL pattern `chunks/10-apps.md:12120`).

## webapp run orchestration (`app/runEngine/`, `app/v3/`)
Singleton engine (`chunks/10-apps.md:282785-283060`):
```ts
export const engine = singleton("RunEngine", createRunEngine);
function createRunEngine() {
  const engine = new RunEngine({ prisma, readOnlyPrisma: $replica, store: runStore, controlPlaneResolver: runEngineControlPlaneResolver, /* ... */ });
}
```
with `worker: { disabled, workers, tasksPerWorker, pollIntervalMs, immediatePollIntervalMs, limit, shutdownTimeoutMs, redis: { keyPrefix: "engine:", host/port/username/password, enableAutoPipelining: true } }`, `machines: { defaultMachine }`, queue metrics, run-store, and OTEL `meter`/`tracer`. Engine V1 (MarQS + Graphile) is removed: `app/v3/` is historical naming, everything serves V2, and `RunEngineVersion V1` branches only reject/finalize with 4xx (`chunks/10-apps.md:12164`).

Concerns (`app/runEngine/concerns/`, e.g. `queues.server.ts` at `chunks/10-apps.md:217018`): `queues.server.ts` (625 lines, task-default resolution at dequeue), `workerQueueAssignment/split/subscriptions/dequeue`, `idempotencyKeys.server.ts` (667 lines) + residency, `payloads`, `batchPayloads/batchLimits/batchStreamGrants/batchGlobalRateLimiter`, `traceEvents`, `waitpointCompletionPacket`, `dequeueGate`, `computeMigration`. Services (`app/runEngine/services/`, e.g. `triggerTask.server.ts` at `chunks/10-apps.md:220781`): `triggerTask.server.ts` (1075 lines, imports `TriggerTaskRequestBody`, `RunAnnotations`, `TaskRunError`, idempotency/queue/split/compute-migration/region concerns) and `batchTrigger`/`createBatch`/`streamBatchItems`/`triggerFailedTask`. Hot-path rule: no new DB queries in `triggerTask.server.ts`/`batchTriggerV3.server.ts`; extend the existing `backgroundWorkerTask.findFirst()` select or resolve at dequeue time (`chunks/10-apps.md:12166-12173`).

Workers (`app/v3/*worker*.server.ts`, e.g. `commonWorker.server.ts` at `chunks/10-apps.md:268492`): `commonWorker`, `alertsWorker`, `batchTriggerWorker`, `billingLimitWorker`, `accountsWebhookWorker`, plus rate limiters (`GCRARateLimiter`, `alertsRateLimiter`), `dynamicFlushScheduler`, `electricShape`, `engineVersion`, `runEngineHandlers(Shared)`, event repositories (`eventRepository/`: clickhouse + postgres, trace assemblers/exporters), environment-variable repositories, worker regions, and Socket.io handlers (`handleSocketIo`, `handleWebsockets`) with Electric SQL dashboard sync (`chunks/10-apps.md:12156-12162`).

## webapp services, presenters, dashboard, persistence
Services (`app/services/`, 238+ files): `apiAuth` (908 lines), rate limiting (`apiRateLimit`, metrics, aggregator, exporter), auth/PAT scoping (tenancy: membership-scoped queries `members: { some: { userId } }`; roles belong to the RBAC plugin, `OrgMemberRole ADMIN/MEMBER` legacy-capped), billing/sso plugin shims, clickhouse factory (928 lines), dashboard-agent services, webhooks, schedules, alerts, attestations. Presenters (`app/presenters/`, 110 files): API presenters (`ApiRetrieveRunPresenter` 754 lines, `ApiRunListPresenter` 428 lines, batch/bulk-action/error/key/run/waitpoint presenters) and dashboard presenters. Dashboard (`app/components/`, 563 files; `app/assets/`, 144 files incl. icon set; `app/hooks/`, 56 files; `app/utils/`, 125 files): Remix routes + React components verified via Chrome DevTools MCP snapshots/screenshots. Persistence/observability: `app/db.server.ts` (1281 lines, Prisma + `$replica`), `app/env.server.ts` (2737 lines), `prisma/` migrations + `seed*.ts`, `sentry.server.ts`, OTLP worker (`otlpTransformWorker`), queue-metrics/AI-span/webhook seeders, and `test/` suites (engine, realtime, presenters, run-ops migration, vercel/webhook/waitpoint coverage) with vitest configs (`vitest.config`, `vitest.bench/e2e/perf`).

Truncation note: the chunk marks several long excerpts as cut with `... (truncated, N more characters)` instead of full bodies — including `backpressureMonitor.test.ts` (`chunks/10-apps.md:717`), `env.ts` (`chunks/10-apps.md:2228`), `index.ts` (`chunks/10-apps.md:3133`), `computeSnapshotService.test.ts` (`chunks/10-apps.md:3782`), `computeSnapshotService.ts` (`chunks/10-apps.md:4112`), `failedPodHandler.test.ts` (`chunks/10-apps.md:5017`), and `podCleaner.test.ts` (`chunks/10-apps.md:6131`). Claims above use only the visible lines; file sizes/line counts come from each section header (e.g. `env.ts (494 lines)`, `index.ts (1050 lines)`, `workloadServer/index.ts (1121 lines)`, `triggerTask.server.ts (1075 lines)`). The chunk contains 2996 files (84 `apps/supervisor`, 2912 `apps/webapp`); this page samples the supervisor core plus the webapp's server/engine/route/service/presenter skeleton rather than enumerating all 2912 webapp files.

**Covers:** `apps/supervisor/` (CLAUDE.md, Containerfile, package.json, README, `.env.example`, `.env.schema`, `src/backpressure/`, `src/clients/`, `src/env.ts`, `src/envUtil.ts`, `src/index.ts`, `src/metrics.ts`, `src/resourceMonitor.ts`, `src/services/`, `src/workloadManager/`, `src/workloadServer/`, `src/wideEvents/`, `src/shutdown.ts`, `src/util.ts`, `src/workerToken.ts`, `src/workloadToken.ts`); `apps/webapp/` (CLAUDE.md, README, `package.json`, `server.ts`, `vite.config.ts`, `app/db.server.ts`, `app/env.server.ts`, `app/entry.server.tsx`, `app/routes/api.v1.*`, `app/runEngine/concerns/` + `app/runEngine/services/`, `app/v3/runEngine.server.ts` + `app/v3/*worker*.server.ts` + `app/v3/eventRepository/`, `app/services/`, `app/presenters/`, `app/components/`, `app/assets/`, `app/hooks/`, `app/utils/`, `prisma/`, `test/`)
