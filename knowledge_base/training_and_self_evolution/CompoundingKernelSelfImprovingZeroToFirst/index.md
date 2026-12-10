---
type: index
title: 'CompoundingKernel: Self-Improving from Zero to First'
description: Folder guide to the CompoundingKernel distillation — summary, digest, wiki pages, and analysis of a self-improving agent system for GPU kernels.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:42:04Z
sources:
- id: original
  resource: https://arxiv.org/abs/2611.19230
- id: local-copy
  resource: source/source.md
tags:
- gpu-kernels
- self-improving-agents
- code-search
- benchmarking
---

# CompoundingKernel: Self-Improving from Zero to First

This folder distills the CompoundingKernel paper: an agent system that writes GPU kernels by search from zero and ranked #1 on three SOL-ExecBench boards as of 11 November 2026. Start with the summary for the headline result, use the digest for the full argument in ten minutes, then go page by page through the wiki for evidence and caveats.

## How to work through this

1. Read the [summary](summary.md) (~2 min) for the headline claim: what was built and what it scored.
2. Read the [digest](digest.md) (~10 min) for the full argument in fifteen sections, each a verbatim copy of one wiki page's lead.
3. Open the wiki pages in order for evidence, numbers, and qualifiers; then test yourself with [questions](questions.md), check the [critical analysis](critical_thinking.md), and skim the [plain-language explainer](explainer.md).

## Read This Folder

- [Summary](summary.md) — one-page TL;DR, problem and motivation, key findings, and future directions.
- [Digest](digest.md) — fifteen verbatim section leads with key points, plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough of the system and results.
- [Critical thinking](critical_thinking.md) — analysis of strengths, limits, and open questions.
- [Questions](questions.md) — retrieval-practice questions with answers, one or more per wiki page.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-overview-self-improving-from-zero-to-first.md) | Overview: system, #1 boards claim, archive, checks, measurement-rate limit |
| [02](wiki/02-per-problem-search-setup.md) | Per-problem setup: four nested loops, SOL-ExecBench structure, scoring |
| [03](wiki/03-controller-expansion-policy.md) | Controller expansion policy, local geometric-mean reward, outside-model checks |
| [04](wiki/04-benchmark-results-sol-execbench.md) | Benchmark results: board scores, speedups, per-problem ranks, kernel code traits |
| [05](wiki/05-restarts-and-efficiency-ablation.md) | Warm restarts, throughput fixes, controller vs UCB tree A/B findings |
| [06](wiki/06-lineage-where-best-kernels-come-from.md) | Lineage: slow parents as stepping stones, Quant/030, L2/001, graft cases |
| [07](wiki/07-limitations.md) | Limitations: single benchmark, single model, tested-not-proved, as-of dates |
| [08](wiki/08-related-work-and-baselines.md) | Related work refs [36]–[59], timing protocol, calibration, scoring definitions |
| [09](wiki/09-robustness-shipped-workloads.md) | Robustness gates: ROBUST verdict, precision, memory-safety, anti-reward-hack |
| [10](wiki/10-scoring-and-speed-measurement.md) | UCB node score, controller and coded-tree algorithms, archive schema, A/B tests |
| [11](wiki/11-ablation-added-instruction.md) | Ablations: added instruction, sibling sharing, design-switch, vs torch.compile |
| [12](wiki/12-quantization-case-study.md) | Quant/030 case study: dip lineage, milestones, shipped site row, infra |
| [13](wiki/13-single-kernel-evolution.md) | Figure 15 caption note; chunk garbled, milestone walk unrecoverable |
| [14](wiki/14-baseline-comparison-ai-cuda-engineer.md) | Systems table fragments, as-of-dates table J1, dashboard-views description |
| [15](wiki/15-progress-view-snapshot.md) | Progress, monitor, lineage, trace, SQL, and leaderboard views (Figs. 16–23) |

## Original Source

- arXiv: [CompoundingKernel: Self-Improving from Zero to First](https://arxiv.org/abs/2611.19230)
- Local copy: [source/source.md](source/source.md)
