---
type: index
title: "Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact"
description: "Folder index for the systematic study of 83 smart-contract audit skills: design taxonomy, EVMBench effectiveness, and triggering-driven behavioral impact."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T09:12:01Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2609.29454v1
  - id: local-copy
    resource: source/source.md
tags: [agent-skills, smart-contracts, security-auditing, context-engineering]
---

# Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact

This folder distills Gao et al. (2026), the first systematic study of 83 wild-collected audit skills evaluated on 40 EVMBench audits. Skills are lightweight hybrid playbooks that help only when a capable model actually triggers them — Codex/GPT-5.5 gains +22.8% Detect Score while weaker backends gain nothing. Use the summary for the takeaway, the digest for verbatim evidence, and the wiki pages for section-by-section detail.

## How to work through this

- Start with [summary](summary.md) (~2 min) for the TL;DR, findings, and takeaways.
- Then read [digest](digest.md) (~10 min) for the 12-section verbatim distillation and five-move argument.
- Then go deep into the wiki pages in order, using [questions](questions.md) for retrieval practice, [explainer](explainer.md) for plain-language background, and [critical_thinking](critical_thinking.md) for claims-vs-evidence scrutiny.

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, problem, ideas, findings, directions.
- [Digest](digest.md) — 12-section verbatim digest plus five-move argument.
- [Explainer](explainer.md) — plain-language explainer of skills, EVMBench, and triggering bottleneck.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [Questions](questions.md) — 15 retrieval-practice Q&A covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-demystifying-agent-skills-smart-contract.md) | Title block and author list only; no claims or results. |
| [02](wiki/02-introduction-background.md) | Motivation, gap, 83-skill EVMBench design, RQ1–RQ3 preview, Agent Skills Specification. |
| [03](wiki/03-audit-skills-catalog.md) | Curation from 3.38M candidates via C1–C3 filters and two-stage dedup to 83 diverse skills. |
| [04](wiki/04-skill-knowledge-representation.md) | Structural scale and 703 items into 15 forms / 5 types; lightweight instruction-centric packaging. |
| [05](wiki/05-tools-dataset-counts.md) | 88% tool-augmented, Slither dominance, heuristic/procedural/reporting knowledge, 4–6-stage workflows. |
| [06](wiki/06-skill-execution-behavior.md) | Checkpoint-driven verification/delivery, 37-category coverage skewed to reentrancy, EVMBench setup. |
| [07](wiki/07-detection-scores-models.md) | Flagship Detect Score gains (+22.8% to +3.2%), precision, award, and cost effects by configuration. |
| [08](wiki/08-token-cost-analysis.md) | DeepSeek-backend token (−6.35% to +0.91%) and runtime (−3.07% to −25.14%) cost profile. |
| [09](wiki/09-rq2-effectiveness-summary.md) | RQ2 takeaway: model capability dominates harness design; weak-backend gains turn negative. |
| [10](wiki/10-skill-triggering-table.md) | Triggering bottleneck: 40/40 Codex/GPT-5.5 vs 0–13/40 elsewhere, model-driven activation. |
| [11](wiki/11-checklist-ablation.md) | Checklist/ablation numbers and 57-audit knowledge/tool/workflow footprints plus robustness. |
| [12](wiki/12-behavioral-impact-conclusion.md) | Conclusion: lightweight yet heterogeneous, model-gated benefits, triggering bottleneck, workflow preserved. |

## Original Source

- arXiv: [Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact](https://arxiv.org/abs/2609.29454v1)
- Local copy: [source/source.md](source/source.md)
