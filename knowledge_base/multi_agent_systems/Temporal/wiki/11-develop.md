[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Develop
**In one sentence:** The `develop/` component provides local-development helpers — a proto breaking-change checker, `docker-compose` dependency stacks, CI service definitions, and CI memory-monitoring scripts — for building and testing the server locally.
## Key points
- `develop/buf-breaking.sh` runs two `buf breaking` checks (current commit against PR merge base and against `main` head) by building proto images and comparing them, exiting 0 when the tree is dirty so `ensure-no-changes` fails later (`develop/buf-breaking.sh:10`, `develop/buf-breaking.sh:19`, `develop/buf-breaking.sh:44`).
- `develop/docker-compose/docker-compose.yml` runs all local server dependencies (MySQL, Cassandra, PostgreSQL, Elasticsearch, Prometheus, Grafana, Tempo, UI) on `temporal-dev-network`, and is not meant to be invoked directly — `make start-dependencies` / `make stop-dependencies` are the entry points (`develop/docker-compose/docker-compose.yml:1`, `develop/docker-compose/README.md:10`).
- Platform overrides split Darwin/Windows (`host.docker.internal` + bridged ports) from Linux (`network_mode: host` + `localhost`), with separate Prometheus scrape targets per OS (`develop/docker-compose/docker-compose.darwin.yml:1`, `develop/docker-compose/docker-compose.linux.yml:1`, `develop/docker-compose/prometheus-darwin/prometheus.yml:12`, `develop/docker-compose/prometheus-linux/prometheus.yml:12`).
- CDC overlays add `temporal-ui-standby` (`:8081` → `:8233`) and `temporal-ui-other` (`:8082` → `:9233`) standby/other-cluster UIs, combined as `-f docker-compose.yml -f docker-compose.linux.yml -f docker-compose.cdc.yml -f docker-compose.cdc.linux.yml` (`develop/docker-compose/docker-compose.cdc.yml:1`, `develop/docker-compose/docker-compose.cdc.darwin.yml:4`, `develop/docker-compose/docker-compose.cdc.linux.yml:4`).
- `develop/github/docker-compose.yml` defines CI-only datastores (Cassandra, MySQL, PostgreSQL, Elasticsearch 7, Elasticsearch 8, OpenSearch 2/3) with a shared 3s×60 healthcheck anchor and per-service readiness probes (`develop/github/docker-compose.yml:1`, `develop/github/docker-compose.yml:8`).
- `develop/github/memory_monitor.sh` samples `/proc/meminfo` every `SNAPSHOT_INTERVAL_SECONDS` (default 1s), captures a Go heap profile past `HEAP_PROFILE_CAPTURE_THRESHOLD` (default 90%), and kills the monitored process group past `OOM_TERMINATION_THRESHOLD` (default 99%) while writing a snapshot report and synthetic JUnit XML (`develop/github/memory_monitor.sh:1`, `develop/github/memory_monitor.sh:40`, `develop/github/memory_monitor.sh:49`).
- `develop/github/monitor_test.sh` runs any command under monitoring via `setsid "$@" &` plus a background `memory_monitor.sh`, keyed by `MONITORED_PROCESS_GROUP` (`develop/github/monitor_test.sh:21`, `develop/github/monitor_test.sh:5`).
---
## Proto breaking-change checker (`buf-breaking.sh`)
Intended to run from the Makefile `buf-breaking` target; compares built proto images instead of using buf's git support (`develop/buf-breaking.sh:3`):

```bash
: "${MAKE:=make}"
: "${BUF:=buf}"
: "${API_BINPB:=proto/api.binpb}"
: "${INTERNAL_BINPB:=proto/image.bin}"
: "${CHASM_BINPB:=proto/chasm.bin}"
: "${MAIN_BRANCH:=main}"
: "${COMMIT:=$(git rev-parse HEAD)}"
: "${PR_BASE_COMMIT:=$(git merge-base HEAD main)}"
```

Dirty-tree guard exits 0 so the later `ensure-no-changes` step reports the failure (`develop/buf-breaking.sh:44`):

```bash
if [[ -n "$(git status --porcelain --untracked-files=no)" ]]; then
  red "Commit all local changes before running buf-breaking"
  git status
  exit 0
fi
```

Per-commit check rebuilds the old images in a temp clone and runs `buf breaking` with explicit configs (`develop/buf-breaking.sh:62`):

```bash
check_against_commit() {
  local commit=$1 name=$2
  git -C "$tmp" checkout --detach "$commit"
  if grep -q INTERNAL_BINPB "$tmp/Makefile"; then
    $MAKE -C "$tmp" "$INTERNAL_BINPB"
    $BUF breaking "$INTERNAL_BINPB" --against "$tmp/$INTERNAL_BINPB" --config proto/internal/buf.yaml
  fi
  if grep -q CHASM_BINPB "$tmp/Makefile"; then
    $MAKE -C "$tmp" "$CHASM_BINPB"
    $BUF breaking "$CHASM_BINPB" --against "$tmp/$CHASM_BINPB" --config chasm/lib/buf.yaml
  fi
}
```

Orchestration: shallow-fetch the PR base, clone `.` to `$tmp`, resolve `merge-base HEAD $PR_BASE_COMMIT`, then check against merge base (the main check) plus `main` for divergent-but-compatible evolution (`develop/buf-breaking.sh:19`, `develop/buf-breaking.sh:84`). The `main`-head check is currently commented out (`develop/buf-breaking.sh:101`).

## Local dependency stack (`docker-compose/`)
`develop/docker-compose/README.md:1` states these files "run Temporal server development dependencies ... besides a server itself which you suppose to run locally on the host":

```bash
make start-dependencies
make stop-dependencies
```

Base services (`develop/docker-compose/docker-compose.yml:5`):

| Service | Image | Ports | Key env / volumes |
|---|---|---|---|
| `mysql` | `mysql:8.0.29-oracle` | `3306:3306` | `MYSQL_ROOT_PASSWORD: root`, `./mysql-init:/docker-entrypoint-initdb.d` |
| `cassandra` | `cassandra:5.0` | `9042:9042` | `CASSANDRA_LISTEN_ADDRESS: 127.0.0.1`, `MAX_HEAP_SIZE: 1G`, `HEAP_NEWSIZE: 100M` |
| `postgresql` | `postgres:13.5` | `5432:5432` | `POSTGRES_USER: temporal`, `POSTGRES_PASSWORD: temporal` |
| `elasticsearch` | `elasticsearch:7.10.1` | `9200:9200` | `network.host=_local_,_site_`, `network.publish_host=_local_`, `discovery.type=single-node`, `ES_JAVA_OPTS=-Xms100m -Xmx100m`, disk watermarks `512mb/256mb/128mb` |
| `prometheus` | `prom/prometheus:latest` | (platform file) | `--config.file=/etc/prometheus/prometheus.yml`, `--storage.tsdb.path=/prometheus` |
| `grafana` | `grafana/grafana:latest` | (platform file) | `./grafana/provisioning/:/etc/grafana/provisioning/`, `depends_on: prometheus` |
| `tempo` | `grafana/tempo:latest` | (platform file) | `-config.file=/etc/tempo.yaml`, `./grafana/provisioning/tempo/tempo.yaml:/etc/tempo.yaml` |
| `temporal-ui` | `temporalio/ui:latest` | (platform file) | — |

DB bootstrap verbatim (`develop/docker-compose/mysql-init/init.sql:1`):

```sql
CREATE USER 'temporal'@'%' IDENTIFIED BY 'temporal';
GRANT ALL PRIVILEGES ON *.* TO 'temporal'@'%';
FLUSH PRIVILEGES;
```

Secondary-ES overlay adds `elasticsearch-secondary` (`elasticsearch:7.10.1`, `container_name: temporal-dev-elasticsearch-secondary`, `8200:8200`, same `_local_,_site_` network + watermark settings) (`develop/docker-compose/docker-compose.secondary-es.yml:2`).

## Platform overrides and observability wiring
Darwin uses `host.docker.internal` + bridge network; Linux uses `network_mode: host` + `localhost` (`develop/docker-compose/docker-compose.darwin.yml:1`, `develop/docker-compose/docker-compose.linux.yml:1`):

```yaml
# darwin
temporal-ui:
  environment:
    - TEMPORAL_ADDRESS=host.docker.internal:7233
# linux
temporal-ui:
  environment:
    - TEMPORAL_ADDRESS=localhost:7233
  network_mode: host
```

Prometheus scrape targets differ only by host (`develop/docker-compose/prometheus-darwin/prometheus.yml:1`, `develop/docker-compose/prometheus-linux/prometheus.yml:1`):

```yaml
global:
  scrape_interval: 5s
  scrape_timeout: 5s
scrape_configs:
  - job_name: services
    metrics_path: /metrics
    static_configs:
      - targets:
          - host.docker.internal:8000  # or localhost:8000 on linux
  - job_name: tempo
    static_configs:
      - targets:
          - host.docker.internal:3200  # or localhost:3200 on linux
```

Grafana provisioning (`develop/docker-compose/grafana/provisioning/dashboards/dashboard.yml:1`, `develop/docker-compose/grafana/provisioning/datasources/prometheus.yml:1`):

| File | Exact content |
|---|---|
| `dashboard.yml` | provider `Temporal`, `orgId: 1`, `type: file`, path `/etc/grafana/provisioning/temporalio-dashboards` |
| `prometheus.yml` | `Prometheus-Linux → http://localhost:9090` (default), `Prometheus-Darwin → http://prometheus:9090`, `Tempo-Linux → http://localhost:3200`, `Tempo-Darwin → http://tempo:3200` |

Tempo config (`develop/docker-compose/grafana/provisioning/tempo/tempo.yaml:1`, copied from upstream example): `stream_over_http_enabled: true`, `http_listen_port: 3200`, OTLP grpc `tempo:4317` + http `tempo:4318`, WAL `/var/tempo/wal`, blocks `/var/tempo/blocks`, metrics-generator remote-write `http://prometheus:9090/api/v1/write` with `send_exemplars: true`, `processors: ["span-metrics", "service-graphs"]`, `generate_native_histograms: both`, `usage_report.reporting_enabled: false`, `query_frontend.mcp_server.enabled: true`.

## CDC overlays (`docker-compose.cdc*.yml`)
Base CDC file adds two UIs (`develop/docker-compose/docker-compose.cdc.yml:1`):

```yaml
services:
  temporal-ui-standby:
    image: temporalio/ui:latest
    container_name: temporal-dev-ui-standby
    environment:
      - TEMPORAL_UI_PORT=8081
  temporal-ui-other:
    image: temporalio/ui:latest
    container_name: temporal-dev-ui-other
    environment:
      - TEMPORAL_UI_PORT=8082
```

| Overlay | `temporal-ui-standby` | `temporal-ui-other` |
|---|---|---|
| `docker-compose.cdc.darwin.yml` | `TEMPORAL_ADDRESS=host.docker.internal:8233`, `8081:8081` | `TEMPORAL_ADDRESS=host.docker.internal:9233`, `8082:8082` |
| `docker-compose.cdc.linux.yml` | `TEMPORAL_ADDRESS=localhost:8233`, `network_mode: host` | `TEMPORAL_ADDRESS=localhost:9233`, `network_mode: host` |

## CI services (`github/docker-compose.yml`)
Shared healthcheck anchor (`develop/github/docker-compose.yml:1`):

```yaml
x-healthcheck-defaults: &healthcheck-defaults
  interval: 3s
  timeout: 3s
  retries: 60
```

| Service | Image | Readiness probe | Notable flags |
|---|---|---|---|
| `cassandra` | `cassandra:5.0` | `cqlsh -e 'describe cluster'` | `MAX_HEAP_SIZE: "2G"`, `HEAP_NEWSIZE: "200M"`, `JVM_EXTRA_OPTS: "-Dcassandra.native_transport_max_threads=512"` |
| `mysql` | `mysql:8.0.29-oracle` | `mysqladmin ping -h localhost -uroot -proot` | `--max-connections=500`, `./mysql-init` volume |
| `postgresql` | `postgres:13.5` | `pg_isready -U temporal` | `postgres -c max_connections=500`, `./postgresql-init` volume |
| `elasticsearch` | `elasticsearch:7.10.1` | `curl -sf http://localhost:9200/_cluster/health` | `ES_JAVA_OPTS=-Xms1g -Xmx1g`, watermarks `512mb/256mb/128mb` |
| `elasticsearch8` | `elasticsearch:8.5.0` | same curl probe | plus `xpack.security.enabled=false` |
| `opensearch2` | `opensearchproject/opensearch:2` | same curl probe | `DISABLE_SECURITY_PLUGIN=true`, `OPENSEARCH_JAVA_OPTS=-Xms1g -Xmx1g` |
| `opensearch3` | `opensearchproject/opensearch:3` | same curl probe | same as v2 |

CI init scripts: `develop/github/mysql-init/init.sql:1` identical to the local one (`CREATE USER 'temporal'@'%' ...`); `develop/github/postgresql-init/init.sql:1` is a single line `ALTER USER temporal WITH SUPERUSER;`.

## CI memory monitoring (`github/memory_monitor.sh`, `monitor_test.sh`)
Three-stage design documented in the header (`develop/github/memory_monitor.sh:1`): (1) snapshot every sample to history, log every 30s, keep worst-point report; (2) heap-profile capture past threshold; (3) OOM kill with reused profile + JUnit report + process-group termination.

| Parameter | Default | Meaning |
|---|---|---|
| `SNAPSHOT_DIR` | `.testoutput/memory` | snapshot/history/heap-profile root |
| `SNAPSHOT_INTERVAL_SECONDS` | `1` | sample period so short OOM ramps leave history |
| `SNAPSHOT_PRINT_INTERVAL_SECONDS` | `30` | log throttle for CI readability |
| `SNAPSHOT_FILE` / `SNAPSHOT_HISTORY_FILE` | `memory-snapshot.txt` / `memory-history.txt` | worst-point report vs every-sample log |
| `HEAP_PROFILE_CAPTURE_THRESHOLD` | `90` | capture before termination threshold |
| `HEAP_PROFILE_REFRESH_INTERVAL_SECONDS` | `30` | minimum gap between captures |
| `HEAP_PROFILES_DIR` | `$SNAPSHOT_DIR/heap-profiles` | `YYYYMMDD-HHMMSS-<pct>pct.pb.gz` files |
| `PPROF_HOST` | `localhost:7000` | `curl http://$PPROF_HOST/debug/pprof/heap` source |
| `OOM_TERMINATION_THRESHOLD` | `99` | late enough to avoid masking near-finished tests |
| `OOM_JUNIT_FILE` | `.testoutput/junit.oom.xml` | synthetic failure report |

Key logic verbatim in shape (`develop/github/memory_monitor.sh:85`, `develop/github/memory_monitor.sh:88`): usage computed from `/proc/meminfo` (`used = total - available`, `pct = used*100/total`); status line `"%s used=%s%% mem=%sMB procs=[%s]"` with top-5 `ps -eo rss,comm`; snapshot file rewritten only at new highs or first sample; `write_oom_junit` emits `<failure type="OOM" message="OOM kill threshold reached">`; termination is `kill -TERM "-$MONITORED_PROCESS_GROUP"` or a no-op message when unset. Heap summary keeps only `inuse_space` (`go tool pprof -top -inuse_space ... | head -15`) because allocation totals are noisy (`develop/github/memory_monitor.sh:49`).

Wrapper (`develop/github/monitor_test.sh:1`, usage `./monitor_test.sh <command> [args...]`):

```bash
setsid "$@" &
COMMAND_PID=$!
MONITORED_PROCESS_GROUP="$COMMAND_PID"
MONITORED_PROCESS_GROUP="$MONITORED_PROCESS_GROUP" "$SCRIPT_DIR/memory_monitor.sh" &
MONITOR_PID=$!
trap 'kill "$MONITOR_PID" 2>/dev/null || true' EXIT
wait "$COMMAND_PID"
```

**Covers:** `develop/buf-breaking.sh`, `develop/docker-compose/README.md`, `develop/docker-compose/docker-compose.cdc.darwin.yml`, `develop/docker-compose/docker-compose.cdc.linux.yml`, `develop/docker-compose/docker-compose.cdc.yml`, `develop/docker-compose/docker-compose.darwin.yml`, `develop/docker-compose/docker-compose.linux.yml`, `develop/docker-compose/docker-compose.secondary-es.yml`, `develop/docker-compose/docker-compose.windows.yml`, `develop/docker-compose/docker-compose.yml`, `develop/docker-compose/grafana/provisioning/dashboards/dashboard.yml`, `develop/docker-compose/grafana/provisioning/datasources/prometheus.yml`, `develop/docker-compose/grafana/provisioning/tempo/tempo.yaml`, `develop/docker-compose/mysql-init/init.sql`, `develop/docker-compose/prometheus-darwin/prometheus.yml`, `develop/docker-compose/prometheus-linux/prometheus.yml`, `develop/github/docker-compose.yml`, `develop/github/memory_monitor.sh`, `develop/github/monitor_test.sh`, `develop/github/mysql-init/init.sql`, `develop/github/postgresql-init/init.sql`
