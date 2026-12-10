---
type: folder-index
title: "s$^3$: Simple Scaling of Swarms via Cooperative Multi-agent RL"
description: "Index for the s3 swarm paper: shared team reward lets N copies of one policy learn when to work alone and when to message, beating budget-matched solo best-of-N."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:39:41Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.08615
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-RL, emergent-coordination, LLM-swarms, best-of-N]
---

# s$^3$: Simple Scaling of Swarms via Cooperative Multi-agent RL

This folder distills the s3 paper, which trains asynchronous swarms of one shared policy with a best-outcome team reward so messaging norms emerge instead of being scripted. Start with the 2-minute summary, then the 10-minute digest, then the wiki pages for methods, results, and appendix evidence.

## How to work through this

- Summary (~2 min): read [summary.md](summary.md) for the headline claim and results.
- Digest (~10 min): read [digest.md](digest.md) for the full argument in verbatim wiki bullets.
- Wiki pages: go in order [01](wiki/01-introduction-and-claim.md) through [19](wiki/19-message-templates.md) for methods, ablations, traces, and appendix tables.

## Read This Folder

- [Summary](summary.md) — 2-minute TL;DR, problem, ideas, findings, directions.
- [Digest](digest.md) — 10-minute section-by-section digest with verbatim key points.
- [Explainer](explainer.md) — plain-language version of the argument.
- [Critical thinking](critical_thinking.md) — strengths, limits, and checks on the claims.
- [Questions](questions.md) — retrieval practice, one or more per wiki page.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-introduction-and-claim.md) | Learned self-organization claim vs static harnesses; 25x coordination gain, exploration gain |
| [02](wiki/02-background-and-setting.md) | Shared-policy team setup, async harness, group-relative RL, best-of-N baseline |
| [03](wiki/03-team-reward.md) | Best-outcome team reward with size-invariant token cost (max, not sum/average) |
| [04](wiki/04-team-relative-advantage-and-training.md) | Training/eval protocol, coordination vs search scaling laws, 93% aggregation result |
| [05](wiki/05-decentralized-exploration-results.md) | Exploration gains over best-of-N, no-communication ablation, SFT and reward controls |
| [06](wiki/06-how-organization-emerges.md) | Emergence traces: one-broadcast-each, share-before-read, sharing dilemma, branch claims |
| [07](wiki/07-references.md) | References 1–37: background, multi-agent systems, scaling, MARL |
| [08](wiki/08-discussion-limitations-and-appendix-bridge.md) | References 38–83 plus appendix contents A–M (no discussion prose) |
| [09](wiki/09-extended-methods-and-training.md) | Extended methods: models, 200 RL updates, baselines, eval freeze, score-centering |
| [10](wiki/10-appendix-methods-continued.md) | Algorithm 1, controls, design choices, why coordination hardens with N |
| [11](wiki/11-messaging-tools-and-prompts.md) | Message/read/notify tools, async delivery, idle rules, prompts |
| [12](wiki/12-exploration-environment-details.md) | Tree sizes, data splits, budget-matched setup, broadcast convergence |
| [13](wiki/13-additional-results-tables.md) | Start-vs-end, RL-gain, and team-vs-solo tables (aggregation + mazes) |
| [14](wiki/14-statistical-tests.md) | Paired t tests, Cohen dz, Bonferroni families, Table 9 outcomes |
| [15](wiki/15-training-trace-graphs.md) | Aggregation graphs: broadcast convergence, Gini, timing under team vs individual reward |
| [16](wiki/16-appendix-analysis-continued.md) | Claim/report templates, false-report cost, demos, fine-tuning, evaluation |
| [17](wiki/17-message-content-analysis.md) | Figures 15–17 captions: communication, team structures, message language |
| [18](wiki/18-quantitative-figure-breakdowns.md) | Figures 18–20: team features and first-turn reasoning linked to success |
| [19](wiki/19-message-templates.md) | Figures 21–22: exploration communication over training and success by feature |

## Original Source

- arXiv: [s$^3$: Simple Scaling of Swarms via Cooperative Multi-agent RL](https://arxiv.org/abs/2611.08615)
- Local copy: [source/source.md](source/source.md)
