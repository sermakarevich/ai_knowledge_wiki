---
type: index
title: 'Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?'
description: Folder index for the Recursive Harness Improvement web-search study, guiding readers from summary to expert analysis and detailed wiki notes.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-12-10T17:41:02Z'
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.14010
  - id: local-copy
    resource: source/source.md
tags:
  - recursive-self-improvement
  - web-search-agents
  - harness-optimization
  - evaluation-methodology
---

# Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?

This folder distills a Carnegie Mellon study that lets web-search agents rewrite both their search rules and their own improvement rules over eight generations. Start with the short overviews, then go deeper into methods, results, and critique before exploring the page-by-page wiki notes.

## How to work through this

- Summary (~2 min): the one-page verdict — later improvers can beat the first one, but gains fluctuate and do not compound.
- Beginner (~5 min): plain-language walkthrough of creators, executors, and the eight-round loop, with every term defined.
- Intermediate (~10 min): problem framing, method, fixed-reference evaluation protocol, generation-wise evidence, and stopping-time guidance.
- Expert (~10 min): claim-by-claim appraisal, what is genuinely new, blind spots, and applicability for agentic systems.
- Wiki pages: section-by-section notes with figures, equations, tables, and the integrity-judge appendix for close study.

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, problem and motivation, main ideas, key findings, and future directions.
- [Beginner](beginner.md) — what the paper studies, why it matters, how the loop works in plain steps, uses, takeaways, and jargon decoder.
- [Intermediate](intermediate.md) — harness framing versus fixed-creator optimization, the five main ideas, how co-evolution and judging work, benchmark evidence, and how to apply it.
- [Expert](expert.md) — verdict on recursive self-improvement claims, new versus repackaged contributions, weaknesses, applicability, and what this changes.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview-and-introduction.md) | RHI definition, creator versus executor roles, iterative versus meta-level improvement, headline findings, and related work |
| [02](wiki/02-method-creator-executor-coevolution.md) | Harness space, creator–executor system, autonomous co-evolution loop, dual judges, and creator- and executor-level evaluation |
| [03](wiki/03-experimental-setup.md) | Research questions, BrowseComp-Plus / DeepSearchQA / WideSearch splits, task metrics, models, seed harnesses, and baselines |
| [04](wiki/04-results-generation-wise-evolution.md) | Generation-wise creator capability, cross-model and cross-benchmark transfer, executor precision and acceleration, and good-improver patterns |
| [05](wiki/05-conclusion.md) | Strict-RHI verdict, stopping-time implication, local-attribution hypothesis, and longer-horizon remedy |
| [06](wiki/06-references.md) | 40-reference bibliography across harness optimization, deep-search systems, retrieval foundations, and self-improvement lineage |
| [07](wiki/07-appendix-integrity-judge-prompt.md) | Integrity-judge prompt against reward hacking and per-query metric definitions for all three benchmarks |

## Original Source

- [Original paper (arXiv PDF)](https://arxiv.org/pdf/2612.14010)
- [Local copy](source/source.md)
