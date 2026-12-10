[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Manager
**In one sentence:** The manager is a unified `flyte-manager` binary that runs all Flyte services in a single process behind one port, selectable via a `--component` flag.
## Key points
- Runs all Flyte services in one process, including Runs, Executor/Operator, Actions, DataProxy, Events, Cache, App (+ internal proxy), and Secret services (manager/README.md:3-12).
- Mounts all Connect/gRPC services on manager port `8090` and exposes `GET /healthz` and `GET /readyz`, with executor health on port `8081` (manager/README.md:24-44).
- Implements the run pipeline as `CreateRun` persisting to PostgreSQL + `ActionsService.Enqueue(...)`, root `TaskAction` CR creation, `Queued → Initializing → Running → Succeeded` reconciliation, informer-driven status fan-out, and PostgreSQL persistence (manager/README.md:48-53).
- Selects the runtime subset through `--component` with values `all, runs, actions, events, secret, cache, app, dataproxy, or executor` and defaults to `all` (manager/cmd/main.go:11-12).
- Wires each component in `manager/cmd/components.go` via a `componentSetups` map and per-component `setupRuns/setupActions/setupEvents/setupSecret/setupCache/setupApp/setupDataproxy/setupExecutor/setupAll` functions (manager/cmd/components.go:38-48).
- Ships one unified `config.yaml` covering `actions.kubernetes`, `apps`, `internalApps`, `webhook`, `executor`, `runs`, `logger`, `dataproxy`, `plugins.k8s`, and `storage` (manager/config.yaml:1-112).
- Provides a `testclient` demo that creates a run and streams `WatchRuns`/`WatchActions` against `http://localhost:8090` (manager/testclient/main.go:1-81).
---
## Unified binary and services
Hosts every service in a single binary (manager/README.md:1-12):

```text
The Flyte Manager is a unified binary that runs all Flyte services in a single process:
- **Runs Service** - Manages workflow runs and action state
- **Executor/Operator** - Reconciles and transitions TaskAction CRs through their lifecycle
- **Actions Service** - Serves action metadata and lifecycle APIs, including enqueueing TaskAction CRs
- **DataProxy Service** - Proxies signed-URL and blob access for task I/O
- **Events Service** - Ingests and fans out task/run events
- **Cache Service** - Backs task output caching and lookups
- **App Service** (+ internal proxy) - Hosts the Flyte UI/app and routes to internal services
- **Secret Service** - Manages secret references used by tasks
```

Single-binary properties claimed (manager/README.md:14-20):

- `Single Binary` — One process to deploy and manage
- `PostgreSQL Backend` — Shared database for all services
- `Auto Kubernetes Detection` — Uses current kubeconfig
- `Unified Configuration` — One config file for all services
- `HTTP/2 Support` — Buf Connect compatible

Runtime flow (manager/README.md:48-53):

1. `CreateRun` → Runs Service persists the run to PostgreSQL and calls `ActionsService.Enqueue(...)` to enqueue the root action
2. Actions Service / Executor → enqueue flow creates the root TaskAction CR in Kubernetes, which the Executor watches and reconciles
3. Executor → Transitions: `Queued → Initializing → Running → Succeeded`
4. Actions Service → watches TaskAction CRs via a shared informer and forwards status updates (phase, output URI, error state) to subscribers; sdk controller consumes via `WatchForUpdates`
5. Runs Service → persists state changes to PostgreSQL and notifies its own watchers

## API endpoints and health checks
All Connect/gRPC services on a single port (manager/README.md:24-40):

| Endpoint | Notes (verbatim) |
|---|---|
| `flyteidl2.workflow.RunService` | Create / Get / List / Abort runs |
| `flyteidl2.workflow.InternalRunService` | Internal run-control APIs used by the executor |
| `flyteidl2.workflow.TranslatorService` | Translates user task definitions |
| `flyteidl2.workflow.RunLogsService` | Stream logs for a run |
| `flyteidl2.actions.ActionsService` | Action lifecycle and metadata |
| `flyteidl2.task.TaskService` | Task registration and lookup |
| `flyteidl2.trigger.TriggerService` | Schedules and triggers |
| `flyteidl2.project.ProjectService` | Project management |
| `flyteidl2.auth.IdentityService` / `AuthMetadataService` | Identity and auth metadata |
| DataProxy, Events, Cache, Secret, App services | See their respective packages |
| `GET /healthz` | Health check (manager port `8090`) |
| `GET /readyz` | Readiness check (manager port `8090`) |
| `GET /healthz` on port `8081` | Executor health check |
| `GET /readyz` on port `8081` | Executor readiness check |

Check commands (manager/README.md:56-64):

```bash
curl http://localhost:8090/healthz
curl http://localhost:8081/healthz
```

Operational queries (manager/README.md:66-93):

```bash
kubectl get taskactions -n flyte
kubectl get taskactions -n flyte -w
kubectl describe taskaction <name> -n flyte
psql -h localhost -p 30001 -U postgres -d runs
SELECT * FROM runs;
SELECT name, phase, state FROM actions;
```

## Entrypoint — `cmd/main.go` and `cmd/components.go`
Binary entrypoint defaults to running everything (manager/cmd/main.go:1-12):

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

Component dispatch table (manager/cmd/components.go:34-48):

```go
const componentAll = "all"
type componentSetup func(context.Context, *stdlibapp.SetupContext) error
var componentSetups = map[string]componentSetup{
    componentAll: setupAll,
    "runs":       setupRuns,
    "actions":    setupActions,
    "events":     setupEvents,
    "secret":     setupSecret,
    "cache":      setupCache,
    "app":        setupApp,
    "dataproxy":  setupDataproxy,
    "executor":   setupExecutor,
}
```

| Setup function | What it wires (verbatim behavior) |
|---|---|
| `setupRuns` | `runsconfig.GetConfig()`, `database.GetDB`, `storage.NewDataStore`, then `runs.Setup` (manager/cmd/components.go:58-77) |
| `setupActions` | `actionsconfig.GetConfig()`, `actionsk8s.InitScheme()`, `InitKubernetesClient`, `InitKubernetesCache`, sets `sc.Namespace`, adds `kubernetes-cache` worker, then `actions.Setup` (manager/cmd/components.go:79-103) |
| `setupEvents` | `eventsconfig.GetConfig()`, then `events.Setup` (manager/cmd/components.go:105-110) |
| `setupSecret` | `secretconfig.GetConfig()`, `InitKubernetesClient`, sets `sc.Namespace`, then `secret.Setup` (manager/cmd/components.go:112-125) |
| `setupCache` | `cacheserviceconfig.GetConfig()`, `database.GetDB`, `storage.NewDataStore`, then `cache_service.Setup` (manager/cmd/components.go:127-146) |
| `setupApp` | `appconfig.GetAppConfig()`, `actionsconfig.GetConfig().Kubernetes`, `InitAppScheme()`, `InitKubernetesClient`, `InitKubernetesCache`, `flyteapp.SetupInternal` + `flyteapp.Setup` (manager/cmd/components.go:148-176) |
| `setupDataproxy` | `dataproxyconfig.GetConfig()`, `InitKubernetesClient`, `storage.NewDataStore`, then `dataproxy.Setup` (manager/cmd/components.go:178-197) |
| `setupExecutor` | `sc.Port = 0`, `executor.Scheme()`, `InitKubernetesClient`, then `executor.Setup` (manager/cmd/components.go:199-214) |
| `setupAll` | Single host/port from `runsconfig`, shared DB via `runsconfig.GetConfig().Database`, Knative scheme via `servingv1.AddToScheme(executor.Scheme())`, shared K8s client, shared `DataStore`, then `runs`, `dataproxy`, `events`, `cache_service`, `executor`, `actions`, `flyteapp.SetupInternal`, `flyteapp.Setup`, `secret` in order (manager/cmd/components.go:216-275) |

Shared helpers (manager/cmd/components.go:277-305):

```go
func setMetricKeys() {
    labeled.SetMetricKeys(contextutils.ProjectKey, contextutils.DomainKey, contextutils.WorkflowIDKey, contextutils.TaskIDKey)
}
```

`corsMiddleware` echoes `Origin` (default `*`) and sets `Access-Control-Allow-Origin/Methods/Headers/Expose-Headers/Allow-Credentials`, short-circuits `OPTIONS` with `86400` max-age and `204` (manager/cmd/components.go:281-305). Exact allowed headers include `Accept, Authorization, Content-Type, Connect-Protocol-Version, Connect-Timeout-Ms, Grpc-Timeout, X-Grpc-Web, X-User-Agent`; exposed headers are `Grpc-Status, Grpc-Message, Grpc-Status-Details-Bin`.

## Configuration — `config.yaml`
Defaults with exact parameter names (manager/config.yaml:1-112):

| Section | Key parameters |
|---|---|
| `actions.kubernetes` | `namespace: "flyte"`, `kubeconfig: "~/.kube/config"` |
| `apps` | `cacheTtl: 30s` |
| `internalApps` | `enabled: true`, `baseDomain: "localhost"`, `scheme: "http"`, `ingressAppsPort: 30081`, `defaultRequestTimeout: 300s`, `maxRequestTimeout: 3600s`, `defaultEnvVars` |
| `webhook` | `localCert: true`, `certDir: /tmp/flyte/webhook/certs`, `serviceName: flyte-devbox-local`, `servicePort: 9443`, `secretManagerTypes: [Embedded]`, `embeddedSecretManagerConfig.type: K8s` with `k8sConfig.namespace: flyte` |
| `executor.gc` | `interval: 1h`, `maxTTL: 24h` |
| `runs` | `server.host: "0.0.0.0"`, `server.port: 8090`, `storagePrefix: "s3://flyte-data"`, `database.postgres.host: "localhost"`, `port: 30001`, `dbname: "runs"`, `username: "postgres"`, `password: "postgres"`, `options: "sslmode=disable"` |
| `logger` | `level: 5`, `show-source: true` |
| `dataproxy.upload` | `maxSize: "100Mi"`, `maxExpiresIn: 1h`, `defaultFileNameLength: 20`, `storagePrefix: "uploads"` |
| `dataproxy.download` | `maxExpiresIn: 1h` |
| `plugins.k8s.default-env-vars` | `FLYTE_AWS_ENDPOINT`, `FLYTE_AWS_ACCESS_KEY_ID`, `FLYTE_AWS_SECRET_ACCESS_KEY`, `_U_EP_OVERRIDE`, `_U_INSECURE`, `_U_USE_ACTIONS` |
| `storage` | `type: minio`, `container: "flyte-data"`, `enable-multicontainer: false`, `stow.kind: "s3"` with `auth_type/access_key_id/secret_key/region/endpoint/disable_ssl` |

Verbatim excerpt (manager/config.yaml:1-17):

```yaml
actions:
  kubernetes:
    namespace: "flyte"
    kubeconfig: "~/.kube/config"
apps:
  cacheTtl: 30s
internalApps:
  enabled: true
  baseDomain: "localhost"
  scheme: "http"
  ingressAppsPort: 30081
```

Troubleshooting overrides documented in README (manager/README.md:103-142): set `manager.kubernetes.kubeconfig` for `failed to get Kubernetes config`; restart manager so startup migrations run for missing runs schema; change `manager.server.port` (e.g. `9090`) and check `lsof -i :8090` / `lsof -i :8081` for `address already in use`.

## Build, run, and test client
Makefile targets (manager/Makefile:1-30):

```make
SERVICE_NAME := flyte-manager
BIN_NAME := flyte-manager
CMD_PATH := ./cmd
RUN_ARGS ?= --config config.yaml
```

| Target | Command |
|---|---|
| `run-testclient` | `go run testclient/main.go` |
| `clean-db` | `rm -f flyte.db` |
| `clean` | `clean-db` + `rm -rf bin/` |

Local commands (manager/README.md:97-112, manager/DEVELOPMENT.md:41-45):

```bash
make run
make build
make clean
make test
make -C manager run
```

`testclient/main.go` demo constants (manager/testclient/main.go:1-6):

```go
runsServiceURL = "http://localhost:8090"
org            = "my-org"
project        = "my-project"
domain         = "development"
```

It starts a `WatchRuns` stream on `ProjectIdentifier{Organization, Name, Domain}`, creates `run-<unix>` via `CreateRunRequest` with `RunId`, `TaskId{Org, Project, Domain, Name: "example-task", Version: "v1"}`, `Inputs{}`, then starts `WatchActions` on the new `RunIdentifier` and formats phases `QUEUED/WAITING_FOR_RESOURCES/INITIALIZING/RUNNING/SUCCEEDED/FAILED/ABORTED/TIMED_OUT` (manager/testclient/main.go:7-81, manager/testclient/main.go:138-259).

Stale dev-guide note: the `DEVELOPMENT.md` k3d + MinIO + `TaskAction` CR + `make -C manager run` + `python example/basics/hello.py` flow is marked stale in favor of `make sandbox-run` (manager/DEVELOPMENT.md:1-11).

**Covers:** `manager/DEVELOPMENT.md`, `manager/Makefile`, `manager/README.md`, `manager/cmd/components.go`, `manager/cmd/main.go`, `manager/config.yaml`, `manager/testclient/main.go`
