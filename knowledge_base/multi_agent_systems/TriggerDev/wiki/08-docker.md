[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docker
**In one sentence:** The `docker/` directory defines the webapp container image, local-dev compose stacks, boot/migration scripts, and observability/proxy configs for building, running, and monitoring Trigger.dev locally.
## Key points
- The multi-stage `docker/Dockerfile` builds the `webapp` image (pruner, base, dev-deps, production-deps, builder, runner stages) and boots via `./scripts/entrypoint.sh` (`docker/Dockerfile:1`, `docker/Dockerfile:144`).
- `docker/docker-compose.yml` is the core local-dev stack (postgres, redis, minio, electric, clickhouse, s2) with overridable host ports and `runops`/`replica` compose profiles (`docker/docker-compose.yml:1`, `docker/docker-compose.yml:56`, `docker/docker-compose.yml:93`).
- `docker/docker-compose.extras.yml` adds opt-in services (second Electric shard, ch-ui, toxiproxy, nginx-h2, otel-collector/prometheus/grafana, six-node redis-cluster) sharing project `triggerdotdev-docker` (`docker/docker-compose.extras.yml:1`, `docker/docker-compose.extras.yml:46`).
- `docker/scripts/entrypoint.sh` gates boot on `DATABASE_HOST` and runs Prisma, run-ops (incl. shard loop via `runOpsShardDsns.mjs`), dashboard-agent, and goose ClickHouse migrations unless `SKIP_*=1` (`docker/scripts/entrypoint.sh:4`, `docker/scripts/entrypoint.sh:7`, `docker/scripts/entrypoint.sh:56`, `docker/scripts/entrypoint.sh:119`).
- Prometheus scrapes `otel-collector:8889` and `host.docker.internal:3030/metrics`, and Grafana auto-provisions the `prometheus` datasource plus dashboard JSONs (`docker/config/prometheus.yml:9`, `docker/config/grafana/provisioning/datasources/datasources.yml:6`, `docker/config/grafana/provisioning/dashboards/dashboards.yml:7`).
- `docker/README.md` states these are internal Docker files and points self-hosters to `hosting/` instead (`docker/README.md:1`).
- Truncated in the source chunk (contents not fully visible, not described beyond visible excerpts): `batch-queue.json`, `nodejs-runtime.json`, `realtime-native.json`, `runs-replication.json` (chunk truncation notes at the end of each section).
---
## Production image (`Dockerfile`)
Multi-stage build scoped to `webapp` via turbo prune (`docker/Dockerfile:17`):

```
ARG NODE_IMAGE=node:24.18.0-bookworm-slim@sha256:6f7b03f7c2c8e2e784dcf9295400527b9b1270fd37b7e9a7285cf83b6951452d
ARG APT_REFRESH=unset
FROM golang:1.26-alpine AS goose_builder
RUN go install github.com/pressly/goose/v3/cmd/goose@v3.27.1
FROM ${NODE_IMAGE} AS pruner
WORKDIR /triggerdotdev
COPY --chown=node:node . .
RUN npx -q turbo@2.10.0 prune --scope=webapp --docker
```

Stage roles (`docker/Dockerfile:21`–`docker/Dockerfile:144`):

| Stage | Base | Job |
|---|---|---|
| `goose_builder` | `golang:1.26-alpine` | installs `goose@v3.27.1` for ClickHouse migrations |
| `pruner` | `${NODE_IMAGE}` | `turbo prune --scope=webapp --docker`, strips `node_modules` |
| `base` | `${NODE_IMAGE}` | `apt-get upgrade`, installs `openssl dumb-init`; copies pruned `json`/`pnpm-lock.yaml`/`pnpm-workspace.yaml`/`patches` |
| `dev-deps` | `base` | `corepack prepare pnpm@10.33.2`, `pnpm install`, `prisma@6.14.0 generate` for both `database` and `run-ops-database` schemas |
| `production-deps` | `base` | `pnpm install --prod --no-frozen-lockfile` with `NODE_ENV=production` |
| `builder` | `base` | copies goose + clickhouse schema, `pnpm run generate`, `pnpm run build --filter=webapp...` with `SENTRY_AUTH_TOKEN` secret |
| `runner` | `${NODE_IMAGE}` | ships built `apps/webapp/build`, `public`, generated Prisma clients, `dist` outputs; `EXPOSE 3000`, `CMD ["./scripts/entrypoint.sh"]` |

Security/cache notes, verbatim (`docker/Dockerfile:2`):
```
# OS security patches come from apt, not from the node image, and the node image
# rarely changes. Without a changing input the upgrade layers below stay cached
# for months and ship known-fixed CVEs. Every workflow that publishes this image
# sets this to the build timestamp so those layers rebuild on each publish. A
# local `docker build` or compose build leaves it unset and caches as usual.
```

Build args consumed in `runner` (`docker/Dockerfile:20`–`docker/Dockerfile:33`):

```
ARG BUILD_APP_VERSION
ARG BUILD_GIT_SHA
ARG BUILD_GIT_REF_NAME
ARG BUILD_TIMESTAMP_SECONDS
ARG BUILD_TIMESTAMP_RFC3339
ENV BUILD_APP_VERSION=${BUILD_APP_VERSION} \
    BUILD_GIT_SHA=${BUILD_GIT_SHA} \
    BUILD_GIT_REF_NAME=${BUILD_GIT_REF_NAME} \
    BUILD_TIMESTAMP_SECONDS=${BUILD_TIMESTAMP_SECONDS}
```

pnpm is pinned via corepack in every install stage (`docker/Dockerfile:35`, `docker/Dockerfile:137`, `docker/Dockerfile:142`):
```
RUN corepack enable && corepack prepare pnpm@10.33.2 --activate
```

## Postgres images (`Dockerfile.postgres`, `Dockerfile.postgres17`)
Two minimal variants adding pg_partman (`docker/Dockerfile.postgres:1`, `docker/Dockerfile.postgres17:1`):

```
FROM postgres:14
RUN apt-get update \
    && apt-get install -y --no-install-recommends postgresql-14-partman \
    && rm -rf /var/lib/apt/lists/*
```

```
FROM postgres:17
RUN apt-get update \
    && apt-get install -y --no-install-recommends postgresql-17-partman \
    && rm -rf /var/lib/apt/lists/*
```

Core compose uses PG14 for `database` (`docker/docker-compose.yml:27`) and PG17 for opt-in `database-runops` (`docker/docker-compose.yml:60`); legacy `dev-compose.yml` and `services-compose.yml` use the PG14 file / plain `postgres:14` (`docker/dev-compose.yml:13`, `docker/services-compose.yml:3`).

## Compose stacks
Core stack header, verbatim (`docker/docker-compose.yml:1`):
```
# Core local-dev stack: the minimum a contributor needs to boot the webapp.
# For optional services (object store, observability, HTTP/2 proxy, chaos
# tooling, ClickHouse UI, extra electric shard) see ./docker-compose.extras.yml
# and the `pnpm run docker:full` script.
```

Core services (`docker/docker-compose.yml:25`–`docker/docker-compose.yml:260`):

| Service | Image / build | Host port (default) |
|---|---|---|
| `database` | `Dockerfile.postgres` (PG14), `wal_level=logical`, `pg_partman_bgw`, `max_connections=500` | `${POSTGRES_HOST_PORT:-5432}:5432` |
| `database-runops` (`profiles: ["runops"]`) | `Dockerfile.postgres17` (PG17) | `${POSTGRES_RUNOPS_HOST_PORT:-5434}:5432` |
| `database-replica` (`profiles: ["replica"]`) | `Dockerfile.postgres`, `pg_basebackup` from `database`, `recovery_min_apply_delay=${REPLICA_APPLY_DELAY:-20ms}` | `${POSTGRES_REPLICA_HOST_PORT:-5433}:5432` |
| `redis` | `redis:7` pinned by sha256 | `${REDIS_HOST_PORT:-6379}:6379` |
| `minio` / `minio-init` | `chainguard/minio`, `chainguard/minio-client`; creates `local/packets` bucket | `${MINIO_API_HOST_PORT:-9005}:9000`, `${MINIO_CONSOLE_HOST_PORT:-9006}:9001` |
| `electric` | `electricsql/electric:1.2.4`, `ELECTRIC_INSECURE: true`, `ELECTRIC_ENABLE_INTEGRATION_TESTING: true` | `${ELECTRIC_HOST_PORT:-3060}:3000` |
| `clickhouse` | `clickhouse/clickhouse-server:26.2.19.43`, mounts `clickhouse-disable-system-logs.xml` | `${CLICKHOUSE_HTTP_HOST_PORT:-8123}:8123`, `${CLICKHOUSE_TCP_HOST_PORT:-9000}:9000` |
| `clickhouse_migrator` | builds `../internal-packages/clickhouse`, `command: ["goose", "${GOOSE_COMMAND:-up}"]` | — |
| `s2` | `ghcr.io/s2-streamstore/s2:latest`, `command: ["lite", "--init-file", "/s2-spec.json"]` | `${S2_HOST_PORT:-4566}:80` |

Extras stack (`docker/docker-compose.extras.yml:1`): same `name: triggerdotdev-docker` so both files form one project; services `electric-shard-1`, `ch-ui`, `toxiproxy`, `nginx-h2`, `otel-collector`, `prometheus`, `grafana`, `redis-cluster` (`docker/docker-compose.extras.yml:46`–`docker/docker-compose.extras.yml:196`). The six-node redis-cluster validates the execution-snapshot store (`docker/docker-compose.extras.yml:161`):
```
# Six-node Redis cluster (3 masters, 3 replicas) for validating the execution-snapshot store.
# The store's single-slot guarantee only means anything against a cluster-mode endpoint, and the
# recovery worker's per-master fan-out is unreachable on a single node.
```

Legacy stacks: `docker/dev-compose.yml` (db + electric + clickhouse + redis + app + ch-ui, PG14 `wal_level=logical`) (`docker/dev-compose.yml:11`–`docker/dev-compose.yml:130`) and `docker/services-compose.yml` (db + app + worker, `WORKER_ENABLED: "false"` on app, `HTTP_SERVER_DISABLED: "true"` on worker) (`docker/services-compose.yml:15`–`docker/services-compose.yml:65`).

## Entrypoint and boot scripts (`scripts/`)
`docker/scripts/entrypoint.sh` flow (`docker/scripts/entrypoint.sh:1`–`docker/scripts/entrypoint.sh:141`):

```
#!/bin/sh
set -xe
if [ -n "$DATABASE_HOST" ]; then
  scripts/wait-for-it.sh ${DATABASE_HOST} -- echo "database is up"
fi
if [ "$SKIP_POSTGRES_MIGRATIONS" != "1" ]; then
  echo "Running prisma migrations"
  pnpm --filter @trigger.dev/database db:migrate:deploy
```

Migration gates (env var → package/command):

| Gate env | Skips when | Command |
|---|---|---|
| `SKIP_POSTGRES_MIGRATIONS` | `= "1"` | `pnpm --filter @trigger.dev/database db:migrate:deploy` (`docker/scripts/entrypoint.sh:7`) |
| `RUN_OPS_DATABASE_URL` + `SKIP_RUN_OPS_MIGRATIONS` | unset URL, or `SKIP_*=1` | `pnpm --filter @internal/run-ops-database db:migrate:deploy` (`docker/scripts/entrypoint.sh:18`) |
| `RUN_OPS_LEGACY_DIRECT_URL` + `SKIP_RUN_OPS_LEGACY_MIGRATIONS` | unset URL, or `SKIP_*=1` | same `@trigger.dev/database` deploy with `DATABASE_URL/DIRECT_URL` overridden; tracing off to hide DSN (`docker/scripts/entrypoint.sh:36`) |
| `RUN_OPS_SHARDS` + `SKIP_RUN_OPS_SHARD_MIGRATIONS` | unset, or `SKIP_*=1` | `node scripts/runOpsShardDsns.mjs` → per-shard `RUN_OPS_DATABASE_URL/DIRECT_URL` deploy loop (`docker/scripts/entrypoint.sh:56`) |
| `SKIP_DASHBOARD_AGENT_MIGRATIONS` | `= "1"` | `pnpm --filter @internal/dashboard-agent-db db:migrate:deploy` (`docker/scripts/entrypoint.sh:89`) |
| `CLICKHOUSE_URL` + `SKIP_CLICKHOUSE_MIGRATIONS` | unset URL, or `SKIP_*=1` | `GOOSE_DRIVER=clickhouse`, `GOOSE_MIGRATION_DIR=/triggerdotdev/internal-packages/clickhouse/schema`, `/usr/local/bin/goose up` with `secure=true` normalization (`docker/scripts/entrypoint.sh:98`) |

Final launch (`docker/scripts/entrypoint.sh:125`–`docker/scripts/entrypoint.sh:138`):
```
cp internal-packages/database/prisma/schema.prisma apps/webapp/prisma/
cp node_modules/@prisma/engines/*.node apps/webapp/prisma/
cd /triggerdotdev/apps/webapp
MAX_OLD_SPACE_SIZE="${NODE_MAX_OLD_SPACE_SIZE:-8192}"
NODE_PATH='/triggerdotdev/node_modules/.pnpm/node_modules' exec dumb-init node --max-old-space-size=${MAX_OLD_SPACE_SIZE} ./build/server.js
```

`docker/scripts/runOpsShardDsns.mjs` prints one migration DSN per owned shard (`directUrl` else `url`), skipping `aliasOf` entries; blank/unset input → no output, exit 0; invalid JSON/non-array/bad descriptor → stderr + exit 1 (`docker/scripts/runOpsShardDsns.mjs:1`–`docker/scripts/runOpsShardDsns.mjs:25`). Validation mirrors boot schema: `key` is single `[a-z0-9]`, `region` required, exactly one of `url`/`aliasOf`, `aliasOf` must be `"new"`, `replication.slotName/publicationName` non-empty, `originGeneration` integer 2..255 (`docker/scripts/runOpsShardDsns.mjs:50`–`docker/scripts/runOpsShardDsns.mjs:115`).

`docker/scripts/wait-for-it.sh` (Eficode MIT, default `TIMEOUT=15`, `PROTOCOL="tcp"`) probes `host:port` via `nc -w 1 -z` (or URL via `wget`) and `exec "$@"` after success (`docker/scripts/wait-for-it.sh:24`–`docker/scripts/wait-for-it.sh:102`).

## Service configs (`config/`)
ClickHouse log silencer (`docker/config/clickhouse-disable-system-logs.xml:1`), mounted read-only in core compose (`docker/docker-compose.yml:212`):
```
<clickhouse>
    <metric_log remove="1"/>
    <asynchronous_metric_log remove="1"/>
    <part_log remove="1"/>
    ...
    <backup_log remove="1"/>
</clickhouse>
```

Prometheus (`docker/config/prometheus.yml:1`): `scrape_interval: 15s`; jobs `otel-collector` → `otel-collector:8889/metrics`, `webapp` → `host.docker.internal:3030/metrics`, `prometheus` → `localhost:9090`.

OTLP collectors: `docker/config/otel-collector-config.yaml` (48 lines, local-dev: OTLP gRPC `:4317`/HTTP `:4318` → prometheus exporter `:8889` with `namespace: triggerdotdev`, traces to `debug` exporter) (`docker/config/otel-collector-config.yaml:1`) vs `docker/otel-collector-config.yaml` (29 lines: OTLP → `batch` → `otlphttp` at `http://host.docker.internal:3030/otel`) (`docker/otel-collector-config.yaml:11`).

Nginx SSE fixture (`docker/config/nginx.conf:1`): `keepalive_timeout 75s`, upstream `host.docker.internal:3030`, `listen 8443 ssl` + `http2 on`, `proxy_buffering off`, `gzip off`, `proxy_http_version 1.1`, `proxy_read_timeout 30s`.

Redis cluster bootstrap (`docker/config/redis-cluster-init.sh:1`): six nodes (ports 7001–7006, bus 17001–17006) in one container sharing a network namespace, idempotent `--cluster-replicas 1` create, then `exec tail -f /dev/null`.

Small JSONs, verbatim:
- `docker/config/s2-spec.json:1`: basin `trigger-local` with `create_stream_on_append/read: true`.
- `docker/config/toxiproxy.json:1`: proxy `trigger_webapp_local`, listen `[::]:30303` → upstream `host.docker.internal:3030`.
- `docker/.env.example:1`: `BASELIME_API_KEY=`, `BASELIME_SERVICE="webapp"`.

## Grafana provisioning and dashboards
Datasource (`docker/config/grafana/provisioning/datasources/datasources.yml:6`): `Prometheus` (`uid: prometheus`, `type: prometheus`, `url: http://prometheus:9090`, `isDefault: true`, `editable: false`). Dashboard provider (`docker/config/grafana/provisioning/dashboards/dashboards.yml:7`): name `Trigger.dev Dashboards`, folder `Trigger.dev`, `path: /etc/grafana/provisioning/dashboards`, `updateIntervalSeconds: 30`.

Visible (non-truncated) dashboard signals:
- `batch-queue.json`: `Processing Health` row with `triggerdotdev_batch_queue_items_processed_total`, `items_failed_total`, success-rate ratio, `batches_completed_total`; per-`envId` processed/failed; enqueued vs completed; queue-time p50/p95/p99 on `item_queue_time_milliseconds_bucket` (`docker/config/grafana/provisioning/dashboards/batch-queue.json:27` and visible excerpts).
- `nodejs-runtime.json`: `Event Loop Health` row — `event_loop_utilization_ratio`, `eventloop_lag_p99_seconds`, `eventloop_lag_mean_seconds`, `uv_threadpool_size_threads`; lag percentiles p50/p90/p99/max; `active_handles_total_handles` (`docker/config/grafana/provisioning/dashboards/nodejs-runtime.json:10` and visible excerpts).
- `realtime-native.json` (`uid: realtime-native`, `refresh: 10s`): delivery-lag p50/p99, live polls by `path`, backstop `delivered` stat (alert on sustained non-zero), wakeups by `reason`, replays/evictions, held feeds by `kind`, routed envs vs redis channels (`docker/config/grafana/provisioning/dashboards/realtime-native.json:1` and visible excerpts).
- `runs-replication.json`: `Throughput` row (`task_runs_inserted`, `payloads_inserted`, `batches_flushed`, flush success rate), events by `event_type`, Postgres→ClickHouse replication-lag p50/p95/p99 (`docker/config/grafana/provisioning/dashboards/runs-replication.json:6` and visible excerpts).

> Note: the source chunk truncates all four dashboard JSONs mid-file (batch-queue ~756 lines, nodejs-runtime ~469 lines, realtime-native ~499 lines, runs-replication ~577 lines); claims above cover only the visible excerpts, not the cut tails.

**Covers:** `docker/Dockerfile`, `docker/Dockerfile.postgres`, `docker/Dockerfile.postgres17`, `docker/README.md`, `docker/.env.example`, `docker/docker-compose.yml`, `docker/docker-compose.extras.yml`, `docker/dev-compose.yml`, `docker/services-compose.yml`, `docker/otel-collector-config.yaml`, `docker/scripts/entrypoint.sh`, `docker/scripts/runOpsShardDsns.mjs`, `docker/scripts/wait-for-it.sh`, `docker/config/clickhouse-disable-system-logs.xml`, `docker/config/nginx.conf`, `docker/config/otel-collector-config.yaml`, `docker/config/prometheus.yml`, `docker/config/redis-cluster-init.sh`, `docker/config/s2-spec.json`, `docker/config/toxiproxy.json`, `docker/config/grafana/provisioning/datasources/datasources.yml`, `docker/config/grafana/provisioning/dashboards/dashboards.yml`, `docker/config/grafana/provisioning/dashboards/batch-queue.json`, `docker/config/grafana/provisioning/dashboards/nodejs-runtime.json`, `docker/config/grafana/provisioning/dashboards/realtime-native.json`, `docker/config/grafana/provisioning/dashboards/runs-replication.json`
