> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# flyteplugins
**In one sentence:** flyteplugins is the community task-plugin library that maps Flyte task types onto Kubernetes resources, remote web APIs, and cached executions via a shared plugin-machinery framework.
## Key points
- The whole module is described as `Plugins contributed by flyte community` in `flyteplugins/README.md:1-2`.
- Every execution plugin implements `core.Plugin` with `GetID`, `GetProperties`, `Handle`, `Abort`, `Finalize` in `flyteplugins/go/tasks/pluginmachinery/core/plugin.go:38-55`.
- Task progress is reported as `Phase` (`PhaseUndefined` … `PhaseAborted`) plus `PhaseInfo`/`Transition` with `TransitionTypeEphemeral` default in `flyteplugins/go/tasks/pluginmachinery/core/phase.go:20-44` and `flyteplugins/go/tasks/pluginmachinery/core/transition.go:47-55`.
- Plugins are discovered through a singleton `taskPluginRegistry` with `RegisterCorePlugin`, `RegisterK8sPlugin`, `RegisterRemotePlugin`, `RegisterScheme` in `flyteplugins/go/tasks/pluginmachinery/registry.go:22-52`.
- The `fail-fast` core plugin registers `container`, `sidecar`, `container_array`, `hive`, `presto`, `spark`, `pytorch`, sagemaker types and always returns `PhaseInfoFailure("AlwaysFail", …)` in `flyteplugins/go/tasks/pluginmachinery/bundle/fail_fast.go:5-50`.
- Catalog caching is keyed by `catalog.Key{Identifier, CacheVersion, CacheIgnoreInputVars, TypedInterface, InputReader}` with `Get/Put/Update/GetOrExtendReservation/ReleaseReservation` on `catalog.Client` in `flyteplugins/go/tasks/pluginmachinery/catalog/client.go:15-135`.
- Pod/container tasks are built by `plugins/k8s/pod/plugin.go:BuildResource` handling `container`, `pod`, `python`, `raw-container`, `sidecar` types and delegating to `flytek8s.BuildRawPod`/`ApplyFlytePodConfiguration` in `flyteplugins/go/tasks/plugins/k8s/pod/plugin.go:14-60`.
- Log links are assembled by `logs.InitializeLogPlugins` from `LogConfig` (kubernetes/cloudwatch/stackdriver/dynamic/azure/templates) plus per-task `TaskTemplate.Metadata.LogLinks` in `flyteplugins/go/tasks/logs/logging_utils.go:1469-1528` and `flyteplugins/go/tasks/logs/config.go:6-29`.

---
## pluginmachinery/core — Plugin, Phase, Transition
Contract every plugin implements (`flyteplugins/go/tasks/pluginmachinery/core/plugin.go:12-55`):
```go
type PluginEntry struct {
    ID                  TaskType
    RegisteredTaskTypes []TaskType
    LoadPlugin          PluginLoader
    IsDefault           bool
}
type Plugin interface {
    GetID() string
    GetProperties() PluginProperties
    Handle(ctx context.Context, tCtx TaskExecutionContext) (Transition, error)
    Abort(ctx context.Context, tCtx TaskExecutionContext) error
    Finalize(ctx context.Context, tCtx TaskExecutionContext) error
}
```
`PluginProperties` carries `DisableNodeLevelCaching bool` and `GeneratedNameMaxLength *int` (`flyteplugins/go/tasks/pluginmachinery/core/plugin.go:26-31`); `LoadPlugin` rejects `GeneratedNameMaxLength < 8` (`flyteplugins/go/tasks/pluginmachinery/core/plugin.go:57-68`).

Phases (`flyteplugins/go/tasks/pluginmachinery/core/phase.go:20-44`):
```go
const (
    PhaseUndefined Phase = iota
    PhaseNotReady
    PhaseWaitingForResources
    PhaseQueued
    PhaseInitializing
    PhaseRunning
    PhaseSuccess
    PhaseRetryableFailure
    PhasePermanentFailure
    PhaseWaitingForCache
    PhaseAborted
)
```
Helpers: `IsTerminal() = IsFailure()||IsSuccess()||IsAborted()` (`flyteplugins/go/tasks/pluginmachinery/core/phase.go:54-72`). `TaskInfo` carries `Logs`, `CustomInfo`, `ExternalResources`, `OccurredAt` (`flyteplugins/go/tasks/pluginmachinery/core/phase.go:105-130`).

Transition (`flyteplugins/go/tasks/pluginmachinery/core/transition.go:15-55`):
```go
const (
    TransitionTypeEphemeral TransitionType = iota
    TransitionTypeBarrier // deprecated
)
func DoTransition(info PhaseInfo) Transition {
    return DoTransitionType(TransitionTypeEphemeral, info)
}
var UnknownTransition = Transition{TransitionTypeEphemeral, PhaseInfoUndefined}
```

## registry and bundle/fail-fast
Singleton registry (`flyteplugins/go/tasks/pluginmachinery/registry.go:22-32`):
```go
var pluginRegistry = &taskPluginRegistry{}
func PluginRegistry() TaskPluginRegistry { return pluginRegistry }
```
Registration validates required fields and panics when `ID==""`, no task types, or nil loader/plugin (`flyteplugins/go/tasks/pluginmachinery/registry.go:34-100`). K8s registration requires exactly one of `Plugin`/`ClusterPlugin` plus `ResourceToWatch` (`flyteplugins/go/tasks/pluginmachinery/registry.go:60-88`).

Fail-fast handler (`flyteplugins/go/tasks/pluginmachinery/bundle/fail_fast.go:5-41`):
```go
const failFastExecutorName = "fail-fast"
func (h failFastHandler) Handle(ctx context.Context, tCtx core.TaskExecutionContext) (core.Transition, error) {
    // reads TaskReader, returns PhaseInfoFailure("AlwaysFail", "Task [%s] type [%+v] not supported …")
}
```
Registered in `init()` for `container, sidecar, container_array, hive, presto, spark, pytorch, sagemaker_*` with `IsDefault:false` (`flyteplugins/go/tasks/pluginmachinery/bundle/fail_fast.go:43-58`).

## catalog — Key, Client, AsyncClient, cache_service
`Key` and `Metadata` (`flyteplugins/go/tasks/pluginmachinery/catalog/client.go:15-32`):
```go
type Key struct {
    Identifier           *core.Identifier
    CacheVersion         string
    CacheIgnoreInputVars []string
    TypedInterface       *core.TypedInterface
    InputReader          io.InputReader
    CacheKey             string
}
```
`Client` interface: `Get`, `GetOrExtendReservation(ctx,key,ownerID,heartbeatInterval)`, `Put`, `Update`, `ReleaseReservation`, `Get/UpdateReservationCache` (`flyteplugins/go/tasks/pluginmachinery/catalog/client.go:110-135`). `IsNotFound` checks `codes.NotFound` (`flyteplugins/go/tasks/pluginmachinery/catalog/client.go:137-141`).

Async front-end (`flyteplugins/go/tasks/pluginmachinery/catalog/async_client.go:42-212`):
```go
type ResponseStatus uint8
const ( ResponseStatusNotReady ResponseStatus = iota; ResponseStatusReady )
type UploadRequest struct { Key Key; ArtifactData io.OutputReader; ArtifactMetadata Metadata }
type DownloadRequest struct { Key Key; Target io.OutputWriter }
type AsyncClient interface {
    Download(ctx context.Context, requests ...DownloadRequest) (DownloadFuture, error)
    Upload(ctx context.Context, requests ...UploadRequest) (UploadFuture, error)
}
```
`AsyncClientImpl{Reader, Writer workqueue.IndexedWorkQueue}` hashes inputs (`fnv32a`+custom base32) for work-item IDs, queues `NewReaderWorkItem`/`NewWriterWorkItem`, and folds `WorkStatusSucceeded/Failed/NotDone` into `ResponseStatusReady/NotReady` (`flyteplugins/go/tasks/pluginmachinery/catalog/async_client_impl.go:37-90` and `273-359`).

Cache-service client (`flyteplugins/go/tasks/pluginmachinery/catalog/cache_service/client.go:54-87`):
```go
type Client struct { service v2connect.CacheServiceClient; store *storage.DataStore; maxCacheAge time.Duration; reservationCache sync.Map }
func NewClient(httpClient connect.HTTPClient, store *storage.DataStore, baseURL string, maxCacheAge time.Duration, opts ...connect.ClientOption) *Client
func (c *Client) Get(ctx context.Context, key catalog.Key) (catalog.Entry, error)
func (c *Client) Put(...) / Update(...) / GetOrExtendReservation(...) / ReleaseReservation(...)
```
Key format is `fmt.Sprintf("%s-%s-%s-%s", identifierHash, signatureHash, inputsHash, key.CacheVersion)` and requires non-nil `Identifier/TypedInterface/InputReader` (`flyteplugins/go/tasks/pluginmachinery/catalog/cache_service/client.go:2837-2864`).

Catalog config table (`flyteplugins/go/tasks/pluginmachinery/catalog/config.go:11-36`):

| field | json | default |
|---|---|---|
| `ReaderWorkqueueConfig` | `reader` | `MaxRetries:3, Workers:10, IndexCacheMaxItems:10000` |
| `WriterWorkqueueConfig` | `writer` | `MaxRetries:3, Workers:10, IndexCacheMaxItems:10000` |
| `CacheKey.EnforceExecutionProjectDomain` | `enforceExecutionProjectDomain` | `false` |
| `MaxCacheAge` | `maxCacheAge` | `0` (never expires) |

Workqueue (`flyteplugins/go/tasks/pluginmachinery/workqueue/queue.go:20-70`): `WorkStatusNotDone/Succeeded/Failed`, `IndexedWorkQueue{Queue(ctx,id,once), Get(id), Start(ctx)}`, LRU-backed dedup index; `Queue` errors `NOT_STARTED` before `Start`.

## io / ioutils
Interfaces (`flyteplugins/go/tasks/pluginmachinery/io/iface.go:11-101`): `InputReader{Get(ctx)(*core.LiteralMap,error)}`, `OutputReader{IsError,ReadError,IsFile,Exists,Read,DeckExists}`, `OutputWriter{OutputFilePaths; Put(ctx,reader)}`, `OutputFilePaths{GetOutputPrefixPath,GetOutputPath,GetDeckPath,GetErrorPath + RawOutputPaths + CheckpointPaths}`, `ExecutionError{*core.ExecutionError; IsRecoverable bool}`.

`ioutils` helpers present in chunk: `buffered_output_writer.go`, `cached_input_reader.go`, `in_memory_output_reader.go` (`NewInMemoryOutputReader` used by cache-service `Get`), `remote_file_input_reader.go`, `remote_file_output_reader.go`, `remote_file_output_writer.go`, `raw_output_path.go`, `paths.go`, `task_reader.go` (all under `flyteplugins/go/tasks/pluginmachinery/ioutils/`).

## k8s plugin API + flytek8s shared helpers
K8s entry (`flyteplugins/go/tasks/pluginmachinery/k8s/plugin.go:13-35`):
```go
type PluginEntry struct {
    ID TaskType; RegisteredTaskTypes []TaskType
    ResourceToWatch client.Object
    Plugin Plugin; ClusterPlugin ClusterPlugin
    ClusterResourceToWatch client.Object
    IsDefault bool
    CustomKubeClient func(ctx context.Context) (pluginsCore.KubeClient, error)
}
type Plugin interface {
    BuildIdentityResource(ctx, meta) (client.Object, error)
    BuildResource(ctx, tCtx) (client.Object, error)
    GetTaskPhase(ctx, pluginContext, resource) (pluginsCore.PhaseInfo, error)
    GetProperties() PluginProperties
}
```
`ClusterPlugin` variant adds `GetClusterName/BuildClusterResource/BuildClusterIdentityResource/IsClusterReady` with cluster reuse and no owner-reference/finalizer semantics (`flyteplugins/go/tasks/pluginmachinery/k8s/plugin.go:88-120`).

`flytek8s/config` (`flyteplugins/go/tasks/pluginmachinery/flytek8s/config/config.go:1-60`, section key `k8s`): defaults include `DefaultCPURequest=1000m`, `DefaultMemoryRequest=1024Mi`, `DefaultAnnotations={cluster-autoscaler.kubernetes.io/safe-to-evict:false}`, `CoPilot{Image:cr.flyte.org/flyteorg/flyte-binary-v2:latest, CPU:500m, Memory:128Mi, Timeout:1h}`, grace periods (`CreateContainerError:3m`, `ImagePullBackoff:3m`, `TerminatingResource:5m`), `GpuResourceName=nvidia.com/gpu`, plus large `AcceleratorDevices` map (NVIDIA/TPU/Neuron/AMD/Habana spellings). Copilot sidecar builder `FlyteCoPilotContainer(name,cfg,args,volumeMounts)` and `CopilotCommandArgs` construct `/bin/flyte-copilot --storage.*` entrypoint (`flyteplugins/go/tasks/pluginmachinery/flytek8s/copilot.go:20-60`).

## webapi (sync/async) + connector
`webapi.AsyncPlugin` (`flyteplugins/go/tasks/pluginmachinery/webapi/plugin.go:70-110`):
```go
type AsyncPlugin interface {
    GetConfig() PluginConfig
    ResourceRequirements(ctx, tCtx) (namespace, constraints, err error)
    Create(ctx, tCtx) (resourceMeta, optionalResource, err error)
    Get(ctx, tCtx GetContext) (latest Resource, err error)
    Delete(ctx, tCtx DeleteContext) error
    Status(ctx, tCtx StatusContext) (phase pluginsCore.PhaseInfo, err error)
}
```
`PluginEntry{ID, SupportedTaskTypes, PluginLoader, IsDefault, DefaultForTaskTypes}` (`flyteplugins/go/tasks/pluginmachinery/webapi/plugin.go:15-35`). `internal/webapi` provides allocation-token, cache, launcher, monitor wrappers consumed via `CreateRemotePlugin` in registry.

Connector plugin (`flyteplugins/go/tasks/plugins/webapi/connector/plugin.go:27-110`): `const ID = "connector-service"`, `ConnectorService{supportedTaskTypes}`, `Registry map[RegistryKey]*Connector` keyed by `{project,domain,taskTypeName,taskTypeVersion}`, `ResourceWrapper{Phase,Outputs,Message,LogLinks,ConnectorID}`, `Create` renders container-arg templates, resolves `Connection.Secrets` via `secret.GetSecretID`+`SecretManager.Get`, then calls async connector client.

## tasklog + logs
`tasklog` (`flyteplugins/go/tasks/pluginmachinery/tasklog/template.go:11-70`): `MustCreateRegex(varName)` matches `{{\s*[\.$]varName\s*}}` case-insensitively; `defaultRegexes` cover `logName,podName,podUID,namespace,containerName,containerID,hostname,podRFC3339Start/FinishTime,podUnixStart/FinishTime,taskID,taskVersion,taskOrg,taskProject,taskDomain,taskRetryAttempt,nodeID,executionName/Project/Domain/Org,generatedName,agentID,connectorID,runName,actionName`; container-ID `://` prefix is stripped before substitution.

`LogConfig` table (`flyteplugins/go/tasks/logs/config.go:6-29`, defaults `IsKubernetesEnabled:true`, `KubernetesTemplateURI:http://localhost:30082/#!/log/{{ .namespace }}/{{ .podName }}/pod?namespace={{ .namespace }}`):

| json flag | field | meaning |
|---|---|---|
| `cloudwatch-enabled` | `IsCloudwatchEnabled` | enable Cloudwatch links |
| `cloudwatch-region` / `cloudwatch-log-group` / `cloudwatch-template-uri` | `CloudwatchRegion/LogGroup/TemplateURI` | legacy region+group vs template URI |
| `kubernetes-enabled` | `IsKubernetesEnabled` | enable K8s links |
| `kubernetes-url` / `kubernetes-template-uri` | `KubernetesURL/TemplateURI` | legacy console URL vs template URI |
| `stackdriver-enabled` | `IsStackDriverEnabled` | enable GCP links |
| `gcp-project` / `stackdriver-logresourcename` / `stackdriver-template-uri` | `GCPProjectName/StackdriverLogResourceName/StackDriverTemplateURI` | legacy project+resource vs template |
| `dynamic-log-links` | `DynamicLogLinks` | map of dynamic template plugins |
| `templates` / `azure-log-templates` | `Templates/AzureLogTemplates` | static + Azure templates |

`InitializeLogPlugins(cfg,taskTemplate)` prepends `TaskTemplate.Metadata.LogLinks`, then kubernetes/cloudwatch/stackdriver (template URI preferred, legacy URL fallback), then dynamic, azure, and static templates (`flyteplugins/go/tasks/logs/logging_utils.go:1468-1528`). `GetLogsForContainerInPod` returns nil on nil plugin/pod, out-of-range index, or pending pod without statuses; otherwise builds `tasklog.Input{PodName,PodUID,Namespace,ContainerName,ContainerID,LogName,PodRFC3339Start/FinishTime,PodUnixStart/FinishTime,…}` (`flyteplugins/go/tasks/logs/logging_utils.go:1390-1447`); `FlyteEnableVscode=_F_E_VS` gates vscode links (`flyteplugins/go/tasks/logs/logging_utils.go:1382-1387`).

## secrets, utils, misc pluginmachinery
Secrets (`flyteplugins/go/tasks/pluginmachinery/secret/`): fetchers/managers for AWS (`aws_secret_fetcher/manager.go`), Azure (`azure_secret_fetcher/manager/utils.go`), GCP (`gcp_secret_fetcher/manager.go`), Vault, K8s (`k8s_secret_fetcher.go`, `k8s_secrets.go`), embedded (`embedded_secret_manager.go`), plus `secrets_injector.go`, `secrets_pod_mutator.go`, `global_secrets.go`; config section registered under secret config with `SecretManagerType/KVVersion/EmbeddedSecretManagerType` enums. `secretmanager/` holds a smaller `secrets.go` facade with its own `config.go` subsection.

Utils: `utils/dns.go`, `labels.go`, `maps.go`, `marshal_utils.go` (`UnmarshalStructToObj` used by pod/sidecar and connector), `transformers.go`, `error_collection.go`, `utils/secrets/marshaler.go`. `encoding/encoder.go` for task-template value encoding. `gang/gang.go` for gang-scheduling helpers. `gpufault/` (`classify.go`, `fault.go`, `message.go`, `proto.go`, `relevance.go`, `xid.go` + `doc.go`) for GPU fault classification. `google/` (`config.go`, `token_source_factory.go`, `default_token_source_factory.go`, `gke_task_workload_identity_token_source_factory.go`) for GCP auth.

AWS shared layer (`flyteplugins/go/tasks/aws/`): `Config{Region,AccountID,Retries,LogLevel}` under section `aws` with defaults `Region:us-east-2, Retries:3` (`flyteplugins/go/tasks/aws/config.go:21-34`); `Client{GetSession,GetSdkConfig,GetConfig,GetHostName}` singleton with `Init/GetClient/SetClient`, shared-credentials via `AWS_SHARED_CREDENTIALS_FILE`/`AWS_PROFILE` (`flyteplugins/go/tasks/aws/client.go:28-50`, `378-443`). Root plugins config is empty `type Config struct{}` under `plugins` with `MustRegisterSubSection` helper (`flyteplugins/go/tasks/config/config.go:7-31`). Error codes enumerated in `flyteplugins/go/tasks/errors/errors.go:8-22` (`TaskFailedWithError` … `BackOffError`).

## concrete task plugins
- `plugins/k8s/pod` (`ContainerTaskType=container`, `pod`, `python`, `raw-container`, `SidecarTaskType=sidecar`): `BuildResource` branches on `SidecarTaskType v0` (custom `sidecarJob{PodSpec,PrimaryContainerName}`), `SidecarTaskType v1` (custom is PodSpec + `PrimaryContainerKey` in config), else `flytek8s.BuildRawPod` + `ApplyFlytePodConfiguration`; sets `PrimaryContainerKey` annotation for sidecar/single-container and defaults service account (`flyteplugins/go/tasks/plugins/k8s/pod/plugin.go:40-130`).
- `plugins/k8s/spark`: `Config{DefaultSparkConfig:spark-config-default, SparkHistoryServerURL, Features[]{name,spark-config}, LogConfig{mixed,user,system,all-user}, EnablePodTemplate:true, PodTemplateDetectionTimeout:30s}` under `spark` (`flyteplugins/go/tasks/plugins/k8s/spark/config.go:18-42`).
- `plugins/k8s/ray`: `Config{ShutdownAfterJobFinishes:true, TTLSecondsAfterFinished:3600, ServiceType:NodePort, SubmissionMode:K8sJobMode, IncludeDashboard:true, DashboardHost:0.0.0.0, ServiceAccount:default, Defaults{HeadNode/WorkerNode}}` under `ray` (`flyteplugins/go/tasks/plugins/k8s/ray/config.go:33-70`).
- `plugins/k8s/dask`, `plugins/k8s/kfoperators/{common,mpi,pytorch,tensorflow}`, `plugins/k8s/clustered` (build/phase/logs/interconnect/runtime_torch/util), `plugins/awsutils`, `plugins/testing/echo`, `plugins/core/sleep` (`sleepTaskType=core-sleep`, exactly one `DURATION` input, zero outputs; `Handle` returns `PhaseInfoSuccess` immediately when duration is 0 else `PhaseInfoRunning` until elapsed in `flyteplugins/go/tasks/plugins/core/sleep/plugin.go:14-70`).

## Truncated in chunk — not fully evidenced here
The chunk digest truncates long files; claims above avoid their inner contents. Cut files include `logs/logging_utils_test.go`, `catalog/cache_service/client.go` (tail), `flytek8s/config/config.go` (tail past AcceleratorDevices), `flytek8s/pod_helper.go` (1856 lines), `flytek8s/container_helper.go`, `flytek8s/copilot_test.go`, `flytek8s/pod_helper_test.go` (4714 lines), `core/template/template.go`, `catalog/hashing_test.go`, `tasklog/template_test.go`, `plugins/k8s/{ray/ray.go, spark/spark.go, dask/dask.go, kfoperators/*, clustered/*, pod/*_test.go}`, `plugins/webapi/connector/*`, `secret/embedded_secret_manager.go`, all `mocks/mocks.go`, and `tests/end_to_end.go`. Line counts in headings (e.g. `289 source files`) are taken from the chunk index, not re-verified.

**Covers:** `flyteplugins/README.md`, `flyteplugins/go/tasks/aws/`, `flyteplugins/go/tasks/config/`, `flyteplugins/go/tasks/errors/`, `flyteplugins/go/tasks/logs/`, `flyteplugins/go/tasks/pluginmachinery/{bundle,catalog/*,core/*,encoding,flytek8s/*,gang,google,gpufault,internal/webapi,io,ioutils,k8s,registry.go,secret/*,secretmanager,tasklog,utils/*,webapi,workqueue}`, `flyteplugins/go/tasks/plugins/{awsutils,core/sleep,k8s/{clustered,dask,kfoperators/*,pod,ray,spark},testing,webapi/connector}`, `flyteplugins/go/tasks/testdata/`, `flyteplugins/tests/`
