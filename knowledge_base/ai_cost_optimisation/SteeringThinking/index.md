---
type: Folder Index
title: Steering thinking - Claude Platform Docs
description: How Claude decides per request whether to think, how to steer that with effort and prompts, and how thinking is capped and billed.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-06T09:05:00Z
sources:
  - id: original
    resource: https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost
  - id: local-copy
    resource: source/source.md
tags: [claude-api, thinking, effort, prompt-caching, cost-optimisation]
---

# Steering thinking - Claude Platform Docs

This Anthropic documentation page explains that Claude decides for itself, on every request, whether to think and how much. It shows how to nudge that decision with the effort setting and with prompt wording. It also covers how thinking is capped and billed, and why changing effort mid-conversation breaks the prompt cache.

## How to work through this

1. Read the [summary](summary.md) first (about 2 minutes) for the main argument.
2. Then read the [digest](digest.md) (about 10 minutes) for the key points of every wiki page.
3. Open the wiki pages below when you need the full detail on one topic.

## Read This Folder

- [Summary](summary.md): short and full TL;DR of the source.
- [Digest](digest.md): key points of each wiki page in one file.
- [Explainer](explainer.md): plain-language walkthrough.
- [Critical thinking](critical_thinking.md): strengths, gaps and caveats of the source.
- [Questions](questions.md): retrieval practice questions with answers.
- [X post](x_post.md): draft post for X about this source.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-steering-thinking-guide.md) | Adaptive thinking, the effort levels, prompt-level steering, relaxed turn validation, and why effort changes invalidate the cache |
| [02](wiki/02-cost-control.md) | `max_tokens` versus effort, how thinking is billed, display settings, and reading `thinking_tokens` |

## Original Source

- [Steering thinking - Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost)
- [Local copy](source/source.md)
