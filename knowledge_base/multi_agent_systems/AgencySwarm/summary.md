# Technical Analysis: VRSEN/agency-swarm

**Repository:** https://github.com/VRSEN/agency-swarm
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Problem space: building multi-agent LLM applications where single-agent prompts do not scale to role separation, delegation, and reusable tooling. Ad-hoc orchestration leads to entangled prompts, ungoverned agent-to-agent calls, and lost conversation state across sessions.

How the repo addresses it: Agency Swarm is a framework for building multi-agent applications that leverages and extends the OpenAI Agents SDK to create, orchestrate, and manage collaborative swarms of AI agents (`README.md:9`). It models an automation as an organization: distinct agent roles (e.g. CEO, Virtual Assistant, Developer) with tailored instructions, tools, and capabilities (`README.md:26-28`), explicit directional `communication_flows` on the `Agency` enforced through a dedicated `send_message` tool (`README.md:29`), Pydantic type-safe tools compatible with `FunctionTool` (`README.md:26-28`), and conversation persistence via caller-supplied `load_threads_callback` / `save_threads_callback` (`README.md:30`). v1.x targets the OpenAI Agents SDK + Responses API (`README.md:42-43`). The framework continues Arsenii Shatokhin (aka VRSEN)'s vision of simplifying AI-agency creation around real-world organizational structures (`README.md:11`).

Primary user: a Python developer (Python 3.12+, `README.md:48`) building production multi-agent systems on OpenAI models (natively GPT-5 family, GPT-4o, etc.) or third-party models via LiteLLM, who installs with `pip install -U agency-swarm` (`README.md:39`) and iterates via starter template, `OPENAI_API_KEY` setup, `@function_tool`/`BaseTool`/`ToolFactory` tools, `Agent` roles, `Agency` with `communication_flows`, and `copilot_demo()`/`tui()`/`get_response` (`README.md:60`, `README.md:62-63`, `README.md:69`, `README.md:132`, `README.md:169`, `README.md:184-208`).

## 2. High-Level Architecture

```
User / API client / TUI / Copilot UI / Realtime WS
        │
        ▼
     Agency ──► communication_flows ──► SendMessage / Handoff tools
        │                │
        ▼                ▼
   Agent (agents.Agent  ThreadManager / MessageStore
   subclass + Runner) ──► flat messages keyed by
        │                agent / callerAgent
        ▼
   Tools: BaseTool / FunctionTool /
   MCP / HostedMCP / OpenAPI / built-ins
        │
        ▼
   OpenAI Agents SDK + Responses API
   (optionally via LiteLLM router)
        │
        ▼
   Persistence callbacks / FastAPI / MCP server /
   logs / visualization HTML
```

Data-flow narrative:

1. Definition: developer defines `Agent(name, instructions, tools, files_folder, schemas_folder, model)` entries (`README.md:133-146`) and an `Agency(ceo, communication_flows=[ceo > dev, ...], shared_instructions=...)` where the positional agent is the entry point and `>` defines allowed initiation direction (`README.md:169-180`). `Agency.__init__` registers entry points, normalizes flows via `parse_agent_flows` / `normalize_parse_agent_flows_result`, applies shared instructions/tools/folders/MCP servers, and wires thread management (`src/agency_swarm/agency/core.py:434-451`, `src/agency_swarm/agency/setup.py:1198-1200`, `src/agency_swarm/agency/setup.py:1301-1335`, `src/agency_swarm/agency/flow_compat.py:560-566`).
2. Invocation: user call enters `Agency.get_response`, which resolves the recipient (default first entry point), merges OAuth/hook context, attaches persistent MCP servers, and delegates to `target_agent.get_response` (`src/agency_swarm/agency/core.py:394-411` summary at `08-src.md:968-1055`). Programmatic paths are async `await agency.get_response(...)` (recommended) or `agency.get_response_sync(...)`, plus `agency.get_response_stream(message)` for SSE deltas (`README.md:184-211`, `examples/streaming.py:4084`).
3. Execution: each `Agent(BaseAgent[MasterContext])` (`src/agency_swarm/agent/core.py:3416-3429`) runs stateless per-run via `AgencyContext`/`MasterContext` (`src/agency_swarm/context.py:8484-8503`) through a framework `Runner(SDKRunner)` subclass that preserves system-reminder boundaries (`src/agency_swarm/agent/runner.py:6256-6257`). Model defaults to `FRAMEWORK_DEFAULT_MODEL = "gpt-6-luna"` (`src/agency_swarm/agent/constants.py:2415`).
4. Inter-agent delegation: the running agent calls synchronous `SendMessage(FunctionTool)` with `recipient_agent`/`message`/`additional_instructions` schema (`src/agency_swarm/tools/send_message.py:21452-21477`, `src/agency_swarm/tools/send_message.py:21506-21533`) or `Handoff` for control transfer. Threads are per-pair slices of a shared flat `MessageStore`/`ThreadManager` keyed by `agent`/`callerAgent` (`src/agency_swarm/utils/thread.py:29979-30003`, `src/agency_swarm/utils/thread.py:30118-30193`); `callerAgent=None` selects the shared user thread (`src/agency_swarm/utils/thread.py:29979-30145`).
5. Side effects and serving: tool runs (`BaseTool`, `FunctionTool`, MCP, OpenAPI, built-ins), attachments (`AttachmentManager`, `AgentFileManager`), guardrails/reminders/hooks, and usage tracking execute around the model loop; results return as `RunResult.final_output` or stream events. Serving layers expose the same agency via `run_fastapi` (`src/agency_swarm/integrations/fastapi.py:8853-8871`), `run_mcp`, `run_realtime`, TUI/copilot demos (`src/agency_swarm/ui/demos/agentswarm_cli.py:23514-23900`), and `visualize()` ReactFlow output (`src/agency_swarm/agency/visualization.py:1459-1566`).

Persistent state lives outside the `Agency` object: run-scoped data on `MasterContext` accessed via `.get`/`.set` without placing data in messages (`docs/additional-features/agency-context.mdx:29`), conversation history in `ThreadManager`/`MessageStore` only persisted if the caller supplies `load_threads_callback`/`save_threads_callback` for DB/file storage (`README.md:30`), per-run `context_override` dicts carried forward via `response.context_wrapper.context.user_context` (`05-docs.md:53-62`), reminder resume state via `run_state_to_json`/`run_state_from_json` on `agency_swarm.Runner` (`05-docs.md:3725-3735`), MCP OAuth tokens under `~/.agency-swarm/mcp-tokens/` or `$AGENCY_SWARM_MCP_CACHE_DIR` (`08-src.md:489-490`), and file-search vector-store/file caches (`.agency_swarm/`, `*_vs_*` ignored per `.gitignore:181-204`).

## 3. The Agency Swarm: Agents, Agency and Communication Flows

Representation: code-first composition, not YAML. An `Agent` is a subclass of the SDK agent carrying framework folders, reminders, guardrails, and voice settings; an `Agency` is an orchestrator over registered `Agent` instances plus a parsed flow graph; a flow edge is a `(sender, receiver[, tool_class])` tuple or `AgentFlow` chain built with `>`/`<` operators. `AgentFlow` represents a flow of agents created with the `>` or `<` operators (`src/agency_swarm/agent/agent_flow.py:1993-1999`).

Named kinds/types with file:line:

- `Agency` orchestrator class: `class Agency:` docstring "Orchestrates a collection of `Agent` instances based on a communication flow." (`src/agency_swarm/agency/core.py:394`).
- `CommunicationFlowEntry = tuple[Agent, Agent] | tuple[AgentFlow, type] | tuple[Agent, Agent, type] | tuple[Agent, Agent, list[type] | tuple[type, ...]] | AgentFlow` (`src/agency_swarm/agency/flow_compat.py:560-599`), normalized by `parse_agent_flows(agency, communication_flows)` and `normalize_parse_agent_flows_result(result)` (`src/agency_swarm/agency/setup.py:1198-1213`).
- `Agent(BaseAgent[MasterContext])`: "Agency Swarm Agent: Extends the base `agents.Agent` with capabilities for multi-agent collaboration within an `Agency`." (`src/agency_swarm/agent/core.py:3416-3429`).
- `AgentFlow` chain builder via `>`/`<` (`src/agency_swarm/agent/agent_flow.py:2004-2050`).
- `SendMessage(FunctionTool)`: "Use this tool to facilitate direct, synchronous communication between specialized agents within your agency." (`src/agency_swarm/tools/send_message.py:21452-21494`), schema keys `recipient_agent`, `message`, `additional_instructions` with `required: ["recipient_agent", "message", "additional_instructions"]` and `additionalProperties: False` (`08-src.md:21506-21533`). Subclass extension via `ExtraParams` / `extra_params_model` / inline fields (`08-src.md:21535-21576`).
- `Handoff` transfer class with `add_reminder` flag and per-agent `handoff_reminder` (default `Transfer completed. You are {recipient_agent_name}. Please continue the task.`, `08-src.md:3493-3494`); `NoReminderHandoff` sets `add_reminder = False` (`examples/handoffs.py:2099`).
- `MasterContext` dataclass: shared context passed around during runs with `thread_manager`, `agents: dict[str, Agent]`, `user_context`, `agent_runtime_state`, `current_agent_name`, `shared_instructions` plus `get(key, default)`/`set(key, value)` (`src/agency_swarm/context.py:8484-8503`, `08-src.md:8483-8524`).
- `AgencyContext` wrapper with `agency_instance`, `thread_manager`, `runtime_state: AgentRuntimeState`, callbacks, `shared_instructions` (`src/agency_swarm/agent/context_types.py:2501-2568`); `AgentRuntimeState` with `tool_concurrency_manager`, `subagents`, `send_message_tools`, OAuth MCP caches, `pending_per_thread`, `handoffs`, `pending_lock` (`08-src.md:2500-2538`).
- `MessageStore` dataclass ("Flat storage for all messages across all agents.") and `ThreadManager` ("Manages flat message storage with persistence.") with `ThreadLoadCallback = Callable[[], list[TResponseInputItem]]` / `ThreadSaveCallback = Callable[[list[TResponseInputItem]], None]` (`src/agency_swarm/utils/thread.py:29979-30145`).
- `BaseTool(BaseModel, ABC, metaclass=BaseToolMeta)` with `ToolConfig(strict=False, one_call_at_a_time)` (`src/agency_swarm/tools/base_tool.py:19084-19018`, `08-src.md:18995-19017`).
- `SystemReminder` / `AfterEveryUserMessage` / `EveryNToolCalls` dataclasses (`src/agency_swarm/reminders.py:18050-18104`).
- `CompositeRunHooks` / `PersistenceHooks` SDK hook adapters (`src/agency_swarm/hooks.py:8543-8648`).
- `AgencySession(SessionABC)` with `session_id = f"{agent.name}:{sender_name or 'user'}"` (`src/agency_swarm/agent/agency_session.py:1815-1830`).

Key queries (how to inspect the structure at runtime):

- `agency.get_agency_graph(include_tools=True)` / `agency.visualize(output_file="agency_visualization.html", include_tools=True, open_browser=True)` emit a ReactFlow graph (`08-src.md:1459-1640`, `examples/agency_visualization.py:239`).
- `thread_manager.get_conversation_history(agent, caller_agent)`, `get_all_messages()`; debug helpers `print_history`, `iter_agent_messages`, `iter_send_message_calls` inspect `thread_manager.get_all_messages()` and `send_message*` calls (`examples/utils.py:4525`).
- `extract_vector_store_citations(response)` for file-search grounding (`examples/agent_file_storage.py:439`).

Verbatim snippet (flow definition):

```python
agency = Agency(
    ceo,  # CEO will be the entry point for communication with the user
    communication_flows=[
        ceo > dev,  # CEO can initiate communication with Developer
        ceo > va,  # CEO can initiate communication with Virtual Assistant
        dev > va,  # Developer can initiate communication with Virtual Assistant
    ],
    shared_instructions="agency_manifesto.md",  # shared instructions for all agents
)
```
(`README.md:169-180`.)

## 4. LLM / External Service Integration

Providers: native OpenAI (GPT-5 family, GPT-4o, etc., `README.md:48-52`) through the OpenAI Agents SDK + Responses API (`README.md:42-43`); third-party models through LiteLLM router strings (`litellm/...`) or a LiteLLM proxy via `AsyncOpenAI(base_url=...)` + `OpenAIChatCompletionsModel` (`05-docs.md:2362-2367`, `05-docs.md:2495-2516`); Azure OpenAI via `AsyncAzureOpenAI(api_key, azure_endpoint, api_version)` + `OpenAIChatCompletionsModel(model="<deployment-name>", ...)` (`05-docs.md:355-380`); realtime voice via `run_realtime(agency=agency, provider="openai", model="gpt-realtime-2", ...)` or xAI models (`05-docs.md:2598-2615`); MCP servers (local stdio, SSE, streamable HTTP, hosted, OAuth) as tool sources (`05-docs.md:5525-5612`, `05-docs.md:5716-5764`).

Required vs optional calls: an LLM call is required for every `get_response`/`get_response_stream` run; file-search, web-search (`WebSearchTool`), computer/code/image/local-shell/hosted-MCP tools, vector-store citation extraction, and `ToolFactory.from_openapi_schema` imports are optional per-agent. `Agent(model="gpt-6-luna")` default (`src/agency_swarm/agent/constants.py:2415`); example third-party routing uses `model="litellm/anthropic/claude-sonnet-4-20250514"` and `model="litellm/gemini/gemini-2.5-pro-preview-03-25"` (`examples/interactive/third_party_models.py:2540`).

Env vars:

| Var | Required? | Purpose |
|---|---|---|
| `OPENAI_API_KEY` | Required for OpenAI models; auto-loaded from `.env` (`README.md:62-66`); integration tests fail without it (`tests/integration/conftest.py:4689`) | Model auth |
| `APP_TOKEN` | Optional but recommended; `app_token_env="APP_TOKEN"`, unset disables FastAPI bearer auth with warning (`08-src.md:8859-8967`, `05-docs.md:829-843`) | `Authorization: Bearer` gate for `run_fastapi` / MCP debug servers (`examples/mcp_servers.py:3411`) |
| `AGENCY_SWARM_MCP_CACHE_DIR` | Optional | Overrides OAuth token base dir (default `~/.agency-swarm/mcp-tokens`) (`08-src.md:489-490`) |
| `OPENCLAW_TOOL_MODE=worker` | Required for delegated OpenClaw workers (`05-docs.md:4186-4193`) | Marks worker mode |
| `ANTHROPIC_API_KEY` | Optional (CI full-coverage path, `.github/workflows/tests.yml:70-78`) | Live-model tests |
| `DEBUG=false`, `LOG_LEVEL=info` | Optional defaults created by `run/setup.sh:37` | Local run logging |

Documented limits: LiteLLM path has no hosted tools and no handoffs between patched/unpatched models, plus an event-loop binding fix via `loop_scoped_http_client()` (`05-docs.md:2570-2574`); `Handoff` agent-to-agent communication can bypass input guardrails (`05-docs.md:1503-1505`).

## 5. Agency Request-to-Response Pipeline

Primary workflow: single user message to final output across entry agent, delegated subagents, and persistence.

1. `Agency.__init__(*entry_point_agents, communication_flows, name, shared_instructions, ...)` (`src/agency_swarm/agency/core.py:434-451`) — registers positional entry points (`08-src.md:461`), stores flow entries, shared instructions/tools/folders/MCP servers, fallback `send_message_tool_class`, `load_threads_callback`/`save_threads_callback`, and voice/OAuth settings. Calls `register_all_agents_and_set_entry_points(agency, defined_entry_points, defined_communication_flows)` (`src/agency_swarm/agency/setup.py:1301-1353`) and `configure_agents(agency, defined_communication_flows)` (`src/agency_swarm/agency/setup.py:1301-1353`) after `parse_agent_flows(agency, communication_flows)` (`src/agency_swarm/agency/setup.py:1198-1213`).
2. `Agency.get_response(agency, message, recipient_agent, context_override, hooks_override, run_config, file_ids, additional_instructions, agency_context_override, **kwargs)` (`08-src.md:968-1055`) — resolves recipient (default first entry point), merges OAuth/hook context, attaches persistent MCP servers, delegates to `target_agent.get_response`. Sync twin `get_response_sync` exists; streaming twin `get_response_stream(message)` yields `response.output_text.delta` events while skipping `response.function_call_arguments.delta` (`examples/streaming.py:4084`, `05-docs.md:2158-2167`).
3. `Agent.__init__(**kwargs)` (`08-src.md:3458-3538`) / `Runner.run(starting_agent, input, *, context, max_turns, hooks, run_config, ...)` (`08-src.md:6259-6328`) — normalizes `instructions` (string or file path), `files_folder` (with `*_vs_<id>` auto `FileSearchTool`), `tools_folder`/`schemas_folder`, `api_headers`/`api_params`, `conversation_starters`, guardrails, `validation_attempts=1`, `system_reminders`, `handoff_reminder`, `voice`; applies reminder boundary and Codex input rewrite (`08-src.md:2338-2371`). Per-pair history comes from `AgencySession` (`src/agency_swarm/agent/agency_session.py:1815-1830`) over `ThreadManager.get_conversation_history(agent, caller_agent)` (`src/agency_swarm/utils/thread.py:30174-30253`).
4. `SendMessage.__init__(sender_agent, recipients, runtime_state, name="send_message")` (`src/agency_swarm/tools/send_message.py:21452-21494`) — executes the synchronous subagent call, threads by `(agent, callerAgent)`, records `agent_run_id`/`parent_run_id` lineage (CEO root `parent_run_id is None`, children carry `call_`-prefixed `call_id`s, `tests/integration/agency/test_parent_run_id_tracking.py:2018`). Custom variants subclass `SendMessage` with `tool_name = "send_message_*"` plus extra `Field()` params and are bound per edge as `(coordinator > specialist, SendMessageWithContext)` (`examples/custom_send_message.py:668`, `examples/custom_send_message.py:735`).
5. Tool/guardrail/reminder execution — `BaseTool.run(self)` (`src/agency_swarm/tools/base_tool.py:19084-19018`) or `@function_tool async def tool(ctx: RunContextWrapper[MasterContext], ...)` (`05-docs.md:4961-4971`); `@input_guardrail` / `@output_guardrail` checks (`05-docs.md:1237-1244`, `05-docs.md:1527-1534`) with output retry up to `validation_attempts` (`05-docs.md:1652-1656`); `normalize_system_reminders(...)` (`08-src.md:18107-18132`); `CompositeRunHooks` / `PersistenceHooks.on_run_end` persisting via `_save_messages` (`src/agency_swarm/hooks.py:8543-8648`, `src/agency_swarm/utils/thread.py:30174-30253`). Tool progress can inject via `streaming_context.put_event(...)` (client-visible only, never added to history, `05-docs.md:2348-2350`).
6. Return/serve — `RunResult.final_output` (or `message_output_created` events), `run_state_to_json`/`run_state_from_json` for resume (`05-docs.md:3813-3828`), `read_instructions` / `resolve_agent` / `build_fastapi_agencies` helpers (`08-src.md:628-792`), and serving via `run_fastapi(host="127.0.0.1", port=8000, ...)` (`src/agency_swarm/integrations/fastapi.py:8853-8871`), `run_mcp`, `run_realtime`, `visualize`/`tui`/`copilot_demo` (`08-src.md:1459-1640`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `src/agency_swarm/__init__.py` | 293 (`:15`, `:73-121`, `:242-293`) | Public surface re-export (`Agency`, `Agent`, `run_fastapi`/`run_mcp`/`run_realtime`, `Runner`), `.env` autoload, lazy optional deps |
| `src/agency_swarm/agency/core.py` | 434-451 init, 394 class, 968-1055 `get_response` | `Agency` orchestration, entry points, `get_response`/`get_response_sync`/`get_response_stream` |
| `src/agency_swarm/agency/setup.py` | 1198-1353 | Flow parsing, agent registration, `configure_agents` |
| `src/agency_swarm/agency/flow_compat.py` | 560-599 | `CommunicationFlowEntry` union, `parse_agent_flows`, legacy-shape normalization |
| `src/agency_swarm/agent/core.py` | 3416-3538 | `Agent(BaseAgent[MasterContext])`, init normalization, file/tool managers |
| `src/agency_swarm/agent/agent_flow.py` | 1993-2050 | `AgentFlow` `>`/`<` chain syntax |
| `src/agency_swarm/context.py` | 8484-8524 | `MasterContext` run-scoped shared state with `get`/`set` |
| `src/agency_swarm/utils/thread.py` | 29979-30253 | `MessageStore` flat storage, `ThreadManager`, load/save callbacks |
| `src/agency_swarm/tools/send_message.py` | 21452-21576 | `SendMessage`/`Handoff` inter-agent tools and `ExtraParams` extension |
| `src/agency_swarm/tools/base_tool.py` | 19084-19018 | `BaseTool` Pydantic tool base, `ToolConfig` |
| `src/agency_swarm/integrations/fastapi.py` | 8853-8975 | `run_fastapi` REST/SSE serving, auth, CORS, AG-UI/logging/realtime/OAuth options |
| `src/agency_swarm/hooks.py` | 8543-8648 | `CompositeRunHooks`, `PersistenceHooks` thread load/save |
| `src/agency_swarm/reminders.py` | 18050-18132 | `SystemReminder`, `AfterEveryUserMessage`, `EveryNToolCalls` |
| `src/agency_swarm/cli/main.py` | 7817-7940 | `agentswarm` CLI (`import_tool`, `migrate_agent`) |
| `src/agency_swarm/agency/visualization.py` | 1459-1566 | `get_agency_graph`, `visualize` ReactFlow HTML |
| `hatch_build.py` | 410-688 | Hatch build hook refreshing LiteLLM pricing JSON with overrides/insertions |
| `AGENTS.md` / `CLAUDE.md` | 71 each (`AGENTS.md:260`) | Repo addendum: stay a focused orchestration layer over SDK; workflow/test/release rules |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `python` | `3.12+` (`README.md:48-52`); CI `3.13`, main-only `3.12` coverage (`.github/workflows/tests.yml:20-82`); setup pins `CODEX_ENV_PYTHON_VERSION=3.13` (`run/setup.sh:13`) | Runtime interpreter |
| `agency-swarm` | `agency-swarm>=1.0.0` (`.claude/agents/agent-creator.md:100-113`) / `pip install -U agency-swarm` (`README.md:39`) | The framework itself |
| `openai` | `openai>=1.0.0` (`.claude/agents/agent-creator.md:100-113`); LiteLLM path override `override-dependencies = ["openai>=3,<4"]` (`05-docs.md:2377-2389`) | Agents SDK / Responses API client |
| `pydantic` | `pydantic>=2.0.0` (`.claude/agents/agent-creator.md:100-113`) | `BaseTool` fields, `output_type` structs, validators |
| `python-dotenv` | unspecified (`.claude/agents/agent-creator.md:100-113`); `load_dotenv(override=True)` on import (`src/agency_swarm/__init__.py:15`) | `.env` autoload (`OPENAI_API_KEY`) |
| `agency-swarm[fastapi]` | extra `pip install "agency-swarm[fastapi]"` (`05-docs.md:804`) | `run_fastapi` REST/SSE serving |
| `agency-swarm[litellm]` | extra `uv add "agency-swarm[litellm]"` (`05-docs.md:2369`) | Third-party models via LiteLLM router |
| `litellm[proxy]` | separate-env install (`05-docs.md:2428-2436`) | LiteLLM proxy-server path |
| `node` | `CODEX_ENV_NODE_VERSION=20` (`run/setup.sh:13`) | TUI/CLI TS utility build (`tsconfig.json:695-719` compiles `generate-agent-from-settings.ts`) |

## 8. CLI / Usage Surface

Entry points: `Agency`/`Agent` programmatic API (`src/agency_swarm/__init__.py:73-121`); `agency.copilot_demo()` (web UI), `agency.tui()` (terminal, first run auto-installs, `README.md:194`), `await agency.get_response("...")` + `resp.final_output` (recommended async), `agency.get_response_sync(...)`, `agency.get_response_stream(message)` (SSE deltas), `agency.visualize(...)`/`get_agency_graph(...)`, `run_fastapi(...)` / `agency.run_fastapi(...)`, `run_mcp(tools=[...])`, `run_realtime(...)` / `RealtimeDemoLauncher.start(...)`, `agentswarm` CLI (`import_tool`/`migrate_agent`, `src/agency_swarm/cli/main.py:7817-7940`), `npx @vrsen/agentswarm` TUI (Plan/Build/Run modes, `@AgentName` mentions, `05-docs.md:3087-3091`), `make sync`/`make tests`/`make coverage`/`make lint`/`make mypy`/`make format`/`make prime`/`make ci` repo runners (`AGENTS.md:280-287`, `tests/README.md:13`).

Commands:

| Command | Effect |
|---|---|
| `pip install -U agency-swarm` (`README.md:39`) | Install framework |
| `export OPENAI_API_KEY="YOUR_API_KEY"` / `.env` (`README.md:62-66`) | Auth setup |
| `await agency.get_response("Create a project skeleton.")` (`README.md:184-211`) | Programmatic run |
| `agency.copilot_demo()` / `agency.tui()` (`README.md:184-211`) | Web / terminal demos |
| `run_fastapi(agencies={"my-agency": create_agency}, port=8080, app_token_env="APP_TOKEN")` (`examples/fastapi_integration/server.py:1883`) | Serve REST/SSE |
| `run_mcp(tools=[...], transport="stdio")` (`examples/utils/stdio_mcp_server.py:4518`) | Serve MCP tools |
| `agency.visualize(output_file="agency_interactive_demo.html", include_tools=True, open_browser=True)` (`examples/agency_visualization.py:242`) | Structure graph |
| `make tests` (`tests/README.md:13`) / `make sync` / `make coverage` | Test workflow (requires `uv`, `tests/README.md:11`) |
| `agency-swarm create-agent-template` (`05-docs.md:9454-9487`) | Scaffold from scratch |

Env-var table: see Section 4 (`OPENAI_API_KEY`, `APP_TOKEN`, `AGENCY_SWARM_MCP_CACHE_DIR`, `OPENCLAW_TOOL_MODE`, `ANTHROPIC_API_KEY`, `DEBUG`, `LOG_LEVEL`).

Config tables:

| `Agency(...)` arg (`08-src.md:462-490`) | Meaning |
|---|---|
| `*entry_point_agents` | Entry-point agents (first is default recipient) |
| `communication_flows` | Allowed initiation edges with optional per-edge tool class |
| `shared_instructions` / `shared_tools` / `shared_tools_folder` / `shared_files_folder` / `shared_mcp_servers` | Broadcast to all agents |
| `send_message_tool_class` | Fallback `SendMessage` subclass |
| `load_threads_callback` / `save_threads_callback` | Persistence hooks |
| `name`, `oauth_token_path`, `randomize_agent_voices`/`voice_random_seed` | Display, token dir, realtime voices |

| `Agent(...)` param (`08-src.md:3463-3498`) | Default |
|---|---|
| `model` | `"gpt-6-luna"` |
| `validation_attempts` | `1` (0 fail-fast, 2+ multi-retry, `05-docs.md:1652-1656`) |
| `raise_input_guardrail_error` | `False` (non-strict guidance vs strict raise) |
| `include_search_results` / `include_web_search_sources` | `False` / `True` |
| `voice`, `system_reminders`, `handoff_reminder`, `conversation_starters`/`quick_replies` | Entry-voice/realtime, transient reminders, starter prompts |

FastAPI request fields: `message`, `chat_history`, `recipient_agent`, `file_ids`, `file_urls`, `additional_instructions`, `user_context` (run-scoped, not shown to LLM), `client_config` (`base_url`/`api_key`/`litellm_keys`, OpenAI + LiteLLM only) (`05-docs.md:1085-1110`); endpoints `POST /<agency>/get_response`, `POST /<agency>/get_response_stream`, `POST /<agency>/cancel_response_stream`, `GET /<agency>/get_metadata`, `/realtime`, `/tool/<name>`, `/openapi.json`, `/docs` (`05-docs.md:849-858`).

## 9. Extensibility Points

| Extension | Where to extend |
|---|---|
| Custom tool (recommended) | New `@function_tool async def f(ctx: RunContextWrapper[MasterContext], ...)` (`05-docs.md:5143-5156`) or `BaseTool` subclass in agent `tools/` with Pydantic `Field`, `run(self)`, `@field_validator`/`@model_validator`, `ToolConfig` (`README.md:83-107`, `examples/tools.py:4342`) |
| Custom inter-agent message | Subclass `SendMessage` with `tool_name = "send_message_*"` (must start with `send_message`, unique per sender) plus extra `Field()` params; bind per edge `(agent > other, SendMessageWithContext)` or agency fallback `send_message_tool_class=` (`05-docs.md:525-541`, `examples/custom_send_message.py:668`) |
| Custom handoff | Subclass `Handoff` (e.g. `add_reminder = False`) or per-agent `handoff_reminder` string (`examples/handoffs.py:2099`, `05-docs.md:581-584`) |
| OpenAPI import | `ToolFactory.from_openapi_schema(schema, headers, params, strict)` or `Agent(schemas_folder, api_params, api_headers)` (`README.md:112-127`, `05-docs.md:5292-5459`) |
| MCP tool source | `MCPServerStdio` / `MCPServerSse` / `MCPServerStreamableHttp` / `HostedMCPTool` / `MCPServerOAuth`, added via `mcp_servers=[...]` on `Agent` (never a separate `mcp_config.py`, `.claude/agents/tools-creator.md:21-56`) |
| Shared run state | `self.context.set/get` in `BaseTool`, `ctx.context.set/get` in function tools; per-call `context_override` dicts (`05-docs.md:53-62`, `examples/agency_context.py:105`) |
| Streaming progress | `self.context.streaming_context.put_event(...)` with `self.tool_call_id` correlation; `ToolProgressEvent(call_id, status, delta, error)` (`05-docs.md:2189-2203`) |
| Guardrails | `@input_guardrail` / `@output_guardrail` functions returning `GuardrailFunctionOutput(tripwire_triggered, output_info)` with `raise_input_guardrail_error` / `validation_attempts` (`05-docs.md:1237-1244`, `05-docs.md:1527-1534`) |
| Reminders | `system_reminders=` string/callable/`EveryNToolCalls(n, ...)` per agent (`src/agency_swarm/reminders.py:18050-18104`) |
| Persistence | `Agency(load_threads_callback=..., save_threads_callback=...)` writing e.g. `PERSISTENCE_DIR / "thread_data.json"` (`examples/custom_persistence.py:556`) |
| Serving/auth | `run_fastapi(..., app_token_env, cors_origins, enable_agui, enable_logging, allowed_local_file_dirs, enable_realtime, oauth_registry, oauth_user_id_dependency)` (`src/agency_swarm/integrations/fastapi.py:8853-8871`) |
| Scaffolding generator | `.claude/` subagents (`api-researcher`, `prd-creator`, `agent-creator`, `instructions-writer`, `tools-creator`, `qa-tester`, `.claude/README.md:6-24`) and `src/agency_swarm/cli/utils/generate-agent-from-settings.ts` (`tsconfig.json:695-719`) |

## 10. Limitations and Gotchas

- **Handoffs bypass input guardrails.** `Handoff` agent-to-agent transfer does not trigger the recipient's input guardrail path, so policy checks enforced at user entry do not apply to delegated control (`05-docs.md:1503-1505`).
- **LiteLLM third-party path is restricted and fragile.** No hosted tools, no handoffs between patched and unpatched models, required `loop_scoped_http_client()` for event-loop binding, and `pip install` fails on the stale `openai<3` pin — the documented fix is `uv add "agency-swarm[litellm]"` with `override-dependencies = ["openai>=3,<4"]` (`05-docs.md:2369`, `05-docs.md:2495-2574`).
- **Persistence is caller-owned, not built-in.** Without `load_threads_callback`/`save_threads_callback` there is no cross-session history; production FastAPI requires wiring these explicitly, and the deprecated `Agency(user_context=...)`/`agency.user_context` shim only warns toward per-run `context_override` (`README.md:30`, `05-docs.md:649-654`, `05-docs.md:36`).
- **OAuth MCP flows require streaming and local browser in demos.** Regular `POST /<agency>/get_response` returns `400` for OAuth-enabled MCP flows; the SSE `get_response_stream` event order (`meta` → `oauth_redirect` → `oauth_status` → keepalive → `messages` → `end`) is required, and `mcp_oauth/` examples open the browser on the script machine, directing SaaS use to the FastAPI SSE flow (`examples/fastapi_integration/README.md:954`, `examples/mcp_oauth/README.md:2744`).
- **Realtime voice is single-voice per call.** One voice per call, resolved `run_realtime(voice=)` first, then entry-agent `voice=`, then provider default; only the entry agent's voice is heard even with `randomize_agent_voices` (`05-docs.md:2780-2788`, `08-src.md:485-488`).
- **File-search state is environment-specific and easy to lose.** `files_folder` `*_vs_<id>` directories hold OpenAI vector-store IDs and are git-ignored (`*_vs_*/`, `file_search_*/` in `.gitignore:181-204`); `LoadFileAttachment` handles images and PDFs only (`05-docs.md:4409-4411`).
- **Repo discipline is strict.** `AGENTS.md` caps files at 500 lines without maintainer approval, targets ≥90% coverage, forbids AI attribution in commits/PRs, and requires maintainer approval of exact text before any public GitHub action (`AGENTS.md:297`, `AGENTS.md:305`, `AGENTS.md:7-14`); stale bots close broadly (30-day-stale/14-day-close) and aggressively for `question,needs-more-info` (7-day-stale/3-day-close) (`.github/workflows/close-issues.yml:15-24`, `.github/workflows/issues.yml:13-25`).

## 11. How It Compares to Alternatives

- OpenAI Agents SDK: the foundation Agency Swarm extends rather than replaces; per `AGENTS.md:262`, Agency Swarm must remain a focused orchestration layer and use the SDK instead of reimplementing its behavior. Direct SDK use suits single-agent or SDK-native handoff apps; Agency Swarm adds `communication_flows`, `SendMessage`/`Handoff` selection per edge, shared instructions/tools, and flat per-pair thread storage.
- Microsoft AutoGen: positioned in the docs comparison as research-oriented, versus Agency Swarm for business use (`05-docs.md:9289-9307`). AutoGen offers conversable-agent group chats; Agency Swarm enforces directional org-chart flows with typed per-edge tools and run-scoped `MasterContext`.
- CrewAI: positioned as local playgrounds versus Agency Swarm for business use (`05-docs.md:9289-9307`). CrewAI emphasizes role/crew abstractions with quick local iteration; Agency Swarm emphasizes production serving (`run_fastapi`/`run_mcp`/observability via `trace`/`@observe()`/AgentOps, `examples/observability.py:3926`), persistence callbacks, and guardrail/reminder controls.
- LangGraph / LangChain ecosystem: code/graphql-style state-machine orchestration with broad integration catalogs; Agency Swarm trades graph generality for a smaller surface (entry agents + `>`/`<` flows + `MasterContext.get/set`) tightly coupled to the OpenAI Responses API, with MCP-first tool reuse (`MCPServerStdio`/`HostedMCPTool`/`MCPServerOAuth`) instead of a separate chain abstraction.

Positioning sentence: Agency Swarm is the org-chart orchestration layer over the OpenAI Agents SDK for production multi-agent services, chosen when directional delegation, per-edge messaging tools, and FastAPI/MCP serving matter more than research dialogue flexibility or graph generality.

## Appendix: Selected Code Snippets

1. Agent role definition (`README.md:133-146`):

```python
from agency_swarm import Agent, ModelSettings

ceo = Agent(
    name="CEO",
    description="Responsible for client communication, task planning and management.",
    instructions="You must converse with other agents to ensure complete task execution.",  # can be a file like ./instructions.md
    files_folder="./files",  # files to be uploaded to OpenAI
    schemas_folder="./schemas",  # OpenAPI schemas to be converted into tools
    tools=[my_custom_tool],  # FunctionTool returned by @function_tool (or adapt BaseTool via ToolFactory)
    model="gpt-6-luna",
    model_settings=ModelSettings(
        max_tokens=25000,
    ),
)
```

2. Agency with directional flows (`README.md:169-180`):

```python
agency = Agency(
    ceo,  # CEO will be the entry point for communication with the user
    communication_flows=[
        ceo > dev,  # CEO can initiate communication with Developer
        ceo > va,  # CEO can initiate communication with Virtual Assistant
        dev > va,  # Developer can initiate communication with Virtual Assistant
    ],
    shared_instructions="agency_manifesto.md",  # shared instructions for all agents
)
```

3. Run-scoped shared context (`examples/agency_context.py:105`, `examples/agency_context.py:116`):

```python
@function_tool
async def store_customer_data(ctx: RunContextWrapper[MasterContext], customer_id: str, name: str) -> str:
    context: MasterContext = ctx.context
    customer_data = {"id": customer_id, "name": name, "status": "active"}
    context.set("customer_data", customer_data)
    return f"Stored customer data for {name} (ID: {customer_id})"

@function_tool
async def get_customer_data(ctx: RunContextWrapper[MasterContext]) -> str:
    context: MasterContext = ctx.context
    customer_data = context.get("customer_data")
```

4. Custom per-edge messaging tool (`examples/custom_send_message.py:668`, `examples/custom_send_message.py:735`):

```python
class SendMessageWithContext(SendMessage):
    tool_name = "send_message_with_context"
    key_moments: str = Field(description=(...))
    decisions: str = Field(description=(...))

agency = Agency(
    coordinator,
    specialist,
    communication_flows=[
        (coordinator > specialist, SendMessageWithContext),
        (specialist > coordinator, Handoff),
    ],
    shared_instructions="Use key decisions to guide analysis tool selection.",
)
```
