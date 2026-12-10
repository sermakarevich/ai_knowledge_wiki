---
type: index
title: 'AgentModernize: Preserving Business Logic in Legacy Modernization with Multi-Agent LLMs and Behavioral Specification Graphs'
description: Folder index for the AgentModernize paper — multi-agent LLM modernization with a Behavioral Specification Graph trust boundary, evaluated on LegacyModernize-8.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-12-10T17:57:51Z'
sources:
  - id: original
    resource: https://arxiv.org/abs/2605.17535
  - id: local-copy
    resource: source/source.md
tags:
  - legacy-modernization
  - multi-agent-llms
  - behavioral-specification
  - equivalence-validation
---

# AgentModernize: Preserving Business Logic in Legacy Modernization with Multi-Agent LLMs and Behavioral Specification Graphs

AgentModernize reframes legacy modernization as behavioral preservation rather than syntax translation. Four zero-shot LLM agents (Analyzer, Specification Generator, Transformer, Validator) share pipeline state through an inspectable Behavioral Specification Graph, and equivalence is tested with oracles derived from that graph on the synthetic LegacyModernize-8 benchmark.

## How to work through this

Read in order: [summary](summary.md) (~2 min) → [beginner](beginner.md) (~5 min) → [intermediate](intermediate.md) (~10 min) → [expert](expert.md) (~10 min) → wiki pages below for section-level detail.

## Read This Folder

- [Summary](summary.md) — one-page TL;DR, problem, ideas, findings, and future directions.
- [Beginner](beginner.md) — plain-words explanation of the four helpers, the rule map, and the fidelity report.
- [Intermediate](intermediate.md) — problem, four-agent design, pipeline walkthrough, evidence, and how to apply it.
- [Expert](expert.md) — claims vs. evidence, novelty, weaknesses, applicability, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-agentmodernize-overview.md) | Paper overview: abstract, introduction, four-agent pipeline and BSG glass box, contributions, related-work context |
| [02](wiki/02-multi-agent-systems-and-related-work.md) | Greenfield gap, behavioral-equivalence grounding, framework inputs/outputs, Agents 1–4, LangGraph orchestration and shared state, RQ1–RQ2 opening |
| [03](wiki/03-evaluation-design-and-benchmark.md) | RQ3–RQ6 definitions, LegacyModernize-8 benchmark and gold-standard construction, BER/BRPS metrics, baselines, implementation details, RQ1/RQ2 results, residual failures, partial ablation |
| [04](wiki/04-results-ablation-and-model-comparison.md) | Selective feedback effects, BSG quality (RQ5) and matching protocol, qualitative analysis, model comparison (RQ6/RQ6b), discussion, threats to validity, conclusion |
| [05](wiki/05-discussion-conclusion-and-references.md) | Reference entries [4]–[26] only (no discussion or conclusion prose in this chunk) |

## Original Source

- arXiv: [AgentModernize](https://arxiv.org/abs/2605.17535)
- Local copy: [source/source.md](source/source.md)
