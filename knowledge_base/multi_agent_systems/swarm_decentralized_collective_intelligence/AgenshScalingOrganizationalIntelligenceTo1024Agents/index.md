---
type: index
title: "Agensh: Scaling Organizational Intelligence to 1,024 Agents"
description: "Orchestrator-free multi-agent organization scaling to 1,024 self-organized workers on ProgramBench software reproduction."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:34:37Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2609.26781
  - id: local-copy
    resource: source/source.md
tags:
  - multi-agent-systems
  - self-organization
  - software-reproduction
  - scaling
---

# Agensh: Scaling Organizational Intelligence to 1,024 Agents

Agensh is an orchestrator-free harness where up to 1,024 concurrent workers self-organize through a gather–claim–act–verify–merge loop over a shared Git workspace, messaging, and typed shared context. On the hardest ProgramBench rebuilds, more agents raise final test-pass rates and reach good scores earlier, with cooperation broadening from peer coordination to organization-scale role specialization. Start with the summary, then go deeper through beginner, intermediate, and expert before using the wiki pages as reference.

## How to work through this

Read in this order: [summary](summary.md) (~2 min) for the headline claim and results, then [beginner](beginner.md) (~5 min) for a plain-words walkthrough, then [intermediate](intermediate.md) (~10 min) for the mechanism and evidence, then [expert](expert.md) (~10 min) for critical appraisal and applicability. Finish with the wiki pages below for section-by-section detail, figures, the verbatim worker prompt, and runtime and experiment specifics.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, main ideas, key findings, and authors.
- [beginner](beginner.md) — Plain-words explainer with jargon decoder.
- [intermediate](intermediate.md) — Problem, mechanism, evidence, and how to apply it.
- [expert](expert.md) — Claims vs. evidence, novelty, weaknesses, applicability, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-agensh-overview-scaling-claim.md) | Paper framing and scaling claim; orchestrator bottleneck; cooperation loop and shared workspace |
| [02](wiki/02-organization-infrastructure-cooperation-loop.md) | Message interface and shared context; layered implementation; scaling setup, main results, and emergent cooperation |
| [03](wiki/03-scaling-results-emergent-cooperation.md) | Self-organized cooperation at scale; related work; conclusion and references |
| [04](wiki/04-worker-prompt-team-protocol.md) | Verbatim worker prompt: Gitea, Mattermost, board protocol, team rules, and rebuild goal |
| [05](wiki/05-runtime-implementation-experiment-details.md) | Event-driven runtime, two-path context delivery, work cycle, and experiment details |

## Original Source

- ArXiv PDF: [2609.26781](https://arxiv.org/pdf/2609.26781)
- Local copy: [source/source.md](source/source.md)
