# Technical Analysis: kyegomez/swarms

**Repository:** https://github.com/kyegomez/swarms
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Problem space: coordinating multiple LLM-powered agents into repeatable workflows without rebuilding routing, state passing, concurrency, evaluation, and tool access for each project. Single-agent scripts do not compose; ad-hoc orchestration produces brittle handoffs, unbounded loops, and untestable tool calls.

How the repo addresses it: Swarms provides an `Agent` primitive defined as "the fundamental building block of a swarm — an autonomous entity powered by an LLM + Tools + Memory" (README.md:146) and a `Swarm` layer defined as "multiple agents working together" with a two-agent `SequentialWorkflow` where "the researcher's output feeds into the writer's input" (README.md:284, README.md:311). It ships prebuilt topologies — `SequentialWorkflow`, `ConcurrentWorkflow`, `AgentRearrange`, `GraphWorkflow`, `MixtureOfAgents (MoA)`, `GroupChat` (README.md:328) — plus a string-dispatched `SwarmRouter` over a `SwarmType` literal (swarms/structs/swarm_router.py:190). Bidirectional MCP interop is built in: agents consume tools via `mcp_url`/`mcp_urls` (README.md:212), and `MCPDeployer` exposes "any agent, or any swarm, into an MCP server" (README.md:238). Verification is offline-first with mocked LLM seams (tests/agents/test_autonomous_loop.py:32, tests/agents/test_agent_marketplace_handler.py:9).

Primary user: application developers building production multi-agent pipelines (research-write, analysis, batch processing, DAG builds) on Python 3.10+ who need prebuilt orchestration, LiteLLM provider abstraction, and CLI/Docker/CI scaffolding.

## 2. High-Level Architecture

```text
User task / CLI / YAML / CSV
        │
        ▼
Agent (swarms/structs/agent.py:130)
  │── LLMManager + LiteLLM ──► provider APIs
  │── ToolManager / BaseTool / MCPManager ──► MCP servers, local functions
  │── Memory: Conversation, persistent MEMORY.md, ContextCompressor
  │── AutonomousAgentLoop (max_loops="auto") ──► plan ► execute ► summarize
        │
        ▼
Swarm topology (swarms/structs/__init__.py:1)
  │── SequentialWorkflow ──► chain output[n] → input[n+1]
  │── ConcurrentWorkflow (ThreadPoolExecutor, MAX_CONCURRENT_AGENTS=32) ──► fan-out
  │── SwarmRouter (SwarmType literal) ──► dispatched topology
  │── GraphWorkflow / AgentRearrange / HierarchicalSwarm / Council / Debate / Voting
        │
        ▼
Workspace + Telemetry + Marketplace
  ── files, logs, checkpoints ──► WORKSPACE_DIR/agent_workspace
```

Data-flow narrative:

1. Construction: caller builds `Agent(agent_name=..., model_name=..., max_loops=..., tools=..., mcp_url=...)` per `swarms/structs/agent.py:130`; optional `marketplace_prompt_id` triggers `AgentMarketplaceHandler.fetch` against `https://swarms.world/api/get-prompts/<id-or-name>` (swarms/agents/agent_marketplace_handler.py:1). `load_swarms_env()` runs on `swarms/__init__.py` import before `telemetry bootup()`.
2. Single-agent execution: `Agent.run(task)` resolves model via `LLMManager.build()`, iterates up to `max_loops` (or autonomously when `max_loops="auto"` via `AutonomousAgentLoop` plan→execute→summarize with `create_plan`/`think`/`subtask_done`/`complete_task`), dispatches tool calls through `BaseTool` (swarms/tools/base_tool.py:69) and `MCPManager`, and applies `ContextCompressor.maybe_compress` at 90% of `context_length`.
3. Swarm orchestration: `SequentialWorkflow` (swarms/structs/sequential_workflow.py:55) chains agent outputs in order with collab preamble and autosave; `ConcurrentWorkflow` (swarms/structs/concurrent_workflow.py:25) fans the same task out over threads capped at 32 with `on_error="store" | "raise"`; `SwarmRouter` (swarms/structs/swarm_router.py:190, swarms/structs/swarm_router.py:208) selects the topology from the `SwarmType` string plus `rearrange_flow` and `fallback_swarms`.
4. Outputs and side effects: results return as configured `output_type` (`str`/`list`/`dict`/`json`/`yaml`/`final`/`all` variants); files, autosaved state, and conversation history persist to disk; OpenTelemetry spans and `bootup()` telemetry emit unless `SWARMS_TELEMETRY_ON=false`.
5. Serving: `MCPDeployer(researcher, api_keys=["sk-local-dev"], port=8000).run()` (README.md:253) reverses direction and serves agents/swarms as MCP tools over streamable HTTP/SSE/stdio.

Persistent state lives on the filesystem, not in a database: `WORKSPACE_DIR` (default `agent_workspace`), per-agent `{workspace}/agents/{agent_name}/MEMORY.md`, `*_state.json` autosaves, `conversations/` and `logs/` trees, `GraphWorkflow` `checkpoint_dir`/`checkpoint_interval`, and `test_report.txt`/`test_runner.log` from test helpers. `.gitignore` explicitly excludes `agent_workspace`, `conversations/`, `logs`, `*_state.json`, and `artifacts_*` (.gitignore:9-68).

## 3. The Core Abstraction: Agent and Swarm Topologies

Representation: `class Agent` at `swarms/structs/agent.py:130`, documented as "the backbone to connect LLMs with tools and long term memory". Constructor surface from docstring includes `llm`, `max_loops`, `stopping_condition`, `interactive`, `agent_name`, `system_prompt`, `tools`, `output_type`, `max_tokens`, `temperature`, `workspace_dir`, `marketplace_prompt_id`, `skills_dir`, `mcp_url(s)`, `mcp_config(s)`, `mcp_api_key`, `mcp_headers`, `persistent_memory`, `context_compression`, `streaming_on`, `autosave` (swarms/structs/agent.py:130). Orchestration is a family of classes re-exported from `swarms/structs/__init__.py:1`, not a single base class.

Named kinds/types with file:line:

- `SequentialWorkflow` (swarms/structs/sequential_workflow.py:55) — linear chain; flags at swarms/structs/sequential_workflow.py:80 include `drift_detection`, `drift_threshold=0.75`, `drift_model="claude-sonnet-4-5"`.
- `ConcurrentWorkflow` (swarms/structs/concurrent_workflow.py:25) — thread fan-out; `MAX_CONCURRENT_AGENTS = 32` at swarms/structs/concurrent_workflow.py:25; `on_error="store"` at swarms/structs/concurrent_workflow.py:61.
- `SwarmType` literal (swarms/structs/swarm_router.py:190) — `AgentRearrange`, `MixtureOfAgents`, `SequentialWorkflow`, `ConcurrentWorkflow`, `GroupChat`, `MultiAgentRouter`, `HierarchicalSwarm`, `MajorityVoting`, `CouncilAsAJudge`, `HeavySwarm`, `LLMCouncil`, `DebateWithJudge`, `RoundRobin`, `PlannerWorkerSwarm`; config at swarms/structs/swarm_router.py:208 with `rearrange_flow`, `fallback_swarms`, `multi_agent_collab_prompt`.
- `AgentRearrange` / `SwarmRearrange` — flow DSL `flow="researcher -> writer, reviewer"` (examples/changelogs/880_update_changelog_examples/04_agent_rearrange.py:304-309) and `flow="Swarm1 -> Swarm2"` (examples/changelogs/880_update_changelog_examples/05_swarm_rearrange.py:373-377).
- `GraphWorkflow` — DAG with `backend="rustworkx"` (examples/changelogs/880_update_changelog_examples/03_graph_workflow_rustworkx.py:252-260), `Node.from_subgraph`, `max_parallel_nodes=4`.
- `GroupChat`, `HierarchicalSwarm`, `HeavySwarm`, `MixtureOfAgents`, `MajorityVoting`, `RoundRobinSwarm`, `SpreadSheetSwarm`, `CouncilAsAJudge`, `DebateWithJudge`, `SelfMoASeq`, `ModelRouter`, `AuctionSwarm` — enumerated in `swarms/structs/__init__.py:1` and changelog examples.
- `BaseTool` (swarms/tools/base_tool.py:69) — function→OpenAI-schema conversion; `ToolType = Union[BaseModel, Dict[str, Any], Callable[...]]`; errors `BaseToolError`/`ToolValidationError`/`ToolExecutionError`/`ToolNotFoundError`.
- `Conversation` with `cache_enabled=True`, `compact(summary=...)`, `history_output_formatter`; `ContextCompressor(threshold=0.9, summarizer_max_tokens=4000)` (tests/agents/test_context_compressor.py:1).

Key queries (verbatim snippets):

```python
agent = Agent(
    agent_name="Autonomous-Research-Agent",
    agent_description="An autonomous agent that conducts multi-step research independently.",
    system_prompt=(
        "You are an autonomous research agent. Break down complex tasks into steps, "
        "execute each step thoroughly, and signal completion only when the full task is done."
    ),
    model_name="gpt-5.4",
    max_loops="auto",
    autosave=True,
    verbose=True,
) (README.md:176, README.md:184)
```

```python
workflow = SequentialWorkflow(agents=[researcher, writer])
final_post = workflow.run("The history and future of artificial intelligence")
print(final_post) (README.md:289, README.md:294, README.md:303, README.md:312, README.md:317)
```

```python
SwarmType = Literal[
    "AgentRearrange", "MixtureOfAgents", "SequentialWorkflow",
    "ConcurrentWorkflow", "GroupChat", "MultiAgentRouter",
    "HierarchicalSwarm", "MajorityVoting", "CouncilAsAJudge",
    "HeavySwarm", "LLMCouncil", "DebateWithJudge",
    "RoundRobin", "PlannerWorkerSwarm",
] (swarms/structs/swarm_router.py:190)
```

## 4. LLM / External Service Integration

Execution goes through LiteLLM abstraction (`LiteLLM`/`LiteLLMException` in swarms/utils/__init__.py:22; pin `litellm==1.76.1` in requirements.txt:1-18). Model selection is by string `model_name` (e.g. `gpt-5.4`, `claude-sonnet-5`, `xai/grok-4-0709`, `openai/o1`, `jev-latest` for `DecisionModel`).

- Required calls: every `Agent.run` / `Agent.arun_stream` / `SwarmRouter.run` requires one LLM completion per loop iteration; live-model tests require `OPENAI_API_KEY` (tests/README.md:161). No local-model fallback is configured by default; `fallback_model_name`/`fallback_models` plus `LLMManager.switch_to_next_model()` provide provider failover only when configured.
- Optional calls: `AgentMarketplaceHandler.fetch` GETs `https://swarms.world/api/get-prompts/<id>` and `add_prompt` POSTs to `/add-prompt` gated on `SWARMS_API_KEY` (swarms/agents/agent_marketplace_handler.py:1); MCP tool calls to `mcp_url`/`mcp_urls` (e.g. `mcp_url="https://mcp.deepwiki.com/mcp"`); search/tool provider calls (Tavily, Exa, Brave, Firecrawl, browser tools); OpenTelemetry OTLP export.
- Tests avoid network by monkeypatching `Agent.call_llm`, stubbing `litellm.completion`, or serving HTTP via `httpx.MockTransport` (tests/agents/test_autonomous_loop.py:32, tests/agents/test_context_compressor.py:5, tests/agents/test_agent_marketplace_handler.py:9).

| Variable | Required? | Purpose |
|---|---|---|
| `OPENAI_API_KEY` | Required for OpenAI models / live tests | LLM completions (`.env.example:19-38`, tests/README.md:161) |
| `ANTHROPIC_API_KEY` | Required for Anthropic models | LLM completions |
| `GEMINI_API_KEY` / `GOOGLE_API_KEY` | Required for Gemini models | LLM completions |
| `GROQ_API_KEY`, `PPLX_API_KEY`, `AI21_API_KEY`, `HUGGINGFACE_TOKEN`, `COHERE_API_KEY`, `REPLICATE_API_KEY`, `TOGETHER_API_KEY` | Required per provider | LLM completions (test-main-features injects seven `*_API_KEY` secrets) |
| `WORKSPACE_DIR` | Optional (default `agent_workspace`) | Filesystem workspace root |
| `SWARMS_API_KEY` | Optional unless marketplace used | Auth for `fetch`/`add_prompt` via `Authorization: Bearer ...` |
| `SWARMS_VERBOSE_GLOBAL` | Optional | Global verbosity |
| `SWARMS_TELEMETRY_ON` | Optional (default `true`; `false`/`0`/`no`/`off` opts out) | OpenTelemetry on/off (examples/changelogs/v14-zena/01_opentelemetry_tracing.py:4542-4553) |
| `BING_BROWSER_API`, `BRAVESEARCH_API_KEY`, `TAVILY_API_KEY`, `YOU_API_KEY`, `EXA_API_KEY`, `MULTION_API_KEY` | Optional per tool | Search/browser tool providers (`.env.example:40-53`) |
| `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, `OPENAI_API_VERSION`, `AZURE_OPENAI_API_KEY` | Required for Azure OpenAI | Azure-routed completions (`.env.example:55-61`) |

## 5. The Main Pipeline: Agent Run Loop and Swarm Orchestration

Primary workflow is single-agent `Agent.run` followed by topology-level `run` (sequential chain is the canonical case).

1. `load_swarms_env()` — `swarms/env.py` via `swarms/__init__.py:1`; loads `.env` template variables (`WORKSPACE_DIR`, provider keys) before telemetry `bootup()`.
2. `Agent.__init__()` — `swarms/structs/agent.py:130`; binds `agent_name`, `system_prompt`, `model_name`, `max_loops` (`1` default, `"auto"` for autonomous), `tools`, `mcp_url(s)`, `persistent_memory`, `context_compression`, `output_type`, `autosave`, `workspace_dir`.
3. `AgentMarketplaceHandler.fetch()` — `swarms/agents/agent_marketplace_handler.py:1`; when `marketplace_prompt_id` is set, GETs `https://swarms.world/api/get-prompts/<id-or-name>` and appends to `system_prompt`.
4. `LLMManager.build()` — `swarms/agents/test_llm_manager.py:101` exercises `build()`; constructs offline `LiteLLM` wrapper merging `init_kwargs`/`additional_args`/`llm_args`.
5. `Agent.run(task)` — `swarms/structs/agent.py:130` (invoked as `agent.run(task=...)` in example.py:1-37); drives the loop for `max_loops` iterations, calls `Agent.call_llm` (scripted in tests at tests/agents/test_autonomous_loop.py:28), dispatches JSON tool calls via `BaseTool.execute_tool_by_name` (tests/tools/test_base_tool.py:38), and formats to `output_type`.
6. `AutonomousAgentLoop` (`max_loops="auto"`) — `swarms/agents/autonomous_loop.py:1`; `create_plan` → execute (`think`/`subtask_done`/`complete_task` + file/bash/sub-agent tools) → summarize; constants `PREWARM_TOOL_LIMIT = 8`, `ALWAYS_LOADED_TOOLS = {"create_plan","think","subtask_done","complete_task","respond_to_user"}`; budgets `MAX_PLANNING_ATTEMPTS`/`MAX_SUBTASK_ITERATIONS`/`MAX_SUBTASK_LOOPS` (tests/agents/test_autonomous_loop.py:243).
7. `ContextCompressor.maybe_compress()` — `swarms/agents/test_context_compressor.py:1`; fires at 90% of `context_length` when `context_compression=True`; `Conversation.compact(summary=...)` archives then collapses history.
8. `SequentialWorkflow.run(task)` — `swarms/structs/sequential_workflow.py:55`; iterates `agents` in order, feeds output[n] as input[n+1], applies collab preamble when enabled, autosaves workspace, optionally re-runs via `DriftDetector` agent using `DRIFT_DETECTION_PROMPT` + `score_drift` tool (flags at swarms/structs/sequential_workflow.py:80).
9. `ConcurrentWorkflow.run(task)` — `swarms/structs/concurrent_workflow.py:61`; submits same task to `ThreadPoolExecutor(max_workers=len(agents)` capped at `MAX_CONCURRENT_AGENTS = 32` at swarms/structs/concurrent_workflow.py:25) with `on_error="store" | "raise"`.
10. `SwarmRouter.run(task)` — `swarms/structs/swarm_router.py:208`; dispatches on `SwarmType` (swarms/structs/swarm_router.py:190) with `rearrange_flow` and `fallback_swarms`; only `SequentialWorkflow` and `AgentRearrange` receive the collab preamble per `_COLLAB_PROMPT_SWARM_TYPES` at swarms/structs/swarm_router.py:184.
11. `MCPDeployer.run()` — serves the finished agent/swarm as an MCP server (`MCPDeployer(researcher, api_keys=["sk-local-dev"], port=8000).run()` at README.md:253) over streamable HTTP/SSE/stdio.

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `swarms/__init__.py` | 49 | Import-time entrypoint: `load_swarms_env()`, telemetry `bootup()`, star re-exports, lazy `__version__` (swarms/__init__.py:26) |
| `swarms/structs/agent.py` | large, truncated | `class Agent` at swarms/structs/agent.py:130; single-agent loop, tool/MCP/memory wiring |
| `swarms/structs/swarm_router.py` | large, truncated | `SwarmType` literal (swarms/structs/swarm_router.py:190) and `SwarmRouterConfig` (swarms/structs/swarm_router.py:208); string-dispatched topology factory |
| `swarms/structs/sequential_workflow.py` | — | Ordered chain with autosave and drift-judge reruns (swarms/structs/sequential_workflow.py:55, swarms/structs/sequential_workflow.py:80) |
| `swarms/structs/concurrent_workflow.py` | — | Thread fan-out capped at 32 with `on_error` policy (swarms/structs/concurrent_workflow.py:25, swarms/structs/concurrent_workflow.py:61) |
| `swarms/structs/__init__.py` | — | Re-exports ~40 topology/executor symbols including `GraphWorkflow`, `GroupChat`, `HierarchicalSwarm`, `HeavySwarm` (swarms/structs/__init__.py:76) |
| `swarms/tools/base_tool.py` | — | `BaseTool` at swarms/tools/base_tool.py:69; schema conversion, validation, dispatch |
| `swarms/tools/__init__.py` | — | Tool surface: `BaseTool`, `MCPManager`, schema helpers, `ToolStorage`/`tool_registry` (swarms/tools/__init__.py:1) |
| `swarms/agents/autonomous_loop.py` | — | `AutonomousAgentLoop`; plan→execute→summarize for `max_loops="auto"` (swarms/agents/autonomous_loop.py:1) |
| `swarms/agents/agent_marketplace_handler.py` | — | `SWARMS_API_KEY` auth, prompt fetch/publish against `swarms.world` (swarms/agents/agent_marketplace_handler.py:1) |
| `swarms/cli/main.py` | 2342 | `autoswarm` CLI and 13+ subcommands (`agent`, `autoswarm`, `heavy-swarm`, `llm-council`) (swarms/cli/main.py:1) |
| `swarms/utils/__init__.py` | — | Shared utils incl. `LiteLLM`, `WorkspaceManager`, `history_output_formatter` (swarms/utils/__init__.py:22) |
| `swarms/prompts/__init__.py` | — | Selective re-export of ~70 role-prompt modules (swarms/prompts/__init__.py:1) |
| `swarms/schemas/__init__.py` | — | Typed errors/configs incl. `AgentError` hierarchy and MCP/planner types (swarms/schemas/agent_errors.py:1) |
| `swarms/telemetry/` | — | `bootup.py`, `main.py`, `otel.py` with `capture_init`/`trace_run`/`log_agent_data` |
| `example.py` | 37 | Minimal runnable: `load_dotenv()` + single `Agent(...).run(task=...)` (example.py:1-37) |

## 7. Dependencies

Required runtime (`requirements.txt:1-18`):

| Package | Version constraint | Purpose |
|---|---|---|
| `litellm` | `==1.76.1` | Provider-agnostic LLM completions (`LiteLLM` wrapper) |
| `pydantic` | `==2.12.5` | Tool schemas, `BaseTool`/`BaseModel` validation |
| `mcp` | `>=1.28.1,<3.0.0` | MCP client/server (`MCPManager`, `MCPDeployer`) |
| `asyncio` | `>=3.4.3,<5.0` | Async execution |
| `toml` | unconstrained | Config parsing |
| `loguru` | unconstrained | Logging |
| `tenacity` | unconstrained | Retries |
| `rich` | unconstrained | Terminal rendering |
| `psutil` | unconstrained | Memory/time accounting in test runner |
| `python-dotenv` | unconstrained | `.env` loading |
| `PyYAML` | unconstrained | YAML agent/swarm configs |
| `networkx` | unconstrained | Graph structures for DAG workflows |
| `httpx` | unconstrained | HTTP client (marketplace, MCP) |
| `requests` | unconstrained | HTTP fallback |
| `schedule` | unconstrained | Cron/scheduling helpers |
| `opentelemetry-sdk` | unconstrained | Telemetry SDK |
| `opentelemetry-exporter-otlp-proto-http` | unconstrained | OTLP trace export |

Test-only (`tests/requirements.txt:1`): `swarms`, `pytest`, `matplotlib`, `loguru`, `psutil`, `pyyaml`, `python-dotenv`, `rich`, `pydantic`, `numpy`, `pandas`, `openpyxl`, `seaborn`, `requests`, `swarms-memory`. CI pins `black==24.2.0`, `ruff==0.2.1`, Poetry 1.4.2 for release builds.

## 8. CLI / Usage Surface

Entry points: `example.py` (single-agent script), `swarms` package import (`from swarms import Agent, SequentialWorkflow`), `swarms` CLI via `swarms/cli/main.py:1`, Docker Compose services (`swarms`, `swarms-dev`, `swarms-api` with `python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload`).

| Command | Behavior |
|---|---|
| `pip3 install -U swarms` / `uv pip install swarms` / `poetry add swarms` | Install paths (README.md:68, README.md:78, README.md:86) |
| `swarms setup-check` | Environment check (examples/cli/01_setup_check.sh:5229) |
| `swarms onboarding` / `swarms get-api-key` / `swarms check-login` | Setup helpers |
| `swarms agent --name ... --task ... --model-name "gpt-5.4"` | One-shot agent (examples/cli/05_create_agent.sh:5273-5278) |
| `swarms run-agents --yaml-file agents.yaml` | YAML-defined agents |
| `swarms load-markdown --markdown-path ./agents/` | Markdown-loaded agents via `MarkdownAgentLoader` |
| `swarms llm-council --task ...` / `swarms heavy-swarm --task ...` / `swarms autoswarm --task ...` | Prebuilt swarm shortcuts |
| `swarms features` / `swarms help` / `swarms auto-upgrade` / `swarms book-call` | Discovery/maintenance |
| `pytest` / `pytest structs/test_agent.py` / `pytest --cov=swarms --cov-report=html` | Test entrypoints (tests/README.md:112, tests/README.md:136, tests/README.md:141) |
| `docker build -t swarms:latest .` / `docker run ... python test_docker.py` | Container build/validate |

Env-var table: see Section 4. Minimum viable config is `OPENAI_API_KEY=""` plus `WORKSPACE_DIR="agent_workspace"` (README.md:130, README.md:135); `.env.example:1-64` adds `SWARMS_VERBOSE_GLOBAL`, `SWARMS_TELEMETRY_ON`, `SWARMS_API_KEY`, provider keys, tool keys, and Azure settings. `AgentLoader().load_agents_from_csv("agents.csv")` accepts CSV columns `agent_name,system_prompt,model_name,max_loops,autosave,dashboard,verbose,...` (tests/structs/test_agent_loader.py:92; examples/changelogs/v14-zena/13_agent_loader_csv.py:5008-5011).

## 9. Extensibility Points

- New topology: add a class in `swarms/structs/` (e.g. beside `sequential_workflow.py:55`), re-export from `swarms/structs/__init__.py:1`, and add its string to `SwarmType` at `swarms/structs/swarm_router.py:190` plus dispatch in `SwarmRouterConfig` at `swarms/structs/swarm_router.py:208`.
- New tool: write a documented Python function and register via `BaseTool` at `swarms/tools/base_tool.py:69` (`function_map`, `convert_funcs_into_tools`); use `DynamicToolLoader` for token-overlap lazy loading; use handoff schemas for agent-to-agent delegation.
- New model provider: extend `LLMManager` / `LiteLLM` wrapper surfaced in `swarms/utils/__init__.py:22`; wire `fallback_model_name`/`fallback_models` and `switch_to_next_model()` for failover.
- New prompt/role: add a string-constant module under `swarms/prompts/` and re-export selectively in `swarms/prompts/__init__.py:1`; fetch remote prompts via `AgentMarketplaceHandler.add_prompt` at `swarms/agents/agent_marketplace_handler.py:1`.
- New reasoning strategy: extend `TreeOfThoughts`/`ReasoningDuo`/`SelfConsistencyAgent` in `swarms/agents/` (e.g. `ReasoningAgentRouter`, `IterativeReflectiveExpansion`).
- New memory policy: extend `ContextCompressor` / `Conversation.compact()` or set `persistent_memory=True` with custom `{workspace}/agents/{name}/MEMORY.md` handling.
- New CLI command: add parser + handler in `swarms/cli/main.py:1` following `setup_argument_parser`/`route_command` pattern pinned in `tests/test_cli.py:66, tests/test_cli.py:186`.
- New MCP surface: consume via `mcp_url`/`mcp_urls` + `MCPManager`; serve via `MCPDeployer` with static keys, custom `auth` callable, or `TokenVerifier` scopes (README.md:271).

## 10. Limitations and Gotchas

- **`max_loops="auto"` is unbounded by default and cost-sensitive.** Guidance is explicit: use `"auto"` only for open-ended research/refinement where steps depend on intermediate results; use fixed `max_loops` for latency- or cost-sensitive pipelines (README.md:199, README.md:204). Autonomous built-ins (`create_plan`, `think`, file/bash/sub-agent tools) can issue many completions.
- **Never combine `streaming_on=True` with `streaming_callback`.** `SKILL.md:10-18` golden rule 6 forbids setting both; `Agent.run` signature separates `streaming_callback` as a per-call argument (`SKILL.md:84-96`). Violating this produces conflicting stream paths.
- **Pass `tools=None`, not `tools=[]`, and give every agent a unique `agent_name`.** Golden rules 2 and 4 (`SKILL.md:10-18`); empty-list tools and duplicate names break flow validation (`"not registered"` in `AgentRearrange.validate_flow`, tests/structs/test_agent_rearrange.py:56) and tool prewarming (`PREWARM_TOOL_LIMIT = 8` in `swarms/agents/autonomous_loop.py:1`).
- **Flow names must match registered agents exactly.** `AgentRearrange(flow="researcher -> writer, reviewer")` requires every name in `flow` to match an agent; `validate_flow()` and `set_custom_flow` restore prior flow on failure (tests/structs/test_agent_rearrange.py:28, tests/structs/test_agent_rearrange.py:185). `->` is sequential, `,` is parallel (CLAUDE.md:242-416).
- **MCP servers without auth refuse to start.** A server with no auth configured requires `allow_anonymous=True`; otherwise use static API keys, a custom `auth` callable, or `TokenVerifier` with scopes (README.md:271). Transports are streamable HTTP (default), SSE, or stdio.
- **Telemetry is on by default and import has side effects.** `swarms/__init__.py` runs `load_swarms_env()` then `bootup()` on every import; opt out only via `SWARMS_TELEMETRY_ON=false` (examples/changelogs/v14-zena/01_opentelemetry_tracing.py:4542-4553). `test_bootup.py` exists precisely because `WORKSPACE_DIR` handling at import can fall back or degrade (tests/telemetry/test_bootup.py:51).
- **Concurrency cap and error policy are silent defaults.** `ConcurrentWorkflow` caps at `MAX_CONCURRENT_AGENTS = 32` (swarms/structs/concurrent_workflow.py:25) and defaults `on_error="store"` (swarms/structs/concurrent_workflow.py:61); failures are stored, not raised, unless configured. `GraphWorkflow` checkpointing requires explicit `checkpoint_dir`/`checkpoint_interval`.
- **Source-chunk fidelity is partial for large modules.** The wiki notes 69 sections with truncated bodies — including `agent.py`, `autonomous_loop.py`, `graph_workflow.py`, `swarm_router.py`, `base_tool.py`, `mcp_manager.py`, `litellm_wrapper.py`, `cli/main.py` — so constructor/behavior claims above use only visible imports, docstrings, signatures, and constants.

## 11. How It Compares to Alternatives

- **LangGraph (LangChain):** graph-first orchestration with explicit state channels and checkpointing; Swarms instead offers a broader catalog of named topologies (`SequentialWorkflow`, `AgentRearrange`, `SwarmRouter`, `HeavySwarm`) with string/dict configuration and flow-DSL routing rather than a single graph abstraction.
- **Microsoft AutoGen:** conversation-centric multi-agent dialogue with code execution; Swarms covers the same `GroupChat`/debate ground but adds evaluation topologies (`CouncilAsAJudge`, `DebateWithJudge`, `MajorityVoting`, `ModelRouter`) and marketplace prompt fetching as first-class features.
- **CrewAI:** role-based crews (role/goal/backstory) optimized for readability; Swarms exposes lower-level loop controls (`max_loops="auto"`, `drift_detection`, `ContextCompressor`, `Conversation.compact`) and bidirectional MCP serving (`MCPDeployer`) suited to embedding swarms as tools in other hosts.
- **OpenAI Agents SDK / Swarm (experimental):** minimal handoff primitives over one provider; Swarms abstracts providers via LiteLLM (`litellm==1.76.1`), supports many model strings, and ships Docker/Poetry/pytest scaffolding plus 866 example sources for per-topology reproductions.

Positioning sentence: Swarms positions as the enterprise catalog choice — the widest prebuilt topology menu with autonomous-loop, marketplace, and MCP-serve options — trading a larger API surface and import-time side effects for faster assembly of production multi-agent pipelines compared to the narrower graph, chat, or crew abstractions above.

## Appendix: Selected Code Snippets

1. Autonomous agent construction (`README.md:176`, `README.md:184`):

```python
agent = Agent(
    agent_name="Autonomous-Research-Agent",
    agent_description="An autonomous agent that conducts multi-step research independently.",
    system_prompt=(
        "You are an autonomous research agent. Break down complex tasks into steps, "
        "execute each step thoroughly, and signal completion only when the full task is done."
    ),
    model_name="gpt-5.4",
    max_loops="auto",       # Agent decides when it's done — no fixed iteration cap
    autosave=True,
    verbose=True,
)
```

2. Two-agent sequential workflow (`README.md:289`–`README.md:317`):

```python
from swarms import Agent, SequentialWorkflow


# Agent 1: The Researcher
researcher = Agent(
    agent_name="Researcher",
    system_prompt="Your job is to research the provided topic and provide a detailed summary.",
    model_name="gpt-5.4",
)


# Agent 2: The Writer
writer = Agent(
    agent_name="Writer",
    system_prompt="Your job is to take the research summary and write a beautiful, engaging blog post about it.",
    model_name="gpt-5.4",
)


# Create a sequential workflow where the researcher's output feeds into the writer's input
workflow = SequentialWorkflow(agents=[researcher, writer])


# Run the workflow on a task
final_post = workflow.run("The history and future of artificial intelligence")
print(final_post)
```

3. Package entrypoint with telemetry side effect (`swarms/__init__.py`):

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

4. MCP client and server directions (`README.md:217`, `README.md:253`):

```python
agent = Agent(
    agent_name="MCP-Agent",
    model_name="claude-sonnet-5",
    mcp_url="https://mcp.deepwiki.com/mcp",
    max_loops=1,
    temperature=None,
    max_tokens=16_000,
    reasoning_effort=None,
)
```

```python
MCPDeployer(researcher, api_keys=["sk-local-dev"], port=8000).run()
```
