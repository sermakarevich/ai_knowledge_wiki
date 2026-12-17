---
type: index
title: "jina-decision-v1: Efficient Decisions from a Token the Language Model Never Generates"
description: "Folder index for the jina-decision-v1 paper — layered reads and five wiki pages on a marker-head decider that scores caller-offered answers without generating an answer token."
generated:
  by: claude/muse-ember-1.1
  at: "2026-12-17T10:56:17+01:00"
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.23866
  - id: local-copy
    resource: source/source.md
tags:
  - decision-models
  - llm-classification
  - ai-security
  - model-merging
---

# jina-decision-v1: Efficient Decisions from a Token the Language Model Never Generates

This folder distils the jina-decision-v1 paper, which adapts Gemma 4 26B-A4B so that a separate 267-marker inventory and a bias-free head return probabilities over caller-offered answers without generating an answer token. It reports 82.3 on a new 14-task security benchmark and 69.81 on the public Decision Index 0.3, with joint general-and-security co-training — rather than sequential training — keeping both skills in one model. Start with the short layered reads below, then use the five wiki pages for the section-by-section detail, tables, and appendices.

## How to work through this

Work through this folder in order: [summary](summary.md) (~2 min) → [beginner](beginner.md) (~5 min) → [intermediate](intermediate.md) (~10 min) → [expert](expert.md) (~10 min) → wiki pages. The summary gives the headline result and main lesson, the beginner and intermediate pages explain the idea at increasing depth, the expert page stress-tests the claims against the evidence, and the wiki pages split the paper chunk by chunk for reference.

## Read This Folder

- [summary.md](summary.md) — TL;DR, problem and motivation, the five main ideas, key findings, suggested future directions, and authors.
- [beginner.md](beginner.md) — the paper in plain words: what it is, why it matters, how it works in plain steps, where it can be used, conclusions, and a jargon decoder.
- [intermediate.md](intermediate.md) — the problem, main ideas, how the marker head, nested LoRA averaging, and joint co-training work, the evidence, and how to apply the pattern.
- [expert.md](expert.md) — claims checked against evidence, what is genuinely new versus repackaged, weaknesses and blind spots, applicability, and the verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-introduction-and-decision-model.md) | Title, abstract, introduction, and the decision model — task definition, Gemma 4 backbone, separate marker embedding/head architecture, prompt and readout, and inference without generating an answer. |
| [02](wiki/02-training-nested-lora-and-evaluation.md) | Nested LoRA averaging formula, training stages and data (marker alignment, general adaptation, failure-mode data, marker augmentation), and evaluation results including the nested LoRA ablation and combining domain adaptations. |
| [03](wiki/03-external-comparison-and-limitations.md) | External comparison, Decision Index and security benchmark breakdowns, related work, limitations, conclusion, software and data, impact statement, and AI disclosure. |
| [04](wiki/04-references-and-training-appendices.md) | Completion of the references, security-benchmark Tables 6–7, the training recipe and joint mixture (Appendix A), failure-mode data construction (Appendix B), and the opening evaluation details (Appendix C). |
| [05](wiki/05-evaluation-details-and-prompt-format.md) | Temperature fitting on the calibration set and the fixed prompt format (Appendix D), including the system instruction and an example choice turn. |

## Original Source

- [jina-decision-v1 on arXiv (PDF)](https://arxiv.org/pdf/2612.23866)
- [Local copy of the source](source/source.md)
