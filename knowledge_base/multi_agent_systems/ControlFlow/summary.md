# Technical Analysis: PrefectHQ/ControlFlow

**Repository:** https://github.com/PrefectHQ/ControlFlow
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: building LLM-powered applications that are predictable and debuggable. Raw token streams and free-form agent loops are hard to stop, inspect, and validate, and unstructured model output does not plug directly into typed software (03-docs.md:286-457, 03-docs.md:6489-6781).

The repo addresses it with a task-centric framework: define discrete observable tasks (`cf.Task`), assign specialized agents (`cf.Agent`), and combine tasks into flows (`cf.Flow` / `@cf.flow`) that share context and history. Tasks carry `objective`, `result_type`, `instructions`, `context`, `tools`, dependencies, and validators; the orchestrator compiles them into prompts, invokes LLMs and tools in turns, and coerces results to validated types (01-overview.md:18-22, 03-docs.md:1254-1631, 05-src.md:119-123).

Primary user: Python developer building multi-step, multi-agent, tool-using workflows on top of LangChain chat models with Prefect observability (01-overview.md:47-55, 03-docs.md:4044-4206).

Status: archived. The next-generation engine was merged into the Marvin agentic framework (01-overview.md:8).

## 2. High-Level Architecture

```text
User code (cf.run / Task.run / run_tasks / @cf.flow / @cf.task)
  │ ▼
Task / Flow / Agent models ──► Graph (depends_on / parent)
  │ ▼
Orchestrator (turn_strategy + RunEndCondition + handlers)
  │ ▼
MessageCompiler (history events ─► LangChain messages, token trim, LLMRules fix)
  │ ▼
LangChain chat model (OpenAI / Anthropic / Azure / Google / Groq / Ollama) ► tool calls
  │ ▼
Tool / Memory execution (handle_tool_call, store/search/delete_memory_{key}) ─► events
  │ ▼
History backend (InMemory / File) + Handlers (Print / Callback / Queue) + result coercion
```

Data flow (5 steps):

1. Definition: user creates `Task(objective, result_type, context, tools, depends_on, parent)` inside a `Flow(thread_id, history, context, default_agent)` via `cf.run`, `task.run()`, or `run_tasks([...])` (`src/controlflow/tasks/task.py:96`, `src/controlflow/flows/flow.py:24`, `src/controlflow/run.py:15`).
2. Orchestration setup: `run`/`run_tasks` builds an `Orchestrator(flow, tasks, turn_strategy=Popcorn(), handlers, run_until)`; `get_tools()` merges flow, task, completion, and delegation tools (`src/controlflow/orchestration/orchestrator.py:46`, `src/controlflow/orchestration/orchestrator.py:71`, `src/controlflow/orchestration/orchestrator.py:163`).
3. Turn loop: the orchestrator compiles flow history to messages (`MessageCompiler.compile_to_messages(agent)`), calls `agent.get_model(tools)`, records `llm_calls`/`agent_turns` in `RunContext`, and dispatches agent messages and tool calls as events until a `RunEndCondition` (`AllComplete`/`AnyComplete`/`MaxLLMCalls`/compound `OR_`/`AND_`) fires (`src/controlflow/events/message_compiler.py:189`, `src/controlflow/agents/agent.py:172`, `src/controlflow/orchestration/conditions.py:8`, `src/controlflow/orchestration/conditions.py:60`).
4. Side effects: `handle_tool_call()` executes Python/LangChain tools and `store_memory_{key}` / `search_memories_{key}` / `delete_memory_{key}` memory tools; interactive agents append a `cli_input` tool; all events fan out to handlers and persist via `flow.add_events` (`src/controlflow/tools/tools.py:316`, `src/controlflow/memory/memory.py:113`, `src/controlflow/agents/agent.py:194`, `src/controlflow/orchestration/orchestrator.py:99`).
5. Completion: task results are coerced to `result_type` (str default, collections, `Literal`/enum/labels, Pydantic models, `None` for side-effect-only) and run through `result_validator`; `TaskStart/Success/Failure/Skipped` and `OrchestratorStart/End` events are stored (03-docs.md:6489-6824, `src/controlflow/events/task_events.py:11`, `src/controlflow/events/orchestrator_events.py:13`).

Persistent state lives in the `History` backend attached to each `Flow`: `InMemoryHistory` (shared `IN_MEMORY_STORE` dict) or `FileHistory(base_path)` writing `{thread_id}.json`; only events with `persist == True` are kept (`UnpersistedEvent` excluded), and child flows merge parent history when `load_parent_events` is true (`src/controlflow/events/history.py:107`, `src/controlflow/events/history.py:148`, `src/controlflow/flows/flow.py:114`, `src/controlflow/flows/flow.py:87`, `src/controlflow/events/base.py:36`).

## 3. Task-Centric Workflow: Tasks, Agents, and Flows

Representation: all three are Pydantic `ControlFlowModel` objects. `Task` is the unit of work and completable contract (`is_incomplete()` / `run()` / `is_successful()`); `Agent` is a portable LLM configuration (name, instructions, tools, memories, model); `Flow` is the shared thread, context container, and history owner (03-docs.md:286-457, `src/controlflow/tasks/task.py:93`, `src/controlflow/agents/agent.py:56`, `src/controlflow/flows/flow.py:21`).

Named kinds and types with file:line:

- `TaskStatus`: `PENDING / RUNNING / SUCCESSFUL / FAILED / SKIPPED`; `INCOMPLETE_STATUSES = {PENDING, RUNNING}`, `COMPLETE_STATUSES = {SUCCESSFUL, FAILED, SKIPPED}` (`src/controlflow/tasks/task.py:81`, `src/controlflow/tasks/task.py:89`).
- `Task` fields: `objective` (required), `agents`, `parent` (defaults from `ctx.get("tasks")[-1]`), `depends_on: set[Task]`, `result_type` (NOTSET defaults to `str`; list/tuple/set wrapped in `Labels`), `result_validator`, `tools`, `completion_tools`, `completion_agents`, `max_llm_calls`, `wait_for_subtasks`, `interactive`, `memories`, `context`, `instructions` (`src/controlflow/tasks/task.py:96`, `src/controlflow/tasks/task.py:295`, `src/controlflow/tasks/task.py:302`).
- `Agent` fields: `id`, `name` (random from `AGENT_NAMES` when omitted), `description`, `instructions`, `prompt`, `tools`, `interactive`, `memories`, `model`, `llm_rules` (`src/controlflow/agents/agent.py:64`, `src/controlflow/agents/names.py:1`).
- `Flow` fields: `thread_id` (random hex default), `history`, `tools`, `default_agent`, `prompt`, `parent` (from `get_flow()`), `load_parent_events=True`, `context` (`src/controlflow/flows/flow.py:24`).
- `EdgeType`: `DEPENDENCY = "dependency"` vs `SUBTASK = "subtask"` in `Graph`, with `add_task`, `add_edge`, `upstream_tasks`, `downstream_tasks`, `topological_sort` (Kahn's algorithm) (`src/controlflow/flows/graph.py:20`, `src/controlflow/flows/graph.py:57`, `src/controlflow/flows/graph.py:63`).
- Validators: `chain(*fns)`, `between(min_value, max_value)`, `has_len(min_length, max_length)`, `is_email()`, `is_url()`, `has_keys(required_keys)` (`src/controlflow/tasks/validators.py:40`, `src/controlflow/tasks/validators.py:110`, `src/controlflow/tasks/validators.py:177`).
- Agent resolution order: explicit `agents=[...]` > parent-task agents > `Flow(default_agent)` > `controlflow.defaults.agent` (named `Marvin`, no tools, `model is None`) (03-docs.md:836-981, `src/controlflow/defaults.py:21`).

Key queries (verbatim):

```python
task = cf.Task(
    ...,
    agents=[a1, a2, a3],
    completion_agents=[a1, a2],
)
```

(03-docs.md:966-981). `get_agents()` implements the inheritance chain above; `Flow.get_events(...)` merges parent events sorted by timestamp; `Graph.upstream_tasks` / `downstream_tasks` / `topological_sort` order dependency execution (`src/controlflow/flows/flow.py:87`, `src/controlflow/flows/graph.py:57`).

## 4. LLM / External Service Integration

Providers: any LangChain chat model with tool calling. Bundled: `openai`, `azure-openai`, `anthropic`; via extra LangChain packages: `google` (`langchain_google_genai`), `groq` (`langchain_groq`), `ollama` (`langchain-ollama`) (03-docs.md:4044-4206, 03-docs.md:4087-4098).

Model selection: string form `"{provider key}/{model name}"`, e.g. `openai/gpt-4o-mini`, `anthropic/claude-3-haiku-20240307`, `groq/mixtral-8x7b-32768` via `get_model(model: str, ...)` (`src/controlflow/llm/models.py:11`). Default model is OpenAI GPT-4o (`llm_model=openai/gpt-4o` in settings; tests default `openai/gpt-4o-mini`), overridable via `cf.defaults.model` object or `CONTROLFLOW_LLM_MODEL` string (03-docs.md:4044-4206, 05-src.md:145-160).

Required vs optional calls:

- Required for any agentic run: one chat-model call per agent turn inside the orchestrator loop; missing key warns at import (`"The default LLM model could not be created"`) and raises at use (`OpenAIError` from `get_default_model()`, or `ValueError("No model provided and no default model could be loaded")` from `Agent().get_model()`) (06-tests.md:200-202).
- Optional: embedding calls for memory search (`text-embedding-ada-002` for LanceDB; provider-default embeddings for Chroma/Postgres), `GoogleSearchAPIWrapper` internet search and knowledge-base queries in the slackbot example only (05-src.md:140-141, 04-examples.md:200-211).

Environment variables:

| Variable | Purpose |
|---|---|
| `OPENAI_API_KEY` | Required for default OpenAI provider (`export OPENAI_API_KEY=your-api-key`) (01-overview.md:68-72) |
| `ANTHROPIC_API_KEY` | Required when using Anthropic models (03-docs.md:4463-4509) |
| `CONTROLFLOW_LLM_MODEL` | Default model string, e.g. `anthropic/claude-3-5-sonnet-20240620` (03-docs.md:4463-4509) |
| `CONTROLFLOW_MEMORY_PROVIDER` | Memory backend selector (`chroma-ephemeral`, `chroma-db`, `chroma-cloud`, `lancedb`) (03-docs.md:4299-4364) |
| `CONTROLFLOW_CHROMA_CLOUD_API_KEY` / `CONTROLFLOW_CHROMA_CLOUD_TENANT` / `CONTROLFLOW_CHROMA_CLOUD_DATABASE` | Chroma Cloud connection (03-docs.md:5617-5796) |
| `CONTROLFLOW_TOOLS_VERBOSE` / `CONTROLFLOW_TOOLS_RAISE_ON_ERROR` | Tool debug logging and error propagation (03-docs.md:6827-7070) |
| `OPENAI_API_KEY` in CI | Exported to test job from secrets (` .github/workflows/run-tests.yml:30`) |

## 5. The Agentic Run Pipeline

Entry chain: `Agent.run()` -> `controlflow.run()` -> `run_tasks()` -> `Orchestrator` turn loop -> `handle_tool_call` + history persist -> typed result (`src/controlflow/agents/agent.py:223`, `src/controlflow/run.py:118`, `src/controlflow/run.py:15`, `src/controlflow/orchestration/orchestrator.py:46`, `src/controlflow/tools/tools.py:316`).

Steps, each with its defining function:

1. `controlflow.run(objective, **task_kwargs)` (`src/controlflow/run.py:118`): wraps a single `Task(objective, ...)` and delegates to `run_tasks`.
2. `controlflow.run_tasks(tasks, instructions, flow, agent, turn_strategy, run_until, stream, ...)` (`src/controlflow/run.py:15`): resolves the flow context, builds an `Orchestrator`, returns `[t.result]` or a filtered stream iterator; async twin `run_tasks_async` at `src/controlflow/run.py:67`.
3. `Agent.run(objective, *, turn_strategy, handlers, stream, **task_kwargs)` (`src/controlflow/agents/agent.py:223`): convenience that calls `controlflow.run()` with the agent attached; `Agent.plan(...)` (`src/controlflow/agents/agent.py:273`) delegates to `controlflow.tasks.plan`.
4. `controlflow.plan(objective, instructions, agent(s), tools, context, n_tasks)` (`src/controlflow/plan.py:41`): runs a planner `Task(result_type=list[PlanTask])` in a fresh `Flow()` then materializes `Task(objective, instructions, depends_on, parent, agents, tools)` graph (`src/controlflow/plan.py:65`).
5. `Orchestrator.handle_event / handle_event_async` (`src/controlflow/orchestration/orchestrator.py:99`, `src/controlflow/orchestration/orchestrator.py:122`): fans events out to handlers with `_processed_event_ids` idempotency and persists via `flow.add_events`.
6. `Orchestrator.get_tools()` (`src/controlflow/orchestration/orchestrator.py:163`): merges flow tools, task tools, completion tools, and turn-strategy delegation tools when more than one agent is available.
7. `TurnStrategy.get_next_agent / get_tools` (`src/controlflow/orchestration/turn_strategies.py:11`): `SingleAgent`, `Popcorn` (default; `delegate_to_agent`), `Random`, `RoundRobin`, `MostBusy`, `Moderated(moderator)` select the next speaker.
8. `MessageCompiler.compile_to_messages(agent)` (`src/controlflow/events/message_compiler.py:189`): groups `AgentMessage + ToolResult` into `CombinedAgentMessage` (`src/controlflow/events/message_compiler.py:177`), then trims by `max_tokens` and applies `LLMRules` fixes (system/user ordering, consecutive-AI breakup, name formatting).
9. `Agent.get_model(tools)` (`src/controlflow/agents/agent.py:172`): binds tools via `as_lc_tools(tools)` or falls back to `controlflow.defaults.model`; `Agent.get_tools()` (`src/controlflow/agents/agent.py:194`) appends `cli_input` when interactive and extends with memory tools.
10. `handle_tool_call(tool_call, tools)` (`src/controlflow/tools/tools.py:316`): executes the function, returns `ToolResult`, respects `tools_raise_on_error`; async twin `handle_tool_call_async`.
11. `Flow.add_events(events)` (`src/controlflow/flows/flow.py:114`): stamps `thread_id`, keeps only `persist == True` events; `Flow.get_events(...)` (`src/controlflow/flows/flow.py:87`) merges parent history.
12. `Task.run()` / `task` decorator body (`src/controlflow/decorators.py:124`): `@task` infers `objective` from docstring, `result_type` from return annotation, `context` from call args; `@flow` (`src/controlflow/decorators.py:20`) creates `Flow(name, description, context)` and wraps with `prefect_flow` for observability.

Minimal invocation:

```python
import controlflow as cf
result = cf.run("Write a short poem about artificial intelligence")
```

(01-overview.md:30-34).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `src/controlflow/__init__.py` | 9+ | Re-exports public API: `Agent`, `Task`, `Flow`, `Memory`, `instructions`, `flow`/`task`/`tool`, `run`/`run_async`/`run_tasks`, `plan` (`src/controlflow/__init__.py:10`) |
| `src/controlflow/run.py` | 118+ | `run`, `run_tasks`, `run_tasks_async` entrypoints; builds `Orchestrator`, returns results or stream (`src/controlflow/run.py:15`) |
| `src/controlflow/tasks/task.py` | 300+ | `Task` model, `TaskStatus` enum, `result_type` coercion, agent inheritance, dependency graph links (`src/controlflow/tasks/task.py:96`) |
| `src/controlflow/agents/agent.py` | 273+ | `Agent` model, `get_model`, `get_tools`, `run`, `plan` (`src/controlflow/agents/agent.py:64`) |
| `src/controlflow/flows/flow.py` | 135+ | `Flow` thread/context/history owner, `add_events`, `get_events`, `get_flow` (`src/controlflow/flows/flow.py:24`) |
| `src/controlflow/orchestration/orchestrator.py` | 163+ | Turn loop, handler fan-out, tool assembly, default `Popcorn()` and `PrintHandler` (`src/controlflow/orchestration/orchestrator.py:46`) |
| `src/controlflow/orchestration/turn_strategies.py` | 11+ | `SingleAgent`, `Popcorn`, `Random`, `RoundRobin`, `MostBusy`, `Moderated` speaker selection (`src/controlflow/orchestration/turn_strategies.py:11`) |
| `src/controlflow/orchestration/conditions.py` | 60+ | `AllComplete`, `AnyComplete`, `AnyFailed`, `MaxAgentTurns`, `MaxLLMCalls`, `FnCondition`, `OR_`/`AND_` (`src/controlflow/orchestration/conditions.py:8`) |
| `src/controlflow/events/message_compiler.py` | 205+ | History-to-message compilation, token trimming, `LLMRules` repairs (`src/controlflow/events/message_compiler.py:189`) |
| `src/controlflow/events/history.py` | 148+ | `filter_events`, `InMemoryHistory`, `FileHistory` persistence (`src/controlflow/events/history.py:107`) |
| `src/controlflow/tools/tools.py` | 316+ | `Tool` model, `from_function`, `@tool`, `as_tools`, `handle_tool_call` (`src/controlflow/tools/tools.py:108`) |
| `src/controlflow/memory/memory.py` | 170+ | `Memory`, key sanitization, `add`/`delete`/`search`, `store/search/delete_memory_{key}` tools, provider dispatch (`src/controlflow/memory/memory.py:41`) |
| `src/controlflow/llm/models.py` | 11+ | `get_model("provider/model")` loader for six providers (`src/controlflow/llm/models.py:11`) |
| `src/controlflow/settings.py` | 235+ | `CONTROLFLOW_*` settings, defaults table, `temporary_settings` (`src/controlflow/settings.py:32`) |
| `src/controlflow/decorators.py` | 124+ | `@flow` and `@task` decorators mapping functions to flows/tasks (`src/controlflow/decorators.py:20`) |
| `src/controlflow/defaults.py` | 40+ | `defaults` singleton: model, history, agent (`Marvin`), memory provider (`src/controlflow/defaults.py:40`) |

## 7. Dependencies

Wiki evidence does not include `pyproject.toml`; no complete runtime pin list was available. Constraints below are exact strings where the wiki states them; remainder are purpose-only with constraint unknown.

| Package | Version constraint | Purpose |
|---|---|---|
| `pydantic` | `>=2,<3.0.0` (`.pre-commit-config.yaml:16-22`) | `BaseModel` result types, settings/defaults validation |
| `prefect` | `>=3.0` (`.pre-commit-config.yaml:16-22`) | `@flow` wrapping, observability, `prefect_test_harness` |
| `langchain_core` | not pinned in wiki evidence | Chat-model and tool abstractions, message types |
| `langchain_openai` | not pinned in wiki evidence | Default OpenAI provider (included, no extra install) |
| `langchain_anthropic` | not pinned in wiki evidence | Bundled Anthropic provider |
| `langchain_google_genai` | required for Google provider (03-docs.md:4087-4098) | `ChatGoogleGenerativeAI` loading |
| `langchain_groq` | required for Groq provider (03-docs.md:4087-4098) | `ChatGroq` loading |
| `langchain-ollama` | required for Ollama provider (03-docs.md:4087-4098) | `ChatOllama` loading |
| `chromadb` | `pip install chromadb` implied (03-docs.md:4299-4364) | Default `chroma-db` memory provider |
| `lancedb` / `pgvector` / `psycopg` | not pinned in wiki evidence | `lancedb` and `postgres`/`async-postgres` memory providers |
| `httpx` + `markdownify` | not pinned in wiki evidence | `get_url` web tool (`src/controlflow/tools/web.py:7`) |
| `ruff-pre-commit` | `rev: v0.6.2` (`.pre-commit-config.yaml:4`) | Lint/format hooks `ruff`, `ruff-format` |
| `mirrors-mypy` | `rev: v1.11.2` (`.pre-commit-config.yaml:13`) | Type-check hook scoped to `utilities/types.py` |
| `python` | `3.12.2` (`.python-version:1`); CI matrix `["3.9", "3.12"]`, publish on `3.11` | Interpreter pins |

## 8. CLI / Usage Surface

Entry points: Python API (`import controlflow as cf`: `cf.run`, `cf.run_tasks`, `cf.Task`, `cf.Agent`, `cf.Flow`, `@cf.flow`, `@cf.task`, `@tool`, `cf.Memory`, `cf.plan`, `cf.instructions`) (`src/controlflow/__init__.py:9`); `controlflow` CLI (Typer app with `version` and `dev` subgroups) (`src/controlflow/cli/main.py:22`, `src/controlflow/cli/dev.py:13`).

Commands:

| Command | Behavior |
|---|---|
| `controlflow version` | Prints ControlFlow/Prefect/LangChain/Python/Platform/Path table; asserted in `tests/cli/test_cli.py:8-13` |
| `pip install controlflow` | Install path (01-overview.md:64-66) |
| `controlflow dev ai_files --output` | Dumps `all_code.md` / `all_docs.md` / `llm_guides.md` (ignored generated files in `.gitignore:172-176`) |
| `controlflow dev docs` | Runs `mintlify dev` for the docs site |
| `pytest -vv` | Test entry (`uv pip install --system ".[tests]"` then `pytest -vv`, fork PRs skipped) (`.github/workflows/run-tests.yml:34`) |
| `pre-commit` via `pre-commit/action@v3.0.1` | Static analysis on push/PR (`.github/workflows/static-analysis.yml:29`) |

Environment and config:

| Setting | Default | Via |
|---|---|---|
| `llm_model` | `openai/gpt-4o` (tests assert `openai/gpt-4o-mini` in one settings snapshot) | `CONTROLFLOW_LLM_MODEL` / `cf.settings.llm_model` (05-src.md:145-160, 06-tests.md:200-202) |
| `llm_temperature` | `0.7` (`None` in one snapshot) | `CONTROLFLOW_LLM_TEMPERATURE` / `cf.settings` |
| `max_input_tokens` | `100000` | `cf.settings.max_input_tokens` (message trim budget) |
| `memory_provider` | `chroma-db` | `CONTROLFLOW_MEMORY_PROVIDER` / `cf.settings.memory_provider` / `cf.defaults.memory_provider` |
| `orchestrator_max_agent_turns` | `100` (tests use `10`) | `cf.settings` / `run(max_agent_turns=...)` |
| `orchestrator_max_llm_calls` | `1000` (tests use `10`) | `cf.settings` / `run(max_llm_calls=...)` |
| `task_max_llm_calls` | `None` | `cf.settings` / `Task(max_llm_calls=...)` |
| `tools_verbose` / `tools_raise_on_error` | `True` / `False` | `CONTROLFLOW_TOOLS_VERBOSE` / `CONTROLFLOW_TOOLS_RAISE_ON_ERROR` |
| `enable_default_print_handler` / `log_level` / `prefect_log_level` | `True` / `DEBUG` in tests / `WARNING` | `cf.settings` / `temporary_settings(...)` |
| `home_path` | `~/.controlflow` | `CONTROLFLOW_HOME_PATH` / `~/.controlflow/.env` via `CONTROLFLOW_ENV_FILE` |

Representative usage (structured + interactive + dependencies):

```python
user_input = cf.Task("Work with the user to choose a research topic", interactive=True)
proposal = cf.run("Generate a structured research proposal", result_type=ResearchProposal, depends_on=[user_input])
```

(01-overview.md:83-116).

## 9. Extensibility Points

| Extension | Where to extend |
|---|---|
| New tool | Plain function + `@tool(description=...)` or `Tool.from_function()`; attach to task (scoped) or agent (all its tasks) (`src/controlflow/tools/tools.py:221`, `src/controlflow/tools/tools.py:108`) |
| Custom event handling / streaming | Subclass `Handler`/`AsyncHandler` (`on_agent_message`, `on_agent_tool_call`, `on_tool_result`, `on_orchestrator_start/end`, `on_event`) or `CallbackHandler` / `QueueHandler` with `Stream` flags `ALL/CONTENT/TOOLS/COMPLETION_TOOLS/AGENT_TOOLS/TASK_EVENTS` (`src/controlflow/orchestration/handler.py:1`, `src/controlflow/stream.py:21`) |
| Speaker selection | Subclass turn strategy (`get_tools`, `get_next_agent`); alternatives `SingleAgent`, `Popcorn`, `Random`, `RoundRobin`, `MostBusy`, `Moderated` (`src/controlflow/orchestration/turn_strategies.py:11`) |
| Stop conditions | New `RunEndCondition` subclass or `FnCondition(fn)` combined with `|` / `&` (`OR_`/`AND_`); built-ins `AllComplete`, `AnyComplete(min_complete)`, `AnyFailed`, `MaxAgentTurns`, `MaxLLMCalls` (`src/controlflow/orchestration/conditions.py:60`) |
| Result validation | `result_validator` callable or Pydantic `@field_validator`; helpers `chain`, `between`, `has_len`, `is_email`, `is_url`, `has_keys` (`src/controlflow/tasks/validators.py:40`) |
| Memory backend | New provider behind `get_memory_provider("name")` (`ChromaEphemeralMemory`/`ChromaPersistentMemory`/`ChromaCloudMemory`, `LanceMemory`, `PostgresMemory`, `AsyncPostgresMemory`); assign via `cf.Memory(provider=...)` or `cf.defaults.memory_provider` (`src/controlflow/memory/memory.py:133`) |
| LLM provider / model rules | `get_model("provider/model")` loader plus `LLMRules` subclass (`OpenAIRules`, `AnthropicRules`) overriding message-shape flags (`src/controlflow/llm/models.py:11`, `src/controlflow/llm/rules.py:13`) |
| Default behavior | Mutate `controlflow.defaults` (`model`, `agent`, `history`, `memory_provider`) or `cf.defaults.agent` / flow `default_agent`; per-test isolation via `temporary_settings` and `InMemoryHistory` (`src/controlflow/defaults.py:40`, `src/controlflow/settings.py:235`) |
| Prompts | Jinja templates `agent.jinja`, `flow.jinja`, `tasks.jinja`, `tools.jinja`, `memories.jinja` via `prompt_env` (`src/controlflow/orchestration/prompt_templates.py:14`) |

## 10. Limitations and Gotchas

- **Archived upstream:** the repo is archived and the next-generation engine lives in Marvin; expect no further fixes here (01-overview.md:8).
- **Model string must be `provider/model`:** `Agent(model="gpt-4o")` raises `ValueError("The model `gpt-4o` is not valid.")` and unknown providers raise `ValueError("Could not load provider ...")`; kwargs such as `temperature` pass through only when the prefix is correct (06-tests.md:29-30, 06-tests.md:137-138).
- **Default key required:** without `OPENAI_API_KEY` (or a configured `CONTROLFLOW_LLM_MODEL`), import warns and `Agent().get_model()` fails at runtime (06-tests.md:200-202, 01-overview.md:68-72).
- **Tool schema limits:** tool descriptions over 1024 chars raise; non-serializable argument schemas raise `ValueError("Could not generate a schema for tool")`; errors are swallowed into `ToolResult(is_error)` unless `tools_raise_on_error=True` (06-tests.md:204-205, 05-src.md:136-137).
- **Unbounded-loop guards are coarse:** orchestrator defaults cap at 100 agent turns / 1000 LLM calls with a 100k-token input budget that trims history; long threads silently lose early context via `trim_messages` (05-src.md:145-160, `src/controlflow/events/message_compiler.py:205`).
- **History and memory defaults are local and leaky:** `InMemoryHistory` is process-global, `FileHistory` writes `{thread_id}.json` under `base_path`, and default Chroma persistent memory lives at `~/.controlflow/memory/chroma`; same-`thread_id` flows share events and child flows inherit parent history unless `load_parent_events=False` (05-src.md:140-141, 06-tests.md:96-105).
- **Interactive means terminal I/O by default:** `interactive=True` injects a `cli_input` tool that blocks on terminal input, and `@task`/`@flow` inference (docstring to objective, return annotation to `result_type`, call args to `context`) can surprise when docstrings or annotations are informal (`src/controlflow/agents/agent.py:194`, `src/controlflow/decorators.py:124`, `src/controlflow/decorators.py:20`).

## 11. How It Compares to Alternatives

- Marvin (PrefectHQ): the designated successor; ControlFlow's next-generation engine was merged into Marvin, so new work should target Marvin rather than this archived repo (01-overview.md:8).
- LangGraph (LangChain): graph-state-machine orchestration over the same LangChain chat models ControlFlow adapts; ControlFlow instead centers on tasks with `result_type` coercion, turn strategies, and flow threads with `depends_on`/`parent` graphs.
- AutoGen (Microsoft): multi-agent conversations with speaker-transition logic; ControlFlow's analogue is explicit `TurnStrategy` (`Popcorn`, `RoundRobin`, `MostBusy`, `Moderated`) plus `completion_agents` and per-task agent lists.
- CrewAI: role-based crews of agents with tasks and tools; ControlFlow's analogue is `Agent(name, instructions, tools, memories, model)` assigned per `Task` inside a `Flow`, with Prefect 3.0 observability and Pydantic-typed results rather than crew YAML.

Positioning: ControlFlow is a task-first, Prefect-observable Python layer over LangChain tool-calling models, distinct in making the typed completable task (not the graph node or crew role) the primary abstraction.

## Appendix: Selected Code Snippets

1. Minimal run (`01-overview.md:30-34`):

```python
import controlflow as cf

result = cf.run("Write a short poem about artificial intelligence")

print(result)
```

2. Public package API (`src/controlflow/__init__.py:9`):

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

3. Agent fields (`src/controlflow/agents/agent.py:64`):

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

4. Flow fields (`src/controlflow/flows/flow.py:24`):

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
