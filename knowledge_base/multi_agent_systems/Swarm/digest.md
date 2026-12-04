> [[index|Wiki]] | [[summary|Summary]]

# openai/swarm — Digest

## 1. [[wiki/01-overview|Overview]]
**In one sentence:** Swarm is an experimental, educational multi-agent orchestration layer on top of the stateless Chat Completions API that coordinates lightweight `Agent`s and handoffs via a client-run loop.

- Swarm is marked experimental and educational and is now replaced by the production-ready OpenAI Agents SDK, which is recommended for all production use cases (01-overview.md:7-12).
- Swarm focuses on making agent coordination and execution lightweight, highly controllable, and easily testable through two primitives, `Agent`s and handoffs (01-overview.md:72-74).
- An `Agent` encompasses `instructions` and `tools` and can at any point hand off a conversation to another `Agent`, enabling rich tool and agent-network dynamics without a steep learning curve (01-overview.md:74-76).
- Swarm Agents are unrelated to Assistants API Assistants and are powered entirely by the Chat Completions API, hence stateless between calls (01-overview.md:78-79).
- `client.run()` takes `messages` and returns `messages`, saves no state, and handles Agent function execution, handoffs, context-variable references, and multi-turn execution before returning (01-overview.md:118-119).
- `client.run()` implements a loop of get completion from current Agent, execute tool calls and append results, switch Agent if necessary, update context variables if necessary, and return if no new function calls (01-overview.md:120-126).
- Once finished, `client.run()` returns a `Response` with updated `messages`, last `Agent`, and up-to-date `context_variables` that can be fed into the next call to continue the interaction (01-overview.md:141-141).

## 2. [[wiki/02-swarm|swarm]]
**In one sentence:** The `swarm/` package implements the Swarm client loop that turns `Agent` definitions into Chat Completions calls, executes tool calls and agent handoffs, and ships a CLI demo REPL.

- `Swarm` wraps an `openai.OpenAI` client, defaulting to `OpenAI()` when `client=None` is passed to `__init__` (swarm/core.py:27).
- `get_chat_completion` builds a system-plus-history message list, converts each `agent.functions` entry via `function_to_json`, and strips `context_variables` from the tool schemas before calling `client.chat.completions.create` (swarm/core.py:32).
- `handle_function_result` normalizes tool returns via `match`: `Result` passes through, `Agent` becomes a handoff `Result` with `value=json.dumps({"assistant": agent.name})`, and anything else is coerced with `str()` or raises `TypeError` (swarm/core.py:71).
- `handle_tool_calls` dispatches each `tool_call.function.name` through a `{f.__name__: f}` map, injects `context_variables` when the function declares it, and accumulates tool messages plus `context_variables` updates and the last handoff `agent` into a `Response` (swarm/core.py:89).
- `run` loops `get_chat_completion` → append message → `handle_tool_calls` until there are no tool calls, `execute_tools=False`, `max_turns` is reached, or `stream=True` delegates to `run_and_stream` (swarm/core.py:231).
- `run_and_stream` repeats the same loop with `stream=True`, stitches streamed deltas with `merge_chunk`, yields `{"delim": "start"}` / delta / `{"delim": "end"}` chunks, and finally yields `{"response": Response(...)}` (swarm/core.py:139).
- `Agent`, `Response`, and `Result` are Pydantic models in `swarm/types.py`, and `function_to_json`, `merge_chunk`/`merge_fields`, and `debug_print` in `swarm/util.py` provide tool schemas, stream merging, and timestamped debug output (swarm/types.py:15, swarm/util.py:5).
- `run_demo_loop` in `swarm/repl/repl.py` runs an interactive `User:` prompt, calls `Swarm().run(...)`, prints via `pretty_print_messages` or `process_and_print_streaming_response`, and carries `messages` and the active `agent` forward across turns (swarm/repl/repl.py:60).

## 3. [[wiki/03-examples|Examples]]
**In one sentence:** The `examples/` component is a set of runnable Swarm demos — basic, airline, triage_agent, weather_agent, personal_shopper, and support_bot — that show how to wire `Agent`s, transfer functions, tools, context variables, and evals into single- and multi-agent loops.

- `examples/basic` provides five minimal single- and two-agent demos — handoff, bare minimum, context variables, function calling, and a manual loop — each run with `python3 <example_name>.py` (02-examples.md:1034-1073).
- `examples/airline` is a multi-agent customer-service setup with Triage, Flight Modification (Cancel/Change), and Lost Baggage agents run via `python3 main.py` with `run_demo_loop` and function evals stored under `eval/eval_cases/` and `evals/eval_results/` (02-examples.md:9-63).
- `examples/triage_agent` routes user input through a Triage Agent to Sales or Refunds agents via `transfer_to_sales` / `transfer_to_refunds` plus `transfer_back_to_triage`, and tests routing with `pytest evals.py` (02-examples.md:4589-4668).
- `examples/weather_agent` is a single-agent function-calling demo where `weather_agent` exposes `get_weather(location, time="now")` and `send_email(recipient, subject, body)` and is launched with `python3 run.py` (02-examples.md:4787-4842).
- `examples/personal_shopper` pairs Triage/Sales/Refunds agents with a Sqlite3 database (`Users`, `PurchaseHistory`, `Products`) and tools `refund_item(user_id, item_id)`, `order_item(user_id, product_id)`, and `notify_customer(user_id, method)` (02-examples.md:3407-3420).
- `examples/support_bot` pairs a User Interface Agent with a Help Center Agent backed by Qdrant collection `help_center` and tools `query_docs(query)`, `submit_ticket(description)`, and `send_email(email_address, message)`, requiring Docker, `make install`, `docker-compose up -d`, `make prep`, `make run` (02-examples.md:3775-3814).
- Each triage/weather/airline demo ships evals: airline uses `function_evals.py` with `n` repetitions and `run_function_evals(agent, test_cases, n, eval_path)`, while triage and weather use `pytest` with `execute_tools=False` and assert on `tool_calls[0]["function"]["name"]` (02-examples.md:975-1008).

## 4. [[wiki/04-tests|tests]]
**In one sentence:** The `tests` component provides a mock OpenAI client and pytest suites that verify the Swarm run loop, tool calls, handoffs, and function-schema generation without network calls.

- `create_mock_response` builds fake `ChatCompletion` objects from a `message` dict plus optional `function_calls` list, serializing each call's `args` with `json.dumps` (tests/mock_client.py:16).
- `MockOpenAIClient` stubs `chat.completions.create` with `MagicMock` and offers `set_response(response)` for a fixed reply and `set_sequential_responses(responses)` for ordered replies (tests/mock_client.py:52).
- `tests/test_core.py` verifies a simple user message round-trip through `Swarm(client=mock_openai_client)` and asserts the last message is `assistant` with `DEFAULT_RESPONSE_CONTENT` (tests/test_core.py:128).
- `tests/test_core.py` verifies tool execution by queuing a `get_weather` function-call response followed by a text response and asserting the mock was called once with `location="San Francisco"` (tests/test_core.py:140).
- `tests/test_core.py` verifies `execute_tools=False` suppresses function execution while preserving the `tool_calls` entry with `function.name == "get_weather"` and decoded `arguments` (tests/test_core.py:179).
- `tests/test_core.py` verifies handoffs by returning a function whose return value is `agent2` and asserting `response.agent == agent2` after `client.run` (tests/test_core.py:227).
- `tests/test_util.py` verifies `function_to_json` maps untyped args to `{"type": "string"}` and typed args (`int`, `str`, `float`, `bool`) to `integer/string/number/boolean` with only non-default args in `required` (tests/test_util.py:269).

## 5. [[wiki/05-logs|logs]]
**In one sentence:** The `logs/` directory stores single-line JSON session traces that pair each `user` prompt with its `assistant` response under a shared `task_id`.

- The component consists of 31 single-line JSON files named `logs/session_YYYYMMDD-HHMMSS.json`, from `logs/session_20240402-112114.json:1` through `logs/session_20240425-213023.json:1`.
- Every file contains one JSON array of 2–3 record objects on a single line, each record carrying exactly the keys `task_id`, `role`, and `content` (`logs/session_20240402-112114.json:1`, `logs/session_20240402-113415.json:1`).
- Each trace opens with a `role: "user"` record whose `content` is the prompt text, e.g. `"What is the square root of 16?"` (`logs/session_20240402-112114.json:1`, `logs/session_20240402-113222.json:1`).
- Each `user` record is followed by one `role: "assistant"` record with the same `task_id` and a `content` string prefixed `"Response to user: ..."` (`logs/session_20240402-112443.json:1`, `logs/session_20240425-140502.json:1`).
- The dominant trace is the `"What is the square root of 16?"` prompt answered with `"Response to user: 4"` or a calculator-worded variant stating the answer is 4 (`logs/session_20240425-135655.json:1`, `logs/session_20240425-140427.json:1`, `logs/session_20240425-140553.json:1`).
- Two traces deviate from that pattern: one asks `"what are the store's return policies"` and echoes it back (`logs/session_20240402-113222.json:1`), and one asks to `"Send an email summarizing George Washington's wikipedia page to Jason Smith"` and records an apology plus an `"Error evaluating output"` record (`logs/session_20240402-113415.json:1`).
- Two late traces embed a raw `ChatCompletionMessage` string instead of plain text, with `content='"4"'`, `role='assistant'`, `function_call=None`, `tool_calls=None` (`logs/session_20240425-155814.json:1`, `logs/session_20240425-172809.json:1`).

## 6. [[wiki/06-top-level-files|top-level-files]]
**In one sentence:** The top-level files provide repository hygiene and contribution policy — Python git exclusions, an autopep8 pre-commit hook, and a security disclosure pointer — not framework code.

- The component contains exactly 3 source files: `.gitignore` (125 lines), `.pre-commit-config.yaml` (9 lines), and `SECURITY.md` (6 lines) (06-top-level-files.md:5-6).
- `.gitignore` excludes editor and IDE state (`.vscode/`, `.idea/`) plus Vagrant and OS artifacts (`.vagrant/`, `.DS_Store`, `Thumbs.db`) (`.gitignore:9-20`).
- `.gitignore` applies the standard Python exclusion set for bytecode (`__pycache__/`, `*.py[cod]`, `*$py.class`), C extensions (`*.so`), and distribution/packaging outputs (`build/`, `dist/`, `*.egg-info/`, `*.egg`, `MANIFEST`) (`.gitignore:22-48`).
- `.gitignore` excludes test/coverage outputs (`htmlcov/`, `.tox/`, `.nox/`, `.coverage*`, `nosetests.xml`, `coverage.xml`, `.hypothesis/`, `.pytest_cache/`) and framework/docs artifacts (`*.log`, `db.sqlite3`, `instance/`, `.scrapy`, `docs/_build/`, `target/`) (`.gitignore:60-93`).
- `.gitignore` excludes environments and secrets (`.env`, `.venv`, `env/`, `venv/`, `ENV/`, `env.bak/`, `venv.bak/`) plus tool caches and project settings (`.ipynb_checkpoints`, `.python-version`, `celerybeat-schedule`, `.spyderproject`, `.ropeproject`, `/site`, `.mypy_cache/`, `.dmypy.json`) (`.gitignore:95-133`).
- `.pre-commit-config.yaml` declares a single hook repo `https://github.com/hhatto/autopep8` pinned at rev `0fa37c25a2a48abfbd18cdfac91985e21bdbf249` (commented `# v2.1.0`) with hook `id: autopep8` and args `--in-place --aggressive` (`.pre-commit-config.yaml:1-9`).
- `SECURITY.md` contains no reporting workflow and only points outward to OpenAI's Coordinated Vulnerability Disclosure Policy and a hosted PGP key at `https://cdn.openai.com/security.txt` (`SECURITY.md:1-6`).

## The system in five moves

1. Start from an experimental, educational orchestration layer on Chat Completions where lightweight `Agent`s plus handoffs coordinate via a stateless client-run loop.
2. Run everything through the `swarm/` client loop that builds system-plus-history prompts, converts functions to tool schemas, executes tool calls, follows `Agent`-return handoffs, and streams or returns a `Response`.
3. Wire the primitives into runnable `examples/` demos — basic handoffs, triage routing, weather function-calling, airline/service/shopper multi-agent setups with context variables and evals.
4. Verify the loop without network calls via `tests/` mock-client suites covering round-trips, tool execution, `execute_tools=False`, handoffs, and schema generation.
5. Record behaviour as single-line JSON `logs/` session traces pairing each `user` prompt with its `assistant` response, while top-level files handle only hygiene — git exclusions, autopep8, and a security pointer.
