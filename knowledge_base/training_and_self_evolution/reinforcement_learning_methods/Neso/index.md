---
type: index
title: 'Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning'
description: Folder index for the Neso paper, guiding readers from summary to expert analysis and detailed wiki notes on training, evaluation, and trajectories.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:36:00Z
sources:
- id: original
  resource: https://arxiv.org/pdf/2612.02557
- id: local-copy
  resource: source/source.md
tags:
- robotics
- reinforcement-learning
- vision-language-models
- sim-to-real
---

# Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning

Neso trains open-weight language models to control a robot arm directly from instructions, images, and robot state using only simulated practice. Its efficient recipe combines progress-guided rewards, a skill-first curriculum, and staged context tightening, then distills a compact 4B policy. Start with the summary, then go deeper as needed.

## How to work through this

Read in this order: [summary](summary.md) (~2 min) for the result, [beginner](beginner.md) (~5 min) for plain-language intuition, [intermediate](intermediate.md) (~10 min) for methods and evidence, [expert](expert.md) (~10 min) for claims grading and limits, then the wiki pages below for section-by-section detail and trajectory transcripts.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [Beginner](beginner.md) — plain-words explanation with a jargon decoder.
- [Intermediate](intermediate.md) — problem, ideas, mechanism, evidence, and how to apply it.
- [Expert](expert.md) — claims vs. evidence, novelty, blind spots, applicability, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-unlocking-robot-use-capability.md) | Paper overview, abstract results, and introduction with robot-control paradigms and the two core RL challenges. |
| [02](wiki/02-training-pipeline.md) | Training pipeline, Progress-Guided Policy Optimization, tree-structured curriculum, and Stage 1 bootstrapping. |
| [03](wiki/03-context-annealing.md) | Stages 2–5, distillation into Neso-4B, implementation setup, LIBERO results, and RoboDojo transfer. |
| [04](wiki/04-input-select-target-example.md) | Category-matching trajectory, real-world and RoboDojo transfer, geometric tool plugins, learned patterns, and efficiency analysis. |
| [05](wiki/05-rollout-cost-analysis.md) | Rollout cost, general benchmark retention, related work, limitations, and conclusion. |
| [06](wiki/06-references-authors.md) | Bibliography author-list portion, references [7]–[39] across VLA, RL, and LLM reports. |
| [07](wiki/07-references-links.md) | Link-heavy bibliography tail, appendix contributors, and agent-loop plus interaction-interface harness. |
| [08](wiki/08-cross-platform-coordinates.md) | Coordinate frames, observation and action interface, geometric plugins, training framework, and progress computation. |
| [09](wiki/09-policy-initialization.md) | Policy initialization, RL and distillation hyperparameters, LIBERO-Enhance benchmark, and evaluation settings. |
| [10](wiki/10-input-plan-example.md) | Input-and-plan trajectory excerpts: wine bottle, container, breakfast setting, toy lift, bowl stack, equation, and sorting tasks. |
| [11](wiki/11-bottle-transfer-example.md) | Bottle-to-dustbin transfer with handover plus real-world bowl stacking, orange placement, and red-pot lifting trajectories. |

## Original Source

- ArXiv paper: [Neso (PDF)](https://arxiv.org/pdf/2612.02557)
- Local copy: [source/source.md](source/source.md)
