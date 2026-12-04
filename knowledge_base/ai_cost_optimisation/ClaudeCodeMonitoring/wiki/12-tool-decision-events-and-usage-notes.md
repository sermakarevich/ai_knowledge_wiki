> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tool decision events, SIEM mapping, backends and privacy

**In one sentence:** Claude Code's redacted `tool_decision` and `mcp_server_connection` events, a signal-to-event lookup table, a SIEM export config, backend choices, resource attributes and the opt-in `OTEL_LOG_*` privacy flags together tell you what you can monitor and what content leaves the machine (only to the endpoint you configure).

## Key points
- `tool_decision` keeps `tool_source` and redacts `tool_name` to the literal `"mcp_tool"` for user-configured MCP servers, and omits argument content; `tool_source` and the name pair need Claude Code v2.1.214 or later.
- For Claude Desktop's built-in servers, in sessions Claude Desktop owns, `tool_decision` and `tool_result` carry the `mcp_server_name`/`mcp_tool_name` pair even with `OTEL_LOG_TOOL_DETAILS` off (v2.1.214+).
- `mcp_server_connection` omits `server_name` and the error message but keeps `is_plugin`, `plugin_id_hash` and `plugin.name`; non-Anthropic plugin names become `"third-party"`.
- Claude Code emits only the raw event stream; anomaly detection, baselining, cross-session correlation and alerting are the SIEM's job.
- Telemetry export is opt-in. Prompt text, response text, tool details, tool content and raw API bodies are each off by default and enabled by separate flags (`OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_ASSISTANT_RESPONSES`, `OTEL_LOG_TOOL_DETAILS`, `OTEL_LOG_TOOL_CONTENT`, `OTEL_LOG_RAW_API_BODIES`).
- With `OTEL_LOG_TOOL_DETAILS=1`, `tool_input` values over 512 characters are truncated and the total is bounded to ~4 K characters; tool content in spans is truncated at 60 KB per attribute by default.
- `OTEL_LOG_RAW_API_BODIES` is ignored in project and local settings; bodies include the full conversation, so enabling it implies consent to everything the other content flags reveal. Extended-thinking content is always redacted.
- Terminal sessions report `service.name` = `claude-code`; Code tab sessions in Claude Desktop report `claude-code-desktop`, so filters must include both.

---

## Redaction rules for tool and MCP events
- `tool_decision`: keeps `tool_source` and a `tool_name` redacted to the literal `"mcp_tool"` for user-configured servers, omits argument content. For Claude Desktop's built-in servers, in sessions Claude Desktop owns, it also keeps the `mcp_server_name`/`mcp_tool_name` pair inside `tool_parameters`. `tool_source` and the name pair both require v2.1.214 or later.
- `mcp_server_connection`: omits `server_name` and the error message, but keeps `is_plugin`, `plugin_id_hash`, and `plugin.name`, with non-Anthropic plugin names redacted to `"third-party"`, "so plugin-provided servers remain distinguishable without detailed logging".

## Map security questions to events
| Signal | Event | Key attributes |
|---|---|---|
| Tool call allowed or denied, and by what | `tool_decision` | `decision`, `source`, `tool_name`, `tool_parameters` |
| Permission mode escalation | `permission_mode_changed` | `from_mode`, `to_mode`, `trigger` |
| Policy hook blocked an action | `hook_execution_complete` | `hook_event`, `num_blocking` |
| Login, logout, authentication failure | `auth` | `action`, `success`, `error_category` |
| MCP server connect or failure | `mcp_server_connection` | `status`, `server_name`, `is_plugin`, `error_code` |
| Plugin installed and its source | `plugin_installed` | `plugin.name`, `marketplace.name`, `marketplace.is_official` |
| Commands run and files touched | `tool_result` (executed) or `tool_decision` (rejected) with `OTEL_LOG_TOOL_DETAILS=1` | `tool_parameters`; `tool_input` (`tool_result` only) |
| Managed settings sources, policy helper health, why a machine refused to start | `managed_settings_resolved` | `managed_settings.trigger`, `.sources`, `.source_behavior`, `.helper.state`, `error.type`; `managed_settings.settings` and `managed_settings.resolved_sha256` with `OTEL_LOG_MANAGED_SETTINGS=1` |

> "Claude Code emits the raw event stream only. Anomaly detection, baselining, correlation across sessions, and alerting are the responsibility of your SIEM or observability backend."

## Send events to a SIEM
Point `OTEL_EXPORTER_OTLP_LOGS_ENDPOINT` at the SIEM's OTLP receiver, or at an OpenTelemetry Collector that forwards to the SIEM's native ingest API. Managed-settings example (events only, full tool detail for MCP and Bash auditing):

```json
{
  "env": {
    "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
    "OTEL_LOGS_EXPORTER": "otlp",
    "OTEL_LOG_TOOL_DETAILS": "1",
    "OTEL_EXPORTER_OTLP_LOGS_PROTOCOL": "http/protobuf",
    "OTEL_EXPORTER_OTLP_LOGS_ENDPOINT": "https://siem.example.com:4318/v1/logs",
    "OTEL_EXPORTER_OTLP_HEADERS": "Authorization=Bearer your-siem-token"
  }
}
```

To confirm: submit a prompt in a session under this configuration and look for the `claude_code.user_prompt` event. If nothing arrives, start with `claude --debug-file <path>` and check the log for `[3P telemetry]` export errors.

## Backend considerations
| Data | Backend | Good for |
|---|---|---|
| Metrics | Time series databases | Rate calculations, aggregated metrics |
| Metrics | Columnar stores | Complex queries, unique user analysis |
| Metrics | Full-featured observability platforms | Advanced querying, visualization, alerting |
| Events/logs | Log aggregation systems | Full-text search, log analysis |
| Events/logs | Columnar stores | Structured event analysis |
| Events/logs | Full-featured observability platforms | Correlation between metrics and events |
| Traces | Distributed tracing systems | Span visualization, request waterfalls, latency analysis |
| Traces | Full-featured observability platforms | Trace search and correlation with metrics and logs |

For Daily/Weekly/Monthly Active User (DAU/WAU/MAU) metrics, consider backends with efficient unique value queries.

## Service information
All metrics and events carry these resource attributes:
- `service.name`: `claude-code` for terminal sessions, `claude-code-desktop` for Code tab sessions in Claude Desktop
- `service.version`: current Claude Code version, or the Desktop app version for Code tab sessions
- `os.type` (linux, darwin, windows), `os.version`, `host.arch` (amd64, arm64)
- `wsl.version`: only on Windows Subsystem for Linux
- Meter name: `com.anthropic.claude_code`

If pipelines or dashboards filter on `service.name = claude-code`, add `claude-code-desktop` to also capture Code tab telemetry.

## ROI measurement resources
The Claude Code ROI Measurement Guide covers telemetry setup, cost analysis, productivity metrics and automated reporting. Its repository provides Docker Compose configurations, Prometheus and OpenTelemetry setups, and templates for productivity reports integrated with tools like Linear.

## Security and privacy
- Export is opt-in and needs explicit configuration. Anthropic's separate operational telemetry is covered under Data usage.
- Raw file contents and code snippets are not in metrics or events. Trace spans are a separate path (see `OTEL_LOG_TOOL_CONTENT`).
- With OAuth, `user.email` is in telemetry attributes, sent only to your configured OTel endpoint, never to Anthropic; filter or redact it in the backend if needed.
- **User prompts:** only prompt length by default. `OTEL_LOG_USER_PROMPTS=1` puts text in `user_prompt` events in two attributes, `prompt` and `prompt_text`; a collector rule must name both. Example processor:

```yaml
processors:
  attributes/drop-prompt-text:
    actions:
      - key: prompt
        action: delete
      - key: prompt_text
        action: delete
```
  With tracing on, the `claude_code.interaction` span carries it in `user_prompt`. Under detailed beta tracing, spans also carry new user messages, tool results, system reminders, system prompt text and model output; the `claude_code.system_prompt` event carries the complete system prompt.
- **Assistant responses:** only length by default. `OTEL_LOG_ASSISTANT_RESPONSES=1` adds text. If unset, `OTEL_LOG_USER_PROMPTS` is the fallback, so set `OTEL_LOG_ASSISTANT_RESPONSES=0` for prompts without responses. Under detailed beta tracing, `claude_code.llm_request` still carries `response.model_output`, which follows `OTEL_LOG_USER_PROMPTS`.
- **Tool details** (`OTEL_LOG_TOOL_DETAILS=1`): arguments are not logged by default. Exception: Desktop built-in servers' `mcp_server_name`/`mcp_tool_name` pair appears in `tool_decision` and `tool_result` even with the flag off (v2.1.214+). When enabled:
  - `tool_result` and `tool_decision` include `tool_parameters` (Bash commands, MCP server and tool names, skill names); fields such as `full_command` are untruncated.
  - `tool_result` also includes `tool_input` (file paths, URLs, search patterns); values over 512 characters truncated, total bounded to ~4 K characters.
  - `user_prompt` events include the verbatim `command_name` for custom, plugin and MCP commands.
  - Cost and token counters and `api_request`, `api_error`, `api_refusal` events carry real agent, skill, plugin, and MCP server and tool names in attribution attributes.
  - The `claude_code.tool` span carries input-derived attributes such as `file_path`; under detailed beta tracing also `tool_input`.
  - Arguments may still contain sensitive values; filter or redact in the backend.
- **Tool content** (`OTEL_LOG_TOOL_CONTENT=1`): the `claude_code.tool` span gets a `tool.output` span event with raw file contents, Bash output, and what MCP tools, WebFetch and WebSearch return, truncated at 60 KB per attribute by default. MCP, WebFetch and WebSearch results need v2.1.283 or later. Content also reaches spans through `new_context`, whose gate differs per span.
- **Raw API bodies** (`OTEL_LOG_RAW_API_BODIES`): off by default; set in shell, user or managed settings (ignored in project and local settings). Bodies hold the full conversation history; extended-thinking content is always redacted.
  - `=1`: `api_request_body` and `api_response_body` events with a JSON `body` attribute, truncated at 60 KB by default.
  - `=file:<dir>`: untruncated `.request.json` and `.response.json` files; events carry a `body_ref` path. Ship the directory with a log collector or sidecar. Claude Code also appends one line per successful response to `index.jsonl`, linking response file, request file and transcript message, with no message content. The index file requires v2.1.274 or later.

## Monitor Claude Code on Amazon Bedrock
See "Claude Code Monitoring Implementation (Amazon Bedrock)" for Bedrock-specific guidance.

**Covers:** from the `tool_decision` / `mcp_server_connection` redaction notes through "Map security questions to events", "Send events to a SIEM", "Backend considerations", "Service information", "ROI measurement resources", "Security and privacy" and "Monitor Claude Code on Amazon Bedrock" (end of page).
