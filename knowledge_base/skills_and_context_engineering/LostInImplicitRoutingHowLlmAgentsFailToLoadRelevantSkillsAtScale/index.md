---
type: index
title: 'Lost in Implicit Routing: How LLM Agents Fail to Load Relevant Skills at Scale'
description: Folder index for the SkillsBench routing-collapse study — implicit routing fails as skill libraries scale, explicit preselection recovers recall.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T08:24:04Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2610.18522v1
  - id: local-copy
    resource: source/source.md
tags:
  - agent-skills
  - skill-routing
  - context-engineering
  - llm-agents
---
# Lost in Implicit Routing: How LLM Agents Fail to Load Relevant Skills at Scale

This folder distills the SkillsBench study of skill routing collapse under implicit routing. Holding tasks and golden skills fixed while scaling irrelevant skills from 0 to 1,000 drops loaded-skill recall from 73.6% to 27.4%, and explicit preselection of at most five skills largely recovers it.

## How to work through this

- Start with [summary](summary.md) (~2 min) for the TL;DR, problem, findings, and recommendations.
- Read [digest](digest.md) (~10 min) for the 21-point compressed argument with verbatim one-sentence claims.
- Go deep via the wiki pages in order, then test yourself with [questions](questions.md), check [explainer](explainer.md) for plain language, [critical_thinking](critical_thinking.md) for limits, and [x_post](x_post.md) for the shareable take.

## Read This Folder

- [summary](summary.md) — human-readable and technical TL;DR, problem, ideas, findings, directions.
- [digest](digest.md) — 21 verbatim one-sentence claims plus argument in five moves.
- [explainer](explainer.md) — plain-language walkthrough with analogy, masking and plan-first interventions, and usage rules.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [questions](questions.md) — 20 retrieval-practice questions covering all 21 wiki pages.
- [x_post](x_post.md) — the draft post for X about this source, with long version, reply, and media note.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview-abstract-and-implicit-routing-problem.md) | Overview: abstract and implicit-routing problem; collapse numbers and preselection recovery |
| [02](wiki/02-task-setup-and-skill-keep-protocol.md) | Skill-keep protocol isolating routing failure; implicit vs explicit routing definitions |
| [03](wiki/03-multi-query-generation-and-retrieval-method.md) | Controlled scaling setup and multi-query, retrieval, quota-aggregation pipeline |
| [04](wiki/04-implicit-routing-scaling-by-execution.md) | Figure 3 scaling: under-loading collapse, precision, implicit-vs-explicit gap |
| [05](wiki/05-naive-baseline-token-cost-results.md) | Naive vs LLM/RAG/hybrid recall, precision trade-offs, and token costs |
| [06](wiki/06-accuracy-table-and-no-extra-cost.md) | Hybrid pool recall, masking by field, coverage loss and latency costs |
| [07](wiki/07-recall-setting-all-gold-and-figure-5.md) | Plan-first vs isolated preselection; instruction interference and Figure 5 traces |
| [08](wiki/08-limitations-and-first-references.md) | Limitations, controls, and first references segment |
| [09](wiki/09-references-continued-zhang-zhao.md) | References Zhang through Zhao; Kimi K2.5, SkillsBench, ToolScope, GLM-5 foundations |
| [10](wiki/10-references-continued-peng-chen-wang.md) | References Peng/Chen/Wang; SkillsBench 82-task setup, golden distribution, run cost |
| [11](wiki/11-task-model-appendix-table.md) | Appendix Tables 14–19: Pass@3, recall, zero-load by model and strategy |
| [12](wiki/12-budget-limited-proprietary-model-results.md) | 37-task proprietary check: stable Pass@3 but steep recall collapse |
| [13](wiki/13-model-scale-appendix-table.md) | Precision, golden-count splits, quota aggregation, rare non-golden loads |
| [14](wiki/14-aggregate-recall-all-any-model.md) | Candidate quality, coverage vs success, fixed-preselection trade-offs and latency |
| [15](wiki/15-algorithm-skill-conditioned-agent-execution.md) | Algorithms 1–3 and execution prompt enforcing explicit skill loading |
| [16](wiki/16-json-answer-prompt-template.md) | Strict JSON selection/query prompts and masked intervention variants |
| [17](wiki/17-task-description-prompt-fragment.md) | Garbled plan-first prompt fragment; artifact with no standalone finding |
| [18](wiki/18-per-task-pass-at-3-econ-detrending.md) | Figure 6 Naive per-task Pass@3 heatmap; heterogeneous collapse |
| [19](wiki/19-llm-preselection-per-task-pass-at-3.md) | LLM-preselection per-task figure; title only, values unrecoverable |
| [20](wiki/20-per-task-pass-at-3-anonymizer-and-more.md) | Figures 7–8: LLM preselection stability vs RAG variance per task |
| [21](wiki/21-hybrid-preselection-per-task-pass-at-3.md) | Figure 9 hybrid per-task Pass@3; compact set recovering large-scale tasks |

## Original Source

- arXiv: [2610.18522v1](https://arxiv.org/abs/2610.18522v1)
- Local copy: [source/source.md](source/source.md)
