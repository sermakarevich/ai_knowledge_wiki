[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Hosting
**In one sentence:** The `hosting/` component packages the self-hosting topology for Trigger.dev — a Docker Compose stack and a Kubernetes Helm chart that wire the webapp, supervisor/worker plane, and bundled datastores together through environment files, generated secrets, and operational config.
## Key points
- The Docker stack is driven by `hosting/docker/.env.example`, which declares required secrets (`SESSION_SECRET`, `MAGIC_LINK_SECRET`, `ENCRYPTION_KEY`, `PROVIDER_SECRET`, `COORDINATOR_SECRET`, `MANAGED_WORKER_SECRET`) with no defaults so the stack will not boot until each is set (hosting/docker/.env.example:8, hosting/docker/.env.example:13).
- `hosting/docker/generate-secrets.sh` fills only missing or empty secret values with `openssl rand -hex 16` and never overwrites existing ones unless `--force` is passed, which it warns will break encrypted data, sessions, and initialised datastore volumes (hosting/docker/generate-secrets.sh:1, hosting/docker/generate-secrets.sh:32).
- The webapp compose stack runs `ghcr.io/triggerdotdev/trigger.dev:${TRIGGER_IMAGE_TAG:-latest}` alongside postgres, redis, clickhouse, and s2 services, and enables bootstrap mode (`TRIGGER_BOOTSTRAP_ENABLED: 1`, group `bootstrap`, token path `/home/node/shared/worker_token`) that does not work for split deployments (hosting/docker/webapp/docker-compose.yml:12, hosting/docker/webapp/docker-compose.yml:81).
- The worker compose stack runs a `supervisor` image plus a `docker-proxy` (tecnativa/docker-socket-proxy) sidecar, reads the worker token from the shared bootstrap token file (`file:///home/node/shared/worker_token`), and points the Docker runner at `tcp://docker-proxy:2375` on networks `webapp,supervisor` (hosting/docker/worker/docker-compose.yml:12, hosting/docker/worker/docker-compose.yml:31).
- The Helm chart (`hosting/k8s/helm/Chart.yaml`, version `4.7.3` / app `v4.7.3`) deploys webapp, supervisor, ClickHouse, registry, and s2-lite templates plus Bitnami subchart dependencies for postgresql, redis, and minio gated on `*.deploy` conditions (hosting/k8s/helm/Chart.yaml:5, hosting/k8s/helm/Chart.yaml:20).
- Helm application/control-plane secrets are auto-generated once on first install and retained across upgrades via `lookup`, with explicit values always winning; the bundled-datastore passwords live in a separate retained datastore Secret, while the registry password is generated inside `secrets.yaml` because it is consumed at render time (htpasswd + dockerconfigjson) (hosting/k8s/helm/README.md:65, hosting/k8s/helm/templates/datastore-secret.yaml:1).
- Realtime streams default to v2 backed by the bundled s2-lite service (basin `trigger-realtime`, endpoint `http://s2/v1`), with fallback to Redis-backed v1 via `REALTIME_STREAMS_DEFAULT_VERSION=v1` and an option to point at hosted S2 at `https://s2.dev` (hosting/docker/.env.example:121, hosting/docker/webapp/docker-compose.yml:49).
- `hosting/k8s/setup-kind.sh` provisions a local kind cluster with a `kind-registry` container, containerd registry aliasing for `localhost:5001`, and a `local-registry-hosting` ConfigMap (hosting/k8s/setup-kind.sh:1, hosting/k8s/setup-kind.sh:62).
---
## Docker environment file
`hosting/docker/.env.example` (174 lines) is the single configuration surface for the self-hosting stack. Required secrets have empty values and no defaults:

```
SESSION_SECRET=
MAGIC_LINK_SECRET=
ENCRYPTION_KEY=
PROVIDER_SECRET=
COORDINATOR_SECRET=
MANAGED_WORKER_SECRET=
```

Key groups (parameter names verbatim):

| Group | Parameters |
|---|---|
| Secrets (required) | `SESSION_SECRET`, `MAGIC_LINK_SECRET`, `ENCRYPTION_KEY`, `PROVIDER_SECRET`, `COORDINATOR_SECRET`, `MANAGED_WORKER_SECRET` (hosting/docker/.env.example:8) |
| Worker token (split setups) | `TRIGGER_WORKER_TOKEN`, `TRIGGER_API_URL`, `OTEL_EXPORTER_OTLP_ENDPOINT` (hosting/docker/.env.example:22) |
| Postgres | `POSTGRES_PASSWORD` (required), derived `DATABASE_URL` / `DIRECT_URL`, optional `POSTGRES_USER`, `POSTGRES_DB` (hosting/docker/.env.example:31) |
| Images | `TRIGGER_IMAGE_TAG=latest`, plus `POSTGRES_IMAGE_TAG`, `REDIS_IMAGE_TAG`, `ELECTRIC_IMAGE_TAG`, `CLICKHOUSE_IMAGE_TAG`, `REGISTRY_IMAGE_TAG`, `MINIO_IMAGE_TAG`, `DOCKER_PROXY_IMAGE_TAG`, `TRAEFIK_IMAGE_TAG` (hosting/docker/.env.example:42) |
| Webapp origins | `APP_ORIGIN`, `LOGIN_ORIGIN`, `API_ORIGIN`, `DEV_OTEL_EXPORTER_OTLP_ENDPOINT` (default `http://localhost:8030`) (hosting/docker/.env.example:47) |
| Webapp memory | `NODE_MAX_OLD_SPACE_SIZE` (MiB heap cap; e.g. `1600` on a 2GB machine, `6400` on 8GB) (hosting/docker/.env.example:56) |
| ClickHouse | `CLICKHOUSE_USER=default`, required `CLICKHOUSE_PASSWORD`, derived `CLICKHOUSE_URL` / `RUN_REPLICATION_CLICKHOUSE_URL` (hosting/docker/.env.example:69) |
| Registry | `DOCKER_REGISTRY_URL=localhost:5000`, `DOCKER_REGISTRY_USERNAME=registry-user`, required `DOCKER_REGISTRY_PASSWORD`, `DOCKER_REGISTRY_NAMESPACE=trigger` (hosting/docker/.env.example:78) |
| Object store | `OBJECT_STORE_ACCESS_KEY_ID=admin`, required `OBJECT_STORE_SECRET_ACCESS_KEY`, optional `OBJECT_STORE_BASE_URL`, `OBJECT_STORE_REGION`, `OBJECT_STORE_SERVICE`, named `OBJECT_STORE_S3_*` / `OBJECT_STORE_R2_*` providers, `MINIO_ROOT_USER` / `MINIO_ROOT_PASSWORD` (hosting/docker/.env.example:91) |
| Realtime streams | `REALTIME_STREAMS_DEFAULT_VERSION` (default v2), `REALTIME_STREAMS_S2_BASIN`, `REALTIME_STREAMS_S2_ENDPOINT=http://s2/v1`, `REALTIME_STREAMS_S2_SKIP_ACCESS_TOKENS=true`, hosted-S2 `REALTIME_STREAMS_S2_ACCESS_TOKEN`, `S2_IMAGE` pin (hosting/docker/.env.example:121) |
| Operations | `*_PUBLISH_IP` per service, `RESTART_POLICY`, `LOGGING_DRIVER` / `LOGGING_MAX_SIZE` / `LOGGING_MAX_FILES` / `LOGGING_COMPRESS`, `TRAEFIK_ENTRYPOINT` and Traefik publish IPs (hosting/docker/.env.example:148) |

## Secret generation script
`hosting/docker/generate-secrets.sh` (119 lines) creates `.env` from `.env.example` when missing (`chmod 600`), then fills only unset keys:

```
gen() { openssl rand -hex 16; }
```

- The fill loop covers `SESSION_SECRET MAGIC_LINK_SECRET ENCRYPTION_KEY PROVIDER_SECRET COORDINATOR_SECRET MANAGED_WORKER_SECRET POSTGRES_PASSWORD CLICKHOUSE_PASSWORD OBJECT_STORE_SECRET_ACCESS_KEY` (hosting/docker/generate-secrets.sh:86).
- `hex 16` yields 32 hex chars: URL-safe (no `@ : /`) and satisfying the webapp's exact-32-byte `ENCRYPTION_KEY` check (hosting/docker/generate-secrets.sh:32).
- The registry password is special: because the bundled registry authenticates against a bcrypt htpasswd file (`registry/auth.htpasswd`) and openssl cannot produce bcrypt, the script pipes the password through `docker run --rm -i httpd:2 htpasswd -Bni "$registry_user"` and requires `docker` to be installed (hosting/docker/generate-secrets.sh:93).
- Flags: `--force` / `-f` regenerates everything (with a rotation warning); `-h` / `--help` prints usage; an extra positional arg selects the env file (hosting/docker/generate-secrets.sh:10).

## Webapp Docker Compose stack
`hosting/docker/webapp/docker-compose.yml` (315 lines) defines services `webapp`, `postgres`, `redis`, `electric`, `clickhouse`, `registry`, `minio`, `s2-init`, `s2` on networks `webapp`, `supervisor`, `docker-proxy` (hosting/docker/webapp/docker-compose.yml:10).

- `webapp` image `ghcr.io/triggerdotdev/trigger.dev:${TRIGGER_IMAGE_TAG:-latest}` publishes `${WEBAPP_PUBLISH_IP:-0.0.0.0}:8030:3000`, depends on postgres/redis/clickhouse/s2, mounts `shared:/home/node/shared`, and bootstraps ownership via `chown -R node:node /home/node/shared && exec ./scripts/entrypoint.sh` (hosting/docker/webapp/docker-compose.yml:12).
- Bootstrap env (combined setup only): `TRIGGER_BOOTSTRAP_ENABLED: 1`, `TRIGGER_BOOTSTRAP_WORKER_GROUP_NAME: bootstrap`, `TRIGGER_BOOTSTRAP_WORKER_TOKEN_PATH: /home/node/shared/worker_token` (hosting/docker/webapp/docker-compose.yml:81).
- Datastore wiring is interpolated from `.env`: `DATABASE_URL`/`DIRECT_URL` from `POSTGRES_PASSWORD`, `CLICKHOUSE_URL` from `CLICKHOUSE_USER`/`CLICKHOUSE_PASSWORD`, `OBJECT_STORE_BASE_URL` default `http://minio:9000`, `DEPLOY_REGISTRY_HOST`/`DEPLOY_REGISTRY_NAMESPACE`, `REDIS_HOST: redis` with `REDIS_TLS_DISABLED: true` (hosting/docker/webapp/docker-compose.yml:57).
- `postgres:14` sets `wal_level=logical` and fails closed on missing password: `${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD in .env - run ./generate-secrets.sh}` (hosting/docker/webapp/docker-compose.yml:101).
- `electric:1.2.4` runs with `ELECTRIC_INSECURE: true` and `ELECTRIC_USAGE_REPORTING: false` against the same interpolated `DATABASE_URL` (hosting/docker/webapp/docker-compose.yml:142).
- `clickhouse/clickhouse-server:26.2` mounts `data-paths.xml`, `override.xml`, `users-override.xml` read-only and raises `nofile` ulimits to `262144` (hosting/docker/webapp/docker-compose.yml:161).
- `registry:2` mounts `../registry/auth.htpasswd:/auth/htpasswd:ro` with `REGISTRY_AUTH: htpasswd`, realm `Registry Realm` (hosting/docker/webapp/docker-compose.yml:206).
- `minio` (bitnamilegacy) derives `MINIO_ROOT_USER`/`MINIO_ROOT_PASSWORD` from `OBJECT_STORE_*`, sets `MINIO_DEFAULT_BUCKETS: packets` (hosting/docker/webapp/docker-compose.yml:228).
- `s2-init` (busybox) writes `/config/s2-spec.json` with basin `${REALTIME_STREAMS_S2_BASIN:-trigger-realtime}` and `create_stream_on_append/read: true`; `s2` runs `["lite", "--init-file", "/config/s2-spec.json", "--local-root", "/data"]` as `0:0` with no healthcheck (distroless) (hosting/docker/webapp/docker-compose.yml:251).

## Worker Docker Compose stack
`hosting/docker/worker/docker-compose.yml` (92 lines) defines `supervisor` and `docker-proxy` (hosting/docker/worker/docker-compose.yml:10).

```
TRIGGER_WORKER_TOKEN: file:///home/node/shared/worker_token
MANAGED_WORKER_SECRET: ${MANAGED_WORKER_SECRET}
TRIGGER_API_URL: ${TRIGGER_API_URL:-http://webapp:3000}
OTEL_EXPORTER_OTLP_ENDPOINT: ${OTEL_EXPORTER_OTLP_ENDPOINT:-http://webapp:3000/otel}
TRIGGER_WORKLOAD_API_DOMAIN: supervisor
TRIGGER_WORKLOAD_API_PORT_EXTERNAL: 8020
DOCKER_HOST: tcp://docker-proxy:2375
DOCKER_RUNNER_NETWORKS: webapp,supervisor
DOCKER_REGISTRY_URL: ${DOCKER_REGISTRY_URL:-localhost:5000}
```

- Supervisor image `ghcr.io/triggerdotdev/supervisor:${TRIGGER_IMAGE_TAG:-latest}` also does the shared-volume `chown` bootstrap and runs via `dumb-init -- pnpm run --filter supervisor start` (hosting/docker/worker/docker-compose.yml:12).
- Optional tuning: `ENFORCE_MACHINE_PRESETS: 1`, `TRIGGER_DEQUEUE_INTERVAL_MS: 1000`, `DOCKER_AUTOREMOVE_EXITED_CONTAINERS: 0`, `DEBUG: 1` (hosting/docker/worker/docker-compose.yml:31).
- `docker-proxy` (`tecnativa/docker-socket-proxy`) exposes the Docker socket read-only with `POST=1 CONTAINERS=1 IMAGES=1 INFO=1 NETWORKS=1` and an `nc -z 127.0.0.1 2375` healthcheck (hosting/docker/worker/docker-compose.yml:60).

## Traefik overlay
`hosting/docker/docker-compose.traefik.yml` (65 lines) attaches `webapp`, `registry`, `minio` to a `traefik` network with `Host(`webapp.localhost`)` / `Host(`registry.localhost`)` / `Host(`minio.localhost`)` router rules on `${TRAEFIK_ENTRYPOINT:-web}` (hosting/docker/docker-compose.traefik.yml:4).

- The `traefik:${TRAEFIK_IMAGE_TAG:-v3.4}` service publishes `80/443/8080`, enables `--providers.docker` with `exposedbydefault=false` on network `traefik`, and mounts `/var/run/docker.sock` plus a `traefik-letsencrypt` volume; TLS certresolver lines are commented examples (hosting/docker/docker-compose.traefik.yml:35).

## ClickHouse tuning configs
- `hosting/docker/clickhouse/data-paths.xml` (18 lines) keeps the on-disk layout compatible with the previous Bitnami-based setup (`/var/lib/clickhouse/data/`, `tmp` outside `data/` because old volumes contain a dangling `tmp` symlink) (hosting/docker/clickhouse/data-paths.xml:1).
- `hosting/docker/clickhouse/override.xml` (42 lines) sets logger `warning`, `mark_cache_size` 500MB, `concurrent_threads_soft_limit_num` 1, removes telemetry logs (`metric_log`, `trace_log`, `query_thread_log`, etc.), and sets 7-day TTLs on `part_log`/`query_log` and 30-day on `error_log` (hosting/docker/clickhouse/override.xml:2).
- `hosting/docker/clickhouse/users-override.xml` (17 lines) pins the `default` profile to `max_threads` 1, `max_block_size` 8192, `max_download_threads` 1, disables parallel parsing/formatting and both memory/query profilers (hosting/docker/clickhouse/users-override.xml:1).

## Helm chart metadata and docs
- `hosting/k8s/helm/Chart.yaml` (34 lines): `name: trigger`, `version: 4.7.3`, `appVersion: v4.7.3`, with Bitnami OCI dependencies `postgresql 16.7.14` (condition `postgres.deploy`), `redis 21.2.6` (condition `redis.deploy`), `minio 17.0.9` (condition `s3.deploy`) (hosting/k8s/helm/Chart.yaml:1).
- `hosting/k8s/helm/README.md` (726 lines; truncated in chunk after ~155 of 726 lines) documents `helm dependency build`, `helm install trigger .`, port-forward `svc/trigger-webapp 3040:3030`, `npx trigger.dev@latest deploy --push`, auto-generated-then-retained secrets, and webapp/postgres/redis/clickhouse/s3/registry/supervisor components (hosting/k8s/helm/README.md:1).
- `hosting/k8s/helm/values-production-example.yaml` (211 lines) pins all six secrets, `trigger.example.com` origins, nginx ingress with letsencrypt TLS, per-service persistence sizes (postgres/clickhouse 100Gi, redis 20Gi, s3 500Gi, registry 100Gi), and commented external-service blocks (hosting/k8s/helm/values-production-example.yaml:1).
- `hosting/k8s/helm/values.yaml` (976 lines; truncated in chunk) defaults `webapp` image `ghcr.io/triggerdotdev/trigger.dev` (tag defaults to `Chart.appVersion`), origins `http://localhost:3040`, bootstrap enabled with group `bootstrap`, payload limits (`taskPayloadOffloadThreshold: 524288`, `taskPayloadMaximumSize: 3145728`, `batchTaskPayloadMaximumSize: 1000000`, `taskRunMetadataMaximumSize: 262144`), and `supervisor` config (`forceEnabled: true`, `runnerRuntime: container`, dequeue `intervalMs: 250`) (hosting/k8s/helm/values.yaml:48).
- `hosting/k8s/helm/ci/lint-values.yaml` (27 lines) supplies throwaway `ci-render-only-*` credentials purely so `helm lint` / `helm template` render without working defaults; they must never be deployed (hosting/k8s/helm/ci/lint-values.yaml:1).

## Helm templates: workloads
- `templates/_helpers.tpl` (709 lines; truncated in chunk) defines `trigger-v4.name/fullname/chart/labels`, image helpers (`trigger-v4.image`, `trigger-v4.supervisor.image`, volume-permissions, token-syncer), postgres/redis/clickhouse/s3 hostname/connection/secret helpers, `trigger-v4.s2.enabled/url`, `trigger-v4.urlencode`, and the ClickHouse `dataPathsConfig` (hosting/k8s/helm/templates/_helpers.tpl:1).
- `templates/webapp.yaml` (521 lines; truncated in chunk) creates a ServiceAccount, a token-syncer Role (`secrets: create, get, update, patch`) + RoleBinding, and a Deployment whose `token-syncer` sidecar (bitnamilegacy/kubectl) copies `/home/node/shared/worker_token` into the `<fullname>-worker-token` Secret in a loop, while the `webapp` container runs `./scripts/entrypoint.sh` with `/healthcheck` probes and env including `REALTIME_BACKEND_NATIVE_ENABLED=1` / `REALTIME_BACKEND_DEFAULT=native` (hosting/k8s/helm/templates/webapp.yaml:1).
- `templates/supervisor.yaml` (332 lines; truncated in chunk) creates a ServiceAccount, a pod-management Role (`pods: create, delete, deletecollection, get, list, watch`, plus Runner CRD writes when `runCrdEnabled`), and a single-replica Deployment with `/health` probes, `TRIGGER_API_URL` pointed at the webapp service, token from the worker-token secret in bootstrap mode, and hard `fail` guards rejecting `KUBERNETES_RUN_CRD_ENABLED` / `KUBERNETES_RUNNER_RUNTIME` overrides via `extraEnvVars` and non-`container|microvm` `runnerRuntime` (hosting/k8s/helm/templates/supervisor.yaml:1).
- `templates/clickhouse.yaml` (243 lines) is a StatefulSet (`replicas: 1`) that reuses the legacy Bitnami PVC name `data-<release>-clickhouse-shard0-0` when found, runs a root `volume-permissions` init container to chown adopted volumes, mounts each `configdFiles` entry individually so the image's `docker_related_config.xml` still binds `0.0.0.0`, and exposes `8123/9000` with `/ping` probes (hosting/k8s/helm/templates/clickhouse.yaml:19).
- `templates/registry.yaml` (182 lines) is a single-replica StatefulSet with htpasswd env (`REGISTRY_AUTH=htpasswd`, realm `Registry Realm`, path `/auth/htpasswd`), auth secret mount `/auth`, and headless + regular Services (hosting/k8s/helm/templates/registry.yaml:1).
- `templates/s2.yaml` (146 lines) renders an `s2-spec.json` ConfigMap (schema URL + basin with `create_stream_on_append/read: true`) and a StatefulSet invoking `args: ["lite", "--init-file", "/config/s2-spec.json", "--local-root", "/data", "--port", <targetPort>]` with TCP probes (not HTTP, since the image entrypoint is `./s2`) (hosting/k8s/helm/templates/s2.yaml:1).
- `templates/webapp-ingress.yaml` and `templates/registry-ingress.yaml` (52 lines each) render `networking.k8s.io/v1` Ingresses with `className`, `tls`, and `hosts[].paths[]` defaulting to `path: /` + `pathType: Prefix` (hosting/k8s/helm/templates/webapp-ingress.yaml:1).
- `templates/servicemonitor.yaml` (55 lines) optionally creates `monitoring.coreos.com/v1` ServiceMonitors for webapp (`/metrics` on `http`) and supervisor (`/metrics` on `metrics`) with configurable `interval`, `path`, `labels`, `basicAuth` (hosting/k8s/helm/templates/servicemonitor.yaml:1).
- `templates/NOTES.txt` (81 lines) prints access instructions per service type (ingress/NodePort/LoadBalancer/ClusterIP), bootstrap details, and internal-vs-external status for postgres/redis/clickhouse/s3/registry (hosting/k8s/helm/templates/NOTES.txt:1).

## Helm templates: secrets and validation
- `templates/secrets.yaml` (84 lines) generates `SESSION_SECRET`, `MAGIC_LINK_SECRET`, `ENCRYPTION_KEY`, `PROVIDER_SECRET`, `COORDINATOR_SECRET`, `MANAGED_WORKER_SECRET` via `trigger-v4.resolveSecret` + `lookup` retention, plus external-URL/password keys; the registry `htpasswd` + `password` + `dockerconfigjson` secrets are generated here (not in the datastore secret) because htpasswd bcrypt is one-way, with `helm.sh/resource-policy: keep` on the auth secret (hosting/k8s/helm/templates/secrets.yaml:1).
- `templates/datastore-secret.yaml` (40 lines) generates bundled postgres/clickhouse/minio passwords once (`postgres-password`, `clickhouse-admin-password`, `minio-root-password`) with `helm.sh/resource-policy: keep`, consumed both by the Bitnami subcharts via `auth.existingSecret` and by the webapp via `secretKeyRef` + `$(VAR)` interpolation so server credential and app URL always match (hosting/k8s/helm/templates/datastore-secret.yaml:1).
- `templates/validate-external-config.yaml` (97 lines) fails closed: each `deploy: false` service requires its external host/URL/credentials (postgres needs `databaseUrl` or `existingSecret`; redis needs `host`; clickhouse needs `host` + `username`; s3 needs `endpoint` + keys; registry needs `host`), rejects `s2.deploy=true` combined with `s2.external.endpoint`, and checks `secrets.existingSecret` contains all referenced keys when the Secret is readable (hosting/k8s/helm/templates/validate-external-config.yaml:1).
- `templates/tests/` pods (`test-clickhouse/postgresql/redis/s3/supervisor/webapp`, each with `helm.sh/hook: test`) curl `ping`/`/healthcheck`/`/metrics`/MinIO-live endpoints or run `pg_isready` / `redis-cli ping` (hosting/k8s/helm/templates/tests/test-webapp.yaml:1).
- `templates/extra-manifests.yaml` (4 lines) renders each entry of `.Values.extraManifests` as an additional manifest (hosting/k8s/helm/templates/extra-manifests.yaml:1).

## Kind local setup
`hosting/k8s/setup-kind.sh` (75 lines) takes an optional cluster name (default `trigger-test`), starts a `kind-registry:2` container on `127.0.0.1:5001` when not running, creates a kind cluster with a `nodetype: v4-worker` control-plane label and a containerd `config_path = "/etc/containerd/certs.d"` patch, injects a `hosts.toml` aliasing `localhost:5001` to the registry container on every node, joins the registry to the `kind` network, and applies the `local-registry-hosting` ConfigMap in `kube-public` (hosting/k8s/setup-kind.sh:1).

Truncated in chunk (contents beyond the noted point not described): `hosting/k8s/helm/README.md` (6071 more characters), `hosting/k8s/helm/templates/_helpers.tpl` (11313 more characters), `hosting/k8s/helm/templates/supervisor.yaml` (4146 more characters), `hosting/k8s/helm/templates/webapp.yaml` (11535 more characters), `hosting/k8s/helm/values.yaml` (18418 more characters).

**Covers:** `hosting/README.md`, `hosting/docker/.env.example`, `hosting/docker/clickhouse/data-paths.xml`, `hosting/docker/clickhouse/override.xml`, `hosting/docker/clickhouse/users-override.xml`, `hosting/docker/docker-compose.traefik.yml`, `hosting/docker/generate-secrets.sh`, `hosting/docker/webapp/docker-compose.yml`, `hosting/docker/webapp/.gitignore`, `hosting/docker/worker/docker-compose.yml`, `hosting/docker/worker/.gitignore`, `hosting/k8s/helm/Chart.yaml`, `hosting/k8s/helm/README.md`, `hosting/k8s/helm/values.yaml`, `hosting/k8s/helm/values-production-example.yaml`, `hosting/k8s/helm/ci/lint-values.yaml`, `hosting/k8s/helm/templates/_helpers.tpl`, `hosting/k8s/helm/templates/clickhouse.yaml`, `hosting/k8s/helm/templates/datastore-secret.yaml`, `hosting/k8s/helm/templates/extra-manifests.yaml`, `hosting/k8s/helm/templates/registry.yaml`, `hosting/k8s/helm/templates/registry-ingress.yaml`, `hosting/k8s/helm/templates/s2.yaml`, `hosting/k8s/helm/templates/secrets.yaml`, `hosting/k8s/helm/templates/servicemonitor.yaml`, `hosting/k8s/helm/templates/supervisor.yaml`, `hosting/k8s/helm/templates/validate-external-config.yaml`, `hosting/k8s/helm/templates/webapp.yaml`, `hosting/k8s/helm/templates/webapp-ingress.yaml`, `hosting/k8s/helm/templates/NOTES.txt`, `hosting/k8s/helm/templates/tests/test-clickhouse.yaml`, `hosting/k8s/helm/templates/tests/test-postgresql.yaml`, `hosting/k8s/helm/templates/tests/test-redis.yaml`, `hosting/k8s/helm/templates/tests/test-s3.yaml`, `hosting/k8s/helm/templates/tests/test-supervisor.yaml`, `hosting/k8s/helm/templates/tests/test-webapp.yaml`, `hosting/k8s/helm/.gitignore`, `hosting/k8s/helm/.helmignore`, `hosting/k8s/setup-kind.sh`
