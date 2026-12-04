> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Prompts, Invocation, Background Runs and Common Patterns

**In one sentence:** A custom subagent's prompt replaces the default system prompt, you can start a session as a subagent with `--agent`, subagents run in the foreground or background by a fixed order of rules, their errors and final reports are handled by Claude Code, and the main conversation is better than a subagent for iterative or latency-sensitive work.

## Key points
- Unless the agent's prompt is empty, a custom subagent's system prompt replaces the default Claude Code system prompt entirely, like `--system-prompt`; CLAUDE.md files and project memory still load through the normal message flow, even when `omitClaudeMd` is set.
- `claude --agent <name>` starts a session as that agent; plugin agents can be scoped (`my-plugin:security-reviewer`, `my-plugin:review:security` for a subfolder), and `"agent": "code-reviewer"` in `.claude/settings.json` sets a project default, which the CLI flag overrides.
- Foreground vs background is picked from the first matching case: team teammate (foreground), `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` (foreground), fork mode on (background, the interactive default), fork mode off (background by default, foreground when Claude needs the result).
- Background subagents surface every permission prompt in the main session; a grant that lasts beyond one tool call (e.g. for the rest of the session) applies to the whole session, including the main conversation. Esc denies one tool call without stopping the subagent.
- When an API error cuts off a subagent: foreground returns partial text with a cut-off note (or fails with "Agent terminated early due to an API error" if there was no text); background is marked failed and the message includes the last output. A configured fallback model chain switches the subagent to the first accepting model.
- Since v2.1.210, each subagent's final report is scanned: backslashes are inserted into text imitating Claude Code output (such as `<system-reminder>`, `Human:`, `Assistant:`), and a `[harness: subagent output matched instruction-shaped pattern(s):` marker line is prepended for tag imitation or permission-setting mentions. Nothing is removed or reworded, and it is not a substitute for restricting what a subagent can reach.
- Common patterns: isolate high-volume output (tests, docs, logs), run parallel research on independent areas, and chain subagents in sequence; parallel subagents cost their own tokens and their results consume main context.
- Use the main conversation for back-and-forth, shared-context phases, quick targeted changes, and latency-sensitive work; use subagents for verbose output, enforced tool restrictions, and self-contained work that returns a summary.

---

## System prompt and `--agent`
- A custom subagent's system prompt replaces the default Claude Code system prompt entirely (same as `--system-prompt`), unless the agent's prompt is empty.
- CLAUDE.md and project memory still load through the normal message flow, even when the definition sets `omitClaudeMd`.
- The agent name appears as `@<name>` in the startup header so you can confirm it is active.
- Works with built-in and custom subagents. The choice persists on resume: tool restrictions and model are restored with the conversation. If the agent no longer exists, the session continues with default tools and shows a warning naming the agent.
- Plugin subagent: `claude --agent security-reviewer`. Duplicate names across plugins: `claude --agent my-plugin:security-reviewer`. In a subfolder of `agents/`: `claude --agent my-plugin:review:security`.
- Default for every session in a project, in `.claude/settings.json`: `{ "agent": "code-reviewer" }`. The CLI flag overrides the setting.

## Run subagents in foreground or background
- Foreground subagents block the main conversation until complete; permission prompts pass through to you.
- Background subagents run concurrently; a permission prompt appears in the main session naming the subagent. Approve to continue, or press Esc to deny that one tool call without stopping the subagent.

Mode is chosen from the first case that applies:

| # | Case | Result |
|---|---|---|
| 1 | Spawned by an in-process agent team teammate | Foreground. Error if the definition sets `background: true`; also an error when a teammate sets `run_in_background: true` with fork mode off and background tasks not disabled |
| 2 | `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` | Foreground, in every kind of session, fork mode or not |
| 3 | Fork mode on (default in interactive sessions) | Background, forks and non-fork alike; Claude can't ask for foreground |
| 4 | Fork mode off (non-interactive `-p` and Agent SDK unless enabled) | Background by default, foreground when Claude needs the result; frontmatter `background: true` keeps a subagent in background |

- A skill with `context: fork` follows "Run skills in a subagent" rules instead.
- Background subagents run with a smaller built-in tool set than foreground ones, except conversation forks and resumed foreground subagents.
- A background subagent can leave a background Bash/PowerShell command running past its turn; Claude Code notifies it when that command ends.
- Results arrive as a completion notification in a later turn; Claude waits for it and, if asked about progress, says it is still running. Before v2.1.211, Claude sometimes reported results for unfinished subagents.
- Steering: with fork mode off, ask Claude for background or foreground; press Ctrl+B to background a running task.
- Panel rows: on success the row is removed immediately and `/tasks to see subagents` shows in the footer for 30 seconds (open the transcript with `/tasks` + Enter); before v2.1.232 the row stayed 30 seconds. On failure or stop, the row stays 30 seconds; press `x` to clear sooner. A completed subagent stays in `/tasks` marked done for 30 seconds with its detail view open; failed or stopped ones leave the list. Before v2.1.208 a completed subagent left immediately.

## Subagent names
- Claude can name a subagent via the `name` parameter on the Agent tool call, possibly without asking you. The name makes it addressable: Claude can message or resume it by name after it finishes.
- In an interactive session with agent teams enabled, a named subagent spawned from the main conversation launches as a teammate instead, unless the call is a fork or passes `isolation` on the call itself. An `isolation` value in frontmatter doesn't prevent this, and the teammate runs in the main session's working directory.

## API errors in subagents
- If a response is cut off mid-stream with text but no tool calls, Claude Code prompts the subagent to continue (also in interactive sessions); the run ends on the error only once continuations are used up.
- Foreground: a rate limit, overload or server error after text output returns the partial output with a note that the subagent didn't finish. No output, or only tool calls, fails with `Agent terminated early due to an API error` plus detail. In v2.1.199 the tool-calls-only case returned an empty partial result with only the cut-off note.
- Background: marked failed; the end message names the API error and includes the last output.
- With a fallback model chain, a covered failure (e.g. model unavailable) switches the subagent to the first model that accepts the request.
- Once the error clears, ask Claude to retry or resume the subagent.

## Subagent output scanning
Claude Code scans each final report before Claude reads it, because a subagent may have read files, web pages or command output you never reviewed, which can carry instructions aimed at the main conversation. It never removes or rewords anything; two changes may appear:
- **Backslash insertion:** into text imitating Claude Code's output, such as a `<system-reminder>` tag or a line starting with `Human:` or `Assistant:`.
- **Marker line:** a line starting with `[harness: subagent output matched instruction-shaped pattern(s):` is prepended when the report imitates a tag like `<system-reminder>` or mentions settings such as `bypassPermissions` or `--dangerously-skip-permissions` (text stays as written).

- The scan doesn't judge maliciousness or change what an instruction can do: tool calls still go through permission checks and sandboxing.
- A returned report arrives under a header saying instructions or approval claims in it are the subagent's words and carry no authority from you; a background report arrives in a completion notification marked as an automated event.
- Requires Claude Code v2.1.210 or later.

## Common patterns
- **Isolate high-volume operations:** tests, doc fetches and log processing stay in the subagent's context; only the summary returns. Example prompt: "Use a subagent to run the test suite and report only the failing tests with their error messages".
- **Run parallel research:** "Research the authentication, database, and API modules in parallel using separate subagents". Each explores independently and Claude synthesizes; best when paths don't depend on each other. Many detailed results consume main context, and each subagent spends its own tokens. For work that must keep running in parallel or won't fit one context window, use separate sessions and let Claude pass findings between them.
- **Chain subagents:** each returns results to Claude, which passes relevant context to the next. Example: "Use the code-reviewer subagent to find performance issues, then use the optimizer subagent to fix them".

## Choose between subagents and main conversation
| Use the main conversation when | Use subagents when |
|---|---|
| Task needs frequent back-and-forth or iterative refinement | Task produces verbose output you don't need in main context |
| Multiple phases share significant context (planning, implementation, testing) | You want to enforce specific tool restrictions or permissions |
| Quick, targeted change | Work is self-contained and can return a summary |
| Latency matters: a non-fork subagent starts fresh and may need time to gather context | |

**Covers:** "Unless the agent's prompt is empty" through "Choose between subagents and main conversation" (system prompt and `--agent`, foreground/background, names, API errors, output scanning, common patterns)
