---
type: index
title: 'LLM-INSTRUCT at UZH Shared Task 2026: Constraint-Aware Retrieval and Selective Debate for Paragraph-Level Argument Mining'
description: Winning constrained structured-prediction pipeline for paragraph-level argument mining in UN/UNESCO resolutions, narrowing 141 tags via metadata-aware retrieval before generation.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:40:46Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2607.20430
  - id: local-copy
    resource: source/source.md
tags: [argument-mining, constrained-decoding, dense-retrieval, multi-agent-debate]
---
# LLM-INSTRUCT at UZH Shared Task 2026: Constraint-Aware Retrieval and Selective Debate for Paragraph-Level Argument Mining

LLM-INSTRUCT won the UZH Shared Task at ArgMining 2026 by treating paragraph-level argument mining as constrained structured prediction under a strict JSON schema. Its core move is narrowing the 141-tag decision space with metadata-aware dense retrieval before generation, then decoding within that closed set. This folder holds a summary, digest, plain-language explainer, critical analysis, practice questions, and five wiki pages covering the pipeline, ablations, and limits.

## How to work through this

Start with [summary](summary.md) (~2 min) for the technical overview, then read [digest](digest.md) (~10 min) for verbatim key points plus the argument in five moves. Then go page by page through [01](wiki/01-llm-instruct-overview.md), using [explainer](explainer.md) for plain language, [critical_thinking](critical_thinking.md) for claims-vs-evidence, and [questions](questions.md) for retrieval practice.

## Read This Folder

- [summary](summary.md) — technical analysis: problem, original ideas, key findings, future directions, authors.
- [digest](digest.md) — verbatim key points per wiki page plus the argument in five moves.
- [explainer](explainer.md) — plain-language walkthrough: what it is, why it matters, how it works, where to use it.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [questions](questions.md) — ten retrieval questions with answers (Q1–Q2 on [01](wiki/01-llm-instruct-overview.md), Q3–Q4 on [02](wiki/02-type-stage-triggers.md), Q5–Q7 on [03](wiki/03-tag-retrieval-decoding.md), Q8–Q9 on [04](wiki/04-results-ablations.md), Q10 on [05](wiki/05-limitations-references.md)).
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-llm-instruct-overview.md) | System overview: abstract, introduction, related work, pipeline and type stage start |
| [02](wiki/02-type-stage-triggers.md) | Type-stage heuristic triggers for preambular vs. operative classification (Table 1) |
| [03](wiki/03-tag-retrieval-decoding.md) | Tag retrieval, closed-set decoding, relation stage, submission safety, and experimental setup |
| [04](wiki/04-results-ablations.md) | Results: leaderboard, development trajectory, component diagnostics, error analysis, output statistics |
| [05](wiki/05-limitations-references.md) | Limitations and references |

## Original Source

- Upstream paper: https://arxiv.org/abs/2607.20430
- Local copy: [source/source.md](source/source.md)
