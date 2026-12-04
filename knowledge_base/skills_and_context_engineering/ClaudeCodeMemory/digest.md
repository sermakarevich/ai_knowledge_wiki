> [[index|Wiki]] | [[summary|Summary]]

# How Claude remembers your project - Claude Code Docs — Digest

## 1. [[wiki/01-memory-overview-and-claude-md|Memory Overview and CLAUDE.md]]

**In one sentence:** Each Claude Code session starts with a fresh context window, and two mechanisms (CLAUDE.md files you write and auto memory Claude writes) carry knowledge across sessions as context, not enforced rules, so CLAUDE.md files should be short, concrete, consistent and placed at the right scope.


- Every session begins with a fresh context window; knowledge carries over only through CLAUDE.md files (instructions you write, plus optionally a repository's AGENTS.md) and auto memory (notes Claude writes from your corrections and preferences).
- Both systems load at the start of every conversation, but Claude treats them as context, not enforced configuration; to block an action regardless, use a PreToolUse hook.
- Auto memory loads the first 200 lines or 25KB each session and is per repository, shared across worktrees; CLAUDE.md can be scoped to project, user, or org.
- CLAUDE.md files load from broadest to most specific scope (managed policy, user, project, local), so a project instruction appears in context after a user instruction.
- Add to CLAUDE.md when Claude repeats a mistake, a code review catches missed codebase knowledge, you retype the same correction, or a new teammate would need the same context; multi-step procedures or single-area rules belong in a skill or path-scoped rule.
- Target under 200 lines per CLAUDE.md; longer files use more context and reduce adherence, and imports do not reduce context cost because imported files also load at launch.
- Write verifiable instructions ("Use 2-space indentation", not "Format code properly"); contradictory instructions may be picked between arbitrarily.
- `/init` generates a starting CLAUDE.md, `/context` confirms it loaded under Memory files, and `/doctor prompt-audit` (v2.1.283+) reports outdated or conflicting instruction files without changing anything until asked.

## 2. [[wiki/02-imports-rules-and-personal-preferences|Imports, Rules and Personal Preferences]]

**In one sentence:** Claude Code concatenates every CLAUDE.md it finds from the filesystem root down to your working directory, lets you split instructions into optional path-scoped `.claude/rules/` files, gates external imports behind an approval dialog, and lets organizations push a managed CLAUDE.md that guides behavior but does not enforce it.


- An import is "external" when its path resolves outside the working directory; the first time Claude Code meets one in a project it shows an approval dialog, and if you decline, the imports stay disabled and the dialog does not reappear.
- User-scope files (`~/.claude/CLAUDE.md`, `~/.claude/rules/`) are trusted without the dialog, except in Cowork sessions on the desktop, where imports resolving outside the working directory are skipped.
- CLAUDE.md and CLAUDE.local.md load from the working directory and every directory above it; files are concatenated, not overridden, ordered from root down, so closer files are read last, and CLAUDE.local.md comes after CLAUDE.md at each level.
- Subdirectory CLAUDE.md files are not loaded at launch; they are included when Claude reads files in those subdirectories. Block-level HTML comments are stripped before injection, saving context tokens.
- `--add-dir` does not load CLAUDE.md from extra directories unless `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` is set.
- `.claude/rules/` holds one-topic markdown files found recursively; rules without `paths` frontmatter load at launch, while path-scoped rules trigger only when Read, Write or Edit touches a matching file. `paths` is the only frontmatter field read.
- Brace expansion in `paths` shares one budget of 1,000 expanded patterns and 4 MiB per rule; over-budget patterns are used unexpanded and their literal braces match no files.
- User rules load before project rules, but neither overrides the other; on conflict Claude may follow either, so keep them consistent.
- A managed CLAUDE.md cannot be excluded by individual settings, but "CLAUDE.md instructions shape Claude's behavior but are not a hard enforcement layer"; use managed settings for enforcement.

## 3. [[wiki/03-monorepos-and-managing-claude-md|Monorepos, AGENTS.md and the start of auto memory]]

**In one sentence:** In monorepos you can skip irrelevant ancestor CLAUDE.md files with `claudeMdExcludes` (managed policy files can never be excluded), Claude Code can read AGENTS.md directly under a "Project instructions" setting that decides which instruction files load, and auto memory lets Claude save four kinds of notes for itself across sessions.


- `claudeMdExcludes` skips specific CLAUDE.md files by path or glob; patterns match absolute file paths, and the setting works at any layer (user, project, local, managed policy), with arrays merging across layers.
- Managed policy CLAUDE.md files cannot be excluded, so organization-wide instructions always apply.
- By default Claude reads AGENTS.md only when there is no CLAUDE.md, `.claude/CLAUDE.md` or CLAUDE.local.md in the working directory or above; if any exists, only the CLAUDE.md files are read. Reading AGENTS.md directly needs v2.1.277 or later.
- The "Project instructions" setting has four values: `claude-md-or-agents-md` (default), `claude-md-and-agents-md`, `claude-md`, and `managed-only`.
- To share one file with other tools, put `@AGENTS.md` in a CLAUDE.md (then add Claude-specific lines below), or symlink with `ln -s AGENTS.md CLAUDE.md`; on Windows prefer the import, because git may check out a symlink as a one-line text file.
- `/init` pulls in Cursor and Copilot rules (and more with `CLAUDE_CODE_NEW_INIT=1`); `/import` (v2.1.213+) appends a one-time copy of instruction files and carries over MCP servers, commands, subagents and skills.
- Auto memory saves four note types (user, feedback, project, reference), skips anything derivable from code or already in CLAUDE.md, and does not save every session.
- Auto memory is on by default in local sessions; toggle it in `/memory` (saved as `autoMemoryEnabled` in `~/.claude/settings.json`) or disable it with `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`.

## 4. [[wiki/04-auto-memory-and-troubleshooting|Auto memory and troubleshooting]]

**In one sentence:** Each git repository gets its own machine-local auto memory directory (a MEMORY.md index plus topic files, of which only the first 200 lines / 25KB of the index load at session start), which you can inspect and edit with /memory, and a set of documented checks explains why CLAUDE.md, AGENTS.md or instructions may not take effect.


- Auto memory lives at `~/.claude/projects/<project>/memory/`; `<project>` is derived from the git repository, so all worktrees and subdirectories of one repo share one directory, and outside a git repo the project root is used.
- You can move it with `autoMemoryDirectory` in settings.json (absolute path or starting with `~/`), or set `CLAUDE_CODE_PROJECT_DIR_NAME` beside `CLAUDE_CONFIG_DIR` (v2.1.234+) so all projects launched with that config dir share one directory.
- Only the first 200 lines or 25KB (whichever comes first) of MEMORY.md load at the start of each conversation; topic files are not loaded at startup, Claude reads them on demand. The limit applies only to MEMORY.md; CLAUDE.md loads in full up to 4 MiB.
- Auto memory is machine-local (not shared across machines or cloud environments), and memory files are excluded from the `cleanupPeriodDays` transcript retention sweep; they stay until you or Claude edit or delete them.
- The main conversation's auto memory is not loaded into subagents (except forks, which inherit the parent conversation); a subagent's own memory is a separate directory.
- `/memory` lists CLAUDE.md, CLAUDE.local.md and memory locations, toggles auto memory, and opens the auto memory folder; everything is plain markdown you can edit or delete.
- If CLAUDE.md is not followed: check `/context`, make instructions more specific, remove conflicts, and use hooks for must-run behavior, because CLAUDE.md is delivered as a user message with no guarantee of strict compliance.
- Project-root CLAUDE.md survives `/compact` (re-read from disk and re-injected); conversation-only instructions, unloaded nested CLAUDE.md files and unmatched path-scoped rules do not.

## The argument in five moves

1. Claude Code forgets everything between sessions, so it needs two carriers of memory: CLAUDE.md files you write and auto memory Claude writes, both loaded as context rather than enforced rules.
2. Because that context costs tokens and shapes adherence, CLAUDE.md should be short, concrete, consistent and placed at the right scope, with hooks reserved for anything that must always happen.
3. Claude Code stacks every CLAUDE.md from the root down to your working directory, and `.claude/rules/` lets you split instructions and load path-scoped ones only when matching files are touched.
4. Trust and scale controls follow: external imports need approval, `claudeMdExcludes` trims irrelevant files in monorepos, managed policy files cannot be excluded, and AGENTS.md can be read or imported for cross-tool sharing.
5. Auto memory adds Claude's own notes in a per-repository, machine-local directory, where only the first 200 lines or 25KB of MEMORY.md load at startup and topic files are read on demand.
6. Finally, `/memory`, `/context` and the troubleshooting checks let you inspect and edit all of it, and explain why instructions may not take effect, including what survives `/compact`.
