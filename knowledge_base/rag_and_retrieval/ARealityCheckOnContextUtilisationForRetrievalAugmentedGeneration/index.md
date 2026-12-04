---
type: index
title: A Reality Check on Context Utilisation for Retrieval-Augmented Generation
description: Index for DRUID paper showing synthetic context-use results do not transfer to real retrieved evidence
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:39:04Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2412.17031
  - id: local-copy
    resource: source/source.md
tags: [RAG, context-utilisation, claim-verification, DRUID]
---

# A Reality Check on Context Utilisation for Retrieval-Augmented Generation

This folder distils Hagström et al.'s test of whether RAG generators really use retrieved evidence. The core result is that synthetic CounterFact/ConflictQA lessons do not transfer to real web retrieval, where half the evidence is insufficient and context-repulsion is rare. Use the paths below to go from 2-minute overview to full evidence.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR and key findings, then read [digest](digest.md) (~10 min) for the 17-chunk argument in order. Then work through the [wiki pages](wiki/01-a-reality-check-on-context-utilisation.md) in order, test yourself with [questions](questions.md), and check [critical_thinking](critical_thinking.md) for what is solid versus confounded.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, ideas, findings, future directions.
- [digest](digest.md) — 17-chunk digest with verbatim key points and five-move argument.
- [explainer](explainer.md) — plain-language explainer with jargon decoder.
- [critical_thinking](critical_thinking.md) — claims vs evidence, weaknesses, applicability, verdict.
- [questions](questions.md) — Q1–Q17 retrieval practice, one per wiki page.
- [x_post](x_post.md) — the draft post for X about this source, plus long version and reply.

## Wiki table

| Page | Covers |
| --- | --- |
| [01](wiki/01-a-reality-check-on-context-utilisation.md) | RAG motivation, DRUID overview vs CounterFact/ConflictQA |
| [02](wiki/02-synthetic-vs-real-context-gap.md) | How synthetic datasets misrepresent real retrieved context |
| [03](wiki/03-druid-relevance-stance-annotation.md) | DRUID relevance, stance annotation and characteristic detectors |
| [04](wiki/04-context-utilisation-acu-method.md) | ACU method and synthetic vs DRUID utilisation results |
| [05](wiki/05-authors-contributions.md) | Bibliography fragment, no argument text |
| [06](wiki/06-references-related-work.md) | Related work on RAG evaluation and interpretability |
| [07](wiki/07-authors-extended.md) | Bibliography fragment Marjanovic through Wang |
| [08](wiki/08-references-claim-verification.md) | Claim-verification datasets and DRUID appendix stats |
| [09](wiki/09-annotation-guidelines-labels.md) | Annotation guidelines and label mappings for DRUID/DRUID+ |
| [10](wiki/10-attention-manipulation-results.md) | Attention-head pruning transfer and appendix statistics |
| [11](wiki/11-acu-per-dataset-model-prompt.md) | ACU per dataset, model and prompt |
| [12](wiki/12-evaluation-prompts.md) | Evaluation prompts and ACU sample tables Tables 14–17 |
| [13](wiki/13-acu-sample-examples.md) | Lemon-picked ACU samples Table 18 and Figure 6 |
| [14](wiki/14-model-predictions-memory-conflict.md) | Model predictions by evidence stance Table 21 |
| [15](wiki/15-shot-setup-similarity-appendix.md) | 3-shot vs 0-shot similarity heatmap panels |
| [16](wiki/16-correlations-acu-part1.md) | Figure 7 Spearman correlations for Llama Part 1 |
| [17](wiki/17-correlations-acu-part2.md) | Figure 8 Spearman correlations for Pythia Part 2 |

## Original Source

- arXiv: [A Reality Check on Context Utilisation for Retrieval-Augmented Generation](https://arxiv.org/abs/2412.17031)
- Local copy: [source/source.md](source/source.md)
