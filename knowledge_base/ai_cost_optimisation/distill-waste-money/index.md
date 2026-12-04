---
type: index
title: How Do AI Agents Waste Your Money?
description: Folder index for the distilled paper on AI agent token waste — summary, digest, wiki pages, and analysis files.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-10T12:05:01Z
sources:
  - id: original
    resource: https://arxiv.org/html/2611.07238
  - id: local-copy
    resource: source/source.md
tags: [ai-agents, token-efficiency, llm-evaluation, cost-optimization]
---

# How Do AI Agents Waste Your Money?

This folder distills the paper "How Do AI Agents Waste Your Money?" (arXiv, 4 Nov 2026), which separates total token cost from removable token waste and measures it with a trace–identify–verify framework. Start with the summary for the big picture, use the digest for the section-by-section argument, then go deeper with the wiki pages and analysis files.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, main ideas, and key findings.
2. Read [digest](digest.md) (~10 min) for the condensed section-by-section argument with verbatim key points.
3. Work through the wiki pages in order (table below) for full detail, then check [critical thinking](critical_thinking.md) and test yourself with [questions](questions.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, findings, and future directions.
- [Digest](digest.md) — condensed per-section argument with verbatim key points and a five-move recap.
- [Explainer](explainer.md) — plain-language version for non-specialists.
- [Critical thinking](critical_thinking.md) — claims-versus-evidence analysis of the paper.
- [Questions](questions.md) — retrieval-practice questions covering every wiki page.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-introduction-cost-vs-waste.md) | Token cost vs token waste and the trace–identify–verify framework |
| [02](wiki/02-unified-tracking-and-judge.md) | Unified proxy-based tracking and LLM-as-a-Judge waste identification |
| [03](wiki/03-waste-taxonomy-four-patterns.md) | Four waste patterns: Restate, Duplicate-Fetch, Padding, and Detour |
| [04](wiki/04-validation-by-intervention.md) | Interventional validation and ~18% waste prevalence finding |
| [05](wiki/05-waste-across-models-and-tasks.md) | Waste across models and tasks, context length, and run dynamics |
| [06](wiki/06-trajectory-length-and-waste-dynamics.md) | Reasoning effort, waste divergence, and when extra reasoning pays off |
| [07](wiki/07-harness-design-and-setup.md) | Agent harness as the software layer and setup effects |
| [08](wiki/08-harness-comparison-results.md) | Harness comparison results and harness-caused waste bugs |
| [09](wiki/09-reasoning-effort-performance-tradeoff.md) | Network-disabled runs, related work, and conclusion |
| [10](wiki/10-limitations-and-related-work.md) | Limitations of the waste metric and coverage |
| [11](wiki/11-reasoning-effort-behavior-effects.md) | How reasoning effort changes trajectory shape and behavior |
| [12](wiki/12-reasoning-effort-wastefulness-and-takeaways.md) | Reasoning effort, wastefulness, and separate efficiency controls |

## Original Source

- Paper: [How Do AI Agents Waste Your Money?](https://arxiv.org/html/2611.07238)
- Local copy: [source](source/source.md)
