# Technical Analysis: openai/swarm

**Repository:** https://github.com/openai/swarm
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Swarm addresses coordination of multiple narrow capabilities that are difficult to encode in a single prompt. It explores lightweight, scalable patterns for cases with many independent instructions and tools (01-overview.md:85-85). The repository implements this with two primitives: `Agent`s and handoffs (01-overview.md:72-74). An `Agent` bundles `instructions` and `functions` and can transfer a conversation to another `Agent` at any point, allowing networks of agents, workflows, and steps from one primitive (01-overview.md:74-76, 01-overview.md:155-157).

The primary user is a Python developer prototyping multi-agent orchestration on the Chat Completions API. Swarm is labeled experimental and educational and is replaced by the production-ready OpenAI Agents SDK, which is recommended for production use (01-overview.md:7-12). It is unrelated to Assistants API Assistants and is powered entirely by Chat Completions, hence stateless between calls (01-overview.md:78-79). Unlike the Assistants API with hosted threads, memory management, and retrieval, Swarm runs almost entirely on the client and stores no state between calls (01-overview.md:87-87). The caller owns persistence by feeding returned `messages`, `agent`, and `context_variables` into the next `client.run()` (01-overview.md:141-141).

## 2. High-Level Architecture

```text
User code (examples/*/main.py, run.py)
  │ defines Agent(name, instructions, functions)
  ▼
Swarm client (swarm/core.py:26) ──► OpenAI client (swarm/core.py:106)
  │ get_chat_completion builds system+history, function_to_json schemas
  ▼
Chat Completions response (assistant message + tool_calls or text)
  │ handle_tool_calls dispatches via function map
  ├─► Python function → str / Result / Agent (swarm/core.py:71)
  ├─► handoff: Result.agent becomes active_agent (swarm/core.py:89)
  └─► context_variables merge (swarm/core.py:114)
  ▼
Response(messages, agent, context_variables) (swarm/types.py:24)
  │ caller appends to history / REPL loop carries forward
  ▼
REPL (swarm/repl/repl.py:60) / tests MockOpenAIClient (tests/mock_client.py:52)
```

Data-flow narrative:

1. Caller constructs `Agent` objects and invokes `Swarm().run(agent, messages, context_variables, max_turns, model_override, execute_tools, stream, debug)` (01-overview.md:130-139, swarm/core.py:231).
2. `get_chat_completion` resolves the active agent's `instructions` (string or callable with `context_variables`), prepends it as the `system` message, converts `agent.functions` via `function_to_json`, strips `context_variables` from tool schemas, and calls `client.chat.completions.create` (swarm/core.py:41, swarm/core.py:50, swarm/core.py:58).
3. The loop appends the assistant message stamped with `sender=active_agent.name`, then either returns (no tool calls, `execute_tools=False`, or `max_turns` reached) or executes `handle_tool_calls`: name lookup, JSON argument parsing, `context_variables` injection when declared, function invocation, and normalization via `handle_function_result` (swarm/core.py:259, swarm/core.py:96, swarm/core.py:114, swarm/core.py:71).
4. Tool results are appended as `role: tool` messages; `result.context_variables` are merged and `result.agent` (or returned `Agent`) becomes the new active agent without altering history except for the `system` prompt on the next turn (01-overview.md:175-175, swarm/core.py:114).
5. Streaming repeats the same loop through `run_and_stream`, stitching deltas with `merge_chunk`/`merge_fields` and yielding `{"delim": "start"}`, deltas, `{"delim": "end"}`, and finally `{"response": Response(...)}` (swarm/core.py:139, swarm/core.py:156, swarm/util.py:13).
6. `run()` returns only new messages (`history[init_len:]`), the last agent, and updated variables; the REPL or caller extends its own `messages` list and retains the agent for the next turn (swarm/core.py:288, swarm/repl/repl.py:60).

Persistent state lives nowhere in the library. `run()` deep-copies inputs, holds a transient `history` list, and returns; the caller, REPL, or eval harness owns `messages` and `context_variables` (01-overview.md:118-119, swarm/core.py:252). The only on-disk traces are incidental: `logs/session_*.json` single-line user/assistant pairs sharing a `task_id` (05-logs.md:13-18) and `tests/test_runs/test_20240402-113647.json:1` (04-tests.md:65-68). The `personal_shopper` demo adds an external Sqlite3 `application.db` with `Users`, `PurchaseHistory`, `Products` (03-examples.md:366-370); the `support_bot` demo adds an external Qdrant `help_center` collection (03-examples.md:440-440).

## 3. Agents and Handoffs — The Core Abstraction

Representation: `Agent`, `Response`, and `Result` are Pydantic `BaseModel` subclasses in `swarm/types.py` (swarm/types.py:15, 02-swarm.md:11-11). `AgentFunction = Callable[[], Union[str, "Agent", dict]]` aliases the allowed function shape (swarm/types.py:12).

Named kinds and types:

- `Agent` (swarm/types.py:15) — fields `name: str = "Agent"` (swarm/types.py:16), `model: str = "gpt-4o"` (swarm/types.py:17), `instructions: Union[str, Callable] = "You are a helpful agent."` (swarm/types.py:18), `functions: List[AgentFunction] = []` (swarm/types.py:19), `tool_choice: str = None` (swarm/types.py:20), `parallel_tool_calls: bool = True` (swarm/types.py:21). `name` is stamped as `sender` on assistant messages; `model` is the fallback when `model_override` is absent; `instructions` is resolved per turn with `context_variables`; `functions` are exposed via `function_to_json`; `tool_choice` and `parallel_tool_calls` pass into `create_params` (02-swarm.md:40-47).
- `Result` (swarm/types.py:30) — `value: str = ""`, `agent: Optional[Agent] = None`, `context_variables: dict = {}`; the three return channels for an agent function (02-swarm.md:60-67).
- `Response` (swarm/types.py:24) — `messages: List = []`, `agent: Optional[Agent] = None`, `context_variables: dict = {}`; new messages carry a `sender` field indicating origin (01-overview.md:112-116).
- Handoff — not a separate class. Any function returning an `Agent` is converted to `Result(value=json.dumps({"assistant": agent.name}), agent=agent)` (swarm/core.py:71). Example transfer functions: `transfer_to_spanish_agent` (03-examples.md:26-55), `transfer_to_flight_modification` / `transfer_to_flight_cancel` / `transfer_to_flight_change` / `transfer_to_lost_baggage` / `transfer_to_triage` (03-examples.md:139-226), `transfer_to_sales` / `transfer_to_refunds` / `transfer_back_to_triage` (03-examples.md:260-306), `transfer_to_help_center` (03-examples.md:456-456).
- Context-variable function — any function declaring a `context_variables` parameter receives the run's dict by injection keyed on `__CTX_VARS_NAME__ = "context_variables"` (swarm/core.py:23, swarm/core.py:114). Instructions callables follow the same convention (01-overview.md:141-157, swarm/core.py:41).

Key queries: there is no query language. Routing is performed by the model selecting a tool name, resolved through `function_map = {f.__name__: f for f in functions}` (swarm/core.py:96), with unknown names producing `{"role": "tool", "content": f"Error: Tool {name} not found."}` and continuing (swarm/core.py:103). Verbatim dispatch core:

```python
args = json.loads(tool_call.function.arguments)
```

with the surrounding behavior `args[__CTX_VARS_NAME__] = context_variables` when `__CTX_VARS_NAME__ in func.__code__.co_varnames`, then `raw_result = function_map[name](**args)` normalized via `handle_function_result` (swarm/core.py:114).

## 4. LLM / External Service Integration

Provider: OpenAI only. `Swarm.__init__(self, client=None)` defaults to `OpenAI()` when `client=None` (swarm/core.py:26, 02-swarm.md:5-5). Default agent model is `"gpt-4o"` (swarm/types.py:17); eval helper `evaluate_with_llm_bool` uses `instructor.from_openai(OpenAI())` with `model="gpt-4o"` (03-examples.md:308-326). Retrieval demos use `text-embedding-3-large` for Qdrant queries and ingestion (03-examples.md:440-440, 03-examples.md:458-458).

Required calls: one `client.chat.completions.create(**create_params)` per turn with `model`, `messages`, `tools or None`, `tool_choice`, `stream`, and conditional `parallel_tool_calls` (swarm/core.py:58). `create_params` construction strips `context_variables` from each tool's `parameters.properties` and `required` so the model never sees it (swarm/core.py:50). Streaming passes `stream=True` through the same path (swarm/core.py:156).

Optional calls: `client.embeddings.create(input=query, model=EMBEDDING_MODEL)` in `support_bot` `query_qdrant` and `prep_data.py` ingestion (03-examples.md:440-440, 03-examples.md:458-458); `qdrant.search(collection_name, query_vector=(vector_name, embedded_query), limit=top_k)` with `top_k=5`, collection `help_center`, vector name `article` (03-examples.md:440-440). Demo tools are otherwise local mocks returning fixed strings (`"Flight was successfully changed!"`, `"Refund initiated"`, `"Baggage was found!"`, `"Case resolved. No further questions."`) (03-examples.md:228-228) or Sqlite3 selects/inserts (03-examples.md:389-389).

| Env var / config | Required? | Purpose | Source |
|---|---|---|---|
| `OPENAI_API_KEY` (standard OpenAI client default; not named in wiki chunks) | Required for any real `run()` | Authenticate `OpenAI()` wrapped by `Swarm()` | swarm/core.py:26 via `Swarm()` instantiating `OpenAI` client (01-overview.md:76-82) |
| Qdrant host `localhost`, ports `6335:6335`, image `qdrant/qdrant:v1.3.0` | Required only for `support_bot` | Serve `help_center` collection | 03-examples.md:431-439 |
| Sqlite file `application.db` | Required only for `personal_shopper` | `Users` / `PurchaseHistory` / `Products` storage | 03-examples.md:366-370 |
| `stream`, `debug`, `model_override`, `max_turns`, `execute_tools` | Optional per-call | Override model, bound turns, suppress tool execution, enable streaming/debug | 01-overview.md:96-106, swarm/core.py:231 |

No other LLM provider, vector store, or API is integrated in the core package. Tests avoid the network entirely with `MockOpenAIClient` stubbing `chat.completions.create` (tests/mock_client.py:52, 04-tests.md:5-11).

## 5. Run Loop — The Main Pipeline

Primary workflow is `Swarm.run()` with `Swarm.run_and_stream()` as the streaming variant, supported by `get_chat_completion`, `handle_function_result`, `handle_tool_calls`, and `run_demo_loop`.

1. `Swarm.__init__(self, client=None)` (swarm/core.py:26) — stores `self.client`, defaulting to `OpenAI()`. Sets up the thin wrapper; no state is retained beyond the client handle (02-swarm.md:5-5, 01-overview.md:76-82).
2. `Swarm.get_chat_completion(self, agent, history, context_variables, model_override, stream, debug) -> ChatCompletionMessage` (swarm/core.py:32) — wraps `context_variables` in `defaultdict(str, ...)`, resolves `agent.instructions(context_variables)` if callable else the string, prepends `{"role": "system", "content": instructions}` to `history`, builds `tools = [function_to_json(f) for f in agent.functions]`, removes `context_variables` from schemas, and calls `self.client.chat.completions.create(**create_params)` (swarm/core.py:41, swarm/core.py:47, swarm/core.py:50, swarm/core.py:58).
3. `Swarm.handle_function_result(self, result, debug) -> Result` (swarm/core.py:71) — structural match: `Result` passes through; `Agent` becomes handoff `Result(value=json.dumps({"assistant": agent.name}), agent=agent)`; other values coerce with `str()` or raise `TypeError` after `debug_print` (swarm/core.py:71).
4. `Swarm.handle_tool_calls(self, tool_calls, functions, context_variables, debug) -> Response` (swarm/core.py:89) — builds the name map, iterates calls, emits not-found tool messages, otherwise parses args, injects context variables when declared, invokes the function, normalizes the result, appends `{"role": "tool", "tool_call_id": ..., "tool_name": name, "content": result.value}`, merges `result.context_variables`, and records the last handoff agent (swarm/core.py:96, swarm/core.py:103, swarm/core.py:114).
5. `Swarm.run(self, agent, messages, context_variables, model_override, stream, debug, max_turns, execute_tools) -> Response` (swarm/core.py:231) — delegates to `run_and_stream` when `stream` is true (swarm/core.py:242); deep-copies inputs to `history`, loops `while len(history) - init_len < max_turns and active_agent` (swarm/core.py:252, swarm/core.py:257), per turn calls `get_chat_completion`, stamps `message.sender`, appends the JSON-decoded message, breaks on no tool calls or `not execute_tools`, else extends history with `handle_tool_calls` output and follows handoffs (swarm/core.py:259); returns `Response(messages=history[init_len:], agent=active_agent, context_variables=...)` (swarm/core.py:288).
6. `Swarm.run_and_stream(self, agent, messages, context_variables, model_override, debug, max_turns, execute_tools)` (swarm/core.py:139) — same loop with `stream=True`; seeds `content=""` and `tool_calls` defaultdict, yields start/delta/end chunks while merging with `merge_chunk`, normalizes `tool_calls` dict to list or `None`, breaks on the same conditions after converting calls to `Function`/`ChatCompletionMessageToolCall` objects, and finally yields `{"response": Response(...)}` (swarm/core.py:156, swarm/core.py:139).
7. `run_demo_loop(starting_agent, context_variables, stream, debug) -> None` (swarm/repl/repl.py:60) — interactive `User:` prompt loop: appends user input, calls `client.run(...)`, prints via `pretty_print_messages` or `process_and_print_streaming_response`, extends `messages`, and carries `agent = response.agent` forward (swarm/repl/repl.py:60).
8. Helpers: `function_to_json(func) -> dict` (swarm/util.py:31) introspects signatures and maps types; `merge_fields(target, source)` and `merge_chunk(final_response, delta)` (swarm/util.py:13) stitch streams; `debug_print(debug, *args)` (swarm/util.py:5) gates timestamped output; `pretty_print_messages(messages)` (swarm/repl/repl.py:37) and `process_and_print_streaming_response(response)` (swarm/repl/repl.py:6) render turns.

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `swarm/core.py` | ~290 | `Swarm` client, `get_chat_completion`, `handle_function_result`, `handle_tool_calls`, `run`, `run_and_stream` loop |
| `swarm/types.py` | ~35 | Pydantic `Agent`, `Response`, `Result`, `AgentFunction` alias |
| `swarm/util.py` | ~60 | `function_to_json` schema generation, `merge_fields`/`merge_chunk`, `debug_print` |
| `swarm/__init__.py` | 1-3 | Public exports `Swarm`, `Agent`, `Response` |
| `swarm/repl/repl.py` | ~80 | `run_demo_loop`, `pretty_print_messages`, `process_and_print_streaming_response` |
| `swarm/repl/__init__.py` | 1 | Re-exports `run_demo_loop` |
| `examples/basic/agent_handoff.py` | ~30 | Two-agent English-to-Spanish handoff minimal demo |
| `examples/basic/function_calling.py` | ~25 | Single-agent `get_weather` function-call demo |
| `examples/airline/configs/agents.py` | ~95 | Triage / flight-modification / cancel / change / lost-baggage roster |
| `examples/airline/configs/tools.py` | ~30 | Mock airline tools with fixed-string returns |
| `examples/airline/evals/function_evals.py` | ~45 | `run_function_evals(agent, test_cases, n, eval_path)` harness |
| `examples/triage_agent/agents.py` | ~50 | Triage / sales / refunds agents with backlinks |
| `examples/weather_agent/agents.py` | ~25 | `get_weather` / `send_email` single-agent definition |
| `examples/personal_shopper/database.py` | ~190 | Sqlite schema, seed data, `get_connection` / `add_*` helpers |
| `examples/personal_shopper/main.py` | ~135 | `refund_item` / `order_item` / `notify_customer` plus agent wiring |
| `examples/support_bot/main.py` | ~100 | UI / help-center agents, Qdrant `query_docs`, ticket/email tools |
| `examples/support_bot/prep_data.py` | ~85 | Embed articles with `text-embedding-3-large`, upsert to Qdrant |
| `tests/test_core.py` | ~130 | Run-loop, tool-call, `execute_tools=False`, handoff tests |
| `tests/mock_client.py` | ~80 | `create_mock_response`, `MockOpenAIClient` with fixed/sequential replies |
| `tests/test_util.py` | ~40 | `function_to_json` typing and `required` inference tests |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `openai` | unknown (not pinned in wiki chunks; `Swarm()` wraps `OpenAI()`) | Chat Completions `create` and embeddings `create` calls |
| `pydantic` | unknown (not pinned in wiki chunks; provides `BaseModel`) | `Agent` / `Response` / `Result` models |
| `pytest` | unknown (not pinned; tests use `@pytest.fixture`) | Run `tests/test_core.py`, `tests/test_util.py`, example `evals.py` |
| `qdrant-client` | unknown (name only in `requirements.txt`; server image `qdrant/qdrant:v1.3.0`) | `QdrantClient(host="localhost")` search in `support_bot` |
| `instructor` | unknown (used as `instructor.from_openai(OpenAI())` in triage evals) | `BoolEvalResult` LLM-graded conversation eval |
| Python | `3.10+` | Minimum interpreter (`match` statement, `X \| Y` annotations) |
| `autopep8` (pre-commit only) | `0fa37c25a2a48abfbd18cdfac91985e21bdbf249` (`# v2.1.0`), args `--in-place --aggressive` | Formatting hook in `.pre-commit-config.yaml:1-9` |

Constraint strings above are exact as recorded in the wiki pages; where the chunk lists only a name, the constraint is stated as unknown rather than inferred. `support_bot` additionally requires Docker plus `docker-compose up -d` for Qdrant (03-examples.md:431-439).

## 8. CLI / Usage Surface

Entry points: library call `Swarm().run(...)` / `Swarm().run_and_stream(...)` (swarm/core.py:231, swarm/core.py:139); interactive `run_demo_loop(starting_agent, context_variables, stream, debug)` (swarm/repl/repl.py:60); per-example `main.py` / `run.py` scripts; eval scripts `function_evals.py` and `pytest evals.py`.

| Command | Effect |
|---|---|
| `pip install git+https://github.com/openai/swarm.git` (or `git+ssh://git@github.com/openai/swarm.git`) | Install experimental package; requires Python 3.10+ (01-overview.md:14-28) |
| `python3 main.py` (`airline`, `personal_shopper`) | Seed context and start `run_demo_loop` (03-examples.md:131-137, 03-examples.md:428-428) |
| `python3 run.py` (`triage_agent`, `weather_agent`) | Start `run_demo_loop(triage_agent)` / `run_demo_loop(weather_agent, stream=True)` (03-examples.md:258-258, 03-examples.md:361-361) |
| `python3 <example_name>.py` (`examples/basic`) | Run one of five minimal demos: handoff, bare minimum, context variables, function calling, manual loop (03-examples.md:13-23) |
| `make install` (`pip3 install -r requirements.txt`) / `docker-compose up -d` / `make prep` (`python3 prep_data.py`) / `make run` (`PYTHONPATH=../.. python3 -m main`) | Install, start Qdrant `v1.3.0`, ingest help-center vectors, run `support_bot` (03-examples.md:431-439) |
| `pytest evals.py` (`triage_agent`, `weather_agent`) | Routing and tool-call assertions with `execute_tools=False` (03-examples.md:258-258, 03-examples.md:328-328) |
| `run_function_evals(agent, test_cases, n, eval_path)` | Airline function-eval harness calling `client.run(..., max_turns=1)` per case (03-examples.md:232-241) |

| Env var | Effect when set |
|---|---|
| `OPENAI_API_KEY` (OpenAI default; not named in chunks) | Authenticates wrapped `OpenAI()` for completions and embeddings |
| Qdrant `localhost:6335`, collection `help_center`, vector `article` | Selects retrieval backend for `query_docs` (`top_k=5`) |
| `application.db` CWD file | Sqlite location lazily opened by `get_connection()` |

| Config | Values |
|---|---|
| `Agent(name, model="gpt-4o", instructions="You are a helpful agent.", functions=[], tool_choice=None, parallel_tool_calls=True)` | Per-agent model, prompt, tools, tool policy (01-overview.md:121-131, swarm/types.py:15) |
| `run(agent, messages, context_variables={}, max_turns=inf, model_override=None, execute_tools=True, stream=False, debug=False)` | Per-call turn bound, model override, tool suppression, streaming, logging (01-overview.md:96-106) |
| `run_demo_loop(starting_agent, context_variables=None, stream=False, debug=False)` | REPL startup options (swarm/repl/repl.py:60) |

## 9. Extensibility Points

- New capability: add a Python function to `Agent(functions=[...])` in the example's `agents.py` or `configs/agents.py`; its `__name__`, docstring, and annotations become the tool schema via `function_to_json` in `swarm/util.py:31`. Return `str` for a tool result, `Result` for value plus handoff/variables, or `Agent` for a bare handoff (swarm/core.py:71).
- New agent / route: define an `Agent` in `examples/*/agents.py` (e.g. `examples/triage_agent/agents.py`, `examples/airline/configs/agents.py`) plus a `transfer_to_*` function returning it; append to the source agent's `functions` and add a backlink such as `transfer_back_to_triage` for return paths (03-examples.md:260-306).
- Dynamic prompts and data: use `def instructions(context_variables)` or declare `context_variables` in a tool signature; `get_chat_completion` and `handle_tool_calls` inject the run dict automatically (swarm/core.py:41, swarm/core.py:114). Extend by adding keys in the `context_variables` dict passed to `run()` or `run_demo_loop` (01-overview.md:141-157).
- Client behavior: subclass or wrap `Swarm` in `swarm/core.py:26`; override `get_chat_completion` to change message construction or model routing, or `handle_tool_calls` to change dispatch, retries, or error values. Stream handling is isolated in `run_and_stream` (swarm/core.py:139) and merge logic in `merge_chunk`/`merge_fields` (swarm/util.py:13).
- Presentation and harness: extend `pretty_print_messages` / `process_and_print_streaming_response` in `swarm/repl/repl.py:37` / `swarm/repl/repl.py:6` for output formats; extend `MockOpenAIClient` in `tests/mock_client.py:52` and `create_mock_response` in `tests/mock_client.py:16` for deterministic tests; add eval cases under `examples/airline/evals/eval_cases/` consumed by `run_function_evals` (03-examples.md:232-241).
- Retrieval backends: replace `query_qdrant` / `prep_data.py` embedding and `qdrant.search` calls in `examples/support_bot/main.py` and `database.py` helpers in `examples/personal_shopper/database.py` without touching `swarm/` core (03-examples.md:440-440, 03-examples.md:366-370).

## 10. Limitations and Gotchas

- **Experimental and superseded:** marked educational and replaced by the OpenAI Agents SDK for production; no stability or support expectation (01-overview.md:7-12).
- **Stateless client:** `run()` saves nothing and returns only new messages; resuming requires the caller to persist and re-supply `messages`, `agent`, and `context_variables`, and only the active agent's `instructions` are sent as `system` each turn (01-overview.md:118-119, 01-overview.md:141-141, 01-overview.md:175-175).
- **Single-provider lock-in:** core calls only `client.chat.completions.create` with OpenAI types (`ChatCompletionMessage`, `Function`, `ChatCompletionMessageToolCall`); other providers need a compatible shim or a `get_chat_completion` override (swarm/core.py:58, swarm/types.py:1).
- **Brittle schema inference:** `function_to_json` maps unknown annotations to `"string"` and marks only parameters without defaults as `required`; untyped helpers and `context_variables` plumbing depend on exact parameter naming and `co_varnames` inspection, and `context_variables` is silently stripped from the model-visible schema (swarm/util.py:31, swarm/core.py:50, swarm/core.py:114). Tests codify the untyped-to-string behavior (tests/test_util.py:269).
- **Minimal error handling:** unknown tool names append an `Error: Tool {name} not found.` message and continue; non-string results attempt `str()` and raise `TypeError` on failure; `max_turns=inf` by default permits long loops bounded only by `len(history) - init_len < max_turns` (swarm/core.py:103, swarm/core.py:71, swarm/core.py:257).
- **Truncated and mock-heavy examples:** the Functions code example in the overview chunk is cut off at `greeting = "Hola" i` (01-overview.md:173-173); airline mock tools return fixed strings rather than performing actions (03-examples.md:228-228); large eval-result JSON, session traces, and article bodies are truncated in the source chunks (03-examples.md:460-466).
- **Heavyweight optional demos:** `support_bot` requires Docker, Qdrant `v1.3.0`, `make prep` ingestion with `text-embedding-3-large`, and `PYTHONPATH=../..` execution; `personal_shopper` requires Sqlite initialization and exact `user_id`/`item_id`/`product_id` collection before tools succeed (03-examples.md:431-439, 03-examples.md:391-426).

## 11. How It Compares to Alternatives

- OpenAI Assistants API: hosted threads, memory management, and retrieval versus Swarm's client-run, stateless Chat Completions loop with caller-owned history (01-overview.md:87-87). Choice is managed service against explicit local control.
- OpenAI Agents SDK: the designated production successor to Swarm for the same agent/handoff pattern (01-overview.md:10-12). Choice is continued prototyping on Swarm against supported production use on the SDK.
- LangChain / LlamaIndex: full frameworks with chains, graphs, memory, loaders, and multi-provider abstractions versus Swarm's ~300-line client plus Pydantic types and two primitives. Choice is breadth and integrations against minimal, testable orchestration.
- Microsoft AutoGen / CrewAI: role- and conversation-centric multi-agent runtimes with built-in planning, roles, and evaluation scaffolding versus Swarm's model-selected function dispatch and hand-rolled `function_evals.py` / `pytest` evals (03-examples.md:232-241, 03-examples.md:308-326). Choice is opinionated collaboration machinery against a small inspectable loop.

Positioning: Swarm is the minimal reference for Chat Completions-native agent handoffs — suitable for learning the loop, mocking it deterministically, and composing small triage topologies — while production, persistence, multi-provider, or retrieval-heavy work belongs on the Agents SDK or a fuller agent framework.

## Appendix: Selected Code Snippets

1. Public exports (`swarm/__init__.py:1`):

```python
from .core import Swarm
from .types import Agent, Response

__all__ = ["Swarm", "Agent", "Response"]
```

2. Agent model (`swarm/types.py:15`):

```python
class Agent(BaseModel):
    name: str = "Agent"
    model: str = "gpt-4o"
    instructions: Union[str, Callable[[], str]] = "You are a helpful agent."
    functions: List[AgentFunction] = []
    tool_choice: str = None
    parallel_tool_calls: bool = True
```

3. Function-result normalization (`swarm/core.py:71`):

```python
match result:
    case Result() as result:
        return result
    case Agent() as agent:
        return Result(
            value=json.dumps({"assistant": agent.name}),
            agent=agent,
        )
    case _:
        try:
            return Result(value=str(result))
        except Exception as e:
            error_message = f"Failed to cast response to string: {result}. Make sure agent functions return a string or Result object. Error: {str(e)}"
            debug_print(debug, error_message)
            raise TypeError(error_message)
```

4. Demo loop carry-forward (`swarm/repl/repl.py:60`):

```python
def run_demo_loop(
    starting_agent, context_variables=None, stream=False, debug=False
) -> None:
    client = Swarm()
    print("Starting Swarm CLI 🐝")
    messages = []
    agent = starting_agent
    while True:
        user_input = input("\033[90mUser\033[0m: ")
        messages.append({"role": "user", "content": user_input})
        response = client.run(
            agent=agent,
            messages=messages,
            context_variables=context_variables or {},
            stream=stream,
            debug=debug,
        )
        if stream:
            response = process_and_print_streaming_response(response)
        else:
            pretty_print_messages(response.messages)
        messages.extend(response.messages)
        agent = response.agent
```
