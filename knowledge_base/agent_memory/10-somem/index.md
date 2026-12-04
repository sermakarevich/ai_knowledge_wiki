---
type: index
title: "Can LLM Agents Organize Their Own Memory?"
description: "Folder index for the SOMEM self-organized agent memory paper — summary, digest, wiki pages, critical analysis, questions, and X post draft."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:41:19Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.11929
  - id: local-copy
    resource: source/source.md
tags: [ai-agents, agent-memory, self-organized-memory, retrieval, evaluation]
---

# Can LLM Agents Organize Their Own Memory?

SOMEM lets an LLM agent keep its own persistent memory in editable linked Markdown documents, deciding what to summarize, how to group topics, and when to revise them, while a runtime validates every edit and keeps each summary linked to the original interaction as evidence. This folder holds a short summary, a verbatim digest, and ten wiki pages covering the method, formalism, evaluation, and costs.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, main ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the ten verbatim section digests and the five-move argument.
3. Go deep in the wiki pages in order, using [questions](questions.md) for retrieval practice and [critical_thinking](critical_thinking.md) for claims-vs-evidence checks.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — ten verbatim section digests plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough of SOMEM.
- [Critical thinking](critical_thinking.md) — claims vs evidence, novelty, weaknesses, applicability, verdict.
- [Questions](questions.md) — fourteen retrieval questions covering every wiki page plus an evaluation scenario.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-paper-framing-and-question.md) | Paper framing and question: self-organized memory (SOMEM) in linked documents |
| [02](wiki/02-runtime-validation-accept-gate.md) | Runtime validation: Writer/Reader split and the propose-validate-install gate |
| [03](wiki/03-archived-source-state.md) | Archived Source state, memory formalism, and derived Graph/Timeline/Recent views |
| [04](wiki/04-dataset-statistics-table.md) | Dataset statistics and evaluation setup: LoCoMo, LongMemEval-S, BEAM-100K |
| [05](wiki/05-method-metrics-comparison.md) | Method comparison on KU/MS/SSA/SSP/SSU, ablations, Writer–Reader reuse, effort scaling |
| [06](wiki/06-score-results-figure.md) | Reader scaling figure, related work, conclusion and limitations |
| [07](wiki/07-related-work-and-references.md) | Related work and references: prior memory systems, benchmarks, retrieval methods |
| [08](wiki/08-implementation-details.md) | Implementation details: validation checks, organization rhythm, query settings |
| [09](wiki/09-annotation-labeling-prompt.md) | Annotation labeling prompt, ablation/cost tables, resource notes |
| [10](wiki/10-reader-effort-score-metric.md) | Reader-effort scaling scores, accuracy-vs-cost, per-question query cost |

## Original Source

- arXiv: [Can LLM Agents Organize Their Own Memory?](https://arxiv.org/abs/2611.11929)
- Local copy: [source/source.md](source/source.md)
