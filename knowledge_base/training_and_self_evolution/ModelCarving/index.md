---
type: index
title: 'Model Carving: Training Transformers That Optimize Their Own Topology'
description: Folder index for the Model Carving paper distill — gated sublayers, compute
  pressure from the run's own learning curve, and in-run graph removal that trades
  weak sublayers for extra training tokens.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-12-04T06:45:15Z'
sources:
- id: original
  resource: https://arxiv.org/abs/2611.27962
- id: local-copy
  resource: source/source.md
tags:
- transformers
- architecture-search
- pruning
- inference-efficiency
- scaling-laws
---

# Model Carving: Training Transformers That Optimize Their Own Topology

This folder distills arXiv:2611.27962 (20 Nov 2026) into layered notes. Model Carving starts from an overparameterized Transformer, prices every attention and MLP sublayer in end-of-run loss via compute pressure, and removes losers during training. The result is a smaller static heterogeneous Transformer that trains to lower loss at equal FLOPs and decodes faster.

## How to work through this

- Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, findings, and future directions.
- Then [beginner](beginner.md) (~5 min) for a plain-language walkthrough with no equations.
- Then [intermediate](intermediate.md) (~10 min) for the four mechanisms, training loop, evidence, and how to apply it.
- Then [expert](expert.md) (~10 min) for claims vs. evidence, what is new, weaknesses, and applicability.
- Then the wiki pages in order [01](wiki/01-introduction-and-motivation.md) through [16](wiki/16-appendix-scaling-details.md) for section-by-section detail, figures, tables, and appendices.

## Read This Folder

- [summary](summary.md) — human-readable and technical TL;DR, problem, ideas, findings, suggestions.
- [beginner](beginner.md) — plain-language explainer: what it is, why it matters, how it works, where to use it.
- [intermediate](intermediate.md) — problem, main ideas, training loop, evidence, application, limitations.
- [expert](expert.md) — claims vs. evidence, novelty, blind spots, applicability, verdict.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-introduction-and-motivation.md) | Introduction and motivation: fixed architecture as convention, brain-pruning analogy, carving thesis |
| [02](wiki/02-gated-overparameterized-transformer.md) | Gated overparameterized Transformer: per-sublayer gates, learned connections, looped variant |
| [03](wiki/03-training-objective-and-pressure.md) | Training objective and pressure: per-sublayer pressure as end-of-run token value, learning-curve forecast |
| [04](wiki/04-gate-penalty-and-experimental-setup.md) | Gate penalty and setup: logarithmic penalty, modified Adam, graph recompilation, Table 1 results |
| [05](wiki/05-main-results-quality-efficiency-frontier.md) | Main results: quality-efficiency frontier, inference FLOP and cache savings, public-model comparison |
| [06](wiki/06-decode-speed-pruning-distillation.md) | Decode speed, pruning and distillation: hardware throughput, pruning and student baselines, scaling fits |
| [07](wiki/07-ablations-symbolic-tasks-downstream.md) | Robustness: second seed, instruction tuning, quantization, cooldown shortfall, related work |
| [08](wiki/08-scaling-laws-and-compute-multipliers.md) | Scaling laws and discussion: in-run compute trade-off, early removal, limitations, future work |
| [09](wiki/09-acknowledgements-and-references-a.md) | References G–M: scaling-law, sparsity/pruning, and architecture lineage behind carving |
| [10](wiki/10-references-b.md) | Bibliography Magnusson–Zoph: pruning, topology, scaling, NAS, models and datasets |
| [11](wiki/11-appendix-model-shapes-and-hyperparameters.md) | Appendix shapes and hyperparameters: model sizes, optimizer, hardware, step-by-step method |
| [12](wiki/12-appendix-gating-and-rate-estimation.md) | Appendix gating and rate estimation: removal rule, topologies, DenseFormer control, pressure diagnostics |
| [13](wiki/13-appendix-sweeps-and-figures-a.md) | Appendix sweeps and figures: pressure plots, inference allowance, decoding and quantization protocols |
| [14](wiki/14-appendix-additional-results.md) | Appendix additional results: quantization, seeds, CORE-22, pass@k, tuning, cooldown |
| [15](wiki/15-appendix-full-results-tables.md) | Appendix full tables: tokens, FLOPs, throughput, cache, pruning, distillation comparisons |
| [16](wiki/16-appendix-scaling-details.md) | Appendix scaling details: family budgets, compute multipliers, seeds, tuning, synthetic tasks |

## Original Source

- arXiv: [Model Carving: Training Transformers That Optimize Their Own Topology](https://arxiv.org/abs/2611.27962)
- Local copy: [source.md](source/source.md)
