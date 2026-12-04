> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` tree is a 297-file executable corpus demonstrating every SDK surface — text patterns, tools, handoffs, MCP, memory, model adapters, realtime/voice/live, and sandbox workspaces — plus the runner that executes them in auto mode.
## Key points
- Execution is owned by the repository runner and Make targets: `make examples-run` runs the full auto-mode workflow, with `EXAMPLES_ARGS` passthrough, `make examples-run-background`/`examples-status`/`examples-stop`/`examples-logs`/`examples-tail`, and `EXAMPLES_LOG` selecting the tail file (examples/README.md:3-12).
- Every normal run writes a main log plus per-example logs under `.tmp/examples-start-logs/`, and `--filter <substring>` re-runs a focused subset (examples/README.md:14).
- Defaults preserve auto input and approvals, include interactive examples, and exclude server, audio, and external examples unless selected; `EXAMPLES_UV_EXTRAS` controls optional `uv` extras and `EXAMPLES_INCLUDE_INTERACTIVE`/`EXAMPLES_INCLUDE_SERVER`/`EXAMPLES_INCLUDE_AUDIO`/`EXAMPLES_INCLUDE_EXTERNAL` override inclusion (examples/README.md:15-16).
- `examples/auto_mode.py` provides `is_auto_mode()` (`EXAMPLES_INTERACTIVE_MODE=auto`), `input_with_fallback(prompt, fallback)`, and `confirm_with_fallback(prompt, default=True)` so examples run deterministically without prompts (examples/auto_mode.py:10-33).
- `examples/run_examples.py` discovers `__main__`-guarded files under `examples/` via `MAIN_PATTERN`, skips interactive/server/audio/external unless included, and writes per-example logs to `.tmp/examples-start-logs` with a main summary log (examples/run_examples.py:1-35).
- `examples/__init__.py` makes the directory a package so `mypy` treats `examples/customer_service/main.py` and `examples/researcher_app/main.py` as distinct `main` modules instead of colliding (examples/__init__.py:1-4).
- The `examples-run-analysis` repository skill is analysis-only: it inspects the main log, per-example logs, and example source after a manual run and never starts, retries, stops, or controls the process (examples/README.md:17-19).
---
## Runner and auto-mode harness
`examples/README.md` defines the run contract (examples/README.md:1-19):

| Setting | Meaning in chunk |
|---|---|
| `make examples-run` | Complete auto-mode workflow in the foreground (examples/README.md:3) |
| `EXAMPLES_ARGS="--filter basic"` | Runner-argument passthrough; focused re-run (examples/README.md:7-14) |
| `EXAMPLES_ARGS="--include-server --include-audio"` | Opt in to server/audio examples (examples/README.md:8) |
| `make examples-run-background` / `examples-status` / `examples-stop` / `examples-logs` / `examples-tail` | Remaining lifecycle targets (examples/README.md:10) |
| `EXAMPLES_LOG` | Selects a specific file for `examples-tail` (examples/README.md:10) |
| `.tmp/examples-start-logs/` | Main log plus per-example logs on every normal run (examples/README.md:14) |
| `EXAMPLES_UV_EXTRAS` | Optional dependency extras installed by `uv`; empty disables extras (examples/README.md:15) |
| `EXAMPLES_INCLUDE_INTERACTIVE` / `EXAMPLES_INCLUDE_SERVER` / `EXAMPLES_INCLUDE_AUDIO` / `EXAMPLES_INCLUDE_EXTERNAL` | Environment inclusion overrides (examples/README.md:16) |

Verbatim auto-mode helpers (examples/auto_mode.py:10-33):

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

Verbatim runner header (examples/run_examples.py:1-10):

```python
"""Run multiple example entry points with optional auto mode and logging.

Features:
* Discovers ``__main__``-guarded example files under ``examples/``.
* Skips interactive/server/audio/external examples unless explicitly included.
* Auto mode (``EXAMPLES_INTERACTIVE_MODE=auto``) enables deterministic inputs,
  auto-approvals, and turns on interactive examples by default.
* Writes per-example logs to ``.tmp/examples-start-logs`` and a main summary log.
"""
```

Exact names: `ROOT_DIR`, `EXAMPLES_DIR`, `MAIN_PATTERN = re.compile(r"__name__\s*==\s*['\"]__main__['\"]")`, `LOG_DIR_DEFAULT`, `ARTIFACTS_DIR_DEFAULT`, `DISCOVERY_EXCLUDE`, `DEFAULT_AUTO_SKIP` (examples/run_examples.py:29-45).

## Agent patterns (`examples/agent_patterns/`)
`examples/agent_patterns/README.md` indexes the patterns (examples/agent_patterns/README.md:1-66): hosted multi-agent (`hosted_multi_agent_beta.py`), deterministic flows (`deterministic.py`), handoffs/routing (`routing.py`), agents-as-tools (`agents_as_tools.py`, `agents_as_tools_streaming.py` with `on_stream`, `agents_as_tools_structured.py` with `Agent.as_tool()` parameters), LLM-as-a-judge (`llm_as_a_judge.py`), parallelization (`parallelization.py`), guardrails (`input_guardrails.py`, `output_guardrails.py`), and human-in-the-loop (`human_in_the_loop.py`, `human_in_the_loop_custom_rejection.py`, `human_in_the_loop_server.py`).

Verbatim orchestrator construction (examples/agent_patterns/agents_as_tools.py:31-51):

```python
orchestrator_agent = Agent(
    name="orchestrator_agent",
    instructions=(
        "You are a translation agent. You use the tools given to you to translate."
        "If asked for multiple translations, you call the relevant tools in order."
        "You never translate on your own, you always use the provided tools."
    ),
    tools=[
        spanish_agent.as_tool(
            tool_name="translate_to_spanish",
            tool_description="Translate the user's message to Spanish",
        ),
        french_agent.as_tool(
            tool_name="translate_to_french",
            tool_description="Translate the user's message to French",
        ),
        italian_agent.as_tool(
            tool_name="translate_to_italian",
            tool_description="Translate the user's message to Italian",
        ),
    ],
)
```

Exact parameter names: `tool_name`, `tool_description` on `Agent.as_tool()`; `on_stream=handle_stream` streams nested-agent events via `AgentToolStreamEvent` (examples/agent_patterns/agents_as_tools_streaming.py:40-53); structured variant adds `parameters=TranslationInput` with optional `include_input_schema` and `input_builder` (examples/agent_patterns/agents_as_tools_structured.py:32-46); conditional variant adds `is_enabled=True | french_spanish_enabled | european_enabled` plus `needs_approval=True` for HITL (examples/agent_patterns/agents_as_tools_conditional.py:55-80).

Deterministic flow is outline → checker gate → story: `story_outline_agent`, `outline_checker_agent` with `output_type=OutlineCheckerOutput(good_quality: bool, is_scifi: bool)`, `story_agent` with `output_type=str`, all wrapped in `with trace("Deterministic story flow")` (examples/agent_patterns/deterministic.py:12-57).

Forced tool use shows `ModelSettings(tool_choice="required")` with `tool_use_behavior="run_llm_again" | "stop_on_first_tool" | custom_tool_use_behavior` (examples/agent_patterns/forcing_tool_use.py:50-68). Hosted multi-agent uses `OpenAIHostedMultiAgentModel(model="gpt-5.6-sol", config={"max_concurrent_subagents": 3})` with a local `get_proposal` function tool (examples/agent_patterns/hosted_multi_agent_beta.py:30-41).

Guardrails run in parallel and raise `InputGuardrailTripwireTriggered` / `OutputGuardrailTripwireTriggered` on tripwire (examples/agent_patterns/README.md:52-57); the math-homework input guardrail calls a `guardrail_agent` returning `MathHomeworkOutput(reasoning: str, is_math_homework: bool)` and returns `GuardrailFunctionOutput(output_info=..., tripwire_triggered=...)` (examples/agent_patterns/input_guardrails.py:13-40).

HITL variants: base flow serializes `RunState` to `.cache/agent_patterns/human_in_the_loop/result.json` with `state.to_json()` / `RunState.from_json(agent, ...)` and `state.approve(interruption)` / `state.reject(interruption)` (examples/agent_patterns/human_in_the_loop.py:85-100); custom-rejection variant adds `RunConfig(tool_error_formatter=tool_error_formatter)` plus per-call `state.reject(interruption, rejection_message=...)` (examples/agent_patterns/human_in_the_loop_custom_rejection.py:22-52); server variant keeps `RunState` server-side in `ApprovalServer` with `owner_id`, `state_string`, single-use `decision_ids`, and never accepts client-supplied `RunState` or identity from the body (examples/agent_patterns/human_in_the_loop_server.py:40-80); streaming variant resumes with `Runner.run_streamed(main_agent, state)` and `result.to_state()` (examples/agent_patterns/human_in_the_loop_stream.py:68-80).

## Basic text usage (`examples/basic/`)
Minimal verbatim entry (examples/basic/hello_world.py:1-21):

```python
import asyncio

from agents import Agent, Runner


async def main():
    agent = Agent(
        name="Assistant",
        instructions="You only respond in haikus.",
    )

    result = await Runner.run(agent, "Tell me about recursion in programming.")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
```

Variants: `hello_world_gpt_5.py` sets `model="gpt-5.6-sol"` with `ModelSettings(reasoning=Reasoning(effort="low"), verbosity="low")` (examples/basic/hello_world_gpt_5.py:8-15); `hello_world_gpt_oss.py` builds `OpenAIChatCompletionsModel(model="gpt-oss:20b", openai_client=AsyncOpenAI(...))` and calls `set_tracing_disabled(True)` (examples/basic/hello_world_gpt_oss.py:10-20); `hello_world_jupyter.ipynb` is the notebook form (examples/basic/hello_world_jupyter.ipynb:1-46).

Verbatim function tool (examples/basic/tools.py:18-30):

```python
class Weather(BaseModel):
    city: str = Field(description="The city name")
    temperature_range: str = Field(description="The temperature range in Celsius")
    conditions: str = Field(description="The weather conditions")


@tool
def get_weather(city: Annotated[str, "The city to get the weather for"]) -> Weather:
    """Get the current weather information for a specified city."""
```

Other files in this module cover `agent_lifecycle_example.py` (`CustomAgentHooks(AgentHooks)`), `dynamic_system_prompt.py`, image/PDF inputs (`local_image.py`, `remote_image.py`, `remote_pdf.py`, `local_file.py`, `image_tool_output.py`), `lifecycle_example.py`, `previous_response_id.py`, `prompt_template.py`, `retry.py` / `retry_litellm.py`, streaming (`stream_text.py`, `stream_items.py`, `stream_function_call_args.py`, `stream_ws.py`), `tool_guardrails.py`, `trace_redaction.py` (`RedactingExporter(TracingExporter)` with `set_trace_processors`), and `usage_tracking.py` (examples/basic/agent_lifecycle_example.py:1-20; examples/basic/trace_redaction.py:1-20; examples/basic/stream_text.py:1-22).

## Tools (`examples/tools/`)
Host-execution warning is verbatim (examples/tools/shell.py:1-6):

```python
"""Run approved commands on the host, without sandbox isolation.

Use only with a trusted operator who reviews every command. Approved commands can
read or modify host files and access the network; a restricted child environment
does not prevent those actions. For isolated execution, see
examples/tools/container_shell_inline_skill.py or examples/sandbox/docker/.
"""
```

Exact names: `ShellTool`, `ShellCommandRequest`, `ShellCommandOutput`, `ShellResult`, `ShellCallOutcome`, `ShellOnApprovalFunctionResult`, `ToolApprovalItem`, `ShellExecutor(cwd)` with `action.commands` and `action.timeout_ms` (examples/tools/shell.py:15-40); `shell_human_in_the_loop.py` adds approvals; `local_shell_skill.py`, `container_shell_inline_skill.py`, and `container_shell_skill_reference.py` show skill variants.

Verbatim web search (examples/tools/web_search.py:5-18):

```python
async def main():
    agent = Agent(
        name="Web searcher",
        instructions="You are a helpful agent.",
        tools=[WebSearchTool(user_location={"type": "approximate", "city": "New York"})],
    )

    with trace("Web search example"):
        result = await Runner.run(
            agent,
            "search the web for 'local sports news' and give me 1 interesting update in a sentence.",
        )
```

`web_search_filters.py` adds `Filters`, `ALLOWED_DOMAINS = ["developers.openai.com"]`, and helpers `extract_url_citations` / `extract_web_search_source_urls` from `examples/web_search_utils.py`, which defines `URLCitation(title: str, url: str)` and filters `url_citation` annotations (examples/tools/web_search_filters.py:1-25; examples/web_search_utils.py:1-40). `code_interpreter.py` uses `CodeInterpreterTool(tool_config={"type": "code_interpreter", "container": {"type": "auto"}})` on `model="gpt-5.6-sol"` (examples/tools/code_interpreter.py:14-28); `codex.py` / `codex_same_thread.py`, `computer_use.py`, `file_search.py`, `image_generator.py`, `programmatic_tool_calling.py`, `tool_search.py`, and the `skills/csv-workbench/` playbook cover the remaining hosted/tool patterns.

## Handoffs, customer service, and research coordinators
`examples/handoffs/message_filter.py` defines `spanish_handoff_message_filter(handoff_message_data: HandoffInputData)` which returns unfiltered history on GPT-5 (`is_gpt_5_default()`) and otherwise calls `handoff_filters.remove_all_tools(...)` plus `HandoffInputData(input_history=..., pre_handoff_items=..., new_items=...)` or `.clone()` (examples/handoffs/message_filter.py:15-40); `message_filter_streaming.py` is the streaming twin.

`examples/customer_service/main.py` defines `AirlineAgentContext(passenger_name, confirmation_number, seat_number, flight_number)` and `faq_lookup_tool(question: str)` matching `["bag", "baggage", "luggage", "carry-on", "hand luggage", "hand carry"]`, wired with `handoff`, `RECOMMENDED_PROMPT_PREFIX`, `HandoffOutputItem`, and `input_with_fallback` (examples/customer_service/main.py:20-45).

`examples/research_bot/manager.py` defines `ResearchManager.run(query)` as plan → search → write: `_plan_searches` (`planner_agent` → `WebSearchPlan`/`WebSearchItem`), `_perform_searches` (`search_agent`), `_write_report` (`writer_agent` → `ReportData`), wrapped in `with trace("Research trace", trace_id=trace_id)` with `gen_trace_id()` and `Printer` updates (examples/research_bot/manager.py:12-40). `examples/financial_research_agent/` extends the same shape with planner → `WebSearchTool` search → `fundamentals_analysis` / `risk_analysis` sub-analyst tools → writer → verifier, run via `python -m examples.financial_research_agent.main` (examples/financial_research_agent/README.md:1-25).

## MCP and hosted MCP
Local MCP variants each pair `main.py` with a server: `sse_example` (`MCPServerSse`, `SSE_HOST`/`SSE_PORT`/`SSE_URL`, `mcp_servers=[mcp_server]`, `ModelSettings(tool_choice="required")`, prompts `"Add these numbers: 7 and 22."` and `"What's the weather in Tokyo?"`) (examples/mcp/sse_example/main.py:1-35); plus `streamablehttp_example`, `streamablehttp_custom_client_example`, `streamable_http_remote_example`, `sse_remote_example`, `filesystem_example`, `git_example`, `get_all_mcp_tools_example`, `tool_filter_example`, `prompt_server` (`server.py` + `main.py`), and `manager_example` (`app.py`, `mcp_server.py`, `smoke_test.py` with FastAPI + Streamable HTTP endpoints).

Verbatim hosted MCP (examples/hosted_mcp/simple.py:12-28):

```python
agent = Agent(
    name="Assistant",
    instructions=f"You can use the DeepWiki hosted MCP server to inspect {repo}.",
    model_settings=ModelSettings(tool_choice="required"),
    tools=[
        HostedMCPTool(
            tool_config={
                "type": "mcp",
                "server_label": "deepwiki",
                "server_url": "https://mcp.deepwiki.com/mcp",
                "require_approval": "never",
            }
        )
    ],
)
```

Exact parameter names: `tool_config={"type": "mcp", "server_label": ..., "server_url": ..., "require_approval": "never"}` on `HostedMCPTool`; `stream=True/False` selects `Runner.run_streamed` with `run_item_stream_event` logging vs `Runner.run` (examples/hosted_mcp/simple.py:29-40). `hosted_mcp/human_in_the_loop.py`, `hosted_mcp/on_approval.py`, and `hosted_mcp/connectors.py` cover approval-gated hosted tools.

## Memory / sessions (`examples/memory/`)
Verbatim session reuse (examples/memory/sqlite_session_example.py:18-36):

```python
session_id = "conversation_123"
session = SQLiteSession(session_id)
result = await Runner.run(
    agent,
    "What city is the Golden Gate Bridge in?",
    session=session,
)
result = await Runner.run(agent, "What state is it in?", session=session)
```

Exact names: `SQLiteSession(session_id)`, `session=session` on `Runner.run`, `session.get_items(limit=2)` / `session.get_items()` (examples/memory/sqlite_session_example.py:37-55). The module fans out to `advanced_sqlite_session_example.py`, `compaction_session_example.py`, `compaction_session_stateless_example.py`, `dapr_session_example.py` (PostgreSQL credentials required, auto-skipped), `encrypted_session_example.py`, `file_session.py` / `file_hitl_example.py`, `hitl_session_scenario.py`, `memory_session_hitl_example.py`, `mongodb_session_example.py`, `openai_session_example.py` / `openai_session_hitl_example.py`, `redis_session_example.py` (`redis://localhost:6379/0`), and `sqlalchemy_session_example.py`.

## Model providers, reasoning, and search utils
`examples/model_providers/README.md` routes through LiteLLM and any-llm adapters with OpenRouter defaults requiring one API key (examples/model_providers/README.md:1-10). Verbatim adapter (examples/model_providers/litellm_provider.py:20-38):

```python
agent = Agent(
    name="Assistant",
    instructions="You only respond in haikus.",
    model=LitellmModel(model=model, api_key=api_key),
    tools=[get_weather],
)
```

Run forms: `uv run examples/model_providers/litellm_provider.py --model openrouter/openai/gpt-5.4-mini` (examples/model_providers/litellm_provider.py:13-18); siblings are `litellm_auto.py`, `any_llm_provider.py`, `any_llm_auto.py`, `custom_example_agent.py`, `custom_example_global.py`, `custom_example_provider.py`. `examples/reasoning_content/main.py` reads reasoning summaries on `MODEL_NAME = os.getenv("REASONING_MODEL_NAME") or "gpt-5.6"` via `OpenAIProvider().get_model(MODEL_NAME)` and `model.stream_response(system_instructions=...)` for streaming vs non-streaming (examples/reasoning_content/main.py:1-40); `gpt_oss_stream.py` and `runner_example.py` are the siblings.

## Realtime, live, and voice
CLI realtime verbatim setup (examples/realtime/cli/demo.py:1-40):

```python
CHUNK_LENGTH_S = 0.04  # 40ms aligns with realtime defaults
SAMPLE_RATE = 24000
FORMAT = np.int16
CHANNELS = 1
agent = RealtimeAgent(
    name="Assistant",
    instructions="You always greet the user with 'Top of the morning to you'.",
    tools=[get_weather],
)
```

Exact names: `RealtimeAgent`, `RealtimeRunner`, `RealtimeSession`, `RealtimeSessionEvent`, `RealtimePlaybackTracker`, `RealtimeModelConfig` (examples/realtime/cli/demo.py:12-20); web app under `examples/realtime/app/` (`agent.py`, `server.py`, `static/app.js`, `audio-playback.worklet.js`, `audio-recorder.worklet.js`, `index.html`, `test_frontend.py`); Twilio under `examples/realtime/twilio/` (`server.py`, `twilio_handler.py`) and `examples/realtime/twilio_sip/` (`agents.py`, `server.py`).

`examples/live/app/` is the GPT Live specialist demo (`agent.py`, `delegation.py`, `server.py`, `static/app.js`, `index.html`, `test_ui.cjs`) with run/customize/boundary/offline-check sections in its README (examples/live/app/README.md:1-30; examples/live/app/server.py:1-30).

Verbatim voice workflow (examples/voice/streamed/my_workflow.py:44-64):

```python
class MyWorkflow(VoiceWorkflowBase):
    def __init__(self, secret_word: str, on_start: Callable[[str], None]):
        self._input_history: list[TResponseInputItem] = []
        self._current_agent = agent
        self._secret_word = secret_word.lower()
        self._on_start = on_start

    async def run(self, transcription: str) -> AsyncIterator[str]:
        ...
        result = Runner.run_streamed(self._current_agent, self._input_history)
        async for chunk in VoiceWorkflowHelper.stream_text_from(result):
            yield chunk
        self._input_history = result.to_input_list()
        self._current_agent = result.last_agent
```

Exact names: `VoiceWorkflowBase`, `VoiceWorkflowHelper.stream_text_from`, `prompt_with_handoff_instructions`, `handoffs=[spanish_agent]`, `model="gpt-5.6-sol"` (examples/voice/streamed/my_workflow.py:1-43); `examples/voice/static/` (`main.py`, `util.py`) is the non-streamed twin.

## Sandbox (`examples/sandbox/`)
`examples/sandbox/README.md` splits the surface into small API examples, cloud backends (`extensions/` for E2B/Modal/Daytona plus Cloudflare/Vercel/Runloop/Blaxel/Temporal runners), tutorial scaffold (`tutorials/`), tutorials, workflow examples, and shared files (examples/sandbox/README.md:1-30):

| Example | Run | What it shows per chunk |
|---|---|---|
| `basic.py` | `uv run python examples/sandbox/basic.py` | Manifest → `SandboxAgent` → streamed result (examples/sandbox/README.md:12-15) |
| `handoffs.py` | `uv run python examples/sandbox/handoffs.py` | Handoffs with sandbox-backed agents (examples/sandbox/README.md:16) |
| `sandbox_agent_capabilities.py` | `uv run python examples/sandbox/sandbox_agent_capabilities.py` | Workspace capabilities config (examples/sandbox/README.md:17) |
| `sandbox_agent_with_tools.py` | `uv run python examples/sandbox/sandbox_agent_with_tools.py` | Sandbox capabilities plus host tools; starts MCP v2 reference server (examples/sandbox/README.md:18) |
| `sandbox_agents_as_tools.py` | `uv run python examples/sandbox/sandbox_agents_as_tools.py` | Sandbox agents exposed as tools (examples/sandbox/README.md:19) |
| `memory.py` / `memory_s3.py` / `memory_multi_agent_multiturn.py` | see README rows | Snapshot resume, S3-backed memory, shared-workspace layouts (examples/sandbox/README.md:21-23) |
| `shared_session_workdirs.py` | shared live sandbox | Per-run `cwd` for Shell/`view_image`/`apply_patch`; not confinement (examples/sandbox/README.md:24) |
| `unix_local_pty.py` / `unix_local_runner.py` | Unix-local backend | PTY exercise; host processes with `sandbox-exec` limits on macOS, no confinement on Linux (examples/sandbox/README.md:25-28) |

Verbatim manifest builder (examples/sandbox/basic.py:38-55):

```python
def _build_manifest(backend: Backend) -> Manifest:
    backend_label = "Docker" if backend == "docker" else "Modal"
    return Manifest(
        entries={
            "README.md": File(
                content=(
                    b"# Demo Project\n\n"
                    + (
                        f"This sandbox contains a tiny demo project for the {backend_label} "
                        "sandbox runner.\n"
                    ).encode()
                    + b"The goal is to show how Runner can prepare a sandbox workspace.\n"
                )
            ),
```

Exact names: `Backend = Literal["docker", "modal"]`, `WorkspacePersistenceMode = Literal["tar", "snapshot_filesystem", "snapshot_directory"]`, `DEFAULT_BACKEND = "docker"`, `DEFAULT_MODAL_APP_NAME = "openai-agents-python-sandbox-example"`, `DEFAULT_PYTHON_SANDBOX_IMAGE`, `SandboxAgent`, `SandboxRunConfig`, `Manifest`, `File`, `RunConfig(sandbox=...)` (examples/sandbox/basic.py:20-40). Unix-local examples run as host processes and are for trusted local development or external isolation; untrusted commands need Docker/hosted backends (examples/sandbox/README.md:5-8). `healthcare_support/` adds fixtures, scenarios, policies, the `prior-auth-packet-builder` skill, `support_agents.py`, `tools.py`, and `workflow.py`; `tutorials/` adds `sandbox_resume`, `dataroom_qa`, `dataroom_metric_extract`, `repo_code_review`, and `vision_website_clone` (with `evals.py`/`schemas.py`/`SKILL.md` where listed).

No truncated files are noted in this chunk; the chunk header reports 297 source files (05-examples.md:5).

**Covers:** `examples/` runner and helpers (`examples/README.md`, `examples/__init__.py`, `examples/auto_mode.py`, `examples/run_examples.py`, `examples/web_search_utils.py`); `examples/agent_patterns/`; `examples/basic/`; `examples/tools/`; `examples/handoffs/`, `examples/customer_service/`, `examples/research_bot/`, `examples/financial_research_agent/`; `examples/mcp/`, `examples/hosted_mcp/`; `examples/memory/`; `examples/model_providers/`, `examples/reasoning_content/`; `examples/realtime/`, `examples/live/`, `examples/voice/`; `examples/sandbox/`
