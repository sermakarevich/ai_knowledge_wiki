> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Deploy
**In one sentence:** The `deploy/` component is a Docker Compose production stack that wires Traefik, Langflow backend/frontend, Postgres, RabbitMQ, Redis, Celery, Flower, Prometheus/Grafana, and an optional Loki log stack behind environment-driven routing.
## Key points
- Defines a 10-service production stack (`proxy`, `backend`, `db`, `pgadmin`, `result_backend`, `celeryworker`, `flower`, `frontend`, `broker`, `prometheus`, `grafana`) in one compose file (`deploy/docker-compose.yml:1`).
- Routes external traffic through `traefik:v3.0` with Let's Encrypt HTTPS, www-to-non-www redirect, and `DOMAIN`/`STACK_NAME` templated router rules (`deploy/docker-compose.yml:3`).
- Reuses a single backend image definition via YAML anchor `backend: &backend` for `celeryworker` and `flower` with overridden `command` fields (`deploy/docker-compose.yml:69`).
- Splits task execution into RabbitMQ broker (`rabbitmq:3-management`) plus Redis result backend (`redis:6.2.5`) with `BROKER_URL` and `RESULT_BACKEND` from `.env` (`deploy/docker-compose.yml:167`, `deploy/docker-compose.yml:124`).
- Provides a local-dev override that publishes ports directly (`80:80`, `5050:5050`, `127.0.0.1:5555:5555`) and switches Traefik to insecure API plus non-Swarm, non-external network mode (`deploy/docker-compose.override.yml:3`).
- Templates all secrets, hosts, and Traefik labels from `.env` with `DOMAIN`, `STACK_NAME`, `TRAEFIK_*`, database, RabbitMQ, Redis, Flower, and pgAdmin defaults (`deploy/.env.example:1`).
- Ships a standalone observability stack (`Loki 3.2`, `Alloy 1.18`, `Grafana 11.3`) that tails `*.log` JSON logs and provisions a `Langflow Logs` dashboard with PII, traceback, and rate panels (`deploy/observability/grafana-loki/docker-compose.yml:1`, `deploy/observability/grafana-loki/README.md:11`).
- Scrapes only `prometheus:9090` and `flower:5555` for metrics, with Grafana and Prometheus routers exposed via Traefik `PathPrefix` rules (`deploy/prometheus.yml:6`, `deploy/docker-compose.yml:192`).
---
## Production compose stack
Covers `deploy/docker-compose.yml:1`.

The base file declares `services:` with `proxy` as `image: traefik:v3.0` (`deploy/docker-compose.yml:3`):

```yaml
services:
  proxy:
    image: traefik:v3.0
    env_file:
      - .env
    networks:
      - ${TRAEFIK_PUBLIC_NETWORK?Variable not set}
      - default
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock
```

Traefik enables Docker discovery with a stack constraint and disables exposing by default (`deploy/docker-compose.yml:13`):

```yaml
    command:
      - --providers.docker
      - --providers.docker.constraints=Label(`traefik.constraint-label-stack`, `${TRAEFIK_TAG?Variable not set}`)
      - --providers.docker.exposedbydefault=false
      - --accesslog
      - --log
      - --api
```

HTTPS is Let's Encrypt (`le`) with explicit HTTP→HTTPS and www→non-www middlewares templated by `STACK_NAME` and `DOMAIN` (`deploy/docker-compose.yml:38`):

```yaml
        - traefik.http.middlewares.${STACK_NAME?Variable not set}-https-redirect.redirectscheme.scheme=https
        - traefik.http.routers.${STACK_NAME?Variable not set}-proxy-http.rule=Host(`${DOMAIN?Variable not set}`) || Host(`www.${DOMAIN?Variable not set}`)
        - traefik.http.routers.${STACK_NAME?Variable not set}-proxy-https.tls.certresolver=le
        - traefik.http.middlewares.${STACK_NAME?Variable not set}-www-redirect.redirectregex.replacement=https://${DOMAIN?Variable not set}/$${3}
```

Service-to-route map (all via `deploy:` labels):

| Service | Image | Traefik rule | Target port |
|---|---|---|---|
| `backend` | `langflowai/langflow-backend:latest` | `PathPrefix(`/api/v1`) \|\| PathPrefix(`/api/v2`) \|\| PathPrefix(`/docs`) \|\| PathPrefix(`/health`)` (`deploy/docker-compose.yml:83`) | `7860` |
| `frontend` | `langflowai/langflow-frontend:latest` | `PathPrefix(`/`)` (`deploy/docker-compose.yml:164`) | `80` |
| `pgadmin` | `dpage/pgadmin4` | `Host(`pgadmin.${DOMAIN}`)` (`deploy/docker-compose.yml:115`) | `5050` |
| `prometheus` | `prom/prometheus:v2.37.9` | `PathPrefix(`/metrics`)` (`deploy/docker-compose.yml:194`) | `9090` |
| `grafana` | `grafana/grafana:8.2.6` | `PathPrefix(`/grafana`)` (`deploy/docker-compose.yml:209`) | `3000` |

`backend: &backend` is the reusable anchor (`deploy/docker-compose.yml:69`):

```yaml
  backend: &backend
    image: "langflowai/langflow-backend:latest"
    depends_on:
      - db
      - broker
      - result_backend
    env_file:
      - .env
```

`celeryworker` merges it with `<<: *backend` and overrides only the worker command (`deploy/docker-compose.yml:131`):

```yaml
  celeryworker:
    <<: *backend
    command: /bin/sh -c "python -m celery -A langflow.worker.celery_app worker --loglevel=INFO --concurrency=1 -n lf-worker@%h -P eventlet"
```

`flower` likewise merges `<<: *backend` with (`deploy/docker-compose.yml:141`):

```yaml
    command: /bin/sh -c "python -m celery -A langflow.worker.celery_app --broker=${BROKER_URL:?Set a broker URL with your RabbitMQ credentials} flower --port=5555"
    environment:
      - FLOWER_PORT=5555
```

Stateful backing services (`deploy/docker-compose.yml:86`):

```yaml
  db:
    image: postgres:15.4
    volumes:
      - app-db-data:/var/lib/postgresql/data/pgdata
    environment:
      - PGDATA=/var/lib/postgresql/data/pgdata
  result_backend:
    image: redis:6.2.5
  broker:
    image: rabbitmq:3-management
    environment:
      - RABBITMQ_DEFAULT_USER=${RABBITMQ_DEFAULT_USER:?Set a RabbitMQ username}
      - RABBITMQ_DEFAULT_PASS=${RABBITMQ_DEFAULT_PASS:?Set a unique RabbitMQ password}
```

Volumes are `grafana_data`, `app-db-data`, `rabbitmq_data`, `rabbitmq_log`, `pgadmin-data`, and `traefik-public` defaults to `external: false` (`deploy/docker-compose.yml:212`).

## Local development override
Covers `deploy/docker-compose.override.yml:1`.

The override publishes ports on localhost instead of Swarm routing (`deploy/docker-compose.override.yml:3`):

```yaml
services:
  proxy:
    ports:
      - "80:80"
      - "8090:8080"
  pgadmin:
    ports:
      - "5050:5050"
  flower:
    ports:
      - "127.0.0.1:5555:5555"
```

It enables Traefik dashboard insecure mode and disables Swarm (`deploy/docker-compose.override.yml:23`):

```yaml
    command:
      - --providers.docker
      - --providers.docker.constraints=Label(`traefik.constraint-label-stack`, `${TRAEFIK_TAG?Variable not set}`)
      - --providers.docker.exposedbydefault=false
      # Disable Docker Swarm mode for local development
      # - --providers.docker.swarmmode
      - --accesslog
      - --log
      - --api
      - --api.insecure=true
```

Backend, frontend, and celeryworker get simplified local HTTP routers without TLS, e.g. (`deploy/docker-compose.override.yml:37`):

```yaml
  backend:
    labels:
      - traefik.enable=true
      - traefik.constraint-label-stack=${TRAEFIK_TAG?Variable not set}
      - traefik.http.routers.${STACK_NAME?Variable not set}-backend-http.rule=PathPrefix(`/api/v1`) || PathPrefix(`/api/v2`) || PathPrefix(`/docs`) || PathPrefix(`/health`)
```

and the network is forced local (`deploy/docker-compose.override.yml:61`):

```yaml
networks:
  traefik-public:
    # For local dev, don't expect an external Traefik network
    external: false
```

## Environment template
Covers `deploy/.env.example:1`.

All compose interpolation comes from `.env`; copy `.env.example` to `.env` and edit per `deploy/README.md:21`. Key defaults:

| Variable | Default in example | Used for |
|---|---|---|
| `DOMAIN` | `localhost` (`deploy/.env.example:1`) | Traefik `Host()` rules |
| `STACK_NAME` | `langflow-stack` (`deploy/.env.example:2`) | Router/service name prefix |
| `TRAEFIK_PUBLIC_NETWORK` | `traefik-public` (`deploy/.env.example:4`) | Shared proxy network |
| `TRAEFIK_TAG` | `langflow-traefik` (`deploy/.env.example:5`) | Docker constraint label |
| `TRAEFIK_PUBLIC_TAG` | `traefik-public` (`deploy/.env.example:6`) | Public Traefik constraint |
| `LANGFLOW_SUPERUSER` / `LANGFLOW_SUPERUSER_PASSWORD` | `superuser` / `superuser` (`deploy/.env.example:11`) | Initial admin |
| `BACKEND_URL` | `http://backend:7860` (`deploy/.env.example:17`) | Frontend→backend URL |
| `RABBITMQ_DEFAULT_USER` / `RABBITMQ_DEFAULT_PASS` | `langflow` / `langflow` (`deploy/.env.example:22`) | Broker credentials |
| `DB_USER` / `DB_PASSWORD` / `DB_HOST` / `DB_PORT` / `DB_NAME` | `langflow` / `langflow` / `db` / `5432` / `langflow` (`deploy/.env.example:26`) | App DB connection |
| `POSTGRES_USER` / `POSTGRES_PASSWORD` / `POSTGRES_DB` | `langflow` / `langflow` / `langflow` (`deploy/.env.example:33`) | Postgres container |
| `LANGFLOW_REDIS_DB` / `LANGFLOW_REDIS_EXPIRE` | `0` / `3600` (`deploy/.env.example:43`) | Cache expiry |
| `BROKER_URL` | `amqp://${RABBITMQ_DEFAULT_USER}:${RABBITMQ_DEFAULT_PASS}@broker:5672` (`deploy/.env.example:50`) | Celery broker |
| `RESULT_BACKEND` | `redis://result_backend:6379/0` (`deploy/.env.example:51`) | Celery results |
| `PGADMIN_DEFAULT_EMAIL` / `PGADMIN_DEFAULT_PASSWORD` | `admin@admin.com` / `admin` (`deploy/.env.example:56`) | pgAdmin login |

Redis-as-broker is explicitly avoided: `LANGFLOW_REDIS_HOST` and `LANGFLOW_REDIS_PORT` are left unset so Celery uses credentialed RabbitMQ (`deploy/.env.example:41`).

## Observability: Grafana + Loki stack
Covers `deploy/observability/grafana-loki/README.md:1`, `deploy/observability/grafana-loki/docker-compose.yml:1`, `deploy/observability/grafana-loki/alloy/config.alloy:1`.

The reference stack ingests Langflow structured JSON logs into Loki and visualizes them in Grafana, independent of the rest of `deploy/` (`deploy/observability/grafana-loki/README.md:5`):

- `Loki 3.2` on `:3100`, `Alloy 1.18` scraping a log directory, `Grafana 11.3` on `:3000` with Loki datasource and `Langflow Logs` dashboard pre-provisioned (`deploy/observability/grafana-loki/README.md:8`).
- Requires JSON mode plus metadata: `LANGFLOW_LOG_ENV=container`, `LANGFLOW_LOG_FILE=/absolute/path/to/langflow/logs/langflow.log`, `LANGFLOW_SERVICE_NAME=langflow`, `LANGFLOW_VERSION=1.10.0`, `LANGFLOW_ENVIRONMENT=production` (`deploy/observability/grafana-loki/README.md:15`).
- `LANGFLOW_LOG_FILE` must lie inside `LANGFLOW_LOG_DIR` (default `./logs`); otherwise Alloy watches an empty folder (`deploy/observability/grafana-loki/README.md:27`).

Run from that directory (`deploy/observability/grafana-loki/README.md:33`):

```bash
export LANGFLOW_LOG_DIR=/absolute/path/to/langflow/logs
docker compose up -d
```

Alloy tails `/var/log/langflow/*.log` and forwards through `loki.process` → `loki.write` (`deploy/observability/grafana-loki/alloy/config.alloy:7`):

```alloy
local.file_match "langflow" {
  path_targets = [{
      __path__ = "/var/log/langflow/*.log",
      job      = "langflow",
  },]
}
loki.source.file "langflow" {
  targets    = local.file_match.langflow.targets
  forward_to = [loki.process.langflow.receiver]
}
loki.write "default" {
  endpoint {
    url = "http://loki:3100/loki/api/v1/push"
  }
}
```

Only `level`, `service`, `environment`, `version`, `logger` are promoted to Loki labels; high-cardinality `user_id`, `flow_id`, `trace_id` stay in the body for `| json` queries (`deploy/observability/grafana-loki/README.md:81`, `deploy/observability/grafana-loki/alloy/config.alloy:20`).

Compose pins `grafana/loki:3.2.0`, `grafana/alloy:v1.18.1`, `grafana/grafana:11.3.0`, mounts `${LANGFLOW_LOG_DIR:-./logs}:/var/log/langflow:ro`, and gates Alloy/Grafana on `service_healthy` Loki (`deploy/observability/grafana-loki/docker-compose.yml:2`).

Provisioning is file-based (`deploy/observability/grafana-loki/grafana/provisioning/dashboards/dashboards.yml:1`, `deploy/observability/grafana-loki/grafana/provisioning/datasources/loki.yml:1`):

```yaml
datasources:
  - name: Loki
    type: loki
    access: proxy
    url: http://loki:3100
    isDefault: true
```

The `Langflow Logs` dashboard (`uid: langflow-prod-logs`, `refresh: 5s`) includes LogQL panels such as PII leak count, error tracebacks, redaction proof, stdlib routing, and rate breakdowns (`deploy/observability/grafana-loki/grafana/dashboards/langflow-production-logs.json:1`):

| Panel | LogQL |
|---|---|
| PII leak count (must be 0) | `sum(count_over_time({job="langflow"} \|~ "sk-do-not-leak\|hunter2\|Bearer xyz" [$__range]))` |
| Errors with structured tracebacks | `{job="langflow", level=~"error\|critical"} \|= "exception" \| json` |
| Redaction proof | `{job="langflow"} \|~ "\\*\\*\\*"` |
| Stdlib intercept routing | `{job="langflow", logger=~"uvicorn.*\|sqlalchemy.*\|httpx.*\|langchain.*"}` |

The legacy `promtail/config.yml` is retained for reference only; Promtail reached end of life on 2026-03-02 and is not started by compose (`deploy/observability/grafana-loki/promtail/config.yml:1`).

## Metrics scraping
Covers `deploy/prometheus.yml:1`.

Prometheus scrapes every `15s` and targets only itself and Flower (`deploy/prometheus.yml:1`):

```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s
scrape_configs:
  - job_name: prometheus
    static_configs:
      - targets: ["prometheus:9090"]
  - job_name: flower
    static_configs:
      - targets: ["flower:5555"]
```

## Run instructions and ignores
Covers `deploy/README.md:1`, `deploy/.gitignore:1`.

Local run (`deploy/README.md:5`):

```bash
docker compose pull
docker compose up
```

then open `http://localhost:80`; edit `.env` to change ports or other config (`deploy/README.md:19`). `deploy/.gitignore:1` ignores only `pgadmin` data.

**Covers:** `deploy/docker-compose.yml`, `deploy/docker-compose.override.yml`, `deploy/.env.example`, `deploy/README.md`, `deploy/.gitignore`, `deploy/prometheus.yml`, `deploy/observability/grafana-loki/README.md`, `deploy/observability/grafana-loki/docker-compose.yml`, `deploy/observability/grafana-loki/alloy/config.alloy`, `deploy/observability/grafana-loki/grafana/dashboards/langflow-production-logs.json`, `deploy/observability/grafana-loki/grafana/provisioning/dashboards/dashboards.yml`, `deploy/observability/grafana-loki/grafana/provisioning/datasources/loki.yml`, `deploy/observability/grafana-loki/promtail/config.yml`
