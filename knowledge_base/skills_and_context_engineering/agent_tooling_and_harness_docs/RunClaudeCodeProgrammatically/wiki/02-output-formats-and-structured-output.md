> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Output Formats, Streaming, Events and Permissions

**In one sentence:** `claude -p` can return plain JSON (with `.result` or schema-based `.structured_output`) or a live `stream-json` event stream whose system events (init, api_retry, plugin_install) let CI and UIs detect failures, while `--allowedTools`, `--permission-mode` and `--permission-prompts none` control what runs unattended.

## Key points
- `--output-format json` returns a JSON object; pipe it to `jq -r '.result'` for the text, or add `--json-schema '<schema>'` and read `jq '.structured_output'` for schema-shaped data.
- `--output-format stream-json --verbose --include-partial-messages` emits one JSON event per line; the last line is a result message with the final text, cost and session metadata.
- Subagent messages carry the spawning tool call's ID in `parent_tool_use_id` (null for the main conversation); by default only their `tool_use`/`tool_result` blocks appear, and `--forward-subagent-text` (v2.1.211+) or `CLAUDE_CODE_FORWARD_SUBAGENT_TEXT` adds text and thinking blocks.
- A `system/api_retry` event fires before each retry, with fields `attempt` (from 1), `max_retries`, `retry_delay_ms`, `error_status` and an `error` category (e.g. `rate_limit`, `overloaded`, `server_error`).
- A CI gate can fail on the `system/init` fields `plugin_errors` (plugins that didn't load) and `mcp_server_errors` (skipped `--mcp-config` entries, v2.1.219+); the keys are omitted when there are no errors.
- `--allowedTools "Bash,Read,Edit"` auto-approves tools; permission modes `auto`, `dontAsk` (denies everything that would prompt, for locked-down CI) and `acceptEdits` set a session baseline.
- `--permission-prompts none` (v2.1.259+) denies anything that would prompt, tells Claude not to retry, and removes tools like AskUserQuestion; denials show in `permission_denials` of the final result message.
- `--append-system-prompt` adds instructions while keeping defaults; `--system-prompt` replaces the default prompt entirely.

---

## Extract text and structured output

```
# Extract the text result
claude -p "Summarize this project" --output-format json | jq -r '.result'

# Extract structured output
claude -p "Extract function names from auth.py" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}' \
  | jq '.structured_output'
```

## Stream responses

Use `--output-format stream-json` with `--verbose` and `--include-partial-messages` to receive tokens as generated. Each line is a JSON event.

```
claude -p "Explain recursion" --output-format stream-json --verbose --include-partial-messages
```

- The last line is a result message with the final response text, cost, and session metadata.
- If the consumer reads slowly, Claude Code waits for queued output to drain before exiting, scaling with what is queued, capped at 30 seconds. Before v2.1.214 the cap was about two seconds, which could cut off the end of a large response.
- Filter text deltas with jq (`-r` raw strings, `-j` join without newlines):

```
claude -p "Write a poem" --output-format stream-json --verbose --include-partial-messages | \
  jq -rj 'select(.type == "stream_event" and .event.delta.type? == "text_delta") | .event.delta.text'
```

For callbacks and message objects, the source points to "Stream responses in real-time" in the Agent SDK docs.

## Follow subagent messages

- Subagent messages are assistant/user messages whose `parent_tool_use_id` is the ID of the tool call that spawned them; main-conversation messages carry null.
- The first message from a foreground subagent is a user message with the prompt that drives it.
- By default afterwards: the subagent's `tool_use` and `tool_result` blocks. With `--forward-subagent-text` or `CLAUDE_CODE_FORWARD_SUBAGENT_TEXT` (v2.1.211+): also text and thinking blocks.
- With either option, messages from subagents at every nesting depth are forwarded, whether spawned by the Agent tool or started as a forked skill. Nested ones carry the ID of the Agent or Skill call that started them, so the nesting tree can be rebuilt. Forked-skill-spawned subagents and forks inside subagents need v2.1.275+. Before v2.1.219 nested subagent messages didn't appear.
- Forked skills' first message is a user message with the skill content; before v2.1.265 only their `tool_use`/`tool_result` blocks appeared.

## Handle API retries

On a retryable error Claude Code emits `system/api_retry` before retrying. On v2.1.246+, when a 401/403 rejects an `apiKeyHelper` credential, the first two retries are quiet (no event), with the event emitted from the third consecutive retry; quiet retries still count toward `attempt`.

| Field | Type | Description |
|---|---|---|
| type | "system" | message type |
| subtype | "api_retry" | identifies this as a retry event |
| attempt | integer | current attempt number, starting at 1 |
| max_retries | integer | total retries permitted for this failure's cause, can be fewer than the session-wide budget |
| retry_delay_ms | integer | milliseconds until the next attempt |
| error_status | integer or null | HTTP status of the failed attempt, or null when no HTTP response |
| no_response | object, optional | present only when the attempt got no response headers in time; `waited_ms` and `retry_wait_ms`; `max_retries` then reflects the one retry this cause normally gets. Requires v2.1.261+ |
| error | string | `authentication_failed`, `oauth_org_not_allowed`, `account_on_hold`, `billing_error`, `rate_limit`, `overloaded`, `invalid_request`, `model_not_found`, `server_error`, `max_output_tokens`, `cloud_credential_error`, or `unknown` |
| uuid | string | unique event identifier |
| session_id | string | session the event belongs to |

## Read session metadata

The `system/init` event reports model, tools, MCP servers and loaded plugins. It is the first event unless startup events precede it:
- `plugin_install` events, when `CLAUDE_CODE_SYNC_PLUGIN_INSTALL` is set.
- `hook_started`, `hook_progress`, `hook_response` events while a SessionStart or Setup hook runs. v2.1.169–v2.1.203 delivered them in one batch after the hook completed (still before init); v2.1.204 restored live delivery.

An optional `capabilities` array (e.g. `interrupt_receipt_v1`, `interrupt_cancel_queued_v1`) lets you feature-detect instead of comparing versions; ignore unknown values. Requires v2.1.205+.

## Fail CI when a plugin or MCP server doesn't load

| Field | Type | Description |
|---|---|---|
| plugins | array | plugins that loaded, each with name and path |
| plugin_errors | array | load-time errors, each with plugin, type, message; includes unsatisfied dependency versions and `--plugin-dir` failures (missing path, invalid archive). A failed plugin is absent from `plugins`. Key omitted when no errors |

A failed `--plugin-dir` entry includes the resolved absolute path as `path` (v2.1.283+).

MCP: with `--mcp-config` and `-p`, Claude Code waits for pending servers before the first turn, up to `MCP_TIMEOUT` (30 seconds by default; v2.1.221+). A remote server with a cached tool list skips the wait, shows `pending`, and connects on first tool call. Invalid entries (e.g. a url entry with no type) are skipped, the run continues and exits cleanly, so check these fields:

| Field | Type | Description |
|---|---|---|
| mcp_servers | array | MCP servers in the session, each with name and status |
| mcp_server_errors | array | skipped `--mcp-config` entries, each with name, type, message. type: `unknown_type`, `url_missing_type`, `invalid_config`, `reserved_name` (treat unknown values as generic skip). Skipped servers absent from `mcp_servers`. Key omitted when no errors, so a CI gate can fail on a non-empty array. v2.1.219+ |

By hand in a terminal, a stderr warning such as `Warning: 1 MCP server skipped due to invalid config:` is printed. If stderr is redirected or captured (CI runner, SDK host), no warning is printed and only `mcp_server_errors` reports it (v2.1.219+).

## Track plugin installs

With `CLAUDE_CODE_SYNC_PLUGIN_INSTALL` set, `system/plugin_install` events are emitted while marketplace plugins install before the first turn.

| Field | Type | Description |
|---|---|---|
| type | "system" | message type |
| subtype | "plugin_install" | identifies this event |
| status | "started", "installed", "failed", "completed" | started/completed bracket the overall install; installed/failed report individual marketplaces |
| name | string, optional | marketplace name, on installed and failed |
| error | string, optional | failure message, on failed |
| uuid | string | unique event identifier |
| session_id | string | session the event belongs to |

## Auto-approve tools

`--allowedTools` lets Claude use tools without prompting. Listing Bash does the same for shell commands, except in a run that starts in auto mode, where a bare Bash entry is dropped as a broad allow rule and auto mode evaluates each command.

```
claude -p "Run the test suite and fix any failures" \
  --allowedTools "Bash,Read,Edit"
```

A run where nothing sets a permission mode takes the built-in starting mode, which can be auto, so pass the one you want:
- **auto**: `--permission-mode auto` has a classifier review most actions.
- **dontAsk**: denies every call that would otherwise prompt; useful for locked-down CI. Actions needing no approval in Manual mode still run (file reads in working directories, the read-only command set) as do those covered by `--allowedTools` or `permissions.allow`. AskUserQuestion, org-set "ask" connector tools, and MCP tools marked `requiresUserInteraction` are denied even when an allow rule matches.
- **acceptEdits**: writes files without prompting and auto-approves common filesystem commands (mkdir, touch, mv, cp). Other shell commands and network requests still need an `--allowedTools` entry or `permissions.allow` rule.

```
claude -p "Apply the lint fixes" --permission-mode acceptEdits
```

## Turn off permission prompts in unattended runs

Pass `--permission-prompts none` when nobody can answer prompts (e.g. a scheduled job). It matters most with a permission host: an Agent SDK app with a `canUseTool` callback, or an MCP tool via `--permission-prompt-tool`; without the flag the run waits for that host.
- Anything that would prompt is denied unless a PermissionRequest hook allows it; Claude is told nobody can approve and not to retry; the run continues.
- In a `-p` run with no host, requests are denied either way; the flag also tells Claude not to retry.
- Permission rules, PermissionRequest hooks and the permission mode still decide first; only unresolved requests are denied.

```
claude -p "Update the dependency pins and run the tests" --permission-mode auto --permission-prompts none
```

- Tools needing a person, such as AskUserQuestion, are removed; any MCP elicitation request no Elicitation hook answers is cancelled.
- With `stream-json`, denials appear as `permission_denied` system messages and the final result lists them in `permission_denials`.
- Requires v2.1.259+; earlier versions reject it with an unknown-option error.

## Create a commit

```
claude -p "Look at my staged changes and create an appropriate commit" \
  --allowedTools "Bash(git diff *),Bash(git log *),Bash(git status *),Bash(git commit *)"
```

`--allowedTools` uses permission rule syntax. The trailing ` *` enables prefix matching, so `Bash(git diff *)` allows any command starting with `git diff`. The space before `*` matters: `Bash(git diff*)` would also match `git diff-index`.

Command support in `-p` mode:
- User-invoked skills and custom commands work: include `/skill-name` in the prompt and it is expanded first.
- Terminal-only built-ins such as `/login` aren't available.
- `/model`, `/effort`, `/fast`, `/color`, `/rename` accept a value argument (e.g. `/model sonnet`); `/mcp` with no argument prints a text status summary (v2.1.205+).
- `/config key=value` changes a setting, e.g. `/config thinking=false`.
- `/output-style <style>` switches styles; alone it lists them (v2.1.269+).

## Customize the system prompt

`--append-system-prompt` adds instructions while keeping the default behavior. Example `review.sh`:

```
gh pr diff "$1" | claude -p \
  --append-system-prompt "You are a security engineer. Review for vulnerabilities." \
  --output-format json
```

`"$1"` is the first script argument: `bash review.sh 123` fetches the diff for PR 123. The review is printed as JSON, text in the `result` field. `--system-prompt` fully replaces the default prompt.

## Continue conversations (start)

`--continue` continues the most recent conversation; `--resume` with a session ID continues a specific one. On v2.1.257+, `--continue` opens a background session that has finished, but not one still running. The chunk ends as the review-then-follow-up example begins.

**Covers:** from the `--output-format json` extraction examples through "Customize the system prompt" and the opening of "Continue conversations".
