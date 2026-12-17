# Lesson 9 — Subagents

**Video:** [What are subagents?](https://www.youtube.com/watch?v=jKErNxuxPXg) · 2:48 · [transcript](../transcripts/09-subagents.txt)

## What this lesson does

Explains delegation: how Claude hands a task to an agent with its own context window and gets back only
the answer.

## Key points

The problem is the one from Lesson 6. A lot of the context window gets consumed by tool calls that
explore the codebase or search the web — and most of what that exploration turns up is irrelevant to the
feature you are building.

A **subagent** is a specialised assistant Claude delegates to. It receives two inputs:

1. a **custom system prompt** from your configuration file, and
2. a **task description** written by the parent agent from what you asked for.

It then works autonomously. When it reads files, edits files or calls tools, **none of that appears in
the main conversation** — only a summary comes back, and the subagent's whole conversation is discarded.
The example: asked which service handles refunds in an unfamiliar codebase, a main agent might read
fifteen files and trace several call chains; a subagent reads them, answers, and leaves your window
clean.

**The trade-off, stated in the video:** you get the answer without the journey, but the main window
**loses visibility** into how the subagent reached its conclusion and what it found on the way.

## Built-in subagents

| Subagent | Used for |
|---|---|
| **general-purpose** | Multi-step tasks needing exploration *and* action |
| **explore** | Fast searching of codebases |
| **plan** | Research and analysis of the codebase during plan mode, before presenting a plan |

## Creating your own

Subagents are Markdown files with YAML frontmatter: a **name**, a **description**, and a **prompt** (the
system prompt). The easiest way to start is to let Claude write one — describe what you want and where
to put it:

> Create a code-reviewer subagent in `.claude/agents/` that reviews code for bugs and readability. Make
> it read-only.

| Location | Applies to |
|---|---|
| `.claude/agents/` | The current project |
| `~/.claude/agents/` | All your projects |

If the folder did not exist when your session started, **restart Claude Code** to load the new subagent.
The generated description also tells Claude *when* to call it.

## Further customization

- **Persistent memory** — the subagent retains memory across conversations, useful when you use it
  consistently on the same projects.
- **Preload skills** — add a `skills` key and list skills by name. Note that unlike skills in the main
  conversation, here **the entire skill is loaded into context**.

## If you remember one thing

Subagents are how you get **the answer without the journey**. Use them when you need a fact, not an
audit — and remember the isolation is exactly why you cannot see how they concluded.
