> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Swarms
**In one sentence:** The `swarms/` package is the runnable core of the repo — the `Agent` loop plus the library of multi-agent topologies (`SequentialWorkflow`, `ConcurrentWorkflow`, `SwarmRouter`, graph/hierarchical/council/debate variants), tool/MCP plumbing, prompt library, schemas, utilities, telemetry, and CLI that turn model calls into orchestrated swarms.
## Key points
- The package entrypoint (`swarms/__init__.py:1`) loads env, runs telemetry `bootup()`, and re-exports `agents`, `prompts`, `schemas`, `structs`, `telemetry`, `tools`, `utils`, with `__version__` resolved lazily from installed metadata (`swarms/__init__.py:26`).
- The single-agent backbone is `swarms/structs/agent.py:130` `class Agent`, documented as "the backbone to connect LLMs with tools and long term memory" with doc-ingestion (`Agent` docstring at `swarms/structs/agent.py:130`), driven by `LLMManager`, `ToolManager`, `AutonomousAgentLoop` (`max_loops="auto"`), `ContextCompressor`, `SkillsManager`, and `AgentMarketplaceHandler` (`swarms/structs/agent.py:8`).
- Orchestration is a family of topology classes re-exported from `swarms/structs/__init__.py:1`, including `SequentialWorkflow`, `ConcurrentWorkflow`, `AgentRearrange`, `MixtureOfAgents`, `GraphWorkflow`, `GroupChat`, `HierarchicalSwarm`, `HeavySwarm`, `MajorityVoting`, `RoundRobinSwarm`, `SpreadSheetSwarm`, `SwarmRearrange`, and `SwarmRouter`/`SwarmType` (`swarms/structs/__init__.py:76`).
- `SwarmRouter` is the string-dispatched factory over topologies via its `SwarmType` literal (`swarms/structs/swarm_router.py:190`) and `SwarmRouterConfig` (`swarms/structs/swarm_router.py:208`) with `fallback_swarms`, `rearrange_flow`, and `multi_agent_collab_prompt` handling (`swarms/structs/swarm_router.py:184`).
- `SequentialWorkflow` chains agents in order with collab-preamble, autosave workspace, and optional drift-judge reruns (`swarms/structs/sequential_workflow.py:55`); `ConcurrentWorkflow` fans the same task out over a `ThreadPoolExecutor` capped by `MAX_CONCURRENT_AGENTS = 32` with `on_error: "store" | "raise"` (`swarms/structs/concurrent_workflow.py:25`).
- Tool calling is centralized in `BaseTool` (`swarms/tools/base_tool.py:69`) plus `ToolStorage`/`tool_registry`, OpenAI-schema converters (`get_openai_function_schema_from_func`, `base_model_to_openai_function`), dynamic loading (`DynamicToolLoader`), handoffs schemas, and `MCPManager` for MCP servers (`swarms/tools/__init__.py:1`).
- Cross-cutting support mirrors the runtime: a large `swarms/prompts/` library re-exported selectively (`swarms/prompts/__init__.py:1`), typed errors/configs in `swarms/schemas/` (`swarms/schemas/agent_errors.py:1`), LiteLLM execution in `swarms/utils/` (`swarms/utils/__init__.py:22`), OpenTelemetry in `swarms/telemetry/`, marketplace auth/fetch/publish in `swarms/agents/agent_marketplace_handler.py:1`, and the `swarms autoswarm` CLI in `swarms/cli/main.py:1`.
---
## Package entrypoint
`swarms/__init__.py` (49 lines, fully visible) does three things on import:
```python
from swarms.env import load_swarms_env
load_swarms_env()
from swarms.telemetry.bootup import bootup  # noqa: E402, F403
bootup()
from swarms.agents import *
from swarms.prompts import *
from swarms.schemas import *
from swarms.structs import *
from swarms.telemetry import *
from swarms.tools import *
from swarms.utils import *
```
Version handling is lazy to keep the dist-info scan off the import path (`swarms/__init__.py:26`):
```python
def __getattr__(name: str) -> str:
    if name == "__version__":
        from importlib.metadata import version, PackageNotFoundError
        ...
```
## Agents (`swarms/agents/`)
`swarms/agents/__init__.py:1` exports `AgentJudge`, `AgentMarketplaceHandler`, `SelfConsistencyAgent`, `ContextCompressor`, `create_agents_from_yaml`, `ReflexionAgent`, `GKPAgent`, `IterativeReflectiveExpansion`, `ReasoningAgentRouter`/`agent_types`, `LLMManager`, `ReasoningDuo`, `SkillsManager`, `TreeOfThoughts`/`TreeOfThoughtsResult`/`ThoughtNode`.
| Helper | Exact behavior in chunk |
|---|---|
| `AgentJudge` (`swarms/agents/agent_judge.py:244`) | Wraps an inner `Agent` with `model_name="openai/o1"`, `max_loops=1` defaults; `step(task, img, messages)`, `run(...)`, `run_batched(...)`; optional `evaluation_criteria: Dict[str, float]` appended with `weight = ...`; `get_reward()` returns 1 on "correct/good/excellent/perfect" else 0 |
| `AgentMarketplaceHandler` (`swarms/agents/agent_marketplace_handler.py:1`) | Auth via `SWARMS_API_KEY` (`check_api_key()`); `fetch(prompt_id, name, timeout=30.0, return_params_on=True)` GETs `https://swarms.world/api/get-prompts/<id-or-name>`; `load_prompt()` appends prompt to `agent.system_prompt` and back-fills name/description from defaults; `add_prompt(...)` POSTs to `/add-prompt` |
| `auto_generate_prompt(task, model)` (`swarms/agents/ape_agent.py:12`) | Calls `model.run(task=f"{OPENAI_PROMPT_GENERATOR_SYS_PROMPT} \n\n Task: {task}")` |
| `auto_chat_agent(...)` (`swarms/agents/auto_chat_agent.py:9`) | Builds `Agent(..., dynamic_context_window=True, max_loops="auto")` with `EXIT_COMMANDS = {"exit", "quit", "bye", "q"}` and loops `agent.run(task=current_task)` |
| `AutonomousAgentLoop` (`swarms/agents/autonomous_loop.py:1`) | Plan (`create_plan`) → execute (think/`subtask_done`/`complete_task` + file/bash/sub-agent tools) → summarize; constants `PREWARM_TOOL_LIMIT = 8`, `PREWARM_MIN_SCORE_RATIO = 0.6`, `ALWAYS_LOADED_TOOLS = {"create_plan","think","subtask_done","complete_task","respond_to_user"}` |
| Auto-swarm config (`swarms/agents/auto_generate_swarm_config.py:1`) | `AUTO_GEN_PROMPT` mandates `agents[].agent_name` + `system_prompt` and `swarm_architecture.{name, swarm_type}`; `write_autoswarm_file()` renders `Agent(...)` blocks plus `SwarmRouter(...)` via `_AGENT_PARAM_MAP` |
## Core agent (`swarms/structs/agent.py`)
`class Agent` (`swarms/structs/agent.py:130`) is the "backbone to connect LLMs with tools and long term memory". Exact constructor names from the docstring/include list (`swarms/structs/agent.py:130`):
`llm`, `max_loops`, `stopping_condition`, `loop_interval`, `retry_attempts`, `stopping_token`, `dynamic_loops`, `interactive`, `dashboard`, `agent_name`, `agent_description`, `system_prompt`, `tools`, `dynamic_temperature_enabled`, `sop`, `sop_list`, `saved_state_path`, `autosave`, `context_length`, `transforms`, `user_name`, `multi_modal`, `long_term_memory`, `fallback_model_name`, `fallback_models`, `streaming_on`, `stream`, `streaming_callback`, `verbose`, `tool_schema`, `output_type` (`str|list|json|dict|yaml`), `max_tokens`, `temperature`, `workspace_dir` (env-read), `marketplace_prompt_id`, `skills_dir`, `think_tool`, `max_planning_attempts` (=5), `max_subtask_iterations` (=100), `max_subtask_loops` (=20), `selected_tools`, `prompt_caching`, `cache_config`, `mcp_url(s)`, `mcp_config(s)`, `mcp_api_key`, `mcp_authorization_token`, `mcp_oauth`, `mcp_headers`.
## Swarm topologies (`swarms/structs/`)
`swarms/structs/__init__.py:1` re-exports the full topology surface (`AdvisorSwarm`, `AgentRearrange`/`rearrange`, `ConcurrentWorkflow`, `SequentialWorkflow`, `GraphWorkflow`/`Node`/`Edge`, `GroupChat`, `MixtureOfAgents`, `HierarchicalSwarm`, `HeavySwarm`, `MajorityVoting`, `RoundRobinSwarm`, `SpreadSheetSwarm`, `SwarmRouter`/`SwarmType`, `circular/grid/mesh/pyramid/star_swarm`, `one_to_one`, `one_to_three`, `MultiAgentRouter`, `ModelRouter`, `AutoAgentBuilder`, `AutoSwarmBuilder`, `CouncilAsAJudge`, `LLMCouncil`, `BatchedGridWorkflow`, `SelfMoASeq`, `DebateWithJudge`, `PlannerGeneratorEvaluator`, `MCPDeployer`, executor helpers `run_agents_concurrently*`/`run_single_agent`).
### SwarmRouter — string-dispatched factory
`SwarmType` literal (`swarms/structs/swarm_router.py:190`):
```python
SwarmType = Literal[
    "AgentRearrange", "MixtureOfAgents", "SequentialWorkflow",
    "ConcurrentWorkflow", "GroupChat", "MultiAgentRouter",
    "HierarchicalSwarm", "MajorityVoting", "CouncilAsAJudge",
    "HeavySwarm", "LLMCouncil", "DebateWithJudge",
    "RoundRobin", "PlannerWorkerSwarm",
]
```
`SwarmRouterConfig` fields (`swarms/structs/swarm_router.py:208`): `name`, `description`, `swarm_type`, `rearrange_flow`, `multi_agent_collab_prompt`, `fallback_swarms`, `task`. Only `SequentialWorkflow` and `AgentRearrange` receive the collab preamble (`_COLLAB_PROMPT_SWARM_TYPES`, `swarms/structs/swarm_router.py:184`).
### Sequential vs concurrent
`SequentialWorkflow.__init__` exact flags (`swarms/structs/sequential_workflow.py:80`): `id="sequential_workflow"`, `name="SequentialWorkflow"`, `agents`, `max_loops=1`, `output_type="dict"`, `shared_memory_system=None`, `multi_agent_collab_prompt=False`, `collab_prompt=None`, `team_awareness=False`, `autosave=True`, `verbose=False`, `drift_detection=False`, `drift_threshold=0.75`, `drift_model="claude-sonnet-4-5"`, `drift_max_retries=3`; drift judging uses `DRIFT_DETECTION_PROMPT` + `score_drift` tool and an internal `DriftDetector` agent.
`ConcurrentWorkflow.__init__` exact flags (`swarms/structs/concurrent_workflow.py:61`): `id=None`, `name="ConcurrentWorkflow"`, `agents`, `auto_save=True`, `output_type="dict-all-except-first"`, `max_loops=1`, `auto_generate_prompts=False`, `show_dashboard=False`, `autosave=True`, `verbose=False`, `on_error="store"`, `max_workers=None` (defaults to `len(agents)` capped at `MAX_CONCURRENT_AGENTS = 32`, `swarms/structs/concurrent_workflow.py:25`).
## Tools (`swarms/tools/`)
`swarms/tools/__init__.py:1` exports `BaseTool`, `MCPManager`/`MCPFileTokenStorage`, schema helpers (`Function`, `ToolFunction`, `get_openai_function_schema_from_func`, `get_parameters`, `get_required_params`, `base_model_to_openai_function`, `multi_base_model_to_openai_function`), and `ToolStorage`/`tool_registry` plus `scrape_tool_func_docs`/`tool_find_by_name`. `BaseTool` (`swarms/tools/base_tool.py:69`) manages function→OpenAI-schema conversion, Pydantic models, execution/validation, with errors `BaseToolError`/`ToolValidationError`/`ToolExecutionError`/`ToolNotFoundError` and `ToolType = Union[BaseModel, Dict[str, Any], Callable[...]]`.
## Prompts, schemas, utils, telemetry, CLI
- Prompts: `swarms/prompts/__init__.py:1` re-exports only `AUTO_AGENT_BUILDER_SYSTEM_PROMPT`, `CODE_INTERPRETER`, `FINANCE_AGENT_PROMPT`, `GROWTH_AGENT_PROMPT`, `LEGAL_AGENT_PROMPT`, `OPERATIONS_AGENT_PROMPT`, `PRODUCT_AGENT_PROMPT`, `DOCUMENTATION_WRITER_SOP`, `Prompt`, `autonomous_agent_system_prompt`/`get_autonomous_agent_prompt*`; the directory holds ~70 role prompt modules (accountant, advisor, debate, finance, legal, sales, logistics, medical-adjacent stylist, planner/worker, React/CoT/ToT, safety, SOP,archaeology) mostly as string constants.
- Schemas: `swarms/schemas/__init__.py:1` exports `AgentError`/`AgentInitializationError`/`AgentRunError`/`AgentLLMError`/`AgentLLMInitializationError`/`AgentToolExecutionError`, MCP errors, `MCPConnection`/`MCPOAuthConfig`, and planner-worker types (`PlannerTask`, `PlannerTaskSpec`, `CycleVerdict`, `TaskPriority`); `hs_schemas.py` adds `HierarchicalOrder`/`OrderBatch`/`SwarmSpec` (`swarms/schemas/hs_schemas.py:8`).
- Utils: `swarms/utils/__init__.py:1` exports `MarkdownAgentLoader`/`load_agent(s)_from_markdown`, file helpers (`create_file_in_folder`, `load_json`, `sanitize_file_path`, `zip_workspace`), `history_output_formatter`, `exists`/`format_data_structure`, `count_tokens`, `LiteLLM`/`LiteLLMException`/`NetworkConnectionError`, `initialize_logger`, `WorkspaceManager`; `LiteLLM` wrapper, workspaces, formatters, tokenizers, and `generate_id`/`generate_keys`/`get_cpu_cores`/reasoning-effort helpers live alongside.
- Telemetry/CLI/env: `swarms/telemetry/` holds `bootup.py`, `main.py`, `otel.py` (`capture_init`/`trace_run`/`log_agent_data` imported by `Agent` and workflows); `swarms/cli/main.py` (2342 lines) implements the `autoswarm` CLI consumed by `write_autoswarm_file`; `swarms/env.py` provides `load_swarms_env()`.
**Covers:** `swarms/__init__.py`, `swarms/env.py`, `swarms/agents/` (judge, marketplace handler, APE/auto-chat/auto-swarm-config, autonomous loop, consistency/compression/reasoning/tool managers, tree-of-thoughts), `swarms/structs/` (Agent + ~40 topology/executor modules incl. sequential/concurrent/swarm-router/graph/hierarchical/council/debate/voting), `swarms/tools/`, `swarms/prompts/`, `swarms/schemas/`, `swarms/utils/`, `swarms/telemetry/`, `swarms/cli/`
*Chunk fidelity note: the source chunk (215 files, 39484 lines) truncates code bodies for 69 sections — including `agent.py`, `autonomous_loop.py`, `tool_manager.py`, `tree_of_thoughts.py`, `graph_workflow.py`, `heavy_swarm.py`, `swarm_router.py`, `base_tool.py`, `mcp_manager.py`, `litellm_wrapper.py`, and `cli/main.py` — so claims above use only the visible excerpts (imports, docstrings, signatures, constants) rather than the cut bodies.*
