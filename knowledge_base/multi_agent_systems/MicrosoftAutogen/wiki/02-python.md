> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Python
**In one sentence:** The `python/` tree is the main AutoGen implementation, organized as a single `uv` workspace with `autogen-core`, `autogen-agentchat`, `autogen-ext`, and `autogen-studio` packages plus benchmarks, samples, docs sources, and shared dev tooling.
## Key points
- The directory is a single `uv` workspace containing `packages/autogen-core`, `packages/autogen-agentchat`, `packages/autogen-ext`, and `packages/autogen-studio` (08-python.md:199-204).
- `autogen-core` provides the agent runtime, model, tool, workbench, memory, and tracing interfaces and reference implementations (08-python.md:201).
- `autogen-agentchat` provides single and multi-agent workflows (teams, chat agents) built on top of `autogen-core` (08-python.md:202).
- `autogen-ext` provides ecosystem integrations, e.g. `autogen-ext[openai]` provides the OpenAI model client (08-python.md:203).
- `autogen-studio` is the web-based IDE for building and running AutoGen agents, served as a FastAPI app with `ui --port/--appdir` launch flags (08-python.md:204, 08-python.md:81363-81400).
- Development runs on `uv sync --all-extras` plus `poe` tasks (`format`, `lint`, `test`, `mypy`, `pyright`, `docs-build`, `samples-code-check`, or all via `poe check`) (08-python.md:212-262).
- The tree also ships `agbench` benchmarking, `magentic-one-cli`, `autogen-test-utils`, `component-schema-gen`, a `pyautogen` shim, `samples/`, `templates/new-package/`, and the Sphinx docs site under `python/docs/` (08-python.md:17887-17920, 08-python.md:115539-116020, 08-python.md:3308-3360).
---
## Workspace root — dev guide and shared tooling
Covers `python/README.md`, `python/pyproject.toml`, `python/shared_tasks.toml`, `python/run_task_in_pkgs_if_exist.py`, `python/fixup_generated_files.py`, `python/check_md_code_blocks.py`, `python/templates/` (08-python.md:190-415, 08-python.md:116189-116340, 08-python.md:125381-125460, 08-python.md:116341-116418, 08-python.md:17887-17920, 08-python.md:417-502).

Verbatim excerpts:

```
This directory works as a single `uv` workspace containing all project packages, including: (08-python.md:199)
```

```
uv sync --all-extras (08-python.md:215)
source .venv/bin/activate (08-python.md:216)
poe check (08-python.md:217)
```

```
def extract_python_code_blocks(markdown_file_path: str) -> List[Tuple[str, int]]: (08-python.md:436)
```

```
def discover_projects(workspace_pyproject_file: Path) -> List[Path]: (08-python.md:116349)
```

| Task / config | Verbatim value |
|---|---|
| Workspace members | `members = ["packages/*"]` with `exclude = ["packages/autogen-magentic-one"]` (08-python.md:116230-116232) |
| Workspace sources | `autogen-agentchat`, `autogen-core`, `autogen-ext`, `autogen-test-utils`, `autogenstudio`, `agbench` each `{ workspace = true }` (08-python.md:116234-116240) |
| Format | `poe format` (08-python.md:250) |
| Lint | `poe lint` (08-python.md:251) |
| Test | `poe test` (08-python.md:252) |
| Type checks | `poe mypy`, `poe pyright` (08-python.md:253-254) |
| Docs | `poe docs-build`, `poe docs-check`, `poe docs-clean`, `poe docs-check-examples`, `poe docs-serve` (08-python.md:255-259) |
| Samples | `poe samples-code-check` for `python/samples` (08-python.md:260) |
| New package | `cookiecutter ./templates/new-package/` after `uv sync --python 3.12` (08-python.md:409-413) |
| Generated-proto fixup | `fixup_generated_files.py` rewrites `import agent_worker_pb2` / `import cloudevent_pb2` to relative `from . import ...` in 8 files under `packages/autogen-ext/.../runtimes/grpc/protos/` (08-python.md:17887-17915) |
| Markdown checker rule | `extract_python_code_blocks` only type-checks blocks importing `autogen_agentchat`, `autogen_core`, or `autogen_ext`, running `pyright` on a temp file (08-python.md:468-480) |

## autogen-core — runtime, messaging, and base abstractions
Covers `python/packages/autogen-core/src/autogen_core/` (`__init__.py`, `_agent*.py`, `_base_agent.py`, `_routed_agent.py`, `_subscription.py`, `_topic.py`, `_component_config.py`, `models/`, `tools/`, `memory/`, `model_context/`, `code_executor/`, `_telemetry/`, `logging.py`) and `tests/` (08-python.md:32525-32616, 08-python.md:32617-32830, 08-python.md:32834-33110, 08-python.md:33111-33422, 08-python.md:33423-34053, 08-python.md:34054-35323, 08-python.md:35324-36313, 08-python.md:36314-37118, 08-python.md:37119-37396, 08-python.md:37397-38850, 08-python.md:38851-40246, 08-python.md:40247-40800).

Verbatim excerpts:

```
from ._agent import Agent (08-python.md:32621)
from ._agent_id import AgentId (08-python.md:32622)
from ._base_agent import BaseAgent (08-python.md:32628)
from ._closure_agent import ClosureAgent, ClosureContext (08-python.md:32631)
```

```
class AgentId: (08-python.md:32844)
    def __init__(self, type: str | AgentType, key: str) -> None: (08-python.md:32851)
```

```
class AgentRuntime(Protocol): (08-python.md:33132)
    async def send_message( (08-python.md:33133)
        message: Any, (08-python.md:33135)
        recipient: AgentId, (08-python.md:33136)
        sender: AgentId | None = None, (08-python.md:33138)
        cancellation_token: CancellationToken | None = None, (08-python.md:33139)
        message_id: str | None = None, (08-python.md:33140)
```

```
@dataclass(eq=True, frozen=True) (08-python.md:37125)
class TopicId: (08-python.md:37126)
    type: str (08-python.md:37135)
    source: str (08-python.md:37142)
```

```
class ComponentModel(BaseModel): (08-python.md:34070)
    provider: str (08-python.md:34072)
    component_type: ComponentType | None = None (08-python.md:34075)
    config: dict[str, Any] (08-python.md:34090)
```

```
class ChatCompletionContext(ABC, ComponentBase[BaseModel]): (08-python.md:38526)
```

```
class CodeExecutor(ABC, ComponentBase[BaseModel]): (08-python.md:37427)
@dataclass (08-python.md:37406)
class CodeBlock: (08-python.md:37407)
    code: str (08-python.md:37410)
    language: str (08-python.md:37411)
@dataclass (08-python.md:37414)
class CodeResult: (08-python.md:37415)
    exit_code: int (08-python.md:37418)
    output: str (08-python.md:37419)
```

| Symbol | Role stated in chunk |
|---|---|
| `AgentId(type, key)` | Uniquely identifies an agent instance within a runtime, including distributed; the "address" for receiving messages (08-python.md:32844-32851) |
| `AgentRuntime.send_message` | Sends to `recipient: AgentId` with optional `sender`, `cancellation_token`, `message_id` (08-python.md:33133-33141) |
| `TopicId(type, source)` | Scope of a broadcast message; publish-subscribe model, CloudEvent-style `type/source` with `from_str` parser (08-python.md:37119-37160) |
| `Subscription` protocol | `id` property plus `is_match(topic_id: TopicId)` (08-python.md:36314-36360) |
| `BaseAgent` / `RoutedAgent` | Base class plus `@handles`/`subscription_factory` decorator model and `MessageHandler(target_types, produces_types)` protocol (08-python.md:33423-33460, 08-python.md:35324-35370) |
| `ComponentModel` | `provider`, `component_type`, `version`, `component_version`, `description`, `label`, `config` fields (08-python.md:34070-34090) |
| `ModelFamily` | Namespace constants e.g. `GPT_5`, `GPT_4O`, `O1/O3/O4`, `R1`, `GEMINI_2_5_PRO`, `CLAUDE_4_OPUS` (08-python.md:38866-38895) |
| `ToolSchema` / `ParametersSchema` | `parameters`, `properties`, `required`, `additionalProperties` typed dicts (08-python.md:39560-39575) |
| `ToolResult` / `TextResultContent` / `ImageResultContent` | Workbench result content discriminated on `type` (08-python.md:40247-40300) |
| `MemoryContent` | `content: ContentType`, `mime_type: MemoryMimeType \| str`, `metadata` (08-python.md:38140-38160) |
| `MemoryMimeType` | `TEXT`, `JSON`, `MARKDOWN`, `IMAGE`, `BINARY` (08-python.md:38130-38138) |
| Package meta | `name = "autogen-core"`, `version = "0.7.5"`, `requires-python = ">=3.10"`, deps `pillow`, `typing-extensions`, `pydantic<3.0.0,>=2.10.0`, `protobuf~=5.29.3`, `opentelemetry-api`, `jsonref` (08-python.md:32525-32560) |

## autogen-agentchat — chat agents, teams, and conditions
Covers `python/packages/autogen-agentchat/src/autogen_agentchat/` (`agents/`, `base/`, `conditions/`, `teams/_group_chat/`, `tools/`, `ui/_console.py`, `state/_states.py`, `messages.py`, `utils/`) and `tests/` (08-python.md:21635-21696, 08-python.md:21697-21949, 08-python.md:21950-23488, 08-python.md:23489-24091, 08-python.md:24092-24540, 08-python.md:24541-27893, 08-python.md:27894-28050).

Verbatim excerpts:

```
from ._assistant_agent import AssistantAgent (08-python.md:21703)
from ._base_chat_agent import BaseChatAgent (08-python.md:21704)
from ._code_executor_agent import ApprovalFuncType, ApprovalRequest, ApprovalResponse, CodeExecutorAgent (08-python.md:21705)
from ._message_filter_agent import MessageFilterAgent, MessageFilterConfig, PerSourceFilter (08-python.md:21706)
from ._society_of_mind_agent import SocietyOfMindAgent (08-python.md:21707)
from ._user_proxy_agent import UserProxyAgent (08-python.md:21708)
```

```
from ._group_chat._base_group_chat import BaseGroupChat (08-python.md:24547)
from ._group_chat._round_robin_group_chat import RoundRobinGroupChat (08-python.md:24555)
from ._group_chat._selector_group_chat import SelectorGroupChat (08-python.md:24556)
from ._group_chat._swarm_group_chat import Swarm (08-python.md:24557)
```

```
class TaskResult(BaseModel): (08-python.md:23426)
    messages: Sequence[SerializeAsAny[BaseAgentEvent | BaseChatMessage]] (08-python.md:23429)
    stop_reason: str | None = None (08-python.md:23431)
```

```
class Handoff(BaseModel): (08-python.md:23360)
    target: str (08-python.md:23362)
```

```
class TerminationCondition(ABC, ComponentBase[BaseModel]): (08-python.md:23558)
```

| Symbol | Detail |
|---|---|
| `ChatAgent` | Abstract `TaskRunner` + `ComponentBase` with `component_type = "agent"`, abstract `name`, `on_messages`/`on_messages_stream`, `produced_message_types` (08-python.md:23253-23350) |
| `Response` | Dataclass with `chat_message` and `inner_messages` (08-python.md:23259-23270) |
| `Team` | Abstract `TaskRunner` + `ComponentBase` with `component_type = "team"`, abstract `name`, `description`, `reset` (08-python.md:23489-23540) |
| `Handoff` | `target`, `description`, `name`, `message` fields with `set_defaults` validator (08-python.md:23360-23390) |
| Termination set | `MaxMessageTermination`, `TextMentionTermination`, `StopMessageTermination`, `TokenUsageTermination`, `HandoffTermination`, `TimeoutTermination`, `ExternalTermination`, `SourceMatchTermination`, `TextMessageTermination`, `FunctionCallTermination`, `FunctionalTermination` (08-python.md:23732-23760); combinable with `\|` and `&`, resettable via `await cond.reset()` (08-python.md:23558-23600) |
| State models | `BaseState`, `AssistantAgentState(llm_context)`, `TeamState(agent_states)`, `BaseGroupChatManagerState(message_thread, current_turn)`, `ChatAgentContainerState(agent_state, message_buffer)`, `RoundRobinManagerState(next_speaker_index)` (08-python.md:24457-24520) |
| Console UI | `UserInputManager(callback)`, `SyncInputFunc`/`AsyncInputFunc`/`InputFuncType`, helpers `_is_running_in_iterm`, `_is_output_a_tty` (08-python.md:27894-27940) |
| Package meta | `name = "autogen-agentchat"`, `version = "0.7.5"`, `dependencies = ["autogen-core==0.7.5"]` (08-python.md:21635-21660) |

## autogen-ext — model clients, executors, agents, runtimes, tools, memory
Covers `python/packages/autogen-ext/src/autogen_ext/` (`models/`, `code_executors/`, `agents/`, `runtimes/grpc/`, `tools/`, `memory/`, `cache_store/`, `experimental/task_centric_memory/`, `teams/magentic_one.py`, `ui/_rich_console.py`, `auth/`) and `tests/` (08-python.md:45471-49647, 08-python.md:49648-60666, 08-python.md:60667-64471, 08-python.md:64472-70000, 08-python.md:70000-76000).

Verbatim excerpts:

```
from ._worker_runtime import GrpcWorkerAgentRuntime (08-python.md:60669)
from ._worker_runtime_host import GrpcWorkerAgentRuntimeHost (08-python.md:60670)
from ._worker_runtime_host_servicer import GrpcWorkerAgentRuntimeHostServicer (08-python.md:60671)
```

```
from ._actor import McpSessionActor (08-python.md:64474)
from ._factory import mcp_server_tools (08-python.md:64476)
from ._session import create_mcp_server_session (08-python.md:64490)
from ._workbench import McpWorkbench (08-python.md:64494)
```

```
def create_default_code_executor(work_dir: Optional[str] = None) -> CodeExecutor: (08-python.md:49675)
```

```
class PythonCodeExecutionTool( (08-python.md:63337)
    BaseTool[CodeExecutionInput, CodeExecutionResult], Component[PythonCodeExecutionToolConfig] (08-python.md:63338)
```

```
class MagenticOne(MagenticOneGroupChat): (08-python.md:62580)
```

| Area | Verbatim detail |
|---|---|
| Optional extras | `anthropic`, `langchain`, `azure`, `docker`, `ollama`, `openai`, `file-surfer`, `llama-cpp`, `graphrag`, `chromadb`, `mem0`, `web-surfer`, plus `grpc` (required import guard in `runtimes/grpc/__init__.py`) (08-python.md:45471-45560, 08-python.md:60667-60685) |
| gRPC constants | `MESSAGE_KIND_VALUE_PUBLISH`, `MESSAGE_KIND_VALUE_RPC_REQUEST`, `MESSAGE_KIND_VALUE_RPC_RESPONSE`, `MESSAGE_KIND_VALUE_RPC_ERROR` and CloudEvent attrs `datacontenttype`, `dataschema`, `agagentsendertype`, `agagentsenderkey`, `agmsgkind` (08-python.md:60686-60705) |
| Code executors | Docker preferred via `create_default_code_executor(work_dir)` falling back to `LocalCommandLineCodeExecutor` with warning; modules for `docker`, `docker_jupyter`/`_jupyter_server.py`, `jupyter`, `azure` container, `local` (08-python.md:49648-49700) |
| MCP | `McpServerParams`, `StdioServerParams`, `SseServerParams`, `StreamableHttpServerParams`; adapters `StdioMcpToolAdapter`, `SseMcpToolAdapter`, `StreamableHttpMcpToolAdapter`; `McpWorkbench`, `McpSessionActor`, `McpSessionHost`, `Sampler`/`ChatCompletionClientSampler`, `RootsProvider`/`StaticRootsProvider`, `Elicitor`/`StdioElicitor`/`StreamElicitor`, `mcp_server_tools`, `create_mcp_server_session` (08-python.md:64472-64520) |
| OpenAI config | `JSONSchema{name, description, schema, strict}`, `ResponseFormat{type: "text" \| "json_object" \| "json_schema", json_schema}` (08-python.md:59901-59940) |
| Code-execution tool | `CodeExecutionInput{code}`, `CodeExecutionResult{success, output}`, `PythonCodeExecutionToolConfig{executor: ComponentModel, description = "Execute Python code blocks."}` (08-python.md:63321-63360) |
| Magentic-One preset | `MagenticOne` group chat integrating `FileSurfer`, `MultimodalWebSurfer`, `MagenticOneCoderAgent`, executor via `create_default_code_executor`; install `pip install "autogen-ext[magentic-one]"` (08-python.md:62562-62620) |
| Package meta | `name = "autogen-ext"`, `version = "0.7.5"`, base dep `autogen-core==0.7.5` (08-python.md:45471-45500) |

## autogen-studio — backend, database, eval, gallery, web, and frontend
Covers `python/packages/autogen-studio/autogenstudio/` (`cli.py`, `web/app.py`, `web/routes/`, `web/managers/connection.py`, `web/auth/`, `database/db_manager.py`, `database/schema_manager.py`, `datamodel/`, `eval/`, `gallery/`, `lite/studio.py`, `mcp/`, `teammanager/`, `validation/`) and `frontend/src/` (Gatsby + React views) (08-python.md:81363-86000, 08-python.md:86000-113240).

Verbatim excerpts:

```
@app.command() (08-python.md:81380)
def ui( (08-python.md:81381)
    host: str = "127.0.0.1", (08-python.md:81382)
    port: int = 8081, (08-python.md:81383)
    workers: int = 1, (08-python.md:81384)
    reload: Annotated[bool, typer.Option("--reload")] = False, (08-python.md:81385)
```

```
class MessageConfig(BaseModel): (08-python.md:82560)
    source: str (08-python.md:82561)
    content: str | ChatMessage | Sequence[ChatMessage] | None (08-python.md:82562)
    message_type: Optional[str] = "text" (08-python.md:82563)
```

```
class TeamResult(BaseModel): (08-python.md:82566)
    task_result: TaskResult (08-python.md:82567)
    usage: str (08-python.md:82568)
    duration: float (08-python.md:82569)
```

| Parameter / symbol | Verbatim value |
|---|---|
| `ui --host` | `"127.0.0.1"` (08-python.md:81382) |
| `ui --port` | `8081` (08-python.md:81383) |
| `ui --workers` | `1` (08-python.md:81384) |
| `ui --reload` | `typer.Option("--reload")`, default `False` (08-python.md:81385) |
| `ui --docs/--appdir/--database_uri/--auth_config/--upgrade_database` | Documented CLI options on `ui()` (08-python.md:81386-81395) |
| FastAPI lifespan | `init_managers(database_uri, config_dir, app_root)` then `register_auth_dependencies`, startup log `Navigate to http://{AUTOGENSTUDIO_HOST}:{AUTOGENSTUDIO_PORT}` (08-python.md:85979-86040) |
| Routes | `gallery`, `mcp`, `runs`, `sessions`, `settingsroute`, `teams`, `validation`, `ws` (08-python.md:86000-86010) |
| Frontend views | `playground` (chat, agentflow, runview), `teambuilder` (builder, component-editor fields for agent/model/team/termination/tool/workbench), `gallery`, `mcp`, `deploy`, `labs`, `settings` (08-python.md:90000-113240) |
| Package meta | `name = "autogenstudio"`, `requires-python = ">=3.9"`, deps `fastapi[standard]`, `typer`, `sqlmodel`, `psycopg`, `alembic`, `autogen-core>=0.4.9.2,<0.7`, `autogen-agentchat>=0.4.9.2,<0.7`, `mcp>=1.11.0` (08-python.md:113241-113290) |

## Smaller packages — agbench, magentic-one-cli, test-utils, schema-gen, pyautogen
Covers `python/packages/agbench/`, `python/packages/magentic-one-cli/`, `python/packages/autogen-test-utils/`, `python/packages/component-schema-gen/`, `python/packages/pyautogen/` (08-python.md:17921-21634, 08-python.md:115539-116188).

Verbatim excerpts:

```
commands: List[CommandSpec] = [ (08-python.md:20240)
    { "command": "run", "description": "run a given benchmark configuration", "function": run_cli, }, (08-python.md:20241-20246)
```

```
DEFAULT_CONFIG_FILE = "config.yaml" (08-python.md:115990)
```

```
def build_specific_component_schema(component: type[ComponentSchemaType[T]], provider_str: str) -> Dict[str, Any]: (08-python.md:115790)
```

| Package | Verbatim detail |
|---|---|
| `agbench` | `autogenbench` CLI with `run`, `tabulate`, `lint` (`lint_cli`), `remove_missing` subcommands; `benchmarks/GAIA` and `benchmarks/HumanEval` with `Templates/`, `Scripts/`, `config.yaml`, `ENV.yaml`; `run_cmd.py`, `tabulate_cmd.py`, `remove_missing_cmd.py`, `load_module.py` (08-python.md:17921-21634, 08-python.md:20224-20270) |
| `magentic-one-cli` | `DEFAULT_CONFIG_FILE = "config.yaml"` with `client.provider: autogen_ext.models.openai.OpenAIChatCompletionClient`, `config.model: gpt-4o`; `cancellable_input(prompt, cancellation_token)` wiring; runs `MagenticOne` with `DockerCommandLineCodeExecutor` and `RichConsole` (08-python.md:115977-116020) |
| `autogen-test-utils` | `MessageType`, `CascadingMessageType(round)`, `ContentMessage(content)` fixtures plus `telemetry_test_utils.py` (08-python.md:115539-115775) |
| `component-schema-gen` | Builds `ComponentModel` JSON schemas from `component_config_schema` via `build_specific_component_schema` (08-python.md:115776-115976) |
| `pyautogen` | Shim package (`pyproject.toml`, `README.md`, `LICENSE-CODE`) (08-python.md:116020-116188) |

## samples/ — runnable app templates
Covers `python/samples/` (`agentchat_*`, `core_*`, `gitty/`, `task_centric_memory/`) (08-python.md:116418-125380).

Verbatim excerpts:

```
service = GrpcWorkerAgentRuntimeHost(address="localhost:50051") (08-python.md:121200)
```

```
class MagenticOne(MagenticOneGroupChat): (08-python.md:62580)
```

| Sample | Verbatim content |
|---|---|
| `core_grpc_worker_runtime` | `run_host.py` starts `GrpcWorkerAgentRuntimeHost(address="localhost:50051")` with `start()` / `stop_when_signal()` / `stop()`; plus `run_worker_pub_sub.py`, `run_worker_rpc.py`, `run_cascading_*`, `agents.py` (08-python.md:121195-121330) |
| `core_distributed-group-chat` | `_agents.py`, `_types.py`, `_utils.py`, `config.yaml`, `run.sh`, `run_host.py`, `run_editor_agent.py`, `run_writer_agent.py`, `run_group_chat_manager.py`, `run_ui.py` (08-python.md:120800-121194) |
| `core_semantic_router` | `_agents.py`, `_semantic_router_agent.py`, `_semantic_router_components.py`, `run_host.py`, `run_semantic_router.py` (08-python.md:121330-121550) |
| `core_async_human_in_the_loop` | `main.py` (357 lines), `model_config_template.yml` (08-python.md:119800-119860) |
| `agentchat_chainlit/fastapi/streamlit` | `app_agent.py`, `app_team.py`, `model_config_template.yaml` per variant (08-python.md:116418-119800) |
| `gitty` | `__main__.py`, `_config.py`, `_db.py`, `_github.py`, `_gitty.py`, `pyproject.toml`, `.python-version` (08-python.md:123500-124200) |
| `task_centric_memory` | `chat_with_teachable_agent.py`, `eval_*.py`, `configs/*.yaml`, `data_files/tasks/` + `insights/` (08-python.md:124200-125380) |

## python/docs — Sphinx site, guides, and notebooks
Covers `python/docs/` (`conf.py`, `generate_api_reference.py`, `index.md`, `redirects/`, `drawio/`, `_extension/`, `_static/`, `_templates/`, `src/user-guide/`) (08-python.md:504-3307, 08-python.md:3308-17886).

Verbatim excerpts:

```
project = "autogen_core" (08-python.md:3325)
copyright = "2024, Microsoft" (08-python.md:3326)
```

```
poe docs-build (08-python.md:282)
poe docs-serve (08-python.md:290)
```

| Item | Verbatim detail |
|---|---|
| Theme/stack | Sphinx + `myst-parser`, styled with `pydata-sphinx-theme`; `docs/src/` is the source dir, built from the `python/` root (08-python.md:504-536, 08-python.md:278-296) |
| Config | `conf.py` sets `project = "autogen_core"`, `copyright = "2024, Microsoft"`, `release` from `autogen_core.__version__` unless `SPHINX_RELEASE_OVERRIDE` (08-python.md:3308-3345) |
| API refs | `generate_api_reference.py` plus `_apidoc_templates/` generate references; `fixup`/clean cycle is `poe docs-clean` then `poe docs-build` (08-python.md:294-301) |
| Docstring rule | Google-style + Sphinx RST, with `Args` / `Returns` / `Raises` / `Examples` (`.. code-block:: python`) sections; `:class:`/`:meth:`/`:func:` cross-refs with `~`-prefixed fully qualified names; per-field docstrings for Pydantic dataclasses (08-python.md:303-386) |
| Test rule | `pytest` with fixtures/mocks, no real API calls; `ReplayChatCompletionClient` as drop-in model double; `pytest.mark.skipif` when keys/services missing (08-python.md:388-404) |
| User guides | `core-user-guide` (components, cookbook, core-concepts, design-patterns, framework), `agentchat-user-guide` (tutorial, quickstart, selector-group-chat, swarm, magentic-one, memory, tracing), `extensions-user-guide`, `autogenstudio-user-guide` (08-python.md:1500-17886) |
| Diagrams | `drawio/` architecture drawings: `agent-lifecycle`, `agentchat-team`, `application-stack`, `architecture-distributed`, `architecture-standalone`, `assistant-agent`, plus group-chat/workflow/handoff/subscription variants (08-python.md:538-1080) |

## Truncated files — what was cut, not guessed
The chunk flags 171 files with `... (truncated, N more characters)`; substantive bodies below are only partially visible, so no claims are made about their cut contents: `assistant-agent.drawio`, `type-subscription.drawio`, `redirect_urls.txt`, `generate_api_reference.py`, most `*.ipynb` guides/cookbooks/design-patterns/framework notebooks, `nifty_500_quarterly_results.csv`, `agbench/.../ParallelAgents/scenario.py`, `agbench/run_cmd.py`, `_assistant_agent.py`, `_code_executor_agent.py`, `_society_of_mind_agent.py`, `_terminations.py`, `messages.py`, `_base_group_chat.py`, `_base_group_chat_manager.py`, `_digraph_group_chat.py`, `_magentic_one_orchestrator.py`, `_round_robin_group_chat.py`, `_selector_group_chat.py`, `_swarm_group_chat.py`, major `tests/test_*.py`, `_component_config.py` (tail), `_routed_agent.py` (tail), `_single_threaded_agent_runtime.py`, `_json_to_pydantic.py`, `_azure_ai_agent.py`, `_markdown_file_browser.py`, `_openai_agent.py`, `_openai_assistant_agent.py`, `_multimodal_web_surfer.py`, `page_script.js`, `playwright_controller.py`, `_azure_container_code_executor.py`, `_docker_code_executor.py`, `_docker_jupyter.py`, `_jupyter_server.py`, `_jupyter_code_executor.py`, `code_executors/local/__init__.py`, task-centric-memory `_prompter.py`/`memory_controller.py`/`page_logger.py`, `_chromadb.py`, `_mem0.py`, `_redis_memory.py`, all large model clients (`_anthropic_client.py`, `_azure_ai_client.py`, `_chat_completion_cache.py`, `_llama_cpp_completion_client.py`, `_ollama_client.py`, `_openai_client.py`, `_model_info.py`, `_replay_chat_completion_client.py`, `_sk_chat_completion_adapter.py`), `_worker_runtime.py`, `_worker_runtime_host_servicer.py`, gRPC `agent_worker_pb2*.py`, `teams/magentic_one.py` (tail), `tools/azure/_ai_search.py`, `tools/mcp/_actor.py`, `_workbench.py`, ext `tests/` suites, Studio `db_manager.py`, `schema_manager.py`, `eval/orchestrator.py`, `gallery/builder.py`, `web/managers/connection.py`, frontend `component-templates.ts`/`datamodel.ts`/`guards.ts`/`default_gallery.json`/`detail.tsx`/`mcp/api.ts`/`create-modal.tsx`/`sidebar.tsx`/`agentflow.tsx`/`chat.tsx`/`chatinput.tsx`/`rendermessage.tsx`/`runview.tsx`/`builder.tsx`/`component-editor.tsx`/field editors/workbench tabs/`nodes.tsx`/`store.tsx`, `tests/mcp/test_mcp_websocket.py`, `test_mcp_wsbridge.py`, `samples/core_async_human_in_the_loop/main.py` (truncation markers throughout 08-python.md:1082-119209).

**Covers:** python/ workspace root and dev tooling; packages/autogen-core; packages/autogen-agentchat; packages/autogen-ext; packages/autogen-studio (+ frontend); packages/agbench, magentic-one-cli, autogen-test-utils, component-schema-gen, pyautogen; samples/; python/docs/ and templates/
