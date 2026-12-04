> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Quick Start, Administrator Configuration and Exporter Variables

**In one sentence:** Claude Code telemetry is turned on with `CLAUDE_CODE_ENABLE_TELEMETRY=1` plus OTLP exporter variables, and administrators can pin the collector through managed settings, which strip conflicting developer-set endpoint, protocol and credential variables at startup.

## Key points
- Telemetry needs `CLAUDE_CODE_ENABLE_TELEMETRY=1`; the metrics exporter (`OTEL_METRICS_EXPORTER`: otlp, prometheus, console, none) and logs exporter (`OTEL_LOGS_EXPORTER`: otlp, console, none) are both optional, so configure only what you need.
- Claude Code has no default OTLP protocol: set `OTEL_EXPORTER_OTLP_PROTOCOL` (grpc, http/json, http/protobuf) or a per-signal protocol variable for each otlp exporter you enable.
- Default export intervals are 60000 ms for metrics and 5000 ms for logs; the quick start lowers them to 10000 and 5000 ms for debugging and says to reset them for production.
- To verify, look for the `claude_code.session.count` metric (emitted at session start), or for a logs-only setup submit a prompt and look for the `claude_code.user_prompt` event. If nothing arrives, run `claude --debug-file <path>` and look for `[3P telemetry]` errors; `[Anthropic telemetry]` lines are Anthropic's separate telemetry and are not a problem with your setup.
- Claude Code ignores the OTel exporter variables in a repository's `.claude/settings.json` and `.claude/settings.local.json`, so a repo cannot turn telemetry on, choose its destination or capture content. A repo can still switch a signal off by setting its exporter selector (e.g. `OTEL_LOGS_EXPORTER`) to `none`, unless managed settings, a `--settings` file or the launch environment sets that variable.
- Claude Code does not pass `OTEL_*` variables to subprocesses (Bash tool, hooks, MCP servers, language servers), so an instrumented app run through Bash must have its own variables set in the command.
- When managed settings set an `OTEL_EXPORTER_OTLP_*` variable, Claude Code removes conflicting developer-set variables at startup and logs a warning in the debug log. Setting the endpoint removes all per-signal endpoints; setting any credential variable also removes every developer-set endpoint.
- Content logging is opt-in and off by default: `OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_ASSISTANT_RESPONSES`, `OTEL_LOG_TOOL_DETAILS`, `OTEL_LOG_TOOL_CONTENT`, `OTEL_LOG_RAW_API_BODIES` (which implies consent to the first three and includes the entire conversation history). Content attributes are truncated at 60 KB (61440 UTF-16 code units) by default.

---

## Quick start

```
# 1. Enable telemetry
export CLAUDE_CODE_ENABLE_TELEMETRY=1

# 2. Choose exporters (both are optional - configure only what you need)
export OTEL_METRICS_EXPORTER=otlp       # Options: otlp, prometheus, console, none
export OTEL_LOGS_EXPORTER=otlp          # Options: otlp, console, none

# 3. Configure OTLP endpoint (for OTLP exporter)
export OTEL_EXPORTER_OTLP_PROTOCOL=grpc
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317

# 4. Set authentication (if required)
export OTEL_EXPORTER_OTLP_HEADERS="Authorization=Bearer your-token"

# 5. For debugging: reduce export intervals, and reset them for production use
export OTEL_METRIC_EXPORT_INTERVAL=10000  # 10 seconds (default: 60000ms)
export OTEL_LOGS_EXPORT_INTERVAL=5000     # 5 seconds (default: 5000ms)

# 6. Run Claude Code
claude
```

(The source shows the commands with line breaks lost; they are reformatted here one per line.)

### Verifying the setup
- Metrics setup: check your backend for `claude_code.session.count`, emitted when a session starts.
- Logs-only setup: submit a prompt and check for the `claude_code.user_prompt` event.
- If nothing arrives: `claude --debug-file <path>` and read that log. Exporter failures are reported as `[3P telemetry]` errors (3P = third-party). Lines prefixed `[Anthropic telemetry]` describe Anthropic's separate operational telemetry.
- Full options: see the OpenTelemetry specification.

## Administrator configuration

Administrators can configure OpenTelemetry for all users through the managed settings file. Example:

```json
{
  "env": {
    "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
    "OTEL_METRICS_EXPORTER": "otlp",
    "OTEL_LOGS_EXPORTER": "otlp",
    "OTEL_EXPORTER_OTLP_PROTOCOL": "grpc",
    "OTEL_EXPORTER_OTLP_ENDPOINT": "http://collector.example.com:4317",
    "OTEL_EXPORTER_OTLP_HEADERS": "Authorization=Bearer example-token"
  }
}
```

- In the Claude Desktop app, Code tab sessions read managed settings from the sources that reach each kind of Desktop session. The OpenTelemetry form for Cowork under Monitoring in the admin console's Data and privacy settings applies to Cowork sessions only, so neither the terminal CLI nor the Code tab exports to a collector set there.
- Repository files `.claude/settings.json` and `.claude/settings.local.json` are ignored for the exporter variables. Set them in managed settings, or have each developer set them in the shell or `~/.claude/settings.json`.
- `OTEL_*` variables are not passed to spawned subprocesses (Bash tool, hooks, MCP servers, language servers).

### How managed settings lock the OTLP destination

When an `OTEL_EXPORTER_OTLP_*` variable is set in managed settings, Claude Code removes conflicting developer-set variables at startup and logs a warning in the debug log:

| You set in managed settings | Claude Code removes |
|---|---|
| `OTEL_EXPORTER_OTLP_ENDPOINT` | every developer-set per-signal endpoint (no need to also set per-signal endpoints) |
| `OTEL_EXPORTER_OTLP_PROTOCOL` | every developer-set per-signal protocol |
| `OTEL_EXPORTER_OTLP_HEADERS`, `OTEL_EXPORTER_OTLP_CLIENT_KEY` or `OTEL_EXPORTER_OTLP_CLIENT_CERTIFICATE` | the developer-set per-signal versions of that variable, plus every developer-set endpoint variable (generic or per-signal), since the credentials would otherwise reach a collector the managed settings didn't choose |
| Exporter selectors (`OTEL_METRICS_EXPORTER`, `OTEL_LOGS_EXPORTER`, beta `OTEL_TRACES_EXPORTER`) | nothing: they follow normal per-key precedence |

- A developer's setting can still disable a signal or switch it to the console exporter, so set the selectors in managed settings too if you need them locked. Across admin sources, `OTEL_LOGS_EXPORTER` follows the telemetry unit while the other two selectors merge per key. Requires Claude Code v2.1.223 or later.
- **Beta tracing endpoints:** with detailed beta tracing active, logs and traces go to `BETA_TRACING_ENDPOINT` instead of through the logs and traces exporters. Claude Code removes a developer-set `BETA_TRACING_ENDPOINT` whenever managed settings decide either signal's destination via:
  - a generic or logs/traces endpoint or credential
  - an `otelHeadersHelper`
  - a logs or traces exporter selector set to `none`, `console` or empty
  - `CLAUDE_CODE_ENABLE_TELEMETRY` turned off

  A metrics-only endpoint or credential does not remove it. Before v2.1.251, a developer-set `BETA_TRACING_ENDPOINT` redirected the logs and traces of detailed beta tracing even when managed settings pinned the collector.
- Per-signal variables set in managed settings themselves are not removed, so one signal can be routed to a different collector (as the SIEM example does). If a per-signal credential is set there, the developer-set endpoint for that signal is removed.
- This removal changes where telemetry is delivered, not what Claude Code collects.
- Before v2.1.217, every variable followed per-key settings precedence independently, so a signal-specific endpoint in user settings or the shell redirected that signal away from the managed collector.
- When the desktop app or a self-hosted environment runner launches Claude Code and names an OTLP endpoint in the environment it provides, the destination is pinned the same way; the launcher's variables remove developer-set ones exactly as managed settings do, but not variables the launcher itself set. Requires Claude Code v2.1.251 or later.

## Configuration details: common configuration variables

These configure exporters, endpoints and export behavior for all deployments. A per-signal endpoint or protocol variable (e.g. `OTEL_EXPORTER_OTLP_METRICS_ENDPOINT`) is used instead of the generic one for that signal. A per-signal headers variable (e.g. `OTEL_EXPORTER_OTLP_METRICS_HEADERS`) is merged with the generic `OTEL_EXPORTER_OTLP_HEADERS` for that signal.

| Variable | Description | Example values |
|---|---|---|
| `CLAUDE_CODE_ENABLE_TELEMETRY` | Enables telemetry collection (required) | `1` |
| `OTEL_METRICS_EXPORTER` | Metrics exporter types, comma-separated. Use `none` to disable | console, otlp, prometheus, none |
| `OTEL_LOGS_EXPORTER` | Logs/events exporter types, comma-separated. Use `none` to disable | console, otlp, none |
| `OTEL_EXPORTER_OTLP_PROTOCOL` | Protocol for OTLP exporter, all signals. No default protocol: set this or the signal-specific variable for each otlp exporter | grpc, http/json, http/protobuf |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | OTLP collector endpoint for all signals | `http://localhost:4317` |
| `OTEL_EXPORTER_OTLP_METRICS_PROTOCOL` | Protocol for metrics, overrides general setting | grpc, http/json, http/protobuf |
| `OTEL_EXPORTER_OTLP_METRICS_ENDPOINT` | OTLP metrics endpoint, overrides general setting | `http://localhost:4318/v1/metrics` |
| `OTEL_EXPORTER_OTLP_LOGS_PROTOCOL` | Protocol for logs, overrides general setting | grpc, http/json, http/protobuf |
| `OTEL_EXPORTER_OTLP_LOGS_ENDPOINT` | OTLP logs endpoint, overrides general setting | `http://localhost:4318/v1/logs` |
| `OTEL_EXPORTER_OTLP_HEADERS` | Authentication headers for OTLP | `Authorization=Bearer token` |
| `OTEL_EXPORTER_OTLP_METRICS_HEADERS` | Auth headers for metrics, merged with general headers | `Authorization=Bearer token` |
| `OTEL_EXPORTER_OTLP_LOGS_HEADERS` | Auth headers for logs, merged with general headers | `Authorization=Bearer token` |
| `OTEL_METRIC_EXPORT_INTERVAL` | Export interval in ms (default: 60000) | 5000, 60000 |
| `OTEL_LOGS_EXPORT_INTERVAL` | Logs export interval in ms (default: 5000) | 1000, 10000 |
| `OTEL_LOG_USER_PROMPTS` | Log user prompt content (default: disabled) | `1` to enable |
| `OTEL_LOG_ASSISTANT_RESPONSES` | Log assistant response text on `assistant_response` events (default: disabled). When unset, falls back to the value of `OTEL_LOG_USER_PROMPTS` | `1` to enable, `0` to keep redacted |
| `OTEL_LOG_TOOL_DETAILS` | Log tool parameters and input arguments in tool events and trace span attributes: Bash commands, MCP server and tool names, skill names, user-authored workflow names, tool input. Also enables custom, plugin and MCP command names on `user_prompt` events, and real agent, skill, plugin and MCP server/tool names on the cost and token counters (default: disabled). For Claude Desktop's built-in servers, in sessions Claude Desktop owns, `mcp_server_name`/`mcp_tool_name` emit on `tool_decision`/`tool_result` even with the flag off (requires v2.1.214+) | `1` to enable |
| `OTEL_LOG_TOOL_CONTENT` | Log tool content in the `tool.output` span event (default: disabled). Span attributes carry tool content under their own gates. Requires tracing. Truncated at the content limit (60 KB default) | `1` to enable |
| `OTEL_LOG_MANAGED_SETTINGS` | Add the redacted managed settings, and a SHA-256 digest of the settings before redaction, to managed settings resolved events (default: disabled). A value in project or local settings doesn't turn it on. Requires v2.1.274+ | `1` to enable |
| `OTEL_LOG_RAW_API_BODIES` | Emit the full Anthropic Messages API request and response JSON as `api_request_body` / `api_response_body` log events (default: disabled). Bodies include the entire conversation history. Implies consent to everything `OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_TOOL_DETAILS` and `OTEL_LOG_TOOL_CONTENT` would reveal | `1` for inline bodies truncated at the content limit (60 KB default), or `file:<dir>` for untruncated bodies on disk with a `body_ref` pointer in the event |
| `CLAUDE_CODE_OTEL_CONTENT_MAX_LENGTH` | Max length of content-bearing attributes (model responses, tool content, system prompts, raw API bodies), truncation marker included, in UTF-16 code units (default: 61440, i.e. 60 KB). Sized for backends that cap attribute values at 64 KB; raise only if your backend accepts larger values, or lower it to cut volume. If an OTel SDK attribute limit (`OTEL_ATTRIBUTE_VALUE_LENGTH_LIMIT` or its logrecord/span variants) is lower, truncation uses that smaller value so the `[TRUNCATED ...]` marker stays within the limit. Requires v2.1.214+ | `262144` |
| `OTEL_EXPORTER_OTLP_METRICS_TEMPORALITY_PREFERENCE` | Metrics temporality (default: delta). Set to cumulative if your backend expects cumulative | delta, cumulative |
| `CLAUDE_CODE_OTEL_HEADERS_HELPER_DEBOUNCE_MS` | Interval for refreshing dynamic headers (default: 1740000 ms / 29 minutes) | `900000` |

**Covers:** Quick-start environment variables, verification and debugging, administrator (managed settings) configuration, how managed settings lock the OTLP destination, and the common configuration variables table.
