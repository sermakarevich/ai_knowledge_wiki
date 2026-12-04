---
type: article
title: "Tool use with Claude - Claude Platform Docs"
description: "Anthropic's overview of Claude tool use: client vs server tools, the request and tool_result round trip, how to steer tool calls, and what it costs in tokens."
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T04:51:00Z
sources:
  - id: original
    resource: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
  - id: local-copy
    resource: source/source.md
tags: [claude, tool-use, function-calling, agents, pricing]
---

# Tool use with Claude - Claude Platform Docs

This page from Anthropic's docs explains how Claude can ask for a function to be run instead of only writing text. Tools split by where the code runs: client tools run in your application, server tools run on Anthropic's infrastructure. The page also covers the request and result round trip, how to steer when Claude calls a tool, and the extra token cost.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the main ideas.
2. Read the [digest](digest.md) (about 10 minutes) for the key points of each wiki page.
3. Open the wiki pages below for the details.

## Read This Folder

- [Summary](summary.md)
- [Digest](digest.md)
- [Explainer](explainer.md)
- [Critical thinking](critical_thinking.md)
- [Questions](questions.md)

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-tool-use-overview.md) | What tool use is, client vs server tools, the client round trip, steering with `tool_choice` and prompts, missing parameters, and pricing including the tool-use system prompt |

## Original Source

- [Tool use with Claude - Claude Platform Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Local copy](source/source.md)
