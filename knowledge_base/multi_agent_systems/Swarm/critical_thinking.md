> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: openai/swarm

## Claims vs. evidence
- Claim: lightweight, highly controllable, easily testable coordination.
- Evidence: strong. The runtime is a small client loop in `swarm/core.py`
- plus Pydantic `Agent`/`Response`/`Result` types and `function_to_json`.
- Mock-client tests cover round-trip, tool dispatch, `execute_tools=False`,
- and handoff with no network calls, so "testable" is earned.
- Claim: stateless and Chat Completions-native with no hidden server state.
- Evidence: strong. `client.run()` takes `messages`, returns `messages`,
- deep-copies inputs, and leaves `messages`/`agent`/`context_variables`
- to the caller; the REPL and `simple_loop_no_helpers.py` show this.
- Claim: teaches multi-agent patterns for hard-to-prompt tasks.
- Evidence: moderate. Airline, triage, shopper, and support_bot demos wire
- router-plus-specialist networks, but tools return fixed mock strings
- such as `"Refund initiated"` and `"Baggage was found!"`, proving wiring
- rather than task competence or policy compliance.
- Claim: bundled evals validate routing.
- Evidence: weak. Airline evals use `max_turns=1`, `n=5`, and check only
- the function name; triage/weather assert `tool_calls[0].function.name`
- with tools disabled; one suite grades dialogue with an LLM boolean.
- `logs/` confirms the thinness: 31 traces dominated by `sqrt(16) -> 4`,
- plus an echo record and an `"Error evaluating output"` record.
- Claim: a viable production foundation.
- Evidence: contradicted by the repo itself, which marks Swarm experimental
- and educational and redirects production use to the Agents SDK.

## Genuinely new vs. repackaged
- Genuinely economical: the framework collapses to two primitives,
- an `Agent` (instructions plus functions) and a handoff spelled as
- "return an `Agent` from a tool", normalized by `handle_function_result`
- into `Result(value=json, agent=...)`. No graph DSL, no daemon.
- Genuinely transparent: only the active agent's instructions become the
- system prompt each turn; `context_variables` are injected into Python
- callables yet stripped from model-visible schemas; messages get a
- `sender` stamp. Each convention is a few lines and easy to audit.
- Repackaged: schema generation via `inspect.signature`, the
- `get_chat_completion -> handle_tool_calls` while-loop, streaming stitch
- via `merge_chunk`, and a CLI REPL are standard function-calling sugar.
- The demos re-stage familiar router/dispatcher, function-call, SQLite,
- and Qdrant top-k retrieval patterns, not a new coordination theory.
- Durable value is pedagogical: it proves single-agent tool use becomes
- multi-agent routing with almost no extra machinery when handoff is
- just a typed function return.

## Weaknesses and blind spots
- Statelessness is the ceiling: no memory, threads, checkpoints, replay,
- retrieval, or resume beyond caller-held lists; long runs need rebuilding.
- No production hardening: no retries, timeouts, idempotency, rate limits,
- auth scoping, tool sandboxing, or validation beyond `str()` coercion.
- Unknown tools degrade to an `"Error: Tool X not found."` tool message.
- Fragile dispatch: `{f.__name__: f}` collides on duplicate names;
- `co_varnames` sniffing for `context_variables` is implicit magic;
- parallel tool calls with competing handoffs resolve as last-wins.
- Thin guardrails: `max_turns` defaults to infinity with no cost, latency,
- or token budget; policy prompts say "never share policy" with no
- enforcement mechanism behind the instruction text.
- Demo-grade observability: `debug_print`, `pretty_print_messages`, and
- single-line `{task_id, role, content}` traces, with no spans, cost,
- latency, or failure taxonomy for real diagnosis.
- Frozen baseline: upstream deprecates Swarm in favor of the Agents SDK,
- so forks and deep integrations inherit unmaintained code.

## Applicability
- Good fit: teaching routing, sketching a triage prototype in an afternoon,
- or testing whether a task splits into router plus specialists.
- Poor fit: stateful or long-horizon workflows, regulated service flows,
- or high-throughput serving needing persistence, audit, and eval rigor.
- The airline/shopper demos lack confirmation, rollback, and audit trails.
- **Relevance to my work**
  - AI/ML engineering: reuse `function_to_json` plus `execute_tools=False`
  - to unit-test intent routing by asserting tool selection without side
  - effects; copy `set_sequential_responses` for deterministic loop tests.
  - Agentic systems: borrow handoff-as-return-value and per-turn system
  - swap as a minimal router idiom, but implement on the supported Agents
  - SDK or an owned loop with budgets, structured errors, and tracing.
  - Elisity data platform: map triage shape onto request classification
  - fronting governed tools over Users/PurchaseHistory/Products-like stores;
  - keep Swarm's SQLite/Qdrant demos as reference and enforce policy, PII
  - redaction, and audit logging in the platform layer, not in prompts.

## What this changes
- It lowers the bar for owning your router: a readable loop, three models,
- and signature introspection are enough to experiment with delegation.
- It moves the design question from framework choice to decomposition
- quality: success hinges on prompt boundaries and transfer functions.
- It confirms the migration path: read Swarm, then build new work on the
- successor SDK or a purpose-built minimal loop with production guards.
- As research hygiene, it warns against demo-count without measurement:
- six demo families here rest on name-matching evals and toy traces.

## Verdict
- Swarm keeps its narrow promise — a minimal, readable handoff lesson —
- and offers nothing beyond it: no state, safety, evals, or maintenance.
- Read it in an hour, quarry the patterns, and do not take a dependency.
- For production agents including Elisity work, use the successor SDK
- or an owned hardened loop with budgets, tracing, and audited tools.
- **skip**
