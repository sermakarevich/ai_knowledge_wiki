> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# src
**In one sentence:** `src/agency_swarm/` is the whole framework runtime — `Agency` orchestration over `communication_flows`, `Agent` execution on the OpenAI Agents SDK, `SendMessage`/`Handoff` inter-agent tools, flat message storage, and FastAPI/MCP/realtime/UI integrations.
## Key points
- The package entrypoint auto-loads `.env` and re-exports the public surface (`Agency`, `Agent`, `BaseTool`, `SendMessage`, `run_fastapi`/`run_mcp`/`run_realtime`, `Runner`, SDK utilities) with lazy optional imports for `LitellmModel`, `IPythonInterpreter`, and OpenClaw (`src/agency_swarm/__init__.py:15`, `src/agency_swarm/__init__.py:73-121`, `src/agency_swarm/__init__.py:242-293`).
- `Agency` orchestrates registered `Agent` instances from positional entry points plus `communication_flows`, applying shared instructions/tools/folders/MCP servers, thread management, and persistence hooks (`src/agency_swarm/agency/core.py:394-411`, `src/agency_swarm/agency/core.py:434-451`, `src/agency_swarm/agency/setup.py:1198-1200`, `src/agency_swarm/agency/setup.py:1301-1335`).
- Communication flows accept `(Agent, Agent)`, `(Agent, Agent, tool_class)`, `AgentFlow`, and `(AgentFlow, tool_class)` entries, normalized by `parse_agent_flows` and `normalize_parse_agent_flows_result`, with `AgentFlow` building chains via `>`/`<` operators (`src/agency_swarm/agency/flow_compat.py:560-566`, `src/agency_swarm/agency/setup.py:1198-1298`, `src/agency_swarm/agent/agent_flow.py:2004-2050`).
- `Agent` subclasses `agents.Agent` as `Agent(BaseAgent[MasterContext])`, is stateless per-run via `AgencyContext`/`MasterContext`, defaults `model` to `"gpt-6-luna"`, and runs through a framework `Runner` subclass that preserves system-reminder boundaries (`src/agency_swarm/agent/core.py:3416-3429`, `src/agency_swarm/agent/constants.py:2415`, `src/agency_swarm/agent/runner.py:6256-6257`, `src/agency_swarm/context.py:8484-8503`).
- Inter-agent messaging is synchronous `SendMessage(FunctionTool)` with `recipient_agent`/`message`/`additional_instructions` schema plus `Handoff`, backed by per-pair threads in a shared flat `MessageStore`/`ThreadManager` keyed by `agent`/`callerAgent` (`src/agency_swarm/tools/send_message.py:21452-21477`, `src/agency_swarm/tools/send_message.py:21506-21533`, `src/agency_swarm/utils/thread.py:29979-30003`, `src/agency_swarm/utils/thread.py:30118-30193`).
- Runtime services surround the core: `MasterContext` + `AgencyContext`/`AgentRuntimeState`, `AttachmentManager`/`AgentFileManager`, `AgencySession` SDK session adapter, `BaseTool` Pydantic tools, `CompositeRunHooks`/`PersistenceHooks`, `AfterEveryUserMessage`/`EveryNToolCalls` reminders, and usage/model utilities (`src/agency_swarm/context.py:8484-8503`, `src/agency_swarm/agent/context_types.py:2501-2568`, `src/agency_swarm/agent/agency_session.py:1815-1830`, `src/agency_swarm/tools/base_tool.py:19084-19018`, `src/agency_swarm/hooks.py:8543-8600`, `src/agency_swarm/reminders.py:18050-18104`).
- Serving and operating surfaces are `run_fastapi` (agencies/tools, token auth, CORS, AGUI/realtime/logging/OAuth options), `run_mcp`, `run_realtime`/realtime agency/XAI model, MCP OAuth stack, message/streaming helpers, `cli` (`import_tool`/`migrate_agent`), and `ui` demos/generators/templates (`src/agency_swarm/integrations/fastapi.py:8853-8871`, `src/agency_swarm/__init__.py:80-82`, `src/agency_swarm/agency/visualization.py:1459-1566`, `src/agency_swarm/cli/main.py:7817-7940`, `src/agency_swarm/ui/demos/agentswarm_cli.py:23514-23900`).
---
## Package entrypoint
Re-export hub plus `.env` autoload and lazy optional dependencies:
```python
# Automatically load environment variables from .env when the package is imported
load_dotenv(override=True)
```
```python
from .agency.core import Agency  # noqa: E402
from .agent.core import AgencyContext, Agent  # noqa: E402
from .agent.execution_streaming import StreamingRunResponse  # noqa: E402
from .agent.runner import Runner, run_state_from_json, run_state_to_json  # noqa: E402
from .context import MasterContext  # noqa: E402
from .hooks import PersistenceHooks  # noqa: E402
from .integrations.fastapi import run_fastapi  # noqa: E402
from .integrations.mcp_server import run_mcp  # noqa: E402
from .integrations.realtime import run_realtime  # noqa: E402
```
```python
def __getattr__(name: str):
    """Provide helpful error messages for optional dependencies."""
```
Cited: `src/agency_swarm/__init__.py:15` (`08-src.md:15`), `src/agency_swarm/__init__.py:73-121` (`08-src.md:73-121`), `src/agency_swarm/__init__.py:242-293` (`08-src.md:242-293`).
## Agency orchestration
Main class and package split:
```python
class Agency:
    """
    Orchestrates a collection of `Agent` instances based on a communication flow.
```
```python
# Export the main Agency class and type aliases
from .core import Agency, CommunicationFlowEntry
```
Cited: `src/agency_swarm/agency/core.py:394` (`08-src.md:394`), `src/agency_swarm/agency/__init__.py:312` (`08-src.md:312`).
### `Agency.__init__` signature (exact parameter names)
```python
def __init__(
    self,
    *entry_point_agents: Agent,
    communication_flows: list[CommunicationFlowEntry] | None = None,
    name: str | None = None,
    shared_instructions: str | None = None,
    shared_tools: list[Tool | type[BaseTool]] | None = None,
    shared_tools_folder: str | None = None,
    shared_files_folder: str | None = None,
    shared_mcp_servers: list[Any] | None = None,
    send_message_tool_class: type | None = None,
    load_threads_callback: ThreadLoadCallback | None = None,
    save_threads_callback: ThreadSaveCallback | None = None,
    user_context: dict[str, Any] | None = None,
    randomize_agent_voices: bool = False,
    voice_random_seed: int | None = None,
    oauth_token_path: str | None = None,
):
```
Cited: `src/agency_swarm/agency/core.py:434-451` (`08-src.md:434-451`).
| Parameter | Meaning in chunk |
|---|---|
| `*entry_point_agents` | Positional `Agent` instances serving as entry points (`08-src.md:461`) |
| `communication_flows` | `(Agent, Agent)` / `(Agent, Agent, type)` / `AgentFlow` / `(AgentFlow, type)`; default `None` (`08-src.md:462-469`) |
| `name` | Display name for the agency (`08-src.md:470`) |
| `shared_instructions` | Direct text or file path prepended to all agents' prompts (`08-src.md:471-473`) |
| `shared_tools` / `shared_tools_folder` / `shared_files_folder` / `shared_mcp_servers` | Tools/classes, tool folder, files folder, MCP servers added to all agents (`08-src.md:474-478`) |
| `send_message_tool_class` | Fallback `SendMessage` tool when flows specify none (`08-src.md:479-480`) |
| `load_threads_callback` / `save_threads_callback` | Load/save conversation threads (`08-src.md:481-482`) |
| `user_context` | Deprecated; use per-run `context_override` (`08-src.md:483-484`) |
| `randomize_agent_voices` / `voice_random_seed` | Deterministic realtime voice assignment; only entry voice heard on a call (`08-src.md:485-488`) |
| `oauth_token_path` | Base dir for OAuth tokens; defaults to `~/.agency-swarm/mcp-tokens` or `$AGENCY_SWARM_MCP_CACHE_DIR` (`08-src.md:489-490`) |
### Flow compat and setup
```python
CommunicationFlowEntry = (
    tuple[Agent, Agent]  # Basic (sender, receiver) pair
    | tuple[AgentFlow, type]  # Agent flow with tool class
    | tuple[Agent, Agent, type]  # Individual (sender, receiver, tool_class)
    | tuple[Agent, Agent, list[type] | tuple[type, ...]]  # Individual pair with multiple tool classes
    | AgentFlow  # Standalone agent flow (uses default tool)
)
```
```python
def normalize_parse_agent_flows_result(result: object) -> ParseAgentFlowsResult:
    """Accept legacy local patches that still return the old two-value shape."""
```
```python
def parse_agent_flows(
    agency: "Agency", communication_flows: list["CommunicationFlowEntry"]
) -> tuple[list[tuple[Agent, Agent]], dict[tuple[str, str], list[type]], set[tuple[str, str]]]:
```
Cited: `src/agency_swarm/agency/flow_compat.py:560-599` (`08-src.md:560-599`), `src/agency_swarm/agency/setup.py:1198-1213` (`08-src.md:1198-1213`).
```python
def register_all_agents_and_set_entry_points(
    agency: "Agency", defined_entry_points: list[Agent], defined_communication_flows: list[tuple[Agent, Agent]]
) -> None:
```
```python
def configure_agents(agency: "Agency", defined_communication_flows: list[tuple[Agent, Agent]]) -> None:
```
Cited: `src/agency_swarm/agency/setup.py:1301-1353` (`08-src.md:1301-1353`).
### Responses, helpers, user context, visualization
`get_response` resolves recipient (default first entry point), merges OAuth/hook context, attaches persistent MCP servers, and delegates to `target_agent.get_response` (`08-src.md:968-1055`):
```python
async def get_response(
    agency: "Agency",
    message: str | list[TResponseInputItem],
    recipient_agent: str | Agent | None = None,
    context_override: dict[str, Any] | None = None,
    hooks_override: RunHooks | None = None,
    run_config: RunConfig | None = None,
    file_ids: list[str] | None = None,
    additional_instructions: str | None = None,
    agency_context_override: "AgencyContext | None" = None,
    **kwargs: Any,
) -> RunResult:
```
Helpers include `assign_random_agent_voices`, `read_instructions`, `run_fastapi(host="127.0.0.1", port=8000, ...)`, `build_fastapi_agencies`, `resolve_agent` (`08-src.md:628-792`). Deprecated `Agency(user_context=...)`/`Agency.user_context` shim warns toward `context_override`/`MasterContext` (`08-src.md:1386-1433`). Visualization emits ReactFlow graph via `get_agency_graph(include_tools=True)`, `get_metadata`, `visualize(output_file="agency_visualization.html", include_tools=True, open_browser=True)`, `tui`/`terminal_demo`, `copilot_demo` (`08-src.md:1459-1640`).
## Agent runtime
```python
class Agent(BaseAgent[MasterContext]):
    """
    Agency Swarm Agent: Extends the base `agents.Agent` with capabilities for
    multi-agent collaboration within an `Agency`.
```
```python
FRAMEWORK_DEFAULT_MODEL = "gpt-6-luna"
```
```python
class Runner(SDKRunner):
    """``agents.Runner`` with the Agency Swarm reminder boundary applied locally."""
```
Cited: `src/agency_swarm/agent/core.py:3416-3429` (`08-src.md:3416-3429`), `src/agency_swarm/agent/constants.py:2415` (`08-src.md:2415`), `src/agency_swarm/agent/runner.py:6256-6257` (`08-src.md:6256-6257`).
### `Agent.__init__` Agency Swarm params (exact names)
`def __init__(self, **kwargs: Any):` normalizes, validates, separates SDK vs framework kwargs, and sets up file/tool managers (`08-src.md:3458-3538`):
| Param | Default / note in chunk |
|---|---|
| `name` | Required (`08-src.md:3463`) |
| `instructions` | `str \| Path \| None` system prompt or file path (`08-src.md:3464`) |
| `description` | Role description for send_message/handoff generation (`08-src.md:3465`) |
| `files_folder` | Agent file dir; `*_vs_<vector_store_id>` auto-attaches vector store + `FileSearchTool` (`08-src.md:3466-3467`) |
| `tools_folder` / `schemas_folder` | Auto tool discovery / OpenAPI schema dir (`08-src.md:3468-3470`) |
| `api_headers` / `api_params` | Per-schema headers/params keyed by schema filename (`08-src.md:3471-3474`) |
| `conversation_starters` / `quick_replies` / `cache_conversation_starters` | Starter prompts; cache flag for `.agency_swarm` cache (`08-src.md:3475-3477`) |
| `include_search_results` | Default `False` (`08-src.md:3480-3481`) |
| `include_web_search_sources` | Default `True` (`08-src.md:3482-3483`) |
| `validation_attempts` | Default `1` (`08-src.md:3484`) |
| `raise_input_guardrail_error` | Default `False` (`08-src.md:3485-3486`) |
| `voice` | Realtime entry-agent voice; only entry voice heard (`08-src.md:3487-3488`) |
| `system_reminders` | Transient pre-model-call reminders; `EveryNToolCalls` per-agent/per-run counting (`08-src.md:3489-3492`) |
| `handoff_reminder` | Default `Transfer completed. You are {recipient_agent_name}. Please continue the task.` (`08-src.md:3493-3494`) |
| `model` | Defaults to `"gpt-6-luna"` (`08-src.md:3497-3498`) |
Agent domain helpers live in `src/agency_swarm/agent/__init__.py:1689-1723` (`Execution`, `register_subagent`, `add_tool`, `load_tools_from_folder`, init/normalization functions). Chain syntax:
```python
class AgentFlow:
    """
    Represents a flow of agents created with the > or < operators for communication flows.
```
Cited: `src/agency_swarm/agent/agent_flow.py:1993-1999` (`08-src.md:1993-1999`).
### Execution, session, files, reminders
- `execution.py` / `execution_helpers.py` / `execution_guardrails.py` / `execution_streaming.py` / `execution_stream_persistence.py` / `execution_stream_response.py` drive runs, streaming, and persistence (`08-src.md:3542-5080` chunk headers; bodies truncated in chunk).
- `AgencySession(SessionABC)` binds one `(agent, sender_name)` slice of the shared store, with `session_id = f"{agent.name}:{sender_name or 'user'}"` (`08-src.md:1815-1872`).
- `AttachmentManager` sorts `file_ids` into PDF/image/CodeInterpreter paths and cleans temp container files (`08-src.md:2097-2253`); `AgentFileManager`/`file_sync.py` manage folders/vector stores (`08-src.md:5080-5678` headers).
- `Runner.run(starting_agent, input, *, context, max_turns, hooks, run_config, ...)` applies reminder boundary and Codex input rewrite (`08-src.md:6259-6328`, `08-src.md:2338-2371`).
- Reminders:
```python
class SystemReminder:
    """Base class for system reminder triggers."""
```
```python
@dataclass(frozen=True, slots=True)
class AfterEveryUserMessage(SystemReminder):
```
```python
@dataclass(frozen=True, slots=True)
class EveryNToolCalls(SystemReminder):
```
Cited: `src/agency_swarm/reminders.py:18050-18104` (`08-src.md:18050-18104`); normalization via `normalize_system_reminders` (`08-src.md:18107-18132`).
## Tools
```python
class BaseTool(BaseModel, ABC, metaclass=BaseToolMeta):
```
```python
class ToolConfig:
    strict: bool = False
```
Cited: `src/agency_swarm/tools/base_tool.py:19084-19018` (`08-src.md:19084-19018`).
| Flag | Meaning |
|---|---|
| `ToolConfig.strict` | Default `False` (`08-src.md:18995-19001`) |
| `ToolConfig.one_call_at_a_time` | One-call-at-a-time per agent; concurrent calls error until completion (`08-src.md:19015-19017`) |
Inter-agent tool:
```python
class SendMessage(FunctionTool):
    """
    Use this tool to facilitate direct, synchronous communication between specialized agents within your agency.
```
```python
def __init__(
    self,
    sender_agent: "Agent",
    recipients: dict[str, "Agent"] | None = None,
    runtime_state: "AgentRuntimeState | None" = None,
    name: str = "send_message",
):
```
Core schema keys are `recipient_agent`, `message`, `additional_instructions` with `required: ["recipient_agent", "message", "additional_instructions"]` and `additionalProperties: False` (`08-src.md:21506-21533`). Subclass extension supports `ExtraParams` / `extra_params_model` / inline fields (`08-src.md:21535-21576`). Cited: `src/agency_swarm/tools/send_message.py:21452-21494` (`08-src.md:21452-21494`). `ToolFactory`, `tool_factory_utils` (base adapter, file loader, langchain, MCP, OpenAPI importer/exporter, schema inspector), `function_tool_compat.normalize_function_tool`, MCP manager/persistence/binding/OAuth bridge, concurrency manager, and built-ins (`IPythonInterpreter`, `LoadFileAttachment`, `PersistentShellTool`, `PresentFiles`) are listed at `08-src.md:18792-22729` headers.
## Shared context, hooks, messages, streaming
```python
@dataclass
class MasterContext:
    """Shared context object passed around during agent runs via agents.Runner.
```
Fields: `thread_manager`, `agents: dict[str, "Agent"]`, `user_context`, `agent_runtime_state`, `current_agent_name`, `shared_instructions`, `_current_agent_run_id`, `_parent_run_id`, `_is_streaming`, `_system_reminder_role`, `streaming_context`, `_sub_agent_raw_responses`, plus `get(key, default)`/`set(key, value)` (`08-src.md:8483-8524`). `AgencyContext` wraps `agency_instance`, `thread_manager`, `runtime_state: AgentRuntimeState`, callbacks, `shared_instructions`, with `subagents` compat property (`08-src.md:2541-2568`); `AgentRuntimeState` holds `tool_concurrency_manager`, `subagents`, `send_message_tools`, OAuth MCP caches, `pending_per_thread`, `handoffs`, `pending_lock` (`08-src.md:2500-2538`).
```python
class CompositeRunHooks(RunHooks):
    """Compose multiple run hooks into one SDK-compatible RunHooks object."""
```
```python
class PersistenceHooks(RunHooks):
    """Custom `RunHooks` implementation for loading and saving `ThreadManager` state.
```
Cited: `src/agency_swarm/hooks.py:8543-8648` (`08-src.md:8543-8648`).
`messages/` provides `MessageFormatter`/`MessageFilter`, Codex role rewrite, and `sanitize_store_false_responses_input` (`08-src.md:16699-17528` headers); `streaming/` provides `EventStreamMerger`, `StreamIdNormalizer`, `patch_litellm_thinking_blocks` (`08-src.md:18135-18792` headers).
## Thread storage
```python
@dataclass
class MessageStore:
    """Flat storage for all messages across all agents.
```
```python
class ThreadManager:
    """Manages flat message storage with persistence.
```
```python
ThreadLoadCallback = Callable[[], list[TResponseInputItem]]
ThreadSaveCallback = Callable[[list[TResponseInputItem]], None]
```
Key semantics: `callerAgent=None` selects the shared user thread; named caller selects the bidirectional pair thread; `get_conversation_history(agent, caller_agent)`, `get_all_messages()`, `pop_message_for_pair`, `remove_messages_for_pair`, `init_messages`, `clear`, `_save_messages` (`08-src.md:30174-30253`). Cited: `src/agency_swarm/utils/thread.py:29979-30145` (`08-src.md:29979-30145`).
## Integrations, MCP, realtime, CLI, UI, utils
```python
def run_fastapi(
    agencies: Mapping[str, Callable[..., Agency]] | None = None,
    tools: list[type[FunctionTool]] | None = None,
    host: str = "127.0.0.1",
    port: int = 8000,
    server_url: str | None = None,
    app_token_env: str = "APP_TOKEN",
    return_app: bool = False,
    cors_origins: list[str] | None = None,
    enable_agui: bool = False,
    enable_logging: bool = False,
    logs_dir: str = "activity-logs",
    allowed_local_file_dirs: list[str] | None = None,
    enable_realtime: bool = False,
    realtime_options: dict[str, Any] | None = None,
    oauth_registry: OAuthStateRegistry | None = None,
    oauth_user_id_dependency: OAuthUserIdDependency | None = None,
    verify_oauth_callback_user: bool = False,
):
```
Cited: `src/agency_swarm/integrations/fastapi.py:8853-8871` (`08-src.md:8853-8871`).
| Flag | Default / note |
|---|---|
| `host` | `"127.0.0.1"` loopback; `"0.0.0.0"` binds all interfaces (`08-src.md:8883-8885`) |
| `port` | `8000` (`08-src.md:8857`) |
| `app_token_env` | `"APP_TOKEN"`; unset disables auth with warning (`08-src.md:8859-8967`) |
| `server_url` | Defaults to `http://{host}:{port}` (`08-src.md:8886-8975`) |
| `enable_logging` / `logs_dir` | File logging off by default; dir `activity-logs` (`08-src.md:8889-8895`) |
| `allowed_local_file_dirs` | Omitted disables local file access (`08-src.md:8896-8899`) |
| `enable_realtime` / `realtime_options` | Websocket endpoints mirroring `run_realtime` (`08-src.md:8900-8903`) |
| `oauth_registry` / `oauth_user_id_dependency` / `verify_oauth_callback_user` | In-memory default registry; dependency required for OAuth agencies; callback verify defaults `False` (`08-src.md:8904-8918`) |
Other surfaces (headers at cited chunk lines; large bodies truncated in chunk): `integrations/mcp_server.py:13939`, `integrations/realtime.py:14831`, `realtime/agency.py:17537`, `realtime/xai_model.py:17760`, `mcp/oauth*.py:15516-16699`, `agents/openclaw.py:7559`, `cli/main.py:7817` + `import_tool.py:7721` + `migrate_agent.py:7940`, `ui/core/*:22745-23514`, `ui/demos/*:23514-27287`, `ui/generators/html_generator.py:27287`, `utils/*:28243-30256` (citation extractor, model/openrouter helpers, serialization, usage tracking).
### Truncation notice
The chunk embeds full text for small modules but marks large modules with `(truncated, N more characters)` excerpts; do not infer beyond the visible excerpt for: `agency/core.py` (`08-src.md:547`), `agency/responses.py` (`08-src.md:1111`), `agency/setup.py` (`08-src.md:1380`), `agent/agency_session.py` (`08-src.md:1974`), `agent/core.py` (`08-src.md:3539`), plus other `agent/execution*`, `agent/file_manager.py`, `agent/*cache/streaming*`, `integrations/*`, and `ui/*` sections that carry the same marker.
**Covers:** `src/agency_swarm/__init__.py`, `src/agency_swarm/agency/`, `src/agency_swarm/agent/`, `src/agency_swarm/agents/`, `src/agency_swarm/cli/`, `src/agency_swarm/context.py`, `src/agency_swarm/hooks.py`, `src/agency_swarm/integrations/`, `src/agency_swarm/mcp/`, `src/agency_swarm/messages/`, `src/agency_swarm/realtime/`, `src/agency_swarm/reminders.py`, `src/agency_swarm/streaming/`, `src/agency_swarm/tools/`, `src/agency_swarm/ui/`, `src/agency_swarm/utils/`
