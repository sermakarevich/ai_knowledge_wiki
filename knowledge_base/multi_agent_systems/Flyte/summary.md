# Technical Analysis: flyteorg/flyte

**Repository:** https://github.com/flyteorg/flyte
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: orchestrating ML pipelines, model serving, and agents at scale with reproducibility, caching, and multi-tenant isolation on Kubernetes. Teams need typed task I/O, deterministic re-execution, event streams for progress, and long-lived app hosting without embedding infrastructure code in user containers.

How the repo addresses it: Flyte 2 backend is a set of Go ConnectRPC microservices (runs, actions, executor, events, cache_service, dataproxy, secret, app) plus Protobuf IDL in `flyteidl2/` and generated bindings in `gen/`. It is Kubernetes-native: runs persist in PostgreSQL, execution state lives in `TaskAction` CRs (`flyte.org/v1`), and the executor reconciles CRs via pluggable task plugins. The Python SDK lives outside this repo in `flyteorg/flyte-sdk`; this repo ships only the control/data plane, charts, and devbox image. Flyte 2 is GA on `main`, Flyte 1 maintained on `master` (README.md:8, README.md:17). Tagline is "Reliably orchestrate ML pipelines, models, and agents at scale — in pure Python" (README.md:26). Graduated LF AI & Data project (README.md:35). Primary user: ML/platform engineer deploying and operating the Flyte 2 backend and task-plugin ecosystem.

## 2. High-Level Architecture

```
SDK / CLI (flyte-sdk, external) ──► Manager :8090 ──┬──► runs (Postgres + LISTEN/NOTIFY)
                                                    ├──► actions :8091 ──► K8s TaskAction CRs
                                                    ├──► executor ──► plugins ──► pods
                                                    ├──► events :8092 ──► runs InternalRunService
                                                    ├──► cache :8094 ──► Postgres
                                                    ├──► dataproxy :8088 ──► object storage (S3/RustFS)
                                                    ├──► secret :8093 ──► K8s Secrets
                                                    └──► app :8095 ──► Knative KServices
         │                        ▼
   Postgres (runs/actions/events/tasks/triggers/settings/cache) + object storage (blobs/inputs.pb)
```

Data-flow narrative:

1. `CreateRun` persists a run (root action `a0`) to Postgres and calls `ActionsService.Enqueue` to create the root `TaskAction` CR (`manager/README.md:48-53`, `runs/repository/impl/action.go:5-13`, `runs/service/run_service.go:18`).
2. Actions service creates namespaced `TaskAction` CRs with OwnerReferences for cascading abort; executor watches and reconciles `Queued → Initializing → Running → Succeeded` (`actions/k8s/client.go:634`, `executor/README.md:741`).
3. Executor resolves a plugin per `spec.taskType`, executes `Handle/Abort/Finalize`, persists gob-encoded plugin state, batches `ActionEvent`s (`eventBatchMaxSize = 400`, `eventBatchMaxDelay = 25ms`) to events-service, which forwards to runs `RecordActionEvents` (`executor/pkg/controller/taskaction_controller.go:5989`, `executor/pkg/controller/event_batcher.go:3406`, `events/service/events_proxy_service.go:22-47`).
4. Actions informer fans out phase/output-URI/error updates to `WatchForUpdates` subscribers; runs service persists phase changes and notifies its own `Watch*` streams via Postgres `LISTEN/NOTIFY` (`actions/k8s/client.go:584`, `actions/service/actions_service.go:1690`, `runs/repository/impl/action.go:40-58`).
5. Dataproxy issues signed upload/download URLs, persists offloaded inputs at `<base>/org/project/domain/offloaded-inputs/<hash>/inputs.pb`, and streams pod logs; cache service coordinates `Get/Put` plus heartbeat reservations; secret/app services manage K8s Secrets and Knative KServices (`dataproxy/service/dataproxy_service.go:25-92`, `dataproxy/service/dataproxy_service.go:225-290`, `cache_service/manager/manager.go:157`, `secret/service/secret_service.go:481`, `app/internal/k8s/app_client.go:203`).
6. Clients observe via `WatchRuns/WatchActions/WatchRunDetails` streams and `TailLogs`; `flyte-manager --component all` co-hosts every handler on `:8090` with `/healthz` + `/readyz` (`runs/README.md:239-271`, `manager/cmd/components.go:216-275`).

Persistent state lives in PostgreSQL (`runs`, `actions`, `action_events`, `tasks`, `task_specs`, `triggers`, `trigger_revisions`, `settings`, `cache_service_outputs`, `cache_service_reservations`), in Kubernetes etcd (`TaskAction` CRs, KServices, Secrets), and in object storage (input/output blobs, `inputs.pb`, `outputs.pb`, `error.pb`).

## 3. The TaskAction Abstraction

Representation: `TaskAction` CRD `taskactions.flyte.org`, `scope: Namespaced`, `Group: flyte.org`, `Version: v1` (`executor/api/v1/groupversion_info.go:921`, `executor/config/crd/bases/flyte.org_taskactions.yaml:1513`). Desired state is `TaskActionSpec` (`executor/api/v1/taskaction_types.go:1041`): `runName`, `project`, `domain`, `actionName`, `parentActionName`, `actionType` (`task`|`condition`), `conditionSpec`, `inputUri`, `runOutputBase`, `cacheKey`, `taskType`, `shortName`, `taskTemplate`, `envVars`, `interruptible`, `podTemplateName`, `group`. Progress is conditions `Progressing/Succeeded/Failed` with reasons `Queued/Initializing/Executing/Completed/RetryableFailure/PermanentFailure/Aborted/PluginNotFound/InvalidSpec/Paused/Signaled/TimedOut` (`executor/api/v1/taskaction_types.go:972`). Runs are root actions: `parent_action_name IS NULL`, alias `type Run = Action`, root name `"a0"` (`runs/repository/impl/action.go:9`, `runs/repository/models/action.go:176`, `runs/repository/impl/action.go:6`).

Named kinds/types with file:line:

- `Action{action_id, parent_action_name, input_uri, run_output_base, group, subject, oneof spec{task=7, trace=8, condition=9}, recovered_from}` (`flyteidl2/actions/actions_service.proto:53`, `gen/go/flyteidl2/actions/actions_service.pb.go:36-66`).
- `ActionPhase` / SQL `phase` enum (`PHASE_QUEUED/RUNNING/SUCCEEDED/FAILED/ABORTED/TIMED_OUT`, plus `PHASE_WAITING_FOR_RESOURCES/PHASE_INITIALIZING`) (`docs/IMPLEMENTATION_SPEC.md:247-270`).
- Plugin `Phase` (`PhaseUndefined/NotReady/WaitingForResources/Queued/Initializing/Running/Success/RetryableFailure/PermanentFailure/WaitingForCache/Aborted`) (`flyteplugins/go/tasks/pluginmachinery/core/phase.go:20-44`).
- `ActionEvent` PK `(project, domain, run_name, name, attempt, phase, version)` (`runs/repository/models/action_event.go:1-21`).
- `TaskActionSpec.ActionTypeTask = "task"`, `ActionTypeCondition = "condition"` (`executor/api/v1/taskaction_types.go:1031`).

Key queries: `GetRun` selects the root row; notifications use `LISTEN/NOTIFY` with bounded queues:

```go
const (
	rootActionName                                   = "a0"
	defaultNotificationBufferSize                    = 256
	notifyRetryMinBackoff                            = 50 * time.Millisecond
	notifyRetryMaxBackoff                            = 5 * time.Second
```

(`runs/repository/impl/action.go:5-13`). Action fan-out shards `watch.Event`s by TaskAction name across `numWorkers` channels with per-action coalescing (`actions/k8s/client.go:584`, `actions/k8s/client.go:601`). Filters include `NewIsRootActionFilter` (`parent_action_name IS NULL`), `NewHasPausedActionFilter` (`phase = ACTION_PHASE_PAUSED`), `NewRunActionsFilter`, `NewProjectIdFilter` (`runs/repository/impl/filters.go:14-60`); proto filters are allow-listed to block SQL injection (`runs/repository/impl/filters.go:233-250`).

## 4. LLM / External Service Integration

The repo calls no LLM/API. No LLM provider, prompt, embedding, or inference call exists in the wiki corpus. All intelligence is deterministic orchestration, plugin execution, and SQL/K8s state transitions.

External (non-LLM) integrations, required vs optional:

| Service | Required | Env vars / config |
|---|---|---|
| PostgreSQL (runs + cache_service stores) | required in production; SQLite/file fallback for local (`database.sqlite.file`) | `database.postgres.host/port/dbname/username/password/passwordPath/options`, pool `maxIdleConnections: 10`, `maxOpenConnections: 100`, `connMaxLifeTime: 1h` (`runs/config-postgres.yaml:4-25`, `charts/flyte-binary/values.yaml:72-74`) |
| Kubernetes API (TaskAction CRs, pods, Secrets, KServices) | required for actions/executor/app/secret | `actions.kubernetes.namespace: flyte`, QPS `1000`/burst `2000` (`actions/config/config.go:67`, `actions/config/config.go:68`); `kubernetes.kubeconfig`, `clusterName: flyte-devbox` (`secret/config/config.go:62`) |
| Object storage (S3/RustFS/minio/stow/mem) | required for I/O offload | `storage.type: minio/s3/stow/local/mem`, `container: flyte-data`, `stow.kind: s3` + `auth_type/access_key_id/secret_key/region/endpoint/disable_ssl` (`manager/config.yaml:1-112`); dataproxy `storagePrefix: uploads` (`dataproxy/config/config.go:13-28`) |
| Knative Serving (app KServices) | optional; `components.app.enabled: false` by default in flyte-core (`charts/flyte-core/values.yaml:247`) | `internalApps.enabled/baseDomain/scheme/ingressAppsPort/defaultEnvVars` (`app/config/config.go:63`) |
| External OAuth2/OIDC IdP | optional; attribution-only proxy headers trusted when enabled | `authMetadata.externalAuthServerBaseUrl`, `trustForwardedIdentityHeaders: true`, `identityHeaders.claimsJwtHeader: X-Amzn-Oidc-Data` (`runs/config/config.go:96-130`); per-service `runService.auth.{type,issuerUrl,clientId,clientSecret,clientSecretFile,scopes,audience}` (`events/config/config_flags.go:50-62`) |
| OTel collector + Prometheus/Grafana | optional observability | `otel.type: noop/file/jaeger/otlpgrpc/otlphttp`, OTLP gRPC `http://localhost:4317` (`flytestdlib/otelutils/config.go:17`, `docker/devbox-bundled/monitoring/monitoring.yaml:2970-3187`) |
| Connector gRPC (external task plugins) | optional | `configuration.connectorService.defaultConnector.endpoint: k8s://flyteconnector.flyte:8000`, `insecure: true` (`charts/flyte-binary/values.yaml:177-181`) |

## 5. The Run Execution Pipeline

1. `runs/cmd/main.go:19-29` — builds `app.App{Name: "runs-service"}`, reads `runsconfig.GetConfig()`, sets `sc.Host/sc.Port` from `cfg.Server` (default `0.0.0.0:8090`), opens DB via `database.GetDB`, builds `storage.DataStore`, calls `runs.Setup` (`runs/cmd/main.go:19-29`, `runs/config/config.go:11-54`).
2. `runs/setup.go:30-180` — runs `migrations.RunMigrations`, registers OTel + Sentry interceptors, builds repository + settings repo, wires actions client (override via `sc.BaseURL`), starts `abort-reconciler` worker, mounts `RunService/InternalRunService/TaskService/IdentityService/AuthMetadataService/TriggerService/ProjectService/SettingsService`, seeds projects, optionally starts trigger scheduler (`runs/setup.go:30-180`).
3. `runs/service/run_service.go:31-65` — `CreateRun` validates, resolves `RunId` vs `ProjectId` (auto `r<suffix>`), resolves task via `TaskId/TaskSpec/TriggerName`, applies hierarchical settings, stamps `runSpec.RunStartTime` only for SDK >= 2.3.6, computes `inputPrefix/runOutputBase`, inserts run + root action `a0` (`runs/service/run_service.go:31-65`, `runs/service/run_service.go:153-180`, `runs/service/run_service.go:16-55`).
4. `actions/k8s/client.go:634` — `ActionsClient.Enqueue` creates `TaskAction` CR for `Action_Task`/`Action_Condition` (idempotent on `AlreadyExists` for conditions), or for `Action_Trace` only calls `runClient.RecordAction` plus local succeeded notification (`actions/k8s/client.go:634`, `actions/k8s/client.go:643`, `actions/k8s/client.go:678`, `actions/k8s/client.go:718`).
5. `executor/pkg/controller/taskaction_controller.go:5989` — `TaskActionReconciler` resolves plugin per `spec.taskType`, runs `Handle/Abort/Finalize`, persists gob plugin state via `PluginStateManager`, checks cache via `evaluateCacheBeforeExecution`/`finalizeCacheAfterExecution`, publishes `ActionEvent`s through `eventBatcher.Record` (`executor/pkg/controller/taskaction_controller.go:5989`, `executor/pkg/controller/taskaction_cache.go:4951`, `executor/pkg/plugin/state_manager.go:8533`).
6. `events/service/events_proxy_service.go:22-47` — `EventsProxyService.Record` validates, short-circuits empty lists, forwards via `RecordActionEvents`, maps missing client to `CodeFailedPrecondition` and forward/non-zero-status errors to `CodeInternal` (`events/service/events_proxy_service.go:22-47`).
7. `actions/service/actions_service.go:1670` — `WatchForUpdates` requires `ParentActionId`, subscribes by `(runName, parentName)`, lists children snapshot, sends sentinel `ControlMessage{Sentinel:true}`, streams mapped `ActionUpdate{ActionId, Phase, OutputUri, Value}` plus `Error` on FAILED/TIMED_OUT (`actions/service/actions_service.go:1670`, `actions/service/actions_service.go:1690`, `actions/service/actions_service.go:1711`).
8. `runs/repository/impl/action.go:59-110` — `UpdateActionPhase`/`InsertEvents` persist with `ON CONFLICT DO NOTHING` (5000 rows/chunk), notify subscribers via Postgres `LISTEN/NOTIFY` with `NotificationConfig{bufferLimit/retryMinBackoff/retryMaxBackoff}`; `Watch*` RPCs replay via `ListEventsSince` then stream (`runs/repository/impl/action.go:59-110`, `runs/repository/impl/action.go:50-99`, `runs/service/run_service_test.go:187-250`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `flyteidl2/actions/actions_service.proto` | ~200 | Defines `ActionsService` (Enqueue/WatchForUpdates/Update/Abort/Signal) and `Action` oneof spec |
| `flyteidl2/workflow/run_service.proto` | 633 | Defines `RunService` 13 RPCs incl. streaming `Watch*` |
| `manager/cmd/components.go` | ~305 | Dispatch table `componentSetups` + `setupAll/setupRuns/...` wiring all services |
| `manager/config.yaml` | 112 | Unified defaults for actions/apps/executor/runs/dataproxy/plugins/storage |
| `runs/service/run_service.go` | ~260 | `CreateRun` resolution, settings apply, storage prefix computation |
| `runs/setup.go` | ~206 | Mounts 8 handlers, migrations, abort-reconciler, scheduler start |
| `runs/repository/impl/action.go` | large (truncated) | Action CRUD, event insert, LISTEN/NOTIFY watches |
| `actions/k8s/client.go` | large (truncated) | Enqueue/Abort/PutStatus/Signal + sharded watch fan-out on TaskAction CRs |
| `actions/service/actions_service.go` | ~220 | Connect handler: validate + delegate Enqueue/Update/Abort/Signal/Watch |
| `executor/pkg/controller/taskaction_controller.go` | large (truncated) | Reconciler: plugin resolve, Handle/Abort/Finalize, event batching |
| `executor/api/v1/taskaction_types.go` | ~300 | `TaskActionSpec/Status`, condition types/reasons, action-type discriminator |
| `executor/setup.go` | large (truncated) | Manager cache, informers, webhook, events/cache clients, GC worker |
| `flyteplugins/go/tasks/pluginmachinery/core/plugin.go` | ~68 | `Plugin` interface (GetID/Handle/Abort/Finalize) every executor plugin implements |
| `cache_service/manager/manager.go` | ~280 | Cache Get/Put/Delete + heartbeat reservation policy |
| `dataproxy/service/dataproxy_service.go` | 584 | Signed upload URLs, `UploadInputs` offload, path construction |
| `secret/service/secret_service.go` | large (truncated) | K8s-Secret CRUD + webhook cache invalidation POSTs |
| `app/internal/k8s/app_client.go` | large (truncated) | Knative KService Deploy/Stop/Delete/List/Watch lifecycle |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `go` | `1.26.5` | Backend toolchain (`gen.Dockerfile:9-16`, `executor/Dockerfile:425`) |
| `python` | `3.12.9` | Proto codegen + CI (`gen.Dockerfile:9-16`) |
| `node` | `20.18.3` / `24.x` (publish) | TS codegen + npm publish (`gen.Dockerfile:9-16`, `02-github.md:1436-1513`) |
| `rust` | `1.85.0` | Rust bindings + crates.io publish (`gen.Dockerfile:9-16`) |
| `buf` | `1.58.0` | Proto lint/generate (`gen.Dockerfile:9-16`) |
| `mockery` | `v3.7.0` | Testify mock generation (`.mockery.yaml:1-7`) |
| `golangci-lint` | `v2.12.2` | Lint (`go.Makefile:1-8`, `boilerplate/flyte/golang_support_tools/go.mod:1-9`) |
| `uv` | `0.8.4` | Python env sync (`02-github.md:82-132`) |
| `postgres` | `15-alpine` / `postgres:15` | Runs + cache stores (`charts/flyte-binary/values.yaml:254-258`, `runs/docker-compose.yaml:3-42`) |
| `rancher/k3s` | `v1.34.6-k3s1` | Devbox k3s base image (`docker/devbox-bundled/Dockerfile:81`) |
| `flyte-binary-v2` image | `cr.flyte.org/flyteorg/flyte-binary-v2:latest` | Single-binary deploy + co-pilot default (`charts/flyte-binary/values.yaml:212`) |
| `flyteconnector` image | `ghcr.io/flyteorg/flyte-connectors:py3.12-v2.3.6` | Connector subchart (`charts/flyteconnector/values.yaml:22`) |
| `helm-docs` | `v1.8.0` | Chart README checks (`02-github.md:685-746`) |
| `@bufbuild/protobuf` | `2.14.0` | TS runtime (`gen/ts/package.json:1-27`) |
| `typescript` | `^5.6.0` | TS compile (`gen/ts/package.json:1-27`) |
| `buf.build/googleapis/googleapis` | `62f35d8aed1149c291d606d958a7ce32` | Well-known proto imports (`buf.yaml:1-10`) |
| `buf.build/bufbuild/protovalidate` | `v0.14.1` | `Validate()` rules (`buf.yaml:1-10`) |
| `fergusstrange/embedded-postgres` | `v1.34.0` | Devbox embedded PG16 (`docker/devbox-bundled/bootstrap/go.mod:986-999`) |

## 8. CLI / Usage Surface

Entry points: `flyte-manager` (`manager/cmd/main.go:1-12`), `runs-service`, `actions-service` (`actions/cmd/main.go:21`), `events-service` (`events/cmd/main.go:13-26`), `cache-service` (`cache_service/cmd/main.go:20`), `dataproxy-service` (`dataproxy/cmd/main.go:17-35`), `secret-service` (`secret/cmd/main.go:22`), executor `manager` (`executor/cmd/main.go:1482`), `flyte-copilot downloader|sidecar` (`flytecopilot/main.go:9-16`), `manager/testclient` demo, `scripts/docker-dev.sh`, `scripts/start-rustfs.sh`, `scripts/tag-helm.sh`.

Commands:

| Command | Effect |
|---|---|
| `flyte-manager --config config.yaml [--component all\|runs\|actions\|events\|secret\|cache\|app\|dataproxy\|executor]` | Run subset or full stack on `:8090` (`manager/cmd/main.go:1-12`, `manager/Makefile:1-30`) |
| `flyte run hello.py main --numbers '[1,2,3]'` | SDK CLI run (Flyte 2) (`README.md:89-107`) |
| `flyte serve serving.py env` | Serve FastAPI app env (`README.md:139-157`) |
| `flyte create config --endpoint localhost:30080 --project flytesnacks --domain development --builder local --insecure` | Devbox client config (`02-github.md:780-850`) |
| `./scripts/docker-dev.sh [pull\|help\|<command>]` | Run command in `ghcr.io/flyteorg/flyte/ci:v2` (`scripts/docker-dev.sh:39-85`) |
| `./scripts/start-rustfs.sh` | Start `flyte-rustfs` + `flyte-data` bucket (`scripts/start-rustfs.sh:95-122`) |
| `make gen` / `make buf` / `make buf-go\|buf-ts\|buf-python\|buf-rust` | Regenerate `gen/` from `flyteidl2/` (`docs/BACKEND_README.md:47-56`) |
| `make devbox-build` / `make devbox-run` / `make devbox-monitoring` | Build/run/monitor local cluster (`docker/devbox-bundled/Makefile:350-468`) |
| `curl http://localhost:8090/healthz` | Manager health; `:8081/healthz` for executor (`manager/README.md:56-64`) |
| `kubectl get taskactions -n flyte [-w]` | Inspect execution CRs (`manager/README.md:66-93`) |

Env-var and config tables:

| Env var | Default | Used by |
|---|---|---|
| `FLYTE_SDK_VERSION` | `2.5.8` (devbox CI pin) | `devbox.yml` SDK checkout |
| `FLYTE_DEV` | `False` (`True` selects `dev.yaml`) | devbox bootstrap manifest pick (`docker/devbox-bundled/bootstrap/cmd/bootstrap/main.go:654-709`) |
| `RUSTFS_ACCESS_KEY` / `RUSTFS_SECRET_KEY` | `minioadmin` | `scripts/start-rustfs.sh:105-106` |
| `FLYTE_AWS_ENDPOINT` / `FLYTE_AWS_ACCESS_KEY_ID` / `FLYTE_AWS_SECRET_ACCESS_KEY` | devbox local | `plugins.k8s.default-env-vars` (`manager/config.yaml:1-112`) |
| `_U_EP_OVERRIDE` / `_U_INSECURE` / `_U_USE_ACTIONS` | actions endpoint / `"true"` / `"1"` | Task pod callback to actions service (`charts/flyte-core/values.yaml:399-407`) |

| Config section | Key fields |
|---|---|
| `runs` | `server.host/port`, `storagePrefix`, `watchBufferSize: 100`, `notificationBufferLimit: 65000`, `triggerScheduler.*`, `trustForwardedIdentityHeaders` (`runs/config/config.go:11-54`) |
| `actions` | `server.host/port 0.0.0.0:8091`, `kubernetes.namespace: flyte`, `watchBufferSize: 1000`, `watchWorkers: 100`, `runService.url`, `recordFilterSize: 1<<23` (`actions/config/config.go:61`) |
| `cache_service` | `server 0.0.0.0:8094`, `heartbeatGracePeriodMultiplier: 3`, `maxReservationHeartbeat: 10s` (`cache_service/config/config.go:13`) |
| `dataproxy` | `server 0.0.0.0:8088`, `upload.maxSize: 100Mi`, `upload/download.maxExpiresIn: 1h`, `runService.url` (`dataproxy/config/config.go:13-28`) |
| `secret` | `server 0.0.0.0:8093`, `webhook.url: http://localhost:9444`, `kubernetes.*` (`secret/config/config.go:62`) |
| `apps/internalApps` | `server 0.0.0.0:8095`, `cacheTtl: 30s`, `enabled/baseDomain/scheme/ingressAppsPort` (`app/config/config.go:19`, `app/config/config.go:61`) |
| `executor` | `metricsBindAddress: :10254`, `maxSystemFailures: 3`, `maxConcurrentReconciles: 512`, `gc.interval/maxTTL` (`executor/pkg/config/config.go:2760`) |

## 9. Extensibility Points

- New task type: implement `core.Plugin{GetID, GetProperties, Handle, Abort, Finalize}` (`flyteplugins/go/tasks/pluginmachinery/core/plugin.go:38-55`), register via `RegisterCorePlugin/RegisterK8sPlugin/RegisterRemotePlugin` on singleton `taskPluginRegistry` (`flyteplugins/go/tasks/pluginmachinery/registry.go:22-52`); route with `tasks.task-plugins.default-for-task-types` (`executor/pkg/config/task_plugin_config.go:3363`).
- K8s-backed task: implement `k8s.Plugin{BuildIdentityResource, BuildResource, GetTaskPhase}` (`flyteplugins/go/tasks/pluginmachinery/k8s/plugin.go:13-35`); reuse `flytek8s.BuildRawPod/ApplyFlytePodConfiguration` (`flyteplugins/go/tasks/plugins/k8s/pod/plugin.go:14-60`).
- Remote/async API task: implement `webapi.AsyncPlugin{GetConfig, ResourceRequirements, Create, Get, Delete, Status}` (`flyteplugins/go/tasks/pluginmachinery/webapi/plugin.go:70-110`); external connectors via `AsyncConnectorService{CreateTask, GetTask, DeleteTask}` (`flyteidl2/connector/service.proto:4119`) and `ConnectorMetadataService` discovery.
- Log links: add `LogConfig` entries (`kubernetes/cloudwatch/stackdriver/dynamic/azure/templates`) consumed by `logs.InitializeLogPlugins` (`flyteplugins/go/tasks/logs/logging_utils.go:1469-1528`, `flyteplugins/go/tasks/logs/config.go:6-29`).
- Secrets backends: extend `flyteplugins/go/tasks/pluginmachinery/secret/` fetchers (AWS/Azure/GCP/Vault/K8s/embedded) or pod-mutator `secrets_pod_mutator.go`; server-side K8s Secret naming via `flytesecret.EncodeSecretName/EncodeK8sSecretName` (`secret/service/secret_service.go:626`).
- Scheduling: cron/fixed-rate triggers via `runs/schedule/cron.go:11-25` + `TriggerExecutor.Execute` (`runs/scheduler/executor/trigger_executor.go:33-112`).
- New RPC: edit `.proto` in `flyteidl2/`, run `make gen` (Go/TS/Python/Rust + mocks + `go mod tidy`), never hand-edit `gen/` (`docs/BACKEND_README.md:47-56`, `docs/BACKEND_README.md:139-145`); ownership requires `@flyteorg/flyteidl2-contributors` for `/flyteidl2/` (`CODEOWNERS:6-9`).
- Deploy shape: `flyte-binary` single Deployment vs `flyte-core` per-component Deployments (`/usr/local/bin/flyte --component <name>`) selected by `components.<name>.enabled` (`charts/flyte-core/values.yaml:22-23`); ingress routes via `flyte-binary.ingress.apiPaths` / `flyte-core.ingress.apiRoutes` (`charts/flyte-binary/templates/_helpers.tpl:297-324`).

## 10. Limitations and Gotchas

- **Open-source Flyte 2 backend was still marked "coming soon"**: the production-grade backend pointed at Union.ai while this repo carried the Kubernetes-native implementation state in `docs/BACKEND_README.md` (README.md:175-177). Do not assume chart/API parity with the hosted service.
- **`Delete` on cache removes only the metadata row, not the blob**: object-storage data stays orphaned (`cache_service/manager/manager.go:137`). Capacity planning must account for uncollected blobs.
- **Identity headers are attribution-only and proxy-trusting**: `identityFromHeaders` decodes JWTs without re-verifying when `trustForwardedIdentityHeaders: true` (default); misconfigured ingress can spoof `executed_by` (`runs/service/identity.go:19-80`, `runs/config/config.go:96-113`).
- **`App` is disabled by default in distributed installs** (requires Knative Serving) and `Stop` keeps the KService scaled to zero rather than deleting it (`charts/flyte-core/values.yaml:246-247`, `app/internal/k8s/app_client.go:347`). Expect cluster-local-only visibility after stop.
- **Secret invalidation is best-effort**: writes POST per webhook-pod IP and only warn on failure; stale values serve until webhook cache TTL expires, and empty `webhook.url` disables invalidation entirely (`secret/service/secret_service.go:520`).
- **Upload overwrite requires content hash**: `checkFileExists` returns `CodeAlreadyExists` when the file exists without `content_md5` or on hash mismatch; only hash-matched re-upload is allowed (`dataproxy/service/dataproxy_service.go:107-154`).
- **Co-pilot rejects non-blob/simple outputs and large error files**: `RecursiveUpload` errors on unsupported literal types and on `<fromPath>/_ERROR` larger than 1 MiB (`flytecopilot/data/upload.go:142-165`).

## 11. How It Compares to Alternatives

- **Apache Airflow**: DAG + scheduler + workers with DB-backed metadata; Flyte replaces DAG Python with typed tasks, content-addressed caching/reservations, and K8s-CR-driven execution instead of scheduler polling.
- **Prefect**: Python-native orchestration with cloud control plane; Flyte is self-hostable Kubernetes-native with explicit `TaskAction` CRDs, executor operator, and multi-language Protobuf IDL rather than a hosted-first API.
- **Dagster**: asset-centric with typed I/O and lineage; Flyte centers runs/actions/events with offloaded literal I/O, artifact partitions/lineage in IDL, and sidecar-based arbitrary-container support via CoPilot.
- **Kubeflow Pipelines / Argo Workflows**: container/CRD workflow execution on K8s; Flyte adds a full service mesh (runs/actions/events/cache/dataproxy/secret/app), hierarchical settings, trigger scheduler, and Helm/devbox distribution beyond a pipeline CRD.

Positioning: Flyte 2 in this repo is the Kubernetes-native, multi-service orchestration backend for typed ML tasks, cached re-execution, and app hosting, where Airflow/Prefect/Dagster optimize scheduler UX and Argo/KFP optimize raw container workflows.

## Appendix: Selected Code Snippets

`actions/cmd/main.go:21` (service bootstrap wiring K8s into Setup):

```go
a := &app.App{
    Name:  "actions-service",
    Short: "Actions Service for Flyte",
    Setup: func(ctx context.Context, sc *app.SetupContext) error {
        cfg := actionsconfig.GetConfig()
        sc.Host = cfg.Server.Host
        sc.Port = cfg.Server.Port
        k8sClient, _, err := app.InitKubernetesClient(ctx, cfg.Kubernetes, nil)
        sc.K8sClient = k8sClient
        sc.Namespace = cfg.Kubernetes.Namespace
        return actions.Setup(ctx, sc)
    },
}
```

`events/service/events_proxy_service.go:22-47` (synchronous event forward):

```go
func (s *EventsProxyService) Record(ctx context.Context, req *connect.Request[workflow.RecordRequest]) (*connect.Response[workflow.RecordResponse], error) {
    if s.runClient == nil {
        return nil, connect.NewError(connect.CodeFailedPrecondition, fmt.Errorf("run client is not initialized"))
    }
    if err := req.Msg.Validate(); err != nil {
        logger.Errorf(ctx, "invalid EventsProxyService.Record request: %v", err)
        return nil, connect.NewError(connect.CodeInvalidArgument, err)
    }
    if len(req.Msg.GetEvents()) == 0 {
        return connect.NewResponse(&workflow.RecordResponse{}), nil
    }
```

`cache_service/service/service.go:173` (project/domain key scoping):

```go
func scopedKey(key string, id *cacheservicev2.Identifier) string {
    return fmt.Sprintf("%s-%s-%s", id.GetProject(), id.GetDomain(), key)
}
```

`manager/cmd/main.go:1-12` (unified binary component selection):

```go
component := componentAll
a := &stdlibapp.App{
    Name:  "flyte",
    Short: "Flyte service manager",
    Setup: func(ctx context.Context, sc *stdlibapp.SetupContext) error {
        return setupComponent(ctx, sc, component)
    },
}
cmd.Flags().StringVar(&component, "component", componentAll, "component to run: all, runs, actions, events, secret, cache, app, dataproxy, or executor")
```
