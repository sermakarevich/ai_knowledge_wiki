> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Managed Settings Telemetry and Interpreting Monitoring Data

**In one sentence:** Claude Code reports which managed-settings sources and policy helper are active (and, opt-in, a hash and redacted shape of the policy), and the docs then explain how to read the exported metrics and events for usage, cost, retry, token-mapping and security-audit analysis.

## Key points
- `managed_settings.sources` lists every managed source delivering at least one policy key, highest priority first, using the values "remote", "plist", "hklm", "file", "parent" and "hkcu"; it is an empty array when none delivers a key.
- `managed_settings.helper.state` is "ok" when the helper's output serves as managed settings, or one of eight failure states (e.g. "timed_out", "oversize", "schema_rejected"), or "none" when no helper is configured.
- With `OTEL_LOG_MANAGED_SETTINGS=1`, Claude Code also sends `resolved_sha256` (same digest = same policy) and a redacted `settings` JSON string, cut at 8 KB of UTF-8 (`settings_truncated` flags the cut; a cut value isn't valid JSON).
- Redaction keeps setting names, booleans, numbers and fixed-option strings; every other string (model, apiKeyHelper, env values, URLs, commands) becomes "[REDACTED]", and permission rules keep only the tool name, e.g. `Read([REDACTED])`.
- Cost metrics are approximations; official billing comes from the API provider. Since v2.1.214, streams that report usage over several frames are counted once (before, each extra frame inflated cost and token metrics by roughly one extra request).
- A `claude_code.api_error` event is emitted only after retries are exhausted; `attempt` is 11 by default (`CLAUDE_CODE_MAX_RETRIES` default 10, capped at 15, never above 16 unless `CLAUDE_CODE_RETRY_WATCHDOG` is set).
- Exported `input_tokens` exclude cache tokens; to match the OTel GenAI `gen_ai.usage.input_tokens`, add `input_tokens`, `cache_read_tokens` and `cache_creation_tokens`.
- For audit, every event carries user identity; with API key, Bedrock, Google Cloud or Foundry auth only `user.id` and `session.id` are filled, so add identity via `OTEL_RESOURCE_ATTRIBUTES`. MCP detail needs `OTEL_LOG_TOOL_DETAILS=1`.

---

## Managed settings attributes

| Attribute | Meaning |
|---|---|
| `managed_settings.sources` | Every managed source that delivers at least one policy key, highest priority first, including sources whose keys don't take effect under first-wins. Values: "remote", "plist", "hklm" (MDM/OS policy), "file" (managed settings files and drop-ins), "parent" (embedding host), "hkcu" (Windows HKCU value when read). A source with only control keys, or one that couldn't be read, isn't listed. Array of strings. |
| `managed_settings.source_behavior` | The `managedSourcesBehavior` value read: "first-wins" or "merge". "first-wins" when no source sets the key. |
| `managed_settings.helper.state` | State of the policy helper configured by the selected MDM or file source (see below). |
| `managed_settings.helper.applied` | "output" while the helper's own output serves as managed settings, "none" otherwise. |
| `managed_settings.helper.entry` | "policyHelper" when one was selected; absent otherwise. |
| `managed_settings.helper.path` | Configured helper path; present whenever a helper was selected, with or without `OTEL_LOG_MANAGED_SETTINGS`. |
| `managed_settings.resolved_sha256` | Only with `OTEL_LOG_MANAGED_SETTINGS=1`. SHA-256 of resolved managed settings before redaction, JSON with recursively sorted keys and no whitespace. Absent when nothing resolved and on refused events. Sent only on opt-in because a short policy can be recovered by hashing guesses. |
| `managed_settings.settings` | Only with `OTEL_LOG_MANAGED_SETTINGS=1`. Names and shape of resolved settings as a JSON string with values redacted. Absent on refused events. |
| `managed_settings.settings_truncated` | Boolean (not string); true when `settings` was cut at 8 KB. |

### Helper states
- "ok": the helper's output serves as the managed settings.
- "bad_path", "not_a_file", "exit_nonzero", "timed_out", "oversize", "parse_failed", "envelope_invalid", "schema_rejected": the helper's last run failed.
- "none": no helper configured, or the source configuring it isn't an MDM policy or managed settings file.

### Redaction rules for `managed_settings.settings`
- Declared setting names are exported; keys the schema doesn't declare are left out.
- Booleans, numbers and fixed-option strings (e.g. `permissions.defaultMode`) are exported as-is. `sandbox.network.httpProxyPort` and `sandbox.network.socksProxyPort` are "[REDACTED]".
- Every other string (`model`, `apiKeyHelper`, every env value, URL, command) is "[REDACTED]".
- Map entry names (env variable names, plugin IDs) are exported as-is. Settings whose entries the schema doesn't type, such as `vimInsertModeRemaps`, become a single "[REDACTED]"; `sandbox.ignoreViolations` is exported as a list of its path lists without command patterns.
- A list keeps its length, each entry redacted by the same rules.
- `permissions.allow`/`deny`/`ask` rules show the tool name with redacted content, e.g. `Read([REDACTED])`, when the tool is built in or an `mcp__` reference such as `mcp__jira__create_issue`; any other rule is "[REDACTED]".
- Hooks follow the same rules: fixed-option and numeric fields such as `type` and `timeout` show; each command, URL, matcher and `if` condition is "[REDACTED]".

Example (apiKeyHelper, two env variables, one deny rule):
`{"apiKeyHelper":"[REDACTED]","env":{"HTTPS_PROXY":"[REDACTED]","CLAUDE_CODE_ENABLE_TELEMETRY":"[REDACTED]"},"permissions":{"deny":["Read([REDACTED])"]}}`

## Interpret metrics and events data

### Usage monitoring
| Metric | Analysis opportunity |
|---|---|
| `claude_code.token.usage` | Break down by token type, user, team, model, `skill.name`, `plugin.name`, or `agent.name` |
| `claude_code.session.count` | Track adoption and engagement over time |
| `claude_code.lines_of_code.count` | Measure productivity via additions/removals, by model |
| `claude_code.commit.count` & `claude_code.pull_request.count` | Understand impact on development workflows |

### Cost monitoring
`claude_code.cost.usage` helps with tracking usage trends across teams or individuals, identifying high-usage sessions for optimization, and attributing spend to skills, plugins or subagent types via `skill.name`, `plugin.name`, `agent.name`.

"Cost metrics are approximations. For official billing data, refer to your API provider (Claude Console, Amazon Bedrock, or Google Cloud's Agent Platform)."

Each streaming response counts toward cost and token metrics exactly once, even when a gateway or proxy behind `ANTHROPIC_BASE_URL` streams usage across multiple frames. Before v2.1.214, such streams inflated `claude_code.cost.usage` and `claude_code.token.usage` by roughly one extra full request per extra frame.

### Alerting and segmentation
- Common alerts: cost spikes, unusual token consumption, high session volume from specific users.
- All metrics can be segmented by standard attributes. `model` is available on `claude_code.token.usage`, `claude_code.cost.usage` and `claude_code.lines_of_code.count`.
- Per-model commit breakdowns can only be approximated by joining token/cost metrics on `session.id` (a session can span models). Filter the token or cost side to `query_source` = "main" so auxiliary and subagent requests don't misattribute commits.

### Detect retry exhaustion
- Claude Code retries failed API requests internally and emits one `claude_code.api_error` event only after giving up; intermediate attempts aren't logged. The `attempt` attribute records total attempts.
- `CLAUDE_CODE_MAX_RETRIES` defaults to 10, capped at 15. On v2.1.199+, `CLAUDE_CODE_RETRY_WATCHDOG` raises the default and removes the cap.
- On exhausting retries for a transient error, `attempt` = effective limit + 1: 11 by default, never above 16 unless the watchdog is set.
- A lower value means a non-retryable error such as a 400, or a cause with a smaller budget (AWS or Google Cloud credential load failures are retried at most twice).
- To tell recovered from stalled sessions, group by `session.id` and check for a later `api_request` event after the error.

### Event analysis
Tool result events show most frequently used tools, success rates, average execution times and error patterns by tool type. API request durations and tool execution times reveal performance bottlenecks.

### Map input tokens to OpenTelemetry GenAI conventions
Exported input counts follow the API `usage` block and exclude cache tokens: `input_tokens` on the `claude_code.llm_request` span and `api_request` event, and the "input" type of `claude_code.token.usage`. Claude Code doesn't set `gen_ai.usage.*` attributes, whereas the conventions say `gen_ai.usage.input_tokens` should include cache reads and writes.

- Span/event total: `input_tokens` + `cache_read_tokens` + `cache_creation_tokens`.
- Metric total: "input" + "cacheRead" + "cacheCreation" types.
- `cache_read_tokens` → `gen_ai.usage.cache_read.input_tokens`.
- `cache_creation_tokens` → `gen_ai.usage.cache_write.input_tokens` (older conventions: `gen_ai.usage.cache_creation.input_tokens`; use the name your backend expects).

## Audit security events
OpenTelemetry events are the audit data source. The OTLP logs exporter can deliver them to any SIEM with an OTLP receiver, or to a Collector that forwards to one.

### Attribute actions to users
- Standard attributes: `user.email`, `user.account_uuid`, `user.account_id`, `organization.id` (when signed in with a Claude account, or when a cloud session's credentials carry them), plus `user.id` and `session.id`.
- `user.id` is installation-scoped, except in sessions signed in to a Claude apps gateway via `/login`, where it is the IdP subject from the gateway-issued token.
- MCP calls, Bash commands and file edits are attributed to the developer who started the session; there is no separate service account. In Claude Tag channel sessions, Claude works as the organization's shared identity.
- With a direct API key, Bedrock, Google Cloud's Agent Platform or Microsoft Foundry, only `user.id` and `session.id` are populated. Attach identity via `OTEL_RESOURCE_ATTRIBUTES`, set per user in the managed settings file or a launch wrapper:
  `export OTEL_RESOURCE_ATTRIBUTES="enduser.id=jdoe@example.com,enduser.directory_id=S-1-5-21-..."`
- Claude apps gateway sessions need none of this.

### Audit MCP activity
Enable the logs exporter and set `OTEL_LOG_TOOL_DETAILS=1` for full call detail.

| Event | What it records for MCP |
|---|---|
| `mcp_server_connection` | Connect, disconnect, connection failure with `server_name`, `transport_type`, `server_scope`, error detail |
| `tool_result` | Each MCP call with `tool_name` and `mcp_server_scope`, `tool_parameters` (`mcp_server_name`, `mcp_tool_name`) and `tool_input` (call arguments) |
| `tool_decision` | Allowed or denied, whether decided by config, hook or user, and `tool_parameters` with `mcp_server_name`/`mcp_tool_name` |

Without `OTEL_LOG_TOOL_DETAILS`, `tool_result` keeps `mcp_server_scope`, redacts `tool_name` to the literal "mcp_tool" for user-configured servers, and omits argument content. For Claude Desktop's built-in servers in Desktop-owned sessions, it keeps the `mcp_server_name`/`mcp_tool_name` pair in `tool_parameters` (same host-authored exception as `tool_decision`; needs v2.1.214+).

**Covers:** `managed_settings.*` attributes through "Interpret metrics and events data" and "Audit security events" (up to the `tool_result` behavior without `OTEL_LOG_TOOL_DETAILS`)
