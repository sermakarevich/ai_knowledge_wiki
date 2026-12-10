---
type: Research Index
title: Your AI Product Needs Evals – Hamel’s Blog
description: Hamel Husain's practitioner guide to building LLM evaluation systems (unit tests, traces, human-aligned judges) using the Rechat Lucy case study.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T05:07:00Z
sources:
  - id: original
    resource: https://hamel.dev/blog/posts/evals/
  - id: local-copy
    resource: source/source.md
tags: [llm-evals, llm-as-judge, testing, fine-tuning, debugging]
---
# Your AI Product Needs Evals – Hamel’s Blog

Hamel Husain argues that failing LLM products almost always lack robust evaluation. Using the Rechat real estate assistant "Lucy" as a case study, he shows how three levels of evals (unit tests, human and model review of traces, A/B tests) let a team iterate quickly. The same eval setup also gives you fine-tuning data and debugging tools.

## How to work through this

Start with the [summary](summary.md) (about 2 minutes), then read the [digest](digest.md) (about 10 minutes), then open the wiki pages below for the details you need.

## Read This Folder

- [Summary](summary.md): TL;DR, main ideas and findings.
- [Digest](digest.md): per-page key points and the five-move argument.
- [Explainer](explainer.md): plain-language walkthrough.
- [Critical thinking](critical_thinking.md): strengths, gaps and open challenges.
- [Questions](questions.md): retrieval practice questions with answers.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-motivation.md) | Why evals matter, the Lucy plateau, three eval levels, and Level 1 scoped assertions on synthetic inputs |
| [02](wiki/02-logging-traces.md) | Logging traces, custom viewers, good/bad labeling, human-aligned LLM judges, and reusing evals for fine-tuning and debugging |

## Original Source

- [Original article](https://hamel.dev/blog/posts/evals/)
- [Local copy](source/source.md)
