---
type: paper-index
title: Do We Still Need Reinforcement Learning When We Can Read the World Model?
description: Folder index for the PS-RWM paper — synthesized control programs from readable
  environment source code versus task-specific reinforcement learning.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:39:30Z
sources:
- id: original
  resource: https://arxiv.org/pdf/2611.34656
- id: local-copy
  resource: source/source.md
tags:
- reinforcement-learning
- world-models
- llm-agents
- policy-synthesis
---

# Do We Still Need Reinforcement Learning When We Can Read the World Model?

This folder distills the paper that asks whether an LLM coding agent reading environment source code can write executable control policies without task-specific RL training. The summaries build from a two-minute overview up to a critical expert review, and the wiki pages cover the method, evidence, code examples, and appendices in detail.

## How to work through this

Read in this order: [summary](summary.md) (~2 min) for the core claim and results, then [beginner](beginner.md) (~5 min) for the plain-language version, then [intermediate](intermediate.md) (~10 min) for the method and evidence, then [expert](expert.md) (~10 min) for claims-versus-evidence and limits, then the wiki pages below for topic-by-topic depth.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, ideas, key findings, and future directions.
- [beginner](beginner.md) — Plain-language explanation of the question, method, and why it matters.
- [intermediate](intermediate.md) — Problem setup, PS-RWM loop, evaluation protocol, results, and how to apply it.
- [expert](expert.md) — Critical review: claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [x_post](x_post.md) — Draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-introduction-and-research-question.md) | Research question: replacing RL training with code-reading policy synthesis |
| [02](wiki/02-related-work-world-models-and-llms.md) | Related work on learned world models and LLM planners vs. reading source code |
| [03](wiki/03-policy-synthesis-method.md) | PS-RWM method: coding-agent loop, online and offline refinement, fair budgeting |
| [04](wiki/04-overall-policy-performance.md) | Overall results: 15 of 16 online wins, D4RL and BabyAI leads, control gaps |
| [05](wiki/05-sample-and-data-efficiency.md) | Efficiency: 200x+ step savings online, strong 1%-data offline imitation |
| [06](wiki/06-policy-decision-logic-analysis.md) | Decision logic: kiting, focus fire, and momentum-opposing control |
| [07](wiki/07-synthesized-policy-code-examples.md) | Code examples: Stalker, Zealot, maze feedback rules and threshold edits |
| [08](wiki/08-case-study-bipedalwalker-policies.md) | BipedalWalker case: fall diagnosis (66.86) to sustained walking (265.07) |
| [09](wiki/09-ablation-source-code-access.md) | Ablation: what source-code access adds, incl. Kitchen and sparse rewards |
| [10](wiki/10-evaluation-setup-benchmarks-and-baselines.md) | Partial observability: explicit memory under 7x7, 5x5, and 3x3 views |
| [11](wiki/11-robustness-and-special-settings.md) | Robustness: interaction-free revision, scale-transfer limits, conclusions |
| [12](wiki/12-references-part-1.md) | References [9]–[39]: world-model and RL foundations |
| [13](wiki/13-references-part-2.md) | References [40]–[71]: LLM agents, planning, benchmarks |
| [14](wiki/14-references-part-3.md) | References [72]–[78] plus experimental setup appendix |
| [15](wiki/15-appendix-full-data-comparisons.md) | Appendix: full-data BabyAI inputs, baselines, and condition settings |
| [16](wiki/16-appendix-babyai-details.md) | Appendix: BabyAI tasks, views, and frozen-policy evaluation |
| [17](wiki/17-appendix-offline-experiments.md) | Appendix: offline token costs and policy-construction case studies |
| [18](wiki/18-appendix-selection-criterion-and-prompts.md) | Appendix: perturbation-based selection and frozen evaluation |
| [19](wiki/19-appendix-policy-code-context-snippet.md) | Appendix code: per-unit policy with enemy memory and kiting logic |
| [20](wiki/20-appendix-policy-code-smac-snippet.md) | Appendix code: SMAC target selection and corridor policy |

## Original Source

- ArXiv PDF: [Do We Still Need Reinforcement Learning When We Can Read the World Model?](https://arxiv.org/pdf/2611.34656)
- Local copy: [source/source.md](source/source.md)
