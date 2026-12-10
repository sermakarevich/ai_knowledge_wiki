> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docker
**In one sentence:** `docker/` is the Compose-based deployment plane that wires astronAgent core services to middleware, auth, gateways, and two bundled sub-stacks (astronRPA, ragflow) via env files, Compose includes, per-service configs, and gateway/observability plumbing.
## Key points
- `docker/astronAgent/.env.example` is the single central env template (image tag, middleware hosts/ports/credentials, core-service ports, console/OAuth/MinIO/OTLP/Langfuse/token settings) copied to `.env` before deploy (`docker/astronAgent/.env.example:1`, `docker/astronAgent/.env.example:17`, `docker/astronAgent/.env.example:125-135`).
- `docker/astronAgent/docker-compose.yaml` defines infrastructure plus one-shot bootstraps: `internal-credentials-init` (busybox, `network_mode: none`, `restart: "no"`) generates/rotates `WORKFLOW_INTERNAL_API_KEY` and `TENANT_KEY`/`TENANT_SECRET` into named secret volumes, and `minio-credentials-check` enforces bundled-MinIO credential alignment (`docker/astronAgent/docker-compose.yaml:9-42`, `docker/astronAgent/docker-compose.yaml:145-172` per chunk ordering).
- Top-level composition is by `include`: `docker-compose-with-auth.yaml` includes `docker-compose-auth.yml` + `docker-compose.yaml`, and `docker-compose-with-auth-rpa.yaml` additionally includes `astronRPA/docker-compose.yml` with layered `env_file: [.env.with-rpa, .env]` / `[.env, astronRPA/.env]` on one `astron-agent-network` bridge (`docker/astronAgent/docker-compose-with-auth.yaml:9-15`, `docker/astronAgent/docker-compose-with-auth-rpa.yaml:6-29`).
- Per-service runtime defaults live in `docker/astronAgent/config/{agent,aitools,database,knowledge,link,rpa,workflow}/config.env` plus `config/tenant/config.toml` (`SERVICE_PORT`, `SERVICE_NAME/SUB/LOCATION`, MySQL/Redis/Kafka/OTLP blocks), never holding deployed object-storage credentials for workflow (`docker/astronAgent/config/workflow/config.env:9-13`, `docker/astronAgent/config/workflow/config.env:106-115`).
- Public ingress and internal-only boundaries are enforced in `docker/astronAgent/nginx/nginx.conf` (`/_gateway_auth/workflow` internal auth, SSE `proxy_read_timeout 1800s`, `404` for `/workflow/v1/` catch-all, `/console-api/internal/...` and artifact/runtime-config uploads) and checked by `scripts/verify_security_contract.py` against the rendered Compose (`SERVICES`, `FORBIDDEN_INLINE_CREDENTIALS`, `GENERATED_CREDENTIALS`) (`docker/astronAgent/nginx/nginx.conf:80-130`, `docker/astronAgent/scripts/verify_security_contract.py:27-80`).
- Casdoor auth is a MySQL-backed `casbin/casdoor:v2.67.0` service whose `entrypoint.sh` renders `init_data.json` from `init_data.json.template` via `sed` on `${CONSOLE_DOMAIN}` / `${HOST_BASE_ADDRESS}` and then runs `/server --createDatabase=true` (`docker/astronAgent/docker-compose-auth.yml:2-23`, `docker/astronAgent/casdoor/entrypoint.sh:12-25`, `docker/astronAgent/casdoor/conf/app.conf:5-9`).
- `docker/ragflow/` is a vendored RAGFlow deployment (own `.env`, `docker-compose-base.yml` + `docker-compose.yml`/`-macos`/`-gpu*` variants, `entrypoint.sh`, `service_conf.yaml.template`, nginx, `migration.sh`) selected by doc-engine profile (`COMPOSE_PROFILES=${DOC_ENGINE}`) with Elasticsearch/Infinity/OpenSearch alternatives (`docker/ragflow/.env:6-13`, `docker/ragflow/README.md:15-23`, `docker/ragflow/docker-compose-base.yml:3-40`).
- `docker/astronAgent/astronRPA/` is a self-contained RPA plane (own `.env`, `docker-compose.yml`, `volumes/mysql/{schema.sql,my.cnf,init_*.sql}`, `volumes/atlas/{atlas.hcl,schema.hcl}`, OpenResty `volumes/nginx/{default.conf,lua/auth_handler.lua,lua/resty/*}`) exposing only `32742:80` on its gateway and routing `/api/resource|robot|rpa-ai-service|rpa-openapi|rpa-auth|casdoor` to upstreams (`docker/astronAgent/astronRPA/docker-compose.yml:6-80`, `docker/astronAgent/astronRPA/volumes/nginx/default.conf:14-43`).
---
## astronAgent Compose deployment
Central env template (`docker/astronAgent/.env.example:17-84`):
```bash
ASTRON_AGENT_VERSION=latest
POSTGRES_USER=spark
POSTGRES_PASSWORD=spark123
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
MYSQL_ROOT_PASSWORD=root123
MYSQL_HOST=mysql
MYSQL_PORT=3306
REDIS_ADDR=redis:6379
KAFKA_SERVERS=kafka:29092
MINIO_ROOT_USER=minioadmin
MINIO_ROOT_PASSWORD=minioadmin123
EXPOSE_MINIO_PORT=18998
EXPOSE_MINIO_CONSOLE_PORT=18999
OSS_TYPE=s3
OSS_ENDPOINT=http://minio:${EXPOSE_MINIO_PORT}
OSS_BUCKET_NAME=workflow
```
Core-service ports (`docker/astronAgent/.env.example:125-135`):
| Variable | Default | Meaning |
|---|---|---|
| `CASDOOR_PORT` | `8000` | Casdoor auth UI/API |
| `CORE_TENANT_PORT` | `5052` | tenant service |
| `CORE_DATABASE_PORT` | `7990` | database/memory service |
| `CORE_RPA_PORT` | `17198` | RPA shim |
| `CORE_LINK_PORT` | `18888` | tool/link service |
| `CORE_AITOOLS_PORT` | `18668` | AI tools service |
| `CORE_AGENT_PORT` | `17870` | agent service |
| `CORE_KNOWLEDGE_PORT` | `20010` | knowledge service |
| `CORE_WORKFLOW_PORT` | `7880` | workflow service |
| `EXPOSE_NGINX_PORT` | `80` | public gateway |

Bootstrap excerpt (`docker/astronAgent/docker-compose.yaml:9-42`):
```yaml
internal-credentials-init:
  image: busybox:1.35
  container_name: astron-agent-internal-credentials-init
  environment:
    CONFIGURED_WORKFLOW_INTERNAL_API_KEY: "${WORKFLOW_INTERNAL_API_KEY:-}"
    CONFIGURED_TENANT_KEY: "${TENANT_KEY:-}"
    CONFIGURED_TENANT_SECRET: "${TENANT_SECRET:-}"
  network_mode: none
  volumes:
    - workflow_internal_secrets:/secrets/workflow
    - tenant_bootstrap_secrets:/secrets/tenant
  restart: "no"
```
Infrastructure services in the same file use `postgres:14`, `mysql:8.4.6`, `redis:7` with `healthcheck` blocks (`pg_isready`, `mysqladmin ping`, `redis-cli ... ping | grep PONG`), while elasticsearch/kibana/kafka blocks are present but commented out (`docker/astronAgent/docker-compose.yaml:45-160` per chunk ordering).
`.env.with-rpa` only overrides RPA URLs to the local gateway (`docker/astronAgent/.env.with-rpa:1-6`):
```bash
RPA_URL_INTERNAL=http://openresty-nginx
XIAOWU_RPA_TASK_CREATE_URL_INTERNAL=http://openresty-nginx/api/rpa-openapi/workflows/execute-async
XIAOWU_RPA_TASK_QUERY_URL_INTERNAL=http://openresty-nginx/api/rpa-openapi/executions
```
## Per-service config (`config/`)
| File | `SERVICE_PORT` / identity | Notes |
|---|---|---|
| `config/agent/config.env:14-19` | `17870`, `Agent/sag/hf` | link/workflow/knowledge/MCP URLs, `APP_AUTH_HOST`, `UPLOAD_NODE_TRACE=true` |
| `config/aitools/config.env:24-28` | `18668`, `AITools/spl/hf` | aiohttp timeouts, OSS/Kafka, OCR/TTS/image/translation URLs |
| `config/database/config.env:6-10` | `7990`, `MemoryDB/mdb/hf` | `DB_TYPE=postgresql` with PGSQL + MYSQL blocks |
| `config/knowledge/config.env:7-11` | `20010`, `Knowledge/spf/hf` | AIUI/Xinghuo/SparkDesk RAG endpoints |
| `config/link/config.env:6-10` | `18888`, `Link/link/hf` | `PRIVATE_ENDPOINT_ALLOW_LIST=http://core-aitools:18668/aitools/v1/...`, `DEFAULT_APPID=defappid` |
| `config/rpa/config.env:7-11` | `17198`, `RPA/rpa/hf` | `XIAOWU_RPA_TIMEOUT=3000`, task create/query URLs |
| `config/workflow/config.env:6-10` | `7880`, `WorkFlow/spf/hf` | `CODE_EXEC_TYPE=langchain`, `CODE_EXEC_TIMEOUT_SEC=10`, `FILE_POLICY=[{...}]`, `AUDIT_ENABLE=0` |
| `config/tenant/config.toml:1-10` | `port = 5052` | `dbType = "mysql"`, `maxOpenConns = 10`, `logFile = "./logs/app.log"` |
All service configs repeat the same OTLP shape (`OTLP_ENDPOINT`, `OTLP_ENABLE`, `OTLP_METRIC_EXPORT_INTERVAL_MILLIS=3000`, `OTLP_TRACE_MAX_QUEUE_SIZE=2048`) (`docker/astronAgent/config/agent/config.env:41-75`, `docker/astronAgent/config/workflow/config.env:60-103`).
## Auth, gateway, observability
Casdoor (`docker/astronAgent/docker-compose-auth.yml:2-23`, `docker/astronAgent/casdoor/conf/app.conf:1-9`):
```yaml
casdoor:
  image: casbin/casdoor:v2.67.0
  ports: ["${CASDOOR_PORT:-8000}:8000"]
  volumes: ["./casdoor/conf:/conf-templates:ro", "./casdoor/entrypoint.sh:/entrypoint.sh:ro"]
  entrypoint: ["/bin/sh", "/entrypoint.sh"]
```
```ini
appname = casdoor
httpport = 8000
driverName = mysql
dataSourceName = root:root123@tcp(casdoor-mysql:3306)/
initDataFile = "/conf/init_data.json"
```
Entrypoint (`docker/astronAgent/casdoor/entrypoint.sh:12-25`):
```sh
cp /conf-templates/app.conf /conf/app.conf
sed -e "s|\${CONSOLE_DOMAIN}|${CONSOLE_DOMAIN}|g" \
    -e "s|\${HOST_BASE_ADDRESS}|${HOST_BASE_ADDRESS}|g" \
    /conf-templates/init_data.json.template > /conf/init_data.json
exec /server --createDatabase=true
```
Nginx public gateway (`docker/astronAgent/nginx/nginx.conf:80-130`): `location = /_gateway_auth/workflow` (internal, `proxy_pass http://console-hub:8080/internal/gateway/auth/workflow`), SSE `location = /workflow/v1/chat/completions` and `= /workflow/v1/resume` with `auth_request`, `proxy_buffering off`, `proxy_read_timeout 1800s`; hard `return 404` for `^~ /workflow/v1/`, `/console-api/internal/gateway/auth/workflow`, `/console-api/workflow/artifacts/internal-upload`, `/console-api/skill-sandbox/internal-runtime-config`; `/console-api/` to `console-hub:8080`, `/` to `console-frontend:1881`, `client_max_body_size 20m`.
Logstash (`docker/astronAgent/logstash/pipeline/logstash.conf:1-36`): two `kafka { bootstrap_servers => ["kafka:29092"] }` inputs (`agent-builder-trace`, `spark-agent-builder`) with `codec => json`, mutate-remove `tags`, elasticsearch output to `http://elasticsearch:9200`, index `spark-agent-builder-%{+YYYY.MM}`.
Contract gate (`docker/astronAgent/scripts/verify_security_contract.py:27-80`):
```python
SERVICES = ("console-hub", "core-agent", "core-workflow")
INTERNAL_CREDENTIAL_CONSUMERS = ("core-tenant", "core-agent", "core-workflow", "console-hub")
FORBIDDEN_INLINE_CREDENTIALS = {"core-agent": ("APP_AUTH_API_KEY", "APP_AUTH_SECRET", "WORKFLOW_INTERNAL_API_KEY"), ...}
```
It renders Compose via `docker compose config --format json`, checks named secret volumes are independent, `network_mode == "none"` / `restart == "no"` on the init container, safe-token shapes (workflow key 32-128, tenant key/secret distinct 32-50), and `*_FILE` mounts.
## astronRPA sub-stack
Own env (`docker/astronAgent/astronRPA/.env:24-59`): `RPASERVER_DATABASE_*` (`rpa-mysql:3306/rpa`), `RPASERVER_REDIS_*` (`rpa-redis:6379`), `RPASERVER_MINIO_*` (`http://rpa-minio:9000`, bucket `rpa-resource`), Casdoor client (`example-org`/`example-app`). Compose (`docker/astronAgent/astronRPA/docker-compose.yml:6-80`) runs `rpa-mysql` (`mysql:8.4.6` + `volumes/mysql/*.sql` init + healthcheck), `rpa-atlas` (`arigaio/atlas:latest`, `schema apply`), `rpa-redis` (bitnami), `rpa-minio`, `openresty-nginx` (`32742:80`, healthcheck `wget ... /health`), and `ai/resource/robot/openapi/rpa-auth` services on `astron-agent-network`. DB bootstrap: `volumes/mysql/my.cnf:1-8` pins `utf8mb4`/`utf8mb4_general_ci`; `volumes/mysql/schema.sql:9-15` creates `casdoor` and `rpa` databases then `agent_table`, `alarm_rule`, `app_market*`, etc.; `volumes/atlas/atlas.hcl:1-8` points at local `mysql://root:rpa123456@localhost:3306/rpa`; `volumes/atlas/schema.hcl` declares `agent_table`, `alarm_rule`, `app_application`, `app_market*` tables. Gateway (`docker/astronAgent/astronRPA/volumes/nginx/default.conf:14-43`): upstreams `resource-service:8030`, `robot-service:8040`, `ai-service:8010`, `openapi-service:8020`, `rpa-auth:10251`, `casdoor:8000`; `access_by_lua_file lua/auth_handler.lua` on resource/AI/openapi paths, MCP location `~ ^/api/rpa-openapi/mcp/?$` via `?key=`, WebSocket at `/api/rpa-openapi/ws`, `/health` returns `healthy`. Auth handler (`docker/astronAgent/astronRPA/volumes/nginx/lua/auth_handler.lua:15-90`) tries `Authorization: Bearer`, `Token` header, `SESSION`/`JSESSIONID` cookies, then `?key=`, calls `http://robot-service:8040/api/robot/user/info`, requires `code == "000000"`/`200`, and sets `user_id` / `user-info` headers; `resty/http*.lua` are vendored OpenResty HTTP client libs (`_VERSION = '0.17.2'`).
## ragflow vendored stack
Env (`docker/ragflow/.env:6-62`): `DOC_ENGINE=${DOC_ENGINE:-elasticsearch}` + `COMPOSE_PROFILES=${DOC_ENGINE}`, `STACK_VERSION=8.11.3`, `ES_HOST=es01`/`ES_PORT=1200`, `MYSQL_HOST=mysql`/`MYSQL_PORT=5455`, `MINIO_HOST=minio`/`MINIO_PORT=9000`, `REDIS_HOST=redis`/`REDIS_PORT=6379`, `SVR_HTTP_PORT=9380`, `RAGFLOW_IMAGE=infiniflow/ragflow:v0.20.5-slim` (full image adds `BAAI/bge-large-zh-v1.5`, `maidalun1020/bce-embedding-base_v1`). Base compose (`docker/ragflow/docker-compose-base.yml:3-120`): profile-gated `es01` (elasticsearch), `opensearch01`, `infinity` (`infiniflow/infinity:v0.6.0-dev5` + `infinity_conf.toml`), `sandbox-executor-manager`, plus always-on `mysql:8.0.39`, `minio`, `valkey/valkey:8`, all with loopback-only published ports and healthchecks. Top composes (`docker/ragflow/docker-compose.yml:1-50`, `docker-compose-macos.yml`, `docker-compose-gpu.yml`, `docker-compose-CN-oc9.yml`) `include: ./docker-compose-base.yml` and add `ragflow-server` (`${SVR_HTTP_PORT}:9380`, `80/443`, `5678/5679`, `9382` MCP) with nginx mounts and `extra_hosts: host.docker.internal:host-gateway`. Entrypoint (`docker/ragflow/entrypoint.sh:25-58`): flags `--disable-webserver/--disable-taskexecutor/--enable-mcpserver/--workers/--consumer-no-beg/--consumer-no-end/--host-id`, renders `service_conf.yaml` from template via `eval "echo \"$line\""`, starts `nginx`, `api/ragflow_server.py`, `rag/svr/task_executor.py` workers, optional MCP server. `service_conf.yaml.template:1-30` maps `${MYSQL_*}`, `${MINIO_*}`, `${ES_HOST}`, `${REDIS_*}` into `ragflow/mysql/minio/es/os/infinity/redis` blocks; `nginx/nginx.conf:29-34` sets `client_max_body_size 1024M` and includes `ragflow.conf` (HTTP `listen 80`, `/v1|api` to `ragflow:9380`, SPA fallback); `migration.sh:6-24` backs up/restores `docker_mysql_data/docker_minio_data/docker_redis_data/docker_esdata01` to `*_backup.tar.gz`.
## Truncation note
The chunk truncates 11 files (contents beyond the visible prefix were not used): `docker/astronAgent/.env.example` (+1290 chars), `docker/astronAgent/astronRPA/docker-compose.yml` (+7858), `volumes/atlas/schema.hcl` (+119595), `volumes/mysql/init_sample_template_data.sql` (+141471), `volumes/mysql/schema.sql` (+71695), `volumes/nginx/lua/resty/http.lua` (+21331), `volumes/nginx/lua/resty/http_connect.lua` (+496), `casdoor/conf/init_data.json` (+165318), `casdoor/conf/init_data.json.template` (+165484), `docker/astronAgent/docker-compose.yaml` (+30594), `scripts/verify_security_contract.py` (+33313). No claims are made about the cut tails.
**Covers:** `docker/astronAgent/.env.example`; `docker/astronAgent/.env.with-rpa`; `docker/astronAgent/docker-compose.yaml`; `docker/astronAgent/docker-compose-auth.yml`; `docker/astronAgent/docker-compose-with-auth.yaml`; `docker/astronAgent/docker-compose-with-auth-rpa.yaml`; `docker/astronAgent/config/agent|aitools|database|knowledge|link|rpa|workflow/config.env` + `config/tenant/config.toml`; `docker/astronAgent/casdoor/conf/app.conf` + `conf/init_data.json(.template)` + `entrypoint.sh`; `docker/astronAgent/nginx/nginx.conf`; `docker/astronAgent/logstash/pipeline/logstash.conf`; `docker/astronAgent/scripts/verify_security_contract.py`; `docker/astronAgent/astronRPA/.env` + `docker-compose.yml` + `volumes/{atlas,mysql,nginx}`; `docker/ragflow/.env` + `README.md` + `docker-compose*.yml` + `entrypoint.sh` + `launch_backend_service.sh` + `migration.sh` + `infinity_conf.toml` + `init.sql` + `nginx/*` + `service_conf.yaml.template`
