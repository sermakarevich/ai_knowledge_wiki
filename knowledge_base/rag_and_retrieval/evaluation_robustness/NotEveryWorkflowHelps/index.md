---
type: folder-index
title: "Not Every Workflow Helps: Discover, Verify, and Assemble Workflows for Agentic RAG"
description: "Index to a distilled folder on REMEDY-RAG: evidence-conditioned workflow discovery, paired verification, and certified assembly for agentic RAG."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:35:40Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.11788
  - id: local-copy
    resource: source/source.md
tags: [agentic-RAG, workflow-verification, evidence-conditioned-routing, certification]
---

# Not Every Workflow Helps: Discover, Verify, and Assemble Workflows for Agentic RAG

This folder distills a paper showing that the same RAG workflow can help or harm depending on post-retrieval evidence, and proposes REMEDY-RAG to fix reuse. REMEDY-RAG discovers candidate workflows from past traces, verifies paired gain per evidence region with simultaneous lower bounds, and assembles only certified assignments into a frozen map. Start with the summary, then go deeper as needed.

## How to work through this

Read [summary](summary.md) (~2 min) for the TL;DR and key results, then [beginner](beginner.md) (~5 min) for plain-words concepts, then [intermediate](intermediate.md) (~10 min) for the method and evidence, then [expert](expert.md) (~10 min) for claims-versus-evidence and limits, then the wiki pages for per-topic detail.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [Beginner](beginner.md) — Plain-words explanation of evidence states and Discover, Verify, Assemble.
- [Intermediate](intermediate.md) — Engineer-level problem, method, evidence, and application guidance.
- [Expert](expert.md) — Critical analysis: claims vs. evidence, novelty, weaknesses, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview-remedy-rag.md) | Overview of REMEDY-RAG: Discover, Verify, and Assemble |
| [02](wiki/02-trajectory-utility-paired-gain.md) | Trajectory utility and paired gain definition |
| [03](wiki/03-assemble-verified-workflow-map.md) | Assemble stage: certified map storage and freezing |
| [04](wiki/04-map-refit-recertification-ablation.md) | Map refit, recertification, and executor post-training |
| [05](wiki/05-references.md) | References and evidence-state extraction appendix |
| [06](wiki/06-evidence-state-computation.md) | Evidence-state computation, registry, and prompts |
| [07](wiki/07-temporal-fit-retrieval-policy.md) | Temporal fit, confirmation path, and experimental setup |
| [08](wiki/08-executor-prompt-decoding-controls.md) | Executor prompt, decoding, and controlled-run budgets |
| [09](wiki/09-uniform-workflow-assignment-evaluation.md) | Uniform workflow assignment evaluation and certification |
| [10](wiki/10-control-plus-workflows-protocol.md) | Control-plus-workflows protocol and repeatability |
| [11](wiki/11-state-recomputation-loop-diagnostics.md) | State recomputation, loops, and success-vs-gain diagnostics |
| [12](wiki/12-candidate-pool-tree-depth.md) | Candidate pool size, tree depth, and cost-weight ablations |
| [13](wiki/13-frequency-matched-counterfactual-analysis.md) | Frequency-matched counterfactual for workflow structure |
| [14](wiki/14-operational-reliability-execution-protocol.md) | Operational reliability criteria and execution protocol |
| [15](wiki/15-bootstrap-significance-analysis.md) | Bootstrap significance, admission, and cross-map sensitivity |
| [16](wiki/16-strategy-assignments-retrieve-rewrite.md) | Strategy assignments, RL execution, and cross-model transfer |
| [17](wiki/17-admission-criteria-experiment.md) | Admission criteria: primary vs latency vs Pareto-safe utility |
| [18](wiki/18-formal-selection-maximizers-theory.md) | Formal selection, maximizers, margins, and count ledgers |
| [19](wiki/19-limitations-english-text.md) | Limitations: English text-based evaluation scope |

## Original Source

- arXiv PDF: [2612.11788](https://arxiv.org/pdf/2612.11788)
- Local copy: [source/source.md](source/source.md)
