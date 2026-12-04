---
type: Index
title: Mixture-of-Loops Transformer
description: Index of the distilled folder for the paper "Mixture-of-Loops Transformer" (arXiv 2611.34923v1), which keeps computed keys and values as reusable memory across looped passes for better quality at single-pass decoding cost.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:32:54Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2611.34923v1
  - id: local-copy
    resource: source/source.md
tags: [looped-transformers, kv-cache-memory, efficient-decoding, u-shaped-models, pretraining]
---

# Mixture-of-Loops Transformer

This paper asks what a looped language model should carry with it when it goes over the same layers more than once, and answers: keep the computed keys and values as memory that later loops can read directly. Its MoLT-KV and U-MoLT variants let each new token need only one pass while keeping multi-loop quality, matching a standard model on generation speed. In large training runs this approach learned faster (about 1.7x token efficiency) and answered questions more accurately.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the problem, ideas, and findings.
2. Read the [beginner guide](beginner.md) (about 5 minutes) for a plain-language walkthrough.
3. Read the [intermediate guide](intermediate.md) (about 10 minutes) for what to build, what it costs, and where the wins were measured.
4. Read the [expert analysis](expert.md) (about 10 minutes) for claims versus evidence, weaknesses, and when to use it.
5. Open the wiki pages below for detail on any single topic.

## Read This Folder

- [summary](summary.md): short overview of the paper
- [beginner](beginner.md): plain-language explanation
- [intermediate](intermediate.md): practitioner guide with costs and results
- [expert](expert.md): critical analysis with strengths, weaknesses, and verdict
- [x_post](x_post.md): draft post for X about this source

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-mixture-of-loops-overview.md) | MoLT overview: MoLA, MoLT-R, MoLT-KV, and U-MoLT |
| [02](wiki/02-model-quality-and-inference-efficiency.md) | Quality and latency results vs OLMo3 with MoL-Hybrid decoding |
| [03](wiki/03-kv-sharing-and-efficient-decoding.md) | Prior KV-sharing work vs MoLT-KV single-traversal decoding |
| [04](wiki/04-loop-residual-and-loop-kv.md) | Loop-residual and loop-KV feedback interfaces |
| [05](wiki/05-u-molt-encoder-decoder-architecture.md) | U-MoLT encoder-decoder architecture and memory flow |
| [06](wiki/06-multi-loop-training-objective.md) | Loop forcing training loss and fixed/MoL/Hybrid decoding schedules |
| [07](wiki/07-method-feedback-mola-kernel-decoder.md) | 32-configuration component ablation results |
| [08](wiki/08-depth-sources-and-decoder-kv.md) | Depth-source and decoder-KV choices, loss weighting, scale results |
| [09](wiki/09-prefill-and-decoding-analysis.md) | Prefill vs decoding latency analysis (Table 7) |
| [10](wiki/10-eleven-domain-improvements.md) | Qwen3.5 continued-pretraining wins in all 11 domains |
| [11](wiki/11-references-part-1.md) | References [1] to [59]: looped models, KV cache, benchmarks |
| [12](wiki/12-references-part-2.md) | References [60]-[71] and 700M token-efficiency results |
| [13](wiki/13-per-domain-ce-trajectories.md) | Per-domain validation CE trajectories at 700M (Figure 7) |
| [14](wiki/14-triangular-recurrence-single-traversal.md) | Triangular recurrence proof and single-traversal decoding |
| [15](wiki/15-sparse-feedback-placement.md) | Sparse placement, cross-token recursion, loop-forcing training |
| [16](wiki/16-repeated-block-traversals.md) | Block-traversal costs: fixed-loop vs MoL/MoL-Hybrid |
| [17](wiki/17-depth-attention-cost.md) | Depth-attention FLOP cost and latency savings |

## Original Source

- Paper: [https://arxiv.org/pdf/2611.34923v1](https://arxiv.org/pdf/2611.34923v1)
- Local copy: [source/source.md](source/source.md)
