> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** `examples/` provides runnable Agency Swarm v1.x demos for multi-agent collaboration, shared context, streaming, guardrails, persistence, file/vision search, UIs, FastAPI serving, and MCP/OAuth integrations.
## Key points
- `examples/` contains 42 source files of runnable v1.x demos run with `python examples/<name>.py` after setting `OPENAI_API_KEY` (`examples/README.md:11`, `examples/README.md:50`).
- Multi-agent orchestration is demonstrated by `multi_agent_workflow.py` with `PortfolioManager > RiskAnalyst` and `PortfolioManager > ReportGenerator` flows plus `RiskAssessment`/`InvestmentReport` `output_type` structs (`examples/multi_agent_workflow.py:3806`, `examples/multi_agent_workflow.py:3719`, `examples/multi_agent_workflow.py:3726`).
- Shared state is demonstrated by `agency_context.py` where `store_customer_data`/`get_customer_data` use `ctx.context.set("customer_data", ...)` / `ctx.context.get("customer_data")` on `MasterContext` (`examples/agency_context.py:106`, `examples/agency_context.py:117`).
- Custom agent-to-agent messaging is demonstrated by subclassing `SendMessage` (e.g. `SendMessageWithContext` with `tool_name = "send_message_with_context"` and `key_moments: str` / `decisions: str` fields) and `Handoff` (e.g. `NoReminderHandoff` with `add_reminder = False`) (`examples/custom_send_message.py:668`, `examples/custom_send_message.py:682`, `examples/handoffs.py:2099`).
- File and web retrieval are demonstrated by `agent_file_storage.py` (`files_folder`, `include_search_results=True`, `tool_choice="file_search"`), `message_attachments.py` (`file_ids=[...]`), and `web_search.py` (`WebSearchTool(filters=Filters(allowed_domains=[...]))`) (`examples/agent_file_storage.py:408`, `examples/message_attachments.py:3582`, `examples/web_search.py:4686`).
- Serving and voice/UIs are demonstrated by `fastapi_integration/server.py` (`run_fastapi(agencies={"my-agency": create_agency}, port=8080)`), `interactive/tui.py` (`agency.tui()` / `create_demo_agency().tui(show_reasoning=True)`), `interactive/copilot_demo.py` (`CopilotDemoLauncher().start(agency)`), and `interactive/realtime/demo.py` (`RealtimeDemoLauncher.start(...)`) (`examples/fastapi_integration/server.py:1883`, `examples/interactive/tui.py:2739`, `examples/interactive/copilot_demo.py:2236`, `examples/interactive/realtime/demo.py:2479`).
- MCP and observability are demonstrated by `mcp_servers.py` (`MCPServerStdio`, `HostedMCPTool`), `mcp_oauth/` (`MCPServerOAuth`, `FileTokenStorage`, `GitHubProvider`/`GoogleProvider`), `interactive/third_party_models.py` (`model="litellm/anthropic/claude-sonnet-4-20250514"`), and `observability.py` (`trace("OpenAI tracing")`, `@observe()`, `agentops.init(...)`) (`examples/mcp_servers.py:3415`, `examples/mcp_servers.py:3476`, `examples/mcp_oauth/github_client.py:2863`, `examples/mcp_oauth/github_server.py:3041`, `examples/interactive/third_party_models.py:2616`, `examples/observability.py:4019`, `examples/observability.py:4048`).
---
## Overview and package layout
`examples/README.md:11` states "This directory contains runnable examples demonstrating key features of Agency Swarm v1.x." (`examples/README.md:11`).

`examples/__init__.py:56` exists "to avoid top-level module name collisions" so `mypy` treats `examples/customer_service/main.py` and `examples/researcher_app/main.py` as distinct modules (`examples/__init__.py:56`).

README grouping (`examples/README.md:13`, `examples/README.md:23`, `examples/README.md:28`, `examples/README.md:32`, `examples/README.md:37`, `examples/README.md:44`, `examples/README.md:47`):

| Group | Files |
|---|---|
| Core Functionality | `multi_agent_workflow.py`, `agency_context.py`, `streaming.py`, `system_reminders.py`, `guardrails_input.py`, `guardrails_output.py`, `custom_persistence.py`, `tools.py` |
| File Handling & Search | `agent_file_storage.py`, `message_attachments.py`, `web_search.py` |
| Agent Communication | `custom_send_message.py`, `interactive/hybrid_communication_flows.py` |
| User Interfaces | `agency_visualization.py`, `interactive/tui.py`, `interactive/copilot_demo.py` |
| Integration & External Services | `fastapi_integration/` (`server.py`, `client.py`), `interactive/realtime/demo.py`, `mcp_servers.py` |
| Model Providers | `interactive/third_party_models.py` |
| Observability | `observability.py` |

## Core multi-agent workflows
`examples/multi_agent_workflow.py:3684` creates a financial-analysis workflow with `PortfolioManager (orchestrator)`, `RiskAnalyst (specialist)`, and `ReportGenerator (specialist)` (`examples/multi_agent_workflow.py:3690`).

Verbatim agent and flow definitions (`examples/multi_agent_workflow.py:3767`, `examples/multi_agent_workflow.py:3780`, `examples/multi_agent_workflow.py:3792`, `examples/multi_agent_workflow.py:3806`):
```python
portfolio_manager = Agent(
    name="PortfolioManager",
    tools=[fetch_market_data],
    output_type=str,
)
risk_analyst = Agent(
    name="RiskAnalyst",
    tools=[analyze_risk_factors],
    output_type=RiskAssessment,
)
report_generator = Agent(
    name="ReportGenerator",
    tools=[format_professional_report],
    output_type=InvestmentReport,
)
agency = Agency(
    portfolio_manager,
    communication_flows=[
        portfolio_manager > risk_analyst,
        portfolio_manager > report_generator,
    ],
    shared_instructions="Provide accurate, professional financial analysis.",
)
```

Structured outputs (`examples/multi_agent_workflow.py:3719`, `examples/multi_agent_workflow.py:3726`):
```python
class RiskAssessment(BaseModel):
    risk_level: str = Field(..., description="Overall risk level (Low/Moderate/High)")
    risk_score: str = Field(..., description="Risk score out of 10")
    key_risks: list[str] = Field(..., description="List of key risk factors")
    recommendation: str = Field(..., description="Risk-based recommendation")

class InvestmentReport(BaseModel):
    executive_summary: str = Field(..., description="Brief executive summary")
    market_position: str = Field(..., description="Current market position analysis")
    risk_analysis: str = Field(..., description="Risk analysis summary")
    final_recommendation: str = Field(..., description="Final investment recommendation")
```

`examples/handoffs.py:2030` demonstrates a `DevLead > SecurityEngineer > ComplianceOfficer > DevLead` handoff chain with default, disabled, and custom reminders (`examples/handoffs.py:2035`).

## Agency context sharing
`examples/agency_context.py:82` is a "Simple demonstration of sharing data between agents using agency context" where "one agent can store data and another can retrieve it" (`examples/agency_context.py:84`).

Verbatim storage tools (`examples/agency_context.py:105`, `examples/agency_context.py:116`, `examples/agency_context.py:128`):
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

@function_tool
async def analyze_customer(ctx: RunContextWrapper[MasterContext]) -> str:
    context: MasterContext = ctx.context
    customer_data = context.get("customer_data")
    analysis = {"customer_id": customer_data["id"], "risk_level": "low", "recommendation": "approved"}
    context.set("customer_analysis", analysis)
```

Agency wiring and session passing (`examples/agency_context.py:185`, `examples/agency_context.py:196`, `examples/agency_context.py:208`):
```python
agency = Agency(
    data_agent,
    communication_flows=[data_agent > analyst_agent],
)
session_context = {"session_id": "demo_session", "system": "agency_context_demo"}
response1 = await agency.get_response(
    message="Please store customer data: ID 'CUST123', name 'Alice Johnson'",
    context_override=session_context,
)
```

## Streaming, reminders, guardrails, persistence, tools
`examples/streaming.py:4084` shows `agency.get_response_stream(message)` and filtering `response.output_text.delta` while skipping `response.function_call_arguments.delta` (`examples/streaming.py:4193`, `examples/streaming.py:4206`, `examples/streaming.py:4214`).

`examples/system_reminders.py:4253` is "The simplest way to add a reminder before every reply" via exact parameter (`examples/system_reminders.py:4256`, `examples/system_reminders.py:4271`, `examples/system_reminders.py:4278`):
```python
REMINDER_TEXT = "Before replying, end with one clear next step."
reminder_agent = Agent(
    name="ReminderAgent",
    instructions="You are a helpful assistant. Keep replies short, friendly, and practical.",
    system_reminders=REMINDER_TEXT,
)
```

Guardrails (`examples/guardrails_input.py:1895`, `examples/guardrails_output.py:1986`):

| File | Decorator / params | Behavior |
|---|---|---|
| `guardrails_input.py:1938` | `@input_guardrail async def require_support_topic(context: RunContextWrapper, agent: Agent, user_input: str \| list[str])` with `raise_input_guardrail_error=False` on `CustomerSupportAgent` (`examples/guardrails_input.py:1964`) | Delegates to `GuardrailAgent` (`output_type=RelevanceDecision`) and returns `tripwire_triggered=True` for non-support topics |
| `guardrails_output.py:1993` | `@output_guardrail(name="ForbidSensitiveEmail") async def forbid_sensitive_email(context: RunContextWrapper, agent: Agent, response_text: str)` with `validation_attempts=1` on `SupportPilot` (`examples/guardrails_output.py:2007`) | Returns `tripwire_triggered=True` if `"@" in response_text` |

`examples/custom_persistence.py:464` persists "thread data between different sessions using callback functions" with `load_threads_callback=lambda: load_threads(chat_id)` and `save_threads_callback=lambda messages: save_threads(messages)` writing `PERSISTENCE_DIR / "thread_data.json"` (`examples/custom_persistence.py:556`, `examples/custom_persistence.py:510`).

`examples/tools.py:4319` implements "the same Add operation two ways: BaseTool and @function_tool, each with field and model validators" (`examples/tools.py:4321`):
```python
class AddTool(BaseTool):
    a: int = Field(..., ge=0, description="First addend (>= 0)")
    b: int = Field(..., ge=0, description="Second addend (>= 0)")
    @field_validator("a", "b")
    @classmethod
    def cap_each_value(cls, v: int) -> int:
        if v > 100:
            raise ValueError("each value must be <= 100")
        return v
    @model_validator(mode="after")
    def cap_sum(self) -> "AddTool":
        if self.a + self.b > 100:
            raise ValueError("sum must be <= 100")
        return self
    class ToolConfig:
        strict: bool = True
    def run(self) -> str:
        return str(self.a + self.b)
```
(`examples/tools.py:4342`, `examples/tools.py:4353`, `examples/tools.py:4360`, `examples/tools.py:4366`, `examples/tools.py:4369`).

## File handling, search, attachments, multimodal
`examples/agent_file_storage.py:359` attaches `files_folder=str(docs_dir)` with `include_search_results=True`, `model="gpt-6-luna"`, `ModelSettings(tool_choice="file_search")`, and `tool_use_behavior="stop_on_first_tool"`, then queries `"What is the badge number for Marcus Chen?"` (answer `"7401"`) and extracts citations via `extract_vector_store_citations(response)` (`examples/agent_file_storage.py:408`, `examples/agent_file_storage.py:433`, `examples/agent_file_storage.py:436`, `examples/agent_file_storage.py:439`).

`examples/message_attachments.py:3524` provides "file attachments to agents after the agency has been initialized" via `file_ids=[uploaded_file.id, uploaded_image.id]` for `data/sample_report.pdf` and `data/shapes_and_text.png`, and separately sends base64 vision input with `{"type": "input_image", "detail": "high", "image_url": f"data:image/png;base64,..."}` (`examples/message_attachments.py:3565`, `examples/message_attachments.py:3582`, `examples/message_attachments.py:3616`).

`examples/web_search.py:4653` limits search to trusted OpenAI domains (`examples/web_search.py:4686`):
```python
WebSearchTool(
    filters=Filters(
        allowed_domains=[
            "openai.com",
            "developer.openai.com",
            "platform.openai.com",
            "help.openai.com",
        ]
    ),
    search_context_size="medium",
)
```

`examples/multimodal_outputs.py:3852` defines `LoadShowcaseImage` returning `tool_output_image_from_path(self.path, detail=self.detail)` for `DATA_DIR / "daily_revenue.png"` and `LoadReferenceReport` returning `tool_output_file_from_url(self.source_url)` for `REFERENCE_PDF_URL` (`examples/multimodal_outputs.py:3880`, `examples/multimodal_outputs.py:3890`, `examples/multimodal_outputs.py:3876`).

## Custom communication flows
`examples/custom_send_message.py:663` configures "agent-to-agent communication via `communication_flows` using a custom SendMessage tool" (`examples/custom_send_message.py:638`):
```python
class SendMessageWithContext(SendMessage):
    tool_name = "send_message_with_context"
    key_moments: str = Field(description=(...))
    decisions: str = Field(description=(...))
```
(`examples/custom_send_message.py:668`, `examples/custom_send_message.py:671`, `examples/custom_send_message.py:673`, `examples/custom_send_message.py:682`).

Flow wiring with optional agency fallback (`examples/custom_send_message.py:735`, `examples/custom_send_message.py:751`):
```python
agency = Agency(
    coordinator,
    specialist,
    communication_flows=[
        (coordinator > specialist, SendMessageWithContext),
        (specialist > coordinator, Handoff),
    ],
    shared_instructions="Use key decisions to guide analysis tool selection.",
)
# agency = Agency(..., send_message_tool_class=SendMessageWithContext)
```

`examples/interactive/hybrid_communication_flows.py:2251` combines "SendMessage tools and handoffs" with `ProjectManager`, `Developer`, and `SecurityExpert` roles, defining `SendMessageWithProjectContext` with `tool_name = "send_message_with_context"` plus `project_phase: str` and `priority_level: str` fields (`examples/interactive/hybrid_communication_flows.py:2331`, `examples/interactive/hybrid_communication_flows.py:2336`, `examples/interactive/hybrid_communication_flows.py:2342`).

`examples/handoffs.py:2099` disables the default handoff reminder by subclassing (`examples/handoffs.py:2099`):
```python
class NoReminderHandoff(Handoff):
    add_reminder = False  # True by default
```

## Visualization and interactive UIs
`examples/agency_visualization.py:239` "generates an interactive HTML file showing your agency structure with drag & drop and zoom" via (`examples/agency_visualization.py:242`, `examples/agency_visualization.py:325`):
```python
html_file = agency.visualize(
    output_file="agency_interactive_demo.html",
    include_tools=True,
    open_browser=True,
)
```
Demo agency uses `(dev < ceo > pm > dev)` and `(dev > qa, Handoff)` flows with `name="Software Development Agency"` (`examples/agency_visualization.py:296`).

| UI entry | Launcher / call |
|---|---|
| `interactive/tui.py:2635` TUI demo exercising reasoning, handoffs, web/file search (`examples/interactive/tui.py:2642`) | `create_demo_agency().tui(show_reasoning=True)` (`examples/interactive/tui.py:2739`); agents `UserSupportAgent` + `MathAgent` with `(support, math, Handoff)` and `conversation_starters=[...]` (`examples/interactive/tui.py:2712`, `examples/interactive/tui.py:2732`) |
| `interactive/copilot_demo.py:2175` Copilot UI with frontend+backend servers (`examples/interactive/copilot_demo.py:2178`) | `launcher = CopilotDemoLauncher(); launcher.start(agency)` (`examples/interactive/copilot_demo.py:2235`) |
| `interactive/realtime/demo.py:2410` realtime voice demo (`examples/interactive/realtime/demo.py:2411`) | `RealtimeDemoLauncher.start(VOICE_AGENCY, provider=..., model=..., voice=..., turn_detection=...)` with `REALTIME_PROVIDER` in `{"openai","xai"}`, `turn_detection={"type":"server_vad","create_response":True,"interrupt_response":True}` (`examples/interactive/realtime/demo.py:2447`, `examples/interactive/realtime/demo.py:2456`, `examples/interactive/realtime/demo.py:2479`) |

## FastAPI integration
`examples/fastapi_integration/README.md:911` points to canonical docs at `docs/additional-features/fastapi-integration.mdx` and summarizes runnable samples (`examples/fastapi_integration/README.md:913`).

`examples/fastapi_integration/server.py:1759` serves agencies via `run_fastapi(agencies={"my-agency": create_agency}, port=8080, app_token_env="APP_TOKEN")` with `UserSupportAgent` (`WebSearchTool`, `files_folder`, `Reasoning(effort="low")`) and `MathAgent` (`CalculationTool`, `Reasoning(effort="high")`) linked by `(agent, agent2, Handoff)` (`examples/fastapi_integration/server.py:1818`, `examples/fastapi_integration/server.py:1822`, `examples/fastapi_integration/server.py:1837`, `examples/fastapi_integration/server.py:1883`).

Endpoints and contracts (`examples/fastapi_integration/README.md:954`, `examples/fastapi_integration/README.md:981`):

| Endpoint / event | Purpose |
|---|---|
| `POST /my-agency/get_response` | Regular response; returns `400` for OAuth-enabled MCP flows |
| `POST /my-agency/get_response_stream` | SSE streaming; required for OAuth (`MCPServerOAuth` / `enable_hosted_mcp_tool_oauth`) |
| `GET /my-agency/get_metadata` | Agency structure metadata |
| `POST /tool/<ToolName>`, `GET /openapi.json`, `GET /docs` | Standalone-tool serving via `run_fastapi(tools=[MyTool])` (`examples/fastapi_integration/README.md:1000`) |
| `event: meta` → `event: oauth_redirect` → `event: oauth_status` → keepalive `: keepalive <timestamp>` → `event: messages` → `event: end` | OAuth streaming order (`examples/fastapi_integration/README.md:987`) |

`examples/fastapi_integration/client.py:1071` tests regular, SSE streaming (`httpx2.stream("POST", url, json=payload)`), cancel (`POST /my-agency/cancel_response_stream` with `cancel_mode` `"immediate" | "after_turn"`), and metadata endpoints, propagating `agent`/`callerAgent` and appending `new_messages` to `chat_history` (`examples/fastapi_integration/client.py:1143`, `examples/fastapi_integration/client.py:1194`, `examples/fastapi_integration/client.py:1137`).
`examples/fastapi_integration/print_openapi_schema.py:1691` diffs FastAPI `/openapi.json` against `ToolFactory.get_openapi_schema([ExampleTool], ...)` for nested `GreetingRequest`/`GreetingOptions` models (`examples/fastapi_integration/print_openapi_schema.py:1715`, `examples/fastapi_integration/print_openapi_schema.py:1742`).
`examples/fastapi_integration/notion_hosted_mcp_tool.py:1361` wires `enable_hosted_mcp_tool_oauth(HostedMCPTool(tool_config=Mcp(type="mcp", server_label="notion", server_url="https://mcp.notion.com/mcp", require_approval="never")))` with `oauth_token_path="./data/oauth-tokens"` and demo route `GET /demo/notion` (`examples/fastapi_integration/notion_hosted_mcp_tool.py:1558`, `examples/fastapi_integration/notion_hosted_mcp_tool.py:1580`, `examples/fastapi_integration/notion_hosted_mcp_tool.py:1603`).
`examples/fastapi_integration/oauth_agency.py:1615` defines `MCPServerOAuth(url="http://localhost:8001/mcp", name="github", scopes=["repo","user"], use_env_credentials=False)` with `--message` / `--recipient` one-shot CLI flags (`examples/fastapi_integration/oauth_agency.py:1638`, `examples/fastapi_integration/oauth_agency.py:1663`).

## MCP servers and OAuth
`examples/mcp_servers.py:3371` connects "to the pre-made MCP servers" at `examples/utils/stdio_mcp_server.py` and `examples/utils/sse_mcp_server.py`, defaulting `APP_TOKEN` to `"test_token_123"` (`examples/mcp_servers.py:3374`, `examples/mcp_servers.py:3411`):
```python
stdio_server = MCPServerStdio(
    MCPServerStdioParams(command=sys.executable, args=[_STDIO_SERVER_PATH], env={"APP_TOKEN": app_token}),
    cache_tools_list=True,
)
```
(`examples/mcp_servers.py:3415`).

`examples/mcp_oauth/README.md:2744` marks `MCPServerOAuth` examples as local-development (browser opens on script machine) and directs SaaS use to FastAPI SSE flow (`examples/mcp_oauth/README.md:2750`).

| File | Server / client pattern |
|---|---|
| `mcp_oauth/notion_client.py:3304` | Hosted: `MCPServerOAuth(url="https://mcp.notion.com/mcp", name="notion", redirect_uri="http://localhost:8000/auth/callback", callback_handler=local_callback_handler)` (`examples/mcp_oauth/notion_client.py:3332`) |
| `mcp_oauth/github_client.py:2804` + `mcp_oauth/github_server.py:2987` | Self-hosted: `FastMCP(name="OAuth Test Server", auth=GitHubProvider(...))` exposing `get_secret_message`/`oauth_echo`/`get_protected_data`/`add_numbers`; client uses DCR with `use_env_credentials=False`, `scopes=["user"]` (`examples/mcp_oauth/github_server.py:3048`, `examples/mcp_oauth/github_client.py:2863`) |
| `mcp_oauth/google_client.py:3150` + `mcp_oauth/google_server.py:3222` | Self-hosted: `GoogleProvider(..., required_scopes=["openid","https://www.googleapis.com/auth/gmail.readonly"])` exposing `get_user_info`/`test_auth` (`examples/mcp_oauth/google_server.py:3265`, `examples/mcp_oauth/google_server.py:3277`) |

`examples/utils/stdio_mcp_server.py:4490` exposes `get_unique_id()` and `get_current_time(args: TimeArgs)` via `run_mcp(tools=[...], transport="stdio")` (`examples/utils/stdio_mcp_server.py:4491`, `examples/utils/stdio_mcp_server.py:4518`).
`examples/utils/sse_mcp_server.py:4436` exposes `GetSecretWordTool` (returns `"Strawberry"`/`"Apple"` by seed parity) and `list_directory()` via `run_mcp(..., transport="sse")` (`examples/utils/sse_mcp_server.py:4447`, `examples/utils/sse_mcp_server.py:4468`).

## Third-party models and observability
`examples/interactive/third_party_models.py:2495` routes `StrategyAgent` (`openai/gpt-6-luna`), `MarketResearchAgent` (`litellm/gemini/gemini-2.5-pro-preview-03-25` with `web_search_options`), and `TechnicalAgent` (`litellm/anthropic/claude-sonnet-4-20250514`) with `litellm.modify_params = True` and `agency.tui()` entry (`examples/interactive/third_party_models.py:2540`, `examples/interactive/third_party_models.py:2587`, `examples/interactive/third_party_models.py:2616`, `examples/interactive/third_party_models.py:2629`).

`examples/observability.py:3926` wraps the same CEO/Developer/DataAnalyst agency in three tracers (`examples/observability.py:3981`):
```python
with trace("OpenAI tracing"):
    response = await agency_instance.get_response(message=input_message)
@observe()
async def get_response_wrapper(message: str):
    return await agency_instance.get_response(message=message)
agentops.init(auto_start_session=True, trace_name="Agentops tracing", tags=["openai", "agentops-example"])
```
(`examples/observability.py:4019`, `examples/observability.py:4032`, `examples/observability.py:4048`).

## Utilities and fixture data
`examples/utils.py:4525` provides `print_history`, `temporary_files_folder(source_subdir="data")`, `iter_agent_messages`, `iter_send_message_calls`, `format_json_call`, `print_highlighted_send_message_args`, and `print_send_message_exchange` for inspecting `thread_manager.get_all_messages()` and `send_message*` calls (`examples/utils.py:4553`, `examples/utils.py:4575`, `examples/utils.py:4602`, `examples/utils.py:4611`, `examples/utils.py:4627`, `examples/utils.py:4637`).
`examples/data/favorite_books.txt:794` lists 20 books and `examples/data/research_report.txt:819` holds fictional Q3-2024 `AZURE FALCON` report data (badge `#7401` for `Chen, M.`) used by file-search queries (`examples/data/research_report.txt:822`, `examples/data/research_report.txt:894`).

**Covers:** `examples/` runnable demos and multi-agent usage patterns: `examples/README.md`, `examples/__init__.py`, `examples/agency_context.py`, `examples/agency_visualization.py`, `examples/agent_file_storage.py`, `examples/custom_persistence.py`, `examples/custom_send_message.py`, `examples/handoffs.py`, `examples/guardrails_input.py`, `examples/guardrails_output.py`, `examples/message_attachments.py`, `examples/multi_agent_workflow.py`, `examples/multimodal_outputs.py`, `examples/mcp_servers.py`, `examples/observability.py`, `examples/streaming.py`, `examples/system_reminders.py`, `examples/tools.py`, `examples/web_search.py`, `examples/utils.py`, `examples/fastapi_integration/README.md`, `examples/fastapi_integration/server.py`, `examples/fastapi_integration/client.py`, `examples/fastapi_integration/notion_hosted_mcp_tool.py`, `examples/fastapi_integration/oauth_agency.py`, `examples/fastapi_integration/print_openapi_schema.py`, `examples/interactive/copilot_demo.py`, `examples/interactive/hybrid_communication_flows.py`, `examples/interactive/tui.py`, `examples/interactive/third_party_models.py`, `examples/interactive/realtime/__init__.py`, `examples/interactive/realtime/demo.py`, `examples/mcp_oauth/README.md`, `examples/mcp_oauth/github_client.py`, `examples/mcp_oauth/github_server.py`, `examples/mcp_oauth/google_client.py`, `examples/mcp_oauth/google_server.py`, `examples/mcp_oauth/notion_client.py`, `examples/utils/sse_mcp_server.py`, `examples/utils/stdio_mcp_server.py`, `examples/data/favorite_books.txt`, `examples/data/research_report.txt`
