---
type: index
title: 'monday Service + LangSmith: Building a Code-First Evaluation Strategy from Day 1'
description: Index for the monday Service LangSmith case distillation — Day 0 dual-layer evals, offline Vitest speedup, online multi-turn judges, and evaluations as code.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-13T08:00:56Z
sources:
  - id: original
    resource: https://www.langchain.com/blog/customers-monday
  - id: local-copy
    resource: source/source.md
tags: [agent-evaluation, eval-driven-development, langsmith, evals-as-code]
---

# monday Service + LangSmith: Building a Code-First Evaluation Strategy from Day 1

This folder distills the LangChain guest post from the monday.com team (February 18, 2026) on making evaluation a Day 0 requirement for service agents. Start here to find the short summary, the verbatim digest, plain-language and critical takes, practice questions, and the two wiki deep-dives.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, problem, main ideas, and findings.
2. Read [digest.md](digest.md) (~10 min) for the verbatim key points per wiki page plus the argument in five moves.
3. Open [01](wiki/01-code-first-evaluation-strategy-from-day-1.md) then [02](wiki/02-online-evaluations-the-monitor.md) for full detail, then test yourself with [questions.md](questions.md) and the [explainer](explainer.md) / [critical take](critical_thinking.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, future directions.
- [Digest](digest.md) — verbatim key points per wiki page and the argument in five moves.
- [Explainer](explainer.md) — plain-language version: safety net plus monitor, how the checks and deploy loop work.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, repackaging check, blind spots, verdict.
- [Questions](questions.md) — retrieval practice with answers (Q1–Q7).

## Wiki table

| Page | Covers |
|------|--------|
| [01](wiki/01-code-first-evaluation-strategy-from-day-1.md) Code-First Evaluation Strategy from Day 1 | Day 0 dual-layer framework, offline safety net from ~30 tickets with smoke plus correctness checks, Vitest plus LangSmith hybrid parallelism 162.35s to 18.60s |
| [02](wiki/02-online-evaluations-the-monitor.md) Pillar B: Online Evaluations — "The Monitor" | Online multi-turn whole-thread judges, satisfaction tone resolution, inactivity window plus sampling, evaluations as code with reconciliation deploy loop |

## Original Source

- Article: [monday Service + LangSmith: Building a Code-First Evaluation Strategy from Day 1](https://www.langchain.com/blog/customers-monday)
- Local copy: [source/source.md](source/source.md)
