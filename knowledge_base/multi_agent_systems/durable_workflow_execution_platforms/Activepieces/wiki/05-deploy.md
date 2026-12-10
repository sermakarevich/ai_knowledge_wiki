> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Deploy
**In one sentence:** The deploy component packages Activepieces for operations via a Helm chart for Kubernetes and a Pulumi program for AWS ECS/Fargate with optional PostgreSQL and Redis.
## Key points
- Ships an `application`-type Helm chart `activepieces` version `0.6.0` targeting app version `0.92.0` (deploy/activepieces-helm/Chart.yaml:20, deploy/activepieces-helm/Chart.yaml:26).
- Declares three optional chart dependencies — `kubernetes-secret-generator 3.4.1`, `postgresql 11.7.2`, `redis 17.4.2` — each gated by an `.enabled` condition flag (deploy/activepieces-helm/Chart.yaml:28).
- Renders either a `StatefulSet` or an Argo `Rollout` from one template, selected by the `activepieces.workloadType` helper with explicit `workloadType` override support (deploy/activepieces-helm/templates/deployment.yaml:1, deploy/activepieces-helm/templates/_helpers.tpl:64).
- Injects configuration through `activepiecesConfig` plain values plus a `activepiecesEnvVariables` map of secret-name to `AP_*`/`OTEL_*` var names, with legacy `AP_ENCRYPTION_KEY`/`AP_JWT_SECRET` fallback lookups (deploy/activepieces-helm/templates/deployment.yaml:63, deploy/activepieces-helm/values.yaml:184).
- Auto-generates `AP_ENCRYPTION_KEY` (hex, length 32) and `AP_JWT_SECRET` (length 64) via `secret-generator` annotations on two Secrets (deploy/activepieces-helm/templates/secret.yaml:8).
- Provisions AWS with Pulumi: VPC plus ALB/Fargate security groups, optional RDS Postgres (`postgres 14.9`) and ElastiCache Redis (`redis 7.0`), and an ACM/Route53 HTTPS path when `domain` + `subDomain` are set (deploy/pulumi/index.ts:93, deploy/pulumi/index.ts:194, deploy/pulumi/index.ts:252).
- Supports local-image builds pushed to ECR when `deployLocalBuild` is true, otherwise deploys `activepieces/activepieces:latest` (or `IMAGE_NAME`/`imageName` override) (deploy/pulumi/index.ts:43).
---
## Helm chart packaging
Chart identity and app version (deploy/activepieces-helm/Chart.yaml:1):
```yaml
apiVersion: v2
name: activepieces
description: A Helm chart for Activepieces
type: application
version: 0.6.0
appVersion: "0.92.0"
```
Dependencies (deploy/activepieces-helm/Chart.yaml:28):
```yaml
dependencies:
  - name: kubernetes-secret-generator
    version: "3.4.1"
    repository: "https://helm.mittwald.de"
    condition: kubernetes-secret-generator.enabled
  - name: postgresql
    version: "11.7.2"
    repository: "https://charts.bitnami.com/bitnami"
    condition: postgresql.enabled
  - name: redis
    version: "17.4.2"
    repository: "https://charts.bitnami.com/bitnami"
    condition: redis.enabled
```
Packaging ignores build artifacts and VCS/IDE files (deploy/activepieces-helm/.helmignore:4, deploy/activepieces-helm/.gitignore:2):
```gitignore
charts/*.tgz
Chart.lock
```

## Workload, networking, and scaling templates
Workload selector helper (deploy/activepieces-helm/templates/_helpers.tpl:64):
```
{{- define "activepieces.workloadType" -}}
{{- $liveCluster := .Capabilities.APIVersions.Has "apps/v1/StatefulSet" }}
{{- $argoRollouts := .Capabilities.APIVersions.Has "argoproj.io/v1alpha1/Rollout" }}
{{- if .Values.workloadType }}
{{- .Values.workloadType }}
{{- else if and $liveCluster (not $argoRollouts) (not (lookup "v1" "Service" .Release.Namespace (printf "%s-preview" (include "activepieces.fullname" .)))) }}
{{- "statefulset" }}
{{- else }}
{{- "rollout" }}
{{- end }}
{{- end }}
```
The single workload template emits `kind: StatefulSet` or `kind: Rollout` on that basis (deploy/activepieces-helm/templates/deployment.yaml:1):
```yaml
{{- if eq (include "activepieces.workloadType" .) "statefulset" }}
apiVersion: apps/v1
kind: StatefulSet
{{- else }}
apiVersion: argoproj.io/v1alpha1
kind: Rollout
{{- end }}
```
Non-rollout branches add a `-preview` Service for blue-green plus `blueGreen` strategy fields `activeService`, `previewService`, `autoPromotionEnabled`, `scaleDownDelaySeconds` (deploy/activepieces-helm/templates/service.yaml:20, deploy/activepieces-helm/templates/deployment.yaml:149). StatefulSet branches instead set `serviceName`, `podManagementPolicy`, and a `cache` `volumeClaimTemplates` entry (deploy/activepieces-helm/templates/deployment.yaml:16, deploy/activepieces-helm/templates/deployment.yaml:136).

| Template | Resource | Key parameters |
|---|---|---|
| `templates/service.yaml` | `Service` (+ `-preview` Service when Rollout) | `service.type`, `service.port`, `targetPort: http`, extra `3000/api` port (deploy/activepieces-helm/templates/service.yaml:7) |
| `templates/ingress.yaml` | `Ingress networking.k8s.io/v1` (only when `ingress.enabled`) | `ingress.className`, `ingress.tls`, `ingress.hosts[].paths[]`, backend port `service.port` (deploy/activepieces-helm/templates/ingress.yaml:1) |
| `templates/hpa.yaml` | `HorizontalPodAutoscaler autoscaling/v2` (only when `autoscaling.enabled`) | `autoscaling.minReplicas`, `autoscaling.maxReplicas`, `targetCPUUtilizationPercentage`, `targetMemoryUtilizationPercentage`; targets StatefulSet or Rollout to match workload (deploy/activepieces-helm/templates/hpa.yaml:1) |
| `templates/pvc.yaml` | `PersistentVolumeClaim <fullname>-cache` (only when `persistence.enabled` and not StatefulSet) | `persistence.size`, `ReadWriteOnce` (deploy/activepieces-helm/templates/pvc.yaml:1) |
| `templates/tests/test-connection.yaml` | `Pod` helm test hook with `busybox` `wget` | probes `{{ fullname }}:{{ service.port }}/api/v1/health` (deploy/activepieces-helm/templates/tests/test-connection.yaml:15) |

Container defaults in the workload template (deploy/activepieces-helm/templates/deployment.yaml:51):
```yaml
image: "{{ .Values.image.repository }}:{{ .Values.image.tag | default .Chart.AppVersion }}"
imagePullPolicy: {{ .Values.image.pullPolicy }}
ports:
  - name: http
    containerPort: {{ .Values.container.port }}
envFrom:
  - secretRef:
      name: {{ include "activepieces.fullname" . }}-secrets
  - secretRef:
      name: {{ include "activepieces.fullname" . }}-jwt-secret
```
Liveness and readiness probes both `httpGet` path `/api/v1/health` on port `http` (deploy/activepieces-helm/values.yaml:93). `NOTES.txt` warns about ignored legacy `0.3.x`-format values (`activepieces`, `smtp`, `s3`, `queueUi`, `postgresql.*`, `redis.*`, external secrets, `persistence.storageClass`) and points at `activepiecesEnvVariables` / `persistence.storageClassName` migration docs (deploy/activepieces-helm/templates/NOTES.txt:15).

## Secrets and environment-variable wiring
Generated secrets (deploy/activepieces-helm/templates/secret.yaml:1):
```yaml
metadata:
  name: {{ include "activepieces.fullname" . }}-secrets
annotations:
  secret-generator.v1.mittwald.de/autogenerate: AP_ENCRYPTION_KEY
  secret-generator.v1.mittwald.de/encoding: hex
  secret-generator.v1.mittwald.de/length: "32"
---
metadata:
  name: {{ include "activepieces.fullname" . }}-jwt-secret
annotations:
  secret-generator.v1.mittwald.de/autogenerate: AP_JWT_SECRET
  secret-generator.v1.mittwald.de/length: "64"
```
Per-release plain values plus secret references (deploy/activepieces-helm/templates/deployment.yaml:63):
```yaml
{{- range $key, $value := .Values.activepiecesConfig }}
- name: {{ $key }}
  value: {{ $value | quote }}
{{- end }}
{{- range $secretName, $vars := .Values.activepiecesEnvVariables }}
{{- range $vars }}
- name: {{ . }}
  valueFrom:
    secretKeyRef:
      name: {{ index $ref 0 | quote }}
      key: {{ index $ref 1 }}
      optional: {{ index $ref 2 }}
```
Default secret-to-variable map groups (deploy/activepieces-helm/values.yaml:188), exact names:

| Secret key | Variables |
|---|---|
| `activepieces-config-secrets` | `AP_EDITION`, `AP_EXECUTION_MODE`, `AP_ENVIRONMENT`, `AP_FRONTEND_URL`, `AP_ENABLE_FLOW_ON_PUBLISH`, `AP_CLIENT_REAL_IP_HEADER`, `AP_DB_TYPE`, `AP_ENGINE_EXECUTABLE_PATH`, `AP_PLATFORM_ID_FOR_DEDICATED_WORKER`, `AP_PIECES_SYNC_MODE`, `AP_PIECES_SOURCE` |
| `activepieces-auth-secrets` | `AP_ENCRYPTION_KEY`, `AP_JWT_SECRET`, `AP_API_KEY`, `AP_WORKER_TOKEN`, `AP_GOOGLE_CLIENT_ID`, `AP_GOOGLE_CLIENT_SECRET`, `AP_FIREBASE_HASH_PARAMETERS` |
| `activepieces-queue-secrets` | `AP_QUEUE_UI_ENABLED`, `AP_QUEUE_UI_USERNAME`, `AP_QUEUE_UI_PASSWORD` |
| `activepieces-log-secrets` | `AP_LOG_LEVEL`, `AP_LOG_PRETTY`, `AP_SENTRY_DSN`, `AP_HYPERDX_TOKEN` |
| `activepieces-telemetry-secrets` | `AP_TELEMETRY_ENABLED`, `AP_OTEL_ENABLED`, `AP_FEATUREBASE_API_KEY` |
| `activepieces-limits-secrets` | `AP_DEFAULT_CONCURRENT_JOBS_LIMIT`, `AP_PROJECT_RATE_LIMITER_ENABLED`, `AP_API_RATE_LIMIT_AUTHN_ENABLED`, `AP_MAX_FILE_SIZE_MB`, `AP_MAX_FLOW_RUN_LOG_SIZE_MB`, `AP_EXECUTION_DATA_RETENTION_DAYS`, `AP_WEBHOOK_TIMEOUT_SECONDS` |
| `activepieces-cloudflare-secrets` | `AP_CLOUDFLARE_API_BASE`, `AP_CLOUDFLARE_ZONE_ID`, `AP_CLOUDFLARE_API_TOKEN` |
| `activepieces-integrations-secrets` | `AP_APP_WEBHOOK_SECRETS`, `AP_SECRET_MANAGER_API_KEY`, `AP_OPENROUTER_PROVISION_KEY`, `AP_TEMPLATES_API_KEY`, `AP_TEMPLATE_MANAGER_API_KEY` |
| `activepieces-db-secrets` | `AP_POSTGRES_DATABASE`, `AP_POSTGRES_HOST`, `AP_POSTGRES_PORT`, `AP_POSTGRES_PASSWORD`, `AP_POSTGRES_USERNAME`, `AP_POSTGRES_USE_SSL`, `AP_POSTGRES_POOL_SIZE`, `AP_POSTGRES_SSL_CA` |
| `activepieces-redis-secrets` | `AP_REDIS_TYPE`, `AP_REDIS_HOST`, `AP_REDIS_PORT`, `AP_REDIS_PASSWORD`, `AP_REDIS_USE_SSL`, `AP_REDIS_USER` |
| `activepieces-s3-secrets` | `AP_FILE_STORAGE_LOCATION`, `AP_S3_BUCKET`, `AP_S3_REGION`, `AP_S3_ENDPOINT`, `AP_S3_USE_SIGNED_URLS`, `AP_S3_ACCESS_KEY_ID`, `AP_S3_SECRET_ACCESS_KEY` |
| `activepieces-smtp-secrets` | `AP_SMTP_HOST`, `AP_SMTP_PORT`, `AP_SMTP_USERNAME`, `AP_SMTP_PASSWORD`, `AP_SMTP_SENDER_EMAIL`, `AP_SMTP_SENDER_NAME` |
| `activepieces-stripe-secrets` | `AP_STRIPE_SECRET_KEY`, `AP_STRIPE_WEBHOOK_SECRET` |
| `activepieces-otel-secrets` | `OTEL_EXPORTER_OTLP_ENDPOINT`, `OTEL_EXPORTER_OTLP_HEADERS` |

## Default values
Selected defaults (deploy/activepieces-helm/values.yaml:6):
```yaml
replicaCount: 1
image:
  repository: ghcr.io/activepieces/activepieces
  pullPolicy: IfNotPresent
  tag: ""
container:
  port: 80
service:
  type: ClusterIP
  port: 80
```

| Area | Defaults |
|---|---|
| `serviceAccount` | `create: true`, `automount: true`, `annotations: {}`, `name: ""` (deploy/activepieces-helm/values.yaml:23) |
| `ingress` | `enabled: false`, `className: ""`, example host `chart-example.local` path `/`, `tls: []` (deploy/activepieces-helm/values.yaml:64) |
| `autoscaling` | `enabled: false`, `minReplicas: 1`, `maxReplicas: 100`, `targetCPUUtilizationPercentage: 80` (deploy/activepieces-helm/values.yaml:107) |
| `rollout.blueGreen` | `autoPromotionEnabled: true`, `scaleDownDelaySeconds: 30` (deploy/activepieces-helm/values.yaml:114) |
| `persistence` | `enabled: true`, `size: 2Gi`, `mountPath: "/usr/src/app/cache"`, `storageClassName: ""` (cluster default) (deploy/activepieces-helm/values.yaml:119) |
| `postgresql` / `redis` subcharts | both `enabled: false`, images `bitnamilegacy/postgresql` and `bitnamilegacy/redis`; enabling requires adding `AP_DB_TYPE`/`AP_POSTGRES_*` and `AP_REDIS_TYPE`/`AP_REDIS_HOST`/`AP_REDIS_PORT`/`AP_REDIS_PASSWORD` vars (deploy/activepieces-helm/values.yaml:146, deploy/activepieces-helm/values.yaml:170) |

## OpenShift overlay
`values-openshift.yaml` adapts the chart to OpenShift 4.x `restricted-v2` SCC (deploy/activepieces-helm/values-openshift.yaml:1): container port moves to `8080` with `AP_PORT: "8080"`, pod/container contexts enforce `runAsNonRoot`, dropped `ALL` capabilities, no privilege escalation, `seccompProfile: RuntimeDefault`, and no fixed `runAsUser`/`fsGroup`; bundled Postgres/Redis security contexts are disabled so the SCC assigns IDs (deploy/activepieces-helm/values-openshift.yaml:36). It warns to set `AP_EXECUTION_MODE` to `SANDBOX_CODE_ONLY` (or `UNSANDBOXED`) in `activepieces-config-secrets` because `SANDBOX_PROCESS` and `SANDBOX_CODE_AND_PROCESS` need `CAP_SYS_ADMIN` (deploy/activepieces-helm/values-openshift.yaml:19).

## Pulumi AWS stack
Stack config (`deploy/pulumi/Pulumi.yaml:1`, runtime `nodejs`, default stack `activepieces-dev`):

| Config key | Default | Notes |
|---|---|---|
| `aws:region` | `us-west-2` | deploy target region |
| `environment` | `prod` | — |
| `containerCpu` / `containerMemory` / `containerInstances` | `256` / `512` / `1` | Fargate sizing |
| `usePostgres` / `dbIsPublic` | `true` / `false` | `dbUsername` `postgres`, `dbPassword` `postgres` (secret), `dbInstanceClass` `db.t3.micro` |
| `useRedis` / `redisNodeType` | `true` / `cache.t3.micro` | Redis 7 cluster |
| `domain` / `subDomain` | unset | when both set, creates ACM cert + Route53 records + HTTPS ALB |
| `apEncryptionKey` / `apJwtSecret` | blank auto-generate via `openssl rand -hex 16/32` | secrets (deploy/pulumi/index.ts:12) |

Shipped stacks: `activepieces-dev` (`environment: dev`, `usePostgres: false`, `useRedis: false`, `deployLocalBuild: false`, `256/512x1`, region `us-east-1`) and `activepieces-prod` (`environment: prod`, `deployLocalBuild: true` into `activepieces-prod-repo`, `usePostgres: true`, `useRedis: true`, `512/1024x1`, region `us-east-1`) (deploy/pulumi/Pulumi.activepieces-dev.yaml:4, deploy/pulumi/Pulumi.activepieces-prod.yaml:3). Without Postgres the task gets `AP_DB_TYPE=SQLITE3`; without Redis it gets `AP_QUEUE_MODE=MEMORY`; with them it gets `AP_POSTGRES_*` (host/port/user/password, `AP_POSTGRES_USE_SSL=false`) and `AP_REDIS_URL` (deploy/pulumi/index.ts:242, deploy/pulumi/index.ts:284). Networking is a 2-AZ VPC with single NAT gateway, an ALB security group open on 80/443, a Fargate group fed only from the ALB on port 80, and scoped RDS (5432) and Redis (6379) groups (deploy/pulumi/index.ts:107). `autotag.ts` merges `pulumi:Project`, `pulumi:Stack`, and `Created by` tags into every taggable resource via a stack transformation guarded by `isTaggable` (deploy/pulumi/autotag.ts:8). `package.json` pins `@pulumi/pulumi ^3.0.0`, `@pulumi/aws ^6.0.0`, `@pulumi/awsx ^2.20.0`, `@pulumi/docker ^4.4.0` (deploy/pulumi/package.json:8); `tsconfig.json` targets `es2016`/`commonjs` with `strict: true` and single file `index.ts` (deploy/pulumi/tsconfig.json:2). Pulumi README points to `https://www.activepieces.com/docs/install/options/aws` (deploy/pulumi/README.md:3).

**Covers:** `deploy/activepieces-helm/Chart.yaml`, `deploy/activepieces-helm/values.yaml`, `deploy/activepieces-helm/values-openshift.yaml`, `deploy/activepieces-helm/templates/deployment.yaml`, `deploy/activepieces-helm/templates/service.yaml`, `deploy/activepieces-helm/templates/ingress.yaml`, `deploy/activepieces-helm/templates/hpa.yaml`, `deploy/activepieces-helm/templates/pvc.yaml`, `deploy/activepieces-helm/templates/secret.yaml`, `deploy/activepieces-helm/templates/serviceaccount.yaml`, `deploy/activepieces-helm/templates/tests/test-connection.yaml`, `deploy/activepieces-helm/templates/_helpers.tpl`, `deploy/activepieces-helm/templates/NOTES.txt`, `deploy/activepieces-helm/.helmignore`, `deploy/activepieces-helm/.gitignore`, `deploy/pulumi/index.ts` (truncated in chunk after the plain-HTTP ALB branch — remaining ~2307 chars not covered), `deploy/pulumi/Pulumi.yaml`, `deploy/pulumi/Pulumi.activepieces-dev.yaml`, `deploy/pulumi/Pulumi.activepieces-prod.yaml`, `deploy/pulumi/autotag.ts`, `deploy/pulumi/taggable.ts`, `deploy/pulumi/package.json`, `deploy/pulumi/tsconfig.json`, `deploy/pulumi/README.md`, `deploy/pulumi/.gitignore`
