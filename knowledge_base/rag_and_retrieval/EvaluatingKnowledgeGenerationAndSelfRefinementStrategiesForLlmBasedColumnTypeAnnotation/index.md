---
type: index
title: Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation
description: Folder index for arXiv 2503.02718 on knowledge-generated definitions, error-based self-refinement, self-correction, and fine-tuning for LLM-based column type annotation.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:40:34Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2503.02718
  - id: local-copy
    resource: source/source.md
tags: [column-type-annotation, knowledge-prompting, self-refinement, fine-tuning]
---

# Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation

This folder distills a paper that tests whether LLM-generated label definitions and error-driven self-refinement beat few-shot demonstrations and self-correction for column type annotation. Demonstration-grounded definitions gain about 2.4% F1 and error-refined definitions about 3.9%, with fine-tuned gpt-4o plus refined definitions peaking at 91.8% F1 on SOTAB V2. Cost analysis splits the win: refined-definition prompting for small workloads, fine-tuned zero-shot beyond roughly 94k columns.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings. Then read [digest](digest.md) (~10 min) for the section-by-section key points and five-move argument. Then work through the wiki pages in order for full evidence, and use [questions](questions.md) for retrieval practice.

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, ideas, findings, future directions.
- [digest](digest.md) — Verbatim key points per wiki page plus the five-move argument.
- [explainer](explainer.md) — Plain-language explainer of the paper.
- [critical_thinking](critical_thinking.md) — Claims-versus-evidence critical analysis.
- [questions](questions.md) — Retrieval-practice questions covering every wiki page.
- [x_post](x_post.md) — Draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-overview-and-contributions.md) | Overview and contributions: CTA framing, strategies compared, F1 versus cost results |
| [02](wiki/02-cta-pipeline-first-step.md) | Two-step annotate-then-review pipeline, low-data no-metadata scope, datasets and LLMs |
| [03](wiki/03-feature-engineering-from-statistics.md) | Prior CTA from feature engineering to LLM systems, prompting findings, dataset setup |
| [04](wiki/04-models-and-experimental-setup.md) | Four LLMs, markdown serialization, Micro-F1 and Hamming metrics, zero/few-shot and self-consistency baselines |
| [05](wiki/05-label-hierarchy-and-manual-mapping.md) | Manual hierarchy gains, few-shot similarity effects, Photograph versus URL errors, baseline costs |
| [06](wiki/06-definition-generation-and-refinement.md) | Initial, demonstration, and comparative definitions plus error-based refinement generation |
| [07](wiki/07-definition-examples-initial-vs-refined.md) | Figure 5 Review example and demonstration versus refined definition F1 gains |
| [08](wiki/08-sotab-v2-label-results.md) | SOTAB V2 per-label errors for gpt-4o and WikiTURL precision and Hamming effects |
| [09](wiki/09-comparative-definitions-analysis.md) | Reviewer pipeline design, when self-correction pays off, token costs, fine-tuning targets |
| [10](wiki/10-model-comparison-sotab-wikiturl.md) | Fine-tuning gains, multi-task versus definitions-as-explanations, knowledge prompting on tuned models |
| [11](wiki/11-detailed-label-results-table-12.md) | Table 12 label errors, 91.8% F1 peak, Table 13 cost crossover near 94k columns |
| [12](wiki/12-artifacts-and-related-work.md) | Code and definition artifacts in KnowledgeSelfRefinementForCTA, references 1 through 46 |
| [13](wiki/13-references-tail.md) | Closing references 47 through 54 on self-consistency, RACOON, SATO, Jellyfish, TableLlama |

## Original Source

- arXiv: [Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation](https://arxiv.org/abs/2503.02718)
- Local copy: [source](source/source.md)
