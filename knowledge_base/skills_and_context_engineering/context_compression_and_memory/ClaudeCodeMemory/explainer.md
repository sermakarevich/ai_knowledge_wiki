> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# How Claude remembers your project - Claude Code Docs — In Plain Language

## What is this about?

Claude Code is an AI coding assistant that runs in your terminal. It has one big limit: every time you start a new session, it starts with a blank mind. It does not remember yesterday's chat.

This documentation page explains the two tricks Claude Code uses to get around that:

- **CLAUDE.md files.** Plain text notes that *you* write. They say things like "run `npm test` before committing" or "API code lives in `src/api/handlers/`".
- **Auto memory.** Notes that *Claude* writes for itself, based on your corrections and preferences.

Both are loaded at the start of each session, so Claude begins with a "cheat sheet" about you and your project.

Think of it like a new colleague who loses their memory every night. You leave a sticky-note pile on their desk each morning. Some notes are yours (CLAUDE.md). Some they wrote themselves (auto memory).

The page also covers how to organize these notes, how to share them with a team, and what to do when Claude seems to ignore them.

## Why does it matter?

If you do not set this up, you will keep repeating yourself. You correct Claude once, and tomorrow it makes the same mistake again.

The page gives clear signs that it is time to write something down. Add it to CLAUDE.md when:

- Claude makes the same mistake a second time.
- A code review catches something Claude should have known about your codebase.
- You type the same correction you typed last session.
- A new teammate would need the same background to do good work.

There is also a hidden catch that many people miss: **these notes are advice, not rules.** The docs say Claude treats them "as context, not enforced configuration." Claude usually follows them, but it can still skip one. If something must never happen, you need a stronger tool (a "hook" or a managed setting), not a longer note.

Finally, notes cost space. Claude can only hold so much text in its head at once. A bloated CLAUDE.md uses up that space and makes Claude follow it less well.

## How does it work?

### Step 1: Where notes live

CLAUDE.md files can sit at four levels, loaded from the broadest to the most specific:

| Level | Where | Who sees it |
|---|---|---|
| Organization (managed policy) | A system folder set by IT | Everyone in the company |
| You (user) | `~/.claude/CLAUDE.md` | Just you, all projects |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` | The whole team, through git |
| Local | `./CLAUDE.local.md` (kept out of git) | Just you, this project |

Claude reads the files in your current folder and every folder above it. They are **stacked together, not replaced**. The more specific file comes later, so it is read last. Files in subfolders are only loaded when Claude opens files in that subfolder.

### Step 2: How to write good notes

- Be concrete and checkable. "Use 2-space indentation" works. "Format code properly" does not.
- Keep each file under about 200 lines. Longer files cost more space and get followed less.
- Do not contradict yourself. If two notes disagree, Claude may pick either one at random.
- Run `/init` to get a first draft. Run `/context` to confirm the file loaded. Run `/doctor prompt-audit` to find outdated or clashing notes. It only suggests changes; it does not edit anything until you ask.

### Step 3: Splitting and importing

- **Imports:** write `@path/to/file` inside a CLAUDE.md to pull in another file. This helps with tidiness, but it does *not* save space, because the imported file loads too.
- **Rules folder:** `.claude/rules/` holds one-topic files. A rule can include a `paths` line (for example `src/api/**/*.ts`). Then it loads only when Claude touches a matching file. That keeps the everyday load small.
- **Trust check:** if a project note imports a file from *outside* the project, Claude Code asks for your approval first. This protects you from files that other people committed. Files in your own `~/.claude/` folder skip this check.

### Step 4: Big teams and other tools

- In a large monorepo (one repo, many teams), use `claudeMdExcludes` to skip other teams' notes.
- Organization-wide notes **cannot** be excluded by individual users.
- Claude can read `AGENTS.md`, a note file used by other AI tools. By default it does so only when no CLAUDE.md exists. To share one file, put `@AGENTS.md` inside your CLAUDE.md, or make a symlink (a shortcut file).

### Step 5: Auto memory

Claude saves four kinds of notes: about you, feedback you gave, the project, and useful references. It skips anything it can work out from the code itself.

- Notes live at `~/.claude/projects/<project>/memory/` on your machine.
- Each git repository gets its own folder, shared by all its worktrees.
- A file called `MEMORY.md` is the index. Only its first **200 lines or 25KB** load at startup. Other topic files are read only when needed.
- It is stored only on your machine, not shared with teammates or cloud setups.
- Everything is plain markdown. Use `/memory` to browse, edit, or turn it off.

## Where can this be used?

- **Solo developers:** keep your style and workflow in `~/.claude/CLAUDE.md` so every project starts right.
- **Teams:** commit a project `CLAUDE.md` so a new hire's Claude knows the build commands and conventions from day one.
- **Companies:** push a managed CLAUDE.md for coding standards and compliance reminders. For hard blocks (such as banned commands), use managed settings instead, since those are enforced.
- **Monorepos:** use path-scoped rules and `claudeMdExcludes` so each person only loads what is relevant.
- **Mixed-tool teams:** use `AGENTS.md` so one instruction file serves several AI assistants.
- **Debugging "Claude ignored me":** check `/context`, make the note more specific, remove clashes, and use a hook if it is a must-do.

One useful detail: the project-root CLAUDE.md survives `/compact` (Claude's chat-shortening step) because it is re-read from disk. Instructions you only typed in chat do not survive.

## Conclusions & takeaways

1. Claude forgets between sessions. CLAUDE.md (you write) and auto memory (Claude writes) fill the gap.
2. Both are **context, not enforcement**. For "must always happen" rules, use hooks or managed settings.
3. Short, specific, consistent notes work best. Aim for under 200 lines per file.
4. Put each note at the right level: organization, you, project, or local.
5. Use `.claude/rules/` with `paths` so rarely needed rules do not eat space every session.
6. Imports tidy a file but do not shrink its cost.
7. Auto memory is per repository and per machine. Only the first 200 lines or 25KB of `MEMORY.md` load at startup.
8. Your inspection tools are `/memory`, `/context`, and `/doctor prompt-audit`. Use them when behavior looks off.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Context window | The amount of text Claude can hold in mind during one session. It starts empty each time. |
| CLAUDE.md | A text file of instructions you write for Claude, read at the start of each session. |
| Auto memory | Notes Claude writes for itself about your preferences and project, stored on your machine. |
| MEMORY.md | The index file of auto memory. Only its first 200 lines or 25KB load at startup. |
| Path-scoped rule | A rule file that only loads when Claude works on files matching a pattern. |
| Import (`@path`) | A line that pulls another file's text into a CLAUDE.md at launch. |
| Managed policy | Settings or notes pushed by an organization's IT team that users cannot turn off. |
| Hook (PreToolUse) | A small automatic check that runs before Claude uses a tool and can block it, no matter what Claude decides. |
| AGENTS.md | An instruction file used by many AI coding tools. Claude can read it or import it. |
| Compaction (`/compact`) | Shortening a long chat to free up space. Notes loaded from disk are restored; chat-only instructions are lost. |
| Worktree | An extra checked-out copy of the same git repository. All worktrees share one auto memory folder. |
