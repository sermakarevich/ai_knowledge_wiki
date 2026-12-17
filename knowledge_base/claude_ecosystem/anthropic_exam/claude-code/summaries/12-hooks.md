# Lesson 12 — Hooks

**Video:** [Hooks in Claude Code](https://www.youtube.com/watch?v=IkaPHiMDazM) · 3:21 · [transcript](../transcripts/12-hooks.txt)

## What this lesson does

Introduces the only mechanism in the course that is **guaranteed** rather than probable: commands that
run at fixed points in Claude Code's lifecycle.

## Key points

Hooks run commands at specific points in Claude Code's lifecycle. The difference from everything else in
the course is determinism: **hooks always run**.

The contrast makes it concrete. You can tell Claude in `CLAUDE.md` to run Prettier after every file edit,
and **most of the time** it will — but sometimes it won't, because it is an instruction, not a
guarantee. A hook makes it happen every single time, no exceptions.

Common uses:

- Auto-formatting after file edits
- Logging all executed commands for compliance
- Blocking dangerous operations, such as modifying production files
- Sending yourself a notification when Claude finishes a task

## How they are configured

Hooks live in **`settings.json`**. For each one you choose an **event**, optionally a **matcher** (which
tool it applies to), and a **command** to run.

| Event | When it fires |
|---|---|
| `PreToolUse` | Before a tool call |
| `PostToolUse` | After a tool call completes |
| `UserPromptSubmit` | When you submit a prompt, before Claude processes it |
| `Notification` | When Claude sends a notification |
| `Stop` | When Claude finishes responding |

These are a few of the events available — the lesson links the hooks reference for the full list. You
configure hooks by editing `settings.json` directly; the **`/hooks`** command opens a **read-only** list of
what is configured, which is how you check a new one registered.

## The two canonical examples

**Auto-format after edits.** A `PostToolUse` hook with a matcher of `"Edit|Write"` fires whenever Claude
modifies a file. The command checks the file extension and runs the appropriate formatter — Prettier for
TypeScript, `gofmt` for Go, `ruff` for Python, whatever the project uses.

**Block dangerous operations.** A `PreToolUse` hook receives the tool name and input as JSON on stdin, and
its exit code decides what happens:

| Exit code | Effect |
|---|---|
| `0` | Proceed normally |
| `2` | **Block** the action; the stderr message is fed back to Claude as feedback, so it knows why and can adjust |
| anything else | A non-blocking error, shown to you, but nothing is stopped |

That is the mechanism for hard rules: block writes to a production config directory, block bash commands
containing `rm -rf`, block commits to `main` — whatever the team needs **guaranteed, not suggested**.

## Sharing with the team

Hooks in `.claude/settings.json` are project-level and can be checked into the repo, so everyone gets the
same hooks automatically. Use the **`CLAUDE_PROJECT_DIR`** environment variable in commands to reference
scripts stored in the project, so they resolve regardless of Claude's current working directory.

## Exercise

The lesson's exercise is implicit in the examples: pick one thing that must happen every time in your
project (formatting, a lint gate, a guard against touching production paths), and write it as a hook
instead of a `CLAUDE.md` instruction. Then run `/hooks` and confirm it is registered.

## If you remember one thing

**If something needs to happen every time without fail, do not put it in a prompt — put it in a hook.**
