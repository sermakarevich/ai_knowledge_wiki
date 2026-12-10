---
type: index
title: "QDA: Closed-Loop LLM Quantization Design with Agents"
description: "Folder index for the QDA distill: agent search over PTQ recipes with KL proxy scoring, long-generation checks, and vLLM harness — summary, digest, wiki pages, and study aids."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:38:39Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.23388
  - id: local-copy
    resource: source/source.md
tags: [llm-quantization, agentic-search, kl-proxy, ptq-recipes]
---

# QDA: Closed-Loop LLM Quantization Design with Agents

This folder distills the QDA paper, in which an LLM agent iteratively builds PTQ recipes from a 21-method library and scores each candidate in minutes by whole-model KL divergence on unseen traces plus long-generation checks. The headline result is +0.9/+1.4/+2.2 points over the strongest public recipe at W4A16/W4A8/W3A16 within 64 GPU-hours per search, and 98.3% of FP8 accuracy on 320B-parameter GLM-5.3-Flash at NVFP4 W4A4. Start with the summary, then the digest, then the wiki pages for evidence and numbers.

## How to work through this

1. Read [Summary](summary.md) first (~2 min): the TL;DR, problem, main ideas, and key findings.
2. Read [Digest](digest.md) next (~10 min): one section per wiki page with the one-sentence takeaway plus key points, ending with the argument in five moves.
3. Go deep in the wiki pages in order ([01](wiki/01-introduction.md) to [14](wiki/14-appendix-task-statement.md)), then test yourself with [Questions](questions.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — one section per wiki page: one-sentence takeaway plus key points.
- [Explainer](explainer.md) — plain-language version of the paper.
- [Critical thinking](critical_thinking.md) — claims versus evidence and open weaknesses.
- [Questions](questions.md) — retrieval-practice questions with answers covering every wiki page.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-introduction.md) | Introduction: QDA closes the loop on PTQ recipe design with agent search, KL scoring, and compatible library |
| [02](wiki/02-background-ptq-methods.md) | Background: PTQ methods for quantized LLM serving — formats, kernels, and four recipe choices |
| [03](wiki/03-motivation-recipe-varies-and-cost.md) | Motivation: best recipe varies per model and precision; evaluation and builds are costly |
| [04](wiki/04-qda-search-loop-and-setup.md) | Figure 3, the QDA loop: fast KL score plus long-generation check driving agent decisions |
| [05](wiki/05-kl-scoring-and-generation-checks.md) | KL scoring and long-generation checks: 30% KL gain versus 12/191 truncations leading to scale distillation |
| [06](wiki/06-system-library-evaluator-harness.md) | System: in-engine vLLM evaluator and honest busy harness with 72% GPU busy time |
| [07](wiki/07-evaluation-results.md) | Evaluation results: agent-plus-infrastructure beats ModelOpt agent and vendor NVFP4 checkpoints |
| [08](wiki/08-ablations-and-analysis.md) | Ablations and analysis: no single practice wins everywhere; agent-built data and code matter |
| [09](wiki/09-references-part-1.md) | References part 1: bibliography block on quantization, agents, kernels, and evaluation |
| [10](wiki/10-references-part-2.md) | References part 2: Guo through OpenAI author block — reasoning eval, agents, quantization |
| [11](wiki/11-references-part-3.md) | References part 3: model cards, quantization methods, agent and benchmark papers |
| [12](wiki/12-appendix-setup-and-benchmarks.md) | Appendix: baseline recipes and fixed evaluation protocol across models and benchmarks |
| [13](wiki/13-appendix-calibration-data.md) | Appendix: calibration data composition and 20-gram decontamination with container scan |
| [14](wiki/14-appendix-task-statement.md) | Appendix: agent task statement, 21-method library, and greedy/ASHA search space |

## Original Source

- arXiv: [QDA: Closed-Loop LLM Quantization Design with Agents](https://arxiv.org/abs/2611.23388)
- Local copy: [source/source.md](source/source.md)
