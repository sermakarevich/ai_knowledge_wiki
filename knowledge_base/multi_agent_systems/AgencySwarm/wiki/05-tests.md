> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tests
**In one sentence:** `tests/` is the verification harness for Agency Swarm — shared pytest fixtures, a deterministic offline model, fixture data/tools, debug servers, live `integration/` suites, and `test_*_modules/` unit suites run with `make tests`.
## Key points
- `tests/` holds 242 source files run via `make tests` (after `uv` install and `make sync`) (`tests/README.md:6`, `tests/README.md:11`, `tests/README.md:16`).
- `tests/conftest.py:41` provides `mock_thread_manager` with flat message storage plus `add_message`/`add_messages`/`get_conversation_history`/`get_all_messages`/`replace_messages` side effects, with `mock_agency_instance` (`tests/conftest.py:88`), `minimal_agent` (`tests/conftest.py:97`), `mock_agent` (`tests/conftest.py:123`), and `mock_agent2` (`tests/conftest.py:139`).
- `tests/deterministic_model.py:827` provides `DeterministicModel(Model)` with `model="test-deterministic"` and `default_response="OK"` (`tests/deterministic_model.py:828`), regex-driven helpers `_STORE_RE`/`_GET_RE`/`_MESSAGE_RE`/`_SECRET_RE`/`_HANDLE_RE`/`_TASK_RE`/`_ECHO_RE` (`tests/deterministic_model.py:499`, `tests/deterministic_model.py:500`, `tests/deterministic_model.py:501`, `tests/deterministic_model.py:502`, `tests/deterministic_model.py:503`, `tests/deterministic_model.py:504`, `tests/deterministic_model.py:505`), and `get_response`/`stream_text_events` builders (`tests/deterministic_model.py:832`, `tests/deterministic_model.py:638`).
- Fixture data under `tests/data/` covers CSV/TXT/MD/HTML/XML/JSON secrets, an OpenAPI `pastebin.json` schema, a `stdio_server.py` MCP server, and `ExampleTool1`/`sample_tool` tools (`tests/data/files/csv-test.csv:160`, `tests/data/files/test-md.md:310`, `tests/data/schemas/pastebin.json:346`, `tests/data/scripts/stdio_server.py:404`, `tests/data/tools/ExampleTool1.py:439`, `tests/data/tools/sample_tool.py:455`).
- `tests/integration/` requires `OPENAI_API_KEY` (`tests/integration/conftest.py:4702`) and covers agency context-sharing/handoffs/multi-agency/run-ID tracking, agent/communication/streaming, FastAPI (including `agency_factory` at `tests/integration/fastapi/conftest.py:4762`), files/persistence/realtime/tools/UI, plus a `fin_agency` demo agency (`tests/integration/agency/test_agency_context_sharing.py:1275`, `tests/integration/agency/test_agent_handoffs.py:1381`, `tests/integration/agency/test_multi_agency_support.py:1701`, `tests/integration/agency/test_parent_run_id_tracking.py:1984`, `tests/integration/fin_agency/agency_fin.py:10802`).
- `test_*_modules/` unit suites mirror the package: `test_agency_modules/` (initialization, responses, handoffs runtime, CLI/TUI, UI), `test_agent_modules/` (ThreadManager, streaming, reminders, MCP, guardrails, tools), `test_fastapi_utils_modules/` (endpoint handlers, file handler, OAuth, client config), plus `test_tools_modules/`, `test_utils_modules/`, `test_build_modules/`, `test_cli_modules/`, `test_messages_modules/`, `test_realtime_modules/`, and `test_integrations_modules/` (`tests/test_agency_modules/test_agency_initialization.py:19038`, `tests/test_agent_modules/test_thread_manager.py:32441`, `tests/test_fastapi_utils_modules/test_endpoint_handlers.py:35525`, `tests/test_tools_modules/test_tool_system.py:33707`, `tests/test_utils_modules/test_usage_tracking.py:33707`, `tests/test_build_modules/test_hatch_build.py:33759`).
- Many chunk entries are truncated so full bodies are not visible here, notably `tests/data/files/generated_data.json` (`tests/data/files/generated_data.json:263`), `tests/deterministic_model.py` (`tests/deterministic_model.py:848`), `tests/integration/agency/test_agent_handoffs.py` (`tests/integration/agency/test_agent_handoffs.py:1624`), and dozens of large integration/unit files listed under Truncated files below.
---
## Overview and layout
`tests/README.md:11` says "Before running any tests, make sure you have `uv` installed (and ideally run `make sync` after)" (`tests/README.md:11`).

Verbatim run contract (`tests/README.md:13`, `tests/README.md:16`):
```bash
make tests
```

Top-level layout (`tests/__init__.py:20`, `tests/conftest.py:26`, `tests/deterministic_model.py:462`, `tests/response_history_helpers.py:14961`, `tests/response_history_samples.py:14961`):

| Path | Role |
|---|---|
| `tests/README.md:6` (10 lines) | Runner doc: `uv`, `make sync`, `make tests` |
| `tests/__init__.py:20` (2 lines) | `# Tests module for Agency Swarm` |
| `tests/conftest.py:26` (124 lines) | Shared mocks: thread manager, agency, agents |
| `tests/deterministic_model.py:462` (462 lines) | Offline `DeterministicModel` plus streaming builders |
| `tests/fastapi_debugging/` | `debug_delegation_events.py:851`, `debug_streaming.py:1014`, `server.py:1178` manual debug scripts |
| `tests/integration/` | Live suites gated on `OPENAI_API_KEY` (`tests/integration/conftest.py:4689`) |
| `tests/test_agency_modules/`, `tests/test_agent_modules/`, `tests/test_fastapi_utils_modules/`, `tests/test_tools_modules/`, `tests/test_utils_modules/`, `tests/test_build_modules/`, `tests/test_cli_modules/`, `tests/test_messages_modules/`, `tests/test_realtime_modules/`, `tests/test_integrations_modules/` | Offline unit suites mirroring `src/` areas |
| `tests/data/` | Fixture files, schemas, scripts, tools |

## Shared fixtures and deterministic harness
`tests/conftest.py:41` defines the flat-storage thread-manager mock (`tests/conftest.py:41`):
```python
def mock_thread_manager():
    """Provides a mocked ThreadManager instance with flat message storage."""
    manager = MagicMock(spec=ThreadManager)
    messages = []
```

Side-effect wiring (`tests/conftest.py:46`, `tests/conftest.py:50`, `tests/conftest.py:54`, `tests/conftest.py:64`, `tests/conftest.py:68`):
```python
manager.add_message.side_effect = add_message_side_effect
manager.add_messages.side_effect = add_messages_side_effect
manager.get_conversation_history.side_effect = get_conversation_history_side_effect
manager.get_all_messages.side_effect = get_all_messages_side_effect
manager.replace_messages.side_effect = replace_messages_side_effect
```

Conversation filter keeps only messages where `(agent, callerAgent)` match in either direction (`tests/conftest.py:54`):
```python
def get_conversation_history_side_effect(agent, caller_agent=None):
    filtered = []
    for msg in messages:
        if (msg.get("agent") == agent and msg.get("callerAgent") == caller_agent) or (
            msg.get("callerAgent") == agent and msg.get("agent") == caller_agent
        ):
            filtered.append(msg)
    return filtered
```

Other fixtures with exact names/params (`tests/conftest.py:88`, `tests/conftest.py:97`, `tests/conftest.py:123`, `tests/conftest.py:139`):

| Fixture | Signature / behavior |
|---|---|
| `mock_agency_instance` (`tests/conftest.py:88`) | `def mock_agency_instance(mock_thread_manager):` sets `agency.agents = {}`, `agency._initial_user_context = {}`, `agency.thread_manager = mock_thread_manager` |
| `minimal_agent` (`tests/conftest.py:97`) | `def minimal_agent(mock_thread_manager, mock_agency_instance):` builds `Agent(name="TestAgent", instructions="Test instructions")`, `Agency(agent)`, and `AgencyContext(agency_instance=None, thread_manager=..., subagents={}, load_threads_callback=None, save_threads_callback=None, shared_instructions=None)` |
| `mock_agent` (`tests/conftest.py:123`) | `MagicMock(spec=Agent)` with `name="MockAgent"`, `get_response=AsyncMock()`, `get_response_stream` yielding `{"event": "text", "data": "Mock response"}` then `{"event": "done"}` |
| `mock_agent2` (`tests/conftest.py:139`) | Same shape with `name="MockAgent2"` yielding `"Mock response 2"` |

Unit helper layer `tests/test_agency_modules/_response_test_helpers.py:18695` (90 lines) adds `_make_agent(name, response_text="Test response")` (`tests/test_agency_modules/_response_test_helpers.py:18707`) and `CapturingAgent` recording `last_context_override`, `last_hooks_override`, `last_agency_context`, `last_message` across `get_response(..., sender_name=None, context_override=None, hooks_override=None, run_config_override=None, file_ids=None, additional_instructions=None, agency_context=None)` and `get_response_stream(..., parent_run_id=None)` (`tests/test_agency_modules/_response_test_helpers.py:18716`, `tests/test_agency_modules/_response_test_helpers.py:18730`, `tests/test_agency_modules/_response_test_helpers.py:18758`).

`tests/deterministic_model.py:827` constructor verbatim (`tests/deterministic_model.py:828`):
```python
class DeterministicModel(Model):
    def __init__(self, model: str = "test-deterministic", default_response: str = "OK") -> None:
```

Request-pattern regexes verbatim (`tests/deterministic_model.py:499`):
```python
_STORE_RE = re.compile(r"store\s+(?P<key>\w+)\s+with\s+value\s+(?P<value>\w+)", re.IGNORECASE)
_GET_RE = re.compile(r"value\s+for\s+(?P<key>\w+)", re.IGNORECASE)
_MESSAGE_RE = re.compile(r"message:\s*(?P<message>.+)$", re.IGNORECASE)
_SECRET_RE = re.compile(r"secret code:\s*(?P<secret>[\w-]+)", re.IGNORECASE)
_HANDLE_RE = re.compile(r"handle\s+(?P<task>[\w-]+)", re.IGNORECASE)
_TASK_RE = re.compile(r"task\s+(?P<task>[\w-]+)", re.IGNORECASE)
_ECHO_RE = re.compile(r"echo\s+['\"](?P<message>[^'\"]+)['\"]", re.IGNORECASE)
```

Response/streaming builders (`tests/deterministic_model.py:597`, `tests/deterministic_model.py:617`, `tests/deterministic_model.py:638`, `tests/deterministic_model.py:772`, `tests/deterministic_model.py:832`): `_build_message_response(text, model_name)`, `_build_tool_call_response(tool_name, arguments)`, `_stream_text_events(text, model_name)`, `_stream_output_item_events(items, model_name)`, and `DeterministicModel.get_response(system_instructions, input, model_settings, tools, output_schema, handoffs, tracing, *, previous_response_id, conversation_id, prompt)`.

## Fixture data, schemas, scripts, tools
Secret-bearing fixtures (used for retrieval/citation checks):

| File | Marker |
|---|---|
| `tests/data/files/csv-test.csv:160` (53 lines) | `CSV SECRET PHRASE` in `Date;Product;Power;Units;Revenue;Secret phrase` row |
| `tests/data/files/test-md.md:306` (6 lines) | `My secret pharse is: **"FIRST MD SECRET PHRASE"**` |
| `tests/data/files/test-txt.txt:329` (4 lines) | `My secret is: FIRST TXT SECRET PHRASE` |
| `tests/data/files/test-xml.xml:339` (7 lines) | `"FIRST XML SECRET PHRASE "` |
| `tests/data/files/test-html.html:298` (26 lines) | `<div id="root">BODY_TOKEN: HTML_BODY_2718</div>` |
| `tests/data/files/test-python.py:316` (7 lines) | `def sum_of_squares(n): return sum(i * i for i in range(1, n + 1))` with `result = sum_of_squares(35)` |
| `tests/data/files/favorite_books.txt:212` (21 lines) | 20 numbered books starting `1. To Kill a Mockingbird – Harper Lee` |
| `tests/data/files/favorite_cities.txt:239` (5 lines) | London / Tokyo / San Francisco / New York seasonal lines |
| `tests/data/files/favorite_songs.txt:246` (11 lines) | 10 numbered songs starting `"Here Comes the Sun" – The Beatles` |
| `tests/data/files/instructions.md:270` (1 line) | `Test instructions` |

`tests/data/schemas/pastebin.json:346` (54 lines) is an OpenAPI `3.1.0` `Pastebin API` at `https://pastebin.example.com` with `POST /pastes`, `operationId: createPaste`, required `title`/`content`/`visibility` where `visibility` enum is `public`/`unlisted`/`private` (`tests/data/schemas/pastebin.json:358`, `tests/data/schemas/pastebin.json:360`, `tests/data/schemas/pastebin.json:378`, `tests/data/schemas/pastebin.json:385`).

`tests/data/scripts/stdio_server.py:404` (26 lines) exposes two MCP tools via `FastMCP("STDIO Example Server")` (`tests/data/scripts/stdio_server.py:409`):
```python
@mcp.tool()
def greet(name: str) -> str:
    """Greet a user by name"""
    return f"Hello, {name}! Welcome to the STDIO server."

@mcp.tool()
def add(a: int, b: int) -> str:
    """Add two numbers and return the result"""
    return f"The sum of {a} and {b} is {a + b}."
```

Tool fixtures (`tests/data/tools/ExampleTool1.py:431`, `tests/data/tools/sample_tool.py:450`):
```python
class ExampleTool1(BaseTool):
    """Simple echo tool used by tests."""
    content: str = Field(..., description="Text that will be returned by the tool.")
    def run(self) -> str:
        """Return the provided content unchanged."""
        return self.content
```
```python
@function_tool
def sample_tool(text: str) -> str:
    """Echo tool that returns the input text."""
    return f"Echo: {text}"
```

## FastAPI debugging scripts
`tests/fastapi_debugging/debug_delegation_events.py:851` (159 lines) builds `Manager` + `Worker` with `analyze_data(data: str)` and `Agency(manager, communication_flows=[manager > worker])` (`tests/fastapi_debugging/debug_delegation_events.py:866`, `tests/fastapi_debugging/debug_delegation_events.py:870`, `tests/fastapi_debugging/debug_delegation_events.py:883`), streams `agency.get_response_stream("Please delegate", agent_name="Manager")`, and dumps saved-message `agent`/`callerAgent`/`agent_run_id`/`parent_run_id`/`call_id` fields (`tests/fastapi_debugging/debug_delegation_events.py:895`, `tests/fastapi_debugging/debug_delegation_events.py:957`).

`tests/fastapi_debugging/debug_streaming.py:1014` (160 lines) POSTs `{"message": "What's up, bro? Call the second agent to call ExampleTool", "chat_history": []}` to `http://localhost:8080/my-agency/get_response_stream` with `httpx2.Client(follow_redirects=True, timeout=None)` and counts `agent`/`callerAgent`/`call_id`/`item_id` occurrences, warning when fewer than 80% carry `agent` (`tests/fastapi_debugging/debug_streaming.py:1036`, `tests/fastapi_debugging/debug_streaming.py:1038`, `tests/fastapi_debugging/debug_streaming.py:1154`).

`tests/fastapi_debugging/server.py:1178` (93 lines) defines `create_agency(load_threads_callback=None)` with `ExampleAgent` → `ExampleAgent2` flow, `ExampleTool(name: str, greeting_type: str = "Hello")`, and serves (`tests/fastapi_debugging/server.py:1216`, `tests/fastapi_debugging/server.py:1207`, `tests/fastapi_debugging/server.py:1242`):
```python
run_fastapi(
    agencies={
        "my-agency": create_agency,
    },
    port=8080,
    app_token_env="APP_TOKEN",
)
```

## Agency integration suites
Gate verbatim (`tests/integration/conftest.py:4689`):
```python
if not os.getenv("OPENAI_API_KEY"):
    pytest.fail("OPENAI_API_KEY not found in environment")
```

`tests/integration/agency/test_agency_context_sharing.py:1275` (102 lines) defines `store_data(ctx, key, value)` via `context.set(key, value)` and `get_data(ctx, key)` via `context.get(key)` on `MasterContext`, drives them with `DeterministicModel()` + `ModelSettings(tool_choice="required")` + `tool_use_behavior="stop_on_first_tool"`, and asserts deprecated `Agency(user_context={...})` / `agency.user_context` paths still work via `pytest.warns(DeprecationWarning, match="Agency\\(user_context=...\\)")` (`tests/integration/agency/test_agency_context_sharing.py:1293`, `tests/integration/agency/test_agency_context_sharing.py:1301`, `tests/integration/agency/test_agency_context_sharing.py:1313`, `tests/integration/agency/test_agency_context_sharing.py:1332`, `tests/integration/agency/test_agency_context_sharing.py:1349`).

`tests/integration/agency/test_agent_handoffs.py:1381` (440 lines) builds `AgentA` orchestrator + `AgentB` intermediate + `AgentC` specialist with `communication_flows=[orchestrator > intermediate, orchestrator > specialist, (intermediate > specialist, Handoff)]`, asserting one runtime `send_message` tool on A with recipients `AgentB`/`AgentC`, `handoffs` on B targeting `AgentC`, and no `send_message_tools` on C (`tests/integration/agency/test_agent_handoffs.py:1423`, `tests/integration/agency/test_agent_handoffs.py:1432`, `tests/integration/agency/test_agent_handoffs.py:1447`, `tests/integration/agency/test_agent_handoffs.py:1453`, `tests/integration/agency/test_agent_handoffs.py:1472`, `tests/integration/agency/test_agent_handoffs.py:1502`).

`tests/integration/agency/test_agent_model_settings.py:1627` (70 lines) checks structured output via `output_type=GreetingSchema` with `greeting`/`recipient`/`num_messages` fields, and checks `ModelSettings(max_tokens=16)` surfaces `max_output_tokens` through `AgentsException` (`tests/integration/agency/test_agent_model_settings.py:1646`, `tests/integration/agency/test_agent_model_settings.py:1687`, `tests/integration/agency/test_agent_model_settings.py:1695`).

`tests/integration/agency/test_multi_agency_support.py:1701` (278 lines) defines `SharedStateTool(BaseTool)` with `value: str` and `action: Literal["set", "get"]` using `self.context.set("test_value", ...)` / `self.context.get("test_value", "NOT_SET")`, registers one `SharedAgent` in `Agency1`/`Agency2` with distinct `user_context`, and tests registration, thread-manager isolation, `MasterContext`/subagent/user-context isolation, concurrent `asyncio.gather` operations, and streaming isolation (`tests/integration/agency/test_multi_agency_support.py:1723`, `tests/integration/agency/test_multi_agency_support.py:1769`, `tests/integration/agency/test_multi_agency_support.py:1785`, `tests/integration/agency/test_multi_agency_support.py:1804`, `tests/integration/agency/test_multi_agency_support.py:1822`, `tests/integration/agency/test_multi_agency_support.py:1849`, `tests/integration/agency/test_multi_agency_support.py:1900`, `tests/integration/agency/test_multi_agency_support.py:1921`).

`tests/integration/agency/test_parent_run_id_tracking.py:1984` (264 lines) builds CEO → Manager → Worker with `communication_flows=[ceo > manager, manager > worker]` and `save_threads_callback=capture_message`, then proves `agent_run_id`/`parent_run_id` lineage: CEO root has `parent_run_id is None`, Manager/Worker parents are `call_`-prefixed `send_message` `call_id`s, in both `get_response(message="Execute project Alpha", agent_name="CEO")` and `get_response_stream(message="Execute streaming project Beta", agent_name="CEO")` paths (`tests/integration/agency/test_parent_run_id_tracking.py:2018`, `tests/integration/agency/test_parent_run_id_tracking.py:2057`, `tests/integration/agency/test_parent_run_id_tracking.py:2070`, `tests/integration/agency/test_parent_run_id_tracking.py:2202`).

Other agency files present (headers only): `test_shared_resources.py:2252` (563 lines, `shared_tools`/`shared_files_folder`/`shared_mcp_servers`), `test_tool_result_history_replay.py:2586` (259 lines).

## Communication, agent, and streaming integration
Headers observed: `tests/integration/agent/test_additional_instructions.py:2849` (171 lines), `tests/integration/agent/test_agent_response_streaming.py:3024` (52 lines), `tests/integration/agent/test_conversation_starters_cache.py:3080` (277 lines), `tests/integration/communication/test_communication.py:3672` (319 lines), `tests/integration/communication/test_send_message_blocking.py:3977` (189 lines), `tests/integration/communication/test_send_message_extra_params.py:4170` (69 lines), `tests/integration/communication/test_streaming_final_result.py:4243` (134 lines), `tests/integration/communication/test_streaming_order_consistency.py:4381` (611 lines), `tests/integration/cli/test_create_agent_template_integration.py:3361` (307 lines).

## FastAPI, files, persistence, and tools integration
`tests/integration/fastapi/conftest.py:4751` factory verbatim (`tests/integration/fastapi/conftest.py:4762`):
```python
@pytest.fixture
def agency_factory():
    """Factory function to create a test agency."""
    def create_agency(load_threads_callback=None, save_threads_callback=None):
        agent = Agent(name="TestAgent", instructions="Base instructions")
        return Agency(
            agent,
            load_threads_callback=load_threads_callback,
            save_threads_callback=save_threads_callback,
        )
    return create_agency
```

FastAPI suite headers: `test_fastapi_additional_instructions.py:4776` (222 lines), `test_fastapi_agui_empty_messages.py:5002` (142 lines), `test_fastapi_agui_oauth.py:5148` (619 lines), `test_fastapi_client_config.py:5497` (494 lines), `test_fastapi_dry_run.py:5846` (112 lines), `test_fastapi_file_processing.py:5962` (505 lines), `test_fastapi_metadata.py:6278` (759 lines), `test_fastapi_stream_cancellation.py:6615` (158 lines), `test_fastapi_user_context.py:6777` (290 lines), `test_fastapi_uvicorn_ws_fallback.py:7071` (76 lines), `test_logging_middleware.py:7151` (526 lines), plus `test_openclaw_*` variants (`test_openclaw_current_app_defaults.py:7532`, `test_openclaw_layout.py:7869`, `test_openclaw_model_auth.py:8128`, `test_openclaw_proxy_requests.py:8267`, `test_openclaw_proxy_streaming.py:8618`, `test_openclaw_response_history.py:8825`, `test_openclaw_runtime_process.py:8920`, `test_openclaw_runtime_startup.py:9120`, `test_openclaw_store_false_reasoning.py:9445`, `test_openclaw_tool_mode.py:9621`) with shared helper `tests/integration/fastapi/_openclaw_test_support.py:4706` exposing `_build_openclaw_config`/`build_openclaw_config` and `reset_openclaw_current_app_defaults`.

Files/persistence/realtime/tools/UI headers: `files/test_file_handling.py:10283` (742 lines), `files/test_file_attachment_citation_extraction.py:10019` (260 lines), `files/test_code_interpreter_attachment_cleanup.py:9963` (52 lines), `files/test_multimodal_outputs.py:10559` (94 lines), `files/test_vector_store_citation_extraction.py:10657` (141 lines), `persistence/test_persistence.py:14215` (351 lines), `persistence/test_agent_to_agent_persistence.py:13665` (365 lines), `persistence/test_context_persistence.py:13944` (143 lines), `persistence/test_thread_isolation_basic.py:14540` (181 lines), `persistence/test_thread_isolation_persistence.py:14725` (232 lines), `persistence/test_loop_scoped_model_clients.py:14091` (120 lines), `realtime/test_realtime.py:14969` (471 lines), `tools/test_ipython_interpreter.py:15476` (405 lines), `tools/test_responses_api_tools.py:16680` (413 lines), `tools/test_present_files_tool.py:16358` (385 lines), `tools/test_persistent_shell_tool.py:16085` (269 lines), `tools/test_load_file_attachment.py:15794` (228 lines), `tools/test_tool_concurrency_integration.py:17001` (154 lines), `ui/test_persistence_helpers.py:14961` (387 lines), `ui/test_terminal_demo.py:14961` (312 lines).

Guardrails/LiteLLM/MCP/fin-agency headers: `guardrails/test_guardrails_integration.py:11834` (323 lines), `litellm_integration/test_litellm_models.py:12474` (117 lines), `mcp/test_mcp_integration.py:12858` (125 lines), `mcp/test_mcp_server.py:12987` (469 lines), `mcp/test_oauth_end_to_end.py:13338` (450 lines), `fin_agency/agency_fin.py:10802` (50 lines) plus `fin_agency/main.py:11312` (220 lines) and `fin_agency/test_agent_run_id_live_fin_agency.py:11536` (297 lines).

## Unit suites by package area
`tests/test_agency_modules/` headers include initialization/responses/reminders/flows/UI/CLI: `test_agency_initialization.py:19038` (298 lines), `test_agency_responses.py:19533` (494 lines), `test_agency_responses_recipient_reminders.py:19865` (415 lines), `test_agent_flow_integration.py:20181` (363 lines), `test_chained_handoffs_runtime.py:20831` (151 lines), `test_agency_oauth_support.py:19340` (189 lines), `test_agency_helpers.py:18789` (245 lines, including optional-dependency import check with `_BlockOptionalDepsFinder` blocking `fastapi`/`uvicorn`), `test_agentswarm_cli_tui.py:20491` (406 lines), `test_ui.py:21237` (409 lines), `test_ui_metadata.py:21564` (179 lines), `test_user_context_deprecation.py:21747` (144 lines), `test_package_exports.py:20986` (67 lines), `test_realtime_demo_launcher.py:21175` (58 lines).

`tests/test_agent_modules/` is the largest unit group. Verified sample `tests/test_agent_modules/test_thread_manager.py:32441` (423 lines):
```python
def test_thread_manager_initialization():
    """Tests that ThreadManager initializes with an empty message store."""
    manager = ThreadManager()
    assert len(manager._store.messages) == 0
    assert manager._load_threads_callback is None
    assert manager._save_threads_callback is None
```
with parametrized `add_message`/`add_messages` cases carrying `agent`/`callerAgent`/`timestamp` fields (`tests/test_agent_modules/test_thread_manager.py:32460`), duplicate-`msg-1` preservation (`tests/test_agent_modules/test_thread_manager.py:32506`), and `function_call_output` duplicate/`call-1` preservation (`tests/test_agent_modules/test_thread_manager.py:32537`, `tests/test_agent_modules/test_thread_manager.py:32560`). Remaining headers cover streaming/persistence/reminders/MCP/guardrails/tools: `test_execution_streaming.py:26311` (415 lines), `test_execution_stream_persistence_fake_id.py:25982` (503 lines), `test_system_reminders.py:30765` (553 lines) plus lifecycle/review/runner/streaming regressions, `test_mcp_manager.py:28479` (1156 lines), `test_mcp_oauth.py:28869` (933 lines), `test_openrouter_reasoning.py:30010` (1193 lines), `test_agent_file_manager.py:22665` (796 lines), `test_conversation_starters_cache.py:25426` (761 lines), `test_agui_adapter.py:23523` (487 lines), and send-message extras `send_message/test_extra_params.py:21984` (239 lines) / `send_message/test_deprecated_reminder_override.py:21901` (79 lines).

Remaining unit groups by header:

| Group | Representative files |
|---|---|
| `test_fastapi_utils_modules/` | `test_endpoint_handlers.py:35525` (934 lines), `test_endpoint_handlers_final_messages_payload.py:35857` (465 lines), `test_openai_client_config_models.py:35857` (2221 lines), `test_oauth_support.py:36876` (1638 lines), `test_file_handler.py:36556` (316 lines), `test_tool_endpoints.py:35458` (256 lines), `test_cors_config.py:35458` (63 lines) |
| `test_tools_modules/` | `test_tool_system.py:33707` (500 lines), `test_function_tool_compat.py:33707` (257 lines), `test_utils.py:33707` (238 lines), `test_tool_factory_openapi.py:33707` (157 lines), `test_mcp_config_strict_mode.py:33707` (70 lines) |
| `test_utils_modules/` | `test_usage_tracking.py:33707` (584 lines), `test_create_agent_template.py:33707` (355 lines), `test_files.py:33707` (315 lines), `test_usage_tracking_costs.py:33707` (140 lines), `test_model_utils.py:33707` (37 lines) |
| `test_build_modules/` | `test_hatch_build.py:33759` (217 lines), `test_retired_model_guard.py:33759` (79 lines), `test_dependency_constraints.py:33707` (48 lines) |
| `test_cli_modules/` | `test_migrate_agent.py:34344` (239 lines), `test_main.py:34180` (160 lines), `test_import_tool.py:34069` (107 lines) |
| `test_messages_modules/` + `test_realtime_modules/` + `test_integrations_modules/` + `test_example_modules/` | `test_message_formatter_history_protocol.py:33707` (379 lines), `test_response_input_sanitizer.py:33707` (133 lines), `test_xai_model.py:33707` (129 lines), `test_realtime.py:33707` (116 lines), `test_observability_example.py:34587` (67 lines) |

## Truncated files
The chunk marks the following bodies as truncated, so claims above avoid their unseen contents: `tests/data/files/generated_data.json:263` (90409 chars cut), `tests/deterministic_model.py:848` (3386 chars cut), `tests/integration/agency/test_agent_handoffs.py:1624` (9738 chars cut), `tests/integration/agency/test_multi_agency_support.py:1981` (34 chars cut), `tests/integration/agency/test_shared_resources.py:2583` (9792 chars cut), `tests/integration/communication/test_communication.py:3974` (965 chars cut), `tests/integration/communication/test_streaming_order_consistency.py:4686` (12533 chars cut), `tests/integration/fastapi/test_fastapi_client_config.py:5494` (10054 chars cut), `tests/integration/fastapi/test_fastapi_dry_run.py:5843` (5198 chars cut), `tests/integration/fastapi/test_fastapi_file_processing.py:6275` (8963 chars cut), `tests/integration/fastapi/test_fastapi_metadata.py:6612` (14608 chars cut), `tests/integration/fastapi/test_logging_middleware.py:7529` (5951 chars cut), `tests/integration/fastapi/test_openclaw_proxy_streaming.py:8615` (6167 chars cut), `tests/integration/fastapi/test_openclaw_store_false_reasoning.py:9442` (1125 chars cut), `tests/integration/files/test_file_handling.py:9960` (3739 chars cut), plus further `(truncated, ...)` markers throughout the remaining integration and `test_*_modules/` entries in the 43628-line chunk.

**Covers:** `tests/` test suites and verification harnesses: `tests/README.md`, `tests/__init__.py`, `tests/conftest.py`, `tests/deterministic_model.py`, `tests/response_history_helpers.py`, `tests/response_history_samples.py`, `tests/data/files/`, `tests/data/schemas/pastebin.json`, `tests/data/scripts/stdio_server.py`, `tests/data/tools/`, `tests/fastapi_debugging/`, `tests/integration/conftest.py`, `tests/integration/agency/`, `tests/integration/agent/`, `tests/integration/cli/`, `tests/integration/communication/`, `tests/integration/fastapi/`, `tests/integration/files/`, `tests/integration/fin_agency/`, `tests/integration/guardrails/`, `tests/integration/litellm_integration/`, `tests/integration/mcp/`, `tests/integration/persistence/`, `tests/integration/realtime/`, `tests/integration/tools/`, `tests/integration/ui/`, `tests/test_agency_modules/`, `tests/test_agent_modules/`, `tests/test_build_modules/`, `tests/test_cli_modules/`, `tests/test_example_modules/`, `tests/test_fastapi_utils_modules/`, `tests/test_integrations_modules/`, `tests/test_messages_modules/`, `tests/test_realtime_modules/`, `tests/test_tools_modules/`, `tests/test_utils_modules/`
