> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Infra
**In one sentence:** Infra packages the Temporal worker Helm chart with KEDA autoscaling plus the Terraform EKS/RDS/KMS/S3 platform and ingress that runs it.
## Key points
- Helm chart `julep-worker` deploys a Temporal worker with KEDA Temporal autoscaling as `type: application` `version: 0.1.0` (`infra/helm/julep-worker/Chart.yaml:9-14`).
- The worker `Deployment` starts at `replicas: 0` with a 30s grace period and `/healthz`/`/readyz` probes, expecting KEDA to scale it (`infra/helm/julep-worker/templates/deployment.yaml:36,59,132-141`).
- The worker container is configured entirely by env (`WORKER_CONTEXT_FACTORY` required, `TEMPORAL_ADDRESS/NAMESPACE/TASK_QUEUE`, payload-codec keys, `ANTHROPIC_API_KEY`) plus `worker.environment`/`secretEnvironment` maps (`infra/helm/julep-worker/templates/deployment.yaml:68-128`).
- The `ScaledObject` scales the release on the lane's Temporal `taskQueue` with `queueTypes: workflow,activity` and `targetQueueSize`/`activationTargetQueueSize` (`infra/helm/julep-worker/templates/scaledobject.yaml:164-178`).
- A Helm-test `Job` runs `julep worker --smoke-test-seconds 3` against a derived `<taskQueue>-smoke` queue with 90s deadline and no retries (`infra/helm/julep-worker/templates/smoke-test.yaml:216-217,234-235,250`).
- The Terraform demo stack creates EKS Auto Mode, KMS-encrypted ECR/S3-CAS/RDS, KEDA and Temporal-on-RDS installs, and a Secrets Manager payload keyring, while `julep apply` reconciles one chart release per lane/immutable release (`infra/terraform/envs/demo/README.md:544-565`).
- Production network, RDS teardown, and payload rotation are guarded by checks: ≥2 AZ private subnets with no public IPs/IGW route, deletion-protection vs final-snapshot independence, and additive keyring rotation (`infra/terraform/envs/demo/main.tf:827-863`, `infra/terraform/envs/demo/README.md:633-652,730-738`).
- `infra/terraform/envs/demo/main.tf` was truncated in the source chunk at the `aws_db_instance.temporal` block, so resources after that point are not covered here (`chunks/06-infra.md:1168-1169`).
---
## Helm worker chart
Covers `infra/helm/julep-worker/Chart.yaml`, `templates/deployment.yaml`, `templates/scaledobject.yaml`, `templates/serviceaccount.yaml`, `templates/smoke-test.yaml`, `values.yaml`.

Chart identity (`infra/helm/julep-worker/Chart.yaml:9-14`):
```yaml
apiVersion: v2
name: julep-worker
description: Julep Temporal worker with KEDA Temporal autoscaling
type: application
version: 0.1.0
appVersion: "0.1.0"
```

Deployment shape (`infra/helm/julep-worker/templates/deployment.yaml:36,55,59`):
```yaml
spec:
  replicas: 0
  # ...
  serviceAccountName: {{ default .Release.Name .Values.serviceAccount.name | quote }}
  terminationGracePeriodSeconds: 30
```
Lane/release tracking uses labels/annotations `julep.ai/lane`, `julep.ai/application`, `julep.ai/release-hash`, `julep.ai/application-artifact-hash`, `julep.ai/deployment-revision`, `julep.ai/deployment-config-hash` (`infra/helm/julep-worker/templates/deployment.yaml:22-34,47-53`).

Image selection (`infra/helm/julep-worker/templates/deployment.yaml:62-67`):
```yaml
{{ if .Values.image.digest }}
image: "{{ .Values.image.repository }}@{{ .Values.image.digest }}"
{{ else }}
image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"
{{ end }}
imagePullPolicy: {{ .Values.image.pullPolicy }}
```

Required env wiring (`infra/helm/julep-worker/templates/deployment.yaml:69-93`):
```yaml
- name: WORKER_CONTEXT_FACTORY
  value: {{ required "worker.contextFactory is required" .Values.worker.contextFactory | quote }}
- name: TEMPORAL_ADDRESS
  value: {{ .Values.temporal.address | quote }}
- name: TEMPORAL_NAMESPACE
  value: {{ .Values.temporal.namespace | quote }}
- name: TEMPORAL_TASK_QUEUE
  value: {{ .Values.temporal.taskQueue | quote }}
```
Optional `WORKER_APPLICATION` requires `worker.runtimeDeclarationsHash`, and `JULEP_WORKER_VERSIONING`/`JULEP_WORKER_BUILD_ID` are set only when `worker.useWorkerVersioning`/`worker.buildId` are set (`infra/helm/julep-worker/templates/deployment.yaml:69-98`). Secrets come from `worker.secretName` (`ANTHROPIC_API_KEY`), `payloadEncryption.secretName` (`TEMPORAL_PAYLOAD_KEYS`, `TEMPORAL_PAYLOAD_KEY_ID`), and generic `worker.secretEnvironment` entries (`infra/helm/julep-worker/templates/deployment.yaml:99-128`).

Probes and resources (`infra/helm/julep-worker/templates/deployment.yaml:129-143`):
```yaml
ports:
  - containerPort: {{ .Values.worker.healthPort }}
    name: health
livenessProbe:
  httpGet: { path: /healthz, port: health }
  periodSeconds: 5
readinessProbe:
  httpGet: { path: /readyz, port: health }
  periodSeconds: 2
resources:
  {{ toYaml .Values.resources | indent 12 }}
```

KEDA autoscaling (`infra/helm/julep-worker/templates/scaledobject.yaml:149-178`):
```yaml
apiVersion: keda.sh/v1alpha1
kind: ScaledObject
spec:
  scaleTargetRef: { name: {{ .Release.Name }} }
  pollingInterval: {{ .Values.scaling.pollingInterval }}
  cooldownPeriod: {{ .Values.scaling.cooldownPeriod }}
  minReplicaCount: {{ .Values.scaling.minReplicas }}
  maxReplicaCount: {{ .Values.scaling.maxReplicas }}
  triggers:
    - type: temporal
      metadata:
        endpoint: {{ .Values.temporal.address | quote }}
        namespace: {{ .Values.temporal.namespace | quote }}
        taskQueue: {{ .Values.temporal.taskQueue | quote }}
        queueTypes: workflow,activity
        targetQueueSize: {{ .Values.scaling.targetQueueSize | quote }}
        activationTargetQueueSize: {{ .Values.scaling.activationTargetQueueSize | quote }}
```

ServiceAccount is conditional (`infra/helm/julep-worker/templates/serviceaccount.yaml:184-189`):
```yaml
{{- if .Values.serviceAccount.create }}
metadata:
  name: {{ default .Release.Name .Values.serviceAccount.name | quote }}
  namespace: {{ .Release.Namespace | quote }}
```

Smoke test (`infra/helm/julep-worker/templates/smoke-test.yaml:203-217,234-235`):
```yaml
metadata:
  annotations: { "helm.sh/hook": test, "helm.sh/hook-delete-policy": before-hook-creation }
spec:
  activeDeadlineSeconds: 90
  backoffLimit: 0
  # ...
  command: ["julep"]
  args: ["worker", "--smoke-test-seconds", "3"]
```
It reuses the worker env but overrides `TEMPORAL_TASK_QUEUE` to `{{ printf "%s-smoke" .Values.temporal.taskQueue | quote }}` and `WORKER_MAX_CONCURRENT_ACTIVITIES` to `"1"` (`infra/helm/julep-worker/templates/smoke-test.yaml:250-254`).

Default values (`infra/helm/julep-worker/values.yaml:300-382`):

| Key | Default |
|---|---|
| `image.repository` / `tag` / `digest` / `pullPolicy` | `""` / `latest` / `""` / `IfNotPresent` |
| `temporal.address` / `namespace` / `taskQueue` | `temporal-frontend.temporal.svc.cluster.local:7233` / `default` / `julep` |
| `serviceAccount.create` / `name` | `true` / `""` (defaults to release name) |
| `worker.contextFactory` / `applicationSpec` / `runtimeDeclarationsHash` | `""` / `""` / `""` |
| `worker.gracefulShutdownSeconds` / `healthPort` / `maxConcurrentActivities` | `20` / `8080` / `1` |
| `worker.lane` / `useWorkerVersioning` / `buildId` / `secretName` / `priorityClassName` | `default` / `false` / `""` / `""` / `""` |
| `worker.environment` / `secretEnvironment` | `{}` / `{}` |
| `payloadEncryption.enabled` / `required` / `secretName` / `keyringKey` / `activeKeyIdKey` | `true` / `true` / `""` / `keyring` / `active-key-id` |
| `scaling.minReplicas` / `maxReplicas` / `pollingInterval` / `cooldownPeriod` | `0` / `4` / `5` / `60` |
| `scaling.targetQueueSize` / `activationTargetQueueSize` | `"1"` / `"0"` |
| `resources.requests` | `cpu: 250m, memory: 512Mi` |

Queue-lane comment maps lanes to one Deployment plus one ScaledObject per Temporal task queue, e.g. `foreground, maintenance, summary, slack, brief-refresh, record-quality, record-execute` (`infra/helm/julep-worker/values.yaml:318-326`).

## Kubernetes ingress
Covers `infra/k8s/temporal-ui-ingress.yaml`.

Internal ALB for the Temporal web UI on EKS Auto Mode, applied by `scripts/eks-demo-up.sh` with `__SUBNET_IDS__`/`__VPC_CIDR__` substituted from `terraform output`, not managed by Terraform (`infra/k8s/temporal-ui-ingress.yaml:389-393`):
```yaml
apiVersion: eks.amazonaws.com/v1
kind: IngressClassParams
metadata: { name: temporal-internal-alb }
spec:
  scheme: internal
  subnets: { ids: [__SUBNET_IDS__] }
---
apiVersion: networking.k8s.io/v1
kind: IngressClass
metadata: { name: temporal-internal-alb }
spec:
  controller: eks.amazonaws.com/alb
  parameters: { apiGroup: eks.amazonaws.com, kind: IngressClassParams, name: temporal-internal-alb }
---
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: temporal-web
  namespace: temporal
  annotations:
    alb.ingress.kubernetes.io/healthcheck-path: /healthz
    alb.ingress.kubernetes.io/inbound-cidrs: __VPC_CIDR__
spec:
  ingressClassName: temporal-internal-alb
  rules:
    - http:
        paths:
          - path: /
            pathType: Prefix
            backend: { service: { name: temporal-web, port: { number: 8080 } } }
```
EKS Auto Mode sets ALB scheme/subnets via `IngressClassParams` and defaults target mode to IP, so no scheme/subnets/target-type annotations go on the Ingress itself (`infra/k8s/temporal-ui-ingress.yaml:395-397`).

## Terraform demo environment
Covers `infra/terraform/envs/demo/README.md`, `main.tf` (truncated), `outputs.tf`, `providers.tf`, `terraform.tfvars`, `terraform.tfvars.example`, `variables.tf`, `versions.tf`, `.terraform.lock.hcl`.

What the stack builds (`infra/terraform/envs/demo/README.md:544-560`): EKS Auto Mode cluster in a supplied VPC/private subnets with `general-purpose`+`system` pools; ECR for immutable worker images; KMS-encrypted S3 CAS; dedicated KMS-encrypted RDS PostgreSQL with 14-day backups; KEDA via Helm; priority-class worker quota capping coexisting releases at 4; Temporal via Helm on RDS with 14-day retention; Secrets Manager AES-256-GCM keyring; private API/subnets spanning ≥2 AZs.

Ownership split (`infra/terraform/envs/demo/README.md:562-570`): Terraform owns cluster and shared services; `julep apply` publishes an immutable release and reconciles one chart release per logical lane and immutable release, each polling its own derived task queue; every model worker is pinned to one concurrent activity and the shared quota preserves the global ceiling during drain/rollback; `deploy_demo_worker = false` by default.

Usage (`infra/terraform/envs/demo/README.md:582-600`): `scripts/eks-demo-up.sh`, `scripts/eks-demo-run.sh`, `scripts/eks-demo-down.sh`; the up wrapper supplies disposable-demo overrides, updates kubeconfig, builds/pushes the demo image, discovers default VPC/subnets unless `DEMO_AWS_REGION`/`DEMO_VPC_ID`/`DEMO_SUBNET_IDS_JSON` override, defaults `DEMO_EXCLUDED_AZS` to `us-east-1e`, sets Secrets recovery to 0 and `rds_skip_final_snapshot = true`.

Locals (`infra/terraform/envs/demo/main.tf:746-772`): `tags = { Project = "julep-v2", Stack = var.name_prefix }`; `private_subnet_ids = sort(var.private_subnet_ids)`; `temporal_namespace = "temporal"`, `worker_namespace = "julep-demo"`, `worker_task_queue = "julep"`; `worker_image = "${aws_ecr_repository.worker.repository_url}:${var.worker_image_tag}"`; `release_bucket_name = "${var.name_prefix}-releases-${account_id}"`; empty `temporal_payload_keyring` generates `{ v1 = random hex }`.

Guards (`infra/terraform/envs/demo/main.tf:774-863`): `temporal_payload_active_key_id` must exist in keyring; `rds_skip_final_snapshot=true` only with `rds_deletion_protection=false`; release bucket name must be DNS-compatible ≤63 chars; subnets must belong to `vpc_id`, span ≥2 AZs, not auto-assign public IPs and not route to an IGW unless `allow_public_subnets_for_demo`.

Data plane seen before truncation (`infra/terraform/envs/demo/main.tf:865-1168`): KMS key with 30-day deletion window and rotation; cluster/node/pod (`pods.eks.amazonaws.com`) IAM roles; ECR with `scan_on_push` and KMS encryption; versioned KMS-encrypted public-blocked S3 releases bucket; EKS cluster with `API` auth, private endpoint, `general-purpose`+`system` compute pools, ELB and block-storage enabled; `random_password` 24 chars, `random_id` 32-byte payload key and 8-byte snapshot suffix; Secrets Manager `temporal/database` and `temporal/payload-codec`; DB subnet group plus SG admitting 5432 only from the cluster SG; `aws_db_instance.temporal` (`postgres`, `gp3`, encrypted, `username = "temporal"`) — truncated mid-resource at `skip_final_sna`.

Outputs (`infra/terraform/envs/demo/outputs.tf:1175-1254`):

| Output | Value |
|---|---|
| `aws_region` / `cluster_name` / `cluster_endpoint` | `var.aws_region` / EKS name / endpoint |
| `ecr_repository_url` / `worker_image_uri` | repository URL / `local.worker_image` |
| `release_store_url` | `"s3://${aws_s3_bucket.releases.bucket}/julep"` |
| `data_kms_key_arn` | key for releases, RDS, secrets |
| `temporal_payload_secret_arn` | rotating codec keyring source |
| `temporal_frontend_service` | `temporal-frontend.temporal.svc.cluster.local:7233` |
| `rds_endpoint` / `rds_final_snapshot_identifier` | DB address / `<name_prefix>-final-<suffix>` |
| `vpc_id` / `private_subnet_ids` / `control_plane_subnet_ids` (deprecated alias) / `vpc_cidr_block` | selected VPC data |
| `temporal_ui_enabled` / `temporal_team_role_arn` / `temporal_ui_bastion_instance_id` | UI stack wiring |

Providers (`infra/terraform/envs/demo/providers.tf:1260-1280`): `aws` by `var.aws_region` with `default_tags = local.tags`; `kubernetes` and `helm` against the EKS endpoint with `base64decode(...certificate_authority...)` and `data.aws_eks_cluster_auth` token.

Key inputs (`infra/terraform/envs/demo/variables.tf:1344-1565`, `terraform.tfvars.example:1300-1330`):

| Variable | Default / constraint |
|---|---|
| `aws_region` | `us-east-1` |
| `name_prefix` | `julep-v2-temporal-demo`, 1–41 chars `^[a-z](?:[a-z0-9-]*[a-z0-9])?$`, no `--`, keeps bucket ≤63 chars |
| `kubernetes_version` / `temporal_chart_version` / `keda_chart_version` | `1.33` / `1.2.0` / `2.20.1` |
| `vpc_id` / `private_subnet_ids` | existing VPC `vpc-...`; ≥2 distinct `subnet-...`, ≥2 AZs enforced |
| `allow_public_subnets_for_demo` | `false`, demo-only escape hatch |
| `cluster_endpoint_public_access` | `false` |
| `temporal_retention` / `temporal_history_shards` | `14d` / `4` (immutable after schema creation) |
| `rds_backup_retention_days` / `rds_deletion_protection` / `rds_skip_final_snapshot` | `14` / `true` / `false` |
| `db_instance_class` / `db_engine_version` / `db_allocated_storage_gb` / `db_multi_az` | `db.t4g.micro` / `16.6` / `20` / `false` |
| `temporal_payload_keyring` (sensitive) / `temporal_payload_active_key_id` | `{}` (generates v1) / `v1`; IDs `[A-Za-z0-9._-]`, values 64-hex |
| `secrets_recovery_window_days` | `30` (`0` or `7`–`30`) |
| `worker_min_replicas` / `worker_max_replicas` | `0` / `4` (also shared namespace model-worker quota / global concurrency ceiling) |
| `deploy_demo_worker` | `false` (lanes reconciled by `julep apply`) |
| `temporal_ui_enabled` / `team_principal_arns` / `bastion_instance_type` | `true` / `[]` (empty disables access stack) / `t4g.nano` (arm64) |
| `release_bucket_force_destroy` | `false` |

Live `terraform.tfvars` sets only `team_principal_arns = ["arn:aws:iam::123456789012:user/your-iam-user"]` and pins `db_engine_version = "16.13"` to avoid a `16.13 -> 16.6` downgrade (`infra/terraform/envs/demo/terraform.tfvars:1288-1294`). Pinned providers are `aws 6.50.0`, `helm 3.2.0`, `kubernetes 3.2.0`, `random 3.9.0` (`infra/terraform/envs/demo/.terraform.lock.hcl:448,472,493,514`); minimums are `terraform >= 1.6`, `aws >= 6.0`, `helm >= 2.16`, `kubernetes >= 2.33`, `random >= 3.6` (`infra/terraform/envs/demo/versions.tf:1571-1591`).

**Covers:** `infra/helm/julep-worker/Chart.yaml`, `infra/helm/julep-worker/templates/deployment.yaml`, `infra/helm/julep-worker/templates/scaledobject.yaml`, `infra/helm/julep-worker/templates/serviceaccount.yaml`, `infra/helm/julep-worker/templates/smoke-test.yaml`, `infra/helm/julep-worker/values.yaml`, `infra/k8s/temporal-ui-ingress.yaml`, `infra/terraform/envs/demo/README.md`, `infra/terraform/envs/demo/main.tf` (truncated mid-`aws_db_instance`), `infra/terraform/envs/demo/outputs.tf`, `infra/terraform/envs/demo/providers.tf`, `infra/terraform/envs/demo/terraform.tfvars`, `infra/terraform/envs/demo/terraform.tfvars.example`, `infra/terraform/envs/demo/variables.tf`, `infra/terraform/envs/demo/versions.tf`, `infra/terraform/envs/demo/.terraform.lock.hcl`
