---
type: index
title: 'Reversa: A Reverse Documentation Engineering Framework for Converting Legacy Software into Operational Specifications for AI Agents'
description: Folder index for the Reversa paper, guiding readers from a two-minute summary through beginner, intermediate, and expert notes into detailed wiki pages on the framework, evaluation, and case study.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-12-10T17:59:57Z'
sources:
- id: original
  resource: https://arxiv.org/abs/2605.18684
- id: local-copy
  resource: source/source.md
tags:
- reverse-documentation-engineering
- legacy-systems
- ai-coding-agents
- traceability
- software-migration
---
# Reversa: A Reverse Documentation Engineering Framework for Converting Legacy Software into Operational Specifications for AI Agents

Reversa proposes treating legacy context recovery as an engineered stage: a multi-agent Discovery pipeline turns implicit legacy knowledge into traceable, confidence-marked operational specifications with explicit gaps. This folder moves from a quick summary to beginner, intermediate, and expert notes, then into wiki pages covering the framework, its evaluation protocol, and an exploratory COBOL-to-Go ATM case study.

## How to work through this

- Start with [summary](summary.md) (~2 min) for the problem, ideas, and key numbers.
- Read [beginner](beginner.md) (~5 min) for a plain-words explanation of every term.
- Read [intermediate](intermediate.md) (~10 min) for the problem, ideas, pipeline, evidence, and how to apply it.
- Read [expert](expert.md) (~10 min) for claims versus evidence, novelty, weaknesses, and applicability.
- Then go deeper with the wiki pages in numeric order, from overview through references.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, findings, and future directions.
- [Beginner](beginner.md) — Plain-words explanation with a jargon decoder for every term used.
- [Intermediate](intermediate.md) — Problem, main ideas, pipeline stages, ATM evidence, and application guidance.
- [Expert](expert.md) — Claims versus evidence, genuinely new versus repackaged ideas, weaknesses, applicability, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-reversa-overview.md) | Title block, authorship, abstract, and introduction: problem statement, Reversa definition, traceability/confidence/gap mechanisms, contributions, research questions, ATM preview, and roadmap. |
| [02](wiki/02-background-related-work.md) | Background and related work: reverse engineering, repository-level LLM documentation, requirements and specification generation, software agents and multi-agent workflows, and Reversa's positioning synthesis. |
| [03](wiki/03-reversa-framework.md) | The Reversa framework: design goals, three-layer CLI architecture, portable installation with SHA-256 manifest preservation, agent teams and roles, confidence/gap/traceability model, and the Discovery-to-Migration-to-Code-Forward closed loop. |
| [04](wiki/04-evaluation-methodology.md) | Evaluation protocol and case setup: five stages, seven metrics, cost and audit package, baselines, COBOL-to-Go ATM characterization, pipeline execution, and confidence, gap, and reconstruction results. |
| [05](wiki/05-discussion-conclusion.md) | Discussion, threats to validity, and conclusion: engineering-stage framing, agent-oriented contracts, role-decomposition rationale, validity limits, contributions, next steps, and the generative-AI use statement. |
| [06](wiki/06-references.md) | Bibliography: the paper's 42 numbered references with publication details and identifiers. |

## Original Source

- ArXiv: [Reversa: A Reverse Documentation Engineering Framework for Converting Legacy Software into Operational Specifications for AI Agents](https://arxiv.org/abs/2605.18684)
- Local copy: [source/source.md](source/source.md)
