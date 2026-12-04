# Technical Analysis: pydantic/pydantic-ai

**Repository:** https://github.com/pydantic/pydantic-ai
**Version analyzed:** unknown
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview

Problem space: Python applications need typed, provider-agnostic access to LLM agents, structured extraction, tool calling, speech-to-speech, image generation, embeddings, durable background execution, and repeatable evaluation without rewriting per provider or per interface.

What the repo provides: a typed agent loop (`pydantic-ai-slim`) plus three sibling packages — `pydantic-graph` (typed control flow), `pydantic-evals` (offline `Dataset`/`Case` plus online `@evaluate`), and `pydantic-ai-harness` (composable `Capability` library: `Coder`, `FileSystem`, `Shell`, memory, planning, sub-agents, guardrails) — with a terminal client (`pydantic-clai2`/`clai`), UI adapters (AG-UI, Vercel), realtime transports, and durable-execution adapters (Temporal, DBOS, Prefect). The same `Agent` runs behind a web frontend, terminal, voice call, durable queue, GitHub Actions, or as a plain `run()` object (`README.md:32`).

Primary user: Python backend/application developer building production LLM features (extraction, chat, RAG, coding agents, voice, background workflows) with Pydantic validation and pytest/VCR-style testing.

## 2. High-Level Architecture

```
User code / YAML spec
        │
        ▼
Agent + capabilities=[...] ──► toolsets/ (Function/Combined/MCP/Filtered)
        │                              │
        ▼                              ▼
_agent_graph.py loop ──► ModelRequestNode ► CallToolsNode ► output validation
        │                       │
        ▼                       ▼
 models/ adapters ──► providers/ clients ──► LLM / image / embedding APIs
        │
        ▼
 realtime/ │ durable_exec/ │ ui/ (AG-UI/Vercel) │ workspaces/ │ Logfire/OTel
        │
        ▼
 pydantic-graph │ pydantic-evals │ pydantic-ai-harness (Coder/Memory/Shell/...)
```

Data flow:

1. Construction: `Agent('<provider>:<model>', output_type=..., tools=[...], capabilities=[...])` resolves model string (`openai:gpt-5.2`, `anthropic:claude-sonnet-4-6`, `gateway/<api_format>:<model>`) via `infer_model()` and merges YAML-spec fields when built with `Agent.from_file('agent.yaml')` (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/AGENTS-CORE.md:323`, `pydantic_ai_slim/pydantic_ai/agent/spec.py:13077`).
2. Run entry: `run()` / `run_sync()` / `run_stream()` / `run_stream_events()` / `iter()` prepares a private run (`_prepare_run()` resolving deps, instructions, settings, capability lifecycle) and enters the graph loop (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/AGENTS-CORE.md:323`, `agent_docs/pydantic-ai-slim.md:6`).
3. Loop: `_agent_graph.py` assembles prompts, issues model requests through `models/` adapters, executes tools via `tool_manager.py`/`tools.py`/`toolsets/` with validation/retries/approval, and validates structured output (`output.py`/`_output.py`) until `EndStrategy` terminates (`agent_docs/pydantic-ai-slim.md:7`, `agent_docs/pydantic-ai-slim.md:8`, `agent_docs/pydantic-ai-slim.md:9`).
4. Side channels: realtime sessions reuse tools/instructions over persistent bidirectional connections (`Agent.realtime` then `AgentRealtime.session`) (`pydantic_ai_slim/pydantic_ai/realtime/__init__.py:53858`); durable capabilities convert model/tool calls into Temporal/DBOS/Prefect activities (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/ORCHESTRATION-AND-INTEGRATIONS.md:1466`); UI adapters translate normalized messages/events to AG-UI/Vercel protocols (`docs/api/agent.md:462` context).
5. Observation and verification: OpenTelemetry/Logfire spans, `genai-prices` costing, VCR cassettes with cache-prefix stability checks, and `pydantic-evals` scoring (`tests/cassette_utils.py:1392`, `pydantic_evals/pydantic_evals/evaluators/evaluator.py:2571-2628`).

Persistent state lives in: caller-held message history (`all_messages()`/`all_messages_json()`), workspace files/backends (`workspaces/__init__.py:66994`), harness stores (Postgres/Mongo/Redis/SQLite/S3 under `memory/`/`planning/`/`step_persistence/`), durable-engine journals (Temporal/DBOS/Prefect, not chat storage), eval datasets (`test_cases.yaml`), and SQLite demo stores (`chat_app.py:1233-1306`).

## 3. The Agent (Core Abstraction)

Representation: `Agent` is a generic container (`Agent[DepsT, OutputDataT]`) holding instructions, function tools/toolsets, structured `output_type`, dependency-type constraint, default model, default `ModelSettings`, and `capabilities`. Execution state is `GraphAgentState`/`GraphAgentDeps` with an event-stream buffer shared by reference as `RunContext._event_stream_buffer` and cancellation via `RunCancellation` on `GraphAgentDeps.cancellation` (`agent_docs/pydantic-ai-slim.md:6`, `agent_docs/pydantic-ai-slim.md:30-34`, `agent_docs/pydantic-ai-slim.md:42-50`).

Named kinds/types with file:line:

- `Agent`, `AbstractAgent`, `WrapperAgent`, `AgentRun`, `AgentSpec`, `AgentRetries`, `EndStrategy` (`pydantic_ai_slim/pydantic_ai/__init__.py:4752`, `docs/api/agent.md:462`)
- `RunContext` carrying deps, usage, messages, retry info (`pydantic_ai_slim/pydantic_ai/tools.py:59830`)
- `Tool`, `ToolDefinition`, `DeferredToolRequests`/`DeferredToolResults`, `ToolApproved`/`ToolDenied` (`pydantic_ai_slim/pydantic_ai/tools.py:59830`)
- `AbstractToolset`, `FunctionToolset`, `CombinedToolset`, `ApprovalRequiredToolset`, `DeferredLoadingToolset`, `ExternalToolset`, `FilteredToolset`, `PrefixedToolset`, `PreparedToolset`, `RenamedToolset`, `WrapperToolset`; `AGENT_TOOLSET_ID = '<agent>'`, `OUTPUT_TOOLSET_ID = '<output>'` (`pydantic_ai_slim/pydantic_ai/toolsets/__init__.py:60152`, `pydantic_ai_slim/pydantic_ai/toolsets/abstract.py:60954`)
- `Capability`, `AbstractCapability`, `Hooks`, `Caching`, `Thinking`, `MCP`, `WebSearch`/`WebFetch`, `ImageGeneration`, `ProcessHistory` (`pydantic_ai_slim/pydantic_ai/capabilities/__init__.py:13682`)
- `ToolOutput` (default), `NativeOutput`, `PromptedOutput`, `TextOutput(parser_fn)`, `Choices`, `StructuredDict` (`pydantic_ai_slim/pydantic_ai/output.py:45013`)
- `Provider` (auth boundary: "providing an authenticated client to the API") (`pydantic_ai_slim/pydantic_ai/providers/__init__.py:47058`); `ToolDeferralMode = Literal['standalone','with_tool_search']`, `ToolAdditionMode = Literal['by_reference','with_definitions']` (`pydantic_ai_slim/pydantic_ai/profiles/__init__.py:45388`); `ThinkingEffort`, `ThinkingLevel`, `CacheRetention` (`pydantic_ai_slim/pydantic_ai/settings.py:59108`)
- Graph: `BaseNode.run(ctx)` abstract returning next node or `End[data]` with return hints enforced at runtime; `GraphBuilder`/`Graph`/`GraphRun`, `Step`/`StepNode`, `Decision`/`DecisionBranch`, `Join`/`JoinNode`, `StartNode`/`EndNode`/`Fork` (`pydantic_graph/pydantic_graph/basenode.py:33-52`, `pydantic_graph/pydantic_graph/__init__.py:12-67`)
- Evals: `Case`, `Dataset`, `Evaluator`, `EvaluationReport`, `ReportEvaluator`, `OnlineEvaluation` (`pydantic_evals/pydantic_evals/__init__.py:142-163`)

Key queries (tool-registration decision from `ARCHITECTURE.md`):

- Tool needs deps/usage/messages/retry info → `@agent.tool` (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/ARCHITECTURE.md:566`)
- Pure function, no context → `@agent.tool_plain` (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/ARCHITECTURE.md:566`)
- Shared/separate module → `Tool(fn)` via `tools=[...]` (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/ARCHITECTURE.md:566`)

Verbatim snippet:

```python
agent = Agent(
    'anthropic:claude-opus-4-6',
    name='capabilities_agent',
    capabilities=[Thinking(effort='high'), WebSearch()],
)
```
(`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/CAPABILITIES-AND-HOOKS.md:804`)

## 4. LLM / External Service Integration

Providers: OpenAI (`openai:`, `openai-chat:`, `openai-responses:`), Anthropic (`anthropic:`), Google/Gemini (`google:`), Bedrock (`bedrock:`, `bedrock-mantle:`), Azure (`azure:`, `azure-responses:`), plus Cohere, Groq, Mistral, xAI, HuggingFace, OpenRouter, Ollama, Cerebras, DeepSeek, MoonshotAI, Snowflake, Crusoe, Z.AI, GitHub Copilot, decision APIs (`openai-decisions:`, `system-one:`, `typesafe:`), and Gateway (`gateway/<provider>:`) (`docs/models/overview.md:35134`, `pydantic_ai_slim/pyproject.toml:68194`).

Required vs optional calls: no LLM call is required to import or construct agents, tools, graphs, or eval datasets; a call occurs on `run*()`/`iter()`, `model_request*()` in `direct.py`, `ImageGenerator.generate*()`, `Embedder` calls, `LLMJudge`/`GEval` scoring (default judge `openai:gpt-5.2`), and realtime session streaming. Deterministic span-based evaluators (`ToolCorrectness`, `TrajectoryOrder`, `MaxToolCalls`) read `ctx.span_tree` and make no LLM calls (`pydantic_evals/pydantic_evals/evaluators/agentic.py:1683-1717`, `pydantic_evals/pydantic_evals/evaluators/llm_as_a_judge.py:2200-2262`).

| Env var | Purpose |
|---|---|
| `OPENAI_API_KEY` | OpenAI auth (`clai/README.md:51-86`) |
| `ANTHROPIC_API_KEY` | Anthropic auth; verified via `https://api.anthropic.com/v1/models` (`.agents/skills/add-new-model/SKILL.md:39-46`) |
| `GOOGLE_API_KEY` / `GEMINI_API_KEY` | Google/Gemini auth; demo-gated via `env_var in os.environ` (`examples/pydantic_ai_examples/stream_markdown.py:5766-5788`) |
| `GROQ_API_KEY`, `XAI_API_KEY` | Groq / xAI auth (`.agents/skills/add-new-model/SKILL.md:39-46`) |
| `PYDANTIC_AI_GATEWAY_API_KEY` | Gateway one-key access with `gateway/` prefix (`docs/models/overview.md:35134`) |
| `AWS_REGION`, Bedrock/S3 bucket vars | Bedrock listing (`aws bedrock list-foundation-models`) and test-file buckets (`scripts/upload_test_files.py:1652-1672`) |
| `TWELVELABS_API_KEY`, `VIDEO_URL` | TwelveLabs video agent (`examples/pydantic_ai_examples/twelvelabs_video_agent.py:5948-5982`) |
| `SLACK_API_KEY` | Slack `chat.postMessage` (`examples/pydantic_ai_examples/slack_lead_qualifier/slack.py:5493-5511`) |
| `CAMERA_REALTIME_MODEL`, `CAMERA_REALTIME_VOICE`, `CAMERA_DRAW`, `CAMERA_WEB_SEARCH`, `WEBRTC_REALTIME_MODEL`, `WEBRTC_REALTIME_VOICE` | Realtime/camera model, voice, redraw, grounding selection (`examples/pydantic_ai_examples/realtime_camera/app.py:3989-4155`, `examples/pydantic_ai_examples/realtime_webrtc/app.py:4795-4965`) |
| `PYDANTIC_AI_MODEL` | Example model override (`examples/pydantic_ai_examples/pydantic_model.py:3514-3525`) |

## 5. The Agent Run Pipeline

1. `Agent.run()` — async run to completion (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/AGENTS-CORE.md:323`); `Agent.run_sync()` — sync wrapper via `loop.run_until_complete(self.run())` (`docs/agent.md:261`); `Agent.run_stream()` / `run_stream_sync()` — context managers yielding `StreamedRunResult` (`docs/agent.md:261`); `Agent.run_stream_events()` — yields `AgentStreamEvent`s ending with `AgentRunResultEvent` (`docs/agent.md:261`); `Agent.iter()` — returns `AgentRun`, async iterable over graph nodes (`docs/agent.md:261`).
2. `Agent.iter()` facade calls `_prepare_run()` resolving per-run inputs into `_PreparedAgentRun`, whose `open()` owns resource entry, capability lifecycle, recovery, cleanup (`agent_docs/pydantic-ai-slim.md:6`).
3. `UserPromptNode` / `ModelRequestNode` assemble prompts and dispatch through `AgentStream` via `_event_stream_buffer_getter` (`agent_docs/pydantic-ai-slim.md:36`); provider adapters in `models/` map normalized requests to wire formats and `providers/` supplies auth/clients/base URLs (`agent_docs/pydantic-ai-slim.md:11`, `agent_docs/pydantic-ai-slim.md:12`).
4. `CallToolsNode` wraps execution with `_with_event_stream_buffer` and interleaves via `_iter_completed_or_buffered` (`agent_docs/pydantic-ai-slim.md:36`); `Tool.prepare` / `PreparedToolset.prepare_func` await inline via `_utils.await_maybe` (`agent_docs/concurrency.md:36`); `FunctionToolset.call_tool` enforces exactly one timeout scope (per-tool else toolset/agent fallback) (`agent_docs/concurrency.md:25`); `ToolManager` adds no timeout (`agent_docs/concurrency.md:25`).
5. `RunContext._emit_event(event)` appends to `GraphAgentState.event_stream_buffer`; `RunContext.emit` / `AgentRun.emit` emit `CustomEvent`/`CapabilityEvent` subclasses (`agent_docs/pydantic-ai-slim.md:30-34`); `ModelRequestNode` delegates streaming to `AgentStream` (`agent_docs/pydantic-ai-slim.md:36`).
6. Output phase: `output.py` public API plus `_output.py` internal schemas/processors validate and coerce to `ToolOutput`/`NativeOutput`/`PromptedOutput`/`TextOutput`/`Choices` with retries (`retries={'output': N}`, `ToolOutput(max_retries=N)`) (`agent_docs/pydantic-ai-slim.md:9`, `docs/durable_execution/overview.md:6440` context for retry layers).
7. Finalization returns `_AgentRunResultData{output, messages, new_message_index, output_tool_name, usage, run_id, conversation_id}` (`pydantic_ai_slim/pydantic_ai/run.py:58836`); history accessors `all_messages()`/`all_messages_json()`, `new_messages()`/`new_messages_json()` expose persistence payload (`docs/message-history.md:31588`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `pydantic_ai_slim/pydantic_ai/agent/abstract.py` | 12799 ref | User-facing construction and run APIs; `iter()` facade |
| `pydantic_ai_slim/pydantic_ai/_agent_graph.py` | truncated | Loop orchestration: prompts, model requests, tools, retries |
| `pydantic_ai_slim/pydantic_ai/run.py` | 58836 ref | `AgentRun`/`AgentRunResult` envelope and result types |
| `pydantic_ai_slim/pydantic_ai/tools.py` | 59830 ref | `Tool`, `ToolDefinition`, `RunContext`, deferral/approval types |
| `pydantic_ai_slim/pydantic_ai/toolsets/__init__.py` | 60152 ref | `AbstractToolset`, `FunctionToolset`, `CombinedToolset`, wrappers |
| `pydantic_ai_slim/pydantic_ai/capabilities/__init__.py` | 13682 ref | Composable behavior: hooks, caching, MCP, web, thinking |
| `pydantic_ai_slim/pydantic_ai/models/` | multi-file | Normalized-to-wire adapters per provider |
| `pydantic_ai_slim/pydantic_ai/providers/__init__.py` | 47058 ref | Auth, clients, base URLs, HTTP lifecycle |
| `pydantic_ai_slim/pydantic_ai/profiles/__init__.py` | 45388 ref | Model-family capability flags and deferral modes |
| `pydantic_ai_slim/pydantic_ai/output.py` | 45013 ref | Public structured-output modes |
| `pydantic_ai_slim/pydantic_ai/direct.py` | 20939 ref | Thin `model_request*` calls without an agent |
| `pydantic_ai_slim/pydantic_ai/realtime/__init__.py` | 53858 ref | Speech-to-speech sessions reusing agent tools |
| `pydantic_ai_slim/pydantic_ai/durable_exec/` | multi-dir | Temporal/DBOS/Prefect adapters |
| `pydantic_graph/pydantic_graph/graph_builder.py` | 2327 (truncated) | `GraphBuilder`/`Graph`/`GraphRun` builder and runner |
| `pydantic_graph/pydantic_graph/basenode.py` | 33-73 ref | `BaseNode`, `End`, `Edge`, return-hint edge enforcement |
| `pydantic_evals/pydantic_evals/dataset.py` | 1146-1334 ref | `Case`/`Dataset` offline evaluation entry |
| `pydantic_evals/pydantic_evals/evaluators/evaluator.py` | 2403-2628 ref | `Evaluator` base and scalar/reason output types |
| `src/pydantic_ai_harness/pydantic_ai_harness/__init__.py` | 1-16 ref | Lazy capability re-exports avoiding optional deps |
| `src/pydantic_ai_harness/pydantic_ai_harness/coder/_capability.py` | 23-40 ref | `Coder` combined capability (files, shell, repo, sub-agents) |
| `src/pydantic_clai2/pydantic_clai2/_app.py` | 1-10 ref | Capability-aware streaming terminal shell |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `pydantic` | `>=2.12` | Validation core |
| `anyio` | `>=4.7.0` | Async runtime; cancellation delivery in streaming teardown |
| `pydantic-graph` | `=={{ version }}` | Workspace-linked graph engine for agent loop |
| `httpx2` | `>=2.7` | HTTP transport (httpx legacy only under `retries` extra) |
| `griffelib` | `>=2.0` | Docs/reference tooling dependency |
| `opentelemetry-api` | `>=1.28.0` | Tracing API; Logfire/OTel instrumentation |
| `typing-inspection` | `>=0.4.0` | Type introspection for tools/schemas |
| `genai-prices` | `>=0.1.9` | Model pricing data |
| `pydantic-ai-slim` | `=={{ version }}` | Core required by `pydantic-evals` |
| `pyyaml` | unpinned in chunk | YAML spec/dataset parsing |
| `rich` | unpinned in chunk | Eval/report console rendering |
| `logfire-api` | `>=3.14.1` (graph) | Observability API |
| `fastmcp-slim[client]` | `>=3.3.0,<5` (`mcp` extra) | Lightweight MCP client stack |
| `websockets` | `>=14.0` (`realtime` extra) | Speech-to-speech transports |
| `pydantic-monty` | `>=1.0.0,<2` (clai2) | Sandboxed Python for speculative execution |
| `python` | `>=3.11` | Minimum interpreter (all shippable packages) |

## 8. CLI / Usage Surface

Entry points: `clai:cli` → `_cli.cli_exit('clai')` (`clai/clai/__init__.py:1-12`); `python -m clai` → same (`clai/clai/__main__.py:1-7`); `uv run -m pydantic_ai_examples.<module>` and `--copy-to` copier (`examples/pydantic_ai_examples/__main__.py:51-113`); `pydantic-clai2` interactive shell (`src/pydantic_clai2/pydantic_clai2/_app.py:1-10`); gh-aw shim speaking Claude Code CLI contract (`--print --allowed-tools --permission-mode --output-format stream-json --mcp-config --prompt-file`) (`.github/scripts/pydantic_ai_gh_aw_shim/cli.py:3375`).

| Command | Behavior |
|---|---|
| `clai` (no args) | Interactive chat; `/exit`, `/markdown`, `/multiline`, `/cp` (`clai/README.md:81-86`) |
| `clai "prompt"` | One-shot mode (`clai/README.md:99-100`) |
| `clai -m <provider:model> -a <module:var\|spec.yml> [-t theme] [--no-stream] [--mcp-config f]` | Model/agent/theme/stream/MCP selection (`clai/README.md:91-115`) |
| `clai web [-m model] [--agent mod:var]` | Browser chat at `http://127.0.0.1:7932` (`clai/README.md:95-97`, `clai/README.md:129-143`) |
| `clai -l/--list-models`, `--version` | List models / print version (`clai/README.md:102-104`) |
| `uv run -m pydantic_ai_examples.<name>` | Run one example (`examples/pydantic_ai_examples/__main__.py:51-113`) |
| `pydantic_ai_examples --copy-to <dir>` | Byte-copy `*.*` examples; fails if dest exists (`examples/pydantic_ai_examples/__main__.py:73-113`) |
| `uvx --with pydantic-ai-harness clai -a pydantic_ai_harness.coder:coder_agent -m anthropic:claude-fable-5` | Try-before-code coder agent (`README.md:83-85`) |

| Env var | Effect |
|---|---|
| `OPENAI_API_KEY` (and provider equivalents) | Provider auth for CLI runs (`clai/README.md:51-86`) |
| `COLUMNS=150` | Normalizes `--help` width in README sync test (`clai/update_readme.py:9-30`) |
| `ALLOW_MODEL_REQUESTS=False` (test default) | Blocks live traffic unless `allow_model_requests` fixture used (`tests/conftest.py:84051`) |

| Config | Effect |
|---|---|
| `agent.yaml` (`model:`, `instructions:`, `capabilities:`) + `{{var}}` templates | `Agent.from_file('agent.yaml')` declarative construction (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/AGENTS-CORE.md:323`) |
| MCP JSON (`mcpServers` shape) via `--mcp-config` | MCP servers for CLI (`clai/README.md:113-114`) |
| `.agents/skills/*`, `.claude/skills/*` preserved paths | Distributable skills kept by `.gitignore` un-ignores (`.gitignore:29-53`) |

## 9. Extensibility Points

- New reusable behavior → subclass `AbstractCapability` in `pydantic_ai_slim/pydantic_ai/capabilities/` (config methods re-run at run setup when `for_run` returns replacement, plus `get_wrapper_toolset`) (`docs/capabilities/custom.md:2130`, `pydantic_ai_slim/pydantic_ai/capabilities/__init__.py:13682`).
- Lifecycle interception → `Hooks` stages (`before_run`/`after_run`/`wrap_run`/`on_run_error`, node/model-request/tool-validation-execution/output/event-stream) (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/CAPABILITIES-AND-HOOKS.md:804`).
- New tool collection → subclass `AbstractToolset` or compose `FunctionToolset`/`CombinedToolset`/`WrapperToolset`/`FilteredToolset`/`PrefixedToolset` in `pydantic_ai_slim/pydantic_ai/toolsets/__init__.py:60152`.
- First-party coding/memory capability → self-contained dir under `src/pydantic_ai_harness/pydantic_ai_harness/<capability>/` with tests under `tests/harness/<capability>/`, hand-maintained `README.md` + `docs/harness/<capability>.md` (`src/pydantic_ai_harness/AGENTS.md:167-172`).
- Provider API feature → reuse cross-provider abstraction first (`ToolDefinition.strict`, shared `ModelSettings`, `{provider}_*` settings, `ModelProfile` flags); provider specifics in `Provider.model_profile()` only (`pydantic_ai_slim/pydantic_ai/AGENTS.md:4699`, `.agents/skills/adding-a-provider-api-feature/SKILL.md:191-193`).
- New model id → update `KnownModelName`/`KnownImageGenerationModelName` literals, adapter, profile flags, tests; verify against live model-listing endpoint first (`.agents/skills/add-new-model/SKILL.md:35-48`).
- Custom control flow → `GraphBuilder` steps/decisions/joins or `BaseNode` subclasses; reducers via `ReducerFunction` (`pydantic_graph/pydantic_graph/__init__.py:12-67`, `pydantic_graph/pydantic_graph/join.py:102-146`).
- Custom scoring → subclass `Evaluator` implementing `evaluate(ctx)`; report-wide analytics via `ReportEvaluator` (`pydantic_evals/pydantic_evals/evaluators/evaluator.py:2571-2628`).
- New workspace/sandbox → implement `Workspace`/`SupportsCommands`/`SupportsFilesystem` protocols; report non-zero exits as results and raise `WorkspaceUnavailableError` for dead environments (`pydantic_ai_slim/pydantic_ai/workspaces/__init__.py:66994`, `pydantic_ai_slim/pydantic_ai/workspaces/protocol.py:67581`).
- Frontend protocol → adapter under `ui/` translating normalized messages/events (AG-UI via `AGUIAdapter.dispatch_request`, Vercel Data Stream) (`examples/pydantic_ai_examples/ag_ui/__init__.py:140-165`).

## 10. Limitations and Gotchas

- **Cache-prefix invariant fails the test on reordered history:** consecutive provider requests must extend the same serialized cache prefix; deliberately moving it requires `@pytest.mark.moves_cache_prefix(reason=...)` with non-empty reason (`tests/cassette_utils.py:1392`).
- **Deadlines cannot interrupt blocking sync work:** `anyio.to_thread.run_sync` shields its wait; only one owner per deadline (`FunctionToolset.call_tool` timeout else fallback; `ToolManager` adds none) (`agent_docs/concurrency.md:25`, `agent_docs/concurrency.md:26`).
- **Durable runs restrict model selection:** inside a workflow, run-time `model=` must be a string or a model registered in the durability capability's `models=`; wrapper `TemporalAgent`/`DBOSAgent`/`PrefectAgent` are deprecated in favor of `TemporalDurability` capability + `PydanticAIWorkflow` (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/ORCHESTRATION-AND-INTEGRATIONS.md:1466`).
- **Span-dependent evaluators go blind without tracing:** `ToolCorrectness`/`TrajectoryOrder` return `EvaluationReason(value=False)` with `No span tree available` when Logfire/instrumentation is not configured; agentic counts exclude deferred (`ApprovalRequired`/`CallDeferred`) calls and error attempts by default (`pydantic_evals/pydantic_evals/evaluators/agentic.py:1683-1717`).
- **Harness never picks a workspace:** a run without an attached workspace fails at start; `FileSystem.root_dir` bounds file tools but not `Shell` commands, and `Shell` denies `rm/rmdir/mkfs/dd/format/shutdown/reboot/halt/poweroff/init` by default (`src/pydantic_ai_harness/README.md:315-319`, `src/pydantic_ai_harness/pydantic_ai_harness/shell/_capability.py:20-31`).
- **VCR-first testing has recording cost:** public-API tests replay `tests/cassettes/**/*.yaml`; orphaned cassettes fail `scripts/check_cassettes.py:160`, live re-record needs provider keys and `--record-mode=rewrite`, and realtime WebSocket cassettes require per-provider replay harnesses (`tests/conftest.py:84051`, `scripts/check_cassettes.py:126-160`).

## 11. How It Compares to Alternatives

- **LangChain:** broader chain/tool integration catalog with looser typing; Pydantic AI centers Pydantic validation, `RunContext` typing, and provider-string swaps with `pydantic-graph` for explicit control flow. Migration skill `migrating-langchain-to-pydantic-ai` exists (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/SKILL.md:48` context).
- **OpenAI Agents SDK:** OpenAI-centric orchestration; Pydantic AI is provider-agnostic (`openai:`/`anthropic:`/`google:`/`bedrock:`/`gateway/`) with profiles separating model-family facts from loop code. Migration skill `migrating-openai-agents-sdk-to-pydantic-ai` exists.
- **Google ADK:** Google-ecosystem agent framework; Pydantic AI keeps provider facts in `providers/`/`profiles/`/adapters and runs the same agent on realtime, durable, and UI surfaces. Migration skill `migrating-google-adk-to-pydantic-ai` exists.
- **Vercel AI SDK:** TypeScript-first streaming/UI protocol; Pydantic AI is Python-native with a Vercel adapter (`VercelAIAdapter` over `run_stream_events()`) rather than a JS core. Migration skill `migrating-vercel-ai-sdk-and-eve-to-pydantic-ai` exists.

Positioning: Pydantic AI is the typed Python agent framework that keeps the agent loop, validation, and observability provider-independent while shipping graph, evals, harness capabilities, and multi-interface adapters in one versioned workspace.

## Appendix: Selected Code Snippets

1. Public entry re-exports (`pydantic_ai_slim/pydantic_ai/__init__.py:4752`, lines 56-88):

```python
from .agent import (
    Agent,
    AgentModelSettings,
    AgentRetries,
    AgentRunEvents,
    CallToolsNode,
    EndStrategy,
    InstrumentationSettings,
    ModelRequestNode,
    UserPromptNode,
    capture_run_messages,
)
from .tools import (
    AgentNativeTool,
    DeferredToolRequests,
    DeferredToolResults,
    RunContext,
    Tool,
    ToolApproved,
    ToolDenied,
    ToolDefinition,
)
```

2. Typed extraction agent with validated output (`README.md:101-126`, lines 94-119):

```python
from typing import Literal

from pydantic import BaseModel, Field

from pydantic_ai import Agent, RunContext


class Sentiment(BaseModel):
    label: Literal['positive', 'negative', 'neutral']
    score: float = Field(ge=-1, le=1)


agent = Agent('openai:gpt-6-sol', output_type=Sentiment)


@agent.tool
def recent_reviews(ctx: RunContext, product: str) -> list[str]:
    """Fetch recent review snippets for a product."""
    return ['The new release fixed everything I complained about!']


result = agent.run_sync('How are people feeling about the Extract app?')
print(result.output)
#> label='positive' score=0.9
```

3. Graph edge-by-return-hint node (`pydantic_graph/README.md:22-73`, lines 25-46):

```python
from pydantic_graph import BaseNode, End, GraphBuilder, GraphRunContext, StepContext

@dataclass
class DivisibleBy5(BaseNode[None, object, int]):
    foo: int
    async def run(self, ctx: GraphRunContext[None]) -> Increment | End[int]:
        if self.foo % 5 == 0:
            return End(self.foo)
        else:
            return Increment(self.foo)

g = GraphBuilder(input_type=int, output_type=int)

@g.step
async def start(ctx: StepContext[None, None, int]) -> DivisibleBy5:
    return DivisibleBy5(ctx.inputs)
```

4. Offline eval `Case`/`Dataset` signatures (`pydantic_evals/pydantic_evals/dataset.py:1183-1334`, lines 16-59):

```python
def __init__(
    self,  # Case
    *,
    name: str | None = None,
    inputs: InputsT,
    metadata: MetadataT | None = None,
    expected_output: OutputT | None = None,
    evaluators: tuple[Evaluator[InputsT, OutputT, MetadataT], ...]
    | list[Evaluator[InputsT, OutputT, MetadataT]] = (),
): ...

async def evaluate(
    self,
    task: Callable[[InputsT], Awaitable[OutputT]] | Callable[[InputsT], OutputT],
    *,
    name: str | None = None,
    max_concurrency: int | None = None,
    progress: bool = True,
    retry_task: RetryConfig | None = None,
    retry_evaluators: RetryConfig | None = None,
    task_name: str | None = None,
    metadata: dict[str, Any] | None = None,
    repeat: int = 1,
    lifecycle: (
        type[CaseLifecycle[InputsT, OutputT, MetadataT]]
        | Callable[[Case[InputsT, OutputT, MetadataT]], CaseLifecycle[InputsT, OutputT, MetadataT]]
        | None
    ) = None,
) -> EvaluationReport[InputsT, OutputT, MetadataT]: ...
```
