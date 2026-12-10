> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Monorepos, AGENTS.md and the start of auto memory

**In one sentence:** In monorepos you can skip irrelevant ancestor CLAUDE.md files with `claudeMdExcludes` (managed policy files can never be excluded), Claude Code can read AGENTS.md directly under a "Project instructions" setting that decides which instruction files load, and auto memory lets Claude save four kinds of notes for itself across sessions.

## Key points

- `claudeMdExcludes` skips specific CLAUDE.md files by path or glob; patterns match absolute file paths, and the setting works at any layer (user, project, local, managed policy), with arrays merging across layers.
- Managed policy CLAUDE.md files cannot be excluded, so organization-wide instructions always apply.
- By default Claude reads AGENTS.md only when there is no CLAUDE.md, `.claude/CLAUDE.md` or CLAUDE.local.md in the working directory or above; if any exists, only the CLAUDE.md files are read. Reading AGENTS.md directly needs v2.1.277 or later.
- The "Project instructions" setting has four values: `claude-md-or-agents-md` (default), `claude-md-and-agents-md`, `claude-md`, and `managed-only`.
- To share one file with other tools, put `@AGENTS.md` in a CLAUDE.md (then add Claude-specific lines below), or symlink with `ln -s AGENTS.md CLAUDE.md`; on Windows prefer the import, because git may check out a symlink as a one-line text file.
- `/init` pulls in Cursor and Copilot rules (and more with `CLAUDE_CODE_NEW_INIT=1`); `/import` (v2.1.213+) appends a one-time copy of instruction files and carries over MCP servers, commands, subagents and skills.
- Auto memory saves four note types (user, feedback, project, reference), skips anything derivable from code or already in CLAUDE.md, and does not save every session.
- Auto memory is on by default in local sessions; toggle it in `/memory` (saved as `autoMemoryEnabled` in `~/.claude/settings.json`) or disable it with `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`.

---

## In large monorepos, ancestor CLAUDE.md files

Ancestor CLAUDE.md files "may contain instructions that aren't relevant to your work." The `claudeMdExcludes` setting skips specific files by path or glob. The example goes in `.claude/settings.local.json` so the exclusion stays local to your machine:

```json
{
  "claudeMdExcludes": [
    "**/monorepo/CLAUDE.md",
    "/home/user/monorepo/other-team/.claude/rules/**"
  ]
}
```

- Patterns are matched against absolute file paths using glob syntax.
- Configurable at any settings layer: user, project, local, or managed policy. Arrays merge across layers.
- Rules reached through a symlink (file or directory is the link): write the pattern against either the file's path under `.claude/rules/` or its link target; matching either excludes the file. Before v2.1.239, only a pattern matching the link target excluded it.
- "Managed policy CLAUDE.md files cannot be excluded. This ensures organization-wide instructions always apply regardless of individual settings."

## AGENTS.md

Claude Code can read AGENTS.md as project instructions, so a repo set up for other coding agents works without a CLAUDE.md, an import, or a setting.

| Your repository has | Claude reads |
|---|---|
| An AGENTS.md, and no CLAUDE.md or CLAUDE.local.md in your working directory or above it | Your AGENTS.md |
| An AGENTS.md and a CLAUDE.md or CLAUDE.local.md in your working directory or above it | Your CLAUDE.md files only |
| A CLAUDE.md that already imports AGENTS.md | Your CLAUDE.md, with AGENTS.md included through the import |

Reading AGENTS.md directly requires v2.1.277 or later. In some sessions Claude can't read it, so import it from a CLAUDE.md there.

### When Claude Code reads AGENTS.md

- **Count** (Claude reads them instead of AGENTS.md): a CLAUDE.md, `.claude/CLAUDE.md`, or CLAUDE.local.md in the working directory or any directory above.
- **Don't count** (keep loading alongside AGENTS.md): `~/.claude/CLAUDE.md`, the organization's managed CLAUDE.md, and `.claude/rules/` files.
- **At session start** (when none count): every AGENTS.md and `.claude/AGENTS.md` in the working directory and above. Interactive sessions show a line like `no CLAUDE.md found; AGENTS.md loaded: /home/you/repo/AGENTS.md`.
- **In subdirectories:** a subdirectory's AGENTS.md loads when Claude opens a file there with the Read tool and that subdirectory has none of the three CLAUDE.md files.
- **Inside each AGENTS.md:** `@path` imports are expanded, `claudeMdExcludes` patterns apply, and subagents that skip project instructions skip these files too.
- **Not read:** AGENTS.local.md, AGENTS.override.md, anything under a `.agents/` directory.
- Because CLAUDE.local.md counts, adding one stops Claude reading AGENTS.md for you; set Project instructions to `claude-md-and-agents-md` to keep both.

### Choose which instruction files load

Type `/config` and set Project instructions:

| Value | What Claude reads |
|---|---|
| `claude-md-or-agents-md` (default) | CLAUDE.md files, or AGENTS.md files when there is no CLAUDE.md or CLAUDE.local.md in the working directory or above |
| `claude-md-and-agents-md` | Both, each directory's CLAUDE.md first and its AGENTS.md after. An AGENTS.md already loaded is skipped, so one imported or symlinked by CLAUDE.md isn't read twice |
| `claude-md` | CLAUDE.md files only |
| `managed-only` | Only the organization's managed CLAUDE.md and auto memory at launch. Project, local, user CLAUDE.md, `.claude/rules/` and every AGENTS.md are left out. A subdirectory's CLAUDE.md and `.claude/rules/` files, and path-scoped rules, still load when Claude reads a file there |

The value can also be set in a settings file under the built-in agents-md plugin's ID in `pluginConfigs` (in `~/.claude/settings.json`, a `--settings` file, or managed settings; ignored in project and local settings):

```json
{
  "pluginConfigs": {
    "agents-md@builtin": {
      "options": { "instructionFiles": "claude-md-and-agents-md" }
    }
  }
}
```

A change applies from the next message and in every new session.

### When AGENTS.md support is unavailable

Claude reads CLAUDE.md files only, and Project instructions is absent from `/config`, when: you're on a version before v2.1.277; you disabled the built-in agents-md plugin in `/plugin`; or it's your first session after upgrading from v2.1.276 or earlier (AGENTS.md is read from the next session). Before v2.1.281, some sessions (such as Amazon Bedrock or telemetry disabled) read CLAUDE.md only; update Claude Code, or import AGENTS.md from a CLAUDE.md.

### Where AGENTS.md differs from CLAUDE.md

| | CLAUDE.md | AGENTS.md read through the setting |
|---|---|---|
| InstructionsLoaded hooks | Fire | Don't fire (they fire as usual for an AGENTS.md that a CLAUDE.md imports or symlinks) |
| Directories added with `--add-dir` while `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` is set | Their CLAUDE.md loads | Their AGENTS.md doesn't load |
| `@path` import of a file outside the working directory | Claude Code asks you to approve external imports | Loads only if you already approved external imports for the project, no prompt |

### Remove an earlier AGENTS.md workaround

- CLAUDE.md containing `@AGENTS.md`: can leave it; never read twice. Remove the CLAUDE.md if it holds nothing else, or keep it if some sessions can't load AGENTS.md directly.
- CLAUDE.md that tells Claude in words to read AGENTS.md: Claude only sees it if it decides to open the file. Delete the CLAUDE.md or replace the sentence with an `@AGENTS.md` import.
- CLAUDE.md symlinked to AGENTS.md: nothing, or delete the symlink; content is read once.
- SessionStart hook that prints AGENTS.md: remove it, otherwise it adds a second copy to context.

### Share one file with other coding tools

When Claude isn't reading AGENTS.md directly, put an `@AGENTS.md` import in a CLAUDE.md next to it, with Claude-specific instructions below (the imported file is read first):

```
@AGENTS.md

## Claude Code

Use plan mode for changes under `src/billing/`.
```

Without Claude-specific content, a symlink works: `ln -s AGENTS.md CLAUDE.md` (prints no output on success). Constraints:

- **Editing:** Claude reads CLAUDE.md through the link, but Edit and Write refuse to write through a symlink and direct Claude to edit the target, AGENTS.md.
- **Windows:** use the import instead. Symlinks need Administrator privileges or Developer Mode, and Git checks a committed symlink out as plain text unless `core.symlinks` is enabled, leaving a one-line CLAUDE.md.

With either approach, run `/context` next session and confirm CLAUDE.md appears under Memory files.

### Migrate instructions from other tools

`/init` reads other tools' files into the generated CLAUDE.md:

- Cursor rules in `.cursor/rules/` or `.cursorrules`
- Copilot rules in `.github/copilot-instructions.md`
- With `CLAUDE_CODE_NEW_INIT=1`: AGENTS.md, `.devin/rules/`, `.windsurf/rules/` or `.windsurfrules`, and `.clinerules`

`/import` brings a supported agent's configuration into Claude Code: it appends a one-time copy of instruction files such as AGENTS.md to the matching CLAUDE.md and carries over MCP servers, commands, subagents, and skills. Requires v2.1.213 or later.

## Auto memory

Auto memory lets Claude accumulate knowledge across sessions without you writing anything. Claude saves four kinds of notes, recorded as a `type` field in the memory file's frontmatter:

| Type | Content |
|---|---|
| user | your role, expertise, and working preferences |
| feedback | corrections you give Claude and approaches you confirm |
| project | ongoing work, deadlines, and decisions Claude can't derive from code or git history |
| reference | where to find information outside the project, such as an issue tracker or dashboard |

Claude skips anything derivable from the codebase (architecture, file paths, debugging fixes) and anything your CLAUDE.md files already say. It doesn't save every session; it decides based on whether the information would be useful in a future conversation.

### Enable or disable auto memory

- On by default in local sessions. Outside Claude Tag sessions, a session in a self-hosted environment runs with auto memory off by default.
- Toggle in `/memory`; this saves `autoMemoryEnabled` to `~/.claude/settings.json`.
- The toggle turns it off but can't turn it back on in a background session or a session started by another Claude Code session (e.g. Claude running `claude` via its Bash tool). It then reads `off · can't be turned on here; use a session started outside Claude Code`. To re-enable, run `claude` directly in a terminal and use the `/memory` toggle.
- Per project: `{ "autoMemoryEnabled": false }` in that project's settings.
- Environment variable: `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`.

(The chunk ends at the "Storage location" heading; its content is in the next chunk.)

**Covers:** "In large monorepos, ancestor CLAUDE.md files" through "Enable or disable auto memory" (ends at the "Storage location" heading)
