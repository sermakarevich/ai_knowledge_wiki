> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Index
**In one sentence:** `index/` is the core browser-agent package that runs an LLM-driven `Agent` loop over a Playwright `Browser` via registered `Controller` actions and pluggable LLM providers (04-index.md:9-36).
## Key points
- `Agent` executes a per-step loop (`step` → `_generate_action` → `controller.execute_action`) and exposes `run` and `run_stream` entry points returning `AgentOutput` or streaming chunks (04-index.md:97-140, 04-index.md:189-271, 04-index.md:273-404).
- `MessageManager` builds the system prompt plus demo images and per-step browser-state messages, and manages prompt cache-control (04-index.md:444-502, 04-index.md:514-593, 04-index.md:640-658).
- `Browser` wraps Playwright with CDP or launched Chromium, anti-detection scripts, tab management, and screenshot plus interactive-element state updates (04-index.md:1154-1269, 04-index.md:1278-1314, 04-index.md:1420-1471).
- `Controller` registers async actions via an `@controller.action()` decorator and executes `ActionModel(name, params)` with optional `browser` injection (04-index.md:2666-2709, 04-index.md:2711-2754).
- `Message` unifies OpenAI, Groq, Anthropic, and Gemini wire formats, and `BaseLLMProvider.call(messages, temperature, max_tokens)` is implemented by Anthropic, Bedrock, Gemini, Vertex, Groq, and OpenAI providers (04-index.md:3123-3275, 04-index.md:3308-3320, 04-index.md:3339-3857).
- `BrowserConfig` selects `cdp_url`, `viewport_size`, `storage_state`, and `detector`, while the CLI persists `browser_state.json` and supports a local-Chrome CDP mode (04-index.md:1131-1152, 04-index.md:2309-2311, 04-index.md:2337-2373).
- Truncated in this chunk: `index/browser/browser.py`, `index/browser/findVisibleInteractiveElements.js`, `index/browser/utils.py`, `index/cli.py`, and `index/controller/default_actions.py` are cut mid-file, so claims about their tails are not made here (04-index.md:1488-1490, 04-index.md:1817-1819, 04-index.md:2266-2268, 04-index.md:2633-2635, 04-index.md:3076-3078).
---
## Package exports (`index/__init__.py`)
Verbatim (04-index.md:9-36):
```python
from index.agent.agent import Agent
from index.agent.models import ActionModel, ActionResult, AgentOutput
from index.browser.browser import Browser, BrowserConfig
from index.browser.detector import Detector
from index.browser.models import InteractiveElement
from index.llm.providers.anthropic import AnthropicProvider
from index.llm.providers.anthropic_bedrock import AnthropicBedrockProvider
from index.llm.providers.gemini import GeminiProvider
from index.llm.providers.gemini_vertex import GeminiVertexProvider
from index.llm.providers.groq import GroqProvider
from index.llm.providers.openai import OpenAIProvider
```

| Export | Source per chunk |
|---|---|
| `Agent` | `index.agent.agent` (04-index.md:9) |
| `ActionModel`, `ActionResult`, `AgentOutput` | `index.agent.models` (04-index.md:10) |
| `Browser`, `BrowserConfig` | `index.browser.browser` (04-index.md:11) |
| `Detector` | `index.browser.detector` (04-index.md:12) |
| `InteractiveElement` | `index.browser.models` (04-index.md:13) |
| `AnthropicProvider`, `AnthropicBedrockProvider`, `OpenAIProvider`, `GeminiProvider`, `GeminiVertexProvider`, `GroqProvider` | `index.llm.providers.*` (04-index.md:14-19) |

## Agent loop (`index/agent/agent.py`)
Constructor verbatim signature (04-index.md:76-95):
```python
def __init__(
    self,
    llm: BaseLLMProvider,
    browser_config: BrowserConfig | None = None
):
```

It creates `Controller()`, `Browser(config=...)`, `MessageManager(action_descriptions=...)`, and `AgentState(messages=[])` (04-index.md:81-95).

`step` signature (04-index.md:97):
```python
async def step(self, step: int, previous_result: ActionResult | None = None, step_span_context: Optional[LaminarSpanContext] = None) -> tuple[ActionResult, str]:
```
It calls `await self.browser.update_state()`, then `add_current_state_message`, `get_messages`, `_generate_action`, `remove_last_message` / `add_message_from_model_output`, and `await self.controller.execute_action(model_output.action, self.browser)`, returning `(result, model_output.summary)` (04-index.md:107-140). If `result.is_done` it stores `self.final_output = result.content` (04-index.md:133-135).

`_generate_action` (04-index.md:143-164):
```python
@observe(name='agent.generate_action', ignore_input=True)
async def _generate_action(self, input_messages: list[Message]) -> AgentLLMOutput:
```
It calls `await self.llm.call(input_messages)` then `await validate_json(response.content, self.llm)`, copies `response.thinking` into `output.thinking_block`, and re-raises `ValueError` on validation failure (04-index.md:147-164).

`run` signature (04-index.md:189-200):
```python
async def run(self,
    prompt: str,
    max_steps: int = 100,
    agent_state: str | None = None,
    parent_span_context: Optional[LaminarSpanContext] = None,
    close_context: bool = True,
    session_id: str | None = None,
    return_agent_state: bool = False,
    return_storage_state: bool = False,
    start_url: str | None = None,
    output_model: BaseModel | str | None = None
) -> AgentOutput:
```
It requires `prompt` or `agent_state`, opens Laminar span `agent.run`, calls `_setup_messages`, loops `await self.step(step, result)` until `is_done` or `step < max_steps`, then always fetches `storage_state`, optionally closes the browser, and returns `AgentOutput(agent_state, result, storage_state, step_count, trace_id)` (04-index.md:216-271).

`run_stream` signature (04-index.md:273-286): same plus `timeout: Optional[int] = None` and `return_screenshots: bool = False`, returning `AsyncGenerator[AgentStreamChunk, None]` (04-index.md:273-286). It yields `TimeoutChunk` on timeout, `StepChunk` per step, `FinalOutputChunk(content=AgentOutput(...))` on completion, and `StepChunkError` on max-steps or exception (04-index.md:346-396).

## Message management (`index/agent/message_manager.py`)
Constructor (04-index.md:435-441):
```python
class MessageManager:
    def __init__(self, action_descriptions: str):
```

`add_system_message_and_user_prompt(self, prompt: str, output_model: Type[BaseModel] | str | None = None)` loads four demo images — `complex_layout_highlight.png`, `complex_layout_small_elements.png`, `loading.png`, `scroll.png` — and appends a `system` message with `system_message(self.action_descriptions)` plus a `user` message with `<complex_layout_example>`, `<small_elements_example>`, `<loading_pages_example>`, `<scroll_over_element_example>`, `<task>{prompt}</task>`, and today's date (04-index.md:444-502). When `output_model` is given it appends a `done_with_structured_output` instruction with `json.dumps(pydantic_to_custom_jtd(output_model), indent=2)` or the raw string (04-index.md:458-473).

`add_current_state_message(self, state: BrowserState, previous_result: ActionResult | None = None, user_follow_up_message: str | None = None)` formats `[index]<tag>text</tag>` lines (skipping `row_`/`column_` sheets ids), scroll distances or `[Start of page]` / `[End of page]`, `<previous_action_output>` / `<previous_action_error>`, `<user_follow_up_message>`, `<viewport>` with `Current URL` and `Open tabs`, plus clean and highlighted screenshots (04-index.md:514-593).

`add_message_from_model_output(self, step: int, previous_result: ActionResult | None, model_output: AgentLLMOutput, screenshot: Optional[str] = None)` strips old state images, appends a `user` `is_state_message=True` with `<action_output_{step-1}>` / `<action_error_{step-1}>` and `<state_{step}>` scaled via `scale_b64_image(screenshot, 0.75)`, then an `assistant` message with `<output_{step}>{thought, action, summary}</output_{step}>` (04-index.md:595-638).

`get_messages(self) -> List[Message]` clears all but the latest `cache_control` on non-system messages (04-index.md:640-658); `set_messages`, `remove_last_message`, and `get_messages_as_state` manage history (04-index.md:504-512, 04-index.md:660-662).

## Agent models (`index/agent/models.py`)
Verbatim shapes (04-index.md:678-750):

| Model | Fields |
|---|---|
| `AgentState` | `messages: list[Message]` (04-index.md:678-681) |
| `ActionResult` | `is_done: Optional[bool] = False`, `content: Optional[str \| Dict[str, Any]] = None`, `error: Optional[str] = None`, `give_control: Optional[bool] = False` (04-index.md:683-689) |
| `ActionModel` | `name: str`, `params: Dict[str, Any]` (04-index.md:691-695) |
| `AgentLLMOutput` | `action: ActionModel`, `thought: Optional[str] = None`, `summary: Optional[str] = None`, `thinking_block: Optional[ThinkingBlock] = None` (04-index.md:697-703) |
| `AgentOutput` | `agent_state: Optional[AgentState] = None`, `result: ActionResult`, `step_count: int = 0`, `storage_state: Optional[StorageState] = None`, `trace_id: str \| None = None` (04-index.md:705-712) |
| `StepChunk` | `type: Literal["step"] = "step"`, `content: StepChunkContent(action_result, summary, trace_id, screenshot)` (04-index.md:718-727) |
| `TimeoutChunk` | `type: Literal["step_timeout"] = "step_timeout"`, `content: TimeoutChunkContent(action_result, summary, step, agent_state, trace_id, screenshot)` (04-index.md:729-740) |
| `StepChunkError` | `type: Literal["step_error"] = "step_error"`, `content: str` (04-index.md:742-745) |
| `FinalOutputChunk` | `type: Literal["final_output"] = "final_output"`, `content: AgentOutput` (04-index.md:747-750) |

## System prompt (`index/agent/prompts.py`)
`def system_message(action_descriptions: str) -> str` returns the browser-agent prompt interpolating `<action_descriptions>{action_descriptions}</action_descriptions>` (04-index.md:756-763). It instructs: match numbered color labels to bounding boxes using both `<current_state_clean_screenshot>` and `<current_state>`; click inputs before typing; scroll scrollable areas with `scroll_down_over_element` / `scroll_up_over_element`; use `click_on_spreadsheet_cell` for sheets; verify each action, avoid repeats, explore 5–10 results for research; `wait_for_page_to_load` on skeleton screens; `give_human_control` for credentials/CAPTCHA; markdown links for sources (04-index.md:767-813). Required reply format is JSON in `<output>` tags with `thought`, `action: {name, params}`, `summary`, one action per response (04-index.md:815-841).

## Agent utils (`index/agent/utils.py`)
- `load_demo_image_as_b64(image_name: str) -> str` reads `index.agent.demo_images` via `importlib.resources.path` and returns `scale_b64_image(b64, 0.75)` (04-index.md:865-884).
- `pydantic_to_custom_jtd(model_class: Type[BaseModel]) -> Dict[str, Any]` maps `str→{"type":"string"}`, `int→int32`, `float→float64`, `bool→boolean`, `Enum→string+enum`, nested `BaseModel` recursively, `list[X]` to `{"type":"array","items":...}`, with `required` and `additionalProperties: False` (04-index.md:886-946).
- `generate_proper_json(llm: BaseLLMProvider, json_str: str) -> str` prompts the LLM to fix malformed JSON and strips ```` ```json ```` fences (04-index.md:949-968).
- `validate_json(raw_llm_response_content: str, llm: BaseLLMProvider, max_retries: int = 3) -> AgentLLMOutput` extracts with regex `r"<output(?:[^>]*)>(.*?)</output(?:[^>]*)>"`, falls back to stripping tags and fences, then tries direct parse, cleaned parse (control-char strip), and LLM fix across retries (04-index.md:971-1068).

## Browser (`index/browser/browser.py`)
Config verbatim (04-index.md:1131-1152):
```python
@dataclass
class BrowserConfig:
    cdp_url: Optional[str] = None
    viewport_size: ViewportSize = field(default_factory=lambda: {"width": 1024, "height": 768})
    storage_state: Optional[StorageState] = None
    detector: Optional[Detector] = None
```

| Field | Meaning per docstring |
|---|---|
| `cdp_url` | Connect to a browser instance via CDP (04-index.md:1136-1137) |
| `viewport_size` | Default browser window size (04-index.md:1139-1140) |
| `storage_state` | Storage state to set (04-index.md:1142-1143) |
| `detector` | Detector instance for CV element detection; None disables CV detection (04-index.md:1145-1146) |

`Browser.__init__(self, config: BrowserConfig = BrowserConfig(), close_context: bool = True)` stores playwright/context/page/state and `detector` (04-index.md:1159-1179). `_init_browser` connects over CDP with 3 retries or launches `chromium.launch(headless=False, args=['--no-sandbox','--disable-blink-features=AutomationControlled','--disable-web-security','--disable-site-isolation-trials','--disable-features=IsolateOrigins,site-per-process', '--window-size=...'])`, reuses or creates context with Chrome-85 user agent, applies anti-detection init script (`navigator.webdriver→undefined`, fake `languages`/`plugins`/`chrome.runtime`, notifications override, forced-open `attachShadow`), restores cookies, and ensures a page (04-index.md:1200-1269, 04-index.md:1278-1314). Tab and nav API visible before truncation: `goto(url)`, `get_tabs_info() -> list[TabInfo]`, `switch_to_tab(page_id)`, `create_new_tab(url)`, `close_current_tab()`, `get_current_page()`, `get_state()`, `update_state()` / `_update_state()` with 3-attempt retry building `BrowserState(url, tabs, screenshot_with_highlights, screenshot, viewport, interactive_elements)` (04-index.md:1354-1471). The file is truncated inside `get_interactive_elements(screenshot_b64, detect_sheets)` (04-index.md:1482-1490), so CDP/screenshot helpers after that point are not covered.

## Detector interface (`index/browser/detector.py`)
```python
class Detector(ABC):
    @abstractmethod
    async def detect_from_image(self, image_b64: str, scale_factor: float, detect_sheets: bool = False) -> List[InteractiveElement]:
```
Takes base64 screenshot, scale factor to viewport coordinates, and sheets flag; returns detected `InteractiveElement` objects (04-index.md:1505-1521).

## Element-finder script (`index/browser/findVisibleInteractiveElements.js`)
Visible portion defines `elementWeights` (`button/a/input/select/textarea: 10` down to `span: 1`), `generateUniqueId()` (`ba-` prefix), `isElementTooBig` (rejects >50% of viewport), `isInViewport` (rejects `width<2 or height<2`, requires ≥30% visible), `getAdjustedBoundingClientRect` (iframe offset), `isTopElement` (center-point `elementsFromPoint` with iframe/shadow-DOM branches), and `getEffectiveZIndex` (04-index.md:1531-1711). It queries `highPriority` (`button, a[href], input:not([type="hidden"]), select, textarea, [role="button"]...`), `mediumPriority`, and `lowPriority` selectors, recurses into shadow roots and same-origin iframes, and scans `cursor:pointer` elements (04-index.md:1713-1818). The file (715 lines) is truncated at 04-index.md:1817-1819, so scoring, dedup, and return shape are not covered.

## Browser models (`index/browser/models.py`)
| Model | Fields per chunk |
|---|---|
| `TabInfo` | `page_id: int`, `url: str`, `title: str` (04-index.md:1832-1837) |
| `Coordinates` | `x: int`, `y: int`, `width: Optional[int] = None`, `height: Optional[int] = None` (04-index.md:1839-1843) |
| `Rect` | `left, top, right, bottom, width, height: int` (04-index.md:1845-1851) |
| `InteractiveElement` | `index, tag_name, text, attributes, viewport, page, center, weight, browser_agent_id, input_type, rect, z_index` with camelCase aliases (04-index.md:1853-1872) |
| `BrowserError` / `URLNotAllowedError` | exception hierarchy (04-index.md:1874-1879) |
| `Viewport` | `width=1024, height=768, scroll_x=0, scroll_y=0, device_pixel_ratio=1, scroll_distance_above_viewport=0, scroll_distance_below_viewport=0` (04-index.md:1881-1895) |
| `InteractiveElementsData` | `viewport: Viewport`, `elements: list[InteractiveElement]` (04-index.md:1897-1901) |
| `BrowserState` dataclass | `url, tabs, viewport, screenshot_with_highlights=None, screenshot=None, interactive_elements={}` (04-index.md:1903-1910) |

## Browser utils (`index/browser/utils.py`)
- `put_highlight_elements_on_screenshot(elements: dict[int, InteractiveElement], screenshot_b64: str) -> str` decodes with Pillow, draws per-index unique colors, skips `row_`/`column_` sheets ids, places numeric labels with overlap shifting and image-bound clamping using `fonts/OpenSans-Medium.ttf`, and re-encodes PNG base64 (04-index.md:1928-2072).
- `scale_b64_image(image_b64: str, scale_factor: float) -> str` resizes via `Image.LANCZOS` (04-index.md:2075-2115).
- `calculate_iou(rect1: Rect, rect2: Rect) -> float` and `is_fully_contained(rect1, rect2) -> bool` implement box overlap checks (04-index.md:2118-2167).
- `filter_overlapping_elements(elements: List[InteractiveElement], iou_threshold: float = 0.7)` sorts by area then weight and drops IoU overlaps or contained lower-weight same-z elements (04-index.md:2170-2218).
- `sort_elements_by_position` groups by `ROW_THRESHOLD = 20` pixels (04-index.md:2221-2258). The file (382 lines) is truncated at 04-index.md:2266-2268, so the row-sort tail is not covered.

## CLI (`index/cli.py`)
Visible portion: Typer `app = typer.Typer(help="Index - Browser AI agent CLI")`, constants `BROWSER_STATE_FILE = "browser_state.json"`, `DEFAULT_CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`, `DEFAULT_DEBUGGING_PORT = 9222` (04-index.md:2305-2311). `setup_logging(debug: bool = False)` sets INFO/WARNING with `RichHandler` (04-index.md:2315-2332). `AgentSession.__init__(self, llm=None, use_local_chrome=False, chrome_path=DEFAULT_CHROME_PATH, debugging_port=DEFAULT_DEBUGGING_PORT, debug=False)` loads `browser_state.json` into `BrowserConfig(storage_state, viewport_size={"width":1200,"height":800})`, or connects via `cdp_url="http://localhost:"+port` after `_launch_local_chrome()`, else default 1200×800 config; then builds `Agent(llm, browser_config)` (04-index.md:2337-2378). `_launch_local_chrome` probes `/json/version` before `subprocess.Popen([chrome_path, --remote-debugging-port=...])` (04-index.md:2380-2408). `run_agent(prompt)` / `stream_run(prompt)` call `agent.run` / `agent.run_stream` with `close_context=False, return_storage_state=True, return_agent_state=True` (and `max_steps=500` for streaming), persisting via `save_state` to `browser_state.json` (04-index.md:2410-2491); `reset` and `close` clean state and Chrome (04-index.md:2493-2515). `AgentUI` is a Textual app with `TITLE = "Index Browser Agent CLI"` (04-index.md:2518-2608). The file (749 lines) is truncated at 04-index.md:2633-2635, so remaining UI/commands are not covered.

## Controller (`index/controller/controller.py`)
```python
@dataclass
class Action:
    name: str
    description: str
    function: Callable
    browser_context: bool = False
```
(04-index.md:2657-2663). `Controller.__init__` creates `_actions: Dict[str, Action]` and calls `register_default_actions(self)` (04-index.md:2669-2672). `action(self, description: str = None)` decorator uses the docstring when no description is given, sets `browser_context=True` when `browser` is in the signature, and registers `Action(name=func.__name__, ...)` (04-index.md:2674-2709). `execute_action(self, action: ActionModel, browser: Browser) -> ActionResult` opens a Laminar `TOOL` span, injects `browser` when required, and wraps errors as `RuntimeError` (04-index.md:2711-2754). `get_action_descriptions() -> str` emits newline-joined JSON with `name`, short `description`, and `parameters: {type, description}` parsed via `docstring_parser`, skipping `browser` (04-index.md:2756-2799).

## Default actions (`index/controller/default_actions.py`)
`register_default_actions(controller)` registers (04-index.md:2819-2822):

| Action | Signature per chunk |
|---|---|
| `done` | `async def done(output: str)` → `ActionResult(is_done=True, content=output)` (04-index.md:2822-2829) |
| `done_with_structured_output` | `async def done_with_structured_output(output: Dict[str, Any])` → done result (04-index.md:2831-2838) |
| `give_human_control` | `async def give_human_control(message: str, browser: Browser)` → `ActionResult(give_control=True, content=message, is_done=True)` (04-index.md:2841-2848) |
| `search_google` | `async def search_google(query: str, browser: Browser)` goes to `google.com/search?q={query}&udm=14` (04-index.md:2851-2861) |
| `go_to_url` | `async def go_to_url(url: str, browser: Browser)` with tenacity 3-attempt retry (04-index.md:2863-2879) |
| `go_back_to_previous_page` | `async def go_back_to_previous_page(browser: Browser)` (04-index.md:2881-2895) |
| `click_on_spreadsheet_cell` | `async def click_on_spreadsheet_cell(row: str, column: str, browser: Browser)` matching `row_{row}` / `column_{column}` ids with double-click (04-index.md:2897-2923) |
| `click_element` | `async def click_element(index: int, browser: Browser, wait_after_click: bool = False)` cleaning non-numeric index chars, mouse-clicking `element.center`, switching on new tab (04-index.md:2926-2970) |
| `wait_for_page_to_load` | `async def wait_for_page_to_load() -> ActionResult` returning waited message (04-index.md:2972-2976) |
| `enter_text` | `async def enter_text(text: str, press_enter: bool, browser: Browser)` clearing with `ControlOrMeta+a` + `Backspace` then typing (04-index.md:2978-3006) |
| `switch_tab` | `async def switch_tab(page_id: int, browser: Browser)` (04-index.md:3009-3015) |
| `open_tab` | `async def open_tab(url: str, browser: Browser)` (04-index.md:3017-3022) |
| `scroll_page_down` / `scroll_page_up` | `(browser: Browser)` wheeling `±viewport.height*0.8` (04-index.md:3024-3049) |
| `scroll_down_over_element` / `scroll_up_over_element` | `(index: int, browser: Browser)` moving to `element.center` then wheeling (04-index.md:3051-3076) |

The file (518 lines) is truncated at 04-index.md:3076-3078, so further scroll/other actions are not covered.

## LLM base (`index/llm/llm.py`)
`MessageRole` has `SYSTEM/USER/ASSISTANT/TOOL` (04-index.md:3091-3095); content blocks are `TextContent(text, type="text")`, `ImageContent(image_b64, image_url, type="image")`, `ThinkingBlock(thinking, signature, type="thinking")` with shared `cache_control` (04-index.md:3097-3120). `Message(role, content, name=None, tool_call_id=None, is_state_message=False)` coerces enums and string content (04-index.md:3122-3140). Format methods: `to_openai_format` (text + `image_url.data:image/png;base64,`), `to_groq_format` (system/assistant text-only, else OpenAI-like), `to_anthropic_format(enable_cache_control=True)` (text/image/thinking with ephemeral cache), `to_gemini_format` (`model` for assistant else `user`, `inline_data`/`file_data`) (04-index.md:3142-3275). Cache helpers are `remove_cache_control`, `add_cache_control_to_state_message`, `has_cache_control` (04-index.md:3277-3298). `LLMResponse(content, raw_response, usage, thinking=None)` and `BaseLLMProvider(model)` with abstract `call(self, messages: List[Message], temperature: float = 1, max_tokens: Optional[int] = None, **kwargs) -> LLMResponse` (04-index.md:3301-3320).

## LLM providers (`index/llm/providers/`)
`__init__.py` re-exports `OpenAIProvider, AnthropicProvider, AnthropicBedrockProvider, GeminiProvider` (04-index.md:3326-3336; note `GroqProvider` and `GeminiVertexProvider` exist as files but are absent from this `__all__`).

| Provider | Constructor and call behavior |
|---|---|
| `AnthropicProvider` | `(model: str, enable_thinking: bool = True, thinking_token_budget: Optional[int] = 2048)`; thinking mode sends `thinking={"type":"enabled","budget_tokens":...}` and returns `content[1].text` plus `ThinkingBlock`; falls back to Bedrock `us.anthropic.{model}-v1:0` on error; non-thinking uses `temperature=-1` default and `max_tokens=16000` (04-index.md:3354-3442) |
| `AnthropicBedrockProvider` | `(model: str, enable_thinking: bool = True, thinking_token_budget: Optional[int] = 8192)` via `AWS_ACCESS_KEY_ID/SECRET/REGION`; requires system message + ≥2 messages; thinking forces `temperature=1` (04-index.md:3464-3534) |
| `GeminiProvider` | `(model: str, thinking_token_budget: int = 8192)` via `GEMINI_API_KEY`; `thinking_config.thinking_budget`, system mapped to `system_instruction`, usage from `usage_metadata` (04-index.md:3551-3617) |
| `GeminiVertexProvider` | `(model: str, project: str = None, location: str = None)` via `genai.Client(vertexai=True, ...)`; no thinking budget (04-index.md:3633-3697) |
| `GroqProvider` | `(model: str)` via `AsyncGroq()`; `to_groq_format`, trims first user message images for 5-image limit, `temperature=1.0` (04-index.md:3717-3809) |
| `OpenAIProvider` | `(model: str, reasoning_effort: Optional[str] = "low")`; `o*` models get `reasoning_effort` and forced `temperature=1` (04-index.md:3823-3856) |

All except OpenAI retry 3× via `backoff.constant` (Anthropic/Bedrock `interval=10`, Gemini/Vertex/Groq `interval=0.5`) (04-index.md:3364-3372, 04-index.md:3474-3479, 04-index.md:3557-3565, 04-index.md:3641-3649, 04-index.md:3731-3736).

**Covers:** `index/__init__.py`, `index/agent/agent.py`, `index/agent/message_manager.py`, `index/agent/models.py`, `index/agent/prompts.py`, `index/agent/utils.py`, `index/browser/browser.py` (truncated), `index/browser/detector.py`, `index/browser/findVisibleInteractiveElements.js` (truncated), `index/browser/models.py`, `index/browser/utils.py` (truncated), `index/cli.py` (truncated), `index/controller/controller.py`, `index/controller/default_actions.py` (truncated), `index/llm/llm.py`, `index/llm/providers/__init__.py`, `index/llm/providers/anthropic.py`, `index/llm/providers/anthropic_bedrock.py`, `index/llm/providers/gemini.py`, `index/llm/providers/gemini_vertex.py`, `index/llm/providers/groq.py`, `index/llm/providers/openai.py`
