> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# s3: Introduction and Claim — Learned Self-Organization vs Static Harnesses
**In one sentence:** s3 is the first multi-agent RL method where agents learn for themselves how long to work alone and when to share or read teammates' messages, with no predefined roles, so that organization emerges from a shared team reward.
## Key points
- s3 agents decide for themselves how long to work alone and when to share findings or read teammates' messages, with no predefined organization or roles.
- Agents are trained with a shared team reward, and their organization emerges from training rather than being designed in advance.
- s3 agents learn to take different approaches, read each other's work, exhibit emergent complementary roles, and generalize to bigger teams.
- With matched training and inference budgets, s3 swarms evaluated with twice as many agents as in training solve over 25× more coordination problems than the strongest baseline.
- In exploration, communicating agents reduce repeated work by nearly 50% and outperform best-of-N by up to 9.4 percentage points.
- Prior static harnesses (controller assigning tasks, leader directing a shared forum) are described as arbitrary, fixed guesses that duplicate work, flood updates, and fail to reconcile disagreeing subagents.
- The paper studies two regimes: coordination where agents must combine private information, and parallel exploration where sharing discoveries makes search more efficient.
---
## Abstract claims
**Covers:** title block, authorship, abstract (arXiv:2611.08615v1 [cs.MA] 5 Nov 2026)

> "Groups can achieve more than individuals in the same amount of time, but only if their members coordinate: they must decide who works on what and what to share."

> "We ask whether agents can instead learn to organize themselves. We introduce s3, the first multi-agent reinforcement learning method in which agents decide for themselves how long to work alone and when to share findings or read teammates' messages, with no predefined organization or roles."

> "Our s3 agents learn to take different approaches, read each other's work, exhibit emergent roles that complement each other in the swarm, and generalize to bigger teams."

| Setting | Headline result (matched training and inference budgets) |
|---|---|
| Coordination (2× agents at eval vs training) | Solve over 25× more coordination problems than the strongest baseline |
| Parallel exploration | Communicating agents reduce repeated work by nearly 50% and outperform best-of-N by up to 9.4 percentage points |

Authors: Kunal Jha, Gonçalo Faria, Shuyue Stella Li, Scott Geng, Faeze Brahman, Noah A. Smith, Yulia Tsvetkov, Max Kleiman-Weiner & Natasha Jaques (University of Washington; Allen Institute for Artificial Intelligence).

## Figure 1: static harness vs s3
**Covers:** Figure 1 caption

> "Left: prior multi-agent systems organize agents with static harnesses designed in advance, such as a controller that assigns tasks or a leader that directs a shared forum. Right: s3 is the first multi-agent reinforcement learning method in which agents decide for themselves how long to work alone and when to share findings or read teammates' messages, with no predefined organization or roles. Agents are trained with a shared team reward, and their organization emerges from training."

## Introduction opening
**Covers:** Section 1 opening paragraphs (partial)

> "Intelligence has always been a collective achievement: human brains are thought to have evolved for life in groups, and human knowledge has grown by being shared and built upon across generations."

- The chunk notes recent scaling by running many language models at once, citing tens of thousands of agents deployed on a Navier–Stokes theorem example and swarms splitting tasks across parallel subagents to cut latency.
- It positions hand-designed organizations — central orchestrator decomposing/merging, round-based debate, fixed roles — as fixed guesses that often break down by duplicating work, flooding updates, and failing to reconcile disagreement.
- It contrasts this with adaptive human organization, where division of labor, specialization, and sharing depend on the task.
