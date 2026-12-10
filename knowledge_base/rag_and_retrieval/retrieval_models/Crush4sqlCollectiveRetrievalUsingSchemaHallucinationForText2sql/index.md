---
type: index
title: 'CRUSH4SQL: Collective Retrieval Using Schema Hallucination For Text2SQL'
description: Folder index for Kothyari et al. CRUSH4SQL — LLM-hallucinated schema probes plus collective coverage and connectivity retrieval for Text-to-SQL over thousand-table schemas.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T08:26:49Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2311.01173
  - id: local-copy
    resource: source/source.md
tags: [text2sql, schema-retrieval, collective-retrieval, query-expansion]
---
# CRUSH4SQL: Collective Retrieval Using Schema Hallucination For Text2SQL

This folder distills Kothyari, Dhingra, Sarawagi, and Chakrabarti's CRUSH4SQL paper, which hallucinates a minimal query-adequate schema with an LLM and then collectively retrieves a budget-limited high-recall subset for Text-to-SQL. Start with the summary for the core idea, then use the digest and wiki pages for the hallucination prompt, the coverage-plus-connectivity objective, benchmarks, and ablations. The headline result is higher column/table recall than single-vector DPR and ColBERT at low budgets, carrying through to better RESDSQL SQL accuracy up to budget ~30.

## How to work through this

- Summary (~2 min): read [summary.md](summary.md) for the TL;DR, problem, ideas, and findings.
- Digest (~10 min): read [digest.md](digest.md) for the argument in order plus the five-move overview.
- Wiki pages: work through [01](wiki/01-crush4sql-overview.md), [02](wiki/02-motivation-and-problem-setting.md), [03](wiki/03-schema-hallucination-prompting.md), [04](wiki/04-collective-retrieval-objective.md), [05](wiki/05-experiments-and-benchmarks.md), [06](wiki/06-text2sql-generation-accuracy.md), [07](wiki/07-robustness-and-ablations.md), and [08](wiki/08-appendix-prompts-socialdb-birdunion.md) for verbatim evidence, formulas, tables, and prompt details.

## Read This Folder

- [Summary](summary.md) — human TL;DR, technical TL;DR, problem, ideas, findings, and authors.
- [Digest](digest.md) — ordered digest of all eight wiki chunks plus the argument in five moves.
- [Explainer](explainer.md) — plain-language explainer with examples, trade-offs, and jargon decoder.
- [Critical thinking](critical_thinking.md) — claims versus evidence, novelty, weaknesses, and applicability.
- [Questions](questions.md) — retrieval-practice questions Q1–Q10 covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source, with long version and reply.

## Wiki table

| Page | Covers |
| --- | --- |
| [01](wiki/01-crush4sql-overview.md) | Title, authors, affiliation, and truncated Abstract fragment (chunk 1/8, no methods or results) |
| [02](wiki/02-motivation-and-problem-setting.md) | Problem setting: why single-element DPR fails, cost/prompt/distraction limits, Cameroon example, R(x) formalization |
| [03](wiki/03-schema-hallucination-prompting.md) | Schema-hallucination prompt, in-context examples, and hallucinated schema K(x) as retrieval probes |
| [04](wiki/04-collective-retrieval-objective.md) | Collective retrieval objective: t.c indexing, candidate set C(x), entropy-weighted coverage O1 plus connectivity O2 under budget B |
| [05](wiki/05-experiments-and-benchmarks.md) | Benchmarks and recall results: SpiderUnion, BirdUnion, SocialDB versus Single DPR and ColBERT |
| [06](wiki/06-text2sql-generation-accuracy.md) | Downstream RESDSQL Exact/Execution Match versus budget, prompt-type and shot-count comparisons |
| [07](wiki/07-robustness-and-ablations.md) | Robustness (temperature, shuffling, example sets) and ablations (joint embedding, entropy, edges, coverage) |
| [08](wiki/08-appendix-prompts-socialdb-birdunion.md) | Appendix: Table 10 retrieval comparison plus Tables 11–12 few-shot prompts for SocialDB and BirdUnion |

## Original Source

- arXiv: [CRUSH4SQL: Collective Retrieval Using Schema Hallucination For Text2SQL](https://arxiv.org/abs/2311.01173)
- Local copy: [source/source.md](source/source.md)
