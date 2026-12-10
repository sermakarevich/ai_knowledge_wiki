# Technical Analysis: langgenius/dify

**Repository:** https://github.com/langgenius/dify
**Version analyzed:** 1.17.1
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: teams need to ship LLM applications (chat, completion, workflow, knowledge-grounded QA, tool-using agents) from prototype to production without assembling separate orchestration, retrieval, model-routing, observability, and deployment layers. The gap is operational: prompt iteration, multi-model support, RAG ingestion/retrieval, agent sandboxing, evaluation, and hosting are otherwise disjoint systems.

How the repo addresses it: Dify is a monorepo platform with a Flask backend (`api/`), Next.js console/share frontend (`web/`), standalone agent-run server (`dify-agent/`), Go sandbox runtime (`dify-agent-runtime/`), Docker Compose self-hosting (`docker/`), typed contract layer (`packages/contracts`), SDKs (`sdks/`), CLI (`cli/`), and E2E suite (`e2e/`) (`README.md:70`, `AGENTS.md:386`). Seven product surfaces are exposed: visual Workflow builder, multi-provider model support, Prompt IDE, RAG pipeline (PDF/PPT extraction to retrieval), sandboxed Agents (Marketplace/MCP/custom APIs), LLMOps (logs, annotations, Grafana over Postgres), and Backend-as-a-Service APIs (`README.md:106-126`).

Primary user: application builder/operator (workspace admin or developer) who creates apps, datasets, models, and agents in the console and serves them via Service API, Web-app, or `difyctl`.

## 2. High-Level Architecture

```
                ┌──────────── web/ (Next.js, :3000) ────────────┐
                │ console (commonLayout) │ share (shareLayout)   │
                └─────────────── │ Console oRPC / Public REST ───┘
                                ▼
                   nginx (:80) ─► api:5001 (Flask+DifyApp)
                                │  ├── /console/api, /api, /v1, /mcp, /triggers (licensed)
                                │  └── /files, /inner/api, /health (ungated)
                                ▼
   ┌──────────────┬──────────────┼──────────────┬──────────────┐
   │ Celery       │ dify-agent   │ sandbox      │ plugin       │ vector DBs
   │ worker+beat  │ :5050        │ shellctl     │ daemon :5002 │ (weaviate default)
   │ (dataset,    │ (FastAPI,    │ :5004        │              │ + pgvector,qdrant,
   │  workflow,  │  RunScheduler │ (tmux+       │              │  milvus,etc.)
   │  pipeline…) │  +Redis store)│ Landlock)    │              │
   └────── │ ─────┴────── │ ─────┴────── │ ──────┴────── │ ──────┘
           ▼              ▼              ▼               ▼
     Postgres+Redis  Redis streams  SQLite jobs.db  object storage
     (product DB,     (run records,  +Home snapshots (opendal fs/s3/…)
      broker/cache)   replay cursors)
           │              │              │               │
           └──────────────┴──────► model providers (plugin LLM) ─►
                            outbound via SSRF Squid proxy (:3128)
```

Data-flow narrative:

1. Ingress: browser/CLI/SDK hits nginx (`docker/nginx/conf.d/default.conf.template:4219-4294`), which routes `/console/api,/api,/v1,/openapi,/files,/mcp,/triggers` to `api:5001`, `/socket.io/` to `api_websocket:5001`, `/e/` to `plugin_daemon:5002`, and `/` plus `/explore` to `web:3000`.
2. Transport: `api/app_factory.py:40-50` gates `/console/api/,/api/,/v1,/mcp,/triggers` by enterprise license with distinct session/bearer/retryable errors; controllers parse with Pydantic `Payload/Query` and serialize with `Response` DTOs (`api/controllers/API_SCHEMA_GUIDE.md:36-45`); web console uses generated oRPC `consoleQuery/consoleClient` over `consoleRouterContract` (`web/service/console/browser.ts:1-31`).
3. Orchestration: services own business logic; workflow/app execution fans out to Celery queues (`dataset,dataset_summary,workflow,…,schedule_poller,schedule_executor,…,retention` in `dev/start-worker:307-326`) with CLOUD vs COMMUNITY queue-set selection in `dev/start-worker:388-398`; agent steps delegate to the agent backend via `AgentBackendRunClient` (`api/clients/agent_backend/client.py:40-68`).
4. Agent execution: `dify-agent` FastAPI server (`uvicorn dify_agent.server.app:app --host 0.0.0.0 --port 5050` in `dify-agent/Dockerfile:70`) normalizes `RunComposition{layers[]}` into Agenton graph config, persists runs in `RedisRunStore`, and executes them in background `asyncio` tasks so disconnects do not cancel runs (`dify-agent/src/dify_agent/server/app.py:48`, `dify-agent/src/dify_agent/server/app.py:118`); shell work is leased to one of `local|enterprise|e2b|openshell` backends (`dify-agent/src/dify_agent/runtime_backend/profile.py:39`).
5. Tool/shell isolation: shell jobs run as `shellctl-runner <job_dir> <job_id> <cwd> [pty|stdio]` inside tmux (`dify-agent-runtime/cmd/runner/main.go:1286`) behind bearer-auth HTTP (`dify-agent-runtime/internal/server/api.go:6640`), Landlock RW to `$HOME`+`cwd` and RO+exec to `/usr,/bin,/sbin,/lib,/lib64,/etc,/proc,/opt/dify-agent-tools,…` (`dify-agent-runtime/README.md:236`), with SSE/text deltas streamed back and folded to `{status,text,outputs?,message_id?,conversation_id?,error?,hints}` (`cli/README.md:101`).
6. Observation: LLMOps logs land in Postgres (Grafana dashboard documented in `docs/ADVANCED_SETUP.md:9`); out-of-box traces go to Opik, Langfuse, Arize Phoenix (`README.md:70`).

Persistent state lives in: Postgres (`dify` DB, `DB_HOST=db_postgres` in `docker/.env.example:82-87`), Redis (`CELERY_BROKER_URL=redis://…` in `docker/.env.example:106-134`; run records/streams under `DIFY_AGENT_REDIS_URL` default `redis://localhost:6379/0` in `dify-agent/.example.env:13`), vector stores (default `VECTOR_STORE=weaviate`, `WEAVIATE_ENDPOINT=http://weaviate:8080` in `docker/.env.example:167-172`), object storage (`STORAGE_TYPE=opendal`, `OPENDAL_SCHEME=fs` in `docker/.env.example:167-172`; mount `./volumes/app/storage:/app/api/storage` in `docker/docker-compose-template.yaml:1577-1623`), SQLite `shellctl.db` for sandbox jobs (`dify-agent-runtime/internal/server/db.go:7486`), and Redis Streams cursors plus `seed-report/`, catalog cache, and `tokens.yml`/OS keychain for CLI auth.

## 3. The App, Workflow Graph, and Agent Run Composition

Representation: the product unit is an App (modes `workflow`, `advanced-chat`, chat, chatbot, completion, text-generator) whose behavior is a workflow graph (Start→LLM→End in `scripts/stress-test/setup/dsl/workflow_llm.yml:2493`) plus referenced tool providers (custom API, workflow, MCP; built-in/plugin tools recorded as dependencies only in `docs/cross-env-app-migration/README.md:14-20`). Agent behavior is a server-submitted run composition, not code in the API process.

Named kinds/types with file:line:

- `RunComposition{schema_version, layers}` and `RunLayerSpec{name,type,deps,metadata,config}` (`dify-agent/src/dify_agent/protocol/schemas.py:88`, `dify-agent/src/dify_agent/protocol/schemas.py:107`, `dify-agent/src/dify_agent/protocol/schemas.py:173`); reserved names `llm`, `history`, `output` (`dify-agent/src/dify_agent/protocol/schemas.py:51`).
- `CreateRunRequest{composition, idempotency_key, metadata, session_snapshot, deferred_tool_results, on_exit}` (`dify-agent/src/dify_agent/protocol/schemas.py:122`); no top-level `execution_context` — tenant/user/run ids travel in a `dify.execution_context` layer entry.
- `RunStatus = Literal["running","succeeded","failed","cancelled"]`; events `run_started|pydantic_ai_event|run_succeeded|run_failed|run_cancelled` (`dify-agent/src/dify_agent/protocol/schemas.py:54`).
- Layer type ids: `plain.prompt` (name `prompt`), `dify.execution_context`, `dify.plugin.llm` (name `llm`), `dify.plugin.tools`, `pydantic_ai.history` (name `history`), `dify.output` (name `output`, tool `final_output`), `dify.ask_human` (default tool `ask_human`), `dify.shell` + `dify.runtime` (binding ref only) (`docs/dify-agent/user-manual/prompt-layer/index.md:5` through `docs/dify-agent/concepts/runtime-resources/index.md:92`).
- API-side adapter: `AgentBackendRunClient` protocol (`create_run`, `cancel_run`, `cancel_run_and_wait`, `stream_events`, `wait_run`) (`api/clients/agent_backend/client.py:40-68`); factory `create_agent_backend_run_client(*, base_url, api_token, use_fake, fake_scenario, stream_read_timeout_seconds, stream_max_reconnects)` (`api/clients/agent_backend/factory.py:19-29`); fake scenarios `success|failed|paused` (`api/clients/agent_backend/fake_client.py:38-46`).
- Transport DTO suffixes: Request body `Payload` (e.g. `WorkflowRunPayload`), query `Query` (e.g. `MessageListQuery`), response `Response`/`ListResponse`/`PaginationResponse` (`api/controllers/API_SCHEMA_GUIDE.md:36-45`).
- Exit intents `suspend` (keep state, snapshot resumable) vs `delete` (close, snapshot not resumable) via `LayerExitSignals{default, layers}` (`docs/dify-agent/concepts/run-lifecycle/index.md:164`, `docs/dify-agent/concepts/run-lifecycle/index.md:79`).

Key queries (verbatim snippets):

```python
def create_run(self, request: CreateRunRequest) -> CreateRunResponse
def cancel_run(self, run_id: str, request: CancelRunRequest | None = None) -> CancelRunResponse
def cancel_run_and_wait(self, run_id: str, request: CancelRunRequest | None = None, *, after: str | None = None) -> RunCancelledEvent
def stream_events(self, run_id: str, *, after: str | None = None, should_stop: Callable[[], bool] | None = None) -> Iterator[RunEvent]
def wait_run(self, run_id: str, *, timeout_seconds: float | None = None) -> RunStatusResponse
```
(`api/clients/agent_backend/client.py:40-68`)

```python
DIFY_AGENT_MODEL_LAYER_ID: Final[str] = "llm"
DIFY_AGENT_HISTORY_LAYER_ID: Final[str] = "history"
DIFY_AGENT_OUTPUT_LAYER_ID: Final[str] = "output"
```
(`dify-agent/src/dify_agent/protocol/schemas.py:51`)

```python
composition = RunComposition(layers=[
    RunLayerSpec(name="prompt", type="plain.prompt", config=PromptLayerConfig(...)),
    RunLayerSpec(name="execution_context", type="dify.execution_context", config=DifyExecutionContextLayerConfig(...)),
    RunLayerSpec(name="llm", type="dify.plugin.llm",
                 deps={"execution_context": "execution_context"},
                 config=DifyPluginLLMLayerConfig(plugin_id="langgenius/openai", ...)),
])
```
(`docs/dify-agent/user-manual/plugin-llm-layer/index.md:114`)

## 4. LLM / External Service Integration

Providers: comprehensive model support covering hundreds of proprietary/open-source LLMs via dozens of inference providers and self-hosted solutions, including GPT, Mistral, Llama3, and any OpenAI API-compatible model (`README.md:109-110`). Concretely, LLM invocation goes through plugin LLM layers (e.g. `plugin_id="langgenius/openai"`, `model_provider`, `model`, `model_settings`, `context_window_tokens` in `docs/dify-agent/user-manual/plugin-llm-layer/index.md:15`); E2E defaults pin `openai/gpt-5-nano` (stable) and `openai/gpt-5.5` (agent-decision) (`e2e/.env.example:12`); stress fixture uses `gpt-4o` via `langgenius/openai/openai` (`scripts/stress-test/setup/dsl/workflow_llm.yml:2493`); Node SDK defaults to `https://api.dify.ai/v1` (`sdks/nodejs-client/src/types/common.ts:4852-4857`).

Required calls: Postgres, Redis (cache, Celery broker `redis://:difyai123456@redis:6379/1` in `docker/.env.example:106-134`, event bus), object storage (opendal default), plugin daemon (`PLUGIN_DAEMON_URL=http://plugin_daemon:5002` in `docker/.env.example:231-242`), agent backend (`AGENT_BACKEND_BASE_URL=http://agent_backend:5050` in `docker/.env.example:263-280`), sandbox (`CODE_EXECUTION_ENDPOINT=http://sandbox:8194` in `docker/.env.example:192-226`).

Optional calls: vector stores selected by `VECTOR_STORE` (`milvus`, `weaviate`, `opensearch` in `docker/README.md:329-337`; themed templates for chroma, couchbase, elasticsearch, milvus, qdrant, pgvector, and others in `docker/envs/vectorstores/`); E2B/OpenShell sandboxes (`DIFY_AGENT_RUNTIME_BACKEND=local|enterprise|e2b|openshell`); observability (Opik, Langfuse, Arize Phoenix in `README.md:70`); marketplace (`NEXT_PUBLIC_MARKETPLACE_API_PREFIX=https://marketplace.dify.ai/api/v1` in `web/.env.example:40-42`); mail, SSO/RBAC (Enterprise), certbot TLS.

Env vars (selected):

| Var | Required? | Purpose / default |
|---|---|---|
| `CONSOLE_API_URL` / `SERVICE_API_URL` | required (compose) | `http://localhost:5001` (`api/.env.example:37-90`) |
| `DB_TYPE` / `DB_HOST` / `DB_PORT` / `DB_DATABASE` | required | `postgresql/localhost/5432/dify` |
| `REDIS_HOST` / `REDIS_PORT` / `CELERY_BROKER_URL` | required | `localhost/6379/redis://…/1` |
| `STORAGE_TYPE` / `OPENDAL_SCHEME` | required | `opendal/fs` |
| `VECTOR_STORE` / `WEAVIATE_ENDPOINT` | required (default weaviate) | `weaviate/http://weaviate:8080` |
| `PLUGIN_DAEMON_URL` / `PLUGIN_DAEMON_KEY` / `PLUGIN_DIFY_INNER_API_KEY` | required | daemon transport + inner API auth |
| `AGENT_BACKEND_BASE_URL` / `DIFY_AGENT_API_TOKEN` / `DIFY_AGENT_RUNTIME_BACKEND` | required when agents used | `http://agent_backend:5050/dev-token/local` (`docker/.env.example:263-280`) |
| `DIFY_AGENT_REDIS_URL` / `DIFY_AGENT_REDIS_PREFIX` / `DIFY_AGENT_RUN_TIMEOUT_SECONDS` | required (agent server) | `redis://localhost:6379/0/dify-agent/3600` (`dify-agent/.example.env:13`) |
| `DIFY_AGENT_PLUGIN_DAEMON_URL` / `DIFY_AGENT_INNER_API_URL` + keys | required (agent server) | `http://localhost:5002/http://localhost:5001` |
| `DIFY_AGENT_E2B_TEMPLATE` / `DIFY_AGENT_OPENSHELL_*` | optional | `difys-default-team/dify-agent-local-sandbox` / gateway config |
| `SECRET_KEY` / `INIT_PASSWORD` | required (first boot) | empty by default; must be set |
| `SANDBOX_API_KEY` / `SANDBOX_HTTP_PROXY` / `SSRF_PROXY_ALLOW_PRIVATE_IPS` | required/optional | `dify-sandbox/http://ssrf_proxy:3128/empty` |
| `E2E_MODEL_PROVIDER_CREDENTIALS_JSON` | optional (E2E/seed only) | `'{"openai_api_key":"replace-with-real-key"}'` (`e2e/.env.example:12`) |
| `DIFY_SERVER` / `DIFY_TOKEN` / `DIFY_WORKSPACE_ID` | optional (CLI bypass) | skip interactive login (`cli/README.md:91-96`) |

The repo calls no LLM directly from its own code paths outside plugin/model-provider invocations; all model I/O is delegated to configured providers through the plugin daemon and agent LLM layers, with credentials resolved server-side and never taken from the run request (`docs/dify-agent/user-manual/plugin-llm-layer/index.md:137`).

## 5. The Workflow-Run-to-Agent-Run Pipeline

1. Configure and boot: `dev/setup:13-28` copies `api/.env.example→api/.env`, `web/.env.example→web/.env.local`, `docker/envs/middleware.env.example→docker/middleware.env`, then `uv sync --group dev` and `pnpm install`; `dev/start-docker-compose:8-9` runs `docker compose --env-file middleware.env -f docker-compose.middleware.yaml -p dify up -d`; `dev/start-api:8-12` runs `uv run flask db upgrade` then `uv run dotenv -f .env run --no-override -- python -m app`.
2. Serve API: `api/app.py:32-33` sets `HOST="0.0.0.0"`, `PORT=5001`; `api/app.py:55-72` branches `is_db_command()` to `create_migrations_app()` else `create_app()` returning `(socketio_app, flask_app)`; `api/app.py:75-80` serves via `pywsgi.WSGIServer((HOST,PORT), socketio_app, handler_class=WebSocketHandler).serve_forever()`; `api/app_factory.py:177-231` runs `initialize_extensions` in fixed order (`ext_timezone` through `ext_oauth_bearer`).
3. Submit workflow/app run: web console calls generated `consoleQuery/consoleClient` (`web/service/console/browser.ts:1-31`) or SDK calls `POST /workflows/run` (`sdks/nodejs-client/src/client/workflow.ts:2890-3007`); `WorkflowClient.run(inputs, user, stream?)` builds `WorkflowRunRequest{inputs,user,response_mode,files}` (`sdks/nodejs-client/src/types/workflow.ts:5151-5163`); chat path uses `ChatClient.createChatMessage(request|inputs,query,user,…)` to `POST /chat-messages` (`sdks/nodejs-client/src/client/chat.ts:1354-1628`).
4. Enqueue background work: API enqueues dataset/workflow/pipeline/mail/ops-trace tasks on Celery; `dev/start-worker:409-411` launches `celery -A app.celery worker -P ${POOL} -c ${CONCURRENCY} --loglevel ${LOGLEVEL} -Q ${QUEUES}` with edition defaults from `dev/start-worker:388-398`; beat runs `celery -A app.celery beat --loglevel ${LOGLEVEL} --scheduler ${SCHEDULER}` (`dev/start-beat:51-55`).
5. Create agent run: API builds wire DTOs from `dify_agent.protocol` and calls `AgentBackendRunClient.create_run(request)` (`api/clients/agent_backend/client.py:40-68`) via `create_agent_backend_run_client(*, base_url, api_token, use_fake, fake_scenario, stream_read_timeout_seconds, stream_max_reconnects)` (`api/clients/agent_backend/factory.py:19-29`); `dify-agent` `create_app(settings=None)` (`dify-agent/src/dify_agent/server/app.py:48`) with lifespan wiring `RedisRunStore(redis, prefix, run_retention_seconds, run_event_stream_max_length)` plus `RunScheduler(store=store,…)` (`dify-agent/src/dify_agent/server/app.py:109`) normalizes composition via `normalize_composition()` (`dify-agent/src/dify_agent/protocol/schemas.py:173`) and runs outside request handlers.
6. Execute layers and tools: prompt/history/LLM/output/ask-human/shell layers enter in dependency order (`deps={"execution_context":"execution_context"}` pattern in `docs/dify-agent/user-manual/plugin-llm-layer/index.md:137`); history compacts (clear old tool results keeping latest three pairs, summarize keeping latest twenty plus first user message in `docs/dify-agent/user-manual/history-layer/index.md:44`); `dify.runtime` acquires an operation-scoped `RuntimeLease` (`dify-agent/src/dify_agent/runtime_backend/protocols.py:31`) via `create_binding/acquire/release/destroy_binding` (`dify-agent/src/dify_agent/runtime_backend/protocols.py:68`).
7. Run shell safely: `Service.RunJob` writes `script`, `.job-env.json`, `output.log (0600)`, inserts `created`, transitions to `starting`, calls `startJob`, then blocks in `WaitJob` (`dify-agent-runtime/internal/server/service.go:9057`); `startJob` creates tmux session, attaches PTY pipe only in `pty` mode (`.pipe-ready` with `PipeReadyTimeout`), writes `start-gate`, transitions `starting→running` (`dify-agent-runtime/internal/server/service.go:9186`); `WaitJob` polls with exponential backoff (`PollInterval→MaxPollInterval`) (`dify-agent-runtime/internal/server/service.go:9255`); runner re-execs with `--exec [--landlock]` and `exec`s the script (`dify-agent-runtime/cmd/runner/main.go:1286`).
8. Stream and terminate: `stream_events(run_id, *, after, should_stop)` iterates `RunEvent` (`api/clients/agent_backend/client.py:40-68`); internal events are `run_started,stream_event,agent_message_delta,deferred_tool_call,run_succeeded,run_failed,run_cancelled` (`api/clients/agent_backend/event_adapter.py:22-34`); success publishes resumable snapshot with JSON-safe `output` or deferred `deferred_tool_call`; human tools end the current agent run with `deferred_tool_call` on `run_succeeded` and resume as a new agent run with prior snapshot plus `deferred_tool_results` (`docs/dify-agent/concepts/run-lifecycle/index.md:43`); cleanup is one more run without LLM layer using `default: delete` (`docs/dify-agent/concepts/run-lifecycle/index.md:106`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `api/app.py` | 82 | Flask/Celery entrypoint; `HOST/PORT`, migration-vs-serve branch, gevent WSGI+WebSocket serve |
| `api/app_factory.py` | 272 | `DifyApp` factory; license gating, request hooks, OTel trace injection, extension init order |
| `api/AGENTS.md` | — | Backend layering contract: `core/` migration-only, controllers=transport, services=orchestration, `libs/` infra-only |
| `dify-agent/src/dify_agent/protocol/schemas.py` | — | Wire contract: `RunComposition/RunLayerSpec/CreateRunRequest`, reserved ids, terminal semantics |
| `dify-agent/src/dify_agent/server/app.py` | — | FastAPI factory/lifespan: Redis store, httpx clients, backend profile, `RunScheduler`, router mounts |
| `dify-agent/src/dify_agent/runtime_backend/profile.py` | — | Deployment-selected `local/enterprise/e2b/openshell` Home-Snapshot + Execution-Binding profile |
| `dify-agent-runtime/internal/server/service.go` | — | `Service.RunJob/startJob/WaitJob`; job lifecycle, tmux start, output wait, GC/pipe-monitor loops |
| `dify-agent-runtime/cmd/runner/main.go` | — | `shellctl-runner` parent/child, env merge, Landlock re-exec, pty/stdio stream modes |
| `dify-agent-runtime/internal/server/snapshot.go` | — | `POST /v1/snapshot/save/restore`; mutex gate, tar+zstd streaming, trailer status |
| `docker/docker-compose-template.yaml` | — | Source Compose template; services, anchors, `env_file` lists, images |
| `docker/.env.example` | 300 | Startup defaults: URLs, workers, DB/Redis, Weaviate, sandbox/SSRF, plugin daemon, agent backend, nginx |
| `web/service/base.ts` | 1230 | Frontend HTTP core: `TIME_OUT=100000`, CSRF/passport, token refresh, webapp recovery |
| `packages/contracts/console.ts` | 12 | Console contract overlay: merges generated router with enterprise-app-deploy + knowledge-fs |
| `cli/src/main.ts` | — | `difyctl` entry `main(args,overrides,ctx)`; flag parse, command run, envelope errors, deferred cleanup |
| `cli/src/plugins/catalog/index.ts` | — | Server catalog cache (sha256 fingerprint, `0600/0700`, `412/404` refetch) |
| `api/configs/middleware/cache/redis_config.py` | — | `RedisConfig` Pydantic-Settings (`REDIS_HOST/PORT/USERNAME/PASSWORD`) |
| `web/app/components/workflow/types.ts` | — | Workflow canvas type hub (ReactFlow, plugin/tool, block, var, LLM output types) |
| `e2e/scripts/run-cucumber.ts` | — | Sole E2E orchestrator: service lifetime, seed, Cucumber invocation, teardown |
| `scripts/ast_grep_guard.py` | 344 | Baseline-aware CI guard engine: hunk diff, ast-grep surplus counting, reasoned ignores |
| `pnpm-workspace.yaml` | 285 | Strict workspace (`catalogMode: strict`, `saveExact`, `engineStrict`) over `web,e2e,sdks,packages/*,cli` |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `python` (api image) | `python:3.12-slim-bookworm` (`api/Dockerfile:1-9`) | Backend runtime base |
| `uv` | `UV_VERSION=0.8.9` (`api/Dockerfile:1-9`) | Python package/lock manager |
| `python` (agent image) | `python:3.12-slim-trixie` (`dify-agent/Dockerfile:16`) | Agent server base |
| `dify-agent` | `version = "1.17.1"` (`dify-agent/pyproject.toml:3`) | Agent-run server package |
| `requires-python` (agent) | `>=3.12,<4.0` (`dify-agent/pyproject.toml:6`) | Agent interpreter floor/ceiling |
| `pydantic` | `pydantic>=2.12.5` (`dify-agent/pyproject.toml:7`) | Schema/config validation |
| `fastapi` | `fastapi==0.136.0` (`dify-agent/pyproject.toml:21`) | Agent server HTTP framework |
| `uvicorn[standard]` | `uvicorn[standard]==0.46.0` (`dify-agent/pyproject.toml:21`) | ASGI server |
| `redis` (python) | `redis>=7.4.0` (`dify-agent/pyproject.toml:21`) | Run store client |
| `openshell` | `openshell>=0.0.106` (`dify-agent/pyproject.toml:21`) | OpenShell sandbox driver |
| `node` (devcontainer) | `24.20.0` (`devcontainer.json:12-15`) | JS toolchain |
| `node` (web image) | `node:24.20.0-alpine` (`web/Dockerfile:1-90`) | Frontend build/serve base |
| `pnpm` (agent-runtime image) | `pnpm 11.9.0` (`dify-agent-runtime/docker/Dockerfile:2163`) | JS installs in sandbox image |
| `go` (agent-runtime module) | `go 1.26` (`dify-agent-runtime/go.mod:2505`) | Sandbox runtime toolchain |
| `next` (catalog) | `next: 16.3.8` (`pnpm-workspace.yaml:2352-2584`) | Web framework |
| `react` (catalog) | `react: 19.3.0` (`pnpm-workspace.yaml:2352-2584`) | UI runtime |
| `typescript` (catalog) | `npm:@typescript/typescript6@6.0.2` (`pnpm-workspace.yaml:2352-2584`) | Type checking |
| `vite` (catalog) | `npm:@voidzero-dev/vite-plus-core@1.1.0` (`pnpm-workspace.yaml:2352-2584`) | Build/test runner (`vp`) |
| `dify-client` (node SDK) | `version 3.1.0`, `engines.node >=18.0.0` (`sdks/nodejs-client/package.json:208-283`) | Dify REST client |
| `guzzlehttp/guzzle` (php SDK) | `^7.15.2`, PHP `>=7.2` (`sdks/php-client/composer.json:5529-5541`) | PHP HTTP transport |
| `langgenius/dify-api` (deploy) | `langgenius/dify-api:1.17.1` (`docker/docker-compose-template.yaml:1580`) | Pinned API/worker image |
| `langgenius/dify-agent-local-sandbox` | `langgenius/dify-agent-local-sandbox:1.17.1` (`docker/docker-compose.middleware.yaml:1789-2042`) | Pinned local sandbox image |
| `langgenius/dify-sandbox` | `langgenius/dify-sandbox:0.2.15` (`docker/docker-compose.middleware.yaml:1789-2042`) | Code-execution sandbox image |
| `postgres` (middleware) | `postgres:15-alpine` (`docker/docker-compose.middleware.yaml:1789-2042`) | Dev/test relational store |
| `redis` (middleware) | `redis:6-alpine` (`docker/docker-compose.middleware.yaml:1789-2042`) | Dev broker/cache |
| `ubuntu/squid` | `ubuntu/squid:latest` (`docker/docker-compose-template.yaml` SSRF section) | SSRF proxy image |

## 8. CLI / Usage Surface

Entry points:

- Docker self-host: `cd docker; cp .env.example .env; docker compose up -d`, dashboard at `http://localhost/install` (`README.md:85-92`).
- Local dev: `./dev/setup`, `./dev/start-docker-compose`, `./dev/start-api`, `./dev/start-web`, `./dev/start-worker` (`api/README.md:14-18`); devcontainer aliases `start-api/start-worker/start-web/start-containers/stop-containers` (`.devcontainer/post_create_command.sh:4-15`); agent `make check/fix/typecheck/test`, `make serve/dev` (`dify-agent/AGENTS.md:9`, `docs/dify-agent/get-started/index.md:25`); sandbox `shellctl serve --listen 0.0.0.0:5004` (`dify-agent-runtime/docker/Dockerfile:2163`).
- `difyctl` (ESM TS, `@langgenius/difyctl` in `cli/package.json:2`): `bin/run.ts` (SIGINT→cancel, swallow EPIPE) and `bin/dev.js` (`DIFYCTL_CHANNEL=dev`) (`cli/bin/run.ts:10`, `cli/bin/dev.js:6`); `main(args,overrides,ctx)` (`cli/src/main.ts:9`).
- Flask domain CLIs: `account` (`reset-password`, `reset-email`), `data_migrate`, `data_migration`, `plugin`, `rbac`, `retention`, `storage`, `system`, `vector` (`api/commands/__init__.py:1-10`); migration wizard `flask app-migration-wizard`, `flask import-app-migration --input … --target-tenant …`, `flask export-app-migration --input … --output …` (`docs/cross-env-app-migration/README.md:29-31`, `docs/cross-env-app-migration/README.md:73-91`).
- `dify-agent` CLI (cobra `connect|file|config`, `file upload|download|public-url`, `config manifest|skills|files|env|note`) (`dify-agent-runtime/cmd/dify-agent-cli/main.go:6695`); Agent Stub server `dify-agent-stub-server = "dify_agent.agent_stub.server.cli:main"` (`dify-agent/pyproject.toml:17`).

Commands:

| Command | Purpose |
|---|---|
| `difyctl login [--server] [--no-browser/--no-keyring/--insecure/--no-wait/--resume]` | OAuth device flow (`code.device_code`, poll/approve/token) (`cli/src/commands/login/index.ts:12-34`) |
| `difyctl logout` / `difyctl version` | End session / print client (+server) versions (`cli/README.md:49-60`) |
| `difyctl use workspace <id>` / `difyctl get workspace` | Pin/show workspace (`skills/difyctl/SKILL.md:88`) |
| `difyctl get/set/unset config [key] [value]` | Dotted-path local config (`cli/src/plugins/config/index.ts:90`) |
| `difyctl refresh/delete cache` | Refetch/remove server catalog cache |
| `difyctl get skills` / `difyctl install skills <dir> [--skill] [--from]` | List/install Agent Skills |
| `difyctl run <words> [--app-id --inputs …] [--input @file/@-] [--stream] [--only] [--output]` | Run server-published op (e.g. `run.console_app.workflow` → `run console_app workflow`) (`cli/README.md:44`, `cli/src/call/flags.ts:22-37`) |
| `difyctl help [--all/--full] [namespace/words/id]` | Map/search/describe catalog ops |
| `difyctl describe console_app --app-id <id>` | Read `input_schema` before app-mode runs (`skills/difyctl/SKILL.md:72`) |
| `uv run flask reset-password --email … --new-password …` | Example domain command (`api/commands/account.py:14-16`) |
| `e2e` / `e2e:full` / `e2e:prepared` / `e2e:external` / `e2e:post-merge` / `seed` | Cucumber suites via `scripts/run-cucumber.ts` (`e2e/package.json:5`) |

Env-var and config tables:

| Var | Effect |
|---|---|
| `DIFY_SERVER` / `DIFY_TOKEN` | Server URL + bearer; skips login (`cli/README.md:91-96`) |
| `DIFY_WORKSPACE_ID` | Overrides pinned workspace |
| `DIFY_OUTPUT` | `json`/`text`; overrides terminal/pipe detection |
| `DIFY_CONFIG_DIR` / `DIFY_CACHE_DIR` | Overrides config/catalog-cache dirs |
| `DIFYCTL_CHANNEL` | `dev` in `bin/dev.js` |

| Config key | Default | Notes |
|---|---|---|
| `schema_version` | `1` (literal) | Newer version throws `ConfigSchemaUnsupported` (`cli/src/plugins/config/index.ts:14`) |
| `http.timeout` | `30_000` ms | Only dotted key in `CONFIG_KEYS=['http.timeout']` (`cli/src/plugins/config/index.ts:23`) |

OS paths: Linux `${XDG_CONFIG_HOME:-$HOME/.config}/difyctl/`, macOS `$HOME/.config/difyctl/`, Windows `%APPDATA%\difyctl\`; files `0600`, dirs `0700`; tokens in OS keychain else `tokens.yml` (`cli/README.md:83`, `cli/README.md:89`). Exit codes: `0` success, `1` error/stream-`failed`, `2` usage/input (schema included), `4` not-logged-in/forbidden, `6` catalog-unavailable/unknown-op, `7` rate-limited (`cli/README.md:108-113`, `cli/src/errors/codes.ts:22`).

## 9. Extensibility Points

- New model provider / plugin capability: add a plugin (e.g. `langgenius/openai`-shaped) and reference it from `DifyPluginLLMLayerConfig{plugin_id,model_provider,model,model_settings}` with `deps={"execution_context":"execution_context"}` (`docs/dify-agent/user-manual/plugin-llm-layer/index.md:15`, `docs/dify-agent/user-manual/plugin-llm-layer/index.md:137`); credentials stay server-side via daemon URL/key, never in the run request.
- New Agenton layer type: implement provider keyed by serializable type id (never import path) with `LayerNode{name,provider,deps,metadata}` semantics (`src/agenton/compositor/core.py:11`); surface `prefix_prompts/suffix_prompts/user_prompts/tools` per run and keep live clients outside snapshots (`docs/agenton/guide/index.md:45`, `docs/agenton/guide/index.md:11`).
- New tool for agents: extend `dify.plugin.tools` with `DifyPluginToolConfig{plugin_id,provider,tool_name,credential_type,credentials,runtime_parameters,parameters_json_schema}`; Dify API prepares schemas, Agent validates/casts/invokes via daemon (`docs/dify-agent/user-manual/plugin-tool-layer/index.md:14`, `docs/dify-agent/user-manual/plugin-tool-layer/index.md:28`).
- New runtime backend: implement `create_binding/acquire/release/destroy_binding` in `dify-agent/src/dify_agent/runtime_backend/protocols.py:68` and register a coherent profile in `dify-agent/src/dify_agent/runtime_backend/profile.py:39`; per-run access must be an operation-scoped, never-serialized `RuntimeLease` (`dify-agent/src/dify_agent/runtime_backend/protocols.py:31`).
- New backend domain: put orchestration in `api/services/`, transport in `api/controllers/` with `*Payload/*Query/*Response` Pydantic models (`api/controllers/API_SCHEMA_GUIDE.md:36-45`); never add files/implementations under migration-only `api/core/` (`api/AGENTS.md:13-19`); reuse repositories under `api/repositories|api/core/repositories|api/extensions/*/repositories/` (`agents/skills/backend-code-review/references/repositories-rule.md:9-14`).
- New console API consumed by web: regenerate `packages/contracts` via `gen-api-contract/gen-enterprise-contract/gen-knowledge-fs-contract` (`packages/contracts/package.json:6-38`) and call it only through `consoleQuery/consoleClient` from `@/service/console` (`web/AGENTS.md:41`); hand-write only non-OpenAPI overlays like `marketplace.ts` (`packages/contracts/marketplace.ts:1-6`).
- New frontend primitive: add one primitive per `src/<name>/` in `packages/dify-ui` as a thin `@base-ui/react` wrapper styled with `cva/cn`/tokens, no root barrel, no app imports/routing/i18n/fetching (`packages/dify-ui/AGENTS.md:7-16`, `packages/dify-ui/README.md:1-16`); import via subpath (`@langgenius/dify-ui/button`).
- New `difyctl` business operation: publish it in the server catalog (ten shapes/kinds/binds in `cli/src/protocol/shape.ts:4`, `cli/AGENTS.md:9`); no CLI-side op branching — flags (`input/stream/only/output`), request buckets (`path/query/body/file`), and renderers (`file/list/object/text/sse`) are kind-dispatched (`cli/src/call/flags.ts:7`, `cli/src/call/request.ts:24`); regenerate `src/commands/tree.generated.ts` via `pnpm tree:gen` (`cli/scripts/generate-command-tree.ts:1341`).
- New Agent Skill scenario: add folder `skills/difyctl-<scenario>/SKILL.md` with `name==folder` frontmatter, reference `../difyctl/SKILL.md` first, use only existing command-tree words and catalog ids from `cli/test/fixtures/catalog.json`, and list it in base skill Other skills (`skills/README.md:21-31`).
- New vector store / storage: add a small `BaseSettings` subclass under `api/configs/middleware/vdb/` or `api/configs/middleware/storage/` (pattern `api/configs/middleware/storage/opendal_storage_config.py:1-10`) plus a themed `docker/envs/vectorstores/<name>.env.example` template; select via `VECTOR_STORE`/`STORAGE_TYPE`.
- New CI/style gate: add an ast-grep rule under `scripts/ast_grep_rules/` plus a thin `run_guard` wrapper following `scripts/check_no_new_controller_sqlalchemy.py:702`, with reasoned `# guard-ignore: <rule-id> -- <reason>` suppressions (`scripts/ast_grep_guard.py:256`).

## 10. Limitations and Gotchas

- **`api/core/` is migration-only — new files or extracted implementations there are rejected.** The backend guide owns package boundaries (`api/AGENTS.md:13-19`) and the architecture rule restates it (`agents/skills/backend-code-review/references/architecture-rule.md:3`); put new abstractions outside `core/` and keep `controllers→services→core→libs` direction (`api/.importlinter:1-10`).
- **Controllers must not issue direct SQLAlchemy calls; only `commit()`/`flush()` borders and Flask `session.get('…')` are allowed.** The guard matches `db.session.*`, bare `session.*`, `Session()/sessionmaker()`, and `select|insert|update|delete|text` under `api/controllers` (`scripts/check_no_new_controller_sqlalchemy.py:696`, `scripts/check_no_new_controller_sqlalchemy.py:698`, `scripts/check_no_new_controller_sqlalchemy.py:716`); full-tree audits classify the rest as `reportable|allowed|suppressed|ignored` (`scripts/lint_controller_sqlalchemy.py:979`).
- **Multi-tenant writes must be scoped by `tenant_id`; model `@property` must stay pure.** Tenant-owned entities need `tenant_id` with tenant-dimensioned constraints and tenant-aware contracts (`agents/skills/backend-code-review/references/db-schema-rule.md:40-46`); a `@property` opening sessions or querying other tables is an N+1/coupling defect (`agents/skills/backend-code-review/references/db-schema-rule.md:8-14`); query paths must propagate tenant context (`agents/skills/backend-code-review/references/sqlalchemy-rule.md:42-44`).
- **`difyctl` holds one active login and business ops are server-defined — stale catalogs and kind mismatches fail hard.** A flag the op kind does not support exits `2` (`skills/difyctl/SKILL.md:76`); unknown op/catalog-unavailable exits `6` and requires `refresh cache` or upgrade (`skills/difyctl/SKILL.md:84`); device flow blocks until approval unless `--no-wait/--resume` relay is used (`skills/difyctl/SKILL.md:90`).
- **Agent backends are not interchangeable: E2B has no shared-Workspace attach, Enterprise snapshots fail fast, OpenShell needs a shared-volume driver config.** Backend table in `docs/dify-agent/concepts/runtime-resources/index.md:207`; E2B default template `difys-default-team/dify-agent-local-sandbox` (`dify-agent/.example.env:53`); download deadline chain CLI 180 s < binding-file 210 s < API 240 s < E2B active 3600 s (`docs/dify-agent/concepts/runtime-resources/index.md:190`).
- **Sandbox snapshots exclude runtime state unconditionally and restores are not transactional.** `.local/share/shellctl` is always excluded before gitignore patterns (`dify-agent-runtime/internal/snapshot/excluder.go:10665`); concurrent save/restore returns `409 snapshot_busy`; mid-stream save failure aborts the connection (missing `ok` trailer signals failure) (`dify-agent-runtime/internal/server/snapshot.go:9570`); `stdio` jobs with descendants holding pipes stay alive until both streams EOF (`dify-agent-runtime/cmd/runner/main.go:1443`).
- **Compose env precedence and queue selection surprise operators.** `docker/.env` takes precedence over `docker/envs/*.env` (`docker/.env.example:18-20`); `docker/docker-compose.yaml` is auto-generated from `docker-compose-template.yaml` (`docker/docker-compose.yaml:2138-2142`) so hand edits are lost; omitted `--queues` branches on `DEPLOYMENT_EDITION` with CLOUD using `workflow_professional,workflow_team,workflow_sandbox` vs self-hosted `workflow` (`dev/start-worker:392-395`).
- **Frontend and E2E contracts are strict and local-only behaviors do not transfer to CI.** User strings need `en-US` keys plus every locale (`web/AGENTS.md:34-50`); console calls must use generated oRPC clients, never handwritten URLs/DTOs (`e2e/AGENTS.md:133`); only one local `pnpm -C e2e e2e*` at a time due to shared ports/auth/logs (`e2e/AGENTS.md:78`); backend integration tests are CI-only (`AGENTS.md:390-392`); i18n changes via `trigger-i18n-sync.yml` on `web/i18n/locales/en-US/*.json` push plus Claude translation with `--max-turns 120` and no `git/gh`/branch work (`.github/workflows/trigger-i18n-sync.yml:4`, `.github/workflows/translate-i18n-claude.yml:91`).

## 11. How It Compares to Alternatives

- **Langflow (Langchain):** visual flow builder over LangChain components with Python extensibility; narrower than Dify — no built-in RAG ingestion service, multi-tenant console, managed LLMOps, self-host Compose with SSO/RBAC tiers, or sandboxed shell-agent runtime with Home-snapshot leasing.
- **Flowise:** Node-RED-style canvas for chatflows with tool nodes and hosted option; narrower than Dify — weaker dataset/RAG pipeline, no Flask+Celery multi-queue backend, no standalone FastAPI agent server with Agenton layer composition, and no generated oRPC contract layer plus `difyctl` catalog-driven CLI.
- **OpenAI Agents / Assistants API + Azure AI Studio:** managed run/thread/vector-store primitives with enterprise hosting; narrower operationally than self-hosted Dify — no visual workflow canvas export/import (`preserve-id/generate-new-id`, `fail/skip/update` in `docs/cross-env-app-migration/README.md:83-89`), no multi-provider plugin model layer, and no Squid SSRF-allowlist plus Landlock-isolated `shellctl` execution.
- **Haystack / LlamaIndex workflows:** code-first retrieval/orchestration frameworks with strong evaluation; narrower as products than Dify — no console/share-app UI, no prompt IDE, no billing/workspace access control, and no Cucumber+Playwright E2E, Knip/Oxlint/pyrefly gates, and per-commit `edge` CLI distribution.

Positioning: Dify is the self-hostable, console-first LLM-app platform — workflow+RAG+agents+models+LLMOps+APIs in one Compose deployment — where the alternatives are either canvas-only builders, code-only frameworks, or closed managed APIs.

## Appendix: Selected Code Snippets

1. API entrypoint and WSGI serve (`api/app.py:32-33`, `api/app.py:55-72`, `api/app.py:75-80`):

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

2. Agent lifespan wiring (`dify-agent/src/dify_agent/server/app.py:109`):

```python
redis = Redis.from_url(resolved_settings.redis_url)
store = RedisRunStore(
    redis,
    prefix=resolved_settings.redis_prefix,
    run_retention_seconds=resolved_settings.run_retention_seconds,
    run_event_stream_max_length=resolved_settings.run_event_stream_max_length,
)
scheduler = RunScheduler(store=store, ...)
```

3. `difyctl` command base contract (`cli/src/plugins/commands/command.ts:45-51`):

```ts
export abstract class Command<S extends z.ZodObject = z.ZodObject> {
  static summary = ''
  static effect: CommandEffect | undefined = 'read'
  static input: z.ZodObject = z.object({})
  static positional: readonly string[] = []
  static examples: readonly Example[] = []
  abstract run(input: z.infer<S>, ctx: CommandContext): Promise<CommandResult>
}
```

4. Pre-commit staged-checks gate (`.vite-hooks/pre-commit:8-16`):

```sh
if [ -f "$(git_path MERGE_HEAD)" ] || \
   [ -f "$(git_path CHERRY_PICK_HEAD)" ] || \
   [ -f "$(git_path REVERT_HEAD)" ] || \
   [ -f "$(git_path SQUASH_MSG)" ] || \
   [ -d "$(git_path rebase-merge)" ] || \
   [ -d "$(git_path rebase-apply)" ]; then
    echo "Git operation in progress, skipping staged checks; CI validates the result."
    exit 0
fi
```
