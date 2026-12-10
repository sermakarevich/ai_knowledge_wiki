---
type: research
title: Run Claude Code programmatically - Claude Code Docs
description: Anthropic's docs page on running Claude Code non-interactively with `claude -p`, covering bare mode, output formats, unattended permissions and session continuation.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T05:15:00Z
sources:
  - id: original
    resource: https://code.claude.com/docs/en/headless
  - id: local-copy
    resource: source/source.md
tags: [claude-code, headless, ci-cd, agent-sdk, automation]
---

# Run Claude Code programmatically - Claude Code Docs

This page from the Claude Code docs explains how to run Claude Code as a plain command (`claude -p`) inside scripts and CI/CD pipelines. It covers reproducible runs with `--bare`, machine-readable output (JSON, structured output, streaming events), permission flags for runs with no human, and continuing a conversation across calls.

## How to work through this

Start with the [summary](summary.md) (about 2 minutes) for the main ideas. Then read the [digest](digest.md) (about 10 minutes) for key points from every wiki page. Go to the wiki pages below when you need the detail on one topic.

## Read This Folder

- [summary](summary.md): short overview, main ideas and findings.
- [digest](digest.md): key points of each wiki page and the five-move argument.
- [explainer](explainer.md): plain-language walk-through.
- [critical_thinking](critical_thinking.md): strengths, gaps and caveats.
- [questions](questions.md): retrieval-practice questions with answers.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-headless-overview-and-cli-basics.md) | `claude -p`, Agent SDK, `--bare` mode, exit codes, background tasks, SIGTERM, piped input |
| [02](wiki/02-output-formats-and-structured-output.md) | JSON, `--json-schema`, `stream-json`, system events, CI failure gates, `--allowedTools`, permission modes |
| [03](wiki/03-continuing-conversations.md) | `--continue`, `--resume` by session ID or `.jsonl` path, next steps |

## Original Source

- Original: [https://code.claude.com/docs/en/headless](https://code.claude.com/docs/en/headless)
- Local copy: [source/source.md](source/source.md)
