---
type: article
title: "How Claude remembers your project - Claude Code Docs"
description: "Anthropic's Claude Code documentation on how CLAUDE.md files and auto memory carry knowledge across sessions, how they load, and how to manage them."
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T05:06:00Z
sources:
  - id: original
    resource: https://code.claude.com/docs/en/memory
  - id: local-copy
    resource: source/source.md
tags: [claude-code, memory, claude-md, context-engineering, agents-md]
---

# How Claude remembers your project - Claude Code Docs

Every Claude Code session starts with a fresh context window. Two mechanisms carry knowledge forward: CLAUDE.md files you write, and auto memory Claude writes for itself. This folder explains how both load, how to scope and manage them, and why they guide Claude rather than enforce rules.

## How to work through this

1. Read the [summary](summary.md) (~2 min) for the big picture.
2. Read the [digest](digest.md) (~10 min) for the key points of every wiki page.
3. Open the wiki pages below when you need detail on one topic.

## Read This Folder

- [Summary](summary.md): short TL;DR of the article
- [Digest](digest.md): the key points of each wiki page and the overall argument
- [Explainer](explainer.md): plain-language walkthrough
- [Critical thinking](critical_thinking.md): strengths, limits and open questions
- [Questions](questions.md): retrieval-practice questions

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-memory-overview-and-claude-md.md) | Fresh context each session, the two memory mechanisms, scope loading order, when and how to write CLAUDE.md |
| [02](wiki/02-imports-rules-and-personal-preferences.md) | Imports and their approval dialog, path-scoped `.claude/rules/`, CLAUDE.local.md, managed CLAUDE.md |
| [03](wiki/03-monorepos-and-managing-claude-md.md) | `claudeMdExcludes` for monorepos, AGENTS.md handling, the "Project instructions" setting, start of auto memory |
| [04](wiki/04-auto-memory-and-troubleshooting.md) | Auto memory location and limits, `/memory`, subagents, and troubleshooting checks |

## Original Source

- [Original article](https://code.claude.com/docs/en/memory)
- [Local copy](source/source.md)
