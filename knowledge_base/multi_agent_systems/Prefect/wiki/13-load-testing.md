[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Load Testing
**In one sentence:** The `load_testing` component is a manual server-performance harness that runs the Prefect server under OpenTelemetry tracing with SQLite or Dockerized PostgreSQL, populates it with deployments, and monitors Postgres connections live.
## Key points
- `load_testing/README.md:3-13` defines the harness goal as "investigating server performance" with requirements on `docker` and OpenTelemetry libraries installed via `uv pip install opentelemetry-api opentelemetry-sdk opentelemetry-exporter-otlp opentelemetry-instrumentation-sqlalchemy opentelemetry-instrumentation-fastapi`.
- `load_testing/local-telemetry/start:1-5` creates a `telemetry` Docker network if missing and runs `docker compose --project-directory $(dirname $0) up -d` to start the observability stack in the background.
- `load_testing/local-telemetry/docker-compose.yml:1-32` defines three services — `prometheus` (`prom/prometheus:v3.14.0`, port `9090:9090`), `jaeger` (`jaegertracing/all-in-one:1.76.0`, ports `5775/udp`, `6831/udp`, `6832/udp`, `5778`, `16686`, `14250`, `14268`, `14269`, `9411`), and `collector` (`otel/opentelemetry-collector-contrib:0.160.0`, ports `4317`, `8888`, `8889`).
- `load_testing/run-server.sh:1-3` takes three positional parameters defaulting to `DB_TYPE=sqlite`, `NO_SERVICES=False`, `SERVER_LOGGING_LEVEL=warning`, and only accepts `sqlite` or `postgres:<version>` (`load_testing/run-server.sh:65-74`).
- `load_testing/run-server.sh:8-62` manages a `prefect-postgres` container with volume `prefectdb`, reuses it when the major version matches `postgres --version`, recreates it on version mismatch or failed `docker start`, publishes `5432:5432`, and waits up to 30s with `pg_isready -U postgres` before setting `PREFECT_API_DATABASE_CONNECTION_URL="postgresql+asyncpg://postgres:yourTopSecretPassword@localhost:5432/prefect"`.
- `load_testing/populate-server.sh:3-5` seeds the server with `prefect --no-prompt work-pool create local --type process --overwrite` followed by `prefect --no-prompt deploy --all --prefect-file load_testing/prefect.yaml`, after which the workflow starts a worker with `prefect worker start --pool local` (`load_testing/README.md:65-75`).
- `load_testing/track_cnx.py:54-126` polls `pg_stat_activity` for database `prefect` every second and renders a live Rich table (`PID`, `State`, `Duration`, `Wait Event`, `Query`) flagging `idle` + `Client.ClientRead` duration `> 5s` as stuck reads, `transaction` state duration `> 10s` as long transactions, and `Lock*` wait events as blocked queries.
---
## Performance workflow
From `load_testing/README.md:1-7`:

```
# investigating server performance

requirements:

- docker
- opentelemetry libraries
```

Install (`load_testing/README.md:8-14`):

```bash
uv pip install opentelemetry-api \
                opentelemetry-sdk \
                opentelemetry-exporter-otlp \
                opentelemetry-instrumentation-sqlalchemy \
                opentelemetry-instrumentation-fastapi
```

Scripts must be executable (`load_testing/README.md:16-22`):

```bash
./load_testing/local-telemetry/start
./load_testing/run-server.sh
./load_testing/populate-server.sh
```

Ordered workflow (`load_testing/README.md:26-75`): start local telemetry stack, run server with tracing (SQLite default or `./load_testing/run-server.sh postgres:15`), populate server with work pool and deployments, then `prefect worker start --pool local`.

Manual server environment (`load_testing/README.md:51-63`):

```bash
prefect config set PREFECT_API_URL=http://localhost:4200/api

unset $(env | grep OTEL_ | cut -d= -f1)
export OTEL_SERVICE_NAME=prefect-server
export OTEL_TRACES_EXPORTER=otlp
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317
export OTEL_EXPORTER_OTLP_PROTOCOL=grpc
export OTEL_LOG_LEVEL=debug
export PYTHONPATH=src
```

| Env var | Value |
|---|---|
| `PREFECT_API_URL` | `http://localhost:4200/api` |
| `OTEL_SERVICE_NAME` | `prefect-server` |
| `OTEL_TRACES_EXPORTER` | `otlp` |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | `http://localhost:4317` |
| `OTEL_EXPORTER_OTLP_PROTOCOL` | `grpc` |
| `OTEL_LOG_LEVEL` | `debug` |
| `PYTHONPATH` | `src` |

## Local telemetry stack
Purpose (`load_testing/local-telemetry/README.md:1-7`): "This directory includes an OpenTelemetry stack that you can run locally for testing and debugging" via `./local-telemetry/start`, exposing Jaeger at `http://localhost:16686` and Prometheus at `http://localhost:9090` (`load_testing/local-telemetry/README.md:8-20`).

Starter (`load_testing/local-telemetry/start:1-5`):

```bash
#!/bin/bash
if ! docker network inspect telemetry > /dev/null 2>&1; then
    docker network create telemetry
fi
docker compose --project-directory $(dirname $0) up -d
```

Services and ports (`load_testing/local-telemetry/docker-compose.yml:1-32`):

| Service | Image | Ports | Volumes / depends_on |
|---|---|---|---|
| `prometheus` | `prom/prometheus:v3.14.0` | `9090:9090` | `./prometheus.yml:/etc/prometheus/prometheus.yml:ro` |
| `jaeger` | `jaegertracing/all-in-one:1.76.0` | `5775:5775/udp`, `6831:6831/udp`, `6832:6832/udp`, `5778:5778`, `16686:16686`, `14250:14250`, `14268:14268`, `14269:14269`, `9411:9411` | `depends_on: [prometheus]` |
| `collector` | `otel/opentelemetry-collector-contrib:0.160.0` | `4317:4317`, `8888:8888`, `8889:8889` | `./otelcol-config.yaml:/etc/otelcol-contrib/config.yaml:ro`, `depends_on: [jaeger, prometheus]` |

Collector pipelines (`load_testing/local-telemetry/otelcol-config.yaml:1-47`):

```
receivers:
  otlp:
    protocols:
      grpc:
        endpoint: 0.0.0.0:4317

processors:
  batch:
```

| Pipeline | Receivers | Processors | Exporters |
|---|---|---|---|
| `traces` | `[otlp]` | `[batch]` | `[otlp_grpc/jaeger, debug]` |
| `metrics` | `[otlp]` | `[batch]` | `[prometheus, debug]` |
| `logs` | `[otlp]` | `[batch]` | `[debug]` |

Jaeger exporter (`load_testing/local-telemetry/otelcol-config.yaml:10-14`) uses `endpoint: jaeger:4317` with `tls: insecure: true`; Prometheus exporter (`load_testing/local-telemetry/otelcol-config.yaml:18-24`) uses `endpoint: "0.0.0.0:8889"`, `send_timestamps: true`, `metric_expiration: 180m`, `resource_to_telemetry_conversion: enabled: true`.

Prometheus scrape (`load_testing/local-telemetry/prometheus.yml:1-10`):

```yaml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: opentelemetry
    static_configs:
      - targets:
          - collector:8888
          - collector:8889
```

## Server runner (`run-server.sh`)
Defaults (`load_testing/run-server.sh:1-3`):

```bash
DB_TYPE=${1:-sqlite}  # Default to sqlite if no argument provided
NO_SERVICES=${2:-False}  # Default to False if no argument provided
SERVER_LOGGING_LEVEL=${3:-warning}
```

| Parameter | Position | Default | Meaning |
|---|---|---|---|
| `DB_TYPE` | `$1` | `sqlite` | `sqlite` uses default config; `postgres:<version>` starts Docker Postgres, e.g. `postgres:15` |
| `NO_SERVICES` | `$2` | `False` | passed through `eval('${NO_SERVICES}'.title())` as `webserver_only` to `create_app(final=True, webserver_only=...)` |
| `SERVER_LOGGING_LEVEL` | `$3` | `warning` | passed as `log_level` to `uvicorn.run` |

Postgres lifecycle (`load_testing/run-server.sh:8-62`): container `prefect-postgres`, volume `prefectdb`, `docker run -d --name prefect-postgres -v prefectdb:/var/lib/postgresql/data -p 5432:5432 -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=yourTopSecretPassword -e POSTGRES_DB=prefect postgres:${version}`, with version check via `docker exec ${container_name} postgres --version`, reuse on match, `docker rm -f` + `docker volume rm` on mismatch or failed `docker start`, and readiness loop `docker exec ${container_name} pg_isready -U postgres` up to `max_retries=30`.

DB selection (`load_testing/run-server.sh:65-74`):

```bash
if [[ $DB_TYPE == sqlite ]]; then
    : # Use default SQLite configuration
elif [[ $DB_TYPE == postgres:* ]]; then
    PG_VERSION=${DB_TYPE#postgres:}
    start_postgres $PG_VERSION
    prefect config set PREFECT_API_DATABASE_CONNECTION_URL="postgresql+asyncpg://postgres:yourTopSecretPassword@localhost:5432/prefect"
else
    echo "Invalid database type. Use 'sqlite' or 'postgres:<version>'"
    exit 1
fi
```

Traced launch (`load_testing/run-server.sh:76-101`):

```bash
PREFECT_API_URL=http://localhost:4200/api \
OTEL_SERVICE_NAME=prefect-server \
OTEL_TRACES_EXPORTER=otlp \
OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317 \
OTEL_EXPORTER_OTLP_PROTOCOL=grpc \
OTEL_LOG_LEVEL=debug \
PREFECT_SERVER_ANALYTICS_ENABLED=false \
PREFECT_API_SERVICES_SCHEDULER_ENABLED=true \
PREFECT_API_SERVICES_LATE_RUNS_ENABLED=true \
PREFECT_UI_ENABLED=true \
PYTHONPATH=src \
opentelemetry-instrument \
python -c "
import uvicorn
from prefect.server.api.server import create_app

app = create_app(final=True, webserver_only=eval('${NO_SERVICES}'.title()))
uvicorn.run(
    app=app,
    app_dir='src',
    host='127.0.0.1',
    port=4200,
    timeout_keep_alive=5,
    log_level='${SERVER_LOGGING_LEVEL}'
)
"
```

Seeding (`load_testing/populate-server.sh:1-6`):

```bash
#!/usr/bin/env bash

prefect --no-prompt work-pool create local --type process --overwrite

prefect --no-prompt deploy --all --prefect-file load_testing/prefect.yaml
```

## Connection tracker (`track_cnx.py`)
Connection (`load_testing/track_cnx.py:75-79`): `await asyncpg.connect("postgresql://postgres:yourTopSecretPassword@localhost:5432/prefect")`, then `Live(console=console, refresh_per_second=1)` loop with `await asyncio.sleep(1)`.

Polled query (`load_testing/track_cnx.py:82-98`):

```sql
SELECT 
    pid,
    state,
    wait_event_type,
    wait_event,
    query,
    xact_start,
    EXTRACT(EPOCH FROM (now() - state_change)) as state_duration,
    EXTRACT(EPOCH FROM (now() - xact_start)) as transaction_duration
FROM pg_stat_activity 
WHERE datname = 'prefect'
    AND pid != pg_backend_pid()
```

Table columns (`load_testing/track_cnx.py:12-20`): `PID` (cyan), `State` (green), `Duration` (right-justified, formatted `f"{conn['state_duration']:.1f}s"`), `Wait Event` (formatted `f"{conn['wait_event_type']}.{conn['wait_event']}"` or `"-"`), `Query` (`max_width=60`).

| Flag | Condition (`load_testing/track_cnx.py:38-52`) | Summary text |
|---|---|---|
| stuck read | `state == "idle"` and `wait_event == "Client.ClientRead"` and `state_duration > 5` | `PIDs stuck in ClientRead > 5s: ...` |
| long transaction | `"transaction" in state` and `state_duration > 10` | `PIDs in transaction > 10s: ...` |
| blocked | `wait_event.startswith("Lock")` | `PIDs waiting on locks: ...` |

Status line (`load_testing/track_cnx.py:102-112`): `Total: {len(conns)} connections ({total_active} active, {total_idle} idle, {total_waiting} waiting)` where `total_waiting` counts `wait_event_type == "Lock"` or (`wait_event_type == "Client"` and `state != "idle"`); rows sorted by `state_duration` descending (`load_testing/track_cnx.py:25-27`).

**Covers:** `load_testing/README.md`, `load_testing/local-telemetry/README.md`, `load_testing/local-telemetry/docker-compose.yml`, `load_testing/local-telemetry/otelcol-config.yaml`, `load_testing/local-telemetry/prometheus.yml`, `load_testing/local-telemetry/start`, `load_testing/populate-server.sh`, `load_testing/run-server.sh`, `load_testing/track_cnx.py`
