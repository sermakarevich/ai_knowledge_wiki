> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Imports, Rules and Personal Preferences

**In one sentence:** Claude Code concatenates every CLAUDE.md it finds from the filesystem root down to your working directory, lets you split instructions into optional path-scoped `.claude/rules/` files, gates external imports behind an approval dialog, and lets organizations push a managed CLAUDE.md that guides behavior but does not enforce it.

## Key points

- An import is "external" when its path resolves outside the working directory; the first time Claude Code meets one in a project it shows an approval dialog, and if you decline, the imports stay disabled and the dialog does not reappear.
- User-scope files (`~/.claude/CLAUDE.md`, `~/.claude/rules/`) are trusted without the dialog, except in Cowork sessions on the desktop, where imports resolving outside the working directory are skipped.
- CLAUDE.md and CLAUDE.local.md load from the working directory and every directory above it; files are concatenated, not overridden, ordered from root down, so closer files are read last, and CLAUDE.local.md comes after CLAUDE.md at each level.
- Subdirectory CLAUDE.md files are not loaded at launch; they are included when Claude reads files in those subdirectories. Block-level HTML comments are stripped before injection, saving context tokens.
- `--add-dir` does not load CLAUDE.md from extra directories unless `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` is set.
- `.claude/rules/` holds one-topic markdown files found recursively; rules without `paths` frontmatter load at launch, while path-scoped rules trigger only when Read, Write or Edit touches a matching file. `paths` is the only frontmatter field read.
- Brace expansion in `paths` shares one budget of 1,000 expanded patterns and 4 MiB per rule; over-budget patterns are used unexpanded and their literal braces match no files.
- User rules load before project rules, but neither overrides the other; on conflict Claude may follow either, so keep them consistent.
- A managed CLAUDE.md cannot be excluded by individual settings, but "CLAUDE.md instructions shape Claude's behavior but are not a hard enforcement layer"; use managed settings for enforcement.

---

## External imports and trust

An import in a project-level memory file is external when its path resolves outside your working directory, like the home directory import `@~/.claude/my-project-instructions.md` (heading "Individual Preferences"). The first time Claude Code encounters external imports in a project, it shows an approval dialog listing the files. If you decline, the imports stay disabled and the dialog doesn't appear again.

The dialog protects you from files other people commit to a shared project. User-scope memory files, such as `~/.claude/CLAUDE.md` and `~/.claude/rules/`, are files you wrote yourself, so their imports load without the dialog.

Cowork sessions on your desktop are the exception:
- Imports in a user-scope file that resolve outside the session's working directory are skipped; the rest of the file loads.
- A `~/.claude/CLAUDE.md` that is itself a symlink or hard link is skipped.
- A symlinked `~/.claude/rules/` directory or rule file pointing outside the working directory is skipped.

## How CLAUDE.md files load

Claude Code loads CLAUDE.md and CLAUDE.local.md from the current working directory and every directory above it. Running in `foo/bar/` loads `foo/bar/CLAUDE.md`, `foo/CLAUDE.md`, and any CLAUDE.local.md alongside them.

- All discovered files are concatenated rather than overriding each other.
- Order: filesystem root down to the working directory, so `foo/CLAUDE.md` appears before `foo/bar/CLAUDE.md`.
- Within a directory, CLAUDE.local.md is appended after CLAUDE.md, so personal notes are read last at that level.
- CLAUDE.md files in subdirectories are included when Claude reads files there, not at launch.
- In a large monorepo, `claudeMdExcludes` skips other teams' CLAUDE.md files.
- Block-level HTML comments (`<!-- maintainer notes -->`) are stripped before injection; comments in code blocks are preserved; the Read tool still shows them when opening the file directly.

### Load from additional directories

`--add-dir` gives access to extra directories, but by default their CLAUDE.md files are not loaded. To load them:

```
CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1 claude --add-dir ../shared-config
```

The inline form sets the variable for one launch in Bash or Zsh; to make it permanent, put it in the `env` block of `~/.claude/settings.json`. This loads `CLAUDE.md`, `.claude/CLAUDE.md`, `.claude/rules/*.md`, and `CLAUDE.local.md` from the additional directory. CLAUDE.local.md is skipped if `local` is excluded from `--setting-sources`.

## Organize rules with .claude/rules/

Rules split instructions into modular files and can be scoped to file paths so they load only when relevant. Rules load every session or when matching files are opened. For task-specific instructions that don't need to be always in context, use skills, which load when invoked or judged relevant.

### Set up rules

Place markdown files in `.claude/rules/`, one topic per file with a descriptive name (`testing.md`, `api-design.md`). All `.md` files are found recursively, so subdirectories like `frontend/` work.

```
your-project/
├── .claude/
│   ├── CLAUDE.md           # Main project instructions
│   └── rules/
│       ├── code-style.md   # Code style guidelines
│       ├── testing.md      # Testing conventions
│       └── security.md     # Security requirements
```

- Rules without `paths` frontmatter load at launch with the same priority as `.claude/CLAUDE.md`.
- Project rules are skipped if `project` is excluded from `--setting-sources`. Before v2.1.211, on-demand rules (path-scoped and nested `.claude/rules/`) loaded even then.

### Path-specific rules

```
---
paths:
  - "src/api/**/*.ts"
---
# API Development Rules
- All API endpoints must include input validation
- Use the standard error response format
- Include OpenAPI documentation comments
```

Rules without `paths` load unconditionally. Path-scoped rules trigger when Claude uses Read, Write, or Edit on a matching file, not on every tool use. Matching also works through a symlinked path to the project directory.

| Pattern | Matches |
|---|---|
| `**/*.ts` | All TypeScript files in any directory |
| `src/**/*` | All files under `src/` |
| `*.md` | Markdown files in the project root |
| `src/components/*.tsx` | React components in a specific directory |

Multiple patterns and brace expansion are allowed:

```
---
paths:
  - "src/**/*.{ts,tsx}"
  - "lib/**/*.ts"
  - "tests/**/*.test.ts"
---
```

- Each brace group multiplies patterns: `src/*.{ts,tsx}` expands to two, `{a,b}/{c,d}/*.{ts,tsx}` to eight.
- A rule's whole `paths` list shares one budget of 1,000 expanded patterns and 4 MiB; patterns without braces don't count.
- A pattern exceeding the budget is used unexpanded and its literal braces match no files. Before v2.1.217, many brace groups stalled or crashed the CLI at startup.
- `[` starts a bracket expression like `[abc]`. A pattern such as `photos [2024/**` is invalid: it matches nothing while the rule's other patterns keep working. Escape a literal one as `photos \[2024/**`. Before v2.1.207, one invalid pattern made the Read tool fail for every file the rule was evaluated against.

### Rule frontmatter reference

| Field | Required | Description |
|---|---|---|
| `paths` | No | Glob patterns scoping the rule to matching files; accepts a YAML list or comma-separated string |

`paths` is the only field Claude Code reads; other fields are ignored without error. Frontmatter is removed before the rule enters context. If the YAML doesn't parse, the frontmatter is ignored and the rule loads as if it had no `paths`; run `claude --debug` to see the parse error.

### Share rules across projects with symlinks

`.claude/rules/` supports symlinks; circular ones are detected and handled gracefully.

- A symlink whose target is outside the working directory is treated like an external import: linked rules don't load until you approve external imports for the project, and then only those without `paths` load.
- The approval is asked only when a project memory file imports an outside file with `@path`, not for symlinks alone.
- To load shared rules without approval, keep them in `~/.claude/rules/`, which applies to every project on your machine.

```
ln -s ~/shared-claude-rules .claude/rules/shared
ln -s ~/company-standards/security.md .claude/rules/security.md
```

Symlinks (for `.claude/rules/` or CLAUDE.md) pointing at network paths, such as the UNC share `\\server\share` or paths under `/net` or `/Network`, are not followed, because lookup can contact the named host. `\\wsl$` paths don't count as network paths.

### User-level rules

Personal rules in `~/.claude/rules/` apply to every project on your machine:

```
~/.claude/rules/
├── preferences.md    # Your personal coding preferences
└── workflows.md      # Your preferred workflows
```

User-level rules load before project rules, so a project rule appears later in context. Neither overrides the other: if they conflict, Claude may follow either, so keep them consistent.

## Manage CLAUDE.md for large teams

### Deploy organization-wide CLAUDE.md

A centrally managed CLAUDE.md applies to all users on a machine and cannot be excluded by individual settings.

1. Create the file at the managed policy location:
   - macOS: `/Library/Application Support/ClaudeCode/CLAUDE.md`
   - Linux and WSL: `/etc/claude-code/CLAUDE.md`
   - Windows: `C:\Program Files\ClaudeCode\CLAUDE.md`
2. Deploy with MDM, Group Policy, Ansible, or similar tools. See managed settings for other organization-wide options.

The `claudeMd` key puts managed CLAUDE.md content directly inside `managed-settings.json`:

```
{
  "claudeMd": "Always run `make lint` before committing.\nNever push directly to main."
}
```

- Scope: every Claude Code session on the machine, in every repository. For repo-specific guidance, commit a project CLAUDE.md.
- Precedence: same as a managed CLAUDE.md file; loads before user and project CLAUDE.md.
- Honored only in managed and policy settings; setting `claudeMd` in user, project, or local settings has no effect.

### Managed CLAUDE.md versus managed settings

| Concern | Configure in |
|---|---|
| Block specific tools, commands, or file paths | Managed settings: `permissions.deny` |
| Enforce sandbox isolation | Managed settings: `sandbox.enabled` |
| Environment variables and API provider routing | Managed settings: `env` |
| Login method and organization restrictions | Managed settings: `forceLoginMethod`, `forceLoginOrgUUID` |
| Code style and quality guidelines | Managed CLAUDE.md |
| Data handling and compliance reminders | Managed CLAUDE.md |
| Behavioral instructions for Claude | Managed CLAUDE.md |

"Settings rules are enforced by the client regardless of what Claude decides to do. CLAUDE.md instructions shape Claude's behavior but are not a hard enforcement layer."

The chunk ends at the start of the "Exclude specific CLAUDE.md files" heading, with no body text.

**Covers:** "Individual Preferences" import note through "Manage CLAUDE.md for large teams" (start of "Exclude specific CLAUDE.md files")
