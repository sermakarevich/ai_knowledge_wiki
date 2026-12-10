> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Executor
**In one sentence:** The executor is a Kubernetes operator that watches and reconciles `TaskAction` custom resources to run Flyte tasks in the data plane via pluggable task plugins and reports state to the State/Events service.
## Key points
- The executor is a `controller-runtime` operator that monitors `TaskAction` CRs and drives task execution from queued to completed/failed states (executor/README.md:741).
- The `TaskAction` API tracks progress with `Progressing`/`Succeeded`/`Failed` conditions plus `Queued`, `Initializing`, `Executing` reasons (executor/README.md:751).
- The `TaskActionReconciler` resolves a plugin per `spec.taskType`, executes `Handle`/`Abort`/`Finalize`, persists gob-encoded plugin state, and publishes `ActionEvent`s through a batching `Record` RPC (executor/pkg/controller/taskaction_controller.go:5989).
- Action events are coalesced by `eventBatcher` with bounds `eventBatchMaxSize = 400`, `eventBatchMaxDelay = 25ms`, `eventFlushWorkers = 32`, `eventQueueDepth = 8192` (executor/pkg/controller/event_batcher.go:3406).
- Cache-aware execution does catalog `Get` before launch and `Put`/reservation release after success via `evaluateCacheBeforeExecution`/`finalizeCacheAfterExecution` (executor/pkg/controller/taskaction_cache.go:4951).
- HITL condition actions (`actionType: condition`) have no plugin or pod and transition `Paused → Signaled (Succeeded)` or `TimedOut (Failed)` in `reconcileCondition` (executor/pkg/controller/taskaction_condition.go:5525).
- A `GarbageCollector` runnable paginates terminal `TaskAction`s labeled `flyte.org/termination-status: terminated` and deletes those past `maxTTL` (executor/pkg/controller/garbage_collector.go:3743).
- `Setup` wires manager cache restricted to `flytek8s` managed-label pods, PodTemplate informer, secrets webhook, events/cache clients, plugin registry, reconciler, and GC worker (executor/setup.go:11206).
---
## API — TaskAction CRD
`TaskActionSpec` desired state (executor/api/v1/taskaction_types.go:1041):
```go
RunName string `json:"runName"`
Project string `json:"project"`
Domain string `json:"domain"`
ActionName string `json:"actionName"`
ParentActionName *string `json:"parentActionName,omitempty"`
ActionType string `json:"actionType,omitempty"`
ConditionSpec []byte `json:"conditionSpec,omitempty"`
InputURI string `json:"inputUri,omitempty"`
RunOutputBase string `json:"runOutputBase,omitempty"`
CacheKey string `json:"cacheKey,omitempty"`
TaskType string `json:"taskType,omitempty"`
ShortName string `json:"shortName,omitempty"`
TaskTemplate []byte `json:"taskTemplate,omitempty"`
EnvVars map[string]string `json:"envVars,omitempty"`
Interruptible *bool `json:"interruptible,omitempty"`
PodTemplateName string `json:"podTemplateName,omitempty"`
Group string `json:"group,omitempty"`
```
Condition types and reasons (executor/api/v1/taskaction_types.go:972):
```go
ConditionTypeProgressing TaskActionConditionType = "Progressing"
ConditionTypeSucceeded TaskActionConditionType = "Succeeded"
ConditionTypeFailed TaskActionConditionType = "Failed"
ConditionReasonQueued TaskActionConditionReason = "Queued"
ConditionReasonInitializing TaskActionConditionReason = "Initializing"
ConditionReasonExecuting TaskActionConditionReason = "Executing"
ConditionReasonCompleted TaskActionConditionReason = "Completed"
ConditionReasonRetryableFailure TaskActionConditionReason = "RetryableFailure"
ConditionReasonPermanentFailure TaskActionConditionReason = "PermanentFailure"
ConditionReasonAborted TaskActionConditionReason = "Aborted"
ConditionReasonPluginNotFound TaskActionConditionReason = "PluginNotFound"
ConditionReasonInvalidSpec TaskActionConditionReason = "InvalidSpec"
ConditionReasonPaused TaskActionConditionReason = "Paused"
ConditionReasonSignaled TaskActionConditionReason = "Signaled"
ConditionReasonTimedOut TaskActionConditionReason = "TimedOut"
```
Action-type discriminator (executor/api/v1/taskaction_types.go:1031):
```go
ActionTypeTask = "task"
ActionTypeCondition = "condition"
```
Group/version registration (executor/api/v1/groupversion_info.go:921):
```go
GroupVersion = schema.GroupVersion{Group: "flyte.org", Version: "v1"}
```
CRD is `taskactions.flyte.org`, `scope: Namespaced`, `kind: TaskAction`, `listKind: TaskActionList` (executor/config/crd/bases/flyte.org_taskactions.yaml:1513). Printer columns are `Run`, `Action`, `TaskType`, `Status`, `Age` plus `Progressing`/`Succeeded`/`Failed` (executor/config/crd/bases/flyte.org_taskactions.yaml:1524). Kubebuilder scaffold: `domain: flyte.org`, `repo: github.com/flyteorg/flyte/v2/executor`, resource `flyte.org/v1 TaskAction` namespaced with controller (executor/PROJECT:717).
Entrypoint runs an `app.App{Name: "executor"}` whose `Setup` sets `sc.Port = 0`, `sc.K8sConfig = ctrl.GetConfigOrDie()`, then calls `executor.Setup` (executor/cmd/main.go:1482).

## Controller — reconcile, cache, condition, GC, metrics
Reconciler struct (executor/pkg/controller/taskaction_controller.go:5990):
```go
type TaskActionReconciler struct {
    client.Client
    Scheme *runtime.Scheme
    Recorder events.EventRecorder
    PluginRegistry *plugin.Registry
    DataStore *storage.DataStore
    SecretManager pluginsCore.SecretManager
    ResourceManager pluginsCore.ResourceManager
    CatalogClient catalog.AsyncClient
    Catalog catalog.Client
    eventsClient workflowconnect.EventsProxyServiceClient
    eventBatcher *eventBatcher
    cluster string
    MaxSystemFailures uint32
    RequeueDuration time.Duration
    Clock clock.Clock
    metrics *taskActionMetrics
}
```
Key constants (executor/pkg/controller/taskaction_controller.go:5954):
```go
TaskActionDefaultRequeueDuration = 10 * time.Second
taskActionFinalizer = "flyte.org/plugin-finalizer"
DefaultMaxSystemFailures uint32 = 3
MaxSystemFailuresExceededCode = "MaxSystemFailuresExceeded"
TaskExecutionTimedOutCode = "TaskExecutionTimedOut"
LabelTerminationStatus = "flyte.org/termination-status"
LabelCompletedTime = "flyte.org/completed-time"
LabelValueTerminated = "terminated"
labelTimeFormat = "2006-01-02.15-04"
systemRetryEventVersionBase uint32 = 1 << 30
```
`recordEvent` validates then routes through `eventBatcher.Record` when set, else direct `eventsClient.Record`, preserving at-least-once semantics with server-side `ON CONFLICT DO NOTHING` dedup (executor/pkg/controller/taskaction_controller.go:6018). System-retryable failure is `PhaseRetryableFailure` with `ExecutionError_SYSTEM` (executor/pkg/controller/taskaction_controller.go:6048); requeue honors per-attempt deadline via `timeoutAwareRequeue` (executor/pkg/controller/taskaction_controller.go:6136).
Cache: `cacheReservationHeartbeat()` returns `r.requeueDuration()` (executor/pkg/controller/taskaction_cache.go:4941); owner ID is `namespace/name` (executor/pkg/controller/taskaction_cache.go:5075); serializable tasks use `GetOrExtendReservation` and wait with `PhaseInfoWaitingForCache` when owned by another (executor/pkg/controller/taskaction_cache.go:4979); success writes outputs with `Catalog.Put` and appends `CACHE_POPULATED`/`CACHE_PUT_FAILURE`, releasing reservations on terminal states (executor/pkg/controller/taskaction_cache.go:4997).
Condition: `reconcileCondition` checks `status.signalValue`, then `conditionDeadline` from `CreationTimestamp + conditionSpec.timeout`, else sets `Progressing=True/Paused` and requeues until deadline (executor/pkg/controller/taskaction_condition.go:5525); terminal write uses selective `updateConditionStatus` to avoid erasing concurrent Signal writes (executor/pkg/controller/taskaction_condition.go:5605); timeout code is `ConditionTimedOutCode = "ConditionTimedOut"` (executor/pkg/controller/taskaction_condition.go:5513).
GC: `NewGarbageCollector(c, reader, interval, maxTTL, provider)` requires uncached reader for `Continue` pagination (executor/pkg/controller/garbage_collector.go:3680); `Start` sweeps immediately then ticks (executor/pkg/controller/garbage_collector.go:3697); `collect` lists `MatchingLabels{termination-status: terminated}` with `gcPageSize = 500` (executor/pkg/controller/garbage_collector.go:3726); `shouldDeleteTerminalTaskAction` deletes immediately when `maxTTL <= 0` (executor/pkg/controller/garbage_collector.go:3728). Metrics: `taskaction.gc.deletions{outcome: deleted|already_gone|failed}` and `taskaction.gc.sweep.duration{error}` in ms (executor/pkg/controller/garbage_collector_metrics.go:3849). Controller metrics: `taskaction.crd.size_bytes`, `taskaction.k8s.duration{op: get|update|status_update}`, `taskaction.active{phase}` via cache-backed `cachedPhaseCounter` (executor/pkg/controller/metrics.go:4342).

## Config
Section key `executor` with defaults (executor/pkg/config/config.go:2760):
```go
MetricsBindAddress: ":10254",
HealthProbeBindAddress: ":8081",
LeaderElect: false,
MetricsSecure: true,
EnableHTTP2: false,
EventsService: {URL: "http://localhost:8090"},
CacheService: {URL: "http://localhost:8094"},
Cluster: "",
MaxSystemFailures: 3,
MaxConcurrentReconciles: 512,
RequeueDuration: 10 * time.Second,
GC: {Interval: 30 * time.Minute, MaxTTL: 1 * time.Hour},
```
| Field | JSON | Flag | Default |
|---|---|---|---|
| MetricsBindAddress | `metricsBindAddress` | `metricsBindAddress` | `:10254` |
| HealthProbeBindAddress | `healthProbeBindAddress` | `healthProbeBindAddress` | `:8081` |
| LeaderElect | `leaderElect` | `leaderElect` | `false` |
| MetricsSecure | `metricsSecure` | `metricsSecure` | `true` |
| WebhookCertPath/Name/Key | `webhookCertPath` et al | `webhookCertPath` et al | `tls.crt`/`tls.key` |
| MetricsCertPath/Name/Key | `metricsCertPath` et al | `metricsCertPath` et al | `tls.crt`/`tls.key` |
| EnableHTTP2 | `enableHTTP2` | `enableHTTP2` | `false` |
| EventsService | `eventsService` | `eventsService.url` + auth | `http://localhost:8090` |
| CacheService | `cacheService` | `cacheService.url` + auth | `http://localhost:8094` |
| Cluster | `cluster` | `cluster` | `""` |
| DefaultK8sServiceAccount | `defaultK8sServiceAccount` | `defaultK8sServiceAccount` | `""` |
| MaxSystemFailures | `maxSystemFailures` | `maxSystemFailures` | `3` |
| MaxConcurrentReconciles | `maxConcurrentReconciles` | (setup arg) | `512` |
| RequeueDuration | `requeueDuration` | `requeueDuration` | `10s` |
| GC.Interval | `gc.interval` | `gc.interval` | `30m` (0 disables) |
| GC.MaxTTL | `gc.maxTTL` | `gc.maxTTL` | `1h` (<=0 immediate) |
Task-plugin routing (executor/pkg/config/task_plugin_config.go:3363):
```go
type TaskPluginConfig struct {
    DefaultForTaskTypes map[string]string `json:"default-for-task-types"`
}
```
read from `tasks.task-plugins` via `GetTaskPluginConfig()` / `SetTaskPluginConfig()` (executor/pkg/config/task_plugin_config.go:3371).

## Plugin — registry, execution context, k8s manager
`Registry.Initialize` loads k8s plugins wrapped in `PluginManager` plus core plugins via `LoadPlugin`, then applies `default-for-task-types` overrides; `ResolvePlugin(taskType)` falls back to default (executor/pkg/plugin/registry.go:8087). K8s entries with `ClusterPlugin != nil` are skipped as unsupported (executor/pkg/plugin/registry.go:8097).
`ComputeActionOutputPath(ctx, namespace, name, runOutputBase, actionName, attempt)` builds `<scheme>://<bucket>/<shard>/<rest>/<actionName>/<attempt>` with a 2-char base-36 shard from `namespace/name` after the bucket (executor/pkg/plugin/task_exec_context.go:8757). `NewTaskExecutionContext` uses inline `TaskTemplate`, strips trailing `inputs.pb` from `InputURI`, defaults attempt 0→1, and sets previous checkpoint only from attempt ≥2 (executor/pkg/plugin/task_exec_context.go:8811).
Metadata (executor/pkg/plugin/task_exec_metadata.go:9078): env `ACTION_NAME`, `RUN_NAME`, `_U_RUN_BASE`, `_U_ORG_NAME=local` merged with `spec.envVars` without clobber; labels `run`, `action`, `attempt`, `task-name` plus managed/secret-scope labels; `generatedName = <ta.Name>-<retry>` (executor/pkg/plugin/task_exec_metadata.go:9184); `attemptToRetry`: 0/1→0 else attempt-1 (executor/pkg/plugin/task_exec_metadata.go:9189); service account prefers `securityContext.runAs.k8sServiceAccount` else `DefaultK8sServiceAccount` (executor/pkg/plugin/task_exec_metadata.go:9070).
`PluginStateManager` gob-encodes state; `Put` overwrites, `Reset` clears, `GetNewState` reports what controller persists to `status.pluginState` (executor/pkg/plugin/state_manager.go:8533). No-op hosts: `noopResourceManager` grants all allocations (`executor-noop-resource-manager`) (executor/pkg/plugin/resource_manager.go:8352); `noopSecretManager.Get` always errors (executor/pkg/plugin/secret_manager.go:8430). `PluginManager` launch maps `AlreadyExists` to wait/fail paths, `Forbidden→RetryableFailure(RuntimeFailure)`, `TooLarge→Failure(EntityTooLarge)`, `Invalid→Failure(InvalidResource)`, `BadRequest→Failure(BadRequest)` (executor/pkg/plugin/k8s/plugin_manager.go:7569). Event watcher caches `eventsv1.Event` by `(namespace,name,kind)` with `RegardingUID` and `LastObservedAt` watermarks (executor/pkg/plugin/k8s/event_watcher.go:7084). Bundled imports load `sleep`, `dask`, `mpi`, `pytorch`, `tensorflow`, `ray`, `spark` (executor/plugins/loader.go:11110); setup additionally imports `clustered` and `pod` and registers the connector webapi plugin before snapshotting the registry (executor/setup.go:11215).

## Webhook — pod mutation and certs
Always serves secrets mutator plus optional pod/node mutators, each as its own `MutatingWebhook` with own path/selector (executor/pkg/webhook/pod.go:10749). Secrets webhook name `flyte-pod-webhook.flyte.org` served at `/mutate--v1-pod` and `/mutate--v1-pod/secrets` (executor/pkg/webhook/pod.go:10831). Generic handler paths `/mutate--v1-pod/<id>` and `/mutate--v1-node/<id>` (executor/pkg/webhook/handler.go:10036). `Setup` inits certs, creates mutator, creates/updates `MutatingWebhookConfiguration`, registers handlers before `mgr.Start()` (executor/pkg/webhook/entrypoint.go:9861). `InitCerts` keeps an existing Secret when CA/server/key are consistent, unexpired, valid for service DNS names; else regenerates immutable Secret; `LocalCert` writes to cert dir (executor/pkg/webhook/init_cert.go:10221). Cert keys `ca.crt`, `tls.crt`, `tls.key`; renewal window 30d; 99-year self-signed certs (executor/pkg/webhook/init_cert.go:10197). Cache invalidation server `POST /invalidate-secret` with `{org,domain,project,name}` stays cluster-internal unauthenticated (executor/pkg/webhook/cache_invalidation_server.go:9684).

## Deploy / operate
Image builds from `golang:1.26.5` copying only `executor/` + `gen/`, `go build -a -o manager executor/cmd/main.go`, runtime `gcr.io/distroless/static:nonroot` as `65532:65532` with `ENTRYPOINT ["/manager"]` (executor/Dockerfile:425). Manager Deployment runs `/manager --leader-elect --health-probe-bind-address=:8081`, probes `/healthz`/`/readyz` on 8081, limits `500m/128Mi`, requests `10m/64Mi`, `runAsNonRoot` (executor/config/manager/manager.yaml:2211). RBAC `manager-role` allows pods plus `taskactions`, `taskactions/finalizers`, `taskactions/status` (executor/config/rbac/role.yaml:2521). Metrics Service `:8443→8443` HTTPS (executor/config/default/metrics_service.yaml:2115); default kustomization namespace `executor-system`, prefix `executor-` (executor/config/default/kustomization.yaml:1868). `Setup` restricts pod cache by managed label, syncs PodTemplate informer with 2m timeout, wires OTEL `executor` providers, events/cache HTTP clients, async catalog client, reconciler with `MaxConcurrentReconciles`, and GC when `Interval>0` (executor/setup.go:11248).
`make` targets include `manifests`, `generate`, `fmt`, `vet`, `test`, `test-e2e`, `build`, `run`, `docker-build`, `deploy`, `install` (executor/Makefile:505). Sample CR `taskaction-sample` with `runName: sample-run`, `actionName: sample-task` shows `kubectl get taskactions` `Completed` (executor/DEVELOPMENT.md:380).

**Covers:** `executor/api/v1/`, `executor/cmd/main.go`, `executor/config/`, `executor/pkg/config/`, `executor/pkg/controller/`, `executor/pkg/plugin/`, `executor/pkg/plugin/k8s/`, `executor/pkg/webhook/`, `executor/plugins/loader.go`, `executor/setup.go`, `executor/Dockerfile`, `executor/Makefile`, `executor/README.md`, `executor/DEVELOPMENT.md`, `executor/PROJECT`, `executor/test/`

*Truncation note: the chunk elides the tail of `executor/api/v1/taskaction_types.go` (from `TimeoutAt`, chunk:1245), `executor/config/crd/bases/flyte.org_taskactions.yaml` (chunk:1781), `executor/pkg/controller/taskaction_cache_test.go` (chunk:5473), `executor/pkg/controller/taskaction_controller.go` (chunk:6217), `executor/pkg/controller/taskaction_controller_test.go` (chunk:6601), `executor/pkg/plugin/k8s/plugin_manager.go` (chunk:7712), `executor/pkg/plugin/k8s/plugin_manager_test.go` (chunk:8036), `executor/setup.go` (chunk:11406), and `executor/test/e2e/e2e_test.go` (chunk:11885); claims above use only visible lines and do not guess elided contents.*
