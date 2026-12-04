> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Explore the context window - Claude Code Docs — In Plain Language

## What is this about?

Think of Claude Code as a very smart helper who has a desk. The **context window** is that desk. Everything the helper can see right now has to fit on it: your instructions, the files it has opened, its own earlier answers, and some notes you never see.

The desk is big, but not endless. This docs page explains three things:

- What is already on the desk before you say a word.
- What gets piled on as work goes on.
- What happens when the desk is full, and how you can tidy it yourself.

The page uses a sample session with example numbers. It is a picture of how things work, not a measurement of your own session.

## Why does it matter?

Claude Code only "knows" what is on the desk. If something falls off, Claude may forget it. That can show up as:

- A rule you set earlier stops being followed.
- A file Claude read an hour ago has to be opened again.
- A skill's instructions get cut short.

There is also a cost side. Old conversation takes up room and "costs tokens on every message". A cluttered desk means slower, pricier and less accurate work.

If you know what stays, what returns and what disappears when the desk is cleared, you can put your important instructions in the right place. Then they survive.

## How does it work?

### 1. Before you type

Some things load automatically at the start:

- Your `CLAUDE.md` instruction files
- Auto memory, which is notes Claude saved earlier
- The names of tools from connected services (MCP)
- Short descriptions of your skills

`AGENTS.md` files, an output style or extra system-prompt text can also be added.

### 2. While Claude works

- Every file Claude reads is added to the desk.
- Rules tied to certain file paths load when a matching file is opened.
- A hook (a small script you set up) can run after each edit and add its output.
- A **subagent** is a helper with its own separate desk. It does heavy reading there and brings back only a short summary. Your own desk stays clean.

### 3. When the desk fills up: compaction

Near the limit, Claude Code **compacts** automatically. It replaces the long history with a short summary, so the session keeps going. Since version 2.1.198, the summarizing step uses the same "extended thinking" setting as your session. This only affects how the summary is written. Your settings don't change.

### 4. What survives compaction

| Thing | What happens |
|---|---|
| System prompt, output style | Still apply |
| Project-root CLAUDE.md, rules without a path | Put back from disk |
| Auto memory | Put back from disk |
| Plan from plan mode | Put back from disk |
| Git status | Read fresh from your repository |
| Rules limited to certain paths, nested CLAUDE.md files | Reload only when needed again |
| Files Claude read or edited | Up to five re-read, newest first |
| Skills you used | Put back, but capped in size |
| Background commands and subagents | Keep running; Claude is reminded |
| Text that hooks added earlier | Summarized away with the chat |
| SessionStart hooks | Run again and add their output |

Some details to know:

- A file over 5,000 tokens comes back only as a path, with no content.
- Each skill is capped at 5,000 tokens. All skills together are capped at 25,000. The oldest are dropped first.
- When a skill is cut, the end is lost and the start is kept. So put the most important lines at the top.

### 5. What you can do yourself

- `/compact focus on the auth bug`: you decide what the summary keeps.
- `/rewind`, then choose Summarize from here or up to here: compact only part of the chat.
- `/autocompact 500k`: compact earlier than the default.
- `/clear`: start fresh when you switch to unrelated work.
- Send big reading jobs to a subagent.

You can check your real session at any time. `/context` shows a live breakdown with tips. `/memory` opens the memory files so you can edit them.

## Where can this be used?

- **Long coding sessions**, where the desk fills up and compaction kicks in.
- **Writing project instructions**: decide what goes in the root CLAUDE.md (stays) and what goes in a path-scoped rule (may vanish after compaction).
- **Writing skills**: put key instructions first because long skills are truncated from the end.
- **Large research tasks**: hand them to subagents so your main desk stays tidy.
- **Cost control**: clear or compact between tasks to avoid paying for stale history.
- **Bigger windows**: Fable models, Sonnet 5 and later, Opus 4.6 and later, and Sonnet 4.6 can use a 1 million token window. Compaction works the same way there, just later.

## Conclusions & takeaways

- The context window is everything Claude knows in a session. A good part is loaded before you type.
- Compaction is a summary, not a wipe. Some things return from disk, some reload when needed, and some are summarized away.
- If a rule must never be lost, put it in the project-root CLAUDE.md or drop its `paths:` setting.
- Put the most important lines at the top of every skill file.
- Don't let big file reads fill your main desk. Use subagents.
- Steer compaction yourself with `/compact <focus>` rather than trusting the automatic guess.
- Use `/clear` between unrelated tasks. It saves tokens and avoids confusion.
- Use `/context` to see what is really loaded before you guess.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Context window | The desk: everything Claude can see in a session at once |
| Token | A small piece of text, roughly a word fragment; the unit used to measure the desk |
| Compaction | Replacing a long conversation with a short summary to free space |
| CLAUDE.md | A file of standing instructions that Claude reads at the start |
| Auto memory | Notes Claude saves for itself between sessions |
| MCP | A way to plug outside tools and services into Claude |
| Skill | A packaged set of instructions Claude loads when needed |
| Hook | A small script that runs automatically at a set moment, such as after an edit |
| Subagent | A helper with its own separate desk that returns only a summary |
| Path-scoped rule | A rule that applies only when files in certain folders are involved |
| Re-injected | Put back on the desk from a file on disk after compaction |
