---
type: Research Index
title: Prompt caching - Claude Platform Docs
description: Anthropic's official guide to prompt caching on the Claude API - how to enable it, what it costs, how to structure prompts, track hits, pre-warm, and how caches are isolated.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-06T08:53:00Z
sources:
  - id: original
    resource: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
  - id: local-copy
    resource: source/source.md
tags: [prompt-caching, claude-api, cost-optimisation, latency]
---

# Prompt caching - Claude Platform Docs

When you send the same long beginning of a prompt to Claude many times, the API can remember it and skip re-reading it. Reads cost a fraction of normal input price, while writes carry a small premium. This folder explains how to arrange prompts so the cache actually hits, and how to check that it does.

## How to work through this

Start with the summary (~2 min) for the big picture. Move to the digest (~10 min) for the key points of every wiki page. Then open the wiki pages for the detail you need, and test yourself with the questions.

## Read This Folder

- [Summary](summary.md) - the short version
- [Digest](digest.md) - key points from every wiki page
- [Explainer](explainer.md) - plain-language walkthrough
- [Critical thinking](critical_thinking.md) - claims versus evidence, weaknesses, applicability
- [Questions](questions.md) - retrieval practice
- [X post](x_post.md) - draft post for X about this source

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-caching-basics-and-pricing.md) | Automatic vs explicit caching, 5-minute and 1-hour lifetimes, write and read price multipliers |
| [02](wiki/02-structuring-your-prompt.md) | Prefix order, breakpoint placement, 20-block lookback, minimum cacheable length, what can be cached |
| [03](wiki/03-tracking-cache-performance.md) | The three usage fields, thinking-block behaviour, invalidation causes, best practices, choosing a TTL |
| [04](wiki/04-how-it-works.md) | Pre-warming with `max_tokens: 0` and examples for system context, tools and multi-turn chats |
| [05](wiki/05-multiple-cache-breakpoints.md) | Using up to 4 breakpoints, which segments survive a change, token accounting |
| [06](wiki/06-privacy-and-data-separation.md) | Hash-keyed caches, workspace and organization isolation, Batches API best-effort hits |

## Original Source

- [Prompt caching - Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [Local copy](source/source.md)
