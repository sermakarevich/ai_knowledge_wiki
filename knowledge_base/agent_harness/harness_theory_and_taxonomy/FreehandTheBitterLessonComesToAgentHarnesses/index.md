---
type: index
title: "Freehand: The Bitter Lesson Comes to Agent Harnesses"
description: "Folder index for the Freehand paper: minimalist agent harness with self-timed bash, editable memory, and cost meter, tested across five domains and three frontier model families."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:39:15Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.02442
  - id: local-copy
    resource: source/source.md
tags: [agent-harnesses, bitter-lesson, LLM-agents, cost-efficiency]
---

# Freehand: The Bitter Lesson Comes to Agent Harnesses

This folder distills the Freehand paper, which tests a minimalist agent harness that returns strategy, execution timing, and memory decisions to frontier models. Across 11 model-benchmark settings it reports the highest score at the lowest per-task cost. Start with the short layers, then use the wiki pages for section-by-section detail.

## How to work through this

- [summary](summary.md) (~2 min): the core claim, design, and headline numbers.
- [beginner](beginner.md) (~5 min): plain-words explanation with every term defined.
- [intermediate](intermediate.md) (~10 min): problem, mechanisms, evidence, and how to apply it.
- [expert](expert.md) (~10 min): claims vs. evidence, novelty, weaknesses, and applicability.
- Wiki pages below: one page per paper section or appendix, in paper order, for deep dives.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [beginner](beginner.md) — plain-words guide with a jargon decoder.
- [intermediate](intermediate.md) — problem, ideas, mechanics, evidence, and application.
- [expert](expert.md) — critical analysis: evidence strength, novelty, blind spots, verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-freehand-bitter-lesson-agent-harnesses.md) | Title, authors, Figures 1–2, and §1 introduction: crutch-to-cage hypothesis and Freehand design |
| [02](wiki/02-how-harnesses-shape-agents.md) | §2 audit of eight harnesses along A1 guidance, A2 tools, and A3 context management |
| [03](wiki/03-experiments.md) | §4 setup and main results: 11 settings, Table 2, and Figure 3 averages |
| [04](wiki/04-ablations-mechanism-analysis.md) | §5.1–5.2 cost sources and controlled ablations: Table 2 detail, Figures 4–5 |
| [05](wiki/05-from-crutch-to-cage.md) | §5.3–5.4 trajectory dynamics and case studies: Figures 6–7, polling, pruning, prompts |
| [06](wiki/06-related-work.md) | §6 related work: harness engineering, harness effects, and minimalist precursors |
| [07](wiki/07-references.md) | References [1]–[31]: harnesses, foundations, benchmarks, and 2026 harness studies |
| [08](wiki/08-nine-harness-mechanism-audit.md) | Nine-harness audit (Table 3) and Appendix B Freehand specification with transcript protocol |
| [09](wiki/09-experimental-setup.md) | Appendix C setup: pinned versions, unified cost and runtime accounting, Tables 4–5 |
| [10](wiki/10-complete-per-round-results.md) | Appendices D–E per-round results and ablations: Tables 6–8, 191 rounds plus lower-tier models |
| [11](wiki/11-trajectory-statistics-case-study.md) | Appendix F trajectory statistics and failure mechanisms: Table 9 and case-study summary |
| [12](wiki/12-statistical-significance-analysis.md) | Appendix G.0–G.3 methods and aggregates: paired tests, bootstrap, Tables 10–12 |
| [13](wiki/13-score-significance-scaling.md) | Table 12 per-setting tests: score power vs. task count, cost savings, runtime, ablations opening |
| [14](wiki/14-holm-significance-details.md) | Tables 13–14 and G.5: ablation tests, difference-in-differences reversal, conclusions |
| [15](wiki/15-runtime-accounting-lockstep-validation.md) | Appendix H runtime normalization and lockstep rerun: Tables 15–16 |
| [16](wiki/16-minimalist-harness-comparison.md) | Appendix I minimalist baselines and positioning: Table 17, Terminus-2, minimal variants |

## Original Source

- arXiv PDF: [2612.02442](https://arxiv.org/pdf/2612.02442)
- Local copy: [source.md](source/source.md)
