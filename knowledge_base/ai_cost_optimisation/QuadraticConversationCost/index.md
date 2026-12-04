---
type: research_index
title: "The Quadratic Cost of a Conversation: Why AI Chat Spend Grows Superlinearly"
description: "Why LLM chat cost grows as N²/2 with session length, why caching does not fix it, and how to manage history and pricing."
generated: { by: claude/claude-sonnet-5-5, at: 2026-10-06T08:44:00Z }
sources:
  - { id: original, resource: https://tianpan.co/blog/2026-05-17-quadratic-cost-conversation-ai-chat-spend }
  - { id: local-copy, resource: source/source.md }
tags: [llm-cost, context-management, prompt-caching, pricing]
---

# The Quadratic Cost of a Conversation: Why AI Chat Spend Grows Superlinearly

LLM APIs keep no memory, so every turn re-sends the whole conversation and you pay for all of it again. A ten-turn chat therefore costs about 55 times one turn, not 10. This folder explains the math, why caching and cheaper tokens do not remove it, and what to do about it: manage history length and price by usage.

## How to work through this

1. Read the [summary](summary.md) (~2 min) for the main idea and numbers.
2. Read the [digest](digest.md) (~10 min) for key points and the argument in five moves.
3. Open the wiki page for the full detail, then test yourself with the [questions](questions.md).

## Read This Folder

- [Summary](summary.md): short overview of the article
- [Digest](digest.md): key points and argument
- [Explainer](explainer.md): plain-language walk-through
- [Critical thinking](critical_thinking.md): strengths, gaps and caveats
- [Questions](questions.md): retrieval practice
- [X post](x_post.md): draft post for X about this source

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-the-math-nobody-puts-in-the-pitch-deck.md) | The whole article: the N²/2 cost math, power users as loss leaders, why prompt caching is not a structural fix, history-management patterns, and usage-aware pricing |

## Original Source

- [Original article](https://tianpan.co/blog/2026-05-17-quadratic-cost-conversation-ai-chat-spend)
- [Local copy](source/source.md)
