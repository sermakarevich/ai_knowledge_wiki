[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Api
**In one sentence:** The `api/` backend is the Flask + Celery Python service that owns app/workflow execution, RAG/knowledge, model management, transport controllers, configuration, and async tasks.
## Key points
- The process entrypoint `api/app.py` serves on `HOST = "0.0.0.0"`, `PORT = 5001` via gevent `pywsgi.WSGIServer` with `WebSocketHandler` in `__main__`, and monkey-patches stdlib only in that branch (`api/app.py:32-33`, `api/app.py:75-80`).
- `api/app_factory.py` builds a `DifyApp` from `dify_config.model_dump()`, registers `before_request` license/request-context hooks and `after_request` OpenTelemetry `X-Trace-Id`/`X-Span-Id` injection, and wraps it in `socketio.WSGIApp` (`api/app_factory.py:4-10`, `api/app_factory.py:14-18`, `api/app_factory.py:26-31`).
- Enterprise license gating covers `/console/api/`, `/api/`, `/v1`, `/mcp`, and `/triggers` with distinct session/bearer/retryable errors, leaving `/files`, `/inner/api`, and `/health` ungated (`api/app_factory.py:40-50`, `api/app_factory.py:80-84`).
- `api/clients/agent_backend/` is a thin sync adapter over the public `dify-agent` client/protocol: `AgentBackendRunClient` protocol (`create_run`, `cancel_run`, `cancel_run_and_wait`, `stream_events`, `wait_run`), `DifyAgentBackendRunClient` error normalization, run-event adapter, and deterministic `FakeAgentBackendRunClient` scenarios (`api/clients/agent_backend/client.py:40-68`, `api/clients/agent_backend/factory.py:19-29`, `api/clients/agent_backend/fake_client.py:38-46`).
- Configuration is Pydantic-Settings based (`RedisConfig`, `AgentBackendConfig`, `DeploymentConfig` family) loaded through `configs.dify_config`, with storage via `extensions.ext_storage.storage` and outbound HTTP via the SSRF-safe owner in `core.helper.ssrf_proxy` per the agent guide (`api/configs/middleware/cache/redis_config.py:5-18`, `api/configs/extra/agent_backend_config.py:5-12`, `api/AGENTS.md:14-20`).
- `api/AGENTS.md` declares `api/core/` migration-only (no new files/implementations there), controllers for transport parsing/serialization, services for orchestration, domain policy in its owner, `libs/` business-agnostic, and Pydantic v2 request/response models (`api/AGENTS.md:13-19`).
- Layering is enforced by `api/.importlinter` (`controllers -> services -> core -> libs`, plus machinery/workspace/dataset/repository boundaries) and style by `api/.ruff.toml` (`line-length = 120`, double quotes, bugbear/comprehension/pycodestyle/pyflakes/refurb/isort/naming/pytest-style/simplify/pyupgrade/security rule sets) (`api/.importlinter:1-10`, `api/.ruff.toml:1-12`).

---
## Entrypoint and app factory
`api/app.py` (82 lines) distinguishes `flask db` migrations from normal serving (`api/app.py:37-40`):

```python
HOST = "0.0.0.0"
PORT = 5001
```

```python
if is_db_command():
    from app_factory import create_migrations_app
    app = create_migrations_app()
else:
    from app_factory import create_app
    socketio_app, flask_app = create_app()
```

```python
server = pywsgi.WSGIServer((HOST, PORT), socketio_app, handler_class=WebSocketHandler)
server.serve_forever()
```
(`api/app.py:32-33`, `api/app.py:55-72`, `api/app.py:75-80`)

`api/app_factory.py` (272 lines) defines console/webapp exempt prefixes and license-gated surfaces (`api/app_factory.py:26-35`, `api/app_factory.py:40-50`):

```python
_CONSOLE_EXEMPT_PREFIXES = (
    "/console/api/system-features",
    "/console/api/setup",
    "/console/api/init",
    "/console/api/login",
    "/console/api/features",
    "/console/api/account/profile",
    "/console/api/workspaces/current",
    "/console/api/version",
    "/console/api/activate/check",
)
_WEBAPP_EXEMPT_PREFIXES = ("/api/system-features",)
```

| Surface prefix | Error builder |
|---|---|
| `/console/api/` | `_session_surface_error` (`UnauthorizedAndForceLogout`) (`api/app_factory.py:40-42`) |
| `/api/` | `_session_surface_error` (`api/app_factory.py:43`) |
| `/v1` | `_bearer_surface_error` (`Forbidden("license_required")`) (`api/app_factory.py:44-46`) |
| `/mcp` | `_bearer_surface_error` (`api/app_factory.py:46`) |
| `/triggers` | `_retryable_surface_error` (`ServiceUnavailable("license_required")`) (`api/app_factory.py:47-50`) |

Extension init order is explicit in `initialize_extensions` (`api/app_factory.py:177-231`): `ext_timezone`, `ext_logging`, `ext_warnings`, `ext_import_modules`, `ext_orjson`, `ext_forward_refs`, `ext_compress`, `ext_code_based_extension`, `ext_database`, `ext_app_metrics`, `ext_migrate`, `ext_redis`, `ext_storage`, `ext_key_provider`, `ext_set_secretkey`, `ext_logstore`, `ext_celery`, `ext_login`, `ext_mail`, `ext_hosting_provider`, `ext_sentry`, `ext_proxy_fix`, `ext_blueprints`, `ext_commands`, `ext_fastopenapi`, `ext_otel`, `ext_enterprise_telemetry`, `ext_request_logging`, `ext_session_factory`, `ext_application_services`, `ext_oauth_bearer`. `DifyApp` itself is a thin `Flask` subclass (`api/dify_app.py:11-12`):

```python
class DifyApp(Flask):
    """Flask application type with Dify-specific extension attributes."""
```

Gunicorn/Celery patching owners: `api/gunicorn.conf.py:1-3` imports `psycogreen.gevent` and `grpc.experimental.gevent` early with a no-top-level-imports warning (`api/gunicorn.conf.py:5-11`); `api/celery_entrypoint.py:5-8` calls `grpc_gevent.init_gevent()` and `patch_psycopg()`; `api/celery_healthcheck.py:1-7` documents a lightweight Celery instance that avoids importing `app.py`/Flask extensions.

## Configuration
`api/.env.example` (865 lines, truncated in chunk after `ANALYTICDB_PAS`) sets defaults including (`api/.env.example:37-90`):

| Key | Default |
|---|---|
| `CONSOLE_API_URL` / `SERVICE_API_URL` | `http://localhost:5001` |
| `CONSOLE_WEB_URL` / `APP_WEB_URL` | `http://localhost:3000` |
| `FILES_ACCESS_TIMEOUT` | `300` |
| `ENABLE_COLLABORATION_MODE` / `ENABLE_LEARN_APP` | `true` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` / `REFRESH_TOKEN_EXPIRE_DAYS` | `60` / `30` |
| `REDIS_HOST` / `REDIS_PORT` / `REDIS_DB` | `localhost` / `6379` / `0` |
| `CELERY_BROKER_URL` | `redis://:difyai123456@localhost:${REDIS_PORT}/1` |
| `DB_TYPE` / `DB_HOST` / `DB_PORT` / `DB_DATABASE` | `postgresql` / `localhost` / `5432` / `dify` |
| `STORAGE_TYPE` | `opendal` (`OPENDAL_SCHEME=fs`, `OPENDAL_FS_ROOT=storage`) |
| `VECTOR_STORE` | `weaviate` (`VECTOR_INDEX_NAME_PREFIX=Vector_index`) |

Pydantic-Settings owners (fully visible in chunk): `RedisConfig` with `REDIS_HOST`/`REDIS_PORT`/`REDIS_USERNAME`/`REDIS_PASSWORD` (`api/configs/middleware/cache/redis_config.py:5-25`); `AgentBackendConfig` with `AGENT_SANDBOX_METERING_ENABLED: bool = False` and `AGENT_SANDBOX_METERING_PROJECT_ID: str = ""` (`api/configs/extra/agent_backend_config.py:5-12`); plus per-backend configs under `api/configs/middleware/storage/` (s3, aliyun-oss, azure-blob, baidu-obs, google-storage, huawei-obs, oci, opendal, supabase, tencent-cos, volcengine-tos) and `api/configs/middleware/vdb/` (weaviate, qdrant, milvus, pgvector, elasticsearch, chroma, and others), each a small `BaseSettings` subclass (`api/configs/middleware/storage/opendal_storage_config.py:1-10`, `api/configs/middleware/vdb/weaviate_config.py:1-10` pattern).

## Controllers (transport layer)
`api/controllers/` holds `common/`, `console/`, `web/`, `service_api/`, `openapi/`, `files/`, `inner_api/`, `mcp/`, `trigger/` blueprints (`api/controllers/console/__init__.py:1-12` registers console namespaces via `ExternalApi`). The schema contract in `api/controllers/API_SCHEMA_GUIDE.md:1-13` requires Pydantic `BaseModel` request/query models and `fields.base.ResponseModel` response DTOs, no new Flask-RESTX `fields.*`/`Namespace.model`/`@marshal_with`, and no `@ns.expect` for GET query params. Naming suffixes (`api/controllers/API_SCHEMA_GUIDE.md:36-45`):

| Kind | Suffix | Example |
|---|---|---|
| Request body | `Payload` | `WorkflowRunPayload` |
| Query params | `Query` | `MessageListQuery` |
| Response | `Response` | `WorkflowRunDetailResponse` |
| Wrappers | `ListResponse` / `PaginationResponse` | `WorkflowRunPaginationResponse` |

`/system-features` (Console and Web) shares `SystemFeatureModel` as a minimal unauthenticated bootstrap allowlist, not a general config registry; new fields require named pre-auth consumers on both surfaces, SSR/caching/failure analysis, contract regeneration, and schema regression coverage (`api/controllers/API_SCHEMA_GUIDE.md:15-34`, `api/AGENTS.md:15`).

## Agent-backend client (`api/clients/agent_backend/`)
Package docstring states wire DTOs come from `dify_agent.protocol` and this package holds only API adapters: request building, thin client wrapper, event adaptation, deterministic fakes (`api/clients/agent_backend/__init__.py:1-13`). Exact protocol surface (`api/clients/agent_backend/client.py:40-68`):

```python
def create_run(self, request: CreateRunRequest) -> CreateRunResponse
def cancel_run(self, run_id: str, request: CancelRunRequest | None = None) -> CancelRunResponse
def cancel_run_and_wait(self, run_id: str, request: CancelRunRequest | None = None, *, after: str | None = None) -> RunCancelledEvent
def stream_events(self, run_id: str, *, after: str | None = None, should_stop: Callable[[], bool] | None = None) -> Iterator[RunEvent]
def wait_run(self, run_id: str, *, timeout_seconds: float | None = None) -> RunStatusResponse
```

Error taxonomy (`api/clients/agent_backend/errors.py:41-76`): `AgentBackendError` base; `AgentBackendRequestBuildError` (unmappable product/workflow state); `AgentBackendTransportError`; `AgentBackendHTTPError(status_code, detail)`; `AgentBackendValidationError(detail)`; `AgentBackendStreamError`; `AgentBackendRunFailedError(run_id, detail, error_type, reason, source_event_id)`. Internal events (`api/clients/agent_backend/event_adapter.py:22-34`): `run_started`, `stream_event`, `agent_message_delta`, `deferred_tool_call`, `run_succeeded`, `run_failed`, `run_cancelled`. Factory exact parameters (`api/clients/agent_backend/factory.py:19-29`):

```python
def create_agent_backend_run_client(*, base_url=None, api_token=None, use_fake=False,
    fake_scenario=FakeAgentBackendScenario.SUCCESS,
    stream_read_timeout_seconds=30, stream_max_reconnects=3) -> AgentBackendRunClient
```

Fake scenarios are `success | failed | paused`, where `paused` is a succeeded run carrying a `deferred_tool_call` (`ask_human`) payload (`api/clients/agent_backend/fake_client.py:38-46`, `api/clients/agent_backend/fake_client.py:168-185`).

## Commands (`api/commands/`)
`api/commands/__init__.py:1-10` re-exports CLI groups: `account` (`reset-password`, `reset-email`), `data_migrate`, `data_migration`, `plugin`, `rbac`, `retention`, `storage`, `system`, `vector`. Verbatim example (`api/commands/account.py:14-16`):

```python
@click.command("reset-password", help="Reset the account password.")
@click.option("--email", prompt=True, help="Account email to reset password for")
@click.option("--new-password", prompt=True, help="New password")
```

## Extensions, context, constants, tooling
Fully visible small modules: `RecyclableContextVar` wraps `ContextVar` for gunicorn thread recycling with `increment_thread_recycles()` called in `before_request` (`api/contexts/wrapper.py:11-25`, `api/app_factory.py:17-19`); `language_timezone_mapping` maps e.g. `en-US -> America/New_York`, `zh-Hans -> Asia/Shanghai`, `uk-UA -> Europe/Kyiv` (`api/constants/languages.py:1-14`); `api/.dockerignore:1-10` excludes `.env`, `storage/{generate_files,privkeys,tools,upload_files}`, logs, `.idea/.mypy_cache/.ruff_cache`, `.venv`.

Build/test/lint verbatim (`api/README.md:14-18`, `api/AGENTS.md:7-14`, `api/Dockerfile:1-9`):

```bash
./dev/setup
./dev/start-docker-compose
./dev/start-api
./dev/start-web
./dev/start-worker
```

```bash
make lint
make type-check
make test
make test TARGET_TESTS=./api/tests/<path>
```

```dockerfile
FROM python:3.12-slim-bookworm AS base
WORKDIR /app/api
ENV UV_VERSION=0.8.9
RUN pip install --no-cache-dir uv==${UV_VERSION}
```

Top-level module inventory by section count in this chunk: `tests/` 1641, `core/` 582, `services/` 425, `controllers/` 247, `migrations/` 223, `providers/` 209, `extensions/` 86, `configs/` 75, `repositories/` 74, `tasks/` 68, plus `libs/`, `models/`, `fields/`, `events/`, `schedule/`, `commands/`, `clients/`, `constants/`, `context(s)/`, `machinery/`, `enums/`, and root files (`app.py`, `app_factory.py`, `dify_app.py`, `gunicorn.conf.py`, `celery_entrypoint.py`, `celery_healthcheck.py`, `conftest.py`, `pyproject.toml`).

## Truncation note
959 of 3922 sections carry a `... (truncated, N more characters)` marker, so claims above use only fully visible sections. Truncated sections include: `api/.env.example`, `api/.importlinter`, `api/clients/agent_backend/request_builder.py`, `api/commands/data_migration.py`, `api/commands/plugin.py`, `api/commands/rbac.py`, `api/commands/retention.py`, `api/commands/storage.py`, `api/commands/vector.py`, `api/configs/feature/__init__.py`, `api/configs/feature/hosted_service/__init__.py`, `api/configs/middleware/__init__.py`, `api/configs/remote_settings_sources/apollo/client.py`, `api/controllers/common/fields.py`, `api/controllers/common/schema.py`, most `api/controllers/console/...` (agent, app, datasets, explore, workspace, wraps), `api/controllers/files/appdeploy_files.py`, `api/controllers/service_api/...`, `api/core/agent/...`, `api/core/app/...` (generators, runners, pipelines, entities, task_pipeline), `api/core/rag/...`, `api/core/workflow/...`, `api/extensions/...` (partial), `api/libs/...`, `api/models/...`, `api/repositories/...`, `api/services/...` (majority), `api/tasks/...`, `api/providers/...`, `api/migrations/...`, and most `api/tests/...`. No content beyond the visible excerpt is claimed for these files.

**Covers:** `api/app.py`, `api/app_factory.py`, `api/dify_app.py`, `api/gunicorn.conf.py`, `api/celery_entrypoint.py`, `api/celery_healthcheck.py`, `api/AGENTS.md`, `api/README.md`, `api/Dockerfile`, `api/Dockerfile.dockerignore`, `api/.dockerignore`, `api/.ruff.toml`, `api/.env.example` (visible head), `api/.importlinter` (visible head), `api/clients/agent_backend/`, `api/commands/__init__.py`, `api/commands/account.py`, `api/configs/`, `api/constants/languages.py`, `api/contexts/wrapper.py`, `api/controllers/API_SCHEMA_GUIDE.md`, `api/controllers/console/__init__.py`, `api/extensions/` (init roster)
