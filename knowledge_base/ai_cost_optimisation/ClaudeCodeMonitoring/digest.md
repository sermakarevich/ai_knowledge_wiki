> [[index|Wiki]] | [[summary|Summary]]

# Monitoring - Claude Code Docs — Digest

## 1. [[wiki/01-overview-and-doc-index|Overview and Documentation Index]]

**In one sentence:** Claude Code can export usage, cost and tool-activity telemetry for a whole organization through OpenTelemetry (OTel), using metrics, events (logs) and optional traces, configured through environment variables.

- The page is "Monitoring - Claude Code Docs" and its purpose is to track Claude Code usage, costs, and tool activity across an organization.
- Telemetry is exported through OpenTelemetry (OTel), the standard observability format.
- Metrics are exported as time series data via the standard metrics protocol.
- Events are exported via the logs/events protocol.
- Distributed traces are optional and use the traces protocol.
- The docs publish a full page index at `/docs/llms.txt`, meant to be fetched to discover all pages before exploring further.
- Setup starts with a "Quick start": configuring OpenTelemetry using environment variables.
- This chunk contains only the intro; the actual variable list that follows the quick-start line is not included here.

## 2. [[wiki/02-quick-start-and-exporters|Quick Start, Administrator Configuration and Exporter Variables]]

**In one sentence:** Claude Code telemetry is turned on with `CLAUDE_CODE_ENABLE_TELEMETRY=1` plus OTLP exporter variables, and administrators can pin the collector through managed settings, which strip conflicting developer-set endpoint, protocol and credential variables at startup.

- Telemetry needs `CLAUDE_CODE_ENABLE_TELEMETRY=1`; the metrics exporter (`OTEL_METRICS_EXPORTER`: otlp, prometheus, console, none) and logs exporter (`OTEL_LOGS_EXPORTER`: otlp, console, none) are both optional, so configure only what you need.
- Claude Code has no default OTLP protocol: set `OTEL_EXPORTER_OTLP_PROTOCOL` (grpc, http/json, http/protobuf) or a per-signal protocol variable for each otlp exporter you enable.
- Default export intervals are 60000 ms for metrics and 5000 ms for logs; the quick start lowers them to 10000 and 5000 ms for debugging and says to reset them for production.
- To verify, look for the `claude_code.session.count` metric (emitted at session start), or for a logs-only setup submit a prompt and look for the `claude_code.user_prompt` event. If nothing arrives, run `claude --debug-file <path>` and look for `[3P telemetry]` errors; `[Anthropic telemetry]` lines are Anthropic's separate telemetry and are not a problem with your setup.
- Claude Code ignores the OTel exporter variables in a repository's `.claude/settings.json` and `.claude/settings.local.json`, so a repo cannot turn telemetry on, choose its destination or capture content. A repo can still switch a signal off by setting its exporter selector (e.g. `OTEL_LOGS_EXPORTER`) to `none`, unless managed settings, a `--settings` file or the launch environment sets that variable.
- Claude Code does not pass `OTEL_*` variables to subprocesses (Bash tool, hooks, MCP servers, language servers), so an instrumented app run through Bash must have its own variables set in the command.
- When managed settings set an `OTEL_EXPORTER_OTLP_*` variable, Claude Code removes conflicting developer-set variables at startup and logs a warning in the debug log. Setting the endpoint removes all per-signal endpoints; setting any credential variable also removes every developer-set endpoint.
- Content logging is opt-in and off by default: `OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_ASSISTANT_RESPONSES`, `OTEL_LOG_TOOL_DETAILS`, `OTEL_LOG_TOOL_CONTENT`, `OTEL_LOG_RAW_API_BODIES` (which implies consent to the first three and includes the entire conversation history). Content attributes are truncated at 60 KB (61440 UTF-16 code units) by default.

## 3. [[wiki/03-protocols-and-configuration|Protocols, mTLS, Cardinality and Traces]]

**In one sentence:** Claude Code's OTLP export has protocol-specific details (Content-Length on HTTP, different mTLS variables per protocol), cardinality switches that trade metric detail for storage cost, and an opt-in beta tracing mode that links each prompt to its API calls and tool runs as one trace.

- For http/protobuf and http/json, Claude Code sends each export with a Content-Length header; versions v2.1.191 up to before v2.1.212 used chunked transfer encoding, which Azure Monitor and similar endpoints rejected with 411 Length Required or 400 errors.
- mTLS setup depends on the protocol: http/protobuf and http/json use CLAUDE_CODE_CLIENT_CERT, CLAUDE_CODE_CLIENT_KEY (and optionally CLAUDE_CODE_CLIENT_KEY_PASSPHRASE) with NODE_EXTRA_CA_CERTS; grpc uses the standard OTEL_EXPORTER_OTLP_CLIENT_KEY / OTEL_EXPORTER_OTLP_CLIENT_CERTIFICATE with OTEL_EXPORTER_OTLP_CERTIFICATE.
- Six OTEL_METRICS_INCLUDE_* variables control metric cardinality: session ID, account UUID and resource attributes default to true; version, entrypoint and repository default to false.
- Lower cardinality generally means better performance and lower storage costs but less granular data.
- Tracing (beta) is off by default and needs both CLAUDE_CODE_ENABLE_TELEMETRY=1 and CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1, plus OTEL_TRACES_EXPORTER; span batches export every 5000 ms by default.
- Spans redact prompt text, tool input details and tool content unless OTEL_LOG_USER_PROMPTS, OTEL_LOG_TOOL_DETAILS and OTEL_LOG_TOOL_CONTENT are set to 1.
- Each user prompt starts a claude_code.interaction root span; LLM requests, hooks and tools are children, and tools have child spans for waiting on permission and for execution.
- llm_request spans carry cost-relevant data: model, speed, effort, input/output tokens, cache_read_tokens, cache_creation_tokens, duration, retries (attempt) and stop_reason.

## 4. [[wiki/04-metrics-and-attributes|Tool Span Attributes, Content Gating and Dynamic Headers]]

**In one sentence:** Claude Code's `claude_code.tool` spans carry Bash classification, timing, agent/workflow identity and (only when gated by `OTEL_LOG_TOOL_DETAILS` / `OTEL_LOG_TOOL_CONTENT`) file paths, commands and tool output, while a headers helper script can supply refreshing auth headers for the OTLP exporter.

- Bash calls get `bash_command_class` (fixed category such as `vcs` or `package_manager`; `other` outside the list, `unparsed` if the line can't be parsed) and `bash_argv0` (such as `git` or `npm`; `other` outside the list); both need Claude Code v2.1.268 or later.
- `duration_ms` on the tool span is wall-clock time including permission wait and execution; `claude_code.tool.blocked_on_user` and `claude_code.tool.execution` split it into permission wait and tool-body run time.
- Subagent identity is carried by `agent_id` (absent on the main session) and `parent_agent_id` (absent for the main session and for agents spawned directly from it); workflow runs add `workflow.run_id` (prefixed `wf_`) and `workflow.name` (user-authored names replaced with `custom` unless `OTEL_LOG_TOOL_DETAILS` is set).
- `tool_use_id` (same value as `gen_ai.tool.call.id`) matches the `tool_result` and `tool_decision` events and hook payloads, so a span can be joined to those records.
- With `OTEL_LOG_TOOL_CONTENT=1`, Read and Bash calls can record a `tool.output` span event; Edit and Write only with `OTEL_LOG_TOOL_DETAILS=1` as well; MCP tools, WebFetch and WebSearch record it on v2.1.283 or later. Attributes are truncated at 60 KB by default.
- The `claude_code.hook` span and the content attributes (`new_context`, `system_reminders`, `tool_input`, `response.model_output` and so on) appear only under detailed beta tracing (`ENABLE_BETA_TRACING_DETAILED=1` plus `BETA_TRACING_ENDPOINT`) and are not part of the stable span schema.
- `otelHeadersHelper` runs a script that prints JSON headers, at startup and every 29 minutes by default (`CLAUDE_CODE_OTEL_HEADERS_HELPER_DEBOUNCE_MS`); if it fails, nothing is exported until it works again.
- Dynamic headers apply only to `http/protobuf` and `http/json`; `grpc` uses only static `OTEL_EXPORTER_OTLP_HEADERS` and its per-signal variants.

## 5. [[wiki/05-custom-attributes-and-team-cost-attribution|Custom Attributes and Team Cost Attribution]]

**In one sentence:** Setting `OTEL_RESOURCE_ATTRIBUTES` stamps team, department and cost-center labels on every Claude Code metric and event (with strict formatting rules), and the chunk also covers example exporter configurations, telemetry from cloud sessions and Claude Tag, and the standard attributes shared by all metrics and events.


- `export OTEL_RESOURCE_ATTRIBUTES="department=engineering,team.id=platform,cost_center=eng-123"` adds custom attributes to all metrics and events, so you can filter by team or department, track costs per cost center, build team dashboards and set team-specific alerts.
- Claude Code attaches these values to every metric datapoint and event record, and also sends them in the OTLP resource block. Backends that expose datapoint attributes as labels let you group and filter by your custom keys directly.
- Custom keys never override standard attributes such as `user.id` or `session.id` (the built-in value wins on collision), except for the `vcs.*repository` attributes.
- Each custom key becomes a label on every metric series, so high-cardinality values raise storage cost. Setting `OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES=false` sends them in the resource block only.
- Format is strict: comma-separated `key=value` pairs, no spaces in values, only US-ASCII excluding control characters, whitespace, double quotes, commas, semicolons and backslashes; anything else must be percent-encoded. Quotes do not escape spaces (`org.name="My Company"` keeps the quotes literally).
- Cloud sessions (including Claude Tag) need telemetry variables set in server-managed settings `env` block or the cloud environment's variables, not a device-level settings file. Claude Tag sessions don't receive server-managed settings, so only the environment variables route reaches them.
- Never put credentials (e.g. a collector token in `OTEL_EXPORTER_OTLP_HEADERS`) in a cloud environment's variables, since anyone who uses the environment can read them.
- All metrics and events share standard attributes (`session.id`, `organization.id`, `user.id`, `user.email`, etc.), some gated by `OTEL_METRICS_INCLUDE_*` flags; events additionally carry `prompt.id`, `workspace.host_paths` and `workflow.run_id`, which are never attached to metrics because of unbounded cardinality.

## 6. [[wiki/06-workflow-attributes-and-events|Workflow Attributes, Repository Attributes, Metrics and Event Correlation]]

**In one sentence:** Claude Code's OpenTelemetry output can name workflows, tag data with repository identity (`vcs.*`), export eight metrics (session, lines of code, PRs, commits, cost, tokens, edit decisions, active time) with defined attributes, and correlate events through `prompt.id`, `request_id` and related IDs.


- `workflow.name` is the workflow script's `meta.name`, emitted with `workflow.run_id`; built-in names appear verbatim only if the unmodified built-in script runs, while user-authored or edited names become `custom` unless `OTEL_LOG_TOOL_DETAILS=1` is set (requires v2.1.202+).
- Setting `OTEL_METRICS_INCLUDE_REPOSITORY=true` (v2.1.269+) tags metrics and events with `vcs.repository.url.full`, `vcs.owner.name`, `vcs.repository.name` and `vcs.provider.name`, derived once per session from the origin remote; values are lowercased and credentials, query strings and fragments never appear.
- A `vcs.*` key declared in `OTEL_RESOURCE_ATTRIBUTES` replaces the derived value; declaring `vcs.repository.url.full` stops Claude Code from reading the remote at all. Anthropic's telemetry drops every `vcs.*` key.
- Eight metrics are exported: `claude_code.session.count`, `lines_of_code.count`, `pull_request.count`, `commit.count`, `cost.usage` (USD), `token.usage` (tokens), `code_edit_tool.decision`, and `active_time.total` (s).
- Cost and token counters are incremented after each API request and carry `model`, `query_source` (`main`, `subagent`, `auxiliary`), `speed` (`fast`), `effort` (`low` to `max`), plus agent, skill, plugin and MCP attribution; token `type` is `input`, `output`, `cacheRead` or `cacheCreation`, with `input` excluding cache tokens.
- When `prometheus` is the only exporter in `OTEL_METRICS_EXPORTER`, the USD, tokens and s units are omitted so the scrape stays valid Prometheus text; combined exporters such as `otlp,prometheus` keep units.
- Events are tied to one user prompt by `prompt.id` (UUID v4); `event.sequence` orders events per process, `message.uuid` links to the transcript, and `request_id` / `client_request_id` pair events with API requests and trace spans.

## 7. [[wiki/07-tracing-prompts-and-activity|Tracing Prompts and Activity (Event Schemas)]]

**In one sentence:** Filtering events by one `prompt.id` shows everything a single prompt triggered, and the correlation keys (`event.sequence`, `message.uuid`, `request_id`, `tool_use_id`) plus the schemas of the user_prompt, assistant_response, tool_result, api_request, api_error and api_refusal events let you order, join and cost that activity.

- Filtering by one `prompt.id` returns the `user_prompt` event, all `api_request` events and all `tool_result` events that happened while that prompt was processed.
- `event.sequence` starts at 0 each time a Claude Code process starts and keeps counting across `/clear` (which assigns a new `session.id`); on resume without forking, a later event can carry a lower or repeated value, so sort by `event.timestamp` and use `event.sequence` only to break ties.
- Message-level joins use `message.uuid` (user_prompt, assistant_response, api_response_body), `request_id` (API events; `requestId` on transcript assistant entries) and `tool_use_id` (tool_result, tool_decision). The transcript format is internal and version-specific, so these joins can break on any release.
- Prompt and response text are redacted by default: `OTEL_LOG_USER_PROMPTS=1` includes prompts; `OTEL_LOG_ASSISTANT_RESPONSES=1` includes responses (truncated at 60 KB); `OTEL_LOG_TOOL_DETAILS=1` adds tool parameters, inputs, errors and git commit identity.
- `api_request` carries cost (`cost_usd`, `cost_usd_micros`), token counts (input excludes cache reads/writes; plus output, cache_read, cache_creation), `speed` (fast/normal) and `effort` (low to max), so cost can be sliced by model, mode and subsystem (`query_source`).
- `tool_result` is emitted only after a tool runs, so `decision_type` is always "accept"; rejected calls produce only a tool decision event.
- `api_error` includes `attempt` (1 = no retries) and `client_request_id`, which exists even when a timeout never produced a server `request_id`.
- Refusals arrive on a successful stream, so `api_error` does not fire; the separate `api_refusal` event covers them, with `server_fallback_hop` marking refusals already retried on another model.

## 8. [[wiki/08-api-request-events|API Request/Response Body Events and Other Event Schemas]]

**In one sentence:** This chunk finishes the API request event's category fields and then defines the raw API body events (request and response), tool decision, permission mode changed, auth, and MCP server connection events, with their attributes and version requirements.

- `has_category` is true only when the API response carried a `stop_details.category` of "cyber", "bio", "frontier_llm", or "reasoning_extraction"; it is absent when `server_fallback_hop` is true, because hop blocks carry no `stop_details`.
- The `category` value itself is exported only when `OTEL_LOG_TOOL_DETAILS=1` is set and `has_category` is true.
- `claude_code.api_request_body` and `claude_code.api_response_body` are logged only when `OTEL_LOG_RAW_API_BODIES` is set. Inline mode (`=1`) truncates bodies at 60 KB by default; file mode (`=file:<dir>`) writes untruncated bodies to files and emits `body_ref`.
- Since Claude Code v2.1.274, `request_body_id` pairs a response with the exact request attempt that produced it, and `message.id` / `message.uuid` link a transcript message to its bodies. In file mode an `index.jsonl` is also appended per successful response.
- `claude_code.tool_decision` always carries `tool_source` ("builtin", "mcp", "sdk_host_builtin_mcp"; v2.1.214+) and a `source` showing where the decision came from: "config", "hook", "user_permanent", "user_temporary", "user_abort", "user_reject".
- In the interactive CLI, "user_permanent", "user_temporary" and "user_reject" are emitted only for the user's choice itself; later matches emit "config". In Agent SDK or `-p` sessions, later matches emit the user_* value too.
- `claude_code.permission_mode_changed` has `from_mode`, `to_mode`, and `trigger` ("shift_tab", "exit_plan_mode", "auto_gate_denied", "auto_opt_in"); `claude_code.auth` and `claude_code.mcp_server_connection` log login/logout results and MCP connection status.

## 9. [[wiki/09-plugin-and-skill-events|Plugin, Skill, Hook and Error Events]]

**In one sentence:** Claude Code's OpenTelemetry events for plugins, skills, hooks, @-mentions, internal errors and API retries let you inventory and audit your fleet, while third-party plugin and skill names are redacted ("third-party", "custom_skill") unless `OTEL_LOG_TOOL_DETAILS=1`.

- Third-party plugin names appear as the literal string `"third-party"` unless `OTEL_LOG_TOOL_DETAILS=1`; plugins from official Anthropic sources are always named. `plugin_id_hash` and `plugin.name` go only to your own backend, not to Anthropic.
- `claude_code.plugin_loaded` fires once per enabled plugin at session start (fleet inventory); `plugin_installed` records the install action itself, from both `claude plugin install` and the `/plugin` UI.
- `plugin_id_hash` is a deterministic hash of plugin name + marketplace, so you can count distinct third-party plugins without recording their names.
- `claude_code.skill_activated` logs skills invoked by Claude or via a `/` command; user-defined and third-party plugin skills show `"custom_skill"` unless `OTEL_LOG_TOOL_DETAILS=1`.
- `claude_code.hook_registered` fires once per configured hook at session start; `hook_execution_start` and `hook_execution_complete` log each run, with counts of success, blocking, non-blocking error and cancelled hooks plus total duration.
- `claude_code.internal_error` records only the error class name and an errno-style code, never the message or stack trace; it is not emitted on Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, or when `DISABLE_ERROR_REPORTING` is set.
- `claude_code.api_retries_exhausted` fires once when a request fails after more than one attempt, alongside the final `api_error` event, with `total_attempts` and `total_retry_duration_ms`.
- `--safe-mode` (v2.1.169+) makes plugin events report configured inventory only; commands, skills, hooks and MCP servers don't load.

## 10. [[wiki/10-hook-and-plugin-events|Hook, Compaction, Subagent, Survey, Retention and Managed-Settings Events]]

**In one sentence:** Claude Code emits OTel events for official-plugin hook metrics, compaction, subagent completion, feedback surveys, retention sweeps and resolved managed settings, each with its own attributes, so you can monitor plugin behavior, context compaction, subagent work, cleanup and policy state from your own observability stack.

- `claude_code.hook_plugin_metrics` is emitted only by plugins installed from an official Anthropic marketplace; third-party marketplace plugins and user-configured hooks do not emit it. It carries up to 20 plugin-defined metric keys matching `^[a-z][a-z0-9_]{0,39}$`, with boolean or number values.
- `claude_code.compaction` records `trigger` ("auto" or "manual"), `success`, `duration_ms`, `pre_tokens` and `post_tokens` (approximate), and `error`. For manual compactions, `precompute_reuse` says whether `/compact` reused a summary prepared in the background ("hit") or computed a fresh one ("miss_custom_instructions", "miss_hook", "miss_not_ready").
- `claude_code.subagent_completed` is for rolling up tool use and run time by subagent type. For token or cost rollups, use the token and cost counters filtered to `query_source "subagent"`, because the event's `total_tokens` covers only the final request, not a sum across the run.
- Subagent names are redacted: built-in and official-marketplace plugin agents appear verbatim, other agent names become "custom" and other plugin names become "third-party", unless `OTEL_LOG_TOOL_DETAILS=1` is set. `final_model` and `model_swapped` need Claude Code v2.1.212 or later.
- `claude_code.retention_sweep` fires once per cleanup sweep (deleting data older than `cleanupPeriodDays`, default 30 days). `result` is "complete" or "skipped" with a `skip_reason`; `files_past_cutoff` above zero means files outlived the retention period. Requires v2.1.227 or later.
- A sweep is delayed at least 10 minutes if another session ran one in the last 24 hours on the same machine, so a session that exits sooner emits nothing; `claude -p --bare` runs no sweep and emits nothing.
- `claude_code.managed_settings_resolved` fires at session start, on later changes, and when a managed policy refuses to start or ends the session (`error.type` lists seven reasons). It needs v2.1.274 or later; setting `OTEL_LOG_MANAGED_SETTINGS=1` adds the redacted `managed_settings.settings` and the `managed_settings.resolved_sha256` digest.
- `claude_code.feedback_survey` links the events of one survey via `appearance_id`; `enabled_via_override` (boolean) lets you confirm that `CLAUDE_CODE_ENABLE_FEEDBACK_SURVEY_FOR_OTEL` is applied across a fleet.

## 11. [[wiki/11-managed-settings-events|Managed Settings Telemetry and Interpreting Monitoring Data]]

**In one sentence:** Claude Code reports which managed-settings sources and policy helper are active (and, opt-in, a hash and redacted shape of the policy), and the docs then explain how to read the exported metrics and events for usage, cost, retry, token-mapping and security-audit analysis.

- `managed_settings.sources` lists every managed source delivering at least one policy key, highest priority first, using the values "remote", "plist", "hklm", "file", "parent" and "hkcu"; it is an empty array when none delivers a key.
- `managed_settings.helper.state` is "ok" when the helper's output serves as managed settings, or one of eight failure states (e.g. "timed_out", "oversize", "schema_rejected"), or "none" when no helper is configured.
- With `OTEL_LOG_MANAGED_SETTINGS=1`, Claude Code also sends `resolved_sha256` (same digest = same policy) and a redacted `settings` JSON string, cut at 8 KB of UTF-8 (`settings_truncated` flags the cut; a cut value isn't valid JSON).
- Redaction keeps setting names, booleans, numbers and fixed-option strings; every other string (model, apiKeyHelper, env values, URLs, commands) becomes "[REDACTED]", and permission rules keep only the tool name, e.g. `Read([REDACTED])`.
- Cost metrics are approximations; official billing comes from the API provider. Since v2.1.214, streams that report usage over several frames are counted once (before, each extra frame inflated cost and token metrics by roughly one extra request).
- A `claude_code.api_error` event is emitted only after retries are exhausted; `attempt` is 11 by default (`CLAUDE_CODE_MAX_RETRIES` default 10, capped at 15, never above 16 unless `CLAUDE_CODE_RETRY_WATCHDOG` is set).
- Exported `input_tokens` exclude cache tokens; to match the OTel GenAI `gen_ai.usage.input_tokens`, add `input_tokens`, `cache_read_tokens` and `cache_creation_tokens`.
- For audit, every event carries user identity; with API key, Bedrock, Google Cloud or Foundry auth only `user.id` and `session.id` are filled, so add identity via `OTEL_RESOURCE_ATTRIBUTES`. MCP detail needs `OTEL_LOG_TOOL_DETAILS=1`.

## 12. [[wiki/12-tool-decision-events-and-usage-notes|Tool decision events, SIEM mapping, backends and privacy]]

**In one sentence:** Claude Code's redacted `tool_decision` and `mcp_server_connection` events, a signal-to-event lookup table, a SIEM export config, backend choices, resource attributes and the opt-in `OTEL_LOG_*` privacy flags together tell you what you can monitor and what content leaves the machine (only to the endpoint you configure).

- `tool_decision` keeps `tool_source` and redacts `tool_name` to the literal `"mcp_tool"` for user-configured MCP servers, and omits argument content; `tool_source` and the name pair need Claude Code v2.1.214 or later.
- For Claude Desktop's built-in servers, in sessions Claude Desktop owns, `tool_decision` and `tool_result` carry the `mcp_server_name`/`mcp_tool_name` pair even with `OTEL_LOG_TOOL_DETAILS` off (v2.1.214+).
- `mcp_server_connection` omits `server_name` and the error message but keeps `is_plugin`, `plugin_id_hash` and `plugin.name`; non-Anthropic plugin names become `"third-party"`.
- Claude Code emits only the raw event stream; anomaly detection, baselining, cross-session correlation and alerting are the SIEM's job.
- Telemetry export is opt-in. Prompt text, response text, tool details, tool content and raw API bodies are each off by default and enabled by separate flags (`OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_ASSISTANT_RESPONSES`, `OTEL_LOG_TOOL_DETAILS`, `OTEL_LOG_TOOL_CONTENT`, `OTEL_LOG_RAW_API_BODIES`).
- With `OTEL_LOG_TOOL_DETAILS=1`, `tool_input` values over 512 characters are truncated and the total is bounded to ~4 K characters; tool content in spans is truncated at 60 KB per attribute by default.
- `OTEL_LOG_RAW_API_BODIES` is ignored in project and local settings; bodies include the full conversation, so enabling it implies consent to everything the other content flags reveal. Extended-thinking content is always redacted.
- Terminal sessions report `service.name` = `claude-code`; Code tab sessions in Claude Desktop report `claude-code-desktop`, so filters must include both.

## The argument in five moves
1. Claude Code can export usage, cost and tool activity for a whole organization as OpenTelemetry metrics, events and optional traces, switched on with environment variables.
2. Administrators pin the collector through managed settings, and choose protocols, mTLS, auth headers and cardinality settings that trade detail for storage cost.
3. Custom resource attributes (team, department, cost center) and repository and workflow tags make cost attributable, and the eight metrics give the headline numbers.
4. Events keyed by `prompt.id` and related IDs let you trace one prompt through API calls, tools, plugins, skills, hooks, compaction and subagents.
5. Redaction rules and opt-in `OTEL_LOG_*` flags control what content leaves the machine, and data goes only to the endpoint you configure.
6. The closing guidance maps security and cost questions to specific events, covering SIEM export, backend choices and Bedrock, so the telemetry turns into audit and ROI answers.
