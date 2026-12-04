> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# src
**In one sentence:** `src/` is the core Python runtime of Solace Agent Mesh, hosting ADK agents, artifact backends, gateways, workflows, platform services, and shared A2A/common utilities.
## Key points
- Runs Google ADK schema migrations automatically on agent startup when `session_service.type: sql`, tracking history in the database and only adding missing columns/tables (`src/solace_agent_mesh/agent/adk/alembic/README:23-28`).
- Defines `AppLlmAgent(LlmAgent)` with a `host_component: Any = Field(None, exclude=True)` reference to the hosting `SamAgentComponent` and an overridden `_llm_flow` that swaps in the enterprise auth `request_processor` when available (`src/solace_agent_mesh/agent/adk/app_llm_agent.py:13-36`).
- Stores ADK artifacts in Azure Blob Storage via `AzureArtifactService(BaseArtifactService)` with key format `{app_name}/{user_id}/{session_id_or_user}/{filename}/{version}` and `Storage Blob Data Contributor` minimum role (`src/solace_agent_mesh/agent/adk/artifacts/azure_artifact_service.py:19-37`).
- Stores ADK artifacts on the local filesystem via `FilesystemArtifactService(BaseArtifactService)` with a companion `METADATA_FILE_SUFFIX = ".meta"` sidecar per version (`src/solace_agent_mesh/agent/adk/artifacts/filesystem_artifact_service.py:19-66`).
- Stores ADK artifacts in S3-compatible storage via `S3ArtifactService(BaseArtifactService)` with a raised `_DEFAULT_S3_POOL_SIZE = 200` default `max_pool_connections` for high-concurrency gateways (`src/solace_agent_mesh/agent/adk/artifacts/s3_artifact_service.py:24-89`).
- Streams thinking/reasoning tokens and fenced artifact blocks through ADK callbacks `process_thinking_content_callback` and `process_artifact_blocks_callback`, keyed by `METADATA_RESPONSE_KEY = "appended_artifact_metadata"` and `A2A_LLM_STREAM_CHUNKS_PROCESSED_KEY = "temp:llm_stream_chunks_processed"` (`src/solace_agent_mesh/agent/adk/callbacks.py:66-320`).
- Resolves `{{...}}` embeds in MCP tool parameters before invocation via `EmbedResolvingMCPTool(_BaseMcpToolClass)` with recursive `_resolve_embeds_recursively(..., max_depth: int = 10)` in `ResolutionMode.TOOL_PARAMETER` (`src/solace_agent_mesh/agent/adk/embed_resolving_mcp_toolset.py:36-249`).
- Truncated in chunk (contents visible only in part, not guessed): 112 files including `agent/adk/callbacks.py` tail, `agent/sac/component.py`, `agent/protocol/event_handlers.py`, `gateway/http_sse/component.py`, `gateway/base/component.py`, `workflow/dag_executor.py`, `common/a2a/*`, and all large router/service/tool files listed under Truncation note.
---
## ADK session migrations (`agent/adk/alembic/`)
Schema source verbatim (`src/solace_agent_mesh/agent/adk/alembic/README:84-88`):
```
- Module: `google.adk.sessions.database_session_service`
- Models: `StorageSession`, `StorageEvent`, `StorageAppState`, `StorageUserState`
```
`env.py` binds autogenerate to ADK metadata (`src/solace_agent_mesh/agent/adk/alembic/env.py:11-14`):
```
from google.adk.sessions.database_session_service import Base
target_metadata = Base.metadata
```
Both offline and online contexts use `version_table="alembic_version_adk"` (`src/solace_agent_mesh/agent/adk/alembic/env.py:22-47`); online mode reuses `config.attributes.get('connection', None)` and falls back to `engine_from_config` for CLI use.

| Item | Exact value |
|---|---|
| `alembic.ini` script location (`src/solace_agent_mesh/agent/adk/alembic.ini:8`) | `script_location = %(here)s/alembic` |
| `alembic.ini` DB URL (`src/solace_agent_mesh/agent/adk/alembic.ini:88`) | `sqlalchemy.url =` (empty; set programmatically at runtime) |
| `alembic.ini` path separator (`src/solace_agent_mesh/agent/adk/alembic.ini:73`) | `path_separator = os` |
| Migration revision (`src/solace_agent_mesh/agent/adk/alembic/versions/e2902798564d_adk_session_db_upgrade.py:17-31`) | `revision: str = 'e2902798564d'`, `down_revision = None`, adds `custom_metadata`, `usage_metadata`, `citation_metadata` `DynamicJSON` columns to `events` only `if not column_exists(...)` |
| Downgrade (`src/solace_agent_mesh/agent/adk/alembic/versions/e2902798564d_adk_session_db_upgrade.py:43-53`) | drops `citation_metadata`, `usage_metadata`, `custom_metadata` only `if column_exists(...)` |
| Manual ops (`src/solace_agent_mesh/agent/adk/alembic/README:68-82`) | `alembic upgrade head`, `alembic current`, `alembic history` from `src/solace_agent_mesh/agent/adk` |

## Host agent subclass (`agent/adk/app_llm_agent.py`)
Verbatim class header (`src/solace_agent_mesh/agent/adk/app_llm_agent.py:13-22`):
```
class AppLlmAgent(LlmAgent):
    host_component: Any = Field(None, exclude=True)
```
`host_component` is the `SamAgentComponent` that hosts the agent, excluded from Pydantic serialization, set post-init so tools/callbacks can reach host services. The `_llm_flow` property (`src/solace_agent_mesh/agent/adk/app_llm_agent.py:31-53`) calls `super()._llm_flow`, and only when `isinstance(llm_flow, SingleFlow)` replaces the entry `processor is auth_preprocessor.request_processor` with the enterprise `request_processor`; on `ImportError` it returns the standard parent flow.

## Artifact backends (`agent/adk/artifacts/`)
All three backends share the same contract and key layout.

| Backend | Constructor exact params | Key format | Versioning |
|---|---|---|---|
| `AzureArtifactService` (`src/solace_agent_mesh/agent/adk/artifacts/azure_artifact_service.py:37-117`) | `container_name: str`, `connection_string: str \| None = None`, `account_name: str \| None = None`, `account_key: str \| None = None` | `{app_name}/{user_id}/{session_id_or_user}/{filename}/{version}`; `user:`-prefixed files map to `{app_name}/{user_id}/user/{filename_clean}/{version}` | `save_artifact(*, app_name, user_id, session_id, filename, artifact) -> int` lists versions then `max(versions)+1`; `load_artifact(..., version: int \| None = None)` loads latest when `None`; `list_artifact_keys(*, app_name, user_id, session_id)` |
| `S3ArtifactService` (`src/solace_agent_mesh/agent/adk/artifacts/s3_artifact_service.py:64-159`) | `bucket_name: str`, `s3_client: BaseClient \| None = None`, `**kwargs` (honors caller `config`; else `Config(max_pool_connections=200)`) | identical `{app_name}/{user_id}/{session_id_or_user}/{filename}/{version}` with `user:` rule | identical `save_artifact` / `load_artifact` / `list_artifact_keys` signatures; `head_bucket` validates at init; `list_objects_v2` paginator for listing |
| `FilesystemArtifactService` (`src/solace_agent_mesh/agent/adk/artifacts/filesystem_artifact_service.py:31-105`) | `base_path: str` (abspath + `os.makedirs(..., exist_ok=True)`) | `{base_path}/{app_name}/{user_id}/{session_id_or_user}/{filename}/{version}` with `user:` routed under `.../user/`; components sanitized via `os.path.basename` | identical async signatures plus `delete_artifact(*, app_name, user_id, session_id, filename)`; metadata sidecar `{version}.meta` |

Verbatim details:
```
METADATA_FILE_SUFFIX = ".meta" (src/solace_agent_mesh/agent/adk/artifacts/filesystem_artifact_service.py:19)
_DEFAULT_S3_POOL_SIZE = 200 (src/solace_agent_mesh/agent/adk/artifacts/s3_artifact_service.py:24)
kwargs["config"] = Config(max_pool_connections=_DEFAULT_S3_POOL_SIZE) (src/solace_agent_mesh/agent/adk/artifacts/s3_artifact_service.py:89)
```
Unicode/metadata handling is identical across cloud backends: `unicodedata.normalize("NFKC", filename)` and `_sanitize_metadata_value(value)` via `value.encode("ascii", errors="backslashreplace").decode("ascii")` (`src/solace_agent_mesh/agent/adk/artifacts/azure_artifact_service.py:134-145`, `src/solace_agent_mesh/agent/adk/artifacts/s3_artifact_service.py:144-156`). Filesystem writes data + JSON `{"mime_type": ...}` metadata concurrently with `asyncio.gather(asyncio.to_thread(_write_data_file), asyncio.to_thread(_write_metadata_file))` and fsync, cleaning up partial files on failure (`src/solace_agent_mesh/agent/adk/artifacts/filesystem_artifact_service.py:146-187`).

## ADK callbacks (`agent/adk/callbacks.py`, visible head)
Constants verbatim (`src/solace_agent_mesh/agent/adk/callbacks.py:66-88`):
```
METADATA_RESPONSE_KEY = "appended_artifact_metadata"
A2A_LLM_STREAM_CHUNKS_PROCESSED_KEY = "temp:llm_stream_chunks_processed"
```
- `_parse_tags_param(tags_str: Optional[str]) -> List[str]` splits comma-separated tags, trims, drops empties (`src/solace_agent_mesh/agent/adk/callbacks.py:94-104`).
- `_resolve_early_embeds_in_chunk(chunk, callback_context, host_component, log_identifier) -> str` resolves only `EARLY_EMBED_TYPES` with `resolution_mode=ResolutionMode.ARTIFACT_STREAMING` and returns the chunk unresolved on error or parser-bug fallback (`src/solace_agent_mesh/agent/adk/callbacks.py:126-179`).
- `process_thinking_content_callback(callback_context, llm_response, host_component)` publishes `ThinkingContentData(content, is_complete)` signals and strips thinking parts from `LlmResponse` so they do not enter the main text stream (`src/solace_agent_mesh/agent/adk/callbacks.py:204-287`).
- `process_artifact_blocks_callback(callback_context, llm_response, host_component)` delegates streaming fenced-block parsing to a `FencedBlockStreamParser` kept in session state under `parser_state_key = "fenced_block_parser"` (`src/solace_agent_mesh/agent/adk/callbacks.py:320-334`).

## Embed-resolving MCP toolset (`agent/adk/embed_resolving_mcp_toolset.py`, visible head)
- `_get_base_mcp_toolset_class() -> tuple[type[MCPToolset], bool]` and `_get_base_mcp_tool_class()` try enterprise `McpToolsetWithManifest` / `McpToolWithManifest` and fall back to ADK `MCPToolset` / `MCPTool` with a `supports_tool_config` flag (`src/solace_agent_mesh/agent/adk/embed_resolving_mcp_toolset.py:36-77`).
- `EmbedResolvingMCPTool(_BaseMcpToolClass).__init__(original_mcp_tool: MCPTool, tool_config: dict | None = None, credential_manager: CredentialManager | None = None)` copies `_mcp_tool` / `_mcp_session_manager` / auth fields (`src/solace_agent_mesh/agent/adk/embed_resolving_mcp_toolset.py:140-177`).
- `_resolve_embeds_recursively(data, context, log_identifier, current_depth: int = 0, max_depth: int = 10)` handles `str | list | dict`, resolving strings containing `EMBED_DELIMITER_OPEN` with `types_to_resolve=EARLY_EMBED_TYPES.union(LATE_EMBED_TYPES)` and `resolution_mode=ResolutionMode.TOOL_PARAMETER` (`src/solace_agent_mesh/agent/adk/embed_resolving_mcp_toolset.py:179-249`).

## Broader `src/` layout (headers only; large bodies truncated)
Chunk headers confirm 409 source files under `src/solace_agent_mesh/` in `agent/`, `common/`, `core_a2a/`, `gateway/`, `services/platform/`, `shared/`, `tools/web_search/`, `workflow/` (chunk header index). Fully visible small files not detailed above include `src/__init__.py`, `agent/adk/artifacts/__init__.py`, `agent/adk/alembic/script.py.mako`, `agent/proxies/{a2a,base}/__init__.py`, `agent/testing/__init__.py`, `agent/tools/__init__.py`, `agent/tools/registry.py`, `agent/utils/__init__.py`, and gateway/platform `alembic.ini` files. All 112 files named in the truncation scan were cut mid-body in the chunk and are not summarized beyond their headers; see Truncation note in Key points.

**Covers:** `src/__init__.py`, `src/solace_agent_mesh/agent/adk/alembic/README`, `src/solace_agent_mesh/agent/adk/alembic/env.py`, `src/solace_agent_mesh/agent/adk/alembic/script.py.mako`, `src/solace_agent_mesh/agent/adk/alembic/versions/e2902798564d_adk_session_db_upgrade.py`, `src/solace_agent_mesh/agent/adk/alembic.ini`, `src/solace_agent_mesh/agent/adk/app_llm_agent.py`, `src/solace_agent_mesh/agent/adk/artifacts/__init__.py`, `src/solace_agent_mesh/agent/adk/artifacts/azure_artifact_service.py`, `src/solace_agent_mesh/agent/adk/artifacts/filesystem_artifact_service.py`, `src/solace_agent_mesh/agent/adk/artifacts/s3_artifact_service.py`, `src/solace_agent_mesh/agent/adk/callbacks.py` (head), `src/solace_agent_mesh/agent/adk/embed_resolving_mcp_toolset.py` (head)
