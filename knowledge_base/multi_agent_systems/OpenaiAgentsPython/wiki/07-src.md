> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# src
**In one sentence:** `src` holds the entire `agents` SDK runtime — agent definition, the `Runner` turn loop, tools, models, sessions, guardrails, handoffs, MCP, realtime, voice, tracing, and sandbox execution.
## Key points
- The package surface in `src/agents/__init__.py` re-exports the whole SDK (`Agent`, `Runner`, `RunConfig`, tools, guardrails, tracing, sessions) and owns global defaults via `set_default_openai_key/client/api/responses_transport/agent_registration/harness` plus `enable_verbose_stdout_logging()` (`src/agents/__init__.py:280`, `src/agents/__init__.py:347`).
- Global OpenAI defaults are fanned out by `src/agents/_config.py`, which maps `set_default_openai_api("chat_completions"|"responses")` onto `set_use_responses_by_default` and validates the responses transport against `{"http", "websocket"}` (`src/agents/_config.py:13`, `src/agents/_config.py:27`, `src/agents/_config.py:34`).
- Agent runs are driven by `Runner` in `src/agents/run.py` (2828 lines) with run-wide options in `src/agents/run_config.py`, per-run state in `src/agents/run_state.py`, results in `src/agents/result.py`, and the turn orchestration internals isolated under `src/agents/run_internal/` (e.g. `run_loop.py`, `turn_resolution.py`, `tool_execution.py`) (`src/agents/run.py:1`, `src/agents/run_internal/run_loop.py:1`).
- Tools are defined in `src/agents/tool.py` (3016 lines: `FunctionTool`, `function_tool`, hosted tools such as `ComputerTool`, `ShellTool`, `WebSearchTool`, `FileSearchTool`, `HostedMCPTool`) with schemas built by `src/agents/function_schema.py` (`FuncSchema`), strict-schema enforcement in `src/agents/strict_schema.py`, and collision-free identity keys (`bare`/`namespaced`/`deferred_top_level`) in `src/agents/_tool_identity.py` (`src/agents/tool.py:1`, `src/agents/function_schema.py:18`, `src/agents/_tool_identity.py:14`).
- Model access goes through the `Model`/`ModelProvider`/`ModelTracing` ABC in `src/agents/models/interface.py`, implemented by `OpenAIResponsesModel`, `OpenAIChatCompletionsModel`, `OpenAIProvider`/`MultiProvider`, with retry/backoff policy in `src/agents/retry.py` (`src/agents/models/interface.py:30`, `src/agents/models/openai_provider.py:1`, `src/agents/retry.py:14`).
- Conversation persistence is the `Session`/`SessionABC` hierarchy in `src/agents/memory/session.py`, with `SQLiteSession`, `OpenAIConversationsSession`, `OpenAIResponsesCompactionSession`, and `SessionSettings` limits; hosted backends (Redis, MongoDB, SQLAlchemy, Dapr, encrypted/advanced-SQLite) live in `src/agents/extensions/memory/` (`src/agents/memory/session.py:1`, `src/agents/memory/sqlite_session.py:20`, `src/agents/memory/openai_conversations_session.py:1`).
- Safety and control flow use `InputGuardrail`/`OutputGuardrail` (`src/agents/guardrail.py`), `ToolInputGuardrail`/`ToolOutputGuardrail` (`src/agents/tool_guardrails.py`), typed `Handoff` objects (`src/agents/handoffs/__init__.py`), and `AgentHooks`/`RunHooks` lifecycle callbacks (`src/agents/lifecycle.py`) (`src/agents/guardrail.py:17`, `src/agents/tool_guardrails.py:17`, `src/agents/lifecycle.py:10`).
- Beyond text runs, the runtime ships three further subsystems fully inside `src`: realtime voice agents (`src/agents/realtime/`; `RealtimeAgent`, `RealtimeSession`), the STT→workflow→TTS voice pipeline (`src/agents/voice/`; `VoicePipeline`, `VoiceWorkflowBase`), and code-execution sandboxes (`src/agents/sandbox/` plus provider clients in `src/agents/extensions/sandbox/`), all observed via the tracing API (`src/agents/tracing/`) (`src/agents/realtime/agent.py:28`, `src/agents/voice/pipeline.py:22`, `src/agents/sandbox/__init__.py:1`, `src/agents/tracing/__init__.py:1`).
---
## Package surface and global config
The package root re-exports every major subsystem and is the only supported configuration entry point (`src/agents/__init__.py:1`):

```python
from . import _config, sandbox
from .agent import (
    Agent,
    AgentBase,
    ...
)
from .run import (
    ...
    Runner,
    ...
)
```

`SQLiteSession` is deliberately lazy to avoid importing sqlite at package load (`src/agents/__init__.py:270`):

```python
def __getattr__(name: str) -> Any:
    if name == "SQLiteSession":
        from .memory.sqlite_session import SQLiteSession
```

Global defaults (verbatim signatures, `src/agents/__init__.py:280`):

```python
def set_default_openai_key(key: str, use_for_tracing: bool = True) -> None:
def set_default_openai_client(client: AsyncOpenAI, use_for_tracing: bool = True) -> None:
def set_default_openai_api(api: Literal["chat_completions", "responses"]) -> None:
def set_default_openai_responses_transport(transport: Literal["http", "websocket"]) -> None:
def set_default_openai_agent_registration(
    config: OpenAIAgentRegistrationConfig | dict[str, Any] | None,
) -> None:
def set_default_openai_harness(harness_id: str | None) -> None:
```

| Setter | Effect | Grounded in |
|---|---|---|
| `set_default_openai_key(key, use_for_tracing=True)` | Sets LLM key; optionally also the tracing export key | `src/agents/_config.py:13` |
| `set_default_openai_client(client, use_for_tracing=True)` | Sets shared `AsyncOpenAI`; optionally reuses its key for tracing | `src/agents/_config.py:20` |
| `set_default_openai_api("chat_completions"\|"responses")` | Flips `set_use_responses_by_default(False\|True)` | `src/agents/_config.py:27` |
| `set_default_openai_responses_transport("http"\|"websocket")` | Validates against `{"http", "websocket"}`, raises `ValueError` otherwise | `src/agents/_config.py:34` |
| `set_default_openai_agent_registration(config)` / `set_default_openai_harness(id)` | Sets or clears the agent-harness registration (env fallback `OPENAI_AGENT_HARNESS_ID`) | `src/agents/_config.py:42` |

Logging/privacy flags (`src/agents/_debug.py:1`):

```python
def _debug_flag_enabled(flag: str, default: bool = False) -> bool:
    flag_value = os.getenv(flag)
    if flag_value is None:
        return default
    else:
        return flag_value == "1" or flag_value.lower() == "true"
```

| Constant | Env flag | Default | Grounded in |
|---|---|---|---|
| `DONT_LOG_MODEL_DATA` | `OPENAI_AGENTS_DONT_LOG_MODEL_DATA` | `True` (don't log) | `src/agents/_debug.py:12` |
| `DONT_LOG_TOOL_DATA` | `OPENAI_AGENTS_DONT_LOG_TOOL_DATA` | `True` (don't log) | `src/agents/_debug.py:16` |

Other surface helpers: `enable_verbose_stdout_logging()` attaches a `StreamHandler` to the `"openai.agents"` logger (`src/agents/__init__.py:347`); `run_demo_loop(agent, *, stream=True, context=None, max_turns=DEFAULT_MAX_TURNS)` runs a stdin/stdout REPL preserving `input_items` across turns (`src/agents/repl.py:17`); `__version__` comes from `importlib.metadata.version("openai-agents")` with `"0.23.1"` source-checkout fallback (`src/agents/version.py:1`).

## Agents, schemas, and prompts
`src/agents/agent.py` (1171 lines, excerpt truncated in chunk) defines `Agent`/`AgentBase`, `ToolsToFinalOutputResult`/`ToolsToFinalOutputFunction`, agent-as-tool wiring (`agent_tool_state.py`, `agent_tool_input.py`), and MCP/handoff integration via `MCPUtil`, `ModelSettings`, and `ensure_strict_json_schema` (`src/agents/agent.py:1`). The user-visible identity survives execution rewrites through `set_public_agent`/`get_public_agent` (`src/agents/_public_agent.py:14`).

`FuncSchema` captures a Python function's tool schema (`src/agents/function_schema.py:18`):

```python
@dataclass
class FuncSchema:
    """
    Captures the schema for a python function, in preparation for sending it to an LLM as a tool.
    """
```

Strict-schema conversion caps expansion at `_MAX_SCHEMA_NODES = 100_000` and `_MAX_SCHEMA_DEPTH = 100` to bound hostile `$ref` fan-out from third-party (e.g. MCP) schemas (`src/agents/strict_schema.py:18`). Structured outputs go through `AgentOutputSchema`/`AgentOutputSchemaBase` (`src/agents/agent_output.py`); static prompt config is the `Prompt` TypedDict with `id`, optional `version`, and `variables`, plus dynamic generation via `GenerateDynamicPromptData`/`DynamicPromptFunction` (`src/agents/prompts.py:20`):

```python
class Prompt(TypedDict):
    """Prompt configuration to use for interacting with an OpenAI model."""

    id: str
    version: NotRequired[str]
    variables: NotRequired[dict[str, ResponsesPromptVariables]]
```

`ModelSettings` is the per-agent model-options dataclass with coercion helpers `_coerce_model_settings` / `_declared_model_settings_type` (`src/agents/model_settings.py:1`, cited via `src/agents/agent.py:40` import).

## Runner, run pipeline, and results
`src/agents/run.py` (2828 lines, excerpt truncated) exposes `Runner` plus `RunConfig`, `ToolErrorFormatter`, `ToolExecutionConfig`, and `ReasoningItemIdPolicy`; `src/agents/run_config.py` (656 lines, truncated) carries `RunConfig`, hooks, session settings, model settings, tracing config, and sandbox run configs (`src/agents/run.py:1`, `src/agents/run_config.py:1`). `src/agents/result.py` (1325 lines, truncated) defines `RunResult`/`RunResultStreaming` (`src/agents/result.py:1`).

Internal execution lives under `src/agents/run_internal/` (module docstring, `src/agents/run_internal/__init__.py:1`):

```
Internal helpers shared by the agent run pipeline. Public-facing APIs (e.g., RunConfig,
RunOptions) belong at the top-level; only execution-time utilities that are not part of the
surface area should live under run_internal.
```

| Internal module | Job | Grounded in |
|---|---|---|
| `run_loop.py` (2952 lines) | Turn orchestration: tool execution, approvals, turn processing | `src/agents/run_internal/run_loop.py:1` |
| `turn_resolution.py` (3866 lines) | Turn resolution | `src/agents/run_internal/turn_resolution.py` (header) |
| `tool_execution.py` (2814 lines) / `tool_planning.py` / `tool_actions.py` / `tool_caller.py` | Tool planning, calling, and execution | headers in chunk |
| `guardrails.py` / `blocked_output.py` / `error_handlers.py` / `model_retry.py` | Guardrail runs, blocked-output handling, error mapping, model retries | headers in chunk |
| `session_persistence.py` (2034 lines) / `oai_conversation.py` / `items.py` | Session persistence, conversation shaping, item normalization | headers in chunk |
| `streaming.py` / `run_steps.py` / `turn_preparation.py` / `approvals.py` | Streaming plumbing, step/turn prep, approvals | headers in chunk |

Streaming events (`src/agents/stream_events.py:7`):

```python
@dataclass
class RawResponsesStreamEvent:
    data: TResponseStreamEvent
    type: Literal["raw_response_event"] = "raw_response_event"
```

`RunItemStreamEvent` wraps `RunItem`s with names including `message_output_created`, `handoff_requested`, `handoff_occured` (sic, kept for compatibility), `tool_called`, `tool_output`, `reasoning_item_created` (`src/agents/stream_events.py:22`). Run items themselves (`MessageOutputItem`, `ToolCallItem`, `ToolCallOutputItem`, `HandoffCallItem`, `MCPApprovalRequestItem`, …) and `ItemHelpers`/`ModelResponse` live in `src/agents/items.py` (1035 lines, truncated) (`src/agents/items.py:1`). Retry/backoff policy is `ModelRetryBackoffSettings` (`initial_delay`, `max_delay`, `multiplier`, `jitter`) plus `RetryPolicy`/`RetryPolicyContext` in `src/agents/retry.py` (`src/agents/retry.py:14`).

## Guardrails, handoffs, lifecycle
Guardrail primitives (`src/agents/guardrail.py:17`):

```python
@dataclass
class GuardrailFunctionOutput:
    output_info: Any
    tripwire_triggered: bool
```

with `InputGuardrail`/`OutputGuardrail` decorators (`input_guardrail`, `output_guardrail`) and `InputGuardrailResult`/`OutputGuardrailResult`; per-tool equivalents (`ToolInputGuardrail`, `ToolOutputGuardrail`, `ToolGuardrailFunctionOutput`) live in `src/agents/tool_guardrails.py` (`src/agents/tool_guardrails.py:17`). Handoffs are typed `Handoff` objects with history mapping/filtering (`default_handoff_history_mapper`, `nest_handoff_history`, conversation-history wrappers) in `src/agents/handoffs/` (`src/agents/handoffs/__init__.py:1`). Lifecycle hooks (`RunHooksBase`/`AgentHooksBase`, i.e. `RunHooks`/`AgentHooks`) fire `on_llm_start`, `on_llm_end`, `on_agent_start`, … over `RunContextWrapper`/`AgentHookContext` (`src/agents/lifecycle.py:10`). Errors are the `AgentsException` hierarchy (`MaxTurnsExceeded`, `ModelBehaviorError`, guardrail tripwires, `UserError`, …) with data-redaction helpers in `src/agents/exceptions.py` (573 lines, truncated) (`src/agents/exceptions.py:1`).

## Tools and tool identity
`src/agents/tool.py` (3016 lines, truncated) defines `FunctionTool`/`function_tool`, `Tool`, `ToolCaller`, hosted tools (`ComputerTool`, `ShellTool`/`LocalShellTool`, `WebSearchTool`, `FileSearchTool`, `CodeInterpreterTool`, `ImageGenerationTool`, `ApplyPatchTool`, `HostedMCPTool`, `ToolSearchTool`, …), shell environments/container policies, and `resolve_computer`/`dispose_resolved_computers` (`src/agents/tool.py:1`). Per-invocation preparation and conservative approval inspection live in `src/agents/_function_tool_arguments.py` (`PreparedFunctionArguments`, `FunctionToolApproval.check_invocation`, data-only schema validation that never executes user validation code) (`src/agents/_function_tool_arguments.py:1`). Stable lookup keys are tuples (`src/agents/_tool_identity.py:14`):

```python
BareFunctionToolLookupKey = tuple[Literal["bare"], str]
NamespacedFunctionToolLookupKey = tuple[Literal["namespaced"], str, str]
DeferredTopLevelFunctionToolLookupKey = tuple[Literal["deferred_top_level"], str]
```

with `tool_qualified_name` returning `namespace.name` and MCP display metadata (`MCPToolMetadata` with `description`/`title`, title preferred over `annotations.title`) resolved in `src/agents/_mcp_tool_metadata.py` (`src/agents/_tool_identity.py:70`, `src/agents/_mcp_tool_metadata.py:9`). Host computer control is the `Computer`/`AsyncComputer` ABC with `Environment = Literal["mac", "windows", "ubuntu", "browser"]` and `Button = Literal["left", "right", "wheel", "back", "forward"]` (`src/agents/computer.py:1`). Patch editing uses `ApplyPatchOperation` (`type: create_file|update_file|delete_file`, `path`, `diff`, `move_to`) with V4A diff application in `src/agents/apply_diff.py` (`src/agents/editor.py:13`, `src/agents/apply_diff.py:1`).

## Models
The model ABC (`src/agents/models/interface.py:30`):

```python
class ModelTracing(enum.Enum):
    DISABLED = 0
    ENABLED = 1
    ENABLED_WITHOUT_DATA = 2
```

| Implementation | Backend | Grounded in |
|---|---|---|
| `OpenAIResponsesModel` / `OpenAIResponsesWSModel` | Responses API over HTTP / websocket | `src/agents/models/openai_responses.py` (header) |
| `OpenAIChatCompletionsModel` | Chat Completions API | `src/agents/models/openai_chatcompletions.py` (header) |
| `OpenAIProvider` (`DEFAULT_MODEL = "gpt-4o"` legacy const, shared `httpx2` client) | Provider resolving models, registration, transport | `src/agents/models/openai_provider.py:22` |
| `MultiProvider` | Prefix-routed multi-provider | `src/agents/models/multi_provider.py` (header) |
| `LitellmModel`/`LitellmProvider`, `AnyLLMModel`/`AnyLLMProvider` | Third-party-model extensions | `src/agents/extensions/models/` (headers) |

Converters/streaming helpers: `chatcmpl_converter.py`, `chatcmpl_stream_handler.py`, `default_models.py`, `_openai_shared.py`, `_openai_retry.py`, `_retry_runtime.py`, `openai_agent_registration.py` (`OPENAI_AGENT_HARNESS_ID` fallback). `ResponsesWebSocketSession` pins runs to a shared websocket-capable provider (`provider: OpenAIProvider`, `run_config: RunConfig`) (`src/agents/responses_websocket_session.py:20`).

## Sessions and memory
`Session`/`SessionABC` with `_await_mutation` (mutation future shielded from caller cancellation) (`src/agents/memory/session.py:1`):

```python
async def _await_mutation(awaitable: Awaitable[_T]) -> _T:
    """Wait for a mutation outcome despite repeated caller cancellation."""
```

| Session | Storage | Grounded in |
|---|---|---|
| `SQLiteSession(session_id, db_path=":memory:", sessions_table="agent_sessions", messages_table="agent_messages", session_settings=None)` | SQLite, in-memory by default, per-file locks | `src/agents/memory/sqlite_session.py:20` |
| `OpenAIConversationsSession(conversation_id=None, openai_client=None, session_settings=None)` | OpenAI Conversations API (`conversations.create(items=[])`) | `src/agents/memory/openai_conversations_session.py:14` |
| `OpenAIResponsesCompactionSession` (+ `Aware` variant, `DEFAULT_COMPACTION_THRESHOLD = 10`) | Responses compaction over prior items | `src/agents/memory/openai_responses_compaction_session.py:30` |
| `SessionSettings` / `resolve_session_limit` | Per-session `limit` resolution | `src/agents/memory/session_settings.py:18` |

Extension backends (all excerpts truncated in chunk): `advanced_sqlite_session.py`, `async_sqlite_session.py`, `redis_session.py`, `mongodb_session.py`, `sqlalchemy_session.py`, `dapr_session.py`, `encrypt_session.py` (`src/agents/extensions/memory/` headers).

## MCP
`MCPServer` implementations (stdio, SSE, streamable-HTTP) in `src/agents/mcp/server.py` (2699 lines, truncated); lifecycle/timeout management in `src/agents/mcp/manager.py` (688 lines, truncated, validates positive-finite timeout seconds); v1/v2 (`httpx` vs `httpx2`) compatibility in `src/agents/mcp/_compat.py` (`MCP_V2 = MCP_MAJOR_VERSION >= 2`) (`src/agents/mcp/server.py:1`, `src/agents/mcp/manager.py:13`, `src/agents/mcp/_compat.py:17`).

## Realtime
> Realtime agents are in beta (`src/agents/realtime/README.md:1`). `RealtimeAgent` forbids `model`/`modelSettings`/`outputType`/`toolUseBehavior` per-agent (one shared session model) and pins `voice` once the session has spoken (`src/agents/realtime/agent.py:28`). Session config enumerates realtime model names (`gpt-realtime`, `gpt-realtime-2.1`, `gpt-4o-realtime-preview*`, `gpt-realtime-mini*`, …) and audio formats `pcm16|g711_ulaw|g711_alaw` (`src/agents/realtime/config.py:20`). Engine: `openai_realtime.py` (2192 lines) + `session.py` (2167 lines), events in `events.py`/`model_events.py`, handoffs via `realtime_handoff`, fakes in `testing.py` (all truncated except `agent.py`/`config.py` heads).

## Voice
Three-step opinionated pipeline (`src/agents/voice/pipeline.py:22`):

```python
class VoicePipeline:
    """An opinionated voice agent pipeline. It works in three steps:
    1. Transcribe audio input into text.
    2. Run the provided `workflow`, which produces a sequence of text responses.
    3. Convert the text responses into streaming audio output.
```

`VoiceWorkflowBase.run(transcription: str) -> AsyncIterator[str]` with `SingleAgentVoiceWorkflow` for the simple case (`src/agents/voice/workflow.py:9`); STT/TTS ABCs plus `DEFAULT_TTS_INSTRUCTIONS`/`DEFAULT_TTS_BUFFER_SIZE = 120` (`src/agents/voice/model.py:1`); `OpenAIVoiceModelProvider` with `DEFAULT_STT_MODEL = "gpt-transcribe"`, `DEFAULT_TTS_MODEL = "gpt-4o-mini-tts"` and a shared `httpx2` client (`src/agents/voice/models/openai_model_provider.py:20`); `StreamedAudioResult` streams events/audio with base64 joining (`src/agents/voice/result.py:30`); `numpy`+`websockets` are hard requirements via `openai-agents[voice]` (`src/agents/voice/imports.py:1`).

## Tracing, usage, logging
`src/agents/tracing/__init__.py` re-exports `trace`, span constructors (`agent_span`, `function_span`, `generation_span`, `guardrail_span`, `handoff_span`, `response_span`, `speech_span`, `transcription_span`, …), `TracingProcessor`, and `set_trace_provider/processors/disabled/export_api_key` (`src/agents/tracing/__init__.py:1`). `SpanError` is a TypedDict with `message` and `data` (`src/agents/tracing/spans.py:14`); `TracingConfig` in `tracing/config.py`; `ModelTracing` gates data inclusion (`src/agents/models/interface.py:30`). `Usage` normalizes raw usage payloads detached from the wire object (`src/agents/usage.py:15`); `logger.py` plus `DONT_LOG_*` flags gate model/tool data logging (`src/agents/_debug.py:12`).

## Sandbox
`src/agents/sandbox/__init__.py` re-exports `Capability`, `Dir`/`LocalFile`, `Manifest`, `SandboxAgent`, snapshots, `ExecResult`, and error types (`ErrorCode`, `ExecTimeoutError`, …) (`src/agents/sandbox/__init__.py:1`). The subsystem spans manifest/entries/mounts (local + Azure/GCS/S3/R2/Box providers), `BaseSandboxSession` exec/pty/archive/snapshot lifecycle, Docker/Unix-local backends, memory consolidation prompts, and `SandboxPathGrant` workspace scoping. Provider clients (E2B, Modal, Daytona, Blaxel, Cloudflare, Runloop, Vercel) live in `src/agents/extensions/sandbox/` with optional-dependency guards (`_HAS_E2B`, `_HAS_MODAL`, `_HAS_DAYTONA`, …) (`src/agents/extensions/sandbox/__init__.py:1`).

## Extensions, testing, utils
- `extensions/experimental/codex/`: `Codex`/`CodexOptions`/`codex_tool`/`CodexToolOptions`, thread/turn options, events/items/payloads, subprocess stream-limit validation (`codex_subprocess_stream_limit_bytes` must be an integer in range) (`src/agents/extensions/experimental/codex/__init__.py:1`).
- `extensions/experimental/hosted_multi_agent/model.py` (974 lines, truncated): hosted multi-agent model.
- `extensions/tool_output_trimmer.py`: `call_model_input_filter` sliding window over `recent_turns` trimming older tool outputs above `max_output_chars` (optional `trimmable_tools`, `preview_chars`) (`src/agents/extensions/tool_output_trimmer.py:1`).
- `extensions/visualization.py`, `extensions/handoff_filters.py`, `extensions/handoff_prompt.py`: graph viz and handoff helpers (headers only).
- `testing/model.py` (1233 lines) and `testing/sandbox.py` (631 lines): fake models/sandbox harnesses (truncated).
- `util/`: `_asyncio_tasks` (`gather_with_cancel`, `run_producer_consumer`), `_json`, `_transforms`, `_types` (`MaybeAwaitable`), `_error_tracing`, `_pretty_print`, `_approvals`, `_tool_errors`, `_coro`, `_custom_data` (headers/imports only).
- Config coercion at public boundaries: `coerce_dataclass_config` / `coerce_pydantic_config` reject unknown settings with `TypeError("Unknown {parameter_name} settings: …")` (`src/agents/_config_coercion.py:45`, `src/agents/_config_coercion.py:69`); legacy-`httpx` compat in `src/agents/_httpx_compat.py`.

## Chunk truncation note
The chunk file truncates excerpts for 104 of the 321 source files; claims above for those files rest only on their visible heads/imports. Truncated: `__init__.py`, `_run_state_agent_identity.py`, `_tool_identity.py`, `agent.py`, `apply_diff.py`, `exceptions.py`, `function_schema.py`, `handoffs/__init__.py`, `handoffs/history.py`, `items.py`, `model_settings.py`, `models/chatcmpl_converter.py`, `models/chatcmpl_stream_handler.py`, `models/multi_provider.py`, `models/openai_chatcompletions.py`, `models/openai_provider.py`, `models/openai_responses.py`, `mcp/manager.py`, `mcp/server.py`, `mcp/util.py`, `memory/openai_responses_compaction_session.py`, `memory/sqlite_session.py`, `realtime/openai_realtime.py`, `realtime/session.py`, `realtime/testing.py`, `result.py`, `retry.py`, `run.py`, `run_config.py`, `run_context.py`, `run_internal/agent_runner_helpers.py`, `run_internal/blocked_output.py`, `run_internal/items.py`, `run_internal/model_retry.py`, `run_internal/oai_conversation.py`, `run_internal/run_loop.py`, `run_internal/session_persistence.py`, `run_internal/tool_actions.py`, `run_internal/tool_execution.py`, `run_internal/tool_planning.py`, `run_internal/turn_resolution.py`, `sandbox/_mount_security.py`, `sandbox/apply_patch.py`, `sandbox/capabilities/skills.py`, `sandbox/capabilities/tools/apply_patch_tool.py`, `sandbox/capabilities/tools/shell_tool.py`, `sandbox/entries/artifacts.py`, `sandbox/entries/mounts/base.py`, `sandbox/entries/mounts/patterns.py`, `sandbox/errors.py`, `sandbox/instructions/prompt.md`, `sandbox/manifest.py`, `sandbox/memory/manager.py`, `sandbox/memory/prompts/memory_consolidation_prompt.md`, `sandbox/memory/prompts/rollout_extraction_prompt.md`, `sandbox/runtime.py`, `sandbox/runtime_session_manager.py`, `sandbox/sandboxes/_docker_removal_worker.py`, `sandbox/sandboxes/_unix_local_file_ops.py`, `sandbox/sandboxes/docker.py`, `sandbox/sandboxes/docker_removal.py`, `sandbox/sandboxes/unix_local.py`, `sandbox/session/archive_extraction.py`, `sandbox/session/base_sandbox_session.py`, `sandbox/session/sandbox_session.py`, `sandbox/session/sandbox_session_state.py`, `sandbox/session/sinks.py`, `sandbox/util/tar_utils.py`, `sandbox/workspace_paths.py`, `strict_schema.py`, `testing/model.py`, `testing/sandbox.py`, `tool.py`, `tracing/create.py`, `tracing/processors.py`, `tracing/provider.py`, `tracing/spans.py`, `tracing/traces.py`, `usage.py`, `voice/models/openai_stt.py`, `voice/result.py`, `voice/testing.py`, `extensions/experimental/codex/codex_tool.py`, `extensions/experimental/hosted_multi_agent/model.py`, `extensions/memory/advanced_sqlite_session.py`, `extensions/memory/async_sqlite_session.py`, `extensions/memory/dapr_session.py`, `extensions/memory/encrypt_session.py`, `extensions/memory/mongodb_session.py`, `extensions/memory/redis_session.py`, `extensions/memory/sqlalchemy_session.py`, `extensions/models/any_llm_model.py`, `extensions/models/litellm_model.py`, `extensions/sandbox/blaxel/mounts.py`, `extensions/sandbox/blaxel/sandbox.py`, `extensions/sandbox/cloudflare/sandbox.py`, `extensions/sandbox/daytona/sandbox.py`, `extensions/sandbox/e2b/sandbox.py`, `extensions/sandbox/modal/sandbox.py`, `extensions/sandbox/runloop/sandbox.py`, `extensions/sandbox/vercel/mounts.py`, `extensions/sandbox/vercel/sandbox.py`, `extensions/tool_output_trimmer.py`, `extensions/visualization.py` (all under `src/agents/`).

**Covers:** `src/agents/` — `__init__.py`, `_config.py`, `_config_coercion.py`, `_debug.py`, `_function_tool_arguments.py`, `_httpx_compat.py`, `_mcp_tool_metadata.py`, `_public_agent.py`, `_run_state_agent_identity.py`, `_tool_identity.py`, `_tool_invocation.py`, `agent.py`, `agent_output.py`, `agent_tool_input.py`, `agent_tool_state.py`, `apply_diff.py`, `computer.py`, `decorators.py`, `editor.py`, `exceptions.py`, `function_schema.py`, `guardrail.py`, `handoffs/`, `items.py`, `lifecycle.py`, `logger.py`, `mcp/`, `memory/`, `model_settings.py`, `models/`, `prompts.py`, `realtime/`, `repl.py`, `responses_websocket_session.py`, `result.py`, `retry.py`, `run.py`, `run_config.py`, `run_context.py`, `run_error_handlers.py`, `run_internal/`, `run_state.py`, `sandbox/`, `stream_events.py`, `strict_schema.py`, `testing/`, `tool.py`, `tool_context.py`, `tool_guardrails.py`, `tracing/`, `usage.py`, `util/`, `version.py`, `voice/`, `extensions/`
