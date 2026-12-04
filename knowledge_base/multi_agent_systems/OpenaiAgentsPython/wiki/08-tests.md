[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# tests
**In one sentence:** The `tests/` tree is the SDK's unit and scenario suite that proves runner, session, model-adapter, realtime, voice, sandbox, MCP, and tracing behavior with scripted doubles and hermetic fixtures.

## Key points
- `make tests` runs a shard-safe xdist suite with up to nine workers and then runs `serial`-marked tests after workers exit, with `PYTEST_XDIST_AUTO_NUM_WORKERS` overriding the worker count (tests/README.md:18).
- The `serial` marker means exclusive execution after every xdist worker exits, reserved for shared external resources, process-wide state, or timing-sensitive lifecycle tests with demonstrated xdist interference (tests/README.md:23).
- Provider-neutral workflow tests must prefer `ScriptedModel` from `agents.testing`, Realtime tests `ScriptedRealtimeModel`, Voice tests `agents.voice.testing` utilities, and Sandbox tests `scripted_sandbox_session()`, keeping custom doubles only for wire-conversion, malformed-stream, suspension/concurrency, or cancellation boundaries (tests/README.md:15).
- `tests/conftest.py:322` disables real model clients by monkeypatching `OpenAIResponsesModel.get_response`, `OpenAIResponsesModel.stream_response`, `OpenAIChatCompletionsModel.get_response`, and `OpenAIChatCompletionsModel.stream_response` to fail unless marked `allow_call_model_methods` (tests/conftest.py:322).
- Session-scoped autouse fixtures install `SPAN_PROCESSOR_TESTING` as the trace provider, ensure `OPENAI_API_KEY=test_key` exists, clear spans per test, and reset `_default_openai_key`, `_default_openai_client`, `_use_responses_by_default`, and response transport to `"http"` (tests/conftest.py:282).
- Host-proxy variables (`ALL_PROXY`, `HTTP_PROXY`, `HTTPS_PROXY`, plus lowercase) are stripped unless `OPENAI_AGENTS_TEST_USE_PROXY` is truthy, and native-macOS-sandbox tests are skipped inside the Codex outer sandbox on darwin (tests/conftest.py:210).
- `deferred_session_writes/` proves held-batch session persistence with `ScriptedModel` agents built around `write_thing`, `write_other`, and `look_up` tools plus `always_fine` / `always_trips` / `always_crashes` guardrails and `StopAtTools(stop_at_tool_names=["finish"])` (tests/deferred_session_writes/helpers.py:363).
- `tests/fixtures/released_api_contract_policy.json:1` pins the rolling release contract via `canonical_imports`, `public_properties`, `public_typed_dicts`, `modules`, and `TypedDict` requiredness/annotation records, enforced by the `prospective-release-contract` job (tests/README.md:56).

---
## Runner policy and global fixtures
Covers `tests/README.md`, `tests/conftest.py`.

Commands and markers (tests/README.md:18):

| Command / flag | Meaning |
|---|---|
| `make tests` | xdist shard-safe suite, then `serial` files containing literal `pytest.mark.serial` |
| `make tests-review` | omits `review_optional`-marked slow integration/subprocess checks; not a substitute for final `make tests` |
| `make snapshots-fix` / `make snapshots-create` | fix/create `inline-snapshots` snapshots, then re-run `make tests` |
| `make typecheck` | mypy on `src` plus pyright on `src`+`tests` concurrently |
| `PYTEST_XDIST_AUTO_NUM_WORKERS=<n>` | override automatic xdist worker count |
| `PYRIGHT_THREADS=<n>` | override pyright's default four analysis threads |
| `uv run pytest tests/path/to/test_file.py --durations=10` | focused performance measurement |
| `make integration-tests-containers` | Docker-backed contracts; plain `make tests` must not pull images |

Global fixtures in `tests/conftest.py:281`:

```python
@pytest.fixture(scope="session", autouse=True)
def setup_span_processor():
    provider = DefaultTraceProvider()
    provider.set_processors([SPAN_PROCESSOR_TESTING])
    set_trace_provider(provider)
    yield
    provider.shutdown()
```

```python
@pytest.fixture(autouse=True)
def disable_real_model_clients(monkeypatch, request):
    if request.node.get_closest_marker("allow_call_model_methods"):
        return
    def failing_version(*args, **kwargs):
        pytest.fail("Real models should not be used in tests!")
```

Windows collection skips POSIX/sandbox-dependent files including `test_example_workflows.py`, `test_run_state.py`, and sandbox `test_workspace_jsonl_sink.py` among others (tests/conftest.py:259).

**Covers:** `tests/README.md`, `tests/conftest.py`

## Shared doubles and small helpers
Covers `tests/_fake_workspace_paths.py`, `tests/testing_processor.py`, `tests/model_test_helpers.py`, `tests/utils/simple_session.py`, `tests/mcp/helpers.py`, `tests/realtime/session_test_support.py`, `tests/fastapi/`.

`resolve_fake_workspace_path(command, *, symlinks, home_dir)` emulates the `resolve-workspace-path-*` helper, returning `FakeResolveWorkspaceResult(exit_code, stdout, stderr)` with `exit_code=0` under root/grant, `114` for read-only grant violation (`for_write == "1"` and `read_only == "1"`), and `111` for workspace escape (tests/_fake_workspace_paths.py:95).

`SpanProcessorForTests` stores finished spans/traces in memory with `_start_order: dict[tuple[str, str], int]` keyed by `(trace_id, span_id)`, exposing `get_ordered_spans(including_empty=False)`, `get_traces()`, `clear()`, `shutdown()`, `force_flush()`, plus module helpers `fetch_ordered_spans()`, `fetch_traces()`, `fetch_events()`, `fetch_span_errors(span_type)`, `assert_no_spans()`, `assert_no_traces()` and singleton `SPAN_PROCESSOR_TESTING` (tests/testing_processor.py:540).

`SimpleListSession(session_id="test", history=None)` implements `get_items(limit)`, `add_items(items)`, `pop_item()`, `clear_session()`, with `CountingSession` adding `pop_calls` and `IdStrippingSession` stripping `id` on `add_items` to mimic hosted stores (tests/utils/simple_session.py:312).

`get_response_obj(output, response_id=None, usage=None)` builds an OpenAI `Response(id=response_id or "resp-789", model="test_model", tool_choice="none")`, and `get_exact_output_stream_step(output)` builds `ModelStep.stream(events)` yielding `ResponseOutputItemDoneEvent` per item plus `ResponseCompletedEvent` (tests/model_test_helpers.py:76).

MCP test support provides `DummyStream`, `DummyStreamsContextManager`, `_TestFilterServer(tool_filter, server_name)`, and `FakeMCPServer(tools, tool_filter, server_name, require_approval)` (tests/mcp/helpers.py:14963). Realtime session support provides `_DummyModel(strict=False)`, `RecordingRealtimeModel` with `sent_messages` / `sent_audio` / `sent_tool_outputs` / `interrupts_called`, and `mock_agent` fixture returning `Mock(spec=RealtimeAgent)` (tests/realtime/session_test_support.py:32177). FastAPI support is a `POST /stream` app returning `StreamingResponse(stream_handler.stream_events(), media_type="application/x-ndjson")` with `StreamHandler(result: RunResultStreaming)` (tests/fastapi/streaming_app.py:10219).

**Covers:** `tests/_fake_workspace_paths.py`, `tests/testing_processor.py`, `tests/model_test_helpers.py`, `tests/utils/`, `tests/mcp/helpers.py`, `tests/mcp/model_compat.py`, `tests/mcp/servers/`, `tests/realtime/session_test_support.py`, `tests/fastapi/`

## Deferred session writes
Covers `tests/deferred_session_writes/`.

Helpers define (tests/deferred_session_writes/helpers.py:336):

```python
@function_tool(name_override="write_thing", needs_approval=True)
def write_thing(query: str) -> str:
    return f"wrote:{query}"
_DEFERRING_BEHAVIOR = StopAtTools(stop_at_tool_names=["finish"])
```

plus `_make_deferring_agent(tool_use_behavior)`, `_make_multi_approval_agent()`, `_make_terminal_tool_agent(*, with_guardrails, tripping, crashing, with_preamble)`, `_make_partial_filter_handoff_agent()`, `_make_two_park_agent()`, `_FailingResumeSession` (failure `"before"`/`"after"` around `add_items`), `_RecordingConversationsSession`, and assertions `_held_write(items)`, `_call_ids(items)`, `_orphaned_outputs(items)`, `_parked_pair(items)`, `_parked_and_approved(agent, session, *, streamed, resume_agent)`, `_serialized_round_trip(result, agent)` (tests/deferred_session_writes/helpers.py:402).

Sub-suites are `test_compaction.py` (compaction-deferral reads settling batch, settled-count survival, MCP approval-pair deferral, final-sweep settle, entry settle bookkeeping), `test_filters.py` (emptied-turn history authority, per-call pairing, `remove_all_tools` secrecy, `input_items`-only preservation), `test_max_turns.py`, `test_pending_write.py`, and `test_recovery.py` / `test_resume.py` (park/approve/resume round-trips parametrized over `streamed` in `[False, True]`) (tests/deferred_session_writes/test_compaction.py:657).

**Covers:** `tests/deferred_session_writes/helpers.py`, `tests/deferred_session_writes/test_compaction.py`, `tests/deferred_session_writes/test_filters.py`, `tests/deferred_session_writes/test_max_turns.py`, `tests/deferred_session_writes/test_pending_write.py`, `tests/deferred_session_writes/test_recovery.py`, `tests/deferred_session_writes/test_resume.py`

## Fixtures and release contract
Covers `tests/fixtures/`.

`released_api_contract_policy.json` declares `canonical_imports` (e.g. `agents.testing.model` `ScriptedModel` canonical for `agents.testing`), plus `public_properties`, `public_typed_dicts`, `modules`, and `canonical_imports` entries that must be added before `make update-released-api-contract VERSION=<version>` regeneration (tests/fixtures/released_api_contract_policy.json:10301).

`run_state/` holds `README.md`, `sources.json`, `generate_corpus.py`, `minimal/v1_0.json` through `v1_19.json`, `features/` per-version payloads (e.g. `v1_19_held_pending_session_write.json`, `v1_18_compaction_metadata.json`, `v1_10_unlimited_max_turns.json`), `resume/v1_13_pending_tool_approval.json`, `security/v1_13_legacy_mount_credentials.json`, and `negative/` (`future_version.json`, `malformed_current_agent.json`, `missing_version.json`) cases (tests/fixtures/run_state/sources.json:14700).

**Covers:** `tests/fixtures/released_api_contract_policy.json`, `tests/fixtures/run_state/`

## Extension, memory, MCP, model, realtime, sandbox, tracing, voice suites
Covers `tests/extensions/`, `tests/memory/`, `tests/mcp/`, `tests/models/`, `tests/model_settings/`, `tests/realtime/`, `tests/sandbox/`, `tests/tracing/`, `tests/voice/`, `tests/docs/`.

Observed groups by file listing: `extensions/memory/` (async-sqlite, dapr, encrypt, mongodb, redis, sqlalchemy session backends plus `test_memory_imports.py`), `extensions/sandbox/` (blaxel, cloudflare, daytona, e2b, modal, runloop, vercel providers plus mounts and provider-contract tests), `extensions/experimental/` (codex exec-thread/tool/payloads, hosted-multi-agent live/model), `memory/` (compaction visibility/suffix, conversations/responses-compaction sessions, session, context-wrapper, limit, persistence-sanitize, sqlalchemy-compaction), `mcp/` (caching, retries, connect/disconnect, pagination, approval, auth, tracing, v2-http, tool-filtering, server-manager, message-handler, prompt-server, runner-calls), `models/` (anthropic thinking, any-llm, chatcompletions stream/EOF, deepseek/gemini reasoning, litellm variants, retries, OpenAI chat/completions/responses converters, reasoning replay, websocket session), `realtime/` (agent, app-server debug/security, audio formats, conversions, handoffs, model settings, runner, session approvals/history/tools/guardrails/tracing, twilio, websocket size), `sandbox/` (apply-patch, bounded-read, docker/network/removal, entries, extract, manifest, mounts, pty, tar, unix-local, workspace paths/payloads/sinks), `tracing/` (import side-effects, logger, processor API key, reasoning export, setup, span ordering, traces/spans impl, env-disable), `voice/` (input, OpenAI STT/TTS/provider, pipeline/config/tracing, testing, workflow), `docs/test_translate_docs.py`, `model_settings/test_serialization.py` (tests/mcp/helpers.py:14963).

**Covers:** `tests/extensions/`, `tests/memory/`, `tests/mcp/`, `tests/models/`, `tests/model_settings/`, `tests/realtime/`, `tests/sandbox/`, `tests/tracing/`, `tests/voice/`, `tests/docs/`

## Root runner and tool scenarios
Covers `tests/test_*.py` at `tests/` root (451 source files total per chunk header, tests/README.md:6).

Root files cover agent-as-tool, hooks, guardrails, handoffs, HITL, max-turns, run-state compatibility corpus, pending-input, step execution/processing, streaming/cancellation, approvals (`test_tool_approval_call_id_reuse.py`, `test_agent_scoped_approvals.py`), schemas/tools (`test_function_schema.py`, `test_function_tool*.py`, `test_tool_*.py`), tracing/usage/logging, and release checks (`test_released_api_contract.py`, `test_release_automation.py`, `test_release_please.py`, `test_release_provenance.py`) (tests/test_run_state_compatibility_corpus.py:81856).

**Covers:** `tests/test_*.py`, `tests/testing_processor.py`, `tests/model_test_helpers.py`

## Truncation note
The chunk excerpt truncates large-file bodies with `... (truncated, N more characters)` markers; only the leading lines quoted above were verified. Truncated in-chunk views include `tests/deferred_session_writes/test_compaction.py`, `test_filters.py`, `test_max_turns.py`, `test_pending_write.py`, `test_recovery.py`, `test_resume.py`, `tests/extensions/experiemental/codex/test_codex_tool.py`, `tests/extensions/memory/*`, `tests/extensions/sandbox/*`, `tests/models/test_model_retry.py`, `test_openai_chatcompletions*.py`, `test_openai_responses.py`, most `tests/sandbox/*`, and most root `tests/test_*.py` beyond their headings; their full assertions were not verified from the chunk.
**Covers:** `tests/` (chunk `08-tests.md` headings and excerpts only)
