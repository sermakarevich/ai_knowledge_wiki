> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Plugin, Skill, Hook and Error Events

**In one sentence:** Claude Code's OpenTelemetry events for plugins, skills, hooks, @-mentions, internal errors and API retries let you inventory and audit your fleet, while third-party plugin and skill names are redacted ("third-party", "custom_skill") unless `OTEL_LOG_TOOL_DETAILS=1`.

## Key points
- Third-party plugin names appear as the literal string `"third-party"` unless `OTEL_LOG_TOOL_DETAILS=1`; plugins from official Anthropic sources are always named. `plugin_id_hash` and `plugin.name` go only to your own backend, not to Anthropic.
- `claude_code.plugin_loaded` fires once per enabled plugin at session start (fleet inventory); `plugin_installed` records the install action itself, from both `claude plugin install` and the `/plugin` UI.
- `plugin_id_hash` is a deterministic hash of plugin name + marketplace, so you can count distinct third-party plugins without recording their names.
- `claude_code.skill_activated` logs skills invoked by Claude or via a `/` command; user-defined and third-party plugin skills show `"custom_skill"` unless `OTEL_LOG_TOOL_DETAILS=1`.
- `claude_code.hook_registered` fires once per configured hook at session start; `hook_execution_start` and `hook_execution_complete` log each run, with counts of success, blocking, non-blocking error and cancelled hooks plus total duration.
- `claude_code.internal_error` records only the error class name and an errno-style code, never the message or stack trace; it is not emitted on Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, or when `DISABLE_ERROR_REPORTING` is set.
- `claude_code.api_retries_exhausted` fires once when a request fails after more than one attempt, alongside the final `api_error` event, with `total_attempts` and `total_retry_duration_ms`.
- `--safe-mode` (v2.1.169+) makes plugin events report configured inventory only; commands, skills, hooks and MCP servers don't load.

---

## MCP connection event (tail)
- `plugin.name` (when `is_plugin` is true): name of the plugin providing the server. Third-party plugins show `"third-party"` unless `OTEL_LOG_TOOL_DETAILS=1`. "Plugins from official Anthropic sources are always identified by name. The plugin_id_hash and plugin.name attributes flow to your own monitoring backend and are not sent to Anthropic."
- `server_name` (when `OTEL_LOG_TOOL_DETAILS=1`): configured server name.
- `error` (when `OTEL_LOG_TOOL_DETAILS=1`): full error message when the connection failed.

## Internal error event (`claude_code.internal_error`)
Logged when Claude Code catches an unexpected internal error. Attributes: all standard attributes, `event.name` = "internal_error", `event.timestamp` (ISO 8601), `event.sequence` (per-process ordering counter), `error_name` (class, e.g. "TypeError", "SyntaxError"), `error_code` (Node.js errno such as "ENOENT", when present).

## Plugin installed event (`claude_code.plugin_installed`)
| Attribute | Meaning |
|---|---|
| `marketplace.is_official` | "true" if official Anthropic marketplace |
| `install.trigger` | "cli" or "ui" |
| `plugin.name` | Installed plugin; for third-party marketplaces only with `OTEL_LOG_TOOL_DETAILS=1` |
| `plugin.version` | When declared in marketplace entry; same third-party rule |
| `marketplace.name` | Source marketplace; same third-party rule |

## Plugin loaded event (`claude_code.plugin_loaded`)
Logged once per enabled plugin at session start.
| Attribute | Meaning |
|---|---|
| `plugin.name` | "third-party" for plugins outside official marketplace and built-in bundle, unless `OTEL_LOG_TOOL_DETAILS=1` |
| `marketplace.name` | Redacted to "third-party" under the same condition |
| `plugin.version` | Only when name not redacted and manifest declares a version |
| `plugin.scope` | "official", "community", "org", "user-local", "default-bundle" |
| `enabled_via` | "default-enable", "org-policy", "admin-install", "seed-mount", "user-install" |
| `plugin_id_hash` | Hash of name + marketplace, sent only to your exporter |
| `has_hooks`, `has_mcp` | Whether plugin contributes hooks / MCP servers |
| `host_owned_mcp` | true when SDK host manages the plugin's MCP connections |
| `skill_path_count`, `command_path_count`, `agent_path_count` | Declared directories |
| `safe_mode` | "true" with `--safe-mode` (v2.1.169+); inventory only |

Notes: "admin-install" means required or auto-install for your organization in Organization settings > Plugins & skills; before v2.1.246 these were reported as "user-install" or "seed-mount". For plugins synced from claude.ai the hash uses the marketplace name claude.ai reports, or "synced" otherwise (before v2.1.246 it didn't use the reported name).

## Skill activated event (`claude_code.skill_activated`)
- `skill.name`: "custom_skill" for user-defined and third-party plugin skills unless `OTEL_LOG_TOOL_DETAILS=1`.
- `invocation_trigger`: "user-slash", "claude-proactive", or "nested-skill".
- `skill.source`: e.g. "bundled", "userSettings", "projectSettings", "plugin".
- `skill.kind`: "workflow" for workflow skills, absent otherwise.
- `plugin.name`, `marketplace.name`: present when `OTEL_LOG_TOOL_DETAILS=1` or the plugin is from an official marketplace.

## At mention event (`claude_code.at_mention`)
Logged when an @-mention resolves; early exits (permission denials, oversized files, PDF reference attachments, directory listing failures) log nothing.
- `mention_type`: "file", "directory", "agent", "mcp_resource", "peer" ("peer" = another of your Claude Code sessions; v2.1.232+).
- `success`: "true" or "false".

## API retries exhausted event (`claude_code.api_retries_exhausted`)
Attributes: `model`, `error` (final message), `status_code` (number; absent for non-HTTP errors), `total_attempts`, `total_retry_duration_ms` (wall-clock across attempts), `speed` ("fast" or "normal").

## Hook registered event (`claude_code.hook_registered`)
Once per configured hook at session start.
- `hook_event` (e.g. "PreToolUse"), `hook_type` ("command", "prompt", "mcp_tool", "http", "agent"), `hook_source` ("userSettings", "projectSettings", "localSettings", "flagSettings", "policySettings", "pluginHook"), `safe_mode`.
- `hook_matcher` (with `OTEL_LOG_TOOL_DETAILS=1`).
- `plugin.name`, `plugin_id_hash` when `hook_source` is "pluginHook"; same "third-party" redaction.

## Hook execution start event (`claude_code.hook_execution_start`)
`hook_event`, `hook_name` (e.g. "PreToolUse:Write"), `num_hooks`, `managed_only`, `hook_source` ("policySettings" or "merged"), `safe_mode`, and `hook_definitions` (only with both detailed beta tracing and `OTEL_LOG_TOOL_DETAILS=1`).

## Hook execution complete event (`claude_code.hook_execution_complete`)
- Counts: `num_hooks`, `num_success`, `num_blocking`, `num_non_blocking_error`, `num_cancelled`; `total_duration_ms`.
- v2.1.280+: `stdout_chars`, `additional_context_chars`, `system_message_chars`, `initial_user_message_chars`, and `num_outputs_persisted` (hook outputs over the 10,000-character cap saved to a file).
- Also `managed_only`, `hook_source`, `safe_mode`, `hook_definitions` (same condition as above).

The section ends at the heading "Hook plugin metrics event" with no body in this chunk.

**Covers:** from the `plugin.name` attribute of the MCP connection event through the Hook execution complete event, up to the "Hook plugin metrics event" heading.
