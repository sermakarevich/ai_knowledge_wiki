[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# tests
**In one sentence:** The `tests/` tree verifies agents, tasks, flows, orchestration, tools, memory, LLM wiring, and run entrypoints with unit, fixture-driven, and live-LLM tests.
## Key points
- `tests/agents/test_agents.py` checks `Agent` init, `model` string loading (`"openai/gpt-4o-mini"`), default `"Marvin"` agent, prompts, serialization, `LLMRules`, context, and handler-driven `run`/`run_async` (tests/agents/test_agents.py:23-226).
- `tests/flows/test_flows.py` and `tests/flows/test_graph.py` check `Flow` init/context/history/default-agent behavior and `Graph` task/edge bookkeeping, upstream/downstream queries, and `topological_sort` ordering (tests/flows/test_flows.py:1-216, tests/flows/test_graph.py:1-178).
- `tests/tasks/test_tasks.py` plus `tests/tasks/test_validators.py` check `Task` status/inheritance/result-type/result-validator behavior and standalone `between`/`has_len`/`is_email`/`is_url`/`has_keys`/`chain` validators (tests/tasks/test_tasks.py:1-640, tests/tasks/test_validators.py:13-83).
- `tests/orchestration/test_orchestrator.py` and `tests/orchestration/test_turn_strategies.py` check `Orchestrator` call/turn limits, agent selection, `AllComplete`/`AnyComplete`/`FnCondition`/lambda/compound `run_until`, and each `TurnStrategy`'s tool and next-agent choice (tests/orchestration/test_orchestrator.py:1-252, tests/orchestration/test_turn_strategies.py:36-124).
- `tests/test_run.py` checks `run`/`run_async`/`run_tasks`/`run_tasks_async` results, `AnyComplete`/`AnyFailed`/`MaxLLMCalls` end conditions, handler event capture, and `Stream` filtering (`CONTENT`, `TOOLS`, `COMPLETION_TOOLS`, `TASK_EVENTS`) (tests/test_run.py:1-289).
- `tests/fixtures/controlflow.py`, `tests/conftest.py`, and `tests/fixtures/instructions.py` provide session `prefect_test_harness`, `temporary_settings`, `InMemoryHistory`/`ChromaMemory` defaults isolation, `fake_llm`/`default_fake_llm`, and `unit_test_instructions` (tests/fixtures/controlflow.py:1-68, tests/conftest.py:1-14, tests/fixtures/instructions.py:1-12).
- `tests/llm/test_models.py`, `tests/memory/test_memory.py`, `tests/tools/test_tools.py`, and `tests/test_settings.py` check provider-prefixed `get_model("provider/model")` loading, `Memory.add`/`search`/`delete`, `@tool`/`Tool.from_function` schema/description/run semantics, and default plus `temporary_settings` behavior (tests/llm/test_models.py:11-73, tests/memory/test_memory.py:8-47, tests/tools/test_tools.py:13-422, tests/test_settings.py:11-127).
- Truncated in the chunk: `tests/tasks/test_tasks.py` cuts off inside `TestResultValidator` and `tests/tools/test_tools.py` cuts off inside `TestToolAvailability`; claims below cover only the visible portion (tests/tasks/test_tasks.py:407-408, tests/tools/test_tools.py:388-389).

---
## Agents (`tests/agents/test_agents.py`)
Covers `Agent` construction, models, defaults, prompts, serialization, rules, context, and handler runs (tests/agents/test_agents.py:1-227):

```python
agent = Agent("talk like a pirate")
assert agent.instructions == "talk like a pirate"
```

```python
agent1 = Agent(model="openai/gpt-4o-mini")
assert isinstance(agent1.model, ChatOpenAI)
assert agent1.model.model_name == "gpt-4o-mini"
```

- Invalid model strings raise: `Agent(model="gpt-4o")` → `ValueError, match="The model \`gpt-4o\` is not valid."` (tests/agents/test_agents.py:52-54); unknown provider `Agent(model="abc/def")` → `ValueError, match="Could not load provider \`abc\` automatically"` (tests/agents/test_agents.py:56-60).
- Default agent is `controlflow.defaults.agent.name == "Marvin"` with `tools == []` and `model is None`, and `Task("task").get_agents() == [controlflow.defaults.agent]` (tests/agents/test_agents.py:82-91); assigning `controlflow.defaults.agent = new_default_agent` changes `Task.get_agents()` (tests/agents/test_agents.py:93-102).
- Prompt behavior: `agent.prompt is None` by default; `get_prompt()` starts with `"# Agent"`; `Agent(prompt="Custom Prompt").get_prompt() == "Custom Prompt"`; `Agent(name="abc", prompt="{{ agent.name }}").get_prompt() == "abc"` (tests/agents/test_agents.py:117-135).
- `serialize_for_prompt()` returns `name`, `description`, `interactive`, `id`, `tools` keys (tests/agents/test_agents.py:138-146); `_serialize_tools` exposes `name`/`description` (`"dummy_tool"` / `"Dummy tool description"`) (tests/agents/test_agents.py:148-157).
- `get_llm_rules()` returns `LLMRules`, specialized to `OpenAIRules` for `ChatOpenAI` and `AnthropicRules` for `ChatAnthropic`, or the injected `llm_rules` instance (tests/agents/test_agents.py:160-164, tests/agents/test_agents.py:212-226).
- Handler runs assert both `handler.events` and exactly one `handler.agent_messages` entry for sync `agent.run(..., result_type=int, handlers=[handler], max_llm_calls=1)` and `await agent.run_async(...)` under `default_fake_llm` (tests/agents/test_agents.py:188-209).

## AI tests (`tests/ai_tests/test_tasks.py`)
Live-LLM task-result checks under `unit_test_instructions` (tests/ai_tests/test_tasks.py:1-23):

```python
task = Task("return 3", result_type=int)
assert task.run() == 3
```

```python
task = Task("the name is John Doe", result_type=Name)
result = task.run()
assert result == Name(first="John", last="Doe")
```

## CLI (`tests/cli/test_cli.py`)
`version` command prints both versions and exits 0 (tests/cli/test_cli.py:8-13):

```python
result = runner.invoke(app, ["version"])
assert result.exit_code == 0
assert f"ControlFlow version: {controlflow.__version__}" in result.stdout
assert f"Prefect version: {prefect.__version__}" in result.stdout
```

## Harness and fixtures (`tests/conftest.py`, `tests/fixtures/`)
Session harness runs Prefect against a temporary sqlite DB (tests/conftest.py:5-11):

```python
@pytest.fixture(autouse=True, scope="session")
def prefect_test_fixture():
    with prefect_test_harness():
        yield
```

| Fixture | Scope/autouse | What it sets |
|---|---|---|
| `temp_controlflow_settings` | session, autouse | `temporary_settings(enable_default_print_handler=False, log_all_messages=True, log_level="DEBUG", orchestrator_max_agent_turns=10, orchestrator_max_llm_calls=10)` (tests/fixtures/controlflow.py:11-17) |
| `reset_settings_after_each_test` | autouse | `temporary_settings()` reset per test (tests/fixtures/controlflow.py:20-23) |
| `temp_controlflow_defaults` | autouse | `defaults.history = InMemoryHistory()`; `defaults.memory_provider = ChromaMemory(PersistentClient(tmp_path))` (tests/fixtures/controlflow.py:25-42) |
| `reset_defaults_after_each_test` | autouse | monkeypatches every `controlflow.defaults` attr to itself for per-test reset (tests/fixtures/controlflow.py:45-52) |
| `fake_llm` / `default_fake_llm` | per-test | `FakeLLM(responses=[])`; latter sets `controlflow.defaults.model = fake_llm` (tests/fixtures/controlflow.py:55-63) |
| `unit_test_instructions` | per-test | `instructions("You are being unit tested. Be as fast and concise as possible. Do not post unecessary messages.")` (tests/fixtures/instructions.py:8-12) |

`tests/fixtures/__init__.py` re-exports both fixture modules via `from .instructions import *` and `from .controlflow import *` (tests/fixtures/__init__.py:1-3).

## Deprecated (`tests/deprecated/`)
`user_access=True` is deprecated since 0.9 and maps to interactive (tests/deprecated/test_agent.py:1-11, tests/deprecated/test_task.py:1-11):

```python
with pytest.warns(DeprecationWarning):
    a = controlflow.Agent(user_access=True)
    assert a.interactive is True
```

```python
with pytest.warns(DeprecationWarning):
    t = controlflow.Task("test", user_access=True)
    assert t.interactive
```

## Events/history (`tests/events/test_history.py`)
`FileHistory(base_path=tmp_path)` writes `<thread_id>.json`, isolates by `base_path`, auto-creates subdirs, round-trips empty content, returns `[]` for unknown threads, and raises `OSError` for `/invalid-path` (tests/events/test_history.py:1-100):

```python
h = FileHistory(base_path=tmp_path)
h.add_events(thread_id, [event])
assert (tmp_path / f"{thread_id}.json").exists()
```

`Flow(thread_id=..., history=FileHistory(...))` shares events across `Flow` objects with the same `thread_id` and isolates `"abc"` from `"xyz"` (tests/events/test_history.py:101-124).

## Flows (`tests/flows/test_flows.py`, `tests/flows/test_sign_guestbook.py`)
`Flow()` defaults: `thread_id is not None`, `tools == []` (`len == 0`), `default_agent is None`, `context == {}` (tests/flows/test_flows.py:1-7); custom `tools=[tool1, tool2]` and `context={"key": "value"}` are stored verbatim (tests/flows/test_flows.py:9-24).
Context tracking: `with Flow() as flow: ctx.get("flow") == flow`; `get_flow()` is `None` outside; reentrant and nested `Flow` contexts restore the outer flow; entering a `Flow` clears `ctx.tasks` and new tasks get `parent is None` (tests/flows/test_flows.py:27-72).
History: empty flow returns `[]`; child `Flow()` inside a parent inherits `["hello", "world"]`; `load_parent_events=False` returns `[]`; child-only `"goodbye"` is visible to the child (3 events) but not the parent (2 events); same-`thread_id` flows share one event (tests/flows/test_flows.py:74-171).
Agent defaulting: `Flow(default_agent=agent1).default_agent == agent1`; inside `with Flow(default_agent=agent): Task("t2").get_agents() == [agent]` (tests/flows/test_flows.py:173-188).
Prompt: `flow.prompt is None`; `get_prompt()` starts with `"# Flow"`; `Flow(prompt="Custom Prompt")` returns verbatim; `Flow(prompt="{{ flow.name }}", name="abc")` renders `"abc"` (tests/flows/test_flows.py:191-216).
Guestbook multi-agent flow is present but skipped: `@pytest.mark.skip(reason="Skipping test for now")` with `GUESTBOOK == ["a", "b", "c"]` assertion unreachable (tests/flows/test_sign_guestbook.py:1-51).

## Flow graph (`tests/flows/test_graph.py`)
`Graph()` starts with zero tasks/edges; `add_task`/`add_edge` register endpoints; `Graph(tasks=[task1, task2, task3])` derives `DEPENDENCY` edges from `depends_on` and `SUBTASK` edges from `parent` (tests/flows/test_graph.py:6-54):

```python
edge = Edge(upstream=task1, downstream=task2, type=EdgeType.DEPENDENCY)
```

- `upstream_edges()`/`downstream_edges()` return per-task edge lists (tests/flows/test_graph.py:57-74).
- `topological_sort()` respects chains, uses creation time to tiebreak (`[task1, task2, task3, task4]`), handles fan-in/fan-out, and supports `topological_sort(tasks=[task3, task1]) == [task1, task3]` (tests/flows/test_graph.py:77-121).
- `upstream_tasks([task3]) == [task1, task2, task3]` and `downstream_tasks([task1]) == [task1, task2, task3]`; passing `[task1, task3]` still yields the full ordered set (tests/flows/test_graph.py:124-164).

## LLM models (`tests/llm/test_models.py`)
Provider-prefixed `get_model("provider/model")` loading (tests/llm/test_models.py:11-54):

| Input string | Class | Model attr |
|---|---|---|
| `"openai/gpt-4o-mini"` | `ChatOpenAI` | `model_name == "gpt-4o-mini"` |
| `"anthropic/claude-3-haiku-20240307"` | `ChatAnthropic` | `model == "claude-3-haiku-20240307"` |
| `"azure-openai/gpt-4"` | `AzureChatOpenAI` | `model_name == "gpt-4"` |
| `"google/gemini-1.5-pro"` | `ChatGoogleGenerativeAI` | `model == "models/gemini-1.5-pro"` |
| `"groq/mixtral-8x7b-32768"` | `ChatGroq` | `model_name == "mixtral-8x7b-32768"` |
| `"ollama/qwen2.5"` | `ChatOllama` | `model == "qwen2.5"` |

Errors: `get_model("gpt-4o")` → `ValueError, match="The model \`gpt-4o\` is not valid."`; `get_model("unsupported/model-name")` → `ValueError, match="Could not load provider \`unsupported\` automatically."` (tests/llm/test_models.py:58-67); kwargs pass through, e.g. `get_model("anthropic/claude-3-haiku-20240307", temperature=0.7).temperature == 0.7` (tests/llm/test_models.py:70-73).

## Memory (`tests/memory/test_memory.py`)
`Memory(key="test", instructions="test")` stores `"The number is 42"`, retrieves it via `search("numbers")`, deletes by `m.add(...)` id, and returns both entries after two adds (tests/memory/test_memory.py:8-29). Provider loading: `provider="invalid"` raises `ValueError`; `provider="chroma-db"` yields `ChromaMemory`; an explicit `ChromaMemory(client=PersistentClient(...))` instance is accepted (tests/memory/test_memory.py:32-47).

## Orchestrator (`tests/orchestration/test_orchestrator.py`)
Limit semantics via a `TwoCallTurnStrategy` ending every 3rd call: `run(max_llm_calls=5)` → 5 calls; `run(max_agent_turns=3)` → 6 calls; both caps with `model_kwargs={"tool_choice": "required"}` → 6 calls; defaults → 10 calls (tests/orchestration/test_orchestrator.py:13-81).
Creation: `Orchestrator(tasks=[task], flow=flow, agent=agent)` stores all three; `agent=None` is allowed; `run(max_agent_turns=0)` picks an agent from the task (`agent in [agent1, agent2]`) but keeps a preset `agent1` (tests/orchestration/test_orchestrator.py:84-136).
End conditions mock `run_agent_turn` and check `AllComplete`, `AnyComplete`, `FnCondition(lambda context: context.orchestrator.tasks[1].is_complete())`, plain lambdas, and `FnCondition(False) | FnCondition(True)` compound conditions (tests/orchestration/test_orchestrator.py:139-252).

## LLM rules canary (`tests/orchestration/test_rules.py`)
Documents a langchain Union-ordering bug as reference-only: `OpenAIFirst` accepts `ChatOpenAI` but rejects `AzureChatOpenAI` and vice versa, while `OpenAIRules(model=openai|azure)` accepts both (tests/orchestration/test_rules.py:11-62).

## Turn strategies (`tests/orchestration/test_turn_strategies.py`)
Fixtures build `Agent1..3`, six tasks round-robined across agents, and `available_agents = {agents[0]: tasks[0:3], agents[1]: tasks[3:5], agents[2]: tasks[5:6]}` (tests/orchestration/test_turn_strategies.py:15-31):

| Strategy | `get_tools(...)[0].name` | `get_next_agent` behavior |
|---|---|---|
| `SingleAgent(agent=agents[0])` | `"end_turn"` | stays on current agent (tests/orchestration/test_turn_strategies.py:36-44) |
| `Popcorn()` | `"delegate_to_agent"` | stays unless `strategy.next_agent = agents[1]` (tests/orchestration/test_turn_strategies.py:47-59) |
| `Random()` | `"end_turn"` | any of `agents` (tests/orchestration/test_turn_strategies.py:62-71) |
| `RoundRobin()` | `"end_turn"` | `agents[0]→agents[1]`, `agents[2]→agents[0]` (tests/orchestration/test_turn_strategies.py:74-86) |
| `MostBusy()` | `"end_turn"` | `agents[0]` (3 tasks) (tests/orchestration/test_turn_strategies.py:89-97) |
| `Moderated(moderator=agents[0])` | moderator `"delegate_to_agent"`, others `"end_turn"` | moderator delegates via `next_agent`, non-moderator returns to moderator (tests/orchestration/test_turn_strategies.py:100-124) |

## Tasks (`tests/tasks/test_tasks.py` — visible portion; file truncated)
Status coverage asserts `INCOMPLETE_STATUSES | COMPLETE_STATUSES == set(TaskStatus)`; `ctx.tasks` opens/closes as a stack; `Task()` without objective raises `ValueError`; new tasks are `PENDING` with `result is None` (tests/tasks/test_tasks.py:1-48). `mark_successful(result=5)`/`mark_failed(reason=...)` set `SUCCESSFUL`/`FAILED`; dependencies link `depends_on`/`_downstreams`; `parent=` and task-context nesting link `_subtasks`/`parent` (tests/tasks/test_tasks.py:59-103).
Agent resolution order: explicit `agents=[agent]` wins; else parent task agents; else `Flow(default_agent)`; else `controlflow.defaults.agent` (tests/tasks/test_tasks.py:105-156). Status helpers cover `is_incomplete/is_running/is_complete/is_successful/is_failed/is_skipped`, `is_ready` gating on completion and `depends_on`, and distinct `hash(task1) != hash(task2)` (tests/tasks/test_tasks.py:169-234).
Prompts: default `prompt is None`; `get_prompt()` starts with `"- id:"` and contains `"- objective: test"` and `"- context:"`; `prompt="{{ task.objective }}"` renders the objective (tests/tasks/test_tasks.py:237-257). Result types coerce `dict[str,int]`/`List`/`Dict`, parse Pydantic `Name`, honor `Annotated[str, ...]`, and enforce tuple-choice validation (`result=7` against `(4,5,6)` raises `ValueError`) plus `Literal`/`Enum`/constrained-list choices (tests/tasks/test_tasks.py:260-407). **Cut:** the chunk truncates inside `TestResultValidator` at `raise ValueError("Value m`, so validator-task assertions beyond that point are not covered here (tests/tasks/test_tasks.py:407-408).

## Validators (`tests/tasks/test_validators.py`)
Standalone validator checks (tests/tasks/test_validators.py:13-38):

```python
chained = chain(add_one, multiply_by_two)
assert chained(3) == 8  # (3 + 1) * 2 = 8
```

```python
validator = between(min_value=0, max_value=10)
```

- `has_len(min_length=2, max_length=5)` accepts `[1,2]`/`"hello"`, rejects length 1 and 6; `is_email()`/`is_url()` accept valid values and raise `ValueError` otherwise; `has_keys({"name","age"})` rejects `{"name": "John"}` (tests/tasks/test_validators.py:22-38).
- Task integration: `Task(objective=..., result_type=str, result_validator=chain(has_len(min_length=10, max_length=30), is_email()))` accepts `"user@example.com"` and rejects non-emails, short `"u@ex.com"`, and overlong addresses (tests/tasks/test_validators.py:41-59).

## Decorators (`tests/test_decorator.py`)
`@controlflow.task` maps docstring → `objective` (`"write a poem about \`topic\`"`), function name → `task.name`, return annotation → `result_type`; returning a string from the body puts it in `task.context["Additional context"]`; `objective=` kwarg overrides the docstring; direct calls run the task (e.g. fruit extraction returns `["apples", "bananas"]`) (tests/test_decorator.py:1-41, tests/test_decorator.py:129-163).
`@controlflow.flow` preserves sync/async return values, `__name__`/`__doc__`, partial application (`controlflow.flow(thread="custom_thread")`), explicit `thread`/`instructions` args, and `context_kwargs=["x","z"]` filtering (`{"x": 1, "z": "test"}` vs `{}` without the option) (tests/test_decorator.py:45-127).

## Defaults (`tests/test_defaults.py`)
`controlflow.defaults.model/agent/history` reject non-models (`5`) with `pydantic.ValidationError`; setting them propagates to `Agent().get_model()`, `Task("").get_agents()`, and `Flow().history` (tests/test_defaults.py:9-50).

## Instructions (`tests/test_instructions.py`)
`get_instructions()` stack semantics: `[]` → `["abc"]` → `["abc","def"]` unwinding, with `None`/`""` contributing nothing (tests/test_instructions.py:4-28).

## Planning (`tests/test_planning.py`)
Only a placeholder exists: `TestGenerateSubtasks.test_generate_subtasks: pass` (tests/test_planning.py:1-4).

## Run entrypoints (`tests/test_run.py`)
`run("what's 2 + 2", result_type=int) == 4` sync and async; handler variants capture `events` and one `agent_message` at `max_llm_calls=1` (tests/test_run.py:44-51, tests/test_run.py:28-51). `run_tasks`/`run_tasks_async` honor `AnyComplete`, `AnyFailed` (with `raise_on_failure=False`), `MaxLLMCalls(1)` (leaves tasks incomplete), and `AnyComplete(min_complete=2)` / `AnyFailed(min_failed=2)` thresholds (tests/test_run.py:54-176).
Streaming: `run(..., stream=True, max_llm_calls=1)` yields `> 5` events; task streams emit `orchestrator-start` → `agent-turn-start` → ... → `orchestrator-end` plus `agent-message(-delta)`, `agent-content(-delta)`, `agent-tool-call`; `Stream.CONTENT`/`Stream.TOOLS`/`Stream.COMPLETION_TOOLS` filter to their event subsets; `Stream.TASK_EVENTS` ends with `task-success` and `result[0][0].task is task` (tests/test_run.py:178-289).

## Settings (`tests/test_settings.py`)
Defaults assert `tools_raise_on_error is False`, `tools_verbose is True`, `llm_model == "openai/gpt-4o-mini"`, `prefect_log_level == "DEBUG"`; `temporary_settings(tools_raise_on_error=True)` restores `False` on exit (tests/test_settings.py:11-20). Prefect log level `WARNING`→`ERROR`→`DEBUG` filtering is checked via `caplog`; missing `OPENAI_API_KEY` warns `"The default LLM model could not be created"` on import but `get_default_model()` raises `OpenAIError` and `Agent().get_model()` raises `ValueError("No model provided and no default model could be loaded")` (tests/test_settings.py:23-89).

## Tools (`tests/tools/test_lc_tools.py`, `tests/tools/test_tools.py` — latter truncated)
LangChain interop drives `LCBaseTool` (`TestTool`/`x: int`) and `DuckDuckGoSearchRun` (`duckduckgo_search`/`query`) through `FakeLLM` `AIMessage`+`ToolCall` events with mocked `_run`, asserting `mock_run.assert_called()` after `task.run(max_agent_turns=1)` (tests/tools/test_lc_tools.py:1-74).
`Tool.from_function` and `@tool` agree (`style` param): `run({})` executes, missing docstring → `"(No description provided)"`, docstring → description, function name → tool name, `int`/`float`/untyped params → `integer`/`number`/untyped schemas, `Annotated`/`Field` descriptions load unless `include_param_descriptions=False`, return `Annotated` appends to description unless `include_return_description=False`, `instructions=` stored, >1024-char descriptions raise, and custom `parameters=` dicts override generation (tests/tools/test_tools.py:13-181). Non-serializable returns are allowed but non-serializable args raise `ValueError("Could not generate a schema for tool")`; `@tool(name=...)`/`@tool(description=...)` override; `handle_tool_call` returns `ToolMessage` with stringified content, `tool_result`, and `is_failed` metadata for errors/unknown tools, attaching `agent` when given (tests/tools/test_tools.py:184-274). **Cut:** the chunk truncates inside `TestToolAvailability` (`"Tests that an agent can`), so agent/flow/task tool-availability assertions beyond that line are not covered here (tests/tools/test_tools.py:388-389).

## Utilities (`tests/utilities/test_general.py`, `tests/utilities/test_testing.py`)
`general.unwrap` joins single newlines to spaces, preserves paragraph breaks, dedents/ strips (`""`, `"\n\n\n"` → `""`) (tests/utilities/test_general.py:4-42). `record_events()` yields `[]` when idle and captures `orchestrator-message`, `agent-message` (with matching `ai_message`), and `tool-result` (with `mark_task_12345_successful` call id, `'Task #12345 ("say hello") marked successful.'`, non-error, completion/success tool metadata) for a `FakeLLM`-driven task (tests/utilities/test_testing.py:6-52).

**Covers:** tests/agents/test_agents.py, tests/ai_tests/test_tasks.py, tests/cli/test_cli.py, tests/conftest.py, tests/deprecated/test_agent.py, tests/deprecated/test_task.py, tests/events/test_history.py, tests/fixtures/__init__.py, tests/fixtures/controlflow.py, tests/fixtures/instructions.py, tests/flows/test_flows.py, tests/flows/test_graph.py, tests/flows/test_sign_guestbook.py, tests/llm/test_models.py, tests/memory/test_memory.py, tests/orchestration/test_orchestrator.py, tests/orchestration/test_rules.py, tests/orchestration/test_turn_strategies.py, tests/tasks/test_tasks.py (visible part only; truncated inside TestResultValidator), tests/tasks/test_validators.py, tests/test_decorator.py, tests/test_defaults.py, tests/test_instructions.py, tests/test_planning.py, tests/test_run.py, tests/test_settings.py, tests/tools/test_lc_tools.py, tests/tools/test_tools.py (visible part only; truncated inside TestToolAvailability), tests/utilities/test_general.py, tests/utilities/test_testing.py
