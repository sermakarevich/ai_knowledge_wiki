---
type: folder-index
title: Automatic Failure Attribution and Critical Step Prediction Method for Multi-Agent Systems Based on Causal Inference — Research Folder Index
description: Orientation map for the causal failure-attribution paper folder: summary, digest, wiki pages, and analysis notes.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T05:58:55Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2509.08682
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, failure-attribution, causal-inference, critical-step-prediction]
---
# Automatic Failure Attribution and Critical Step Prediction Method for Multi-Agent Systems Based on Causal Inference

This folder holds a layered write-up of the paper that traces multi-agent failures back to the responsible agent (Who) and the decisive error step (When) with causal inference. It proposes SBSLocator with Performance Causal Inversion plus Shapley scoring for agent attribution and CPIdentifier with the CDC-MAS algorithm for critical-step prediction. Start here to find the fastest path to what you need.

## How to work through this

1. Read [summary.md](summary.md) first (~2 min) for the technical overview: problem, SBSLocator/CPIdentifier ideas, benchmark findings, and limits.
2. Then read [digest.md](digest.md) (~10 min) for the verbatim per-chunk key points plus the argument in five moves.
3. Then go deep into the wiki pages: [01](wiki/01-automatic-failure-attribution-and-critical-step.md), [02](wiki/02-llm-multi-agent-failure-context.md), [03](wiki/03-sbslocator-cpidentifier-causal-graph.md), [04](wiki/04-inter-agent-patterns-and-causal-factors.md), [05](wiki/05-evaluation-loc-acc-score.md) — or use the table below to jump to one chunk.
4. Use [explainer.md](explainer.md) for the plain-language version, [critical_thinking.md](critical_thinking.md) for claims-vs-evidence scrutiny, and [questions.md](questions.md) for retrieval practice.

## Read This Folder

- [summary.md](summary.md) — technical analysis of the paper (TL;DR, problem, original ideas, findings, future directions).
- [digest.md](digest.md) — verbatim digest of all five wiki chunks plus the argument in five moves.
- [explainer.md](explainer.md) — plain-language explainer (what it is, why it matters, how the pipeline works).
- [critical_thinking.md](critical_thinking.md) — critical analysis: claims vs. evidence, gaps, and risks.
- [questions.md](questions.md) — nine retrieval-practice Q&A covering every wiki page.
- [x_post.md](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01 — Automatic Failure Attribution and Critical Step](wiki/01-automatic-failure-attribution-and-critical-step.md) | Title, author list, affiliations, and empty Abstract heading with no argumentative content |
| [02 — LLM Multi-Agent Failure Context](wiki/02-llm-multi-agent-failure-context.md) | MAS failure rates, correlation vs LLM-as-Judge limits, and Who/When trajectory formalization |
| [03 — SBSLocator CPIdentifier Step 1: Causal Graph](wiki/03-sbslocator-cpidentifier-causal-graph.md) | Figure 2 two-stage pipeline, graph construction G = (V, E), Shapley localization, and feature/CDC-MAS steps |
| [04 — Inter-Agent Patterns and Causal Factors](wiki/04-inter-agent-patterns-and-causal-factors.md) | PCI principle, Shapley bottleneck score, CMAS deconfounding, CDC-MAS stages, and experiment setup |
| [05 — Loc_acc Score — Evaluation of Performance](wiki/05-evaluation-loc-acc-score.md) | Who&When and TRAIL results, closed-loop repair gains, ablations, related work, and conclusion |

## Original Source

- Upstream paper: [Automatic Failure Attribution and Critical Step Prediction Method for Multi-Agent Systems Based on Causal Inference on arXiv](https://arxiv.org/abs/2509.08682)
- Local copy: [source/source.md](source/source.md)
