---
type: index
title: "Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought"
description: "Folder index for 'Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought' (arXiv 2610.30755) - summary, digest, explainer, critical thinking, questions, X post, and wiki pages."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-23T19:05:12Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2610.30755
  - id: local-copy
    resource: source/source.md
tags: [agentic-memory, retrieval-augmented-generation, long-term-conversation, evaluation]
---

# Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought

This paper tests whether long-term conversation assistants need complex agentic memory, finding that a naive RAW-RAG baseline over raw history ranks first in six of seven benchmark-model settings. This folder holds distilled research notes on the paper: start with the summary, go deeper with the digest and wiki pages, then test yourself with questions.

## How to work through this

1. Read [summary](summary.md) first (~2 min) for the problem, main ideas, key findings, and future directions.
2. Read [digest](digest.md) next (~10 min) for one-sentence takeaways and verbatim key points per wiki page, in wiki order.

## Read This Folder

- [summary](summary.md) — short overview: problem and motivation, main ideas, key findings, suggestions.
- [digest](digest.md) — per-wiki-page one-sentence takeaways and key points in wiki order, plus the argument in five moves.
- [explainer](explainer.md) — plain-language explanation of what the paper shows and why it matters.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, and verdict.
- [questions](questions.md) — retrieval practice: one question per wiki page plus an evaluation question.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-is-complex-agentic-memory-always-needed.md) | Central claim: naive RAW-RAG baseline ranks first in six of seven settings and challenges complex memory |
| [02](wiki/02-write-decision-composition-update-delete.md) | UPDATE+DELETE rarity, ADD/NONE-only control, and phase-visible cascade resolution |
| [03](wiki/03-memora-evermemos-systems.md) | MEMORA, EverMemOS, and RAW-RAG pipelines with Table 3 column maxima |
| [04](wiki/04-benchmarks-and-baselines.md) | Four benchmarks and twelve baselines plus Full-context under aligned settings |
| [05](wiki/05-execution-conditions-workloads.md) | Coverage, path preservation, and ingestion loss as the mechanism behind RAW-RAG wins |
| [06](wiki/06-findings-association.md) | Bibliography-only segment: refs 6-38 on memory, RAG, and retrieval methods |
| [07](wiki/07-references-sarthi-abdullah.md) | Refs 39-59 plus Appendix Table of Contents (Sections A-D) |
| [08](wiki/08-review-of-prior-rag-evaluations.md) | Matched-setting LoCoMo and LongMemEval-S re-evaluations under prior studies' settings |
| [09](wiki/09-table-overall-locomo.md) | Table 12 short-answer LoCoMo scores with RAW-RAG (minimal) on top |
| [10](wiki/10-table-longmemeval-llm-judge-accuracy.md) | Table 16 LongMemEval-S accuracy: RAW-RAG 89.93% leading every category |
| [11](wiki/11-table-distribution-summary.md) | Evidence-length distribution and 5,000-token cap controls (Tables 21-24) |
| [12](wiki/12-coverage-utilization-systems.md) | Coverage vs. utilization numbers with pairwise bootstrap and Holm tests |
| [13](wiki/13-system-ncrc-metrics.md) | Complete-store N/C/R/C diagnostic, cap removal, efficiency, and pipeline details |
| [14](wiki/14-context-length-policies.md) | Context-length, overflow, and 5k-intervention budgeting policies |
| [15](wiki/15-annotated-source-sessions.md) | Annotated source sessions and complete-store packing procedure |
| [16](wiki/16-statistical-inference-procedures.md) | Paired resampling, coverage/utilization tests, and Holm correction (C.6) |
| [17](wiki/17-personamem-v2-data-tasks.md) | PersonaMem-v2 data, personalization task, and shared workflow |
| [18](wiki/18-retrieval-and-readout.md) | MemMachine, Mem0, Memora, and Full-context retrieval plus scoring and latency |
| [19](wiki/19-work-locator-rag-configuration.md) | Prior RAG misconfigurations: oversized chunks, low top-k, no reranking |
| [20](wiki/20-extract-explicit-atomic-facts.md) | Atomic-fact, summary, graph-link, judge, and reader prompt templates |
| [21](wiki/21-minimal-answer-cot-variant.md) | Minimal-answer CoT variant and reader/judge prompt reproductions |
| [22](wiki/22-task-schema-target-entities.md) | MEME task schema, sufficiency rules, and complete-store readout policy |

## Original Source

- Upstream: https://arxiv.org/pdf/2610.30755
- Local copy: [source/source.md](source/source.md)
