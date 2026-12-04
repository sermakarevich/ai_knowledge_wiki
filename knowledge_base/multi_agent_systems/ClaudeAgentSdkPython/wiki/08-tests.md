> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tests
**In one sentence:** The `tests/` suite is the SDK's contract checker, covering the query/client lifecycle, subprocess transport, message parsing, permissions/MCP/hooks, session stores, example adapters, and packaging scripts with mocked, live-gated, and backend-parametrized tests.
## Key points
- Runs every `@pytest.mark.anyio` test under both `asyncio` and `trio` via the `anyio_backend` fixture to catch backend-specific regressions (tests/conftest.py:9).
- Verifies `query()`/`ClaudeSDKClient` stdin lifecycle, `initialize_timeout` from `CLAUDE_CODE_STREAM_CLOSE_TIMEOUT`, and `system_prompt_snapshot` plumbing with mocked `SubprocessCLITransport`/`Query` (tests/test_client.py:581, tests/test_query.py:3909).
- Guards subprocess cleanup so `close()` under cancellation still reaps the CLI child and keeps unreaped children in `_ACTIVE_CHILDREN` for the `atexit` reaper (tests/test_close_cancellation.py:801, tests/test_close_cancellation.py:844).
- Parses CLI JSON into typed messages (`UserMessage`, `AssistantMessage`, `ToolUseBlock`, `ToolResultBlock`, `ResultMessage`, `RateLimitEvent`) and preserves `<persisted-output>` spill content for caller detection (tests/test_message_parser.py:3290, tests/test_mcp_large_output.py:3236).
- Checks `can_use_tool` shadowing (`_whole_tool_allowed`, `_get_can_use_tool_shadowed_warning`, `_warn_if_can_use_tool_shadowed`) and tool/hook/MCP callback dispatch through `Query` (tests/test_option_warnings.py:3611, tests/test_tool_callbacks.py:1).
- Exercises session persistence via `InMemorySessionStore`, the 13-contract `run_session_store_conformance` harness, `TranscriptMirrorBatcher`, and `materialize_resume_session` round-trips (tests/test_session_store_conformance.py:1, tests/test_transcript_mirror.py:1).
- Tests example adapters with `fakeredis`/`moto` doubles plus live-gated Postgres/Redis/S3 suites, and validates `scripts/build_wheel.py`, `scripts/download_cli.py`, `scripts/update_cli_version.py` and `CHANGELOG.md` format (tests/test_example_redis_session_store.py:1, tests/test_download_cli.py:951, tests/test_build_wheel.py:46).
---
## Test harness and backend parametrization
Dual-backend execution is configured in one fixture (tests/conftest.py:1):

```python
@pytest.fixture(params=["asyncio", "trio"])
def anyio_backend(request: pytest.FixtureRequest) -> str:
    return request.param
```

**Covers:** `tests/conftest.py`, `tests/test_task_compat.py`, `tests/test_session_store_anyio.py`.

- `tests/conftest.py:9` defines `anyio_backend(params=["asyncio", "trio"])` so every `@pytest.mark.anyio` test runs twice.
- `tests/test_close_cancellation.py:709` and `tests/test_run_end_subprocess.py:1` explicitly rely on that fixture to reproduce asyncio/trio leaks and stdin-lifecycle races on both backends.
- `tests/test_task_compat.py:1` covers the backend-agnostic detached spawner `spawn_detached(coro())` with `handle.wait()` / `handle.done()` on each backend.
- `tests/test_session_store_anyio.py:1` exercises the `session_store` path (batcher, resume helpers, store-backed listing) under both backends via a `_RecordingStore` double with `append(key, entries)`.
- Optional-dependency modules skip at import: `asyncpg` (tests/test_example_postgres_session_store.py:1373), `redis`/`fakeredis` (tests/test_example_redis_session_store.py:1636), `boto3`/`moto` (tests/test_example_s3_session_store.py:2126).

## Client, query, streaming, and integration
String-prompt and `AsyncIterable`-prompt paths must defer stdin close until the CLI run ends (tests/test_query.py:3877):

```python
async for msg in query(prompt="What is 2+2?"):
    messages.append(msg)
```

**Covers:** `tests/test_client.py`, `tests/test_query.py`, `tests/test_streaming_client.py`, `tests/test_integration.py`, `tests/test_run_end_subprocess.py`.

- `tests/test_client.py:402` (`TestQueryFunction`) mocks `InternalClient.process_query` and asserts `AssistantMessage.content[0].text`, `call_args[1]["prompt"]`, and `call_args[1]["options"]`.
- `tests/test_client.py:581` reads `CLAUDE_CODE_STREAM_CLOSE_TIMEOUT` (`"120000"` → `120.0`, absent → `60.0`) into `Query(initialize_timeout=...)`; `tests/test_client.py:598` checks `system_prompt_snapshot` is `False`/`True` only for `custom`/`preset` forms, else `None`.
- `tests/test_client.py:619` asserts string prompts `spawn_task(wait_for_result_and_end_input)` instead of awaiting inline to avoid deadlock past ~50 buffered tool calls.
- `tests/test_query.py:3929` captures `Query.initialize()` control requests: `excludeDynamicSections`, `systemPromptSnapshot` (sent even when `False`), `skills` (list only; `None`/`"all"` omitted), `forwardSubagentText` (only when `True`).
- `tests/test_query.py:4018` (`_make_mock_transport`, `_MCP_CONTROL_REQUESTS`, `_ASSISTANT_AND_RESULT`) simulates MCP `initialize`/`tools/list` handshakes before assistant/result frames.
- `tests/test_integration.py:2681` drives mocked end-to-end `query()` cases: text reply, `ToolUseBlock(name="Read")`, `CLINotFoundError`, `continue_conversation=True`, `max_budget_usd=0.0001` with `subtype="error_max_budget_usd"`.
- `tests/test_run_end_subprocess.py:1` runs `query()` against a stand-in CLI speaking `session_state_changed` / `sdk_host_only` frames gated on `CLAUDE_CODE_EMIT_SESSION_STATE_EVENTS` / `CLAUDE_CODE_SDK_READS_SESSION_STATE`.
- `tests/test_streaming_client.py:1` covers `ClaudeSDKClient` streaming and `query()` with async iterables via `create_mock_transport(with_init_response=True)`.

## Transport, cancellation, and buffering
Cancellation must never orphan the CLI subprocess (tests/test_close_cancellation.py:1):

```python
with anyio.CancelScope() as scope:
    scope.cancel()
    await transport.close()
```

**Covers:** `tests/test_transport.py`, `tests/test_close_cancellation.py`, `tests/test_subprocess_buffering.py`.

- `tests/test_close_cancellation.py:741` builds a `FAKE_CLI` shebang script answering `-v` with `2.0.0 (Claude Code)`, emitting `system/subtype=init`, and echoing `control_response` frames.
- `tests/test_close_cancellation.py:801` (`test_close_under_cancellation_still_reaps_child`) and `:823` (cancelled `async with ClaudeSDKClient()`) assert `_process_state(pid) == "gone"` and removal from `_ACTIVE_CHILDREN`.
- `tests/test_close_cancellation.py:844` asserts a never-exiting child stays in `_ACTIVE_CHILDREN` after `terminate()`/`kill()` so the `atexit` reaper retries it.
- `tests/test_transport.py:1` covers `SubprocessCLITransport(prompt="test", options=...)`: `find_cli`/`CLINotFoundError` at `connect()`, `DEFAULT_CLI_PATH = "/usr/bin/claude"`, `make_options(**kwargs)`, and `_ABSENT` sentinel for unsent wire fields.
- `tests/test_subprocess_buffering.py:1` covers buffering edges with `_DEFAULT_MAX_BUFFER_SIZE`, `MockTextReceiveStream(lines)`, and `CLIJSONDecodeError` paths.

## Message parsing, types, and errors
Parser tests map raw CLI dicts to typed blocks (tests/test_message_parser.py:3290):

```python
message = parse_message({"type": "user", "message": {"content": [{"type": "text", "text": "Hello"}]}})
assert isinstance(message, UserMessage)
```

**Covers:** `tests/test_message_parser.py`, `tests/test_types.py`, `tests/test_errors.py`, `tests/test_rate_limit_event_repro.py`, `tests/test_mcp_large_output.py`.

- `tests/test_message_parser.py:3302` checks `uuid` (issue #414, file checkpointing), `:3317` checks `origin` peer passthrough, `:3455` checks `tool_use_result` (`filePath`, `oldString`, `newString`, `structuredPatch`).
- `tests/test_rate_limit_event_repro.py:1` verifies `{"type": "rate_limit_event", "rate_limit_info": {"status": "allowed_warning", "resetsAt": 1700000000}}` parses to typed `RateLimitEvent` (issue #583) instead of `MessageParseError`.
- `tests/test_errors.py:1240` (`TestErrorTypes`) asserts `ClaudeSDKError`/`CLINotFoundError`/`CLIConnectionError` hierarchy, `ProcessError(exit_code, stderr)`, `ResultError(data, subtype, errors, result, session_id)` normalization, pickle/copy round-trip, and `CLIJSONDecodeError(line, original_error)`.
- `tests/test_types.py:1` asserts option/block dataclass shapes (`ClaudeAgentOptions`, `TextBlock`, `ThinkingBlock`, `ToolResultBlock`, hook inputs/outputs, `PermissionRuleValue`, `EffortLevel`).
- Large-output spill documents two CLI layers (tests/test_mcp_large_output.py:2974): Layer 1 `MAX_MCP_OUTPUT_TOKENS` default `25000`, Layer 2 `DEFAULT_MAX_RESULT_SIZE_CHARS = 50000` with `Math.min(100000, 50000)` clamp and 2 KB `<persisted-output>` preview.

| Env var | Default / effect | Test |
|---|---|---|
| `MAX_MCP_OUTPUT_TOKENS` | CLI default ~25K tokens; `"500000"` bypasses Layer 1 only | tests/test_mcp_large_output.py:3075 |
| `CLAUDECODE` | stripped so child does not detect parent CC | tests/test_mcp_large_output.py:3127 |
| `CLAUDE_CODE_ENTRYPOINT` | always `"sdk-py"` | tests/test_mcp_large_output.py:3135 |
| `CLAUDE_AGENT_SDK_VERSION` | always SDK `__version__`, caller cannot override | tests/test_mcp_large_output.py:3141 |

## Permissions, tools, hooks, and SDK MCP
Shadowing warnings fire at `connect()`/`query()` time, never at construction (tests/test_option_warnings.py:3576):

```python
_whole_tool_allowed("Read(*)")  # -> "Read"
_get_can_use_tool_shadowed_warning("bypassPermissions", [])
_warn_if_can_use_tool_shadowed(options)
```

**Covers:** `tests/test_tool_callbacks.py`, `tests/test_sdk_mcp_integration.py`, `tests/test_option_warnings.py`, `tests/test_verbatim_prompts.py`.

- `tests/test_option_warnings.py:3611` (`TestWholeToolAllowed`) maps `"Read"`→`"Read"`, `"Read(*)"`/`"Read()"`→`"Read"`, `"Bash(ls:*)"`→`None`, `""`/`"(*)"`/`"Read(*x"`→`None`.
- `tests/test_option_warnings.py:3730` (`TestSkillsShadowing`): `skills="all"` injects bare `Skill` (warns `invoked for: Skill`), named `skills=["reviewer"]` injects `Skill(name)` (silent), caller list never mutated.
- `tests/test_tool_callbacks.py:1` drives permission/hook callbacks through `Query` with `MockTransport(Transport)`, `HookMatcher`, `HookContext`/`HookInput`, `PermissionResultAllow`/`PermissionResultDeny`, `ToolPermissionContext`.
- `tests/test_sdk_mcp_integration.py:1` routes raw JSON-RPC (`initialize`, `tools/list`, `tools/call`) through `Query` against in-process `mcp.server.Server`, asserting wire payloads and `ToolAnnotations(maxResultSizeChars=500_000)`.
- `tests/test_verbatim_prompts.py:1` asserts `verbatim_prompts=True` writes `client_composed: true` on every user message to suppress `@path` expansion and slash-command dispatch.

## Sessions, stores, and transcript mirroring
Store-backed helpers are tested against `InMemorySessionStore` (tests/test_session_helpers_store.py:1):

```python
list_sessions_from_store(store)
get_session_messages_from_store(key)
fork_session_via_store(store, key)
```

**Covers:** `tests/test_sessions.py`, `tests/test_session_resume.py`, `tests/test_session_helpers_store.py`, `tests/test_session_mutations.py`, `tests/test_session_import.py`, `tests/test_session_summary.py`, `tests/test_session_store_conformance.py`, `tests/test_session_store_anyio.py`, `tests/test_transcript_mirror.py`.

- `tests/test_session_store_conformance.py:1` runs the shipped 13-contract `run_session_store_conformance(factory)` harness against `InMemorySessionStore` plus `validate_session_store_options` and `project_key_for_directory`.
- `tests/test_sessions.py:1` covers `list_sessions()`/`get_session_info()`/`get_session_messages()`/`list_subagents()` with `_read_session_lite`, `_parse_session_info_from_lite`, `_build_conversation_chain`, `_sanitize_path`, `_validate_uuid`.
- `tests/test_session_resume.py:1` covers `materialize_resume_session(opts)` → `MaterializedResume(resume_session_id, config_dir, cleanup())` from `SessionStore` entries.
- `tests/test_transcript_mirror.py:1` covers `--session-mirror`, `file_path_to_session_key`, `TranscriptMirrorBatcher(store, projects_dir, on_error)` with `MAX_PENDING_BYTES`, and frame peeling in the receive loop.
- `tests/test_session_mutations.py:1` covers `rename_session`/`tag_session`/`delete_session`/`fork_session` with `_sanitize_unicode` and `_try_append`.
- `tests/test_session_import.py:1` covers `import_session_to_store` (local JSONL → store replay) with fixed `SESSION_ID = "550e8400-e29b-41d4-a716-446655440000"`.
- `tests/test_session_summary.py:1` covers `fold_session_summary`, `summary_entry_to_sdk_info`, and the `list_sessions_from_store` summaries fast path.

## Example adapters (fakeredis/moto + live-gated)
Redis reference tests need no server (tests/test_example_redis_session_store.py:1604):

```python
fakeredis.FakeAsyncRedis(decode_responses=True)
RedisSessionStore(client=client, prefix="p")
```

**Covers:** `tests/test_example_redis_session_store.py`, `tests/test_example_redis_session_store_live.py`, `tests/test_example_s3_session_store.py`, `tests/test_example_s3_session_store_live.py`, `tests/test_example_postgres_session_store.py`.

| Suite | Backend | Gate | Isolation |
|---|---|---|---|
| `test_example_redis_session_store.py` | `fakeredis` | `redis` + `fakeredis` installed | fresh fake server per `make_store()` |
| `test_example_redis_session_store_live.py` | real Redis | `SESSION_STORE_REDIS_URL` | random `test-{hex}` prefix, `SCAN`/`DEL` teardown |
| `test_example_s3_session_store.py` | `moto` + real `boto3` client | `boto3` + `moto` installed | distinct prefix per contract; `_RecordingClient` for op sequences |
| `test_example_s3_session_store_live.py` | real S3/MinIO | `SESSION_STORE_S3_ENDPOINT/_BUCKET/_ACCESS_KEY/_SECRET_KEY` | random `sdk-live-{hex}/` prefix, paged delete ≤1000 |
| `test_example_postgres_session_store.py` | live Postgres | `SESSION_STORE_POSTGRES_URL` + `asyncpg` (asyncio only) | random-suffixed table, `DROP TABLE` teardown |

- `tests/test_example_redis_session_store.py:1721` asserts key wiring: entries at `{prefix}:{project_key}:{session_id}` (`p:proj:sess` list of JSON), index at `{prefix}:{project_key}:__sessions` (zset, score `> 1e12`), subpaths at `:__subkeys` set; empty `append([])` writes nothing.
- `tests/test_example_s3_session_store.py:2236` asserts `part-<13-digit-ms>-<6-hex>.jsonl` naming (`PART_NAME_RE`), lexical sort = write order, `ContentType: application/x-ndjson`, same-ms monotonic counter, and `Delimiter='/'` subpath exclusion.
- All three adapters run `run_session_store_conformance` plus a `TranscriptMirrorBatcher → store → materialize_resume_session` round-trip asserting main and `subagents/agent-1.jsonl` contents.

## Scripts and repo hygiene
Wheel tests load the script by path because `scripts/` is not a package (tests/test_build_wheel.py:36):

```python
_spec = importlib.util.spec_from_file_location("build_wheel", REPO_ROOT / "scripts" / "build_wheel.py")
```

**Covers:** `tests/test_build_wheel.py`, `tests/test_download_cli.py`, `tests/test_update_cli_version.py`, `tests/test_changelog.py`.

- `tests/test_build_wheel.py:46` (`TestGetPlatformTag`): `("Darwin","arm64")→"macosx_11_0_arm64"`, `("Linux","aarch64")→"manylinux_2_17_aarch64"`, `("Windows","AMD64")→"win_amd64"`, unknown arch/system falls through to `linux_riscv64` / `freebsd_amd64`.
- `tests/test_build_wheel.py:97` (`TestGetBundledCliVersion`): single-/double-quote pin parsing, `SystemExit(1)` on missing/unparseable/`latest`/`stable`/bad pins, `recompress_wheel(wheel, "zlib"|"zopfli")` preserving every member while shrinking bytes.
- `tests/test_download_cli.py:951` (`TestGetCliVersion`): `CLAUDE_CLI_VERSION` defaults to `"latest"`, accepts `stable`/`1.2.3`/`DEV_VERSION`, strips whitespace, rejects shell metacharacters (`;`, `$`, backticks, `&&`, `|`), `v`-prefix (`Did you mean '2.1.207'?`), and wrong-case tags (`Did you mean 'latest'?`); `VERSION_PATTERN` stays unanchored for `fullmatch()`.
- `tests/test_update_cli_version.py:1` covers `scripts/update_cli_version.py` pin validation and `_cli_version.py` rewriting (`__cli_version__ = "2.1.195"` fixture).
- `tests/test_changelog.py:301` asserts `CHANGELOG.md` exists, starts with `# Changelog`, uses `## N.N.N (YYYY-MM-DD)` in descending order, and gives every version at least one non-empty `- ` bullet.

## Truncation note
The chunk excerpts 22 of 37 files with stated truncation, so claims above for those files rest only on the visible prefix (docstrings, fixtures, and first test classes): `test_client.py`, `test_download_cli.py`, `test_example_redis_session_store.py`, `test_example_s3_session_store.py`, `test_mcp_large_output.py`, `test_message_parser.py`, `test_option_warnings.py`, `test_query.py`, `test_sdk_mcp_integration.py`, `test_session_helpers_store.py`, `test_session_import.py`, `test_session_mutations.py`, `test_session_resume.py`, `test_session_summary.py`, `test_sessions.py`, `test_streaming_client.py`, `test_subprocess_buffering.py`, `test_tool_callbacks.py`, `test_transcript_mirror.py`, `test_transport.py`, `test_types.py`, `test_update_cli_version.py`. Fully visible in the chunk: `conftest.py`, `test_build_wheel.py`, `test_changelog.py`, `test_close_cancellation.py`, `test_errors.py`, `test_example_postgres_session_store.py`, `test_example_redis_session_store_live.py`, `test_example_s3_session_store_live.py`, `test_integration.py`, `test_rate_limit_event_repro.py`, `test_run_end_subprocess.py`, `test_session_store_anyio.py`, `test_session_store_conformance.py`, `test_verbatim_prompts.py`, plus the component header (`37 source files`).

**Covers:** `tests/` (37 files: `conftest.py`, `test_build_wheel.py`, `test_changelog.py`, `test_client.py`, `test_close_cancellation.py`, `test_download_cli.py`, `test_errors.py`, `test_example_postgres_session_store.py`, `test_example_redis_session_store.py`, `test_example_redis_session_store_live.py`, `test_example_s3_session_store.py`, `test_example_s3_session_store_live.py`, `test_integration.py`, `test_mcp_large_output.py`, `test_message_parser.py`, `test_option_warnings.py`, `test_query.py`, `test_rate_limit_event_repro.py`, `test_run_end_subprocess.py`, `test_sdk_mcp_integration.py`, `test_session_helpers_store.py`, `test_session_import.py`, `test_session_mutations.py`, `test_session_resume.py`, `test_session_store_anyio.py`, `test_session_store_conformance.py`, `test_session_summary.py`, `test_sessions.py`, `test_streaming_client.py`, `test_subprocess_buffering.py`, `test_task_compat.py`, `test_tool_callbacks.py`, `test_transcript_mirror.py`, `test_transport.py`, `test_types.py`, `test_update_cli_version.py`, `test_verbatim_prompts.py`)
