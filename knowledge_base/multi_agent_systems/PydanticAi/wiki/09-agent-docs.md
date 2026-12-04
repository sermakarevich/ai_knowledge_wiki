[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# agent_docs
**In one sentence:** `agent_docs/` is the agent-facing coding-guidelines corpus that tells contributors (human or AI) when and how to apply API-design, style, concurrency, documentation, and `pydantic-ai-slim` ownership rules.
## Key points
- `agent_docs/api-design.md` defines public-API compatibility policy: previously valid user code needing modification is a compatibility impact requiring a `compatibility impact` label, release note, `[!WARNING]` section, and API-check waiver (`agent_docs/api-design.md:19-28`).
- `agent_docs/api-design.md` restricts the public surface to non-underscore symbols exported via `__all__` and top-level `pydantic_ai` re-exports, with `_: KW_ONLY` markers and deprecated aliases for safe evolution (`agent_docs/api-design.md:31-39`).
- `agent_docs/code-simplification.md` mandates Python-idiom simplifications (list/dict comprehensions, `any()`, `x or default`, `@cached_property`, module-level `TypeAdapter` constants) and removal of single-use variables and redundant `None` checks (`agent_docs/code-simplification.md:10-22`).
- `agent_docs/concurrency.md` requires every task/scope/lock/stream/span/connection to name the scope guaranteeing teardown, preferring task groups and `_utils.gather` / `_utils.cancel_and_drain` over loose `asyncio.gather` (`agent_docs/concurrency.md:9-18`).
- `agent_docs/concurrency.md` distinguishes edge-triggered `asyncio` cancellation from level-triggered `anyio` scopes, requiring shielded cleanup, single-owner deadlines, same-task LIFO `CancelScope` use, and loop-affine sync entry points (`agent_docs/concurrency.md:21-35`).
- `agent_docs/documentation.md` requires reader-value writing (minimal inference, preserved alternatives/boundaries, one term per concept) with a canonical home per fact, stable `{#custom-id}` anchors, and `docs/navigation.yml` registration (`agent_docs/documentation.md:8-27`).
- `agent_docs/pydantic-ai-slim.md` assigns ownership (`Agent`, `_agent_graph.py`, `tool_manager.py`/`tools.py`/`toolsets/`, `output.py`/`_output.py`, `messages.py`, `models/`, `providers/`, `profiles/`, `capabilities/`, `durable_exec/`, `ui/`) and internal run-event-stream plus `RunCancellation` controller semantics (`agent_docs/pydantic-ai-slim.md:6-52`).
- `agent_docs/index.md` was truncated in the source chunk (4542 further characters not provided), so only its Code Style / Type System / Error Handling / Naming head is covered here (`agent_docs/index.md:1-90`).
---
## API design & interfaces (`agent_docs/api-design.md`)
> Rules for designing public APIs, managing visibility, backward compatibility, and API patterns (`agent_docs/api-design.md:1-3`).

**When to check:** `When designing or modifying public APIs, parameters, or class interfaces` (`agent_docs/api-design.md:5`).

| Compatibility rule | Requirement |
|---|---|
| Valid-code breakage | `Treat previously valid user code that now needs modification as a compatibility impact` (`agent_docs/api-design.md:19`) |
| Preservation | `Preserve compatibility unless the bridge retains incorrect behavior, creates a permanent legacy-only API, or makes the contract contradictory` (`agent_docs/api-design.md:20`) |
| No bridge | `identify the exact exception in docs/version-policy.md` (`agent_docs/api-design.md:21`) |
| No exception | `deprecate the old behavior before removal or wait for a major release` (`agent_docs/api-design.md:22`) |
| Public by default | `Treat non-underscore symbols on public modules and classes as public by default. A missing docstring alone does not make a symbol internal` (`agent_docs/api-design.md:23`) |
| Unions | `Treat additions to released public unions as compatibility-relevant changes` and `Do not add semantically false fields only to preserve a union's previous structural shape` (`agent_docs/api-design.md:24-25`) |
| Process | `add the compatibility impact label and a release note`, `Add a [!WARNING] PR section that names affected code, the policy exception, and the migration`, `Add an exact API-check waiver when the deterministic compatibility gate reports the permitted change` (`agent_docs/api-design.md:26-28`) |

Verbatim idiom rules:
- `Prefix implementation details with underscore (_) and exclude from __all__` (`agent_docs/api-design.md:31`).
- `Export commonly-used types and classes from top-level pydantic_ai package` (`agent_docs/api-design.md:33`).
- `Use _: KW_ONLY marker before optional fields in dataclasses/Pydantic models` (`agent_docs/api-design.md:35`).
- `Keep old names as deprecated aliases when renaming public API elements` (`agent_docs/api-design.md:39`).
- `Return new collections from transform functions instead of mutating inputs` with exceptions for `performance-critical paths` or functions named `update_*`/`*_inplace` (`agent_docs/api-design.md:41`).
- `Don't access or modify private attributes (_prefixed)` — `use public APIs, properties, or constructor parameters` (`agent_docs/api-design.md:43`).
- `Promote settings to base classes (ModelSettings, embedding settings) when 2-3+ providers support them; maintain backward compatibility with automatic mapping from new common fields to legacy provider-prefixed fields` (`agent_docs/api-design.md:45`).
- `Never change a shared default, public signature, or abstraction to accommodate one new feature` (`agent_docs/api-design.md:46`).
- ``Keep `NativeToolReturnPart.content` flat and non-redundant`` (`agent_docs/api-design.md:48`).
- `Use 'provider:model' format (e.g., 'openai:gpt-4', 'anthropic:claude-3') and infer_model() for instantiation` (`agent_docs/api-design.md:50`).

## Code simplification & idioms (`agent_docs/code-simplification.md`)
> `Rules for simplifying code using Python idioms, comprehensions, operators, and eliminating unnecessary complexity` (`agent_docs/code-simplification.md:3`).

**When to check:** `When refactoring code for clarity or looking to simplify complex patterns` (`agent_docs/code-simplification.md:5`).

| Idiom | Verbatim rule |
|---|---|
| Lists | `Use list comprehensions instead of for-loop-with-append patterns` (`agent_docs/code-simplification.md:10`) |
| Calls | `Omit parameters that match default values in function/constructor calls` (`agent_docs/code-simplification.md:11`) |
| Variables | `Eliminate single-use intermediate variables — reassign or return directly instead of creating _filtered, _copy, etc.` (`agent_docs/code-simplification.md:12`) |
| Branching | `Flatten nested if statements with no intervening code into if condition1 and condition2:` (`agent_docs/code-simplification.md:13`) |
| isinstance | `Use tuple syntax for isinstance() checks, not \| union — tuples are faster at runtime` (`agent_docs/code-simplification.md:14`) |
| Dicts | `Use dict comprehensions instead of empty dict + loop` (`agent_docs/code-simplification.md:16`) |
| TypeAdapter | `Define TypeAdapter instances at module level as constants` (`agent_docs/code-simplification.md:17`) |
| any() | `Use any() instead of for-loops with boolean flags` (`agent_docs/code-simplification.md:18`) |
| cached_property | `Use @cached_property for expensive computed attributes` (`agent_docs/code-simplification.md:19`) |
| Fallback | `Use x or default for fallback values instead of verbose if-else blocks`, avoiding it when falsy `0, '', [], None` are valid (`agent_docs/code-simplification.md:20`) |
| None checks | `Remove redundant null/None checks for guaranteed-present values` (`agent_docs/code-simplification.md:21`) |

## Async & concurrency (`agent_docs/concurrency.md`)
> `Rules for asyncio/anyio code, most of them paid for by a real bug in this repo` (`agent_docs/concurrency.md:3`).

**When to check:** `Whenever you write or review code that spawns a task, opens a task group or cancel scope, creates a lock/event/stream, writes an async context manager or async generator, crosses a thread or event-loop boundary, or tests any of those` (`agent_docs/concurrency.md:5`).

- Scope-teardown premise: `Before adding any of this, name the scope that guarantees teardown for every task, scope, lock, stream, span, and connection you create. "The garbage collector" or "the caller remembers" is a bug, not a design` (`agent_docs/concurrency.md:9`).
- Evidence standard: `Most rules name the symbol, file, or test that proves them; a rule with no anchor is judgment, not evidence` (`agent_docs/concurrency.md:7`).

### Ownership
- `Iteration owns no teardown. async for ... break doesn't close an async iterator`, with `RealtimeSession._start_pump` lazy and `__aexit__` draining it (`realtime/_session.py`) (`agent_docs/concurrency.md:15`).
- `Prefer a task group` over loose tasks; avoid `asyncio.gather(..., return_exceptions=False)` when one failure should stop the batch; use `_utils.gather`, which cancels and drains; `return_exceptions=True` is fine for cleanup-only drain (`_utils.cancel_and_drain`) (`agent_docs/concurrency.md:16`).
- `Use asyncio.create_task only for a task that must outlive the frame starting it`, storing handles on `SyncStreamBridge._pump_tasks` / `RealtimeSession._background_tasks` and cancelling *and awaiting* via `_utils.cancel_and_drain`, with `name=` per tool in `_tool_execution.py` (`agent_docs/concurrency.md:17`).

### Cancellation: level vs. edge
- `asyncio is edge-triggered` vs. cancelled `anyio` scope is `level-triggered`; shield cleanup under outer `anyio` cancel with `_utils.cancel_and_drain` (`agent_docs/concurrency.md:21-23`).
- Single-edge bookkeeping: `RunCancellation.resolve()` consumes only controller-issued cancels via `Task.uncancel()`, while `_utils.raise_if_cancelling()` re-asserts swallowed cancels (`_cancel.py`, `run.py`); under Trio `RunCancellation.bind()` never binds (`agent_docs/concurrency.md:24`).
- One owner per deadline: `FunctionToolset.call_tool takes the per-tool timeout when set, else its toolset/agent fallback, and enforces exactly one scope`; `ToolManager adds no timeout` (`agent_docs/concurrency.md:25`).
- `A deadline can't interrupt blocking sync work: anyio.to_thread.run_sync shields its wait`; `_utils.abandon_threads_on_cancel()` lets the wait time out while the worker runs on (`toolsets/function.py`, `capabilities/hooks.py`) (`agent_docs/concurrency.md:26`).
- `Enter and exit an anyio.CancelScope in the same task, in strict LIFO order` (`agent_docs/concurrency.md:27`).
- `Unwrap only an accidental single-child BaseExceptionGroup before a public API; preserve a genuine multi-failure group (_utils.gather)` (`agent_docs/concurrency.md:28`).
- Partial streamed parts need valid replay form; Anthropic `ThinkingPart(signature='')` mapper requires truthy signature, proved by `test_anthropic_model_empty_thinking_signature_sent_as_text` (`agent_docs/concurrency.md:29`).

### Threads, loops, locks, testing
- Sync entry-point work stays on caller loop: `BlockingPortal` (#6199) reverted (#6454); `SyncStreamBridge` keeps owner/pump tasks on caller loop; nested `run_sync()`/`run_stream_sync()` rejected via `_utils.check_no_nested_sync_run()` (`agent_docs/concurrency.md:33`).
- Defer shared-object entry locks with `_enter_lock` `cached_property` pattern (`agent/__init__.py`, `providers/__init__.py`, `mcp.py`, `models/fallback.py`) (`agent_docs/concurrency.md:34`).
- Sync `def` callbacks dispatch off-thread via `_utils.run_in_executor`, copying context in and discarding writes; make callback `async` if it needs `ContextVar`s; covers `def` tools, output functions/validators, `system_prompt`/`instructions` functions, hooks, history processors (`docs/tools-advanced.md`, `docs/hooks.md`; `test_sync_before_run_hook_contextvar_does_not_propagate`) (`agent_docs/concurrency.md:35`).
- Inline-awaited exceptions: `Tool.prepare`, `PreparedToolset.prepare_func`, `FallbackModel` handlers, model-id resolvers await inline via `_utils.await_maybe`; `_utils.disable_threads()` (Temporal, emscripten) puts every callback in that lane (`agent_docs/concurrency.md:36`).
- Locks: no `await` in critical section means no lock needed on same loop; `async with` on shared object is not safe — guard entry with `_enter_lock` plus `_entered_count` / `_running_count`, or per-task instances (`agent_docs/concurrency.md:40-41`).
- Tests must `Assert the concurrency fact itself, not the output it produces`, `Exercise the public syntax — async with, async for ... break`, order steps with `Event`s and module-level `READINESS_WAIT_TIMEOUT` (not one-second sleeps; issue #5399), diff `asyncio.all_tasks()` or `gc.collect()` for leaks, and reach the real trigger (`tests/test_agent.py`, `tests/test_run_cancellation.py`, `test_early_break_cancels_pump`, `test_sync_stream_bridge_finalizes_with_unclosed_iterator`, `tests/test_sync_stream_loop_affinity.py`) (`agent_docs/concurrency.md:45-49`).

## Documentation (`agent_docs/documentation.md`)
> `Guidance for documentation, docstrings, comments, examples, and other user-facing text` (`agent_docs/documentation.md:3`).

**When to check:** `When writing or reviewing documentation, comments, docstrings, examples, or user-facing text` (`agent_docs/documentation.md:5`).

| Area | Verbatim rule |
|---|---|
| Reader value | `Minimize the inference required from the reader. Preserve every useful fact, condition, consequence, limitation, and distinction` (`agent_docs/documentation.md:9`) |
| Editing test | `Test each clause, parenthetical, comparison, contrast, and explanatory tail by removing it mentally` (`agent_docs/documentation.md:10`) |
| Voice/terms | `Prefer direct, concrete statements and observable behavior`; `Preserve useful human voice`; `Use one precise term for each concept across code, docs, comments, errors, and other user-facing text` (`agent_docs/documentation.md:11-14`) |
| Findability | `Help readers decide what to do and then do it correctly. Lead with the reader's action or decision`; `Make the recommended approach easy to find` (`agent_docs/documentation.md:18-19`) |
| Currency | `Lead with current APIs`; `Use current frontier models in reader-facing examples` (`agent_docs/documentation.md:20-26`) |
| Canonical home | `Give each maintained fact one canonical home and link to it elsewhere` (`agent_docs/documentation.md:23`) |
| Anchors/nav | `add {#custom-id} to its heading and link to that ID`; `Register new published pages in docs/navigation.yml` (`agent_docs/documentation.md:24-27`) |
| Harness links | `Link to the Pydantic AI Harness page under docs/harness/ when one exists. Link to the source under src/pydantic_ai_harness/ only when no page covers the capability` (`agent_docs/documentation.md:28`) |
| Docstrings | `State behavior, important conditions, errors, side effects, defaults, precedence, and boundaries without repeating the signature or implementation`; format identifiers as `Markdown code or API reference links` (`agent_docs/documentation.md:32-34`) |
| Comments | `Explain non-obvious intent, invariants, constraints, trade-offs, or why an obvious implementation is wrong. Do not narrate behavior that is clear from the code`; mark cleanup with `TODO:` plus tracking issue; link issues/PRs with full URLs and name symbols not line numbers (`agent_docs/documentation.md:38-42`) |

## Coding guidelines (`agent_docs/index.md`) — truncated
`<!-- braindump: rules extracted from PR review patterns -->` with `# Coding Guidelines` and `## Code Style` (`agent_docs/index.md:1-5`).

Covered head only (source chunk notes `... (truncated, 4542 more characters)` at `agent_docs/index.md:90`, so the tail past `Use UPPER_CASE for module constants` is not summarized):
- `Keep PRs focused on their stated purpose` (`agent_docs/index.md:8`).
- `Wrap code identifiers in backticks in user-facing messages (errors, warnings, logs)` (`agent_docs/index.md:9`).
- `Centralize validation at one layer` (`agent_docs/index.md:10`).
- `Extract duplicated logic into shared helpers after 2+ occurrences` (`agent_docs/index.md:11`).
- `Remove commented-out code, unused definitions, and superseded implementations` (`agent_docs/index.md:12`).
- Type-system head: `Use isinstance() for type checking, not hasattr(), getattr(), type(obj).__name__`; no `getattr()`/`setattr()` with non-literal names on statically-known types; `Use Literal types instead of plain str`; type aliases for `3+ union branches` or `2+` uses; `if TYPE_CHECKING:` for optional deps (`agent_docs/index.md:34-41`).
- Error-handling head: `Raise ModelRetry for recoverable tool errors`; `Use assert for invariants`; `Use !r format specifier for identifiers in error messages (e.g., f'Tool {name!r}')`; config-conflict precedence (fail fast / graceful fallback / warn) (`agent_docs/index.md:55-67`).
- Naming head: `Drop redundant prefixes when context is clear — prefer ToolConfig.description over ToolConfig.tool_description`; `Rename methods/functions when their behavior changes`; `Use specific parameter/variable names`; `Avoid redundant type suffixes (Value, Type, Class, _dict, _list, _str)` (`agent_docs/index.md:75-81`).

## Pydantic AI Slim architecture (`agent_docs/pydantic-ai-slim.md`)
`Use this guide for non-trivial changes to pydantic-ai-slim: public APIs, provider behavior, models/profiles, capabilities, toolsets, tools/output, message history, streaming, UI adapters, or durable execution` (`agent_docs/pydantic-ai-slim.md:3`).

| Owner | Responsibility |
|---|---|
| `Agent` | `owns user-facing construction and run APIs. Agent.iter() is the graph-run facade: _prepare_run() resolves per-run inputs into a private _PreparedAgentRun, whose open() method owns resource entry, capability lifecycle, recovery, and cleanup` (`agent_docs/pydantic-ai-slim.md:6`) |
| `_agent_graph.py` | `owns loop orchestration: prompt assembly, model requests, tool/output processing, retries, usage checks, and finalization` (`agent_docs/pydantic-ai-slim.md:7`) |
| `tool_manager.py`, `tools.py`, `toolsets/` | `own tool discovery, validation, execution, retries, approval/deferral, wrapper composition, and stable tool identity` (`agent_docs/pydantic-ai-slim.md:8`) |
| `output.py` / `_output.py` | `output.py is the public output API; _output.py owns internal output schemas, processors, output tools, and output validation/processing` (`agent_docs/pydantic-ai-slim.md:9`) |
| `messages.py` | `owns the normalized protocol` for provider/UI/durable round-trips (`agent_docs/pydantic-ai-slim.md:10`) |
| `models/` | `maps normalized requests/responses to provider wire formats` (`agent_docs/pydantic-ai-slim.md:11`) |
| `providers/` | `owns authentication, clients, base URLs, HTTP lifecycle, and provider-level model/profile inference` (`agent_docs/pydantic-ai-slim.md:12`) |
| `profiles/` | `owns model-family facts: structured output defaults, schema quirks, native tool support, thinking support, return-schema support, prompted-output templates` (`agent_docs/pydantic-ai-slim.md:13`) |
| `capabilities/` | `owns composable cross-cutting behavior: instructions, settings, toolsets, native tools, wrapper toolsets, and run/model/tool/output/event/history hooks` (`agent_docs/pydantic-ai-slim.md:14`) |
| `durable_exec/` | `adapts agents, models, and toolsets to durable runtimes` as compatibility tests for core semantics (`agent_docs/pydantic-ai-slim.md:15`) |
| `ui/` | `adapters translate normalized messages/events for frontend protocols` preserving history/event semantics (`agent_docs/pydantic-ai-slim.md:16`) |

Design rules (verbatim):
- `Keep provider facts in providers/profiles/model adapters. Do not scatter provider-name checks through graph, tool, output, or UI code` (`agent_docs/pydantic-ai-slim.md:20`).
- `Preserve provider-specific data in structured metadata/provider-details fields. Do not overload normalized IDs, text content, or tool args` (`agent_docs/pydantic-ai-slim.md:21`).
- `Prefer general primitives over one-off flags: capabilities for cross-cutting behavior, wrapper toolsets for tool collection behavior, profiles for capability facts, and typed settings for provider API knobs` (`agent_docs/pydantic-ai-slim.md:22`).
- `Identify a tool by what it is, never by its name`, matching via `isinstance` on typed parts (`ToolSearchCallPart`, `LoadCapabilityReturnPart`) or `ToolDefinition.tool_kind` / `ToolPartKind`, except native-tool `kind` and legacy-history name checks (`agent_docs/pydantic-ai-slim.md:23`).
- `Keep local tools and provider-native tools conceptually separate` with explicit fallback/selection and tested history (`agent_docs/pydantic-ai-slim.md:24`).
- Event-stream internals: `GraphAgentState.event_stream_buffer` shared by reference as `RunContext._event_stream_buffer`, appended via `RunContext._emit_event(event)`; public `RunContext.emit` / `AgentRun.emit` emit `CustomEvent` / `CapabilityEvent` subclasses auto-registered with `AgentStreamEvent` union rebuilt and `event_registry_version()` memoization key; `dispatch='immediate'` capability events dispatch before return; Temporal `emit` raises, DBOS/Prefect buffer in-process without replay re-emit (`agent_docs/pydantic-ai-slim.md:30-34`).
- Draining: `ModelRequestNode` delegates to `AgentStream` (via `_event_stream_buffer_getter`); `CallToolsNode` wraps with `_with_event_stream_buffer` and interleaves via `_iter_completed_or_buffered` (`agent_docs/pydantic-ai-slim.md:36`).
- Cancellation: `_cancel.RunCancellation` on `GraphAgentDeps.cancellation` shared as `RunContext._cancellation`; issuance counting with `_issued` + `Task.uncancel()`, re-issue on `bind()`, `release_issued()` in `finally`, with `_utils.raise_if_cancelling()` kept separate from `RunCancellation.cancel_requested` (`agent_docs/pydantic-ai-slim.md:42-50`).
- Test shape: `Use public agent/model/toolset behavior for most tests. Prefer snapshots for message history, event streams, provider request payloads, and protocol shapes`; cassettes/integration for provider APIs; workflow tests for durable replay; update docs/examples at discovery points (`agent_docs/pydantic-ai-slim.md:54-57`).

**Covers:** `agent_docs/api-design.md`, `agent_docs/code-simplification.md`, `agent_docs/concurrency.md`, `agent_docs/documentation.md`, `agent_docs/index.md` (truncated), `agent_docs/pydantic-ai-slim.md`
