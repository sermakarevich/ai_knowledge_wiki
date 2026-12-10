> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Headless Overview and CLI Basics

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

---

## Introduction
The Agent SDK "is available as a CLI for scripts and CI/CD, or as Python and TypeScript packages for full programmatic control." This page covers the CLI (`claude -p`); the SDK packages add structured outputs, tool approval callbacks and native message objects.

```
claude -p "Find and fix the bug in auth.py" --allowedTools "Read,Edit,Bash"
```

## Basic usage
Add `-p` (or `--print`) to any `claude` command. Not every option combines with `-p`: Claude Code rejects `--bg`, and rejects `--cloud` with a task description (error names the conflict). `--cloud` with a session ID and `-p` queues a message into that cloud session and exits.

Options often combined with `-p`:
- `--continue` for continuing conversations
- `--allowedTools` for auto-approving tools
- `--output-format` for structured output

```
claude -p "What does the auth module do?"
```

### Start faster with bare mode
`--bare` skips auto-discovery of hooks, skills, custom commands, subagents, installed plugins, MCP servers, auto memory, and CLAUDE.md. Without it, `claude -p` loads the same context as an interactive session, including anything in the working directory or `~/.claude`. Useful in CI: a hook in a teammate's `~/.claude` or an MCP server in `.mcp.json` will not run.

Partial exception: a directory named with `--add-dir` has its `.claude/skills/` loaded, but its `.claude/commands/` and `.claude/agents/` are still skipped.

```
claude --bare -p "Summarize README.md" --allowedTools "Read"
```

In bare mode Claude has the Bash, file read and file edit tools. Pass other context with flags:

| To load | Use |
|---|---|
| System prompt additions | `--append-system-prompt`, `--append-system-prompt-file` |
| Settings | `--settings <file-or-json>` |
| MCP servers | `--mcp-config <file-or-json>` |
| Custom agents | `--agents <file-or-json>` |
| A plugin | `--plugin-dir <path>`, `--plugin-url <url>` |

Bare mode also limits the running session:
- **MCP servers:** only servers supplied on the command line (e.g. `--mcp-config`) connect. Interactive sessions also skip the automatic IDE connection unless `--ide` is passed.
- **System reminders:** Claude gets prompts and tool results without the system reminders; e.g. it is not told when a previously read file changes on disk, and gets no list of available skills (including from `--add-dir`).
- **Background tasks:** none run. A command that reaches its timeout stops instead of moving to the background.

Before v2.1.286 these limits held only partly: an interactive `--bare` session connected normal MCP servers, every `--bare` session sent system reminders, and background tasks stayed available.

### Background tasks at exit
- Background Bash task (dev server, watch build): shell terminated about five seconds after the final result and stdin close, so a task finishing just after can still deliver output.
- Background subagent or workflow: `claude -p` stays open until it completes, since its result is part of the final output.
- Default wait ends after 10 minutes of continuous idle waiting; then Claude Code stops what is still running and drops the partial result. Change with `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`, or 0 for no limit.
- Monitor watch: Claude Code waits until it times out or the ten-minute cap ends the wait. By default a watch times out five minutes after it starts.

### Stop a run with SIGTERM
- SIGTERM (e.g. `kill`, process supervisor) gives exit code 143; the in-progress turn is left unfinished with no result recorded. To end the turn, send SIGINT or call the SDK's `interrupt()` first.
- Claude Code terminates the process tree of any running Bash command, runs SessionEnd hooks, and exits. While exiting it starts no new tool call, no new model request, and no hook other than SessionEnd.
- Running command: recorded as killed in the session.
- Permission prompt pending: with SIGTERM the prompt stays unanswered; if the SDK closes the session, it ends Claude Code's input first and the prompt is cancelled as soon as input ends.
- On resume, the interrupted turn is left as is and the next prompt drives the conversation. Set `CLAUDE_CODE_RESUME_INTERRUPTED_TURN=1` to continue the interrupted turn instead.

### If the working directory is deleted
The session keeps running. When a turn starts while the directory is missing, Claude Code emits a warning in stream-json output, and shell commands fail until the directory exists again.

## Examples
Substitute files from your own project. In CI or scripts, add `--bare`.

### Pipe data through Claude
```
cat build-error.txt | claude -p 'concisely explain the root cause of this build error' > output.txt
```
- With `--output-format json`, the payload includes `total_cost_usd` and a per-model cost breakdown. With `--continue` or `--resume`, the run reports the conversation's whole total, earlier runs included. Both are client-side estimates and can differ from the actual bill.
- Piped stdin is capped at 10MB; beyond that Claude Code exits with a clear error and non-zero status. For larger inputs, write to a file and reference its path in the prompt.
- If stdin cannot be read (e.g. the parent disconnected), a warning goes to stderr and the command-line prompt is used. Before v2.1.211, an unreadable stdin on Windows crashed the session or exited silently.

### Add Claude to a build script
Used as a project-specific linter, piping the diff so Claude needs no Bash permission to read it:

```
{
  "scripts": {
    "lint:claude": "git diff main | claude -p \"you are a typo linter. for each typo in this diff, report filename:line on one line and the issue on the next. return nothing else.\""
  }
}
```
Run with `npm run lint:claude`. Escaped double quotes keep it portable to Windows.

### Get structured output
`--output-format` options:
- `text` (default): plain text
- `json`: structured JSON with result, session ID and metadata
- `stream-json`: newline-delimited JSON for real-time streaming

```
claude -p "Summarize this project" --output-format json
```
Text result is in the `result` field. For a schema, combine `--output-format json` with `--json-schema`; metadata (session ID, usage) comes back with the output in `structured_output`:

```
claude -p "Extract the main function names from auth.py" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}'
```
- An invalid schema makes `claude` exit with `Error: --json-schema is not a valid JSON Schema` plus the validator's diagnostic.
- Schemas using `format` (e.g. `"format": "email"`) are accepted, but `format` is an annotation and not enforced.
- Before v2.1.205, an invalid schema was silently ignored (unstructured text returned) and any schema containing `format` was treated as invalid.

The chunk ends at "Use a tool like jq to parse the response and extract specific fields:".

**Covers:** Documentation Index through the start of the jq parsing note under "Get structured output"
