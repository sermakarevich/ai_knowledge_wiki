[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# actions
**In one sentence:** The `actions` service exposes Enqueue/Update/Watch/Abort/Signal over ConnectRPC and persists each action as a `TaskAction` custom resource in Kubernetes, bridging SDK runtimes and the internal run service.
## Key points
- The standalone binary `actions-service` initializes a Kubernetes client and delegates to `actions.Setup` with `sc.Host`/`sc.Port` from config (`actions/cmd/main.go:21`, `actions/cmd/main.go:30`, `actions/setup.go:2598`).
- Default configuration binds `0.0.0.0:8091`, uses namespace `flyte` with QPS `1000`/burst `2000`, `WatchBufferSize 1000` with `WatchWorkers 100`, run-service URL `http://localhost:8090`, and bloom-filter size `1 << 23` (`actions/config/config.go:61`, `actions/config/config.go:74`).
- `ActionsClient.Enqueue` creates a `TaskAction` CR for `Action_Task` and `Action_Condition`, and for `Action_Trace` only calls `runClient.RecordAction` plus a local succeeded notification (`actions/k8s/client.go:634`, `actions/k8s/client.go:643`, `actions/k8s/client.go:678`, `actions/k8s/client.go:718`).
- `Signal` writes a concrete bool/int/float/str `core.Literal` into `status.signalValue/signalledBy/signalledAt` on a paused condition CR while the reconciler owns the phase transition (`actions/k8s/client.go:806`, `actions/service/actions_service.go:1609`).
- `AbortAction` gets then deletes the named `TaskAction` so Kubernetes OwnerReferences cascade to descendants, and `PutStatus` updates only `attempts`/`cacheStatus` via the status subresource (`actions/k8s/client.go:750`, `actions/k8s/client.go:768`).
- `WatchForUpdates` subscribes before listing, sends an initial child snapshot plus a `ControlMessage{Sentinel:true}`, then streams live `ActionUpdate`s with error mapping for FAILED/TIMED_OUT (`actions/service/actions_service.go:1690`, `actions/service/actions_service.go:1694`, `actions/service/actions_service.go:1711`).
- Watch fan-out shards `watch.Event`s by TaskAction name across `numWorkers` channels with per-action coalescing via `dispatchedActions`, deduplicates `RecordAction` with a mandatory `OppoBloomFilter`, and scopes subscriptions by `(run, parent action)` (`actions/k8s/client.go:584`, `actions/k8s/client.go:601`, `actions/k8s/client.go:618`).
---
## Entrypoint — `actions/cmd/main.go`
Bootstraps `app.App{Name:"actions-service"}` and wires Kubernetes into `actions.Setup` (`actions/cmd/main.go:21`):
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
**Covers:** `actions/cmd/main.go`

## Configuration — `actions/config`
`Config` holds server, Kubernetes, watch, run-service, and dedup settings (`actions/config/config.go:84`):
```go
type Config struct {
    Server ServerConfig `json:"server"`
    Kubernetes app.K8sConfig `json:"kubernetes"`
    WatchBufferSize int `json:"watchBufferSize" pflag:",Buffer size for watch channels"`
    WatchWorkers int `json:"watchWorkers" pflag:",Number of parallel worker goroutines for processing watch events"`
    RunService serviceclient.ServiceConfig `json:"runService" pflag:",Internal run service client configuration"`
    RecordFilterSize int `json:"recordFilterSize" pflag:",Size of the oppo bloom filter for deduplicating RecordAction calls"`
}
type ServerConfig struct {
    Port int `json:"port" pflag:",Port to bind the HTTP server"`
    Host string `json:"host" pflag:",Host to bind the HTTP server"`
}
```
Defaults are registered under section key `actions` (`actions/config/config.go:57`, `actions/config/config.go:61`):
| JSON key | Default | Flag description |
|---|---|---|
| `server.port` | `8091` | Port to bind the HTTP server (`actions/config/config.go:63`, `actions/config/config_flags.go:173`) |
| `server.host` | `"0.0.0.0"` | Host to bind the HTTP server (`actions/config/config.go:64`, `actions/config/config_flags.go:174`) |
| `kubernetes.namespace` | `"flyte"` | Kubernetes namespace (`actions/config/config.go:67`, `actions/config/config_flags.go:176`) |
| `kubernetes.qps` | `1000` | Maximum queries per second to the Kubernetes API server (`actions/config/config.go:68`, `actions/config/config_flags.go:177`) |
| `kubernetes.burst` | `2000` | Maximum burst above QPS (`actions/config/config.go:69`, `actions/config/config_flags.go:178`) |
| `kubernetes.timeout` | `"30s"` | Request timeout for Kubernetes API server calls (`actions/config/config.go:70`, `actions/config/config_flags.go:179`) |
| `watchBufferSize` | `1000` | Buffer size for watch channels (`actions/config/config.go:74`, `actions/config/config_flags.go:181`) |
| `watchWorkers` | `100` | Number of parallel worker goroutines; same TaskAction always routes to same worker (`actions/config/config.go:75`, `actions/config/config_flags.go:182`) |
| `runService.url` | `"http://localhost:8090"` | Internal run service base URL (`actions/config/config.go:76`, `actions/config/config_flags.go:183`) |
| `recordFilterSize` | `1 << 23` | Size of the oppo bloom filter for deduplicating RecordAction calls; ~8M actions / 64 MB (`actions/config/config.go:78`, `actions/config/config_flags.go:191`) |

Auth sub-flags under `runService.auth.*` expose `type`, `issuerUrl`, `clientId`, `clientSecret`, `clientSecretFile`, `scopes`, `audience` (`actions/config/config_flags.go:184`, `actions/config/service_config_test.go:484`).
**Covers:** `actions/config/config.go`, `actions/config/config_flags.go`, `actions/config/config_flags_test.go`, `actions/config/service_config_test.go`

## Kubernetes client — `actions/k8s/client.go`
`ActionUpdate` is the internal fan-out record carried inline for conditions (`actions/k8s/client.go:545`):
```go
type ActionUpdate struct {
    ActionID         *common.ActionIdentifier
    ParentActionName string
    StateJSON        string
    Phase            common.ActionPhase
    OutputUri        string
    IsDeleted        bool
    TaskType         string
    ShortName        string
    ErrorState       *executorv1.ErrorState
    SignalValue *core.Literal
}
```
`ActionsClient` owns the K8s client, shared cache, run client, bloom filter, subscriber map, and sharded worker pool (`actions/k8s/client.go:565`):
```go
type ActionsClient struct {
    k8sClient   client.WithWatch
    sharedCache ctrlcache.Cache
    namespace  string
    bufferSize int
    runClient  workflowconnect.InternalRunServiceClient
    recordedFilter fastcheck.Filter
    mu sync.RWMutex
    subscribers map[string]map[chan *ActionUpdate]struct{}
    stopCh      chan struct{}
    watching    bool
    numWorkers int
    workerChs  []chan watch.Event
    dispatchedActions   map[string]struct{}
    dispatchedActionsMu sync.Mutex
    getLatest func(ctx context.Context, name string) (*executorv1.TaskAction, bool, error)
}
```
Constructor enforces `recordFilterSize > 0` and non-nil metrics scope, then builds the `OppoBloomFilter` under `actions_filter` (`actions/k8s/client.go:601`):
```go
func NewActionsClient(k8sClient client.WithWatch, sharedCache ctrlcache.Cache, namespace string, bufferSize int, numWorkers int, runClient workflowconnect.InternalRunServiceClient, recordFilterSize int, scope promutils.Scope) (*ActionsClient, error)
```
`Enqueue(ctx, action, runSpec)` switches on `Action_Task` / `Action_Condition` / `Action_Trace` (`actions/k8s/client.go:634`): task branch ensures the namespace, builds `newTaskActionCR(actionID, ActionTypeTask, isRoot)`, sets parent ownership or applies `RunSpec`, then `buildActionSpec`, `extractTaskCacheKey`, `embedTaskTemplate`, and `Create` (`actions/k8s/client.go:643`); condition branch validates declared type, marshals `ConditionSpec` via `proto.Marshal(cond)`, and treats `AlreadyExists` as idempotent skip (`actions/k8s/client.go:678`, `actions/k8s/client.go:710`); trace branch calls `RecordAction` with `RecordActionRequest_Trace` and notifies subscribers with `ACTION_PHASE_SUCCEEDED` (`actions/k8s/client.go:718`).
`AbortAction(ctx, actionID, reason)` gets and deletes the CR (`actions/k8s/client.go:750`); `PutStatus(ctx, actionID, attempt, status)` skips no-op attempts/cacheStatus writes and updates the status subresource (`actions/k8s/client.go:768`); `Signal(ctx, actionID, value, signalledBy)` requires a concrete primitive literal and marshals it before the retry update (`actions/k8s/client.go:806`).

Truncated in chunk — not guessed: `actions/k8s/client.go` cuts off mid-`Signal` at `return re` (`actions/k8s/client.go:818`), omitting ~33266 further characters (watch loop, `notifyRunService`, `buildActionUpdate`, `GetPhaseFromConditions`, listing/naming helpers); `actions/k8s/client_test.go` (1198 lines) is partially shown with its middle omitted; `actions/service/mocks/mocks.go` (573 lines) is cut in its tail after `Signal` mocks.
**Covers:** `actions/k8s/client.go`, `actions/k8s/client_condition_test.go`, `actions/k8s/client_subscribe_test.go`, `actions/k8s/client_test.go`

## Service API — `actions/service`
Handler struct and interface (`actions/service/actions_service.go:1604`, `actions/service/interfaces.go:2182`):
```go
type ActionsService struct {
    client ActionsClientInterface
}
type ActionsClientInterface interface {
    Enqueue(ctx context.Context, action *actions.Action, runSpec *task.RunSpec) error
    PutStatus(ctx context.Context, actionID *common.ActionIdentifier, attempt uint32, status *workflow.ActionStatus) error
    AbortAction(ctx context.Context, actionID *common.ActionIdentifier, reason *string) error
    Signal(ctx context.Context, actionID *common.ActionIdentifier, value *core.Literal, signalledBy string) error
    ListChildActions(ctx context.Context, parentActionID *common.ActionIdentifier) ([]*executorv1.TaskAction, error)
    Subscribe(runName, parentActionName string) chan *k8s.ActionUpdate
    Unsubscribe(runName, parentActionName string, ch chan *k8s.ActionUpdate)
    StartWatching(ctx context.Context) error
    StopWatching()
}
```
- `Enqueue` validates then delegates to `client.Enqueue(ctx, req.Msg.Action, req.Msg.RunSpec)` (`actions/service/actions_service.go:1651`).
- `Update` validates then delegates to `client.PutStatus(ctx, req.Msg.ActionId, req.Msg.Attempt, req.Msg.Status)` (`actions/service/actions_service.go:1760`).
- `Abort` validates then delegates to `client.AbortAction(ctx, req.Msg.ActionId, req.Msg.Reason)` (`actions/service/actions_service.go:1779`).
- `Signal` validates, extracts storable subject via `principalSubject` (user subject else application subject), preserves typed `connect.Error`s via `toConnectError` (`actions/service/actions_service.go:1609`, `actions/service/actions_service.go:1625`, `actions/service/actions_service.go:1634`).
- `WatchForUpdates` requires `ParentActionId` filter, subscribes by `(runName, parentName)`, lists children for the snapshot, sends a sentinel `ControlMessage{Sentinel:true}`, then maps each `ActionUpdate` to `workflow.ActionUpdate{ActionId, Phase, OutputUri, Value}` plus `Error` only on FAILED/TIMED_OUT with non-nil `ErrorState` (`actions/service/actions_service.go:1670`, `actions/service/actions_service.go:1690`, `actions/service/actions_service.go:1711`, `actions/service/actions_service.go:1740`).
- `taskActionToUpdate` derives `Phase` via `k8s.GetPhaseFromConditions`, `OutputUri` via `k8s.BuildOutputUri`, `Value` via `k8s.SignalValueFromStatus` (`actions/service/actions_service.go:1801`); `errorStateToExecutionError` maps `"USER"`/`"SYSTEM"` else `UNKNOWN` preserving `Code`/`Message` (`actions/service/actions_service.go:1824`).
**Covers:** `actions/service/actions_service.go`, `actions/service/actions_service_test.go`, `actions/service/interfaces.go`, `actions/service/mocks/mocks.go`

## Setup — `actions/setup.go`
`Setup(ctx, sc)` registers OTel, scheme, run client, K8s watcher, and Connect handler (`actions/setup.go:2598`):
```go
func Setup(ctx context.Context, sc *app.SetupContext) error {
    cfg := config.GetConfig()
    otelutils.RegisterProvidersWithContext(ctx, otelServiceName, otelCfg)
    actionsk8s.InitScheme()
    runHTTPClient, err := serviceclient.NewHTTPClient(ctx, http.DefaultClient, runServiceCfg)
    runClient := workflowconnect.NewInternalRunServiceClient(runHTTPClient, runServiceCfg.URL, connect.WithInterceptors(otelInterceptor))
    actionsClient, err := actionsk8s.NewActionsClient(sc.K8sClient, sc.K8sCache, sc.Namespace, cfg.WatchBufferSize, cfg.WatchWorkers, runClient, cfg.RecordFilterSize, sc.Scope)
    actionsClient.StartWatching(ctx)
    sc.AddWorker("actions-watcher", func(ctx context.Context) error { <-ctx.Done(); actionsClient.StopWatching(); return nil })
    path, handler := actionsconnect.NewActionsServiceHandler(actionsSvc, connect.WithInterceptors(otelInterceptor))
    sc.Mux.Handle(path, handler)
}
```
`sc.BaseURL` overrides `RunService.URL` when set (`actions/setup.go:2619`); service name constant is `"actions-service"` (`actions/setup.go:2594`).
**Covers:** `actions/setup.go`

**Covers:** `actions/cmd/main.go`, `actions/config/`, `actions/k8s/`, `actions/service/`, `actions/setup.go`
