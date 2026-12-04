# Technical Analysis: temporalio/temporal

**Repository:** https://github.com/temporalio/temporal
**Version analyzed:** unknown
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview

Temporal is a durable execution platform: the server executes units of application logic called Workflows in a resilient manner that automatically handles intermittent failures and retries failed operations (`README.md:33`, `README.md:34`). It originated as a fork of Uber's Cadence and is developed by Temporal Technologies (`README.md:36-37`). This repository contains only the Temporal server source; Workflows, Activities and Workers are implemented with one of the supported language SDKs (`README.md:82`).

Problem space: long-running, failure-prone distributed application logic (order processing, provisioning, sagas) where process crashes, network partitions and deploy restarts must not lose progress. The repo addresses it by event-sourced persistent execution state plus sharded ownership, retry/backoff, task queues, replication/DLQ, and archival. Local development starts a pre-built image via `brew install temporal` then `temporal server start-dev` (`README.md:48-49`); samples come from `samples-go` / `samples-java` (`README.md:58-59`); operation is via Temporal CLI (`temporal operator namespace list`, `temporal workflow list`) and Web UI at `http://localhost:8233` (`README.md:68-70`, `README.md:76`).

Primary user: backend/platform engineer operating or extending a self-hosted durable-execution cluster, plus server contributor adding RPCs, persistence, or task-dispatch logic.

## 2. High-Level Architecture

```
 SDK Workers / UI / CLI / tdbg
   │  WorkflowService / OperatorService gRPC + Nexus HTTP
   ▼
 service/frontend/ ──► service/matching/ ──► SDK pollers
   │  (gateway, auth, quotas, routing)   (partitions, poll dispatch)
   ▼
 service/history/ ──► common/persistence/ ──► Cassandra / MySQL / Postgres / SQLite
   │  (sharded state machines, CHASM engine, queues)   │  (executions, history_node/tree, tasks, namespaces)
   ▼                                              ▼
 service/worker/ (replicator, archiver, scanner, scheduler, batcher, DLQ)
   │
   ▼
 schema/ + tools/ (migrations, setup) │ config/ (static + dynamic) │ api/ + proto/ (contracts)
```

Data-flow narrative:

1. Client/SDK call enters `service/frontend/` (`WorkflowServiceName`, `OperatorServiceName`, `AdminServiceName` at `service/frontend/interface.go:8`). Frontend applies auth (`common/authorization/authorizer.go:19`), quotas (`service/frontend/configs/quotas.go:730`), routing-key extraction and redirection, then fans health via `historyHealthChecker` (`service/frontend/health_check.go:1968`).
2. Workflow-mutating calls are shard-routed to `service/history/` via `client/history/client.go:4321` (hash workflow/business ID to shard, `executeWithRedirect` with `ShardOwnershipLost` follow). Routing directives come from proto options (`proto/internal/temporal/server/api/historyservice/v1/request_response.proto:39`).
3. History appends events to mutable state (`WorkflowMutableState` at `proto/internal/temporal/server/api/persistence/v1/workflow_mutable_state.proto:8`, `api/persistence/v1/workflow_mutable_state.pb.go:20288`) and enqueues transfer/timer/visibility/archival/outbound tasks through the durable queue framework (`service/history/queues/`).
4. `service/matching/` dispatches pollable work: `Engine` (`service/matching/matching_engine_interfaces.go:10`) backed by partition managers, priority/fair readers/writers, and versioning/user-data managers. Client-side routing resolves partitions by consistent-hash keys with spread-routing batches (`client/matching/client.go:7362`, `client/matching/client.go:7387`).
5. `service/worker/` (`service/worker/service.go:40`) runs background system workflows: replication, archival (`common/archiver/interface.go:34`), scanner, scheduler, batcher, DLQ merge/purge, parent-close-policy, namespace deletion.
6. Bootstrapping/wiring is `temporal/` Fx (`temporal/fx.go:137-158`, `temporal/server_impl.go:47-53`): `NewServer` (`temporal/server.go:44-46`) starts matching=1, history=2, frontend=3, worker=4 and stops in reverse.

Persistent state lives in the configured stores, not in service memory: Cassandra (`schema/cassandra/temporal/schema.cql:7`), SQL (`schema/mysql/v8/temporal/schema.sql:21`, `schema/postgresql/v12/temporal/schema.sql:150`, sqlite `schema/sqlite/setup.go:12`), visibility in SQL `executions_visibility` (`schema/mysql/v8/visibility/schema.sql:1`) or Elasticsearch `temporal_visibility_v1*` templates v0–v14, history blobs/archival in filestore/gcloud/s3store (`common/archiver/README.md:88`). In-memory state is limited to caches, connection pools (`client/history/connections.go:5218`), partition-count cache (`client/matching/partition_cache.go:9351`), and non-persisted queues such as `SpeculativeWorkflowTaskTimeoutQueue`.

## 3. The Durable Execution (Workflow Event History + CHASM Component Tree)

Representation is dual. Legacy/current execution state is an event-sourced `WorkflowMutableState` proto with `activity_infos`, `timer_infos`, `child_execution_infos`, `chasm_nodes`, `execution_info/state`, `next_event_id`, `buffered_events`, `checksum` (`proto/internal/temporal/server/api/persistence/v1/workflow_mutable_state.proto:8`). The newer CHASM framework models every execution as a tree of registered components with `LifecycleStateRunning/Paused/Completed/Failed` where a closed root closes the execution (`chasm/component.go:65`).

Named kinds/types with file:line:

- `LifecycleStateRunning/Paused/Completed/Failed` and `OperationIntentProgress/Observe` (`chasm/component.go:65`, `chasm/component.go:102`); `Archetype = string` / `ArchetypeID = uint32` (`chasm/archetype.go:4`); well-known archetypes `workflow.workflow` (`chasm/workflow.go:3`), `scheduler.scheduler` (`chasm/scheduler.go:5`), `callback.callback` (`chasm/callback.go:3`).
- Addressing: `ExecutionKey{NamespaceID, BusinessID, RunID}` (`chasm/ref.go:20`); `ComponentRef` with `RefConsistencyLevelExecutionLastUpdate/ComponentCreation/CurrentRun` (`chasm/engine.go:85`); `ChasmNode{metadata, data}`, `ChasmComponentRef`, `StateMachineNode`, `VersionedTransition` (`proto/internal/temporal/server/api/persistence/v1/chasm.proto:8`, `proto/internal/temporal/server/api/persistence/v1/hsm.proto:7`).
- Mutation surface: `Context{Ref, Now, ExecutionKey, ExecutionInfo}` (`chasm/context.go:18`); `MutableContext{AddTask, SetRequestLinks, SetUserMetadata}` (`chasm/context.go:108`); `Engine{StartExecution, UpdateWithStartExecution, UpdateComponent, ReadComponent, PollComponent, DeleteExecution, NotifyExecution}` (`chasm/engine.go:16`).
- Work split: `PureTaskHandler.Execute(MutableContext, C, TaskAttributes, T)` vs `SideEffectTaskHandler.Execute(context.Context, ComponentRef, TaskAttributes, T)+Discard`, both gated by `Validate` (`chasm/task.go:28`); `TaskAttributes{ScheduledTime, Destination}` and `TaskInvocation{Attempt}` (`chasm/task.go:10`, `chasm/task.go:14`).
- Registry: `Library{Name, Components, Tasks, RegisterServices, NexusServices}` (`chasm/library.go:15`), FQN `libName.name` (`chasm/library.go:53`), `GenerateTypeID` farm fingerprint (`chasm/library.go:53`→`GenerateTypeID`), options `WithEphemeral/WithSingleCluster/WithDetached/WithExecutionType/WithBusinessIDAlias/WithSearchAttributes/WithContextValues` (`chasm/registrable_component.go:35`).
- Persistence enums: `TaskType` 0–36 incl. `CHASM_PURE/CHASM`, `WORKER_COMMANDS`, `TIMESKIPPING_TIMER` (`proto/internal/temporal/server/api/enums/v1/task.proto:16`); `WorkflowExecutionState{CREATED, RUNNING, COMPLETED, ZOMBIE, VOID, CORRUPTED}` (`proto/internal/temporal/server/api/enums/v1/workflow.proto:8`).

Key queries (verbatim snippet):

```go
func StartExecution[C RootComponent, I any](
	ctx context.Context,
	key ExecutionKey,
	startFn func(MutableContext, I) (C, error),
	input I,
	opts ...TransitionOption,
) (StartExecutionResult, error) {
```
(`chasm/engine.go:225`). Related: `UpdateComponent`, `ReadComponent`, `PollComponent` on `Engine` (`chasm/engine.go:16`); offline `NewDetachedExecution[C](goCtx, mutableState, registry)` (`chasm/detached_tree.go:24`) returning `ErrNoChasmNodes` when no CHASM nodes (`chasm/detached_tree.go:74`); `DescribeComponent(Context) (proto.Message, error)` for debuggability (`chasm/describe.go:8`).

## 4. LLM / External Service Integration

The repo calls no LLM/API. There are no model providers, prompt paths, or inference calls in the analyzed surface.

Required external services (persistence/visibility, selected by config): Cassandra (`config/development-cass-es.yaml:6`), Elasticsearch v7 (`config/development-cass-es.yaml:25`), SQL `mysql8`/`postgres12`/`sqlite` (`config/development-mysql-es.yaml:9`, `config/development-sqlite.yaml:8`), fault-injection variant (`config/development-cass-es-fi.yaml:8`). Docker template validates `DB` in `cassandra|mysql8|postgres12|postgres12_pgx` and branches visibility on `ENABLE_ES` (`config/docker.yaml:13`, `config/docker.yaml:94`).

Optional: S3/GCS/filestore archival backends (`common/archiver/interface.go:34`, `config/development-cass-s3.yaml:38`); Prometheus/OTEL metrics (`config/development-cass-es.yaml:44`, `config/development-cluster-a.yaml:35`); Grafana/Tempo/UI observability stack (`develop/docker-compose/docker-compose.yml:5`); JWT JWKS via `file:///tmp/temporal-jwt-test/.well-known/jwks.json` when `development-jwt.yaml` is used (`config/development-jwt.yaml:58`); GitHub API for dependency-release planning (`cmd/tools/check-dependencies/plan.go:1256-1269`).

Env vars (selected): `DB`, `ENABLE_ES`, `LOG_LEVEL`, `NUM_HISTORY_SHARDS`, `TEMPORAL_TLS_*`, `TEMPORAL_BROADCAST_ADDRESS` (`config/docker.yaml:3`); `LOCALHOST_IP`, `CASSANDRA_SEEDS/PORT`, `ES_SEEDS/PORT/VERSION`, `MYSQL_SEEDS/PORT`, `POSTGRES_SEEDS/PORT` (`temporal/environment/env.go:18-39`); `GITHUB_TOKEN` for `githubSHA` (`cmd/tools/check-dependencies/plan.go:1273-1306`); `GH_TOKEN`/`GITHUB_TOKEN` for CI GitHub client; `SLACK_WEBHOOK`, `GITHUB_RUN_ID` for `ci-notify` (`tools/ci-notify/app.go:23`).

## 5. The Workflow Execution Pipeline

Primary workflow: start → persist history → dispatch task → poll/complete → replicate/archive.

1. `cmd/server/main.go:133-253` `start` loads config (`--config-file` vs `--config/--env/--zone` vs embedded), builds Zap logger, resolves authorizer/claim/audience mappers, calls `temporal.NewServer(ForServices/WithConfig/WithLogger/InterruptOn/WithAuthorizer/WithClaimMapper/WithAudienceGetter)` then `s.Start()` (`cmd/server/main.go:162-251`).
2. `temporal/server.go:44-46` `NewServer(opts ...ServerOption)` delegates to `NewServerFx(TopLevelModule, opts...)`; `temporal/fx.go:174-335` `ServerOptionsProvider` applies logger/metrics/dynamic-config/TLS/ES defaults and validates static hosts and remote-cluster auth.
3. `temporal/server_impl.go:88-107` `ServerImpl.Start` runs `initSystemNamespaces` then `startServices` sorted by `initOrder` (`temporal/server_impl.go:47-53`); `temporal/cluster_metadata_loader.go:30-42` `LoadAndMergeWithStaticConfig` merges DB cluster records, keeping static `RPCAddress` for current cluster (`temporal/cluster_metadata_loader.go:53-69`) and backfilling shard count (`temporal/cluster_metadata_loader.go:73-77`).
4. `service/frontend/` handler receives `StartWorkflowExecution`; history client derives shard via `shardIDFromWorkflowID` / Chasm `ComponentRef` business ID / `getRandomShard` and calls `executeWithRedirect` (`client/history/client_gen.go:4542`); replication fan-out via `GetReplicationMessages`/`GetReplicationStatus` (`client/history/client.go:4321`, `client/history/client.go:4385`).
5. `service/history/history_engine.go:40` dispatches to `service/history/api/*` (start, signal-with-start, workflow-task started/completed, activity heartbeat/completion, replication); durable queues (`service/history/queues/`) produce transfer/timer/visibility/archival/outbound tasks executed by active/standby executors.
6. `service/matching/` `Engine.AddWorkflowTask/AddActivityTask` (`service/matching/matching_engine_interfaces.go:10`) enqueue; `client/matching/client.go:7362` `resolvePartition` + `client/matching/client.go:7387` `Route/getClientForTaskQueuePartition` select the owning node; `LoadBalancer.PickWritePartition/PickReadPartition` (`client/matching/loadbalancer.go:8158`) balance by backlog-gap weights with poller-count fallback (`client/matching/loadbalancer.go:8367`); `invokeWithPartitionCounts` exchanges `pcnt-bin` header/trailer with one retry on `StalePartitionCounts` (`client/matching/partition_counts.go:9712`).
7. SDK poll (`PollWorkflowTaskQueue/PollActivityTaskQueue`, `API_CATEGORY_LONG_POLL` at `proto/internal/temporal/server/api/matchingservice/v1/service.proto:9`) returns `PollWorkflowTaskQueueResponse` with either `History` or wire-compatible `raw_history` (`proto/internal/temporal/server/api/matchingservice/v1/request_response.proto:69`); completion flows back through history, updates `WorkflowMutableState`, and closes via visibility/archival (`common/archiver/interface.go:34`).
8. CHASM transitions within history go through `Engine.StartExecution/UpdateComponent` (`chasm/engine.go:16`) emitting `PureTaskHandler` (under write lock, no I/O) vs `SideEffectTaskHandler` (outside lock, I/O) tasks validated by `Validate` (`chasm/task.go:48`); `MutableContext.AddTask` schedules them (`chasm/context.go:108`).
9. Cross-framework Nexus completions convert via `HSMRefToCHASMRef` (`nexusworkflowref/nexusworkflowref.go:44-52`) / `CHASMRefToHSMRef` (`nexusworkflowref/nexusworkflowref.go:54-63`) keyed by `operationIdentity{namespaceID, workflowID, runID, scheduledEventID, requestID}` (`nexusworkflowref/nexusworkflowref.go:34-42`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `temporal/server.go` | ~50 | `Services`/`DefaultServices` sets, `Server{Start,Stop}`, `NewServer` Fx entry (`temporal/server.go:44-46`) |
| `temporal/fx.go` | 1260 | `TopLevelModule`, `ServerOptionsProvider`, service providers, TLS/metrics/dynamic-config wiring |
| `temporal/server_impl.go` | ~200 | `initOrder` (matching1/history2/frontend3/worker4), `Start`/`Stop`/`startServices` |
| `service/history/history_engine.go` | large | Sharded dispatch table to `service/history/api/*` per-operation packages |
| `service/history/queues/` | multi-file | Durable queue framework (`executable`, `queue_immediate/scheduled`, `reader_group`, `rescheduler`) |
| `service/matching/matching_engine.go` | 4023 | Task-queue dispatch engine behind `Engine` interface |
| `chasm/engine.go` | 517+ | `Engine` interface, `TransitionOptions`, generic `StartExecution` helper |
| `chasm/tree.go` | 4192 | Persisted component tree (nodes, backends, path encoding, links) |
| `client/history/client.go` | ~300 | Shard-aware routing, replication fan-out, redirector selection |
| `client/matching/client.go` | ~1100 | Partition routing, `LoadBalancer` wiring, cache rotation, eviction |
| `api/persistence/v1/` | largest subgroup | Stored schemas (`ChasmNode`, `WorkflowMutableState`, tasks, queues, namespaces) |
| `proto/internal/.../persistence/v1/` | multi-file | Authoritative storage contract (mutable state, HSM/CHASM, queues, versioning) |
| `schema/` + `tools/cassandra|sql` | versioned | DB snapshots + `vX.Y/manifest.json` migrations, `Setup`/`Update` tasks |
| `config/development-*.yaml` + `config/docker.yaml` | multi-file | Static boot config, persistence/cluster/archival blocks, env-templated Docker config |
| `cmd/server/main.go` | ~250 | `temporal` binary: `start`/`validate-dynamic-config`/`render-config`, config+logger+auth bootstrap |
| `tools/tdbg/` | multi-file | Live-cluster debugger (workflows, batches, DLQ, task queues, CHASM decode) |
| `temporaltest/server.go` + `temporaltest/internal/lite_server.go` | ~350 | Ephemeral SQLite `TestServer`/`LiteServer` for `go test` end-to-end tests |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `go.temporal.io/api` | policy-enforced (tagged semver on `release/*`; commit-on-default-branch pseudo-version on `main`) | Public API protos consumed by frontend/handlers |
| `go.temporal.io/sdk` | policy-enforced (same branch rules) | `temporaltest` client/worker, test harnesses |
| `cel.dev/expr` | `v0.25.2` | CEL expression evaluation (visibility/query) |
| `cloud.google.com/go` (+`storage v1.62.1`, `auth`, `compute/metadata`, `iam`, `logging`, `monitoring`) | `v0.123.0` | GCS archival (`gcloud` backend); gRPC modules excluded from `temporal-server` via `disable_grpc_modules` |
| `github.com/aws/aws-sdk-go-v2` (+`config`, `credentials`, `service/s3`, `sts`, `lambda`) | `v1.43.4` | S3 archival (`s3store` backend) |
| `github.com/aws/smithy-go` | `v1.27.6` | AWS SDK dependency |
| `github.com/benbjohnson/clock` | `v1.3.5` | Testable clocks (`common/clock`, `chasmtest`) |
| `github.com/cactus/go-statsd-client/v5` | `v5.1.0` | StatsD metrics emission |
| `go.uber.org/fx` | (transitive, version in `go.sum`) | DI/lifecycle for `temporal/` and per-service modules |
| `google.golang.org/protobuf` + `grpc` | (transitive, version in `go.sum`) | `api/*.pb.go` Marshal/Unmarshal/Size/Equal helpers; service stubs |
| `go.temporal.io/server/chasm/lib` protos | generated via `protoc-gen-go-chasm` | CHASM layered clients with shard routing |
| Cassandra `5.0` / MySQL `8.0.29-oracle` / Postgres `13.5` / ES `7.10.1` (+ES 8.5.0, OpenSearch 2/3 in CI) | image pins in `develop/` compose | Local/CI datastores |
| `github.com/d2lang/d2@v0.9.0`, `github.com/cespare/reflex@v0.3.2` | pinned in `docs/Makefile` | Diagram regeneration/watch |

Required first: persistence backend (one of Cassandra/MySQL/Postgres/SQLite) + visibility store (SQL or Elasticsearch); Go toolchain + `go mod download` (` .goreleaser.yml:4-6`). Optional: GCS/S3 credentials, Prometheus/Grafana/Tempo, JWT JWKS, `buf`/`mockgen`/`goimports` for `make proto`.

## 8. CLI / Usage Surface

Entry points: `cmd/server` → `temporal-server`; `cmd/tools/cassandra` → `temporal-cassandra-tool`; `cmd/tools/sql` → `temporal-sql-tool`; `cmd/tools/elasticsearch` → `temporal-elasticsearch-tool`; `cmd/tools/tdbg` → `tdbg`; `cmd/tools/fairsim|parallelize|optimize-test-sharding|test-runner|ci-notify|flakereport`.

| Command | Args/flags | Effect |
|---|---|---|
| `temporal server start-dev` | brew-installed dev server | Pre-built image + dependencies for local dev |
| `temporal operator namespace list` / `temporal workflow list` | against `localhost:7233` | Operate running server |
| `cmd/server: start` | `--service/--svc` (default `temporal.DefaultServices`, env `TEMPORAL_SERVICES`), `--config-file` vs `--config/--env/--zone/--root`, `--allow-no-auth` | Boot selected services via `temporal.NewServer` |
| `cmd/server: validate-dynamic-config <file>...` | file list | `dynamicconfig.LoadYamlFile`, print `error:`/`warning:`, fail on errors |
| `cmd/server: render-config` | same config flags | `config.Load` then print effective config |
| `temporal-cassandra-tool / temporal-sql-tool` | `setup-schema (setup)`, `update-schema (update)`, `create-keyspace/database`, `drop-keyspace/database`, `validate-health (vh)` | `schema.Setup`/`Update` via shared `schema.DB` framework |
| `temporal-elasticsearch-tool` | settings/template/index phases | `ClusterPutSettings`, `IndexPutTemplate temporal_visibility_v1_template`, `CreateIndex` (skip on exists) |
| `tdbg --address --namespace --tls ...` | `delegated-batch start --batch-type terminate|delete-workflows|activities --query --reason`, `execution refresh-tasks`, `dlq read/list/purge/merge/job` | Live debug, batch ops, DLQ management |
| `temporaltest.NewServer(WithT/WithBaseClientOptions/WithBaseWorkerOptions/WithBaseServerOptions)` | Go API | Ephemeral SQLite server for `go test` |

Env-var table (abridged): `TEMPORAL_SERVICES`, `config.EnvKeyRoot/ConfigDir/Environment/AvailabilityZone/ConfigFile/AllowNoAuth` (`cmd/server/main.go:48-86`); `DB/ENABLE_ES/LOG_LEVEL/NUM_HISTORY_SHARDS/TEMPORAL_TLS_*/TEMPORAL_BROADCAST_ADDRESS/PPROF_PORT` (`config/docker.yaml:3`); `LOCALHOST_IP/CASSANDRA_SEEDS/ES_SEEDS/MYSQL_SEEDS/POSTGRES_SEEDS + ports` (`temporal/environment/env.go:18-39`); `GITHUB_TOKEN/GH_TOKEN/SLACK_WEBHOOK/GITHUB_RUN_ID` (CI/release tooling).

Config tables: static YAML top keys `log/persistence/global/services/clusterMetadata/dcRedirectionPolicy/archival/namespaceDefaults/dynamicConfigClient` (`config/development-cass-es.yaml:1`); services `frontend:7233/6933/7243, matching:7235/6935, history:7234/6934, worker:7239/6939` (`config/development-cass-es.yaml:41`); single-cluster `enableGlobalNamespace:false/policy:noop` vs XDC `true/policy:all-apis-forwarding/failoverVersionIncrement:100` (`config/development-cluster-a.yaml:63`); dynamic-config file poller `filepath/pollInterval:10s` with only `namespace/taskQueueName/taskType` constraints (`config/dynamicconfig/README.md:5`).

## 9. Extensibility Points

- New RPC: proto in `proto/internal/...` (or `api` repo for frontend) → `make proto` → metric scopes in `common/metrics/defs.go` → `make service-clients` → `service/frontend/redirection_interceptor.go` → `service/<service>/configs/quotas.go` → handler impl (`docs/development/new-rpcs.md:1-7`).
- New CHASM library/component: implement `Library` (`chasm/library.go:15`) + `RegistrableComponent` with `With*` options (`chasm/registrable_component.go:35`); add `lib/<name>/NewNilLibrary()` and one line in `chasm/lib/all/all.go:22` `libs` slice; add tasks via `NewRegistrablePureTask/SideEffectTask` (`chasm/registrable_task.go:20`).
- New task type/handler: define `TaskAttributes`-carried payload, `Validate` + `PureTaskHandler`/`SideEffectTaskHandler` (`chasm/task.go:28`), register in library `Tasks()`; test with `chasmtest.ExecutePureTask/ExecuteSideEffectTask/FirePureTasks` (`chasm/chasmtest/task_helpers.go:12`).
- Custom persistence: `WithCustomDataStoreFactory` / `WithCustomVisibilityStoreFactory` (`temporal/server_option.go:158`); custom archival via `WithCustomHistoryArchiverFactory/WithCustomVisibilityArchiverFactory` implementing `HistoryArchiver/VisibilityArchiver` (`common/archiver/interface.go:34`).
- Auth: `WithAuthorizer/WithClaimMapper/WithAudienceGetter/WithTokenProvider` (`temporal/server_option.go:158`); `Authorizer.Authorize(ctx, caller, target)` returning `Result{Decision, Reason}` (`common/authorization/authorizer.go:19`).
- Interceptors/middleware: `WithChainedFrontendGrpcInterceptors/WithAdditionalStreamInterceptors` (`temporal/server_option.go:200-210`); `GrpcServerOptionsProvider` chain in `service/frontend/fx.go:1516` and `service/fx.go:22`.
- Dynamic config keys: add typed setting via `cmd/tools/gendynamicconfig` (`Types`+`Precedences` at `cmd/tools/gendynamicconfig/main.go:2138-2169`) and file override in `config/dynamicconfig/`.
- Search attributes/visibility: `WithSearchAttributesMapper`, `VisibilitySearchAttributesProvider/VisibilityMemoProvider` (`chasm/visibility.go:1`); operator `AddSearchAttributes`.
- Test/CI extensions: `temporaltest` options (`temporaltest/options.go:11`), `tests/testcore` `TestOption` (`tests/testcore/test_env.go:642`), `testhooks` injection.

## 10. Limitations and Gotchas

- **Cassandra no longer valid for visibility — Docker setup fails.** `config/docker.yaml:155` renders `fail "No visibility configured. Cassandra is no longer supported for visibility."` when Cassandra is selected without ES; SQL+ES or SQL-visibility is required.
- **CHASM read paths must not touch library config or schedule tasks.** `chasm/AGENTS.md:9` restricts describe/offline paths; `NewDetachedExecution` is read-only and panics on writes (`chasm/detached_tree.go:24`); forgetting `NewNilLibrary` registration breaks offline decode (`TestAllNilLibrariesRegistered`).
- **History-brain split: generated wrappers are not hand-editable.** `client_*_gen.go`/`metric_client_gen.go`/`retryable_client_gen.go` carry `Code generated by cmd/tools/genrpcwrappers. DO NOT EDIT.` (`client/admin/client.go:9`); shard/partition routing lives in hand-written `client.go` + proto `routing` extensions — editing generated files is overwritten by `make proto` / `make service-clients`.
- **Remote static cluster entries are ignored (deprecated).** `temporal/cluster_metadata_loader.go:53-69` overwrites remotes from DB and warns to use TCTL; only current-cluster `RPCAddress` is preserved. Operators editing YAML remotes see no effect.
- **XDC.server must fit `TaskQueueUserData` in one DB column.** `proto/internal/temporal/server/api/persistence/v1/task_queues.proto:7` notes versioning/deployment payloads must stay column-sized; large version-set growth risks write failures.
- **Test-runner requires `-tags test_dep` (plus `integration` only for integration).** `AGENTS.md:42`; omitting the tag silently drops fault-injection/test-hook code paths.
- **Archival `VisibilityArchiver.Archive` may run multiple times and must be lossless** (`common/archiver/interface.go:34`); in-memory batching that loses data on restart violates the contract. `HistoryArchiver.Archive` runs only after retention.

## 11. How It Compares to Alternatives

- **Uber Cadence (github.com/uber/cadence):** direct ancestor; Temporal forked Cadence (`README.md:36-37`). Cadence retains similar frontend/history/matching sharding but lacks Temporal's CHASM component framework, Nexus operations, worker-deployments/versioning APIs, and `tdbg`/batch modern tooling. Choose Temporal for active development and SDK breadth; Cadence only for legacy compatibility.
- **Netflix Conductor / Orkes Conductor:** JSON-DSL task orchestration over queues/ES with polyglot workers. Lighter operational footprint for DAG-style microservice orchestration, but no event-sourced replay/durable-execution semantics, no shard-owned mutable state, and weaker exactly-once workflow-task guarantees. Choose Conductor for simple service choreography; Temporal for long-running stateful workflows requiring replay and versioning.
- **Apache Airflow / Argo Workflows:** schedule/trigger-centric DAG runners (cron, data pipelines, K8s jobs). Strong for batch/ETL scheduling and manual retries, weak for millisecond task dispatch, synchronous signals/queries/updates, multi-cluster replication, and code-first durable execution. Temporal's matching partitions, long-poll dispatch and history shards target low-latency interactive workflows, not batch DAGs.
- **Camunda Zeebe (BPMN workflow engine):** BPMN-model-driven orchestration with operate/tasklist UI. Better for business-analyst diagram authoring and human-task flows; heavier modeling ceremony and less Go-first programmatic control than Temporal's code-first Workflows/Activities plus CHASM libraries (scheduler, callback, Nexus).

Positioning sentence: Temporal occupies the code-first durable-execution niche — sharded event-sourced state + partitioned dispatch + multi-backend persistence — where Cadence is its legacy twin, Conductor/Airflow cover DSL/DAG orchestration, and Zeebe covers BPMN human-centric flows.

## Appendix: Selected Code Snippets

1. Server entry — `cmd/server/main.go:42-56`:

```go
app.Name = "temporal"
app.Usage = "Temporal server"
app.Version = headers.ServerVersion
```

plus `start` bootstrap (`cmd/server/main.go:162-253`):

```go
cfg, err = config.Load(config.WithConfigFile(c.String("config-file")))
// or config.WithEnv/WithConfigDir(path.Join(root, config))/WithZone
// or config.Load(config.WithEmbedded())
logger := log.NewZapLogger(log.BuildZapLogger(cfg.Log))
authorizer, err := authorization.GetAuthorizerFromConfig(&cfg.Global.Authorization)
claimMapper, err := authorization.GetClaimMapperFromConfig(&cfg.Global.Authorization, logger)
audienceMapper, err := authorization.GetAudienceMapperFromConfig(&cfg.Global.Authorization)
s, err := temporal.NewServer(
  temporal.ForServices(services),
  temporal.WithConfig(cfg),
  temporal.WithLogger(logger),
  temporal.InterruptOn(temporal.InterruptCh()),
  temporal.WithAuthorizer(authorizer),
  temporal.WithClaimMapper(...),
  temporal.WithAudienceGetter(...),
)
err = s.Start()
```

2. CHASM engine surface — `chasm/engine.go:16-137`:

```go
type Engine interface {
	StartExecution(
		context.Context,
		ComponentRef,
		func(MutableContext) (RootComponent, error),
		...TransitionOption,
	) (StartExecutionResult, error)
	UpdateWithStartExecution(
		context.Context,
		ComponentRef,
		func(MutableContext) (RootComponent, error),
		func(MutableContext, Component) error,
		...TransitionOption,
	) (EngineUpdateWithStartExecutionResult, error)
	UpdateComponent(
		context.Context,
		ComponentRef,
		func(MutableContext, Component) error,
		...TransitionOption,
	) ([]byte, error)
	ReadComponent(
		context.Context,
		ComponentRef,
		func(Context, Component) error,
		...TransitionOption,
	) error
	PollComponent(
		context.Context,
		ComponentRef,
		func(Context, Component) (bool, error),
		...TransitionOption,
	) ([]byte, error)
	DeleteExecution(
		context.Context,
		ComponentRef,
		DeleteExecutionRequest,
	) error
	// NotifyExecution notifies any PollComponent callers waiting on the execution.
	NotifyExecution(ExecutionKey)
}
```

3. Task handler split — `chasm/task.go:25` + `chasm/context.go:108`:

```go
	SideEffectTaskHandler[C any, T any] interface {
		TaskValidator[C, T]
		Execute(context.Context, ComponentRef, TaskAttributes, T) error
		Discard(context.Context, ComponentRef, TaskAttributes, T) error
		sideEffectTaskHandler()
	}
```

```go
	PureTaskHandler[C any, T any] interface {
		TaskValidator[C, T]
		Execute(MutableContext, C, TaskAttributes, T) error
		pureTaskHandler()
	}
```

```go
type MutableContext interface {
	Context
	TimeSkippingConfigurator

	AddTask(Component, TaskAttributes, any)
	SetRequestLinks(Component, string, []*commonpb.Link) error
	SetUserMetadata(Component, *sdkpb.UserMetadata) error
}
```

4. Persistence record — `proto/internal/temporal/server/api/persistence/v1/workflow_mutable_state.proto:8`:

```proto
message WorkflowMutableState {
  map<int64, ActivityInfo> activity_infos = 1;
  map<string, TimerInfo> timer_infos = 2;
  map<int64, ChildExecutionInfo> child_execution_infos = 3;
  map<int64, RequestCancelInfo> request_cancel_infos = 4;
  map<int64, SignalInfo> signal_infos = 5;
  map<string, ChasmNode> chasm_nodes = 12;
  repeated string signal_requested_ids = 6;
  WorkflowExecutionInfo execution_info = 7;
  WorkflowExecutionState execution_state = 8;
  int64 next_event_id = 9;
  repeated temporal.api.history.v1.HistoryEvent buffered_events = 10;
  Checksum checksum = 11;
}
```
