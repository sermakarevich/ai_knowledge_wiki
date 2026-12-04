> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Run Claude Code programmatically - Claude Code Docs — In Plain Language

## What is this about?

Claude Code is usually something you chat with in a terminal. This page of the docs explains how to use it **without chatting**: you give it one instruction, it does the work, and it hands back an answer that a script can read.

The trick is a single flag, `-p` (short for "print"). Run `claude -p "your request"` and Claude Code:

- does the job on its own,
- prints the result,
- and exits, like any other command-line tool.

Behind it is the **Agent SDK**. It gives you the same tools, the same "think, act, check" loop and the same memory handling that power the interactive Claude Code. You can reach it from the command line, or from Python and TypeScript packages.

The page also covers:

- how to make runs repeatable,
- how to get clean, machine-readable output,
- how to control what Claude may do with nobody watching,
- how to continue a conversation across several calls.

## Why does it matter?

A human at a keyboard can click "yes" on a prompt, notice something odd, or retry. An automated job (a nightly check, a build pipeline, a bot) has no one to do that. So three things need to be solved:

1. **Sameness.** The job should behave the same on your laptop and on a build server.
2. **Readability.** Another program must be able to read the answer without guessing.
3. **Safety and visibility.** Claude must not run things it shouldn't, and quiet failures must not go unnoticed.

Without these, an AI step in a pipeline is a black box that works "sometimes". With them, it becomes a normal, testable building block.

There is also a security point. Unless you say otherwise, a `-p` run reads the project's own settings and connects to the servers listed in `.mcp.json`. It does this even in a folder you have never trusted, with no warning dialog. For scripts, the docs recommend a stricter mode.

## How does it work?

**1. Run it like a command.**
`claude -p "..."` runs the task. Exit code 0 means success and anything else means failure. Bad flags are reported on stderr before the run starts. Problems during the run, such as missing login, appear as the result text.

**2. Make it identical everywhere with `--bare`.**
This flag skips everything found on the local machine: hooks, skills, custom commands, subagents, plugins, MCP servers, memory and `CLAUDE.md`. The docs call it the recommended mode for scripts and say it will become the default for `-p` later. Bare mode does not use your normal login, so you must supply `ANTHROPIC_API_KEY`. Cloud providers such as Bedrock keep using their own credentials.

**3. Choose the output shape.**
- `--output-format json` returns one JSON object. `jq -r '.result'` pulls out the text. It also includes the cost (`total_cost_usd`), which is an estimate.
- `--json-schema '<schema>'` asks for an answer in a shape you define. The checked answer arrives in `structured_output`.
- `--output-format stream-json` sends one event per line while the work happens, which suits live displays.

**4. Watch for trouble in the events.**
- `system/api_retry` appears before each retry, with the attempt number, the delay and the reason, such as rate limit or overloaded.
- `system/init` lists `plugin_errors` and `mcp_server_errors`. A pipeline can fail the build if either is present.
- Messages from helper agents (subagents) carry `parent_tool_use_id`, so you can tell who said what.

**5. Decide what runs without asking.**
- `--allowedTools "Bash,Read,Edit"` pre-approves those tools.
- Permission modes set the baseline. `dontAsk` denies anything that would need a prompt, which suits locked-down CI.
- `--permission-prompts none` also denies such actions and tells Claude not to retry. The denials are listed in `permission_denials` in the final result.
- `--append-system-prompt` adds your instructions to the defaults. `--system-prompt` replaces the defaults entirely.

**6. Know the edge rules.**
- Background shell tasks are stopped about 5 seconds after the final result.
- A background subagent keeps the run open until it finishes, but waits at most 10 minutes idle by default.
- SIGTERM exits with code 143 and loses the unfinished turn. Send SIGINT first for a clean stop.
- Piped input is capped at 10 MB.

**7. Chain calls into one conversation.**
- `--continue` picks up the most recent conversation.
- `--resume <session-id>` picks a specific one. Get the ID from the JSON output (`.session_id`).
- `--resume` also accepts the path to a saved `.jsonl` transcript file.
- Since v2.1.223 it finds the session from any directory on the machine.

## Where can this be used?

- **Pull-request review in CI.** Run a review on each change, then gate on the structured result.
- **Scheduled jobs.** Nightly code health checks, dependency reviews or report generation.
- **Multi-step scripts.** Review the code, then use `--continue` to focus on the database queries, then ask for a summary of all issues.
- **Parallel work.** Several conversations at once, each tracked by its own session ID.
- **Custom apps.** A dashboard that shows live progress by reading `stream-json`.
- **Data extraction.** Turn messy text into clean JSON with `--json-schema`.
- **Locked-down environments.** Servers where no person is present and every unapproved action must be refused.

The docs point onward to the Agent SDK quickstart, the CLI reference, GitHub Actions and GitLab CI/CD.

## Conclusions & takeaways

- `claude -p` turns Claude Code from a chat tool into a normal command that scripts can call.
- Use `--bare` for any scripted or CI use. It removes surprises from local settings. It is also safer, because unattended runs would otherwise load project hooks and servers without any prompt.
- Ask for JSON or a schema, not free text. Parsing prose is fragile.
- Unattended means explicit. List allowed tools, pick a permission mode and let denials fail loudly.
- Treat events as health signals. Retry events, plugin errors and MCP errors tell you things the final answer may hide.
- Use `--continue` or `--resume` instead of re-explaining context. Capture session IDs when you run more than one conversation.
- Plan for shutdown: SIGINT first, then SIGTERM, to keep results.
- Cost figures are estimates made on the client side. Do not use them as billing records.

## Jargon decoder

| Term | Plain meaning |
|------|---------------|
| Headless / programmatic | Running without the interactive screen, so scripts or machines can drive it. |
| `-p` (print mode) | The flag that makes Claude Code run one task, print the answer and exit. |
| Agent SDK | The toolkit (CLI, Python, TypeScript) that exposes Claude Code's engine for your own programs. |
| `--bare` | A clean-room mode that ignores local settings, memory and add-ons so runs are identical everywhere. |
| MCP server | An add-on service that gives Claude extra tools or data. |
| Hook | A small script that runs automatically at certain moments in a session. |
| Structured output | An answer that follows a shape you defined (a JSON schema), so code can rely on it. |
| `stream-json` | Output as a live feed of small JSON events, one per line. |
| Session ID | A label for one conversation, used to resume it later. |
| Subagent | A helper Claude that the main Claude starts for a sub-task. |
| Permission mode | A rule set for what Claude may do without asking, such as `dontAsk`. |
| Exit code | A number a program returns when done: 0 means success, anything else means failure. |
