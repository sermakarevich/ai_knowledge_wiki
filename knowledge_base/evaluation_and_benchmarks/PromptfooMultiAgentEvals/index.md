---
type: Index
title: How to Evaluate Multi-Agent Systems with Promptfoo
description: Distilled notes on grading whole agentic episodes of a multi-agent app with Promptfoo and Codex, shown on a five-agent Mars Mission Control example.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-07T04:54:00Z
sources:
  - id: original
    resource: https://blog.latentthoughts.com/how-to-set-up-evals-for-a-complex-multi-agent-system
  - id: local-copy
    resource: source/source.md
tags: [evals, multi-agent, promptfoo, llm-judge, agent-testing]
---

# How to Evaluate Multi-Agent Systems with Promptfoo

When several AI agents work together, checking only the final answer misses wrong handoffs, forbidden paths and false "success". This article shows how to record real runs, turn them into reviewed test cases and grade the whole run at agent, handoff and workflow scope. It uses Promptfoo and Codex on a five-agent Mars mission simulation, and shows that many "failures" were really bugs in the app or the grader.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the problem and the headline results.
2. Read the [digest](digest.md) (about 10 minutes) for every wiki page's key points.
3. Open the wiki pages below when you need detail on one part.

## Read This Folder

- [Summary](summary.md): short TL;DR, main ideas, findings, limits
- [Digest](digest.md): one section per wiki page plus the argument in five moves
- [Explainer](explainer.md): plain-language walkthrough
- [Critical thinking](critical_thinking.md): claims vs evidence and where it applies
- [Questions](questions.md): retrieval practice

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-evaluating-multi-agent-systems.md) | Introduction, Codex and Promptfoo, Mars Mission Control example, success contract and the three test scopes |
| [02](wiki/02-record-interactions-and-reviewed-cases.md) | Recording interactions, reviewed cases, Promptfoo adapter, simplest grader, judge calibration and failure diagnosis |
| [03](wiki/03-problems-and-lessons-for-new-projects.md) | Lessons for new projects, hardening, fixed-policy model comparison, assembled-system check, source code |
| [04](wiki/04-comments.md) | Two reader comments and the blog footer |

## Original Source

- [Original article](https://blog.latentthoughts.com/how-to-set-up-evals-for-a-complex-multi-agent-system)
- [Local copy](source/source.md)
