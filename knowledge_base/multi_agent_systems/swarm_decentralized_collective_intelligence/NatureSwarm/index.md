---
type: index
title: "NatureSwarm: Nature-Inspired Coordination for Large-Scale LLM Multi-Agent Systems"
description: "Folder index for NatureSwarm, a study of when a central LLM coordinator stops scaling and local, nature-inspired decisions take over."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:59:18Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.06455
  - id: local-copy
    resource: source/source.md
tags:
  - multi-agent-systems
  - llm-coordination
  - swarm-intelligence
  - span-of-control
---

# NatureSwarm: Nature-Inspired Coordination for Large-Scale LLM Multi-Agent Systems

This folder explains how teams of language-model agents should be organised as they grow, and why a single central coordinator works for small teams but falls behind at a measurable span of control. Start with the short summary, then use the beginner, intermediate and expert levels to go deeper, finishing with the wiki pages for the detailed results, methods, prompts and supplementary evidence.

## How to work through this

Work through this folder in order: summary (~2 min) → beginner (~5 min) → intermediate (~10 min) → expert (~10 min) → wiki pages.

## Read This Folder

- [Summary](summary.md) — the shortest account: problem, main ideas, key findings and practical advice.
- [Beginner](beginner.md) — the same findings in plain language, with everyday definitions for technical terms.
- [Intermediate](intermediate.md) — the mechanisms, evidence and how to apply them, with the key numbers.
- [Expert](expert.md) — claims checked against evidence, what is genuinely new, weaknesses, and where the guidance applies.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-results.md) | Results: central coordinators lead small teams but fall behind decentralised designs as teams grow, mainly because deciding for the whole team in one reply becomes the bottleneck. |
| [02](wiki/02-figure-3-smaller-models-central-coordinators.md) | Figure 3: smaller models' central coordinators accumulate duplicate and misplaced orders as teams grow; a law fitted on 8–32 drones predicts the decline, and failures and delays favour NatureSwarm. |
| [03](wiki/03-discussion.md) | Discussion: keep a coordinator below its model-specific span with reliable links, and choose local mechanisms beyond it or when calls are slow or links fail. |
| [04](wiki/04-data-availability.md) | Data availability: supporting data, code (MIT, release 2.0.0), episode viewer and pre-registration records, and how they are made available. |
| [05](wiki/05-contents.md) | Contents: supplementary contents and opening key figures on coordinator span up to 1,024 drones and on language-model-guided whole-team search across rounds 1 to 4. |
| [06](wiki/06-supplementary-figure-3-long-horizon-fitness-methods.md) | Supplementary Figure 3 methods: long-horizon colony fitness on held-out worlds, method differences against a noninferiority margin, and predicted versus measured fitness under informed and deceptive conditions. |
| [07](wiki/07-supplementary-notes.md) | Supplementary notes: pre-registration departures, coordinator strengths in small teams and on harder missions, the wide-choice cause of decline, and the exploratory span-of-control law fitted on 8 to 32 drones. |
| [08](wiki/08-gemini-3-6-flash-results.md) | Gemini 3.6 Flash results: the misplaced-order predictor of loss per doubling, registered out-of-sample tests with mixed success, mechanisms, coordinator-switch variants, disruptions, real time and episode price. |
| [09](wiki/09-argon-coordinator-results.md) | Argon coordinator results in real time, stronger central designs and a classical auction, plus a fixed NatureSwarm setting, evolution results and PandemicEnv results on new seeds. |
| [10](wiki/10-general-alerts-earlier-design.md) | General alerts and the earlier design they replaced: budget-paced 14-day alerts carry the PandemicEnv gain, and neighbourhood designs hold up better than a board or coordinator across tasks. |
| [11](wiki/11-supplementary-figures-and-tables-results.md) | Supplementary figures and tables: each NatureSwarm module mapped to a natural-collective behaviour, the coordinator's small-team lead lost with scale and disruption, and gains from neighbour-only sharing. |
| [12](wiki/12-supplementary-figure-14-prompt-padding-centre-design.md) | Supplementary Figure 14: prompt-padding and centre designs; longer raw-report prompts hurt inexpensive-model coordinators, while a planner tool kept them from falling behind up to 128 drones. |
| [13](wiki/13-supplementary-methods.md) | Supplementary Methods: environment settings, design corrections, seed and selection rules, statistical tests, PandemicEnv parameters, parsing rules, model list and NatureEnv knockout results. |
| [14](wiki/14-example-prompts.md) | Example prompts: the exact system and user messages for agents and coordinators, with task rules, local observations, numbered options and the required answer format. |
| [15](wiki/15-team-evolution-levels-of-selection.md) | Team evolution and levels of selection: whole-team selection discards the coordinator and favours neighbour-only records in large teams, and cooperation results by level of selection. |
| [16](wiki/16-evolution-orders-text-task-atlas-pandemicenv.md) | Evolution, orders, text task, atlas and PandemicEnv: evolution dropping coordinators, cross-district orders per call, the natural-collective atlas, and NatureSwarm's PandemicEnv lead from 16 to 1,024 counties. |

## Original Source

- Original paper: [arXiv:2612.06455](https://arxiv.org/pdf/2612.06455)
- Local copy: [source/source.md](source/source.md)
