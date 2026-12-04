---
type: index
title: "Question-Based Retrieval using Atomic Units for Enterprise RAG"
description: "Index for Raina & Gales (2024): zero-shot atomic decomposition and synthetic atomic-question retrieval for enterprise RAG."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T08:31:26Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2405.12363
  - id: local-copy
    resource: source/source.md
tags: [enterprise-rag, dense-retrieval, atomic-units, question-generation]
---

# Question-Based Retrieval using Atomic Units for Enterprise RAG

This folder distills Raina & Gales (arXiv:2405.12363) on fixing enterprise RAG at the retrieval step. The paper replaces chunk indexing with atomic facts plus synthetic atomic questions matched in question space. Unstructured-atom question retrieval wins on SQuAD and fictional BiPaR, and most questions can be pruned without recall loss.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the verbatim per-chunk argument in five moves.
3. Go deep in the wiki pages in order (01 → 08), then test yourself with [questions](questions.md) and check [critical_thinking](critical_thinking.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, ideas, findings, future directions.
- [Digest](digest.md) — per-chunk verbatim digest plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough of atoms and atomic questions.
- [Critical thinking](critical_thinking.md) — strengths, limits, and open questions.
- [Questions](questions.md) — retrieval-practice questions with answers per wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-overview-enterprise-rag-retrieval.md) | Paper title, authorship, and abstract claim on enterprise RAG hallucination |
| [02](wiki/02-standard-gar-and-atomic-retrieval.md) | Enterprise RAG bottleneck, dense retrieval, GAR/HyDE, atomic and question retrieval proposal |
| [03](wiki/03-atomic-questions-formulation.md) | Cosine-distance formulation, HyDE baseline, atom and atomic-question retrieval equations, dataset sizes |
| [04](wiki/04-datasets-and-experimental-setup.md) | SQuAD restructuring, all-mpnet-base-v2 / e5-base-v2, ChatGPT 3.5 Turbo stack, R@1/R@2/R@5, SQuAD atom gains |
| [05](wiki/05-results-recall-gains.md) | e5 SQuAD results, BiPaR gains vs HyDE failure on fiction, 15x-per-atom storage blowup |
| [06](wiki/06-efficiency-conclusions-limitations.md) | Question redundancy pruning, zero-shot storage-side fix, closed-query and small-scale limits |
| [07](wiki/07-references.md) | References tail, ClapNQ baselines, RAG diagram note, HyDE diagnosis, Flan-T5 and unanswerability analyses |
| [08](wiki/08-appendix-evaluation-details.md) | F1 86.5 extraction scores, Figure 5 answerability collapse under diversity pruning, dataset licenses |

## Original Source

- arXiv: [Question-Based Retrieval using Atomic Units for Enterprise RAG](https://arxiv.org/abs/2405.12363)
- Local copy: [source/source.md](source/source.md)
