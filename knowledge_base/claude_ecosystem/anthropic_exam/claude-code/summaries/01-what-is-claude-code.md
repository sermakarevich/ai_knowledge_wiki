# Lesson 1 — What is Claude Code?

**Video:** [What is Claude Code?](https://www.youtube.com/watch?v=fl1DSmwQKKY) · 2:55 · [transcript](../transcripts/01-what-is-claude-code.txt)

## What this lesson does

Defines the product and the one idea that separates it from Claude.ai: it is an **agent**, not a chat
window. Everything later in the course assumes this framing.

## Key points

- Claude Code is an **agentic coding tool**: it understands your codebase, edits your files, runs
  commands, and integrates with your existing developer tools.
- It runs in the **terminal, VS Code, JetBrains IDEs, the Claude Desktop app, and on the web**. The
  video works in the terminal.
- The difference from Claude.ai is **access**, not intelligence. Claude.ai cannot see your files, so you
  copy and paste. Claude Code has direct access to your files, your terminal and your whole codebase,
  so it goes in and does the work itself.
- The real differentiator is that Claude Code is an **AI agent**: software that interacts with its
  environment and takes actions to complete a defined goal. Mechanically that is a large language model
  in a loop in real time, with access to tools, external services, or other agents.

What it does in practice:

- **Reads and understands the codebase** — explain a feature, trace a bug across files.
- **Edits files across the project** — refactor a function and update every caller.
- **Runs terminal commands** — build script, tests, package installs — and uses the output to decide
  the next step.
- **Searches the web** — documentation, current API references.

## The three concepts the lesson says to keep in mind

| Concept | What it means | Consequence |
|---|---|---|
| **Context window** | Claude's working memory — large, but not unlimited | It must find answers strategically instead of loading the whole repo |
| **You control permissions** | Modes range from "ask me before every command" to auto mode, where a background safety check screens most actions | You choose how hands-on to be; you are always in control |
| **It can make mistakes** | It may misread intent, introduce a bug, or over-engineer | Staying in the loop catches these early |

## If you remember one thing

Claude Code is the same Claude with **hands**: files, terminal, tools. Treat it as a capable colleague
with repository access — not as an autocomplete — and the rest of the course is about supervising that
colleague well.
