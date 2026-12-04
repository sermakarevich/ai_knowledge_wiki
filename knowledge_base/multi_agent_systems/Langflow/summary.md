# Technical Analysis: langflow-ai/langflow

**Repository:** https://github.com/langflow-ai/langflow
**Version analyzed:** 1.12.5
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Problem space: constructing LLM applications (RAG pipelines, multi-agent orchestration with conversation management and retrieval, tool use) requires wiring models, vector stores, retrievers, memory, APIs, and observability into a runnable, deployable artifact. Hand-coded LangChain graphs are brittle to iterate and expose no uniform serving contract.

How the repo addresses it: Langflow provides a visual flow builder over a typed component graph, with Python source access per component (`src/lfx/src/lfx/components/`), an interactive playground with step control, and serving of every saved flow as REST API endpoints and as an MCP server tool (`src/backend/base/langflow/main.py:1`, `src/backend/base/langflow/api/v1/endpoints.py:1`, `src/backend/base/langflow/api/v1/flows.py:1`). Flows export as JSON for Python use; the Python SDK (`src/sdk/src/langflow_sdk/client.py:1`) and OpenAPI specs (`docs/openapi/generate_openapi.py:1`) make flows callable from any stack. Observability hooks exist for LangSmith/LangFuse and a self-hosted Loki/Alloy/Grafana stack (`deploy/observability/grafana-loki/docker-compose.yml:1`).

Primary user: developer building RAG and multi-agent applications (docs tagline in `docs/docusaurus.config.js:1`: "low-code app builder for RAG and multi-agent AI applications") who alternates between visual composition and code customization.

## 2. High-Level Architecture

```
React 19 + Vite frontend          FastAPI backend (langflow-base)          Core engine (lfx)
src/frontend/src/App.tsx:8  ───► src/backend/base/langflow/main.py:1 ───► src/lfx/src/lfx/graph/
        │                                    │                                      │
        │ HTTP /api/v1 + /build              │ Routes -> Services -> Models         │ Components + execution
        ▼                                    ▼                                      ▼
@xyflow/react v12 canvas         Postgres / SQLite via               Provider bundles
Zustand + React Query            SQLModel + Alembic                   src/bundles/*/src/
        │                        src/backend/base/langflow/alembic/env.py:1          │
        │                                    │                                      │
        └──────────► SDK / MCP / A2A clients ◄──────────────────────────────────────┘
              src/sdk/src/langflow_sdk/client.py:1  MCP via api/utils/mcp/  a2a via api/v1/a2a.py:1
                                     │
                                     ▼
                    Backing services: RabbitMQ broker + Redis results + Celery worker + Flower
                    Traefik v3 proxy + Prometheus/Grafana + Loki/Alloy log stack
                    deploy/docker-compose.yml:1  deploy/prometheus.yml:1
```

Data-flow narrative:

1. Author: user composes nodes/edges on `@xyflow/react ^12.3.6` canvas (`src/frontend/src/App.tsx:8`, `src/frontend/src/CustomEdges/index.tsx:1`); frontend persists Flow JSON via Axios layer `src/frontend/src/controllers/API/` through `UseRequestProcessor` to `POST /api/v1/flows/` (`src/backend/base/langflow/api/v1/flows.py:1`).
2. Build: frontend or SDK `POST /api/v1/build/` triggers graph construction in `src/lfx/src/lfx/graph/` and `src/backend/base/langflow/api/build.py:1`; `DependencyAnalyzer.build_dependency_graph` / `get_execution_order` in `src/langflow-stepflow/src/langflow_stepflow/translation/dependency_analyzer.py:12` orders vertices (Kahn's algorithm, `ValueError` on cycle).
3. Execute: vertices run serially/topologically with tweaks and session inputs; chat path uses `src/backend/base/langflow/api/v1/chat.py:1`, generic run uses `src/backend/base/langflow/api/v1/endpoints.py:1`; streaming uses SSE `performStreamingRequest`, polling via `useGetMessagesPolling`, direct return otherwise.
4. Persist: runs, messages, flows, folders, variables/credentials, and authz shares persist in SQLModel tables managed by Alembic (`src/backend/base/langflow/alembic/env.py:1`, `VERSION_TABLE = "alembic_version"`); background work goes through Celery (`langflow.worker.celery_app`) with `BROKER_URL` (RabbitMQ) and `RESULT_BACKEND` (Redis) from `deploy/.env.example:1`.
5. Serve: the same flow is callable via REST (`/api/v1/run/{flow_id}`, `/api/v1/build/`, `/api/v2/`), MCP (`tool_mode`, `src/backend/base/langflow/api/utils/mcp/`), A2A (`src/backend/base/langflow/api/v1/a2a.py:1`), and SDK `LangflowClient` / `AsyncLangflowClient` (`src/sdk/src/langflow_sdk/__init__.py:1`).
6. Observe: structured JSON logs ship via Alloy to Loki (`deploy/observability/grafana-loki/alloy/config.alloy:1`) into the `Langflow Logs` dashboard (`deploy/observability/grafana-loki/grafana/dashboards/langflow-production-logs.json:1`); metrics scrape only `prometheus:9090` and `flower:5555` (`deploy/prometheus.yml:1`).

Persistent state lives in: relational database (SQLite default `sqlite:///./langflow.db` per `.env.example:259`, Postgres `postgres:15.4` / `postgres:16-trixie` in production per `deploy/docker-compose.yml:86` and `docker_example/docker-compose.yml:22`), `LANGFLOW_CONFIG_DIR` (`/app/langflow`) for logs/file storage/monitor data/secret keys (`docker_example/docker-compose.yml:13`), Redis result backend, RabbitMQ queues, and Loki log volumes. No flow state lives in the frontend; `useFlowStore` (`src/frontend/src/stores/flowStore.ts`) is ephemeral client state backed by React Query server state.

## 3. Flows and Components — The Core Abstraction

Representation: a Flow is a persisted JSON DAG `{nodes, edges, tweaks}` stored as a database row and versioned as starter-project JSON. A Component (node) is a Python class with declared inputs/outputs, `name`, defaults, and ` legacy`/`replacement` migration metadata. Execution resolves the DAG to an ordered vertex list and invokes each component with typed `Data`/`DataFrame`/`Message` values.

Named kinds/types with locations:

- `Component` base class — stable v0 surface in `BUNDLE_API.md:2001`, implemented in `src/lfx/src/lfx/base/` and authored under `src/lfx/src/lfx/components/<category>/` (`docs/agents/COMPONENTS.md`).
- `lfx.io` inputs / `Output` — declared parameter schema (`BUNDLE_API.md:2001`).
- `Data`, `DataFrame`, `Message` — schema types (`BUNDLE_API.md:2001`); file variant `base_file.py` at `src/lfx/src/lfx/base/data/base_file.py:1050`.
- Agent vertex `base/agents/agent.py:443` and events `base/agents/events.py:587`; knowledge-base backends `src/lfx/src/lfx/base/knowledge_bases/backends/opensearch.py:797`, `postgres.py:786`; Composio base `src/lfx/src/lfx/base/composio/composio_base.py:2661`.
- Flow-level artifacts: `Flow`, `FlowCreate`, `FlowUpdate` in `src/sdk/src/langflow_sdk/models.py:1`; `Project`/`ProjectWithFlows`; `RunRequest`/`RunResponse`/`RunOutput`/`StreamChunk`.
- Assistant plane: `AssistantRequest` in `src/backend/base/langflow/agentic/api/schemas.py:30` with `StepType` literal (`generating`, `building_flow`, `validating`, `retrying`, `searching_components`, etc. at `src/backend/base/langflow/agentic/api/schemas.py:1292`).
- Extension manifest: `lfx.compat: ["1"]` with `BUNDLE_API_VERSION = 1` (`BUNDLE_API.md:1986`); bundle registry symbols `load_extension`, `load_extension_bundles`, `BundleRegistry` (`BUNDLE_API.md:2001`).
- Regression areas (operational taxonomy): `flow_editor`, `components`, `mcp`, `api`, `lfx`, `auth`, `database`, `integrations`, `starter_projects` (`regressions/README.md:52`).

Key queries: component discovery and flow-graph loading. Bundle contract check enumerates installed distributions and entry points:

```python
required = {"langflow-base", "lfx", "langflow-sdk"}; missing = sorted(required - names); extensions = sorted(name for name in names if name.startswith("lfx-")); forbidden = sorted({"torch", "torchvision"} & names)
```
(`docker/build_and_push.Dockerfile:118`). Component execution order uses `DependencyAnalyzer.build_dependency_graph(edges)` / `get_execution_order(dependencies)` (`src/langflow-stepflow/src/langflow_stepflow/translation/dependency_analyzer.py:12`).

## 4. LLM / External Service Integration

Providers (each a bundle under `src/bundles/<name>/src/` plus long-tail packs under `src/bundles/lfx-bundles/src/lfx_bundles/` — ~294 packs): `openai`, `azure`, `amazon`, `google`, `ollama`, `groq`, `cohere`, `nvidia`, `vllm`, `ibm` (watsonx), `datastax`, `confluent`, `oracle`, `docling`, `firecrawl`, `valkey`, plus `agentql`, `chroma`, `composio`, `elastic`, `notion`, `tavily`, `youtube` (`src/bundles/lfx-bundles/src/lfx_bundles/agentql/agentql_api.py:1`).

Model calls: required only at flow-run time when the flow contains a model/retriever/tool vertex; booting the server, building the UI, and CRUD on flows require no LLM call. Optional per-flow calls: chat completions/embeddings via the configured provider SDK, vector-store queries (`chroma`, `elastic`, `opensearch.py`, `postgres.py` pgvector), web/file loaders, and third-party tools (`composio_base.py`, Tavily, AgentQL). Assistant plane (`src/backend/base/langflow/agentic/flows/__init__.py:1703`, `build_model_config` in `src/backend/base/langflow/agentic/flows/model_config.py:1944`) calls the configured `provider`/`model_name` from `AssistantRequest`.

Env vars and secret handling:

| Variable | Default | Purpose |
|---|---|---|
| `LANGFLOW_DATABASE_URL` | `sqlite:///./langflow.db` (`.env.example:259`) | app database |
| `LANGFLOW_CACHE_TYPE` / `LANGFLOW_REDIS_*` | `async`/`memory`/`redis` (`.env.example:326`) | cache backend |
| `LANGFLOW_API_KEY_SOURCE` / `LANGFLOW_API_KEY` | `db` / unset (`.env.example:354`) | API-key source |
| `LANGFLOW_SUPERUSER` / `LANGFLOW_SUPERUSER_PASSWORD` | `superuser`/`superuser` in deploy example (`deploy/.env.example:11`) | bootstrap admin |
| `LANGFLOW_AUTO_LOGIN` | `false` (`docker/build_and_push.Dockerfile:225`) | single-user bypass; `true` forced by `scripts/test-api-examples-local.sh:14265` harness |
| `LANGFLOW_SSRF_PROTECTION_ENABLED` / `LANGFLOW_SSRF_ALLOWED_HOSTS` | `false` / unset (`.env.example:407`) | outbound-URL allowlist; CIDR-over-HTTP rejected in 1.12.3 (`regressions/1.12.x.yaml:5`) |
| `LANGFLOW_STORE_ENVIRONMENT_VARIABLES` / `LANGFLOW_REMOVE_API_KEYS` | toggles (`.env.example:288`) | whether Credential variables persist to env |
| `LANGFLOW_MCP_COMPOSER_ENABLED` | `true` (`.env.example:421`) | MCP composer |
| `LANGFLOW_MCP_SESSION_CLEANUP_INTERVAL` / `IDLE_TIMEOUT` / `MAX_SESSIONS_PER_SERVER` | `120`/`400`/`10` (`.env.example:426`) | MCP session tuning |
| `LANGFLOW_DANGEROUSLY_ALLOW_MULTI_WORKER_WITHOUT_SHARED_QUEUE` | unset (`src/backend/base/langflow/__main__.py:655`) | bypass multi-worker guard |
| Provider keys (e.g. `OPENAI_API_KEY`) | unset | consumed as `Credential` variables (`POST /api/v1/variables/`), not as server env |

No hard-coded model endpoint exists; all provider credentials arrive as flow `Credential` variables or bundle extras (e.g. `chroma = ["chromadb>=1.0.0,<2.0.0"]`).

## 5. Flow Build-Run-Deploy — The Main Pipeline

1. Compose and validate — frontend writes Flow JSON; backend `create_flow` in `src/backend/base/langflow/api/v1/flows.py:1` persists it; authz matrix entry `POST|/|create_flow|create|authenticated` enforced by `scripts/ci/check_authz_endpoint_matrix.py:2366` against `authz_endpoint_matrix.json:1180`.
2. Build graph — `POST /api/v1/build/` handled in `src/backend/base/langflow/api/build.py:1` constructs `lfx.graph` vertices from `src/lfx/src/lfx/graph/`; order computed by `DependencyAnalyzer.get_execution_order` in `src/langflow-stepflow/src/langflow_stepflow/translation/dependency_analyzer.py:12`; component index prebuilt by `scripts/build_component_index.py:654` to `src/lfx/src/lfx/_assets/component_index.json`.
3. Run — `run_flow` / webhook in `src/backend/base/langflow/api/v1/endpoints.py:1` and chat in `src/backend/base/langflow/api/v1/chat.py:1` execute vertices with `tweaks`; execution-principal contract (`actor`, `execution_principal`, `dependency_principal`, `tweaks`, `revoke`, `error_policy`) checked by `scripts/ci/check_execution_principal_matrix.py:2672` against `execution_principal_matrix.json:3115`.
4. Stream results — `performStreamingRequest()` (fetch+SSE with `onData`/`onDataBatch`/`onError`, `AbortController`) for build/chat, Axios for the rest; polling fallback `useGetMessagesPolling`; event-delivery matrix covered by `withEventDeliveryModes` (streaming/polling/direct) in `src/frontend/tests/utils/`.
5. Persist and share — flows, messages, and `Credential` variables persist via `session_scope()` (writes) / `session_scope_readonly()` (reads) from `langflow.services.deps` with per-user `user_id` predicates; sharing via `api/v1/authz_shares.py:1` and roles via `api/v1/authz_roles.py:1`.
6. Expose — same flow served as REST (`/api/v1/run/`, `/api/v2/`, OpenAPI via `docs/openapi/generate_openapi.py:1` calling `create_app().openapi()`), MCP tool (`tool_mode`, `api/utils/mcp/config_utils.py:1`, `flow_secrets.py:1`), A2A (`api/v1/a2a.py:1`), deployments (`api/v1/deployments.py:1`), knowledge-base API (`api/v1/knowledge_bases.py:1`); clients use `LangflowClient.list_flows` in `src/sdk/src/langflow_sdk/client.py:1` / `AsyncLangflowClient` in `src/sdk/src/langflow_sdk/_async_client.py:58` and `flow_to_json`/`normalize_flow` in `src/sdk/src/langflow_sdk/serialization.py:1`.

Serve entry: `langflow run` → `__main__.py:569` (`get_number_of_workers`), `build_direct_uvicorn_kwargs` (`src/backend/base/langflow/__main__.py:608`), `ProcessManager` (`src/backend/base/langflow/__main__.py:504`); app factory `create_app` in `src/backend/base/langflow/main.py:1` with lifespan `initialize_services` / `init_mcp_servers` and teardown `teardown_services` / `cleanup_mcp_sessions`.

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `src/backend/base/langflow/main.py` | 1288 | FastAPI factory `create_app`; middleware (CORS, cancel-499, JS MIME, size limit); lifespan startup/teardown |
| `src/backend/base/langflow/__main__.py` | 1332 | CLI launch; `get_number_of_workers`, `use_direct_uvicorn`, `build_direct_uvicorn_kwargs`, `ProcessManager` |
| `src/backend/base/langflow/__init__.py` | 309 | Legacy bridge `_LangflowComponentsAliasFinder` / `_LangflowComponentsAliasLoader`; `langflow.*` → `lfx.*` map |
| `src/backend/base/langflow/api/v1/endpoints.py` | 2096 | Generic run/webhook endpoints; flow execution entry |
| `src/backend/base/langflow/api/v1/flows.py` | 1517 | Flow CRUD (`create_flow`); flow persistence API |
| `src/backend/base/langflow/api/build.py` | 1176 | Build endpoint; graph construction trigger |
| `src/backend/base/langflow/api/v1/chat.py` | 1336 | Chat execution path |
| `src/backend/base/langflow/api/v1/knowledge_bases.py` | 2289 | Knowledge-base CRUD and retrieval API |
| `src/backend/base/langflow/alembic/env.py` | 196 | Migration env; `VERSION_TABLE`, naming convention, PG advisory lock, SQLite busy timeout |
| `src/lfx/src/lfx/base/agents/agent.py` | 443 | Agent vertex base |
| `src/lfx/src/lfx/base/data/base_file.py` | 1050 | File/Data handling base |
| `src/lfx/src/lfx/base/composio/composio_base.py` | 2661 | Composio tool integration base |
| `src/frontend/src/App.tsx` | 8 | React shell; dark store + `RouterProvider` |
| `src/frontend/package.json` | — | Frontend manifest `langflow@1.12.5`, React 19/Vite/xyflow deps |
| `src/bundles/lfx-bundles/pyproject.toml` | — | Metapackage `lfx-bundles@1.1.36`; per-provider extras |
| `src/sdk/src/langflow_sdk/client.py` | 412 | Sync `LangflowClient`; `list_flows`, run helpers |
| `src/langflow-stepflow/src/langflow_stepflow/translation/translator.py` | 463 | `LangflowConverter`; flow-to-stepflow translation |
| `deploy/docker-compose.yml` | — | 10-service production stack (Traefik, backend, db, broker, worker, observability) |
| `docs/openapi/generate_openapi.py` | — | OpenAPI generation via `create_app().openapi()` |
| `.env.example` | 221 | Template for all `LANGFLOW_*` runtime settings |

## 7. Dependencies

Required first (runtime):

| Package | Version constraint | Purpose |
|---|---|---|
| `python` | `>=3.10,<3.15` (`src/bundles/lfx-bundles/pyproject.toml:1`); supported `3.10–3.14` (`AGENTS.md:1740`) | interpreter |
| `lfx` | `>=1.12.4,<2.0.0` (bundle dep); LFX shares `X.Y` with Langflow (`RELEASE.md:3930`) | core engine |
| `langflow-base` | `==<release>` pinned by `update_lf_base_dependency.py` | backend distribution |
| `langflow-sdk` | `==<dev>` synced by `update_lfx_version.py` | SDK distribution |
| `uv` | `>=0.4` (`AGENTS.md:1740`); Docker `UV_VERSION=0.10.4` (`docker/build_and_push.Dockerfile:4`) | package installer/resolver |
| `fastapi` + `uvicorn` | via `langflow-base[complete,postgresql]` (`docker/build_and_push_backend.Dockerfile:119`) | HTTP server; factory `langflow.main:create_app` |
| `sqlmodel` + `alembic` | via base; `SQLModel JSON` portable over `postgresql.JSONB` | ORM + migrations |
| `postgres` | `postgres:15.4` (deploy), `postgres:16-trixie` (example) | production database |
| `rabbitmq` | `rabbitmq:3-management` (`deploy/docker-compose.yml:86`) | Celery broker (`BROKER_URL`) |
| `redis` | `redis:6.2.5` (`deploy/docker-compose.yml:86`) | Celery result backend (`RESULT_BACKEND`) |
| `traefik` | `traefik:v3.0` (`deploy/docker-compose.yml:3`) | edge proxy, Let's Encrypt TLS |
| `node` | `>=20.19.0` (`src/frontend/package.json:1`); Docker `NODE_VERSION=24.21.0`; docs `v22.12 LTS` | frontend build/runtime |
| `react` | `^19.2.1` (`src/frontend/package.json:52`) | UI framework |
| `@xyflow/react` | `^12.3.6` | flow canvas |
| `zustand` | `^4.5.2` | client state |
| `@tanstack/react-query` | `^5.49.2` | server state |
| `zod` | `^3.23.8` | schema validation |
| `chromadb` (bundle extra `chroma`) | `>=1.0.0,<2.0.0` | vector store example |
| `npm` (hardened) | `12.0.2` (`docker/install_hardened_npm.sh:5`) | node package manager in images |

Dev/test/observability (optional for runtime):

| Package | Version constraint | Purpose |
|---|---|---|
| `pytest` + `pytest-xdist` | via dev group; shards `10`, workers `2`, `--dist load` | backend unit tests |
| `playwright` | `1.59.1` (Chromium-only) | E2E suite; `@release` tagged specs |
| `jest` / `ts-jest` / `rtl` | `30.x` / `29.x` / `16.x` | frontend unit tests |
| `biome` | `src/frontend/biome.json` (`.cursor/settings.json:2`) | frontend lint/format |
| `ruff` / `mypy` | pre-commit + `make format_backend` / `make lint` | backend lint/types |
| `docusaurus` | `3.9.2` (`@docusaurus/core 3.9.2`) | docs site |
| `prometheus` / `grafana` / `loki` / `alloy` | `v2.37.9` / `8.2.6` / `3.2.0` / `v1.18.1` | metrics/logs |
| `accessibility-checker-engine` | `4.0.26` (`scripts/a11y/a11y_scan.py:240`) | IBM a11y scans |

## 8. CLI / Usage Surface

Entry points: `langflow run` (console script, `CMD ["langflow", "run"]` in `docker/build_and_push.Dockerfile:240`), `python -m langflow run` (Render/Docker wrappers), `lfx extension ...` authoring CLIs, `uv run langflow run` from source.

| Command | Effect / default |
|---|---|
| `uv pip install langflow -U` | install latest package |
| `uv run langflow run` | serve at `http://127.0.0.1:7860` |
| `make run_cli` | build + run from source (`http://localhost:7860`) |
| `make backend` / `make frontend` | FastAPI on `7860` / Vite dev on `3000` |
| `LFX_DEV=1 make backend` | backend with all component modules; `LFX_DEV=mistral,openai make backend` subset |
| `make build_frontend` | Vite build copied to `src/backend/base/langflow/frontend` |
| `make init` | install backend+frontend + pre-commit hooks |
| `make format_backend` / `make lint` / `make unit_tests` | ruff format / mypy / pytest gates |
| `python -m langflow run --host 0.0.0.0 --port 7860` | Docker standalone (`docker_example/Dockerfile:1`) |
| `python -m langflow run --backend-only` | backend-only image (`docker/build_and_push_backend.Dockerfile:198`) |
| `lfx extension validate\|schema\|init\|dev\|list\|reload` | bundle authoring (`BUNDLE_API.md:2001`) |
| `make api_examples_local [suites=python\|javascript\|curl]` | run docs API examples against local server |
| `docker run -p 7860:7860 langflowai/langflow:latest` | container quickstart at `http://localhost:7860/` |

Env-var table: see Section 4. Core server vars are `LANGFLOW_HOST` (`0.0.0.0` in images), `LANGFLOW_PORT` (`7860`), `LANGFLOW_DATABASE_URL`, `LANGFLOW_CONFIG_DIR` (`/app/langflow`), `LANGFLOW_AUTO_LOGIN`, `LANGFLOW_SUPERUSER_PASSWORD` (required in `docker_example/docker-compose.yml:11`), `LANGFLOW_CACHE_TYPE`, `LANGFLOW_RATE_LIMIT_*`, `LANGFLOW_SSRF_*`, `LANGFLOW_MCP_*`.

Config files: `.env` (copied from `.env.example`, never committed), `deploy/.env` (DOMAIN/STACK_NAME/TRAEFIK_*/DB/RabbitMQ/Redis/Flower/pgAdmin), `render.yaml` (`dockerfilePath: ./docker/render.Dockerfile`, `healthCheckPath: /health_check`, SQLite at `/app/data`), `src/frontend/biome.json`, `docs/docusaurus.config.js` + `sidebars.js`, `codecov.yml` targets (backend 55%, frontend 10%, lfx 60%, patch 40%).

Health probes: `/health`, `/health_check`, `/docs`, `/metrics` (Prometheus), Flower `:5555`, frontend `:80`/`:3000`.

## 9. Extensibility Points

| Extension | Where / how |
|---|---|
| New component | Add class under `src/lfx/src/lfx/components/<category>/`; frozen top-level dirs enforced by `scripts/ci/check_components_frozen.py:2577` vs `frozen_component_dirs.txt`; no `os.environ` writes (`scripts/lint/check_component_env_writes.py:11461`); use `exc_info` logging not interpolated exception text (`scripts/lint/check_logged_exception_text.py:11697`); contract in `docs/agents/COMPONENTS.md` |
| New provider bundle | New dir `src/bundles/<name>/src/` + `tests/`; consolidate extras via `scripts/migrate/consolidate_bundles.py`; plan via `scripts/ci/bundle_release_plan.py:2035`; profiles in `bundle_profiles.json:1884`; sync floor with `sync_bundle_lfx_pin.py:4776` |
| Stable API freeze | `BUNDLE_API.md` v0 (`BUNDLE_API_VERSION = 1`); any in-scope change needs `## Changelog` entry (pre-commit gate `.pre-commit-config.yaml:977`) |
| Backend route/service | Add router under `src/backend/base/langflow/api/v1/`; wire via `load_plugin_routes` in `main.py`; keep `Routes -> Services -> Models` direction (`references/architecture-rule.md`); expose via `get_xxx_service()` + `ServiceFactory`/`ServiceManager`/`ServiceType`; trust check `scripts/migrate/check_router_trust.py` |
| Database model/migration | Edit `services/database/models/`, generate Expand-Contract migration with `scripts/generate_migration.py:9635` (`expand`/`migrate`/`contract`); validate with `migration-validation.yml` on `postgres:16` |
| Frontend node/rendering | Extend `CustomNodes/GenericNode/` + `components/`; state via `useFlowStore` selectors, server data via `controllers/API/queries/{domain}/` hooks; canvas `@xyflow/react` v12 helpers `isCanvasVisible()` / `shouldRenderInspectionPanelField()` |
| Assistant behavior | Edit `src/backend/base/langflow/agentic/flows/` (`flow_builder_assistant`, `translation_flow`), schemas in `agentic/api/schemas.py:30`, gates in `agentic/api/deps.py:18`, sandbox root `LANGFLOW_FS_TOOL_BASE_DIR` in `agentic/helpers/assistant_workspace.py:2211` |
| MCP / A2A tool | Register via `api/utils/mcp/config_utils.py`, secrets via `flow_secrets.py`, session tuning `LANGFLOW_MCP_*`; A2A routes in `api/v1/a2a.py:1` |
| Starter project | Add flow JSON under starter projects; refresh with `scripts/ci/update_starter_projects.py:8561`; bake note keys with `scripts/gp/bake_note_keys.py:9925` |
| Docs page | Follow `.cursor/rules/docs_development.mdc:1` (frontmatter `title`+`slug` only, `Tabs`/`CodeBlock`/`raw-loader` embeds, `static/img/` assets); PR to release branch, verify `npm run build` + `make api_examples_local` |

## 10. Limitations and Gotchas

- **Multi-worker requires shared queue or explicit bypass.** `get_number_of_workers` defaults to `(cpu_count()*2)+1` (`src/backend/base/langflow/__main__.py:569`) but uvicorn workers clamp to 1 on Windows/Darwin (`DIRECT_UVICORN_PLATFORMS`), and multi-worker without shared queue is blocked unless `LANGFLOW_DANGEROUSLY_ALLOW_MULTI_WORKER_WITHOUT_SHARED_QUEUE` is set (`src/backend/base/langflow/__main__.py:655`).
- **Python Code Structured tool was removed as an RCE fix.** `regressions/1.10.x.yaml:6` records `GH-13538` `ship_with_note`: rebuild affected steps with the Python Interpreter (`PythonREPLComponent`) component.
- **Postgres `16` → `16-trixie` collation break on existing volumes.** The example pins `postgres:16-trixie` to avoid glibc 2.36→2.41 mismatch; old Bookworm-initialized volumes log `collation version mismatch` and need one-off `REINDEX DATABASE` + `ALTER DATABASE ... REFRESH COLLATION VERSION` (`docker_example/README.md:73`).
- **Read-only filesystem startup fails before 1.11.2.** `GH-14334` (`regressions/1.11.x.yaml:6`): set `LANGFLOW_CONFIG_DIR` to a writable path such as `/app/langflow` or upgrade.
- **SSRF allowlist rejects CIDR-allowlisted HTTP provider endpoints in 1.12.3rc0.** `GH-15261` (`regressions/1.12.x.yaml:5`): add the endpoint's exact IP to `LANGFLOW_SSRF_ALLOWED_HOSTS`.
- **Flow-path logging and env-write lints are strict.** No `os.environ[k]=v` in components (only `Dotenv` component + `mem0_chat_memory.py` allowlisted) and no `logger.error(f"...{e}")` on the flow path — use `exc_info=e`; violations fail pre-commit.
- **Platform coverage is narrowing.** macOS x86_64 slated for removal by 2.0/Q4 2026 and PyTorch dropped x86_64 wheels after 2.2.2, breaking `macos-latest-large` + Python 3.13 (`docs/...TORCH_MACOS_AMD64_PYTHON313_INVESTIGATION.md`).

## 11. How It Compares to Alternatives

- Flowise: TypeScript node-based LLM builder with chat-focused deployment; Langflow differs by Python-native component SDK (`lfx`), Alembic-managed persistence, and MCP-server exposure of every flow.
- Dify: hosted-plus-open-source agent platform with built-in RAG/ops console; Langflow differs by flow-JSON portability, local-first Docker/Compose deployment, and bundle-level provider packaging (`lfx-bundles`).
- n8n: general workflow automation with LLM nodes; Langflow differs by LLM-first abstractions (`Data`/`Message`, vector-store/KB backends, assistant plane) rather than generic integrations.
- Haystack / LangChain: code-first pipeline libraries; Langflow differs by visual authoring, served REST/MCP/A2A contracts, and SDK-generated OpenAPI instead of hand-wired pipelines.

Positioning: Langflow occupies the visual-flow-builder with code escape hatch and multi-protocol serving (REST + MCP + A2A) segment, trading the generality of automation tools and the control of code frameworks for faster composition-to-deployment of RAG and multi-agent flows.

## Appendix: Selected Code Snippets

1. Production runtime contract (`docker/build_and_push.Dockerfile:225-240`):

```
ENV PATH="/app/.venv/bin:$PATH" \
    HOME=/app/data \
    BASH_ENV="" \
    ENV="" \
    PROMPT_COMMAND="" \
    NPM_CONFIG_CACHE=/app/.npm \
    LANGFLOW_HOST=0.0.0.0 \
    LANGFLOW_PORT=7860
ENV LANGFLOW_AUTO_LOGIN=false
USER user
WORKDIR /app
CMD ["langflow", "run"]
```

2. Legacy import bridge (`src/backend/base/langflow/__init__.py:199-238`):

```python
class _LangflowComponentsAliasLoader(importlib.abc.Loader):
    def create_module(self, spec):
        return importlib.import_module(self.lfx_name)
    def exec_module(self, module):
        return None
```

```python
_BRIDGE_PREFIX = "langflow.components"
_LFX_PREFIX = "lfx.components"
_PACKAGE_OVERRIDES = {
    "knowledge_bases": "files_and_knowledge",
}
```

3. Worker count and platform guard (`src/backend/base/langflow/__main__.py:569-588`):

```python
def get_number_of_workers(workers=None):
    if workers == -1 or workers is None:
        workers = (cpu_count() * 2) + 1
```

```python
DIRECT_UVICORN_PLATFORMS: tuple[str, ...] = ("Windows", "Darwin")
def use_direct_uvicorn(system: str | None = None) -> bool:
    return (system or platform.system()) in DIRECT_UVICORN_PLATFORMS
```

4. Local production run (`deploy/README.md:5` + `deploy/docker-compose.override.yml:3`):

```bash
docker compose pull
docker compose up
```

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
