[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** The `docs/` tree is the Mintlify user manual for Agency Swarm, documenting agencies, agents, tools, running/serving, and observability with copy-paste code.
## Key points
- `docs/` holds 67 source files covering welcome/getting-started, core framework (agencies, agents, tools), additional features, platform, references, migration, FAQ, and docs infrastructure (`05-docs.md:5`).
- Agency Context is run-scoped data on `MasterContext` shared via `.get`/`.set` without putting data in messages, with session state kept outside `Agency` and passed per call with `context_override` (`docs/additional-features/agency-context.mdx:29`, `05-docs.md:29-33`).
- Guardrails split into input (before the agent, `tripwire_triggered` + `output_info`, non-strict vs strict via `raise_input_guardrail_error`) and output (after draft, retry up to `validation_attempts`, then raise) (`05-docs.md:1224-1258`, `05-docs.md:1517-1546`, `05-docs.md:1641-1656`).
- Serving is documented in two paths: `run_fastapi()` / `agency.run_fastapi(...)` for REST agencies and tools, and `run_mcp(tools=[...])` for streamable-HTTP MCP tool endpoints, both gated by an `APP_TOKEN` bearer env var (`05-docs.md:810-825`, `05-docs.md:1799-1819`, `05-docs.md:999`, `05-docs.md:1846`).
- Streaming has two documented directions: consuming `agency.get_response_stream(message)` events (`response.output_text.delta`) and tools injecting progress via `self.context.streaming_context.put_event(...)` with `self.tool_call_id` for correlation (`05-docs.md:2145`, `05-docs.md:2189-2203`).
- Custom communication flows are built by subclassing `SendMessage` (extra `Field()` params, unique `tool_name` starting with `send_message`) or `Handoff` (`add_reminder`, per-agent `handoff_reminder`), selected per edge in `communication_flows=[(ceo > worker, Handoff)]` (`05-docs.md:525-541`, `05-docs.md:581-584`, `05-docs.md:594-621`).
- Third-party models go through LiteLLM (`litellm/...` model strings or a LiteLLM proxy via `AsyncOpenAI(base_url=...)` + `OpenAIChatCompletionsModel`), with documented limits (no hosted tools, no handoffs between patched/unpatched models) and a `loop_scoped_http_client()` fix for event-loop binding (`05-docs.md:2362-2367`, `05-docs.md:2495-2516`, `05-docs.md:2570-2574`).
- Five chunk-embedded files are truncated in the source chunk, so claims about their tails are withheld: `fastapi-integration.mdx`, `mcp-oauth.mdx`, `migration/guide.mdx`, `openapi.json`, `references/api.mdx` (`05-docs.md:1133`, `05-docs.md:5937`, `05-docs.md:7060`, `05-docs.md:7279`, `05-docs.md:9163`).
---
## Additional features
### Agency context (`additional-features/agency-context.mdx`)
Run-scoped shared state on `MasterContext`; BaseTools use `self.context`, function tools use `ctx.context` (`05-docs.md:53-56`, `05-docs.md:62`):
```python
self.context.set('database_context', context)   # BaseTool
context = self.context.get('database_context')  # BaseTool
ctx.context.set('market_analysis', market_analysis)  # function_tool
user_prefs = ctx.context.get('user_preferences', {}) # with default
```
```python
response = await agency.get_response("Analyze my portfolio.", context_override=session_context)
session_context = response.context_wrapper.context.user_context  # carry forward
```
`Agency(user_context=...)` / `agency.user_context` are deprecated (emit `DeprecationWarning`); migrate to caller-owned dict + `context_override` (`05-docs.md:36`).
### Guardrails (`additional-features/guardrails/`)
Signatures documented verbatim (`05-docs.md:1237-1244`, `05-docs.md:1527-1534`):
```python
@input_guardrail
async def my_input_guardrail(context: RunContextWrapper, agent: Agent, user_input: str | list[str]) -> GuardrailFunctionOutput:
@output_guardrail
async def my_output_guardrail(context: RunContextWrapper, agent: Agent, response_text: str | BaseModel) -> GuardrailFunctionOutput:
```
| Mode | `raise_input_guardrail_error` | Caller sees | Persisted entry (`message_origin`) |
|---|---|---|---|
| Non-strict (default) | `False` | guidance as `final_output` / `message_output_created` | assistant message, `input_guardrail_message` (`05-docs.md:1367-1374`, `05-docs.md:1456-1459`) |
| Strict | `True` | `InputGuardrailTripwireTriggered` raised | system message, `input_guardrail_error` (`05-docs.md:1376-1384`, `05-docs.md:1456-1459`) |
| Output retry | `validation_attempts` | agent gets system message with `output_info`, retries | system message, `output_guardrail_error` (`05-docs.md:1627-1637`, `05-docs.md:1675`) |
| `validation_attempts` | Behavior (`05-docs.md:1652-1656`) |
|---|---|
| `0` | fail-fast, immediate exception |
| `1` (default) | one retry after initial failure |
| `2+` | multiple retries |
`Handoff` agent-to-agent communication can bypass input guardrails (`05-docs.md:1503-1505`).
### Streaming (`additional-features/streaming.mdx`)
Consume text deltas, skip tool-call argument deltas (`05-docs.md:2158-2167`):
```python
async for event in agency.get_response_stream(message):
    if hasattr(data, "delta") and hasattr(data, "type"):
        if data.type == "response.output_text.delta": ...
        elif data.type == "response.function_call_arguments.delta": continue
```
Tool-side injection, three methods (`05-docs.md:2189-2203`, `05-docs.md:2205-2207`, `05-docs.md:2240-2242`, `05-docs.md:2295-2297`): raw values via `streaming_ctx.put_event("step 1/3: ...")`; SDK `RawResponsesStreamEvent(ResponseTextDeltaEvent(... type="response.output_text.delta"))`; custom `ToolProgressEvent(call_id, status, delta, error)` model. `put_event()` output is client-visible only, never added to agent history (`05-docs.md:2348-2350`).
### Voice agents (`additional-features/voice-agents/`)
Same `Agent` API plus `voice=`; one voice per call, picked from `run_realtime(voice=)` first, then entry agent `voice=`, then provider default (`05-docs.md:2749`, `05-docs.md:2780-2788`). OpenAI voices include `alloy, ash, ballad, cedar, coral, echo, marin, sage, shimmer, verse`; xAI voices `ara, eve, leo, rex, sal` (`05-docs.md:2774-2776`). Deploy via `run_realtime(agency=agency, provider="openai", model="gpt-realtime-2", ...)` with `/realtime` websocket, `/incoming-call` + `/twilio/media-stream` for Twilio, or `RealtimeDemoLauncher.start(agency, model="gpt-realtime-2", voice="marin")` for the bundled browser client (`05-docs.md:2598-2615`, `05-docs.md:2661-2666`, `05-docs.md:2671`).
### FastAPI + deployment (`additional-features/fastapi-integration.mdx`, `deployment-to-production.mdx`, `mcp-tools-server.mdx`)
```python
pip install "agency-swarm[fastapi]"   # optional extra (05-docs.md:804)
agency.run_fastapi()                  # single agency
run_fastapi(agencies={"support": create_support_agency, "sales": create_sales_agency}, tools=[health_check], app_token_env="APP_TOKEN", cors_origins=[...])
run_mcp(tools=[echo_function])        # streamable-HTTP MCP server, default port 8000
```
| `run_fastapi` param | Default | Meaning (`05-docs.md:829-843`) |
|---|---|---|
| `host` / `port` | `"127.0.0.1"` / `8000` | bind interface/port (`"0.0.0.0"` for all) |
| `app_token_env` | `"APP_TOKEN"` | env var for `Authorization: Bearer` auth; absent = disabled |
| `return_app` | `false` | return FastAPI app instead of serving |
| `cors_origins` | `["*"]` | allowed origins (`["*"]` forces `allow_credentials=False`) |
| `enable_agui` / `enable_logging` / `logs_dir` | `false` / `false` / `"activity-logs"` | AG-UI streaming / `/get_logs` / log folder |
| `allowed_local_file_dirs` | `None` | allowlist for local `file_urls` |
| `enable_realtime` / `realtime_options` | `false` / `{}` | mount `/<agency>/realtime` websocket + overrides |
| `oauth_user_id_dependency` / `verify_oauth_callback_user` | `None` / `false` | trusted user-ID dependency for OAuth agencies |
Endpoints: `/your_agency_name/get_response`, `/get_response_stream`, `/cancel_response_stream` (hidden when `enable_agui=True`), `/get_metadata`, `/realtime` (when enabled), `/tool/<name>`, `/openapi.json`, `/docs`, `/redoc` (`05-docs.md:849-858`). Request fields include `message`, `chat_history`, `recipient_agent`, `file_ids`, `file_urls`, `additional_instructions`, `user_context` (run-scoped `context_override`, not shown to LLM), `client_config` (`base_url`/`api_key`/`litellm_keys`, OpenAI + LiteLLM models only) (`05-docs.md:1085-1110`). Production requires `OPENAI_API_KEY` (+ recommended `APP_TOKEN`) and thread persistence via `load_threads_callback`/`save_threads_callback` (`05-docs.md:649-654`, `05-docs.md:687-699`).
### Models and providers (`third-party-models.mdx`, `azure-openai.mdx`)
```python
gemini_agent = Agent(name="GeminiAgent", instructions="...", model="litellm/gemini/gemini-2.0-flash")
custom_client = AsyncOpenAI(api_key="xxx", base_url="http://localhost:4000", http_client=loop_scoped_http_client())
model=OpenAIChatCompletionsModel(model="gemini/gemini-2.0-flash", openai_client=custom_client)
```
LiteLLM needs `uv add "agency-swarm[litellm]"` with `override-dependencies = ["openai>=3,<4"]` (pip install fails on the stale `openai<3` pin); proxy-server path installs `litellm[proxy]` in its own environment (`05-docs.md:2369`, `05-docs.md:2377-2389`, `05-docs.md:2428-2436`). Azure path uses `AsyncAzureOpenAI(api_key, azure_endpoint, api_version)` + `OpenAIChatCompletionsModel(model="<deployment-name>", openai_client=...)` (`05-docs.md:355-380`).
### Custom communication flows (`additional-features/custom-communication-flows/`)
```python
class SendMessageTask(SendMessage):
    tool_name = "send_message_task"  # must start with "send_message", unique per sender
    task: str = Field(description=(...))
agency = Agency(agent, other_agent, communication_flows=[(agent > other_agent, SendMessageWithContext)])
class NoReminderHandoff(Handoff):
    add_reminder = False
recipient = Agent(name="CustomHandoffAgent", handoff_reminder="You are now the active agent. ...")
```
Pre-made classes table: `SendMessage` (default, sync + CoT) vs `Handoff` (unidirectional control transfer) (`05-docs.md:517-520`).
### Observability / few-shot (`observability.mdx`, `few-shot-examples.mdx`)
`usage` payload fields: `request_count`, `cached_tokens`, `input_tokens`, `output_tokens`, `total_tokens`, `total_cost` (+ optional `reasoning_tokens`); three tracing paths: built-in `with trace(...)` (OpenAI), `@observe()` (Langfuse), `agentops.init/start_trace/end_trace` (AgentOps) (`05-docs.md:1965-1984`, `05-docs.md:2018-2102`). Few-shot via message history (scalable) or `instructions` text (simple); `ModelSettings(include_usage=False)` disables usage (`05-docs.md:1156`, `05-docs.md:1210`, `05-docs.md:979-986`).
## Core framework
### Agencies (`core-framework/agencies/`)
`Agency` positional entry points + `communication_flows` tuples `(sender, receiver)` / `(sender > receiver)` / `(receiver < sender)`; patterns table: Handoff (very high reliability, low autonomy, lower cost) vs Orchestrator-Worker/`SendMessage` (lower reliability mitigated with guardrails, very high autonomy, higher cost) (`05-docs.md:3228-3232`, `05-docs.md:3316-3333`). Agency params: `*entry_points_args`, `communication_flows`, `name`, `shared_instructions`, `shared_tools`, `shared_tools_folder`, `shared_files_folder`, `shared_mcp_servers`, `send_message_tool_class`, `load_threads_callback`, `save_threads_callback` (`05-docs.md:3385-3398`). Run via `copilot_demo()`, `await agency.get_response(message, additional_instructions, recipient_agent)`, `get_response_sync`, `npx @vrsen/agentswarm` TUI (Plan/Build/Run modes, `@AgentName` mentions), `agency.tui()` secondary path, `visualize(output_file, include_tools, open_browser)` / `get_agency_graph(include_tools)` (`05-docs.md:3464-3508`, `05-docs.md:3087-3091`, `05-docs.md:3144-3148`, `05-docs.md:3582-3597`, `05-docs.md:3639-3643`).
### Agents (`core-framework/agents/`, `core-framework/third-party-agents/`)
Core `Agent` params: `name` (required), `instructions`, `description`, `model` (default `gpt-6-luna`, reasoning effort `"medium"`), `model_settings`, `tools`, `tools_folder`, `files_folder` (`*_vs_<id>` auto-adds `FileSearchTool`), `mcp_servers`, `input_guardrails`, `output_guardrails`, `output_type`; extras: `validation_attempts=1`, `raise_input_guardrail_error=False`, `system_reminders` (string/callable/`EveryNToolCalls(n, ...)`), `handoff_reminder`, `include_search_results=False`, `include_web_search_sources=True`, `conversation_starters`, `quick_replies`, `cache_conversation_starters` (`05-docs.md:4006-4037`, `05-docs.md:3739`, `05-docs.md:3754-3755`, `05-docs.md:3759-3790`, `05-docs.md:3830-3861`, `05-docs.md:4048`). Advanced notes: `ModelSettings(parallel_tool_calls=False)` vs per-tool `ToolConfig.one_call_at_a_time`; reminder state lives on `agency_swarm.Runner` with `run_state_to_json`/`run_state_from_json` for resume (`05-docs.md:3725-3735`, `05-docs.md:3813-3828`). Built-in SDK tools: `WebSearchTool`, `FileSearchTool`, `ComputerTool`, `CodeInterpreterTool`, `ImageGenerationTool`, `LocalShellTool`, `FunctionTool`, `HostedMCPTool`; framework tools: `IPythonInterpreter`, `PersistentShellTool`, `LoadFileAttachment` (images + PDFs only) (`05-docs.md:3904-3919`, `05-docs.md:4299-4318`, `05-docs.md:4409-4411`). `OpenClawAgent` is a delegated worker (not top-level delegator), reaching OpenClaw via same-app `/openclaw/v1` proxy (`attach_openclaw_to_fastapi`), custom `host/port/api_path`, or external `base_url` + `api_key`; `OPENCLAW_TOOL_MODE=worker` for delegated workers (`05-docs.md:4084-4119`, `05-docs.md:4212-4256`, `05-docs.md:4186-4193`).
### Tools (`core-framework/tools/`)
Two authoring styles: `BaseTool` subclass (Pydantic fields + `async def run(self)`) vs `@function_tool` async function with `ctx: RunContextWrapper[MasterContext]` first arg (`05-docs.md:4961-4964`, `05-docs.md:4971`, `05-docs.md:5143-5156`). `ToolConfig` table (`05-docs.md:4681-4684`):
| Name | Type | Default | Use |
|---|---|---|---|
| `one_call_at_a_time` | `bool` | `False` | serialize one tool (DB, rate limits); global alternative `ModelSettings(parallel_tool_calls=...)` |
| `strict` | `bool` | `False` | enforce exact schema match for mission-critical/nested schemas |
Multimodal outputs: `ToolOutputImage` / `ToolOutputImageDict{type:"image", image_url|file_id}`, `ToolOutputFileContent(file_url|file_id|file_data+filename)`, `ToolOutputText`, or lists thereof; helpers `tool_output_image_from_path`, `tool_output_file_from_path` (PDF only), `tool_output_file_from_url`; `function_tool` and `BaseTool` support them identically (`05-docs.md:4741-4778`, `05-docs.md:4785-4821`, `05-docs.md:4831-4847`, `05-docs.md:4890-4903`). Validation via `@field_validator` (single/multi/format) and `@model_validator(mode='after')` (cross-field/date-range/conditional); OpenAPI via `Agent(schemas_folder, api_params, api_headers)` or `ToolFactory.from_openapi_schema(schema, headers, params, strict)`; MCP via `MCPServerStdio` (local command), `MCPServerSse` / `MCPServerStreamableHttp` (URL + headers), `HostedMCPTool(tool_config={type:"mcp", server_label, server_url, require_approval, headers})`, `MCPServerOAuth(url, name, scopes, redirect_uri, ...)` with token cache `~/.agency-swarm/mcp-tokens/` (`05-docs.md:5292-5459`, `05-docs.md:5981-6016`, `05-docs.md:5525-5612`, `05-docs.md:5716-5764`, `05-docs.md:5853-5913`).
## Welcome, platform, references, migration, project pages
Welcome: framework overview (OpenAI Agents SDK/Responses API base), `pip install agency-swarm` in a venv, then From Scratch (manual `agency-swarm create-agent-template`, `agency.py`, `agency_manifesto.md`), Starter Template repo, or Cursor IDE (`.cursorrules` + Composer `Cmd+I`) (`05-docs.md:9855`, `05-docs.md:9825-9827`, `05-docs.md:9454-9487`, `05-docs.md:9718-9739`, `05-docs.md:9338-9385`). Agency-vs-frameworks comparison table positions Agency Swarm (business use) vs AutoGen (research) vs CrewAI (local playgrounds) (`05-docs.md:9289-9307`). Platform docs cover Agencii credits (Daily 25/day reset midnight UTC, Monthly 2000 Pro, Refill never-expire; consumed Daily→Monthly→Refill), pricing (Free $0/5 agencies, Pro $20/unlimited), widget `widget.init(id, selector, additionalInstructions)` + `widget-control` events (`open-widget`, `set-widget-context`, `send-message-to-widget`), API auth (`Bearer sk-agencii-...`), Slack/WhatsApp-Twilio/Zapier/n8n (`n8n-nodes-agencii`) integrations, marketplace `OnboardingTool` in repo-root `onboarding_tool.py` extending `BaseTool`, and OpenClaw deploy (`OPENCLAW_HOME=/app/mnt/openclaw`) (`05-docs.md:7448-7462`, `05-docs.md:8831-8855`, `05-docs.md:7326`, `05-docs.md:8054-8077`, `05-docs.md:7836-7840`, `05-docs.md:8430-8434`, `05-docs.md:8679`). API reference documents `Agency(...)` constructor, `get_response`/`get_response_sync`/`get_response_stream` (`message`, `recipient_agent`, `context_override`, `hooks_override`, `run_config`, `file_ids`, `additional_instructions`, `agency_context_override`), `run_fastapi`, `get_agency_graph`/`get_metadata`, `visualize`, `tui`, `copilot_demo` (`05-docs.md:8877-9139`). Migration v0.x→v1.x: `agency_chart`→positional args + `communication_flows`, `threads_callbacks`→`load/save_threads_callback` (thread IDs→full histories), `temperature/top_p/response_validator/get_completion`→`model/model_settings/output_guardrails/get_response` async (`05-docs.md:6708-6735`, `05-docs.md:6740-6804`, `05-docs.md:7044-7060`). Contributing requires Python 3.12+, `pip install -e ".[dev]"`, `pytest` / `pytest --cov=agency_swarm tests/`, `ruff check . --fix`, pre-commit (`05-docs.md:2951-3013`, `05-docs.md:3053-3061`).
## Docs infrastructure
`docs.json` (Mintlify `maple` theme, Framework/Platform/Extras tabs, nav groups for Tools/Agents/Third-Party Agents/Agencies/Additional Features/References/Contributing/Migration/FAQ) (`05-docs.md:6190-6419`); `docs/.prettierrc` (`semi:true, singleQuote:false, tabWidth:2, printWidth:120, bracketSpacing:true, arrowParens:"always", trailingComma:"none"`) (`05-docs.md:8-17`); `docs/analise_docs.py` readability audit (`textstat` Flesch-Kincaid/SMOG/ARI/Coleman-Liau over `.mdx`/`.md`, threshold 15, `readability_report.csv`) (`05-docs.md:2871-2927`); `docs/openapi.json` (Agencii Platform API, Bearer auth, `/get_response`, `/create_new_chat`, API v2 attachments/allowances) (`05-docs.md:7066-7278`).
**Covers:** `docs/` — `additional-features/` (agency-context, azure-openai, custom-communication-flows, deployment-to-production, fastapi-integration, few-shot-examples, guardrails, mcp-tools-server, observability, streaming, third-party-models, voice-agents), `core-framework/` (agencies, agents, third-party-agents, tools), `welcome/` (overview, installation, getting-started, ai-agency-vs-other-frameworks), `platform/` (overview, pricing, how-credits-work, additional-instructions, integrations, marketplace), `contributing/`, `migration/`, `references/api.mdx`, `tutorials/`, `extras/`, `faq.mdx`, `docs.json`, `docs/openapi.json`, `docs/.prettierrc`, `docs/analise_docs.py`
*Truncated in chunk, not summarized beyond visible lines: `docs/additional-features/fastapi-integration.mdx` (cut at `05-docs.md:1133`, +8978 chars), `docs/core-framework/tools/mcp-oauth.mdx` (cut at `05-docs.md:5937`, +3791 chars), `docs/migration/guide.mdx` (cut at `05-docs.md:7060`, +1198 chars), `docs/openapi.json` (cut at `05-docs.md:7279`, +17567 chars), `docs/references/api.mdx` (cut at `05-docs.md:9163`, +8044 chars).*
