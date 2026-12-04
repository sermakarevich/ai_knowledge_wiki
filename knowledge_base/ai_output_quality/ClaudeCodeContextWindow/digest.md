> [[index|Wiki]] | [[summary|Summary]]

# Explore the context window - Claude Code Docs — Digest

## 1. [[wiki/01-context-window|Claude Code Context Window]]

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

## The argument in five moves
1. The context window is everything Claude knows in a session, and a good part of it is already loaded before you type: CLAUDE.md, auto memory, MCP tool names and skill descriptions.
2. As work proceeds, it fills with file reads, path-scoped rules and hook output, while a subagent can do heavy research in its own window and return only a summary.
3. When the window nears its limit, compaction summarizes the history instead of ending the session.
4. What survives depends on the mechanism: some content is re-injected from disk, some reloads on demand, and some, like hook-added context and path-scoped rules, is summarized away, with caps on files and skills.
5. You can steer this yourself with `/compact <focus>`, `/rewind`, `/autocompact`, `/clear` and subagents, and check the live state with `/context` and `/memory`.
