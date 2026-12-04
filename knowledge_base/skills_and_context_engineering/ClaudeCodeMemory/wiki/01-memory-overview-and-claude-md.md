> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Memory Overview and CLAUDE.md

**In one sentence:** Each Claude Code session starts with a fresh context window, and two mechanisms (CLAUDE.md files you write and auto memory Claude writes) carry knowledge across sessions as context, not enforced rules, so CLAUDE.md files should be short, concrete, consistent and placed at the right scope.

## Key points
- Every session begins with a fresh context window; knowledge carries over only through CLAUDE.md files (instructions you write, plus optionally a repository's AGENTS.md) and auto memory (notes Claude writes from your corrections and preferences).
- Both systems load at the start of every conversation, but Claude treats them as context, not enforced configuration; to block an action regardless, use a PreToolUse hook.
- Auto memory loads the first 200 lines or 25KB each session and is per repository, shared across worktrees; CLAUDE.md can be scoped to project, user, or org.
- CLAUDE.md files load from broadest to most specific scope (managed policy, user, project, local), so a project instruction appears in context after a user instruction.
- Add to CLAUDE.md when Claude repeats a mistake, a code review catches missed codebase knowledge, you retype the same correction, or a new teammate would need the same context; multi-step procedures or single-area rules belong in a skill or path-scoped rule.
- Target under 200 lines per CLAUDE.md; longer files use more context and reduce adherence, and imports do not reduce context cost because imported files also load at launch.
- Write verifiable instructions ("Use 2-space indentation", not "Format code properly"); contradictory instructions may be picked between arbitrarily.
- `/init` generates a starting CLAUDE.md, `/context` confirms it loaded under Memory files, and `/doctor prompt-audit` (v2.1.283+) reports outdated or conflicting instruction files without changing anything until asked.

---

## Documentation Index
The page points to the full documentation index at /docs/llms.txt, to discover all pages before exploring further.

## Two ways to carry knowledge across sessions
- **CLAUDE.md files:** instructions you write to give Claude persistent context. Claude can also read a repository's AGENTS.md files, on their own or alongside CLAUDE.md.
- **Auto memory:** notes Claude writes itself based on your corrections and preferences.

The page covers: writing and organizing CLAUDE.md files; using an existing AGENTS.md; scoping rules with `.claude/rules/`; configuring auto memory; troubleshooting ignored instructions.

## CLAUDE.md vs auto memory
Quote: "Claude treats them as context, not enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead. The more specific and concise your instructions, the more consistently Claude follows them."

| | CLAUDE.md files | Auto memory |
|---|---|---|
| Who writes it | You | Claude |
| What it contains | Instructions and rules | Learnings and patterns |
| Scope | Project, user, or org | Per repository, shared across worktrees |
| Loaded into | Every session | Every session (first 200 lines or 25KB) |
| Use for | Coding standards, workflows, project architecture | Your preferences, corrections you give Claude, project context Claude can't derive from the code |

Use CLAUDE.md to guide behavior; auto memory lets Claude learn from corrections without manual effort. Subagents can also maintain their own auto memory.

## CLAUDE.md files
Plain-text markdown files giving persistent instructions for a project, your personal workflow, or your organization; read at the start of every session.

### When to add to CLAUDE.md
Treat it as the place you write down what you'd otherwise re-explain. Add when:
- Claude makes the same mistake a second time
- A code review catches something Claude should have known about this codebase
- You type the same correction into chat that you typed last session
- A new teammate would need the same context to be productive

Keep it to facts held every session: build commands, conventions, project layout, "always do X" rules. Multi-step procedures or rules for one part of the codebase go to a skill or a path-scoped rule.

### Choose where to put CLAUDE.md files
Listed in load order, broadest to most specific.

| Scope | Location | Purpose | Examples | Shared with |
|---|---|---|---|---|
| Managed policy | macOS: `/Library/Application Support/ClaudeCode/CLAUDE.md`; Linux and WSL: `/etc/claude-code/CLAUDE.md`; Windows: `C:\Program Files\ClaudeCode\CLAUDE.md` | Organization-wide instructions managed by IT/DevOps | Company coding standards, security policies, compliance requirements | All users in organization |
| User instructions | `~/.claude/CLAUDE.md` | Personal preferences for all projects | Code styling preferences, personal tooling shortcuts | Just you (all projects) |
| Project instructions | `./CLAUDE.md` or `./.claude/CLAUDE.md` | Team-shared instructions for the project | Project architecture, coding standards, common workflows | Team members via source control |
| Local instructions | `./CLAUDE.local.md` (add to .gitignore) | Personal project-specific preferences | Your sandbox URLs, preferred test data | Just you (current project) |

CLAUDE.md and CLAUDE.local.md files in the directory hierarchy above the working directory load at launch; files in subdirectories load on demand when Claude reads files in those directories. For large projects, split instructions into topic-specific files using project rules, which scope instructions to file types or subdirectories.

### Set up a project CLAUDE.md
- Store in `./CLAUDE.md` or `./.claude/CLAUDE.md`; include build and test commands, coding standards, architectural decisions, naming conventions, common workflows. Shared via version control, so keep to project-level standards.
- To confirm it loaded, run `/context` and check the list under Memory files.
- `/init` analyzes the codebase and generates a starting file with build commands, test instructions and conventions; if a CLAUDE.md exists, it suggests improvements rather than overwriting.
- Setting `CLAUDE_CODE_NEW_INIT=1` makes `/init` interactive and multi-phase: it asks which artifacts to set up (CLAUDE.md files, skills, hooks), explores the codebase with a subagent, asks follow-up questions, and presents a reviewable proposal before writing files. The variable only changes how `/init` runs, so it can stay set.

### Write effective instructions
Write instructions concrete enough to verify:
- "Use 2-space indentation" instead of "Format code properly"
- "Run npm test before committing" instead of "Test your changes"
- "API handlers live in src/api/handlers/" instead of "Keep files organized"

Keep files short, organized, consistent:
- **Size:** under 200 lines per file. Move instructions relevant to part of the codebase into path-scoped rules, which load only for matching files. Imports organize a long file but don't reduce context cost.
- **Structure:** group related instructions under markdown headers and bullets; organized sections are easier to follow than dense paragraphs.
- **Consistency:** if two instructions contradict, Claude may pick one arbitrarily. Periodically review CLAUDE.md files, nested ones in subdirectories, and `.claude/rules/` to remove outdated or conflicting instructions.

#### Audit your instruction files
- Run `/doctor prompt-audit`; Claude looks for instructions written for older models, references to nonexistent files or commands, and files that contradict each other. It returns findings with proposed edits; nothing changes until you ask.
- Default coverage: CLAUDE.md, CLAUDE.local.md, AGENTS.md, plus rules, skills, commands, subagents and output styles under `.claude/` and `~/.claude/`. Pass a path to audit one target, e.g. `/doctor prompt-audit .claude/skills/deploy`.
- Runs through the bundled `/claude-api` skill; unavailable if that skill is off in `skillOverrides` or via `disableBundledSkills`. Requires Claude Code v2.1.283 or later.

### Import additional files
- Use `@path/to/import` syntax; imported files expand and load at launch alongside the referencing CLAUDE.md.
- Relative and absolute paths allowed; relative paths resolve relative to the file containing the import, not the working directory.
- Imports can be recursive, to a maximum depth of four hops.
- Paths with spaces need a backslash before each space (without it the path ends at the first space); a path in quotes isn't imported at all. Example: `- API conventions @Design\ Docs/api-conventions.md`
- Import parsing skips Markdown code spans and fenced code blocks; wrap a path in backticks (`` `@README` ``) to keep it literal.
- Example: `See @README for project overview and @package.json for available npm commands for this project.` then `# Additional Instructions` and `- git workflow @docs/git-instructions.md`.
- For private per-project preferences, create `CLAUDE.local.md` at the project root; it loads alongside CLAUDE.md and is treated the same. Add it to `.gitignore`. With `CLAUDE_CODE_NEW_INIT=1`, `/init` with the personal option does this for you.
- A gitignored CLAUDE.local.md exists only in the worktree where it was created; to share personal instructions across worktrees, import a file from your home directory instead (the chunk ends before the example).

**Covers:** Documentation Index through "Import additional files" (start of the chunk, ending at the worktree-sharing note)
