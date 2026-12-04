# Technical Analysis: microsoft/agent-framework

**Repository:** https://github.com/microsoft/agent-framework
**Version analyzed:** 1.21.0 (python/pyproject.toml:1-28)
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Problem space: teams need to take agents from prototype to production without rewriting architecture when providers, orchestration depth, or hosting change. Single-prompt or stateless chat loops are insufficient once durability, restartability, observability, governance, and human-in-the-loop control are required (README.md:39-44).

What the repo provides: an open, multi-language framework for building, orchestrating, and operating production-grade agent systems with a consistent foundation across Python, .NET, and Go (README.md:18). It supports Foundry, Azure OpenAI, OpenAI, and GitHub Copilot SDK with local and cloud hosting patterns (README.md:18). Orchestration covers graph-based patterns — sequential, concurrent, handoff, group collaboration — plus checkpointing, streaming, human-in-the-loop, and time-travel (README.md:58-59). Cross-cutting services include middleware for request/response processing and exception handling (README.md:56-57), OpenTelemetry tracing (README.md:62-63), YAML declarative agents (README.md:64-65), multi-source Agent Skills (README.md:66-67), Foundry-hosted deployment in two additional lines of code (README.md:60-61), DevUI for development and debugging (README.md:70-71), and experimental Lab packages for benchmarking and reinforcement learning (README.md:68-69).

Primary user: application teams building production agents and multi-agent workflows that require orchestration beyond a single prompt (README.md:40-41), provider flexibility without major rewrites (README.md:44), and graph patterns with durability and governance controls (README.md:42-43).

## 2. High-Level Architecture

```text
User / Sample App
        │
        ▼
  Agent (Agent / AIAgent / ChatClientAgent)
        │  instructions + tools + middleware
        ▼
  Chat Client Layer (Foundry / OpenAI / Azure / Anthropic / Ollama / Gemini / Mistral / Bedrock)
        │  ChatResponse / streaming ChatResponseUpdate
        ▼
  Orchestration Layer (Workflow / Sequential / Concurrent / Handoff / GroupChat / Magentic)
        │  checkpoint + events + human-in-the-loop
        ▼
  Hosting / Protocol Layer (A2A / AG-UI / MCP / OpenAI Responses / Telegram / Foundry hosting)
        │
        ▼
  State & Observability (SessionStore / CheckpointStorage / VectorStore / OpenTelemetry)
```

Data flow:

1. Construction: the app builds an `Agent` with a chat client, `instructions`, `name`, and `tools` (python/README.md:86-112), or a .NET `AIAgent` via `AIProjectClient.AsAIAgent(model:instructions:name:)` (README.md:157-165). Declarative agents instead load `kind: Prompt` YAML with `model`, `outputSchema`, and `tools` (declarative-agents/agent-samples/azure/AzureOpenAI.yaml:1).
2. Invocation: `agent.run(...)` in Python (README.md:131-144) or `agent.RunAsync(...)` in .NET (README.md:157-165) sends messages through middleware and the function-invocation loop, which handles local execution, streaming aggregation, approval resume/replay, and history persistence (docs/specs/004-python-function-calling-loop.md per chunks/05-docs.md:10296-10346).
3. Orchestration: builders (`SequentialBuilder`, `ConcurrentBuilder`, `HandoffBuilder`, `GroupChatBuilder`, `MagenticBuilder`) compose participants and end in `.build()` to produce a `Workflow` (python/packages/orchestrations/README.md:13-93). Declarative workflows load a `kind: Workflow` YAML with an `OnConversationStart` trigger via `DeclarativeWorkflowBuilder.Build(...)` (declarative-agents/workflow-samples/README.md:3).
4. Hosting: `AgentState`/`WorkflowState` wrap the target plus a `SessionStore`/`CheckpointStorage` and expose it to web-framework routing and auth; targets may be instances, sync/async factories, or awaitables (python/packages/hosting/README.md:87-146). Protocol adapters convert to A2A, MCP, AG-UI, Responses, or Telegram (python/AGENTS.md:89-124).
5. Observation and recovery: OpenTelemetry integration traces runs (README.md:62-63); verification distinguishes deterministic string matching from LLM-judged samples (dotnet/eng/verify-samples/Program.cs:3129-3131), and workflows emit checkpoints (`Workflow completed with result:`, `Number of checkpoints created:`) (dotnet/eng/verify-samples/WorkflowSamples.cs:4277-4296).

Persistent state lives outside the framework core, in app-owned stores: `SessionStore` (in-memory dict by default, `FileSessionStore` for file/msgpack persistence with `register_state_type` for custom types) and `CheckpointStorage` for workflow checkpoints, plus vector/history providers (Cosmos, Redis, file, vector-store) (python/packages/hosting/README.md:31-71) (python/samples/02-agents/* per python/samples headings).

## 3. The Agent and Workflow Graph

Representation: code-first objects in Python (`Agent`, `BaseAgent`, `SupportsAgentRun`) and .NET (`AIAgent`, `ChatClientAgent`), or code-free YAML (`kind: Prompt` for agents, `kind: Workflow` for workflows) loaded by declarative builders (README.md:64-65) (declarative-agents/agent-samples/azure/AzureOpenAI.yaml:1) (declarative-agents/workflow-samples/Marketing.yaml:8).

Named kinds and types:

- Python core: `SupportsAgentRun`, `BaseAgent`, `Agent` (chat client + `tools`, `instructions`, middleware); `SupportsChatGetResponse`, `BaseChatClient` with `_inner_get_response()` / `_inner_get_streaming_response()`; `Message`, `ChatResponse`, `ChatResponseUpdate`, `AgentResponse`/`AgentResponseUpdate`, `Content`, `ChatOptions`; `ToolProtocol`, `FunctionTool`, `@tool`, `use_function_invocation()`; `AgentSession`, context providers; vector types `@vectorstoremodel`, `VectorStoreField`, `Filter`/`FilterGroup`, `Param`, `BaseVectorCollection`/`BaseVectorStore`/`BaseVectorSearch` (python/packages/core/AGENTS.md:32-100).
- .NET core: `AIAgent` (abstract base all agents derive from), `AgentSession` (abstract conversation), `ChatClientAgent` (`AIAgent` over `IChatClient`), `FunctionInvokingChatClient`, `AITool`/`AIFunction`, `ChatMessage`, `AIContent`, integrating with `Microsoft.Extensions.AI` / `Microsoft.Extensions.AI.Abstractions` (dotnet/AGENTS.md:1294-1307). Pipeline decorators include `AIAgentChatClient`, `ChatClientAgentSession`, approval/bypass/routing/history-persisting chat clients, `Compaction/*`, `Evaluation/*`, `Harness/*`, `Memory/*`, `OpenTelemetryAgent`, `AIAgentBuilder`, `AgentExtensions` (dotnet file list per 02-dotnet.md).
- Declarative agent keys: `kind: Prompt`, `name`, `description`, `instructions`, `model` (`id`, `provider`, `apiType`, `options`, `connection`), `outputSchema` (`properties` with `kind`/`type`, `required`, `description`), `tools` (`kind: function` with `bindings` + JSON-schema `parameters`, or `kind: mcp` with `url`, `approvalMode`, `allowedTools`) (declarative-agents/agent-samples/chatclient/GetWeather.yaml:5) (declarative-agents/agent-samples/foundry/MicrosoftLearnAgent.yaml:12).
- Declarative workflow actions: `InvokeAzureAgent` (`agent.name`, `conversationId`, `input`, `output`), `ConditionGroup`/`condition`, `GotoAction`/`actionId`, `SetVariable`/`SetTextVariable`, `SendActivity`, `CreateConversation`, `EndWorkflow`/`EndConversation` under a `kind: OnConversationStart` trigger (declarative-agents/workflow-samples/CustomerSupport.yaml:9) (declarative-agents/workflow-samples/MathChat.yaml:12).
- Output routing contract: `output_from` allow-list for Workflow Output (`type='output'`), `intermediate_output_from` for Intermediate Output (`type='intermediate'`); defaults are Sequential to last participant, Concurrent/GroupChat/Magentic to aggregator/orchestrator/manager, Handoff to participants (python/packages/orchestrations/README.md:95-130).

Key queries (verbatim snippets):

```python
agent = Agent(
    client=OpenAIChatClient(),
    instructions="You are a helpful assistant that can provide weather and restaurant information.",
    tools=[get_weather, get_menu_specials],
)
response = await agent.run("What's the weather in Amsterdam and what are today's specials?")
```
(python/README.md:145-180)

```csharp
AIAgent agent =
    new AIProjectClient(new Uri(endpoint), new DefaultAzureCredential())
    .AsAIAgent(model: deploymentName, instructions: "You are an upbeat assistant that writes beautifully.", name: "HaikuAgent");
Console.WriteLine(await agent.RunAsync("Write a haiku about Microsoft Agent Framework."));
```
(README.md:157-165)

## 4. LLM / External Service Integration

Providers: Foundry (chat, agent, memory, embedding), OpenAI/Azure OpenAI (built into core), Anthropic (Claude API), Bedrock (AWS), Claude Agent SDK, Gemini, Mistral, Ollama (local inference), Foundry Local, GitHub Copilot, Copilot Studio, plus Azure AI Search (RAG), Azure Content Understanding, Cosmos/Mongo/Postgres/Oracle/Qdrant/DuckDB/SQL-Server vector stores, Mem0/Redis memory, A2A, AG-UI, ChatKit, MCP, Purview governance, shell/docker tools, Hyperlight, Monty CodeAct (python/AGENTS.md:89-124) (dotnet/agent-framework-release.slnf:1820-1855). .NET samples mirror providers under `samples/02-agents/AgentProviders/{a2a,anthropic,azure,custom,dapr,github-copilot,google-gemini,ollama,onnx,openai}` (dotnet/agent-framework-dotnet.slnx:1690-1704).

Required vs optional calls: every agent run requires exactly one chat-completion path through its configured client (`FoundryChatClient`, `OpenAIChatClient`, `AIProjectClient.AsAIAgent`, or another provider client) (python/README.md:86-112) (dotnet/README.md:1636-1645). Optional calls depend on configuration: tool/function execution, MCP tool invocation (`https://learn.microsoft.com/api/mcp` pattern) (declarative-agents/agent-samples/foundry/MicrosoftLearnAgent.yaml:12), vector search/upsert/get/delete via `create_vector_search_tool`/`create_upsert_tool` (python/packages/core/AGENTS.md:32-100), embedding via `BaseEmbeddingClient`, web search via `BING_CONNECTION_ID`, and Foundry-hosted deployment (python/.env.example:1-57).

Environment variables (python/.env.example:1-57) (dotnet/samples/01-get-started/01_hello_agent/Program.cs:4610-4620):

| Variable(s) | Used by |
|---|---|
| `FOUNDRY_PROJECT_ENDPOINT`, `FOUNDRY_MODEL`, `FOUNDRY_AGENT_NAME`, `FOUNDRY_AGENT_VERSION` | `FoundryChatClient`, Foundry agents |
| `FOUNDRY_MODELS_ENDPOINT`, `FOUNDRY_MODELS_API_KEY`, `FOUNDRY_EMBEDDING_MODEL`, `FOUNDRY_IMAGE_EMBEDDING_MODEL` | Foundry Models inference, `FoundryEmbeddingClient` |
| `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_CHAT_COMPLETION_MODEL`, `AZURE_OPENAI_CHAT_MODEL` | Azure OpenAI |
| `OPENAI_API_KEY`, `OPENAI_CHAT_COMPLETION_MODEL`, `OPENAI_CHAT_MODEL` | OpenAI |
| `AZURE_SEARCH_ENDPOINT`, `AZURE_SEARCH_API_KEY`, `AZURE_SEARCH_INDEX_NAME` | `AzureAISearchContextProvider` |
| `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, `GOOGLE_API_KEY`, `GOOGLE_MODEL`, `OLLAMA_ENDPOINT`, `OLLAMA_MODEL`, `MISTRAL_API_KEY`, `MISTRAL_CHAT_MODEL`, `MISTRAL_EMBEDDING_MODEL` | Other providers |
| `MEM0_API_KEY`, `BING_CONNECTION_ID`, `COPILOTSTUDIOAGENT__ENVIRONMENTID/SCHEMANAME/TENANTID/AGENTAPPID` | Mem0, web search, Copilot Studio |
| `ENABLE_SENSITIVE_DATA`, `OTEL_EXPORTER_OTLP_ENDPOINT` | Observability |

Resolution rules: OpenAI client checks explicit Azure inputs (`credential`, `azure_endpoint`) first, then `OPENAI_API_KEY`/explicit key params, then Azure env fallback (`AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`); pass an explicit Azure input such as `credential=AzureCliCredential()` to force Azure routing (python/README.md:61-69). Azure credential errors mean CLI sign-in is missing: run `az login` (README.md:201-204). `DefaultAzureCredential` is development-convenient; production should use a specific credential such as `ManagedIdentityCredential` (README.md:206).

## 5. Agent Run and Workflow Execution Pipeline

1. `Agent(client, name, instructions, tools)` — construct the agent with a chat client, system instructions, and tool list (python/README.md:86-112). .NET equivalent: `AIProjectClient.AsAIAgent(model:instructions:name:)` (README.md:157-165), or `OpenAIClient(...).GetResponsesClient().AsAIAgent(...)` reading `AZURE_OPENAI_ENDPOINT` / `AZURE_OPENAI_DEPLOYMENT_NAME` (dotnet/README.md:1636-1645).
2. `agent.run(prompt)` / `agent.RunAsync(prompt)` — submit one turn; returns `AgentResponse` / printed result string (python/README.md:86-112) (README.md:131-144) (README.md:157-165).
3. `BaseChatClient._inner_get_response()` / `_inner_get_streaming_response()` — provider subclass produces `ChatResponse` / `ChatResponseUpdate` stream; middleware intercepts request/response and exceptions (python/packages/core/AGENTS.md:32-100) (README.md:56-57).
4. `FunctionInvocationLayer.get_response(...)` — stable function-calling loop contract covering local execution, streaming aggregation, approval resume/replay, reasoning signatures, history persistence, error/middleware/loop-limit paths (chunks/05-docs.md:10296-10346 per docs/specs/004-python-function-calling-loop.md).
5. `SequentialBuilder / ConcurrentBuilder / HandoffBuilder / GroupChatBuilder / MagenticBuilder.build()` — compose participants into a `Workflow`, e.g. `SequentialBuilder(participants=[agent1, agent2, agent3]).build()` (python/packages/orchestrations/README.md:13-93).
6. `DeclarativeWorkflowBuilder.Build("Marketing.yaml", options)` — load a `kind: Workflow` YAML instead of code-defined composition (declarative-agents/workflow-samples/README.md:3); execution then proceeds as a regular local `Workflow`.
7. `AgentState(agent, session_store).get_or_create_session(id)` → `get_target().run(input, session)` → `set_session(id, session)` — host one conversation with a working-copy session that must be saved after each successful run; `WorkflowState` mirrors this and also accepts `WorkflowBuilder` or orchestration builders via zero-argument `build() -> Workflow` (python/packages/hosting/README.md:73-146).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `README.md` | ~233 | Positioning, features, install, quickstarts, sample map, auth table, macro layout (README.md:18) (README.md:51-71) |
| `python/packages/core/agent_framework/__init__.py` + `__init__.pyi` | lazy-export registry | Root public API surface; `_LAZY_MODULE_EXPORTS`, `__all__`, and `.pyi` kept in sync (python/AGENTS.md:80-82) |
| `python/packages/core/agent_framework/_agents.py` | core module | `SupportsAgentRun`, `BaseAgent`, `Agent` implementations; `RawAgent.open()/close()` (python/packages/core/AGENTS.md:32-100) |
| `python/packages/core/agent_framework/_clients.py` | core module | `SupportsChatGetResponse`, `BaseChatClient`, `_inner_get_response()` contract (python/packages/core/AGENTS.md:32-100) |
| `python/packages/core/agent_framework/_workflows/` | 15+ modules | Graph orchestration: `_workflow.py`, `_workflow_builder.py`, `_functional.py`, `_runner.py`, `_checkpoint.py`, `_events.py`, `_viz.py` (per chunk headings) |
| `python/packages/orchestrations/README.md` | ~130 | Builder API and `output_from`/`intermediate_output_from` contract (python/packages/orchestrations/README.md:13-93) |
| `python/packages/hosting/README.md` | ~146 | `AgentState`/`WorkflowState`, `SessionStore`, factory/cache/locking rules (python/packages/hosting/README.md:3-146) |
| `python/PACKAGE_STATUS.md` | ~161 | Lifecycle states (`released`/`beta`/`alpha`/`deprecated`) and experimental feature IDs (python/PACKAGE_STATUS.md:17-161) |
| `python/pyproject.toml` | ~74 | Root `agent-framework==1.21.0`, `requires-python = ">=3.10"`, `agent-framework-core[all]==1.21.0` pin (python/pyproject.toml:1-28) |
| `dotnet/src/Microsoft.Agents.AI.Abstractions/` | package | `AIAgent`, `AgentSession` abstract bases; per-TFM `PublicAPI.*.txt` baselines (dotnet/AGENTS.md:1294-1302) |
| `dotnet/src/Microsoft.Agents.AI/` | package | `ChatClient/*` pipeline, `Compaction/*`, `Evaluation/*`, `Harness/*`, `Memory/*`, `OpenTelemetryAgent` (per 02-dotnet.md) |
| `dotnet/src/Microsoft.Agents.AI.Workflows*` | 5 packages | `Workflows`, `Generators`, `Declarative`, `Declarative.Foundry`, `Declarative.Mcp` (dotnet/agent-framework-release.slnf:1848-1852) |
| `dotnet/src/Microsoft.Agents.AI.Hosting*` | 7 packages | `Hosting`, `Hosting.A2A`, `Hosting.AGUI.AspNetCore`, `Hosting.AspNetCore`, `Hosting.AzureStorage`, `Hosting.OpenAI` (dotnet/agent-framework-release.slnf:1834-1840) |
| `declarative-agents/agent-samples/` | 15 YAML | `kind: Prompt` definitions across Azure/Foundry/OpenAI/ChatClient backends (declarative-agents/agent-samples/azure/AzureOpenAI.yaml:1) |
| `declarative-agents/workflow-samples/` | 5 YAML + README | `kind: Workflow` patterns: CustomerSupport, DeepResearch, Marketing, MathChat, McpDocsResearch (declarative-agents/workflow-samples/README.md:3) |
| `docs/decisions/` (ADR 0001–0043) | 64 files in `docs/` | Run-response split, hybrid tools, structured output, skills design, Foundry alignment (chunks/05-docs.md:82-119) |
| `dotnet/eng/verify-samples/` | tool | `SampleDefinition`, `VerifyOptions`, `SampleRunner`, deterministic + AI verification (dotnet/eng/verify-samples/SampleDefinition.cs:3275-3340) |
| `.github/workflows/` | ~30 files | Language CI, coverage, API-compat, DevFlow fix/review, triage, merge gates (`.github/workflows/python-test-coverage.yml:19`) |
| `go/README.md` | 4 | Pointer: Go lives in `microsoft/agent-framework-go` (go/README.md:1-4) |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `agent-framework-core[all]` | `==1.21.0` | Pinned core for root `agent-framework==1.21.0` (python/pyproject.toml:1-28) |
| `python` | `>=3.10` | Minimum interpreter for Python SDK (python/pyproject.toml:1-28) |
| `Microsoft.Extensions.AI` | `10.10.0` | .NET chat/agent abstractions integration (dotnet/Directory.Packages.props:1533-1582) |
| `Microsoft.Extensions.AI.Abstractions` | `10.10.1` | .NET abstraction contracts (`IChatClient`, content types) (dotnet/Directory.Packages.props:1533-1582) |
| `OpenAI` (NuGet) | `2.14.0` | .NET OpenAI client (dotnet/Directory.Packages.props:1533-1582) |
| `ModelContextProtocol` | `2.2.0` | .NET MCP support (dotnet/Directory.Packages.props:1533-1582) |
| `A2A` / `A2A.AspNetCore` | `1.0.0-preview2` | .NET agent-to-agent protocol (dotnet/Directory.Packages.props:1533-1582) |
| `Microsoft.Agents.AI` | `dotnet add package Microsoft.Agents.AI` | Core .NET agent package (README.md:85-95) |
| `Microsoft.Agents.AI.Foundry` | `dotnet add package Microsoft.Agents.AI.Foundry` | .NET Foundry integration used in quickstart (README.md:85-95) |
| `Azure.AI.Projects` | `dotnet add package Azure.AI.Projects` | `AIProjectClient` for Foundry agents (README.md:85-95) |
| `Azure.Identity` | `dotnet add package Azure.Identity` | `DefaultAzureCredential` / `AzureCliCredential` auth (README.md:85-95) |
| `agent-framework-foundry` | `pip install agent-framework-foundry` | Foundry chat/agent/memory/embedding integration (python/README.md:5-38) |
| `agent-framework-lab` | `pip install agent-framework-lab` (separate) | Experimental benchmarking/RL modules (python/README.md:5-38) |
| .NET SDK | `10.0.401`, `rollForward: minor` | Build SDK pin; test runner `Microsoft.Testing.Platform` (dotnet/global.json:4417-4421) |
| Target frameworks | `net10.0;net9.0;net8.0` (+ `netstandard2.0;net472`) | Supported .NET targets (dotnet/Directory.Build.props:1355-1366) |

## 8. CLI / Usage Surface

Entry points: no standalone service CLI; usage is SDK-first via `Agent`/`AIAgent` constructors plus sample projects, with DevUI (`_cli.py`, `_server.py`, `_discovery.py`) as the local developer UI and `eng/verify-samples` as the sample test runner (per chunk headings) (dotnet/eng/verify-samples/Program.cs:3129-3131).

| Command | Effect |
|---|---|
| `pip install agent-framework` | Core plus standard integration set (python/README.md:5-38) |
| `pip install agent-framework-core` | Core only (includes OpenAI/Azure, workflows, orchestrations) (python/README.md:5-38) |
| `pip install agent-framework-foundry` | Core plus Foundry integration (python/README.md:5-38) |
| `dotnet add package Microsoft.Agents.AI` | Core .NET agents (README.md:85-95) |
| `dotnet add package Microsoft.Agents.AI.Foundry` + `Azure.AI.Projects` + `Azure.Identity` | Foundry quickstart set (README.md:85-95) |
| `dotnet restore --tl:off` / `dotnet build --tl:off` / `dotnet test` / `dotnet format` | Standard .NET loop from `dotnet/` (dotnet/.github/skills/build-and-test/SKILL.md:239-247) |
| `uv run poe syntax` / `uv run poe pyright -P core` / `uv run poe check` | Python lint/type/full check from `python/` (python/.github/skills/python-code-quality/SKILL.md:12-60) |
| `verify-samples --category <01-get-started\|02-agents\|03-workflows> --parallel <n> --log/--csv/--md/--build` | Run .NET samples; default parallelism 8 (dotnet/eng/verify-samples/VerifyOptions.cs:3957-4015) |
| `az login` | Fix Azure credential errors before running samples (README.md:201-204) |

| Env var / config | Purpose |
|---|---|
| `FOUNDRY_PROJECT_ENDPOINT` / `FOUNDRY_MODEL` | Foundry endpoint and deployment for quickstarts (README.md:131-144) (dotnet/samples/01_hello_agent/Program.cs:4610-4620) |
| `AZURE_OPENAI_ENDPOINT` / `AZURE_OPENAI_DEPLOYMENT_NAME` | .NET Azure OpenAI quickstart inputs (dotnet/README.md:1636-1645) |
| `OPENAI_API_KEY` / `OPENAI_MODEL` | OpenAI key-based declarative and SDK auth (declarative-agents/agent-samples/openai/OpenAI.yaml:6) |
| `=Env.*` references in YAML | Declarative indirection for secrets/model IDs (declarative-agents/agent-samples/azure/AzureOpenAI.yaml:6) |
| `model.options` (`temperature: 0.9`, `topP: 0.95`, `allowMultipleToolCalls`, `chatToolMode: auto`) | Declarative sampling and tool-calling policy (declarative-agents/agent-samples/chatclient/GetWeather.yaml:5) |
| Per-sample README env tables | Authoritative per-sample configuration (README.md:211) |

## 9. Extensibility Points

- New chat provider: implement Python `BaseChatClient._inner_get_response()` / `_inner_get_streaming_response()` in `python/packages/core/agent_framework/_clients.py` (python/packages/core/AGENTS.md:32-100); .NET equivalent is a `ChatClientAgent` over `IChatClient` plus provider package under `dotnet/src/Microsoft.Agents.AI.*` (dotnet/AGENTS.md:1294-1307).
- New tool: add a plain function to `Agent(tools=[...])` (python/README.md:145-180), or define `FunctionTool` / `@tool` / `AIFunction` for typed approval flows; .NET step samples progress `Agent_Step01` (function tools with approvals) through `Agent_Step24` (multi-model routing) (dotnet/agent-framework-dotnet.slnx:1714-1800).
- Middleware: intercept request/response and exceptions via the Python `_middleware.py` system or .NET `Agent_Step11_Middleware` pattern (README.md:56-57) (python/packages/core/AGENTS.md:8-27).
- Orchestration: add a builder in `python/packages/orchestrations/` following `SequentialBuilder.build()` or extend `python/packages/core/agent_framework/_workflows/` executors (`_executor.py`, `_functional.py`, `_edge_runner.py`) (python/packages/orchestrations/README.md:13-93).
- Declarative kind: extend `agent_framework_declarative` `_loader.py` (`AgentFactory`, `ProviderTypeMapping`) and `_workflows/` executors (agents, control-flow, HTTP, MCP, tools) plus the PowerFx function subset (per chunk headings; python/PACKAGE_STATUS.md:87-92). .NET side: `Workflows.Declarative*` packages (dotnet/agent-framework-release.slnf:1848-1852).
- Hosting protocol: add conversion helpers beside `hosting-a2a` (`_adapters.py`, `_conversion.py`), `hosting-mcp` (`_agent_tool.py`, `_workflow_tool.py`), `hosting-responses`, `hosting-telegram` (per chunk headings); .NET hosting packages `Hosting.A2A`, `Hosting.AGUI.AspNetCore`, `Hosting.AzureStorage`, `Hosting.OpenAI` (dotnet/agent-framework-release.slnf:1834-1840).
- Memory/vector: implement `BaseVectorCollection` / `BaseVectorStore` / `BaseVectorSearch` and history providers (`VectorStoreHistoryProvider`, file/cosmos/redis variants) in `agent_framework/_vectors.py` and `agent_framework/_sessions.py` (python/packages/core/AGENTS.md:32-100).
- Skills: supply `AgentSkill` / `AgentSkillResource` / `AgentSkillScript` / `AgentSkillsSource` with file, inline, and class-backed variants surfaced as `load_skill` / `read_skill_resource` / `run_skill_script` (chunks/05-docs.md:7116-7199 per ADR-0037).

## 10. Limitations and Gotchas

- **Azure auth fails without CLI sign-in, and `DefaultAzureCredential` is development-only.** Missing `az login` produces credential errors (README.md:201-204); production should use `ManagedIdentityCredential` to avoid latency, probing, and fallback risk (README.md:206).
- **Python root API sync is manual across three files.** Changing the lazy-export registry requires simultaneous edits to `__init__.py`, explicit `__all__`, and `__init__.pyi` (python/.github/instructions/python.instructions.md:1-11) (python/AGENTS.md:80-82); mismatches break typing and exports.
- **Hosting state ownership is easy to misuse.** `get_or_create_session(...)` returns a working copy that must be saved after each successful run via `set_session`; stable `conversation_id` patterns need app-level locking `AgentState` does not provide, and response-keyed branching (`previous_response_id` to new `response_id`) behaves differently (python/packages/hosting/README.md:87-146).
- **Output-routing lists reject plausible combinations.** `output_from="all_other"` and `intermediate_output_from="all"` are invalid, as are duplicates, unknown participants, the same participant in both lists, or both lists empty (python/packages/orchestrations/README.md:95-130).
- **Structured output has two lossy paths.** `ChatOptions.ResponseFormat` passthrough cannot wrap primitives/arrays (`type: "object"` required); generic `RunAsync<T>` is convenient but typed at compile time, lives on `ChatClientAgent` rather than `AIAgent`, and is lost under decorators such as `OpenTelemetryAgent` (chunks/05-docs.md:6836-6893 per ADR-0036).
- **Only `UnitTest` projects run locally; integration tests need external dependencies** (dotnet/.github/skills/build-and-test/SKILL.md:232), and many large sources in the analyzed snapshot were truncated excerpts, so internals beyond the visible portions were not relied on (per 02-dotnet.md truncation note).

## 11. How It Compares to Alternatives

- Semantic Kernel (`ChatCompletionAgent`, `KernelPlugin`, `AgentInvokeOptions`): the repo ships an explicit SK-to-AF migration mapping to `ChatClientAgent`, `AIFunction`, and `AgentRunOptions`/`ChatClientAgentRunOptions` (`.github/upgrades/prompts/SemanticKernelToAgentFramework.md:4926`); MAF positions as the production-orchestration successor rather than a single-turn completion wrapper (README.md:39-44).
- AutoGen (Magentic orchestration): MAF absorbs the Magentic pattern natively via `MagenticBuilder` with manager-led researcher/writer/reviewer teams (python/packages/orchestrations/README.md:13-93) and a declarative `DeepResearch.yaml` Magentic workflow (declarative-agents/workflow-samples/DeepResearch.yaml:1); migration guidance exists from AutoGen to AF (README.md:101-106).
- Microsoft Foundry SDK (`PersistentAgentsClient.GetAIAgentAsync` / `CreateAIAgentAsync` returning `ChatClientAgent`): per spec, Foundry SDK stays a thin autogenerated REST client while Agent Framework is the general-purpose orchestration layer designed for frictionless combined use (chunks/05-docs.md:9259-9374 per specs/001-foundry-sdk-alignment.md).
- Durable Agent Framework extension (Durable Task / Azure Functions samples): durable agents and workflow hosting are deliberately out of the core samples and live in `microsoft/agent-framework-durable-extension` for both Python and .NET (README.md:172-187).

Positioning: MAF is the multi-language production substrate — consistent `Agent`/`AIAgent` plus workflow-graph APIs across Python and .NET (Go external) — that delegates raw REST coverage to Foundry, durability to the durable extension, and legacy single-agent patterns to SK/AutoGen migrations, competing on orchestration depth, provider flexibility, and operational controls rather than model access alone.

## Appendix: Selected Code Snippets

1. Python quickstart with Foundry (`README.md:131-144`):

```python
agent = Agent(
  client=FoundryChatClient(
      credential=AzureCliCredential(),
      # project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
      # model=os.environ["FOUNDRY_MODEL"],
  ),
  name="HaikuAgent",
  instructions="You are an upbeat assistant that writes beautifully.",
)

print(await agent.run("Write a haiku about Microsoft Agent Framework."))
```

2. .NET quickstart with Foundry (`README.md:157-165`):

```csharp
AIAgent agent =
    new AIProjectClient(new Uri(endpoint), new DefaultAzureCredential())
    .AsAIAgent(model: deploymentName, instructions: "You are an upbeat assistant that writes beautifully.", name: "HaikuAgent");

// Once you have the agent, you can invoke it like any other AIAgent.
Console.WriteLine(await agent.RunAsync("Write a haiku about Microsoft Agent Framework."));
```

3. Declarative function-tool agent (`declarative-agents/agent-samples/chatclient/GetWeather.yaml:5`):

```yaml
model:
    options:
        temperature: 0.9
        topP: 0.95
        allowMultipleToolCalls: true
        chatToolMode: auto
tools:
  - kind: function
    name: GetWeather
    description: Get the weather for a given location.
    bindings:
      get_weather: get_weather
```

4. Hosting session pattern (`python/packages/hosting/README.md:73-87`):

```python
from agent_framework import FileSessionStore
from agent_framework.openai import OpenAIChatClient
from agent_framework_hosting import AgentState

agent = OpenAIChatClient().as_agent(name="Assistant")
state = AgentState(agent, session_store=FileSessionStore("storage/sessions"))
session = await state.get_or_create_session("conversation-1")
result = await (await state.get_target()).run("Hello", session=session)
await state.set_session("conversation-1", session)
```
