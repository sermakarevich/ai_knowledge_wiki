---
type: index
title: "Flow: Modularized Agentic Workflow Automation"
description: "Folder index for Flow: AOV-graph multi-agent workflows selected for parallelism and low dependency complexity, with dynamic updating and error-tolerance results."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T11:26:38Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2501.07834
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, workflow-automation, llm-agents, dynamic-planning]
---

# Flow: Modularized Agentic Workflow Automation

Flow formulates multi-agent work as activity-on-vertex graphs selected for high parallelism and low dependency complexity, then continuously refines the graph during execution for localized repair. Tested on website design, LaTeX Beamer writing, and Gobang game development, it averages 93% success and 3.54/4 human rating with strong error recovery. This folder holds a 2-minute summary, a 10-minute digest, nine wiki pages, a plain-language explainer, critical analysis, and retrieval questions.

## How to work through this

1. Start with the [summary](summary.md) (~2 min) for the TL;DR, problem and motivation, main ideas, and headline results.
2. Read the [digest](digest.md) (~10 min) for the condensed key points of all nine wiki pages plus the argument in five moves.
3. Go deep into the [wiki pages](#wiki) in order, then check understanding with [questions](questions.md); use [explainer](explainer.md) for intuition and [critical_thinking](critical_thinking.md) for claims-vs-evidence scrutiny.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — condensed key points for all nine wiki pages plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough: what it is, why it matters, how the map-and-redraw loop works, where to use it.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [Questions](questions.md) — fourteen retrieval-practice questions with answers covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source, with long version, reply, and media note.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-flow-overview-and-introduction.md) — Flow: Overview and Introduction | AOV graph definition, modularity objective, dynamic refinement vs MetaGPT, CAMEL, and AutoGen |
| [02](wiki/02-method-aov-graphs-and-modularity.md) — Method: AOV Graphs and Modularity | Formal G = (V, E, A) definition, Theorem 3.1, Pavg and Cdependency measures, K-candidate selection rule |
| [03](wiki/03-implementation-and-dynamic-updating.md) — Implementation and Dynamic Updating | Dictionary/JSON structure G̃, parallel dispatch, double-checked verification, headline three-task results |
| [04](wiki/04-experiments-website-design-workflow.md) — Experiments: Website-Design Workflow and Dynamic Update | Five website trials vs baselines, Fig. 3 restructuring and bridging subtasks, masking error-handling ablation |
| [05](wiki/05-references-fragment.md) — References Fragment | Cited multi-agent literature entries [12]–[32], appendix contents table, human-evaluation scoring |
| [06](wiki/06-appendix-experiment-fragment.md) — Appendix Experiment Setups | Beamer, Gobang, and website prompts and binary metrics, LLM-variation update and performance studies |
| [07](wiki/07-framework-comparison-table.md) — Framework Comparison Tables | GPT-3.5-Turbo Website and Beamer tables, time-cost trade-off, custom-metric justification, workflow examples |
| [08](wiki/08-appendix-workflow-update-prompt.md) — Prompt for Workflow Update | D.3 update prompt checks and edit rules, concurrent vs batched strategies, framework summary, limitations |
| [09](wiki/09-appendix-workflow-proof-fragment.md) — Appendix Proof Fragment | A-vs-B success-expectation proof with extra dependency d and ΔP gap |

## Original Source

- ArXiv: [Flow: Modularized Agentic Workflow Automation](https://arxiv.org/abs/2501.07834)
- Local copy: [source/source.md](source/source.md)
