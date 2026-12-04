# Technical Analysis: anthropics/claude-agent-sdk-python

**Repository:** https://github.com/anthropics/claude-agent-sdk-python
**Version analyzed:** 0.2.165
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Problem space: driving Claude Code agent loops from Python requires process management, NDJSON protocol framing, typed event routing, permission/hook interception, and transcript persistence. Direct subprocess use forces each caller to reimplement handshake, stdin lifetime, error mapping, and session resume.

The repo addresses it by shipping a thin Python runtime over a bundled Claude Code CLI binary. One-shot callers use `query()` in `src/claude_agent_sdk/query.py`; stateful callers use `ClaudeSDKClient` in `src/claude_agent_sdk/client.py` with `connect()`, `query()`, `receive_response()`/`receive_messages()`, `interrupt()`, and disconnect. Configuration is centralized in `ClaudeAgentOptions` in `src/claude_agent_sdk/types.py`; errors are typed in `src/claude_agent_sdk/_errors.py`. In-process custom tools (`@tool`, `create_sdk_mcp_server`) and Python hook callbacks remove subprocess/IPC overhead for extensions (01-overview.md:130-135, 01-overview.md:181-185, 07-src.md:4611-4616, 07-src.md:4332-4594).

Primary user: Python developer embedding Claude Code file-editing, bash, agent, and MCP-tool loops in scripts, services, or tests.

## 2. High-Level Architecture

```
 Python caller ─► query() / ClaudeSDKClient ─► InternalClient ─► Query ─► SubprocessCLITransport ─► claude CLI subprocess
                        │                          │                │                    │                          │
                        │                          ▼                ▼                    ▼                          ▼
                        │                   session_resume / sessions / session_store / session_summary / transcript_mirror_batcher
                        │                          │                │                    │
                        └──────────────────────────┴────────────────┴── message_parser ─┴──► Typed Messages (System/User/Assistant/Result/HookEvent/StreamEvent)
                                                     │                │
                                                     ▼                ▼
                                              can_use_tool ─► hooks ─► SdkMcpBridge ─► in-process mcp.server.Server
```

Data flow:

1. Caller builds `ClaudeAgentOptions` and invokes `query(prompt=..., options=...)` or `ClaudeSDKClient.connect()` + `query()` + `receive_response()`. `InternalClient.process_query()` validates session-store options and materializes store-backed resume into a temp `CLAUDE_CONFIG_DIR` (07-src.md:925-962).
2. `Query(is_streaming_mode=True)` sends an `initialize` control request carrying agents, skills, `excludeDynamicSections`, `systemPromptSnapshot`, and `forwardSubagentText`, then streams stamped user prompts over stdin (07-src.md:964-1102, 07-src.md:4447-4564).
3. `SubprocessCLITransport` spawns `claude`, frames NDJSON stdout via `_LineFramer`, validates skill names, tracks live children in `_ACTIVE_CHILDREN` for `atexit` SIGTERM cleanup, and enforces `MINIMUM_CLAUDE_CODE_VERSION="2.0.0"` (07-src.md:4002-4070, 07-src.md:4038-4046, 07-src.md:4229-4255).
4. `Query` routes bidirectional `control_request`/`control_response` frames: hook callbacks, `can_use_tool` verdicts, SDK MCP `mcp_message` bridging, stdin streaming, and run-end ceiling tracking (`DEFAULT_RUN_END_CEILING_MS`, `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=600_000`) (07-src.md:1544-1670, 07-src.md:1452-1480).
5. `parse_message()` maps raw CLI dicts to `SystemMessage`/`UserMessage`/`AssistantMessage`/`ResultMessage`/`HookEventMessage`/`StreamEvent` with `TextBlock`/`ThinkingBlock`/`ToolUseBlock`/`ToolResultBlock` payloads; transcript frames are batched by `TranscriptMirrorBatcher` into the configured `SessionStore` (07-src.md:1157-1378, 07-src.md:3687-3905).
6. On run end, `query()` closes stdin at session idle (`CLAUDE_CODE_SDK_READS_SESSION_STATE`) or first result; `ClaudeSDKClient.disconnect()` follows `disconnect()` ordering with materialized-resume cleanup and temp-dir removal (07-src.md:4399-4445, 04-e2e-tests.md:146).

Persistent state lives in three places: on-disk CLI transcripts under `~/.claude/projects/<sanitized-cwd>/` (`sessions.py`), pluggable `SessionStore` backends (`InMemorySessionStore`, S3/Redis/Postgres reference adapters), and temp materialization dirs plus `agent_metadata`/summary sidecars during store-backed resume (07-src.md:1952-3905, 07-src.md:2544-2686, 07-src.md:2846-2965).

## 3. The Typed Message and Control Protocol

Representation: dataclasses in `src/claude_agent_sdk/types.py` parsed by `parse_message(data)` in `src/claude_agent_sdk/_internal/message_parser.py`. `SystemMessage(subtype="init").data` carries `agents`, `tools`, `plugins`, `slash_commands`, `output_style`; `AssistantMessage.content` carries `TextBlock`/`ThinkingBlock`/`ToolUseBlock`/`ToolResultBlock`/`server_tool_use`; `ResultMessage` carries `subtype`, `is_error`, `structured_output`, `session_id`, `origin`, `terminal_reason`, `api_error_status` (07-src.md:5064-5369, 07-src.md:1157-1378, 05-examples.md:52-65, 05-examples.md:119-125, 04-e2e-tests.md:154-165).

Named kinds/types with file:line:

- `ClaudeAgentOptions` in `src/claude_agent_sdk/types.py` — central config: `model`, `system_prompt`, `max_turns`, `max_budget_usd`, `allowed_tools`, `disallowed_tools`, `permission_mode`, `tools`, `agents`, `hooks`, `mcp_servers`, `plugins`, `setting_sources`, `cwd`, `env`, `stderr`, `can_use_tool`, `include_partial_messages`, `forward_subagent_text`, `verbatim_prompts`, `output_format`, `resume`/`fork_session`/`resume_session_at`/`resume_drops_turn`, `session_store`, `cli_path` (01-overview.md:292-297, 07-src.md:5064-5369).
- `AssistantMessage`, `UserMessage`, `SystemMessage`, `ResultMessage` in `src/claude_agent_sdk/types.py` (01-overview.md:292-297).
- `TextBlock`, `ToolUseBlock`, `ToolResultBlock`, `ThinkingBlock` in `src/claude_agent_sdk/types.py` (01-overview.md:292-297).
- `AgentDefinition(description, prompt, tools, model, ...)` in `src/claude_agent_sdk/types.py` (07-src.md:5064-5369, 05-examples.md:35-52).
- `SdkMcpTool(name, description, input_schema, handler)` and `@tool(name, description, input_schema)` in `src/claude_agent_sdk/__init__.py` (07-src.md:274-369).
- `HookMatcher(matcher, hooks)` and `HookInput`/`HookContext`/`HookJSONOutput` in `src/claude_agent_sdk/types.py` (05-examples.md:68-84).
- `PermissionResultAllow(updated_input)` / `PermissionResultDeny(message)` and `CanUseTool` in `src/claude_agent_sdk/types.py` (05-examples.md:144, 07-src.md:5064-5369).
- `ClaudeSDKError` / `CLIConnectionError` / `CLINotFoundError` / `ProcessError` / `ResultError` / `CLIJSONDecodeError` / `MessageParseError` in `src/claude_agent_sdk/_errors.py` (07-src.md:395-529, 01-overview.md:302-326).

Key queries with a verbatim snippet:

```python
message = parse_message({"type": "user", "message": {"content": [{"type": "text", "text": "Hello"}]}})
assert isinstance(message, UserMessage)
```

`HookMatcher` dispatch check:

```python
_whole_tool_allowed("Read(*)")  # -> "Read"
_get_can_use_tool_shadowed_warning("bypassPermissions", [])
_warn_if_can_use_tool_shadowed(options)
```

Both snippets are verbatim from the wiki evidence (08-tests.md:66-72, 08-tests.md:89-96).

## 4. LLM / External Service Integration

Provider: Anthropic Claude via the Claude Code CLI subprocess, not direct HTTP from the SDK. E2E pins `ANTHROPIC_DEFAULT_MODEL=claude-opus-5`; examples use `claude-sonnet-4-5`, `sonnet`, `haiku` aliases; CI Claude workflows pin `claude-opus-4-6` / `claude-opus-5` (04-e2e-tests.md:6, 05-examples.md:148-160, 03-github.md:89-96, 03-github.md:82-88).

Required vs optional calls: no LLM call occurs until `query()` or `ClaudeSDKClient.query()` spawns the CLI; all model traffic, including agent (`Agent`/`Task`), hook-gated tool use, structured-output (`output_format={"type": "json_schema", ...}`), and budget-capped runs (`max_budget_usd`, checked after each API call, may overshoot by one call), flows through that subprocess (05-examples.md:134-142, 04-e2e-tests.md:154-165). Unit tests mock the transport; e2e tests cost ~1–3 live calls each (04-e2e-tests.md:7, 08-tests.md:40-47).

Env vars:

| Var | Role |
|---|---|
| `ANTHROPIC_API_KEY` | Required for e2e; suite fails without it (`e2e-tests/conftest.py:19-28`) |
| `ANTHROPIC_DEFAULT_MODEL` | Defaults to `claude-opus-5` in e2e (`e2e-tests/conftest.py:16`) |
| `ANTHROPIC_IDENTITY_TOKEN_FILE` | OIDC token file for CI Claude auth (03-github.md:19-44) |
| `CLAUDE_CODE_STREAM_CLOSE_TIMEOUT` | Derives `Query(initialize_timeout)`; `120000`→`120.0`, absent→`60.0` (`tests/test_client.py:581`) |
| `CLAUDE_CODE_SDK_READS_SESSION_STATE` | Signals session-idle stdin close (04-e2e-tests.md:146) |
| `CLAUDE_CODE_EMIT_SESSION_STATE_EVENTS` | `=1` surfaces `sdk_host_only` frames to caller (04-e2e-tests.md:146) |
| `CLAUDE_CONFIG_DIR` | Overridden to temp dir during materialized resume; honored by `_get_projects_dir` (07-src.md:3337-3446, 07-src.md:2544-2686) |
| `CLAUDE_CLI_VERSION` | Download version selector, default `latest` (`scripts/download_cli.py:680-693`) |
| `CLAUDE_CLI_INSTALL_VERSION` / `CLAUDE_CLI_INSTALL_SCRIPT` | Installer version/script overrides (`scripts/download_cli.py:669-670`) |
| `CLAUDECODE` | Stripped so child does not detect parent CC (`tests/test_mcp_large_output.py:3127`) |
| `CLAUDE_CODE_ENTRYPOINT` | Always `sdk-py` (`tests/test_mcp_large_output.py:3135`) |
| `CLAUDE_AGENT_SDK_VERSION` | Always SDK `__version__`, caller cannot override (`tests/test_mcp_large_output.py:3141`) |
| `MAX_MCP_OUTPUT_TOKENS` | CLI Layer-1 spill threshold, default ~25000 (`tests/test_mcp_large_output.py:3075`) |
| `MAX_THINKING_TOKENS` | Example sets `8000` via `env` for partial-stream thinking (`examples/include_partial_messages.py:14`) |

## 5. The Query-to-CLI Execution Pipeline

Step by step with file.py:line for every function:

1. `query()` in `src/claude_agent_sdk/query.py:4611-4616` — keyword-only `(prompt, options, transport) -> AsyncIterator[Message]`; unidirectional/stateless; delegates to `InternalClient.process_query()` (07-src.md:93-104).
2. `InternalClient.process_query()` in `src/claude_agent_sdk/_internal/client.py:925-962` — validates store options via `validate_session_store_options()`, materializes store resume via `materialize_resume_session()`, guarantees temp `CLAUDE_CONFIG_DIR` removal after inner generator `aclose()` (07-src.md:106).
3. `InternalClient._process_query_inner()` in `src/claude_agent_sdk/_internal/client.py:964-1102` — constructs `Query(is_streaming_mode=True)`, sends agents via `initialize`, stamps prompts via `stamp_user_message()`, yields `parse_message(data)` (07-src.md:108).
4. `ClaudeSDKClient.__init__()` in `src/claude_agent_sdk/client.py:4373-4397` — stores `options`/`transport`; custom transport disables CLI-flag application and store resume (07-src.md:106).
5. `ClaudeSDKClient.connect()` in `src/claude_agent_sdk/client.py:4399-4445` — auto-connects with empty async iterable when `prompt=None`, fails fast on invalid store combos, reuses `disconnect()` ordering on post-spawn failure (07-src.md:106).
6. `ClaudeSDKClient._connect_inner()` in `src/claude_agent_sdk/client.py:4447-4564` — extracts `type=="sdk"` MCP servers, derives `initialize_timeout` from `CLAUDE_CODE_STREAM_CLOSE_TIMEOUT` (floor 60s), forwards agents/skills/prompt flags into `Query`, writes string prompt or streams async iterable (07-src.md:106).
7. `Query.__init__()` in `src/claude_agent_sdk/_internal/query.py:1555-1574` — binds `transport`, `can_use_tool`, `hooks`, `sdk_mcp_servers`, `initialize_timeout=60.0`, `agents`, `skills`, `forward_subagent_text=False`, `verbatim_prompts=False`, `run_end_ceiling_ms` (07-src.md:111-131).
8. `Query.initialize()` — emits `excludeDynamicSections`, `systemPromptSnapshot` (even when `False`), `skills` (list only), `forwardSubagentText` (only when `True`) (`tests/test_query.py:3929`).
9. `SubprocessCLITransport.__init__()` in `src/claude_agent_sdk/_internal/transport/subprocess_cli.py:4229-4255` — resolves `cli_path`/`cwd`, caps buffering at `options.max_buffer_size or 1MB` (07-src.md:138).
10. `SubprocessCLITransport.connect()` / `write()` / `read_messages()` / `end_input()` / `close()` in `src/claude_agent_sdk/_internal/transport/subprocess_cli.py` — `Transport` ABC contract; `close()` runs in shielded anyio cancel scope; cancellation still reaps child, unreaped children stay in `_ACTIVE_CHILDREN` for `atexit` (07-src.md:136, 08-tests.md:60-62).
11. `SdkMcpBridge` in `src/claude_agent_sdk/_internal/sdk_mcp_bridge.py:1677-1728` — one bridge per SDK server per `Query` over in-memory streams; drops server notifications, refuses non-`ping` requests with `-32601`; `SHUTDOWN_GRACE_SECONDS=5.0` (07-src.md:143-144).
12. `parse_message()` in `src/claude_agent_sdk/_internal/message_parser.py:1157-1378` — routes `hook_started`/`hook_response` to `HookEventMessage`, then user/assistant/system task subtypes (07-src.md:149).
13. `TranscriptMirrorBatcher` in `src/claude_agent_sdk/_internal/transcript_mirror_batcher.py:3687-3905` — flushes on `result` or `MAX_PENDING_ENTRIES=500` / `MAX_PENDING_BYTES=1 MiB`; retries `MIRROR_APPEND_MAX_ATTEMPTS=3` (backoff `0.2s, 0.8s`), `SEND_TIMEOUT_SECONDS=60.0`; errors via `on_error`, never raise (07-src.md:170).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `src/claude_agent_sdk/query.py` | `query()` at 4611-4616 | One-shot async-iterator entry point delegating to `InternalClient` |
| `src/claude_agent_sdk/client.py` | 4332-4594 | `ClaudeSDKClient`: stateful connect/query/receive/interrupt/disconnect |
| `src/claude_agent_sdk/types.py` | 5064-5381+ | `ClaudeAgentOptions`, `AgentDefinition`, messages, blocks, hooks, permissions |
| `src/claude_agent_sdk/__init__.py` | 221-369+ | `SdkMcpTool`, `@tool`, `ToolAnnotations` for in-process MCP tools |
| `src/claude_agent_sdk/_errors.py` | 395-529 | `ClaudeSDKError` hierarchy, `ResultError` field normalization |
| `src/claude_agent_sdk/_internal/client.py` | 919-1102 | `InternalClient`: store validation, resume materialization, streaming drive |
| `src/claude_agent_sdk/_internal/query.py` | 1544-1670+ | `Query`: control routing, hooks, permissions, MCP bridges, run-end ceiling |
| `src/claude_agent_sdk/_internal/message_parser.py` | 1157-1378+ | Raw CLI dicts to typed messages and blocks |
| `src/claude_agent_sdk/_internal/transport/subprocess_cli.py` | 4002-4293+ | CLI spawn, NDJSON framing, skill validation, child reaping |
| `src/claude_agent_sdk/_internal/transport/__init__.py` | 3918-3993 | `Transport` ABC: connect/write/read/close/is_ready/end_input |
| `src/claude_agent_sdk/_internal/sdk_mcp_bridge.py` | 1677-1949 | CLI-to-in-process `mcp.server.Server` bridge |
| `src/claude_agent_sdk/_internal/_mcp_compat.py` | 540-693 | MCP v1/v2 compat shim, JSON-RPC parse/dump, tool-server builder |
| `src/claude_agent_sdk/_internal/sessions.py` | 3306-3681+ | On-disk session listing via stat + head/tail reads |
| `src/claude_agent_sdk/_internal/session_store.py` | 2846-3013 | `InMemorySessionStore`, project/session/subpath keying |
| `src/claude_agent_sdk/_internal/session_resume.py` | 2544-2814 | Store-to-temp-dir materialization for `--resume` |
| `src/claude_agent_sdk/_internal/transcript_mirror_batcher.py` | 3687-3905 | Live transcript mirror batching with bounded retry |
| `src/claude_agent_sdk/testing/session_store_conformance.py` | 4752-5035 | 14-contract adapter harness `run_session_store_conformance` |
| `src/claude_agent_sdk/_version.py` | 4296-4301 | `__version__ = "0.2.165"` |
| `src/claude_agent_sdk/_cli_version.py` | 384-390 | `__cli_version__ = "2.1.296"` |
| `scripts/build_wheel.py` | 133-405+ | Wheel build, pin enforcement, retag, zopfli recompress |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `mcp` | `>= 2` | MCP server/client types for SDK bridges; asserted in CI (`test.yml`) |
| `mcp` | `==1.23.0` | v1 floor pin for `test-mcp-v1-floor` + `mypy` job |
| `anyio` | unknown (backend `asyncio` + `trio` via fixture) | Async runtime; `anyio_backend(params=["asyncio", "trio"])` (`tests/conftest.py:9`) |
| `trio` | unknown (test/streaming variant) | Alternate backend; `streaming_mode_trio.py` runs `trio.run()` (`examples/streaming_mode_trio.py:79`) |
| `zopfli` | `==0.4.3` | Wheel recompress encoder (`scripts/requirements-recompress.txt:1237-1241`) |
| `boto3` / `moto` | unknown (test-gated) | S3 adapter + mock (`tests/test_example_s3_session_store.py:2126`) |
| `redis` / `fakeredis` | unknown (test-gated) | Redis adapter + fake (`tests/test_example_redis_session_store.py:1636`) |
| `asyncpg` | unknown (test-gated, asyncio only) | Postgres adapter tests (`tests/test_example_postgres_session_store.py:1373`) |
| `ruff` | unknown (invoked as `python -m ruff`) | Lint/format; `PostToolUse` hook + `pre-push` + `lint.yml` |
| `mypy` | unknown (invoked as `python -m mypy src/ scripts/`) | Typecheck in `lint.yml` and `test-mcp-v1-floor` |
| `pytest` (+ `pytest-cov`) | unknown (invoked as `python -m pytest`) | Unit/e2e runner with `--cov=claude_agent_sdk` |
| `build` / `twine` / `wheel` | unknown (invoked via `pip install build twine`) | Wheel/sdist build, tag retag, `twine upload --skip-existing` |
| `claude-agent-sdk` (self) | `pip install claude-agent-sdk`, Python `3.10+`, wheels for `manylinux_2_17_x86_64/aarch64`, `macosx_11_0_arm64/x86_64`, `win_amd64` | Packaged SDK with bundled CLI (01-overview.md:15-26, 09-top-level-files.md:168-178) |

Core `pyproject.toml` install-requires strings are not evidenced in the wiki chunk set; constraints above are the exact strings the wiki records.

## 8. CLI / Usage Surface

Entry points: `from claude_agent_sdk import query` (one-shot), `from claude_agent_sdk import ClaudeSDKClient` (interactive), `from claude_agent_sdk import tool, create_sdk_mcp_server, HookMatcher` (extensions), `from claude_agent_sdk.testing import run_session_store_conformance` (adapter validation).

Commands:

| Command | Effect |
|---|---|
| `async for m in query(prompt="...")` | Bare one-shot turn (`examples/quick_start.py:18`) |
| `query(prompt=..., options=ClaudeAgentOptions(system_prompt=..., max_turns=1))` | Configured one-shot (`examples/quick_start.py:31`) |
| `async with ClaudeSDKClient(options=...) as client: await client.query(...); async for msg in client.receive_response()` | Interactive streaming session (`examples/streaming_mode.py:60`) |
| `await client.interrupt()` | Interrupt active turn; requires active consumption (`examples/streaming_mode.py:134`) |
| `await client.query("/clear")` | Reset; yields `ConversationResetMessage` with same `session_id` then new id (04-e2e-tests.md:82-96) |
| `await client.set_permission_mode("acceptEdits")` / `await client.set_model("haiku"\|None)` | Mid-session control (04-e2e-tests.md:82-88) |
| `python scripts/build_wheel.py [--version X] [--cli-version Y] [--clean] [--skip-download] [--skip-sdist] [--recompress zopfli\|zlib]` | Bundle CLI + build/retag wheel (01-overview.md:300-324, 06-scripts.md:59-74) |
| `python scripts/download_cli.py` (`CLAUDE_CLI_VERSION=...`) | Fetch CLI via install.sh/ps1 with retry (06-scripts.md:77-105) |
| `python scripts/update_cli_version.py <version>` | Pin `__cli_version__`; rejects dist-tags/`v`-prefix (06-scripts.md:107-119) |
| `python scripts/update_version.py <version>` | Rewrite `pyproject.toml` + `_version.py` (06-scripts.md:119) |
| `python scripts/check_pypi_quota.py [--package ...] [--warn-threshold 0.80]` | PyPI 50 GiB / 250 MiB quota probe (06-scripts.md:121-136) |
| `python scripts/trust_workspace.py` | Set `hasTrustDialogAccepted: true` for workspace (06-scripts.md:143-148) |
| `./scripts/test-docker.sh [unit\|e2e\|all]` | Dockerized test run (06-scripts.md:143-148) |

Env-var table: see Section 4.

Config table (`ClaudeAgentOptions` selections):

| Field | Values / effect |
|---|---|
| `system_prompt` | String, `{"type":"custom","prompt":...,"snapshot":False}`, `{"type":"preset","preset":"claude_code","append":...}` (`examples/system_prompt.py:14-58`) |
| `tools` | `["Read","Glob","Grep"]`, `[]` disables built-ins, `{"type":"preset","preset":"claude_code"}` (`examples/tools_option.py:21-73`) |
| `setting_sources` | `None` CLI defaults, `[]` disable all, subset of `user`/`project`/`local` (`examples/setting_sources.py:7-47`) |
| `permission_mode` | `default`, `acceptEdits`, `plan`, `bypassPermissions`, `dontAsk`, `auto` (07-src.md:5064-5369) |
| `model` | `sonnet`, `haiku`, full IDs e.g. `claude-sonnet-4-5`, `claude-opus-5` (05-examples.md:35-52, 05-examples.md:148-160) |
| `plugins` | `[{"type":"local","path":...}]`; verified via init `plugins` (05-examples.md:110-125) |
| `output_format` | `{"type":"json_schema","schema":...}` → `ResultMessage.structured_output` (04-e2e-tests.md:157-165) |

## 9. Extensibility Points

| Extension | File/class to extend |
|---|---|
| Custom tool | `src/claude_agent_sdk/__init__.py:tool` decorator + `SdkMcpTool`; wire via `create_sdk_mcp_server(name, version, tools)` and `ClaudeAgentOptions(mcp_servers={"name": server}, allowed_tools=["mcp__name__tool"])` (01-overview.md:109-144, 05-examples.md:89-106) |
| Tool annotations | `src/claude_agent_sdk/__init__.py:ToolAnnotations(maxResultSizeChars=N)` for inline-vs-spill threshold (07-src.md:27) |
| Hook interception | `src/claude_agent_sdk/types.py:HookMatcher` + `ClaudeAgentOptions(hooks={"PreToolUse":[HookMatcher(matcher="Bash", hooks=[fn])], ...})`; callback `(input_data, tool_use_id, context) -> HookJSONOutput` with `permissionDecision`/`additionalContext`/`systemMessage`/`continue_` (01-overview.md:199-242, 05-examples.md:68-84) |
| Permission verdicts | `src/claude_agent_sdk/types.py:CanUseTool` via `ClaudeAgentOptions(can_use_tool=fn)` returning `PermissionResultAllow`/`PermissionResultDeny` (05-examples.md:144) |
| Subagents | `src/claude_agent_sdk/types.py:AgentDefinition` via `ClaudeAgentOptions(agents={...})`; filesystem variant via `.claude/agents/*.md` + `setting_sources=["project"]` (05-examples.md:35-65, 04-e2e-tests.md:51-75) |
| Session persistence | `src/claude_agent_sdk/_internal/session_store.py:SessionStore` + `src/claude_agent_sdk/testing/session_store_conformance.py:run_session_store_conformance`; reference copies in `examples/session_stores/` (S3/Redis/Postgres) (05-examples.md:162-172, 07-src.md:4752-5039) |
| Session mutations | `src/claude_agent_sdk/_internal/session_mutations.py:rename_session/tag_session/delete_session/fork_session` and `*_via_store` async variants (07-src.md:161-168) |
| Transport | `src/claude_agent_sdk/_internal/transport/__init__.py:Transport` (connect/write/read/close/is_ready/end_input); pass as `query(transport=...)` / `ClaudeSDKClient(transport=...)` (07-src.md:136, 07-src.md:93-104) |
| Message handling | `src/claude_agent_sdk/_internal/message_parser.py:parse_message` for new CLI event shapes (e.g. `RateLimitEvent`, `origin`, `tool_use_result`) (08-tests.md:66-80) |
| Slash commands / skills / plugins | `.claude/commands/*.md`, `.claude/skills/verify/SKILL.md`, `examples/plugins/demo-plugin/` manifest + `commands/greet.md` (02-claude.md:36-106, 05-examples.md:108-125) |
| Release/build | `scripts/build_wheel.py`, `scripts/download_cli.py`, `scripts/_cli_version_validation.py`, `.github/workflows/build-and-publish.yml` (06-scripts.md:14-105, 03-github.md:98-109) |

## 10. Limitations and Gotchas

- **`allowed_tools` does not remove tools.** It is an auto-approval allowlist; unlisted tools fall through to `permission_mode`/`can_use_tool`, and only `disallowed_tools` blocks. Misreading it as a capability mask leaves unwanted tools reachable (01-overview.md:69-83).
- **System-prompt changes are sticky until compaction or new session.** First-request prompt is recorded and reused including resumes; changed custom/`append` text with default `snapshot` has no effect. Requires CLI `>=2.1.257` and `snapshot: False` for per-request prompts (01-overview.md:96-104).
- **`query()` stdin stays open for interactive verdicts.** One-shot `query()` with hooks/`can_use_tool`/SDK MCP holds stdin until session idle or first result; `sdk_host_only` `session_state_changed` frames are hidden unless `CLAUDE_CODE_EMIT_SESSION_STATE_EVENTS=1` (04-e2e-tests.md:146).
- **Custom transports lose CLI-flag and store-resume behavior.** With `transport=...`, `model`/`cwd`/permission/tool options are not applied and store-backed resume is skipped (07-src.md:93-106).
- **Moving tags are context-dependent.** `download_cli.py` accepts `latest`/`stable` (`allow_dist_tag=True`); `build_wheel.py`/`update_cli_version.py` reject them and exit rather than falling back, and `v`-prefixed or wrong-case tags fail with `Did you mean` hints (06-scripts.md:5-8, 08-tests.md:156-159).
- **Budget enforcement overshoots by one call.** `max_budget_usd` is checked after each API call, so tight budgets (e.g. `0.10`) surface `ResultMessage(subtype="error_max_budget_usd")` only after exceeding (05-examples.md:134-142).
- **E2E and live-adapter tests need credentials and network.** Missing `ANTHROPIC_API_KEY` fails (not skips); Redis/S3/Postgres live suites need `SESSION_STORE_*` URLs/endpoints/buckets; unit defaults run `asyncio`+`trio` doubling backend coverage (04-e2e-tests.md:5-7, 08-tests.md:13-28, 08-tests.md:126-145).
- **Release size guard can silently drop platforms.** Wheels over 250 MiB are omitted with a warning (platform falls back to sdist without bundled CLI); only oversized sdist or all-oversize fails the release. Project quota is 50 GiB with 0.80 warn threshold (09-top-level-files.md:178, 06-scripts.md:121-136).

## 11. How It Compares to Alternatives

- **anthropics/claude-agent-sdk-typescript:** Sibling TypeScript SDK over the same Claude Code CLI/control protocol. Choose Python SDK for `asyncio`/`trio` Python services and `@tool` in-process tools; choose TypeScript for Node/Bun agent hosts.
- **anthropic-sdk-python:** Low-level Anthropic API client (messages, tokens, direct HTTP). Choose Agent SDK when the unit of work is a CLI-managed file/tool/subagent loop with permissions, hooks, and transcripts; choose API SDK for single-turn completions without CLI dependency.
- **mcp (Model Context Protocol Python SDK):** General `mcp.server.Server` toolkit. The Agent SDK embeds it via `SdkMcpBridge`/`_mcp_compat` (MCP v1/v2 branching, `SHUTDOWN_GRACE_SECONDS=5.0`) for in-process tools, but adds CLI spawning, `initialize` handshake, and session stores that raw MCP does not provide (07-src.md:140-145).
- **langchain / langgraph:** Framework-agnostic agent orchestration with many model backends. Choose Agent SDK for a narrow, version-pinned Claude Code loop with bundled CLI, egress-firewall CI, and transcript mirroring; choose LangChain/LangGraph for multi-provider graphs and custom loop control.

Positioning: this repo is a version-pinned, CLI-coupled Python binding for Claude Code agent sessions, not a generic LLM framework — its value is subprocess lifecycle, typed control protocol, and store-backed resume rather than model breadth.

## Appendix: Selected Code Snippets

1. One-shot `query()` with options (`01-overview.md:44-64`, file `src/claude_agent_sdk/query.py:4611-4616`):

```python
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, TextBlock


# Simple query
async for message in query(prompt="Hello Claude"):
    if isinstance(message, AssistantMessage):
        for block in message.content:
            if isinstance(block, TextBlock):
                print(block.text)


# With options
options = ClaudeAgentOptions(
    system_prompt="You are a helpful assistant",
    max_turns=1
)

async for message in query(prompt="Tell me a joke", options=options):
    print(message)
```

2. In-process SDK MCP tool + client (`01-overview.md:109-143`, files `src/claude_agent_sdk/__init__.py:274-369`, `examples/mcp_calculator.py:22-106`):

```python
from claude_agent_sdk import tool, create_sdk_mcp_server, ClaudeAgentOptions, ClaudeSDKClient


# Define a tool using the @tool decorator
@tool("greet", "Greet a user", {"name": str})
async def greet_user(args):
    return {
        "content": [
            {"type": "text", "text": f"Hello, {args['name']}!"}
        ]
    }


# Create an SDK MCP server
server = create_sdk_mcp_server(
    name="my-tools",
    version="1.0.0",
    tools=[greet_user]
)
```

3. `PreToolUse` hook denying a bash pattern (`01-overview.md:199-227`, file `examples/hooks.py:46-162`):

```python
async def check_bash_command(input_data, tool_use_id, context):
    tool_name = input_data["tool_name"]
    tool_input = input_data["tool_input"]
    if tool_name != "Bash":
        return {}
    command = tool_input.get("command", "")
    block_patterns = ["foo.sh"]
    for pattern in block_patterns:
        if pattern in command:
            return {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": f"Command contains invalid pattern: {pattern}",
                }
            }
    return {}
```

4. Error taxonomy (`01-overview.md:256-280`, file `src/claude_agent_sdk/_errors.py:395-529`):

```python
from claude_agent_sdk import (
    ClaudeSDKError,      # Base error
    CLINotFoundError,    # Claude Code not installed
    CLIConnectionError,  # Connection issues
    ProcessError,        # Process failed
    ResultError,         # Run ended with an error result (subclass of ProcessError)
    CLIJSONDecodeError,  # JSON parsing issues
)

try:
    async for message in query(prompt="Hello"):
        pass
except CLINotFoundError:
    print("Please install Claude Code")
except ResultError as e:
    # The CLI reported a terminal error result (also yielded as the final
    # ResultMessage) and exited. Structured fields are on the exception.
    print(f"Run failed: {e.subtype=} {e.terminal_reason=} {e.api_error_status=}")
    print(e.result or e.errors)
except ProcessError as e:
    print(f"Process failed with exit code: {e.exit_code}")
except CLIJSONDecodeError as e:
    print(f"Failed to parse response: {e}")
```
