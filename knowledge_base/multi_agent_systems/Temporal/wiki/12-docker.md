[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docker
**In one sentence:** The `docker/` component provides the container build definitions and env-templated server configuration for self-hosted Temporal deployments.
## Key points
- `docker/config_template.yaml` is a Go-template server config that selects persistence backends from `DB`/`ENABLE_ES` env vars at container start (`docker/config_template.yaml:15`, `docker/config_template.yaml:17`, `docker/config_template.yaml:24`).
- The template supports Cassandra (`docker/config_template.yaml:25`), MySQL 8 (`docker/config_template.yaml:57`), Postgres 12 / pgx (`docker/config_template.yaml:110`), and optional Elasticsearch visibility (`docker/config_template.yaml:156`).
- `docker/docker-bake.hcl` defines two multi-arch (`linux/amd64`, `linux/arm64`) build targets, `admin-tools` and `server` (`docker/docker-bake.hcl:275`, `docker/docker-bake.hcl:301`, `docker/docker-bake.hcl:287`, `docker/docker-bake.hcl:313`).
- Both images use `alpine:${ALPINE_TAG}` (default `3.23.4`) as the single-source-of-truth base (`docker/docker-bake.hcl:271`, `docker/targets/server.Dockerfile:409`, `docker/targets/admin-tools.Dockerfile:354`).
- `docker/scripts/sh/entrypoint.sh` resolves `BIND_ON_IP`/`TEMPORAL_BROADCAST_ADDRESS` from the hostname and then execs `temporal-server start` (`docker/scripts/sh/entrypoint.sh:337`, `docker/scripts/sh/entrypoint.sh:342`, `docker/scripts/sh/entrypoint.sh:346`).
- The `server` image ships only `temporal-server` plus the entrypoint and runs as user `temporal` (`docker/targets/server.Dockerfile:420`, `docker/targets/server.Dockerfile:421`, `docker/targets/server.Dockerfile:424`).
- The `admin-tools` image ships CLI/schema tools and idles on `sleep infinity & wait` for `exec`-in admin work (`docker/targets/admin-tools.Dockerfile:371`, `docker/targets/admin-tools.Dockerfile:379`, `docker/targets/admin-tools.Dockerfile:401`).
---
## Config template
Env-templated full-server config (marked for removal after `temporalio/docker-builds` archival — `docker/config_template.yaml:9`):

```yaml
log:
    stdout: true
    level: {{ default .Env.LOG_LEVEL "info" }}
```

```yaml
persistence:
    numHistoryShards: {{ default .Env.NUM_HISTORY_SHARDS "4" }}
    defaultStore: default
    {{- $es := default .Env.ENABLE_ES "false" | lower -}}
    {{- if eq $es "true" }}
    visibilityStore: es-visibility
    {{- else }}
    visibilityStore: visibility
    {{- end }}
```

Backend selection:

```yaml
{{- $db := default .Env.DB "cassandra" | lower -}}
{{- if eq $db "cassandra" }}
```

| Env var | Default | Used in |
|---|---|---|
| `LOG_LEVEL` | `info` | `docker/config_template.yaml:12` |
| `NUM_HISTORY_SHARDS` | `4` | `docker/config_template.yaml:15` |
| `DB` | `cassandra` | `docker/config_template.yaml:24` |
| `ENABLE_ES` | `false` | `docker/config_template.yaml:17` |
| `CASSANDRA_SEEDS` / `KEYSPACE` / `CASSANDRA_USER` / `CASSANDRA_PASSWORD` | `""` / `temporal` / `""` / `""` | `docker/config_template.yaml:28`, `docker/config_template.yaml:29`, `docker/config_template.yaml:30`, `docker/config_template.yaml:31` |
| `CASSANDRA_PORT` / `CASSANDRA_MAX_CONNS` | `9042` / `20` | `docker/config_template.yaml:37`, `docker/config_template.yaml:38` |
| `DBNAME` | `temporal` | `docker/config_template.yaml:61`, `docker/config_template.yaml:114` |
| `MYSQL_SEEDS` / `DB_PORT` (`3306`) / `MYSQL_USER` / `MYSQL_PWD` | see template | `docker/config_template.yaml:62`, `docker/config_template.yaml:64`, `docker/config_template.yaml:65` |
| `VISIBILITY_DBNAME` | `temporal_visibility` | `docker/config_template.yaml:91`, `docker/config_template.yaml:140` |
| `VISIBILITY_MYSQL_SEEDS` / `VISIBILITY_MYSQL_USER` / `VISIBILITY_MYSQL_PWD` / `VISIBILITY_DB_PORT` | fall back to non-`VISIBILITY_` values | `docker/config_template.yaml:83`, `docker/config_template.yaml:87`, `docker/config_template.yaml:89`, `docker/config_template.yaml:85` |
| `POSTGRES_SEEDS` / `DB_PORT` (`5432`) / `POSTGRES_USER` / `POSTGRES_PWD` | see template | `docker/config_template.yaml:115`, `docker/config_template.yaml:117`, `docker/config_template.yaml:118` |
| `VISIBILITY_POSTGRES_SEEDS` / `VISIBILITY_POSTGRES_USER` / `VISIBILITY_POSTGRES_PWD` | fall back to non-`VISIBILITY_` values | `docker/config_template.yaml:132`, `docker/config_template.yaml:136`, `docker/config_template.yaml:138` |
| `ES_SEEDS` / `ES_PORT` (`9200`) / `ES_SCHEME` / `ES_VERSION` / `ES_USER` / `ES_PWD` | `""` / `9200` / `http` / `""` / `""` / `""` | `docker/config_template.yaml:159`, `docker/config_template.yaml:161`, `docker/config_template.yaml:163`, `docker/config_template.yaml:164` |
| `ES_VIS_INDEX` | `temporal_visibility_v1_dev` | `docker/config_template.yaml:166` |
| `ES_SEC_VIS_INDEX` | `""` (emits `secondary_visibility` only when non-empty) | `docker/config_template.yaml:167` |
| `TEMPORAL_BROADCAST_ADDRESS` | `""` | `docker/config_template.yaml:176` |
| `PPROF_PORT` | `0` | `docker/config_template.yaml:178` |

TLS-related template keys (global + per-datastore) use `SQL_TLS_ENABLED`, `SQL_CA`, `SQL_CERT`, `SQL_CERT_KEY`, `SQL_HOST_VERIFICATION`, `SQL_HOST_NAME`, `CASSANDRA_TLS_ENABLED`, `CASSANDRA_CA`, `CASSANDRA_CERT`, `CASSANDRA_CERT_KEY`, `CASSANDRA_HOST_VERIFICATION`, `CASSANDRA_HOST_NAME`, `TEMPORAL_TLS_*` (`docker/config_template.yaml:39`, `docker/config_template.yaml:73`, `docker/config_template.yaml:122`, `docker/config_template.yaml:179`).

Note: this chunk truncates `docker/config_template.yaml` at the frontend TLS server block (`certFile: {{ d`); 5908 further characters were cut, so global/frontend/service sections beyond that point are not covered here.

## Build matrix (docker-bake)
Two bake targets share tagging/platform conventions (`docker/docker-bake.hcl:232`, `docker/docker-bake.hcl:236`, `docker/docker-bake.hcl:240`):

```hcl
variable "SERVER_VERSION" {
  default = "unknown"
}
variable "ALPINE_TAG" {
  default = "3.23.4"
}
target "admin-tools" {
  context = "docker"
  dockerfile = "targets/admin-tools.Dockerfile"
```

```hcl
target "server" {
  context = "docker"
  dockerfile = "targets/server.Dockerfile"
```

| Variable | Default | Purpose |
|---|---|---|
| `SERVER_VERSION` / `CLI_VERSION` | `unknown` | image/label version stamps (`docker/docker-bake.hcl:232`, `docker/docker-bake.hcl:236`) |
| `IMAGE_REPO` | `temporaliotest` | image namespace (`docker/docker-bake.hcl:240`) |
| `IMAGE_SHA_SHORT_TAG` / `IMAGE_SHA_FULL_TAG` / `IMAGE_BRANCH_TAG` | `""` | tag inputs (`docker/docker-bake.hcl:244`, `docker/docker-bake.hcl:248`, `docker/docker-bake.hcl:252`) |
| `SAFE_IMAGE_BRANCH_TAG` | sanitized `IMAGE_BRANCH_TAG` | branch-safe tag (`docker/docker-bake.hcl:256`) |
| `TEMPORAL_SHA` | `""` | `org.opencontainers.image.revision` (`docker/docker-bake.hcl:260`, `docker/docker-bake.hcl:294`) |
| `TAG_LATEST` | `false` | optional `:latest` tag (`docker/docker-bake.hcl:264`, `docker/docker-bake.hcl:285`) |
| `ALPINE_TAG` | `3.23.4` | base-image tag (`docker/docker-bake.hcl:271`) |

Both targets build for `platforms = ["linux/amd64", "linux/arm64"]` (`docker/docker-bake.hcl:287`, `docker/docker-bake.hcl:313`).

## Entrypoint
`docker/scripts/sh/entrypoint.sh` (verbatim, 17 lines):

```sh
#!/bin/sh
# pipefail is included in alpine
# shellcheck disable=SC3040
set -eu -o pipefail

# Resolve hostname to IP address for binding if not already set (supports both IPv4 and IPv6)
: "${BIND_ON_IP:=$(getent hosts "$(hostname)" | awk '{print $1;}')}"
export BIND_ON_IP

# If binding to wildcard address (0.0.0.0 or ::0), set broadcast address if not already set
if [ "${BIND_ON_IP}" = "0.0.0.0" ] || [ "${BIND_ON_IP}" = "::0" ]; then
    : "${TEMPORAL_BROADCAST_ADDRESS:=$(getent hosts "$(hostname)" | awk '{print $1;}')}"
    export TEMPORAL_BROADCAST_ADDRESS
fi

exec temporal-server start
```

## Image targets
Server image (`docker/targets/server.Dockerfile`):

```dockerfile
ARG ALPINE_TAG
FROM alpine:${ALPINE_TAG}
ARG TARGETARCH
RUN apk add --no-cache \
    ca-certificates \
    tzdata && \
    apk upgrade --no-cache zlib && \
    addgroup -g 1000 temporal && \
    adduser -u 1000 -G temporal -D temporal
COPY --chmod=755 ./build/${TARGETARCH}/temporal-server /usr/local/bin/
COPY --chmod=755 ./scripts/sh/entrypoint.sh /etc/temporal/entrypoint.sh
WORKDIR /etc/temporal
USER temporal
CMD [ "/etc/temporal/entrypoint.sh" ]
```

Admin-tools image (`docker/targets/admin-tools.Dockerfile`):

```dockerfile
COPY --chmod=755 \
    ./build/${TARGETARCH}/temporal \
    ./build/${TARGETARCH}/temporal-cassandra-tool \
    ./build/${TARGETARCH}/temporal-sql-tool \
    ./build/${TARGETARCH}/temporal-elasticsearch-tool \
    ./build/${TARGETARCH}/tdbg \
    /usr/local/bin/
COPY ./build/temporal/schema /etc/temporal/schema
USER temporal
CMD ["sh", "-c", "trap exit INT HUP TERM; sleep infinity & wait"]
```

The `& wait` idle pattern is explicitly documented in-image as the way to stay signal-responsive under PID 1 so the container exits immediately on `SIGINT`/`SIGHUP`/`SIGTERM` instead of hanging to the kubelet deadline (`docker/targets/admin-tools.Dockerfile:384`, `docker/targets/admin-tools.Dockerfile:401`).

**Covers:** `docker/config_template.yaml`, `docker/docker-bake.hcl`, `docker/scripts/sh/entrypoint.sh`, `docker/targets/admin-tools.Dockerfile`, `docker/targets/server.Dockerfile`
