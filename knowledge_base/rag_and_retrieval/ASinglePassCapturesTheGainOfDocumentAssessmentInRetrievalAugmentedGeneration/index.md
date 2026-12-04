---
type: index
title: A Single Pass Captures the Gain of Document Assessment in Retrieval-Augmented Generation
description: Folder guide to a matched RAG study showing one 0-5 relevance pass captures the assessment gain while repeats and extra roles add cost without reliable gain.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:37:46Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.37839
  - id: local-copy
    resource: source/source.md
tags: [retrieval-augmented-generation, document-assessment, reranking, evaluation]
---

# A Single Pass Captures the Gain of Document Assessment in Retrieval-Augmented Generation

This folder distills Lee et al. (arXiv:2611.37839) on how much document checking a RAG pipeline needs. The core result: one greedy 0–5 relevance score per document captures almost all of the gain; repeats, extra roles, and answer voting cost 2–3x calls with no reliable further improvement.

## How to work through this

- summary (~2 min): start here for the TL;DR, problem, and key numbers.
- beginner (~5 min): plain-language walkthrough of the pipeline and finding.
- intermediate (~10 min): matched protocol, recipe family, budget sweeps, and entropy pilot.
- expert (~10 min): pooled effects, help/hurt counts, weaknesses, and applicability.
- wiki pages: chunk-level notes in order for methods, tables, and reproduction details.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and limitations.
- [Beginner](beginner.md) — plain-steps explanation of single-pass scoring.
- [Intermediate](intermediate.md) — protocol, recipes, evidence, and how to apply it.
- [Expert](expert.md) — claims vs. evidence, numbers, blind spots, and verdict.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-a-single-pass-captures-the-gain.md) | Title, authors, abstract; matched protocol and single-pass claim |
| [02](wiki/02-and-five-open-weight-llms-we-find.md) | Main finding across five LLMs; contributions and pilot summary |
| [03](wiki/03-3-samples-the-relevance-instruction-three.md) | Repeat sampling, RelOnce/QualityOnce, RoleScore formula, RepeatAnswer costs |
| [04](wiki/04-4-for-relevance-judgments-on-conflicts.md) | Table 1: one relevance judgment vs NF and repeated quality on CONFLICTS, RAMDocs, NQ Open |
| [05](wiki/05-recipe-calls-conflicts-ramdocs-5-3-additional.md) | Tables 2–4: extra roles, controlled distractors, single-pass rankers |
| [06](wiki/06-7-benchmark-h-nf-relscore-repeatscore.md) | Score-entropy pilot rule and held-out MuSiQue / AmbigQA results |
| [07](wiki/07-8-may-shift-the-balance-between.md) | Limits: call-based cost, rubric-tied threshold, ethics and safety caveat |
| [08](wiki/08-9-jungseob-lee-jaehyung-seo-and.md) | Bibliography fragment only; no methods or results |
| [09](wiki/09-10-a-data-and-reproduction-details.md) | Data pools, retrieval construction, models, decoding, parsing, matching |
| [10](wiki/10-12-algorithm-1-relevance-scoring-and.md) | Algorithm 1 select-top-k; calls, budgets, voting and role-score details |
| [11](wiki/11-14-three-documents-five-documents-recipe.md) | k=3 vs k=5 results, equation 6 recipe rule, order and held-out checks |
| [12](wiki/12-16-nf-relscore-repeatscore-model-n.md) | Per-model Tables 15–20: EM/F1, RAMDocs, distractors, paired effects |
| [13](wiki/13-18-comparison-help-hurt-95-interval.md) | Table 21 paired deltas, help/hurt, 95% intervals, p-values, budget and order controls |

## Original Source

- arXiv: [A Single Pass Captures the Gain of Document Assessment in Retrieval-Augmented Generation](https://arxiv.org/abs/2611.37839)
- Local copy: [source/source.md](source/source.md)
