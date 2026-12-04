---
type: index
title: Language Agents as Optimizable Graphs
description: Index for GPTSwarm — language agents and swarms as optimizable graphs with node and edge optimization.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:13:21Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2402.16823
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, graph-optimization, prompt-optimization, reinforcement-learning]
---

# Language Agents as Optimizable Graphs

GPTSwarm represents single language agents as computational graphs and multi-agent swarms as composite graphs. It then automatically improves per-node prompts and inter-agent orchestration with node optimization and edge optimization. This folder distills the paper into a summary, a digest, and twelve wiki pages covering MMLU, Mini Crosswords, HumanEval, and GAIA.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings. Then read [digest](digest.md) (~10 min) for the twelve one-sentence takeaways plus the five-move argument. Then go deep into the wiki pages in order, using [questions](questions.md) for retrieval practice.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, ideas, findings, future directions.
- [digest](digest.md) — twelve chunk summaries plus the argument in five moves.
- [explainer](explainer.md) — accessible explainer for this source.
- [critical_thinking](critical_thinking.md) — critical reading notes for this source.
- [questions](questions.md) — retrieval-practice Q&A covering every wiki page.

## Wiki table

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-gptswarm-overview.md) | GPTSwarm overview: agents as graphs, swarms as composite graphs, two optimizers |
| [02](wiki/02-contributions-and-graph-definition.md) | Contributions and graph definition: single-agent graphs and composite swarm DAGs |
| [03](wiki/03-edge-optimization.md) | Edge optimization: DAG-safe sampling and REINFORCE over edge distributions |
| [04](wiki/04-node-optimization-and-generality.md) | MMLU adversarial setup and Mini Crosswords intro |
| [05](wiki/05-mini-crosswords-results.md) | Mini Crosswords edge-optimization results and density control |
| [06](wiki/06-humaneval-and-gaia-results.md) | GAIA results with TOT swarm, self-consistency, and ablations |
| [07](wiki/07-llm-inference-and-self-improvement.md) | LLM inference and self-improvement as meta-learning vs prior work |
| [08](wiki/08-discussion-and-acknowledgments.md) | Funding-note chunk plus discussion synthesis: future topology, scaling, browsing limits |
| [09](wiki/09-references.md) | References onward plus Appendix A–D framework and swarm examples |
| [10](wiki/10-appendix-multiagent-results.md) | Appendix multi-agent results: MMLU costs and crossword node optimization |
| [11](wiki/11-appendix-humaneval-details.md) | Appendix HumanEval node-optimization details and prompts |
| [12](wiki/12-appendix-prompts.md) | Appendix GAIA task-solving prompts and cost tables |

## Original Source

- arXiv: [Language Agents as Optimizable Graphs](https://arxiv.org/abs/2402.16823)
- Local copy: [source/source.md](source/source.md)
