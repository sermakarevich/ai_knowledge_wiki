---
type: index
title: Test-Time Compute Scales Better with Parallel Agent Teams
description: Folder index for the distillation of arXiv 2611.09798 on parallel agent teams as test-time scaling.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:37:05Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.09798
  - id: local-copy
    resource: source/source.md
tags: [test-time-scaling, multi-agent-systems, best-of-n, llm-agents]
---

# Test-Time Compute Scales Better with Parallel Agent Teams

This folder distills the paper comparing parallel agents, one large team, and parallel small teams on verifiable long-horizon tasks. The headline result: sampling several small collaborating teams keeps improving with budget where both baselines stall. Start with the summary, then go deeper as needed.

## How to work through this

- Summary (~2 min): the one-page verdict — what was tested, what won, by how much.
- Beginner (~5 min): plain-language walkthrough of the three ways to spend compute.
- Intermediate (~10 min): problem setup, statistical intuition, results, and how to apply it.
- Expert (~10 min): claims vs evidence, what is genuinely new, weaknesses, and applicability.
- Wiki pages: focused notes — intro framing, figures, model math, ablations, task example, and appendices.

## Read This Folder

- [Summary](summary.md) — one-page TL;DR, problem, ideas, findings.
- [Beginner](beginner.md) — plain-language explainer.
- [Intermediate](intermediate.md) — full technical walkthrough.
- [Expert](expert.md) — critical analysis and applicability.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-introduction-parallel-agent-teams.md) | Intro framing: Best-of-N vs one big team vs parallel small teams |
| [02](wiki/02-scaling-curves-figures.md) | Figure 2 scaling curves: teams keep improving where agents saturate |
| [03](wiki/03-parallel-teams-vs-parallel-agents.md) | Section 3.2: parallel teams vs parallel agents at equal budget |
| [04](wiki/04-statistical-model-mean-variance.md) | Table 2 statistical model: mean plus variance gain |
| [05](wiki/05-other-ways-to-spend-compute.md) | Section 5: longer sessions vs teams, stronger-model transfer |
| [06](wiki/06-ethics-and-scope.md) | Ethics statement and ExploitBench scope |
| [07](wiki/07-references.md) | References L–Z and Appendix A expected best of normals |
| [08](wiki/08-equal-budget-analysis.md) | Equal-budget derivation: Equations 4, 9, 10 |
| [09](wiki/09-task-example-multiscale-cantilever.md) | Task example: Multiscale Cantilever structural design |
| [10](wiki/10-appendix-longer-sessions.md) | Appendix G: longer sessions vs forming a team |
| [11](wiki/11-appendix-diversity-metrics.md) | Forum register, tags, stance, and emergent leader |
| [12](wiki/12-appendix-team-log-example.md) | Example team log: coordinator leader and lane holds |
| [13](wiki/13-appendix-team-prompts.md) | Team prompts: shared forum vs orchestrator mastermind |

## Original Source

- arXiv: [Test-Time Compute Scales Better with Parallel Agent Teams](https://arxiv.org/abs/2611.09798)
- Local copy: [source/source.md](source/source.md)
