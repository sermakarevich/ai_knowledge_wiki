---
type: index
title: "LongCapHarness: Capability-Guided Auto-Harnessing for Long-Context Reasoning"
description: "Folder index for the LongCapHarness paper — summary, digest, wiki pages, critical analysis, questions, and X post draft."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:40:08Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.10463
  - id: local-copy
    resource: source/source.md
tags: [long-context, capability-harnessing, recursive-self-improvement, LLM-agents]
---

# LongCapHarness: Capability-Guided Auto-Harnessing for Long-Context Reasoning

LongCapHarness replaces long-context data synthesis plus model post-training with capability harnessing: a stronger developer model decomposes each task into executable primitives with explicit contracts, revises them against reference answers, and freezes them into a reusable library that small executors run as programs. This folder holds a short summary, a verbatim digest, and nine wiki pages covering motivation, formalism, execution, results, costs, and appendix splits.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, main ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the nine verbatim section digests and the argument in five moves.
3. Go deep in the wiki pages in order, using [questions](questions.md) for retrieval practice and [critical_thinking](critical_thinking.md) for claims-vs-evidence checks.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — nine verbatim section digests plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough with library-system analogy and jargon decoder.
- [Critical thinking](critical_thinking.md) — claims vs evidence, novelty, weaknesses, applicability, verdict.
- [Questions](questions.md) — sixteen retrieval questions covering every wiki page plus a budget-decision scenario.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-framework-overview.md) | Framework Overview: harnessing instead of training, RSI loop, HELMET/RULER wins at under half the cost |
| [02](wiki/02-motivation-problem-framing.md) | Motivation and Problem Framing: why a monolithic end-to-end call fails, capability decomposition with shared state |
| [03](wiki/03-related-work.md) | Related Work: ADAS, AFlow, and AutoHarness search over execution logic; capability contracts as the addition |
| [04](wiki/04-capability-formalism.md) | Capability Formalism: primitives, control logic, capability state, and the reranking example |
| [05](wiki/05-harnessing-process-execution.md) | Harnessing Loop End and Test-Time Execution: library freezing, harness selection, dev/test splits |
| [06](wiki/06-main-results.md) | Main Results: LongBench-v2, cross-model transfer, and reranking primitive evolution |
| [07](wiki/07-costs-limitations-conclusion.md) | Ethical Considerations: no extra training, public data and models, no additional concerns |
| [08](wiki/08-references.md) | References: bibliography tail with model/API pricing and cost/data details |
| [09](wiki/09-appendix-splits.md) | Appendix Splits: dev/test/total counts by subtask and the LongBench-v2 domain split |

## Original Source

- arXiv: [LongCapHarness: Capability-Guided Auto-Harnessing for Long-Context Reasoning](https://arxiv.org/abs/2611.10463)
- Local copy: [source/source.md](source/source.md)
