> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Subagent Scopes and Configuration

**In one sentence:** Claude Code loads subagents from project, user, CLI, managed and plugin scopes, defined as Markdown files with YAML frontmatter (only `name` and `description` required), hot-reloaded from disk, with rules for name collisions, worktree isolation and plugin security limits.

## Key points

- Project subagents live in `.claude/agents/`, are checked into version control, and are found by walking up from the working directory to the repository root; if several nested directories define the same name, the definition closest to the working directory wins.
- User subagents (`~/.claude/agents/`) are personal and available in all projects; `--add-dir` / `/add-dir` also loads that directory's `.claude/agents/`, and sharing across projects without it needs `~/.claude/agents/` or a plugin.
- Both directories are scanned recursively, but subfolders (e.g. `agents/review/`) don't affect identity: identity comes only from the `name` frontmatter field. Two files with the same `name` in one tree load only one, chosen by filesystem read order, not documented precedence.
- CLI-defined subagents are passed as JSON via `--agents`, exist only for that session and are not saved to disk; in non-interactive mode `--agents` can take a JSON file path (needs v2.1.281+), while an interactive session refuses a file path.
- Managed subagents (placed in `.claude/agents/` inside the managed settings directory) take precedence over project and user subagents of the same name.
- Plugin subagents ignore the `hooks`, `mcpServers` and `permissionMode` fields for security; a plugin subfolder becomes part of the identifier, so `agents/review/security.md` in plugin `my-plugin` registers as `my-plugin:review:security`.
- Claude Code watches `~/.claude/agents/` and `.claude/agents/` and picks up changes within seconds, but three cases need a restart: a brand-new agents directory, directories added with `--add-dir`, and sessions with `--disable-slash-commands`.
- A subagent receives only its own system prompt plus basic environment details (like working directory), not the Claude Code system prompt; `isolation: worktree` gives it an isolated repository copy, and commands resolving to the main checkout fail.

---

## Project, user and nested scopes

Project subagents (`.claude/agents/`) are "ideal for subagents specific to a codebase. Check them into version control so your team can use and improve them collaboratively." Discovery walks up from the current working directory, scanning every `.claude/agents/` up to the repository root. On duplicate names, the closest definition wins.

Adding a directory with `--add-dir` or `/add-dir` also loads its `.claude/agents/` folder alongside project subagents. To share subagents across projects without `--add-dir`, use `~/.claude/agents/` or a plugin.

User subagents (`~/.claude/agents/`) are personal subagents available in all projects.

### Recursive scanning and unique names

- `.claude/agents/` and `~/.claude/agents/` are scanned recursively (e.g. `agents/review/`, `agents/research/`).
- The subdirectory path does not affect identification or invocation; only the `name` field does.
- Same `name` twice under one `.claude/agents/` directory (subfolders included): only one loads, by filesystem read order.
- `/doctor` reports same-directory duplicates and proposes renaming or removing all but one. Before v2.1.205, `/doctor` opened a diagnostics screen listing duplicates and showing which was active.
- Plugin `agents/` directories are also scanned recursively, but there the subfolder becomes part of the scoped identifier (`my-plugin:review:security`).

## CLI-defined subagents

Passed as JSON at launch; session-only, not saved to disk; useful for quick testing or automation. Multiple subagents can go in one `--agents` call:

```
claude --agents '{
  "code-reviewer": {
    "description": "Expert code reviewer. Use proactively after code changes.",
    "prompt": "You are a senior code reviewer. Focus on code quality, security, and best practices.",
    "tools": ["Read", "Grep", "Glob", "Bash"],
    "model": "sonnet"
  },
  "debugger": {
    "description": "Debugging specialist for errors and test failures.",
    "prompt": "You are an expert debugger. Analyze errors, identify root causes, and provide fixes."
  }
}'
```

(The source also gives a Windows PowerShell variant using `@'...'@`.)

- Non-interactive: `claude -p --agents ./agents.json "Review my changes"` reads definitions from a file. Interactive sessions refuse a file path. File form requires v2.1.281+.
- Each top-level key is the agent's name (must not start with `-`); its value is the definition.
- `prompt`: the system prompt, equivalent to the markdown body of file-based subagents. It may be empty (requires v2.1.281+). Selecting an agent with an empty prompt and no `memory` field via `--agent` leaves the session's system prompt unchanged.
- Frontmatter fields accepted: `description`, `tools`, `disallowedTools`, `model`, `permissionMode`, `mcpServers`, `hooks`, `maxTurns`, `skills`, `initialPrompt`, `memory`, `effort`, `background`, `omitClaudeMd`, `isolation`.
- Ignored (not rejected): `color` and `experimental`.

## Managed and plugin subagents

- Managed: deployed by administrators as markdown files in `.claude/agents/` inside the managed settings directory, same frontmatter format; take precedence over project and user subagents with the same name.
- Plugin: load automatically with installed plugins and appear in the @-mention typeahead under their scoped name.
- Security: plugin subagents don't support `hooks`, `mcpServers` or `permissionMode`; these are ignored. Workarounds: copy the agent file into `.claude/agents/` or `~/.claude/agents/`, or add rules to `permissions.allow` in `settings.json` / `settings.local.json` (these apply to the entire session, not only the plugin subagent). Plugin authors should ship hooks in `hooks/hooks.json` and MCP servers in `.mcp.json`, which apply whenever the plugin is enabled.
- Subagent definitions can be reused as agent team teammates by naming the subagent type when spawning the teammate; Claude Code applies parts of the definition.

## Write subagent files

Files use YAML frontmatter followed by the system prompt in Markdown. Example `.claude/agents/code-reviewer.md`:

```
---
name: code-reviewer
description: Reviews code for quality and best practices
tools: Read, Glob, Grep
model: sonnet
---
You are a code reviewer. When invoked, analyze the code and provide
specific, actionable feedback on quality, security, and best practices.
```

### Live reload

Changes (or files Claude writes for you) are detected within a few seconds; the next delegation uses the updated definition, no restart. Three cases still need a restart:

1. The watcher covers only directories that existed at session start, so after creating a scope's first agent file in a new agents directory, restart.
2. `.claude/agents/` inside `--add-dir` / `/add-dir` directories is not watched.
3. Sessions started with `--disable-slash-commands` don't watch these directories at all.

### System prompt and working directory

- Subagents receive only the body system prompt plus basic environment details like the working directory, not the Claude Code system prompt.
- Non-interactive: `--append-subagent-system-prompt` appends text to every subagent's system prompt, nested subagents included, except a forked subagent (which reuses the conversation's prompt). Requires v2.1.205+. `--append-subagent-system-prompt-file` takes a path for long text; requires v2.1.261+.
- A subagent starts in the main conversation's current working directory. `cd` doesn't persist between Bash/PowerShell calls and doesn't affect the main conversation. For an isolated repo copy, set `isolation: worktree`.

### Worktree isolation checks

- A subagent with `isolation: worktree` runs Bash and PowerShell commands inside its worktree. A command whose working directory resolves to the main checkout (e.g. the worktree was removed mid-run) fails with an error. Before v2.1.203, such a command could run in the main checkout.
- The check covers the whole repository containing the launch directory; for a session in its own linked worktree, it also covers the main checkout it links from. Before v2.1.210 it covered only the launch directory itself, so a command resolving elsewhere in the repo (e.g. the root when launched from a monorepo subdirectory) ran there instead of failing.
- For Bash, Claude Code also blocks a command that redirects git into the main checkout, and refuses a command when it can't verify from the text that any git it runs stays inside the worktree (e.g. a command name computed at runtime). PowerShell gets only the working-directory check; Monitor commands go through the same checks as Bash.
- When the main conversation itself runs isolated in a worktree, the same checks apply to the session and every subagent it spawns, even those without `isolation: worktree`.

## Frontmatter reference

Fields sit between `---` markers; only `name` and `description` are required. Multi-word names use camelCase (`maxTurns`, `disallowedTools`) and must match exactly: an unrecognized field is ignored without error.

| Field | Required | Description |
|---|---|---|
| `name` | Yes | Unique identifier, e.g. `code-reviewer`, `reviewer-v2`. Hooks receive it as `agent_type`. Filename needn't match. Can't contain `:` (reserved for plugin-scoped identifiers like `my-plugin:reviewer`); such a file isn't loaded and an error is logged to the debug log. Before v2.1.218 such names were accepted. |
| `description` | Yes | When Claude should delegate to this subagent |
| `tools` | No | Tools the subagent can use, comma-separated string (`Read, Grep, Bash`) or YAML list. Inherits every tool available to subagents if omitted. If no entry resolves to a tool, the subagent usually fails to launch with an error naming the entries. To preload Skills use the `skills` field, not `Skill` here. |
| `disallowedTools` | No | Tools to deny, removed from the inherited or specified list. Same format as `tools`. An entry with a specifier such as `Bash(git push *)` still removes the whole tool. |
| `model` | No | `sonnet`, `opus`, `haiku`, `fable`, a full model ID such as `claude-opus-5-5`, or `inherit`. When omitted, Claude Code picks the model in the subagent model order. |
| `permissionMode` | No | `default`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`, `plan`, or `manual` (alias for `default`, requires v2.1.200+). Ignored for plugin subagents. |

**Covers:** "Project subagents (.claude/agents/) are ideal for" through the frontmatter reference table up to the `permissionMode` row
