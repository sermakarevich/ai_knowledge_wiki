---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Run Claude Code programmatically - Claude Code Docs

### Q1. What does `--bare` skip in a `claude -p` run, and why is it recommended for scripts and CI?
> [!tip]- Answer
> It skips auto-discovery of hooks, skills, custom commands, subagents, plugins, MCP servers, auto memory and CLAUDE.md, so results are the same on every machine. A hook in a teammate's `~/.claude` or an MCP server in `.mcp.json` will not run. The docs say it will become the default for `-p` in a future release. See [[wiki/01-headless-overview-and-cli-basics|Headless Overview and CLI Basics]].

### Q2. How does authentication change in bare mode, and which providers are unaffected?
> [!tip]- Answer
> Bare mode never reads OAuth credentials or the keychain, so you need `ANTHROPIC_API_KEY` or an `apiKeyHelper` passed through `--settings`. Bedrock, Google Cloud's Agent Platform and Microsoft Foundry still read their own credentials. See [[wiki/01-headless-overview-and-cli-basics|Headless Overview and CLI Basics]].

### Q3. What happens to background tasks and to SIGTERM when a `-p` run ends?
> [!tip]- Answer
> A background Bash task is terminated about 5 seconds after the final result. A background subagent or workflow keeps `-p` open, up to a 10-minute idle-wait cap (`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`). SIGTERM exits with code 143 and records no result for the unfinished turn; send SIGINT or call the SDK's `interrupt()` first for a clean end. See [[wiki/01-headless-overview-and-cli-basics|Headless Overview and CLI Basics]].

### Q4. Which three `--output-format` values exist, and where do you find the text result versus schema-shaped data?
> [!tip]- Answer
> They are `text` (default), `json` and `stream-json`. With `json`, the text is in `.result`; adding `--json-schema` puts validated data in `.structured_output`. Streaming needs `--verbose --include-partial-messages` to get token deltas, one JSON event per line. See [[wiki/02-output-formats-and-structured-output|Output Formats, Streaming, Events and Permissions]].

### Q5. How can a CI job detect that a plugin or MCP server silently failed to load?
> [!tip]- Answer
> Check the `system/init` event: `plugin_errors` lists plugins that failed, and `mcp_server_errors` (v2.1.219+) lists skipped `--mcp-config` entries. Both keys are omitted when there are no errors, so a non-empty array can fail the gate. When stderr is captured, no warning is printed, so these fields are the only signal. See [[wiki/02-output-formats-and-structured-output|Output Formats, Streaming, Events and Permissions]].

### Q6. Compare `--allowedTools`, `--permission-mode dontAsk` and `--permission-prompts none` for unattended runs.
> [!tip]- Answer
> `--allowedTools` auto-approves the listed tools. `dontAsk` denies every call that would otherwise prompt, suiting locked-down CI. `--permission-prompts none` (v2.1.259+) also denies unresolved prompts, but additionally tells Claude not to retry and removes tools like AskUserQuestion; denials appear in `permission_denials`. See [[wiki/02-output-formats-and-structured-output|Output Formats, Streaming, Events and Permissions]].

### Q7. You run a review, then want a follow-up in the same conversation while other conversations also run. Which flag and steps do you use?
> [!tip]- Answer
> `--continue` only picks the most recent conversation, which is risky with several running. Capture the ID with `--output-format json | jq -r '.session_id'` and pass it to `--resume`. `--resume` also accepts an absolute path to a `.jsonl` transcript, and from v2.1.223 it finds the session in any project on the machine. See [[wiki/03-continuing-conversations|Continuing Conversations]].

### Q8. Evaluation: You are building a nightly CI job that reviews PRs with `claude -p`. Which flags would you choose, and what trade-offs do you accept?
> [!tip]- Answer
> Use `--bare` for reproducibility (supplying context explicitly via `--append-system-prompt`, `--mcp-config`), an API key for auth, and `--output-format json` with `--json-schema` so the result is parseable. Add `--permission-mode dontAsk` or `--permission-prompts none` plus a narrow `--allowedTools` list, and fail on `plugin_errors`/`mcp_server_errors`. The trade-off is losing local CLAUDE.md, skills and memory, so you must pass needed context yourself; use `--resume` by ID only if later steps must share state. See [[wiki/01-headless-overview-and-cli-basics|Headless Overview and CLI Basics]] and [[wiki/02-output-formats-and-structured-output|Output Formats, Streaming, Events and Permissions]].
