[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docker
**In one sentence:** The `docker` component builds the self-contained Flyte devbox (flyte-devbox) k3s image — preloading container images, embedding PostgreSQL, rendering the k3s auto-applied manifests at container startup, and providing make targets to build, run, and monitor it.
## Key points
- The CPU image (`docker/devbox-bundled/Dockerfile:81`) is based on `rancher/k3s:v1.34.6-k3s1` and pre-copies pulled images, staged manifests, `bin/`, bootstrap binaries, and a pre-cached PostgreSQL binary bundle into the image (`docker/devbox-bundled/Dockerfile:88-99`).
- The GPU variant (`docker/devbox-bundled/Dockerfile.gpu:140`) layers the NVIDIA Container Toolkit and k8s device-plugin on top of the CPU image via `BASE_IMAGE`, sets nvidia as the default containerd runtime, and exports `NVIDIA_VISIBLE_DEVICES=all` (`docker/devbox-bundled/Dockerfile.gpu:186-213`).
- The `Makefile` builds a per-arch `flyte-binary.tar` with `docker buildx` (`docker/devbox-bundled/Makefile:275-287`), renders `manifests/complete.yaml` and `manifests/dev.yaml` with the executor-pinned kustomize (`docker/devbox-bundled/Makefile:330-344`), and runs the privileged devbox container with published ports 6443/30000/30001/30002/30080/30081/30300 (`docker/devbox-bundled/Makefile:384-399`).
- At container start `bin/k3d-entrypoint.sh:569` execs `/bin/k3s` after running every `/bin/k3d-entrypoint-*.sh` script, with `K3S_KUBECONFIG_OUTPUT` redirected to a staging path for post-processing (`docker/devbox-bundled/bin/k3d-entrypoint.sh:56-60`).
- The bootstrap binary (`docker/devbox-bundled/bootstrap/cmd/bootstrap/main.go:654-709`) picks `dev.yaml` when `FLYTE_DEV=True` else `complete.yaml`, optionally loads user config from `/var/lib/flyte/config`, substitutes `%{HOST_GATEWAY_IP}%` / `%{NODE_IP}%`, and writes `/var/lib/rancher/k3s/server/manifests/flyte.yaml`.
- The embedded-postgres binary (`docker/devbox-bundled/bootstrap/cmd/embedded-postgres/main.go:808-822`) runs PostgreSQL 16 on port 5432 as uid/gid 999, stores data at `/var/lib/flyte/storage/db`, opens `pg_hba.conf` to all hosts, creates `flyte` and `runs` databases, and signals readiness via `/tmp/embedded-postgres-ready` (`docker/devbox-bundled/bootstrap/cmd/embedded-postgres/main.go:839-843`).
- Image preloading is driven by `images/manifest.txt:1-8` (8 pinned `src=dest` entries) pulled with `skopeo copy` by `images/preload:2170-2183`, while the kustomize overlays disable in-pod PostgreSQL, wire a `postgresql` NodePort Service + Endpoints pointing at `%{NODE_IP}%`, and patch Knative/rustfs resources (`docker/devbox-bundled/kustomize/complete/kustomization.yaml:2198-2199`, `docker/devbox-bundled/kustomize/embedded-postgres-service.yaml:2568-2594`).
---
## Dockerfiles (CPU and GPU)
Both Dockerfiles use `# syntax=docker/dockerfile:1.4-labs` / `1.7-labs` and multi-stage builds keyed on `ARG TARGETARCH`.

CPU (`docker/devbox-bundled/Dockerfile`):
- Stage `builder` (`docker/devbox-bundled/Dockerfile:18`) is `quay.io/skopeo/stable`, copies `images/manifest.txt` + `images/preload` and runs `./preload manifest.txt` with `ARG CACHEBUST=0` (`docker/devbox-bundled/Dockerfile:25-28`).
- Stage `bootstrap` (`docker/devbox-bundled/Dockerfile:31`) is `golang:1.26.5-bookworm` with `CGO_ENABLED=0`, `GOOS=linux`, builds `dist/flyte-devbox-bootstrap` from `cmd/bootstrap/main.go` and `dist/embedded-postgres` from `cmd/embedded-postgres/main.go` (`docker/devbox-bundled/Dockerfile:42-44`).
- Stage `pg-cache` (`docker/devbox-bundled/Dockerfile:50`) is `debian:bookworm-slim`, downloads `embedded-postgres-binaries-linux-${ARCH}-16.9.0.jar` from Maven Central, extracts the inner `*.txz` to `/cache/`, and collects glibc libs + dynamic linker into `/glibc-libs/` (`docker/devbox-bundled/Dockerfile:56-78`).
- Final stage (`docker/devbox-bundled/Dockerfile:81`):

```dockerfile
FROM rancher/k3s:v1.34.6-k3s1
COPY --from=builder /build/images/ /var/lib/rancher/k3s/agent/images/
COPY images/tar/${TARGETARCH}/ /var/lib/rancher/k3s/agent/images/
COPY manifests/ /var/lib/rancher/k3s/server/manifests-staging/
COPY bin/ /bin/
COPY --from=bootstrap /flyteorg/build/dist/flyte-devbox-bootstrap /bin/
COPY --from=bootstrap /flyteorg/build/dist/embedded-postgres /bin/
COPY --from=pg-cache /cache/ /var/cache/embedded-postgres/
COPY --from=pg-cache /glibc-libs/ /usr/lib/pg-glibc/
```

- Creates `postgres:x:999:999` user/group, sets `LD_LIBRARY_PATH="/usr/lib/pg-glibc"`, declares `VOLUME /var/lib/flyte/storage`, sets `SSL_CERT_DIR=/var/lib/flyte/config/ca-certificates`, and runs `ENTRYPOINT ["/bin/k3d-entrypoint.sh"]` with k3s `server --cluster-init --disable=servicelb --disable=metrics-server` plus raised apiserver/controller-manager inflight/burst/qps flags (`docker/devbox-bundled/Dockerfile:102-126`).

GPU (`docker/devbox-bundled/Dockerfile.gpu`):
- `ARG BASE_IMAGE=ghcr.io/flyteorg/flyte-devbox:nightly` (`docker/devbox-bundled/Dockerfile.gpu:140`); stage `nvidia-toolkit` from `debian:bookworm-slim` installs `nvidia-container-toolkit-base`, `libnvidia-container1`, `libnvidia-container-tools` from the NVIDIA apt repo (`docker/devbox-bundled/Dockerfile.gpu:150-164`).
- Collects `nvidia-ctk`, `nvidia-container-runtime`, `nvidia-container-runtime.cdi`, `nvidia-container-runtime.legacy`, `nvidia-container-cli` plus their `ldd` libs and `ldconfig` into `/nvidia-staging/` (`docker/devbox-bundled/Dockerfile.gpu:170-183`).
- Final `FROM ${BASE_IMAGE}` copies toolkit bins to `/usr/bin/`, libs to `/usr/lib/nvidia/` (mirrored to `/usr/lib/${ARCH_TRIPLE}/`), `ldconfig` to `/sbin/ldconfig`, installs `nvidia-device-plugin.yaml` to `/var/lib/rancher/k3s/server/manifests/` and `containerd-config.toml.tmpl` to `/var/lib/rancher/k3s/agent/etc/containerd/config.toml.tmpl`, and sets `LD_LIBRARY_PATH="/usr/lib/pg-glibc:/usr/lib/nvidia"`, `NVIDIA_VISIBLE_DEVICES=all`, `NVIDIA_DRIVER_CAPABILITIES=compute,utility` (`docker/devbox-bundled/Dockerfile.gpu:192-213`).

## Makefile targets and flags
`docker/devbox-bundled/Makefile` (255 lines).

Build-cache knobs:

| Variable | Default (in CI, `GITHUB_ACTIONS=true`) | Default (local) |
|---|---|---|
| `BUILDX_CACHE_FROM` / `BUILDX_CACHE_TO` | `type=gha,scope=flyte-devbox[,mode=max]` (`docker/devbox-bundled/Makefile:242-243`) | `type=local,src|dest=$(HOME)/.cache/flyte-devbox-buildx/devbox` (`docker/devbox-bundled/Makefile:247-248`) |
| per-arch binary cache | `type=gha,scope=flyte-binary-$(arch)` (`docker/devbox-bundled/Makefile:244-245`) | `type=local,src|dest=.../flyte-binary-$(arch)` (`docker/devbox-bundled/Makefile:249-250`) |

User overrides of `BUILDX_CACHE_FROM/TO` apply as-is; otherwise amd64/arm64 binary caches are scoped separately (`docker/devbox-bundled/Makefile:253-273`).

| Target | What it does |
|---|---|
| `create_builder` | Creates `flyte-devbox` buildx builder (`moby/buildkit:master`, `linux/arm64,linux/amd64`) if missing (`docker/devbox-bundled/Makefile:290-294`) |
| `flyte` (`FLYTE_ARCHES ?= amd64 arm64`, `FLYTECONSOLE_VERSION := latest`) | Per-arch `docker buildx build --platform linux/$(arch) --tag flyte-binary-v2:sandbox --output type=docker,dest=images/tar/$(arch)/flyte-binary.tar ../..` (`docker/devbox-bundled/Makefile:275-303`) |
| `helm-repos` / `dep_build` / `dep_update` | Adds docker-registry/bitnami/knative-serving/rustfs repos, runs `helm dependency update` in `$(SANDBOX_CHART_DIR)`, unpacks `*.tgz` (`docker/devbox-bundled/Makefile:305-321`) |
| `kustomize` | `$(MAKE) -C ../../executor kustomize` to use the executor's pinned Helm-v4-compatible kustomize at `../../executor/bin/kustomize` (`docker/devbox-bundled/Makefile:322-328`) |
| `manifests` | Renders `kustomize/complete > manifests/complete.yaml` and `kustomize/dev > manifests/dev.yaml` (each with `---` + `net-kourier.yaml` appended) (`docker/devbox-bundled/Makefile:330-344`) |
| `sync-crds` | `$(MAKE) -C ../../executor manifests` (`docker/devbox-bundled/Makefile:346-348`) |
| `build` | `sync-crds flyte dep_update manifests` then `docker buildx build --builder flyte-devbox --load --tag flyte-devbox:latest .` with optional `--build-arg CACHEBUST` (`docker/devbox-bundled/Makefile:350-355`) |
| `build-gpu` | Rebuilds from `Dockerfile.gpu` with `--build-context base=docker-image://flyte-devbox:latest --build-arg BASE_IMAGE=base --tag flyte-devbox:gpu-latest` (`docker/devbox-bundled/Makefile:357-364`) |
| `start` (`FLYTE_DEVBOX_IMAGE := flyte-devbox:latest`, `FLYTE_DEV := False`) | Creates `flyte-devbox` volume, `docker run --detach --rm --privileged --add-host host.docker.internal:host-gateway --env FLYTE_DEV --env K3S_KUBECONFIG_OUTPUT=/.kube/kubeconfig --volume $(PWD)/.kube:/.kube --volume flyte-devbox:/var/lib/flyte/storage` with port map below, waits for kubeconfig, merges it into `~/.kube/config`, `kubectl config use-context flyte-devbox` (`docker/devbox-bundled/Makefile:377-412`) |
| `kubeconfig` | Rewrites `server:` host port from `docker port flyte-devbox` and echoes `export KUBECONFIG=$(PWD)/.kube/kubeconfig` (`docker/devbox-bundled/Makefile:413-417`) |
| `setup-knative` | Applies Knative serving crds/core v1.21.2 + net-kourier v1.21.0, patches `config-network`/`config-domain`/`config-autoscaler`, exposes kourier as NodePort 30081 (`docker/devbox-bundled/Makefile:419-433`) |
| `monitoring` / `monitoring-clean` | Applies `monitoring/monitoring.yaml`, creates `grafana-dashboards` ConfigMap from `../../monitoring/dashboards/`, patches `flyte-binary-config` with OTLP endpoint `http://otel-collector.monitoring.svc.cluster.local:4317`, restarts `flyte-binary`, waits for `grafana` + `flyte-binary` rollouts; clean reverses it (`docker/devbox-bundled/Makefile:438-468`) |
| `stop` | `docker stop --time 5 flyte-devbox` (`docker/devbox-bundled/Makefile:470-472`) |

`start` port map (`docker/devbox-bundled/Makefile:369-397`):

| Host:container | Service |
|---|---|
| `6443:6443` | k8s API server |
| `30000:30000` | Docker Registry |
| `30001:5432` | DB (embedded postgres) |
| `30002:30002` | RustFS |
| `30080:30080` | Flyte Proxy |
| `30081:30081` | Kourier (Knative apps) |
| `30300:30300` | Grafana (after `make monitoring`) |

## Container entrypoints (`bin/`)
- `bin/k3d-entrypoint.sh` (30 lines): logs to `/var/log/k3d-entrypoints_<timestamp>.log`, stages `K3S_KUBECONFIG_OUTPUT` to `/tmp/k3s-kubeconfig-staging` (saving the real path in `KUBECONFIG_FINAL`), runs every `/bin/k3d-entrypoint-*.sh` in order, then `exec /bin/k3s "$@"` (`docker/devbox-bundled/bin/k3d-entrypoint.sh:46-569` counting chunk block lines 540-569).
- `bin/k3d-entrypoint-flyte-devbox-bootstrap.sh` (33 lines): `chown -R 999:999 /var/lib/flyte/storage/db` if present, starts `embedded-postgres &`, waits for `/tmp/embedded-postgres-ready`, runs `flyte-devbox-bootstrap`, then in background waits for the staging kubeconfig, renames `: default` to `: flytev2-sandbox`, adds `flyte-devbox` context alias, and copies to `$KUBECONFIG_FINAL` (`docker/devbox-bundled/bin/k3d-entrypoint-flyte-devbox-bootstrap.sh:506-536`).
- `bin/k3d-entrypoint-cgroupv2.sh` (22 lines, copied from moby `hack/dind`): if `/sys/fs/cgroup/cgroup.controllers` exists, evacuates root cgroup procs to `/sys/fs/cgroup/init` and enables controllers in `cgroup.subtree_control` (`docker/devbox-bundled/bin/k3d-entrypoint-cgroupv2.sh:489-498`).

## Bootstrap Go module (`bootstrap/`)
Module `github.com/flyteorg/flyte/docker/devbox-bundled/bootstrap`, `go 1.26.5`, direct deps `fergusstrange/embedded-postgres v1.34.0`, `lib/pq v1.12.1`, `stretchr/testify v1.10.0`, `k8s.io/api v0.26.1`, `k8s.io/apimachinery v0.26.1`, `sigs.k8s.io/kustomize/api v0.12.1`, `kyaml v0.13.9`, `sigs.k8s.io/yaml v1.3.0` (`docker/devbox-bundled/bootstrap/go.mod:986-999`). `bootstrap/Makefile` only defines `fmt` (`go mod tidy`, `gofmt`, `golines`), `check-fmt`, `lint` (`golangci-lint run`), `test` (`go test -v ./...`) (`docker/devbox-bundled/bootstrap/Makefile:575-592`).

`cmd/bootstrap/main.go` (114 lines) constants (`docker/devbox-bundled/bootstrap/cmd/bootstrap/main.go:611-623`):

```go
configDirPath              = "/var/lib/flyte/config"
configurationConfigMapName = "flyte-devbox-extra-config"
deploymentName             = "flyte-binary"
devModeEnvVar              = "FLYTE_DEV"
dockerHost                 = "host.docker.internal"
namespace                  = "flyte"
devTemplatePath      = "/var/lib/rancher/k3s/server/manifests-staging/dev.yaml"
fullTemplatePath     = "/var/lib/rancher/k3s/server/manifests-staging/complete.yaml"
renderedManifestPath = "/var/lib/rancher/k3s/server/manifests/flyte.yaml"
```

Behavior: `getNodeIP()` dials UDP `8.8.8.8:80` for the preferred outbound IP, falling back to first non-loopback IPv4 interface (`docker/devbox-bundled/bootstrap/cmd/bootstrap/main.go:628-652`); `main()` uses `dev.yaml` if `$FLYTE_DEV == "True"`, else `complete.yaml` plus a `config.NewLoader` plugin; always appends a `vars` plugin resolving `%{HOST_GATEWAY_IP}%` via `net.LookupHost("host.docker.internal")` and `%{NODE_IP}%` via `getNodeIP()`; reads the template, runs `transform.NewTransformer(plugins...).Transform`, `MkdirAll`s and writes `flyte.yaml` (`docker/devbox-bundled/bootstrap/cmd/bootstrap/main.go:654-709`).

`cmd/embedded-postgres/main.go` (161 lines) constants (`docker/devbox-bundled/bootstrap/cmd/embedded-postgres/main.go:768-777`): `defaultPort=5432`, `defaultUser=defaultPass="postgres"`, `cachePath=/var/cache/embedded-postgres`, `runtimePath=/tmp/embedded-postgres-runtime`, `dataPath=/var/lib/flyte/storage/db`, `pgUID=pgGID=999`. Startup: `MkdirAll` + `Chown` of `dataPath`/`runtimePath`/`cachePath` and their parents, `Setgid/Setuid(999)` when root, `embeddedpostgres.NewDatabase(DefaultConfig().Port(5432).Username(...).Password(...).Database("postgres").DataPath(...).RuntimePath(...).CachePath(...).StartParameters({max_connections:200, listen_addresses:*}) .Version(V16))`, `db.Start()`, append `host all all 0.0.0.0/0 password` + `::/0` to `pg_hba.conf` and `SELECT pg_reload_conf()`, create `flyte` and `runs` databases if missing, write `/tmp/embedded-postgres-ready`, block on `SIGINT/SIGTERM` then `db.Stop()` (`docker/devbox-bundled/bootstrap/cmd/embedded-postgres/main.go:779-912`).

## Transform framework (`bootstrap/internal/transform/`, `plugins/vars`, `plugins/config`, `utils/`)
- `transform/transformer.go` (27 lines): `Plugin` interface is `Transform(data []byte) ([]byte, error)`; `Transformer{plugins []Plugin}`, `NewTransformer(plugins ...Plugin)`, sequential `Transform` over a copy of input (`docker/devbox-bundled/bootstrap/internal/transform/transformer.go:1789-1812`).
- `plugins/vars/vars.go` (29 lines): `ValueGetter func() (string, error)`; `Vars{internal map[string]ValueGetter}`; `NewVars(values)`; `Transform` collects key/value pairs and applies `strings.NewReplacer(tokens...)` (`docker/devbox-bundled/bootstrap/internal/transform/plugins/vars/vars.go:1732-1753`).
- `plugins/config/cluster_resource_templates.go` (135 lines): `ClusterResourceTemplatesNotFound{path}`, `ClusterResourceTemplates{ConfigMapName, DeploymentName, Namespace, Paths}`; `NewClusterResourceTemplates(...)` reads non-empty regular files in `dirPath` (skips dirs and zero-size files, errors when missing/empty); `Update(k *types.Kustomization)` builds a `corev1.ConfigMap` patch from file contents keyed by basename and an `appsv1.Deployment` patch annotating `checksum/extra-cluster-resource-templates: <hex(FileCollectionChecksum)>`, appending both to `k.Patches` (`docker/devbox-bundled/bootstrap/internal/transform/plugins/config/cluster_resource_templates.go:1196-1314`).
- `plugins/config/configuration.go` (109 lines): `ConfigurationNotFound{path}`, `Configuration{ConfigMapName, DeploymentName, Namespace, Path}`; `NewConfiguration(...)` rejects missing/empty file; `Update` appends a `ConfigMapGenerator` entry `{Namespace, Name, Behavior: "replace", FileSources: ["999-extra-config.yaml=<Path>"]}` and a Deployment patch with `checksum/extra-configuration: <hex(FileChecksum)>` (`docker/devbox-bundled/bootstrap/internal/transform/plugins/config/configuration.go:1334-1427`).
- `plugins/config/loader.go` (113 lines): `LoaderOpts{ConfigurationConfigMapName, ClusterResourceTemplatesConfigMapName, DeploymentName, Namespace, DirPath}`; `Loader{configuration, clusterResourceTemplates}`; `NewLoader` resolves `DirPath` to abs path, loads `<dir>/config.yaml` and `<dir>/cluster-resource-templates` tolerating `*NotFound` (both nil means no-op); `Transform` writes input to temp `base.yaml`, builds `types.Kustomization{Resources: [base.yaml]}` plus plugin updates, marshals `kustomization.yaml`, and runs `krusty` with `DoLegacyResourceSort=true`, `LoadRestrictions=None`, returning `resMap.AsYaml()` (`docker/devbox-bundled/bootstrap/internal/transform/plugins/config/loader.go:1446-1544`).
- `utils/checksum.go` (45 lines): `FileChecksum(path)` = SHA-256 of file bytes; `FileCollectionChecksum(paths)` = SHA-256 of newline-joined sorted `<hex(checksum)\t<path>>` lines (`docker/devbox-bundled/bootstrap/internal/utils/checksum.go:1869-1900`).
- `utils/patch.go` (54 lines): `MarshalPatch(o, filterNil, filterEmpty)` converts via `runtime.DefaultUnstructuredConverter.ToUnstructured`, strips nil (and optionally empty) maps/slices in `sanitizePatch`, then `json.Marshal` + `yaml.JSONToYAML` (`docker/devbox-bundled/bootstrap/internal/utils/patch.go:1958-2000`).
- Tests/fixtures present in-chunk: `cmd/bootstrap/main_test.go` (node-IP tests), `cmd/embedded-postgres/main_test.go` (constants, persistence path, `pg_hba.conf` append), `plugins/config/loader_test.go` + `testdata/{base.yaml,happy/{config.yaml,cluster-resource-templates/resource.yaml}}`, `plugins/vars/vars_test.go`, `transform/transformer_test.go`, `utils/{checksum_test.go, patch_test.go, testdata/{foo,bar}}`.

## Kustomize overlays, services, and vendored manifests (`kustomize/`, `*.tmpl`, `nvidia-device-plugin.yaml`, `monitoring/`, `images/`)
- `kustomize/complete/kustomization.yaml` (191 lines): `helmGlobals.chartHome: ../../../../charts`, chart `flyte-devbox` (`releaseName: flyte-devbox`, `namespace: flyte`) with `postgresql.enabled: false` (embedded postgres instead), `runs.notificationBufferLimit: 65000`, `waitForDB` busybox `1.34.1` `nc -z postgresql.flyte 5432` loop; resources `namespace.yaml`, `embedded-postgres-service.yaml`, knative `serving-crds.yaml`; patches set knative `config-network/config-domain/config-deployment/config-features/config-autoscaler/config-istio`, delete istio `ClusterRole/Service/Deployments/Gateways` + two `PeerAuthentication` CRs, delete `rustfs-test-connection` Pod, and inject a `create-default-buckets` (`chown 10001:10001 /data/flyte-data`) initContainer into `rustfs` (`docker/devbox-bundled/kustomize/complete/kustomization.yaml:2189-2379`).
- `kustomize/dev/kustomization.yaml` (178 lines): same `chartHome`, but `flyte-binary.enabled: false` + `sandbox.dev: true` with `postgresql.enabled: false`; resources add `flyte.org_taskactions.yaml` CRD instead of the full binary; otherwise the same knative deletions and rustfs initContainer patches (`docker/devbox-bundled/kustomize/dev/kustomization.yaml:2384-2561`).
- `kustomize/embedded-postgres-service.yaml` (30 lines): `Service postgresql.flyte` (`type: NodePort`, `5432→5432`, `nodePort: 30001`) plus `Endpoints postgresql.flyte` with `ip: "%{NODE_IP}%"` substituted at boot (`docker/devbox-bundled/kustomize/embedded-postgres-service.yaml:2566-2595`).
- `kustomize/namespace.yaml` (5 lines): `Namespace flyte` (`docker/devbox-bundled/kustomize/namespace.yaml:2629-2634`); `kustomize/minio-patch.yaml` (26 lines): legacy minio `volume-permissions`/`server /data --console-address :9001` patch (`docker/devbox-bundled/kustomize/minio-patch.yaml:2599-2625`).
- `kustomize/net-kourier.yaml` (669 lines, Knative 1.18.0 Kourier manifests): starts with `Namespace kourier-system`, `ConfigMap kourier-bootstrap` (envoy bootstrap), `ConfigMap config-kourier`, `ServiceAccount net-kourier` + ClusterRole/Binding; **chunk-truncated — remaining ~9791 characters not visible, contents not inventoried beyond the first ~300 lines** (`docker/devbox-bundled/kustomize/net-kourier.yaml:2636-2965`).
- `containerd-config.toml.tmpl` (11 lines): `{{ template "base" . }}` plus `[plugins.'io.containerd.cri.v1.runtime'.containerd] default_runtime_name = "nvidia"` (`docker/devbox-bundled/containerd-config.toml.tmpl:2137-2148`); `nvidia-device-plugin.yaml` (46 lines): `RuntimeClass nvidia (handler: nvidia)` + `DaemonSet nvidia-device-plugin-daemonset` in `kube-system` using `nvcr.io/nvidia/k8s-device-plugin:v0.19.1` with `FAIL_ON_INIT_ERROR=false` (`docker/devbox-bundled/nvidia-device-plugin.yaml:3193-3238`).
- `monitoring/monitoring.yaml` (218 lines): `Namespace monitoring`; OTel collector (`otel/opentelemetry-collector-contrib:0.116.1`, OTLP gRPC `0.0.0.0:4317` with `max_recv_msg_size_mib: 64`, `metricstransform` collapsing `rpc.*` labels, prometheus exporter `:8889`); prometheus (`prom/prometheus:v3.1.0`, 15s scrape of the collector, 6h retention); grafana (`grafana/grafana:11.5.1`, anonymous Viewer, `NodePort 30300`, provisioning from `grafana-provisioning` + `grafana-dashboards` ConfigMaps) (`docker/devbox-bundled/monitoring/monitoring.yaml:2970-3187`).
- `images/manifest.txt` (9 lines): 8 pinned mappings (e.g. `docker.io/bitnami/os-shell:sandbox=bitnamilegacy/os-shell:11-debian-11`, `registry:2.8.1`, rancher `local-path-provisioner/coredns/busybox/pause`, `rustfs/rustfs:latest`, `flyteconsole-v2:latest`) (`docker/devbox-bundled/images/manifest.txt:2152-2161`); `images/preload` (19 lines, `sh -ex`): `__save_image` runs `skopeo copy --override-arch ${TARGETARCH} --override-os linux docker://${src} docker-archive:${tar}:${dest}`, iterating manifest lines split on `=` (`docker/devbox-bundled/images/preload:2170-2183`); `.gitignore` ignores `.kube`, `.venv`, `images/tar` (`docker/devbox-bundled/.gitignore:8-12`).

**Covers:** `docker/devbox-bundled/Dockerfile`, `docker/devbox-bundled/Dockerfile.gpu`, `docker/devbox-bundled/Makefile`, `docker/devbox-bundled/.gitignore`, `docker/devbox-bundled/bin/k3d-entrypoint.sh`, `docker/devbox-bundled/bin/k3d-entrypoint-flyte-devbox-bootstrap.sh`, `docker/devbox-bundled/bin/k3d-entrypoint-cgroupv2.sh`, `docker/devbox-bundled/bootstrap/cmd/bootstrap/main.go`, `docker/devbox-bundled/bootstrap/cmd/embedded-postgres/main.go`, `docker/devbox-bundled/bootstrap/internal/transform/transformer.go`, `docker/devbox-bundled/bootstrap/internal/transform/plugins/vars/vars.go`, `docker/devbox-bundled/bootstrap/internal/transform/plugins/config/cluster_resource_templates.go`, `docker/devbox-bundled/bootstrap/internal/transform/plugins/config/configuration.go`, `docker/devbox-bundled/bootstrap/internal/transform/plugins/config/loader.go`, `docker/devbox-bundled/bootstrap/internal/utils/checksum.go`, `docker/devbox-bundled/bootstrap/internal/utils/patch.go`, `docker/devbox-bundled/bootstrap/go.mod`, `docker/devbox-bundled/kustomize/complete/kustomization.yaml`, `docker/devbox-bundled/kustomize/dev/kustomization.yaml`, `docker/devbox-bundled/kustomize/embedded-postgres-service.yaml`, `docker/devbox-bundled/kustomize/namespace.yaml`, `docker/devbox-bundled/kustomize/minio-patch.yaml`, `docker/devbox-bundled/kustomize/net-kourier.yaml` (truncated in chunk), `docker/devbox-bundled/containerd-config.toml.tmpl`, `docker/devbox-bundled/nvidia-device-plugin.yaml`, `docker/devbox-bundled/monitoring/monitoring.yaml`, `docker/devbox-bundled/images/manifest.txt`, `docker/devbox-bundled/images/preload`, plus in-chunk tests/fixtures (`*_test.go`, `testdata/`) and `go.sum` (truncated in chunk, dependency hashes only).
