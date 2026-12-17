---
type: index
title: "Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark"
description: "Folder index for Illusion of Progress, showing how repeatedly keeping the higher-scoring model turns a frozen benchmark into a validation set with only one bit of feedback per round, and why fresh batches drawn before the final test avoid the illusion."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:57:28Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.18423
  - id: local-copy
    resource: source/source.md
tags:
  - benchmark-overfitting
  - model-selection-bias
  - adaptive-data-reuse
  - validation
---

# Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark

Repeatedly keeping whichever candidate scores higher on the same fixed benchmark makes that benchmark function as a validation set, however little information is revealed per round. In a random-label control with no signal to learn, one bit per round raised benchmark accuracy from 48.93% to 64.26% over 256 rounds while independent test accuracy stayed near chance, and selection recovered 30.3% of the gain from training directly on the benchmark. This folder collects a short summary, three levels of reading, and detailed wiki pages on the mechanism, the experiments, the stricter-update and fresh-batch remedies, and the appendices behind that claim.

## How to work through this (summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages)

Start with [summary](summary.md) for the whole story, then [beginner](beginner.md) for plain-words definitions, [intermediate](intermediate.md) for mechanisms and evidence in detail, and [expert](expert.md) for claims versus evidence and limitations. Use the wiki pages below to dig into each part of the paper.

## Read This Folder

- [Summary](summary.md) — Two-minute overview: the one-bit reuse mechanism, the random-label and direct-fit controls, the public-test agent result, the Ladder cost, and the fresh-batch recommendation.
- [Beginner](beginner.md) — Plain-language walkthrough defining every term it uses, from benchmark and bit to Ladder rule and synthetic examples, with the rising benchmark score beside the flat test score.
- [Intermediate](intermediate.md) — Detailed explanation of the search loop, the four research questions, and the evidence for reuse, public-score steering, Ladder, rotation, and fresh synthetic batches, plus how to apply the discipline.
- [Expert](expert.md) — Critical assessment of claims versus evidence, what is genuinely new versus repackaged winner's-curse material, weaknesses and blind spots, applicability, and verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-illusion-of-progress-and-single-bit-feedback.md) | Title, abstract, introduction, and related work: keeping the higher-scoring model turns a frozen benchmark into a validation set, with one-bit, BANKING77, direct-fit, public-score, Ladder, and fresh-synthetic headline results. |
| [02](wiki/02-methodology.md) | Methodology (§3): train, validation, and test sets named by role; the fixed, rotating, and fresh search schedules; the validation–test gap $G_k$; the direct-fit gain share $R_k$; and why reuse inflates the score. |
| [03](wiki/03-how-benchmark-overfitting-develops.md) | How benchmark overfitting develops (§4, §§4.1–4.4): random-label and structured reuse searches, BANKING77 fixed-list versus adaptive proposals, the direct-fit comparison (30.3% recovered), and public test scores shown to a code-writing agent. |
| [04](wiki/04-stricter-updates-on-a-fixed-benchmark.md) | Stricter updates on a fixed benchmark (§5, §§5.1–5.2): the Ladder paired rule on a fixed 12-example BANKING77 benchmark, cutting the gap by about 4.37 points mostly by lowering the benchmark score while accepting far fewer updates. |
| [05](wiki/05-refreshing-validation-data.md) | Refreshing validation data (§6, §§6.1–6.7, Tables 6–11, Figures 6–8): fresh simulator batches versus a fixed validation set, rotation and resampling over a finite pool, fresh synthetic batches with random and agent proposers, SMOTE-style interpolation, generator diversity, and human label agreement. |
| [06](wiki/06-discussion.md) | Discussion and conclusion (§§7–8): selection with no population-level signal, public scores steering what the agent proposes next, Ladder and rotation limits on a finite set, scope caveats, headline results, and the successive-fresh-batches recommendation. |
| [07](wiki/07-benchmark-reuse-experiment-details.md) | Appendix A (§§A.1–A.5, Tables 12–15, Figure 9): Transformer task and 256-round search, BANKING77 sampling and paired contrasts, direct-fit results by round and setting, rule-model checks, and the code-writing procedure and test-score disclosure. |
| [08](wiki/08-fresh-validation-batch-experiments.md) | Appendix B (§§B.1–B.9, Tables 16–24, Figure 10): Transformer pool-size experiments, fixed-versus-fresh across seven text/tabular tasks, synthetic sampling for the agent, tabular interpolation and real checks, BANKING77 overlap, prompt, generator-mixture and human-audit details, and Qwen versus random proposals. |
| [09](wiki/09-references.md) | References: the paper's 31 numbered bibliography entries [1]–[31], from model-selection and adaptive-reuse foundations through LLM/agent benchmarking, synthetic evaluation, datasets, and model sources. |

## Original Source

- Original paper: [Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark](https://arxiv.org/pdf/2612.18423) (arXiv, December 2026).
- Local copy: [source/source.md](source/source.md).
