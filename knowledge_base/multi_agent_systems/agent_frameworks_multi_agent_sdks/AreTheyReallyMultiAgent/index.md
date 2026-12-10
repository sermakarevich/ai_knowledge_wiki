---
type: index
title: Are They Really Multi-Agent? Architectures, Claims, and Containers in LangGraph Systems
description: Folder index for an empirical study of 443 deployed LangGraph systems comparing claimed, implemented, and container-deployed architectures.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:31:46Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.05071
  - id: local-copy
    resource: source/source.md
tags:
  - multi-agent-systems
  - langgraph
  - software-architecture
  - containers
  - code-execution-safety
---

# Are They Really Multi-Agent? Architectures, Claims, and Containers in LangGraph Systems

This folder distills a measurement study of 443 deployed open-source LangGraph systems. It tests whether advertised multi-agent claims match the code that runs and the containers that ship it.

The headline result: most systems are fixed workflows or single agents, claims systematically overstate agent counts, agents hide beyond the outer graph, and nearly all systems run in one container where multi-agent designs often execute model-generated code without isolation.

## How to work through this

- Start with the summary (~2 min) for the headline numbers.
- Read the beginner version (~5 min) for plain-language intuition.
- Read the intermediate version (~10 min) for methods, evidence, and how to apply the control-based reading.
- Read the expert version (~10 min) for calibration, weaknesses, and what transfers to engineering practice.
- Use the wiki pages for section-by-section detail, figures, tables, and threats.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [Beginner](beginner.md) — plain-language walkthrough with a jargon decoder.
- [Intermediate](intermediate.md) — problem, ideas, method, evidence, and application guidance.
- [Expert](expert.md) — claims versus evidence, novelty, weaknesses, applicability, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-architectures-claims-containers-overview.md) | Overview, control-based agent definition, corpus, classes, and codebook |
| [02](wiki/02-study-design-annotation-reliability.md) | Annotation reliability and RQ1: how systems are built and where agents hide |
| [03](wiki/03-claims-vs-measured-architecture.md) | RQ2 claims versus measured architecture, and RQ3 deployment and code execution |
| [04](wiki/04-validity-threats-conclusion.md) | Validity threats, conclusion, and references |

## Original Source

- ArXiv paper: [Are They Really Multi-Agent? Architectures, Claims, and Containers in LangGraph Systems](https://arxiv.org/pdf/2612.05071)
- Local copy: [source/source.md](source/source.md)
