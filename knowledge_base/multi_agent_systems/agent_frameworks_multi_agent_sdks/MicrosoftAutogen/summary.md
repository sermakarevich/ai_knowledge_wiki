# Technical Analysis: microsoft/autogen

**Repository:** https://github.com/microsoft/autogen
**Version analyzed:** 0.7.5 (Python packages; .NET VersionPrefix 0.4.0)
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview

Problem space: building multi-agent LLM applications in which several specialized agents exchange messages, call tools, execute code, browse the web, and coordinate with or without human oversight, across Python and .NET runtimes including distributed workers.

How the repo addresses it: a layered event-driven framework. `autogen-core` implements message passing, event-driven agents, and local/distributed runtimes with cross-language (.NET/Python) support (`python/packages/autogen-core/`) (01-overview.md:211); `autogen-agentchat` implements an opinionated rapid-prototyping API for two-agent chat and group chat on top of Core (01-overview.md:212); `autogen-ext` provides first- and third-party extensions including LLM clients and code execution (01-overview.md:213); plus developer tools AutoGen Studio (no-code GUI, `python/packages/autogen-studio/`) (01-overview.md:221) and AutoGen Bench (benchmarking suite, `python/packages/agbench/`) (01-overview.md:222). A reference team, Magentic-One (`python/packages/magentic-one-cli/`), composes web browsing, code execution, and file handling from AgentChat plus Extensions APIs (01-overview.md:224).

Primary user: application developer building experimental multi-agent prototypes and evaluations. Production status is constrained: `AutoGen is now in maintenance mode. It will not receive new features or enhancements and is community managed going forward.` (01-overview.md:29). New users are directed to Microsoft Agent Framework; existing users to the AutoGen to Microsoft Agent Framework migration guide (01-overview.md:31). Minimum runtime is Python 3.10 or later (01-overview.md:39); research-only framing and Responsible-AI disclosures apply (09-top-level-files.md:538).

## 2. High-Level Architecture

```
User / Operator ─► Studio GUI / CLI ─► AgentChat Team ─► Core Runtime ─► LLM / Tool / MCP
                      │                    │                  │
                      ▼                    ▼                  ▼
                  FastAPI+DB          Termination/        gRPC Worker Host
                  (sessions,         Handoff/State       + Gateway/Registry
                   runs, gallery)          │                  │
                      │                    ▼                  ▼
                      └──────► AgBench / Eval ─► Protobuf + CloudEvent bus
```

Data-flow narrative:

1. Definition: developer defines agents (`AssistantAgent`, `UserProxyAgent`, `CodeExecutorAgent`), a team (`RoundRobinGroupChat`, `SelectorGroupChat`, `Swarm`, `MagenticOne`), termination conditions, and model/tool/workbench components via code or Studio. AgentChat types build on Core (`autogen-agentchat` on `autogen-core`) (01-overview.md:212).
2. Dispatch: a task enters `Team.run`/`run_stream` or a direct `AgentId(type, key)` send; the Core runtime routes point-to-point via `send_message` or broadcast via `TopicId(type, source)` publish-subscribe (08-python.md:32844-32851, 08-python.md:37119-37160, 08-python.md:33133-33141).
3. Reasoning and action: each agent invokes its LLM client, selects tools/workbench operations (including MCP servers such as `@playwright/mcp@latest` over stdio) (01-overview.md:102-115), executes code via Docker/local/Jupyter/Azure executors (08-python.md:49648-49700), or delegates to sub-agents via `AgentTool` (01-overview.md:151-167).
4. Coordination and stop: the group-chat manager sequences turns, collects output, and evaluates composable termination conditions (`MaxMessageTermination`, `TextMentionTermination`, `HandoffTermination`, etc., combinable with `|` and `&`) (08-python.md:23732-23760); state snapshots (`TeamState`, `AssistantAgentState`, `RoundRobinManagerState`) capture resumable progress (08-python.md:24457-24520).
5. Distribution (optional): workers register agent types and subscriptions over the `AgentRpc` gRPC service; `Message` multiplexes `RpcRequest`/`RpcResponse`/`CloudEvent` and `ControlMessage` carries save/load-state RPCs (protos/agent_worker.proto:90-133, protos/agent_worker.proto:135-142). Cross-language payloads use Protobuf plus CloudEvent envelopes (protos/cloudevent.proto:168-204).
6. Observation: Studio persists sessions/runs/teams via SQLModel/Alembic and serves them over FastAPI routes (`gallery`, `mcp`, `runs`, `sessions`, `teams`, `validation`, `ws`) (08-python.md:86000-86010); Bench runs GAIA/HumanEval scenarios and tabulates results (08-python.md:17921-21634).

Persistent state lives in: Studio relational database via `database/db_manager.py` and `database/schema_manager.py` (SQLite/PostgreSQL through `sqlmodel`/`psycopg`/`alembic`) (08-python.md:81363-86000, 08-python.md:113241-113290); agent/team serialized state models (`TeamState(agent_states)`, `BaseGroupChatManagerState(message_thread, current_turn)`) (08-python.md:24457-24520) with distributed persistence via `AgentState` service and Orleans-backed registry/state in the .NET gateway stack (docs/design/05 - Services.md:240-254); Bench scenario outputs and Studio `appdir`/`config_dir` on disk (01-overview.md:196, 08-python.md:85979-86040).

## 3. The Event-Driven Agent

Representation: an agent is an addressable message handler identified by `AgentId(type, key)` — the "address" for receiving messages (08-python.md:32844-32851) — subscribed to a `TopicId(type, source)` broadcast scope in a publish-subscribe model (08-python.md:37119-37160). The programming model is `publish-subscribe: Agents subscribe to events they care about and also can publish events` (docs/design/01 - Programming Model.md:13-14), with each event carried as a CloudEvents object requiring `id`, `source`, `type` (docs/design/01 - Programming Model.md:17-22). Subscription is a side-effect-free matcher `TopicId -> bool` plus mapper `TopicId -> AgentId`; the runtime instantiates a missing agent when a mapped message arrives (docs/design/02 - Topics.md:87-94).

Named kinds/types with file:line:

- `AgentId(type, key)` — `python/packages/autogen-core/src/autogen_core/_agent_id.py` (08-python.md:32844-32851); `AgentId(Type, Key)` (`"type/key"`) in `dotnet/src/Microsoft.AutoGen/Contracts/AgentId.cs:26`.
- `TopicId(type, source)` — frozen dataclass with `type: str`, `source: str` (08-python.md:37125-37142); `TopicId` in `dotnet/src/Microsoft.AutoGen/Contracts/TopicId.cs:1`.
- `AgentRuntime.send_message(message, recipient: AgentId, sender, cancellation_token, message_id)` — `python/packages/autogen-core/src/autogen_core/` (08-python.md:33132-33141); `IAgentRuntime{SendMessageAsync, PublishMessageAsync, ...}` in `dotnet/src/Microsoft.AutoGen/Contracts/IAgentRuntime.cs:23`.
- `Subscription` protocol (`id`, `is_match(topic_id)`) (08-python.md:36314-36360); `TypeSubscription{topic_type, agent_type}`, `TypePrefixSubscription{topic_type_prefix, agent_type}` in `protos/agent_worker.proto:53-69`.
- `BaseAgent` / `RoutedAgent` with `@handles` / `subscription_factory` and `MessageHandler(target_types, produces_types)` (08-python.md:33423-33460, 08-python.md:35324-35370); `BaseAgent`, `IHandle<T>`, `IAgent(Id, Metadata, OnMessageAsync)` in `dotnet/src/Microsoft.AutoGen/Core/InProcessRuntime.cs:14`, `dotnet/src/Microsoft.AutoGen/Contracts/IAgent.cs:1`.
- `ChatAgent` (abstract `TaskRunner` + `ComponentBase`, `component_type = "agent"`) and `Team` (`component_type = "team"`) with `TaskResult{messages, stop_reason}`, `Handoff{target, description, name, message}` (08-python.md:23253-23350, 08-python.md:23360-23390, 08-python.md:23426-23431, 08-python.md:23489-23540).
- `ComponentModel{provider, component_type, version, component_version, description, label, config}` (08-python.md:34070-34090); `MemoryContent{content, mime_type, metadata}` with `MemoryMimeType{TEXT, JSON, MARKDOWN, IMAGE, BINARY}` (08-python.md:38130-38160).
- Legacy .NET: `IAgent.GenerateReplyAsync(messages, options, cancellationToken)` in `dotnet/src/AutoGen.Core/Agent/IAgent.cs:14` with `GenerateReplyOptions{Temperature, MaxToken, StopSequence, Functions, OutputSchema}`; `ConversableAgent(name, systemMessage, innerAgent|llmConfig, humanInputMode, functionMap)` in `dotnet/src/AutoGen/Agent/ConversableAgent.cs:29`.

Key queries (verbatim snippets):

```python
from autogen_agentchat.agents import AssistantAgent (01-overview.md:94)
from autogen_ext.models.openai import OpenAIChatCompletionClient (01-overview.md:96)
from autogen_ext.tools.mcp import McpWorkbench, StdioServerParams (01-overview.md:97)
```

```csharp
public Task<IMessage> GenerateReplyAsync(
    IEnumerable<IMessage> messages,
    GenerateReplyOptions? options = null,
    CancellationToken cancellationToken = default); // dotnet/src/AutoGen.Core/Agent/IAgent.cs:22
```

ID constraints: agent `type` matches `^[\w\-\.]+\Z`, topic `type` matches `^[\w\-\.\:\=]+\Z` (docs/design/02 - Topics.md:63-77); well-known direct-message topics are `{AgentType}:`, `{AgentType}:rpc_request={RequesterAgentType}`, `{AgentType}:rpc_response={RequestId}`, `{AgentType}:error={RequestId}` (docs/design/02 - Topics.md:105-114).

## 4. LLM / External Service Integration

Providers (one connector agent per backend in .NET; model clients plus extras in Python): OpenAI, OpenAI.V1, Anthropic, Mistral, Gemini (Google/Vertex), Ollama, AzureAIInference, LMStudio, SemanticKernel, plus OpenAI-compatible WebAPI service (`dotnet/src/AutoGen.OpenAI/Agent/OpenAIChatAgent.cs:41`, `dotnet/src/AutoGen.Anthropic/Agent/AnthropicClientAgent.cs:16`, full matrix at 03-dotnet.md:68-82). Python `autogen-ext` exposes the same surface as install extras: `anthropic`, `langchain`, `azure`, `docker`, `ollama`, `openai`, `file-surfer`, `llama-cpp`, `graphrag`, `chromadb`, `mem0`, `web-surfer`, plus `grpc` (08-python.md:45471-45560, 08-python.md:60667-60685).

Required vs optional calls: no LLM call is required to import or construct the runtime, teams, or Studio; an LLM call occurs only when an agent with a configured model client runs a task. The minimal path sets `model="gpt-4.1"` on `OpenAIChatCompletionClient` (01-overview.md:75) after `export OPENAI_API_KEY="sk-..."` (01-overview.md:61). Optional external calls: MCP tool servers (e.g. `npx @playwright/mcp@latest --headless`) (01-overview.md:92-107), Docker/Jupyter/Azure code executors (08-python.md:49648-49700), vector/memory backends (ChromaDB, Redis, Neo4j-backed Mem0, GraphRAG) (08-python.md:45471-45560), and web-surfer/file-surfer capabilities. Tests forbid real API calls and use `ReplayChatCompletionClient` as a drop-in model double, with `pytest.mark.skipif` when keys/services are missing (08-python.md:388-404).

Env vars and secrets:

| Variable | Use |
|---|---|
| `OPENAI_API_KEY` | OpenAI client auth, prerequisite for quickstarts (01-overview.md:61) |
| `AZURE_OPENAI_API_KEY` / `AZURE_OPENAI_ENDPOINT` (`ENDPOINT`) / `AZURE_OPENAI_MODEL_ID` (`MODEL_ID`) | Azure-gated .NET OpenAI tests (07-github.md:146-149) |
| `OPENAI_API_KEY` (CI) | Same .NET OpenAI-gated job alongside Azure keys (07-github.md:146-149) |
| `AGENT_HOST`, `STAY_ALIVE_ON_GOODBYE`, `GRPC_DNS_RESOLVER` | Aspire `Hello.AppHost` wiring of backend plus .NET/Python agents (05-docs.md:108) |
| `OAI_CONFIG_LIST`, `key_openai.txt`, `key_aoai.txt`, `base_aoai.txt`, `wolfram.txt` | Ignored secret files, never committed (09-top-level-files.md:231-276) |
| `AUTOGENSTUDIO_HOST` / `AUTOGENSTUDIO_PORT` | Studio startup log `Navigate to http://{AUTOGENSTUDIO_HOST}:{AUTOGENSTUDIO_PORT}` (08-python.md:85979-86040) |
| `NEO4J_AUTH` (`neo4j/password`), service ports `7474`/`7687` | Mem0 memory CI service (07-github.md:154-156) |

Model-family constants include `GPT_5`, `GPT_4O`, `O1/O3/O4`, `R1`, `GEMINI_2_5_PRO`, `CLAUDE_4_OPUS` (08-python.md:38866-38895); OpenAI request config uses `JSONSchema{name, description, schema, strict}` and `ResponseFormat{type: "text" | "json_object" | "json_schema"}` (08-python.md:59901-59940).

## 5. The Group-Chat Orchestration Pipeline

Step by step (every function with file.py:line as given in the wiki chunk citations):

1. Construct model client: `OpenAIChatCompletionClient(model="gpt-4.1")` in `python/packages/autogen-ext/src/autogen_ext/models/` (01-overview.md:75; client area 08-python.md:59901-59940). Requires `pip install -U "autogen-agentchat" "autogen-ext[openai]"` (01-overview.md:45).
2. Construct chat agents: `AssistantAgent("assistant", model_client=model_client)` in `python/packages/autogen-agentchat/src/autogen_agentchat/agents/_assistant_agent.py` (01-overview.md:76; module index 08-python.md:21703); specialist variant adds `system_message="You are a math expert."`, `description="A math expert assistant."`, `model_client_stream=True` (01-overview.md:144-150). Alternatives: `CodeExecutorAgent`, `MessageFilterAgent`, `SocietyOfMindAgent`, `UserProxyAgent` (08-python.md:21703-21708).
3. Attach tools/workbench: `McpWorkbench(server_params)` with `StdioServerParams(command="npx", args=["@playwright/mcp@latest", "--headless"])` in `python/packages/autogen-ext/src/autogen_ext/tools/mcp/_workbench.py` (01-overview.md:102-109; symbols 08-python.md:64472-64520); or wrap sub-agents as tools via `AgentTool(math_agent, return_value_as_last_message=True)` in `python/packages/autogen-agentchat/src/autogen_agentchat/tools/` (01-overview.md:151-160). Set `max_tool_iterations=10`, `model_client_stream=True` on the parent (01-overview.md:114-115, 01-overview.md:164-168).
4. Compose team: `RoundRobinGroupChat`, `SelectorGroupChat`, `Swarm` in `python/packages/autogen-agentchat/src/autogen_agentchat/teams/_group_chat/` (08-python.md:24547-24557); or preset `MagenticOne(MagenticOneGroupChat)` in `python/packages/autogen-ext/src/autogen_ext/teams/magentic_one.py:62580` (08-python.md:62580) integrating `FileSurfer`, `MultimodalWebSurfer`, `MagenticOneCoderAgent` via `create_default_code_executor(work_dir)` in `python/packages/autogen-ext/src/autogen_ext/code_executors/` (08-python.md:49675, 08-python.md:62562-62620).
5. Run task: `await agent.run(task="Say 'Hello World!'")` / `await agent.run_stream(task=...)` consumed by `Console(agent.run_stream(...))` in `python/packages/autogen-agentchat/src/autogen_agentchat/ui/_console.py` (01-overview.md:77, 01-overview.md:117; UI helpers 08-python.md:27894-27940). Distributed samples instead start `GrpcWorkerAgentRuntimeHost(address="localhost:50051")` with `start()` / `stop_when_signal()` / `stop()` in `python/samples/` (08-python.md:121195-121330).
6. Terminate and collect: group-chat manager evaluates `TerminationCondition` subclasses (`MaxMessageTermination`, `TextMentionTermination`, `StopMessageTermination`, `TokenUsageTermination`, `HandoffTermination`, `TimeoutTermination`, `ExternalTermination`, `SourceMatchTermination`, `TextMessageTermination`, `FunctionCallTermination`, `FunctionalTermination`) in `python/packages/autogen-agentchat/src/autogen_agentchat/conditions/` (08-python.md:23732-23760), returning `TaskResult{messages, stop_reason}` (08-python.md:23426-23431) / Studio `TeamResult{task_result, usage, duration}` in `python/packages/autogen-studio/autogenstudio/datamodel/` (08-python.md:82566-82569); reset via `await cond.reset()` (08-python.md:23558-23600).
7. Persist and serve: Studio `init_managers(database_uri, config_dir, app_root)` then FastAPI lifespan serving routes `gallery/mcp/runs/sessions/teams/validation/ws` in `python/packages/autogen-studio/autogenstudio/web/` (08-python.md:85979-86040, 08-python.md:86000-86010); evaluate offline with `autogenbench run/tabulate/lint` over `benchmarks/GAIA` and `benchmarks/HumanEval` in `python/packages/agbench/` (08-python.md:17921-21634, 08-python.md:20240-20270).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `python/packages/autogen-core/src/autogen_core/_agent_id.py` | Agent identity | `AgentId(type, key)` distributed address (08-python.md:32844-32851) |
| `python/packages/autogen-core/src/autogen_core/_topic.py` | Topic scope | `TopicId(type, source)` broadcast scope, `from_str` parser (08-python.md:37119-37160) |
| `python/packages/autogen-core/src/autogen_core/_agent.py` (+ `_base_agent.py`, `_routed_agent.py`) | Agent base | `Agent`/`BaseAgent`/`RoutedAgent`, `@handles`, `MessageHandler` protocol (08-python.md:32621-32631, 08-python.md:33423-33460) |
| `python/packages/autogen-core/src/autogen_core/models/` | Model interface | `ChatCompletionContext`, `ModelFamily` constants, client-agnostic completion types (08-python.md:38526, 08-python.md:38866-38895) |
| `python/packages/autogen-agentchat/src/autogen_agentchat/agents/_assistant_agent.py` | Chat agent | `AssistantAgent` task runner used in all quickstarts (01-overview.md:76, 08-python.md:21703) |
| `python/packages/autogen-agentchat/src/autogen_agentchat/teams/_group_chat/` | Orchestration | `BaseGroupChat`, `RoundRobinGroupChat`, `SelectorGroupChat`, `Swarm` (08-python.md:24547-24557) |
| `python/packages/autogen-agentchat/src/autogen_agentchat/conditions/` | Stop logic | 11 termination conditions, composable with `\|`/`&` (08-python.md:23732-23760) |
| `python/packages/autogen-ext/src/autogen_ext/models/openai/` | LLM client | `OpenAIChatCompletionClient`, `JSONSchema`/`ResponseFormat` configs (01-overview.md:75, 08-python.md:59901-59940) |
| `python/packages/autogen-ext/src/autogen_ext/tools/mcp/` | Tool bridge | `McpWorkbench`, `StdioServerParams`, adapters, `mcp_server_tools` (01-overview.md:97-113, 08-python.md:64472-64520) |
| `python/packages/autogen-ext/src/autogen_ext/runtimes/grpc/` | Distribution | `GrpcWorkerAgentRuntime`, host/servicer, proto fixup for 8 generated files (08-python.md:60669-60671, 08-python.md:17887-17915) |
| `python/packages/autogen-studio/autogenstudio/cli.py` | Studio entry | `ui(host, port, workers, reload, docs, appdir, database_uri, ...)` Typer command (08-python.md:81380-81395) |
| `python/packages/autogen-studio/autogenstudio/web/app.py` | Studio server | FastAPI lifespan, `init_managers`, route registration (08-python.md:85979-86040) |
| `protos/agent_worker.proto` | Wire contract | `AgentId`, `Payload`, `RpcRequest/Response`, subscriptions, `Message`, `AgentRpc` service (protos/agent_worker.proto:19-142) |
| `protos/cloudevent.proto` | Event envelope | `CloudEvent{id, source, spec_version, type, attributes, data}` + 7-variant attribute union (protos/cloudevent.proto:168-204) |
| `dotnet/src/AutoGen.Core/Agent/IAgent.cs` | Legacy contract | `IAgent.GenerateReplyAsync` core abstraction (dotnet/src/AutoGen.Core/Agent/IAgent.cs:22) |
| `dotnet/src/Microsoft.AutoGen/Core/InProcessRuntime.cs` | New runtime | In-process queue, publish fan-out, point-to-point send (dotnet/src/Microsoft.AutoGen/Core/InProcessRuntime.cs:14) |
| `dotnet/src/Microsoft.AutoGen/Core.Grpc/GrpcAgentRuntime.cs` | Dist runtime | gRPC router, protobuf serialization registry (dotnet/src/Microsoft.AutoGen/Core.Grpc/GrpcAgentRuntime.cs:63) |
| `python/pyproject.toml` + `python/shared_tasks.toml` | Workspace build | `uv` members/sources, `poe` format/lint/test/mypy/pyright/docs tasks (08-python.md:116230-116240, 08-python.md:250-260) |
| `docs/design/02 - Topics.md` | Design spec | `TopicId`/`AgentId` grammar, subscription semantics, well-known topics (docs/design/02 - Topics.md:53-114) |
| `.github/workflows/checks.yml` | Python CI | Format/lint/mypy/pyright/test/grpc/docs/proto-drift gates (07-github.md:101-116) |

## 7. Dependencies

Required first (runtime):

| Package | Version constraint | Purpose |
|---|---|---|
| `autogen-core` | `==0.7.5` (as dependency of `autogen-agentchat`, `autogen-ext`) | Runtime, messaging, model/tool/memory interfaces (08-python.md:21635-21660, 08-python.md:45471-45500) |
| `pydantic` | `<3.0.0,>=2.10.0` | `ComponentModel`/state/message validation in `autogen-core` (08-python.md:32525-32560) |
| `protobuf` | `~=5.29.3` | gRPC/CloudEvent serialization in `autogen-core` (08-python.md:32525-32560) |
| `typing-extensions` | (unpinned in chunk) | Typing backports for `autogen-core` (08-python.md:32525-32560) |
| `pillow` | (unpinned in chunk) | Image content support in `autogen-core` (08-python.md:32525-32560) |
| `opentelemetry-api` | (unpinned in chunk) | Tracing/telemetry in `autogen-core` (08-python.md:32525-32560) |
| `jsonref` | (unpinned in chunk) | JSON-schema resolution in `autogen-core` (08-python.md:32525-32560) |
| `fastapi[standard]` | (unpinned in chunk) | Studio web server (08-python.md:113241-113290) |
| `sqlmodel` | (unpinned in chunk) | Studio ORM / session/run storage (08-python.md:113241-113290) |
| `psycopg` | (unpinned in chunk) | PostgreSQL driver for Studio (08-python.md:113241-113290) |
| `alembic` | (unpinned in chunk) | Studio DB migrations / `upgrade_database` (08-python.md:81386-81395, 08-python.md:113241-113290) |
| `typer` | (unpinned in chunk) | Studio `ui` CLI parsing (08-python.md:81380-81395) |
| `mcp` | `>=1.11.0` | MCP workbench/server integration in Studio and ext (08-python.md:113241-113290) |
| `Microsoft.AutoGen.Contracts` | `--version 0.4.0-dev.1` | .NET agent/runtime contracts install (05-docs.md:81) |
| `Microsoft.AutoGen.Core` | `--version 0.4.0-dev.1` | .NET in-process runtime install (05-docs.md:81) |

Optional extras / provider-gated:

| Package | Version constraint | Purpose |
|---|---|---|
| `autogen-ext[openai]` | extra `openai` | OpenAI model client for quickstarts (01-overview.md:45, 08-python.md:203) |
| `autogen-ext[magentic-one]` | extra `magentic-one` | Magentic-One team preset deps (08-python.md:62562-62620) |
| `autogen-ext[anthropic\|langchain\|azure\|docker\|ollama\|file-surfer\|llama-cpp\|graphrag\|chromadb\|mem0\|web-surfer]` | extras | Per-backend clients, executors, memory, browsing (08-python.md:45471-45560) |
| `SemanticKernel` (NuGet, central) | `1.45.0` | .NET SemanticKernel agent/hosting (dotnet/Directory.Packages.props:1) |
| `Microsoft.Extensions.AI` | `9.5.0` | .NET MEAI hosting extensions (dotnet/Directory.Packages.props:1) |
| `Orleans` | `9.0.1` | .NET distributed gateway registry/state (dotnet/Directory.Packages.props:1) |
| `Grpc` | `2.67.0` | .NET gRPC runtime transport (dotnet/Directory.Packages.props:1) |
| `OpenAI` (NuGet) | `2.2.0-beta.4` | .NET OpenAI connector client (dotnet/Directory.Packages.props:1) |

Dev/build pins: `requires-python = ">=3.10"` for core packages (`>=3.9` for Studio package meta) (08-python.md:32525-32560, 08-python.md:113241-113290); .NET SDK pinned to `9.0.100` `latestFeature` (`dotnet/global.json:3`); test frameworks `xunit 2.9.2` plus FluentAssertions/ApprovalTests (dotnet/Directory.Packages.props:1).

## 8. CLI / Usage Surface

Entry points:

| Entry | Command | Effect |
|---|---|---|
| Python quickstart | `pip install -U "autogen-agentchat" "autogen-ext[openai]"` | Installs AgentChat plus OpenAI client (01-overview.md:45) |
| Studio install | `pip install -U "autogenstudio"` | Installs no-code GUI (01-overview.md:54) |
| Studio serve | `autogenstudio ui --port 8080 --appdir ./my-app` | Serves GUI at `http://localhost:8080` (01-overview.md:196) |
| Studio CLI (code) | `ui(host="127.0.0.1", port=8081, workers=1, reload=False, ...)` | Typer `ui` with `--docs/--appdir/--database_uri/--auth_config/--upgrade_database` (08-python.md:81380-81395) |
| Legacy v0.2 | `pip install autogen-agentchat~=0.2` | Pins pre-rewrite line (09-top-level-files.md:368) |
| Magentic-One preset | `pip install "autogen-ext[magentic-one]"` | Installs Magentic-One team deps (08-python.md:62562-62620) |
| Bench | `autogenbench run \| tabulate \| lint \| remove_missing` | Runs `run_cli`/`tabulate_cmd`/`lint_cli`/`remove_missing_cmd` over GAIA/HumanEval (08-python.md:20240-20270) |
| Dev checks | `uv sync --all-extras`, `poe check`, `poe format`, `poe lint`, `poe test`, `poe mypy`, `poe pyright`, `poe docs-build`, `poe samples-code-check` | Workspace bootstrap and full validation (08-python.md:215-262) |
| .NET install | `dotnet add package Microsoft.AutoGen.Contracts --version 0.4.0-dev.1` | Adds contracts package (05-docs.md:81) |
| .NET docs serve | `dotnet tool restore` then `dotnet tool run docfx ../docs/dotnet/docfx.json --serve` | Serves .NET site at `http://localhost:8080`, requires dotnet 8.0+ (05-docs.md:80) |
| gRPC sample host | `GrpcWorkerAgentRuntimeHost(address="localhost:50051")` + `start()` | Starts Python worker host sample (08-python.md:121200) |

Env-var table: see Section 4 (`OPENAI_API_KEY`, `AZURE_OPENAI_*`, `AGENT_HOST`/`STAY_ALIVE_ON_GOODBYE`/`GRPC_DNS_RESOLVER`, `AUTOGENSTUDIO_HOST`/`PORT`, `NEO4J_AUTH`).

Config tables:

| Config | Fields |
|---|---|
| `ConversableAgentConfig` | `FunctionContracts`, `ConfigList`, `Temperature = 0.7f`, `Timeout` (dotnet/src/AutoGen/ConversableAgentConfig.cs:9) |
| `OpenAIConfig` / `AzureOpenAIConfig` / `LMStudioConfig` | `(apiKey, modelId)` / endpoint-deployment-key / `(host, port, modelName)` or `(uri, modelName)` (dotnet/src/AutoGen/OpenAIConfig.cs:11, dotnet/src/AutoGen/LMStudioConfig.cs:16) |
| `GenerateReplyOptions` | `Temperature`, `MaxToken`, `StopSequence`, `Functions`, `OutputSchema` (dotnet/src/AutoGen.Core/Agent/IAgent.cs:14) |
| `GroupChatOptions` | `GroupChatTopicType`, `OutputTopicType`, `TerminationCondition`, `MaxTurns`, `Participants` (dotnet/src/Microsoft.AutoGen/AgentChat/GroupChat/GroupChatOptions.cs:28) |
| `ComponentModel` | `provider`, `component_type`, `version`, `component_version`, `description`, `label`, `config` (08-python.md:34070-34090) |
| Azure pipeline params | `build_configuration=Release`, `version_suffix=dev.$(Build.BuildNumber)`, `codesign=false`, `publish_nightly=true`, `publish_nuget=false` (08-azure.md:16-27) |

## 9. Extensibility Points

| Extension | Where to extend |
|---|---|
| New chat agent | Subclass `BaseChatAgent` / `ChatAgent` in `python/packages/autogen-agentchat/src/autogen_agentchat/agents/` (siblings `_assistant_agent.py`, `_code_executor_agent.py`, `_user_proxy_agent.py`) (08-python.md:21703-21708) |
| New team orchestration | Subclass `BaseGroupChat` / `GroupChatBase<TManager>` in `python/packages/autogen-agentchat/src/autogen_agentchat/teams/_group_chat/` or `dotnet/src/Microsoft.AutoGen/AgentChat/GroupChat/GroupChatBase.cs:58` (08-python.md:24547, 03-dotnet.md:104) |
| New stop rule | Subclass `TerminationCondition` in `python/packages/autogen-agentchat/src/autogen_agentchat/conditions/`; combine with `\|`/`&` (08-python.md:23558-23600) |
| New model client | Implement `ChatCompletionContext`/`ComponentBase` client in `python/packages/autogen-ext/src/autogen_ext/models/` (per-provider subpackage) (08-python.md:38526, 08-python.md:59901-59940) |
| New tool / workbench | Implement `BaseTool` / workbench in `python/packages/autogen-ext/src/autogen_ext/tools/` (e.g. `PythonCodeExecutionTool` at 08-python.md:63337) or MCP adapter (`StdioMcpToolAdapter`, `SseMcpToolAdapter`, `StreamableHttpMcpToolAdapter`) (08-python.md:64472-64520) |
| New code executor | Implement `CodeExecutor` (`CodeBlock{code, language}` -> `CodeResult{exit_code, output}`) in `python/packages/autogen-core/src/autogen_core/code_executor/` (08-python.md:37406-37427) or `autogen-ext/code_executors/{docker,local,jupyter,azure}` (08-python.md:49648-49700) |
| New memory backend | Implement memory interface (`MemoryContent`, `MemoryMimeType`) in `python/packages/autogen-ext/src/autogen_ext/memory/` (e.g. `_chromadb.py`, `_mem0.py`, `_redis_memory.py`) (08-python.md:38130-38160) |
| New .NET provider | Add `IStreamingAgent` + `*MessageConnector` pair under `dotnet/src/AutoGen.<Provider>/` following `OpenAIChatAgent` + `OpenAIChatRequestMessageConnector` (dotnet/src/AutoGen.OpenAI/Agent/OpenAIChatAgent.cs:55) |
| Type-safe .NET functions | Annotate methods with `[Function]` in `dotnet/src/AutoGen.Core/Function/FunctionAttribute.cs:13`; extend `FunctionCallMiddleware` / `FunctionCallGenerator` for schema/execution changes (dotnet/src/AutoGen.Core/Middleware/FunctionCallMiddleware.cs:50) |
| New runtime transport | Implement `IAgentRuntime` (`SendMessageAsync`/`PublishMessageAsync`) alternative to `InProcessRuntime`/`GrpcAgentRuntime` in `dotnet/src/Microsoft.AutoGen/Core/` (dotnet/src/Microsoft.AutoGen/Core/InProcessRuntime.cs:14, dotnet/src/Microsoft.AutoGen/Core.Grpc/GrpcAgentRuntime.cs:63) |
| Studio routes/storage | Add route in `python/packages/autogen-studio/autogenstudio/web/routes/` (`gallery/mcp/runs/sessions/teams/validation/ws`) or manager in `web/managers/connection.py`; extend `datamodel/` + `database/schema_manager.py` (08-python.md:86000-86010) |
| New benchmark | Add scenario under `python/packages/agbench/benchmarks/{GAIA,HumanEval}/` with `Templates/`, `Scripts/`, `config.yaml`, `ENV.yaml` (08-python.md:17921-21634) |

## 10. Limitations and Gotchas

- **Maintenance mode, no new features.** The repo `will not receive new features or enhancements and is community managed` with new work directed to Microsoft Agent Framework (01-overview.md:29-31); pinning to it incurs migration debt.
- **Studio is explicitly not production-ready.** It `lacks deployed-app authentication/security` for production use (01-overview.md:186-190); default `ui` binds `127.0.0.1:8081` with `workers=1` (08-python.md:81382-81384), so exposing it requires an external auth/proxy layer.
- **Non-in-process .NET messages must be Protobuf.** Outside `InProcessRuntime`, message types must be compiled `.proto` contracts via `Grpc.Tools` (`<Protobuf Include="messages.proto" GrpcServices="Client;Server" ... />`), e.g. `message TextMessage { string Source = 1; string Content = 2; }` (05-docs.md:113); plain C# classes silently do not cross the gRPC boundary.
- **No-self-delivery default.** `Publishing to a topic the sender subscribes to is not delivered to self by default`; opt-in requires `DeliverToSelf = true` (`TopicSubscription`) or `UseInProcessRuntime(deliverToSelf: true)` (05-docs.md:112, 05-docs.md:96-105); tutorials that expect echo fail without it.
- **MCP servers are trusted-code execution.** `Only connect to trusted MCP servers as they may execute commands in your local environment or expose sensitive information` (01-overview.md:123-124); the Playwright quickstart shells out via `npx` (01-overview.md:103).
- **Two incompatible .NET generations coexist.** Legacy `AutoGen.*` (0.2-derived, to be deprecated) and new `Microsoft.AutoGen.*` (`APIs are not yet stable`) share the solution (dotnet/README.md:1); `VersionPrefix=0.4.0` vs `VersionPrefixForAutoGen0_2=0.2.3` versioning and `IsPackable=false` by default complicate packaging (dotnet/eng/MetaInfo.props:5, dotnet/Directory.Build.props:14).
- **Responsible-AI scope is research-only.** `AutoGen is an open-source library under active development and intended for use for research purposes` (09-top-level-files.md:538) with documented `Data Biases`, `Lack of Contextual Understanding`, `Content Harms`, and multi-agent amplifications for privacy/accountability/code-execution security (09-top-level-files.md:557-571); Docker execution, human confirmation, and GPT-4o-provider filters are prescribed, not enforced (09-top-level-files.md:574-577).

## 11. How It Compares to Alternatives

- **Microsoft Agent Framework (MAF).** The declared enterprise-ready successor: production release with stable APIs, long-term support, multi-provider models, and A2A/MCP cross-runtime interop (01-overview.md:33); AutoGen users are told to start there or migrate via the official migration guide (01-overview.md:31).
- **Semantic Kernel (Microsoft).** Single-agent/kernel-plugin framework with `KernelPluginMiddleware` and `SemanticKernelAgent`/`SemanticKernelChatCompletionAgent` bridged into AutoGen as one provider among many, plus `SemanticKernelHostingExtensions`/`QdrantOptions` hosting (03-dotnet.md:81-82, 03-dotnet.md:106); use when the unit is a kernel with plugins rather than a team of conversing agents.
- **LangChain / LangGraph.** Ecosystem for chains plus explicit state-graph orchestration; AutoGen treats LangChain as an install extra (`autogen-ext[langchain]`-class integration surface) (08-python.md:45471-45560) rather than the orchestration core, and instead expresses control as group-chat managers plus composable termination conditions (`RoundRobin`/`Selector`/`Swarm`, `MaxMessage`/`Handoff`/`TokenUsage`) (08-python.md:24547-24557, 08-python.md:23732-23760).
- **CrewAI.** Role-based crew/task abstraction for rapid role-delegation prototypes; AutoGen covers the same pattern via `AssistantAgent(system_message="You are a math expert.")` plus `AgentTool(return_value_as_last_message=True)` delegation (01-overview.md:144-167) but adds a distributed event bus (`AgentRpc.OpenChannel`/`OpenControlChannel`, `RegisterAgent`/`AddSubscription`) with Protobuf/CloudEvent contracts for cross-language workers (protos/agent_worker.proto:135-142).

Positioning sentence: AutoGen is the experimental multi-agent orchestration laboratory — richest in team topologies, mixed-language runtimes, and Studio/Bench tooling — now frozen in maintenance mode, with durable production bets redirected to Microsoft Agent Framework and narrower single-framework needs better served by Semantic Kernel, LangGraph, or CrewAI.

## Appendix: Selected Code Snippets

1. Python Hello World agent (`01-overview.md:70-80`):

```python
import asyncio (01-overview.md:70)
from autogen_agentchat.agents import AssistantAgent (01-overview.md:71)
from autogen_ext.models.openai import OpenAIChatCompletionClient (01-overview.md:72)
async def main() -> None: (01-overview.md:74)
    model_client = OpenAIChatCompletionClient(model="gpt-4.1") (01-overview.md:75)
    agent = AssistantAgent("assistant", model_client=model_client) (01-overview.md:76)
    print(await agent.run(task="Say 'Hello World!'")) (01-overview.md:77)
    await model_client.close() (01-overview.md:78)
asyncio.run(main()) (01-overview.md:80)
```

2. `AgentRpc` gRPC service (`protos/agent_worker.proto:135-142`):

```proto
service AgentRpc {
    rpc OpenChannel (stream Message) returns (stream Message);
    rpc OpenControlChannel (stream ControlMessage) returns (stream ControlMessage);
    rpc RegisterAgent(RegisterAgentTypeRequest) returns (RegisterAgentTypeResponse);
    rpc AddSubscription(AddSubscriptionRequest) returns (AddSubscriptionResponse);
    rpc RemoveSubscription(RemoveSubscriptionRequest) returns (RemoveSubscriptionResponse);
    rpc GetSubscriptions(GetSubscriptionsRequest) returns (GetSubscriptionsResponse);
}
```

3. Legacy .NET conversable-agent usage (`dotnet/README.md:27-46` via 03-dotnet.md:57-66):

```csharp
var gpt35Config = new OpenAIConfig(openAIKey, "gpt-3.5-turbo"); // dotnet/README.md:27
var assistantAgent = new AssistantAgent(name: "assistant", systemMessage: "...",
    llmConfig: new ConversableAgentConfig { Temperature = 0, ConfigList = [gpt35Config] })
    .RegisterPrintMessage();                                    // dotnet/README.md:29
var userProxyAgent = new UserProxyAgent(name: "user", humanInputMode: HumanInputMode.ALWAYS)
    .RegisterPrintMessage();                                    // dotnet/README.md:40
await userProxyAgent.InitiateChatAsync(receiver: assistantAgent, message: "...", maxRound: 10); // dotnet/README.md:46
```

4. .NET minimal event-driven agent and app (`docs/dotnet/core/index.md:344-375` via 05-docs.md:84-106):

```csharp
public class MyAgent : BaseAgent, IHandle<MyMessage>
{
    public async ValueTask HandleAsync(MyMessage item, MessageContext context)
    {
        // ...logic here...
    }
}
AgentsAppBuilder appBuilder = new AgentsAppBuilder()
    .UseInProcessRuntime(deliverToSelf: true)
    .AddAgent<HelloAgent>("HelloAgent");
var app = await appBuilder.BuildAsync();
await app.PublishMessageAsync(new NewMessageReceived
{
    Message = "Hello from .NET"
}, new TopicId("HelloTopic"));
await app.WaitForShutdownAsync();
```
