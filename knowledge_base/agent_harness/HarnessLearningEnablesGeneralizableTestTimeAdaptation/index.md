---
type: index
title: Harness Learning Enables Generalizable Test-Time Adaptation
description: Index to summary, digest, wiki pages, and source for the harness-learning paper on generalizable test-time adaptation.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-12T04:09:01Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2609.35738
  - id: local-copy
    resource: source/source.md
tags: [test-time-adaptation, meta-learning, reinforcement-learning, llm-agents]
---

# Harness Learning Enables Generalizable Test-Time Adaptation

This folder distills the paper on harness learning: training a proposer to revise a solver's executable harness from execution feedback so adaptation transfers to unseen tasks. Start with the summary for the headline result, then use the digest and wiki pages for methods, configs, and per-family evidence.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings.
2. Read [digest.md](digest.md) (~10 min) for the 14-section condensed argument with verbatim key points.
3. Dive into the wiki pages below for full per-chunk detail, then test yourself with [questions.md](questions.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [Digest](digest.md) — 14-section condensed map with verbatim key points.
- [Explainer](explainer.md) — plain-language walkthrough of the paper.
- [Critical thinking](critical_thinking.md) — critical analysis of claims and limits.
- [Questions](questions.md) — retrieval practice with one question per wiki page.

## Wiki table

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-harness-learning-overview.md) | Harness learning framing, meta-learning loop, and transfer results |
| [02](wiki/02-rl-with-verifiable-rewards.md) | RL objective Eq. 1 and GRPO surrogate Eq. 2 |
| [03](wiki/03-experimental-setup.md) | Reasoning Gym and QA settings, models, splits, and protocols |
| [04](wiki/04-harness-interfaces.md) | Learned QA revisions, reliability gains, and conclusion |
| [05](wiki/05-references-part-1.md) | Bibliography part 1: Andrychowicz to Yue |
| [06](wiki/06-references-part-2.md) | Bibliography part 2 and extended related work |
| [07](wiki/07-continual-learning-agents.md) | Continual-learning context and Appendix B protocol |
| [08](wiki/08-task-score-term-eq-6.md) | Eq. 6 task-score plus validity reward and RL settings |
| [09](wiki/09-single-step-family-exposure.md) | Single-step family table, validity counts, and five-round results |
| [10](wiki/10-revision-rounds-held-out.md) | Revision rounds and held-out performance Figure 10 |
| [11](wiki/11-baseline-comparison.md) | Base vs SFT vs RL baselines and extra training variants |
| [12](wiki/12-revision-analysis.md) | Structural vs functional revision audit and failure modes |
| [13](wiki/13-harness-configs.md) | QA configs, contexts, and single-step evaluation |
| [14](wiki/14-execution-feedback-reasoning-gym.md) | Execution feedback format for Reasoning Gym |

## Original Source

- ArXiv PDF: [2609.35738](https://arxiv.org/pdf/2609.35738)
- Local copy: [source.md](source/source.md)
