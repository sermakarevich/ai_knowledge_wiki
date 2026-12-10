> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# helm
**In one sentence:** The `helm/` component packages Dagster as a Helm chart (plus a `dagster-user-deployments` subchart, a Pydantic values-schema package, and `helm template` pytest suites) that renders all Kubernetes manifests for the webserver, daemon, run launchers, and user-code gRPC servers from `values.yaml`.
## Key points
- The parent chart `helm/dagster` is `apiVersion: v2`, `name: dagster`, `kubeVersion: ">= 1.18.0-0"` and declares four gated dependencies: `dagster-user-deployments` (condition `dagster-user-deployments.enableSubchart`), `postgresql` 8.1.0, `rabbitmq` 6.16.3, and `redis` 12.7.4 (helm/dagster/Chart.yaml — 09-helm.md:41).
- The chart is installed from the `dagster` Helm repo (`helm repo add dagster https://dagster-io.github.io/helm`, `helm install my-release dagster/dagster --namespace dagster --create-namespace`) and the Python-package version and chart version have a 1:1 correspondence selected with `--version $VERSION` (helm/dagster/README.md — 09-helm.md:83).
- The `dagster-user-deployments` subchart renders one `Deployment` + `Service` + per-deployment env `ConfigMap` per entry in `deployments:`, running `dagster api grpc` or `dagster code-server start` with a `DAGSTER_CONTAINER_CONTEXT`/`DAGSTER_CLI_API_GRPC_CONTAINER_CONTEXT` payload and a default `dagster api grpc-health-check` readiness probe (helm/dagster/charts/dagster-user-deployments/templates/deployment-user.yaml — 09-helm.md:313).
- The main chart renders the Dagster instance file as a `dagster.yaml` inside `configmap-instance.yaml`, branching on `scheduler.type` (`DagsterDaemonScheduler`/`CustomScheduler`), `runLauncher.type` (`CeleryK8sRunLauncher`/`K8sRunLauncher`/`CustomRunLauncher`), `runCoordinator.type` (`QueuedRunCoordinator`/`CustomRunCoordinator`), `computeLogManager.type` (NoOp/Azure/GCS/S3/Local/Custom), plus `concurrency`, `retention`, `run_monitoring`, `run_retries`, sensors/schedules/backfills threads (helm/dagster/templates/configmap-instance.yaml — 09-helm.md:6349).
- All Helm values are modelled in Pydantic (`DagsterHelmValues`, `DagsterUserDeploymentsHelmValues`) with per-area subschemas (`daemon`, `run_launcher`, `webserver`, `concurrency`, `ingress`, `retention`, `compute_log_manager`, `postgresql`, `rabbitmq`, `redis`, `scheduler`, `flower`, `migrate`, `telemetry`, `busybox`), and the `dagster-helm schema show|apply` CLI regenerates `values.schema.json` (helm/dagster/schema/schema/cli.py — 09-helm.md:2705; helm/dagster/schema/schema/charts/dagster/values.py — 09-helm.md:2255).
- Template correctness is asserted by `schema_tests/` pytest suites that pipe Pydantic values through `helm template` (the `HelmTemplate` helper in `schema/utils/helm_template.py`) and deserialize into `kubernetes.client.models` objects, covering webserver, daemon, celery queues/secrets, ingress, concurrency conflicts, instance, postgres secret, redis, scheduler, service accounts, user deployments, and workspace (helm/dagster/schema/schema/utils/helm_template.py — 09-helm.md:2786; helm/dagster/schema/schema_tests/test_celery_queues.py — 09-helm.md:2943).
- Truncated in the chunk and therefore not fully covered here: `charts/dagster-user-deployments/values.schema.json` (09-helm.md:1209), `test_celery_queues.py` tail (09-helm.md:3295), `test_concurrency.py` tail (09-helm.md:3676), `test_dagit.py` tail (09-helm.md:4006), `test_dagster_daemon.py` tail (09-helm.md:4408), `test_instance.py` tail (09-helm.md:4926), `test_user_deployments.py` tail (09-helm.md:5828), `helm/dagster/values.schema.json` (09-helm.md:8421), `helm/dagster/values.yaml` (09-helm.md:8791).
---
## Chart packaging and install
Parent chart declaration, verbatim (helm/dagster/Chart.yaml — 09-helm.md:41):

```yaml
apiVersion: v2
name: dagster
version: 0.0.1-dev
kubeVersion: ">= 1.18.0-0"
description: The data orchestration platform built for productivity.
type: application
```

| Dependency | version | repository / condition (09-helm.md:59) |
|---|---|---|
| `dagster-user-deployments` | `0.0.1-dev` | condition `dagster-user-deployments.enableSubchart` |
| `postgresql` | `8.1.0` | bitnami charts pin, condition `postgresql.enabled` |
| `rabbitmq` | `6.16.3` | bitnami charts pin, condition `rabbitmq.enabled` |
| `redis` | `12.7.4` | bitnami charts pin, condition `redis.internal` |

Install entry points, verbatim (helm/dagster/README.md — 09-helm.md:83):

```bash
helm repo add dagster https://dagster-io.github.io/helm

helm install my-release dagster/dagster \
    --namespace dagster \
    --create-namespace
```

```bash
export VERSION=<DAGSTER_VERSION>
helm install my-release . \
    --namespace dagster \
    --create-namespace \
    --version $VERSION
```

Exact claims: the chart bootstraps a Dagster webserver deployment, supports deploying user code containers separately, specifying the run launcher, and specifying the scheduler for recurring runs; full configurable settings live in `values.yaml` with documentation in comments (09-helm.md:125). Packaging ignores `schema/` via `.helmignore` (`# schema cli and tests`, 09-helm.md:12), and `values.schema.json` is marked `linguist-generated=true` in `.gitattributes` (09-helm.md:6). The subchart `dagster-user-deployments` is `name: dagster-user-deployments`, `version: 0.0.1-dev`, `description: A chart to deploy code servers for your Dagster deployment` (09-helm.md:243).

## User-code subchart (`dagster-user-deployments`)
Templates in this module (09-helm.md:269–09-helm.md:1424): `configmap-env-shared.yaml`, `configmap-env-user.yaml`, `deployment-user.yaml`, `extra-manifests.yaml`, `helpers/_helpers.tpl`, `role.yaml`, `rolebinding.yaml`, `service-user.yaml`, `serviceaccount.yaml`, plus `values.yaml` and `values.schema.json`.

Per-deployment loop and guard, verbatim (09-helm.md:313):

```
{{ range $deployment := .Values.deployments }}
{{- $userDeploymentChecksum := $deployment | toJson | sha256sum }}
{{- if and $deployment.codeServerArgs (gt (int ($deployment.replicaCount | default 1)) 1) }}
{{- fail (printf "deployment %q: codeServerArgs cannot be used with replicaCount > 1. ..." $deployment.name) }}
```

Container command selection, verbatim (09-helm.md:377):

```
{{- if $deployment.dagsterApiGrpcArgs }}
args: ["dagster", "api", "grpc", "-h", "0.0.0.0", "-p", "{{ $deployment.port }}", "--fixed-server-id", "{{ $userDeploymentChecksum }}", "{{- join "\",\"" $deployment.dagsterApiGrpcArgs }}"]
{{- else if $deployment.codeServerArgs }}
args: ["dagster", "code-server", "start", "-h", "0.0.0.0", "-p", "{{ $deployment.port }}", "{{- join "\",\"" $deployment.codeServerArgs }}"]
```

| Exact parameter (`values.yaml`, 09-helm.md:1212) | Default / meaning |
|---|---|
| `deployments[].name` | `"k8s-example-user-code-1"` |
| `deployments[].image.{repository, tag, digest, pullPolicy}` | `docker.io/dagster/user-code-example`, `tag: ~`, `pullPolicy: Always` |
| `deployments[].dagsterApiGrpcArgs` | `["-f", "/example_project/example_repo/repo.py"]` (alt: `codeServerArgs` for `dagster code-server start`) |
| `deployments[].port` | `3030` |
| `deployments[].replicaCount` | `1` |
| `deployments[].includeConfigInLaunchedRuns.enabled` | `true` |
| `deployments[].env / envConfigMaps / envSecrets` | `[]`; map-form `env` goes to the per-deployment ConfigMap, list-form goes inline on the container |
| `deployments[].readinessProbe.enabled` | `true` (`periodSeconds: 20`, `timeoutSeconds: 10`, `successThreshold: 1`, `failureThreshold: 3`; default exec `dagster api grpc-health-check -p {{ $deployment.port }}`) |
| `deployments[].livenessProbe` | `{}` (disabled); `startupProbe.enabled` is `false` |
| `includeInstance` | `false` (mounts the main chart's instance ConfigMap when same-namespace) |
| `serviceAccount.create / name` | `true` / `""` (global `serviceAccountName` overrides) |
| `rbacEnabled` | `true` |
| `extraManifests` | `[]` rendered via `{{ tpl (toYaml .) $ }}` (09-helm.md:549) |

Shared env, verbatim helper (09-helm.md:697): `DAGSTER_HOME`, `DAGSTER_K8S_PIPELINE_RUN_NAMESPACE: "{{ .Release.Namespace }}"`, `DAGSTER_K8S_PIPELINE_RUN_ENV_CONFIGMAP: "<fullname>-pipeline-env"`. RBAC grants the service account `create/delete/get/list/patch/update/watch` on `jobs`, `pods`, `events` plus `get/watch/list` on `jobs/status`, `pods/log`, `pods/status` (09-helm.md:779), bound by a `RoleBinding` to `dagsterUserDeployments.serviceAccountName` (09-helm.md:807). Each deployment also gets a `ClusterIP` Service on `port: {{ $deployment.port }}` named `grpc` (09-helm.md:827). Image naming defaults the tag to `$.Chart.Version` and prefers `digest` (`repository@digest`) when set (09-helm.md:591).

## Main-chart workloads and instance rendering
Main templates (09-helm.md:6177–09-helm.md:8420): `NOTES.txt`, `configmap-celery.yaml`, `configmap-env-{celery,daemon,flower,pipeline-run,webserver}.yaml`, `configmap-instance.yaml`, `configmap-workspace.yaml`, `deployment-{celery-queues,daemon,flower,webserver}.yaml`, `extra-manifests.yaml`, `helpers/_helpers.tpl`, `helpers/_backcompat.tpl`, `helpers/_deployment-webserver.tpl`, `helpers/_service-webserver.tpl`, `helpers/instance/*.tpl`, `ingress.yaml`, `job-instance-migrate.yaml`, `role.yaml`, `rolebinding.yaml`, `secret-{celery-config,postgres}.yaml`, `service-{flower,webserver}.yaml`, `serviceaccount.yaml`.

Instance ConfigMap dispatch, verbatim (09-helm.md:6349):

```
scheduler:
  {{- $schedulerType := .Values.scheduler.type }}
  {{- if eq $schedulerType "DagsterDaemonScheduler" }}
    {{- include "dagsterYaml.scheduler.daemon" . | indent 6 -}}
  {{- else if eq $schedulerType "CustomScheduler" }}
    {{- include "dagsterYaml.scheduler.custom" . | indent 6 -}}
run_launcher:
  {{- $runLauncherType := .Values.runLauncher.type }}
  {{- if eq $runLauncherType "CeleryK8sRunLauncher" }}
    {{- include "dagsterYaml.runLauncher.celery" . | indent 6 -}}
  {{- else if eq $runLauncherType "K8sRunLauncher" }}
```

Storage is fixed to Postgres (`PostgresScheduleStorage`, `PostgresRunStorage`, `PostgresEventLogStorage` via `dagsterYaml.postgresql.config`), `run_coordinator` falls back to `SyncInMemoryRunCoordinator` when the daemon is enabled without a coordinator, and optional blocks are `python_logs`, `run_monitoring`, `run_retries`, `sensors`/`schedules`/`backfills` threads, `telemetry.enabled`, `retention` (sensor/schedule/auto_materialize `purge_after_days`), `concurrency`, and raw `additionalInstanceConfig` passthrough (09-helm.md:6372).

Celery is fully conditional: `configmap-celery.yaml` and `deployment-celery-queues.yaml` render only `if eq .Values.runLauncher.type "CeleryK8sRunLauncher"` (09-helm.md:6196, 09-helm.md:6597); worker command is verbatim `["dagster-celery"]` with `args: ["worker", "start", "-A", "dagster_celery_k8s.app", "-y", "<dagsterHome>/celery-config.yaml", "-q", "<queue>"]` plus optional `-- additionalCeleryArgs` (09-helm.md:6664). The celery secret only renders `if and .Values.generateCeleryConfigSecret (eq .Values.runLauncher.type "CeleryK8sRunLauncher")` with base64 `DAGSTER_CELERY_BROKER_URL`/`DAGSTER_CELERY_BACKEND_URL` (09-helm.md:8324); the postgres secret only renders `if and .Values.generatePostgresqlPasswordSecret (not .Values.global.postgresqlAuthWifEnabled)` (09-helm.md:8344). Daemon is single-replica `strategy: {type: Recreate}` named `<fullname>-daemon` with component label `dagster-daemon` (09-helm.md:6757); `NOTES.txt` prints `port-forward` commands for the webserver (port 8080) and Flower (port 5555) (09-helm.md:6177). The workspace ConfigMap fails when `workspace.servers and workspace.externalConfigmap` are both set, and when the subchart is enabled but `workspace.yaml` is not created (09-helm.md:6540).

## Values surface (`values.yaml`, `values.schema.json`)
Top-level keys observed (helm/dagster/values.yaml — 09-helm.md:8791; full file truncated, 45563 chars cut at 09-helm.md:9115): `global` (`postgresqlSecretName`, `postgresqlAuthWifEnabled: false`, `dagsterHome: /opt/dagster/dagster_home`, `serviceAccountName`, `celeryConfigSecretName`, `dagsterInstanceConfigMap`), `nameOverride`, `fullnameOverride`, `rbacEnabled: true`, `imagePullSecrets: []`, `dagsterWebserver` (`replicaCount: 1`, `image`, `nameOverride: dagster-webserver`, `pathPrefix: ~`, `service`, `workspace`, `enableReadOnly: false`, `dbStatementTimeout/dbPoolRecycle/dbPoolMaxOverflow/logLevel: ~`, `env/envConfigMaps/envSecrets`, `checkDbReadyInitContainer: true`), `computeLogManager` (`type: NoOpComputeLogManager`), `pythonLogs: {}`. The generated `values.schema.json` (4149 lines, 09-helm.md:8421; body truncated, 122092 chars cut) is the validation counterpart of these values.

## Pydantic schema package (`schema/`)
Layout (09-helm.md:1426–09-helm.md:2942): `pyproject.toml` (`name = "dagster-helm"`, console script `dagster-helm = "schema.cli:main"`, deps `click`, `pydantic>=2`), `schema/charts/dagster/subschema/*.py`, `schema/charts/dagster/values.py`, `schema/charts/dagster_user_deployments/{subschema/user_deployments.py, values.py}`, `schema/charts/utils/{kubernetes.py, utils.py}`, `schema/cli.py`, `schema/utils/helm_template.py`, `schema_tests/*`, `tox.ini`.

| Subschema file (chunk lines) | Exact model / enum members |
|---|---|
| `compute_log_manager.py` (09-helm.md:1525) | `ComputeLogManagerType`: `NoOpComputeLogManager`, `AzureBlobComputeLogManager`, `GCSComputeLogManager`, `S3ComputeLogManager`, `LocalComputeLogManager`, `CustomComputeLogManager`; config keys `azureBlobComputeLogManager`, `gcsComputeLogManager`, `s3ComputeLogManager`, `localComputeLogManager`, `customComputeLogManager` with `json_schema_extra` conditionals |
| `daemon.py` (09-helm.md:1666) | `RunCoordinatorType`: `QueuedRunCoordinator`, `CustomRunCoordinator`; `Daemon` fields `image`, `runCoordinator`, `heartbeatTolerance`, `runMonitoring`, `runRetries`, `sensors`, `schedules`, `backfills?`, `schedulerName?` |
| `run_launcher.py` (09-helm.md:2028) | `RunLauncherType`: `CeleryK8sRunLauncher`, `K8sRunLauncher`, `CustomRunLauncher`; `CeleryWorkerQueue{replicaCount: int = Field(gt=0), name, labels?, nodeSelector?, configSource?, additionalCeleryArgs?}`; celery config requires `workerQueues: list[...] = Field(min_items=1)` |
| `concurrency.py` (09-helm.md:1619) | `Concurrency{enabled: bool = False, pools: ConcurrencyPools, runs: ConcurrencyRuns}`; `ConcurrencyPools{defaultLimit?, granularity ("run" or "op"), opGranularityRunBuffer?}` |
| `scheduler.py` (09-helm.md:2140) | `SchedulerType`: `DagsterDaemonScheduler`, `CustomScheduler`; `DaemonSchedulerConfig{maxCatchupRuns?, maxTickRetries?}` |
| `webserver.py` (09-helm.md:2198) | `Webserver{replicaCount, image, nameOverride, pathPrefix?, service, workspace: Workspace{enabled, servers: list[Server{host, port, name?, ssl?}], externalConfigmap?}, enableReadOnly, dbStatementTimeout?, dbPoolRecycle?, dbPoolMaxOverflow?, logLevel?, logFormat?}` |
| `ingress.py` (09-helm.md:1828) | `IngressPathType`: `Exact`, `Prefix`, `ImplementationSpecific`; `Ingress{enabled, apiVersion?, labels, annotations, flower, dagsterWebserver, readOnlyDagsterWebserver}`; `dagit` accepted as alias via `extra="allow"` |
| `retention.py` (09-helm.md:2004) | `Retention{enabled, sensor: TickRetention, schedule: TickRetention, autoMaterialize?}`; `TickRetention{purgeAfterDays: int | TickRetentionByType{skipped, success, failure, started}}` |
| `user_deployments.py` (09-helm.md:2300) | `UserDeployment{name, image, dagsterApiGrpcArgs?, codeServerArgs?, port, replicaCount: int = Field(default=1, gt=0), deploymentNamespace?, includeConfigInLaunchedRuns?}` |
| `utils/kubernetes.py` (09-helm.md:2380) | `PullPolicy`: `Always`, `IfNotPresent`, `Never`; `Image{repository, tag?, digest?, pullPolicy}` with `name` preferring `digest`; thin `RootModel`/passthrough wrappers referencing `yannh/kubernetes-json-schema` v1.19.0 `$ref`s |
| `utils/utils.py` (09-helm.md:2638) | `ConfigurableClass{module, class_ = Field(alias="class"), config}`; `create_json_schema_conditionals()` emits `if properties.type.const / then properties.config.required` clauses |

Top-level values model, verbatim field list (09-helm.md:2255): `dagsterWebserver`, `dagsterUserDeployments = Field(..., alias="dagster-user-deployments")`, `postgresql`, `generatePostgresqlPasswordSecret`, `generateCeleryConfigSecret`, `rabbitmq`, `redis`, `flower`, `ingress`, `imagePullSecrets`, `computeLogManager`, `scheduler`, `runLauncher`, `pythonLogs`, `dagsterDaemon`, `busybox`, `migrate`, `telemetry`, `serviceAccount`, `global_ = Field(..., alias="global")`, `retention`, `concurrency = Concurrency()`, `additionalInstanceConfig?`. CLI commands are `dagster-helm schema show` (prints both schemas) and `dagster-helm schema apply` (writes `helm/dagster/values.schema.json` and `helm/dagster/charts/dagster-user-deployments/values.schema.json`) (09-helm.md:2705).

## Template tests (`schema_tests/`)
Harness, verbatim signature (09-helm.md:2786):

```python
@dataclass
class HelmTemplate:
    helm_dir_path: str
    subchart_paths: list[str]
    output: str | None = None
    model: Any | None = None
    release_name: str = "release-name"
    namespace: str = "default"
    def render(self, values, values_dict=None, chart_version=None) -> list[Any]:
```

It dumps Pydantic values to a temp file, runs `helm template <release> <dir> --debug --namespace <ns> --values <tmp>` (retrying `failing loading "http...` schema-fetch errors up to 3 times), optionally re-runs with `--show-only <output>`, and deserializes with `ApiClient.__deserialize_model` (09-helm.md:2817). Tests pin `helm_dir_path="helm/dagster"`, `subchart_paths=["charts/dagster-user-deployments"]`, `release-name`, and per-file `output` (e.g. `templates/deployment-celery-queues.yaml` → `models.V1Deployment`, `templates/configmap-instance.yaml` → `models.V1ConfigMap`, `templates/secret-celery-config.yaml` → `models.V1Secret`, `templates/ingress.yaml` → `models.V1Ingress`) (09-helm.md:2943, 09-helm.md:3298, 09-helm.md:3348, 09-helm.md:4411). Asserted behaviors visible in the chunk include: default image tag equals chart version (`0.11.0`/`0.11.1` parametrizations), celery worker command/args and per-queue `configSource` merge, `check-db-ready` init-container toggle, celery-secret render only when `generateCeleryConfigSecret=True` with a celery launcher, concurrency-vs-`runCoordinator` conflict failures (`maxConcurrentRuns`, `tagConcurrencyLimits`, op-buffer set in both places renders `CalledProcessError`), read-only webserver doubling deployments/services, `dagit`/`readOnlyDagit` backcompat parametrization, daemon `dagster-daemon run -w /dagster-workspace/workspace.yaml` only with user deployments, and ingress TLS/host/label assertions (09-helm.md:2943–09-helm.md:4608).

**Covers:** `helm/dagster/Chart.yaml`, `helm/dagster/README.md`, `helm/dagster/.helmignore`, `helm/dagster/.gitattributes`, `helm/dagster/charts/dagster-user-deployments/` (templates, `values.yaml`, `values.schema.json`, `Chart.yaml`), `helm/dagster/templates/` (deployments, services, configmaps, secrets, RBAC, ingress, migrate job, helpers, `NOTES.txt`), `helm/dagster/values.yaml`, `helm/dagster/values.schema.json`, `helm/dagster/schema/` (Pydantic `subschema/*`, `values.py`, `utils/*`, `cli.py`, `helm_template.py`), `helm/dagster/schema/schema_tests/`, `helm/dagster/schema/pyproject.toml`, `helm/dagster/schema/tox.ini`
