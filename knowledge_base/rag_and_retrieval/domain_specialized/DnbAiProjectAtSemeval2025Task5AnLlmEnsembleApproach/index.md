---
type: index
title: "DNB-AI-Project at SemEval-2025 Task 5: An LLM-Ensemble Approach"
description: "Folder index for the DNB-AI-Project LLM-ensemble system for automated subject indexing (SemEval-2025 Task 5 LLMs4Subjects): generate-then-map pipeline, GND vocabulary extension, rank-and-combine scoring, and quantitative plus qualitative results."
generated:
  by: claude/muse-spark-1.3-contributor
  at: "2026-10-17T05:41:49Z"
sources:
  - id: original
    resource: https://arxiv.org/abs/2504.21589
  - id: local-copy
    resource: source/source.md
tags: [llm-ensemble, subject-indexing, controlled-vocabulary, semeval-2025]
---

# DNB-AI-Project at SemEval-2025 Task 5: An LLM-Ensemble Approach

This folder distills the DNB-AI-Project submission to SemEval-2025 Task 5 (LLMs4Subjects), a training-free ensemble of open-weight LLMs for automated subject indexing against the GND vocabulary. The system generates free keywords, maps them to controlled terms with BGE-M3 embeddings, and fuses ensemble votes with an LLM relevance score. It ranked 4th on automatic recall but 1st in expert qualitative judgement.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, key ideas, and findings.
2. Then read [digest](digest.md) (~10 min) for the section-by-section argument in seven moves.
3. Then go deep into the [wiki pages](wiki/01-dnb-ai-project-overview.md) one by one, using [questions](questions.md) for retrieval practice and [explainer](explainer.md) whenever the pipeline jargon gets dense.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, findings, future directions.
- [Digest](digest.md) — seven-section compressed argument plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough of the task and pipeline.
- [Critical thinking](critical_thinking.md) — strengths, limits, and open questions.
- [Questions](questions.md) — ten retrieval-practice Q&As, one per wiki page plus an evaluation question.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-dnb-ai-project-overview.md) | Paper front matter: title, authors, task setup, main strategy |
| [02](wiki/02-system-ensemble-pipeline.md) | Five-stage pipeline: few-shot generation plus embed-and-map ensemble |
| [03](wiki/03-vocabulary-adaptation-rank.md) | GND vocabulary extension and rank-stage relevance scoring |
| [04](wiki/04-quantitative-qualitative-findings.md) | Quantitative (4th on recall) and qualitative (1st overall) findings |
| [05](wiki/05-references-background.md) | References background, prompt-sampling grid, complete-stage instruction |
| [06](wiki/06-appendix-instructions-ablations.md) | Rank instruction and ablations: ensemble strategy, alpha, costs |
| [07](wiki/07-appendix-overview-table.md) | Appendix Table 9 overview fragment: caption and sample-text pointer only |

## Original Source

- arXiv: [DNB-AI-Project at SemEval-2025 Task 5: An LLM-Ensemble Approach](https://arxiv.org/abs/2504.21589)
- Local copy: [source/source.md](source/source.md)
