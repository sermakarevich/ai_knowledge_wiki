[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# pydantic_ai_slim
**In one sentence:** `pydantic-ai-slim` is the core Pydantic AI agent framework package with minimal required dependencies (`pydantic_ai_slim/README.md:43`).
## Key points
- The package is named `pydantic-ai-slim`, requires Python `>=3.11`, and ships only the `pydantic_ai` wheel package (`pydantic_ai_slim/pyproject.toml:68194`).
- The public entry point `pydantic_ai/__init__.py` re-exports `Agent`, `RunContext`, `Tool`, `DeferredToolRequests`/`DeferredToolResults`, output types, toolsets, models, embeddings, and image generation (`pydantic_ai_slim/pydantic_ai/__init__.py:4752`).
- Agent execution is built on `agent/abstract.py` plus `_agent_graph.py`, `run.py` (`AgentRun`, `AgentRunResult`), `result.py`, and `_run_context.py` (`RunContext`) (`pydantic_ai_slim/pydantic_ai/agent/abstract.py:12799`, `pydantic_ai_slim/pydantic_ai/run.py:58836`).
- Tool calling is split between `tools.py` (`Tool`, `ToolDefinition`, `RunContext`, deferred approval types) and the `toolsets/` package (`AbstractToolset`, `FunctionToolset`, `CombinedToolset`, wrappers) (`pydantic_ai_slim/pydantic_ai/tools.py:59830`, `pydantic_ai_slim/pydantic_ai/toolsets/__init__.py:60152`).
- Reusable behavior is composed through `capabilities/` (`Capability`, `AbstractCapability`, `Hooks`, `MCP`, `Thinking`, `Caching`, `WebSearch`/`WebFetch`, `ImageGeneration`, `ProcessHistory`) (`pydantic_ai_slim/pydantic_ai/capabilities/__init__.py:13682`).
- Model access is layered as `models/` adapters + `providers/` authenticated clients + `profiles/` capability flags (`ModelProfile`, `ToolDeferralMode`, `ToolAdditionMode`) (`pydantic_ai_slim/pydantic_ai/providers/__init__.py:47058`, `pydantic_ai_slim/pydantic_ai/profiles/__init__.py:45388`).
- The chunk also carries sibling surfaces: `embeddings/`, `images/`, `realtime/`, `durable_exec/` (Temporal/DBOS/Prefect), `workspaces/`, `ui/` (AG-UI/Vercel), `native_tools/`, `common_tools/`, `mcp.py`, and `direct.py` thin model wrappers (`pydantic_ai_slim/pydantic_ai/embeddings/__init__.py:29716`, `pydantic_ai_slim/pydantic_ai/images/__init__.py:33253`, `pydantic_ai_slim/pydantic_ai/realtime/__init__.py:53858`, `pydantic_ai_slim/pydantic_ai/workspaces/__init__.py:66994`, `pydantic_ai_slim/pydantic_ai/direct.py:20939`).
---
## Package identity and distribution
Distribution metadata lives in `pydantic_ai_slim/pyproject.toml:68194` and `pydantic_ai_slim/README.md:32`:

```
Pydantic AI core logic with minimal required dependencies.
```

```toml
[project]
name = "pydantic-ai-slim"
description = "AI Agent Framework, the Pydantic way, slim package"
requires-python = ">=3.11"
```

```toml
[tool.hatch.build.targets.wheel]
packages = ["pydantic_ai"]
```

Core runtime dependencies pinned in the same file (`pydantic_ai_slim/pyproject.toml:68194`):

| Dependency | Note in chunk |
|---|---|
| `anyio>=4.7.0` | required for cancellation delivery in streaming teardown |
| `pydantic>=2.12` | validation core |
| `pydantic-graph=={{ version }}` | workspace-linked graph engine |
| `httpx2>=2.7`, `griffelib>=2.0`, `opentelemetry-api>=1.28.0`, `typing-inspection>=0.4.0`, `genai-prices>=0.1.9` | HTTP, docs, OTel, pricing |

Optional extras are feature-grouped in the same file (`pydantic_ai_slim/pyproject.toml:68194`):

| Extra | Pulls in |
|---|---|
| `logfire`, `openai`, `google`, `anthropic`, `bedrock`, `cohere`, `groq`, `mistral`, `xai`, `huggingface`, `openrouter` | observability + per-provider SDKs |
| `mcp = ["fastmcp-slim[client]>=3.3.0,<5"]` | lightweight MCP client stack |
| `realtime = ["websockets>=14.0"]`, `openai-realtime`, `google-realtime`, `xai-realtime` | speech-to-speech transports |
| `cli`, `ui`, `ag-ui`, `web`, `evals`, `temporal`, `dbos`, `prefect`, `spec`, `retries` | CLI, web adapters, evals, durable engines, YAML specs |

License is MIT, copyright Pydantic Services Inc. 2024 to present (`pydantic_ai_slim/LICENSE:6`).

## Public entry point (`pydantic_ai/__init__.py`)
`pydantic_ai_slim/pydantic_ai/__init__.py:4752` re-exports the framework surface:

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
    ToolDefinition,
    ToolDenied,
)
from .output import (
    BoolCriteria,
    Choice,
    Choices,
    NativeOutput,
    PromptedOutput,
    StructuredDict,
    TextOutput,
    ToolOutput,
)
```

It also re-exports `Embedder`/`EmbeddingModel`/`EmbeddingResult`, `ImageGenerator`/`ImageGenerationModel`/`ImageGenerationResult`, `ModelRequestContext`, native tools (`WebSearchTool`, `CodeExecutionTool`, `FileSearchTool`, `MemoryTool`, `MCPServerTool`, `AdvisorTool`), toolsets, `RequestUsage`/`RunUsage`/`UsageLimits`, and the full exception taxonomy (`ModelRetry`, `ToolFailed`, `ApprovalRequired`, `RunCancelled`, `UnexpectedModelBehavior`, `UsageLimitExceeded`) (`pydantic_ai_slim/pydantic_ai/__init__.py:4752`, `pydantic_ai_slim/pydantic_ai/exceptions.py:32268`).

## Agent core (`agent/`, `_agent_graph.py`, `run.py`, `_run_context.py`)
`pydantic_ai_slim/pydantic_ai/agent/abstract.py:12799` imports the run machinery (`_agent_graph`, `models`, `result`, `tool_manager`, `usage`, `CancellationToken`, `Conversation`, `ModelSettings`, `TemplateStr`).

`pydantic_ai_slim/pydantic_ai/run.py:58836` defines the result envelope:

```python
@with_config(ConfigDict(title='AgentRunResult'))
class _AgentRunResultData(TypedDict, Generic[OutputDataT]):
    output: NotRequired[OutputDataT]
    messages: list[_messages.ModelMessage]
    new_message_index: NotRequired[int]
    output_tool_name: NotRequired[str | None]
    usage: NotRequired[_usage.RunUsage]
    run_id: NotRequired[str]
    conversation_id: NotRequired[str]
```

Declarative agents load from YAML/JSON specs via `Agent.from_file('agent.yaml')` with `model:`, `instructions:`, and `capabilities:` keys, plus `{{user_name}}` template strings (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/AGENTS-CORE.md:323`).

Run-method selection from the same reference (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/AGENTS-CORE.md:323`):

| Method | Use |
|---|---|
| `run()` | async runs to completion |
| `run_sync()` | sync scripts/notebooks |
| `run_stream()` / `run_stream_sync()` | streaming final text |
| `run_stream_events()` | typed event stream directly |
| `iter()` | step-by-step control of the agent loop |
| `event_stream_handler=` | progress updates without consuming the stream manually |

`agent/spec.py` (`AgentSpec`) and `agent/wrapper.py` (`WrapperAgent`, 502 lines) plus `_spec.py`/`_template.py` back the spec/template path (`pydantic_ai_slim/pydantic_ai/agent/spec.py:13077`, `pydantic_ai_slim/pydantic_ai/agent/wrapper.py:13359`).

## Tools (`tools.py`) and toolsets (`toolsets/`)
`pydantic_ai_slim/pydantic_ai/tools.py:59830` exports:

```python
__all__ = (
    'AgentDepsT',
    'RunContext',
    'Tool',
    'ToolDefinition',
    'DeferredToolRequests',
    'DeferredToolResults',
    'ToolApproved',
    'ToolDenied',
)
```

Tool-registration choice from `ARCHITECTURE.md` (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/ARCHITECTURE.md:566`):

| Scenario | Decorator |
|---|---|
| Tool needs deps/usage/messages/retry info | `@agent.tool` |
| Pure function, no context | `@agent.tool_plain` |
| Shared/Separate module | `Tool(fn)` via `tools=[...]` |

`pydantic_ai_slim/pydantic_ai/toolsets/__init__.py:60152` defines:

```python
AgentToolset = Union[AbstractToolset[AgentDepsT], ToolsetFunc[AgentDepsT]]
```

and exports `AbstractToolset`, `FunctionToolset`, `CombinedToolset`, `ApprovalRequiredToolset`, `DeferredLoadingToolset`, `ExternalToolset`, `FilteredToolset`, `PrefixedToolset`, `PreparedToolset`, `RenamedToolset`, `SetMetadataToolset`, `WrapperToolset` (`pydantic_ai_slim/pydantic_ai/toolsets/__init__.py:60152`). Reserved ids are `AGENT_TOOLSET_ID = '<agent>'` and `OUTPUT_TOOLSET_ID = '<output>'` (`pydantic_ai_slim/pydantic_ai/toolsets/abstract.py:60954`).

## Capabilities and hooks (`capabilities/`)
`pydantic_ai_slim/pydantic_ai/capabilities/__init__.py:13682` re-exports `Capability`, `AbstractCapability`, `Hooks`, `Caching`, `RaiseContentFilterError`, `ImageGeneration`, `MCP`, `NativeTool`, `PrepareTools`, `ProcessHistory`, `ToolSearch`, and related helpers.

Built-in capability matrix from `ARCHITECTURE.md` (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/ARCHITECTURE.md:566`):

| Capability | YAML-spec usable |
|---|---|
| `Thinking`, `WebSearch`, `WebFetch`, `ImageGeneration`, `MCP`, `LocalWorkspace`, `PrefixTools`, `NativeTool` | Yes |
| `Hooks`, `PrepareTools`, `ProcessHistory`, `Toolset` | No |

Key verbatim patterns (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/CAPABILITIES-AND-HOOKS.md:804`):

```python
agent = Agent(
    'anthropic:claude-opus-4-6',
    name='capabilities_agent',
    capabilities=[Thinking(effort='high'), WebSearch()],
)
```

```python
agent = Agent('anthropic:claude-opus-5-5', name='cached_agent', capabilities=[Caching()])
```

Thinking effort values are `True`, `False`, `'minimal'`, `'low'`, `'medium'`, `'high'`, `'xhigh'`; cache retention tiers are `'5m'`, `'30m'`, `'1h'` (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/CAPABILITIES-AND-HOOKS.md:804`, `pydantic_ai_slim/pydantic_ai/settings.py:59108`).

Hook stages named in the chunk are run-level (`before_run`, `after_run`, `wrap_run`, `on_run_error`), node-level, model-request, tool-validation/execution, output-validation/processing, and event-stream hooks (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/CAPABILITIES-AND-HOOKS.md:804`).

## Output modes (`output.py`, `_output.py`)
`pydantic_ai_slim/pydantic_ai/output.py:45013` exports `ToolOutput`, `NativeOutput`, `PromptedOutput`, `TextOutput`, `StructuredDict`, `Choice`, `Choices`, `BoolCriteria`:

| Scenario | Mode (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/ARCHITECTURE.md:566`) |
|---|---|
| Max provider compatibility + streaming | `ToolOutput` (default) |
| Provider-native JSON enforcement | `NativeOutput` (OpenAI/Anthropic/Google; limited streaming) |
| No tools/JSON mode | `PromptedOutput` fallback |
| Non-JSON text (markdown/YAML) | `TextOutput(parser_fn)` |
| Runtime pick-one set | `Choices({key: description})` |

## Models, providers, profiles (`models/`, `providers/`, `profiles/`, `settings.py`)
`pydantic_ai_slim/pydantic_ai/providers/__init__.py:47058` defines the auth boundary:

```python
class Provider(ABC, Generic[InterfaceClient]):
    """Abstract class for a provider. ... providing an authenticated client to the API."""
```

Model strings use `"provider:model-name"` form, e.g. `openai:gpt-5.2`, `anthropic:claude-sonnet-4-6`, `google:gemini-3-pro-preview`, with `gateway/<api_format>:<model>` via `PYDANTIC_AI_GATEWAY_API_KEY` (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/AGENTS-CORE.md:323`).

`pydantic_ai_slim/pydantic_ai/profiles/__init__.py:45388` defines:

```python
ToolDeferralMode: TypeAlias = Literal['standalone', 'with_tool_search']
ToolAdditionMode: TypeAlias = Literal['by_reference', 'with_definitions']
```

`pydantic_ai_slim/pydantic_ai/settings.py:59108` defines:

```python
ThinkingEffort: TypeAlias = Literal['minimal', 'low', 'medium', 'high', 'xhigh']
ThinkingLevel: TypeAlias = bool | ThinkingEffort
CacheRetention: TypeAlias = Literal['5m', '30m', '1h']
```

Provider-specific API features belong in `Provider.model_profile()`, capability flags on model profile classes, and provider-namespaced `ModelSettings` fields as `{provider}_*` (`pydantic_ai_slim/pydantic_ai/AGENTS.md:4699`).

## Direct model calls, embeddings, images
`pydantic_ai_slim/pydantic_ai/direct.py:20939` exposes `model_request`, `model_request_sync`, `model_request_stream`, `model_request_stream_sync`:

```python
response = model_request_sync(
    'openai:gpt-5.2',
    [ModelRequest.user_text_prompt('Summarize this in one sentence.')],
)
```

`pydantic_ai_slim/pydantic_ai/embeddings/__init__.py:29716` exports `Embedder`, `EmbeddingModel`, `EmbeddingSettings`, `EmbeddingResult`, `TestEmbeddingModel`, `WrapperEmbeddingModel`, with `KnownEmbeddingModelName` literals such as `openai:text-embedding-3-small` and `google:gemini-embedding-001`.

`pydantic_ai_slim/pydantic_ai/images/__init__.py:33253` exports `ImageGenerator`, `ImageGenerationModel`, `ImageGenerationSettings`, `ImageGenerationResult`, `GeneratedImage`, with `KnownImageGenerationModelName` literals such as `openai:gpt-image-1` and `google:gemini-2.5-flash-image`.

## Realtime speech sessions (`realtime/`)
`pydantic_ai_slim/pydantic_ai/realtime/__init__.py:53858` states the package covers native speech-to-speech models (OpenAI Realtime, Azure OpenAI, Gemini Live, xAI Grok Voice) over persistent bidirectional connections, entered via `Agent.realtime` then `AgentRealtime.session`. Sessions reuse tools/instructions and emit the streamed-run vocabulary (`PartStartEvent`/`PartDeltaEvent`/`PartEndEvent`, `SpeechPart`, `ToolCallPart`, `FunctionToolCallEvent`/`FunctionToolResultEvent`) plus control events (`RealtimeTurnCompleteEvent`, `RealtimeInputSpeechStartEvent`, `RealtimeOutputSpeechStartEvent`, ...) (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/SKILL.md:48`).

## Durable execution (`durable_exec/`)
Temporal entry points are `Agent(..., capabilities=[TemporalDurability(...)])`, `PydanticAIWorkflow`, `PydanticAIPlugin`, `AgentPlugin`; `TemporalAgent`/`DBOSAgent`/`PrefectAgent` wrapper agents are deprecated (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/ORCHESTRATION-AND-INTEGRATIONS.md:1466`). Capability hooks branch on `ctx.in_durable_context`, and run-time `model=` inside a workflow must be a string or a model registered in the durability capability's `models=` (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/references/ORCHESTRATION-AND-INTEGRATIONS.md:1466`).

## Workspaces, UI, MCP, and common tools
`pydantic_ai_slim/pydantic_ai/workspaces/__init__.py:66994` exports `Workspace`, `WrapperWorkspace`, `LocalWorkspaceBackend`, `ReadOnlyWorkspace`, `UnavailableWorkspace`, plus `CommandResult`/`FileEntry` and `SupportsCommands`/`SupportsFilesystem`/`SupportsRealpath` protocols. Backends must report non-zero exits as results, create at most one environment under concurrency, never destroy it at run end, and raise `WorkspaceUnavailableError` for dead environments (`pydantic_ai_slim/pydantic_ai/workspaces/protocol.py:67581`).

`pydantic_ai_slim/pydantic_ai/native_tools/__init__.py:44493` exports `WebSearchTool`, `WebFetchTool`, `CodeExecutionTool`, `ImageGenerationTool`, `MemoryTool`, `MCPServerTool`, `FileSearchTool`, `AdvisorTool`, with a `NATIVE_TOOL_TYPES` registry populated via `__init_subclass__`.

`usage.py` exports only `RequestUsage`, `RunUsage`, `UsageLimits` (`pydantic_ai_slim/pydantic_ai/usage.py:66728`).

## Agent skills docs (`.agents/skills/`)
The chunk embeds the `building-pydantic-ai-agents` skill (`SKILL.md` + `AGENTS-CORE.md`, `ARCHITECTURE.md`, `CAPABILITIES-AND-HOOKS.md`, `TOOLS-CORE.md`, `TOOLS-ADVANCED.md`, `NATIVE-TOOLS.md`, `ON-DEMAND-CAPABILITIES.md`, `INPUT-AND-HISTORY.md`, `TESTING-AND-DEBUGGING.md`, `ORCHESTRATION-AND-INTEGRATIONS.md`, `WORKSPACES.md`, `COMMON-TASKS.md`) and eight migration skills (agno, claude-agent-sdk, google-adk, langchain, mastra, openai-agents-sdk, pi, vercel-ai-sdk/eve), each with `SKILL.md`, `agents/openai.yaml`, and `references/` mapping/verification guides (`pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/SKILL.md:48` through `pydantic_ai_slim/pydantic_ai/.agents/skills/migrating-vercel-ai-sdk-and-eve-to-pydantic-ai/references/VERIFICATION-AND-CUTOVER.md:4606`).

## Truncation note
The chunk file excerpts 422 source files but truncates long files mid-fence with `... (truncated, N more characters)`. Do not infer beyond the visible excerpts for: `SKILL.md`, `ARCHITECTURE.md`, `CAPABILITIES-AND-HOOKS.md`, `INPUT-AND-HISTORY.md`, `ON-DEMAND-CAPABILITIES.md`, `TOOLS-ADVANCED.md`, `_agent_graph.py`, `_instrumentation.py`, `_output.py`, `_parts_manager.py`, `_run_context.py`, `_tool_execution.py`, `_utils.py`, `agent/abstract.py`, `capabilities/abstract.py`, `capabilities/combined.py`, `capabilities/hooks.py`, `capabilities/image_generation.py`, `capabilities/instrumentation.py`, `durable_exec/_base.py`, `models/*` (notably `google.py`, `bedrock.py`, `decision.py`, `fallback.py`), `realtime/*`, `ui/*`, `tool_manager.py`, and most `providers/*` files — full line-level contents for those were cut in the chunk.

**Covers:** `pydantic_ai_slim/README.md`, `pydantic_ai_slim/pyproject.toml`, `pydantic_ai_slim/pydantic_ai/__init__.py`, `pydantic_ai_slim/pydantic_ai/AGENTS.md`, `pydantic_ai_slim/pydantic_ai/agent/`, `pydantic_ai_slim/pydantic_ai/capabilities/`, `pydantic_ai_slim/pydantic_ai/tools.py`, `pydantic_ai_slim/pydantic_ai/toolsets/`, `pydantic_ai_slim/pydantic_ai/models/`, `pydantic_ai_slim/pydantic_ai/providers/`, `pydantic_ai_slim/pydantic_ai/profiles/`, `pydantic_ai_slim/pydantic_ai/output.py`, `pydantic_ai_slim/pydantic_ai/run.py`, `pydantic_ai_slim/pydantic_ai/settings.py`, `pydantic_ai_slim/pydantic_ai/exceptions.py`, `pydantic_ai_slim/pydantic_ai/direct.py`, `pydantic_ai_slim/pydantic_ai/embeddings/`, `pydantic_ai_slim/pydantic_ai/images/`, `pydantic_ai_slim/pydantic_ai/realtime/`, `pydantic_ai_slim/pydantic_ai/durable_exec/`, `pydantic_ai_slim/pydantic_ai/workspaces/`, `pydantic_ai_slim/pydantic_ai/ui/`, `pydantic_ai_slim/pydantic_ai/native_tools/`, `pydantic_ai_slim/pydantic_ai/common_tools/`, `pydantic_ai_slim/pydantic_ai/mcp.py`, `pydantic_ai_slim/pydantic_ai/.agents/skills/`
