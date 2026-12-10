---
type: index
title: 'Precise Zero-Shot Dense Retrieval without Relevance Labels'
description: Index for HyDE zero-shot dense retrieval showing generate-then-ground search beats Contriever and rivals fine-tuned models without relevance labels
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-10-17T08:29:23Z'
sources:
  - id: original
    resource: https://arxiv.org/abs/2212.10496
  - id: local-copy
    resource: source/source.md
tags: [zero-shot-retrieval, dense-retrieval, Hyde, rag]
---

# Precise Zero-Shot Dense Retrieval without Relevance Labels

This folder distils Gao et al.'s HyDE, a fully zero-shot dense retrieval method that generates a hypothetical document with an instruction-following LM and grounds it with an unsupervised Contriever encoder. It substantially outperforms Contriever and BM25 and rivals supervised fine-tuned retrievers across web search, BEIR low-resource tasks, and multilingual Mr.TyDi. Use the paths below to go from 2-minute overview to full evidence.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the 5-chunk verbatim digest and the five-move argument.
3. Deep-dive the wiki pages in order via the table below, then check [explainer](explainer.md), [critical_thinking](critical_thinking.md), and test yourself with [questions](questions.md).

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, ideas, findings, future directions.
- [digest](digest.md) — 5-chunk digest with verbatim key points and argument in five moves.
- [explainer](explainer.md) — Plain-language walkthrough of imagine-then-ground retrieval with jargon decoder.
- [critical_thinking](critical_thinking.md) — Claims vs evidence, novelty, weaknesses, applicability, verdict.
- [questions](questions.md) — Q1–Q10 retrieval practice covering every wiki page.
- [x_post](x_post.md) — The draft post for X about this source, plus long version and reply.

## Wiki table

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview-and-hyde-introduction.md) | HyDE overview: generate-then-ground mechanism, Figure 1 examples, self-supervised building blocks |
| [02](wiki/02-instruction-following-and-zero-shot-background.md) | Instruction-following and zero-shot background: unsupervised framing, transfer vs BEIR, generative retrieval contrast |
| [03](wiki/03-hyde-methodology-and-query-encoding.md) | HyDE methodology and results: inner-product grounding, InstructGPT plus Contriever setup, DL19/20, BEIR, Mr.TyDi tables |
| [04](wiki/04-experiments-and-analysis-on-dl19-20.md) | Experiments on DL19/20: generative-model ablations, fine-tuned-encoder interaction, conclusions and rollout |
| [05](wiki/05-references-and-authorship.md) | References and appendix: Zhang et al. 2021 entry and Appendix A.1 verbatim prompts for eight tasks |

## Original Source

- arXiv: [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496)
- Local copy: [source/source.md](source/source.md)
