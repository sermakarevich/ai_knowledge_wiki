[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Helm
**In one sentence:** The `helm/` chart deploys the whole Astron Agent platform on Kubernetes via `helm install astron-agent . -n astron-agent --create-namespace` with bundled infrastructure, core/console Deployments, ingress routing, and generated secrets.
## Key points
- The chart is `apiVersion: v2`, `name: astron-agent`, `version: 1.0.0`, `appVersion: "latest"` for an AI Agent Builder Platform with Authentication (helm/astron-agent/Chart.yaml:145-150).
- Prerequisites are a working K8s cluster with `kubectl`, an Ingress Controller such as `ingress-nginx` when `ingress.enabled=true`, and Helm 3 (helm/README.md:13-15).
- Install flow is edit `astron-agent/values.yaml` (`global.astronAgentVersion`, `global.hostBaseAddress`, `ingress.hosts`) then `helm install astron-agent . -n astron-agent --create-namespace` (helm/README.md:33-57).
- `values.yaml` defaults pin infrastructure images and sizes, e.g. `postgresql.image: postgres:14`, `mysql.image: mysql:8.4`, `redis.image: redis:7`, MinIO digest `docker.io/bitnamilegacy/minio:2025.7.23-debian-12-r5@sha256:6dabb4...`, and `casdoor.image: casbin/casdoor:v2.67.0` on `NodePort 30800` (helm/astron-agent/values.yaml:4455-4599).
- Object storage never leaves the cluster by accident: `global.hostBaseAddress` is application-only while MinIO URLs come from `minio.publicEndpoint` / `minio.external.endpoint`, and `examples/external-minio-values.yaml` shows disabling bundled MinIO with `minio.enabled: false` plus `auth.existingSecret: astron-agent-external-s3` (helm/astron-agent/values.yaml:4390-4393, helm/astron-agent/examples/external-minio-values.yaml:174-186).
- Ingress creates four routes with a fail-closed security boundary: `/` to console-frontend, `/workflow/v1/chat/completions` + `/workflow/v1/resume` behind `auth-url` to console-hub, regex `/console-api/chat-message(/|$)(.*)` and generic `/console-api(/|$)(.*)`, where three longer deny paths route to selectorless `console-api-deny:80` with no endpoints (HTTP 503) (helm/astron-agent/templates/ingress.yaml:3678-3887, helm/astron-agent/templates/console/console-api-deny-service.yaml:2430-2446).
- Secrets are generated and preserved via `lookup` + `randAlphaNum`, including 64-char `workflow-internal-api-key`, 48-char tenant `tenant-key`/`tenant-secret` (`k%s`/`s%s` with `randAlphaNum 47`), artifact-upload/sandbox-runtime tokens, and `checksum/*` annotations that roll Deployments on rotation (helm/astron-agent/templates/secrets.yaml:3896-3920, helm/astron-agent/templates/tenant-bootstrap-secret.yaml:4005-4032, helm/astron-agent/templates/console/console-hub-deployment.yaml:2614-2623).
- Every Deployment waits on DNS (`nslookup ...-mysql`, `...-redis`, `...-postgres`, `...-minio`) and rejects weak/default object-storage credentials (`[ "${#OSS_ACCESS_KEY_ID}" -ge 8 ]`, `[ "${#OSS_ACCESS_KEY_SECRET}" -ge 16 ]`, blocklists `minioadmin|admin|...`) before starting (helm/astron-agent/templates/auth/casdoor-deployment.yaml:2072-2083, helm/astron-agent/templates/console/console-hub-deployment.yaml:2638-2681).
---
## Chart metadata and deploy guide
Chart identity (verbatim, helm/astron-agent/Chart.yaml:145-150):
```
apiVersion: v2
name: astron-agent
description: A Helm chart for Astron Agent - AI Agent Builder Platform with Authentication
type: application
version: 1.0.0
appVersion: "latest"
```
Deploy commands (verbatim, helm/README.md:55-58):
```bash
# 使用 Helm 安装
helm install astron-agent . -n astron-agent --create-namespace
```
Key edit block (verbatim, helm/README.md:33-49):
```yaml
global:
  astronAgentVersion: latest
  hostBaseAddress: "http://your-domain.com"
ingress:
  enabled: true
  hosts:
    - host: your-domain.com
```
No-LoadBalancer fallback documents NodePort + external Nginx `proxy_pass http://<any-k8s-node-ip>:<ingress-nodeport>` with `Host`, `X-Real-IP`, `X-Forwarded-For`, `X-Forwarded-Proto` headers (helm/README.md:66-89).

## Values and global config
`global` defaults (verbatim, helm/astron-agent/values.yaml:4385-4393):
```yaml
global:
  imageRegistry: ghcr.io/iflytek/astron-agent
  imagePullPolicy: IfNotPresent
  storageClass: ""
  astronAgentVersion: latest
  hostBaseAddress: "http://astron-agent.example.com"
```

| Flag | Default | Effect |
|---|---|---|
| `fullnameOverride` | `"astron-agent"` | consistent resource prefix (helm/astron-agent/values.yaml:4443) |
| `postgresql.enabled` / `auth.database` | `true` / `sparkdb_manager` | bundled Postgres `postgres:14`, user `spark` (helm/astron-agent/values.yaml:4453-4470) |
| `mysql.enabled` / `auth.rootPassword` | `true` / `root123` | bundled `mysql:8.4` (helm/astron-agent/values.yaml:4476-4492) |
| `redis.enabled` / `auth.password` | `true` / `123` | bundled `redis:7` (helm/astron-agent/values.yaml:4497-4512) |
| `minio.enabled` / `service.type` / `consoleService.type` | `true` / `ClusterIP` / `ClusterIP` | API `:9000`, console `:9001`, console kept ClusterIP by default (helm/astron-agent/values.yaml:4518-4570) |
| `casdoor.service.type:port:nodePort` | `NodePort:8000:30800` | auth UI exposed on 30800 (helm/astron-agent/values.yaml:4588-4591) |
| `tenantBootstrap.tenantId` | `"680ab54f"` | stable ID referenced by existing data (helm/astron-agent/values.yaml:4427-4428) |
| `langfuse.enabled` | `false` | shared Agent+Workflow OTLP/HTTP export off by default (helm/astron-agent/values.yaml:4396-4397) |

MinIO shared-secret shape (verbatim, helm/astron-agent/values.yaml:4538-4558):
```yaml
auth:
  existingSecret: ""
  rootUserKey: root-user
  rootPasswordKey: root-password
  existingSecretChecksum: ""
  rootUser: minioadmin
  rootPassword: minioadmin123
publicEndpoint: ""
external:
  endpoint: ""
  publicEndpoint: ""
```
External-MinIO example (verbatim, helm/astron-agent/examples/external-minio-values.yaml:174-186):
```yaml
minio:
  enabled: false
  auth:
    existingSecret: astron-agent-external-s3
    rootUserKey: access-key
    rootPasswordKey: secret-key
  external:
    endpoint: https://s3.internal.example.com
    publicEndpoint: https://objects.example.com
```

## Helpers (`templates/_helpers.tpl`)
Defines `astron-agent.fullname` (`fullnameOverride` or `Release.Name-Chart.Name`, trunc 63), `astron-agent.labels`/`selectorLabels`, per-service hosts (`astron-agent.postgresql.host`, `astron-agent.mysql.host`, `astron-agent.redis.host`, `astron-agent.casdoor.host`), core URLs (`astron-agent.coreTenant.url` → `http://%s-core-tenant:%d`), MinIO resolvers (`astron-agent.minioSecretName`, `astron-agent.minioEndpoint` requiring exact `http(s)` origin), `workflowInternalAuth*` (32–128 char keys, `randAlphaNum 64` fallback), and `tenantBootstrap*` (32–50 char `varchar(50)`-capped credentials) (helm/astron-agent/templates/_helpers.tpl:1757-2038).
Core URL helper (verbatim, helm/astron-agent/templates/_helpers.tpl:1855-1856):
```
{{- define "astron-agent.coreTenant.url" -}}
{{- printf "http://%s-core-tenant:%d" (include "astron-agent.fullname" .) (.Values.coreTenant.service.port | int) }}
```
MinIO endpoint validation (verbatim, helm/astron-agent/templates/_helpers.tpl:1930-1932):
```
{{- fail "the configured MinIO/S3 endpoint must be an exact http(s) origin without userinfo, path, query parameters, or fragments" -}}
```

## Auth (Casdoor)
`casdoor-deployment.yaml` (when `casdoor.enabled`) runs `image: "{{ .Values.casdoor.image }}"`, `runAsUser: 0`, `wait-for-mysql` via `nslookup ...-casdoor-mysql`, sets `origin`/`originFrontend` to `hostBaseAddress:nodePort`, mounts `conf-ro` ConfigMap + writable `conf` emptyDir, and runs `command: ["/bin/sh", "/entrypoint.sh"]` (helm/astron-agent/templates/auth/casdoor-deployment.yaml:2045-2130). `entrypoint.sh` copies `/conf-ro/*` to `/conf/` and renders the template (verbatim, helm/astron-agent/files/casdoor/entrypoint.sh:322-333):
```sh
cp -v /conf-ro/* /conf/ 2>/dev/null || true
sed -e "s|\${CONSOLE_DOMAIN}|${CONSOLE_DOMAIN}|g" \
    -e "s|\${HOST_BASE_ADDRESS}|${HOST_BASE_ADDRESS}|g" \
    /conf-ro/init_data.json.template > /conf/init_data.json
exec /server --createDatabase=true
```
`app.conf` pins `driverName = mysql`, `dataSourceName = root:casdoor_root123@tcp(astron-agent-casdoor-mysql:3306)/`, `httpport = 8000` (helm/astron-agent/files/casdoor/conf/app.conf:193-197). The template uses `"redirectUris": ["${HOST_BASE_ADDRESS}/callback"]` with `clientId: astron-agent-client`, `expireInHours: 168` (helm/astron-agent/files/casdoor/conf/init_data.json.template:282-290). Casdoor MySQL is a `StatefulSet mysql:8.4` with 10Gi `casdoor-mysql-data` and `mysqladmin ping` probes (helm/astron-agent/templates/auth/casdoor-mysql-statefulset.yaml:2198-2264).

## Infrastructure (Postgres/MySQL/Redis/MinIO)
All four use headless `ClusterIP: None` Services plus StatefulSets with `volumeClaimTemplates` honoring `global.storageClass`, or `emptyDir` when persistence is off (helm/astron-agent/templates/infrastructure/mysql-service.yaml:3318-3338, helm/astron-agent/templates/infrastructure/postgresql-statefulset.yaml:3538-3554, helm/astron-agent/templates/infrastructure/redis-statefulset.yaml:3655-3673, helm/astron-agent/templates/infrastructure/minio-statefulset.yaml:3295-3312). Sizes: postgres/mysql 10Gi, redis 5Gi, minio 20Gi (helm/astron-agent/values.yaml:4464-4532). MinIO runs `minio server /data --console-address ":9001"` with `MINIO_SERVER_URL` from `minioPublicEndpoint` and `/minio/health/live|ready` probes (helm/astron-agent/templates/infrastructure/minio-statefulset.yaml:3248-3289). `minio-secret.yaml` creates `<fullname>-minio-credentials` from `rootUser`/`rootPassword` unless `existingSecret` is set (helm/astron-agent/templates/infrastructure/minio-secret.yaml:3113-3127).

## Core services (`templates/core/core-services.yaml`)
One loop renders Deployments for `coreTenant, coreDatabase, coreRpa, coreLink, coreAitools, coreAgent, coreKnowledge, coreWorkflow` (helm/astron-agent/templates/core/core-services.yaml:2877). Shared behavior: `wait-for-dependencies` on postgres+mysql+redis (+minio), object-storage credential gate for aitools/workflow, `ossEndpoint`/`ossDownloadHost` derived from `minioEndpoint`/`minioPublicEndpoint`, passwords from `-mysql-secret`/`-postgres-secret`/`-redis-secret`, tenant triple `TENANT_ID/KEY/SECRET`, `WORKFLOW_INTERNAL_API_KEY` for agent+workflow, and `SKILL_SANDBOX_ARTIFACT_UPLOAD_URL: http://%s-console-hub:%d/workflow/artifacts/internal-upload` (helm/astron-agent/templates/core/core-services.yaml:2945-3106). Ports from `values.yaml`: tenant `5052`, database `7990`, rpa `17198`, link `18888`, aitools `18668`, agent `17870`, knowledge `20010` (helm/astron-agent/values.yaml:4616-4823).

## Console (hub + frontend)
`console-frontend` Deployment injects `CONSOLE_CASDOOR_URL: hostBaseAddress:nodePort`, `CONSOLE_CASDOOR_ID/APP/ORG`, with `tcpSocket` probes (helm/astron-agent/templates/console/console-frontend-deployment.yaml:2480-2509). `console-hub` maps env by key class: `consoleCasdoorUrl/oauth2IssuerUri` → `hostBaseAddress:nodePort`, `consoleDomain` → `hostBaseAddress`, `ossEndpoint` → `minioEndpoint`, `ossRemoteEndpoint` → `minioPublicEndpoint`, `mysqlPassword/redisPassword/ossAccessKey*` → secretKeyRefs, tenant keys → `tenantBootstrapSecret`, plus canonical `TENANT_ID/KEY/SECRET`, `APP_APIKEY/SECRET`, `SKILL_SANDBOX_*`, `WORKFLOW_INTERNAL_API_KEY` (helm/astron-agent/templates/console/console-hub-deployment.yaml:2687-2785). Artifact buckets must differ (`skillSandboxArtifactBucket must differ from ossBucketConsole`) and artifact/sandbox tokens must be independent Secrets of ≥32 chars (helm/astron-agent/templates/console/console-hub-artifact-upload-secret.yaml:2540-2558).

## Ingress and NOTES
SSE annotations on all Ingresses (verbatim, helm/astron-agent/templates/ingress.yaml:3693-3699):
```yaml
nginx.ingress.kubernetes.io/proxy-buffering: "off"
nginx.ingress.kubernetes.io/proxy-read-timeout: "1800"
nginx.ingress.kubernetes.io/proxy-send-timeout: "1800"
nginx.ingress.kubernetes.io/proxy-body-size: "20m"
```
Workflow Ingress adds `auth-url: http://<fullname>-console-hub.<ns>.svc.cluster.local:<port>/internal/gateway/auth/workflow` with `auth-response-headers: "X-Consumer-Username,X-Workflow-Gateway-Timestamp,X-Workflow-Gateway-Signature"` (helm/astron-agent/templates/ingress.yaml:3748-3750). `NOTES.txt` warns the deny routing relies on longest-regex-path ordering and advises non-nginx controllers to verify ordering or set `ingress.enabled=false` (helm/astron-agent/templates/NOTES.txt:1615-1619).

## ConfigMaps, Secrets, ServiceAccount
`configmaps.yaml` embeds `files/casdoor/*` (`app.conf`, `init_data.json`, template, `entrypoint.sh`), globs `files/pgsql/*.sql` and `files/mysql/*.sql`, and per-service `files/config/{tenant,database,rpa,link,aitools,agent,knowledge,workflow}/config.*` (helm/astron-agent/templates/configmaps.yaml:2297-2425). `secrets.yaml` manages workflow-internal-auth (reuse valid 32–128 char key else `randAlphaNum 64`), `-postgres-secret`, `-mysql-secret`, `-redis-secret`, `-casdoor-mysql-secret` (helm/astron-agent/templates/secrets.yaml:3893-3970). `serviceaccount.yaml` creates the account only when `serviceAccount.create` is true (helm/astron-agent/templates/serviceaccount.yaml:3975-3987).

## DB seed files and service env defaults
- `files/mysql/agent.sql`: `CREATE DATABASE IF NOT EXISTS agent` + `bot_config(app_id, bot_id, knowledge_config, model_config, tool_ids, mcp_server_ids/urls, flow_ids)` (helm/astron-agent/files/mysql/agent.sql:1237-1268).
- `files/mysql/console.sql`: only `CREATE DATABASE IF NOT EXISTS astron_console` (helm/astron-agent/files/mysql/console.sql:1272-1275).
- `files/mysql/link.sql`: `tools_schema` with `UNIQUE KEY unique_tool_version (tool_id, version, is_deleted)` plus four `INSERT`s (smarttts `tool@8b2262bef821000`, image_generate, image_understanding, ocr) pointing at `http://core-aitools:18668` (helm/astron-agent/files/mysql/link.sql:1292-1356).
- `files/mysql/tenant.sql`: `tb_app` seeded with `('680ab54f','星辰租户',...)` and `tb_auth(app_id,api_key)` (helm/astron-agent/files/mysql/tenant.sql:1375-1413).
- `files/mysql/workflow.sql`: tables `app, app_source, flow, license, workflow_node_history` with seed `(1,1,'admin','星辰',...)` (helm/astron-agent/files/mysql/workflow.sql:1429-1529).
- `files/pgsql/memory.sql`: `\c sparkdb_manager`, `sparkdb_manager.database_meta` + `schema_meta` with indexes on `(app_id)`, `(uid)`, `(space_id)` (helm/astron-agent/files/pgsql/memory.sql:1540-1581).
- Service env defaults: agent `SERVICE_PORT=17870`, aitools `18668`, link `18888`, rpa `17198`, workflow `7880`, knowledge `20010`, database `7990`, tenant `port = 5052` (helm/astron-agent/files/config/agent/config.env:350-360, helm/astron-agent/files/config/aitools/config.env:481-485, helm/astron-agent/files/config/link/config.env:797-802, helm/astron-agent/files/config/rpa/config.env:920-923, helm/astron-agent/files/config/workflow/config.env:1026-1029, helm/astron-agent/files/config/knowledge/config.env:702-706, helm/astron-agent/files/config/database/config.env:629-632, helm/astron-agent/files/config/tenant/config.toml:1001-1003).

## Tests and packaging
`tests/verify_tenant_bootstrap.py` is render-only (`helm template astron-agent <chart> --namespace astron-agent`), asserting no legacy `7b709739e8da44536127a333c7603a83` / placeholder `CHANGE_ME_WORKFLOW_INTERNAL_API_KEY` leaks, 48-char tenant key/secret, per-deployment `TENANT_*`/`APP_*`/`COMMON_*`/`MAAS_*` bindings, and workflow `X-Workflow-Gateway-*` headers without `X-Workflow-Internal-Key` (helm/astron-agent/tests/verify_tenant_bootstrap.py:4041-4104, helm/astron-agent/tests/verify_tenant_bootstrap.py:4288-4346). `.helmignore` excludes VCS, swap/backup, IDE, test, CI, docs, and example paths (helm/astron-agent/.helmignore:104-139).

Truncated in chunk: `templates/_helpers.tpl` (13704 chars cut), `templates/core/core-services.yaml` (7685 chars cut), `tests/verify_tenant_bootstrap.py` (10175 chars cut), and `values.yaml` (8278 chars cut, cutting off `coreWorkflow` env and everything after); claims above use only the visible portions.
**Covers:** helm/README.md, helm/astron-agent/Chart.yaml, helm/astron-agent/.helmignore, helm/astron-agent/values.yaml, helm/astron-agent/examples/external-minio-values.yaml, helm/astron-agent/files/casdoor/, helm/astron-agent/files/config/, helm/astron-agent/files/mysql/, helm/astron-agent/files/pgsql/, helm/astron-agent/templates/
