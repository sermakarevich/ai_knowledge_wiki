---
type: index
title: "AutoRL: A Multi-Agent System towards Autonomous Reinforcement Learning"
description: "Folder index for the AutoRL paper: summary, digest, wiki pages, and study aids on process-level autonomous RL supervision."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:37:19Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.17790
  - id: local-copy
    resource: source/source.md
tags: [reinforcement-learning, multi-agent-systems, recursive-self-improvement, llm-training]
---

# AutoRL: A Multi-Agent System towards Autonomous Reinforcement Learning

AutoRL is a multi-agent system that supervises an active RL training run instead of organizing research across successive experiments. An Orchestrator, four Perceptors, and three Proposers detect problems mid-run and apply HOT online updates or COLD checkpoint resumptions. This folder holds the summary, digest, twelve wiki pages, and study aids for the paper.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, main ideas, and key findings.
2. Read the [digest](digest.md) (~10 min) for the full argument in twelve chunks with key points.
3. Go deeper with the wiki pages below in order, then test yourself with [questions](questions.md).
4. See [explainer](explainer.md) for background and [critical_thinking](critical_thinking.md) for critical appraisal.

## Read This Folder

- [Summary](summary.md) — TL;DR, motivation, ideas, findings (~2 min).
- [Digest](digest.md) — twelve-chunk condensed version of the paper (~10 min).
- [Explainer](explainer.md) — background concepts behind AutoRL.
- [Critical thinking](critical_thinking.md) — strengths, limits, and open questions.
- [Questions](questions.md) — retrieval-practice questions covering every wiki page.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-overview-motivation.md) | Overview and Motivation: AutoRL towards autonomous RL and recursive self-improvement |
| [02](wiki/02-framework-task-loop.md) | Framework and task–monitoring loop: Perceptors, Proposers, Orchestrator, HOT/COLD updates |
| [03](wiki/03-roles-shared-memory.md) | Roles and shared memory: Orchestrator, Perceptors, Proposers, deliberation and records |
| [04](wiki/04-experiment-settings-results.md) | Experiment settings and main results on Qwen3-1.7B/4B across nine benchmarks |
| [05](wiki/05-recipe-repair.md) | Recipe repair: fixing a degrading grader and breaking a performance plateau |
| [06](wiki/06-long-run-failure-recovery.md) | Long-run failure recovery: 14.7-day coding-agent run through 11 crashes |
| [07](wiki/07-comparison-general-agent.md) | Comparison vs general agent: LLM backbones, online updates, and research scope limits |
| [08](wiki/08-related-work.md) | Autonomous research systems and related work behind AutoRL |
| [09](wiki/09-references.md) | References tail and appendix opening: cited works and data reproducibility |
| [10](wiki/10-appendix-configurations.md) | Appendix: initial training configurations, batches, budgets, and compute layouts |
| [11](wiki/11-appendix-deliberation-validation.md) | Appendix A.3: deliberation rounds, Borda voting, and CPU check cases |
| [12](wiki/12-appendix-proposal-stats.md) | Appendix: proposal categories, interventions, failures, and data adaptation |

## Original Source

- arXiv: [AutoRL: A Multi-Agent System towards Autonomous Reinforcement Learning](https://arxiv.org/abs/2611.17790)
- Local copy: [source/source.md](source/source.md)
