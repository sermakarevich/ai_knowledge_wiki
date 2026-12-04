[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# dify-agent
**In one sentence:** dify-agent is the standalone FastAPI agent-run server that executes Agenton-composed Pydantic AI runs (prompt, LLM, tools, shell, history, human-in-the-loop layers) against Redis-backed run storage and pluggable local/E2B/Enterprise/OpenShell sandboxes.

## Key points
- dify-agent ships as the `dify-agent` Python package (version `1.17.1`, `requires-python >=3.12,<4.0`) with a `[server]` extra for FastAPI/uvicorn/Redis/E2B/OpenShell runtime deps (`dify-agent/pyproject.toml:3`, `dify-agent/pyproject.toml:6`, `dify-agent/pyproject.toml:21`).
- The deployable unit is `uvicorn dify_agent.server.app:app --host 0.0.0.0 --port 5050` baked from `python:3.12-slim-trixie` with the `[server]` extra installed non-editable (`dify-agent/Dockerfile:16`, `dify-agent/Dockerfile:70`).
- All run-server behavior is configured through `DIFY_AGENT_`-prefixed settings: Redis URL/prefix, retention, plugin-daemon URL/key, inner API URL/key, one `local|enterprise|e2b|openshell` runtime backend, Agent Stub URLs, and bearer tokens (`dify-agent/.example.env:7`, `dify-agent/.example.env:28`, `dify-agent/.example.env:34`, `dify-agent/.example.env:40`).
- The public wire contract is `CreateRunRequest{composition, session_snapshot, deferred_tool_results, on_exit}` over `RunComposition{layers[]}` of `RunLayerSpec{name, type, deps, config}`, normalized into Agenton's graph config plus per-run configs (`dify-agent/src/dify_agent/protocol/schemas.py:88`, `dify-agent/src/dify_agent/protocol/schemas.py:107`, `dify-agent/src/dify_agent/protocol/schemas.py:122`, `dify-agent/src/dify_agent/protocol/schemas.py:173`).
- Reserved layer names wire the runtime together: model layer `llm`, history layer `history`, output layer `output` (`dify-agent/src/dify_agent/protocol/schemas.py:51`).
- The FastAPI process owns Redis, shared httpx clients, a process-local `RunScheduler` for background asyncio runs, and a coherent runtime-backend profile; runs execute outside request handlers so disconnects do not cancel them (`dify-agent/src/dify_agent/server/app.py:48`, `dify-agent/src/dify_agent/server/app.py:118`).
- One deployment-selected backend profile (`local`, `enterprise`, `e2b`, `openshell`) provides Home-Snapshot plus Execution-Binding drivers; per-run access is an operation-scoped, never-serialized `RuntimeLease` with `layout` and `commands` (`dify-agent/src/dify_agent/runtime_backend/profile.py:39`, `dify-agent/src/dify_agent/runtime_backend/profile.py:158`, `dify-agent/src/dify_agent/runtime_backend/protocols.py:31`).

---
## Packaging and entrypoints
Sources live under `dify-agent/src/` in four packages (`dify-agent/pyproject.toml:38`):

```toml
include = ["agenton*", "agenton_collections*", "dify_agent*", "shellctl*"]
```

| Piece | Fact |
|---|---|
| Package | `name = "dify-agent"`, `version = "1.17.1"` (`dify-agent/pyproject.toml:3`) |
| Python | `requires-python = ">=3.12,<4.0"` (`dify-agent/pyproject.toml:6`) |
| Core deps | `httpx`, `pydantic>=2.12.5`, `pydantic-ai-harness>=0.20.0`, `pydantic-ai-slim>=2.30.0` (`dify-agent/pyproject.toml:7`) |
| Server extra | `fastapi==0.136.0`, `uvicorn[standard]==0.46.0`, `redis>=7.4.0`, `e2b`, `openshell>=0.0.106`, `jwcrypto`, `logfire`, `pydantic-settings` (`dify-agent/pyproject.toml:21`) |
| Console script | `dify-agent-stub-server = "dify_agent.agent_stub.server.cli:main"` (`dify-agent/pyproject.toml:17`) |
| Docker CMD | `["uvicorn", "dify_agent.server.app:app", "--host", "0.0.0.0", "--port", "5050"]` (`dify-agent/Dockerfile:70`) |
| Docs | MkDocs `site_name: Dify Agent`, nav splits Agenton vs Dify Agent (`dify-agent/mkdocs.yml:1`, `dify-agent/mkdocs.yml:10`) |

Developer commands run from `dify-agent/` (`dify-agent/AGENTS.md:9`):

```bash
make check      # Ruff
make fix        # format + fix
make typecheck  # pyrefly on src and examples
make test       # pytest tests
```
(`dify-agent/Makefile:32`, `dify-agent/Makefile:35`)

Local tests mirror `src/` under `tests/local/` and must target stable behavior and real dependency boundaries, not mocked network/framework wiring (`dify-agent/AGENTS.md:18`).

## Run server (`dify_agent.server`)
`create_app(settings=None)` builds the FastAPI app with one shared Redis store and local scheduler (`dify-agent/src/dify_agent/server/app.py:48`). The lifespan creates one Redis-backed run store, shared plugin-daemon and Dify-API-inner `httpx.AsyncClient` instances, one deployment-selected stateless runtime backend profile, and one process-local scheduler starting background `asyncio` run tasks (`docs/dify-agent/guide/index.md:8`).

Verbatim lifespan wiring (`dify-agent/src/dify_agent/server/app.py:109`):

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

Routers mounted (`dify-agent/src/dify_agent/server/app.py:152`):

```python
control_plane_router.include_router(create_runs_router(get_store, get_scheduler))
control_plane_router.include_router(create_execution_bindings_router(...))
control_plane_router.include_router(create_home_snapshots_router(...))
control_plane_router.include_router(create_binding_files_router(...))
app.include_router(create_e2b_usage_router(resolved_settings))
app.include_router(create_agent_stub_router(...))
```

Auth: private run/binding/snapshot/file routes require a Bearer token matching Dify API `AGENT_BACKEND_API_TOKEN` when `DIFY_AGENT_API_TOKEN` is set; when the expected token is `None`, requests pass without a header check (`dify-agent/.example.env:97`, `dify-agent/src/dify_agent/server/auth.py:8`).

E2B metering is a separate one-shot endpoint driven by the API's Celery Beat schedule (default every 60 s via the `ops_trace` queue); it starts no polling loop or leader election in the agent process (`docs/dify-agent/guide/index.md:5`, `docs/dify-agent/guide/runtime-metering.md:7`).

## Run protocol (`dify_agent.protocol`)
Reserved layer ids (`dify-agent/src/dify_agent/protocol/schemas.py:51`):

```python
DIFY_AGENT_MODEL_LAYER_ID: Final[str] = "llm"
DIFY_AGENT_HISTORY_LAYER_ID: Final[str] = "history"
DIFY_AGENT_OUTPUT_LAYER_ID: Final[str] = "output"
```

`RunStatus = Literal["running", "succeeded", "failed", "cancelled"]` and event types are `run_started | pydantic_ai_event | run_succeeded | run_failed | run_cancelled` (`dify-agent/src/dify_agent/protocol/schemas.py:54`).

`RunLayerSpec` carries `name/type/deps/metadata` (normalized into Agenton graph config) plus `config` (passed to `Compositor.enter(configs=...)` keyed by `name`) (`dify-agent/src/dify_agent/protocol/schemas.py:88`). `RunComposition` is `{schema_version, layers}` and intentionally differs from Agenton's internal `CompositorConfig` by keeping per-run config next to each node; `normalize_composition()` splits them at the server/runtime boundary (`dify-agent/src/dify_agent/protocol/schemas.py:107`, `dify-agent/src/dify_agent/protocol/schemas.py:173`).

`CreateRunRequest` fields: `composition`, `idempotency_key`, `metadata`, `session_snapshot`, `deferred_tool_results`, `on_exit` (defaults every active layer to suspend) (`dify-agent/src/dify_agent/protocol/schemas.py:122`). There is no top-level `execution_context` field; tenant/user/run-correlation ids travel in a `dify.execution_context` layer entry, and ask-human continuation input travels in top-level `deferred_tool_results` (`dify-agent/src/dify_agent/protocol/schemas.py:122`).

Terminal semantics: success publishes the resumable Agenton session snapshot on `run_succeeded` with either JSON-safe `output` or a deferred external `deferred_tool_call`; failed/cancelled runs publish a snapshot only when the compositor context was entered and exited (`dify-agent/src/dify_agent/protocol/schemas.py:1`). `AgentRunUsage` defaults pricing fields to zero so old streams replay on new consumers, and derives `total_tokens = prompt_tokens + completion_tokens` when unset (`dify-agent/src/dify_agent/protocol/schemas.py:266`).

Private DTOs (`dify-agent/src/dify_agent/protocol/__init__.py:7`): execution-binding create/destroy, binding-file list/read/download (preview capped at `_BINDING_FILE_PREVIEW_MAX_BYTES = 262144`), and home-snapshot create-from-binding/delete.

## Agent run lifecycle and exit signals
One `workflow run` (full workflow execution) routinely contains many `agent run`s (one Agent execution per Agent-node visit); they are not one-to-one (`docs/dify-agent/concepts/run-lifecycle/index.md:9`).

- First entry starts the first `agent run`; without `session_snapshot` layers enter fresh, with one they restore runtime state (`docs/dify-agent/concepts/run-lifecycle/index.md:13`).
- `final_output` ends the current `agent run`; the caller lets the workflow continue downstream (`docs/dify-agent/concepts/run-lifecycle/index.md:29`).
- Human tools do **not** pause the agent run: the current `agent run` ends with `deferred_tool_call` on `run_succeeded`, the outer workflow pauses for HITL, and resumption starts a **new** `agent run` with the prior snapshot, matching composition, and `deferred_tool_results` (`docs/dify-agent/concepts/run-lifecycle/index.md:43`).
- Exit signals (`CreateRunRequest.on_exit`, type `LayerExitSignals{default, layers}`) default to suspend-everything so any entered-and-exited run returns a reusable snapshot; cleanup after the workflow ends is one more run without an LLM layer using `default: delete` (`docs/dify-agent/concepts/run-lifecycle/index.md:79`, `docs/dify-agent/concepts/run-lifecycle/index.md:106`).

| Exit intent | Layer exit state | Effect |
|---|---|---|
| `suspend` | `suspended` | Keep runtime state; returned `session_snapshot` is resumable |
| `delete` | `closed` | Delete/close context; snapshot must not be resumed |
(`docs/dify-agent/concepts/run-lifecycle/index.md:164`)

## Agenton core (`src/agenton`)
Agenton is the framework-neutral state-only compositor; `dify_agent` is the Dify runtime on top (`docs/index.md:5`). `Compositor` stores only graph nodes and providers; each `enter(...)` validates node-keyed configs, hydrates an optional snapshot, creates fresh layer instances, binds direct dependencies to preceding nodes, and returns a new `CompositorRun` (`src/agenton/compositor/core.py:1`). `LifecycleState.ACTIVE` is internal-only; snapshots carry only ordered non-active lifecycle state plus serializable `runtime_state` (`src/agenton/__init__.py:16`).

`LayerNode{name, provider, deps, metadata}`: `deps` maps dependency field names to other preceding node names; `metadata` never reaches factories or snapshots (`src/agenton/compositor/core.py:11`). `Compositor.from_config(...)` resolves serializable provider type ids (never import paths), with `node_providers` overrides per node (`src/agenton/compositor/core.py:9`).

Layer authoring surfaces collected per run: `prefix_prompts` (layer order), `suffix_prompts` (reverse), `user_prompts` (layer order), `tools` (layer order); prompt config is `PromptLayerConfig{prefix, user, suffix}` (`docs/agenton/guide/index.md:45`). Live clients/sockets/handles stay outside Agenton in app-owned context managers; snapshots hold JSON-safe data only (`docs/agenton/guide/index.md:11`).

## Dify layers (`dify_agent.layers`)
| Layer | Type id / reserved name | Config highlights |
|---|---|---|
| Prompt | `plain.prompt`, conventional name `prompt` | `prefix`, `user`, `suffix` (`str \| list[str]`, default `[]`); empty/whitespace user prompt rejects the run (`docs/dify-agent/user-manual/prompt-layer/index.md:5`, `docs/dify-agent/user-manual/prompt-layer/index.md:17`) |
| Execution context | `dify.execution_context`, name `execution_context` | `tenant_id`, optional `user_id`, `invoke_from`, plus `app_id/workflow_id/workflow_run_id/node_id/node_execution_id/conversation_id/agent_id/agent_config_version_id/trace_id`; daemon URL/key stay server-side (`docs/dify-agent/user-manual/execution-context-layer/index.md:16`, `docs/dify-agent/user-manual/execution-context-layer/index.md:46`) |
| Plugin LLM | `dify.plugin.llm`, name `llm` | `plugin_id` (e.g. `langgenius/openai`), `model_provider`, `model`, `model_settings`, `context_window_tokens`; must `deps={"execution_context": "execution_context"}`; credentials resolved by Dify API, never from the request (`docs/dify-agent/user-manual/plugin-llm-layer/index.md:15`, `docs/dify-agent/user-manual/plugin-llm-layer/index.md:137`) |
| Plugin tools | `dify.plugin.tools` | `tools: list[DifyPluginToolConfig]` with per-tool `plugin_id/provider/tool_name/credential_type/credentials/runtime_parameters/parameters/parameters_json_schema`; Dify API prepares schemas, Agent validates/casts/invokes via daemon (`docs/dify-agent/user-manual/plugin-tool-layer/index.md:14`, `docs/dify-agent/user-manual/plugin-tool-layer/index.md:28`) |
| History | `pydantic_ai.history`, name `history` | No config, no deps, at most one; compaction target `min(floor(window*0.8), window-max_tokens)`; captured history (incl. `state="interrupted"` markers) is written back on success/failure/timeout/cancel (`docs/dify-agent/user-manual/history-layer/index.md:13`, `docs/dify-agent/user-manual/history-layer/index.md:40`) |
| Structured output | `dify.output`, name `output`, tool `final_output` | `json_schema` (top-level object), `description`, `strict`; no remote `$ref`, local refs only under `#/$defs/...`, no recursion; snapshots do not store the schema so resumes must resubmit it (`docs/dify-agent/user-manual/structured-output-layer/index.md:13`, `docs/dify-agent/user-manual/structured-output-layer/index.md:28`, `docs/dify-agent/user-manual/structured-output-layer/index.md:72`) |
| Ask-human | `dify.ask_human`, name `ask_human` | External deferred tool (`tool_name` default `ask_human`); limits `max_fields=8`, `max_actions=4`, `allowed_field_types=[paragraph, select]`, `allow_file_fields=False`, `max_markdown_chars=8000`, `max_question_chars=1000`; one deferred call per run; resume needs history layer + snapshot + `deferred_tool_results` (`docs/dify-agent/user-manual/ask-human-layer/index.md:8`, `docs/dify-agent/user-manual/ask-human-layer/index.md:20`, `docs/dify-agent/user-manual/ask-human-layer/index.md:111`) |
| Shell | `dify.shell`, name `shell` | `deps={execution_context, runtime}`; `cli_tools/env/secret_refs/redact_patterns`; consumes sibling `dify.runtime` lease, selects no backend (`docs/dify-agent/user-manual/shell-layer/index.md:3`, `docs/dify-agent/user-manual/shell-layer/index.md:21`, `docs/dify-agent/user-manual/shell-layer/index.md:31`) |
| Runtime | `dify.runtime`, name `runtime` | `config={"backend_binding_ref": "opaque-backend-binding-ref"}` only (`docs/dify-agent/concepts/runtime-resources/index.md:92`) |

Minimal model composition (`docs/dify-agent/user-manual/plugin-llm-layer/index.md:114`):

```python
composition = RunComposition(layers=[
    RunLayerSpec(name="prompt", type="plain.prompt", config=PromptLayerConfig(...)),
    RunLayerSpec(name="execution_context", type="dify.execution_context", config=DifyExecutionContextLayerConfig(...)),
    RunLayerSpec(name="llm", type="dify.plugin.llm",
                 deps={"execution_context": "execution_context"},
                 config=DifyPluginLLMLayerConfig(plugin_id="langgenius/openai", ...)),
])
```

History compaction before model requests: clear old tool results keeping the latest three pairs, then model-summarize older messages keeping the latest twenty plus the first user message (`docs/dify-agent/user-manual/history-layer/index.md:44`).

## Runtime resources and backends
Resource model (`docs/dify-agent/concepts/runtime-resources/index.md:5`): **Home Snapshot** (immutable Agent-owned Home), **Workspace** (mutable, product-scope owned), **Execution Binding** (one materialized participant: private Home + resumable session on a Workspace), **RuntimeLease** (operation-scoped access). `AgentWorkspaceBinding.id` is the participant/materialized-Home/session identity; one Agent may hold several Bindings in one Workspace (`docs/dify-agent/concepts/runtime-resources/index.md:12`).

Layer graph per request: `dify.execution_context` + `dify.runtime(opaque backend_binding_ref)` → `dify.shell`; `DifyRuntimeLayer` calls `acquire()` on open and `release()` on close, never creating/retiring resources or snapshotting SDK objects (`docs/dify-agent/concepts/runtime-resources/index.md:38`). Dify API is the lifecycle ledger (`agent_home_snapshots`, `agent_workspaces`, `agent_workspace_bindings`); Dify Agent holds no product DB and no persistent registry — Redis holds only observability run records/streams (`docs/dify-agent/concepts/runtime-resources/index.md:50`).

Backend contract (`dify-agent/src/dify_agent/runtime_backend/protocols.py:68`): `create_binding` (exact snapshot ref or deployment-default Home, never silent fallback), `acquire` (reactivate/verify, `BindingLostError` on confirmed loss, never synthesize replacement), `release` (close clients, may suspend, never delete), `destroy_binding` (honor `destroy_workspace`, never delete the source immutable snapshot).

| Backend | Snapshots | Bindings | Notes |
|---|---|---|---|
| Local | Supported | Supported, incl. default empty Homes, many Bindings per Workspace | Snapshot dir, materialized Home, Workspace are separate dirs (`docs/dify-agent/concepts/runtime-resources/index.md:207`) |
| E2B | Supported | Template-backed default Homes, no shared-Workspace attach | Binding+Workspace map to one E2B resource; `DIFY_AGENT_E2B_TEMPLATE=difys-default-team/dify-agent-local-sandbox` (`dify-agent/.example.env:53`, `dify-agent/src/dify_agent/runtime_backend/profile.py:30`) |
| Enterprise | Not implemented (fail fast) | Default-Home create/acquire/coupled destroy | Gateway endpoint/timeouts only (`dify-agent/src/dify_agent/runtime_backend/profile.py:59`) |
| OpenShell | Directory copies on operator shared volume | Image-backed default Homes, no shared attach | Requires gateway endpoint, non-empty `driver_config` mounting the shared snapshot volume, and shellctl auth token (`dify-agent/src/dify_agent/runtime_backend/profile.py:128`) |

Shell execution facts: commands start in `workspace_dir` with `HOME=home_dir` and `TMPDIR/TMP/TEMP=workspace_dir`; Agent Stub auth per job lasts five minutes; upload prints canonical `{"transfer_method": "tool_file", "reference": "dify-file-ref:..."}` plus short-lived `public_download_url`; server-side downloads use `dify-agent file upload --no-download-link` (reference only) (`docs/dify-agent/user-manual/shell-layer/index.md:55`, `docs/dify-agent/user-manual/shell-layer/index.md:75`).

File boundary: public APIs take product locators (Conversation / debug Build Draft / Workflow Node Execution), never Binding ids; private `POST /execution-bindings/files/{list,read,download}` acquire a fresh lease per call (`docs/dify-agent/concepts/runtime-resources/index.md:174`). Download deadline chain: CLI 180 s < `DIFY_AGENT_BINDING_FILE_DOWNLOAD_COMMAND_TIMEOUT_SECONDS=210` < API 240 s < `DIFY_AGENT_E2B_ACTIVE_TIMEOUT_SECONDS=3600` (`docs/dify-agent/concepts/runtime-resources/index.md:190`).

## Server configuration (flags)
`ServerSettings` reads `DIFY_AGENT_`-prefixed env plus `.env` / `dify-agent/.env` (`docs/dify-agent/guide/index.md:32`). Key rows (`docs/dify-agent/guide/index.md:43`, `dify-agent/.example.env:13`):

| Variable | Default | Meaning |
|---|---|---|
| `DIFY_AGENT_REDIS_URL` | `redis://localhost:6379/0` | Run records + event streams |
| `DIFY_AGENT_REDIS_PREFIX` | `dify-agent` | Redis key prefix |
| `DIFY_AGENT_SHUTDOWN_GRACE_SECONDS` | `30` | Drain wait before cancelling local runs |
| `DIFY_AGENT_RUN_RETENTION_SECONDS` | `7200` | Retain records/streams after last write |
| `DIFY_AGENT_RUN_EVENT_STREAM_MAX_LENGTH` | `5000` | Replayable events per Redis Stream |
| `DIFY_AGENT_STREAM_TEXT_DELTA_COALESCING_ENABLED` | `true` | `false` publishes every delta raw |
| `DIFY_AGENT_STREAM_TEXT_DELTA_FLUSH_INTERVAL_MS` | `100` | Soft debounce for text deltas |
| `DIFY_AGENT_STREAM_TEXT_DELTA_MAX_CHARS` | `4096` | Immediate flush threshold |
| `DIFY_AGENT_RUN_TIMEOUT_SECONDS` | `3600` | `agent.run(...)` wall-clock deadline (`agent_run_limit_exceeded`) |
| `DIFY_AGENT_API_TOKEN` | empty | Bearer for private control-plane routes |
| `DIFY_AGENT_PLUGIN_DAEMON_URL / _API_KEY` | `http://localhost:5002` / empty | Plugin daemon transport (server-side only) |
| `DIFY_AGENT_INNER_API_URL / _KEY` | `http://localhost:5001` / empty | Dify API `/inner/api/...`; key must equal `INNER_API_KEY_FOR_PLUGIN` |
| `DIFY_AGENT_RUNTIME_BACKEND` | `local` | `local\|enterprise\|e2b\|openshell` coherent profile |
| `DIFY_AGENT_STUB_API_BASE_URL` | empty | Sandbox-reachable Agent Stub root; empty disables stub env injection |
| `DIFY_AGENT_SANDBOX_FILES_BASE_URL` | empty | Sandbox-reachable Dify API for `/files/*` bytes |
| `DIFY_AGENT_STUB_UPLOAD_FILE_SIZE_LIMIT` | `50` | MiB; converted to signed-URL byte `max_size` |
| `DIFY_AGENT_SERVER_SECRET_KEY` | dev default | Root secret deriving Agent Stub JWE keys; replace in prod |
| `DIFY_AGENT_TRAJECTORY_ENABLED` | `false` | Opt-in separate Agent OTLP trajectory pipeline |

Get-started path: Python 3.12+, `uv`, Redis, reachable plugin daemon (`docs/dify-agent/get-started/index.md:7`); `uv sync --all-extras --all-groups`, `make serve` (port 8000) or `make dev` (reload), client via `Client(base_url).create_run()` + `stream_events()` (`docs/dify-agent/get-started/index.md:25`, `docs/dify-agent/get-started/index.md:116`).

## Agent Stub, client, storage, shellctl
- Agent Stub (`dify_agent.agent_stub`): sandbox-reachable HTTP API mounted on the server router plus a `dify-agent-stub-server` CLI; shell jobs receive `DIFY_AGENT_STUB_*` env with five-minute JWE auth (masked as `***` in model observations), file ops flow through signed Dify `/files/*` URLs (`dify-agent/pyproject.toml:17`, `dify-agent/src/dify_agent/server/app.py:152`, `docs/dify-agent/user-manual/shell-layer/index.md:75`).
- Python client (`dify_agent.client`): `create_run()`, `stream_events()` (SSE/poll), sync wrapper; examples cover plugin-backed runs, consumers, and SSE (`docs/dify-agent/examples/index.md:9`).
- Storage (`dify_agent.storage`): `RedisRunStore(redis, prefix, run_retention_seconds, run_event_stream_max_length)` persists run records and per-run Redis Streams; stream ids are the public poll/SSE replay cursors (`dify-agent/src/dify_agent/server/app.py:109`, `dify-agent/src/dify_agent/protocol/schemas.py:1`).
- shellctl (`src/shellctl`): data-plane SDK/protocols/shared schemas used by Local/E2B/OpenShell leases for commands, jobs, and bounded file inspection.

## Truncated sources (not guessed)
The chunk cut the bodies of these files, so claims above avoid their internals: `docs/dify-agent/concepts/runtime-resources/index.md`, `docs/dify-agent/guide/index.md`, `docs/dify-agent/guide/openshell.md`, `src/agenton/compositor/core.py`, `src/agenton/compositor/run.py`, `src/agenton/layers/base.py`, `src/dify_agent/adapters/llm/model.py`, `src/dify_agent/agent_stub/protocol/agent_stub.py`, `src/dify_agent/agent_stub/server/agent_stub_config.py`, `src/dify_agent/client/_client.py`, `src/dify_agent/layers/config/layer.py`, `src/dify_agent/layers/dify_plugin/tool_client.py`, `src/dify_agent/layers/dify_plugin/tools_layer.py`, `src/dify_agent/layers/knowledge/layer.py`, `src/dify_agent/layers/output/output_layer.py`, `src/dify_agent/layers/shell/layer.py`, `src/dify_agent/protocol/schemas.py` (tail), `src/dify_agent/runtime/run_scheduler.py`, `src/dify_agent/runtime/runner.py`, `src/dify_agent/runtime_backend/e2b.py`, `src/dify_agent/runtime_backend/enterprise.py`, `src/dify_agent/runtime_backend/local.py`, `src/dify_agent/runtime_backend/openshell.py`, `src/dify_agent/runtime_backend/profile.py` (tail), `src/dify_agent/server/binding_files.py`, `src/dify_agent/server/settings.py`, `src/dify_agent/storage/redis_run_store.py`, and most `tests/` bodies.

**Covers:** `dify-agent/.example.env`, `dify-agent/Dockerfile`, `dify-agent/Makefile`, `dify-agent/AGENTS.md`, `dify-agent/pyproject.toml`, `dify-agent/mkdocs.yml`, `dify-agent/docs/` (index, agenton guide, dify-agent concepts, get-started, guide, user-manual layers), `dify-agent/src/agenton/`, `dify-agent/src/agenton_collections/`, `dify-agent/src/dify_agent/protocol/`, `dify-agent/src/dify_agent/server/app.py`, `dify-agent/src/dify_agent/server/auth.py`, `dify-agent/src/dify_agent/runtime_backend/profile.py`, `dify-agent/src/dify_agent/runtime_backend/protocols.py`, `dify-agent/examples/`
