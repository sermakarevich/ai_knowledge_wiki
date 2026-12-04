> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Auto memory and troubleshooting

**In one sentence:** Each git repository gets its own machine-local auto memory directory (a MEMORY.md index plus topic files, of which only the first 200 lines / 25KB of the index load at session start), which you can inspect and edit with /memory, and a set of documented checks explains why CLAUDE.md, AGENTS.md or instructions may not take effect.

## Key points
- Auto memory lives at `~/.claude/projects/<project>/memory/`; `<project>` is derived from the git repository, so all worktrees and subdirectories of one repo share one directory, and outside a git repo the project root is used.
- You can move it with `autoMemoryDirectory` in settings.json (absolute path or starting with `~/`), or set `CLAUDE_CODE_PROJECT_DIR_NAME` beside `CLAUDE_CONFIG_DIR` (v2.1.234+) so all projects launched with that config dir share one directory.
- Only the first 200 lines or 25KB (whichever comes first) of MEMORY.md load at the start of each conversation; topic files are not loaded at startup, Claude reads them on demand. The limit applies only to MEMORY.md; CLAUDE.md loads in full up to 4 MiB.
- Auto memory is machine-local (not shared across machines or cloud environments), and memory files are excluded from the `cleanupPeriodDays` transcript retention sweep; they stay until you or Claude edit or delete them.
- The main conversation's auto memory is not loaded into subagents (except forks, which inherit the parent conversation); a subagent's own memory is a separate directory.
- `/memory` lists CLAUDE.md, CLAUDE.local.md and memory locations, toggles auto memory, and opens the auto memory folder; everything is plain markdown you can edit or delete.
- If CLAUDE.md is not followed: check `/context`, make instructions more specific, remove conflicts, and use hooks for must-run behavior, because CLAUDE.md is delivered as a user message with no guarantee of strict compliance.
- Project-root CLAUDE.md survives `/compact` (re-read from disk and re-injected); conversation-only instructions, unloaded nested CLAUDE.md files and unmatched path-scoped rules do not.

---

## Each project gets its own memory
Each project gets its own memory directory at `~/.claude/projects/<project>/memory/`. The `<project>` path comes from the git repository, so all worktrees and subdirectories in the same repo share one auto memory directory. Outside a git repo, the project root is used.

If you set `CLAUDE_CODE_PROJECT_DIR_NAME` beside `CLAUDE_CONFIG_DIR`, Claude Code uses that name as the `<project>` directory under `<config dir>/projects/`, whichever repository you launch it in, so projects launched with that config directory share one auto memory directory. Requires v2.1.234 or later.

To store auto memory elsewhere, set `autoMemoryDirectory` in settings.json. It is read from any settings scope: user, project, local, policy, or `--settings`.

```json
{ "autoMemoryDirectory": "~/my-custom-memory-dir" }
```

The value must be an absolute path or start with `~/`. When set in a project's `.claude/settings.json` or `.claude/settings.local.json`, it is honored under the same workspace trust rule as hooks in settings files. While `permissions.blockReadsOutsideWorkingDirectories` is on, Claude Code loads no auto memory from a directory that a repository-supplied settings file chooses and saves none to it, wherever that directory sits.

The directory layout:

```
~/.claude/projects/<project>/memory/
├── MEMORY.md           # Index, one line per memory, loaded into every session
├── user_role.md        # One memory
├── feedback_testing.md # One memory
└── ...                 # Any other topic files Claude creates
```

MEMORY.md is an index; Claude uses it to keep track of what is stored where. Auto memory is machine-local. Claude Code deletes old session transcripts after `cleanupPeriodDays`, but memory files are excluded from that sweep.

## How it works
- Limits: first 200 lines of MEMORY.md, or first 25KB, whichever comes first, load at the start of every conversation. Content beyond is not loaded. Claude keeps MEMORY.md concise by moving detail into topic files.
- After Claude writes to MEMORY.md, Claude Code measures it against the 200-line / 25KB limits. Near a limit, it reminds Claude to shorten it: one line per entry, detail into topic files, merge or drop stale entries. Over a limit, the write still succeeds but an error tells Claude to rewrite the index, because everything past the limit is dropped on the next load.
- The limit applies only to MEMORY.md. A CLAUDE.md of up to 4 MiB loads in full; a larger file is skipped. "Shorter files produce better adherence."
- Topic files (e.g. `user_role.md`) are not loaded at startup; Claude reads them on demand with standard file tools.
- Subagents: the main conversation's auto memory isn't loaded into them, except a fork. A subagent's own memory (enabled with the subagent `memory` field) is a separate directory.
- Messages like "Saved 2 memories" or "Recalled 2 memories" mean Claude is writing or reading the memory directory.
- When Claude writes a memory file that begins with YAML frontmatter, Claude Code records the write time in a `modified` field (ISO 8601). Files with frontmatter get it on their next write, including older files; Claude Code never adds frontmatter to a file without it. Requires v2.1.214+.

## Audit and edit your memory
Auto memory files are plain markdown you can edit or delete at any time. Run `/memory` to browse and open them.

### View and edit with /memory
- Lists CLAUDE.md, CLAUDE.local.md and other memory locations across user and project scopes, including entries for files that don't exist yet.
- Toggles auto memory on or off and opens the auto memory folder.
- Selecting a nonexistent file creates it first. To see which CLAUDE.md and rules files loaded, run `/context`.
- GUI editors (e.g. VS Code) open in a separate window and you can keep using the session; before v2.1.216, `/memory` waited for you to close the file. Terminal editors such as Vim take over the terminal.
- Asking Claude to remember something ("always use pnpm, not npm", "remember that the API tests require a local Redis instance") saves it to auto memory. To put it in CLAUDE.md, say "add this to CLAUDE.md" or edit via `/memory`.

## Troubleshoot memory issues

### Claude isn't following my CLAUDE.md
CLAUDE.md is delivered as a user message after the system prompt, not as part of it, so there's no guarantee of strict compliance, especially for vague or conflicting instructions. To debug:
1. Run `/context` and check the Memory files list for your CLAUDE.md and CLAUDE.local.md.
2. Check the file is in a location that gets loaded.
3. Make instructions more specific: "Use 2-space indentation" beats "format code nicely."
4. Look for conflicting instructions across files; Claude may pick one arbitrarily.
5. Check for competition with built-in guidance: for commit/PR rules, turn off built-ins with `includeGitInstructions` and set text with `attribution`.
6. If something must run at a specific point (before every commit, after each file edit), use a hook; hooks run as shell commands at fixed lifecycle events regardless of what Claude decides.
7. For system-prompt-level instructions use `--append-system-prompt` (suited to scripts/automation).
8. Use the `InstructionsLoaded` hook to log which CLAUDE.md and rules files load, when and why.

### My AGENTS.md isn't loading
By default Claude reads AGENTS.md only when there is no CLAUDE.md or CLAUDE.local.md in your working directory or above it. Check in order:
1. Look for CLAUDE.md, `.claude/CLAUDE.md` or CLAUDE.local.md in the working directory or above (other than `~/.claude/CLAUDE.md`). If found, it is read instead unless Project instructions is set to `claude-md-and-agents-md`.
2. Confirm `claude --version` is v2.1.277+. Before v2.1.281, some sessions (Amazon Bedrock, telemetry disabled) couldn't load AGENTS.md; update to v2.1.281+.
3. In `/config`, confirm Project instructions isn't `claude-md` or `managed-only`. If the setting isn't shown, your session can't load AGENTS.md.

To confirm it was read, run `/memory` and look for its path (before v2.1.280 it wasn't listed; ask Claude instead). To keep an existing CLAUDE.md, or if your session can't load AGENTS.md, add a CLAUDE.md next to AGENTS.md that imports it.

### I don't know what auto memory saved
Run `/memory` and select the auto memory folder; everything is plain markdown to read, edit or delete.

### My CLAUDE.md is too large
- Files over 200 lines consume more context and may reduce adherence; files over 4 MiB are skipped.
- Use path-scoped rules to load instructions only for matching files, or trim. Splitting into `@path` imports helps organization but doesn't reduce context, since imports load at launch.
- A warning appears at startup and in `/status` for an over-length file, and when files each within the length add up past a combined limit. Each CLAUDE.md, rules file and `@path` import counts separately.
- `/doctor` proposes trims for a checked-in CLAUDE.md: it cuts what Claude can derive from the codebase (directory layouts, dependency lists, architecture overviews) and keeps pitfalls, rationale and non-default conventions. Requires v2.1.206+.

### Instructions seem lost after /compact
Project-root CLAUDE.md survives compaction: Claude re-reads it from disk and re-injects it. Nested CLAUDE.md files and rules with `paths:` frontmatter reload as Claude reads files they apply to. A lost instruction was given only in conversation, lives in a nested CLAUDE.md not yet reloaded, or is a path-scoped rule not yet matched. Put conversation-only instructions in CLAUDE.md.

## Related resources
- Debug your configuration: diagnose why CLAUDE.md or settings aren't taking effect
- Skills: package repeatable workflows that load on demand
- Settings: configure Claude Code behavior with settings files
- Subagent memory: let subagents maintain their own auto memory

**Covers:** "Each project gets its own memory" through "Related resources" (end of the page)
