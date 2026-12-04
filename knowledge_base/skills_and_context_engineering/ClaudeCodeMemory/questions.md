---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: How Claude remembers your project - Claude Code Docs

### Q1. What two mechanisms carry knowledge across Claude Code sessions, and how do they differ in who writes them and how strictly Claude follows them?
> [!tip]- Answer
> CLAUDE.md files are instructions you write; auto memory is notes Claude writes itself from your corrections. Both load at the start of each session, but Claude treats them as context, not enforced configuration. To block an action no matter what, use a PreToolUse hook. See [[wiki/01-memory-overview-and-claude-md|Memory Overview and CLAUDE.md]].

### Q2. In what order are CLAUDE.md scopes loaded, and what does that mean for a project instruction versus a user instruction?
> [!tip]- Answer
> They load from broadest to most specific: managed policy, user, project, local. A project instruction therefore appears in context after a user instruction. Target under 200 lines per file, and imports do not cut context cost because imported files also load at launch. See [[wiki/01-memory-overview-and-claude-md|Memory Overview and CLAUDE.md]].

### Q3. When does Claude Code show the external-imports approval dialog, and what happens if you decline?
> [!tip]- Answer
> It appears the first time a project memory file imports a path that resolves outside the working directory. If you decline, those imports stay disabled and the dialog does not appear again. User-scope files such as `~/.claude/CLAUDE.md` are trusted without it, except in Cowork sessions. See [[wiki/02-imports-rules-and-personal-preferences|Imports, Rules and Personal Preferences]].

### Q4. How do path-scoped rules in `.claude/rules/` differ from rules without `paths` frontmatter, and what is the only frontmatter field read?
> [!tip]- Answer
> Rules without `paths` load at launch, like `.claude/CLAUDE.md`. Path-scoped rules load only when Claude uses Read, Write or Edit on a matching file. `paths` is the only field read; others are ignored without error. See [[wiki/02-imports-rules-and-personal-preferences|Imports, Rules and Personal Preferences]].

### Q5. Why is a managed CLAUDE.md the wrong tool for blocking specific commands, and what should you use?
> [!tip]- Answer
> A managed CLAUDE.md shapes Claude's behavior but is not a hard enforcement layer. Settings rules such as `permissions.deny` or `sandbox.enabled` are enforced by the client regardless of what Claude decides. Use managed CLAUDE.md for style, compliance reminders and behavioral guidance. See [[wiki/02-imports-rules-and-personal-preferences|Imports, Rules and Personal Preferences]].

### Q6. When does Claude read AGENTS.md by default, and how can you make it load alongside CLAUDE.md?
> [!tip]- Answer
> By default Claude reads AGENTS.md only if there is no CLAUDE.md, `.claude/CLAUDE.md` or CLAUDE.local.md in the working directory or above. Set "Project instructions" to `claude-md-and-agents-md`, or put `@AGENTS.md` inside a CLAUDE.md. Reading AGENTS.md directly needs v2.1.277 or later. See [[wiki/03-monorepos-and-managing-claude-md|Monorepos, AGENTS.md and the start of auto memory]].

### Q7. Where is auto memory stored, how much of it loads at session start, and is it shared across worktrees or machines?
> [!tip]- Answer
> It lives at `~/.claude/projects/<project>/memory/`, with `<project>` derived from the git repository, so all worktrees of one repo share it. Only the first 200 lines or 25KB of MEMORY.md load, and topic files are read on demand. It is machine-local, not shared across machines. See [[wiki/04-auto-memory-and-troubleshooting|Auto memory and troubleshooting]].

### Q8. Evaluation: Claude keeps ignoring an instruction in your 400-line CLAUDE.md. What would you do first, and what would you do if it must run before every commit?
> [!tip]- Answer
> First run `/context` to confirm the file loaded, then make the instruction specific, remove conflicts, and shrink the file, for example with path-scoped rules, since imports do not reduce context. CLAUDE.md is a user message with no guarantee of compliance, so anything that must run at a fixed point (before every commit) should be a hook. See [[wiki/04-auto-memory-and-troubleshooting|Auto memory and troubleshooting]] and [[wiki/01-memory-overview-and-claude-md|Memory Overview and CLAUDE.md]].
