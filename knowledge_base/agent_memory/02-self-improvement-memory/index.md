---
type: folder-index
title: Self-Improvement Memory Enables Continual Recursive Self-Improvement
description: Folder index for the Self-Improvement Memory (SIM) continual recursive self-improvement paper — summary, digest, explainer, analysis, questions, and wiki pages.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:38:18Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.18856
  - id: local-copy
    resource: source/source.md
tags:
  - recursive-self-improvement
  - agent-harness
  - memory
  - continual-learning
---

# Self-Improvement Memory Enables Continual Recursive Self-Improvement

This folder distills the paper on Continual Recursive Self-Improvement (CRSI) and Self-Improvement Memory (SIM): a problem-indexed logbook of harness edits that travels with the evolved harness across benchmarks and policy models. Start with the summary for the headline claim (+2.36 points over harness-only continuation), then use the digest and wiki pages for the method, experiments, and case traces.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, problem, ideas, and key findings.
2. Read [digest.md](digest.md) (~10 min) for the section-by-section argument in five moves, with one-sentence takeaways and key points per chunk.
3. Go deep with the wiki pages in order, then test yourself with [questions.md](questions.md) and check the verdict in [critical_thinking.md](critical_thinking.md).

## Read This Folder

- [summary.md](summary.md) — human-readable and technical TL;DR plus findings.
- [digest.md](digest.md) — full section-by-section digest with links into each wiki page.
- [explainer.md](explainer.md) — plain-language explainer with jargon decoder.
- [critical_thinking.md](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, and trial verdict.
- [questions.md](questions.md) — 20 retrieval-practice questions covering every wiki page.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-paper-header-and-crsi-claim.md) | Paper header and CRSI claim, SIM proposal, +2.36 headline result |
| [02](wiki/02-adapting-to-new-models-and-data.md) | Adapting to new models and data, transfer failures, Figures 3–4 |
| [03](wiki/03-sim-method-and-agentic-loop.md) | SIM method, proposer–selector loop, four transfer conditions |
| [04](wiki/04-experiment-setup-and-cross-dataset-results.md) | Experiment setup and cross-dataset results, six transitions |
| [05](wiki/05-cross-model-generations-and-shared-harness.md) | Cross-model generations, shared harness, ten-pair coding study |
| [06](wiki/06-paired-runs-and-reuse-revision-cases.md) | Paired runs, limitations, ethics safeguards |
| [07](wiki/07-references-and-related-work.md) | References and related work bibliography |
| [08](wiki/08-discussion-and-conclusion.md) | Extended related work, appendix guide, transfer and memory |
| [09](wiki/09-appendix-experimental-settings.md) | Benchmarks, splits, and scoring protocols |
| [10](wiki/10-appendix-evaluation-aggregation.md) | Evaluation aggregation, budget, and reporting rules |
| [11](wiki/11-appendix-shared-harness-across-models.md) | Shared harness schemes and SIM implementation details |
| [12](wiki/12-appendix-ablation-conditions.md) | Ablation conditions, Tables 5–7, Figure 8, harness-agent comparison |
| [13](wiki/13-appendix-memory-update-rules.md) | Same-benchmark harness repairs, completion-control adaptation start |
| [14](wiki/14-appendix-workspace-engineering-details.md) | Inherited P5 execution gate vs P8 feasible-but-suboptimal completion |
| [15](wiki/15-appendix-memory-preservation.md) | Memory preservation, SIM vs no-SIM gate edits, P3 evidence |
| [16](wiki/16-appendix-sim-record-schema.md) | SIM record schema, entry P3 source and target attempts |
| [17](wiki/17-appendix-tool-credits.md) | Engineering design transfer and four roles of SIM |

## Original Source

- arXiv: [Self-Improvement Memory Enables Continual Recursive Self-Improvement](https://arxiv.org/abs/2611.18856)
- Local copy: [source/source.md](source/source.md)
