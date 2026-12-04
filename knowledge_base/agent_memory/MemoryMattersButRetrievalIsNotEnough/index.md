---
type: index
title: Memory Matters, but Retrieval Is Not Enough
description: Index for a matched study of memory systems on interdependent shopping tasks, showing memory helps partial progress but not full completion.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:41:03Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.35997
  - id: local-copy
    resource: source/source.md
tags:
  - ai-memory
  - retrieval
  - agents
  - evaluation
---

# Memory Matters, but Retrieval Is Not Enough: An Empirical Study of Memory Systems

This folder distills a matched comparison of a stateless baseline against three memory systems (Mem0, Hindsight, Acontext) on 40 interdependent shopping tasks. Start with the short summary, go deeper through the leveled explainers, then use the wiki pages for methods, results, and limits.

## How to work through this

- [Summary](summary.md) (~2 min): the one-page TL;DR with problem, ideas, findings, and limits.
- [Beginner](beginner.md) (~5 min): plain-language walkthrough of the tasks, the fixed steps, and the main result.
- [Intermediate](intermediate.md) (~10 min): problem context, design, evidence, how to apply it, and open questions.
- [Expert](expert.md) (~10 min): claims vs. evidence, what is new, weaknesses, and when to use the method.
- Wiki pages below: one topic per page, in paper order, for details and numbers.

## Read This Folder

- [Summary](summary.md)
- [Beginner](beginner.md)
- [Intermediate](intermediate.md)
- [Expert](expert.md)
- [X post](x_post.md)

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-introduction-and-contributions.md) | Introduction and contributions: matched comparison, partial-progress gains, position and LLM effects, volume vs. use |
| [02](wiki/02-background-and-related-work.md) | Background and related work: memory systems, management approaches, conversational to agentic benchmarks |
| [03](wiki/03-study-design-and-setup.md) | Study design and setup: tasks, pipeline, models, scoring, and analysis per research question |
| [04](wiki/04-task-level-performance-rq1.md) | Task-level performance (RQ1): partial-progress gains with near-floor full-task completion |
| [05](wiki/05-subtask-position-effects-rq2.md) | Subtask position effects (RQ2): gains at specific positions, retrieval growth without uniform benefit |
| [06](wiki/06-retrieval-diagnostics-and-memory-use-rq4.md) | Retrieval diagnostics and memory use (RQ4): volume vs. overlap, usage, failures, and progress links |
| [07](wiki/07-discussion-writing-and-implications.md) | Discussion: write-retrieve-apply chain, LLM dependence, and evaluation implications |
| [08](wiki/08-threats-to-validity-and-limitations.md) | Threats to validity and limitations: proxies, judge, protocol, scope, and causality |
| [09](wiki/09-references-and-replication-package.md) | References and replication package: 26 references, experiment code, and dataset |

## Original Source

- Paper: [Memory Matters, but Retrieval Is Not Enough: An Empirical Study of Memory Systems](https://arxiv.org/abs/2611.35997)
- Local copy: [source/source.md](source/source.md)
