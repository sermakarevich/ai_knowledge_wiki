> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tool Span Attributes, Content Gating and Dynamic Headers

**In one sentence:** Claude Code's `claude_code.tool` spans carry Bash classification, timing, agent/workflow identity and (only when gated by `OTEL_LOG_TOOL_DETAILS` / `OTEL_LOG_TOOL_CONTENT`) file paths, commands and tool output, while a headers helper script can supply refreshing auth headers for the OTLP exporter.

## Key points
- Bash calls get `bash_command_class` (fixed category such as `vcs` or `package_manager`; `other` outside the list, `unparsed` if the line can't be parsed) and `bash_argv0` (such as `git` or `npm`; `other` outside the list); both need Claude Code v2.1.268 or later.
- `duration_ms` on the tool span is wall-clock time including permission wait and execution; `claude_code.tool.blocked_on_user` and `claude_code.tool.execution` split it into permission wait and tool-body run time.
- Subagent identity is carried by `agent_id` (absent on the main session) and `parent_agent_id` (absent for the main session and for agents spawned directly from it); workflow runs add `workflow.run_id` (prefixed `wf_`) and `workflow.name` (user-authored names replaced with `custom` unless `OTEL_LOG_TOOL_DETAILS` is set).
- `tool_use_id` (same value as `gen_ai.tool.call.id`) matches the `tool_result` and `tool_decision` events and hook payloads, so a span can be joined to those records.
- With `OTEL_LOG_TOOL_CONTENT=1`, Read and Bash calls can record a `tool.output` span event; Edit and Write only with `OTEL_LOG_TOOL_DETAILS=1` as well; MCP tools, WebFetch and WebSearch record it on v2.1.283 or later. Attributes are truncated at 60 KB by default.
- The `claude_code.hook` span and the content attributes (`new_context`, `system_reminders`, `tool_input`, `response.model_output` and so on) appear only under detailed beta tracing (`ENABLE_BETA_TRACING_DETAILED=1` plus `BETA_TRACING_ENDPOINT`) and are not part of the stable span schema.
- `otelHeadersHelper` runs a script that prints JSON headers, at startup and every 29 minutes by default (`CLAUDE_CODE_OTEL_HEADERS_HELPER_DEBOUNCE_MS`); if it fails, nothing is exported until it works again.
- Dynamic headers apply only to `http/protobuf` and `http/json`; `grpc` uses only static `OTEL_EXPORTER_OTLP_HEADERS` and its per-signal variants.

---

## Span attributes on `claude_code.tool`

| Attribute | Description | Gate |
|---|---|---|
| `bash_command_class` | Bash only: category of the first program from a fixed list (`vcs`, `package_manager`); `other` / `unparsed`. v2.1.268+ | |
| `bash_argv0` | Bash only: first program if on the list (`git`, `npm`); `other` otherwise. v2.1.268+ | |
| `duration_ms` | Wall-clock duration including permission wait and execution | |
| `result_tokens` | Approximate token size of the tool result | |
| `agent_id` | Subagent or teammate that ran the tool; absent on main session | |
| `parent_agent_id` | Agent that spawned this one; absent for main session and agents spawned directly from it | |
| `workflow.run_id` | Workflow tool run id, prefixed `wf_`; absent if not spawned by a workflow | |
| `workflow.name` | Workflow name; user-authored names become `custom` | `OTEL_LOG_TOOL_DETAILS` |
| `tool_use_id` | The model's tool_use block id; joins to `tool_result`, `tool_decision` and hook payloads | |
| `gen_ai.tool.call.id` | Same as `tool_use_id`; OpenTelemetry GenAI semantic convention | |
| `file_path` | Target path for Read, Edit, Write | `OTEL_LOG_TOOL_DETAILS` |
| `full_command` | Command string for Bash | `OTEL_LOG_TOOL_DETAILS` |
| `skill_name` | Skill name for the Skill tool | `OTEL_LOG_TOOL_DETAILS` |
| `subagent_type` | Subagent type for Agent tool or legacy Task tool | `OTEL_LOG_TOOL_DETAILS` |

## `tool.output` span event

Set `OTEL_LOG_TOOL_CONTENT=1` and Read and Bash calls can record a `tool.output` span event on the `claude_code.tool` span. Edit and Write record one only when `OTEL_LOG_TOOL_DETAILS=1` is also set. That variable isn't scoped to those two tools, so check its row in the configuration table for the arguments it adds elsewhere. MCP tools, WebFetch and WebSearch record it on v2.1.283 or later. The event is written from a tool call's successful return, so a call that raises an error records nothing.

No `tool.output` event is recorded for:
- A call to any tool other than Read, Edit, Write, Bash, WebFetch, WebSearch, and MCP tools
- A Read that returns anything other than file text (an image, a PDF, or a re-read of an unchanged file)
- An Edit or Write call, unless `OTEL_LOG_TOOL_DETAILS=1` is also set
- A WebFetch or WebSearch call moved to the background while it ran so a waiting message could reach Claude (the later result isn't recorded either)

Each attribute is truncated at the content limit (60 KB by default).

| Attribute | Description | Gate |
|---|---|---|
| `content` | Text the Read tool returned, or the text a Write call was asked to write | `OTEL_LOG_TOOL_DETAILS` for Write |
| `output` | Bash: combined output, stderr interleaved into stdout. MCP/WebFetch/WebSearch: text blocks joined by newlines, images or documents replaced by a placeholder such as `[image]` | |
| `diff` | Structured patch the Edit tool applied | `OTEL_LOG_TOOL_DETAILS` |
| `file_path` | Target path for Read, Edit, Write (repeats the span attribute) | `OTEL_LOG_TOOL_DETAILS` |
| `bash_command` | Command string for Bash | `OTEL_LOG_TOOL_DETAILS` |

The parent span's `tool_name` attribute tells you which tool an event came from. A truncated attribute is accompanied by `<attribute>_truncated` and `<attribute>_original_length`.

## Child spans

**`claude_code.tool.blocked_on_user`**

| Attribute | Description |
|---|---|
| `duration_ms` | Time spent waiting for the permission decision |
| `decision` | `accept` or `reject` |
| `source` | Decision source, matching the Tool decision event |

**`claude_code.tool.execution`**

| Attribute | Description | Gate |
|---|---|---|
| `duration_ms` | Time spent running the tool body | |
| `tool_use_id` | Same as on the parent `claude_code.tool` span | |
| `gen_ai.tool.call.id` | Same as `tool_use_id` | |
| `success` | `true` or `false` | |
| `error` | Error category string such as `Error:ENOENT` or `ShellError`; full error message when the gate is set | `OTEL_LOG_TOOL_DETAILS` |
| `error_class` | Error category in identifier form (characters other than letters, digits, underscores replaced by `_`, e.g. `Error_ENOENT`); carries the category even when `error` carries the full message. v2.1.268+ | |

**`claude_code.hook`** appears only when detailed beta tracing is active: `ENABLE_BETA_TRACING_DETAILED=1` and `BETA_TRACING_ENDPOINT`, a pair that also changes where logs and traces go. Set the pair in shell, user settings or managed settings; both are ignored in project and local settings. `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA` alone doesn't produce it. In interactive CLI sessions, your organization must also be allowlisted; Agent SDK and non-interactive `-p` sessions don't require allowlisting.

| Attribute | Description | Gate |
|---|---|---|
| `hook_event` | Hook event type, such as `PreToolUse` | |
| `hook_name` | Full hook name, such as `PreToolUse:Write` | |
| `num_hooks` | Number of matching hook commands executed | |
| `hook_definitions` | JSON-serialized hook configuration | `OTEL_LOG_TOOL_DETAILS` |
| `duration_ms` | Wall-clock duration of all matching hooks | |
| `num_success` | Hooks completed successfully | |
| `num_blocking` | Hooks that returned a blocking decision | |
| `num_non_blocking_error` | Hooks that failed without blocking | |
| `num_cancelled` | Hooks cancelled before completion | |

## Content attributes under detailed beta tracing

Content-bearing attributes such as `new_context`, `system_reminders`, `system_prompt_preview`, `user_system_prompt`, `tool_input` and `response.model_output` are emitted only when detailed beta tracing is active. They are not part of the stable span schema. Values longer than the content limit (60 KB by default) are truncated.

| Attribute | Span | Description | Gate |
|---|---|---|---|
| `new_context` | `claude_code.interaction` | The user prompt | `OTEL_LOG_USER_PROMPTS` |
| `new_context` | `claude_code.llm_request` | New user messages and tool results sent with the request | `OTEL_LOG_USER_PROMPTS` |
| `system_reminders` | `claude_code.llm_request` | Text of the system reminders among the request's new messages | `OTEL_LOG_USER_PROMPTS` |
| `system_prompt_preview` | `claude_code.llm_request` | First 500 characters of the complete system prompt | `OTEL_LOG_USER_PROMPTS` |
| `user_system_prompt` | `claude_code.llm_request` | Only the system prompt text you provide via the `systemPrompt` SDK option or `--system-prompt` / `--append-system-prompt`; emitted once per session | `OTEL_LOG_USER_PROMPTS` |
| `response.model_output` | `claude_code.llm_request` | Text of the model's response | `OTEL_LOG_USER_PROMPTS` |
| `new_context` | `claude_code.tool` | The tool call's result, whatever the tool | `OTEL_LOG_TOOL_CONTENT` |
| `tool_input` | `claude_code.tool` | The tool call's serialized input | `OTEL_LOG_TOOL_DETAILS` |

Under detailed beta tracing with `OTEL_LOG_USER_PROMPTS=1`, Claude Code also emits a `claude_code.system_prompt` event with the complete system prompt, truncated at the content limit. It arrives the first time a session sends each distinct system prompt, and again after compaction.

## Dynamic headers

For enterprise environments that require dynamic authentication, configure a script to generate headers dynamically. Dynamic headers apply only to the `http/protobuf` and `http/json` protocols. With `grpc`, Claude Code uses only the static headers variables, `OTEL_EXPORTER_OTLP_HEADERS` and its per-signal variants.

**Settings configuration** (`.claude/settings.json`):

```json
{ "otelHeadersHelper": "/path/to/generate-otel-headers.sh" }
```

The value can be a path to an executable file (including a path with spaces) or a shell command line with arguments. On Windows the value always runs through the shell, so quote a path containing spaces inside the JSON value.

**Script requirements:** the script must output valid JSON with string key-value pairs representing HTTP headers:

```bash
#!/bin/bash
# Example: Multiple headers
echo "{\"Authorization\": \"Bearer $(get-token.sh)\", \"X-API-Key\": \"$(get-api-key.sh)\"}"
```

If the helper fails or prints output that doesn't meet these requirements, exports fail and your telemetry backend receives nothing from the session until the helper works again. Failure is reported in:
- A warning notification in interactive sessions, `otelHeadersHelper failed; telemetry is not being exported`, shown once per session when the helper first fails
- `/status` output
- The debug log, with `--debug` or after `/debug`
- stderr, in non-interactive sessions started with `-p`

**Refresh behavior:** the helper runs at startup and periodically thereafter to support token refresh. By default it runs every 29 minutes; customize with `CLAUDE_CODE_OTEL_HEADERS_HELPER_DEBOUNCE_MS`.

## Multi-team organization support

Organizations with multiple teams or departments can add custom attributes to distinguish groups using the `OTEL_RESOURCE_ATTRIBUTES` environment variable (the chunk ends here; the example follows in the next chunk).

**Covers:** `bash_command_class` attribute through the start of "Multi-team organization support" (tool span attributes, `tool.output` event, child spans, detailed beta tracing content, dynamic headers)
