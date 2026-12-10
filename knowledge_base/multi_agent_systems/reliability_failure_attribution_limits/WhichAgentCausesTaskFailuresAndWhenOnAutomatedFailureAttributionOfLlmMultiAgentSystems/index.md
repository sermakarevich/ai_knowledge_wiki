---
type: folder-index
title: Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems — Research Folder Index
description: Orientation map for the automated failure-attribution paper folder: summary, digest, wiki pages, and analysis notes.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T06:02:58Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2505.00212
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, failure-attribution, llm-as-a-judge, evaluation]
---
# Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems

This folder holds a layered write-up of the paper that formalizes automated failure attribution as predicting the responsible agent and decisive error step, introduces the Who&When dataset of 127 systems with 184 annotated failures, and benchmarks three LLM judges. Best accuracy is only 53.5% at agent level and 14.2% at step level, so start here to find the fastest path to what you need.

## How to work through this

1. Read [summary.md](summary.md) first (~2 min) for the technical overview: problem, decisive-error formalism, Who&When ideas, judge findings, and limits.
2. Then read [digest.md](digest.md) (~10 min) for the verbatim per-chunk key points plus the argument in five moves.
3. Then go deep into the wiki pages: [01](wiki/01-which-agent-causes-task-failures-and.md), [02](wiki/02-to-facilitate-failure-attribution-in-multi-agent.md), [03](wiki/03-i-t-arg.md), [04](wiki/04-after-obtaining-the-failure-logs-of.md), [05](wiki/05-all-at-once-step-by-step-binary-search-fine-grai.md), [06](wiki/06-than-agent-level-accuracy-furthermore-the-step-b.md), [07](wiki/07-of-step-by-step-diminish-compared-to-all-at-once.md), [08](wiki/08-impact-statement-gu-j-jiang-x.md), [09](wiki/09-xie-t-zhang-d-chen-j.md), [10](wiki/10-60-7-40-6-20-5.md), [11](wiki/11-you-are-an-ai-assistant-tasked.md) — or use the table below to jump to one chunk.
4. Use [explainer.md](explainer.md) for the plain-language version, [critical_thinking.md](critical_thinking.md) for claims-vs-evidence scrutiny, and [questions.md](questions.md) for retrieval practice.

## Read This Folder

- [summary.md](summary.md) — technical analysis of the paper (TL;DR, problem, original ideas, findings, future directions).
- [digest.md](digest.md) — verbatim digest of all eleven wiki chunks plus the argument in five moves.
- [explainer.md](explainer.md) — plain-language explainer (what it is, why it matters, how the methods work).
- [critical_thinking.md](critical_thinking.md) — critical analysis: claims vs. evidence, gaps, and risks.
- [questions.md](questions.md) — fourteen retrieval-practice Q&A covering every wiki page.
- [x_post.md](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01 — Which Agent Causes Task Failures and When? — Problem Framing](wiki/01-which-agent-causes-task-failures-and.md) | Automated attribution proposal, Who&When dataset of 127 systems, and headline 53.5% agent / 14.2% step accuracies |
| [02 — To Facilitate Failure Attribution in Multi-Agent Systems](wiki/02-to-facilitate-failure-attribution-in-multi-agent.md) | Manual-attribution limits of benchmarks, LLM-as-a-judge proposal, and Who&When annotation plus decisive-error setup |
| [03 — Failure Attribution Target (i*, t*) and the Who&When Dataset](wiki/03-i-t-arg.md) | Decisive-error formalism (i*, t*), 184 annotated tasks, and CaptainAgent plus Magnetic-One system sources |
| [04 — Failure Logs, Human Annotation Cost, and Automated Attribution Setup](wiki/04-after-obtaining-the-failure-logs-of.md) | Expert annotation cost and uncertainty, three judge methods, and with/without ground-truth settings |
| [05 — All-at-Once vs Step-by-Step vs Binary Search: Fine-Grained Predictions](wiki/05-all-at-once-step-by-step-binary-search-fine-grai.md) | Agent-level vs step-level ranking reversal, long-context retrieval problem, and ground-truth gains |
| [06 — Consistency Across LLMs, Context Length, Tolerance, and Hybrid Combination](wiki/06-than-agent-level-accuracy-furthermore-the-step-b.md) | Cross-LLM ranking consistency, length-level decline, tolerance shift, and hybrid accuracy at high token cost |
| [07 — Step-by-Step Gains Diminish vs All-at-Once: Tolerance, Statistics, Hybrid, and Reasoning Models](wiki/07-of-step-by-step-diminish-compared-to-all-at-once.md) | Tolerance effects, dataset-level top-agent recovery, hybrid pipeline, and reasoning-model vs reasoning-prompt results |
| [08 — Impact Statement and First Reference Block (Gu, Jiang, …)](wiki/08-impact-statement-gu-j-jiang-x.md) | Societal impact claims, code-execution risks, and first reference span Achiam through Zheng |
| [09 — Continued References and Appendix: Algorithms, Reasoning Ablation, Who&When Details](wiki/09-xie-t-zhang-d-chen-j.md) | Continued references, Step-by-Step and Binary Search pseudocode, reasoning ablation, and Who&When counts |
| [10 — Appendix Scale, Cost, Hyperparameters, Annotation, and Prompts](wiki/10-60-7-40-6-20-5.md) | Log-scale plots, input-token cost equations, data-construction settings, and annotation guidelines |
| [11 — Appendix Prompt Templates: You Are an AI Assistant Tasked](wiki/11-you-are-an-ai-assistant-tasked.md) | Segment-level upper/lower-half localizer and G.3 per-step judges with and without ground truth |

## Original Source

- Upstream paper: [Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems on arXiv](https://arxiv.org/abs/2505.00212)
- Local copy: [source/source.md](source/source.md)
