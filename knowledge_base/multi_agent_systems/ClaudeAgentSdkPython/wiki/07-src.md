> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# src
**In one sentence:** `src/` is the SDK runtime that spawns and drives the Claude Code CLI subprocess, routes its bidirectional control protocol, and exposes one-shot `query()`, interactive `ClaudeSDKClient`, in-process SDK MCP tools, and session-store-backed resume/mirroring behind typed messages.
## Key points
- The package entry `src/claude_agent_sdk/__init__.py` defines `ToolAnnotations`, `SdkMcpTool`, and the `@tool` decorator that create in-process SDK MCP tools advertised to Claude (07-src.md:221-369).
- One-shot `query()` in `src/claude_agent_sdk/query.py` takes keyword-only `prompt`, `options`, `transport` and delegates to `InternalClient.process_query()` (07-src.md:4611-4732).
- `ClaudeSDKClient` in `src/claude_agent_sdk/client.py` manages stateful bidirectional sessions via `connect()`, `query()`, `receive_messages()`, and disconnect with materialized-resume cleanup (07-src.md:4332-4594).
- `InternalClient` in `src/claude_agent_sdk/_internal/client.py` validates session-store options, materializes store-backed resumes, and always drives `Query` in streaming mode with an `initialize` handshake (07-src.md:919-1102).
- `Query` in `src/claude_agent_sdk/_internal/query.py` owns control request/response routing, hook and permission callbacks, SDK MCP bridges, stdin streaming, and run-end ceiling tracking (07-src.md:1544-1670).
- `SubprocessCLITransport` in `src/claude_agent_sdk/_internal/transport/subprocess_cli.py` spawns the CLI subprocess, frames NDJSON stdout lines, validates skill names, and tracks live children for parent-exit cleanup (07-src.md:4002-4070).
- Session persistence spans `sessions.py` (on-disk listing), `session_store.py` (`InMemorySessionStore`), `session_summary.py` (incremental summary fold), `session_resume.py` (store-to-temp-dir materialization), `session_import.py` (disk-to-store replay), `session_mutations.py` (rename/tag/delete/fork), and `transcript_mirror_batcher.py` (live mirror batching) (07-src.md:1952-3905).
- Error taxonomy in `src/claude_agent_sdk/_errors.py` layers `ClaudeSDKError` into `CLIConnectionError`/`CLINotFoundError`, `ProcessError`/`ResultError` (with `subtype`, `terminal_reason`, `api_error_status`, `session_id`, `data`), `CLIJSONDecodeError`, and `MessageParseError` (07-src.md:395-529).
---
## Package entry (`__init__.py`)
`ToolAnnotations` accepts every hint in either spelling on every supported mcp major, folding snake_case into wire names (07-src.md:221-271):

```python
_HINT_WIRE_NAMES = {
    "read_only_hint": "readOnlyHint",
    "destructive_hint": "destructiveHint",
    "idempotent_hint": "idempotentHint",
    "open_world_hint": "openWorldHint",
    "max_result_size_chars": "maxResultSizeChars",
}
```

`maxResultSizeChars` is a Claude Code extension carried in the tool's `_meta`: the size in characters up to which Claude Code keeps the tool result inline instead of persisting it to a file and showing a preview (07-src.md:231-237).

`SdkMcpTool` and `@tool` (07-src.md:274-369):

```python
@dataclass
class SdkMcpTool(Generic[T]):
    name: str
    description: str
    input_schema: type[T] | dict[str, Any]
    handler: Callable[[T], Awaitable[dict[str, Any]]]
    annotations: _McpToolAnnotations | None = None

def tool(
    name: str,
    description: str,
    input_schema: type | dict[str, Any],
    annotations: _McpToolAnnotations | None = None,
) -> Callable[[Callable[[Any], Awaitable[dict[str, Any]]]], SdkMcpTool[Any]]:
```

| Parameter | Meaning |
|---|---|
| `name` | Unique tool identifier Claude uses in function calls (07-src.md:298-299) |
| `description` | Human-readable purpose, helps Claude decide when to use the tool (07-src.md:300-301) |
| `input_schema` | Dict `{"text": str}`, TypedDict, or full JSON Schema; `Annotated[type, "description"]` adds per-parameter docs (07-src.md:302-308) |
| `annotations` | Optional MCP hints plus `ToolAnnotations(maxResultSizeChars=N)` inline threshold (07-src.md:309-313) |

Tool-function contract: must be `async def`, receives one dict argument validated against the schema before the call, returns `{"content": [...]}` with optional `"is_error": True`; raised exceptions are reported the same way (07-src.md:348-355).

## Versions and bundled CLI
| File | Content |
|---|---|
| `src/claude_agent_sdk/_version.py` | `__version__ = "0.2.165"` (07-src.md:4296-4301) |
| `src/claude_agent_sdk/_cli_version.py` | `__cli_version__ = "2.1.296"` (07-src.md:384-390) |
| `src/claude_agent_sdk/_bundled/.gitignore` | Ignores downloaded `claude` / `claude.exe` binaries (07-src.md:376-382) |

CLI floor constants in the subprocess transport (07-src.md:4038-4046):

| Constant | Value |
|---|---|
| `_DEFAULT_MAX_BUFFER_SIZE` | `1024 * 1024` (1MB) (07-src.md:4038) |
| `MINIMUM_CLAUDE_CODE_VERSION` | `"2.0.0"` (07-src.md:4039) |
| `VERBATIM_PROMPTS_MINIMUM_CLAUDE_CODE_VERSION` | `"2.1.248"` (07-src.md:4042) |
| `_SDK_READS_SESSION_STATE_ENV` | `"CLAUDE_CODE_SDK_READS_SESSION_STATE"` (07-src.md:4046) |

## Errors (`_errors.py`)
Hierarchy and fields (07-src.md:395-529):

```python
class ClaudeSDKError(Exception): ...
class CLIConnectionError(ClaudeSDKError): ...
class CLINotFoundError(CLIConnectionError):
    def __init__(self, message: str = "Claude Code not found", cli_path: str | None = None): ...
class ProcessError(ClaudeSDKError):
    def __init__(self, message: str, exit_code: int | None = None, stderr: str | None = None): ...
class ResultError(ProcessError): ...  # terminal error result; except ProcessError still catches it
class CLIJSONDecodeError(ClaudeSDKError):
    def __init__(self, line: str, original_error: Exception): ...
class MessageParseError(ClaudeSDKError):
    def __init__(self, message: str, data: dict[str, Any] | None = None): ...
```

`ResultError` carries `subtype`, `errors` (normalized via `_normalize_result_errors`, which tolerates a bare string and drops non-string/blank entries), `result`, `api_error_status`, `terminal_reason`, `session_id`, `data`, plus inherited `exit_code` (07-src.md:436-511).

## Entry points (`query.py`, `client.py`, `_internal/client.py`)
`query()` signature (07-src.md:4611-4616):

```python
async def query(
    *,
    prompt: str | AsyncIterable[dict[str, Any]],
    options: ClaudeAgentOptions | None = None,
    transport: Transport | None = None,
) -> AsyncIterator[Message]:
```

`query()` is unidirectional/stateless with no interrupts; `ClaudeSDKClient` is bidirectional/stateful with interrupts and session management (07-src.md:4618-4642). On a custom transport, CLI-flag options (`model`, `cwd`, permission mode, tools) are not applied and store-backed resume is skipped (07-src.md:4663-4670).

`ClaudeSDKClient.__init__(options=None, transport=None)`: a custom `Transport` replaces the subprocess transport and its CLI-flag options are not applied (07-src.md:4373-4397). `connect(prompt=None)` auto-connects with an empty async iterable when no prompt is given, fails fast on invalid session-store combos, materializes store-backed resume (skipped for custom transports), and reuses `disconnect()` ordering on post-spawn failure (07-src.md:4399-4445). `_connect_inner()` configures `can_use_tool`, extracts `type == "sdk"` MCP servers, derives `initialize_timeout` from `CLAUDE_CODE_STREAM_CLOSE_TIMEOUT` (floor 60s), forwards agents/skills/prompt flags into `Query`, and sends a string prompt via `transport.write()` or streams an async iterable (07-src.md:4447-4564).

`InternalClient.process_query(prompt, options, transport=None)` validates session-store options, materializes resume only when no custom transport is given, and guarantees the temp `CLAUDE_CONFIG_DIR` (holding a `.credentials.json` copy) is removed on every exit path after the inner generator is explicitly `aclose()`d (07-src.md:925-962). `_process_query_inner()` always constructs `Query(is_streaming_mode=True)`, sends agents via the initialize request, stamps string prompts with `stamp_user_message()`, and yields `parse_message(data)` results (07-src.md:964-1102).

## Control protocol (`_internal/query.py`)
`Query.__init__` exact parameters (07-src.md:1555-1574):

```python
def __init__(
    self,
    transport: Transport,
    is_streaming_mode: bool,
    can_use_tool: Callable[[str, dict[str, Any], ToolPermissionContext],
        Awaitable[PermissionResultAllow | PermissionResultDeny]] | None = None,
    hooks: dict[str, list[dict[str, Any]]] | None = None,
    sdk_mcp_servers: dict[str, "McpServer"] | None = None,
    initialize_timeout: float = 60.0,
    agents: dict[str, dict[str, Any]] | None = None,
    exclude_dynamic_sections: bool | None = None,
    system_prompt_snapshot: bool | None = None,
    skills: list[str] | Literal["all"] | None = None,
    forward_subagent_text: bool = False,
    verbatim_prompts: bool = False,
    run_end_ceiling_ms: int = DEFAULT_RUN_END_CEILING_MS,
):
```

Run-end ceiling (07-src.md:1452-1480): `DEFERRING_TASK_TYPES = frozenset({"local_agent", "local_workflow"})`; `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` defaults to `600_000` ms, `0` means no limit, non-integer or negative falls back to the default; the honored maximum is `2**31 - 1`. `_error_result_text()` prefers `errors[]`, then `result`, then non-`"success"` subtype, then HTTP status (07-src.md:1483-1508). `_convert_hook_output_for_cli()` maps `async_` → `async` and `continue_` → `continue` (07-src.md:1511-1527). `stamp_user_message()` returns the message unchanged unless `verbatim_prompts` is on, in which case it copies it with `client_composed: True` (07-src.md:1530-1541).

## Transport (`transport/__init__.py`, `transport/subprocess_cli.py`)
`Transport` ABC methods: `connect()`, `write(data: str)`, `read_messages()`, `close()`, `is_ready()`, `end_input()`; `close()` runs inside a shielded anyio cancel scope so implementations must bound their own awaits (07-src.md:3918-3993).

`SubprocessCLITransport.__init__(prompt, options)` always uses streaming mode internally, resolves `cli_path`/`cwd` from options, and caps buffering at `options.max_buffer_size or 1MB` (07-src.md:4229-4255). Stdout parsing: `_LineFramer.push()` reassembles newline-split lines without stripping chunk seams; `_parse_stdout_line()` returns `None` for blank/non-JSON lines and raises `SDKJSONDecodeError` on corrupt JSON-looking lines (07-src.md:4165-4223). Skill-name validation rejects non-list/non-`"all"` values, surrogates, edge whitespace, `()`, commas, control chars, BOM, `"*"`, wildcard suffixes, leading `/`, and bad backslashes (07-src.md:4084-4162). Live CLI processes are tracked in `_ACTIVE_CHILDREN` and `SIGTERM`ed via `atexit` on parent exit (07-src.md:4056-4070).

## MCP compatibility and bridge (`_mcp_compat.py`, `sdk_mcp_bridge.py`, `_task_compat.py`)
`_mcp_compat` is the only module allowed to branch on mcp version: `MCP_MAJOR = 2 if hasattr(mcp.types, "jsonrpc_message_adapter") else 1` (07-src.md:540-576). It provides `parse_jsonrpc(message, respond)` (decodes raw JSON-RPC; ends client-cancelled requests with `{"code": -32800, "message": "Request cancelled"}`), `dump_jsonrpc(message)`, `can_cancel_requests(server)`, and `build_tool_server(name, version, tools, run_tool)` (07-src.md:595-693).

`SdkMcpBridge` connects the CLI's `mcp_message` control requests to one real `mcp.server.Server` over in-memory streams: one bridge per configured SDK server per `Query`, one session started by the first message; server-initiated notifications are dropped and non-`ping` requests are refused with `-32601`; a server that dies after a good handshake stays down for the rest of the query (07-src.md:1677-1728). `SHUTDOWN_GRACE_SECONDS = 5.0` bounds session teardown (07-src.md:1719-1723).

`spawn_detached(coro)` dispatches via sniffio to `loop.create_task()` on asyncio or `trio.lowlevel.spawn_system_task` with a per-task `CancelScope` on trio, returning a `TaskHandle` with `cancel()`, `done()`, `add_done_callback()`, `wait()`; unsupported backends close the coroutine and raise `RuntimeError` (07-src.md:699-886).

## Message parsing (`message_parser.py`)
`parse_message(data)` routes `system` messages with `subtype` `hook_started`/`hook_response` to `HookEventMessage` (resolving the event name from `hook_event`/`hook_name`/`hook_event_name`), then matches `user` (text/`tool_use`/`tool_result` blocks), `assistant` (text/`thinking`/`tool_use`/`tool_result`/`server_tool_use`/`advisor_tool_result`), and `system` subtypes (`task_started`, `task_progress`, `task_notification`, `task_updated`) before other message kinds (07-src.md:1157-1378).

## Sessions (listing, store, summary, resume, import, mutations, mirror)
On-disk listing (`sessions.py`) scans `~/.claude/projects/<sanitized-cwd>/` for `.jsonl` files using stat plus head/tail reads without full parsing (07-src.md:3306-3310). Key constants/helpers: `LITE_READ_BUF_SIZE = 65536`, `_STORE_LIST_LOAD_CONCURRENCY = 16`, `MAX_SANITIZED_LENGTH = 200`, `_validate_uuid()`, `_sanitize_path()` (non-alphanumerics to `-`, hash suffix past 200 chars), `_get_projects_dir(env_override)` honoring `CLAUDE_CONFIG_DIR` (07-src.md:3337-3446).

`InMemorySessionStore` keys entries by `project_key/session_id[/subpath]` with strictly monotonic millisecond mtimes; main-transcript `append()` folds an incremental summary sidecar; main `delete()` cascades to subkeys while subpath delete is targeted; test helpers are `get_entries()`, `size`, `clear()` (07-src.md:2846-2965). `file_path_to_session_key(file_path, projects_dir)` maps main vs `subagents/...` transcripts to keys and returns `None` outside `projects_dir` (07-src.md:2968-3013).

`fold_session_summary(prev, key, entries)` keeps an append-incremental `SessionSummaryEntry` sidecar (set-once/last-wins, never called for subpaths); `mtime` is left at `0` for new sessions for the adapter to stamp with storage write time (07-src.md:3180-3213). Last-wins mapping: `customTitle→custom_title`, `aiTitle→ai_title`, `lastPrompt→last_prompt`, `summary→summary_hint`, `gitBranch→git_branch`; empty/absent `tag` clears it (07-src.md:3096-3104, 07-src.md:3244-3256). `summary_entry_to_sdk_info()` returns `None` for sidechains or summary-less sessions and sets `file_size=None` for stores (07-src.md:3260-3300).

`materialize_resume_session(options)` returns `None` when no store/resume is needed and otherwise writes store entries to a temp `projects/<key>/<id>.jsonl` plus auth files and subagent transcripts, returning `MaterializedResume(config_dir, resume_session_id, cleanup)`; `apply_materialized_options()` repoints `CLAUDE_CONFIG_DIR`, `resume`, and clears `continue_conversation`; `build_mirror_batcher()` resolves `projects_dir` to the temp dir when materialized, with `flush_mode="eager"` zeroing pending thresholds (07-src.md:2544-2686).

`import_session_to_store(session_id, store, *, directory=None, include_subagents=True, batch_size=500)` replays on-disk JSONL (plus `subagents/**` transcripts and `.meta.json` sidecars as `agent_metadata` entries) into `store.append()` keyed by the on-disk project directory name (07-src.md:1983-2072).

| Mutation | Effect |
|---|---|
| `rename_session(session_id, title, directory=None)` | Appends `{"type": "custom-title", "customTitle": ..., "sessionId": ...}`; last entry wins; blank titles rejected (07-src.md:2174-2230) |
| `tag_session(session_id, tag, directory=None)` | Appends `{"type": "tag", ...}`; `None` clears via empty-string entry; Unicode-sanitized (07-src.md:2233-2300) |
| `delete_session(session_id, directory=None)` | Hard-deletes `<id>.jsonl` plus sibling `<id>/` subagent dir (07-src.md:2303-2350) |
| `fork_session(session_id, directory=None, up_to_message_id=None, title=None)` | Copies transcript with UUID remapping into a new `ForkSessionResult(session_id)`; derives title from custom/AI/first-prompt; drops undo history (07-src.md:2353-2466) |

Each has a `*_via_store` async `SessionStore` variant (07-src.md:2197-2426). `validate_session_store_options()` raises when `continue_conversation` without `resume` lacks `list_sessions()`, or when `session_store` is combined with `enable_file_checkpointing` (07-src.md:3036-3063).

`TranscriptMirrorBatcher` buffers CLI `transcript_mirror` frames and flushes on `result` or when pending exceeds `MAX_PENDING_ENTRIES = 500` / `MAX_PENDING_BYTES = 1 MiB`; failed batches retry `MIRROR_APPEND_MAX_ATTEMPTS = 3` times (backoff `0.2s, 0.8s`) except timeouts (`SEND_TIMEOUT_SECONDS = 60.0`); failures report via `on_error` and never raise (07-src.md:3687-3905).

## Types (`types.py`) and testing (`testing/`)
`types.py` defines `PermissionMode` (`"default"`, `"acceptEdits"`, `"plan"`, `"bypassPermissions"`, `"dontAsk"`, `"auto"`), `SdkBeta`, `SettingSource`, `EffortLevel`, system-prompt shapes (`SystemPromptPreset` with `exclude_dynamic_sections`/`snapshot`, `SystemPromptCustom`, `SystemPromptFile`), `AgentDefinition` (with `description`, `prompt`, `tools`, `disallowedTools`, `model`, `skills`, `mcpServers`, `effort`, `permissionMode`, and more), permission-update dataclasses with `to_dict()`/`from_dict()` wire mapping (`toolName`/`ruleContent`), `ToolPermissionContext`, `PermissionResultAllow`/`PermissionResultDeny`, `CanUseTool`, and hook input/output types (07-src.md:5064-5369).

`testing/session_store_conformance.py` exposes `run_session_store_conformance(make_store, *, skip_optional=frozenset())` asserting 14 adapter contracts (append/load ordering, unknown-key `None`, subpath independence, project isolation, optional `list_sessions`/`list_session_summaries`/`delete`/`list_subkeys` semantics including mtime clock alignment and opaque summary `data` round-trip) (07-src.md:4752-4839, 07-src.md:4888-5035).

> Note: this chunk truncates `__init__.py` (16105 more characters at 07-src.md:373), `_internal/query.py` (44747 more at 07-src.md:1671), `_internal/sdk_mcp_bridge.py` (5337 more at 07-src.md:1949), `_internal/session_mutations.py` (22442 more at 07-src.md:2481), `_internal/session_resume.py` (12107 more at 07-src.md:2814), `_internal/sessions.py` (59408 more at 07-src.md:3681), `_internal/transport/subprocess_cli.py` (43517 more at 07-src.md:4293), `client.py` (14944 more at 07-src.md:4595), `_internal/message_parser.py` continuation (4793 more at 07-src.md:1393), `testing/session_store_conformance.py` (1723 more at 07-src.md:5035), and `types.py` (93866 more at 07-src.md:5381); contents past those cut points are not covered here.

**Covers:** `src/claude_agent_sdk/__init__.py`, `src/claude_agent_sdk/_bundled/.gitignore`, `src/claude_agent_sdk/_cli_version.py`, `src/claude_agent_sdk/_errors.py`, `src/claude_agent_sdk/_internal/__init__.py`, `src/claude_agent_sdk/_internal/_mcp_compat.py`, `src/claude_agent_sdk/_internal/_task_compat.py`, `src/claude_agent_sdk/_internal/client.py`, `src/claude_agent_sdk/_internal/message_parser.py`, `src/claude_agent_sdk/_internal/query.py`, `src/claude_agent_sdk/_internal/sdk_mcp_bridge.py`, `src/claude_agent_sdk/_internal/session_import.py`, `src/claude_agent_sdk/_internal/session_mutations.py`, `src/claude_agent_sdk/_internal/session_resume.py`, `src/claude_agent_sdk/_internal/session_store.py`, `src/claude_agent_sdk/_internal/session_store_validation.py`, `src/claude_agent_sdk/_internal/session_summary.py`, `src/claude_agent_sdk/_internal/sessions.py`, `src/claude_agent_sdk/_internal/transcript_mirror_batcher.py`, `src/claude_agent_sdk/_internal/transport/__init__.py`, `src/claude_agent_sdk/_internal/transport/subprocess_cli.py`, `src/claude_agent_sdk/_version.py`, `src/claude_agent_sdk/client.py`, `src/claude_agent_sdk/query.py`, `src/claude_agent_sdk/testing/__init__.py`, `src/claude_agent_sdk/testing/session_store_conformance.py`, `src/claude_agent_sdk/types.py`
