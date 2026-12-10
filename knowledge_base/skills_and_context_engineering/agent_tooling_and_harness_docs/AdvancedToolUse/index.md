---
type: Research Article
title: Introducing advanced tool use on the Claude Developer Platform \ Anthropic
description: Anthropic Engineering's announcement of three beta features (Tool Search Tool, Programmatic Tool Calling, Tool Use Examples) that let agents work with many tools while saving context, tokens and errors.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T04:56:00Z
sources:
  - id: original
    resource: https://www.anthropic.com/engineering/advanced-tool-use
  - id: local-copy
    resource: source/source.md
tags: [tool-use, agents, mcp, context-engineering, anthropic]
---

# Introducing advanced tool use on the Claude Developer Platform \ Anthropic

Agents that use many tools waste context on tool definitions, pile up intermediate results, and still call tools wrongly. This Anthropic article presents three beta features that address each problem: on-demand tool discovery, tool calls made from code, and sample calls inside tool definitions. This folder summarizes the claims, measured numbers and setup steps.

## How to work through this

1. Read the [summary](summary.md) (~2 min) for the big picture.
2. Read the [digest](digest.md) (~10 min) for every wiki page's key points in one place.
3. Open the wiki pages below for detail, then test yourself with [questions](questions.md).

## Read This Folder

- [Summary](summary.md): TL;DR, problem, ideas and findings
- [Digest](digest.md): one section per wiki page plus the five-move argument
- [Explainer](explainer.md): plain-language walkthrough
- [Critical thinking](critical_thinking.md): limits and caveats of the claims
- [Questions](questions.md): retrieval practice prompts

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-tool-search-and-on-demand-tools.md) | Tool definition bloat, the Tool Search Tool, `defer_loading`, accuracy and token gains |
| [02](wiki/02-programmatic-tool-calling-and-examples.md) | Programmatic Tool Calling in a sandbox, its savings, and Tool Use Examples (`input_examples`) |
| [03](wiki/03-getting-started.md) | Beta header, tool types and documentation for enabling the features |

## Original Source

- [Original article](https://www.anthropic.com/engineering/advanced-tool-use)
- [Local copy](source/source.md)
