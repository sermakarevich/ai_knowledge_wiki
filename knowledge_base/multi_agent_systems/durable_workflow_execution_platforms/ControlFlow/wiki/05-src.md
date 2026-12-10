> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# src
**In one sentence:** The `src` package implements the ControlFlow runtime — `Agent`, `Task`, `Flow`, orchestration, events/history, tools, memory, LLM adapters, and entry-point helpers.
## Key points
- The top-level package re-exports the public API `Agent`, `Task`, `Flow`, `Memory`, `instructions`, `flow`/`task`/`tool` decorators, `run`/`run_async`/`run_tasks` helpers and `plan` (`src/controlflow/__init__.py:10`, `src/controlflow/__init__.py:11`, `src/controlflow/__init__.py:12`, `src/controlflow/__init__.py:20`).
- `Agent` is a `ControlFlowModel` with `name`, `description`, `instructions`, `prompt`, `tools`, `interactive`, `memories`, `model` and `llm_rules`, plus `run()`, `plan()`, `_run_model()` and context-manager entry (`src/controlflow/agents/agent.py:56`, `src/controlflow/agents/agent.py:64`, `src/controlflow/agents/agent.py:172`, `src/controlflow/agents/agent.py:223`).
- `Flow` owns a `thread_id`, `history`, `tools`, `default_agent`, `context` and parent linkage, persists only `event.persist == True` events and merges parent history when `load_parent_events` is true (`src/controlflow/flows/flow.py:24`, `src/controlflow/flows/flow.py:27`, `src/controlflow/flows/flow.py:50`, `src/controlflow/flows/flow.py:114`).
- `Task` carries `objective`, `instructions`, `agents`, `context`, `parent`/`depends_on`, `result_type`, `tools`/`completion_tools`, `interactive`, `memories` and `TaskStatus PENDING/RUNNING/SUCCESSFUL/FAILED/SKIPPED` (`src/controlflow/tasks/task.py:96`, `src/controlflow/tasks/task.py:81`, `src/controlflow/tasks/task.py:125`).
- `Orchestrator` defaults `turn_strategy` to `Popcorn()` and `handlers` to a `PrintHandler` when enabled, tracks `llm_calls`/`agent_turns` in `RunContext`, and ends runs via `RunEndCondition` combinators (`src/controlflow/orchestration/orchestrator.py:71`, `src/controlflow/orchestration/orchestrator.py:77`, `src/controlflow/orchestration/conditions.py:8`).
- Events are persisted through `History` backends `InMemoryHistory` and `FileHistory`, filtered by `filter_events(types, before_id, after_id, limit)`, and compiled to LLM messages by `MessageCompiler.compile_to_messages(agent)` with token trimming and `LLMRules` fixes (`src/controlflow/events/base.py:18`, `src/controlflow/events/history.py:107`, `src/controlflow/events/message_compiler.py:189`).
- Tools are `Tool(name, description, parameters, fn)` built via `Tool.from_function()` or `@tool`, normalized by `as_tools()`, executed by `handle_tool_call()`/`handle_tool_call_async()`, with vector memory exposed as `store_memory_{key}`/`delete_memory_{key}`/`search_memories_{key}` tools (`src/controlflow/tools/tools.py:108`, `src/controlflow/tools/tools.py:221`, `src/controlflow/tools/tools.py:246`, `src/controlflow/memory/memory.py:113`).
---
## 1. Package entry and defaults
Public API is fixed in `src/controlflow/__init__.py:9`:
```python
from .agents import Agent
from .tasks import Task
from .flows import Flow
from .memory import Memory
from .instructions import instructions
from .decorators import flow, task
from .tools import tool
from .run import run, run_async, run_tasks, run_tasks_async, Stream
from .plan import plan
```
Defaults singleton holds `model`, `history`, `agent`, `memory_provider` (`src/controlflow/defaults.py:40`):
```python
defaults = Defaults(
    model=_default_model,
    history=_default_history,
    agent=_default_agent,
    memory_provider=_default_memory_provider,
)
```
`_default_model` comes from `_get_initial_default_model()`, `_default_history` is `InMemoryHistory()`, `_default_agent` is `Agent(name="Marvin")` (`src/controlflow/defaults.py:21`).

## 2. Agents
`class Agent(ControlFlowModel, abc.ABC):` (`src/controlflow/agents/agent.py:56`) fields (`src/controlflow/agents/agent.py:64`):
```python
id: Optional[str] = Field(default=None)
name: str = Field(default_factory=lambda: random.choice(AGENT_NAMES))
description: Optional[str] = Field(default=None)
instructions: Optional[str] = Field(default="You are a diligent AI assistant. You complete your tasks efficiently and without error.")
prompt: Optional[str] = Field(default=None)
tools: list[Tool] = Field(default=[])
interactive: bool = Field(default=False)
memories: list[Union[Memory, AsyncMemory]] = Field(default=[])
model: Optional[Union[str, BaseChatModel]] = Field(default=None, exclude=True)
llm_rules: Optional[LLMRules] = Field(default=None)
```
Behavior: `get_model(tools)` binds tools via `as_lc_tools(tools)` or falls back to `controlflow.defaults.model` (`src/controlflow/agents/agent.py:172`); `get_tools()` appends `cli_input` when `interactive` and extends with `memory.get_tools()` (`src/controlflow/agents/agent.py:194`); `run(objective, *, turn_strategy, handlers, stream, **task_kwargs)` delegates to `controlflow.run()` (`src/controlflow/agents/agent.py:223`); `plan(objective, instructions, agents, tools, context)` delegates to `controlflow.tasks.plan` (`src/controlflow/agents/agent.py:273`); default names come from `AGENT_NAMES`/`TEAM_NAMES` lists (`src/controlflow/agents/names.py:1`).

## 3. Flows and graph
`class Flow(ControlFlowModel):` (`src/controlflow/flows/flow.py:21`) fields (`src/controlflow/flows/flow.py:24`):
```python
thread_id: str = Field(default_factory=lambda: uuid.uuid4().hex)
history: History = Field(default_factory=lambda: controlflow.defaults.history)
tools: list[Callable] = Field(default_factory=list)
default_agent: Optional[Agent] = Field(default=None)
prompt: Optional[str] = Field(default=None)
parent: Optional["Flow"] = Field(default_factory=lambda: get_flow())
load_parent_events: bool = Field(default=True)
context: dict[str, Any] = {}
```
`add_events(events)` stamps `event.thread_id = self.thread_id` and keeps only `e.persist` events (`src/controlflow/flows/flow.py:114`); `get_events(before_id, after_id, limit, types)` merges parent events and sorts by `timestamp` (`src/controlflow/flows/flow.py:87`); `get_flow()` / `get_flow_events(limit)` read `ctx.get("flow")` (`src/controlflow/flows/flow.py:135`).
`Graph` in `src/controlflow/flows/graph.py:29` models `EdgeType.DEPENDENCY = "dependency"` vs `EdgeType.SUBTASK = "subtask"` (`src/controlflow/flows/graph.py:20`), with `add_task`, `add_edge`, `upstream_tasks`, `downstream_tasks`, `topological_sort` via Kahn's algorithm (`src/controlflow/flows/graph.py:57`, `src/controlflow/flows/graph.py:63`).

## 4. Tasks
`class TaskStatus(Enum): PENDING / RUNNING / SUCCESSFUL / FAILED / SKIPPED` (`src/controlflow/tasks/task.py:81`); `INCOMPLETE_STATUSES = {PENDING, RUNNING}` and `COMPLETE_STATUSES = {SUCCESSFUL, FAILED, SKIPPED}` (`src/controlflow/tasks/task.py:89`).
`class Task(ControlFlowModel):` (`src/controlflow/tasks/task.py:93`) key fields (`src/controlflow/tasks/task.py:96`):
```python
objective: str = Field(..., description="A brief description of the required result.")
agents: Optional[list[Agent]] = Field(default=None)
parent: Optional["Task"] = Field(NOTSET, validate_default=True)
depends_on: set["Task"] = Field(default_factory=set)
result_type = Field(NOTSET, validate_default=True)
result_validator: Optional[Callable] = Field(None)
tools: list[Tool] = Field(default_factory=list)
completion_tools: Optional[list[COMPLETION_TOOLS]] = Field(default=None)
completion_agents: Optional[list[Agent]] = Field(default=None)
max_llm_calls: Optional[int] = Field(default_factory=lambda: controlflow.settings.task_max_llm_calls)
wait_for_subtasks: bool = Field(default=True)
```
`result_type` validator defaults `NOTSET -> str` and wraps `list/tuple/set` in `Labels` (`src/controlflow/tasks/task.py:302`); `parent` defaults from `ctx.get("tasks")[-1]` (`src/controlflow/tasks/task.py:295`); validators live in `src/controlflow/tasks/validators.py:7` as `chain(*fns)`, `between(min_value, max_value)`, `has_len(min_length, max_length)`, `is_email()`, `is_url()`, `has_keys(required_keys)` (`src/controlflow/tasks/validators.py:40`, `src/controlflow/tasks/validators.py:110`, `src/controlflow/tasks/validators.py:177`).

## 5. Orchestration runtime
`class Orchestrator(ControlFlowModel):` with `flow`, `agent`, `tasks`, `turn_strategy`, `handlers` (`src/controlflow/orchestration/orchestrator.py:46`); validator defaults `turn_strategy` to `Popcorn()` (`src/controlflow/orchestration/orchestrator.py:71`) and `handlers` to `PrintHandler(show_completion_tools, show_completion_tool_results)` when `enable_default_print_handler` (`src/controlflow/orchestration/orchestrator.py:77`); `handle_event`/`handle_event_async` fan out to handlers with `_processed_event_ids` idempotency and persist via `flow.add_events` (`src/controlflow/orchestration/orchestrator.py:99`, `src/controlflow/orchestration/orchestrator.py:122`); `get_tools()` merges flow tools, task tools, completion tools and turn-strategy tools when `len(available_agents) > 1` (`src/controlflow/orchestration/orchestrator.py:163`).
`RunContext(orchestrator, llm_calls, agent_turns, run_end_condition)` (`src/controlflow/orchestration/conditions.py:8`); end conditions (`src/controlflow/orchestration/conditions.py:60`):

| Class | Exact params | Ends when |
|---|---|---|
| `AllComplete` | `tasks: Optional[list[Task]] = None` | `all(t.is_complete())` |
| `AnyComplete` | `tasks = None, min_complete: int = 1` | `sum(is_complete) >= min_complete` |
| `AnyFailed` | `tasks = None, min_failed: int = 1` | `sum(is_failed) >= min_failed` |
| `MaxAgentTurns` | `n: int` | `agent_turns >= n` |
| `MaxLLMCalls` | `n: int` | `llm_calls >= n` |
| `FnCondition` | `fn: Callable[[RunContext], bool]` | `fn(context)` truthy |
| `OR_` / `AND_` | `*conditions: RunEndCondition` | `any` / `all` via `__or__` / `__and__` |

Turn strategies (`src/controlflow/orchestration/turn_strategies.py:11`):

| Strategy | `get_tools` | `get_next_agent` |
|---|---|---|
| `SingleAgent(agent)` | `[end_turn]` | returns fixed `self.agent` or raises |
| `Popcorn` | `[delegate_to_agent(agent_id, message)]` | `next_agent` if available else first |
| `Random` | `[end_turn]` | `random.choice(agents)` |
| `RoundRobin` | `[end_turn]` | next index modulo len |
| `MostBusy` | `[end_turn]` | `max(available, key=len(tasks))` |
| `Moderated(moderator)` | moderator gets delegate tool, others get end-turn | ping-pong through moderator |

`Handler.handle(event)` dispatches to `on_{event_type}` plus always-on `on_event(event)`; `AsyncHandler.handle` awaits both (`src/controlflow/orchestration/handler.py:1`, `src/controlflow/orchestration/handler.py:50`).

## 6. Events, history, message compiler
Base `class Event(ControlFlowModel): event, id, thread_id, timestamp, persist=True` with `to_messages(context) -> []` (`src/controlflow/events/base.py:18`); `class UnpersistedEvent(Event): persist=False` (`src/controlflow/events/base.py:36`).
Concrete events (`src/controlflow/events/events.py:25`): `OrchestratorMessage(content, prefix, name)`, `UserMessage(content)`, `AgentMessage(agent, message)`, `AgentMessageDelta(agent, message_delta, message_snapshot)`, `AgentContent`/`AgentContentDelta`, `AgentToolCall`/`AgentToolCallDelta`, `EndTurn(agent, next_agent_name)`, `ToolResult(agent, tool_result)`; orchestrator lifecycle `OrchestratorStart/End/Error`, `AgentTurnStart/End` (`src/controlflow/events/orchestrator_events.py:13`); task lifecycle `TaskStart/Success/Failure/Skipped` (`src/controlflow/events/task_events.py:11`).
History (`src/controlflow/events/history.py:90`): `filter_events(events, types, before_id, after_id, limit)` walks reversed list (`src/controlflow/events/history.py:39`); `InMemoryHistory.add_events/get_events` on shared `IN_MEMORY_STORE` dict (`src/controlflow/events/history.py:107`); `FileHistory(base_path)` reads/writes `{thread_id}.json` (`src/controlflow/events/history.py:148`).
`MessageCompiler(events, system_prompt, llm_rules, max_tokens)` (`src/controlflow/events/message_compiler.py:164`): `organize_events` groups `AgentMessage + ToolResult` into `CombinedAgentMessage` (`src/controlflow/events/message_compiler.py:177`); `compile_to_messages(agent)` applies `trim_messages`, `ensure_at_least_one_message`, `add_user_message_to_beginning/end`, `remove_duplicate_messages`, `break_up_consecutive_ai_messages`, `format_message_name`, `convert_system_messages` (`src/controlflow/events/message_compiler.py:205`).

## 7. Decorators, run, plan, stream
`flow(fn=None, *, thread, instructions, tools, default_agent, retries, retry_delay_seconds, timeout_seconds, prefect_kwargs, context_kwargs, **kwargs)` creates a `Flow(name=fn.__name__, description=fn.__doc__, context)` and wraps with `prefect_flow` for sync and async fns (`src/controlflow/decorators.py:20`).
`task(fn=None, *, objective, instructions, name, agents, tools, interactive, retries, retry_delay_seconds, timeout_seconds, **task_kwargs)` uses `fn.__doc__` as objective, call args as `context`, `fn.__annotations__.get("return")` as `result_type`, and stores `.as_task = _get_task` (`src/controlflow/decorators.py:124`).
`run_tasks(tasks, instructions, flow, agent, turn_strategy, raise_on_failure, max_llm_calls, max_agent_turns, handlers, model_kwargs, run_until, stream)` and `run_tasks_async(...)` build an `Orchestrator` and return `[t.result]` or filtered stream iterator (`src/controlflow/run.py:15`, `src/controlflow/run.py:67`); `run(objective, *, turn_strategy, max_llm_calls, max_agent_turns, raise_on_failure, handlers, model_kwargs, run_until, stream, **task_kwargs)` wraps one `Task` (`src/controlflow/run.py:118`).
`plan(objective, instructions, agent, agents, tools, context, n_tasks)` runs a planner `Task(result_type=list[PlanTask])` in a fresh `Flow()` then materializes `Task(objective, instructions, depends_on, parent, agents, tools)` graph (`src/controlflow/plan.py:41`, `src/controlflow/plan.py:65`).
`Stream` flags (`src/controlflow/stream.py:21`):

| Flag | Matches |
|---|---|
| `ALL` | every event |
| `CONTENT` | `AgentContent`, `AgentContentDelta` |
| `AGENT_TOOLS` | non-completion `AgentToolCall/Delta`, `ToolResult` |
| `COMPLETION_TOOLS` | `is_completion_tool_event == True` |
| `TOOLS = AGENT_TOOLS \| COMPLETION_TOOLS` | all tool events |
| `TASK_EVENTS` | `TaskStart/Success/Failure/Skipped` |

## 8. Tools
`class Tool(ControlFlowModel): name, description, instructions, parameters, metadata, fn` (`src/controlflow/tools/tools.py:35`); `Tool.from_function(fn, name, description, instructions, include_param_descriptions, include_return_description, metadata)` enforces 1024-char description limit and JSON-schema params (`src/controlflow/tools/tools.py:108`); `@tool(fn=None, *, name, description, instructions, include_param_descriptions, include_return_description, metadata)` decorator (`src/controlflow/tools/tools.py:221`); `as_tools()` dedupes on `(name, description)` and accepts `Tool | BaseTool | callable | dict` (`src/controlflow/tools/tools.py:246`); `handle_tool_call(tool_call, tools)` returns `ToolResult(tool_call, tool, result, str_result, is_error)` and respects `tools_raise_on_error` (`src/controlflow/tools/tools.py:316`).
Bundled tools: unsandboxed `shell(command)`, `python(code)` (`src/controlflow/tools/code.py:8`); filesystem `getcwd/read/read_lines/ls/glob` as `READ_TOOLS` and `write/write_lines/mkdir/mv/cp/delete/concat` as `WRITE_TOOLS` (`src/controlflow/tools/filesystem.py:279`); `cli_input(message, wait_for_response=True)` for interactive agents (`src/controlflow/tools/input.py:32`); `get_url(url, clean, clean_images, clean_links)` via `httpx`+`markdownify` (`src/controlflow/tools/web.py:7`).

## 9. Memory
`Memory(key, instructions, provider)` and `AsyncMemory(key, instructions, provider)` default `provider` to `controlflow.defaults.memory_provider` (`src/controlflow/memory/memory.py:41`, `src/controlflow/memory/async_memory.py:41`); keys sanitized by `sanitize_memory_key` to `[^a-zA-Z0-9_]` (`src/controlflow/memory/memory.py:15`); each exposes `add(content)`, `delete(memory_id)`, `search(query, n=20)` and `get_tools()` named `store_memory_{key}`, `delete_memory_{key}`, `search_memories_{key}` (`src/controlflow/memory/memory.py:104`, `src/controlflow/memory/memory.py:113`).
Providers: `get_memory_provider("chroma-*")` returns `ChromaEphemeralMemory/ChromaPersistentMemory/ChromaCloudMemory` backed by `memory-{key}` collections (`src/controlflow/memory/memory.py:133`, `src/controlflow/memory/providers/chroma.py:11`); `lancedb` returns `LanceMemory(uri, table_name="memory-{key}")` with `text-embedding-ada-002` (`src/controlflow/memory/memory.py:157`, `src/controlflow/memory/providers/lance.py:18`); `postgres` returns `PostgresMemory(database_url, table_name="memory_{key}", embedding_dimension=1536)` with pgvector `<->` search and pool settings `pool_size/max_overflow/pool_timeout/pool_recycle/pool_pre_ping` (`src/controlflow/memory/memory.py:170`, `src/controlflow/memory/providers/postgres.py:52`); async string `"async-postgres"` returns `AsyncPostgresMemory` (`src/controlflow/memory/async_memory.py:132`).

## 10. LLM, settings, handlers, CLI/TUI/utilities
`get_model(model: str, temperature=None, **kwargs)` requires `"provider/model"` form and supports `openai`, `anthropic`, `azure-openai`, `google`, `groq`, `ollama` (`src/controlflow/llm/models.py:11`); `LLMRules` flags `require_at_least_one_message`, `allow_system_messages`, `require_system_message_first`, `require_user_message_after_system`, `allow_last_message_from_ai_when_using_tools`, `allow_consecutive_ai_messages`, `tool_result_must_follow_tool_call`, `require_message_name_format`, with `OpenAIRules` regex `[^a-zA-Z0-9_-]` and strict `AnthropicRules` (`src/controlflow/llm/rules.py:13`, `src/controlflow/llm/rules.py:56`); message types are re-exported LangChain `AIMessage/AIMessageChunk/BaseMessage/HumanMessage/SystemMessage/ToolMessage/ToolCall/InvalidToolCall` (`src/controlflow/llm/messages.py:1`).
Settings (`src/controlflow/settings.py:32`):

| Setting | Default |
|---|---|
| `home_path` | `~/.controlflow` |
| `llm_model` | `openai/gpt-4o` |
| `llm_temperature` | `None` |
| `max_input_tokens` | `100000` |
| `memory_provider` | `chroma-db` |
| `orchestrator_max_agent_turns` | `100` |
| `orchestrator_max_llm_calls` | `1000` |
| `task_max_llm_calls` | `None` |
| `enable_default_print_handler` | `True` |
| `tools_raise_on_error` | `False` |
| `tools_verbose` | `True` |

Handlers: `CallbackHandler(callback)` / `AsyncCallbackHandler` call per event (`src/controlflow/handlers/callback_handler.py:11`); `QueueHandler(queue, event_filter)` / `AsyncQueueHandler` with `message_filter`, `tool_filter`, `result_filter` (`src/controlflow/handlers/queue_handler.py:19`); `PrintHandler(show_completion_tools, show_tool_inputs, show_tool_outputs, show_completion_tool_results)` renders `ContentState`/`ToolState` panels (`src/controlflow/handlers/print_handler.py:248`).
CLI `controlflow version` prints ControlFlow/Prefect/LangChain/Python/Platform/Path table; `controlflow dev ai_files --output` dumps `all_code.md/all_docs.md/llm_guides.md` and `dev docs` runs `mintlify dev` (`src/controlflow/cli/main.py:22`, `src/controlflow/cli/dev.py:13`). Prompt templates map `AgentTemplate->agent.jinja`, `FlowTemplate->flow.jinja`, `TasksTemplate->tasks.jinja`, `ToolTemplate->tools.jinja`, `MemoryTemplate->memories.jinja` via `prompt_env = JinjaEnvironment(loader=PackageLoader("controlflow.orchestration", "prompt_templates"))` (`src/controlflow/orchestration/prompt_templates.py:14`, `src/controlflow/utilities/jinja.py:13`). Utilities provide `ctx = ScopedContext(flow, tasks, agent, orchestrator, tui)` (`src/controlflow/utilities/context.py:81`), `temporary_settings(**kwargs)` (`src/controlflow/settings.py:235`), `prefect_task/prefect_flow` wrappers and markdown/json artifact helpers (`src/controlflow/utilities/prefect.py:21`), and `visit_task_collection/collect_tasks/resolve_tasks` (`src/controlflow/utilities/tasks.py:17`). `instructions(instructions)` context manager stacks onto `ctx(instructions)` (`src/controlflow/instructions.py:11`).
Truncated in chunk, not fully verified here: `src/controlflow/agents/agent.py`, `src/controlflow/handlers/print_handler.py`, `src/controlflow/memory/providers/postgres.py`, `src/controlflow/orchestration/orchestrator.py`, `src/controlflow/tasks/task.py`, `src/controlflow/tools/tools.py` — claims above use only visible excerpts.
**Covers:** `src/controlflow/__init__.py`, `agents/`, `cli/`, `decorators.py`, `defaults.py`, `events/`, `flows/`, `handlers/`, `instructions.py`, `llm/`, `memory/`, `orchestration/`, `plan.py`, `run.py`, `settings.py`, `stream.py`, `tasks/`, `tools/`, `tui/`, `utilities/`
