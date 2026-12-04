# Explore the context window - Claude Code Docs

**Article:** [Explore the context window - Claude Code Docs](https://code.claude.com/docs/en/context-window) — Claude Code Docs (Anthropic), 2026-10-06

## Human Readable TL;DR

Claude Code keeps everything it knows about your session in one limited space called the context window. This includes your instructions, the files it has read, its own replies, and some hidden content. Some of this is loaded before you type anything, and more is added as Claude works. When the space gets nearly full, Claude Code shortens the history into a summary, and some items come back automatically while others are lost or only reload when needed. The page explains which items survive and what you can do to control this, such as compacting with a focus, clearing between tasks, or handing big reading jobs to a helper.

## TL;DR

The context window in Claude Code holds the system prompt, CLAUDE.md, auto memory, MCP tool names, skill descriptions, every file read, hook output and the conversation itself. Compaction summarizes history near the limit. Project-root CLAUDE.md, unscoped rules, auto memory and the plan-mode plan are re-injected from disk, and git status is read fresh. Path-scoped rules and nested CLAUDE.md files reload only on demand. Up to five recently touched files are re-read, with files over 5,000 tokens returned only as a path reference. Invoked skills are re-injected up to 5,000 tokens each and 25,000 total. Users can steer this with `/compact <focus>`, `/rewind`, `/autocompact`, `/clear`, subagents and `/context`.

---

## Problem & Motivation

Everything Claude does in a session depends on what is inside its context window, and that space is limited. Content from startup files, file reads, tool output and past replies all compete for it. Old conversation can crowd out the files that matter and costs tokens on every message. Users therefore need to know what is loaded, when it loads, and what happens to it when the window fills, so they can decide where to put important rules and how to keep sessions productive. The page answers this with a timeline of a realistic session and a table of what survives compaction.

## Main Original Ideas

1. **Session timeline of context contents.** Before the user types, CLAUDE.md, auto memory, MCP tool names and skill descriptions are already loaded, and AGENTS.md files, output styles or `--append-system-prompt` text may add more. While Claude works, each file read adds to context, path-scoped rules load alongside matching files, and a PostToolUse hook fires after each edit. The page uses representative token counts to show this.

2. **Subagents as separate context windows.** A subagent does research in its own window, so large file reads stay out of the main one. Only the summary and a small metadata trailer come back.

3. **Compaction survival table.** Each mechanism has a defined fate. The system prompt and output style still apply. Project-root CLAUDE.md, unscoped rules, auto memory and the plan-mode plan come back from disk. Git status is read fresh. Rules with `paths:` frontmatter and nested CLAUDE.md files reload on demand. Context added earlier by hooks is summarized away, and SessionStart hooks matching the compact source run again. Background commands and subagents keep running, and Claude is reminded of them so it does not start duplicates.

4. **Budgeted re-injection of files and skills.** Claude Code re-reads up to five files that Claude read or edited, most recently modified first. A file over 5,000 tokens comes back only as a path reference, shown as "Referenced file" rather than "Read". Invoked skill bodies are capped at 5,000 tokens per skill and 25,000 in total, oldest dropped first. Truncation keeps the start of a file, so the key instructions belong at the top of SKILL.md.

5. **Thinking-aware summarization.** Since v2.1.198 the summarization request inherits the session's extended thinking setting. It only affects how the summary is made and leaves session settings unchanged afterward.

6. **User-steerable compaction.** `/compact <focus>` keeps what the user chooses. `/rewind` with Summarize compacts part of the conversation. `/autocompact <tokens>` sets how full the window gets before the automatic pass. `/clear` resets between unrelated tasks, and delegating reads to subagents keeps contents out of the window.

## Key Findings

Rules that must persist across compaction should not use `paths:` frontmatter, or should live in the project-root CLAUDE.md. This is because path-scoped rules and nested CLAUDE.md files enter message history when their trigger file is read, so compaction summarizes them away. Compaction runs automatically near the limit, so a full window does not end the session. Larger windows of 1 million tokens are supported by Fable models, Sonnet 5 and later, Opus 4.6 and later, and Sonnet 4.6, with `[1m]` variants where applicable. Sonnet 5.5 and Sonnet 5 run with the 1M window and have no `[1m]` variant. Compaction works the same way at the larger limit, while the auto-compact point depends on model and configuration. The numbers in the visualization are representative, so the page points users to `/context` for a live breakdown by category with optimization suggestions, and `/memory` to open and edit the loaded files.

## Suggestions & Future Directions

The page recommends practical habits rather than future work. Compact with a focus before a long new task, use `/rewind` to compact only part of a conversation, compact earlier with `/autocompact 500k`, clear between unrelated tasks, and send large reads to subagents. It also links to related docs on extending Claude Code (CLAUDE.md vs skills vs rules vs hooks vs MCP), storing instructions and memories, subagents, best practices for managing context, prompt caching (which actions invalidate the cached prefix), and reducing token usage. It also points to documentation on default auto-compact thresholds per model, gateway behavior with `ANTHROPIC_BASE_URL`, and correcting a wrongly assumed window.

## Authors & Institutions

Published by Anthropic as part of the official Claude Code documentation (code.claude.com). No individual authors are named.
