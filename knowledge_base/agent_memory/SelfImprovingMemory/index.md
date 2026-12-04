---
type: index
title: "Self-Improving Memory: Meta-Optimization and Harness Distillation for Continual Learning Agents | RAM @ Meta AI"
description: "Folder guide to the RAM @ Meta AI Self-Improving Memory pipeline: harness optimization of LOAD/OFFLOAD memory prompts and distillation of those skills into weights."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:42:00Z
sources:
  - id: original
    resource: https://facebookresearch.github.io/RAM/blogs/self_improving_memory/
  - id: local-copy
    resource: source/source.md
tags: [continual-learning, agent-memory, prompt-optimization, knowledge-distillation]
---

# Self-Improving Memory: Meta-Optimization and Harness Distillation for Continual Learning Agents | RAM @ Meta AI

This folder distills the RAM @ Meta AI article on Self-Improving Memory, where one model (Kimi-K2.6) discovers task-specific memory prompts by search and then fine-tunes those behaviors into its own weights. Optimized harnesses average 56.0 versus 44.6 for the best hand-written seeds, and distillation keeps part of the gain at 43.1 versus 37.6 under generic prompts. Use the levels below to go from the two-minute summary to the detailed evidence and critique.

## How to work through this

Start with [summary](summary.md) (~2 min) for the headline numbers, then [beginner](beginner.md) (~5 min) for LOAD/OFFLOAD, Discover-Demonstrate-Distill, and plain-language steps. Continue with [intermediate](intermediate.md) (~10 min) for the search loop, prompt-swapping loss, and per-stream results, then [expert](expert.md) (~10 min) for claims-versus-evidence, novelty, and limits. Finish with the wiki pages for chunk-level detail.

## Read This Folder

- [summary](summary.md) — two-minute TL;DR, problem, key findings.
- [beginner](beginner.md) — plain-language explainer of memory folder, LOAD/OFFLOAD, and the three steps.
- [intermediate](intermediate.md) — practitioner walkthrough: setup, search loop, results, how to apply it.
- [expert](expert.md) — critical analysis: what is new, weaknesses, applicability, verdict.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-self-improving-memory.md) | Discover-Demonstrate-Distill pipeline, generic harness, harness optimization loop, harness distillation with prompt swapping |
| [02](wiki/02-results.md) | Optimization gains (56.0 vs 44.6 vs 36.1), distillation gains (43.1 vs 37.6), search efficiency, Codebase revision trace |

## Original Source

- Original article: https://facebookresearch.github.io/RAM/blogs/self_improving_memory/
- Local copy: [source](source/source.md)
