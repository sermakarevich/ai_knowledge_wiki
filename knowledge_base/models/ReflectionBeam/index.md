---
type: research-index
title: "Introducing Beam: Reflection’s 501B open-weight model — Reflection"
description: Folder index for Reflection AI's announcement of Beam, a 501B-parameter open-weight sparse MoE model, covering its capability, large-scale RL environments and infrastructure, and safety alignment.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-06T04:57:00Z
sources:
  - id: original
    resource: https://reflection.ai/blog/introducing-beam
  - id: local-copy
    resource: source/source.md
tags: [open-weight-models, reinforcement-learning, mixture-of-experts, ai-safety]
---

# Introducing Beam: Reflection’s 501B open-weight model — Reflection

Reflection AI announces Beam, its first open-weight model: a sparse Mixture-of-Experts with 501B total and 23B active parameters. It is competitive on coding and agentic benchmarks and aims for much lower inference compute. The post explains how a huge, stable, asynchronous reinforcement-learning run, curated environments and a merged safety teacher produced it. Weights are promised under Apache 2.0, but all numbers are self-reported.

## How to work through this

1. Read the [summary](summary.md) (~2 min) for the plain-language story and key numbers.
2. Read the [digest](digest.md) (~10 min) for every wiki page's key points.
3. Open the wiki pages below for details on the topic you need.

## Read This Folder

- [summary](summary.md): short overview of the article
- [digest](digest.md): key points of every wiki page in one place
- [explainer](explainer.md): plain-language explanation
- [critical_thinking](critical_thinking.md): claims vs. evidence and a verdict
- [questions](questions.md): retrieval practice questions with answers

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-model-capability.md) | Beam's architecture, pretraining, benchmark standing vs GLM 5.2 / Qwen 3.8-Max / Kimi K3, async RL stability, length penalty and reasoning effort, skill transfer |
| [02](wiki/02-scaling-reinforcement-learning-environments.md) | Curated pool of ~1M RL environments, async RL infrastructure, reward integrity, stable MoE pretraining, 1M-context midtraining |
| [03](wiki/03-safety-and-alignment.md) | Safety teacher merged via MOPD, three-tier principles, forecastable alignment RL, deliberative alignment, Apache 2.0 release plans |

## Original Source

- Web: [Introducing Beam](https://reflection.ai/blog/introducing-beam)
- Local copy: [source/source.md](source/source.md)
