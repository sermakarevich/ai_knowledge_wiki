# How Claude remembers your project - Claude Code Docs

**Article:** [How Claude remembers your project - Claude Code Docs](https://code.claude.com/docs/en/memory) — Anthropic (Claude Code documentation), 2026

## Human Readable TL;DR

Claude Code starts every session like a new employee with amnesia, so it relies on two notebooks: a handbook you write (CLAUDE.md) and a diary Claude keeps for itself (auto memory). Both are handed to Claude at the start of the day, but they are more like friendly advice pinned to the wall than locked doors, so short, specific notes work best and anything that must never be broken needs a hard guard (a hook or a managed setting). Think of the handbook as a stack of pages from "company policy" down to "my own sticky notes", which Claude reads in that order. The diary is kept per project on your own machine, and only its first page or so is read each morning.

## TL;DR

Each Claude Code session begins with a fresh context window, and knowledge persists through two mechanisms: CLAUDE.md files (human-written, scoped to managed policy, user, project or local level, optionally AGENTS.md) and auto memory (Claude-written notes of four types: user, feedback, project, reference). Both are loaded as context, not enforced configuration. Files are concatenated from broadest to most specific scope; subdirectory files and path-scoped `.claude/rules/` load on demand. Good practice is under 200 lines per file, verifiable wording, no contradictions, and hooks or managed settings for anything that must be enforced. Auto memory lives at `~/.claude/projects/<project>/memory/`, shared across worktrees of one repo, with only the first 200 lines or 25KB of MEMORY.md loaded at startup. The page ends with a troubleshooting checklist and the `/memory`, `/context`, `/init` and `/doctor prompt-audit` tools.

---

## Problem & Motivation

A language model has no memory between sessions: each conversation starts with an empty context window, so a user would otherwise re-explain build commands, conventions and past corrections every time. The documentation addresses how to carry that knowledge forward without wasting context or creating false confidence. The core tension is that persistent instructions cost context tokens and can only guide, not force, the model's behavior. Teams also need to share instructions (project, organization) while keeping personal preferences private, and many repositories already hold instructions written for other coding agents (AGENTS.md, Cursor or Copilot rules). The page therefore explains where to put knowledge, how much to write, how it is loaded, and how to debug it when Claude seems to ignore it.

## Main Original Ideas

1. **Two complementary memory systems.** CLAUDE.md files hold instructions and rules you write (coding standards, workflows, architecture); auto memory holds learnings Claude writes itself (your preferences, corrections, context it cannot derive from code). Both load every session, but CLAUDE.md can be scoped to project, user or organization, while auto memory is per repository and machine-local.

2. **Context, not configuration.** Claude treats memory as context delivered as a user message after the system prompt, so compliance is not guaranteed. Enforcement belongs elsewhere: a PreToolUse hook to block actions, hooks for must-run steps, `permissions.deny` and other managed settings for organization rules, and `--append-system-prompt` for system-level instructions.

3. **Layered, concatenated scopes.** Managed policy, user, project and local files load from the broadest to the most specific, and files from the filesystem root down to the working directory are concatenated rather than overridden, so closer files are read last. Subdirectory files load only when Claude reads files there. `claudeMdExcludes` skips irrelevant ancestors in monorepos, but managed policy files can never be excluded.

4. **Path-scoped rules and imports.** `.claude/rules/` splits instructions into one-topic files; rules with `paths` frontmatter globs load only when Claude reads, writes or edits a matching file. `@path` imports (up to four hops) help organization but do not reduce context cost because imported files load at launch. External imports require a one-time approval dialog, since shared repositories could contain files others committed.

5. **AGENTS.md interoperability.** By default Claude reads AGENTS.md only when no CLAUDE.md or CLAUDE.local.md exists in the working directory or above. A "Project instructions" setting offers four modes (`claude-md-or-agents-md`, `claude-md-and-agents-md`, `claude-md`, `managed-only`), and `@AGENTS.md` imports, symlinks, `/init` and `/import` support migration from other tools.

6. **Selective auto memory with a bounded index.** Claude saves only what would be useful later and skips anything derivable from code or already in CLAUDE.md. A MEMORY.md index (first 200 lines or 25KB loaded) points to topic files read on demand, and Claude Code reminds Claude to shorten the index near the limit. Everything is plain markdown that you can inspect and edit via `/memory`.

7. **Built-in auditing tools.** `/context` confirms which memory files loaded, `/doctor prompt-audit` finds outdated or conflicting instruction files, `/doctor` proposes trims for oversized files, and the `InstructionsLoaded` hook logs what loads and why.

## Key Findings

The page gives concrete guidance rather than experiments. Instructions should be verifiable ("Use 2-space indentation", not "Format code properly"), grouped under headers, and kept under 200 lines per file, because longer files use more context and reduce adherence; contradictory instructions may be resolved arbitrarily. Add something to CLAUDE.md when Claude repeats a mistake, a code review reveals missing codebase knowledge, you retype the same correction, or a new teammate would need the same context; multi-step procedures belong in skills or path-scoped rules. The project-root CLAUDE.md survives `/compact` because it is re-read from disk, while conversation-only instructions, unloaded nested files and unmatched path-scoped rules do not. Auto memory is shared across all worktrees of a repo, is not shared across machines, is excluded from transcript cleanup, and is not passed into subagents (except forks). CLAUDE.md loads in full up to 4 MiB, whereas MEMORY.md is truncated at 200 lines or 25KB. Several limits and features are version-tied (for example AGENTS.md reading from v2.1.277, `/import` from v2.1.213, `/doctor prompt-audit` from v2.1.283).

## Suggestions & Future Directions

The page recommends keeping CLAUDE.md short and periodically reviewing it, including nested files and `.claude/rules/`, to remove stale or conflicting lines. It suggests moving area-specific rules into path-scoped rules or skills, using `~/.claude/rules/` or a home-directory import to share personal instructions across worktrees and projects, and putting conversation-only instructions into CLAUDE.md so they survive compaction. For teams, it advises deploying organization guidance through a managed CLAUDE.md for behavior and managed settings for enforcement, and removing older AGENTS.md workarounds (duplicate hooks, prose pointers) now that direct reading exists. Related resources point to configuration debugging, skills, settings and subagent memory. The page does not discuss research directions or planned features beyond this guidance.

## Authors & Institutions

Published by Anthropic as part of the official Claude Code documentation (code.claude.com/docs/en/memory). No individual authors are listed, and no publication date is given on the page as captured.
