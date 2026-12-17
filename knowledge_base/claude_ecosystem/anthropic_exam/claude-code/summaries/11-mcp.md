# Lesson 11 — MCP

**Video:** [MCP in Claude Code](https://www.youtube.com/watch?v=kkBFmwkDzdo) · 3:37 · [transcript](../transcripts/11-mcp.txt)

## What this lesson does

Explains how Claude Code reaches data that is not in your repository — and what that reach costs in
context.

## Key points

**Model Context Protocol (MCP)** is an open standard that lets Claude Code connect to external tools and
data sources. When you ask a question, Claude understands when it should use those tools — you do not
route the request by hand. The gap it fills: a lot of the context you need lives outside the codebase,
in databases, productivity apps or public repositories.

The lesson recaps "tools" first, because MCP is just a supply chain for them: tools give agents the
ability to *act*, unlike the text-in/text-out pattern of typical AI.

Examples:

| Server | What Claude can do with it |
|---|---|
| **Linear** | Pull the details of a specific issue, e.g. ticket MEN-12 |
| **Context7** | Look up current documentation for a dependency, e.g. the latest shadcn/ui docs |

## Adding and managing servers

Add with **`claude mcp add`**. Two types:

| Type | What it is | Where it runs |
|---|---|---|
| **HTTP** | Remote service hosted by the provider | Reached over the network |
| **Stdio** | Local process | On your machine |

Inside a session, **`/mcp`** shows what is connected, checks status, and lets you disable servers.

## Scoping

| Scope | Availability | Shared with the team? |
|---|---|---|
| **Local** | Current project, just you | No |
| **User** | All your projects | No |
| **Project** | Via a `.mcp.json` file | **Yes** — checked into version control, so anyone on the codebase gets the exact same servers |

## The context cost

MCP servers add their tool names and instructions to the context window **even when you are not using
them**, so `context` is a real budget line per server. Three mitigations the lesson gives:

1. **Disable what you are not using** — `/mcp` shows the list.
2. **Prefer a CLI when one exists** — `gh` for GitHub, `aws` for AWS. A CLI is more context-efficient
   because it adds no listing for each tool.
3. **Pair a server with a Skill** that teaches Claude to use the server's tools well. Only the skill's
   name and description sit in context; the full contents load when needed.

Also relevant: **tool search is on by default**, so Claude Code keeps each MCP tool's full definition out
of context until it actually needs that tool.

## Exercise

Look at your own workflow and answer one question: which facts you needed this week lived *outside* the
repo? An issue tracker and current library docs are the two most common answers, which is exactly why
the lesson uses Linear and Context7.

## If you remember one thing

MCP connects Claude Code to your external tools — but **every connected server is a permanent context
tax**. Add deliberately, scope it with `.mcp.json` for the team, and disable the rest.
