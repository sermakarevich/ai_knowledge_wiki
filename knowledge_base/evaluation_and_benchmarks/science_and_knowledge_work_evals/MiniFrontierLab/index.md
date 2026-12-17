---
type: index
title: "Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?"
description: "Folder index for Mini-Frontier-Lab (MFL), a benchmark of 29 open-ended language-model research and development tasks testing whether frontier agents can improve real models at full-node scale."
generated:
  by: claude/muse-ember-1.1
  at: "2026-12-17T10:57:26+01:00"
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.17333
  - id: local-copy
    resource: source/source.md
tags: [ai-research-agents, benchmarking, language-models, autonomous-r-and-d]
---

# Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?

Mini-Frontier-Lab (MFL) tests eight frontier agents on 29 open-ended tasks that require improving real language models on one node of eight GPUs for 3–14 hours, plus a chained full-loop from random weights to a chat model and a meta-task that tests building a reusable post-training framework for unknown targets. Even the strongest agent reaches the expert-set Frontier bar in only 3.4% of trials and no agent closes half the baseline-to-Frontier gap on average, while frequent evaluation, sustained effort, and usable helper-generated training data track success more than raw tokens, framework size, or data volume. This folder collects a short summary, three levelled explainers, and detailed wiki pages covering the design, results, and appendices.

## How to work through this

summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages

## Read This Folder

- [Summary](summary.md) — the shortest account, with the paper's problem, main ideas, key findings, and future directions.
- [Beginner](beginner.md) — a plain-words introduction defining the key terms it uses.
- [Intermediate](intermediate.md) — a working-engineer account of the design, evidence, and how to apply it.
- [Expert](expert.md) — a critical assessment of claims vs. evidence, novelty, weaknesses, and applicability.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-introduction-and-task-coverage.md) | Introduction and task coverage: 29 open-ended tasks on one 8-GPU node for 3–14 hours, including a 5-task full-loop from random weights to a chat model, with the strongest agent reaching the Frontier at a pass@1 of only 3.4%. |
| [02](wiki/02-full-loop-chain-of-environments.md) | Chain-of-environments: checkpoint-and-data-in/out composition into a five-stage, 54-hour full-loop graded on six held-out abilities, plus the meta-task tree testing a reusable post-training framework for unknown targets. |
| [03](wiki/03-sources-of-ideas.md) | Sources of the ideas: the 171-idea catalogue citing 430 public pull requests in 96 repositories, concentrated in RL (69 ideas), and the 464-trial, 3,390-agent-hour evaluation in which reaching the Frontier is rare. |
| [04](wiki/04-full-loop-stage-results.md) | Full-loop stage results and the meta-task tree: post-training, not the pretraining bases, spread models apart; no checkpoint solves any of 2,055 terminal attempts; only two agents clearly improve the student, with frequent evaluator testing tracking success. |
| [05](wiki/05-meta-task-agent-failures.md) | Why gpt-6-2-astra and gpt-6-astra scored low: barely changing weights and training on single decisions or solver-made workflows, and submitting a model its own test scored below the student; frequent testing and agent/thinking hours track outcomes better than tokens, data volume, or pivoting. |
| [06](wiki/06-agent-resource-and-model-stats.md) | Agent resource and model stats: pretraining/midtraining token mixes and model sizes, scaling-law forecasting nearly saturated while three other tasks barely moved, and positioning against related benchmarks by lifecycle scope, full-node scale, and a replayable moving Frontier bar. |
| [07](wiki/07-related-work-and-references.md) | Related work and references: an alphabetical bibliography only, from the AgenticRL-Bench entry through a truncated Zhao et al. entry, with no new argument or results. |
| [08](wiki/08-appendix-overview.md) | Appendix overview: all 29 tasks catalogued by training regime, main lever, reward, clock, and inspiring public pull requests, mapped with the 171-idea catalogue onto the five-regime by four-kind-of-work grid. |
| [09](wiki/09-benchmark-landscape-figure-2.md) | Benchmark landscape (Figure 2): 716 tasks from 18 benchmarks placed by GPU-compute budget and combined model size, with Mini-Frontier-Lab's median task tying for the largest median model at 9.65B. |
| [10](wiki/10-catching-shortcuts.md) | Catching shortcuts: anti-shortcut rules, a hidden grader on the final deliverable, exactness gates for speed, and an auditor reading the trial itself; pivoting shows no association with a higher Frontier score once task and agent are accounted for. |
| [11](wiki/11-player-cards.md) | Player cards (Figure 28): eight best-scaled outcome, effort, style, and efficiency axes per agent, plus where each agent's clock went, four verified notable strategies, full-loop final scores, and the meta-task kits, grading, and build setup. |
| [12](wiki/12-six-frameworks.md) | The six frameworks: all used in every session, recording verifier-passing helper attempts, guarding instruction following, and exporting the student's exact layout, in three shapes trained by LoRA only, full fine-tuning only, or either method; gains concentrate on Banking and AutomationBench helper attempts. |
| [13](wiki/13-appendix-tables.md) | Appendix tables: the two clearly improving agents kept testing in the second half, training shifts how attempts end, one Frontier trial is roughly half run-to-run noise (49%, SD 0.25), and the ranking closely agrees with the Vals RSI Index (Spearman ρ = 0.94, n = 6). |
| [14](wiki/14-public-scores-table-14.md) | Table 14 public scores: shared agents' Mini-Frontier-Lab scores compared with published scores on the Vals RSI Index, SingularityBench, AgenticRL-Bench Elo, and the FrontierRSI leaderboard. |

## Original Source

- Original paper: [arXiv PDF](https://arxiv.org/pdf/2612.17333)
- Local copy: [source/source.md](source/source.md)
