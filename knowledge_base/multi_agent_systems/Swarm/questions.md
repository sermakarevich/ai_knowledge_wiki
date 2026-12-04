---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: openai/swarm

### Q1. What is Swarm's status and what are its two core primitives?

> [!tip]- Answer
> Swarm is an experimental, educational multi-agent orchestration layer that is replaced by the production-ready OpenAI Agents SDK for production use. Its two primitives are lightweight `Agent`s (instructions plus tools) and handoffs that transfer a conversation to another `Agent`. Swarm Agents are unrelated to Assistants API Assistants and run entirely on the stateless Chat Completions API. See [[wiki/01-overview|Overview]].

### Q2. How does `client.run()` execute a turn and what does it return?

> [!tip]- Answer
> `client.run()` takes `messages` and returns `messages`, saving no state while handling function execution, handoffs, context-variable references, and multi-turn execution. Each loop iteration gets a completion from the current Agent, executes tool calls and appends results, switches Agent if a handoff occurred, and updates context variables until no new function calls remain. It returns a `Response` with new `messages`, the last `Agent`, and updated `context_variables` for the next call. See [[wiki/01-overview|Overview]].

### Q3. How does `get_chat_completion` build its request and how does `handle_function_result` normalize tool returns?

> [!tip]- Answer
> `get_chat_completion` prepends the active Agent's resolved `instructions` as the system message, converts each `agent.functions` entry with `function_to_json`, and strips `context_variables` from tool schemas before calling `client.chat.completions.create`. `handle_function_result` uses structural matching so a `Result` passes through, a returned `Agent` becomes a handoff `Result` with `value` set to JSON naming the assistant, and anything else is coerced with `str()` or raises `TypeError`. The `Agent`, `Response`, and `Result` models live as Pydantic models in `swarm/types.py`. See [[wiki/02-swarm|swarm]].

### Q4. How do `run`, `run_and_stream`, and the REPL/util helpers work?

> [!tip]- Answer
> `run` deep-copies messages and context variables, then loops `get_chat_completion` and `handle_tool_calls` until no tool calls remain, `execute_tools=False`, `max_turns` is reached, or `stream=True` delegates to `run_and_stream`. `run_and_stream` repeats the loop with streaming, stitching deltas via `merge_chunk`, yielding `start`/delta/`end` chunks, and finally yielding the `Response`. `run_demo_loop` in `swarm/repl/repl.py` carries `messages` and the active agent across `User:` turns, while `function_to_json`, `merge_fields`, and `debug_print` supply schemas, stream merging, and timestamped debug output. See [[wiki/02-swarm|swarm]].

### Q5. What do the `basic` and `airline` examples demonstrate?

> [!tip]- Answer
> `examples/basic` provides five minimal demos — English-to-Spanish handoff, bare-minimum setup, context variables greeting by name, `get_weather` function calling, and a manual loop without helpers — each run with `python3 <example>.py`. `examples/airline` is a multi-agent customer-service setup with Triage, Flight Modification (Cancel/Change), and Lost Baggage agents run via `python3 main.py` with `run_demo_loop` seeded by customer and flight context. Its evals compare conversations against expected transfer functions using `run_function_evals` over `eval_cases/` with results in `eval_results/`. See [[wiki/03-examples|Examples]].

### Q6. How do the `triage_agent`, `weather_agent`, `personal_shopper`, and `support_bot` examples wire agents and tools?

> [!tip]- Answer
> `triage_agent` routes through a Triage Agent to Sales or Refunds agents via `transfer_to_sales`/`transfer_to_refunds` plus `transfer_back_to_triage`, and `weather_agent` is a single agent exposing `get_weather(location, time="now")` and `send_email(recipient, subject, body)`; both test routing with `run_and_get_tool_calls` using `execute_tools=False` and asserting on `tool_calls[0]["function"]["name"]`. `personal_shopper` pairs Triage/Sales/Refunds agents with a Sqlite3 database and `refund_item`/`order_item`/`notify_customer` tools, while `support_bot` pairs a User Interface Agent with a Help Center Agent backed by a Qdrant `help_center` collection and `query_docs`/`submit_ticket`/`send_email` tools. See [[wiki/03-examples|Examples]].

### Q7. How do the `tests` verify the run loop without network calls?

> [!tip]- Answer
> `create_mock_response` builds fake `ChatCompletion` objects from a message dict plus `function_calls` with JSON-serialized args, and `MockOpenAIClient` stubs `chat.completions.create` with `set_response` and `set_sequential_responses`. `tests/test_core.py` checks a simple round-trip, tool execution with `location="San Francisco"`, `execute_tools=False` preserving the `tool_calls` entry without calling the function, and handoffs asserting `response.agent == agent2`. `tests/test_util.py` checks `function_to_json` maps untyped args to strings, typed args to integer/string/number/boolean, and only non-default args into `required`. See [[wiki/04-tests|tests]].

### Q8. What is stored in `logs/` and what are its outlier traces?

> [!tip]- Answer
> `logs/` holds 31 single-line JSON files named `logs/session_YYYYMMDD-HHMMSS.json`, each one JSON array of 2–3 records with exactly `task_id`, `role`, and `content` sharing one `task_id` per trace. The dominant trace asks for the square root of 16 and answers with `Response to user: 4` or a calculator-worded variant. Two early traces deviate (a return-policy echo and a George Washington email request ending in `Error evaluating output`), and two late traces embed a raw `ChatCompletionMessage` string instead of plain text. See [[wiki/05-logs|logs]].

### Q9. What do the top-level files contain?

> [!tip]- Answer
> The component is only three files: `.gitignore` (125 lines), `.pre-commit-config.yaml` (9 lines), and `SECURITY.md` (6 lines), providing hygiene rather than framework code. `.gitignore` excludes editor/IDE state, OS artifacts, Python bytecode and packaging outputs, test/coverage outputs, environments and secrets, and tool caches. `.pre-commit-config.yaml` pins a single autopep8 hook with `--in-place --aggressive`, and `SECURITY.md` only points to OpenAI's Coordinated Vulnerability Disclosure Policy and hosted PGP key. See [[wiki/06-top-level-files|top-level-files]].

### Q10. Should a team start a new production customer-service bot on Swarm today?

> [!tip]- Answer
> No, a new production system should start on the OpenAI Agents SDK rather than Swarm because Swarm is explicitly experimental and educational with a stateless client-run loop and no production support. Swarm remains useful for learning handoffs, tool schemas, and mock-tested loops before migrating patterns to the supported SDK. Teams already on Swarm should plan migration for reliability, updates, and production features. See [[wiki/01-overview|Overview]].
