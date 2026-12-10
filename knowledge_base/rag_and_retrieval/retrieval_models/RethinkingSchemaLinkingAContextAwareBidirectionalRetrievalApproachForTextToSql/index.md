---
type: index
title: "Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval Approach for Text-to-SQL"
description: "Folder index for the BiSchemaLink paper: standalone context-aware bidirectional schema retrieval for Text-to-SQL, with BIRD/Spider recall, false-positive, accuracy, and cost evidence."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T08:35:55Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2510.14296
  - id: local-copy
    resource: source/source.md
tags: [text-to-sql, schema-linking, bidirectional-retrieval, rag]
---

# Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval Approach for Text-to-SQL

This folder distills the BiSchemaLink paper, which reframes schema linking as standalone retrieval and proposes table-first plus column-first bidirectional retrieval over an augmented question. Start here to find the 2-minute summary, the 10-minute digest, and 15 wiki chunks covering method, BIRD/Spider results, costs, prompts, and failure cases.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and key findings.
2. Read [digest](digest.md) (~10 min) for the one-sentence take plus verbatim key points of all 15 chunks.
3. Deep-dive the wiki pages in order via the table below, then test yourself with [questions](questions.md) and check [critical_thinking](critical_thinking.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, original ideas, key findings.
- [Digest](digest.md) — one-sentence plus verbatim bullet points for each of the 15 wiki chunks.
- [Explainer](explainer.md) — plain-language walkthrough of the paper.
- [Critical thinking](critical_thinking.md) — claims vs. evidence and limits.
- [Questions](questions.md) — retrieval-practice questions with answers, one per wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-rethinking-schema-linking-bidirectional.md) | Reframing schema linking as standalone retrieval; full vs. perfect schema bounds; table-first plus column-first framework with question augmentation |
| [02](wiki/02-evaluations-state-of-the-art-schema.md) | Benchmark-level claims: improved recall, reduced irrelevant context, retrieved schema near oracle without refinement |
| [03](wiki/03-paraphrasing-linguistic-variation-related-work.md) | Exact-match brittleness, related pruning/augmentation work, and the two-stage augmentation plus bidirectional method |
| [04](wiki/04-schema-merging-minimizing-inclusion.md) | Union-based schema merging for compactness; Recall/FPR and Full/Perfect/Retrieved evaluation setup on BIRD and Spider |
| [05](wiki/05-schema-linking-recall-fpr-results.md) | BIRD recall vs. FPR numbers, baseline trade-offs, and zero-shot execution-accuracy gains closing ~50% of the oracle gap |
| [06](wiki/06-comparison-with-other-models.md) | Table 3 baselines comparison without fixing or self-consistency; drop-in gains on DIN-SQL and MCS-SQL |
| [07](wiki/07-inference-cost-comparison.md) | Table 7 inference cost: 6 calls, 10.5k tokens, 2.6s vs. 300k+ tokens and ~47s costly alternative |
| [08](wiki/08-references-text-to-sql-translation.md) | Bibliography segment on text-to-SQL, schema linking, LLM, and long-context references (pages 10–11) |
| [09](wiki/09-references-pourreza-li-sun.md) | Pourreza/Li/Sun references plus Spider appendix recall, retention, and accuracy results |
| [10](wiki/10-zero-shot-execution-accuracy.md) | Table 10 hardness caption with garbled rows; Tables 11–15 on baselines, value sampling, ablations, errors, augmentation quality |
| [11](wiki/11-prompt-design-method.md) | Minimal zero-shot prompt design, token sanitization, and formal S*/T*/C* bidirectional formulation |
| [12](wiki/12-intermediate-outputs-inspection.md) | Union merging rationale for recall with compactness and inspectable modular design |
| [13](wiki/13-binary-linking-classifiers.md) | Classifier and prompting survey, Spider/BIRD roles, and three worked examples of each direction winning |
| [14](wiki/14-prompt-templates-appendix.md) | Appendix Section G prompt templates for decomposition, keyword extraction, retrieval, and SQL generation |
| [15](wiki/15-gold-schema-example.md) | Gold-schema failure cases on frpm, financial, and student_club with missed critical elements |

## Original Source

- arXiv: [Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval Approach for Text-to-SQL](https://arxiv.org/abs/2510.14296)
- Local copy: [source/source.md](source/source.md)
