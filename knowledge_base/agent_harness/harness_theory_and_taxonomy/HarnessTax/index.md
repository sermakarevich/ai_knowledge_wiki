---
type: index
title: 'HarnessTax: How Much Does the Harness Matter for Coding Agents?'
description: Folder index for the HarnessTax study, mapping the summary, beginner,
  intermediate, and expert guides plus 13 wiki pages on harness cost versus success rate.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:42:19Z
sources:
- id: original
  resource: https://arxiv.org/pdf/2612.05657
- id: local-copy
  resource: source/source.md
tags:
- coding-agents
- harness
- cost-evaluation
- llm-benchmarks
---

# HarnessTax: How Much Does the Harness Matter for Coding Agents?

This folder distills the HarnessTax paper, which holds the model fixed and swaps the coding-agent harness to measure cost and success rate. The headline result is that the harness rarely changes whether tasks pass but often changes what each pass costs, sometimes by several times. Use the guides below from short overview to deep analysis, then the wiki pages for per-section detail.

## How to work through this

Start with [summary](summary.md) (~2 min) for the headline numbers, then [beginner](beginner.md) (~5 min) for plain-words concepts, then [intermediate](intermediate.md) (~10 min) for mechanisms and evidence, then [expert](expert.md) (~10 min) for claims-versus-evidence and limits, then the wiki pages for section-by-section detail.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, and future directions.
- [Beginner](beginner.md) — plain-words explanation of model, harness, tools, runs, cost, and harness tax.
- [Intermediate](intermediate.md) — harness loop, prefix versus accumulated context, evidence, and how to apply it.
- [Expert](expert.md) — claims versus evidence, what is new, weaknesses, applicability, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-introduction-harness-definition.md) | What a harness is and what HarnessTax studies across models, harnesses, and benchmarks |
| [02](wiki/02-harness-effect-on-cost-and-success.md) | Model choice driving success variation far more than harness choice, with cost diverging |
| [03](wiki/03-component-experiments-overview.md) | One-component experiments on subagents, tool sets, output caps, and compaction timing |
| [04](wiki/04-references-and-related-work.md) | Bibliography tail, AI-usage disclosure, and dataset appendix with run counts and costs |
| [05](wiki/05-end-to-end-results-and-appendix.md) | Reward hacking, refusals, and full per-pair success and cost tables |
| [06](wiki/06-variance-harness-vs-model-choice.md) | Success varying about one-ninth across harnesses versus models; cost about one-third |
| [07](wiki/07-harness-behavior-comparison.md) | Run behavior, turns and calls, and task-level gaps across Claude Code, Codex, and Pi |
| [08](wiki/08-detailed-comparison-tables.md) | Detailed comparison tables, subagent counts, and never-called-tool cost shares |
| [09](wiki/09-token-cost-breakdown.md) | Per-call cost split into prefix, accumulated context, and output with crossover |
| [10](wiki/10-statistical-pooling-methods.md) | Pooled statistical methods with task-stratified weighting and bootstrap bands |
| [11](wiki/11-comparison-methodology.md) | Comparison methodology: included runs, call roles, and controlled-study setup |
| [12](wiki/12-case-study-opus-main-comparison.md) | Opus 5.5 case study comparing Claude Code versus Pi on TB-Science tasks |
| [13](wiki/13-conclusions-and-takeaways.md) | Harness component implementations, settings, prices, tests, and scoring rules |

## Original Source

- ArXiv PDF: [HarnessTax (arXiv)](https://arxiv.org/pdf/2612.05657)
- Local copy: [source/source.md](source/source.md)
