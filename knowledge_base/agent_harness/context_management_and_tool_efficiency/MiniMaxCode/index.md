---
type: index
title: 'MiniMax Code: Harness Engineering for Agent Efficiency'
description: Folder index for the MiniMax Code harness-efficiency distillation, from
  2-minute summary to deep wiki pages on token, attention, and leverage efficiency.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-12-10T17:43:30Z'
sources:
- id: original
  resource: https://arxiv.org/pdf/2612.13801
- id: local-copy
  resource: source/source.md
tags:
- agent-harness
- token-efficiency
- multi-agent-coordination
- evaluation
---

# MiniMax Code: Harness Engineering for Agent Efficiency

This folder distills the MiniMax Code paper on harness engineering for agent efficiency. The core claim is that once a model can finish a job, the harness governs what each finished job costs. MiniMax Code cuts that cost across token, attention, and leverage layers under a non-inferiority quality gate.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR, then [beginner](beginner.md) (~5 min) for plain-words concepts, then [intermediate](intermediate.md) (~10 min) for mechanisms and evidence, then [expert](expert.md) (~10 min) for claims-versus-evidence analysis, then the wiki pages below for section-by-section detail.

## Read This Folder

- [summary](summary.md) — human-readable TL;DR, problem, ideas, findings, and directions.
- [beginner](beginner.md) — plain-words explanation with a jargon decoder.
- [intermediate](intermediate.md) — problem, mechanisms, evidence, and how to apply it.
- [expert](expert.md) — claims vs. evidence, novelty, weaknesses, applicability, and verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview-pareto-frontier.md) | Overview and Pareto-frontier result: harness as efficiency lever, three layers, Figure 1 |
| [02](wiki/02-introduction.md) | Introduction: harness-efficiency thesis, three scarce resources, contributions |
| [03](wiki/03-efficiency-modeling.md) | Efficiency modeling: definitions, token/attention/leverage metrics, propagation, quality gate |
| [04](wiki/04-token-efficiency.md) | Token efficiency mechanisms: Tool Search, programmatic tool calling, prefix-cache freezing |
| [05](wiki/05-evaluation-gdpval-tradeoff.md) | PTC evaluation and GDPval trade-off, prefix-cache design, coordinator-worker compaction |
| [06](wiki/06-token-efficiency-tables.md) | Token-efficiency tables and browser/computer-use perception on WebArena and OSWorld |
| [07](wiki/07-attention-efficiency.md) | Attention efficiency: Bunny coordinator architecture and boundary-text conversion protocol |
| [08](wiki/08-attention-cost-model.md) | Attention benchmark design, K=3/K=5 results, and M4 plus Flash cost-efficient pairing |
| [09](wiki/09-api-price-weighted-cost.md) | API price-weighted cost versus quality and the two operating regimes |
| [10](wiki/10-leverage-efficiency.md) | Leverage efficiency: Mini Apps, plugins, holding cost, and break-even reuse |
| [11](wiki/11-benchmark-results.md) | Benchmarks: two-speed loop, public suites, 79-task suite, cross-model transfer, 230-task harness comparison |
| [12](wiki/12-related-work.md) | Related work: cost-aware evaluation, tool/context cost, coordination, plugin composition |
| [13](wiki/13-conclusion.md) | Conclusion: harness cost gap, 90/10 role asymmetry, holding-cost paradox |
| [14](wiki/14-references.md) | References: harnesses, benchmarks, tool-use and context methods, human factors, statistics |
| [15](wiki/15-appendix.md) | Appendix: contributors, experimental setup, metrics, cohorts, and task sets |
| [16](wiki/16-supplementary-overview.md) | Implementation details: catalog rules, harness configs, perception ablations, attention grid |
| [17](wiki/17-version-per-task-notes.md) | Per-task method notes for MiniMax Code 0.8.0 with grading and cohort caveats |

## Original Source

- ArXiv PDF: [MiniMax Code: Harness Engineering for Agent Efficiency](https://arxiv.org/pdf/2612.13801)
- Local copy: [source/source.md](source/source.md)
