---
type: research-index
title: "PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090"
description: Folder index for PocketRL, a low-cost RLVR codebase that trains a 7B model on one RTX 5090 via ActGRA activation-fitted gradient projection and 4-bit rounding remainder, cutting memory 113 GiB to 18 GiB at $4.71 per run.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:43:56Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2611.37942
  - id: local-copy
    resource: source/source.md
tags: [reinforcement-learning, language-models, memory-efficient-training, gpu-cost-optimization]
---

# PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090

PocketRL shows how reinforcement learning with verifiable rewards for math reasoning can run on a single consumer RTX 5090 instead of a datacenter cluster. It combines ActGRA activation-fitted gradient compression with shared 16-bit training/inference weights plus a 4-bit rounding remainder. The 7B run finishes in 7.3 hours for $4.71 at accuracy matching far more expensive setups.

## How to work through this

1. Read the [summary](summary.md) (~2 min) for the plain-language story and key numbers.
2. Read the [beginner](beginner.md) (~5 min) for a step-by-step plain-words explanation.
3. Read the [intermediate](intermediate.md) (~10 min) for the mechanisms, memory math, and evidence.
4. Read the [expert](expert.md) (~10 min) for claims vs. evidence, novelty, weaknesses, and applicability.
5. Open the wiki pages below for figure-by-figure, table-by-table, and proof-level detail.

## Read This Folder

- [summary](summary.md): short overview of the paper
- [beginner](beginner.md): plain-language explanation
- [intermediate](intermediate.md): mechanisms, memory breakdown, and results
- [expert](expert.md): claims vs. evidence, novelty, weaknesses, and verdict
- [x_post](x_post.md): draft post for X about this source

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-pocketrl-training-7b-model.md) | PocketRL intro: low-cost RLVR on one RTX 5090, cost-vs-accuracy and cost-per-step figures |
| [02](wiki/02-pocketrl-overview-figure.md) | Overview figure: ActGRA projection, shared 16-bit weights, retention theory, compressed Adam |
| [03](wiki/03-16bit-inference-weights.md) | Memory breakdown 113 GiB to 18 GiB, 7B/27B cost experiments, retention and remainder ablations |
| [04](wiki/04-training-curves-figures.md) | Learning curves, retention and weight-format ablations, Table 3 accuracy, related work and conclusion |
| [05](wiki/05-related-work-references.md) | References [3]-[36] and Appendix A gradient-retention theory opening |
| [06](wiki/06-actgra-gradient-projection.md) | ActGRA math: retention bounds, exact recovery, invariance, pseudocode, training and eval setup |
| [07](wiki/07-gpu-cost-analysis.md) | GPU rental prices, released-model cost method, 7B memory and time profiles |
| [08](wiki/08-results-conclusion.md) | Hyperparameter sensitivity, answer length, and limitations |

## Original Source

- Web: [PocketRL (PDF)](https://arxiv.org/pdf/2611.37942)
- Local copy: [source/source.md](source/source.md)
