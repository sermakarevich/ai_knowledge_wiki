---
type: Research Index
title: "Context Engineering for AI Agents: Lessons from Building Manus"
description: "Field-tested context engineering patterns from the Manus team: KV-cache design, tool masking, file-system memory, goal recitation, and keeping errors in context."
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-06T08:45:00Z
sources:
  - id: original
    resource: https://manus.im/en/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus
  - id: local-copy
    resource: source/source.md
tags: [context-engineering, ai-agents, kv-cache, manus, agent-memory]
---

# Context Engineering for AI Agents: Lessons from Building Manus

The Manus team chose to shape what an existing AI model sees at each step instead of training their own model. After rebuilding their agent four times, they settled on a few practical rules. These cover cache-friendly prompts, masking tools, using files as memory, reciting goals, and keeping mistakes visible.

## How to work through this

Start with the [summary](summary.md) (about 2 minutes), then read the [digest](digest.md) (about 10 minutes). Go to the wiki pages below for the details of each topic.

## Read This Folder

- [Summary](summary.md): the short version of the article
- [Digest](digest.md): one sentence and key points per wiki page
- [Explainer](explainer.md): the ideas in plain language
- [Critical thinking](critical_thinking.md): strengths, limits, and open questions
- [Questions](questions.md): retrieval practice
- [X post](x_post.md): the draft post for X about this source

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-context-engineering-manus-principles.md) | Why Manus chose context engineering, KV-cache hit rate, masking tools, file system as memory, todo.md recitation |
| [02](wiki/02-keep-the-wrong-stuff-in.md) | Keeping failed actions in context, avoiding few-shot pattern imitation through structured variation |

## Original Source

- [Original article](https://manus.im/en/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)
- [Local copy](source/source.md)
