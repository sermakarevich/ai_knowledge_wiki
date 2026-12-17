# Lesson 2 — How Claude Code works

**Video:** [How Claude Code Works](https://www.youtube.com/watch?v=6bs5b4FltCU) · 2:50 · [transcript](../transcripts/02-how-claude-code-works.txt)

## What this lesson does

Opens the hood: the agentic loop, the context window, tools and permission modes. This is the
vocabulary the rest of the course reuses.

## Key points

**The agentic loop** — the course's core diagram:

1. You enter a prompt.
2. Claude gathers the context it needs, by interacting with the model, which returns text or a **tool
   call** Claude Code can execute.
3. It takes action — edits a file, runs a command.
4. It **verifies** the results and judges whether they achieve what the prompt asked for.
5. If they do, it finishes and waits. If not, it **loops** until the results are complete and
   verifiable.

Throughout, you can add context, interrupt, or steer.

- **Context window.** It determines how much of the conversation, file contents, command output and
  tool results Claude can hold and reference. On hitting the limit, Claude Code **compacts**: it decides
  what to drop and what to summarise to get back to a usable size.
- **Tools.** Most assistants are text in, text out. Tools let Claude Code decide *when* to execute code
  to get closer to the task — a file reader, a web search, and so on — and it uses semantic
  understanding to decide when to call one and how to read the result. The lesson calls tools "the
  backbone of how agents work".

## Permission modes

| Mode | Behaviour |
|---|---|
| **Manual** | Asks explicit permission before editing a file or running a shell command |
| **Auto-accept** | Edits files without asking, and runs common filesystem commands (`mkdir`, `mv`, `rm`) without asking; other commands still need approval |
| **Plan mode** | Read-only exploration: reads files and runs shell commands to explore, compiles a plan before starting any work, does not edit source |
| **Auto mode** | No routine prompts, while a background classifier screens most actions, aimed at irreversible, destructive, or out-of-environment actions; blocked actions usually become a safer approach or a request to you |

`Shift + Tab` cycles modes. The starting mode depends on version and settings, and everything is
configurable in `settings.json`.

The warning attached: be cautious about skipping permissions, because free rein on commands means a
mistake can happen before you catch it.

## If you remember one thing

Claude Code is four agentic concepts in one terminal — **a loop, a managed context window, tools and
configurable permissions**. The loop is what makes it different from a chat window; the permissions are
what keep it safe.
