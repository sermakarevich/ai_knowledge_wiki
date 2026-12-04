---
type: index
title: Cortex AISQL - A Production SQL Engine for Unstructured Data
description: Index for Snowflake Cortex AISQL paper notes covering native semantic SQL operators, AI-aware optimization, model cascades, and join rewriting.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-01T13:56:04Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2511.07663
  - id: local-copy
    resource: source/source.md
tags: [semantic-sql, query-optimization, llm-cascades, unstructured-data]
---
# Cortex AISQL: A Production SQL Engine for Unstructured Data

Snowflake's Cortex AISQL brings LLM-powered semantic operators natively into SQL for declarative reasoning over structured and unstructured data. The central challenge is production cost: per-row LLM calls dominate budgets while black-box selectivity breaks classic optimizer heuristics. This folder organizes the paper into a fast summary, a verbatim digest, and twelve wiki pages with evaluation numbers and critical analysis.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings. Then read [digest](digest.md) (~10 min) for twelve verbatim one-sentence claims plus key points and the five-move argument. Then work through the wiki pages in order for full detail, test yourself with [questions](questions.md), check plain-language intuition in [explainer](explainer.md), and weigh strengths and limits in [critical_thinking](critical_thinking.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — twelve verbatim one-sentence summaries plus key points for every wiki page.
- [Explainer](explainer.md) — plain-language guide with examples, cost intuition, and jargon decoder.
- [Critical thinking](critical_thinking.md) — claims vs evidence, novelty, weaknesses, applicability, verdict.
- [Questions](questions.md) — thirteen retrieval prompts with answers covering all twelve wiki pages.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-cortex-aisql-production-engine.md) Cortex AISQL: A Production SQL Engine | Production engine goal, cost problem, three techniques and production deployment |
| [02](wiki/02-introduction-and-motivation.md) Introduction and Motivation | External-pipeline friction, operator set, cost opacity, workload data guiding design |
| [03](wiki/03-aisql-operators-map-filter-join.md) AISQL Operators — The Core Operators | AI_COMPLETE map, AI_FILTER boolean filter and JOIN ON, naive O(MN) join cost |
| [04](wiki/04-classify-and-summarize-agg.md) Classify and Hierarchical Summarize Aggregation | AI_CLASSIFY finite-set projection, AI_AGG and AI_SUMMARIZE_AGG hierarchical Extract-Combine-Summarize |
| [05](wiki/05-hierarchical-aggregation-phases.md) Hierarchical Aggregation Phases and Multimodal Support | Task instruction rho, FILE type with URI and metadata, FL_IS_IMAGE multimodal queries |
| [06](wiki/06-ai-aware-query-optimization.md) AI-Aware Query Optimization | Black-box AI cost, Plan A 110,000 calls vs Plan B 330 calls, compile-time plus runtime reordering |
| [07](wiki/07-adaptive-model-cascades.md) Adaptive Model Cascades | Proxy-oracle routing, uncertainty narrowing, budget and precision-recall controls, delegation feedback |
| [08](wiki/08-semantic-join-rewrite.md) Predicate Ordering, AI-Aware Join Placement, and Adaptive Cascades | NYT 7x predicate-last, pull-up vs push-down by output-input ratio, 2.9x cascade mean |
| [09](wiki/09-evaluation-results.md) Evaluation Results: Mean Performance Comparison | Cascade 2.9x at 95.7 percent F1, proxy-only tradeoff, 30.7x join rewrite mean |
| [10](wiki/10-related-work.md) Classify Rewrite Time, Quality Trade-offs, and Related Work | O(LxR) to O(L) rewrite, CNN 4.4h to 3.8m, NASDAQ precision gain, EURLEX-BIODEX recall drops |
| [11](wiki/11-discussion-and-limitations.md) Discussion, Limitations, and Conclusions | LOTUS-ThalamusDB-SUQL comparison, cross-row optimizations, three future directions |
| [12](wiki/12-references.md) References | Bibliography entries [3]-[38] on LMs, optimization, learned systems, semantic analytics |

## Original Source

- arXiv: [Cortex AISQL: A Production SQL Engine for Unstructured Data](https://arxiv.org/abs/2511.07663)
- Local copy: [source/source.md](source/source.md)
