---
type: index
title: "EfficientSkill: Learning Skills for Token-Efficient Multi-Turn Agents"
description: "Folder index for the EfficientSkill paper — summary, digest, wiki pages, critical analysis, questions, and X post draft."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:39:42Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.19823
  - id: local-copy
    resource: source/source.md
tags: [ai-agents, prompt-optimization, token-efficiency, multi-turn]
---

# EfficientSkill: Learning Skills for Token-Efficient Multi-Turn Agents

EfficientSkill learns multi-turn agent skills in two phases: first repair to an accuracy anchor with no length penalty, then prune under an accuracy guard into concise instructions plus helper utilities. This folder holds a short summary, a verbatim digest, and twelve wiki pages covering motivation, method, results, and learned skill patterns.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, main ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the twelve verbatim section digests and the five-move argument.
3. Go deep in the wiki pages in order, using [questions](questions.md) for retrieval practice and [critical_thinking](critical_thinking.md) for claims-vs-evidence checks.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — twelve verbatim section digests plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough with handbook analogy and jargon decoder.
- [Critical thinking](critical_thinking.md) — claims vs evidence, novelty, weaknesses, applicability, verdict.
- [Questions](questions.md) — thirteen retrieval questions covering every wiki page plus an evaluation scenario.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-problem-and-motivation.md) | Problem and Motivation: Token-Inefficient Skill Optimizers |
| [02](wiki/02-algorithm-and-method.md) | Algorithm 1: EfficientSkill Sequential Optimization |
| [03](wiki/03-main-results.md) | Main Results: Test Pass Rate |
| [04](wiki/04-skill-size-analysis.md) | SKILL.md Size Analysis: EvoSkill Words vs EfficientSkill |
| [05](wiki/05-related-work-and-references.md) | Related Work and References (with Evaluation Setup Appendix) |
| [06](wiki/06-evaluation-environments.md) | Stateless Evaluation Environment |
| [07](wiki/07-validation-ablations.md) | Validation Ablations (N=40) |
| [08](wiki/08-alfworld-cross-model-results.md) | ALFWorld Cross-Model Results |
| [09](wiki/09-learned-skill-mandatory-rules.md) | Learned Skill: Mandatory Execution Rules |
| [10](wiki/10-learned-skill-core-patterns.md) | Learned Skill: Core Execution Patterns |
| [11](wiki/11-efficiency-analysis.md) | Efficiency |
| [12](wiki/12-learned-skill-special-patterns.md) | Learned Skill: Special Patterns and Edge Cases |

## Original Source

- arXiv: [EfficientSkill: Learning Skills for Token-Efficient Multi-Turn Agents](https://arxiv.org/abs/2611.19823)
- Local copy: [source/source.md](source/source.md)
