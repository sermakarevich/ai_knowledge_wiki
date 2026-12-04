---
type: research-index
title: "How Claude Code uses prompt caching - Claude Code Docs"
description: "Anthropic's documentation of how Claude Code relies on prompt caching: what keeps or breaks the cache, cache lifetime (TTL) rules, and how to check cache health."
generated: { by: claude/claude-sonnet-5-5, at: 2026-10-06T08:57:00Z }
sources:
  - { id: original, resource: https://code.claude.com/docs/en/prompt-caching }
  - { id: local-copy, resource: source/source.md }
tags: [claude-code, prompt-caching, cost-optimisation, ttl]
---

# How Claude Code uses prompt caching - Claude Code Docs

Claude Code re-sends the whole conversation on every turn, and prompt caching lets the API bill the unchanged start of each request at a cheaper rate. This page of the Claude Code docs explains which actions keep that saving, which ones throw it away for one turn, and how long a saved copy lives. It also shows how to check whether caching is working.

## How to work through this

1. Read the [summary](summary.md) first (about 2 minutes) for the main ideas.
2. Then read the [digest](digest.md) (about 10 minutes) for the one-sentence view and key points of every wiki page.
3. Open the wiki pages below for the detail on any topic you need.

## Read This Folder

- [Summary](summary.md): short overview of the source and its main ideas.
- [Digest](digest.md): the key points of each wiki page in one place.
- [Explainer](explainer.md): plain-language explanation of the topic.
- [Critical thinking](critical_thinking.md): strengths, gaps and open questions about the source.
- [Questions](questions.md): retrieval-practice questions with answers.
- [X post](x_post.md): the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview-and-how-caching-works.md) | Why Claude Code re-sends context each turn, exact prefix matching, request layout, per-model, effort and fast-mode cache keys, provider and gateway effects |
| [02](wiki/02-what-breaks-the-cache.md) | Which actions keep the cache (edits, plugins, MCP reconnects, mode changes) and which rebuild it (tool removal, compaction, image trimming, upgrades) |
| [03](wiki/03-resume-ttl-and-cost-practices.md) | Resuming sessions, five-minute vs one-hour TTL and the settings that control it, machine and directory scope, subagents, cache health checks, disabling caching |

## Original Source

- Original page: [How Claude Code uses prompt caching](https://code.claude.com/docs/en/prompt-caching)
- Local copy: [source/source.md](source/source.md)
