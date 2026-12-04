> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .agents
**In one sentence:** The `.agents` directory is a set of 11 agent-skills (builder, architecture, debug, git, review, sample-creator, setup, style, unit-design, unit-guide, verify-snippets) that document how to build, run, test, review, and contribute ADK Python agents and workflows.
## Key points
- The `.agents` component contains 62 source files, all under `.agents/skills/` (chunk header at `02-agents.md:5`).
- `adk-agent-builder` builds LLM agents with tools, graph `Workflow`s of function and agent nodes, conditional routing, fan-out/join, schema-validated delegation, human-in-the-loop pauses, and pytest coverage (`.agents/skills/adk-agent-builder/SKILL.md:10-22`).
- `adk-architecture` explains the runtime as a graph of nodes where `BaseNode` is the unit of execution and `Workflow` schedules nodes along edges (`.agents/skills/adk-architecture/SKILL.md:27-29`).
- `adk-debug` diagnoses misbehaving agents via `adk run --jsonl`, `adk web` session/trace/debug endpoints, sessions, events, tool calls, and the exact LLM request (`.agents/skills/adk-debug/SKILL.md:3-13`).
- `adk-git` writes Conventional Commits (`<type>(<scope>): <description>`) and PR descriptions with linked-issue and testing-plan sections (`.agents/skills/adk-git/SKILL.md:24-26`).
- `adk-review` reviews the working-tree diff against seven dimensions and emits a prioritized findings report, fixing only when asked (`.agents/skills/adk-review/SKILL.md:7-13`).
- `adk-setup` bootstraps a `uv` virtualenv with `uv sync --all-extras`, pre-commit hooks, and `pytest tests/unittests -n auto` as the success criterion (`.agents/skills/adk-setup/SKILL.md:8-12`).
- `adk-style`, `adk-unit-design`, `adk-unit-guide`, and `adk-verify-snippets` own conventions, as-built design docs at `docs/design/{topic}/{unit}/index.md`, usage guides at `docs/guides/{topic}/{unit}/index.md`, and Markdown snippet verification via `verify_md.py` + `run.py` (`.agents/skills/adk-style/SKILL.md:3-10`, `.agents/skills/adk-unit-design/SKILL.md:3-11`, `.agents/skills/adk-unit-guide/SKILL.md:3-12`, `.agents/skills/adk-verify-snippets/SKILL.md:3-11`).
---
## adk-agent-builder (agent + workflow construction)
Skill entry (`.agents/skills/adk-agent-builder/SKILL.md:25-32`):

> Read only the reference that matches the task. Loading the whole tree costs context and buries the part that matters.
> Every API below was checked against `google-adk` 2.6.2. If a symbol is missing at runtime, read the source under `src/google/adk/` rather than guessing a neighbouring name.

Task-to-reference router (`.agents/skills/adk-agent-builder/SKILL.md:34-40`):

| Task | Reference |
|---|---|
| First agent, environment, `adk` CLI | `references/getting-started.md` |
| Which import path is the canonical one | `references/import-paths.md` |
| The rules that cause most runtime failures | `references/best-practices.md` |

Building blocks (`.agents/skills/adk-agent-builder/SKILL.md:42-52`): `tool-catalog.md`, `function-nodes.md`, `llm-agent-nodes.md`, `task-mode.md` (`mode='task'` and `mode='single_turn'` delegation). Graph orchestration (`.agents/skills/adk-agent-builder/SKILL.md:54-68`): `routing-and-conditions.md`, `parallel-and-fanout.md`, `dynamic-nodes.md` (`ctx.run_node()`), `human-in-the-loop.md` (`RequestInput`), `advanced-patterns.md`, `multi-agent.md` (chat-transfer hierarchies plus deprecated `SequentialAgent`/`LoopAgent`/`ParallelAgent` shells that `Workflow` replaces). Runtime/verification (`.agents/skills/adk-agent-builder/SKILL.md:70-79`): `state-and-events.md` (`Context`, `Event`), `session-and-state.md`, `callbacks-and-plugins.md` (six agent callbacks and app-level plugins), `testing.md` (`pytest` with `InMemoryRunner`).

Getting started (`.agents/skills/adk-agent-builder/references/getting-started.md:7-15`):

| Command | What it does |
|---|---|
| `adk create {agent_name}` | Scaffolds an agent directory |
| `adk run {agent_dir}` | Runs the agent in the terminal |
| `adk web {agent_dir}` | Dev server on `http://localhost:8000` (development only) |
| `adk api_server {agent_dir}` | HTTP API for the agent |

Environment requires Python 3.10+ via `uv venv --python python3.11 .venv` + `uv pip install google-adk` (`.agents/skills/adk-agent-builder/references/getting-started.md:17-24`). `.env` goes in the agent directory beside `agent.py`, not its parent (`.agents/skills/adk-agent-builder/references/getting-started.md:28-30`):

```bash
GOOGLE_GENAI_USE_ENTERPRISE=FALSE
GOOGLE_API_KEY=YOUR_API_KEY
```

```bash
GOOGLE_GENAI_USE_ENTERPRISE=TRUE
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1
```

`GOOGLE_GENAI_USE_VERTEXAI` still works but emits `DeprecationWarning`; `GOOGLE_GENAI_USE_ENTERPRISE` wins when both are set (`.agents/skills/adk-agent-builder/references/getting-started.md:53-55`). Directory layout (`.agents/skills/adk-agent-builder/references/getting-started.md:58-64`): `my_agent/__init__.py` (`from . import agent`), `agent.py` (defines `root_agent` and optionally `app`), `.env`; without the re-export the agent will not appear in `adk web` (`.agents/skills/adk-agent-builder/references/getting-started.md:68-70`).

Minimal agent (`.agents/skills/adk-agent-builder/references/getting-started.md:76-102`):

```python
from google.adk import Agent

root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='An assistant that reports the weather.',
    instruction=(
        'You are a helpful assistant. Use get_weather to look up the'
        ' weather in any city. Be concise.'
    ),
    tools=[get_weather],
)
```

`LlmAgent` (aliased as `Agent`) fields (`.agents/skills/adk-agent-builder/references/getting-started.md:104-111`): `model`, `instruction` (`{var}` resolves from session state), `tools` (callables; name/docstring/hints become schema), `description` (parent routing decision), `output_key` (state key for final text). Smallest workflow (`.agents/skills/adk-agent-builder/references/getting-started.md:150-153`):

```python
from google.adk import Workflow

def greet(node_input: str) -> str:
  return f'Hello! You said: {node_input}'

root_agent = Workflow(name='my_workflow', edges=[('START', greet)])
```

Function nodes: any Python function can be a node; put the callable straight into `edges` and the framework wraps it in `FunctionNode` (`.agents/skills/adk-agent-builder/references/function-nodes.md:3-5`). Parameter resolution (`.agents/skills/adk-agent-builder/references/function-nodes.md:14-20`):

| Parameter name | Bound to |
|---|---|
| `ctx` | the workflow `Context` |
| `node_input` | the predecessor node's output |
| anything else | `ctx.state[param_name]`, falling back to the default |

`parameter_binding='node_input'` binds every parameter from a `node_input` dict instead of state and infers `input_schema`/`output_schema` (`.agents/skills/adk-agent-builder/references/function-nodes.md:40-43`). A plain return is wrapped in `Event(output=...)`; returning `None` emits no event so no downstream fires (`.agents/skills/adk-agent-builder/references/function-nodes.md:47-48`). Input coercion runs each argument through a Pydantic `TypeAdapter` (`.agents/skills/adk-agent-builder/references/function-nodes.md:76-87`): `BaseModel` dict-to-model, nested `list[Model]`/`dict[K,Model]` recursion, `str` from `types.Content` (drops non-text parts with warning), else `TypeAdapter` (`TypeError` on mismatch). Explicit construction is keyword-only including `func` (`.agents/skills/adk-agent-builder/references/function-nodes.md:119-130`):

```python
api_node = FunctionNode(
    func=flaky_api_call,
    name='api_call',
    rerun_on_resume=True,
    retry_config=RetryConfig(max_attempts=3, initial_delay=1.0),
    timeout=30.0,
)
```

`@node` accepts `name`, `rerun_on_resume`, `retry_config`, `timeout`, `parallel_worker`, `max_parallel_workers`, `auth_config`, `parameter_binding` (`.agents/skills/adk-agent-builder/references/function-nodes.md:155-156`).

LLM-as-node: put an `LlmAgent` straight into `edges`; no wrapper class to import, wrapping is internal (`.agents/skills/adk-agent-builder/references/llm-agent-nodes.md:3-11`). Next-node input (`.agents/skills/adk-agent-builder/references/llm-agent-nodes.md:31-34`):

| Agent config | `node_input` for the next node |
|---|---|
| no `output_schema` | `str` — model's text parts, concatenated, thoughts excluded |
| `output_schema=MyModel` | `dict` — validated model, `model_dump(exclude_none=True)` |

Auto-wrapping defaults an `LlmAgent` in a workflow to `mode='single_turn'`, `rerun_on_resume=True`, and its own content branch (`.agents/skills/adk-agent-builder/references/llm-agent-nodes.md:69-73`); `mode='chat'` is only legal directly after `START` (`.agents/skills/adk-agent-builder/references/llm-agent-nodes.md:93-94`). `output_key` writes output into session state (`.agents/skills/adk-agent-builder/references/llm-agent-nodes.md:117-127`); `include_contents='none'` runs without session history (`.agents/skills/adk-agent-builder/references/llm-agent-nodes.md:131-142`). Model knobs go in `generate_content_config`, never instructions/tools/schema (`.agents/skills/adk-agent-builder/references/llm-agent-nodes.md:164-181`).

Task delegation modes (`.agents/skills/adk-agent-builder/references/task-mode.md:8-16`): unset means `'chat'` as sub-agent, `'single_turn'` as workflow node.

| Mode | How the parent reaches it | User interaction | How it finishes |
|---|---|---|---|
| `chat` | `transfer_to_agent` tool | full conversation | transfers back |
| `task` | tool named after sub-agent | can ask user for clarification | calls `finish_task` |
| `single_turn` | tool named after sub-agent | none | calls `finish_task` |

Defaults without schemas are `{'request': str}` for the delegation tool and `{'result': str}` for `finish_task` (`.agents/skills/adk-agent-builder/references/task-mode.md:118-126`); `mode='task'` attaches `finish_task` automatically with nothing to import (`.agents/skills/adk-agent-builder/references/task-mode.md:133-137`).

Routing: a node emits `Event(route=...)`; edges leaving that node decide successors (`.agents/skills/adk-agent-builder/references/routing-and-conditions.md:3-4`). Dict routing `(classify, {'success': handle_success, 'error': handle_error})` is the default; three-tuple `(classify, handle_success, 'success')` is one-target-at-a-time (`.agents/skills/adk-agent-builder/references/routing-and-conditions.md:18-28`). Routes are `str`/`bool`/`int` or lists thereof (`.agents/skills/adk-agent-builder/references/routing-and-conditions.md:50-57`); `'__DEFAULT__'` (`DEFAULT_ROUTE`) fires when no other route matches (`.agents/skills/adk-agent-builder/references/routing-and-conditions.md:60-68`).

Parallel: fan-out `(analyze_text, translate_text, summarize_text)` sends same output concurrently; `JoinNode` waits for every predecessor then fires once with `dict` keyed by predecessor name (`.agents/skills/adk-agent-builder/references/parallel-and-fanout.md:16-47`). `parallel_worker=True` runs one node per list item concurrently, emitting a list in input order; no `ParallelWorker` class to import (`.agents/skills/adk-agent-builder/references/parallel-and-fanout.md:76-98`); `max_parallel_workers=N` caps concurrency, must be ≥1 (`.agents/skills/adk-agent-builder/references/parallel-and-fanout.md:100-106`).

Dynamic nodes: `await ctx.run_node(...)` runs another node from inside a node (`.agents/skills/adk-agent-builder/references/dynamic-nodes.md:3-5`).

```python
await ctx.run_node(
    node,
    node_input=None,
    *,
    use_as_output=False,
    run_id=None,
    use_sub_branch=False,
    override_branch=None,
)
```

Rules: caller needs `rerun_on_resume=True`; explicit `run_id` must contain a non-digit; `use_as_output=True` at most once per parent execution; `await` directly, never `asyncio.create_task()` (`.agents/skills/adk-agent-builder/references/dynamic-nodes.md:44-61`).

Human-in-the-loop: yield/return `RequestInput` (`.agents/skills/adk-agent-builder/references/human-in-the-loop.md:12-20`):

| Field | Type | Notes |
|---|---|---|
| `interrupt_id` | `str` | Auto-generated UUID when omitted |
| `message` | `str \| None` | Shown to the user |
| `payload` | `Any` | Arbitrary data carried with the request |
| `response_schema` | Pydantic class, Python type, or JSON-schema dict | Expected response shape |

`rerun_on_resume=False` takes the response as output without re-execution; `True` (default for `LlmAgent`-as-node) re-runs with answers in `ctx.resume_inputs` keyed by `interrupt_id` (`.agents/skills/adk-agent-builder/references/human-in-the-loop.md:45-57`). Resumable mode exports `App(..., resumability_config=ResumabilityConfig(is_resumable=True))` plus `root_agent` (`.agents/skills/adk-agent-builder/references/human-in-the-loop.md:149-162`); an `LlmAgent` pauses via `LongRunningFunctionTool` rather than `RequestInput` (`.agents/skills/adk-agent-builder/references/human-in-the-loop.md:164-183`).

Advanced: `RetryConfig` fields all default to `None` meaning built-in fallback (`.agents/skills/adk-agent-builder/references/advanced-patterns.md:29-36`):

| Field | Fallback | Meaning |
|---|---|---|
| `max_attempts` | 5 | Total attempts including first; 0/1 disables |
| `initial_delay` | 1.0 | Seconds before first retry |
| `max_delay` | 60.0 | Ceiling on computed delay |
| `backoff_factor` | 2.0 | Multiplier per attempt |
| `jitter` | 1.0 | Randomness; 0.0 removes it |
| `exceptions` | all | Classes or class-name strings to retry on |

`BaseNode` fields (`.agents/skills/adk-agent-builder/references/advanced-patterns.md:129-141`): `name` (required, unique), `description` (`''`), `rerun_on_resume` (`False`), `wait_for_output` (`False`), `retry_config` (`None`), `timeout` (`None`), `input_schema`/`output_schema`/`state_schema` (`None`; `app:`/`user:`/`temp:` bypass). Graph validation order (`.agents/skills/adk-agent-builder/references/advanced-patterns.md:190-208`): no duplicate names; `START` exists; no route leaving `START`; reachability + no incoming to `START`; no duplicate source+target; no mixing `__DEFAULT__` with named routes on one edge; no unconditional cycle; matching `output_schema`/`input_schema`; no edge into `mode='chat'` except from `START`.

Callbacks/plugins contract: return `None` to let the normal thing happen, return a value to replace it (`.agents/skills/adk-agent-builder/references/callbacks-and-plugins.md:5-8`). Eight agent callbacks (`.agents/skills/adk-agent-builder/references/callbacks-and-plugins.md:18-28`): `before_agent_callback`, `after_agent_callback`, `before_model_callback`, `after_model_callback`, `on_model_error_callback`, `before_tool_callback`, `after_tool_callback`, `on_tool_error_callback`; each sync or async, single callable or list stopping at first non-`None` (`.agents/skills/adk-agent-builder/references/callbacks-and-plugins.md:30-33`). Built-in plugins (`.agents/skills/adk-agent-builder/references/callbacks-and-plugins.md:147-155`): `ContextFilterPlugin`, `SaveFilesAsArtifactsPlugin`, `GlobalInstructionPlugin`, `LoggingPlugin`, `DebugLoggingPlugin`, `ReflectAndRetryToolPlugin`, `MultimodalToolResultsPlugin`, `AutoTracingPlugin`, `BigQueryAgentAnalyticsPlugin`.

Context/Event: declare `ctx` to get a `Context` (`.agents/skills/adk-agent-builder/references/state-and-events.md:10-14`); resolution order is `ctx` → `node_input` → `ctx.state[name]` → default (`.agents/skills/adk-agent-builder/references/state-and-events.md:48-50`); constructor conveniences `output=`→`event.output`, `message=`→`event.content`, `state=`→`event.actions.state_delta`, `route=`→`event.actions.route` (`.agents/skills/adk-agent-builder/references/state-and-events.md:52-60`).

Sessions/state scopes (`.agents/skills/adk-agent-builder/references/session-and-state.md:9-15`): `key` session, `app:key` whole app, `user:key` user across sessions, `temp:key` invocation-only never persisted. Services: `InMemorySessionService` (dev/tests), `DatabaseSessionService` (SQLite/PostgreSQL, needs `db` extra), `VertexAiSessionService` (Agent Engine) (`.agents/skills/adk-agent-builder/references/session-and-state.md:33-40`).

Tools: pass callables straight to `tools=`; name/docstring/hints are load-bearing (`.agents/skills/adk-agent-builder/references/tool-catalog.md:5-15`). `ToolContext` is matched by annotation not name and excluded from model schema (`.agents/skills/adk-agent-builder/references/tool-catalog.md:29-35`). Built-ins include `google_search`, `url_context`, `load_artifacts`, `load_memory`/`preload_memory`, `exit_loop`, `transfer_to_agent`, `get_user_choice`, `google_maps_grounding`, `enterprise_web_search` (`.agents/skills/adk-agent-builder/references/tool-catalog.md:49-59`). MCP via `McpToolset` + `StdioConnectionParams`/`SseConnectionParams`/`StreamableHTTPConnectionParams`; all-caps `MCPToolset` warns (`.agents/skills/adk-agent-builder/references/tool-catalog.md:105-130`). OpenAPI via `OpenAPIToolset(spec_str=..., spec_str_type='yaml'|'json')` or `spec_dict=` (`.agents/skills/adk-agent-builder/references/tool-catalog.md:134-142`).

Multi-agent: only root needs `model=`; sub-agent without one resolves to nearest `LlmAgent` ancestor (`.agents/skills/adk-agent-builder/references/multi-agent.md:28-29`); `SequentialAgent`/`ParallelAgent`/`LoopAgent` are deprecated in favour of `Workflow` (`.agents/skills/adk-agent-builder/references/multi-agent.md:41-49`).

Testing: `pytest` + `InMemoryRunner`, `asyncio_mode = "auto"` (`.agents/skills/adk-agent-builder/references/testing.md:5-19`); filter on `event.node_info.path` not `event.author` (`.agents/skills/adk-agent-builder/references/testing.md:39-42`); fake model subclasses `BaseLlm` with one abstract method `generate_content_async` (`.agents/skills/adk-agent-builder/references/testing.md:206-229`).

Import paths: canonical `from google.adk import Agent, Context, Event, Runner, Workflow` and `from google.adk.workflow import BaseNode, Edge, FunctionNode, JoinNode, node` plus `DEFAULT_ROUTE, RetryConfig, START`; `google.adk` and `google.adk.workflow` load lazily (`.agents/skills/adk-agent-builder/references/import-paths.md:9-19`).

## adk-architecture (runtime internals)
The runtime is a graph of nodes: `BaseNode` unit of execution, `Workflow` schedules along edges, `NodeRunner` executes exactly one node, `Runner` owns invocation+session; agents are nodes too (`BaseAgent` extends `BaseNode`) (`.agents/skills/adk-architecture/SKILL.md:25-29`). Nodes talk to parents via per-execution `Context` and to sessions via yielded `Event`s — separate channels (`.agents/skills/adk-architecture/SKILL.md:31-33`). Reference router (`.agents/skills/adk-architecture/SKILL.md:38-55`): `interface-base-node.md`, `interface-workflow.md`, `interface-runner.md`, `interface-agent.md`, `interface-base-agent.md`, `interface-event.md`, `architecture-context.md`, `architecture-node-runner.md`, `architecture-runner-roles.md`, `architecture-checkpoint-resume.md`, `architecture-workflow-resumability.md`, `architecture-observability.md`, `architecture-llm-context-orchestration.md`, `api-principles.md`.

`BaseNode.run()` is `@final` (normalizes yields), `_run_impl()` is the override point; normalization: `None`→skipped, `Event`→passthrough, `RequestInput`→interrupt Event, other→`Event(output=value)` (`.agents/skills/adk-architecture/references/interface-base-node.md:8-29`). At most one output per execution; second raises `ValueError` (`.agents/skills/adk-architecture/references/interface-base-node.md:33-45`). Config table (`.agents/skills/adk-architecture/references/interface-base-node.md:127-141`): `name` required identifier, `rerun_on_resume`/`wait_for_output` default `False`, `retry_config`/`timeout`/`input_schema`/`output_schema`/`state_schema` default `None`; `START` is an unexecuted sentinel (`.agents/skills/adk-architecture/references/interface-base-node.md:139-141`).

`Agent` is `TypeAlias = LlmAgent`, not `BaseAgent` (`.agents/skills/adk-architecture/references/interface-agent.md:3-7`); entrance methods `run_async(parent_context)` (text), `run_live(parent_context)` (`@final`), `run(ctx=..., node_input=...)` (what `Workflow` calls) (`.agents/skills/adk-architecture/references/interface-agent.md:20-28`). `BaseAgent` subclassers override `_run_async_impl(ctx)`/`_run_live_impl(ctx)`, never `_run_impl` (bridge that applies callbacks/metrics) (`.agents/skills/adk-architecture/references/interface-base-agent.md:8-19`).

`Event` extends `LlmResponse`; key fields `invocation_id`, `author`, `content`, `actions`, `output`, `node_info`, `long_running_tool_ids`, `branch`, `isolation_scope`, `id`, `timestamp` (`.agents/skills/adk-architecture/references/interface-event.md:8-18`); `NodeInfo.run_id` is derived from `node_info.path`, not stamped (`.agents/skills/adk-architecture/references/interface-event.md:20-22`); events immutable once saved, signals resolve by later events (`.agents/skills/adk-architecture/references/interface-event.md:47-56`).

`Runner.run_async(user_id, session_id, invocation_id, new_message, state_delta, run_config, yield_user_message, abort_signal)` is the main async entry; `run` is sync wrapper without `invocation_id` so cannot resume; `run_live` uses `LiveRequestQueue`; `run_debug` creates session and prints exchange (`.agents/skills/adk-architecture/references/interface-runner.md:13-49`). Abort synthesizes `INVOCATION_ABORTED` events sealing dangling `FunctionCall`s (`.agents/skills/adk-architecture/references/interface-runner.md:51-67`).

Runner vs NodeRunner vs Workflow (`.agents/skills/adk-architecture/references/architecture-runner-roles.md:8-12`): lifecycle orchestrator vs task scheduler (asyncio tasks) vs graph engine; merging Runner+NodeRunner would deadlock nested workflows.

Checkpoint/resume: interrupt yields event with `long_running_tool_ids`, ancestors propagate via `ctx.interrupt_ids`, only leaf interrupt persisted, resume via `FunctionResponse`, resumed nodes reuse same `run_id` (`.agents/skills/adk-architecture/references/architecture-checkpoint-resume.md:3-30`). `rerun_on_resume=True` re-executes with partial `resume_inputs`; `False` waits for all FRs then auto-completes with aggregated `resolved_responses` (`.agents/skills/adk-architecture/references/architecture-checkpoint-resume.md:32-53`).

Workflow resumability: reconstruction by event replay is always on (`ReplayManager.scan_workflow_events`, no `is_resumable` guard); `is_resumable` adds durability — cross-call resume, `agent_state`/`end_of_agent` checkpoint markers, function-response routing (`.agents/skills/adk-architecture/references/architecture-workflow-resumability.md:11-33`). Checkpoint write exists (`_emit_node_checkpoint`) but nothing loads it (`TODO: resume from checkpoint event`), so resume cost scales with history (`.agents/skills/adk-architecture/references/architecture-workflow-resumability.md:34-48`).

Observability: scope-based spans opened by `NodeRunner` (`invoke_workflow`/`invoke_node`/`invoke_agent`) with `gen_ai.*`, `gcp.vertex.agent.*` attributes; metrics under `gcp.vertex.agent` meter; log under `google_adk` namespace with `%`-style args (`.agents/skills/adk-architecture/references/architecture-observability.md:3-28`).

LLM context: events are ground truth, LLM context is a filtered view; delegation via `transfer_to_agent` (sets `actions.transfer_to_agent`) or `AgentTool`; branch isolation via `branch` path `parent.child@1` from `_BranchPath` (`.agents/skills/adk-architecture/references/architecture-llm-context-orchestration.md:3-23`).

API principles: public surface = `google.adk` classes/methods, built-in Tools, persisted schemas, API-server JSON, CLI, `agent.py` convention; semver; adding fields to `Session`/`ArtifactVersion`/`MemoryEntry`/service bases is breaking even if optional (`.agents/skills/adk-architecture/references/api-principles.md:6-21`).

## adk-debug (failure diagnosis)
Default to `adk run` (one process, `--jsonl` pipes to grep/python); switch to `adk web` for browser UI, persisted clickable sessions, trace endpoints (`.agents/skills/adk-debug/SKILL.md:5-9`). First moves: reproduce with `adk run --jsonl {agent_dir} "{query}"`, read `/tmp/agents_log/agent.latest.log`, match `failure-modes.md`, dump `author`/`branch`/`nodeInfo.path`/`actions`, read `call_llm` span (`.agents/skills/adk-debug/SKILL.md:11-26`).

`adk run` flags (`.agents/skills/adk-debug/references/cli-run.md:13-27`): `--jsonl`, `--in_memory`, `--session_id`, `--state '{json}'`, `--replay`, `--resume`, `--timeout 30s`, `-v/--log_level DEBUG`, `--default_llm_model`. Exit codes `0` completed, `1` error, `2` paused on `longRunningToolIds` (`.agents/skills/adk-debug/references/cli-run.md:39-44`).

`adk web` is FastAPI at `http://localhost:8000/dev-ui/`; check `curl -s http://localhost:8000/health` first; `adk api_server` lacks `/dev/...` routes (`.agents/skills/adk-debug/references/web-api.md:3-33`). Logs: `adk run` → `{tempdir}/agents_log/agent.{timestamp}.log` (clears root handlers, nothing to terminal); everything else → stderr (`.agents/skills/adk-debug/references/logs-and-traces.md:7-21`). Trace endpoints only on `adk web`: `/dev/apps/{app}/debug/trace/session/{session_id}` and `/dev/apps/{app}/debug/trace/{event_id}` (`.agents/skills/adk-debug/references/logs-and-traces.md:29-44`); `gcp.vertex.agent.llm_request` is a JSON string of `contents`/`config`/`model` (`.agents/skills/adk-debug/references/logs-and-traces.md:54-62`).

Failure modes include raw-JSON-instead-of-tools (`output_schema` forces JSON mode), constructor `ValueError`s from setting tools/instruction/schema on `generate_content_config`, `LlmCallsLimitExceededError`, error-as-function-response, `adk web` 404 layouts (`{name}/agent.py`, `{name}.py`, `{name}/__init__.py`, `{name}/root_agent.yaml`), branch isolation, sync-tool event-loop stalls, `INVOCATION_ABORTED` (`.agents/skills/adk-debug/references/failure-modes.md:5-73`).

## adk-git / adk-review (commits and reviews)
Commit format `<type>(<scope>): <description>`; types `feat`/`fix`/`perf`/`docs` map to changelog sections, `refactor`/`test`/`build`/`ci`/`style`/`chore` hidden; scope is short module name without underscores (`.agents/skills/adk-git/SKILL.md:23-38`). Subject: imperative, lowercase after colon, no period, ~72 chars, reason not lines-moved, issue in body (`Fixes #1234`) (`.agents/skills/adk-git/SKILL.md:40-57`). Pre-commit: `pre-commit install`, `pre-commit run --files {paths}` covering `isort`/`pyink`/`addlicense`/`mdformat`/`ruff`/`codespell` (`.agents/skills/adk-git/SKILL.md:89-100`); PRs need linked issue + Testing Plan, never merge on GitHub (`Do Not Merge` check fails by design) (`.agents/skills/adk-git/SKILL.md:102-114`).

Review workflow: `git status`/`git diff`, file-by-file checklist, report, stop without edits (`.agents/skills/adk-review/SKILL.md:9-16`). Seven dimensions: correctness, design, style (via `adk-style`), architecture/API-stability/execution-resumption/concurrency/DDL (`DROP INDEX` forbidden, `SAVEPOINT` for races), docs (`adk-docs` repo), samples, tests in existing `test_{module}*.py` (`.agents/skills/adk-review/SKILL.md:18-53`). Report groups `Critical/Design/Style/Docs-tests-samples` with file:line (`.agents/skills/adk-review/SKILL.md:60-70`).

## adk-sample-creator (samples under contributing/samples)
Lives at `contributing/samples/{category}/{sample_name}/` with `agent.py` (must expose `root_agent`) + `README.md` required (`.agents/skills/adk-sample-creator/SKILL.md:5-27`). Categories include `workflows`, `patterns`, `core`, `multi_agent`, `tools`, `models`, `live`, `mcp`, `a2a`, `evaluation`, `plugins` (`.agents/skills/adk-sample-creator/SKILL.md:41-46`); snake_case names, no `_agent` suffix (`.agents/skills/adk-sample-creator/SKILL.md:48-51`). Do not set `model=` on samples (inherit system default) (`.agents/skills/adk-sample-creator/SKILL.md:66-71`). Pattern A (Workflow) imports `Agent, Context, Event, Workflow` from `google.adk` plus `JoinNode, node` from `google.adk.workflow` (`.agents/skills/adk-sample-creator/SKILL.md:77-88`); Pattern B (standalone) e.g. `Agent(..., tools=[google_search])` (`.agents/skills/adk-sample-creator/SKILL.md:108-122`). README order: Overview, Sample Inputs, Graph (Mermaid topology, not sequence), How To, Related Guides (four levels up `../../../../docs/guides/`) (`.agents/skills/adk-sample-creator/references/readme-template.md:6-42`).

## adk-setup (dev environment)
Prereqs: Python 3.11–3.14, `uv` (`.agents/skills/adk-setup/SKILL.md:11-32`). Steps from repo root (`.agents/skills/adk-setup/SKILL.md:36-92`): `uv venv --python "python3.11" ".venv"`, `uv sync --all-extras`, `uv tool install pre-commit`, `uv tool install tox --with tox-uv`, optional `addlicense`, `pre-commit install`, verify with `pytest tests/unittests -n auto`.

| Task | Command |
|---|---|
| Run unit tests | `pytest tests/unittests` |
| Run in parallel | `pytest tests/unittests -n auto` |
| One file | `pytest tests/unittests/agents/test_base_agent.py` |
| All Pythons | `tox` |
| Format/lint | `pre-commit run --all-files` |
| Web UI / CLI / wheel | `adk web {agents_dir}` / `adk run {agent_dir}` / `uv build` |

## adk-style (conventions)
Router (`.agents/skills/adk-style/SKILL.md:13-27`): `visibility.md`, `imports.md`, `typing.md`, `pydantic.md`, `formatting.md`, `documentation.md`, `logging.md`, `async.md`, `file-organization.md`, `testing.md`. New `.py` under `src/google/adk/` must be `_`-prefixed private-by-default; public symbols exposed via `__init__.py` + `__all__` (`.agents/skills/adk-style/references/visibility.md:7-18`). Source uses relative imports, tests absolute; never import through `__init__.py` inside framework; `cli/` is external-style with one-way dependency (`.agents/skills/adk-style/references/imports.md:7-18`). Typing: annotate everything, minimize `Any`, `from __future__ import annotations` required, mypy strict on `src/`, only-new-errors fail CI; use `AgentMode` enum + aliases over raw strings (`.agents/skills/adk-style/references/typing.md:7-42`). Pydantic v2: `extra='forbid'` for config models, `Field()` bounds, attribute docstrings, `SerializedBaseModel` for wire (camelCase), no transient fields on persisted models (`.agents/skills/adk-style/references/pydantic.md:7-37`). Formatting: 2-space, 80-col (imports exempt to 200), `pyink`/`isort google`/`ruff F401`/`addlicense`/`codespell` (`.agents/skills/adk-style/references/formatting.md:9-27`). Logging: `logging.getLogger('google_adk.' + __name__)`, lazy `%`-args, never secrets (`.agents/skills/adk-style/references/logging.md:5-21`). Async: I/O in `async def`, never block loop, wrap sync I/O in `asyncio.to_thread` (`.agents/skills/adk-style/references/async.md:5-17`). Tests mirror `src/` under `tests/unittests/`, one behavior per behavior-named test, public interface only, minimal fixtures, arrange/act/assert (`.agents/skills/adk-style/references/testing.md:11-41`).

## adk-unit-design / adk-unit-guide (docs)
Design docs are as-built (not proposed) for a reader about to change the unit, answering "what breaks if I touch this?" (`.agents/skills/adk-unit-design/SKILL.md:7-15`); path mirrors source under `docs/design/` dropping leading `_` (e.g. `workflow/_function_node.py` → `docs/design/workflow/function_node/index.md`) (`.agents/skills/adk-unit-design/SKILL.md:35-43`); links use GitHub blob URLs not local paths (`.agents/skills/adk-unit-design/SKILL.md:53-58`).

Guides are caller-level usage deeper than adk.dev, leading with runnable code, no internals (`.agents/skills/adk-unit-guide/SKILL.md:16-24`); path `docs/guides/{topic}/{unit}/index.md` + index entry in `docs/guides/README.md` (`.agents/skills/adk-unit-guide/SKILL.md:41-51`); waiver via `NO_UNIT_GUIDE=`/`SKIP_UNIT_GUIDE=` with checkable reason in commit message or env (`.agents/skills/adk-unit-guide/SKILL.md:91-133`); examples keep `google.adk` imports, omit `model=`, prefer plain functions + `@node` over subclasses (`.agents/skills/adk-unit-guide/SKILL.md:135-149`).

## adk-verify-snippets (snippet harness)
Extracts every ` ```python ` block, runs each in its own subprocess via `scripts/run.py`, writes `*_REPORT.md` beside source; read-only — never edits the doc (`.agents/skills/adk-verify-snippets/SKILL.md:16-31`). Usage `uv run --no-sync python .agents/skills/adk-verify-snippets/scripts/verify_md.py {path}` (`.agents/skills/adk-verify-snippets/SKILL.md:57-68`); runnable = module-level `Workflow`/`Agent`/`App` (precedence Workflow→root Agent→App, prompt `"Test input topic"` overridable via `test_input`); load-only = no component (`NO ADK COMPONENT`); skipped = `<!-- verify-snippets: ignore -->` immediately before fence (`.agents/skills/adk-verify-snippets/SKILL.md:74-109`).

**Covers:** `.agents/skills/adk-agent-builder/`, `.agents/skills/adk-architecture/`, `.agents/skills/adk-debug/`, `.agents/skills/adk-git/`, `.agents/skills/adk-review/`, `.agents/skills/adk-sample-creator/`, `.agents/skills/adk-setup/`, `.agents/skills/adk-style/`, `.agents/skills/adk-unit-design/`, `.agents/skills/adk-unit-guide/`, `.agents/skills/adk-verify-snippets/`

*Chunk truncation note: `.agents/skills/adk-architecture/references/interface-workflow.md`, `.agents/skills/adk-verify-snippets/scripts/run.py`, and `.agents/skills/adk-verify-snippets/scripts/verify_md.py` were cut mid-file in the source chunk, so details beyond the cut (dynamic/transitive node internals, harness coverage/report tail) are not covered above.*
