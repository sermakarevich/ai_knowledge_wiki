> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Claude Code Context Window

**In one sentence:** Claude Code's context window holds everything Claude knows in a session (instructions, files read, its own replies, hidden content); startup content loads before you type, and when it fills up compaction summarizes the history, re-injecting some content from disk, reloading some on demand and summarizing the rest away.

## Key points
- Before you type anything, CLAUDE.md, auto memory, MCP tool names and skill descriptions already load into context; AGENTS.md files can load too, and output styles or `--append-system-prompt` text may add more.
- During work, each file read adds to context, path-scoped rules load alongside matching files, and a PostToolUse hook fires after each edit.
- A subagent does research in its own separate context window, so large file reads stay out of yours; only the summary and a small metadata trailer come back.
- After compaction, project-root CLAUDE.md, unscoped rules, auto memory and the plan-mode plan are re-injected from disk, while `paths:` rules and nested CLAUDE.md files reload only on demand.
- Claude Code re-reads up to five files Claude read or edited, most recently modified first; a file over 5,000 tokens returns only as a path reference ("Referenced file" instead of "Read").
- Invoked skill bodies are re-injected but capped at 5,000 tokens per skill and 25,000 tokens total, oldest dropped first; truncation keeps the start of the file, so put key instructions at the top of SKILL.md.
- Since v2.1.198 the summarization request inherits the session's extended thinking configuration (thinking on only if the session has it on).
- Compaction runs automatically near the limit, and you can steer it: `/compact <focus>`, `/rewind` + Summarize, `/autocompact <tokens>`, `/clear`, or delegating reads to subagents.

---

## What the timeline shows
A realistic session with representative token counts:
- **Before you type:** CLAUDE.md, auto memory, MCP tool names, skill descriptions load. AGENTS.md can load on its own or alongside CLAUDE.md. Your setup may add an output style or `--append-system-prompt` text.
- **As Claude works:** each file read adds to context; path-scoped rules load automatically with matching files; a PostToolUse hook fires after each edit.
- **Follow-up prompt:** a subagent handles research in its own context window. "Only the summary and a small metadata trailer come back."
- **End:** you run `/compact`, which replaces the conversation with a structured summary. Most startup content reloads automatically.

## What survives compaction
Compaction summarizes the conversation history to fit the window. As of v2.1.198 the summarization request inherits the session's extended thinking configuration. Thinking affects only how the summary is produced; session settings are unchanged afterward.

| Mechanism | After compaction |
|---|---|
| System prompt and output style | Both still apply |
| Project-root CLAUDE.md and unscoped rules | Re-injected from disk |
| Auto memory | Re-injected from disk |
| Git status snapshot | Claude Code reads a fresh one from your repository |
| The plan Claude wrote in plan mode | Re-injected from disk |
| Rules with `paths:` frontmatter | Claude Code reloads them on demand |
| Nested CLAUDE.md in subdirectories | Claude Code reloads them on demand |
| Files Claude read or edited | Claude Code re-reads up to five, most recently modified first |
| Invoked skill bodies | Re-injected, capped at 5,000 tokens per skill and 25,000 tokens total; oldest dropped first |
| Background commands and background subagents | Keep running; Claude Code reminds Claude which are still running so it doesn't start a duplicate |
| Context that hooks added earlier | Summarized with the rest of the conversation |
| SessionStart hooks that match the compact source | Claude Code runs them and adds their output to the compacted context |

Details:
- A file over 5,000 tokens comes back as a path reference without content, shown as *Referenced file* instead of *Read*.
- Path-scoped rules and nested CLAUDE.md files load into message history when their trigger file is read, so compaction summarizes them away. "If a rule must persist across compaction, drop the `paths:` frontmatter or move it to the project-root CLAUDE.md."
- Large skills are truncated to the per-skill cap; the oldest invoked skills drop once the total budget is exceeded. "Truncation keeps the start of the file, so put the most important instructions near the top of SKILL.md."

## When your context fills up
Claude Code compacts automatically near the limit, so a full window doesn't end the session. Actions you can take earlier:
- **Compact with a focus:** `/compact focus on the auth bug fix` before a long new task; the summary keeps what you choose rather than what the automatic pass guesses.
- **Compact part of the conversation:** `/rewind`, select a message, choose *Summarize from here* or *Summarize up to here*.
- **Compact earlier:** `/autocompact 500k` sets how full the window gets before the automatic pass runs.
- **Clear between tasks:** `/clear` when switching to unrelated work; old conversation crowds out needed files and costs tokens on every message.
- **Delegate large reads:** send research to a subagent so file contents stay in its window.

Larger windows: Fable models, Sonnet 5 and later, Opus 4.6 and later, and Sonnet 4.6 support a 1 million token context window (select a `[1m]` variant where applicable). Compaction works the same way at the larger limit. Sonnet 5.5 and Sonnet 5 run with the 1M window and have no `[1m]` variant. The auto-compact point depends on model and configuration; the docs point to default thresholds per model, gateway behavior with `ANTHROPIC_BASE_URL`, and a correction for a wrong assumed window (e.g. an LLM gateway alias).

## Check your own session
The visualization uses representative numbers. `/context` gives a live breakdown by category with optimization suggestions, including which CLAUDE.md and auto memory files loaded. `/memory` opens and edits those files.

## Related resources
- Extend Claude Code: CLAUDE.md vs skills vs rules vs hooks vs MCP
- Store instructions and memories: CLAUDE.md hierarchy and auto memory
- Subagents: delegate research to a separate context window
- Best practices: managing context as your primary constraint
- Prompt caching: which actions invalidate the cached prefix
- Reduce token usage: strategies for keeping context usage low

**Covers:** whole page "Explore the context window - Claude Code Docs" (documentation index header through Related resources)
