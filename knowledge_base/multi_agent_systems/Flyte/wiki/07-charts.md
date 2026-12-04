> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Charts
**In one sentence:** The `charts/` component packages every supported way to install Flyte 2 on Kubernetes as Helm charts with rendered ConfigMaps, Secrets, RBAC, Services, and Ingresses.
## Key points
- `charts/` contains four charts: `flyte-binary` (`version: v0.2.0`), `flyte-core` (`version: 0.1.0`), `flyte-devbox` (`appVersion: "1.16.1"`), and `flyteconnector` (`version: v2.0.0`) (charts/flyte-binary/Chart.yaml:11, charts/flyte-core/Chart.yaml:5, charts/flyte-devbox/Chart.yaml:24, charts/flyteconnector/Chart.yaml:5).
- `flyte-binary` and `flyte-core` both declare a local subchart dependency `file://../flyteconnector` version `v2.0.0` gated on the `flyteconnector.enabled` condition, while `flyte-devbox` additionally depends on `flyte-binary` plus `docker-registry`, `knative-serving`, and `rustfs` (charts/flyte-binary/Chart.yaml:14-17, charts/flyte-core/Chart.yaml:7-10, charts/flyte-devbox/Chart.yaml:26-42).
- The single binary runs as one `Deployment` with `replicas: 1`, `strategy: Recreate`, default args `--config /etc/flyte/config.d/*.yaml`, container ports `8090` (http), `9443` (webhook), `9444` (cache-internal), and a `wait-for-db` init container running `pg_isready` (charts/flyte-binary/templates/deployment.yaml:22-24, charts/flyte-binary/templates/deployment.yaml:109-115, charts/flyte-binary/templates/deployment.yaml:139-146, charts/flyte-binary/templates/deployment.yaml:77-87).
- Generated configuration is split into ConfigMap keys `000-core.yaml`, `001-plugins.yaml`, `002-database.yaml`, `003-storage.yaml` (plus `100-inline-config.yaml` when `configuration.inline` is set) and Secret keys `012-database-secrets.yaml`, `013-storage-secrets.yaml`, `copilot-storage-config.yaml`; setting `configuration.externalConfigMap` or `configuration.externalSecretRef` disables all generation (charts/flyte-binary/templates/configmap.yaml:1, charts/flyte-binary/templates/configmap.yaml:83-88, charts/flyte-binary/templates/config-secret.yaml:1, charts/flyte-binary/templates/config-secret.yaml:23-44, charts/flyte-binary/values.yaml:186-191).
- Co-pilot credential handling is centralized in the `flyte-binary.configuration.storageBlock` helper shared by the ConfigMap and the co-pilot Secret, gated by `flyte-binary.configuration.copilotStorageFromSecret`, and `flyte-binary.validateValues` fails the install when `configuration.co-pilot.storageSecretRef` is combined with external configuration (charts/flyte-binary/templates/_helpers.tpl:158, charts/flyte-binary/templates/_helpers.tpl:235, charts/flyte-binary/templates/_helpers.tpl:126-130).
- Ingress is split three ways: `http` serves the console plus all API paths (unless JWT routing is enabled), `api-jwt` serves only `flyte-binary.ingress.apiPaths`, and `wellknown` serves only the unauthenticated `/.well-known/oauth-authorization-server` and `AuthMetadataService` paths (charts/flyte-binary/templates/ingress/http.yaml:1, charts/flyte-binary/templates/ingress/http.yaml:55, charts/flyte-binary/templates/ingress/api-jwt.yaml:1, charts/flyte-binary/templates/ingress/wellknown.yaml:1).
- `flyte-core` runs each control-plane service as its own Deployment invoked as `/usr/local/bin/flyte --component <name> --config /etc/flyte/config.d/*.yaml` with `runs`, `actions`, `events`, `secret`, `cache`, `dataproxy`, and `executor` enabled and `app` disabled (requires Knative Serving), routing public API paths per component via `flyte-core.ingress.apiRoutes` (charts/flyte-core/values.yaml:22-23, charts/flyte-core/values.yaml:246-247, charts/flyte-core/templates/_helpers.tpl:167-196).
---
## flyte-binary — single-executable deployment
`charts/flyte-binary/Chart.yaml` declares the chart (charts/flyte-binary/Chart.yaml:1-17):
```yaml
apiVersion: v2
name: flyte-binary
description: Chart for basic single Flyte executable deployment
type: application
version: v0.2.0  # VERSION
dependencies:
  - name: flyteconnector
    version: v2.0.0
    repository: file://../flyteconnector
    condition: flyteconnector.enabled
```
`charts/flyte-binary/Makefile` renders manifests with `helm template` (charts/flyte-binary/Makefile:1, charts/flyte-binary/Makefile:12):
```make
GENERATED_FILE="gen/binary_manifest.yaml"
helm template binary-tst-deploy ./ -n flyte --dependency-update --debug --create-namespace -a rbac.authorization.k8s.io/v1 -a networking.k8s.io/v1/Ingress -a apiextensions.k8s.io/v1/CustomResourceDefinition > $(GENERATED_FILE)
```
The main Deployment (`charts/flyte-binary/templates/deployment.yaml`) pins one replica with `Recreate`, injects `POD_NAME`/`POD_NAMESPACE` from the downward API, defaults liveness/readiness probes to `httpGet: path: /healthz`, and mounts `config` at `/etc/flyte/config.d` plus `webhook-certs` at `/var/run/flyte/certs` (charts/flyte-binary/templates/deployment.yaml:22-24, charts/flyte-binary/templates/deployment.yaml:116-124, charts/flyte-binary/templates/deployment.yaml:150-167, charts/flyte-binary/templates/deployment.yaml:174-177). The config volume is a `projected` volume over the generated ConfigMap/Secret plus optional `inlineConfigMap`, `inlineSecretRef`, `extraInlineConfigMapRefs`, and `extraInlineSecretRefs`, or over the external ConfigMap/Secret when those are set (charts/flyte-binary/templates/deployment.yaml:191-225). Pod-template annotations carry `checksum/configuration` and `checksum/configuration-secret` so config changes roll the pods (charts/flyte-binary/templates/deployment.yaml:37-40).
### RBAC, services, console, ingress
- `clusterrole.yaml` grants verbs on `namespaces`, `pods`, `pods/log`, `podtemplates`, `events`, `taskactions` (`flyte.org`), `mutatingwebhookconfigurations`, and `secrets`, and auto-adds `serving.knative.dev` (`services`, `revisions`, `configurations`, `routes`) when `configuration.inline.internalApps.enabled` is true; `rbac.extraRules` appends verbatim (charts/flyte-binary/templates/clusterrole.yaml:30-41, charts/flyte-binary/templates/clusterrole.yaml:70-93, charts/flyte-binary/templates/clusterrole.yaml:106). The binding is created only when both `rbac.create` and `serviceAccount.create` are true (charts/flyte-binary/templates/clusterrolebinding.yaml:1).
- Services: `<fullname>-http` (port from `service.ports.http`, default `8090`), `<fullname>-webhook` (`443` to `9443`), and a headless `<fullname>` cache-invalidation service (`clusterIP: None`, port `9444`) kept separate from the admission service on purpose (charts/flyte-binary/templates/service/http.yaml:39, charts/flyte-binary/templates/service/webhook.yaml:9-13, charts/flyte-binary/templates/service/webhook-headless.yaml:8).
- The console is a second Deployment/Service pair (`<fullname>-console`, container port `8080`, service port `80`, default type `ClusterIP`, probes on `console.basePath` default `/v2`) (charts/flyte-binary/templates/console/deployment.yaml:14, charts/flyte-binary/templates/console/deployment.yaml:41, charts/flyte-binary/templates/console/deployment.yaml:50-61).
- API path helper `flyte-binary.ingress.apiPaths` enumerates the gRPC services routed to the binary (charts/flyte-binary/templates/_helpers.tpl:297-324):
```yaml
- /flyteidl2.workflow.RunService
- /flyteidl2.workflow.RunService/*
- /flyteidl2.task.TaskService
- /flyteidl2.dataproxy.DataProxyService
- /flyteidl2.cluster.ClusterService
- /flyteidl2.secret.SecretService
- /flyteidl2.project.ProjectService
- /flyteidl2.app.AppService
- /flyteidl2.trigger.TriggerService
- /flyteidl2.auth.IdentityService
- /flyteidl2.settings.SettingsService
```
## flyte-core — distributed core services
`charts/flyte-core/Chart.yaml` declares the distributed chart (charts/flyte-core/Chart.yaml:1-10):
```yaml
apiVersion: v2
name: flyte-core
description: Distributed Flyte 2 core services
version: 0.1.0 # VERSION
dependencies:
  - name: flyteconnector
    version: v2.0.0
    repository: file://../flyteconnector
    condition: flyteconnector.enabled
```
`charts/flyte-core/Makefile` exposes `lint` (`helm dependency build` + `helm lint`) and `template` targets (charts/flyte-core/Makefile:3-9). Helpers build per-component names, hosts, and URLs: `flyte-core.resourceName` prefixes only when an override configures one, and `flyte-core.componentServiceURL` renders `http://<component>.<namespace>:<port>` (charts/flyte-core/templates/_helpers.tpl:7-23, charts/flyte-core/templates/_helpers.tpl:52-54). The storage helper supports exactly `s3`, `gcs`, and `azure` providers and fails otherwise; the database helper strips `postgres.password` out of the ConfigMap rendering (secrets live in the Secret) (charts/flyte-core/templates/_helpers.tpl:124-164, charts/flyte-core/templates/_helpers.tpl:117-122).
Each component (`runs`, `actions`, `events`, `secret`, `cache`, `dataproxy`, `executor`, `app`, plus `console`) gets its own `configmap.yaml`, `deployment.yaml`, `poddisruptionbudget.yaml`, and `service.yaml` under `charts/flyte-core/templates/<component>/`, with shared `rbac.yaml`, `config-secret.yaml`, `serviceaccount.yaml`, `ingress/`, and the `flyte.org_taskactions.yaml` CRD. Each component ConfigMap is gated on `components.<name>.enabled` plus `not externalConfiguration` and renders `000-core.yaml` (logger plus component config) with an optional `100-inline.yaml` (charts/flyte-core/templates/actions/configmap.yaml:1, charts/flyte-core/templates/actions/configmap.yaml:14-23). The ingress helper maps public routes to the split services that serve them (charts/flyte-core/templates/_helpers.tpl:167-196):
```yaml
- component: runs
  paths:
    - /flyteidl2.workflow.RunService
    - /flyteidl2.task.TaskService
    - /flyteidl2.trigger.TriggerService
    - /flyteidl2.project.ProjectService
    - /flyteidl2.auth.IdentityService
- component: actions
  paths:
    - /flyteidl2.actions.ActionsService
- component: events
  paths:
    - /flyteidl2.workflow.EventsProxyService
- component: cache
  paths:
    - /flyteidl2.cacheservice.v2.CacheService
- component: dataproxy
  paths:
    - /flyteidl2.dataproxy.DataProxyService
    - /flyteidl2.cluster.ClusterService
    - /flyteidl2.workflow.TranslatorService
- component: secret
  paths:
    - /flyteidl2.secret.SecretService
- component: app
  paths:
    - /flyteidl2.app.AppService
    - /flyteidl2.app.AppLogsService
```
Unauthenticated OAuth discovery (`/.well-known/oauth-authorization-server`, `AuthMetadataService`) is served by `runs` (charts/flyte-core/templates/_helpers.tpl:199-204).
## flyte-devbox — local demo cluster
`charts/flyte-devbox/Chart.yaml` is the local demo chart: dependencies are `docker-registry` 2.2.2, `flyte-binary` v0.2.0, `knative-serving` 1.18.3, and `rustfs` 0.0.94 (charts/flyte-devbox/Chart.yaml:24, charts/flyte-devbox/Chart.yaml:26-42). Helpers name the inline extra-config ConfigMap (`<release>-extra-config`), the cluster-resource-templates ConfigMap (`<release>-extra-cluster-resource-templates`), and the `db`, `rustfs`, and `registry` volumes, plus a dev-mode headless local service (`<release>-local`) (charts/flyte-devbox/templates/_helpers.tpl:67-69, charts/flyte-devbox/templates/_helpers.tpl:81-83, charts/flyte-devbox/templates/_helpers.tpl:111-113). The two `config/` templates render empty inline ConfigMaps only when `flyte-binary.enabled`, and `local/console.yaml` renders a standalone console only when `flyte-binary` is disabled with `sandbox.dev` and `sandbox.console.enabled` (charts/flyte-devbox/templates/config/configuration-inline-configmap.yaml:1, charts/flyte-devbox/templates/local/console.yaml:1). Devbox pins sandbox images and local backends in its README defaults: postgres host `postgresql` with password `postgres`, S3-compatible storage at `http://rustfs-svc.{{ .Release.Namespace }}:9000` with `accesskey` credentials `rustfs`/`rustfsstorage`, and `sandbox`-tagged `flyte-binary-v2`/console images (charts/flyte-devbox/README.md:34, charts/flyte-devbox/README.md:72-77, charts/flyte-devbox/README.md:81-83). Storage templates add `registry` (20Gi, `/var/lib/flyte/storage/registry`) and `rustfs` (1Gi, `/var/lib/flyte/storage/rustfs`) manual-storage-class PV/PVC pairs gated on `docker-registry.enabled` and `rustfs.enabled` (charts/flyte-devbox/templates/storage/registry/pv.yaml:1, charts/flyte-devbox/templates/storage/registry/pv.yaml:14, charts/flyte-devbox/templates/storage/registry/pv.yaml:16, charts/flyte-devbox/templates/storage/rustfs/pv.yaml:1, charts/flyte-devbox/templates/storage/rustfs/pv.yaml:14). `proxy/ingress.yaml` renders an `-api` Ingress for `/healthz`, `/readyz` (Exact) and `/flyteidl2.` (Prefix) plus a `flyte-console` Ingress, targeting either the `flyte-binary` services or the dev-mode local headless service (charts/flyte-devbox/templates/proxy/ingress.yaml:1, charts/flyte-devbox/templates/proxy/ingress.yaml:18, charts/flyte-devbox/templates/proxy/ingress.yaml:27).
## flyteconnector — connector subchart
`charts/flyteconnector/Chart.yaml` is `A Helm chart for Flyte connector`, version `v2.0.0` (charts/flyteconnector/Chart.yaml:3, charts/flyteconnector/Chart.yaml:5). The Deployment runs command `c0` in container `flyteconnector`, image default `ghcr.io/flyteorg/flyte-connectors:py3.12-v2.3.6`, port `connector-grpc:8000`, with a gRPC readiness probe (`port: 8000`, `initialDelaySeconds: 1`, `periodSeconds: 3`) and optional `connectorSecret` volume mounted at `/etc/secrets` (charts/flyteconnector/templates/connector/deployment.yaml:25-26, charts/flyteconnector/values.yaml:22, charts/flyteconnector/values.yaml:73-76, charts/flyteconnector/templates/_helpers.tpl:43-54). The Service is `ClusterIP` with annotation `projectcontour.io/upstream-protocol.h2c: grpc`, port `8000` targeting `connector-grpc` (charts/flyteconnector/values.yaml:43-46, charts/flyteconnector/templates/connector/service.yaml:15-19). RBAC (`ClusterRole`/`ClusterRoleBinding` for `secrets get`, needed for per-project Databricks token auth) is created only when `rbac.enabled` (default `false`); the Secret template renders only when `connectorSecret.secretData` is set (charts/flyteconnector/values.yaml:61, charts/flyteconnector/values.yaml:63-69, charts/flyteconnector/templates/connector/rbac.yaml:1, charts/flyteconnector/templates/connector/secret.yaml:1).
`flyte-binary` points its connector client at this subchart by default: `configuration.connectorService.defaultConnector.endpoint: "k8s://flyteconnector.flyte:8000"` with `insecure: true`, `timeouts: {GetTask: 10s, ListAgents: 3s}`, `defaultTimeout: 10s` (charts/flyte-binary/values.yaml:177-181).
## Configuration reference (exact parameter names)
flyte-binary database/storage/logging/co-pilot defaults (`charts/flyte-binary/values.yaml`):
| Key | Default | Notes |
|---|---|---|
| `configuration.database.maxIdleConnections` / `maxOpenConnections` / `connMaxLifeTime` | `10` / `100` / `1h` | Rendered under `runs.database`; password stripped to Secret (charts/flyte-binary/values.yaml:72-74) |
| `configuration.database.postgres.host` / `port` / `dbname` / `username` | `"127.0.0.1"` / `5432` / `flyte` / `postgres` | `wait-for-db` derives from here (charts/flyte-binary/values.yaml:76-77) |
| `configuration.database.postgres.password` / `passwordPath` | `""` / `""` | Mutually exclusive; `password` creates Secret key `012-database-secrets.yaml` (charts/flyte-binary/values.yaml:80-88) |
| `configuration.storage.metadataContainer` / `provider` | `"my-organization-flyte-container"` / `s3` | `provider` must be `s3`, `azure`, or `gcs` (charts/flyte-binary/values.yaml:94, charts/flyte-binary/values.yaml:96) |
| `configuration.storage.providerConfig.s3.region` / `authType` / `disableSSL` / `v2Signing` | `"us-east-1"` / `"iam"` / `false` / `false` | `authType` must be `iam` or `accesskey` (charts/flyte-binary/values.yaml:102, charts/flyte-binary/values.yaml:113) |
| `configuration.logging.level` | `1` | Plugin flags `kubernetes`/`cloudwatch`/`stackdriver` default `false` (charts/flyte-binary/values.yaml:137) |
| `configuration.co-pilot.image.repository` / `tag` | `cr.flyte.org/flyteorg/flyte-binary-v2` / `latest` | Same image as main deployment, bumped in lockstep (charts/flyte-binary/values.yaml:161) |
| `configuration.co-pilot.storageSecretRef` | `""` | Bring-your-own co-pilot Secret; incompatible with external config (charts/flyte-binary/values.yaml:173) |
| `deployment.image.repository` / `tag` / `pullPolicy` | `cr.flyte.org/flyteorg/flyte-binary-v2` / `latest` / `IfNotPresent` | Wait-for-DB image `postgres:15-alpine` (charts/flyte-binary/values.yaml:212, charts/flyte-binary/values.yaml:254-258) |
| `ingress.create` / `host` / `ingressClassName` | `false` / `""` / `""` | Per-ingress overrides: `httpIngressClassName`, `apiJwtIngress.*`, `wellknownIngress.*` (charts/flyte-binary/README.md:152, charts/flyte-binary/README.md:149) |
| `service.type` / `service.ports.http` | `"ClusterIP"` / `""` (template defaults `8090`) | `rbac.create` and `serviceAccount.create` default `true` (charts/flyte-binary/README.md:182, charts/flyte-binary/README.md:169, charts/flyte-binary/README.md:184) |
flyte-core per-component flags (`charts/flyte-core/values.yaml`): every component takes `enabled`, `replicaCount: 1`, `image.repository: cr.flyte.org/flyteorg/flyte-binary-v2` / `tag: latest`, `command: [/usr/bin/tini, -g, --, /usr/local/bin/flyte]`, `args: [--component, <name>, --config, /etc/flyte/config.d/*.yaml]`, plus `extraEnv`, `resources`, `podDisruptionBudget` (opt-in, `maxUnavailable: 1`), `service.type: ClusterIP`, and hardened `securityContext: {allowPrivilegeEscalation: false, capabilities: {drop: [ALL]}}` (charts/flyte-core/values.yaml:16-23, charts/flyte-core/values.yaml:339-345). `components.app.enabled` is `false` (charts/flyte-core/values.yaml:247). Shared `configuration` supports `externalConfigMap`/`externalSecretRef` (must then include all component service URLs, database, and storage) and `inline.plugins.k8s` co-pilot image plus `default-env-vars` (`_U_EP_OVERRIDE` pointing at the actions service, `_U_INSECURE: "true"`, `_U_USE_ACTIONS: "1"`) (charts/flyte-core/values.yaml:389-390, charts/flyte-core/values.yaml:399-407).
Truncated in the source chunk (contents beyond the excerpt not described): the tail of `charts/flyte-binary/templates/_helpers.tpl` (451 chars), the `flyte.org_taskactions.yaml` CRD bodies in both `flyte-binary` and `flyte-core` (4531 chars each), the tail of `charts/flyte-binary/values.yaml` after `genAdminAuthSecret` (8913 chars), most of the `charts/flyte-core/README.md` values table (23387 chars), and the tail of `charts/flyte-core/values.yaml` after `configuration.kubernetes.namespace` (6155 chars).
**Covers:** charts/flyte-binary (Chart.yaml, Makefile, values.yaml, templates/_helpers.tpl, clusterrole.yaml, clusterrolebinding.yaml, config-secret.yaml, configmap.yaml, console/deployment.yaml, console/service.yaml, crds/flyte.org_taskactions.yaml [truncated], deployment.yaml, ingress/api-jwt.yaml, ingress/http.yaml, ingress/wellknown.yaml, service/http.yaml, service/webhook-headless.yaml, service/webhook.yaml, serviceaccount.yaml); charts/flyte-core (Chart.yaml, Makefile, values.yaml [tail truncated], templates/_helpers.tpl, per-component actions/app/cache/dataproxy/events/executor/runs/secret configmap+deployment+poddisruptionbudget+service, config-secret.yaml, console/*, crds/flyte.org_taskactions.yaml [truncated], ingress/*, rbac.yaml, serviceaccount.yaml); charts/flyte-devbox (Chart.yaml, values.yaml, templates/_helpers.tpl, config/*, local/*, proxy/*, storage/registry/*, storage/rustfs/*); charts/flyteconnector (Chart.yaml, values.yaml, templates/_helpers.tpl, connector/deployment.yaml, connector/rbac.yaml, connector/secret.yaml, connector/service.yaml, connector/serviceaccount.yaml)
