---
type: index
title: Towards Training Your Language Flow Model from Scratch
description: Folder index for the FLUNG 8B paper, which gives a from-scratch recipe
  for training language flow models with variational flow matching on 1T open-source
  tokens, covering the decodability boundary, noise schedule, distillation, and
  energy-based post-training.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:39:37Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.06003
  - id: local-copy
    resource: source/source.md
tags: [language-flow-models, variational-flow-matching, diffusion-language-models, post-training]
---

# Towards Training Your Language Flow Model from Scratch

This folder distills the paper that trains FLUNG 8B, a general-purpose language flow model built from scratch with variational flow matching on roughly 1T open-source tokens.
Its central insight is the decodability boundary t*: a small fixed embedding radius paired with a t*-aligned noise schedule keeps training signal spread across noise levels instead of collapsing near pure noise.
Start with the summary, deepen through beginner → intermediate → expert, then use the wiki pages for section-by-section detail.

## How to work through this

1. [Summary](summary.md) (~2 min) — the TL;DR, main ideas, key findings, and future directions.
2. [Beginner](beginner.md) (~5 min) — the whole story in plain words, with every term defined.
3. [Intermediate](intermediate.md) (~10 min) — problem, ideas, mechanics, evidence, and how to apply the recipe.
4. [Expert](expert.md) (~10 min) — claims vs. evidence, what is genuinely new, weaknesses, and applicability.
5. Wiki pages (reference) — per-section detail: recipe overview, flow setup, scale and schedule, results, references, and appendix derivations.

## Read This Folder

- [Summary](summary.md) — human-readable and technical TL;DR plus problem, ideas, findings, and directions.
- [Beginner](beginner.md) — plain-words explanation with a jargon decoder for every term used.
- [Intermediate](intermediate.md) — fuller account of the problem, methods, evidence numbers, and application guidance.
- [Expert](expert.md) — critical analysis: evidence strength, novelty, blind spots, and what to adopt.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview-flung-recipe-and-claims.md) | FLUNG recipe and headline claims: abstract, Figure 1 benchmarks vs. tokens per forward pass, and introduction on why flow/VFM suits discrete language |
| [02](wiki/02-vfm-background-and-model-setup.md) | Representation space and flow setup: learned embeddings, rectified-flow noising (Eq. 1–8), categorical denoiser, and why unconstrained embeddings collapse training |
| [03](wiki/03-embedding-scale-schedule-and-self-flow.md) | Decodability boundary t*, small-radius embeddings, t*-aligned noise schedule, and Self-Flow teacher setup |
| [04](wiki/04-scaling-distillation-rl-and-results.md) | Scaling to 8B, distillation to few-step parallel decoding, RL post-training, and results (Figure 7, Table 2, Section 5.5, Conclusion) |
| [05](wiki/05-limitations-references-and-related-work.md) | Reference list, Appendix A noise-schedule densities and hyperparameters (Figure 8), and opening decodability-boundary derivation with training settings (Table 3) |
| [06](wiki/06-appendix-decodability-proofs-and-schedules.md) | Appendix derivations: vocabulary-size setting of t*, empirical boundary validation, training data mixtures, SDE sampler, multiple-choice scoring, and one-step DPO energy |
| [07](wiki/07-appendix-training-evaluation-and-rl-details.md) | Appendix training/evaluation details: block-summed energy, DPO preference pairs and training, GRPO objective and RL environments, qualitative examples |

## Original Source

- ArXiv PDF: [Towards Training Your Language Flow Model from Scratch](https://arxiv.org/pdf/2612.06003)
- Local copy: [source/source.md](source/source.md)
