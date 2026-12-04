> [[index|Wiki]] | [[summary|Summary]]
# lmnr-ai/flow — Digest

## 1. [[wiki/01-overview|Overview]]
**In one sentence:** Index is a state-of-the-art open-source browser agent that autonomously executes complex web tasks, turning any website into an accessible API integrable with a few lines of code (01-overview.md:9).
## Key points
- Index is a browser agent that autonomously executes complex web tasks and turns any website into an accessible API (01-overview.md:9).
- Index is powered by reasoning LLMs with vision capabilities: Gemini 2.5 Pro, Claude 3.7 Sonnet with extended thinking, OpenAI o4-mini, and Gemini 2.5 Flash (01-overview.md:11-15).
- Index installs via `pip install lmnr-index` for project use and runs interactively via `index run` (01-overview.md:16-17).
- Index supports structured output via Pydantic schemas for reliable data extraction (01-overview.md:18).
- Index is available as a serverless API and via Chat UI, and supports advanced browser-agent observability powered by Laminar (01-overview.md:19-21).
- Index is used via code (`Agent`, providers), via CLI (`index run`, `--local-chrome`), and via API (`LaminarClient.agent.run`), with tracing enabled via `Laminar.initialize()` (01-overview.md:62-99, 01-overview.md:103-114, 01-overview.md:146-155, 01-overview.md:172-193, 01-overview.md:198-206).
- The repo's macro components are `.github/`, `evals/`, `index/`, `tests/`, and top-level files (01-overview.md:218-225).

## 2. [[wiki/02-github|.github]]
**In one sentence:** The `.github` component automates publishing the `lmnr` Python package to PyPI whenever a `v*` tag is pushed.
## Key points
- Defines a single workflow named `Publish Python Package` in `.github/workflows/publish.yml:1`.
- Triggers only on `push` of tags matching `v*` (`.github/workflows/publish.yml:3-6`).
- Sets top-level job permission `contents: read` (`.github/workflows/publish.yml:8-9`).
- Runs a single `publish` job on `ubuntu-latest` targeting the `pypi` environment at `https://pypi.org/p/lmnr/` (`.github/workflows/publish.yml:12-16`).
- Grants the `publish` job `id-token: write` for trusted PyPI publishing (`.github/workflows/publish.yml:17-18`).
- Builds with `uv` on Python `3.10`: `uv sync --all-extras --dev` then `uv build` (`.github/workflows/publish.yml:21-28`, `.github/workflows/publish.yml:42-43`).
- Fails the release when the git tag version does not equal the `version = "..."` in `pyproject.toml` (`.github/workflows/publish.yml:29-41`).
- Publishes via `pypa/gh-action-pypi-publish@release/v1` (`.github/workflows/publish.yml:44-45`).

## 3. [[wiki/03-evals|evals]]
**In one sentence:** The `evals` component scores agent task runs with Laminar `evaluate` harnesses — one for LLM JSON repair and one for structured country-info extraction.
## Key points
- `evals/eval_generate_json.py` defines `run_json_correction(data)` that reads `data["malformed_json"]` and calls `generate_proper_json(llm=llm, json_str=malformed_json)` to repair it (evals/eval_generate_json.py:19-25).
- The same file pins a module-level LLM to `AnthropicProvider(model="claude-3-7-sonnet-20250219", enable_thinking=True, thinking_token_budget=1024)` (evals/eval_generate_json.py:17).
- `run_json_correction` validates the repaired string with `json.loads` and returns the parsed dict on success or the raw string on `JSONDecodeError` (evals/eval_generate_json.py:28-32).
- `eval_json_correction(output, target)` scores JSON-repair accuracy by exact dict equality, re-parsing string outputs with `json.loads` before comparing (evals/eval_generate_json.py:35-54).
- `evals/eval_output_model.py` defines `CountryInfo(BaseModel)` with fields `country`, `capital`, `currency` and a `run_agent(data)` executor that runs `Agent.run(prompt=prompt, output_model=output_model, start_url=start_url)` and returns `output.result.content` (evals/eval_output_model.py:159-181).
- `run_agent` pins its LLM to `GeminiProvider(model="gemini-2.5-pro-preview-03-25")` (evals/eval_output_model.py:172).
- `eval_extraction(output, target)` scores extraction accuracy by `json.dumps(output, sort_keys=True) == json.dumps(target, sort_keys=True)` exact match (evals/eval_output_model.py:184-189).
- Both files invoke Laminar `evaluate(data=..., executor=..., evaluators=..., concurrency_limit=..., group_name=...)`: JSON repair uses `concurrency_limit=10` and `group_name="json_correction_eval"` with 6 cases in `test_data`, while country extraction uses `concurrency_limit=1` and `group_name="country_extraction"` with 3 cases in `data` (evals/eval_generate_json.py:138-144, evals/eval_output_model.py:230-236).

## 4. [[wiki/04-index|Index]]
**In one sentence:** `index/` is the core browser-agent package that runs an LLM-driven `Agent` loop over a Playwright `Browser` via registered `Controller` actions and pluggable LLM providers (04-index.md:9-36).
## Key points
- `Agent` executes a per-step loop (`step` → `_generate_action` → `controller.execute_action`) and exposes `run` and `run_stream` entry points returning `AgentOutput` or streaming chunks (04-index.md:97-140, 04-index.md:189-271, 04-index.md:273-404).
- `MessageManager` builds the system prompt plus demo images and per-step browser-state messages, and manages prompt cache-control (04-index.md:444-502, 04-index.md:514-593, 04-index.md:640-658).
- `Browser` wraps Playwright with CDP or launched Chromium, anti-detection scripts, tab management, and screenshot plus interactive-element state updates (04-index.md:1154-1269, 04-index.md:1278-1314, 04-index.md:1420-1471).
- `Controller` registers async actions via an `@controller.action()` decorator and executes `ActionModel(name, params)` with optional `browser` injection (04-index.md:2666-2709, 04-index.md:2711-2754).
- `Message` unifies OpenAI, Groq, Anthropic, and Gemini wire formats, and `BaseLLMProvider.call(messages, temperature, max_tokens)` is implemented by Anthropic, Bedrock, Gemini, Vertex, Groq, and OpenAI providers (04-index.md:3123-3275, 04-index.md:3308-3320, 04-index.md:3339-3857).
- `BrowserConfig` selects `cdp_url`, `viewport_size`, `storage_state`, and `detector`, while the CLI persists `browser_state.json` and supports a local-Chrome CDP mode (04-index.md:1131-1152, 04-index.md:2309-2311, 04-index.md:2337-2373).
- Truncated in this chunk: `index/browser/browser.py`, `index/browser/findVisibleInteractiveElements.js`, `index/browser/utils.py`, `index/cli.py`, and `index/controller/default_actions.py` are cut mid-file, so claims about their tails are not made here (04-index.md:1488-1490, 04-index.md:1817-1819, 04-index.md:2266-2268, 04-index.md:2633-2635, 04-index.md:3076-3078).

## 5. [[wiki/05-tests|tests]]
**In one sentence:** The `tests` component verifies `validate_json` and `generate_proper_json` with a `MockLLMProvider` and `pytest` async cases covering tag stripping, cleaning, LLM repair, retries, and failure modes.
## Key points
- `tests/agent/test_utils.py` imports `ActionModel, AgentLLMOutput` from `index.agent.models`, `generate_proper_json, validate_json` from `index.agent.utils`, and `BaseLLMProvider, LLMResponse, Message` from `index.llm.llm` (tests/agent/test_utils.py:5-14).
- `MockLLMProvider(BaseLLMProvider)` takes `responses=None, call_should_fail=False, exception_to_raise=None`, records `call_history`, and implements `call(messages: list[Message]) -> LLMResponse`, `get_token_limit() -> int`, and `count_tokens(text: str) -> int` (tests/agent/test_utils.py:18-39).
- Valid-input tests assert `validate_json` parses `<output_123>...</output_123>`, ```` ```json ````-fenced, and plain JSON into `ActionModel` + `AgentLLMOutput` without calling the LLM (`len(mock_llm.call_history) == 0`) (tests/agent/test_utils.py:44-86).
- Cleaning tests assert `validate_json` handles escaped `\n` and control characters such as `\x07` without calling the LLM (tests/agent/test_utils.py:89-121).
- `test_generate_proper_json_calls_llm_and_strips` asserts `generate_proper_json(mock_llm, malformed_json)` strips whitespace/fences, makes exactly one LLM call, and sends `"Problematic JSON string:"` plus the malformed input in the prompt (tests/agent/test_utils.py:125-136).
- Repair tests assert `validate_json(malformed_raw_response, mock_llm, max_retries=3)` succeeds after one LLM fix and after one failed fix plus one good fix, with `call_history` lengths 1 and 2 and the prior broken strings forwarded in the repair prompts (tests/agent/test_utils.py:140-180).
- Failure tests assert `validate_json` raises `ValueError` with `"Could not parse or validate response after 3 attempts"` when LLM fixes stay malformed, when extraction yields an empty string, and when the LLM itself raises (e.g. `RuntimeError("LLM service down")`), with `call_history` lengths of 2 in the exhausted/empty/error paths (tests/agent/test_utils.py:183-225).

## 6. [[wiki/06-top-level-files|Top-Level Files]]
**In one sentence:** The repository root carries a single top-level file in this chunk — a Python-oriented `.gitignore` that keeps build outputs, virtual environments, secrets, and tool caches out of version control.
## Key points
- The chunk grounds this component in exactly one source file, `.gitignore` with 164 lines (`.gitignore:1-164`).
- It excludes Python bytecode and distribution artifacts such as `__pycache__/`, `*.py[cod]`, `*$py.class`, `build/`, `dist/`, and `*.egg-info/` (`.gitignore:4-6,15-26`).
- It excludes C-extension, installer, and packaging byproducts such as `*.so`, `*.manifest`, `*.spec`, `pip-log.txt`, and `MANIFEST` (`.gitignore:9,32-39`).
- It excludes test, coverage, and translation artifacts such as `htmlcov/`, `.coverage`, `.pytest_cache/`, `*.cover`, `*.mo`, and `*.pot` (`.gitignore:42-58`).
- It excludes local runtime data and secrets such as `*.log`, `db.sqlite3`, `instance/`, `.scrapy`, `.env`, and `.venv` (`.gitignore:61-64,67-74,127-134`).
- It excludes editor, type-checker, and docs caches such as `/site`, `.mypy_cache/`, `.pyre/`, `.pytype/`, and `cython_debug/` (`.gitignore:143-157`).

## The system in five moves
1. Index presents itself as a browser agent that turns any website into an API via code, CLI, and serverless API with Laminar observability.
2. A tag-gated `.github` publish workflow ships the package to PyPI only when the git tag matches `pyproject.toml`.
3. The core `index/` package runs the LLM `Agent` loop over a Playwright `Browser` through `Controller` actions, unified `Message` formats, and six pluggable providers.
4. `evals` and `tests` close the quality loop: Laminar harnesses score JSON repair and structured extraction, while `pytest` with `MockLLMProvider` pins `validate_json` parsing, cleaning, repair, and failure behavior.
5. A Python-oriented `.gitignore` at the root keeps build, env, secrets, and cache artifacts out of the shipped source.
