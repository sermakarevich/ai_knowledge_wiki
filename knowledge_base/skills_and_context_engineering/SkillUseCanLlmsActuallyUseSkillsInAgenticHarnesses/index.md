---
type: index
title: "Skill-Use: Can LLMs Actually Use Skills in Agentic Harnesses?"
description: "Index for the SKILL-USE benchmark paper: 79 real skills, 177 sandboxed tasks, Trigger/Compliance/Boundary scoring, best SU 0.613 and harness-dependent rankings."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T08:31:39Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2608.04828v1
  - id: local-copy
    resource: source/source.md
tags: [skill-use, agentic-harness, benchmark, progressive-disclosure]
---

# Skill-Use: Can LLMs Actually Use Skills in Agentic Harnesses?

SKILL-USE tests whether agents recognize a relevant skill from its name plus short description, retrieve it, and follow it faithfully across 79 real skills and 177 executable tasks. The strongest of eight frontier models under two harnesses reaches only 0.613 SU, and scores plus rankings shift with the harness. Use this folder to go from the two-minute summary to the ten-minute digest to the thirteen wiki pages.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, findings, and future directions.
2. Then read [digest](digest.md) (~10 min) for the per-page one-sentence claims plus key points and the five-move argument.
3. Then work through the wiki pages in order via the table below, using [questions](questions.md) for retrieval practice, [explainer](explainer.md) for the plain-language version, and [critical_thinking](critical_thinking.md) for claims-versus-evidence checks.

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, ideas, findings, suggestions, authors.
- [digest](digest.md) — one-sentence plus key-points digest of all thirteen wiki pages with the five-move argument.
- [explainer](explainer.md) — plain-language explainer of the paper for a general reader.
- [critical_thinking](critical_thinking.md) — critical analysis of claims versus evidence and what is genuinely new.
- [questions](questions.md) — retrieval-practice questions with answers, at least one per wiki page.
- [x_post](x_post.md) — the draft post for X about this source, with long version, reply, and media note.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-skill-use-paper-header.md) | Paper header, authors, and SKILL-USE framing: 79 skills, 177 tasks, Trigger/Compliance/Boundary, best SU 0.613 |
| [02](wiki/02-extracted-figure-table.md) | Garbled figure/table extraction: no readable argument, do not cite numbers from it |
| [03](wiki/03-benchmark-numbers.md) | Garbled benchmark-numbers figure fragments: 79 entries across 9 categories, mean 4.7, no recoverable claim |
| [04](wiki/04-benchmark-numbers-continued.md) | Figure 1 caption: composition and coverage of 79 skills in nine categories and rubric-item makeup |
| [05](wiki/05-introduction-llm-agents.md) | Introduction: skills as progressive-disclosure interface, three-facet formulation, contributions |
| [06](wiki/06-domain-coverage-skill-use.md) | Domain coverage, 1,314-item rubric structure, construction pipeline, eight-model by two-harness result |
| [07](wiki/07-security-considerations.md) | Skill-type effects, injection mode, library size, and out-of-scope restraint |
| [08](wiki/08-paired-gain-results.md) | Paired gain turning positive near SU 0.5 and the paper conclusion on unsolved harness-dependent skill use |
| [09](wiki/09-github-mining-method.md) | Four-phase mining funnel from 105,586 GitHub candidates to 79 skills |
| [10](wiki/10-skill-task-rubric-release.md) | Triple release gates: executability, consistency, rubric reliability, audit, and runtime details |
| [11](wiki/11-skill-ranking-results.md) | Figure 9 per-skill preloading gains: abstract names gain on recognition, not execution |
| [12](wiki/12-over-invocation-analysis.md) | Out-of-scope disagreement tasks, over-invokers, rescoring stability, and weight sensitivity |
| [13](wiki/13-ethical-statement.md) | Ethical safeguards, reproducibility artifacts, and frozen guideline and prompt figures |

## Original Source

- arXiv: [Skill-Use: Can LLMs Actually Use Skills in Agentic Harnesses?](https://arxiv.org/abs/2608.04828v1)
- Local copy: [source](source/source.md)
