> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tracing Prompts and Activity (Event Schemas)

**In one sentence:** Filtering events by one `prompt.id` shows everything a single prompt triggered, and the correlation keys (`event.sequence`, `message.uuid`, `request_id`, `tool_use_id`) plus the schemas of the user_prompt, assistant_response, tool_result, api_request, api_error and api_refusal events let you order, join and cost that activity.

## Key points
- Filtering by one `prompt.id` returns the `user_prompt` event, all `api_request` events and all `tool_result` events that happened while that prompt was processed.
- `event.sequence` starts at 0 each time a Claude Code process starts and keeps counting across `/clear` (which assigns a new `session.id`); on resume without forking, a later event can carry a lower or repeated value, so sort by `event.timestamp` and use `event.sequence` only to break ties.
- Message-level joins use `message.uuid` (user_prompt, assistant_response, api_response_body), `request_id` (API events; `requestId` on transcript assistant entries) and `tool_use_id` (tool_result, tool_decision). The transcript format is internal and version-specific, so these joins can break on any release.
- Prompt and response text are redacted by default: `OTEL_LOG_USER_PROMPTS=1` includes prompts; `OTEL_LOG_ASSISTANT_RESPONSES=1` includes responses (truncated at 60 KB); `OTEL_LOG_TOOL_DETAILS=1` adds tool parameters, inputs, errors and git commit identity.
- `api_request` carries cost (`cost_usd`, `cost_usd_micros`), token counts (input excludes cache reads/writes; plus output, cache_read, cache_creation), `speed` (fast/normal) and `effort` (low to max), so cost can be sliced by model, mode and subsystem (`query_source`).
- `tool_result` is emitted only after a tool runs, so `decision_type` is always "accept"; rejected calls produce only a tool decision event.
- `api_error` includes `attempt` (1 = no retries) and `client_request_id`, which exists even when a timeout never produced a server `request_id`.
- Refusals arrive on a successful stream, so `api_error` does not fire; the separate `api_refusal` event covers them, with `server_fallback_hop` marking refusals already retried on another model.

---

## Tracing a single prompt
Filter events by a specific `prompt.id` to get the `user_prompt` event, any `api_request` events and any `tool_result` events that occurred while processing that prompt.

### Event ordering (`event.sequence`)
- Starts at 0 each time a Claude Code process starts, counts up for the life of the process.
- Keeps counting across `/clear`, which assigns a new `session.id`.
- Resuming a session without forking: the session keeps its `session.id` but takes `event.sequence` values from the resuming process, so within one session a later event can carry a lower value than an earlier one, or repeat one.
- To order a session's events: sort by `event.timestamp`, use `event.sequence` for events sharing a timestamp.

### Message-level reconstruction keys
Each event class carries a key matching a field in the session transcript. The transcript entry format is internal and changes between versions; "treat the joins as version-specific rather than a stable contract".

| Key | Found on |
|---|---|
| `message.uuid` | `user_prompt`, `assistant_response`, `api_response_body` |
| `request_id` | API events; persisted as `requestId` on transcript assistant entries |
| `tool_use_id` | `tool_result` and `tool_decision` |

## User prompt event
Logged when a prompt is submitted, including turns Claude Code starts on its own. Name: `claude_code.user_prompt`.

- All standard attributes; `event.name: "user_prompt"`; `event.timestamp` (ISO 8601); `event.sequence`
- `prompt_length`: length of the prompt
- `prompt`: content; redacted by default, `OTEL_LOG_USER_PROMPTS=1` includes it
- `prompt_text`: same value and same gate as `prompt`. Backends that store dotted names as nested objects read `prompt.id` as `id` inside an object named `prompt` and can lose the prompt string; read `prompt_text` there. Requires v2.1.287+
- `message.uuid`: UUID of the resulting user message, matching the persisted transcript entry. Absent on command dispatches (zero or many messages). Requires v2.1.214+
- `command_name`: built-in/bundled names (e.g. `compact`, `debug`) emitted as-is; aliases such as `reset` emit as typed; custom, plugin and MCP command names collapse to `custom` or `mcp` unless `OTEL_LOG_TOOL_DETAILS=1`
- `command_source`: `builtin`, `custom` or `mcp`; plugin commands report as `custom`

## Assistant response event
Logged after each API request that returns text content. Only text blocks are included; thinking and tool-use blocks are excluded. Name: `claude_code.assistant_response`.

- Standard attributes, `event.name`, `event.timestamp`, `event.sequence`
- `response_length`: characters
- `response`: truncated at the content limit (60 KB default); `<REDACTED>` by default; `OTEL_LOG_ASSISTANT_RESPONSES=1` includes it. If unset, `OTEL_LOG_USER_PROMPTS` controls it; set `OTEL_LOG_ASSISTANT_RESPONSES=0` to keep responses redacted while prompt logging is on
- `model` (e.g. "claude-sonnet-5"), `request_id`
- `message.uuid`: UUID of the response's final transcript entry (an API response is persisted as one entry per content block; this is the last, which the next turn's `parentUuid` chains from). Requires v2.1.214+
- `query_source`: e.g. `"repl_main_thread"`, `"compact"`, or a subagent name

## Tool result event
Logged when a tool completes. Not emitted if the call was rejected (see Tool decision event). Name: `claude_code.tool_result`.

- Standard attributes, `event.name`, `event.timestamp`, `event.sequence`
- `tool_name`; `tool_use_id` (matches the id passed to hooks, so OTel events can be correlated with hook-captured data)
- `success`: "true" or "false"; `duration_ms`
- `error_type`: e.g. "Error:ENOENT", "ShellError"; `error` (full message, with `OTEL_LOG_TOOL_DETAILS=1`)
- `decision_type`: always "accept"
- `decision_source`: "config", "hook", "user_permanent" or "user_temporary"; the reject-only sources "user_abort" and "user_reject" never appear here
- `tool_input_size_bytes`, `tool_result_size_bytes`, `mcp_server_scope` (MCP tools)
- With `OTEL_LOG_TOOL_DETAILS=1`: `vcs.ref.head.revision` (commit SHA), `vcs.ref.head.name` (branch), `vcs.ref.head.type` (`branch`) for a successful git commit by Bash/PowerShell; name and type omitted on detached HEAD. Requires v2.1.269+
- `tool_parameters` (with `OTEL_LOG_TOOL_DETAILS=1`), JSON string, varies by tool:
  - Bash: `bash_command`, `full_command`, `timeout`, `description`, `dangerouslyDisableSandbox`, plus `git_commit_id` (full SHA when the commit is HEAD of the session's working directory, abbreviated otherwise) and `git_branch` (omitted on detached HEAD)
  - Desktop app workspace Bash (also `Bash`): only `bash_command`, `full_command`, `timeout`
  - MCP tools: `mcp_server_name`, `mcp_tool_name` (for Claude Desktop's built-in servers in Desktop-owned sessions, included even with the flag off; v2.1.214+)
  - Skill: `skill_name`; Agent or legacy Task: `subagent_type`
- `tool_input` (with `OTEL_LOG_TOOL_DETAILS=1`): JSON-serialized arguments; values over 512 characters truncated, whole payload bounded to ~4 K characters; applies to all tools including MCP

## API request event
Logged for each API request to Claude. Name: `claude_code.api_request`.

| Attribute | Meaning |
|---|---|
| `model` | Model used |
| `cost_usd` / `cost_usd_micros` | Estimated cost in USD / in millionths of a dollar (integer) |
| `duration_ms` | Request duration |
| `input_tokens` | Input tokens, excluding cache reads and writes |
| `output_tokens` | Output tokens |
| `cache_read_tokens` | Tokens read from cache |
| `cache_creation_tokens` | Tokens used for cache creation |
| `request_id` | e.g. "req_011..." |
| `client_request_id` | Client UUID sent as `x-client-request-id`; v2.1.214+ |
| `speed` | "fast" or "normal" |
| `query_source` | Issuing subsystem |
| `effort` | "low", "medium", "high", "xhigh" or "max"; absent if no effort level sent (e.g. model lacks support) |
| `agent.name`, `skill.name`, `plugin.name`, `marketplace.name`, `mcp_server.name`, `mcp_tool.name` | Attribution; see Cost counter |

Also includes standard attributes, `event.name`, `event.timestamp`, `event.sequence`.

## API error event
Logged when an API request fails. Name: `claude_code.api_error`.

- Standard attributes, `event.name`, `event.timestamp`, `event.sequence`, `model`
- `error`: message; `status_code`: HTTP code (absent for non-HTTP errors such as connection failures)
- `duration_ms`
- `attempt`: total attempts including the first (1 = no retries)
- `request_id`; `client_request_id` (available even when a timeout or connection error never produced a server `request_id`; v2.1.214+)
- `speed`, `query_source`, `effort`, and the same agent/skill/plugin/marketplace/MCP attribution as `api_request`

## API refusal event
Logged when a request returns `stop_reason: "refusal"`. Refusals arrive on a successful response stream, not as an HTTP error, so `api_error` does not fire. Lets you track refusal frequency and group by the same attributes as `api_request`/`api_error`. Name: `claude_code.api_refusal`.

- Standard attributes, `event.name`, `event.timestamp`, `event.sequence`, `model`, `request_id`, `query_source`, `speed`, `effort`
- `attempt`: retry attempt number, first is 1
- `server_fallback_hop`: `true` when the API's server-side model fallback already retried this refusal on a different model (user did not see it); `false` when the request ended in a refusal. A single turn can emit both a `true` hop event and a later `false` final event when the fallback model also refuses.

**Covers:** from "To trace all activity triggered by a single prompt" through the API refusal event (end of chunk)
