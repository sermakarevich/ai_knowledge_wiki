---
type: index
title: "Freehand: The Bitter Lesson Comes to Agent Harnesses"
description: "Folder index for the Freehand paper: minimal agent harness with one bash tool, editable context, and cost meter that beats heavier harnesses on frontier models."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:41:34Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2612.02442
  - id: local-copy
    resource: source/source.md
tags: [agent-harnesses, bitter-lesson, context-management, cost-efficiency]
---

# Freehand: The Bitter Lesson Comes to Agent Harnesses

This folder distills the Freehand paper, which argues frontier models do better when the harness decides less. Freehand uses a ~200-word prompt, a single bash tool, and model-edited context plus a cost meter. Across 11 frontier settings it scores higher at about half the cost.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR, then [beginner](beginner.md) (~5 min) for plain-language concepts. Move to [intermediate](intermediate.md) (~10 min) for design and results, then [expert](expert.md) (~10 min) for claims, limits, and verdict. Finish with the wiki pages below for figures, tables, and statistics.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [beginner](beginner.md) — Plain-language explainer: harness, bash tool, editable record, cost report.
- [intermediate](intermediate.md) — Practitioner guide: design, loop, evidence, how to apply, limits.
- [expert](expert.md) — Critical analysis: claims vs evidence, novelty, blind spots, verdict.
- [x_post](x_post.md) — Draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-bitter-lesson-comes-to-harnesses.md) | Bitter Lesson thesis: presets as crutch for weak models, cage for frontier models |
| [02](wiki/02-five-benchmark-score-cost-figure.md) | Score-vs-cost figure across 5 benchmarks; Freehand top-left |
| [03](wiki/03-harness-design-axes-a1-a3-audit.md) | Design axes audit: prompts, tools, memory across 7 harnesses |
| [04](wiki/04-main-results-eleven-settings.md) | Main results: best score and lowest cost in all 11 settings |
| [05](wiki/05-per-setting-score-cost-runtime-table.md) | Per-setting score, cost, runtime table with ablations |
| [06](wiki/06-scale-crossover-crutch-to-cage.md) | Capability crossover: presets help small models, hurt frontier models |
| [07](wiki/07-mechanism-trajectories-scripts-waits-prunes.md) | Mechanisms: batching scripts, grep pruning, long waits, short prompt |
| [08](wiki/08-related-work-harness-engineering.md) | Related work: priors, verifiers, auto-evolved harnesses, control claims |
| [09](wiki/09-references-and-prior-work.md) | References and nine-harness audit plus Freehand prompt spec |
| [10](wiki/10-runtime-spec-working-directory-loop.md) | Runtime spec: working directory, loop, timeouts, containers, accounting |
| [11](wiki/11-per-round-means-and-variance.md) | Per-round mean and variance: scores, costs, tokens per cell |
| [12](wiki/12-context-self-management-statistics.md) | Self-management stats: edit rates by horizon, failure attributions |
| [13](wiki/13-aggregate-significance-robustness.md) | Aggregate significance: +5.1 pp, ~49% lower cost, robustness checks |
| [14](wiki/14-per-setting-gains-confidence-intervals.md) | Per-setting gains with confidence intervals and interaction tests |
| [15](wiki/15-pairwise-comparison-confidence-intervals.md) | Pairwise CIs: ablations, Codex restore, tier reversal, lockstep rerun |
| [16](wiki/16-task-counts-and-harness-roster.md) | Task counts and harness roster across benchmarks and models |

## Original Source

- arXiv: [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/abs/2612.02442)
- Local copy: [source/source.md](source/source.md)
