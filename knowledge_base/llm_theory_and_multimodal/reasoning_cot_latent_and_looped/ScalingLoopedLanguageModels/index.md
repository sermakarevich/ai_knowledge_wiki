---
type: index
title: "Scaling Looped Language Models: Regularization and Efficiency in Depth"
description: "Folder index for the MiMiMo study scaling an expert-tied loop to a ~700B MoE: reading order, summaries, and wiki pages."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:39:05Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.13385
  - id: local-copy
    resource: source/source.md
tags: [looped-transformers, mixture-of-experts, regularization, agentic-fine-tuning]
---

# Scaling Looped Language Models: Regularization and Efficiency in Depth

This folder distills the paper that adds a second pass over layers 2–23 of a ~700B-parameter HySparse2 MoE and tests three loop designs against vanilla and depth upcycling. The expert-tied loop (MiMiMo) matches upcycling on agentic benchmarks with ~1/50th of the added parameters while regularizing repeated data. Use the reading path below to go from the two-minute summary to the full evidence tables.

## How to work through this

Start with [summary](summary.md) (~2 min) for the headline results, then [beginner](beginner.md) (~5 min) for plain-words intuition, then [intermediate](intermediate.md) (~10 min) for setup, loop designs, and evidence, then [expert](expert.md) (~10 min) for claim-by-claim scrutiny. Finish with the wiki pages in numeric order for section-level detail and full result tables.

## Read This Folder

- [Summary](summary.md) — two-minute TL;DR, motivation, main ideas, key findings, and takeaways.
- [Beginner](beginner.md) — plain-words explanation with every term defined and a jargon decoder.
- [Intermediate](intermediate.md) — the repetition problem, the three loop designs, how training tests regularization, and what to apply.
- [Expert](expert.md) — claims vs. evidence, what is new, weaknesses, applicability, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01 Overview](wiki/01-overview-scaling-looped-models.md) | Paper abstract and introduction: scaling looping to a 700B MoE, the three loops vs. vanilla vs. upcycling, and the parameter-efficiency, self-regularization, and token-efficiency findings. |
| [02 Setup](wiki/02-setup-base-model-and-evaluation.md) | Base HySparse2 MoE, the three loop definitions, vanilla and depth-upcycling baselines, SFT on 87B tokens of agentic trajectories, benchmarks, validation/held-out sets, and 12-layer control runs. |
| [03 Loop design](wiki/03-what-to-repeat-and-what-to-share.md) | What to repeat and what to share: whole-block vs. in-place repetition, expert-only vs. full sharing, and the loop's lowest losses plus benchmark parity with upcycling. |
| [04 Regularizer](wiki/04-looping-is-self-regularizing.md) | Looping as structural regularizer on repeated data: higher training loss with lower validation loss, gains growing with repetition, and sharing (not depth) as the cause. |
| [05 Context](wiki/05-related-work-and-token-efficiency.md) | Related work on looped models, sharing order, upcycling and growth, regularization, plus the conclusion on parameter, regularization, and token efficiency. |
| [06 References](wiki/06-references.md) | Bibliography only: looped/recursive Transformers, MoE and upcycling, repetition and memorization, architectures, optimizers, and benchmarks. |
| [07 Appendix A–D](wiki/07-appendix-model-loops-and-training.md) | Base-model spec, expert-tied loop construction, compared models, SFT hyperparameters, data and evaluation protocol, 12-layer runs, and the no-repetition control. |
| [08 Appendix E](wiki/08-appendix-full-results.md) | Full result tables: SFT, continued-pretraining, and from-scratch runs across training, validation, held-out losses and benchmark pass rates. |

## Original Source

- Original paper: [Scaling Looped Language Models: Regularization and Efficiency in Depth](https://arxiv.org/pdf/2612.13385)
- Local copy: [source/source.md](source/source.md)
