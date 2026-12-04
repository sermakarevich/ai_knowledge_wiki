> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Hook, Compaction, Subagent, Survey, Retention and Managed-Settings Events

**In one sentence:** Claude Code emits OTel events for official-plugin hook metrics, compaction, subagent completion, feedback surveys, retention sweeps and resolved managed settings, each with its own attributes, so you can monitor plugin behavior, context compaction, subagent work, cleanup and policy state from your own observability stack.

## Key points
- `claude_code.hook_plugin_metrics` is emitted only by plugins installed from an official Anthropic marketplace; third-party marketplace plugins and user-configured hooks do not emit it. It carries up to 20 plugin-defined metric keys matching `^[a-z][a-z0-9_]{0,39}$`, with boolean or number values.
- `claude_code.compaction` records `trigger` ("auto" or "manual"), `success`, `duration_ms`, `pre_tokens` and `post_tokens` (approximate), and `error`. For manual compactions, `precompute_reuse` says whether `/compact` reused a summary prepared in the background ("hit") or computed a fresh one ("miss_custom_instructions", "miss_hook", "miss_not_ready").
- `claude_code.subagent_completed` is for rolling up tool use and run time by subagent type. For token or cost rollups, use the token and cost counters filtered to `query_source "subagent"`, because the event's `total_tokens` covers only the final request, not a sum across the run.
- Subagent names are redacted: built-in and official-marketplace plugin agents appear verbatim, other agent names become "custom" and other plugin names become "third-party", unless `OTEL_LOG_TOOL_DETAILS=1` is set. `final_model` and `model_swapped` need Claude Code v2.1.212 or later.
- `claude_code.retention_sweep` fires once per cleanup sweep (deleting data older than `cleanupPeriodDays`, default 30 days). `result` is "complete" or "skipped" with a `skip_reason`; `files_past_cutoff` above zero means files outlived the retention period. Requires v2.1.227 or later.
- A sweep is delayed at least 10 minutes if another session ran one in the last 24 hours on the same machine, so a session that exits sooner emits nothing; `claude -p --bare` runs no sweep and emits nothing.
- `claude_code.managed_settings_resolved` fires at session start, on later changes, and when a managed policy refuses to start or ends the session (`error.type` lists seven reasons). It needs v2.1.274 or later; setting `OTEL_LOG_MANAGED_SETTINGS=1` adds the redacted `managed_settings.settings` and the `managed_settings.resolved_sha256` digest.
- `claude_code.feedback_survey` links the events of one survey via `appearance_id`; `enabled_via_override` (boolean) lets you confirm that `CLAUDE_CODE_ENABLE_FEEDBACK_SURVEY_FOR_OTEL` is applied across a fleet.

---

## Plugin hook metrics event
Logged when an official-marketplace plugin hook emits per-invocation metrics. Use it to monitor plugin behavior such as finding rates, costs and durations from your own observability stack.

Event name: `claude_code.hook_plugin_metrics`. Attributes:
- All standard attributes
- `event.name`: "hook_plugin_metrics"
- `event.timestamp`: ISO 8601 timestamp
- `event.sequence`: per-process counter for ordering events
- `plugin_id`: plugin identifier in `<name>@<marketplace>` form
- `hook_event`: hook event type that emitted the metrics
- Up to 20 plugin-emitted metric keys; names match `^[a-z][a-z0-9_]{0,39}$`; values are boolean or number

## Compaction event
Logged when conversation compaction completes. Event name: `claude_code.compaction`.

| Attribute | Meaning |
|---|---|
| `trigger` | "auto" or "manual" |
| `success` | "true" or "false" |
| `duration_ms` | Compaction duration |
| `pre_tokens` | Approximate token count before compaction |
| `post_tokens` | Approximate token count after compaction |
| `error` | Error message when compaction failed |
| `precompute_reuse` | Only set when trigger is "manual". Auto-compaction can prepare a summary in the background before the context window fills; this records whether `/compact` reused it. "hit" = reused; "miss_custom_instructions", "miss_hook", "miss_not_ready" give the reason a fresh summary was computed |

Standard attributes plus `event.name` ("compaction"), `event.timestamp` and `event.sequence` also apply.

## Subagent completed event
Logged when a subagent finishes and returns its result to the conversation that started it. Event name: `claude_code.subagent_completed`. The "subagent" category also counts requests from agent-based hooks, which emit no subagent event.

| Attribute | Meaning |
|---|---|
| `agent_type` | Subagent type. Built-in names and official-marketplace plugin agents appear verbatim; others become "custom" unless `OTEL_LOG_TOOL_DETAILS=1` |
| `agent.source` | Where the definition came from: built-in, plugin, or a settings source such as userSettings or projectSettings |
| `is_built_in` | Whether the subagent is a built-in type |
| `is_async` | Whether it ran in the background |
| `total_tokens` | Token footprint of the final API request only: input, cache creation, cache read and output tokens, roughly the context size at completion. Not a sum across the run |
| `total_tool_uses` | Number of tool calls across the whole run |
| `duration_ms` | Run time in milliseconds |
| `model` | Model the subagent was resolved to run |
| `final_model` | Model that produced the final response; differs from `model` after a mid-run switch such as a fallback. v2.1.212+ |
| `model_swapped` | Whether more than one model served the requests. v2.1.212+ |
| `plugin_id_hash`, `plugin.name` | For plugin-provided agents. Official-marketplace names verbatim; others become "third-party" unless `OTEL_LOG_TOOL_DETAILS=1` |

## Feedback survey event
Logged when a session quality survey is shown or answered. Event name: `claude_code.feedback_survey`.
- `event_type`: survey lifecycle event, e.g. "appeared", "responded", "transcript_prompt_appeared"
- `appearance_id`: unique ID linking the events for one survey instance
- `survey_type`: which survey; "session" is the "How is Claude doing?" rating prompt
- `response`: the user's selection on responded events
- `enabled_via_override`: true when `CLAUDE_CODE_ENABLE_FEEDBACK_SURVEY_FOR_OTEL` is set; a boolean, not a string; present on session survey events

## Retention sweep event
Logged once per run of the retention cleanup sweep, which deletes session transcripts and other application data older than `cleanupPeriodDays`. The sweep runs in the background at most once per session, and a run that deletes nothing still emits the event. Event name: `claude_code.retention_sweep`. Requires v2.1.227+. Like every OTel event, it goes only to the backend you configure.

When Claude Code can't safely determine the retention period, it pauses the sweep and emits the event with `result` "skipped" and a `skip_reason`. If managed settings set `cleanupPeriodDays`, that value pins the retention period and the sweep runs even if a lower-priority settings file is broken. If `managed-settings.json` itself can't be read, the sweep still pauses unless the managed tier supplies `cleanupPeriodDays` elsewhere (server-managed settings or a `managed-settings.d/` drop-in). Deletion counters are present only when `result` is "complete".

| Attribute | Meaning |
|---|---|
| `result` | "complete" when the sweep ran, "skipped" when paused |
| `period_days` | `cleanupPeriodDays` from merged settings, or 30 when none sets it. On skipped events, the value the sweep would have used |
| `used_default` | "true" when no readable source sets `cleanupPeriodDays` |
| `skip_reason` | Only when skipped (see below) |
| `transcripts_deleted` | Session transcripts (top-level `~/.claude/projects/*/*.jsonl`) deleted |
| `transcripts_exempted_desktop` | Transcripts past retention kept under the Claude Desktop and Cowork rule; not counted in `files_past_cutoff`. v2.1.248+ |
| `session_files_deleted` | Session-files sweep artifacts deleted: transcripts plus companion files (sidecars, recordings, tool results) |
| `artifacts_deleted` | Total items deleted across covered data directories; a floor, not an exact file count |
| `files_retained_fresh` | Files inspected and left because within retention; a floor; nonzero is normal |
| `files_past_cutoff` | Files older than retention that failed to delete (e.g. permission error, file held open). Above zero means files outlived retention; zero isn't proof none did, since a failed directory removal counts toward `error_count` |
| `error_count` | Errors while listing or deleting files |

`skip_reason` values:
- "user_source_disabled": user settings excluded (e.g. `--setting-sources` or SDK `settingSources`) and no enabled source provides `cleanupPeriodDays`
- "settings_unknowable": a settings file couldn't be read or parsed, so `cleanupPeriodDays` or `desktopSessionCleanupPeriodDays` may be set to a value Claude Code can't see
- "settings_invalid_key_set": settings have validation errors and one of those keys is explicitly set, so falling back to the default could delete or keep files against that setting

Timing: if a sweep ran in any session on the same machine in the last 24 hours, this session's sweep is delayed at least 10 minutes, so a session that exits sooner emits nothing. With `claude -p --bare`, no sweep runs and nothing is emitted.

## Managed settings resolved event
Logged with the managed settings a session resolved: once at session start, again when managed settings or the policy helper's state changes, and when Claude Code refuses to start or ends the session. Use it to find machines on an unexpected managed source, machines whose policy helper is failing, and why a machine refused to start. Event name: `claude_code.managed_settings_resolved`. Requires v2.1.274+.

By default the event carries the managed sources and policy helper state, not the settings themselves. To add the redacted `managed_settings.settings` attribute and the `managed_settings.resolved_sha256` digest, set `OTEL_LOG_MANAGED_SETTINGS=1`:
- Set it in the `env` block of managed settings, user settings, or `--settings`, or in the launch environment. Project or local settings don't turn it on, because a cloned repository can write them.
- Server-managed settings can set it without the security approval dialog, because it only adds your organization's own redacted policy to an event your organization already receives.
- In an interactive session in an untrusted folder, Claude Code doesn't export the refusal event.

Attributes:
- `managed_settings.trigger`: "startup" (session start), "change" (managed settings or helper state changed later), or "refused" (a managed policy stopped the session). A change event is sent only when an attribute differs from the last event sent; a changed setting value counts even when `OTEL_LOG_MANAGED_SETTINGS` is off.
- `error.type` (only on refused events):

| Value | Meaning |
|---|---|
| "helper_failed" | A policy helper run failed |
| "policy_invalid" | Managed settings contain an error that stops startup, or an admin source failed to load for a reason other than a denied read, so organization login or provider enforcement can't be checked |
| "provider_not_allowed" | Session would use an API provider, or send traffic to a host, not in the managed `allowedProviders` list. v2.1.285+ |
| "consent_rejected" | User rejected the security approval dialog for server-managed settings |
| "force_refresh_failed" | The settings fetch required by `forceRemoteSettingsRefresh` failed |
| "gateway_rejected" | A Claude apps gateway answered the managed settings load with HTTP 403 |
| "version_below_minimum" | Claude Code version is below `requiredMinimumVersion` or above `requiredMaximumVersion` |
| "_OTHER" | The Claude apps gateway managed settings load failed for another reason |

**Covers:** Plugin hook metrics event through managed settings resolved event (end of chunk 10)
