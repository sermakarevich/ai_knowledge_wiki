---
type: Research Index
title: "Manage costs effectively - Claude Code Docs"
description: "Anthropic's official guide to tracking, capping and reducing Claude Code token costs: /usage, OpenTelemetry, spend limits, context-trimming habits and hidden cost multipliers."
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-06T08:45:00Z
sources:
  - id: original
    resource: https://code.claude.com/docs/en/costs
  - id: local-copy
    resource: source/source.md
tags: [claude-code, cost-optimisation, token-usage, prompt-caching, context-management]
---

# Manage costs effectively - Claude Code Docs

Claude Code is billed by the amount of text (tokens) it reads and writes, about $13 per developer per active day on average. This page from Anthropic's docs explains how to watch spending, how to cap it for a team, and which habits keep sessions cheap. The core idea is that the whole conversation is re-sent with every request, so keeping context small is the biggest saving.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the problem, the main ideas and the key numbers.
2. Read the [digest](digest.md) (about 10 minutes) for each wiki page in one sentence plus its key points.
3. Open the wiki pages below when you need the detail on tracking, limits or token tuning.

## Read This Folder

- [Summary](summary.md): short overview of the whole page.
- [Digest](digest.md): one-sentence and key-point view of every wiki page.
- [Explainer](explainer.md): plain-language walkthrough.
- [Critical thinking](critical_thinking.md): what holds up and what to question.
- [Questions](questions.md): retrieval practice questions with answers.
- [X post](x_post.md): the draft post for X about this source.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-tracking-and-reducing-costs.md) | Average costs, /usage and prompt-cache stats, spend controls per billing setup, rate limits by team size, agent team costs |
| [02](wiki/02-compaction-and-advanced-token-tuning.md) | Model choice, MCP and CLAUDE.md trimming, hooks and skills, extended thinking, cache lifetime, why long sessions climb, /compact vs /clear |

## Original Source

- Original: [Manage costs effectively - Claude Code Docs](https://code.claude.com/docs/en/costs)
- Local copy: [source/source.md](source/source.md)
