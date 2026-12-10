> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# src

**In one sentence:** `src/` is the whole Langflow product tree — FastAPI backend (`src/backend/base/langflow/`), core engine `src/lfx/`, React frontend `src/frontend/`, provider bundles `src/bundles/`, Python SDK `src/sdk/`, and Stepflow bridge `src/langflow-stepflow/`.

## Key points

- `src/backend/base/langflow/__init__.py:199` bridges legacy `langflow.components.*` imports to `lfx.components.*` via `_LangflowComponentsAliasFinder` (`src/backend/base/langflow/__init__.py:220`) with `_PACKAGE_OVERRIDES = {"knowledge_bases": "files_and_knowledge"}` (`src/backend/base/langflow/__init__.py:238`), plus explicit `langflow.base/inputs/schema/template` mappings (`src/backend/base/langflow/__init__.py:323`).
- `src/backend/base/langflow/__main__.py:569` computes workers as `(cpu_count() * 2) + 1`, pins `DIRECT_UVICORN_PLATFORMS = ("Windows", "Darwin")` (`src/backend/base/langflow/__main__.py:580`), clamps uvicorn workers to 1 on those platforms (`src/backend/base/langflow/__main__.py:588`), and guards multi-worker bypass with `MULTI_WORKER_BYPASS_ENV_VAR` (`src/backend/base/langflow/__main__.py:655`).
- `src/backend/base/langflow/main.py:1` builds the FastAPI app with `CORSMiddleware`, `RequestCancelledMiddleware`, `JavaScriptMIMETypeMiddleware`, `ContentSizeLimitMiddleware`, and an enterprise lifespan-hook registry (`startup`/`shutdown`) that logs and never blocks OSS boot.
- `src/backend/base/langflow/agentic/` is the Assistant plane: `api/router.py:1007` gates execution with `require_agentic_experience` + `require_agentic_component_admin`, `api/schemas.py:1330` defines `AssistantRequest`, and `api/files_router.py:845` serves sandboxed files via `get_file(*, current_user, path, download)`.
- `src/lfx/src/lfx/` is the extractable core engine — `base/agents/`, `base/data/`, `base/knowledge_bases/backends/`, `components/`, `graph/`, `services/` — with `base/agents/agent.py:443`, `base/data/base_file.py:1050`, and `base/composio/composio_base.py:2661` among the largest modules.
- `src/frontend/` is a React 19 + Vite app (`src/frontend/package.json:1`, `name: langflow`, `version: 1.12.5`): `src/frontend/src/App.tsx:8` toggles dark mode and mounts `RouterProvider`, with flow canvas under `src/frontend/src/components`, `src/frontend/src/pages`, `src/frontend/src/stores`, and `@xyflow/react ^12.3.6`.
- `src/bundles/` holds per-provider component packs as a manifest-less metapackage (`src/bundles/lfx-bundles/pyproject.toml:1`, `name = "lfx-bundles"`, `version = "1.1.36"`), `src/sdk/src/langflow_sdk/__init__.py:1` exports sync/async REST clients, and `src/langflow-stepflow/src/langflow_stepflow/__init__.py:8` exports `LangflowConverter` (`__version__ = "0.1.0"`).

---

## Backend entry and compatibility (`src/backend/base/langflow/__init__.py`, `__main__.py`, `main.py`)

Backwards-compat loader (`src/backend/base/langflow/__init__.py:199`):

```python
class _LangflowComponentsAliasLoader(importlib.abc.Loader):
    def create_module(self, spec):
        return importlib.import_module(self.lfx_name)
    def exec_module(self, module):
        return None
```

Finder (`src/backend/base/langflow/__init__.py:220`):

```python
_BRIDGE_PREFIX = "langflow.components"
_LFX_PREFIX = "lfx.components"
_PACKAGE_OVERRIDES = {
    "knowledge_bases": "files_and_knowledge",
}
```

Explicit mappings include (`src/backend/base/langflow/__init__.py:323`):

```python
"langflow.base": "lfx.base",
"langflow.inputs": "lfx.inputs",
"langflow.inputs.inputs": "lfx.inputs.inputs",
"langflow.schema": "lfx.schema",
"langflow.template": "lfx.template",
```

CLI launch (`src/backend/base/langflow/__main__.py:569`):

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

```python
MULTI_WORKER_BYPASS_ENV_VAR = "LANGFLOW_DANGEROUSLY_ALLOW_MULTI_WORKER_WITHOUT_SHARED_QUEUE"
```

`build_direct_uvicorn_kwargs(*, host, port, log_level, workers, loop, ssl_cert_file_path, ssl_key_file_path, system=None, trust_proxy=False)` (`src/backend/base/langflow/__main__.py:608`) pins `reload: False`, `forwarded_allow_ips: "*" if trust_proxy else ""`, and `reset_contextvars: True`. `ProcessManager` (`src/backend/base/langflow/__main__.py:504`) handles `SIGTERM`/`SIGINT` and joins the webapp process with `timeout=30`.

`main.py` (`src/backend/base/langflow/main.py:1`, 1288 lines) wires `FastAPI`, `CORSMiddleware`, `add_pagination`, `setup_llm_caching`, OpenTelemetry instrumentation, `RequestCancelledMiddleware` (returns `499` on disconnect), `JavaScriptMIMETypeMiddleware`, `ContentSizeLimitMiddleware`, plugin routes via `load_plugin_routes`, and lifespan startup (`initialize_services`, starter projects, `init_mcp_servers`) / teardown (`teardown_services`, `cleanup_mcp_sessions`).

## Agentic assistant (`src/backend/base/langflow/agentic/`)

Gate dependencies (`src/backend/base/langflow/agentic/api/deps.py:18`):

```python
ASSISTANT_ADMIN_ONLY_DETAIL = "The Langflow Assistant is restricted to administrators on this server."
def require_agentic_experience() -> None: ...
def enforce_agentic_component_admin(*, is_superuser: bool) -> None: ...
def require_agentic_component_admin(current_user: CurrentActiveUser) -> None: ...
```

Schemas (`src/backend/base/langflow/agentic/api/schemas.py:30`):

```python
class AssistantRequest(BaseModel):
    flow_id: str
    component_id: str | None = None
    field_name: str | None = None
    input_value: str | None = None
    max_retries: int | None = Field(None, ge=1, le=5)
    model_name: str | None = None
    provider: str | None = None
    session_id: str | None = None
    history_limit: int | None = Field(None, ge=0, le=100)
    iterations_limit: int | None = Field(None, ge=1, le=200)
```

`StepType` (`src/backend/base/langflow/agentic/api/schemas.py:1292`) is a `Literal` of `generating`, `generating_component`, `generating_plan`, `generating_flow`, `orchestrating`, `generation_complete`, `extracting_code`, `validating`, `validated`, `validation_failed`, `retrying`, `searching_components`, `building_flow`, `flow_built`, `flow_build_failed`, `flow_proposal_ready`, `generating_document`, `document_ready`.

Sandboxed file endpoint (`src/backend/base/langflow/agentic/api/files_router.py:799`):

```python
router = APIRouter(prefix="/agentic", tags=["Agentic"], include_in_schema=False)
_MAX_PATH_LENGTH = 1024
async def get_file(*, current_user: CurrentActiveUser,
    path: Annotated[str, Query(min_length=1, max_length=_MAX_PATH_LENGTH)],
    download: Annotated[bool, Query()] = False) -> Response: ...
```

It rejects absolute paths, drive letters, `..` segments, and null bytes before delegating to `FileSystemToolComponent._validate_path`, maps escapes to `404`, oversize to `413`, binary to `415`, and audits `agentic.files.read`.

Session reset (`src/backend/base/langflow/agentic/api/sessions_router.py:1416`):

```python
router = APIRouter(prefix="/agentic/sessions", tags=["agentic"], include_in_schema=False)
@router.post("/reset")
async def reset_session(*, current_user: CurrentActiveUser,
    session_id: Annotated[str | None, Query(max_length=128)] = None) -> dict: ...
```

It calls `clear_session_history(user_id, session_id)` and `clear_user_components(user_id=user_id)` and returns `{"status": "ok", "components_cleared": <int>, "session_id": <str|null>}`.

Flows (`src/backend/base/langflow/agentic/flows/__init__.py:1703`): `translation_flow`, `flow_builder_assistant` (handles `build_flow` + `manage_files`), `LangflowAssistant.json`. Exports `get_flow_builder_graph` / `get_translation_flow_graph` (`src/backend/base/langflow/agentic/flows/__init__.py:1715`). Shared model config (`src/backend/base/langflow/agentic/flows/model_config.py:1944`):

```python
def build_model_config(provider: str, model_name: str) -> list[dict]: ...
```

Helpers: `assistant_workspace.py:2228` `resolve_assistant_fs_root() -> Path | None` with `BASE_DIR_ENV = "LANGFLOW_FS_TOOL_BASE_DIR"` (`src/backend/base/langflow/agentic/helpers/assistant_workspace.py:2211`) and default `~/.langflow/fs_tool/fs_sandbox`; `code_extraction.py:2261` patterns `PYTHON_CODE_BLOCK_PATTERN`, `FLOW_JSON_BLOCK_PATTERN`, `GENERIC_CODE_BLOCK_PATTERN` with `extract_python_code(text)` / `extract_flow_json(text)`; `code_security.py:2355` `DANGEROUS_CALLS` bans `exec`, `eval`, `compile`, `__import__`, `globals`, `locals`, `open`, `breakpoint`.

## REST API and services (`src/backend/base/langflow/api/`, `services/`)

`api/router.py` (171 lines), `api/build.py` (1176 lines), `api/v1/endpoints.py` (2096 lines), `api/v1/flows.py` (1517 lines), `api/v1/chat.py` (1336 lines), `api/v1/knowledge_bases.py` (2289 lines), `api/v1/deployments.py` (1837 lines), `api/v1/a2a.py` (975 lines) (`src/backend/base/langflow/api/router.py:1`, `src/backend/base/langflow/api/v1/endpoints.py:1`, `src/backend/base/langflow/api/v1/knowledge_bases.py:1`). Auth/share surface: `api/v1/authz_roles.py` (516 lines), `authz_role_assignments.py` (497 lines), `authz_teams.py` (523 lines), `authz_shares.py` (634 lines) (`src/backend/base/langflow/api/v1/authz_roles.py:1`).

MCP helpers under `api/utils/mcp/` (`config_utils.py` 589 lines, `flow_secrets.py` 470 lines); KB helpers `api/utils/kb_helpers.py` (1153 lines), `knowledge_base_service.py` (654 lines) (`src/backend/base/langflow/api/utils/kb_helpers.py:1`).

## Migrations (`src/backend/base/langflow/alembic/`)

`alembic/env.py` (196 lines) sets `VERSION_TABLE = "alembic_version"`, a `NAMING_CONVENTION` (`ix_`/`uq_`/`ck_`/`fk_`/`pk_`), `target_metadata = SQLModel.metadata`, `include_name()` to skip non-Langflow tables, offline/online runners, PostgreSQL advisory locking (`lock_key = 11223344`), and SQLite `PRAGMA busy_timeout = 60000` handling (`src/backend/base/langflow/alembic/env.py:1`). Guide `DB-MIGRATION-GUIDE.MD` (514 lines); `migration_validator.py` (379 lines); `expand_compat.py` (110 lines).

## Core engine (`src/lfx/src/lfx/`)

Top groups (812 files under `src/lfx/src/lfx`): `base/agents/` (`agent.py` 443 lines, `events.py` 587 lines), `base/data/` (`base_file.py` 1050 lines), `base/knowledge_bases/backends/` (`opensearch.py` 797 lines, `postgres.py` 786 lines), `base/composio/` (`composio_base.py` 2661 lines), `components/` (core nodes), `graph/`, `services/`, `interface/`, `log/`, `cli/` (`src/lfx/src/lfx/base/agents/agent.py:1`, `src/lfx/src/lfx/base/data/base_file.py:1`, `src/lfx/src/lfx/base/composio/composio_base.py:1`). Asset `lfx/_assets/stable_hash_history.json` (2161 lines).

## Provider bundles (`src/bundles/`)

| Bundle dir | Content |
|---|---|
| `src/bundles/lfx-bundles/src/lfx_bundles/` | ~294 long-tail provider packs (`agentql`, `chroma`, `composio`, `elastic`, `groq`, `notion`, `nvidia`, `tavily`, `youtube`, …) (`src/bundles/lfx-bundles/src/lfx_bundles/agentql/agentql_api.py:1`) |
| `src/bundles/google/src/`, `azure/`, `amazon/`, `openai/`, `ollama/`, `datastax/`, `ibm/`, `confluent/`, `oracle/`, `docling/`, `firecrawl/`, `cohere/`, `valkey/`, `vllm/` | first-party/partner packs, each `src/` + `tests/` |

Metapackage contract (`src/bundles/lfx-bundles/pyproject.toml:1`):

```toml
name = "lfx-bundles"
version = "1.1.36"
requires-python = ">=3.10,<3.15"
dependencies = ["lfx>=1.12.4,<2.0.0"]
```

Per-provider extras expose third-party SDKs (`agentql = []`, `chroma = ["chromadb>=1.0.0,<2.0.0", ...]`, `all` / `all-no-torch` aggregates generated by `scripts/migrate/consolidate_bundles.py`).

## Frontend (`src/frontend/`)

Manifest (`src/frontend/package.json:1`):

```json
"name": "langflow",
"version": "1.12.5",
"engines": { "node": ">=20.19.0" }
```

Key deps: `react ^19.2.1`, `react-router-dom ^7.18.2`, `@xyflow/react ^12.3.6`, `zustand ^4.5.2`, `@tanstack/react-query ^5.49.2`, `zod ^3.23.8` (`src/frontend/package.json:52`). Scripts: `start: vite`, `build: vite build`, `test: jest`, `type-check: tsc --noEmit`, `storybook dev -p 6006` (`src/frontend/package.json:130`).

Shell (`src/frontend/src/App.tsx:1`):

```tsx
export default function App() {
  const dark = useDarkStore((state) => state.dark);
  return (
    <Suspense fallback={<LoadingPage />}>
      <RouterProvider router={router} />
    </Suspense>
  );
}
```

Layout: `src/frontend/src/components/` (631 files), `src/frontend/src/pages/` (458 files), `src/frontend/src/icons/` (401 files), `src/frontend/src/controllers/`, `src/frontend/src/modals/`, `src/frontend/src/stores/`, `src/frontend/src/hooks/`, `src/frontend/src/types/`, `CustomNodes/`, `CustomEdges/` (`src/frontend/src/CustomEdges/index.tsx:1` defines `DefaultEdge`).

## SDK (`src/sdk/src/langflow_sdk/`)

Entry (`src/sdk/src/langflow_sdk/__init__.py:1`):

```python
from langflow_sdk._async_client import AsyncClient, AsyncLangflowClient
from langflow_sdk.client import Client, LangflowClient
```

Models (`models.py` 342 lines): `Flow`, `FlowCreate`, `FlowUpdate`, `Project`, `ProjectCreate`, `ProjectUpdate`, `ProjectWithFlows`, `RunOutput`, `RunRequest`, `RunResponse`, `StreamChunk` (`src/sdk/src/langflow_sdk/models.py:1`). Clients: `_async_client.py` (424 lines) `AsyncLangflowClient(base_url, api_key=None, timeout, httpx_client=None)` with `list_flows(*, folder_id, remove_example_flows, components_only, get_all, header_flows, page=1, size=50)`; `client.py` (412 lines) sync twin; `_client_common.py` (212 lines); `environments.py` (256 lines); `serialization.py` (225 lines) `flow_to_json`, `normalize_flow`, `normalize_flow_file` (`src/sdk/src/langflow_sdk/_async_client.py:58`).

## Stepflow bridge (`src/langflow-stepflow/`)

Package (`src/langflow-stepflow/src/langflow_stepflow/__init__.py:1`):

```python
from .translation.translator import LangflowConverter
__version__ = "0.1.0"
```

`translation/dependency_analyzer.py:12` `DependencyAnalyzer.build_dependency_graph(edges)` / `get_execution_order(dependencies)` (Kahn's algorithm, raises `ValueError` on cycles); `translation/known_components.py:22` maps `code_hash -> KnownComponent(code_hash, module, aliases)`; `translation/translator.py` (463 lines); `worker/` (`base_executor.py` 341 lines, `custom_code_executor.py` 396 lines, `handlers/`) (`src/langflow-stepflow/src/langflow_stepflow/translation/dependency_analyzer.py:12`).

## Tests

`src/backend/tests/` (909 files: `unit/`, `integration/`, `data/`, `locust/`, `test_migrations/`), `src/lfx/tests/` (495 files: `unit/`, `integration/`, `data/`, `fixtures/`), `src/frontend/tests/` (294 files: `core/`, `utils/`, `extended/`, `a11y/`, `assets/`, `fixtures/`), per-bundle `tests/`, `src/sdk/tests/`, `src/langflow-stepflow/tests/` (`unit/`, `integration/`) (`src/backend/tests/unit:1`, `src/lfx/tests/unit:1`, `src/frontend/tests/core:1` — directory groupings per chunk headings).

**Truncated in chunk:** the chunk carries 1218 truncation markers; full bodies are not visible for the large files cited above, including `src/backend/base/langflow/__init__.py` (309 lines), `src/backend/base/langflow/__main__.py` (1332 lines), `src/backend/base/langflow/agentic/api/router.py` (504 lines), `src/backend/base/langflow/agentic/flows/TranslationFlow.json` (1376 lines), `src/backend/base/langflow/agentic/flows/flow_builder_assistant.py` (632 lines), `src/backend/base/langflow/agentic/helpers/code_security.py` (2317 lines), `src/backend/base/langflow/agentic/services/assistant_service.py` (1700 lines), `src/backend/base/langflow/main.py` (1288 lines), and `src/backend/base/langflow/api/v1/endpoints.py` (2096 lines) — claims above use only their visible excerpts plus headings/line-counts.

**Covers:** `src/backend/.gitignore`, `src/backend/base/langflow/` (`__init__.py`, `__main__.py`, `main.py`, `agentic/api/`, `agentic/flows/`, `agentic/helpers/`, `agentic/mcp/`, `agentic/services/`, `agentic/utils/`, `api/`, `api/v1/`, `alembic/`), `src/lfx/src/lfx/` (`base/`, `components/`, `graph/`, `services/`, `cli/`, `_assets/`), `src/frontend/` (`src/App.tsx`, `src/components/`, `src/pages/`, `src/stores/`, `package.json`, `index.html`), `src/bundles/` (`lfx-bundles/`, `google/`, `azure/`, `amazon/`, `openai/`, `ollama/`, `datastax/`, `ibm/`, `confluent/`, `oracle/`, `docling/`), `src/sdk/src/langflow_sdk/`, `src/langflow-stepflow/src/langflow_stepflow/`, `src/backend/tests/`, `src/lfx/tests/`, `src/frontend/tests/`
