---
type: index
title: Training Language Models to Orchestrate Their Own Exploration
description: Folder index for the LOrE paper — a trained orchestrator-executor harness that sustains exploration on hard reasoning problems past one million test-time tokens.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:41:19Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.13552
  - id: local-copy
    resource: source/source.md
tags: [llm-reasoning, test-time-scaling, multi-agent-orchestration, exploration]
---

# Training Language Models to Orchestrate Their Own Exploration

Long chain-of-thought reasoning tends to stop exploring new ideas and instead refines approaches that are already failing — a phenomenon the paper calls exploration contraction. The authors introduce LOrE (Learning to Orchestrate Exploration): a manager model plans which different ideas to try, helper models work on them in parallel, and the manager is trained (synthetic midtraining plus multi-turn reinforcement learning) to keep exploration going. This folder holds layered notes on the paper, from a two-minute summary to appendices and expert critique.

## How to work through this

- [Summary](summary.md) (~2 min) — the whole paper on one page.
- [Beginner](beginner.md) (~5 min) — the ideas in plain words, no background needed.
- [Intermediate](intermediate.md) (~10 min) — problem, method, evidence, and how to apply it.
- [Expert](expert.md) (~10 min) — claims versus evidence, novelty, weaknesses, and verdict.
- Wiki pages below — one note per paper section or appendix; read in order or dip into whichever topic you need.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Beginner](beginner.md) — plain-words walkthrough with a jargon decoder.
- [Intermediate](intermediate.md) — contraction evidence, LOrE harness, midtraining, RL, breadth-versus-depth results.
- [Expert](expert.md) — critical analysis: evidence quality, novelty, blind spots, applicability, verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview-lore-orchestration.md) | Paper overview: exploration contraction, LOrE harness, two-stage training, scaling past 1M tokens |
| [02](wiki/02-related-work.md) | Related work: test-time compute harnesses, multi-agent RL and orchestration, exploration on hard problems |
| [03](wiki/03-exploration-through-orchestration.md) | TCSBench setup, direction-level and token-level contraction, RC/RSA checks, LOrE harness and base-model pathologies |
| [04](wiki/04-learning-exploration-priors-midtraining.md) | Synthetic midtraining pipeline (propose, execute, synthesize) and MidT results |
| [05](wiki/05-improving-orchestration-with-rl.md) | Multi-turn RL: exploration bonus, context buffer, Table 3 results, test-time scaling curves |
| [06](wiki/06-orchestration-rl-vs-standard-reasoning.md) | LOrE RL versus standard CoT RL, direct LOrE-RL, PARL, trained RC, executor swaps, role ablations |
| [07](wiki/07-early-exploration-regularization.md) | Ablations: early-only exploration-bonus schedule and context-buffer reuse |
| [08](wiki/08-dynamics-of-orchestrating-exploration.md) | Breadth versus depth, direction-diversity ablation, late key directions, plateau and commitment analysis |
| [09](wiki/09-conclusion-and-future-work.md) | Conclusion: findings recap, recovery-from-failure training, RL credit assignment |
| [10](wiki/10-references.md) | Bibliography entries [1]–[55] backing the paper |
| [11](wiki/11-appendix-tcsbench-tcstraining.md) | Papers-To-Proof-Problems pipeline; TCSBench and TCSTraining construction |
| [12](wiki/12-appendix-midtraining-pipeline.md) | Midtraining data pipeline stages and collection statistics |
| [13](wiki/13-appendix-token-level-contraction.md) | Token-level contraction: entropy and context-omission experiments |
| [14](wiki/14-appendix-direction-level-analysis.md) | Direction extraction and new/continuation/verification annotation method |
| [15](wiki/15-appendix-rc-rsa-baselines.md) | Reasoning Cache and Recursive Self-Aggregation harness definitions and settings |
| [16](wiki/16-appendix-compute-use.md) | Mean generated tokens per harness trajectory; compute-matched comparisons |
| [17](wiki/17-appendix-sft-rl-details-27b.md) | 27B SFT and RL hyperparameters, rollout infrastructure, PARL comparison |

## Original Source

- Paper (arXiv): [Training Language Models to Orchestrate Their Own Exploration](https://arxiv.org/pdf/2612.13552)
- Local copy: [source/source.md](source/source.md)
