---
type: Research Index
title: Context windows - Claude Platform Docs
description: Anthropic's guide to the context window as the model's working memory, context rot, hidden token consumers, overflow behavior, and compaction, context editing and token counting.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T04:50:00Z
sources:
  - id: original
    resource: https://platform.claude.com/docs/en/build-with-claude/context-windows
  - id: local-copy
    resource: source/source.md
tags: [context-window, context-rot, compaction, claude-api]
---
# Context windows - Claude Platform Docs

The context window is the model's working memory: everything in the request plus its own output has to fit. Newer Claude models offer 1M tokens, but quality drops as the window fills (context rot). This page explains what counts, what happens on overflow, and how to manage long conversations.

## How to work through this

Start with the [summary](summary.md) (about 2 minutes), then read the [digest](digest.md) (about 10 minutes), then open the wiki page for the details.

## Read This Folder

- [Summary](summary.md)
- [Digest](digest.md)
- [Explainer](explainer.md)
- [Critical thinking](critical_thinking.md)
- [Questions](questions.md)

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-context-windows.md) | Working memory, context rot, what counts toward the window, window sizes, thinking blocks, context awareness, overflow behavior, compaction and context editing |

## Original Source

- [Context windows - Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Local copy](source/source.md)
