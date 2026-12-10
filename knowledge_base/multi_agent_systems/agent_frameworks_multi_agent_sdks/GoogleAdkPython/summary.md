# Technical Analysis: google/adk-python

**Repository:** https://github.com/google/adk-python
**Version analyzed:** 2.11.0
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview

Problem space: building multi-step LLM agents requires combining prompt reasoning, deterministic control flow (routing, fan-out/fan-in, loops, retries), cross-agent delegation, tool calling with credentials, persistent session/memory/artifact state, human-in-the-loop pauses, evaluation, and deployment to local, Docker, Cloud Run, and Vertex AI backends without rewriting orchestration per target.

How the repo addresses it: Agent Development Kit (ADK) 2.0 is a code-first Python framework where `Agent` defines instructions/tools/behavior and `Workflow` orchestrates agents and tasks in a graph-based flow (README.md:125-127). The Workflow Runtime provides routing, fan-out/fan-in, loops, retry, state management, dynamic nodes, human-in-the-loop, and nested workflows (README.md:48-51); the Task API provides structured agent-to-agent delegation with multi-turn task mode, single-turn controlled output, mixed delegation, human-in-the-loop, and task agents as workflow nodes (README.md:53-55). Tools cover pre-built, custom functions, OpenAPI, MCP, and Google-ecosystem integrations (README.md:60-62); deployment is containerize-on-Cloud-Run or Vertex AI Agent Engine (README.md:72-73).

Primary user: Python application developer composing specialized agents into hierarchies and shipping them as services.

## 2. High-Level Architecture

```
  user / CLI / HTTP / A2A
         │
         ▼
  Runner (run_async / run / run_live / run_debug)
         │  owns invocation + session lifecycle
         ▼
  Workflow graph ─► NodeRunner ─► BaseNode / BaseAgent / LlmAgent / FunctionNode / JoinNode
         │               │                    │
         │               ▼                    ▼
         │         Context (per-execution)   Event (persisted)
         ▼
  SessionService ─► Session / State ─► ArtifactService / MemoryService / CredentialService
         │
         ▼
  Models (Gemini / Vertex / LiteLLM / Anthropic / Gemma) + Tools (MCP / OpenAPI / Google Cloud) + Plugins
```

Data-flow narrative:

1. Entry: `adk run`, `adk web`/`api_server`, or `to_a2a` Starlette app delivers user content to `Runner.run_async(user_id, session_id, invocation_id, new_message, state_delta, run_config, ...)` (`.agents/skills/adk-architecture/references/interface-runner.md:13-49`).
2. Dispatch: `Runner` resolves the `Session` via `BaseSessionService`, builds an `InvocationContext` holding `session_service`, `artifact_service`, `memory_service`, `credential_service`, `plugin_manager`, `Session`, `user_content`, `invocation_id`, and `branch` (06-docs.md:1911, 06-docs.md:2024-2031), then schedules the root `Workflow`/`BaseAgent` on `NodeRunner`.
3. Execution: `Workflow` schedules `BaseNode` units along edges; `NodeRunner` executes exactly one node (`invoke_workflow`/`invoke_node`/`invoke_agent` spans). Nodes communicate to parents via per-execution `Context` and to sessions via yielded `Event`s as separate channels (`.agents/skills/adk-architecture/SKILL.md:31-33`).
4. Model/tool turn: `LlmAgent` calls the resolved `BaseLlm`, executes `BaseTool` callables (name/docstring/hints become schema), applies eight agent callbacks and app-level plugins, and emits `Event` with `output`, `actions.state_delta`, `actions.route`, or `actions.transfer_to_agent`.
5. Persistence/resume: non-partial events block in `_enqueue_event` until committed; interrupts (`RequestInput`, `LongRunningFunctionTool`) persist `long_running_tool_ids` and resume via `FunctionResponse` reusing the same `run_id` (`.agents/skills/adk-architecture/references/architecture-checkpoint-resume.md:3-30`).

Persistent state lives in `Session` (`id`, `app_name`, `user_id`, `state`, `events`, `last_update_time`) (src/google/adk/sessions/session.py:30-76) stored by `BaseSessionService` implementations (`InMemorySessionService` for dev/tests, `DatabaseSessionService` for SQLite/PostgreSQL, `VertexAiSessionService`/`FirestoreSessionService`/`RedisSessionService` for production), plus `BaseArtifactService` blobs, `BaseMemoryService` long-term recall, and resumable-workflow checkpoint markers (`agent_state`/`end_of_agent`) with event-replay reconstruction always on.

## 3. The Agent-Workflow Graph

Representation: everything executable is a `BaseNode`; `Workflow` is the graph scheduler, `NodeRunner` the single-node executor, `Runner` the invocation/session owner; agents are nodes too (`BaseAgent` extends `BaseNode`) (`.agents/skills/adk-architecture/SKILL.md:25-29`). Public surface is five lazy names: `Agent`, `Context`, `Event`, `Runner`, `Workflow` via `_LAZY_MEMBERS` (src/google/adk/__init__.py:30-40). Edges are `(source, target)` tuples, dict-routed `(source, {route: target})`, or three-tuple `(source, target, route)`; `START` is an unexecuted sentinel.

Named kinds/types with file:line:

- `Agent` = `TypeAlias = LlmAgent`, not `BaseAgent` (`.agents/skills/adk-architecture/references/interface-agent.md:3-7`); `LlmAgent` fields include `model`, `instruction` (`{var}` from state), `tools`, `description`, `output_key`, `mode` (`chat`|`task`|`single_turn`|None) (06-docs.md:2285).
- `BaseAgent` abstract base with `_run_async_impl(ctx)` async-generator yielding `Event` (06-docs.md:1209, 06-docs.md:1219); subclasses override `_run_async_impl`/`_run_live_impl`, never `_run_impl` (`.agents/skills/adk-architecture/references/interface-base-agent.md:8-19`).
- `SequentialAgent`, `ParallelAgent`, `LoopAgent` orchestrator trio plus `ManagedAgent` (src/google/adk/agents/__init__.py:43-83); deprecated in favour of `Workflow` (`.agents/skills/adk-agent-builder/references/multi-agent.md:41-49`).
- `Workflow`, `BaseNode`, `FunctionNode`, `JoinNode`, `node`/`@node`, `Edge`, `START`, `DEFAULT_ROUTE`, `RetryConfig`, `NodeTimeoutError` (src/google/adk/workflow/__init__.py:31-58).
- `Context` unified facade (aliased `CallbackContext`, `ToolContext`; `ToolContext = Context`) (src/google/adk/tools/tool_context.py:28) exposing `state`, `actions`, `run_node`, `output`, `route` (06-docs.md:1666, 06-docs.md:1841-1845).
- `Event` extends `LlmResponse` with `invocation_id`, `author`, `content`, `actions`, `output`, `node_info` (`NodeInfo` path `"A/B"`), `branch`, `long_running_tool_ids` (src/google/adk/events/event.py:30-42; `.agents/skills/adk-architecture/references/interface-event.md:8-18`).
- `NodeStatus` integers `INACTIVE=0` … `CANCELLED=6`, never reused (src/google/adk/workflow/_node_status.py:24-49); `Trigger` fields `input`, `use_sub_branch`, `branch` (src/google/adk/workflow/_trigger.py:30-44).

Key queries with a verbatim snippet:

- Filter test/debug streams on `event.node_info.path`, not `event.author` (`.agents/skills/adk-agent-builder/references/testing.md:39-42`).
- Route declaration: a node emits `Event(route=...)`; edges leaving that node decide successors (`.agents/skills/adk-agent-builder/references/routing-and-conditions.md:3-4`).

```python
root_agent = Workflow(
    name="root_agent",
    edges=[("START", generate_fruit_agent, generate_benefit_agent)],
)
```

## 4. LLM / External Service Integration

Providers: optimized for Gemini but model-agnostic (README.md:41-42). `BaseLlm` is the interface every model satisfies with `LLMRegistry` resolving model strings (06-docs.md:10016); concrete paths include Gemini/Gemma, Google LLM/Vertex, Anthropic, LiteLLM (incl. OpenAI/OCI via LiteLLM side), Apigee, `FallbackModel` (ordered failover, itself a `BaseLlm`) (06-docs.md:9764), `ManagedAgent` via Managed Agents `interactions.create` (06-docs.md:2688), and `CascadeLive` STT/TTS wrapping text models for live audio (06-docs.md:9213-9214).

Required vs optional calls: no LLM call is required to import or construct agents; an LLM call occurs only when an `LlmAgent` node executes (`generate_content_async` on the fake `BaseLlm` in tests). External-service calls are optional per tool: `google_search`, `url_context`, `BigQueryToolset` (SQL + metadata), `GCSToolset`/`GCSAdminToolset`, `MongoDbToolset` (Vertex-AI embeddings), `VertexAiSearchTool`, MCP servers via `McpToolset`, OpenAPI via `OpenAPIToolset`, `to_a2a`/`RemoteA2aAgent` HTTP to remote cards, sandbox execution via `DaytonaEnvironment`/`E2BEnvironment`/`LocalEnvironment`.

Env vars:

| Variable | Required? | Purpose |
|---|---|---|
| `GOOGLE_API_KEY` | Required for Google AI (ML Dev) backend | Model auth (`.agents/skills/adk-agent-builder/references/getting-started.md:28-30`) |
| `GOOGLE_GENAI_USE_ENTERPRISE` | Required for Vertex backend (`TRUE`/`1`); `FALSE`/`0` for Google AI | Backend selector; wins over deprecated `GOOGLE_GENAI_USE_VERTEXAI` |
| `GOOGLE_CLOUD_PROJECT` / `GOOGLE_CLOUD_LOCATION` | Required when `GOOGLE_GENAI_USE_ENTERPRISE=TRUE` | Vertex project/region |
| `GOOGLE_GENAI_USE_VERTEXAI` | Optional, deprecated | Legacy alias; emits `DeprecationWarning` |
| `ADK_ENABLE_<NAME>` / `ADK_DISABLE_<NAME>` | Optional | Gate unstable behavior; only `1`/`true` enable (06-docs.md:7044-7050) |
| `ADK_DEFAULT_APP_NAME` | Optional | Default app resolution in serving (contributing/adk_project_overview_and_architecture.md:103-126) |
| `TEST_BACKEND` | Test-only | `BOTH`/`GOOGLE_AI_ONLY`/`VERTEX_ONLY` backend parametrization |

## 5. The Runner Invocation Pipeline

Step by step with file.py:line for every function:

1. `Runner.run_async(user_id, session_id, invocation_id, new_message, state_delta, run_config, ...)` — main async entry; creates/loads `Session`, builds `InvocationContext`, streams `Event`s (`.agents/skills/adk-architecture/references/interface-runner.md:13-49`; src/google/adk/runners.py:40-64).
2. `BaseNode.run()` (`@final`) — normalizes yields: `None`→skipped, `Event`→passthrough, `RequestInput`→interrupt Event, other→`Event(output=value)` (`.agents/skills/adk-architecture/references/interface-base-node.md:8-29`).
3. `BaseAgent._run_async_impl(ctx)` — subclass turn logic yielding `Event`s; `before_agent_callback` truthy content skips run, `after_agent_callback` truthy content appends trailing event (06-docs.md:1219, 06-docs.md:1296-1301).
4. `Context.run_node(node, node_input, *, use_as_output, run_id, use_sub_branch, override_branch, ...)` — dynamic scheduling of another node mid-execution; caller needs `rerun_on_resume=True` (`.agents/skills/adk-agent-builder/references/dynamic-nodes.md:44-61`; 06-docs.md:1841-1845).
5. `InvocationContext._enqueue_event` — commits non-partial events (blocks until runner commits); partial streaming events do not block (06-docs.md:2044).
6. Resume path: `FunctionResponse` → `resolved_responses` aggregation (`rerun_on_resume=False`) or re-execution with `ctx.resume_inputs` keyed by `interrupt_id` (`True`; default for `LlmAgent`-as-node) (`.agents/skills/adk-agent-builder/references/human-in-the-loop.md:45-57`).

State scoping applied at every write: `key` session, `app:key` whole app, `user:key` user across sessions, `temp:key` invocation-only never persisted (`.agents/skills/adk-agent-builder/references/session-and-state.md:9-15`); `app:`/`user:`/`temp:` bypass Pydantic `state_schema`, unprefixed keys validate and raise `StateSchemaError` (06-docs.md:1780-1787; src/google/adk/sessions/state.py:76-78).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `src/google/adk/__init__.py` | ~40 | Lazy public surface (`Agent`, `Context`, `Event`, `Runner`, `Workflow`) (src/google/adk/__init__.py:30-40) |
| `src/google/adk/version.py` | 17 | Single `__version__ = "2.11.0"` (src/google/adk/version.py:17) |
| `src/google/adk/runners.py` | 2448 | `Runner` runtime wiring agents, sessions, artifacts, memory, credentials, plugins, events (src/google/adk/runners.py:40-64) |
| `src/google/adk/agents/__init__.py` | ~83 | Agent subpackage lazy map incl. orchestrator trio and configs (src/google/adk/agents/__init__.py:43-83) |
| `src/google/adk/sessions/session.py` | ~76 | `Session` Pydantic model + stale-detection marker (src/google/adk/sessions/session.py:30-76) |
| `src/google/adk/sessions/state.py` | ~79 | `State` scope prefixes `app:`/`user:`/`temp:` (src/google/adk/sessions/state.py:76-78) |
| `src/google/adk/tools/base_tool.py` | ~72 | `BaseTool` ABC (`name`, `description`, flags) (src/google/adk/tools/base_tool.py:58-72) |
| `src/google/adk/tools/tool_context.py` | ~41 | `ToolContext = Context` alias + lazy auth re-exports (src/google/adk/tools/tool_context.py:28-41) |
| `src/google/adk/events/event.py` | ~42+ | `Event`/`NodeInfo` definitions, `"A/B"` path format (src/google/adk/events/event.py:30-42) |
| `src/google/adk/workflow/_node_status.py` | ~49 | Persisted `NodeStatus` 0–6 (src/google/adk/workflow/_node_status.py:24-49) |
| `src/google/adk/workflow/_trigger.py` | ~44 | `Trigger(input, use_sub_branch, branch)` (src/google/adk/workflow/_trigger.py:30-44) |
| `src/google/adk/a2a/converters/utils.py` | ~69 | `ADK/<app>/<user>/<session>` context-id codec + `adk_` metadata prefix (src/google/adk/a2a/converters/utils.py:21) |
| `src/google/adk/a2a/agent/config.py` | ~142 | `A2aRemoteAgentConfig`, interceptors, converters (src/google/adk/a2a/agent/config.py:47-59) |
| `src/google/adk/utils/_lazy.py` | ~31 | Shared lazy-accessor helper for all `__init__` re-exports (src/google/adk/utils/_lazy.py:26-31) |
| `src/google/adk/cli/` (183 files) | — | `adk run/web/api_server/deploy/eval` incl. FastAPI app factory + browser bundle |
| `docs/guides/` (30 areas) | — | Per-surface developer guides (agents, runners, sessions, tools, workflows, A2A, evaluation) |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `google-adk` | `pip install google-adk` (requires `Python 3.11+`) (README.md:85-107) | The framework itself |
| `a2a-sdk` | `a2a-sdk==1.1.1` (constraints-3.11.txt:80-83); CI also tests `a2a-sdk>=0.3.4,<0.4` compat shim (`IS_A2A_V1`) | A2A protocol client/server |
| `aiohttp` | `aiohttp==3.14.1` (constraints-3.11.txt:84-85) | Async HTTP for servers/tools |
| `fastapi` | `fastapi==0.139.2` (constraints-3.11.txt:86) | `adk web`/`api_server`/`to_a2a` Starlette/FastAPI serving |
| `sqlalchemy` | extra-gated (`db` extra; behind-`sqlalchemy` `DatabaseSessionService`) (src/google/adk/sessions/__init__.py:28-46) | SQL session persistence (+ `alembic` for `db_migration.sh`) |
| `google-adk[extensions]` | `pip install "google-adk[extensions]"` (README.md:85-107) | Optional third-party integrations bundle |
| `uv` / `pre-commit` / `tox` / `pytest` | `uv sync --all-extras`; `pytest tests/unittests -n auto`; `tox` envs `py311–py314` (tox.ini:1-10) | Dev install, hooks, multi-Python tests |

Pinned per-interpreter resolutions live in `constraints-3.11.txt` through `constraints-3.14.txt`, autogenerated by `uv pip compile pyproject.toml --all-extras` (constraints-3.11.txt:1-3). Only the three pins above were visible verbatim in the wiki chunk; remaining transitive pins were cut and are not listed.

## 8. CLI / Usage Surface

Entry points: `adk` CLI (`src/google/adk/cli/`, 183 files); programmatic `from google.adk import Agent, Context, Event, Runner, Workflow` and `from google.adk.workflow import BaseNode, Edge, FunctionNode, JoinNode, node` plus `DEFAULT_ROUTE, RetryConfig, START` (`.agents/skills/adk-agent-builder/references/import-paths.md:9-19`); serving factory `from google.adk.cli.fast_api import get_fast_api_app`; A2A factory `from google.adk.a2a.utils.agent_to_a2a import to_a2a`; YAML `from_config("root_agent.yaml")`.

Commands:

| Command | Form |
|---|---|
| Scaffold | `adk create {agent_name}` |
| Interactive CLI | `adk run path/to/my_agent` (`--jsonl`, `--in_memory`, `--session_id`, `--state '{json}'`, `--replay`, `--resume`, `--timeout 30s`, `-v/--log_level DEBUG`) |
| Dev UI | `adk web path/to/agents_dir` (FastAPI at `http://localhost:8000/dev-ui/`) |
| API server | `adk api_server {agent_dir}` (lacks `/dev/...` routes) |
| Evaluate | `adk eval <agent_dir> <evalset.json> --config_file_path <eval_config.json>` |
| Deploy | `adk deploy docker --with_ui <agent-folder>`; `adk deploy cloud_run --with_ui [--env KEY=VAL] <agent-folder>` |
| Test | `pytest tests/unittests -n auto`; `tox`; `uv build` wheel |

Env-var and config tables:

| Variable | Values | Notes |
|---|---|---|
| `GOOGLE_GENAI_USE_ENTERPRISE=FALSE` + `GOOGLE_API_KEY` | Google AI backend | `.env` beside `agent.py`, not parent |
| `GOOGLE_GENAI_USE_ENTERPRISE=TRUE` + `GOOGLE_CLOUD_PROJECT` + `GOOGLE_CLOUD_LOCATION` | Vertex backend | Same location rule |
| `ADK_ENABLE_<NAME>` / `ADK_DISABLE_<NAME>` | `1`/`true` enable | Unstable flags; `0` does not disable |
| `ADK_DEFAULT_APP_NAME` | app name | Serving default-app resolution |
| `TEST_BACKEND` | `BOTH`/`GOOGLE_AI_ONLY`/`VERTEX_ONLY` | Integration backend selection |

Agent directory convention: `my_agent/__init__.py` (`from . import agent`), `agent.py` (defines `root_agent`, optionally `app`), `.env`; missing re-export hides agent from `adk web`. Config-file form: `root_agent.yaml` (`name`, `model`, `description`, `instruction`) loaded by `from_config()`.

## 9. Extensibility Points

- New agent type: subclass `BaseAgent` in a `_`-prefixed module under `src/google/adk/`, override `_run_async_impl(ctx)`/`_run_live_impl(ctx)` (never `_run_impl`), expose via subpackage `__init__` `_LAZY_MEMBERS` + `__all__` (`.agents/skills/adk-architecture/references/interface-base-agent.md:8-19`).
- Custom node: plain function + `@node(name, rerun_on_resume, retry_config, timeout, parallel_worker, ...)` or `FunctionNode(func=..., retry_config=RetryConfig(...), timeout=...)`; subclass `Node`/`BaseNode` for full control (`.agents/skills/adk-agent-builder/references/function-nodes.md:155-156`).
- New tool: pass a callable to `tools=` (annotation `ToolContext` matched by type, excluded from schema) or subclass `BaseTool` (src/google/adk/tools/base_tool.py:58-72); register in `tools/__init__.py` `_LAZY_MAPPING` (src/google/adk/tools/__init__.py:40-44); MCP via `McpToolset`, OpenAPI via `OpenAPIToolset`.
- Callbacks/plugins: one of eight agent callbacks (`before/after_agent`, `before/after_model`, `on_model_error`, `before/after_tool`, `on_tool_error`); return `None` to continue, value to replace; app-level via `PluginManager` (built-ins: `LoggingPlugin`, `ReflectAndRetryToolPlugin`, `ModelArmorPlugin`, `ToolCallIntegrityPlugin`).
- State/session backend: implement `BaseSessionService` / `BaseArtifactService` / `BaseMemoryService`; select via `ServiceRegistry` URI (`--session_service_uri=mystore://...`) (06-docs.md:4194).
- Model backend: implement `BaseLlm.generate_content_async`, register name in `LLMRegistry`; wrap with `FallbackModel` for failover.
- A2A serving/calling: `to_a2a(agent, port, rpc_path, agent_card, runner, ...)` + `AgentCardBuilder(agent=...)` + `A2aAgentExecutor(runner, config)`; outbound via `RemoteA2aAgent` + `A2aRemoteAgentConfig` interceptors/converters.
- Evals/metrics: implement `Evaluator` interface (function or class); configure via `EvalConfig` JSON (`tool_trajectory_avg_score`, `response_match_score`).

## 10. Limitations and Gotchas

- **Resume cost scales with history — checkpoint events are written but never loaded.** Reconstruction is always event-replay (`ReplayManager.scan_workflow_events`); `_emit_node_checkpoint` exists with `TODO: resume from checkpoint event` (`.agents/skills/adk-architecture/references/architecture-workflow-resumability.md:34-48`).
- **`mode='chat'` is legal only directly after `START`; `output_schema` forces JSON mode.** Putting a chat agent deeper in the graph fails validation; setting `output_schema` makes the model emit raw JSON instead of tool calls (`.agents/skills/adk-agent-builder/references/llm-agent-nodes.md:93-94`; `.agents/skills/adk-debug/references/failure-modes.md:5-73`).
- **At most one output per node execution; `None` return emits nothing downstream.** A second output raises `ValueError`; returning `None` from a function node fires no successor (`.agents/skills/adk-architecture/references/interface-base-node.md:33-45`; `.agents/skills/adk-agent-builder/references/function-nodes.md:47-48`).
- **`adk web` vs `api_server` discovery and routes differ.** `adk web` supports recursive/dot-namespaced agents and `/dev/...` trace endpoints; production `api_server` is flat single-level and lacks them; `RemoteA2aAgent` task mode requires remote `finish_task` and has no workflow-graph support (contributing/adk_project_overview_and_architecture.md:79-83; 06-docs.md:2904).
- **GitHub merges are disabled by design; env scoping is strict.** `block-merge.yml` fails every PR to `main` (land via Copybara); `.env` must sit beside `agent.py`; constructor knobs set on `generate_content_config` instead of `model/instruction/tools/schema` raise `ValueError`; only `1`/`true` enable `ADK_ENABLE_*` flags.

## 11. How It Compares to Alternatives

- **LangChain / LangGraph:** LangGraph offers generic Python graph orchestration with checkpointers; ADK couples the graph (`Workflow`, `NodeRunner`, `Event` replay) to agent primitives (`LlmAgent`, `Context`, `Runner`, session/artifact/memory services) and Google deployment (Cloud Run, Vertex Agent Engine), with A2A serving built in.
- **CrewAI:** CrewAI centers role-based crews/tasks with opinionated delegation; ADK exposes lower-level node/edge control (routing maps, `JoinNode` fan-in, `parallel_worker`, `ctx.run_node`, `RequestInput` HITL, `RetryConfig`) plus explicit `chat`/`task`/`single_turn` delegation modes.
- **AutoGen:** AutoGen emphasizes conversational multi-agent chat patterns; ADK adds deterministic workflow semantics (schema-checked edges, branch isolation `parent.child@1`, resumability markers) and a serving story (`adk api_server`, `to_a2a` Starlette app, `to_mcp_server`).
- **LlamaIndex Workflows / MCP hosts:** LlamaIndex and MCP-centric hosts focus on retrieval/tool-plumbing; ADK treats retrieval, MCP (`McpToolset`), OpenAPI, and BigQuery/GCS/Spanner/Firestore/Redis toolsets as one tool catalog inside a versioned, evaluated (`AgentEvaluator`, 13 metrics), observable (OpenTelemetry spans/metrics under `gcp.vertex.agent`) agent runtime.

Positioning: ADK is the code-first, Google-optimized agent-to-production framework — strongest when deterministic multi-agent graphs, Vertex/Google Cloud services, and A2A/MCP interop matter; heavier than a prompts-only library when only single-turn completion is needed.

## Appendix: Selected Code Snippets

1. Public lazy surface (src/google/adk/__init__.py:30-36):

```python
_LAZY_MEMBERS: dict[str, str] = {
    'Agent': '.agents.llm_agent',
    'Context': '.agents.context',
    'Event': '.events.event',
    'Runner': '.runners',
    'Workflow': '.workflow',
}
```

2. Minimal agent + workflow quick start (README.md:133-164):

```python
from google.adk import Agent

root_agent = Agent(
    name="greeting_agent",
    model="gemini-3.5-flash",
    instruction="You are a helpful assistant. Greet the user warmly.",
)
```

```python
from google.adk import Agent, Workflow

generate_fruit_agent = Agent(
    name="generate_fruit_agent",
    instruction="Return the name of a random fruit. Return only the name.",
)

generate_benefit_agent = Agent(
    name="generate_benefit_agent",
    instruction="Tell me a health benefit about the specified fruit.",
)

root_agent = Workflow(
    name="root_agent",
    edges=[("START", generate_fruit_agent, generate_benefit_agent)],
)
```

3. Tool alias and base contract (src/google/adk/tools/tool_context.py:28; src/google/adk/tools/base_tool.py:58-72):

```python
ToolContext = Context
```

```python
class BaseTool(ABC):
  name: str
  description: str
  is_long_running: bool = False
  _defers_response: bool = False
```

4. State scope prefixes (src/google/adk/sessions/state.py:76-78):

```python
APP_PREFIX = "app:"
USER_PREFIX = "user:"
TEMP_PREFIX = "temp:"
```
