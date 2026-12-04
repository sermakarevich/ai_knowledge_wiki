> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Service
**In one sentence:** The `service/` tree hosts Temporal's four runtime server roles — frontend (public API gateway), history (workflow state machine), matching (task dispatch), and worker (background system workflows) — each wired as an `fx` module with its own gRPC `Service`, `Handler`, and `Config`.
## Key points
- The frontend exposes three gRPC APIs under one process: `WorkflowServiceName`, `OperatorServiceName`, and `AdminServiceName` constants with `Handler`/`OperatorHandler` interfaces requiring `Start()`/`Stop()` lifecycle (`service/frontend/interface.go:8`).
- `AdminHandler` (with `NewAdminHandlerArgs`, `NewAdminHandler`, `Start`/`Stop`, `DeepHealthCheck`) proxies admin operations such as `AddSearchAttributes`/`RemoveSearchAttributes` through a local operator client and aggregates history-host health via `historyHealthChecker` (`service/frontend/admin_handler.go:92`).
- `validateClusterNotInUseByNamespaces` blocks `RemoveRemoteCluster` only when one active multi-cluster, non-deleted namespace lists both the current cluster and the removed cluster (`service/frontend/cluster_removal_validation.go:687`).
- Frontend admission control is table-driven: `ExecutionAPICountLimitOverride` (long-running token costs), `PollTaskAPISet` (wait-for-token polls), and `APIToPriority`/`VisibilityAPIToPriority`/`NamespaceReplicationInducingAPIToPriority` priority maps P0–P3 (`service/frontend/configs/quotas.go:745`).
- The frontend `healthCheckerImpl.Check` fans out `DeepHealthCheck` to every history host from the membership resolver and marks the service `NOT_SERVING` once the unhealthy-host fraction reaches `hostFailurePercentage` (`service/frontend/health_check.go:1968`).
- Matching's `Engine` interface (`AddWorkflowTask`, `AddActivityTask`, `PollWorkflowTaskQueue`, `PollActivityTaskQueue`, `DispatchNexusTask`, Nexus endpoint CRUD, versioning rules) is served by `Handler` over `matchingservice`, with `Service.Start`/`Stop` handling registration, health status, and membership-ring eviction with drain (`service/matching/matching_engine_interfaces.go:10`, `service/matching/service.go:21`).
- History owns workflow state: `history_engine.go` dispatches to per-operation packages under `service/history/api/` (e.g. `addtasks`, `queryworkflow`, `multioperation`, `replication`), while `service/history/queues/` provides the durable queue framework (`executable`, `queue_immediate`/`queue_scheduled`, `reader_group`, `rescheduler`) behind the transfer/timer/visibility/archival/outbound executors (`service/history/history_engine.go:1`).
- The worker `Service` hosts cluster background processing — replicator, archiver, scanner, scheduler, batcher, DLQ, parent-close-policy, namespace-deletion, worker-deployment, and migration workflows — and shared plumbing (`PersistenceLazyLoadedServiceResolver`, `NewPersistenceRateLimitingParams`, `GrpcServerOptionsProvider`) lives in `service/fx.go` (`service/worker/service.go:40`, `service/fx.go:22`).
---
## Frontend gateway (`service/frontend/`)
Public entry point for Workflow/Operator/Admin gRPC plus HTTP (Nexus, OpenAPI). Verbatim service names:

```
const (
	WorkflowServiceName = "temporal.api.workflowservice.v1.WorkflowService"
	OperatorServiceName = "temporal.api.operatorservice.v1.OperatorService"
	AdminServiceName    = "temporal.api.adminservice.v1.AdminService"
)
```
(`service/frontend/interface.go:8`)

`Handler` / `OperatorHandler` (`service/frontend/interface.go:16`):

```
Handler interface {
	workflowservice.WorkflowServiceServer
	GetConfig() *Config
	Start()
	Stop()
}
```

`AdminHandler` struct carries every dependency explicitly (`service/frontend/admin_handler.go:92`):

```
AdminHandler struct {
	adminservice.UnimplementedAdminServiceServer
	status int32
	logger                     log.Logger
	numberOfHistoryShards      int32
	config                     *Config
	namespaceReplicationQueue  persistence.NamespaceReplicationQueue
	taskManager                persistence.TaskManager
	historyClient              historyservice.HistoryServiceClient
	namespaceRegistry          namespace.Registry
	clusterMetadata            cluster.Metadata
	healthServer               *health.Server
	historyHealthChecker       HealthChecker
	chasmRegistry              *chasm.Registry
	schedulerClient            schedulerpb.SchedulerServiceClient
	...
}
```

Constructor and lifecycle (`service/frontend/admin_handler.go:169`):

```
func NewAdminHandler(args NewAdminHandlerArgs, namespaceDLQHandler nsreplication.DLQMessageHandler) *AdminHandler
func (adh *AdminHandler) Start()  // sets AdminServiceName -> SERVING
func (adh *AdminHandler) Stop()   // sets AdminServiceName -> NOT_SERVING
func (adh *AdminHandler) DeepHealthCheck(ctx, _) // fans out via historyHealthChecker.Check
```

Search-attribute admin calls delegate to the operator service (`service/frontend/admin_handler.go:262`):

```
operatorClient, err := adh.clientFactory.NewLocalOperatorClientWithTimeout(operator.DefaultTimeout)
_, err = operatorClient.AddSearchAttributes(ctx, &operatorservice.AddSearchAttributesRequest{...})
```

Cluster-removal guard (`service/frontend/cluster_removal_validation.go:687`):

```
func validateClusterNotInUseByNamespaces(
	namespaceRegistry namespace.Registry,
	currentClusterName string,
	clusterName string,
) error
```

It skips single-cluster namespaces and `NAMESPACE_STATE_DELETED`, and returns `FailedPrecondition` (`"cannot remove cluster %q: still referenced by namespace %q"`) only when `ns.IsOnCluster(currentClusterName) && ns.IsOnCluster(clusterName)` (`service/frontend/cluster_removal_validation.go:692`).

Quota tables (`service/frontend/configs/quotas.go:730`):

| Symbol | Job |
|---|---|
| `ExecutionAPICountLimitOverride` | token cost per long-running API (polls, `QueryWorkflow`, `UpdateWorkflowExecution`, Nexus dispatch) |
| `PollTaskAPISet` | poll APIs that block for a rate-limit token when `FrontendPollWaitForNamespaceRateLimitToken` is on |
| `APIToPriority` | P0 system / P1 events+progress / P2 state-change / P3 status-query priorities |
| `VisibilityAPIToPriority`, `NamespaceReplicationInducingAPIToPriority` | separate priority lanes for visibility and namespace-replication-inducing APIs |

Health fan-out (`service/frontend/health_check.go:1938`):

```
func NewHealthChecker(historyServiceName primitives.ServiceName, membershipMonitor membership.Monitor,
	hostFailurePercentage dynamicconfig.FloatPropertyFn,
	healthCheckFn func(ctx, hostAddress) (*historyservice.DeepHealthCheckResponse, error),
	logger log.Logger) HealthChecker
func (h *healthCheckerImpl) Check(ctx) (HealthCheckResult, error)
func calculateStateAndUnenforcedState(hostDetails []*healthspb.HostHealthDetail, failureProportionThreshold float64)
```

`Check` returns `NOT_SERVING` with `"no available hosts in membership"` when the resolver is empty, and per-host failures become `NOT_SERVING` host details with `CheckTypeHostAvailability` (`service/frontend/health_check.go:1981`).

Wiring is an `fx` module (`service/frontend/fx.go:1361`): `var Module = fx.Options(resource.Module, chasmtests.Module, scheduler.Module, workerdeployment.Module, fx.Provide(MuxRouterProvider), fx.Provide(ConfigProvider), ... fx.Provide(HandlerProvider), fx.Provide(AdminHandlerProvider), fx.Provide(OperatorHandlerProvider), fx.Provide(NewServiceProvider), fx.Invoke(ServiceLifetimeHooks), ...)`. `GrpcServerOptionsProvider` builds keepalive policy plus the ordered unary-interceptor chain (service-error, namespace-log/validator/handover, routing-key, redirection, telemetry, retryable, rate-limit, health, SDK-version, caller-info, auth, error-masking) (`service/frontend/fx.go:1516`). Other files in this module: `namespace_handler.go` (namespace CRUD), `operator_handler.go`, `nexus_handler.go` + `nexus_operation_http_handler.go` + `nexus_completion_http_handler.go` + `nexus_endpoint_client.go`, `task_reachability.go`, `version_checker.go`, `validators.go`, `errors.go` (shared `serviceerror` sentinels such as `errInvalidTaskToken`, `errWorkflowIDNotSet`), `experiments.go` (`ChasmSchedulerExperiment = "chasm-scheduler"`).

## History (`service/history/`)
Durable workflow-state owner: sharded `history_engine.go` dispatches each RPC to a focused subpackage under `service/history/api/` (125 files: `addtasks`, `queryworkflow`, `multioperation`, `reapplyevents`, `recordactivitytaskheartbeat`, `recordworkflowtaskstarted`, `signalwithstartworkflow`, `startworkflow`, `replication`, `replicationadmin`, `getworkflowexecutionhistory*`, `describeworkflow`, `describemutablestate`, `deleteworkflow`, `pauseactivity`/`pauseworkflow`, `pollupdate`, `polltimeskipping`, `resetactivity`, `refreshworkflow`, `isactivitytaskvalid`/`isworkflowtaskvalid`, `listtasks`, `listqueues`, `getdlqtasks`, `deletedlqtasks`, `create_workflow_util`, `command_attr_validator`, `consistency_checker`, `get_history_util`, `get_workflow_util`, `link_util`, `namespace.go`). The engine file's import list is itself the dispatch table (`service/history/history_engine.go:40`). `handler.go` (2727 lines) is the gRPC front door; `service.go` holds `Service{handler, visibilityManager, config, server, logger, grpcListener, membershipMonitor, metricsHandler, healthServer, readinessCancel, chasmRegistry}` (`service/history/service.go:20`). Execution paths: transfer/timer/visibility/archival/outbound queue factories plus active and standby executors (e.g. `transfer_queue_active_task_executor.go`, `timer_queue_standby_task_executor.go`), `ndc_*` standby/replication utils, `workflow/` cache/mutable-state, `shard/`, `hsm/`, `vclock/`, `events/`, `historybuilder/`, `deletemanager/`, `archival/`, `circuitbreakerpool/`, `chasm_engine.go`, `statemachine_environment.go`, `workflow_rebuilder.go`, `deep_health_check.go`. The durable queue framework under `service/history/queues/` provides `executable.go`, `queue_immediate.go`/`queue_scheduled.go`/`memory_scheduled_queue.go`, `reader.go`/`reader_group.go`/`reader_quotas.go`, `scheduler.go`, `rescheduler.go`, `grouper.go`, `mitigator.go`, `dlq_writer.go`, `range.go`/`slice.go`, and active/standby executors.

## Matching (`service/matching/`)
Task-queue dispatch: `matching_engine.go` (4023 lines) behind the `Engine` interface (`service/matching/matching_engine_interfaces.go:10`), exposed via `Handler{engine, config, metricsHandler, logger, startWG, throttledLogger, namespaceRegistry, workersRegistry}` (`service/matching/handler.go:33`). `Service` registers `matchingservice` + health and drains via membership-ring eviction on `Stop` (`service/matching/service.go:21`). Task-queue machinery: `task_queue_partition_manager.go`, `physical_task_queue_manager.go`, `pri_matcher.go`/`pri_task_reader.go`/`pri_task_writer.go`/`pri_forwarder.go`/`pri_backlog_manager.go`, fair-fairness counterparts (`fair_task_reader.go`, `fair_backlog_manager.go`, `fair_level.go`, `fairness_util.go`), `user_data_manager.go` + versioning (`version_sets.go`, `version_rule_helpers.go`), `forwarder`, `poller_history.go`, `task.go` + `task_validation.go`, `db.go`, `liveness.go`, `ratelimit_manager.go`, `scale_manager.go` + `simple_partition_scaler.go`, `reachability.go`, Nexus (`nexus_endpoint_client.go`, `DispatchNexusTask`), `workers/` (query engine, metrics emitter), `counter/`, `configs/quotas.go`, `hooks/task_lifecycle_hooks.go`.

## Worker (`service/worker/`)
Background system workflows hosted by `Service`, documented as "Replicator: Handles applying replication tasks generated by remote clusters. Archiver: Handles archival of workflow histories." (`service/worker/service.go:40`). Subpackages: `scanner/` (executions, taskqueue, history, build_ids, scheduleinvariants, executor), `scheduler/` (workflow, activities, spec, calendar, buffer, query), `batcher/`, `replicator/` (replication message processor), `parentclosepolicy/`, `migration/` (handover/catchup/force-replication), `deletenamespace/`, `workerdeployment/` (deployment + version workflows, replaytester), `dlq/`, `dummy/`, `common/` (chasm utils), plus `pernamespaceworker.go`, `worker.go`, `fx.go`.

## Shared service plumbing (`service/fx.go`)
`PersistenceLazyLoadedServiceResolver` (atomic `membership.ServiceResolver` set post-start by `initPersistenceLazyLoadedServiceResolver`), `PersistenceRateLimitingParams` built by `NewPersistenceRateLimitingParams` from host/namespace cluster-aware quota calculators, and `GrpcServerOptionsProvider`/`getUnaryInterceptors` (service-error, metrics context inject/propagate, telemetry, namespace-rate-limit, rate-limit, context-metadata, fault-injection, retryable) (`service/fx.go:22`).

## Chunk completeness
The chunk holds 950 files across `service/frontend` (44), `service/history` (666), `service/matching` (103), `service/worker` (136), and `service/fx.go`; 269 of them carry a `(truncated, … more characters)` marker so only their leading excerpts are visible. Files cited above that are truncated in the chunk — contents beyond the shown excerpts are not claimed: `service/frontend/admin_handler.go`, `service/frontend/configs/quotas.go`, `service/frontend/errors.go`, `service/frontend/fx.go`, `service/frontend/namespace_handler.go`, `service/frontend/nexus_handler.go`, `service/frontend/nexus_operation_http_handler.go`, `service/frontend/nexus_completion_http_handler.go`, `service/frontend/nexus_endpoint_client.go`, `service/frontend/operator_handler.go`, `service/frontend/remote_cluster_lifecycle_events.go`, `service/frontend/service.go`, `service/frontend/http_api_server.go`, `service/history/history_engine.go`, `service/history/handler.go`, `service/history/api/queryworkflow/api.go`, `service/history/api/command_attr_validator.go`. Fully visible short files used verbatim: `service/frontend/interface.go`, `service/frontend/experiments.go`, `service/frontend/cluster_removal_validation.go`, `service/frontend/health_check.go`, `service/matching/service.go`, `service/matching/matching_engine_interfaces.go`, `service/history/service.go`, `service/history/README.md`, `service/fx.go`.

**Covers:** `service/frontend/`, `service/history/`, `service/matching/`, `service/worker/`, `service/fx.go`
