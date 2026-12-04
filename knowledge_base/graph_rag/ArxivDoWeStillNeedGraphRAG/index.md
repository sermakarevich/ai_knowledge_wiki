---
type: index
title: Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems
description: Index for the RAGSearch benchmark comparing dense RAG and GraphRAG as retrieval backends under agentic search.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T16:07:22Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2604.09666
  - id: local-copy
    resource: source/source.md
tags: [graphrag, rag, agentic-search, benchmarking, multi-hop-qa]
---

# Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems

This folder distills the RAGSearch benchmark paper, which asks whether multi-round agentic search lets cheap dense RAG match costly GraphRAG. Start with the short summary for the headline answer, use the digest for the full evidence trail, then drill into the wiki pages for per-section detail. The verdict: agents narrow the gap but explicit graphs still win on complex multi-hop reasoning.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and key findings.
2. Read [digest](digest.md) (~10 min) for the section-by-section evidence, with verbatim claims and the five-move argument.
3. Work through the wiki pages in order below for full per-chunk detail, then test yourself with [questions](questions.md).
4. Read [explainer](explainer.md) for the plain-language version and [critical thinking](critical_thinking.md) for claims-versus-evidence scrutiny.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — section-by-section distillation with verbatim claims across all 12 chunks.
- [Explainer](explainer.md) — plain-language walkthrough of the benchmark and findings.
- [Critical thinking](critical_thinking.md) — critical analysis of claims versus evidence.
- [Questions](questions.md) — retrieval-practice questions Q1–Q13 covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-do-we-still-need-graphrag-benchmarking.md) | Paper framing: RAGSearch question, setup, and headline findings |
| [02](wiki/02-ccs-concepts-who-got-the-first.md) | Front matter and background: dense RAG, GraphRAG, agentic search, prior-work gaps |
| [03](wiki/03-graphrag-for-complex-multi-hop-reasoning-besides.md) | Formalization: standard reasoning, one-shot RAG/GraphRAG, ReAct-style agentic loop |
| [04](wiki/04-direct-final-answer-after-nrg-stadium.md) | Training-free agents: Search-o1 on-demand retrieval and GraphSearch multi-agent workflows |
| [05](wiki/05-control-policy-from-domain-specific-data-enablin.md) | RL control: GRPO policy learning, six backends, datasets and research questions |
| [06](wiki/06-four-representative-agentic-search-systems-two.md) | Benchmark design and overall comparison across four agentic systems |
| [07](wiki/07-reasoning-partially-mitigating-the-absence-of.md) | RQ2–RQ5: backend strengths, robustness, RL algorithms, backbone scaling |
| [08](wiki/08-references-linguistics-volume-1-long-papers.md) | References [1]–[39]: GraphRAG, RAG, agentic-search, and dataset sources |
| [09](wiki/09-40-luyao-zhuang-shengyuan-chen-yilin.md) | Reference [40] and appendices A–C: datasets, implementation, metrics |
| [10](wiki/10-d-f-1-score-for-agentic-search.md) | Appendices D–G: F-1 scores, efficiency costs, case study, prompt templates |
| [11](wiki/11-figure-5-instruction-for-search-o1-conference.md) | Appendix prompts: Reason-in-Documents, QA, decomposition, verification, Search-R1 |
| [12](wiki/12-graph-r1-instruction-answer-the-given-question.md) | Graph-R1 system instruction: think, query, and answer control format |

## Original Source

- arXiv: [Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems](https://arxiv.org/abs/2604.09666)
- Local copy: [source](source/source.md)
