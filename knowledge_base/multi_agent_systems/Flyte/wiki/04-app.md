> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# app
**In one sentence:** The `app` component runs long-lived user apps as Knative KServices, with a data-plane `InternalAppService` that owns K8s state and a control-plane `AppService` that proxies to it with a TTL cache.
## Key points
- Control-plane `AppService` proxies all RPCs to data-plane `InternalAppService` and caches only `Get` via TTL LRU keyed `project/domain/name`, invalidating on `Create`/`Update`/`Delete` (`app/service/app_service.go:1772`, `app/service/app_service.go:1909`).
- Data-plane `InternalAppService` implements `Create`/`Get`/`Update`/`Delete`/`List`/`Watch` directly on KServices via `AppK8sClientInterface` (`app/internal/service/internal_app_service.go:1049`, `app/internal/service/internal_app_service.go:1211`).
- `AppK8sClient` manages the full KService lifecycle — `Deploy`, `Stop` (cluster-local + scale-to-zero, KService kept), `Delete` (CRD removed), `GetApp`, `List`, `GetReplicas`/`DeleteReplica`, `Watch`/`Subscribe` (`app/internal/k8s/app_client.go:203`).
- `Deploy` is idempotent via `flyte.org/spec-sha` annotation comparison, merges labels/annotations to preserve Knative-immutable values, and always updates (clears `flyte.org/app-stopped`) when previously stopped (`app/internal/k8s/app_client.go:282`, `app/internal/k8s/app_client.go:315`).
- `Stop` patches `networking.knative.dev/visibility=cluster-local` plus `autoscaling.knative.dev/min-scale=0`/`initial-scale=0` and deletes `LatestReadyRevisionName` for immediate pod termination (`app/internal/k8s/app_client.go:347`, `app/internal/k8s/app_client.go:375`).
- Logs are served by `InternalAppLogsService.TailLogs` (semaphore-capped at 100 concurrent streams, fan-out per replica) over `K8sAppLogStreamer` which tails the non-`queue-proxy` container with `TailLines=1000` (`app/internal/service/app_logs_service.go:799`, `app/internal/service/app_logs_streamer.go:949`).
- Configuration is split into control-plane `AppConfig` (`apps` section, HTTP `Server` host/port + `InternalAppService` client + `CacheTTL`) and data-plane `InternalAppConfig` (`internalApps` section: `Enabled`, `BaseDomain`, `Scheme`, timeouts, `IngressAppsPort`, env vars, watch buffer) (`app/config/config.go:19`, `app/config/config.go:61`).
- Mounting uses `/internal<path>` prefix to avoid collision between the two services sharing one proto definition; unified mode (`sc.BaseURL` set) routes same-mux, split mode uses `InternalAppService.URL` (`app/internal/setup.go:1645`, `app/setup.go:2313`).
---
## config
Control-plane listener plus data-plane tuning, registered as `config.MustRegisterSection` sections (`app/config/config.go:49`, `app/config/config.go:112`).

```go
type AppConfig struct {
	Server ServerConfig `json:"server"`
	InternalAppService serviceclient.ServiceConfig `json:"internalAppService" pflag:",Internal app service client configuration"`
	CacheTTL time.Duration `json:"cacheTtl" pflag:",TTL for app status cache"`
}
type ServerConfig struct {
	Port int    `json:"port" pflag:",Port to bind the HTTP server"`
	Host string `json:"host" pflag:",Host to bind the HTTP server"`
}
```

```go
var defaultAppConfig = &AppConfig{
	Server: ServerConfig{Host: "0.0.0.0", Port: 8095},
	InternalAppService: serviceclient.ServiceConfig{URL: "http://localhost:8091"},
	CacheTTL:           30 * time.Second,
}
```

| Section key | Type | Field | Default | Meaning |
|---|---|---|---|---|
| `apps` | `AppConfig` | `server.host` / `server.port` | `0.0.0.0` / `8095` | Standalone App HTTP listener (`app/config/config.go:32`, `app/config/config.go:40`) |
| `apps` | `AppConfig` | `internalAppService` | `http://localhost:8091` | Data-plane client; overridden by shared-mux `BaseURL` in unified mode (`app/config/config.go:25`, `app/config/config.go:45`) |
| `apps` | `AppConfig` | `cacheTtl` | `30s`, `0` disables | In-memory app-status cache TTL (`app/config/config.go:29`, `app/config/config.go:46`) |
| `internalApps` | `InternalAppConfig` | `enabled` | unset/false | Whether `InternalAppService` starts (`app/config/config.go:63`) |
| `internalApps` | `InternalAppConfig` | `baseDomain` | unset | Public URLs as `{name}-{project}-{domain}.{base_domain}` (`app/config/config.go:67`) |
| `internalApps` | `InternalAppConfig` | `scheme` | `https` if unset | `http` or `https` for public URLs (`app/config/config.go:71`) |
| `internalApps` | `InternalAppConfig` | `defaultRequestTimeout` | `300s` | Timeout for apps without one (`app/config/config.go:74`, `app/config/config.go:106`) |
| `internalApps` | `InternalAppConfig` | `maxRequestTimeout` | `3600s` | Hard cap (Knative max) (`app/config/config.go:77`, `app/config/config.go:107`) |
| `internalApps` | `InternalAppConfig` | `ingressAppsPort` | unset | Port appended to public URL; `0` omits (behind 80/443 proxy) (`app/config/config.go:81`) |
| `internalApps` | `InternalAppConfig` | `defaultEnvVars` | map | Injected into every KService pod (e.g. cluster-internal endpoints) (`app/config/config.go:87`) |
| `internalApps` | `InternalAppConfig` | `namespacedNameSuffixTemplate` | `{{ project }}-{{ domain }}` | Generates `INTERNAL_APP_ENDPOINT_PATTERN`; vars `{{ project }}`, `{{ domain }}` (`app/config/config.go:92`, `app/config/config.go:109`) |
| `internalApps` | `InternalAppConfig` | `watchBufferSize` | `100` | Per-subscriber event-channel buffer (`app/config/config.go:96`, `app/config/config.go:108`) |
| `internalApps` | `InternalAppConfig` | `defaultServiceAccount` | empty (= namespace `default`) | Pod SA when app requests none; set to flyte SA for IRSA/cloud creds (`app/config/config.go:102`) |

Alias for internal imports without depending on the public path (`app/internal/config/config.go:127`):
```go
type InternalAppConfig = appconfig.InternalAppConfig
```

## internal/k8s — KService client
Interface covering full lifecycle (`app/internal/k8s/app_client.go:203`):
```go
Deploy(ctx, app) error
Stop(ctx, appID) error
GetApp(ctx, appID) (*flyteapp.App, error)
List(ctx, project, domain string, limit uint32, token string) ([]*flyteapp.App, string, error)
Delete(ctx, appID) error
GetReplicas(ctx, appID) ([]*flyteapp.Replica, error)
DeleteReplica(ctx, replicaID) error
StartWatching(ctx) error
StopWatching()
Subscribe(appName string) chan *flyteapp.WatchResponse
Unsubscribe(appName string, ch chan *flyteapp.WatchResponse)
PublicIngress(id *flyteapp.Identifier) *flyteapp.Ingress
```
Struct holds `client.WithWatch`, `ctrlcache.Cache`, `cfg *InternalAppConfig`, `namespace`, plus `subscribers` map + `watching` flag (`app/internal/k8s/app_client.go:252`).

Naming/labels (`app/internal/k8s/app_client.go:170`):
```go
labelAppManaged = "flyte.org/app-managed"
labelProject    = "flyte.org/project"
labelDomain     = "flyte.org/domain"
labelAppName    = "flyte.org/app-name"
labelKnativeService = "serving.knative.dev/service"
labelKnativeRevision = "serving.knative.dev/revision"
annotationSpecSHA = "flyte.org/spec-sha"
annotationAppID   = "flyte.org/app-id"
annotationAppOrg  = "flyte.org/app-org"
annotationSpec    = "flyte.org/spec"
labelAppStopped        = "flyte.org/app-stopped"
labelKnativeVisibility = "networking.knative.dev/visibility"
maxKServiceNameLen = 63
```

Deploy (`app/internal/k8s/app_client.go:282`): `EnsureNamespaceExists`, `buildKService`, `Create` on `IsNotFound`, else skip if same `annotationSpecSHA` unless previously stopped; merge labels/annotations (Knative immutable `serving.knative.dev/creator` must not be overwritten); `delete` stop/visibility labels (Deploy implies start).
Stop (`app/internal/k8s/app_client.go:347`): `MergePatchType` patch setting `flyte.org/app-stopped=true`, `visibility=cluster-local`, `min-scale=0`/`initial-scale=0`; `IsNotFound` returns nil; then `Delete` on `Status.LatestReadyRevisionName` so pods die immediately. Delete (`app/internal/k8s/app_client.go:391`): removes KService CRD, `IsNotFound` returns nil.
Watch (`app/internal/k8s/app_client.go:409`): `StartWatching` requires shared `cache` for KService informer, `setupInformer` filters `isManagedKService` and dispatches `Added`/`Modified` events.

Tests pin KService name `myapp-proj-dev`, labels `proj`/`dev`/`myapp`, annotation `proj/dev/myapp`, endpoint-pattern `INTERNAL_APP_ENDPOINT_PATTERN=http://{app_fqdn}-proj-dev.flyte.svc.cluster.local`, execution env `FLYTE_INTERNAL_EXECUTION_PROJECT`/`DOMAIN`, secret labels `organization/project/domain/inject-flyte-secrets` + `flyte.secrets/s0`, and Deploy-after-Stop clearing stopped labels (`app/internal/k8s/app_client_test.go:544`, `app/internal/k8s/app_client_test.go:562`, `app/internal/k8s/app_client_test.go:583`, `app/internal/k8s/app_client_test.go:606`, `app/internal/k8s/app_client_test.go:714`).

Truncated in chunk: `app/internal/k8s/app_client.go` cuts off mid-`setupInformer`/`DeleteFunc` (24806 chars omitted); `app/internal/k8s/app_client_test.go` cuts off at `TestStop_DeletesLatestReadyRevision` setup (24058 chars omitted) — `GetApp`/`List`/`GetReplicas`/`PublicIngress` bodies and remaining watch tests were not visible.

## internal/service — data plane RPCs
`InternalAppService` has direct K8s access (`app/internal/service/internal_app_service.go:1049`):
```go
type InternalAppService struct {
	appconnect.UnimplementedAppServiceHandler
	k8s appk8s.AppK8sClientInterface
}
```
- `Create` (`app/internal/service/internal_app_service.go:1065`): rejects nil id / nil `Spec` / nil `AppPayload` (`InvalidArgument`), `Deploy`s, sets `Status.Ingress = PublicIngress(id)`.
- `Get` (`app/internal/service/internal_app_service.go:1094`): requires `GetRequest_AppId`; maps K8s `IsNotFound` to `CodeNotFound`, else `CodeInternal`. Note: `Spec` is not populated — status/ingress are authoritative.
- `Update` (`app/internal/service/internal_app_service.go:1127`): `Spec_DESIRED_STATE_STOPPED` → `Stop` (scale-to-zero, KService kept); `UNSPECIFIED`/`STARTED`/`ACTIVE` → `Deploy`; then re-reads fresh status.
- `Delete` (`app/internal/service/internal_app_service.go:1162`): requires `app_id`, removes KService CRD entirely.
- `List` (`app/internal/service/internal_app_service.go:1180`): supports `Project{name,domain}` filter with `limit`/`token` pagination; `Org`/`ClusterId` filters return `Unimplemented`.
- `Watch` (`app/internal/service/internal_app_service.go:1211`): only `app_id` target supported; `Subscribe` before `List` snapshot (snapshot sent as `CreateEvent`s) to avoid lost events, then streams until `ctx.Done` or channel close.

Logs (`app/internal/service/app_logs_service.go:806`, `app/internal/service/app_logs_streamer.go:953`):
```go
const defaultMaxConcurrentLogStreams = 100
type AppLogStreamer interface {
	TailLogs(ctx, replicaID *flyteapp.ReplicaIdentifier, send func(*flyteapp.LogLines) error) error
}
```
`TailLogs` (`app/internal/service/app_logs_service.go:827`): `TryAcquire` semaphore else `ResourceExhausted`; `resolveReplicas` expands `app_id` via `GetReplicas` or single `replica_id` (both validated, `InvalidArgument` if missing); sends initial `ReplicaIdentifierList`, serializes `stream.Send` with mutex, fans out one goroutine per replica. `K8sAppLogStreamer.TailLogs` (`app/internal/service/app_logs_streamer.go:973`): gets pod by `replicaID.name`, picks first non-`queue-proxy` container (`pickUserContainer`), `PodLogOptions{Follow: Phase==Running, Timestamps: true, TailLines: 1000}`, detaches from gRPC deadline via `context.WithCancel(context.Background())` + `AfterFunc`, streams via `podlogs.Stream`.

## service — control-plane proxy + cache
`AppService` proxies to data plane with per-instance expiring LRU (`app/service/app_service.go:1769`):
```go
type AppService struct {
	appconnect.UnimplementedAppServiceHandler
	internalClient appconnect.AppServiceClient
	cache *expirable.LRU[string, *flyteapp.App] // nil when cacheTTL=0
}
func NewAppService(internalClient appconnect.AppServiceClient, cacheTTL time.Duration) *AppService
func cacheKey(id *flyteapp.Identifier) string // "%s/%s/%s" project/domain/name
```
- `Create`/`Update`/`Delete` forward then `cache.Remove` (`app/service/app_service.go:1795`, `app/service/app_service.go:1851`, `app/service/app_service.go:1866`).
- `Get` (`app/service/app_service.go:1811`): cache hit returns directly; miss forwards and caches unless `isTransitionalState` — desired != `STOPPED` but a condition reports `DEPLOYMENT_STATUS_STOPPED` (Start window; caching would freeze UI on "stopped" for full TTL) (`app/service/app_service.go:1836`).
- `List` always forwards (filter/pagination vary) (`app/service/app_service.go:1881`); `Watch`/`TailLogs` proxy server-streaming `Receive`→`Send` loops (`app/service/app_service.go:1889`, `app/service/app_logs_service.go:1733`).

## setup — mounting
Data plane (`app/internal/setup.go:1648`): skip if `!cfg.Enabled`; `InitAppScheme` for Knative; `NewAppK8sClient(sc.K8sClient, sc.K8sCache, sc.Namespace, cfg)`; `StartWatching` + `app-kservice-watcher` worker calling `StopWatching`; OTEL providers + `otelconnect` interceptor (`internal-app-service`); mount at `/internal<path>`; mount `InternalAppLogsService` only if `sc.K8sConfig != nil` else warn.
Control plane (`app/setup.go:2315`): `SetupInternal` must run before `Setup` so proxy reaches `/internal/...` on same mux; unified mode overrides `InternalAppService.URL = sc.BaseURL` (no network hop), split mode dials data-plane host via `serviceclient.NewHTTPClient`; OTEL (`app-service`) + optional Sentry interceptor (only `AppServiceCreateProcedure → deploy_app`) (`app/setup.go:2309`); mounts `AppService` at `path` and `AppLogsService` at `logsPath` (`app/setup.go:2367`, `app/setup.go:2377`).

Truncated in chunk: `app/service/app_service_test.go` tail (315 chars omitted, `echoWatchService` body cut) — tests otherwise cover cache miss/hit/expiry, transitional-state skip, stopped-with-desired-stopped caching, and Create/Update/Delete invalidation plus List-forward/Watch-proxy (`app/service/app_service_test.go:2028`, `app/service/app_service_test.go:2083`, `app/service/app_service_test.go:2167`).

**Covers:** `app/config/config.go`, `app/internal/config/config.go`, `app/internal/k8s/app_client.go`, `app/internal/k8s/app_client_test.go`, `app/internal/service/app_logs_service.go`, `app/internal/service/app_logs_streamer.go`, `app/internal/service/internal_app_service.go`, `app/internal/service/internal_app_service_test.go`, `app/internal/setup.go`, `app/service/app_logs_service.go`, `app/service/app_service.go`, `app/service/app_service_test.go`, `app/setup.go`
