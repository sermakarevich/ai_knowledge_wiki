---
type: index
title: Training Reasoning Models in Simulation to Natively Use Real Robots
description: Folder index for Training Reasoning Models in Simulation to Natively Use Real Robots: summary, beginner, intermediate, expert, X post draft, and wiki pages on RURL, PEAR, and sim-to-real transfer.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:39:47Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2611.18562v1
  - id: local-copy
    resource: source/source.md
tags: [robotics, reinforcement-learning, sim-to-real, vision-language-models]
---

# Training Reasoning Models in Simulation to Natively Use Real Robots

This folder distills the paper that trains Qwen3.8-27B entirely in simulation with robot-use reinforcement learning so it can natively operate real robots. Training lifts LIBERO success from 1.6% to 74.4% and transfers zero-shot to a real dual-arm robot at 18 of 30 trials, while preserving general reasoning skills. Start with the summary, then go deeper through beginner, intermediate, expert, and the wiki pages.

## How to work through this

1. Read [summary](summary.md) first (~2 min) for the TL;DR, problem, main ideas, key findings, and future directions.
2. Read [beginner](beginner.md) next (~5 min) for the plain-language version: what the program sees and does, and where it could be used.
3. Read [intermediate](intermediate.md) next (~10 min) for the protocol, RURL, PEAR engine, curriculum, evidence, and how to apply it.
4. Read [expert](expert.md) next (~10 min) for claims vs. evidence, novelty, weaknesses, applicability, and verdict.
5. Dive into the [wiki pages](#wiki) as needed for section-by-section detail, then check the [X post draft](x_post.md).

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, suggestions and future directions.
- [beginner](beginner.md) — plain-language explainer: what it is, why it matters, how it works in steps, where it could be used, key terms.
- [intermediate](intermediate.md) — problem, main ideas, how it works, evidence and results, how to apply it, limitations.
- [expert](expert.md) — claims vs. evidence, genuinely new vs. repackaged, weaknesses and blind spots, applicability, what this changes, verdict.
- [x_post](x_post.md) — the draft post for X about this source, with long version and reply notes.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview-and-introduction.md) | Overview and introduction: robot-use agent loop of observe, reason, and act from simulation to the real robot |
| [02](wiki/02-abstract-and-main-findings.md) | Abstract and main findings: sim-only RURL from 1.6% to 74.4% on LIBERO and 0% to 60% on a real dual-arm robot |
| [03](wiki/03-robot-use-protocol-and-interaction-round.md) | Robot-use protocol and interaction round: camera plus arm-state input, chain of thought, next end-effector pose via IK |
| [04](wiki/04-related-work-computer-use-and-rl.md) | Related work: computer-use RL recipe of DigiRL, WebRL, UI-TARS-2, and verifiable rewards applied to robot use |
| [05](wiki/05-pear-infrastructure-and-rl-objective.md) | PEAR infrastructure and RL objective: binary simulator reward, GRPO advantages, async rollouts, prefix caching |
| [06](wiki/06-training-curriculum-and-evaluation-setup.md) | Training curriculum and evaluation setup: LIBERO to RoboDojo to real YAM, checkpoints, benchmarks, and baselines |
| [07](wiki/07-libero-results-and-zero-shot-transfer.md) | LIBERO results and zero-shot transfer: robustness over imitation under task and position shifts, cross-simulator transfer |
| [08](wiki/08-robolab-leaderboard-comparison.md) | RoboLab leaderboard comparison: LIBERO-only score and RoboDojo RL gains on pickup and align blocks |
| [09](wiki/09-general-capabilities-retention.md) | General capabilities retention: minus 0.15 points over nine benchmarks, reasoning length vs. success, decoding speed |
| [10](wiki/10-limitations-and-discussion.md) | Limitations and discussion: slow long reasoning, prompt dependence, single-pose outputs, narrow scale |
| [11](wiki/11-references-first-half.md) | References first half (A–K): bibliography entries from SAM 3 through PagedAttention |
| [12](wiki/12-references-second-half.md) | References second half (L–Q): bibliography entries on benchmarks, post-training, and inference infrastructure |
| [13](wiki/13-references-third-part.md) | References third part (Q–Z) and Appendix A lead-in: UI-TARS, Qwen3.8-27B, RoboDojo leaderboard, training steps |
| [14](wiki/14-appendix-hyperparameters-and-setup.md) | Appendix hyperparameters and setup: GRPO plus score centering, 128 groups of 8, xhigh effort, 50k GPU-hours |
| [15](wiki/15-appendix-robolab-breakdown.md) | Appendix RoboLab-120 breakdown: success and Score split by simple, moderate, and complex task difficulty |
| [16](wiki/16-appendix-results-tables.md) | Appendix results tables and prompts: per-trial base vs. LIBERO-only vs. full results and exact system prompts |

## Original Source

- Upstream: https://arxiv.org/pdf/2611.18562v1
- Local copy: [source/source.md](source/source.md)
