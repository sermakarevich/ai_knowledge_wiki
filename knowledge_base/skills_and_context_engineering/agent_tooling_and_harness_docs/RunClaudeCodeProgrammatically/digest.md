> [[index|Wiki]] | [[summary|Summary]]

# Run Claude Code programmatically - Claude Code Docs — Digest

## 1. [[wiki/01-headless-overview-and-cli-basics|Headless Overview and CLI Basics]]

**In one sentence:** The Agent SDK exposes Claude Code's tools, agent loop and context management as a non-interactive CLI (`claude -p`) whose behavior in scripts and CI is controlled by flags such as `--bare`, `--output-format` and `--json-schema`, with defined rules for exit codes, background tasks, SIGTERM and piped input.

## Key points
- `claude -p "<prompt>"` runs Claude Code non-interactively; the Agent SDK gives "the same tools, agent loop, and context management that power Claude Code", as a CLI or as Python and TypeScript packages.
- Claude Code exits with code 0 on success and non-zero on failure. Invalid flags are reported on stderr before the run starts; failures inside the run (e.g. missing authentication) are printed as the result on stdout.
- `--bare` skips auto-discovery of hooks, skills, custom commands, subagents, plugins, MCP servers, auto memory and CLAUDE.md, so results are the same on every machine. It is "the recommended mode for scripted and SDK calls, and will become the default for -p in a future release."
- Without `--bare`, a `-p` session runs the hooks in `.claude/settings.json` and connects servers in `.mcp.json`, even in a folder you have never trusted, with no trust dialog and no per-server approval prompt.
- Bare mode never reads OAuth credentials or the keychain, so `ANTHROPIC_API_KEY` (or an `apiKeyHelper` in `--settings`) is needed; Bedrock, Google Cloud's Agent Platform and Microsoft Foundry still read their own credentials.
- A background Bash task is terminated about 5 seconds after the final result and stdin close. A background subagent or workflow keeps `-p` open until done, capped at 10 minutes of continuous idle waiting (`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`, 0 = no limit).
- SIGTERM exits with code 143 and records no result for the unfinished turn; send SIGINT or call the SDK's `interrupt()` first to end the turn cleanly.
- Piped stdin is capped at 10MB; `--output-format json` returns `total_cost_usd` and a per-model cost breakdown (client-side estimates); `--json-schema` puts validated output in `structured_output`.

## 2. [[wiki/02-output-formats-and-structured-output|Output Formats, Streaming, Events and Permissions]]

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

## 3. [[wiki/03-continuing-conversations|Continuing Conversations]]

**In one sentence:** Successive `claude -p` calls can share one conversation, either by using `--continue` for the most recent session or by capturing a session ID and passing it to `--resume` for a specific one.

## Key points
- `claude -p "..." --continue` continues the most recent conversation, so a follow-up request such as "Now focus on the database queries" builds on the earlier review.
- `--continue` can be chained: the docs show three calls in a row (initial review, database focus, summary of all issues).
- When running multiple conversations, capture the session ID with `claude -p "..." --output-format json | jq -r '.session_id'` and pass it to `--resume`.
- `--resume` finds the session by ID in any project on this machine, so the two commands can run from different directories.
- Before v2.1.223, Claude Code looked for the ID only in the current project directory and its git worktrees, so both commands had to run from the same directory.
- Instead of a session ID, `--resume` accepts the absolute path to a session's `.jsonl` transcript file, and Claude Code continues the conversation stored in that file.
- Next steps pointed to by the docs: Agent SDK quickstart, CLI reference, GitHub Actions, GitLab CI/CD.

## The argument in five moves

1. Claude Code's engine (tools, agent loop, context management) is available without a terminal UI: `claude -p` runs it as a plain command, or the SDK packages expose it in Python and TypeScript.
2. For scripts and CI to be reproducible and safe, the run must be isolated: `--bare` skips local hooks, MCP servers, memory and CLAUDE.md, and explicit rules cover exit codes, background tasks, SIGTERM and stdin limits.
3. Output must be machine-readable: `--output-format json`, `--json-schema` and `stream-json` return results, structured data and live events that CI can parse with `jq`.
4. Unattended runs need explicit control and failure signals: `--allowedTools`, permission modes and `--permission-prompts none` decide what runs without a human, while `api_retry`, `plugin_errors` and `mcp_server_errors` events expose problems that would otherwise pass silently.
5. A single call is not the limit: `--continue` and `--resume` (by session ID or transcript path) chain calls into one conversation, and the docs then point on to the SDK quickstart, CLI reference and GitHub Actions/GitLab CI.
