---
type: index
title: "POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation"
description: "Index for the POLARIS paper: typed plan synthesis, rubric-guided selection, and validator-gated governed execution for back-office automation."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:29:42Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2601.11816
  - id: local-copy
    resource: source/source.md
tags: [agentic-ai, typed-planning, governed-execution, back-office-automation, policy-compliance]
---

# POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation

POLARIS recasts back-office automation as typed plan synthesis plus validated execution: a Chain-of-Action planner proposes diverse type-checked DAGs, a rubric-guided selector picks one compliant plan, and validator-gated repair with compiled policy guardrails governs execution. This folder holds a summary, a verbatim digest of the wiki, five wiki pages, plus explainer, critical analysis, retrieval questions, and a draft X post.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings.
2. Then read [digest](digest.md) (~10 min) for the per-page one-sentence takeaways and key points.
3. Then go deep in the wiki pages in order (01 → 05), using [questions](questions.md) for retrieval practice and [explainer](explainer.md) if any section feels dense.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — one-sentence plus key points per wiki page, plus the argument in five moves.
- [Explainer](explainer.md) — plain-language guide to the plan–select–act loop and safety nets.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, new vs. repackaged, weaknesses, applicability, verdict.
- [Questions](questions.md) — retrieval practice with answers linked to wiki pages.
- [X post](x_post.md) — the draft post for X about this source, with long version, reply, and media note.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-polaris-typed-planning-governed-execution.md) | Title, abstract, introduction, related work, and preliminaries opening (task setting, X / τ notation) |
| [02](wiki/02-typed-agents-io-contracts.md) | Typed agent library and taxonomy, plans as typed DAGs, compliance/anomaly primitives, plan–select–act overview, normalization, CoA planner, ReasoningAgent selection, guarded execution entry |
| [03](wiki/03-guarded-execution-scheduler-repair.md) | Execution model and scheduler invariants, validator-gated repair loop, policy guardrails and risk control, anomaly detection and handling, outputs/auditability/feedback and evaluation setup |
| [04](wiki/04-normalization-evaluation-traces.md) | Figure 4 bad-quality invoice trace, models and setup, synthetic extraction/policy/anomaly results, SROIE results and benchmark implications |
| [05](wiki/05-conclusion-references.md) | Reference list and Appendix A expanded preliminaries with Table 6 agent roles, task setting, I/O contracts, DAG plans, and compliance/anomaly formulas |

## Original Source

- arXiv: [POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation](https://arxiv.org/abs/2601.11816)
- Local copy: [source/source.md](source/source.md)
