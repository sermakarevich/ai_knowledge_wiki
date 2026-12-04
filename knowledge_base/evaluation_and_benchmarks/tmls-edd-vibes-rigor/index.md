---
type: index
title: Eval-Driven Development for LLM Systems | TMLS.NYC
description: Index for the TMLS.NYC eval-driven development distill — summary, digest, wiki pages, explainer, critical thinking, questions, and X draft.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-13T07:42:00Z
sources:
  - id: original
    resource: https://www.tmls.nyc/research/eval-driven-development
  - id: local-copy
    resource: source/source.md
tags: [llm-evals, llm-judge, ci-testing, statistics]
---

# Eval-Driven Development for LLM Systems | TMLS.NYC

This folder distills the TMLS.NYC research article on eval-driven development: treating evals as versioned tests for stochastic LLM systems. Start with the short summary, use the digest for the full argument in minutes, then go deep in the wiki pages.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, and key findings.
2. Read [digest](digest.md) (~10 min) for the full argument in four sections plus the five-move summary.
3. Go deep in the wiki pages in order (01 → 04), then use [explainer](explainer.md) for plain language, [critical_thinking](critical_thinking.md) for claims vs evidence, and [questions](questions.md) for retrieval practice.

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, problem, ideas, findings, directions.
- [Digest](digest.md) — four-section verbatim digest plus the argument in five moves.
- [Explainer](explainer.md) — plain-language version: loop, graders, judge checks, statistics, CI.
- [Critical thinking](critical_thinking.md) — claims vs evidence, new vs repackaged, weaknesses, verdict.
- [Questions](questions.md) — seven retrieval questions covering all four wiki pages.

## Wiki

| Page | Covers |
| ---- | ----- |
| [01](wiki/01-executive-summary.md) Executive summary for engineering leaders | Why vibes-testing causes silent regressions and the EDD loop for leaders |
| [02](wiki/02-eval-set.md) Building and Growing the Eval Set | Seeding and growing the eval set; LLM-judge biases and calibration; trajectory vs outcome; statistical rigor |
| [03](wiki/03-eval-ci-workflow.md) The Eval-Driven CI Workflow | CI gating on paired significance, pinned baselines, dashboards, tooling, online monitoring, reference architecture |
| [04](wiki/04-kinds-of-evals.md) What Kinds of Evals Are There? | Taxonomy of eval types: code, model-judge, and human graders |

## Original Source

- Original article: [Eval-Driven Development for LLM Systems | TMLS.NYC](https://www.tmls.nyc/research/eval-driven-development)
- Local copy: [source/source.md](source/source.md)
