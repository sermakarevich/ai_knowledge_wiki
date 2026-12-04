---
type: folder-index
title: "SemEval-2025 Task 5: LLMs4Subjects - LLM-based Automated Subject"
description: "Index to summary, digest, explainer, critical analysis, questions, X post, and 9 wiki pages on LLM-based GND subject tagging of bilingual TIBKAT records."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:33:10Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2504.07199
  - id: local-copy
    resource: source/source.md
tags: [llm-evaluation, retrieval-augmented-generation, multilingual-models, subject-indexing, digital-libraries]
---

# SemEval-2025 Task 5: LLMs4Subjects - LLM-based Automated Subject

SemEval-2025 Task 5 (LLMs4Subjects) benchmarks LLM-based top-k GND subject tagging of bilingual English/German TIBKAT records. Twelve teams compared retrieval, ensemble, synthetic-data, and rerank pipelines under quantitative recall@k and librarian-judged precision. Start with the summary, then the digest, then the wiki pages for systems, leaderboards, and appendices.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, problem, ideas, findings, and future directions.
2. Read [digest.md](digest.md) (~10 min) for the per-page one-sentence condensations, key points, and five-move argument.
3. Deep-dive the wiki pages in order via the table below, then use [explainer.md](explainer.md), [critical_thinking.md](critical_thinking.md), and [questions.md](questions.md) to check understanding.

## Read This Folder

- [Summary](summary.md) — human TL;DR plus technical TL;DR, problem, ideas, findings, directions.
- [Digest](digest.md) — 9 verbatim one-sentence condensations with key points plus argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough with jargon decoder.
- [Critical thinking](critical_thinking.md) — claims vs evidence, novelty, blind spots, verdict.
- [Questions](questions.md) — 16 retrieval-practice Q&A covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source (post, long version, reply, media note).

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-task-overview-and-research-questions.md) | Task Overview and Research Framing — top-k GND tagging task, TIBKAT/GND context, ANNIF background, LLM ensembles and multilingual results |
| [02](wiki/02-background-dataset-construction.md) | Background and Dataset Construction — TIB/TIBKAT/GND background, 189,665 to 123,589 filtering, four research questions, efficient-LLM rerun |
| [03](wiki/03-annotation-task-setup-collections.md) | Annotation workflow, dataset collections, and task setup — 17 specialists, title+abstract to top-k, all-subjects vs tib-core splits, Oct 2024–Jan 2025 setup |
| [04](wiki/04-participant-systems-overview.md) | Participant Systems Overview — Table 2 ranks and methods for Annif, DNB-AI, DUTIR831, RUC Team, Jim, LA²I²F, TartuNLP and others |
| [05](wiki/05-retrieval-rerank-refine-systems.md) | Retrieval, Rerank and Refine Systems — Milvus/Faiss retrieval, cross-encoder and Burst-Attention rerank, LLM filter, shared winning strategies |
| [06](wiki/06-quantitative-leaderboard-ablations.md) | Shared Task Leaderboard Results — average recall@k ranking, Annif/RUC leads, precision@k cap, record-type and language breakdowns |
| [07](wiki/07-qualitative-evaluation-findings.md) | Qualitative Evaluation Findings — 122-record Y/I/N librarian review, DNB-AI precision win, domain patterns, GPT-4o baseline failure |
| [08](wiki/08-references-part1.md) | References Part 1 — Giglou/D'Souza through Tian entries: system papers, retrieval/embedding, ontology and indexing literature |
| [09](wiki/09-references-part2.md) | References Part 2 and Appendices A–D — Hu through Zhang tail, media types, 48-language distribution, GND synonyms, ANNIF pilot at ~0.65 F1 |

## Original Source

- arXiv: [SemEval-2025 Task 5: LLMs4Subjects - LLM-based Automated Subject](https://arxiv.org/abs/2504.07199)
- Local copy: [source/source.md](source/source.md)
