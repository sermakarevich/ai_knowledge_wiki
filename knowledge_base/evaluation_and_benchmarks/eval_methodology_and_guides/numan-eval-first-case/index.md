---
type: index
title: How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith
description: Folder index for the Numan eval-first AI health coach case — eval criteria as the scarce asset, same-graph testing, per-category fixtures, in-graph safety guards, and simulated conversations.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-13T07:59:10Z
sources:
  - id: original
    resource: https://www.langchain.com/blog/how-numan-built-an-eval-first-ai-health-coach-with-langgraph-and-langsmith
  - id: local-copy
    resource: source/source.md
tags: [eval-driven-development, langgraph, langsmith, ai-health-coach]
---
# How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith

Numan's Nu coaches weight-loss patients without crossing into clinical care, so eval criteria became the product's quality contract. This folder holds the summary, digest, wiki notes, and thinking tools for that eval-first LangGraph plus LangSmith setup. Start with the summary, then go deeper where needed.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR and main ideas. Then read [digest](digest.md) (~10 min) for the per-category fixture layer, safety guards, and simulated-conversation prototype. Then open the [01](wiki/01-eval-first-ai-health-coach.md) and [02](wiki/02-ai-coach-regulatory-line.md) wiki pages for full detail, and use the explainer, critical thinking, and questions files to check understanding.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, main ideas, findings, and future directions.
- [digest](digest.md) — Verbatim key-point digest of both wiki pages plus the argument in five moves.
- [explainer](explainer.md) — Plain-language explainer: what Nu is, why first evals failed, and how the three layers work.
- [critical_thinking](critical_thinking.md) — Claims vs. evidence, what is new, blind spots, and applicability.
- [questions](questions.md) — Retrieval-practice questions with answers covering both wiki pages.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-eval-first-ai-health-coach.md) | Full case: Nu coaching product, failed single-turn and scripted evals, same-graph testing, per-category fixtures, guards with release gating, simulated conversations, LangGraph and LangSmith stack, scaling criteria |
| [02](wiki/02-ai-coach-regulatory-line.md) | Closing recommendations for building near a regulatory line plus Nu's wellness-product boundary |

## Original Source

- Original article: [How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith](https://www.langchain.com/blog/how-numan-built-an-eval-first-ai-health-coach-with-langgraph-and-langsmith)
- Local copy: [source/source.md](source/source.md)
