[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Src
**In one sentence:** `src/google/adk` is the whole ADK framework package — agents, the `Runner` runtime, sessions/state, tools, events, models, memory, workflow, A2A bridge, CLI, and integrations — re-exported through lazy package `__init__` files.
## Key points
- The top-level package lazily re-exports exactly five names (`Agent`, `Context`, `Event`, `Runner`, `Workflow`) via a `_LAZY_MEMBERS` map and `_lazy.accessors`, so heavy submodules import on first attribute access (src/google/adk/__init__.py:30-40).
- The `agents` subpackage lazily exposes `Agent`/`LlmAgent`, `BaseAgent`, `SequentialAgent`, `ParallelAgent`, `LoopAgent`, `ManagedAgent`, `InvocationContext`, `RunConfig`, and per-type `*Config` classes (src/google/adk/agents/__init__.py:43-83).
- The runtime lives in `runners.py`, which wires together `BaseAgent`, `InvocationContext`, `RunConfig`, `BaseSessionService`, `BaseArtifactService`, `BaseMemoryService`, `BaseCredentialService`, `PluginManager`, and `Event`/`EventActions` (src/google/adk/runners.py:40-64).
- `Session` is a Pydantic model with `id`, `app_name`, `user_id`, `state`, `events`, `last_update_time`, plus a private `_storage_update_marker` used for stale-session detection (src/google/adk/sessions/session.py:30-76).
- `State` scopes keys with the exact prefixes `app:`, `user:`, `temp:`, and any key containing `:` bypasses schema validation (src/google/adk/sessions/state.py:76-79).
- `ToolContext` is a plain alias of agents `Context` (`ToolContext = Context`), with `AuthCredential`/`AuthHandler`/`AuthConfig` available only through lazy `__getattr__` re-exports (src/google/adk/tools/tool_context.py:28-41).
- The A2A bridge isolates the a2a-sdk 0.3.x vs 1.x divergence in `a2a/_compat.py` behind an `IS_A2A_V1` import-time flag and version-agnostic `make_*`/`is_*` part helpers, and prefixes ADK metadata keys with `adk_` (src/google/adk/a2a/converters/utils.py:21).
- The workflow engine persists node status as integers (`INACTIVE = 0` … `CANCELLED = 6`) where existing numbers must never be reused, and triggers carry exactly `input`, `use_sub_branch`, `branch` (src/google/adk/workflow/_node_status.py:31-49; src/google/adk/workflow/_trigger.py:32-44).
---
## Package entrypoint and lazy exports
`src/google/adk/__init__.py:30-36` defines the whole public surface:
```
_LAZY_MEMBERS: dict[str, str] = {
    'Agent': '.agents.llm_agent',
    'Context': '.agents.context',
    'Event': '.events.event',
    'Runner': '.runners',
    'Workflow': '.workflow',
}
```
`__version__` comes from `version.py` (src/google/adk/__init__.py:30), whose only payload is (src/google/adk/version.py:17):
```
__version__ = "2.11.0"
```
Resolution is delegated to the shared helper (src/google/adk/utils/_lazy.py:26-31):
```
def accessors(
    module_globals: dict[str, Any],
    members: Mapping[str, str],
) -> tuple[Callable[[str], Any], Callable[[], list[str]]]:
```
The same pattern repeats in `agents`, `artifacts`, `auth`, `sessions`, `memory`, and `workflow` `__init__` files: a `TYPE_CHECKING` import block plus `_LAZY_MEMBERS` plus `__getattr__, __dir__ = _lazy.accessors(globals(), _LAZY_MEMBERS)` (src/google/adk/agents/__init__.py:43-83; src/google/adk/artifacts/__init__.py:21-54).
## Agents
`agents/__init__.py` maps `Agent` to `.llm_agent` and exposes the orchestrator trio `SequentialAgent`, `ParallelAgent`, `LoopAgent`, plus `ManagedAgent`, `McpInstructionProvider`, `InvocationContext`, `RunConfig`, and `BaseAgentConfig`/`LlmAgentConfig`/`LoopAgentConfig`/`ParallelAgentConfig`/`SequentialAgentConfig` (src/google/adk/agents/__init__.py:43-83). The chunk shows only the header of `llm_agent.py` (1376 lines), `base_agent.py` (812 lines), `context.py` (898 lines), and `invocation_context.py` (716 lines) — all four were cut (see Truncated list), so no claims about their internals are made here.
## Runner runtime
`src/google/adk/runners.py` (2448 lines, cut — see below) opens by importing the full runtime seam: `BaseAgent`, `ContextCacheConfig`, `InvocationContext`, `new_invocation_context_id`, the `FINISH_TASK_*` constants, `RunConfig`, `BaseArtifactService`, `BaseCredentialService`, `StaleSessionError`/`SessionNotFoundError`, abort/rewind helpers, `internal_metadata`, `Event`/`EventActions`, `LiveRequestQueue`, `BaseMemoryService`, `BasePlugin`/`PluginManager`, `BaseSessionService`/`GetSessionConfig`, `Session`, `BaseToolset`, and `_lazy` (src/google/adk/runners.py:40-64). It is the only top-level module file alongside `version.py` in `src/google/adk/`.
## Sessions, state, artifacts, memory
`Session` fields with exact names and defaults (src/google/adk/sessions/session.py:30-76):
| Field | Type / default |
|---|---|
| `id` | `str` |
| `app_name` | `str` |
| `user_id` | `str` |
| `state` | `dict[str, Any]`, `default_factory=dict` |
| `events` | `list[Event]`, `default_factory=list` |
| `last_update_time` | `float = 0.0` |
| `_storage_update_marker` | `PrivateAttr(default=None)` |
`sessions/__init__.py` eagerly exports `BaseSessionService`, `Session`, `State`, `StateSchemaError` and lazily resolves `InMemorySessionService`, `VertexAiSessionService`, and (behind the `sqlalchemy` extra) `DatabaseSessionService` (src/google/adk/sessions/__init__.py:28-46). `State` scope prefixes are exactly (src/google/adk/sessions/state.py:76-78):
| Constant | Value |
|---|---|
| `APP_PREFIX` | `"app:"` |
| `USER_PREFIX` | `"user:"` |
| `TEMP_PREFIX` | `"temp:"` |
`artifacts/__init__.py` eagerly exports `BaseArtifactService` and lazily resolves `FileArtifactService`, `GcsArtifactService`, `InMemoryArtifactService` (src/google/adk/artifacts/__init__.py:21-54). `memory/__init__.py` eagerly exports `BaseMemoryService` and lazily resolves `InMemoryMemoryService`, `SqliteMemoryService`, `VertexAiMemoryBankService`, `VertexAiRagMemoryService` (src/google/adk/memory/__init__.py:26-40). `file_artifact_service.py`, `gcs_artifact_service.py`, `database_session_service.py`, `sqlite_session_service.py`, `vertex_ai_session_service.py`, and `vertex_ai_memory_bank_service.py` were all cut (see below).
## Tools
`tools/__init__.py` documents its own rule in a comment: new tools must be added to the `_LAZY_MAPPING` to avoid expensive imports, with eager top imports allowed only for tools without third-party dependencies (src/google/adk/tools/__init__.py:40-44). `BaseTool` declares the exact class attributes (src/google/adk/tools/base_tool.py:58-72):
```
class BaseTool(ABC):
  name: str
  description: str
  is_long_running: bool = False
  _defers_response: bool = False
```
`ToolContext` is literally an alias, not a subclass (src/google/adk/tools/tool_context.py:28):
```
ToolContext = Context
```
The `tools/` tree holds 169 files in this chunk (function, MCP, OpenAPI, BigQuery/Bigtable/Spanner, computer-use, data-agent, retrieval, model-consult, spanner, pubsub, skill-toolset, and others); most large ones (`function_tool.py`, `agent_tool.py`, `mcp_session_manager.py`, `mcp_tool.py`, `mcp_toolset.py`, `skill_toolset.py`, `data_agent_tool.py`, `load_artifacts_tool.py`, `rest_api_tool.py`, `tool_auth_handler.py`) were cut (see below).
## Events and errors
`events/__init__.py` exports exactly three names (src/google/adk/events/__init__.py:17-22):
```
from .event import Event
from .event_actions import EventActions
from .request_input import RequestInput
__all__ = ['Event', 'EventActions', 'RequestInput',]
```
`Event` itself carries workflow node metadata via a `NodeInfo` model whose docstring fixes the path format `"A/B"` for a node B under workflow A (src/google/adk/events/event.py:30-42). `errors/__init__.py` exports exactly `InvocationNotFoundError` and `StaleSessionError` (src/google/adk/errors/__init__.py:17-22).
## A2A bridge
`a2a/agent/config.py` defines the remote-agent seam with exact field names (src/google/adk/a2a/agent/config.py:47-59, 141-142):
| Model | Fields |
|---|---|
| `ParametersConfig` | `request_metadata: dict[str, Any] \| None = None`, `client_call_context` |
| `RequestInterceptor` | `before_request`, `after_request` |
| `A2aCardRequestConfig` | `headers: dict[str, str] \| None = None` |
| `CardRequestInterceptor` | `before_request` returning per-invocation card config |
| `A2aRemoteAgentConfig` | `a2a_message_converter`, `a2a_task_converter`, `a2a_status_update_converter`, `a2a_artifact_update_converter`, `a2a_part_converter`, `request_interceptors`, `card_request_interceptors`, `forward_session_id_as_context_id: bool = False` |
The context-id codec is `ADK/<app_name>/<user_id>/<session_id>` with percent-encoding and `/` separator, reversible via `_to_a2a_context_id(app_name, user_id, session_id)` / `_from_a2a_context_id(context_id)` returning `(None, None, None)` on mismatch (src/google/adk/a2a/converters/utils.py:22-69). `a2a/_compat.py` (1308 lines), `a2a/agent/_remote_a2a_agent.py` (2194 lines), `a2a/converters/event_converter.py` (611 lines), `a2a/converters/to_adk_event.py` (742 lines), `a2a/executor/a2a_agent_executor.py` (351 lines), and `a2a/utils/agent_card_builder.py` (716 lines) were cut (see below).
## Workflow engine
`NodeStatus` values are frozen because they persist in resumable sessions (src/google/adk/workflow/_node_status.py:24-49):
| Member | Value |
|---|---|
| `INACTIVE` | 0 |
| `PENDING` | 1 |
| `RUNNING` | 2 |
| `COMPLETED` | 3 |
| `WAITING` | 4 |
| `FAILED` | 5 |
| `CANCELLED` | 6 |
`Trigger` has exactly three fields (src/google/adk/workflow/_trigger.py:30-44): `input: Any = None`, `use_sub_branch: bool = False`, `branch: str | None = None`. `workflow/__init__.py` lazily exposes `BaseNode`, `START`, `NodeTimeoutError`, `FunctionNode`, `DEFAULT_ROUTE`, `Edge`, `JoinNode`, `Node`, `node`, `RetryConfig`, `Workflow` (src/google/adk/workflow/__init__.py:31-58). `_dynamic_node_scheduler.py`, `_function_node.py`, `_llm_agent_wrapper.py`, `_node_runner.py`, `_node_runner_utils.py`, `_workflow.py`, `_rehydration_utils.py`, and `_replay_manager.py` were cut (see below).
## Other modules present (headers only)
The chunk also contains `apps/` (6 files), `auth/` (26), `cli/` (183, incl. the `browser/` bundle), `code_executors/` (10), `dependencies/` (8), `environment/` (3), `evaluation/` (63), `examples/` (5), `features/` (3), `flows/llm_flows` (54), `integrations/` (125), `labs/` (10), `live/` (15), `models/` (19), `optimization/` (9), `planners/` (4), `platform/` (5), `plugins/` (15), `skills/` (6), `telemetry/` (21), and `utils/` (34). Beyond the files quoted above, their bodies were sampled only at header level for this page; the dedicated per-area pages cover them.
## Truncated in this chunk — files cut, contents not claimed
The chunk replaces these bodies with `... (truncated, N more characters)`, so nothing beyond their visible headers is stated: `a2a/_compat.py`, `a2a/agent/_remote_a2a_agent.py`, `a2a/converters/event_converter.py`, `a2a/converters/part_converter.py` (tail 68 chars), `a2a/converters/to_adk_event.py`, `a2a/executor/a2a_agent_executor.py` (tail), `a2a/utils/agent_card_builder.py`, `agents/_managed_agent.py`, `agents/base_agent.py`, `agents/config_agent_utils.py`, `agents/config_schemas/AgentConfig.json`, `agents/context.py`, `agents/invocation_context.py`, `agents/llm_agent.py`, `agents/run_config.py` (tail), `apps/compaction.py`, `artifacts/file_artifact_service.py`, `artifacts/gcs_artifact_service.py`, `auth/_kms_encryptor.py` (tail), `auth/auth_credential.py` (tail), `auth/auth_handler.py` (tail), `auth/credential_manager.py` (tail), `runners.py`, `sessions/database_session_service.py`, `sessions/in_memory_session_service.py` (tail), `sessions/migration/migrate_from_sqlalchemy_pickle.py` (tail), `sessions/schemas/v0.py` (tail), `sessions/sqlite_session_service.py`, `sessions/vertex_ai_session_service.py`, `workflow/_dynamic_node_scheduler.py`, `workflow/_function_node.py`, `workflow/_llm_agent_wrapper.py`, `workflow/_node_runner.py`, `workflow/_node_runner_utils.py`, `workflow/_workflow.py`, `workflow/utils/_rehydration_utils.py`, `workflow/utils/_replay_manager.py`, plus cut tails in `flows/`, `models/` (`anthropic_llm.py`, `apigee_llm.py`, `gemini_llm_connection.py`, `google_llm.py`, `interactions_utils.py`, `lite_llm.py`, `llm_request.py`, `_fallback_model.py`, `gemini_context_cache_manager.py`, `gemma_llm.py`), `telemetry/` (`tracing.py`, `_instrumentation.py`, `_metrics.py`, `_experimental_semconv.py`, `_gcp_resource.py`, `_agent_engine_metric_exporter.py`, `context.py`, `google_cloud.py`), `tools/` (`skill_toolset.py`, `mcp_session_manager.py`, `mcp_tool.py`, `mcp_toolset.py`, `session_context.py`, `data_agent_tool.py`, `rest_api_tool.py`, `tool_auth_handler.py`, `function_tool.py`, `agent_tool.py`, `_automatic_function_calling_util.py`, `_function_parameter_parse_util.py`, `_function_tool_declarations.py`, `_google_credentials.py`, `load_artifacts_tool.py`, `spanner/search_tool.py`, `spanner/utils.py`, `spanner/metadata_tool.py`, `set_model_response_tool.py`, `model_consult/_advisor.py`, `model_consult/_context.py`, `model_consult/_model_consult_tool.py`, `openapi_tool/auth/auth_helpers.py`, `openapi_spec_parser/operation_parser.py`, `application_integration_tool` clients/toolset, `apihub_client.py`, `computer_use_toolset.py`, `discovery_engine_search_tool.py`, `googleapi_to_openapi_converter.py`), `evaluation/`, `integrations/`, `live/_live_llm_flow.py`, `memory/_sqlite_memory_service.py`, `memory/vertex_ai_memory_bank_service.py`, `memory/vertex_ai_rag_memory_service.py`, `plugins/`, `optimization/`, `skills/_utils.py`, `utils/streaming_utils.py`, `utils/_schema_utils.py`, `code_executors/container_code_executor.py` (tail), `code_executors/gke_code_executor.py` (tail), many `cli/` files (`cli_deploy.py`, `cli_tools_click.py`, `dev_server.py`, `fast_api.py`, `api_server.py`, `agent_test_runner.py`, `_dev_deploy.py`, `cli.py`, `cli_eval.py`, `service_registry.py`, `trigger_routes.py`, `agent_loader.py`, `service_factory.py`, `local_storage.py`, `recordings_plugin.py`, `conformance/cli_test.py`, `built_in_agents` assistants/tools), and the minified `cli/browser/` bundle (`chunk-*.js`, `index.html`, `polyfills-*.js`, `styles-*.css`).
**Covers:** `src/google/adk/__init__.py`, `src/google/adk/version.py`, `src/google/adk/runners.py`, `src/google/adk/agents/`, `src/google/adk/sessions/`, `src/google/adk/artifacts/`, `src/google/adk/memory/`, `src/google/adk/events/`, `src/google/adk/errors/`, `src/google/adk/tools/` (entrypoint, `base_tool.py`, `tool_context.py`), `src/google/adk/a2a/` (entrypoint, `agent/config.py`, `converters/utils.py`), `src/google/adk/workflow/`, `src/google/adk/utils/_lazy.py`, with header-level presence of `apps/`, `auth/`, `cli/`, `code_executors/`, `dependencies/`, `environment/`, `evaluation/`, `examples/`, `features/`, `flows/`, `integrations/`, `labs/`, `live/`, `models/`, `optimization/`, `planners/`, `platform/`, `plugins/`, `skills/`, `telemetry/`.
