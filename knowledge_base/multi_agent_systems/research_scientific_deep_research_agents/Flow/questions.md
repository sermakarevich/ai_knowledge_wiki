---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: lmnr-ai/flow

### Q1. What is Index and which reasoning models with vision does it support?
> [!tip]- Answer
> Index is an open-source browser agent that autonomously executes complex web tasks and turns any website into an accessible API. It is powered by reasoning LLMs with vision: Gemini 2.5 Pro, Claude 3.7 Sonnet with extended thinking, OpenAI o4-mini, and Gemini 2.5 Flash. It supports structured output via Pydantic schemas and is available via code, CLI, serverless API, and Chat UI. See [[wiki/01-overview|Overview]].

### Q2. How do you install Index, provide model keys, and run it with tracing?
> [!tip]- Answer
> Install with `pip install lmnr-index` plus `lmnr[all]` and `playwright install chromium`, then set `GEMINI_API_KEY`, `ANTHROPIC_API_KEY`, and `OPENAI_API_KEY` in `.env`. Run via code with `Agent(llm=...)` and `agent.run(prompt=..., output_model=...)`, via CLI with `index run` (or `--local-chrome` for a personal Chrome), or via `LaminarClient.agent.run`. Enable browser-agent observability and session recording by calling `Laminar.initialize()` before the run. See [[wiki/01-overview|Overview]].

### Q3. When does the `.github` publish workflow run and what does it check before uploading to PyPI?
> [!tip]- Answer
> The single `Publish Python Package` workflow triggers only on push of tags matching `v*` and runs one `publish` job on `ubuntu-latest` targeting the `pypi` environment. It builds with `uv` on Python 3.10 (`uv sync --all-extras --dev` then `uv build`) and fails unless the git tag version equals `version = "..."` in `pyproject.toml`. On success it publishes via `pypa/gh-action-pypi-publish@release/v1` using `id-token: write` for trusted publishing. See [[wiki/02-github|.github]].

### Q4. How does `evals/eval_generate_json.py` execute and score LLM JSON repair?
> [!tip]- Answer
> The executor `run_json_correction(data)` reads `data["malformed_json"]`, calls `generate_proper_json(llm=llm, json_str=...)` with a pinned `AnthropicProvider(model="claude-3-7-sonnet-20250219", enable_thinking=True)`, and returns `json.loads` of the fix or the raw string on `JSONDecodeError`. The evaluator `eval_json_correction(output, target)` re-parses string outputs and scores exact dict equality. The Laminar `evaluate` harness runs 6 cases with `concurrency_limit=10` and `group_name="json_correction_eval"`. See [[wiki/03-evals|evals]].

### Q5. How does `evals/eval_output_model.py` execute and score structured country extraction?
> [!tip]- Answer
> It defines `CountryInfo` with `country`, `capital`, and `currency` fields, and `run_agent(data)` builds a `GeminiProvider(model="gemini-2.5-pro-preview-03-25")` agent that forwards `prompt`, `output_model`, and `start_url` to `Agent.run` and returns `output.result.content`. The evaluator `eval_extraction` compares canonical `json.dumps(..., sort_keys=True)` strings for exact match. The harness scores 3 Wikipedia cases (France, Japan, Brazil) with `concurrency_limit=1` and `group_name="country_extraction"`. See [[wiki/03-evals|evals]].

### Q6. How does the `Agent` loop generate and execute browser actions?
> [!tip]- Answer
> `Agent(llm, browser_config)` loops `step` → `_generate_action` → `controller.execute_action` until `ActionResult.is_done` or `max_steps` is reached, exposing `run` returning `AgentOutput` and `run_stream` yielding `StepChunk`/`FinalOutputChunk`. `_generate_action` calls `llm.call(messages)` then `validate_json` on `<output>`-tagged JSON with `thought`, `action: {name, params}`, and `summary`. `Controller` registers async actions via `@controller.action()` and dispatches `ActionModel(name, params)` with optional `browser` injection. See [[wiki/04-index|Index]].

### Q7. How do `MessageManager` and `Browser` supply state to the LLM each step?
> [!tip]- Answer
> `MessageManager` builds a system prompt with action descriptions plus four demo images, and per-step messages listing `[index]<tag>text</tag>` elements, scroll position, previous action output or error, tabs and URL, and clean plus highlighted screenshots. `Browser` wraps Playwright via CDP or launched Chromium with anti-detection scripts, tab management, and screenshot plus interactive-element state updates. `BrowserConfig` selects `cdp_url`, `viewport_size`, `storage_state`, and `detector`, while the CLI persists `browser_state.json`. See [[wiki/04-index|Index]].

### Q8. How does `Message` unify provider formats and what distinguishes the six LLM providers?
> [!tip]- Answer
> `Message` with `SYSTEM/USER/ASSISTANT/TOOL` roles and text, image, and thinking blocks converts via `to_openai_format`, `to_groq_format`, `to_anthropic_format`, and `to_gemini_format`, with cache-control helpers for state messages. `BaseLLMProvider.call(messages, temperature, max_tokens)` is implemented by Anthropic, Bedrock, Gemini, Vertex, Groq, and OpenAI providers with different thinking budgets, keys, and temperature rules. All except OpenAI retry 3 times with backoff, and defaults include Anthropic thinking budget 2048 and Gemini thinking budget 8192. See [[wiki/04-index|Index]].

### Q9. What does `tests/agent/test_utils.py` verify about `validate_json` without a real LLM?
> [!tip]- Answer
> It uses `MockLLMProvider` recording `call_history` to test `validate_json` and `generate_proper_json` with `pytest` async cases. Valid-input tests check `<output_123>` tags, ```` ```json ```` fences, and plain JSON parse into `ActionModel` plus `AgentLLMOutput` with zero LLM calls, while cleaning tests check escaped newlines and control chars like `\x07`. Repair tests check one-shot and two-attempt LLM fixes, and failure tests expect `ValueError("Could not parse or validate response after 3 attempts")` on exhausted retries, empty extraction, or LLM errors. See [[wiki/05-tests|tests]].

### Q10. Should you commit `.env`, `.venv`, build outputs, and coverage caches in a Flow-based deployment?
> [!tip]- Answer
> No, you should keep them ignored as the root `.gitignore` does, because `.env` holds secrets, `.venv` and `build/`/`dist/` are reproducible local artifacts, and `htmlcov/` plus tool caches add noise without aiding reproducibility. For production, version only source, `pyproject.toml`, and eval/test configs, and recreate environments via `uv sync` while injecting keys at deploy time. This keeps checkouts lean, avoids leaking credentials, and makes CI builds deterministic. See [[wiki/06-top-level-files|Top-Level Files]].
