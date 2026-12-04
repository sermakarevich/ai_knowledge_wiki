# Technical Analysis: lmnr-ai/flow

**Repository:** https://github.com/lmnr-ai/flow
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: automating arbitrary web tasks (navigation, form fill, extraction, multi-step research) without per-site scrapers or API integrations. Target sites change layout, require JS interaction, login state, scrolling, and visual grounding.

How the repo addresses it: `index/` implements a vision-grounded browser agent. An LLM selects one registered `Controller` action per step from a screenshot annotated with numbered interactive elements plus a textual element list. A Playwright `Browser` executes the action, returns a new state, and the loop repeats until `done` / `done_with_structured_output` / `give_human_control`. The primary user is a Python developer embedding web automation via `Agent.run`, an operator driving tasks via `index run` CLI, or a production caller via Laminar serverless `client.agent.run`.

## 2. High-Level Architecture

```
User prompt ─► Agent (index/agent/agent.py) ─► MessageManager ─► LLM Provider
                   │ ▼                                  ▲
                   │ BrowserState + screenshots          │ AgentLLMOutput
                   ▼                                  │
               Controller (index/controller/controller.py)
                   │ ▼
                   │ ActionModel(name, params)
                   ▼
               Browser (Playwright, CDP or launched Chromium)
                   │ ▼
               Web page ─► screenshots + InteractiveElements ─► next step
                   │
                   └─► Laminar tracing / browser-session recording (optional)
```

Data-flow narrative:

1. `Agent.run(prompt=..., output_model=..., start_url=...)` (index/agent/agent.py:189-200) initializes `Controller`, `Browser`, `MessageManager`, opens a Laminar `agent.run` span, and prepares system + demo-image + task messages.
2. Each `Agent.step` (index/agent/agent.py:97) calls `Browser.update_state()` (index/browser/browser.py:1420-1471) to capture URL, tabs, viewport, clean/highlighted screenshots, and `InteractiveElement` dict, then `MessageManager.add_current_state_message` (index/agent/message_manager.py:514-593) formats it as a user state message.
3. `_generate_action` (index/agent/agent.py:143-164) calls `BaseLLMProvider.call(messages)` (index/llm/llm.py:3308-3320) and `validate_json(response.content, llm)` (index/agent/utils.py:971-1068) to enforce `<output>{thought, action, summary}</output>` with one `ActionModel(name, params)` (index/agent/models.py:691-695).
4. `Controller.execute_action(action, browser)` (index/controller/controller.py:2711-2754) dispatches to a registered async function in `index/controller/default_actions.py:2819-3076` (e.g., `click_element`, `enter_text`, `go_to_url`, `done`), returning `ActionResult` (index/agent/models.py:683-689).
5. Loop repeats to `max_steps` (default 100 in `run`, 500 in CLI streaming) or `is_done`; `run` always fetches storage state, optionally closes context, and returns `AgentOutput(agent_state, result, storage_state, step_count, trace_id)` (index/agent/agent.py:216-271). `run_stream` yields `StepChunk` / `TimeoutChunk` / `FinalOutputChunk` / `StepChunkError` (index/agent/models.py:718-750).

Persistent state lives in three places: in-memory `AgentState.messages` (index/agent/models.py:678-681) serializable via `get_messages_as_state`; on-disk `browser_state.json` cookies/localStorage loaded/saved by CLI `AgentSession` (index/cli.py:2337-2378, index/cli.py:2410-2491); and Playwright `StorageState` returned in `AgentOutput.storage_state` for resumption via `BrowserConfig(storage_state=...)` (index/browser/browser.py:1131-1152) or `Agent.run(agent_state=...)`.

## 3. The Browser Agent (Agent-Browser-Controller)

Representation: the agent is a closed loop over explicit data models, not free-form tool calls. `AgentState` holds `messages: list[Message]` (index/agent/models.py:678-681). `Message(role, content, is_state_message)` (index/llm/llm.py:3122-3140) unifies `TextContent`, `ImageContent`, `ThinkingBlock` with per-provider serializers (`to_openai_format`, `to_groq_format`, `to_anthropic_format`, `to_gemini_format` at index/llm/llm.py:3142-3275). Browser perception is `BrowserState(url, tabs, viewport, screenshot, screenshot_with_highlights, interactive_elements)` (index/browser/models.py:1903-1910) where `InteractiveElement` carries `index, tag_name, text, attributes, viewport, page, center, weight, browser_agent_id, input_type, rect, z_index` (index/browser/models.py:1853-1872). Agent intent is `ActionModel(name, params)` (index/agent/models.py:691-695); outcome is `ActionResult(is_done, content, error, give_control)` (index/agent/models.py:683-689).

Named kinds/types with file:line:

- `Agent`, `Browser`, `BrowserConfig`, `Controller`, `Detector`, `Message`, `BaseLLMProvider` exported from `index/__init__.py:9-36`.
- Models: `AgentState`, `ActionResult`, `ActionModel`, `AgentLLMOutput`, `AgentOutput`, `StepChunk`, `TimeoutChunk`, `StepChunkError`, `FinalOutputChunk` in `index/agent/models.py:678-750`.
- Browser models: `TabInfo` (index/browser/models.py:1832-1837), `Coordinates` (index/browser/models.py:1839-1843), `Rect` (index/browser/models.py:1845-1851), `Viewport` (index/browser/models.py:1881-1895), `InteractiveElementsData` (index/browser/models.py:1897-1901).
- Providers: `AnthropicProvider`, `AnthropicBedrockProvider`, `GeminiProvider`, `GeminiVertexProvider`, `GroqProvider`, `OpenAIProvider` in `index/llm/providers/anthropic.py`, `anthropic_bedrock.py`, `gemini.py`, `gemini_vertex.py`, `groq.py`, `openai.py`.
- Actions registered in `index/controller/default_actions.py:2819-3076`: `done`, `done_with_structured_output`, `give_human_control`, `search_google`, `go_to_url`, `go_back_to_previous_page`, `click_on_spreadsheet_cell`, `click_element`, `wait_for_page_to_load`, `enter_text`, `switch_tab`, `open_tab`, `scroll_page_down/up`, `scroll_down/up_over_element`.

Key queries: inspection is via message history and action descriptions, not a query language. Representative verbatim snippet:

```python
async def step(self, step: int, previous_result: ActionResult | None = None, step_span_context: Optional[LaminarSpanContext] = None) -> tuple[ActionResult, str]:
```

`Controller.get_action_descriptions() -> str` (index/controller/controller.py:2756-2799) emits newline-joined JSON of `{name, description, parameters}` parsed via `docstring_parser`, which is interpolated into `system_message(action_descriptions)` (index/agent/prompts.py:756-763) to constrain the LLM to registered actions.

## 4. LLM / External Service Integration

Providers (all via `BaseLLMProvider.call(messages, temperature, max_tokens)` at index/llm/llm.py:3308-3320):

| Provider | Constructor | Auth / notes |
|---|---|---|
| `AnthropicProvider` | `(model: str, enable_thinking=True, thinking_token_budget=2048)` (index/llm/providers/anthropic.py) | `ANTHROPIC_API_KEY`; thinking returns `content[1].text` + `ThinkingBlock`; falls back to Bedrock `us.anthropic.{model}-v1:0` on error |
| `AnthropicBedrockProvider` | `(model: str, enable_thinking=True, thinking_token_budget=8192)` | `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` / `AWS_REGION`; requires system message + >=2 messages |
| `GeminiProvider` | `(model: str, thinking_token_budget=8192)` | `GEMINI_API_KEY`; `thinking_config.thinking_budget`; system mapped to `system_instruction` |
| `GeminiVertexProvider` | `(model: str, project=None, location=None)` | `genai.Client(vertexai=True)`; no thinking budget |
| `GroqProvider` | `(model: str)` | `AsyncGroq()`; trims first-message images (5-image limit); `temperature=1.0` |
| `OpenAIProvider` | `(model: str, reasoning_effort="low")` | `OPENAI_API_KEY`; `o*` models get `reasoning_effort` and forced `temperature=1` |

Documented models: Gemini 2.5 Pro, Claude 3.7 Sonnet with extended thinking, OpenAI o4-mini, Gemini 2.5 Flash (01-overview.md:11-15). Pinned examples: `GeminiProvider(model="gemini-2.5-pro-preview-05-06")` (01-overview.md:84-91), `AnthropicProvider(model="claude-3-7-sonnet-20250219", enable_thinking=True, thinking_token_budget=1024)` (evals/eval_generate_json.py:17), `GeminiProvider(model="gemini-2.5-pro-preview-03-25")` (evals/eval_output_model.py:172).

Required vs optional calls: one LLM call per agent step is required (`_generate_action`); additional LLM calls occur only on malformed output via `generate_proper_json(llm, json_str)` (index/agent/utils.py:949-968) with up to `max_retries=3` in `validate_json` (index/agent/utils.py:971-1068). Laminar tracing/observability (`Laminar.initialize`, `LaminarClient.agent.run`, `evaluate`) and remote browser infrastructure are optional. Browser launch is local Playwright Chromium by default; CDP attach is optional.

Env vars:

| Var | Purpose |
|---|---|
| `GEMINI_API_KEY` | Gemini provider auth (01-overview.md:49-58) |
| `ANTHROPIC_API_KEY` | Anthropic provider auth (01-overview.md:49-58) |
| `OPENAI_API_KEY` | OpenAI provider auth (01-overview.md:49-58) |
| `LMNR_PROJECT_API_KEY` | Optional tracing + browser-session recording (01-overview.md:49-58) |
| `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION` | Bedrock provider auth (via provider constructor) |

## 5. The Agent Run Pipeline

Step by step (every function with file:line):

1. `Agent.__init__(llm, browser_config=None)` (index/agent/agent.py:76-95) — constructs `Controller()`, `Browser(config)`, `MessageManager(action_descriptions)`, `AgentState(messages=[])`.
2. `Agent.run(prompt, max_steps=100, agent_state, parent_span_context, close_context=True, session_id, return_agent_state=False, return_storage_state=False, start_url, output_model) -> AgentOutput` (index/agent/agent.py:189-200) — validates `prompt` or `agent_state`, opens `agent.run` span, calls `_setup_messages`, iterates `step` until done or limit, fetches storage state, closes browser, builds `AgentOutput`.
3. `MessageManager.add_system_message_and_user_prompt(prompt, output_model)` (index/agent/message_manager.py:444-502) — loads 4 demo images, appends system prompt from `system_message(action_descriptions)` (index/agent/prompts.py:756-763) plus task `<task>{prompt}</task>` and optional `done_with_structured_output` JTD schema via `pydantic_to_custom_jtd(model)` (index/agent/utils.py:886-946).
4. `Agent.step(step, previous_result, step_span_context)` (index/agent/agent.py:97) — `Browser.update_state()` then `add_current_state_message`, `get_messages`, `_generate_action`, `remove_last_message` / `add_message_from_model_output`, `Controller.execute_action`, stores `final_output` if `is_done`.
5. `Browser.update_state() / _update_state()` (index/browser/browser.py:1420-1471) — 3-attempt retry building `BrowserState`; backed by `goto(url)`, `get_tabs_info()`, `switch_to_tab(page_id)`, `create_new_tab(url)`, `close_current_tab()`, `get_current_page()`, `get_state()`, `get_interactive_elements(screenshot_b64, detect_sheets)` (index/browser/browser.py:1354-1490, truncated).
6. `Agent._generate_action(input_messages) -> AgentLLMOutput` (index/agent/agent.py:143-164) — `llm.call(input_messages)`, `validate_json(response.content, llm)`, propagates `thinking_block`, re-raises `ValueError` on failure.
7. `validate_json(raw, llm, max_retries=3)` (index/agent/utils.py:971-1068) — regex-extracts `<output>...</output>`, strips tags/fences, tries direct parse, cleaned parse (control-char strip), LLM repair via `generate_proper_json(llm, json_str)` (index/agent/utils.py:949-968).
8. `Controller.execute_action(action: ActionModel, browser: Browser) -> ActionResult` (index/controller/controller.py:2711-2754) — opens Laminar `TOOL` span, injects `browser` if in signature, wraps errors as `RuntimeError`; target functions in `index/controller/default_actions.py:2822-3076` (`done`, `done_with_structured_output`, `give_human_control`, `search_google`, `go_to_url`, `go_back_to_previous_page`, `click_on_spreadsheet_cell`, `click_element`, `wait_for_page_to_load`, `enter_text`, `switch_tab`, `open_tab`, `scroll_page_down/up`, `scroll_down/up_over_element`).
9. `Agent.run_stream(..., timeout=None, return_screenshots=False)` (index/agent/agent.py:273-286) — same loop as `run` as `AsyncGenerator[AgentStreamChunk]`; yields `TimeoutChunk`, per-step `StepChunk`, terminal `FinalOutputChunk(content=AgentOutput)` or `StepChunkError` (index/agent/models.py:718-750).
10. Eval/test harness path: `run_json_correction(data)` (evals/eval_generate_json.py:19-25) → `generate_proper_json`; `run_agent(data)` (evals/eval_output_model.py:166-180) → `Agent.run(prompt, output_model, start_url)`; scored by `eval_json_correction(output, target)` (evals/eval_generate_json.py:35-54) and `eval_extraction(output, target)` (evals/eval_output_model.py:184-189) via Laminar `evaluate(data, executor, evaluators, concurrency_limit, group_name)` (evals/eval_generate_json.py:138-144, evals/eval_output_model.py:230-236).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `index/__init__.py` | 9-36 | Public exports: `Agent`, models, `Browser`/`BrowserConfig`, `Detector`, providers |
| `index/agent/agent.py` | 76-404 | `Agent` loop: `__init__`, `step`, `_generate_action`, `run`, `run_stream` |
| `index/agent/models.py` | 678-750 | `AgentState`, `ActionResult`, `ActionModel`, `AgentLLMOutput`, `AgentOutput`, stream chunks |
| `index/agent/message_manager.py` | 435-662 | System/demo-image prompt, state-message formatting, cache-control history |
| `index/agent/prompts.py` | 756-841 | `system_message()` browser-agent instructions and `<output>` JSON contract |
| `index/agent/utils.py` | 865-1068 | Demo-image loader, `pydantic_to_custom_jtd`, `generate_proper_json`, `validate_json` |
| `index/browser/browser.py` | 1131-1490 (truncated) | `BrowserConfig`, Playwright/CDP init, tabs/nav, `update_state` |
| `index/browser/models.py` | 1832-1910 | `TabInfo`, `Coordinates`, `Rect`, `InteractiveElement`, `Viewport`, `BrowserState` |
| `index/browser/utils.py` | 1928-2258 (truncated) | Screenshot highlighting, `scale_b64_image`, IoU/containment, overlap filter, row sort |
| `index/browser/detector.py` | 1505-1521 | `Detector.detect_from_image` abstract CV interface |
| `index/browser/findVisibleInteractiveElements.js` | 1531-1818 (truncated) | DOM/shadow-DOM/iframe visible-element discovery and weighting |
| `index/controller/controller.py` | 2657-2799 | `Action` dataclass, `@action` decorator, `execute_action`, `get_action_descriptions` |
| `index/controller/default_actions.py` | 2819-3078 (truncated) | All default browser actions (`click`, `enter_text`, `go_to_url`, `done`, etc.) |
| `index/llm/llm.py` | 3091-3320 | `Message`/`MessageRole`/content blocks, provider format converters, `BaseLLMProvider` |
| `index/llm/providers/` | 3326-3856 | Six providers: Anthropic, Bedrock, Gemini, Vertex, Groq, OpenAI with retry/backoff |
| `index/cli.py` | 2305-2635 (truncated) | Typer app, `AgentSession` (state persistence, local-Chrome CDP), Textual `AgentUI` |
| `evals/eval_generate_json.py` | 1-144 | JSON-repair executor/evaluator + 6-case `test_data`, `concurrency_limit=10` |
| `evals/eval_output_model.py` | 147-236 | Country-extraction `run_agent`/`CountryInfo`/3-case `data`, `concurrency_limit=1` |
| `tests/agent/test_utils.py` | 5-250 (truncated) | `MockLLMProvider` + `validate_json`/`generate_proper_json` pytest cases |
| `.github/workflows/publish.yml` | 1-45 | Tag-gated PyPI publish (`uv sync/build`, version-match gate) |

## 7. Dependencies

Wiki chunk set pins no `pyproject.toml` version constraints; constraints below are as stated in wiki excerpts (unpinned unless shown).

| Package | Version constraint | Purpose |
|---|---|---|
| `lmnr-index` | not pinned in wiki (`pip install lmnr-index`) | Project distribution (01-overview.md:16-21) |
| `lmnr[all]` | not pinned in wiki (`pip install lmnr-index 'lmnr[all]'`) | Full extras install alongside agent (01-overview.md:35-43) |
| `lmnr` | not pinned in wiki (`pip install lmnr`) | `Laminar` tracing + `LaminarClient.agent.run` serverless API (01-overview.md:165-193) |
| `playwright` | not pinned in wiki (`playwright install chromium`) | Browser automation backend; Chromium binary install (01-overview.md:35-43) |
| `pydantic` | not pinned in wiki (via `BaseModel` import) | `output_model` structured-output schemas, `CountryInfo` (01-overview.md:62-99) |
| `typer` | not pinned in wiki (via `typer.Typer` in CLI) | `index run` CLI app (index/cli.py:2305-2311) |
| `textual` | not pinned in wiki (via Textual app) | Terminal UI `AgentUI` (index/cli.py:2518-2608) |
| `pillow` | not pinned in wiki (via `Pillow` decode/draw) | Screenshot highlight/scale (`put_highlight_elements_on_screenshot`, `scale_b64_image`) |
| `tenacity` / `backoff` | not pinned in wiki (retry helpers) | 3-attempt `go_to_url` retry; provider `backoff.constant` retries |
| `pytest` | not pinned in wiki (via `pytest.raises`) | `tests/agent/test_utils.py` async validation tests |
| `uv` / `actions/setup-python` / `pypa/gh-action-pypi-publish` | `astral-sh/setup-uv@v4`, `actions/setup-python@v5` + `python-version: '3.10'`, `pypa/gh-action-pypi-publish@release/v1` | CI build/publish toolchain (.github/workflows/publish.yml:21-45) |

## 8. CLI / Usage Surface

Entry points:

| Entry | Invocation | Behavior |
|---|---|---|
| Code | `Agent(llm=llm)` + `await agent.run(prompt=..., output_model=...)` | Returns `AgentOutput`; result via `output.result.content` + `NewsSummary.model_validate` (01-overview.md:62-99) |
| CLI interactive | `index run` | Browser-state persistence, follow-ups with give-human-control, streaming, Textual UI (01-overview.md:103-142) |
| CLI local Chrome | `index run --local-chrome` | Attaches via CDP to personal Chrome; reuses logins (01-overview.md:146-155) |
| Serverless API | `LaminarClient(project_api_key=...).agent.run(stream=True, model_provider="gemini", model="...", prompt=...)` | Remote browser + infra + observability (01-overview.md:159-193) |
| Tracing | `Laminar.initialize(project_api_key="...")` | Syncs actions with browser-session recording (01-overview.md:198-208) |
| Evals | `evaluate(data, executor, evaluators, concurrency_limit, group_name)` | JSON-repair (`group_name="json_correction_eval"`) and country-extraction (`group_name="country_extraction"`) harnesses |

Env-var table:

| Var | Required? | Purpose |
|---|---|---|
| `GEMINI_API_KEY` | Required for Gemini | Model auth |
| `ANTHROPIC_API_KEY` | Required for Anthropic | Model auth |
| `OPENAI_API_KEY` | Required for OpenAI | Model auth |
| `LMNR_PROJECT_API_KEY` | Optional | Tracing + session recording |
| `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` / `AWS_REGION` | Required for Bedrock | Bedrock auth |

Config table:

| Config | Location / flag | Effect |
|---|---|---|
| `BrowserConfig(cdp_url, viewport_size, storage_state, detector)` | `index/browser/browser.py:1131-1152` | CDP attach vs launched Chromium; viewport default 1024x768; cookie restore; CV detector on/off |
| `browser_state.json` | CWD, `BROWSER_STATE_FILE` (index/cli.py:2305-2311) | CLI persistence of storage + agent state across sessions |
| `--local-chrome` + `DEFAULT_CHROME_PATH`, `DEFAULT_DEBUGGING_PORT=9222` | CLI flags (index/cli.py:2305-2311, 2337-2408) | Launch/probe personal Chrome at `http://localhost:9222/json/version` |
| `Agent.run(max_steps=100, close_context, return_agent_state, return_storage_state, start_url, output_model)` | Call args (index/agent/agent.py:189-200) | Step budget, state return, start URL, structured-output schema |
| `Agent.run_stream(timeout, return_screenshots)` | Call args (index/agent/agent.py:273-286) | Streaming chunks with optional screenshots |

## 9. Extensibility Points

- New browser action: add `@controller.action()` async function in `index/controller/default_actions.py` (extend `register_default_actions`); include `browser: Browser` param when page access is needed (pattern at index/controller/controller.py:2674-2709). No change to prompt needed — `get_action_descriptions` picks it up automatically.
- Custom action set / policy: subclass or re-instantiate `Controller` in `index/controller/controller.py:2669-2672`; override `get_action_descriptions` to filter or reorder actions.
- New LLM provider: subclass `BaseLLMProvider` in `index/llm/llm.py:3308-3320`, implement `call(messages, temperature, max_tokens) -> LLMResponse`, add `to_*_format` handling on `Message` if wire format differs; export from `index/llm/providers/__init__.py` and `index/__init__.py:14-19`.
- Perception / grounding: implement `Detector.detect_from_image(image_b64, scale_factor, detect_sheets)` in `index/browser/detector.py:1505-1521` and pass via `BrowserConfig.detector`; or edit `index/browser/findVisibleInteractiveElements.js` selector/weight logic and `index/browser/utils.py` highlight/filter (`filter_overlapping_elements`, `sort_elements_by_position`).
- Prompt behavior: edit `system_message(action_descriptions)` in `index/agent/prompts.py:756-841` or `MessageManager.add_system_message_and_user_prompt` / `add_current_state_message` in `index/agent/message_manager.py:444-593` for schema instructions, demo images, or state formatting.
- Output schemas: pass any `BaseModel` as `output_model` to `Agent.run`; conversion handled by `pydantic_to_custom_jtd` in `index/agent/utils.py:886-946`.
- CLI/session: extend `AgentSession` / `AgentUI` in `index/cli.py:2337-2608` for new flags, viewports, or persistence backends.

## 10. Limitations and Gotchas

- **Truncated source in wiki coverage limits claims.** `browser.py`, `findVisibleInteractiveElements.js`, `browser/utils.py`, `cli.py`, `default_actions.py`, and `tests/agent/test_utils.py` tail are cut mid-file (04-index.md:1488-1490, 1817-1819, 2266-2268, 2633-2635, 3076-3078; 05-tests.md:138). Behavior after those cut points (CDP helpers, dedup/return shape, row-sort tail, remaining CLI commands, later scroll actions) is unverified from wiki alone.
- **Exact-match evals overstate brittleness.** `eval_json_correction` uses dict equality after `json.loads` (evals/eval_generate_json.py:35-54) and `eval_extraction` uses `json.dumps(sort_keys=True)` string equality (evals/eval_output_model.py:184-189). Semantically correct extractions with different key order edge cases, whitespace, or currency aliases (`Euro` vs `EUR`) score 0.
- **One-action-per-step with fixed retry budgets bounds throughput.** `run` defaults to `max_steps=100` (500 in CLI streaming) and `validate_json` retries at most 3 LLM repairs per step; long or flaky flows hit `StepChunkError` on exhaustion (index/agent/agent.py:346-396; tests/agent/test_utils.py:183-225). Each step costs one vision LLM call plus screenshots, so cost/latency scale linearly with steps.
- **Browser launch defaults are heavyweight and stateful.** Non-headless Chromium with `--no-sandbox --disable-web-security --disable-site-isolation-trials` flags (index/browser/browser.py:1200-1269) plus 1200x800 CLI viewport and `browser_state.json` reuse means local runs inherit prior cookies/tabs; stale state causes nondeterministic runs unless reset. `--local-chrome` requires a matching `DEFAULT_CHROME_PATH` and open debugging port 9222.
- **Provider quirks leak into callers.** Anthropic thinking vs non-thinking changes `temperature`/`max_tokens` defaults; Bedrock requires system + >=2 messages; Groq drops images from the first user message (5-image limit); OpenAI `o*` forces `temperature=1`. Switching `model=` without adjusting these paths produces validation or API errors.

## 11. How It Compares to Alternatives

- **BrowserUse (browser-use/browser-use):** also LLM + Playwright with structured actions, but exposes a larger action registry and explicit planner/memory separation; Index is smaller (single `Agent`/`Controller`/`Browser` triad) and Laminar-observability native.
- **Stagehand (browserbase/stagehand):** SDK-first (`act`/`extract`/`observe`) with cloud browser option; Index instead constrains the LLM to one JSON action per vision step and ships an interactive `index run` TUI plus serverless `client.agent.run` path.
- **Playwright + LangChain/OpenAI Agents SDK tool loop:** general tool-calling harness over raw Playwright APIs; Index adds vision grounding (highlighted screenshots + `InteractiveElement` list), demo-image few-shots, and `validate_json` LLM self-repair, at the cost of a fixed action vocabulary.
- **Selenium-based RPA (Selenium, Robocorp):** selector-script deterministic automation; Index trades determinism for generality on unseen sites but inherits LLM nondeterminism, per-step inference cost, and exact-match evaluation brittleness.

Positioning: Index occupies the lightweight open-source vision-browser-agent niche — minimal abstractions over Playwright with pluggable reasoning providers and Laminar tracing — suited to ad-hoc web tasks and structured extraction rather than deterministic high-volume RPA.

## Appendix: Selected Code Snippets

1. `Agent` constructor and `step` contract (`index/agent/agent.py:76-95`, `index/agent/agent.py:97`):

```python
def __init__(
    self,
    llm: BaseLLMProvider,
    browser_config: BrowserConfig | None = None
):
```

```python
async def step(self, step: int, previous_result: ActionResult | None = None, step_span_context: Optional[LaminarSpanContext] = None) -> tuple[ActionResult, str]:
```

2. Structured-output code run (01-overview.md:62-99):

```python
llm = GeminiProvider(model="gemini-2.5-pro-preview-05-06")
agent = Agent(llm=llm)

# Example of getting structured output
output = await agent.run(
    prompt="Navigate to news.ycombinator.com, find a post about AI, extract its title and provide a concise summary.",
    output_model=NewsSummary
)
```

3. JSON-repair evaluator harness (evals/eval_generate_json.py:138-144):

```python
evaluate(
    data=test_data,
    executor=run_json_correction,
    evaluators={"json_correction_accuracy": eval_json_correction},
    concurrency_limit=10,
    group_name="json_correction_eval",
)
```

4. Country-extraction executor (evals/eval_output_model.py:166-181):

```python
async def run_agent(data: Dict[str, Any]):
    prompt = data["prompt"]
    output_model = data.get("output_model")
    start_url = data.get("start_url")
    llm = GeminiProvider(model="gemini-2.5-pro-preview-03-25")
    agent = Agent(llm=llm)
    output = await agent.run(
        prompt=prompt,
        output_model=output_model,
        start_url=start_url
    )
    return output.result.content
```
