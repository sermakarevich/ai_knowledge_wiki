---
type: index
title: "Effective context engineering for AI agents \\ Anthropic"
description: Anthropic's guide to curating the smallest set of high-signal tokens for AI agents, with just-in-time retrieval and long-horizon techniques.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T04:47:00Z
sources:
  - id: original
    resource: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  - id: local-copy
    resource: source/source.md
tags: [context-engineering, agents, retrieval, long-horizon]
---

# Effective context engineering for AI agents \ Anthropic

Anthropic argues that building good agents is now about deciding what goes into the model's limited context at every step, not just writing a clever prompt. This folder explains why more context can hurt, how to shape prompts, tools and examples, and how to fetch data just-in-time. It also covers three ways to keep long tasks coherent: compaction, note-taking and sub-agents.

## How to work through this

Start with the summary (about 2 minutes), then read the digest (about 10 minutes), then open the wiki pages for the parts you want in depth. Finish with the questions to test yourself.

## Read This Folder

- [Summary](summary.md)
- [Digest](digest.md)
- [Explainer](explainer.md)
- [Critical thinking](critical_thinking.md)
- [Questions](questions.md)

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-context-engineering-fundamentals.md) | Context rot, the attention budget, and right-altitude prompts, lean tools and canonical examples |
| [02](wiki/02-context-retrieval-and-agentic-search.md) | Just-in-time and hybrid retrieval, plus compaction, note-taking and sub-agents for long tasks |

## Original Source

- [Original article](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Local copy](source/source.md)
