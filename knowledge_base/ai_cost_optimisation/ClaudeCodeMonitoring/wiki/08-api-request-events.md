> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# API Request/Response Body Events and Other Event Schemas

**In one sentence:** This chunk finishes the API request event's category fields and then defines the raw API body events (request and response), tool decision, permission mode changed, auth, and MCP server connection events, with their attributes and version requirements.

## Key points
- `has_category` is true only when the API response carried a `stop_details.category` of "cyber", "bio", "frontier_llm", or "reasoning_extraction"; it is absent when `server_fallback_hop` is true, because hop blocks carry no `stop_details`.
- The `category` value itself is exported only when `OTEL_LOG_TOOL_DETAILS=1` is set and `has_category` is true.
- `claude_code.api_request_body` and `claude_code.api_response_body` are logged only when `OTEL_LOG_RAW_API_BODIES` is set. Inline mode (`=1`) truncates bodies at 60 KB by default; file mode (`=file:<dir>`) writes untruncated bodies to files and emits `body_ref`.
- Since Claude Code v2.1.274, `request_body_id` pairs a response with the exact request attempt that produced it, and `message.id` / `message.uuid` link a transcript message to its bodies. In file mode an `index.jsonl` is also appended per successful response.
- `claude_code.tool_decision` always carries `tool_source` ("builtin", "mcp", "sdk_host_builtin_mcp"; v2.1.214+) and a `source` showing where the decision came from: "config", "hook", "user_permanent", "user_temporary", "user_abort", "user_reject".
- In the interactive CLI, "user_permanent", "user_temporary" and "user_reject" are emitted only for the user's choice itself; later matches emit "config". In Agent SDK or `-p` sessions, later matches emit the user_* value too.
- `claude_code.permission_mode_changed` has `from_mode`, `to_mode`, and `trigger` ("shift_tab", "exit_plan_mode", "auto_gate_denied", "auto_opt_in"); `claude_code.auth` and `claude_code.mcp_server_connection` log login/logout results and MCP connection status.

---

## API request event: category attributes
- **has_category**: true when the API response carried a `stop_details.category` of "cyber", "bio", "frontier_llm", or "reasoning_extraction". False when no category or a value outside that set. Absent when `server_fallback_hop` is true.
- **has_explanation**: true when the response carried a `stop_details.explanation`, otherwise false. Absent when `server_fallback_hop` is true.
- **category**: the `stop_details.category` value; one of the four above. Only present when `OTEL_LOG_TOOL_DETAILS=1` and `has_category` is true.
- **agent.name, skill.name, plugin.name, marketplace.name, mcp_server.name, mcp_tool.name**: skill, plugin, agent, and MCP attribution for the request. See Cost counter for definitions and redaction behavior.

## API request body event
Event name `claude_code.api_request_body`. Logged for each API request attempt when `OTEL_LOG_RAW_API_BODIES` is set. One event per attempt, so retries with adjusted parameters each produce their own event.

| Attribute | Meaning |
|---|---|
| event.name | "api_request_body" |
| event.timestamp | ISO 8601 timestamp |
| event.sequence | per-process counter for ordering events |
| body | JSON-serialized Messages API request parameters (system prompt, messages, tools), truncated at the content limit (60 KB by default). Extended-thinking content in prior assistant turns is redacted. Inline mode only (`=1`) |
| body_ref | Absolute path to `<dir>/<uuid>.request.json` with the untruncated body. File mode only (`=file:<dir>`) |
| body_length | Untruncated length. UTF-8 bytes in file mode, UTF-16 code units when `=1` |
| body_truncated | "true" when inline truncation occurred. Absent in file mode and when no truncation |
| model | Model identifier from the request parameters |
| query_source | Subsystem that issued the request (for example, "compact") |
| request_body_id | UUID identifying this attempt's request body; the successful attempt's `api_response_body` carries the same value. Requires v2.1.274+ |

## API response body event
Event name `claude_code.api_response_body`. Logged for each successful API response when `OTEL_LOG_RAW_API_BODIES` is set. In file mode Claude Code also appends one JSON line to `<dir>/index.jsonl` per successful response with fields `timestamp`, `session_id`, `query_source`, `model`, `request_id`, `message_id`, `message_uuid`, `request_file`, `response_file`, so you can find the files behind a transcript message without querying your telemetry backend. The index file requires v2.1.274+.

| Attribute | Meaning |
|---|---|
| event.name / event.timestamp / event.sequence | as above |
| body | JSON-serialized Messages API response (id, content blocks, usage, stop reason), truncated at 60 KB by default. Extended-thinking content is redacted. Inline mode only |
| body_ref | Path to `<dir>/<request_id>.response.json`. File mode only |
| body_length, body_truncated | same semantics as the request event |
| model, query_source | model identifier; subsystem that issued the request |
| request_id | API request ID, such as "req_011..." |
| request_body_id | the `request_body_id` of the request event this response answers (v2.1.274+) |
| message.id | Message ID assigned by the API, the `id` of the response body (v2.1.274+) |
| message.uuid | UUID of the response's final transcript entry; with `request_body_id` it links a transcript message to its request and response bodies (v2.1.274+) |

## Tool decision event
Event name `claude_code.tool_decision`. Logged when a tool permission decision is made (accept/reject).

- **tool_name**: for example "Read", "Edit", "Write", "NotebookEdit".
- **tool_use_id**: unique per invocation; matches the `tool_use_id` passed to hooks, so OTel events can be correlated with hook-captured data.
- **decision**: "accept" or "reject".
- **tool_source** (always present; v2.1.214+): "builtin" (the CLI's own tools); "mcp" (MCP servers generally); "sdk_host_builtin_mcp" (an in-process server built into Claude Desktop itself, in a session Claude Desktop owns, i.e. started from entrypoints `claude-desktop`, `claude-desktop-3p`, or `local-agent` and not a nested child; nested sessions, including ones Claude Code spawns, report these servers as "mcp").

**source values:**

| Value | Meaning |
|---|---|
| "config" | Decided automatically without prompting: project settings, allow/deny rules in personal settings, enterprise managed policy, `--allowedTools`/`--disallowedTools`, the active permission mode, a session-scoped grant from an earlier prompt in the same interactive CLI session, or an inherently safe tool. The event doesn't say which matched. Also reported when the permission prompt request itself fails (e.g. invalid result from `canUseTool` or `--permission-prompt-tool`, or input stream closing while pending). Before v2.1.216 these failures were "user_reject" |
| "hook" | A PreToolUse or PermissionRequest hook returned the decision |
| "user_permanent" | User chose "Yes, and don't ask again for …", saving an allow rule to personal settings. Interactive CLI: only for that choice; later matches emit "config". Agent SDK / `-p`: both choice and later matches. Treated as accept |
| "user_temporary" | User chose "Yes" (one-time) or a session-long grant on a file edit/read prompt. Interactive CLI: only for the choice; later matches emit "config". Agent SDK / `-p`: both. Treated as accept |
| "user_abort" | User dismissed the prompt without answering. In SDK and `-p` sessions this includes interrupting the turn while a `canUseTool` or `--permission-prompt-tool` request is pending (before v2.1.216 reported as "user_reject"). Treated as reject |
| "user_reject" | User chose "No". Interactive CLI: only for that choice; deny rules in personal settings emit "config". SDK / `-p`: deny-rule matches emit "user_reject". Treated as reject |

- **tool_parameters** (when `OTEL_LOG_TOOL_DETAILS=1`): JSON string of tool-specific parameters, same shape as the Tool result event minus post-execution fields such as `git_commit_id`. May differ from `tool_result` for an accepted call if the decision rewrites input via `updatedInput`. Use it to see which command was rejected.
- For "sdk_host_builtin_mcp" tools, `mcp_server_name` and `mcp_tool_name` are included even when `OTEL_LOG_TOOL_DETAILS` is off, because the host defines these names. For user-configured MCP servers, `tool_name` is always the literal "mcp_tool", and server/tool names appear only in `tool_parameters` with the flag on; argument content requires the flag everywhere. (v2.1.214+)
- Bash tool: `bash_command`, `full_command`, `timeout`, `description`, `dangerouslyDisableSandbox`. The desktop app's workspace bash tool also reports `tool_name` as Bash but includes only `bash_command`, `full_command`, `timeout`.
- MCP tools: `mcp_server_name`, `mcp_tool_name`. Skill tool: `skill_name`. Agent tool or legacy Task tool: `subagent_type`.

## Permission mode changed event
Event name `claude_code.permission_mode_changed`. Logged when the permission mode changes, for example from Shift+Tab cycling, exiting plan mode, or an auto mode gate check.
- **from_mode**: previous mode, e.g. "default", "plan", "acceptEdits", "auto", "bypassPermissions".
- **to_mode**: the new mode.
- **trigger**: "shift_tab", "exit_plan_mode", "auto_gate_denied", or "auto_opt_in". Absent when the transition originates from the SDK or bridge.

## Auth event
Event name `claude_code.auth`. Logged when /login or /logout completes.
- **action**: "login" or "logout"; **success**: "true" or "false"; **auth_method**: such as "oauth".
- **error_category**: categorical error kind on failure; the raw error message is never included.
- **status_code**: HTTP status code as a string when the action failed with an HTTP error.

## MCP server connection event
Event name `claude_code.mcp_server_connection`. Logged when an MCP server connects, disconnects, or fails to connect.
- **status**: "connected", "failed", or "disconnected".
- **transport_type**: "stdio", "sse", or "http".
- **server_scope**: "user", "project", or "local".
- **duration_ms**: connection attempt duration; **error_code**: on failure.
- **is_plugin**: true when provided by a plugin.
- **plugin_id_hash** (when `is_plugin` is true): stable hash of plugin name and marketplace, for grouping without exposing the name; computed as described under the plugin loaded event.

All of these events also carry the standard attributes plus `event.name`, `event.timestamp`, and `event.sequence` (per-process ordering counter).

**Covers:** end of the API request event (has_category … mcp_tool.name) through the MCP server connection event (plugin_id_hash)
