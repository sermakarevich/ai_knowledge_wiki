---
type: index
title: An Extreme Multi-label Text Classification (XMTC) Library Dataset: What if we took "Use of Practical AI in Digital Libraries" seriously?
description: Folder guide to the TIB-SID bilingual library XMTC dataset paper, mapping the summary, digest, explainer, and wiki pages for authority-grounded subject indexing.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:41:32Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2603.10876
  - id: local-copy
    resource: source/source.md
tags: [xmtc, digital-libraries, multilingual-indexing, authority-grounding]
---

# An Extreme Multi-label Text Classification (XMTC) Library Dataset: What if we took "Use of Practical AI in Digital Libraries" seriously?

This folder distills the TIB-SID paper releasing 136,569 bilingual English/German catalog records with a 207,001-concept GND taxonomy for authority-grounded subject indexing. It benchmarks embedding retrieval, few-shot LLM mapping, and a hybrid ANNIF system, finding trained hybrids beat pure LLM pipelines while exact low-frequency subjects remain hard. Use the map below to go from the 2-minute summary to the detailed wiki evidence.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, findings, and future directions.
2. Read [digest](digest.md) (~10 min) for the nine wiki pages compressed into verbatim key points plus the five-move argument.
3. Dive into the wiki pages in order for full evidence, then test yourself with [questions](questions.md) and check [explainer](explainer.md) and [critical_thinking](critical_thinking.md) for plain-language and critical angles.

## Read This Folder

- [summary](summary.md) — human TL;DR, technical TL;DR, problem, ideas, findings, future directions.
- [digest](digest.md) — one-paragraph-per-page digest with verbatim key-point copies.
- [explainer](explainer.md) — plain-language explainer with vocabulary, records, test, and takeaways.
- [critical_thinking](critical_thinking.md) — critical analysis and limitations.
- [questions](questions.md) — retrieval-practice questions covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source, with long version and reply.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-extreme-multilabel-text-classification-overview.md) Extreme Multi-label Text Classification (XMTC) Library Dataset: Overview | Paper framing, bilingual GND-annotated corpus plus taxonomy, enabled tasks, and co-pilot goal |
| [02](wiki/02-introduction-operational-taxonomy-dataset.md) Introduction, Operational Taxonomy, and the Dataset | TIB-SID release, GND Sachbegriff JSON taxonomy with 207,001 subjects, splits, and library evaluation framing |
| [03](wiki/03-gnd-label-code-examples.md) GND Label Code Examples and Annotation Format | Figure 1 GND JSON examples Brom-75 and Copley-Medaille with code, classification, names, and relations |
| [04](wiki/04-subject-disambiguation-approach.md) Subject Disambiguation Approach and Library Records Dataset | Structured GND records for disambiguation, TIB cleaning to 136,569 records, JSON-LD format, and expert cataloging |
| [05](wiki/05-representative-multi-domain-examples.md) Representative Multi-Domain Examples and Subject-Space Characterization (Table 2 Context) | Long-tail sparsity, split overlap and divergence, polysemy analysis, and top-20 nDCG task setup |
| [06](wiki/06-ndcg-evaluation-scores.md) nDCG Evaluation Scores Across Systems and Settings (Table 5) | Systems 2 and 3 pipelines, nDCG@5 0.6020 vs 0.4919, record-type and language splits, librarian Y/I/N spot-checks |
| [07](wiki/07-related-work-and-references.md) Related Work and References | Prior XMTC methods, embeddings and retrieval, SemEval and GermEval shared tasks, library indexing systems |
| [08](wiki/08-references-and-prior-systems.md) System 1 and System 2 Detailed Error Analysis (References Fragment Included) | 50-document FNR, analogical vs ontological fusion failure, tag carryover, MEU and MEA mapping errors |
| [09](wiki/09-system-output-examples.md) System Output Examples for Qualitative Analysis | Record-level System 2 and 3 outputs, unknown-concept mapping failures, low-frequency bins, and zero-shot limits |

## Original Source

- arXiv: [2603.10876](https://arxiv.org/abs/2603.10876)
- Local copy: [source/source.md](source/source.md)
