[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Charts
**In one sentence:** The `charts/` component packages Restate as a Helm chart (`restate-helm`) that deploys a single-node StatefulSet by default and a 3-node replicated cluster via override values.
## Key points
- The chart is declared as Helm `apiVersion: v2`, `type: application` named `restate-helm` at version `1.8.0-rc.2` with home/sources pointing at Restate (charts/restate-helm/Chart.yaml:1-8).
- The README documents single-node install via `helm install restate oci://ghcr.io/restatedev/restate-helm` and image selection via `image.tag`, date-suffixed tags, `image.digest`, or alternate `image.repository` (charts/restate-helm/README.md:5-50).
- Default deployment is `replicaCount: 1` as a StatefulSet, with `podManagementPolicy: Parallel` and `RollingUpdate` so multiple pods start together for metadata-cluster availability (charts/restate-helm/values.yaml:1, charts/restate-helm/templates/statefulset.yaml:39-142).
- Image resolution is centralized in `_helpers.tpl` helpers `restate.tag` (`image.tag` → deprecated `version` → `Chart.Version`) and `restate.image` (digest `@sha256:` form takes precedence over `repository:tag`, failing unless digest starts with `sha256:`) (charts/restate-helm/templates/_helpers.tpl:20-40).
- Networking exposes three ports on both the headless cluster Service (`clusterIP: None`, `publishNotReadyAddresses: true`, port `5122/node`) and the load-balancing Service (`9070/admin`, `8080/ingress`, `5122/node`) (charts/restate-helm/templates/service.yaml:12-45).
- Pod identity and clustering use `POD_NAME`/`SERVICE_NAME` field refs plus defaults `nodeName: $(POD_NAME)` and `advertisedAddress: http://$(POD_NAME).$(SERVICE_NAME):5122`, overridable via `.Values.nodeName` and `.Values.advertisedAddress` (charts/restate-helm/values.yaml:39-40, charts/restate-helm/templates/statefulset.yaml:70-90).
- Persistence defaults to a `64Gi` `ReadWriteOnce` `volumeClaimTemplates` entry named `storage` mounted at `/restate-data` (plus `emptyDir` `/tmp`), or an externally supplied claim via `storage.existingClaim`, with `storageClassName` tristate semantics (`null`/value/`"-"`) (charts/restate-helm/values.yaml:66-74, charts/restate-helm/templates/statefulset.yaml:100-159).
- Replicated operation is driven by `replicated-values.yaml` (`replicaCount: 3`, `RESTATE_CLUSTER_NAME=helm-replicated`, metadata address `http://restate-cluster:5122`, `RESTATE_AUTO_PROVISION=false`) plus an explicit manual `restatectl provision --replication 2 --yes` step (charts/restate-helm/replicated-values.yaml:1-13, charts/restate-helm/README.md:71-84).
---
## Chart metadata and packaging
Declares the deployable unit and its published version (charts/restate-helm/Chart.yaml:1-10):

```yaml
apiVersion: v2
name: restate-helm
description: Deploy a Restate cluster on Kubernetes
type: application
version: "1.8.0-rc.2"
home: https://restate.dev
sources:
  - https://github.com/restatedev/restate
icon: https://restate.dev/restate.png
```

Packaging ignores VCS, backup, and IDE artifacts via `.helmignore` (charts/restate-helm/.helmignore:1-24):

```
.DS_Store
.git/
.gitignore
*.swp
*.bak
*.tmp
*.orig
*~
.project
.idea/
*.tmproj
.vscode/
```

## Install, image, resources, and replication (README)
Install single node (charts/restate-helm/README.md:5-9):

```bash
helm install restate oci://ghcr.io/restatedev/restate-helm --namespace restate --create-namespace
```

Image selection flags (charts/restate-helm/README.md:11-50):

| Flag | Meaning | Example |
|---|---|---|
| `image.tag` | Override tag; defaults to chart version | `--set image.tag=1.6.0` |
| `image.tag` (date-suffixed) | Weekly security-refresh build | `--set image.tag=1.6.0-20260205` |
| `image.digest` | Pin exact digest for reproducibility/compliance | `--set image.digest=sha256:abc123...` |
| `image.repository` | Use a different registry/repository | `--set image.repository=ghcr.io/restatedev/restate` |

Default resource sizing guidance (charts/restate-helm/README.md:52-68):

```yaml
resources:
  limits:
    cpu: 6
    memory: 8Gi
  requests:
    cpu: 4
    memory: 8Gi
```

`RESTATE_ROCKSDB_TOTAL_MEMORY_SIZE` must stay under 50% of container memory; Helm default is `3Gi` and Restate will eventually consume the full RocksDB allocation under load (charts/restate-helm/README.md:66-68, charts/restate-helm/values.yaml:48-51).

Replicated install consumes the example override file (charts/restate-helm/README.md:71-84):

```bash
helm install restate oci://ghcr.io/restatedev/restate-helm --namespace restate --create-namespace -f replicated-values.yaml
kubectl exec -n restate -it restate-0 -- restatectl provision --replication 2 --yes
```

## Replicated values override
3-node preset that disables auto-provisioning in favor of the manual `provision` command above (charts/restate-helm/replicated-values.yaml:1-13):

```yaml
replicaCount: 3

env:
  - name: RESTATE_LOG_FORMAT
    value: json
  - name: RESTATE_CLUSTER_NAME
    value: helm-replicated
  - name: RESTATE_METADATA_CLIENT__ADDRESSES
    value: '["http://restate-cluster:5122"]'
  - name: RESTATE_AUTO_PROVISION
    # provision with `kubectl exec -n restate -it restate-0 -- restatectl provision --replication 2 --yes`
    value: "false"
```

## Naming, labeling, and image helpers (`_helpers.tpl`)
Standard name/label helpers truncating to 63 characters (charts/restate-helm/templates/_helpers.tpl:1-19):

```
{{- define "restate.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" }}
{{- end }}

{{- define "restate.fullname" -}}
{{- $name := default .Chart.Name .Values.nameOverride }}
{{- $name | trunc 63 | trimSuffix "-" }}
{{- end }}

{{- define "restate.labels" -}}
{{- include "restate.selectorLabels" . }}
app.kubernetes.io/name: {{ include "restate.name" . }}
app.kubernetes.io/version: {{ include "restate.tag" . | quote }}
{{- end }}

{{- define "restate.selectorLabels" -}}
app: {{ include "restate.fullname" . }}
{{- end }}
```

Tag and image resolution with digest precedence and validation (charts/restate-helm/templates/_helpers.tpl:20-40):

```
{{- define "restate.tag" -}}
{{- .Values.image.tag | default .Values.version | default .Chart.Version }}
{{- end }}

{{- define "restate.image" -}}
{{- if and .Values.image.digest (not (hasPrefix "sha256:" .Values.image.digest)) -}}
{{- fail "image.digest must start with 'sha256:'" -}}
{{- end -}}
{{- if .Values.image.digest -}}
{{ .Values.image.repository }}@{{ .Values.image.digest }}
{{- else -}}
{{ .Values.image.repository }}:{{ include "restate.tag" . }}
{{- end -}}
{{- end }}
```

Note: `version` is deprecated in favor of `image.tag` (charts/restate-helm/values.yaml:3-4).

## StatefulSet
Core workload: `apps/v1` StatefulSet named by `restate.fullname`, bound to headless service `<fullname>-cluster`, `replicas: .Values.replicaCount` (charts/restate-helm/templates/statefulset.yaml:1-13):

```yaml
serviceName: restate-cluster
replicas: 1  # .Values.replicaCount
podManagementPolicy: Parallel
updateStrategy:
  type: RollingUpdate
```

Container ports and identity env (charts/restate-helm/templates/statefulset.yaml:47-93):

```yaml
ports:
  - containerPort: 9070
    name: admin
  - containerPort: 8080
    name: ingress
  - containerPort: 5122
    name: node
env:
  - name: POD_NAME
    valueFrom:
      fieldRef:
        fieldPath: "metadata.name"
  - name: SERVICE_NAME
    value: restate-cluster
  - name: RESTATE_NODE_NAME
    value: $(POD_NAME)  # .Values.nodeName
  - name: RESTATE_ADVERTISED_ADDRESS
    value: http://$(POD_NAME).$(SERVICE_NAME):5122  # .Values.advertisedAddress
  - name: RESTATE_LOG_FILTER
    value: info  # .Values.logging.env_filter
```

Additional conditional env/volume wiring uses exact parameter names `command`, `args`, `image.pullPolicy`, `securityContext`, `resources`, `env`, `identityPrivateKey.enabled`, `identityPrivateKey.secretName`, `identityPrivateKey.keyName`, `extraVolumeMounts`, `extraVolumes`, `extraInitContainers`, `imagePullSecrets`, `podSecurityContext`, `podLabels`, `podAnnotations`, `nodeSelector`, `tolerations`, `topologySpreadConstraints` (charts/restate-helm/templates/statefulset.yaml:26-134).

Health and storage mounts (charts/restate-helm/templates/statefulset.yaml:94-121):

```yaml
readinessProbe:
  httpGet:
    path: /restate/health
    port: ingress
  initialDelaySeconds: 5
  periodSeconds: 5
volumeMounts:
  - mountPath: /restate-data
    name: storage
  - mountPath: /tmp
    name: tmp
```

Persistence template when `storage.existingClaim` is empty (charts/restate-helm/templates/statefulset.yaml:143-159):

```yaml
volumeClaimTemplates:
  - metadata:
      name: storage
    spec:
      accessModes:
        - ReadWriteOnce
      resources:
        requests:
          storage: "64Gi"  # .Values.storage.size
```

## Services, accounts, and observability templates
Headless peer-discovery Service publishes not-ready addresses so pods can reach each other before readiness; front Service load-balances ready pods (charts/restate-helm/templates/service.yaml:12-45):

```yaml
# headless
ports:
  - port: 5122
    name: node
clusterIP: None
publishNotReadyAddresses: true
# front (type: .Values.service.type, default ClusterIP)
ports:
  - port: 9070
    name: admin
  - port: 8080
    name: ingress
  - port: 5122
    name: node
```

Both Services accept `.Values.service.annotations` (charts/restate-helm/templates/service.yaml:7-33).

| Optional template | Gate flag | What it creates |
|---|---|---|
| `pdb.yaml` | `.Values.podDisruptionBudget` set (commented out by default) | `policy/v1` PodDisruptionBudget selecting `restate.selectorLabels` with inlined `toYaml .Values.podDisruptionBudget` spec (charts/restate-helm/templates/pdb.yaml:1-14) |
| `serviceaccount.yaml` | `.Values.serviceAccount.create` (`true`) | ServiceAccount named by `restate.fullname` with `automountServiceAccountToken: true` and `.Values.serviceAccount.annotations` (charts/restate-helm/templates/serviceaccount.yaml:1-15) |
| `servicemonitor.yaml` | `.Values.serviceMonitor.enabled` (`false`) | Prometheus `monitoring.coreos.com/v1` ServiceMonitor scraping port `node` at `path: /metrics`, `scheme: http`, `honorLabels: true`, optional `interval`, `scrapeTimeout`, `relabelings`, `metricRelabelings`, `targetLabels` (charts/restate-helm/templates/servicemonitor.yaml:1-42) |

## Default values (`values.yaml`)
Key defaults table (charts/restate-helm/values.yaml:1-104):

| Parameter | Default | Notes |
|---|---|---|
| `replicaCount` | `1` | Set `3` via replicated file for HA |
| `nameOverride` | `"restate"` | Feeds `restate.name`/`restate.fullname` |
| `version` | `""` | Deprecated; use `image.tag` |
| `image.repository` | `docker.restate.dev/restatedev/restate` | |
| `image.pullPolicy` | `IfNotPresent` | |
| `image.tag` / `image.digest` | unset (commented) | Tag defaults to `Chart.Version`; digest wins when set |
| `service.type` | `ClusterIP` | Front Service type |
| `serviceAccount.create` | `true` | |
| `logging.env_filter` | `info` | Mapped to `RESTATE_LOG_FILTER` |
| `nodeName` | `$(POD_NAME)` | Mapped to `RESTATE_NODE_NAME` unless emptied |
| `advertisedAddress` | `http://$(POD_NAME).$(SERVICE_NAME):5122` | Stable StatefulSet DNS identity |
| `env` | `RESTATE_LOG_FORMAT=json`, `RESTATE_CLUSTER_NAME=helm-single-node`, `RESTATE_ROCKSDB_TOTAL_MEMORY_SIZE=3Gi` | Keep RocksDB <50% of memory limit |
| `resources` | limits `cpu: 6, memory: 8Gi` / requests `cpu: 4, memory: 8Gi` | Tune to workload |
| `storage.size` | `64Gi` | `ReadWriteOnce` claim template |
| `storage.existingClaim` | `""` | When set, mounts that claim instead of provisioning |
| `storage.storageClassName` | `null` | `null`=default provisioner; `"-"`=disable dynamic provisioning |
| `podSecurityContext` | `fsGroup: 2000, fsGroupChangePolicy: OnRootMismatch` | |
| `securityContext` | `drop ALL, readOnlyRootFilesystem: true, allowPrivilegeEscalation: false, runAsNonRoot: true, runAsUser: 1000, runAsGroup: 3000` | |
| `identityPrivateKey` | `enabled: false, secretName: "", keyName: private.pem` | Mounts secret at `/opt/private.pem` as `RESTATE_REQUEST_IDENTITY_PRIVATE_KEY_PEM_FILE` when enabled |
| `serviceMonitor` | `enabled: false, path: /metrics, scheme: http` | |
| `topologySpreadConstraints` | `maxSkew: 1, topologyKey: topology.kubernetes.io/zone, whenUnsatisfiable: ScheduleAnyway` | |
| `podDisruptionBudget` | commented out (`maxUnavailable: 1` example) | |
| `nodeSelector`, `tolerations`, `podAnnotations`, `podLabels`, `imagePullSecrets`, `extraInitContainers`, `extraVolumes`, `extraVolumeMounts` | `{}`, `[]` as applicable | Pass-through scheduling/customization hooks |

No chunk-truncated files were noted for this component; all 11 source files were present in full.

**Covers:** `charts/restate-helm/.helmignore`, `charts/restate-helm/Chart.yaml`, `charts/restate-helm/README.md`, `charts/restate-helm/replicated-values.yaml`, `charts/restate-helm/templates/_helpers.tpl`, `charts/restate-helm/templates/pdb.yaml`, `charts/restate-helm/templates/service.yaml`, `charts/restate-helm/templates/serviceaccount.yaml`, `charts/restate-helm/templates/servicemonitor.yaml`, `charts/restate-helm/templates/statefulset.yaml`, `charts/restate-helm/values.yaml`
