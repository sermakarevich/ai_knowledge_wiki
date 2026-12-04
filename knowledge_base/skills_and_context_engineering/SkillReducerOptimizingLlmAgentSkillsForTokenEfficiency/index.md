---
type: index
title: "SkillReducer: Optimizing LLM Agent Skills for Token Efficiency"
description: "Folder index for SkillReducer (arXiv:2603.29919v2): summary, digest, wiki pages, and source links for token-efficient agent skills."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T08:24:09Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2603.29919v2
  - id: local-copy
    resource: source/source.md
tags: [skill-compression, context-engineering, token-efficiency, llm-agents]
---

# SkillReducer: Optimizing LLM Agent Skills for Token Efficiency

SkillReducer is a build-time framework that debloats LLM agent skills to cut per-invocation context cost. This folder collects a 2-minute summary, a 10-minute digest, and eleven wiki pages covering the empirical study, the two-stage pipeline, and the evaluation. Start with the summary, then the digest, then the wiki pages in order.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the eleven-chunk argument in five moves.
3. Work through the wiki pages in order via the table below, using [questions](questions.md) for retrieval practice.
4. See [explainer](explainer.md) for the plain-language version and [critical_thinking](critical_thinking.md) for claims-vs-evidence analysis.

## Read This Folder

- [Summary](summary.md) — human TL;DR, technical TL;DR, problem, ideas, findings.
- [Digest](digest.md) — eleven verbatim chunk summaries and the five-move argument.
- [Explainer](explainer.md) — plain-language explainer of the paper.
- [Critical thinking](critical_thinking.md) — critical analysis of claims vs. evidence.
- [Questions](questions.md) — retrieval-practice questions with answers (Q1–Q11 cover each wiki page).
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-skillreducer-overview.md) | Token-efficiency problem: skills as pre-packaged instruction sets with recurring injection cost |
| [02](wiki/02-empirical-study-setup.md) | Empirical setup: 55,315-skill bloat study motivating the two-stage framework |
| [03](wiki/03-numeric-figure-fragment.md) | Fig. 1 fragment: token-length distribution caption, axes, and category labels only |
| [04](wiki/04-umap-embedding-analysis.md) | UMAP+GMM taxonomy validation and poorly calibrated descriptions |
| [05](wiki/05-missing-descriptions-symptom.md) | F1 symptom: 26.4% missing/short descriptions and verbose non-routing filler |
| [06](wiki/06-qval-trigger-mechanism.md) | Qval real-trigger validation, selective restore, and missing-description generation |
| [07](wiki/07-trigger-condition-clause.md) | Gate 2 task-based validation with promote-to-core feedback loop |
| [08](wiki/08-token-reduction-results.md) | Token reductions: 48% descriptions, 39% bodies, 26.8% end-to-end savings |
| [09](wiki/09-ablation-tables.md) | Baselines vs. SkillReducer and component ablation (classification is key) |
| [10](wiki/10-diminishing-returns-finding.md) | Diminishing returns, cross-model/OpenCode transfer, 10.7% obsolescence |
| [11](wiki/11-silhouette-score-case-study.md) | marketing-strategy-pmm case study plus cost/convergence theory |

## Original Source

- arXiv: [SkillReducer: Optimizing LLM Agent Skills for Token Efficiency](https://arxiv.org/abs/2603.29919v2)
- Local copy: [source/source.md](source/source.md)
