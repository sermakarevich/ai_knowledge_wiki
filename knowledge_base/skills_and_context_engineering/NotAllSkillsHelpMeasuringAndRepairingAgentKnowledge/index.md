---
type: index
title: 'Not All Skills Help: Measuring and Repairing Agent Knowledge'
description: Folder index for ASSAY paper measuring per-skill causal heterogeneity via randomized masking and repairing libraries with offline restructuring and per-task masking.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-10-19T08:43:56Z'
sources:
  - id: original
    resource: https://arxiv.org/abs/2606.15390v1
  - id: local-copy
    resource: source/source.md
tags:
  - agent-skills
  - causal-attribution
  - context-engineering
  - evaluation
---
# Not All Skills Help: Measuring and Repairing Agent Knowledge

This folder curates the ASSAY paper on why natural-language skill libraries help on some tasks while hurting on others. It separates creative skill generation by LLM judgment from empirical curation by randomized-masking causal measurement. Use the summary for the headline claim, the digest for verbatim key points, and the wiki pages for equations, benchmarks, and validation.

## How to work through this

- Start with [summary](summary.md) (~2 min) for the TL;DR, problem, method, and findings.
- Then read [digest](digest.md) (~10 min) for verbatim key points plus the five-move argument.
- Then go deep in order with the wiki table below, using [questions](questions.md) for retrieval practice.

## Read This Folder

- [Summary](summary.md) — human TL;DR, method, findings, and future directions.
- [Digest](digest.md) — verbatim per-page key points and five-move argument.
- [Explainer](explainer.md) — plain-language guide to measure, repair, and hide-per-task.
- [Critical thinking](critical_thinking.md) — claims vs evidence, novelty, weaknesses, applicability.
- [Questions](questions.md) — Q1–Q9 retrieval practice covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-not-all-skills-help-measuring-and.md) | ASSAY overview, judgment vs measurement distinction, three stages, headline AppWorld and tau-bench results |
| [02](wiki/02-under-bernoulli-sampling-skills-are-included.md) | Bernoulli masking estimator, row mean and range, split-retire-merge restructuring, per-task masking with fallbacks |
| [03](wiki/03-benchmarks-appworld-simulates-consumer-tasks.md) | AppWorld and tau-bench setup, models and splits, K=12 attribution budget, main results and heterogeneity examples |
| [04](wiki/04-both-skills-would-survive-selection.md) | Why global thresholds fail, related work on generation retrieval and optimization, conclusions and limits |
| [05](wiki/05-causal-attribution-matrix.md) | Attribution matrix diagnostic, six outcome-level validation tests, masking behaviour, templates, Figure 4 |
| [06](wiki/06-central-empirical-finding.md) | Sign-reversing skills vc-00054 and vc-00021a, per-difficulty and per-action breakdowns, hyperparameters, ablation |
| [07](wiki/07-skill-repair-before-after-case.md) | Pagination skill psw-00007 split repair, SGC results, power and bootstrap validation, coverage analysis |

## Original Source

- arXiv: [Not All Skills Help: Measuring and Repairing Agent Knowledge](https://arxiv.org/abs/2606.15390v1)
- Local copy: [source/source.md](source/source.md)
