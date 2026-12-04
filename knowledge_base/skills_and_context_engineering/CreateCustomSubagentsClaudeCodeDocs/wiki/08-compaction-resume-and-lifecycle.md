> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Subagent Compaction, Forks, and Example Subagents

**In one sentence:** Subagents compact automatically like the main conversation, a fork is a subagent that inherits the whole conversation (and shares its prompt cache) to run side tasks in the background, and four example definitions (code reviewer, debugger, data scientist, database query validator) show how to scope tools and prompts.

## Key points
- Subagents use the same automatic compaction logic as the main conversation, trigger under the same conditions, and `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` applies to them too.
- Compaction is logged in subagent transcript files as a `compact_boundary` system entry with `"trigger": "auto"`; `preTokens` (e.g. 167189) is the token count before compaction.
- A fork inherits the full conversation, system prompt, tools, and model of the main session, but its own tool calls stay out of your conversation and only its final result comes back.
- Start a fork with `/subtask <task>` (Claude Code v2.1.212+); on v2.1.161 through v2.1.211 the command is `/fork`. When agent view is off, `/fork` starts the forked subagent instead.
- A fork's first request reuses the parent's prompt cache (identical system prompt and tool definitions), making it cheaper than a fresh subagent for tasks needing the same context; a fork can't spawn further forks.
- Fork mode is on by default in interactive sessions (v2.1.232+) and off in `-p` non-interactive mode and the Agent SDK; `CLAUDE_CODE_FORK_SUBAGENT` set to `1` turns it on everywhere and `0` turns it off everywhere. An `Agent(fork)` deny rule stops forks while keeping fork mode.
- Best practices: focused subagents, descriptions that single out one subagent (combined set within the 15,000-token description budget), minimal tool access, and version control for project subagents.
- The db-reader example uses a `PreToolUse` hook on Bash; the validation script exits with code 2 to block a write and returns an error via stderr.

---

## Automatic compaction
Subagents support automatic compaction using the same logic as the main conversation. Compaction triggers under the same conditions, and `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` applies to subagents as well. Compaction events are logged in subagent transcript files:

```json
{
  "type": "system",
  "subtype": "compact_boundary",
  "compactMetadata": {
    "trigger": "auto",
    "preTokens": 167189
  }
}
```

"The `preTokens` value shows how many tokens were used before compaction occurred."

## Fork the current conversation
- Run a forked subagent with `/subtask` (needs v2.1.212+). When agent view is off, `/subtask` isn't available and `/fork` starts the forked subagent; otherwise `/fork` copies the whole session into a new background session.
- A fork "inherits the entire conversation so far instead of starting fresh". This drops the input isolation subagents otherwise provide: same system prompt, tools, model, and message history as the main session.
- Use a fork when any other subagent would need too much background, or to try several approaches in parallel from the same starting point.
- Claude starts a fork by requesting the `fork` subagent type through the Agent tool; fork mode controls whether it can.
- Claude Code names the fork from the first words of the task. Example: `/subtask draft unit tests for the parser changes so far`
- The fork appears in a panel below the prompt, runs in the background, and its result arrives as a message in the main conversation.

### Observe and steer running forks
The panel has one row for the main session and one per fork. A finished fork's row is removed on success; a failed or stopped fork's row is kept for 30 seconds, as for any background subagent (before v2.1.232 finished forks were kept 30 seconds too).

| Key | Action |
|---|---|
| ↑ / ↓ | Move between rows |
| Enter | Open the selected fork's transcript and send it follow-up messages |
| x | Stop the selected fork if running, or dismiss its row if not. On the main session row, or the row of the fork whose transcript you opened with Enter, x types into the prompt instead |
| Esc | Return focus to the prompt input |

With a transcript open, follow-up messages and skills go to that agent, and built-in commands go to the main conversation:
- `/compact`, `/clear`, and `/rewind` act on the main conversation, so Claude Code asks for confirmation.
- `/model` and `/fast` set the main conversation's model and fast mode, not the viewed agent's, so they don't run from this view.
- Ctrl+Enter or Ctrl+X Ctrl+S makes the viewed agent read your message before its pending work finishes; shell commands or subagents it waits on that can move to the background do so. If it is writing a response or waiting on work that can't be backgrounded, it reads the message afterwards. Requires v2.1.286+.

### How forks differ from other subagents
| | Fork | Non-fork subagent |
|---|---|---|
| Context | Full conversation history | Fresh context with the prompt you pass |
| System prompt and tools | Same as main session | From the subagent's definition file, filtered for background runs |
| Model | Same as main session | From the subagent's `model` field |
| Permissions | Prompts surface in your terminal | Prompts surface in your main session when running in the background |
| Prompt cache | Shared with main session | Separate cache |

When spawning a fork through the Agent tool, Claude can pass `isolation: "worktree"` so edits go to a separate git worktree.

### Turn fork mode on or off
- On by default in interactive sessions (v2.1.232+); off by default with `-p` and in the Agent SDK. On earlier versions set `CLAUDE_CODE_FORK_SUBAGENT` to 1.
- With fork mode on: Claude can request the `fork` type; with no type it gets the general-purpose subagent (if still present); definition-based subagents such as Explore work as usual.
- All spawned subagents, fork or not, run in the background except the cases that stay in the foreground; the Agent tool's `run_in_background` parameter is removed.
- `CLAUDE_CODE_FORK_SUBAGENT`: `1` turns fork mode on in non-interactive mode and the Agent SDK too; `0` turns it off in every session.
- To keep fork mode but stop forks, deny the fork type with an `Agent(fork)` rule.

## Example subagents
Best practices: design focused subagents; write descriptions that single out one subagent (Claude uses the description to decide when to delegate; keep the set within the 15,000-token description budget); limit tool access; check project subagents into version control.

| Example | Tools | Model | Purpose |
|---|---|---|---|
| `code-reviewer` | Read, Grep, Glob, Bash (no Edit/Write) | inherit | Read-only review; runs `git diff`, checklist (readability, naming, duplication, error handling, secrets, input validation, test coverage, performance); feedback as Critical / Warnings / Suggestions |
| `debugger` | Read, Edit, Bash, Grep, Glob | (default) | Analyze and fix: capture error, reproduce, isolate, minimal fix, verify; outputs root cause, evidence, fix, testing approach, prevention |
| `data-scientist` | Bash, Read, Write | sonnet | SQL/BigQuery analysis with `bq`; explains query approach, assumptions, findings, next steps |
| `db-reader` | Bash | (default) | Read-only SELECT queries, enforced by a `PreToolUse` hook |

Debugger rule: "Focus on fixing the underlying issue, not the symptoms."

### Database query validator
The `db-reader` frontmatter sets `tools: Bash` and a `PreToolUse` hook with `matcher: "Bash"` running `./scripts/validate-readonly-query.sh`. This gives finer control than the `tools` field. Claude Code passes hook input as JSON via stdin; the script extracts the command, checks it against SQL write operations, and on a match exits with code 2 to block execution and returns an error message to Claude via stderr. The script can live anywhere in the project, but its path must match the hook's `command` field. The prompt tells the agent it cannot INSERT, UPDATE, DELETE, or modify schema and should explain it only has read access.

**Covers:** automatic compaction through the start of the database query validator example (the script itself is in the next chunk).
