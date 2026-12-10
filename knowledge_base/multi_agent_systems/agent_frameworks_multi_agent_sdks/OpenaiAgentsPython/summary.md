# Technical Analysis: openai/openai-agents-python

**Repository:** https://github.com/openai/openai-agents-python
**Version analyzed:** 0.23.1
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

The repository provides a Python SDK for composing LLM calls into multi-turn, multi-agent workflows with tool execution, delegation, validation, persistence, and observability. The problem space is the gap between a single Responses/Chat Completions request and a production agent system: turn management, tool dispatch, handoff routing, approval pause/resume, conversation replay, guardrail enforcement, session storage, and tracing.

The repo addresses it with four run modes sharing one agent/tool model: text `Agent` + `Runner`, code-execution `SandboxAgent`, low-latency `RealtimeAgent` + `RealtimeRunner`, and speech `VoicePipeline` (README.md:74, README.md:95, README.md:126, README.md:160). Core building blocks are Agents, Sandbox agents, Realtime agents, Voice agents, agents-as-tools/handoffs, Tools, Guardrails, Human in the loop, Sessions, and Tracing (README.md:20-29).

The primary user is a Python application developer building assistants that call tools, delegate across specialist agents, and persist conversation and run state across turns and processes.

## 2. High-Level Architecture

```
User input (str | item list | RunState)
  │
  ▼
Agent (instructions, tools, handoffs, guardrails) ──► Runner / RealtimeRunner / VoicePipeline
  │                                                        │
  ▼                                                        ▼
ModelProvider ► Model (Responses / ChatCompletions / WS) ─► ModelResponse / stream events
  │                                                        │
  ▼                                                        ▼
Tool planning / execution (function, hosted, MCP, Codex) ─► Guardrails (input/tool/output)
  │                                                        │
  ▼                                                        ▼
Handoff router / Approval pause (RunState) ◄── Session persistence / Conversations API
  │
  ▼
RunResult (final_output, items, interruptions) + Tracing spans
```

Data-flow narrative:

1. Caller constructs an `Agent` (`name`, `instructions`) and invokes `Runner.run` / `run_sync` / `run_streamed`, optionally with `context`, `session`, `run_config`, or a serialized `RunState` for resume (docs/running_agents.md:3, docs/results.md:5).
2. The turn loop resolves dynamic instructions, enabled tools/handoffs, and model/settings per turn, then calls the resolved `Model.get_response()` / `stream_response()` via `ModelProvider.get_model()` (02-agents.md:67, 02-agents.md:323).
3. `process_model_response()` converts `ModelResponse.output` into public `RunItem`s and internal tool-run records, then plans tool work, checks approvals, runs input guardrails pre-side-effect and output guardrails pre-acceptance (02-agents.md:526, 02-agents.md:925).
4. Terminal conditions are evaluated as a four-state machine (`NextStepRunAgain`, `NextStepHandoff`, `NextStepFinalOutput`, `NextStepInterruption`); handoffs switch the current agent, approvals serialize `RunState` to JSON, guardrail trips raise tripwire exceptions (02-agents.md:627).
5. Completed turns persist via `prepare_input_with_session()` / per-turn saves (`session_step_items` kept distinct from request payload), update server-continuation trackers (`conversation_id` / `previous_response_id`), and emit tracing spans; `RunResult` exposes `final_output`, `to_input_list()`, `interruptions`, `to_state()` (02-agents.md:861, 02-agents.md:870, docs/results.md:5).

Persistent state lives in four places: caller-owned replay lists (`result.to_input_list()`), SDK `Session` backends (SQLite default, Redis/Mongo/SQLAlchemy/Dapr/encrypted variants), OpenAI-side continuation (`conversation_id`, `previous_response_id`), and serialized `RunState` JSON (`CURRENT_SCHEMA_VERSION` / `SUPPORTED_SCHEMA_VERSIONS`) for approval pause/resume (02-agents.md:124, 02-agents.md:682, docs/sessions/index.md:7).

## 3. The Agent

Representation: `Agent` / `AgentBase` are dataclasses whose field order is positional compatibility; `Agent.__post_init__()` validates names, tools, handoffs, hooks, model settings, output types, and tool-use behavior eagerly, while dynamic callbacks validate at invocation; `Agent.clone()` is shallow `dataclasses.replace()` with shared mutable fields unless replaced (02-agents.md:60).

Named kinds/types with file:line:

- `Agent` / `AgentBase` — text agent definition, `src/agents/agent.py:1`
- `SandboxAgent` — workspace-backed agent with `default_manifest`, `base_instructions`, capabilities — `src/agents/sandbox/__init__.py:1`, `docs/sandbox/guide.md:10`
- `RealtimeAgent` — server-side voice/multimodal agent, forbids per-agent `model`/`outputType`/`toolUseBehavior` — `src/agents/realtime/agent.py:28`
- `VoicePipeline` / `VoiceWorkflowBase` / `SingleAgentVoiceWorkflow` — STT→workflow→TTS pipeline — `src/agents/voice/pipeline.py:22`, `src/agents/voice/workflow.py:9`
- `FunctionTool` / `function_tool` (`@tool`) — local callable with `name`, `description`, `needs_approval`, `is_enabled` — `src/agents/tool.py:1`
- `Handoff` — typed delegation object with `input_type`, `input_filter`, `on_handoff` — `src/agents/handoffs/__init__.py:1`
- `InputGuardrail` / `OutputGuardrail` (`GuardrailFunctionOutput`) — `src/agents/guardrail.py:17`; `ToolInputGuardrail` / `ToolOutputGuardrail` — `src/agents/tool_guardrails.py:17`
- `RunContextWrapper` / `ToolContext` — shared app context + usage accumulator + call-scoped namespace/arguments — `docs/context.md:10`
- `ModelSettings` — per-agent `temperature`, `top_p`, `tool_choice` (`auto`/`required`/`none`/name) — `src/agents/model_settings.py:1`
- `Prompt` TypedDict (`id`, `version`, `variables`) — static Responses prompt reference — `src/agents/prompts.py:20`

Key queries (verbatim snippets):

```python
agent = Agent(name="Assistant", instructions="You are a helpful assistant")

result = Runner.run_sync(agent, "Write a haiku about recursion in programming.")
print(result.final_output)
```
From README.md:79-82. Related per-turn resolution rule: dynamic instructions resolve each model turn with current context plus public agent; callable `is_enabled` on tools/handoffs evaluates per run without caching; one resolved view drives exposure, collision checks, dispatch, and tracing (02-agents.md:67).

## 4. LLM / External Service Integration

Providers: `OpenAIResponsesModel` (recommended, HTTP) and `OpenAIResponsesWSModel` (websocket) on the Responses API; `OpenAIChatCompletionsModel` on Chat Completions; `OpenAIProvider` (`DEFAULT_MODEL = "gpt-4o"` legacy const) and prefix-routed `MultiProvider`; third-party adapters `LitellmModel`/`LitellmProvider` and `AnyLLMModel`/`AnyLLMProvider` in `src/agents/extensions/models/` (07-src.md:168). Unset-model default is `gpt-5.6-luna` with `reasoning.effort="none"`, `verbosity="low"` (docs/models/index.md:8). Realtime session config enumerates `gpt-realtime`, `gpt-realtime-2.1`, `gpt-4o-realtime-preview*`, `gpt-realtime-mini*` with audio formats `pcm16|g711_ulaw|g711_alaw` (07-src.md:199). Voice defaults are `DEFAULT_STT_MODEL = "gpt-transcribe"`, `DEFAULT_TTS_MODEL = "gpt-4o-mini-tts"` (07-src.md:212).

Required calls: every model turn requires one logical `Model.get_response()` (or `stream_response()`); hosted tools (`WebSearchTool`, `FileSearchTool`, `CodeInterpreterTool`, `ImageGenerationTool`, `HostedMCPTool`), server tracing export, Conversations/Responses compaction sessions, and STT/TTS calls require network access and a valid key. Optional calls: tracing export (can disable), session backends (local SQLite needs none), MCP servers, sandbox provider APIs (E2B/Modal/Daytona/Blaxel/Cloudflare/Runloop/Vercel), and `OpenAIResponsesCompactionSession` — all opt-in.

Env vars:

| Variable | Purpose |
|---|---|
| `OPENAI_API_KEY` (+ `OPENAI_API_KEY_SOURCE=service-account` for live integration profiles) | LLM + hosted-tool auth (README.md:68, 06-integration-tests.md:26) |
| `OPENAI_DEFAULT_MODEL` | Overrides unset-model default (docs/models/index.md:8) |
| `OPENAI_AGENT_HARNESS_ID` | Fallback for `set_default_openai_agent_registration` / harness (docs/config.md:15) |
| `OPENAI_AGENTS_DISABLE_TRACING=1` | Disables tracing (docs/tracing.md:5) |
| `OPENAI_AGENTS_DONT_LOG_MODEL_DATA` / `OPENAI_AGENTS_DONT_LOG_TOOL_DATA` | Gates model/tool payload logging, both default `True` (don't log) (07-src.md:71) |
| `OPENAI_AGENTS_TRACE_INCLUDE_SENSITIVE_DATA=0` | Gates span payload fields (docs/config.md:129) |
| `OPENAI_AGENTS_INTEGRATION_MODEL` / `OPENAI_AGENTS_INTEGRATION_REALTIME_MODEL` | Integration overrides, defaults `gpt-5.6` / `gpt-realtime-2.1` (06-integration-tests.md:27) |
| `OPENAI_AGENTS_INTEGRATION_ANY_LLM_MODELS`, `OPENAI_AGENTS_INTEGRATION_LITELLM_MODELS` | Adapter matrices (06-integration-tests.md:29) |
| `OPENAI_AGENTS_INTEGRATION_MCP_SERVER_URL` | Hosted MCP fixture, default `https://mcp.deepwiki.com/mcp` (06-integration-tests.md:30) |
| `OPENROUTER_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`/`GOOGLE_API_KEY` | External/direct provider credentials (06-integration-tests.md:31) |

## 5. The Runner Turn Loop

One turn equals one logical model invocation plus response processing; tool execution, handoffs, persistence, resume, and retries inside it do not consume turns (02-agents.md:610). Steps with files:

1. `Runner.run` / `run_sync` / `run_streamed` entry — validates `max_turns`, resolves `RunConfig`, attaches session/conversation tracker — `src/agents/run.py:1`.
2. Per-turn preparation (`turn_preparation.py`) — resolves dynamic instructions, enabled tools/handoffs, effective `ModelSettings` and output schema; `call_model_input_filter` runs on the prepared payload — `src/agents/run_internal/turn_preparation.py:1`, `src/agents/run_internal/oai_conversation.py:1`.
3. Model invocation (`run_loop.py` → `Model.get_response` / `stream_response`) with retry policy (`ModelRetryBackoffSettings`) and error mapping — `src/agents/run_internal/run_loop.py:1`, `src/agents/models/interface.py:30`, `src/agents/retry.py:14`, `src/agents/run_internal/model_retry.py:1`.
4. Output processing (`turn_resolution.py` → `process_model_response`) — `ModelResponse.output` → `ProcessedResponse` (public `RunItem` + internal records); three views maintained: `new_step_items`, `session_step_items`, `generated_items` — `src/agents/run_internal/turn_resolution.py:1`, `src/agents/items.py:1`, `src/agents/run_internal/items.py:1`.
5. Guardrail evaluation (`guardrails.py`) — starting-agent input guardrails on initial input only; tool input guardrails pre-side-effect; tool output guardrails post-execution; output guardrails after a candidate final output exists — `src/agents/run_internal/guardrails.py:1`, `src/agents/guardrail.py:17`, `src/agents/tool_guardrails.py:17`.
6. Tool planning and execution (`tool_planning.py` → `tool_execution.py` / `tool_caller.py` / `tool_actions.py`) — dedupe by invocation identity, canonical lookup-key validation, bounded `max_function_tool_concurrency`, approval check, `asyncio.to_thread()` for sync handlers, hooks/spans per invocation — `src/agents/run_internal/tool_planning.py:1`, `src/agents/run_internal/tool_execution.py:1`, `src/agents/_tool_identity.py:14`.
7. Handoff/step resolution (`run_steps.py` → `SingleStepResult.next_step`) — `NextStepRunAgain` / `NextStepHandoff` / `NextStepFinalOutput` / `NextStepInterruption`; `default_handoff_history_mapper` and optional `nest_handoff_history` shape history — `src/agents/run_internal/run_steps.py:1`, `src/agents/handoffs/__init__.py:1`.
8. Persistence and streaming (`session_persistence.py` → `streaming.py`) — per-turn save of post-conversion/post-filter items, tracker delta acknowledgment, `stream_events()` as cleanup boundary with streaming/non-streaming parity — `src/agents/run_internal/session_persistence.py:1`, `src/agents/stream_events.py:7`, `src/agents/run_internal/streaming.py:1`.
9. Result construction (`result.py` / `run_state.py`) — `RunResult` / `RunResultStreaming` with `final_output`, `new_items`, `last_agent`, `interruptions`, `to_state()` / `to_json()` / `to_input_list()` — `src/agents/result.py:1`, `src/agents/run_state.py:1`.

Sandbox, realtime, and voice reuse this loop with owned boundaries: outer `Runner` owns turns/approvals/tracing while the sandbox session owns environment/workspace/processes (02-agents.md:751); realtime adds listener/connection/guardrail/tool-task lifecycle with idempotent `close()` (02-agents.md:403); voice owns STT→workflow→TTS production with `StreamedAudioResult.stream()` as the completion boundary (02-agents.md:1135).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `src/agents/run.py` | 2828 | `Runner` entry points, `RunConfig` wiring, top-level run API |
| `src/agents/run_internal/run_loop.py` | 2952 | Turn orchestration: tool execution, approvals, turn processing |
| `src/agents/run_internal/turn_resolution.py` | 3866 | Turn resolution and `SingleStepResult` state machine |
| `src/agents/run_internal/tool_execution.py` | 2814 | Tool planning, approval, concurrency, invocation |
| `src/agents/tool.py` | 3016 | `FunctionTool`, hosted tools, shell/computer, approval metadata |
| `src/agents/mcp/server.py` | 2699 | MCP server implementations (stdio/SSE/streamable-HTTP) |
| `src/agents/result.py` | 1325 | `RunResult` / `RunResultStreaming`, interruptions, resume handles |
| `src/agents/agent.py` | 1171 | `Agent` / `AgentBase` definition, cloning, agent-as-tool wiring |
| `src/agents/items.py` | 1035 | `RunItem` types, `ItemHelpers`, `ModelResponse` normalization |
| `src/agents/realtime/session.py` | 2167 | Realtime session lifecycle, listeners, event iteration |
| `src/agents/realtime/openai_realtime.py` | 2192 | Realtime engine, WebSocket transport, tool/handoff handling |
| `src/agents/run_internal/session_persistence.py` | 2034 | Session input prep, per-turn saves, retry rewind, compaction |
| `src/agents/memory/sqlite_session.py` | — | Default `SQLiteSession` backend, per-file locks |
| `src/agents/tracing/__init__.py` | — | `trace`, span factories, provider/processor configuration |
| `src/agents/sandbox/__init__.py` | — | `SandboxAgent`, `Manifest`, snapshots, exec results, errors |
| `src/agents/models/interface.py` | — | `Model` / `ModelProvider` / `ModelTracing` ABC boundary |

Line counts from 07-src.md headers; `—` where the wiki cites only the module header without a count.

## 7. Dependencies

Required first (exact constraint strings as stated in the wiki):

| Package | Version constraint | Purpose |
|---|---|---|
| `python` | `>=3.10` | Minimum interpreter (README.md:37, `pyrightconfig.json:2-6`) |
| `openai-agents` | (package itself; version `0.23.1` in `.release-please-manifest.json:2`) | SDK distribution |
| `mcp` | `>=1.19.0,<3` | MCP client v1/v2 compat (docs/mcp.md:20) |
| `numpy` + `websockets` | hard requirements via `openai-agents[voice]` | Voice audio framing and transport (`src/agents/voice/imports.py:1`) |
| `testcontainers` | `==4.12.0` | Integration containers harness (`TESTCONTAINERS_REQUIREMENT`) (03-github.md:1397) |

Optional extras (install flags as stated):

| Package | Version constraint | Purpose |
|---|---|---|
| `openai-agents[voice]` | extra flag `pip install 'openai-agents[voice]'` | Voice pipeline support (README.md:49) |
| `openai-agents[redis]` | extra flag `pip install 'openai-agents[redis]'` | Redis session support (README.md:49) |
| `openai-agents[docker]` | extra flag `openai-agents[docker]` | `DockerSandboxClient` on Windows (README.md:97) |
| `openai-agents[viz]` | extra flag `pip install "openai-agents[viz]"` | Graphviz `draw_graph` visualization (docs/visualization.md:5) |
| `litellm` / `any-llm` adapters | run via `EXAMPLES_UV_EXTRAS="litellm any-llm sqlalchemy redis blaxel modal runloop temporal"` | Non-OpenAI model routing (03-github.md:1201, 05-examples.md:236) |
| `sounddevice` | (companion install for mic/speaker) | Voice I/O devices (docs/voice/quickstart.md:5) |

The wiki does not reproduce the full `pyproject.toml`/`uv.lock` pin list; authoritative constraints live in those manifests, not in the component pages.

## 8. CLI / Usage Surface

No standalone CLI binary; entry points are library calls, Make targets, and example scripts.

Entry points:

| Entry | Command | Purpose |
|---|---|---|
| Text run | `Runner.run(agent, input)` / `Runner.run_sync(agent, input)` / `Runner.run_streamed(agent, input)` + `result.stream_events()` | Standard agent loop; returns `RunResult` / `RunResultStreaming` (docs/running_agents.md:3, docs/streaming.md:3) |
| Sandbox run | `Runner.run_sync(agent, prompt, run_config=RunConfig(sandbox=SandboxRunConfig(client=UnixLocalSandboxClient())))` | Workspace-backed execution (README.md:100) |
| Realtime run | `RealtimeRunner(starting_agent=agent)` → `await runner.run()` → `async with session: await session.send_message(...)` | WebSocket voice/multimodal (README.md:129) |
| Voice run | `VoicePipeline(workflow=SingleAgentVoiceWorkflow(agent))` → `await pipeline.run(AudioInput(buffer=...))` → `result.stream()` | STT→agent→TTS (README.md:163) |
| REPL | `run_demo_loop(agent)` | stdin/stdout demo loop, exits on `quit`/`exit`/`Ctrl-D` (docs/repl.md:5) |
| Examples runner | `make examples-run` / `EXAMPLES_ARGS="--filter basic"` / `make examples-run-background` / `examples-status` / `examples-stop` / `examples-logs` / `examples-tail` | Auto-mode corpus execution with per-example logs under `.tmp/examples-start-logs/` (examples/README.md:3) |
| Tests | `make tests` / `make tests-review` / `make snapshots-fix` / `make typecheck` / `make coverage` / `make sync` + `make build-docs` | Verification, snapshot, and docs builds (08-tests.md:19, 02-agents.md:1187) |
| Integration | `make integration-tests-*` via `.github/scripts/run_integration_tests.py --profile <name>` | Packaged-wheel validation across local-only and live profiles (06-integration-tests.md:22) |
| Release | Release Please PR + `Approve local release review <SHA>` + `verify_release.py` | Version, tag, contract freeze, PyPI publish (03-github.md:209) |

Env-var and config tables:

| Env var | Default | Effect |
|---|---|---|
| `OPENAI_API_KEY` | unset (required) | Model + hosted-tool auth (README.md:68) |
| `EXAMPLES_INTERACTIVE_MODE=auto` | unset | Bypass prompts via `is_auto_mode()` / `input_with_fallback` (examples/auto_mode.py:10) |
| `APPLY_PATCH_AUTO_APPROVE=1` / `AUTO_APPROVE_MCP=1` | unset | Auto-approve patch/MCP in example runs (03-github.md:1242) |
| `OPENAI_AGENTS_TEST_IN_CODEX_SANDBOX=1` | unset | Skips only `requires_native_macos_sandbox` on Codex macOS (02-agents.md:1221) |

| Config object | Key fields | Effect |
|---|---|---|
| `RunConfig` | `model`, `model_settings`, `tracing_disabled`, `tool_error_formatter`, `handoff_input_filter`, `sandbox`, `nest_handoff_history` | Run-wide overrides (07-src.md:105) |
| `ModelSettings` | `temperature`, `top_p`, `tool_choice`, `reasoning`, `verbosity` | Per-agent model options (docs/agents.md:28) |
| `SessionSettings` / `resolve_session_limit` | `limit` | Per-session history window (07-src.md:186) |
| `VoicePipelineConfig` | `tracing_disabled`, `trace_include_sensitive_data`, `trace_include_sensitive_audio_data`, `workflow_name`, `group_id`, `trace_metadata` | Voice tracing control (docs/voice/pipeline.md:3) |
| `RealtimeModelTracingConfig` | `workflow_name`, `group_id`, `metadata` (+ `"auto"`) | Server-side realtime trace correlation (02-agents.md:479) |

## 9. Extensibility Points

- New tool: subclass or decorate with `@function_tool` / `@tool` in `src/agents/tool.py:1`; control schema via `FuncSchema` in `src/agents/function_schema.py:18` and strict conversion in `src/agents/strict_schema.py:18`; set `needs_approval` / `is_enabled` per call.
- New model provider: implement `Model` (`get_response` / `stream_response`) and `ModelProvider.get_model()` in `src/agents/models/interface.py:30`; add adapter under `src/agents/extensions/models/`; validate feature support at the adapter, never in the core loop.
- New session backend: implement the `Session` protocol (`get_items` / `add_items` / `pop_item` / `clear_session`) in `src/agents/memory/session.py:1`; see `src/agents/memory/sqlite_session.py:20` and `src/agents/extensions/memory/` for Redis/Mongo/SQLAlchemy/Dapr/encrypted patterns.
- New guardrail: use `input_guardrail` / `output_guardrail` decorators returning `GuardrailFunctionOutput` in `src/agents/guardrail.py:17`; per-tool checks via `ToolInputGuardrail` / `ToolOutputGuardrail` in `src/agents/tool_guardrails.py:17`.
- Handoff customization: construct `Handoff` with `tool_name_override`, `input_type`, `input_filter`, `on_handoff`, `is_enabled` in `src/agents/handoffs/__init__.py:1`; history shaping via `default_handoff_history_mapper` / `nest_handoff_history`.
- Lifecycle hooks: extend `AgentHooks` / `RunHooks` (`on_agent_start/end`, `on_llm_start/end`, `on_tool_start/end`, `on_handoff`) in `src/agents/lifecycle.py:10`.
- MCP server: extend `MCPServer` in `src/agents/mcp/server.py:1`; manage connections via `MCPServerManager` in `src/agents/mcp/manager.py:13`.
- Voice workflow: subclass `VoiceWorkflowBase.run(transcription) -> AsyncIterator[str]` in `src/agents/voice/workflow.py:9`; configure STT/TTS via `OpenAIVoiceModelProvider` in `src/agents/voice/models/openai_model_provider.py:20`.
- Sandbox backend/capability: implement `BaseSandboxSession` exec/pty/archive/snapshot lifecycle and register provider clients under `src/agents/extensions/sandbox/__init__.py:1`; add capabilities via `src/agents/sandbox/__init__.py:1`.
- Tracing/export: implement `TracingProcessor` / `TracingExporter` and register via `set_trace_processors` / `set_trace_provider` in `src/agents/tracing/__init__.py:1`.
- Testing doubles: reuse `ScriptedModel` (`src/agents/testing/model.py`), `ScriptedRealtimeModel`, `ScriptedSTTModel` / `ScriptedTTSModel`, `scripted_sandbox_session()` instead of custom fakes (docs/testing.md:8).

## 10. Limitations and Gotchas

- **Sessions and server continuation are mutually exclusive.** Combining a `Session` with `conversation_id`, `previous_response_id`, or `auto_previous_response_id` in one run is rejected by `validate_session_conversation_settings()`; compaction mode must also match the actual state owner (02-agents.md:136, docs/sessions/index.md:7).
- **`Agent.clone()` is shallow.** Mutable fields and tool/handoff/hook/provider objects stay shared unless replaced; `clone(model=...)` recomputes implicit defaults only when settings still equal the old model's defaults (02-agents.md:60).
- **Streaming is only equivalent when consumed to exhaustion.** `stream_events()` is the cleanup boundary; failing to consume or explicitly close leaks listeners/tasks, and output guardrails must still be awaited identically to non-streaming (02-agents.md:640).
- **Tool identity has seven layers; display name is not dispatch identity.** Public name, namespace, qualified/dispatch name, lookup key (`bare`/`namespaced`/`deferred_top_level`), approval keys, trace name, and provider call ID are distinct; helpers in `src/agents/_tool_identity.py:14` must be used, and call IDs are strings that must never be coerced (02-agents.md:996).
- **Unix-local sandbox is not isolation.** `UnixLocalSandboxClient` runs host processes with only `sandbox-exec` filesystem limits on macOS and no confinement on Linux; untrusted commands require Docker or hosted backends (examples/sandbox/README.md:5, docs/sandbox/clients.md:6).
- **Filesystem paths in sandbox code must stay POSIX.** Never `str(Path(...))`; use `PurePath.as_posix()` / `workspace_paths.py` helpers, with manifest destinations workspace-relative to prevent escape (02-agents.md:751).
- **No broad truthiness checks on model outputs.** Empty/falsey/structured/image/file/custom outputs are valid unless the specific contract rejects them; `reasoning_item_id_policy="omit"` and orphan-call pruning have narrow, explicit semantics (02-agents.md:561).
- **Tracing and logging can leak secrets if misconfigured.** `RunState` never persists secrets by default, `DONT_LOG_*` flags default to redaction, and mount/provider credentials must never enter shell commands, logs, or model errors; raw persistence and sensitive-data flags are opt-in (02-agents.md:718, 07-src.md:71).

## 11. How It Compares to Alternatives

- **LangChain / LangGraph:** graph/state-machine orchestration with a large integration catalog; openai-agents-python instead fixes a small primitive set (Agent, handoff, guardrail, session, trace) with a single `Runner` turn loop and per-turn dynamic resolution rather than explicit graph nodes.
- **LlamaIndex (Workflows):** retrieval-centric workflows over indexed data; openai-agents-python centers on Responses/Chat Completions model calls with tool dispatch, server-side conversation chaining, and realtime/voice/sandbox runtimes.
- **AutoGen / Semantic Kernel:** multi-agent conversation and enterprise pipeline frameworks with heavier role/planner abstractions; openai-agents-python keeps delegation to two mechanisms (agents-as-tools vs handoffs) plus typed `Handoff` filters and approval pause/resume.
- **OpenAI Responses API (direct use):** raw request/response control where the caller owns loop, dispatch, and state; the SDK is appropriate when the runtime should manage turns, tool execution, guardrails, handoffs, or sessions, and direct API use when the caller wants to own those itself (docs/index.md:34).

Positioning: a provider-agnostic but OpenAI-optimized runtime for text, sandbox, realtime, and voice agents that standardizes the turn loop, identity/approval, persistence, and tracing contracts while leaving model, session-backend, MCP, and sandbox-provider choices pluggable.

## Appendix: Selected Code Snippets

1. Minimal text agent (`README.md:77-82`):

```python
from agents import Agent, Runner

agent = Agent(name="Assistant", instructions="You are a helpful assistant")

result = Runner.run_sync(agent, "Write a haiku about recursion in programming.")
print(result.final_output)
```

2. Sandbox agent with manifest (`README.md:100-119`):

```python
from agents import Runner
from agents.run import RunConfig
from agents.sandbox import Manifest, SandboxAgent, SandboxRunConfig
from agents.sandbox.entries import GitRepo
from agents.sandbox.sandboxes import UnixLocalSandboxClient

agent = SandboxAgent(
    name="Workspace Assistant",
    instructions="Inspect the sandbox workspace before answering.",
    default_manifest=Manifest(
        entries={"repo": GitRepo(repo="openai/openai-agents-python", ref="main")}
    ),
)

result = Runner.run_sync(
    agent,
    "Inspect the repo README and summarize what this project does.",
    run_config=RunConfig(sandbox=SandboxRunConfig(client=UnixLocalSandboxClient())),
)
print(result.final_output)
```

3. Auto-mode harness (`examples/auto_mode.py:10-33`):

```python
def is_auto_mode() -> bool:
    """Return True when examples should bypass interactive prompts."""
    return os.environ.get("EXAMPLES_INTERACTIVE_MODE", "").lower() == "auto"


def input_with_fallback(prompt: str, fallback: str) -> str:
    """Return the fallback text in auto mode, otherwise defer to input()."""
    if is_auto_mode():
        print(f"[auto-input] {prompt.strip()} -> {fallback}")
        return fallback
    return input(prompt)


def confirm_with_fallback(prompt: str, default: bool = True) -> bool:
    """Return default in auto mode; otherwise ask the user."""
```

4. Voice pipeline definition (`src/agents/voice/pipeline.py:22`):

```python
class VoicePipeline:
    """An opinionated voice agent pipeline. It works in three steps:
    1. Transcribe audio input into text.
    2. Run the provided `workflow`, which produces a sequence of text responses.
    3. Convert the text responses into streaming audio output.
```
