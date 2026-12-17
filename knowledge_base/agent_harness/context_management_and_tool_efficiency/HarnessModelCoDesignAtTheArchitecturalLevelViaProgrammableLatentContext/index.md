---
type: index
title: "Harness/Model Co-Design at the Architectural Level via Programmable Latent Context"
description: "Folder index for a paper proposing Activation Contexts, a programmable interface that lets harnesses write compact latent values directly into a model instead of flattening trajectories, subagent runs, and retrieved documents into text."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:57:01Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.15697
  - id: local-copy
    resource: source/source.md
tags: [activation-contexts, harness-model-co-design, latent-context, context-compression, multi-agent-systems]
---

# Harness/Model Co-Design at the Architectural Level via Programmable Latent Context

This paper argues that flattening long trajectories, subagent work, and retrieved documents into text and truncating what does not fit is an architectural loss, not just a prompting problem. It proposes Activation Contexts (ACs): harness-declared encoders, or pre-trained encoder-free contexts, that write compressed latent values directly into a typically frozen reader model as input embeddings, hidden residuals, or all-layer key-value pairs. Across retrieval question answering, corpus compression, agent trajectory compaction, and multi-agent synthesis, ACs match or exceed text results with roughly ten times fewer tokens, provided the encoder is trained for the task and sized or precomputed so its pass does not erase the latency gain.

## How to work through this

summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages

## Read This Folder

- [Summary](summary.md) — the shortest account: problem, main ideas, key findings, and future directions.
- [Beginner](beginner.md) — a plain-words introduction that defines the terms it uses and walks through the four uses.
- [Intermediate](intermediate.md) — the mechanism, three write modes, the evidence across all four workloads, and how to apply it.
- [Expert](expert.md) — a critical appraisal of claims vs. evidence, novelty, weaknesses, applicability, and verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-introduction-and-activation-context.md) | Introduction and Activation Context: information loss in text-only harnesses, treating harness data like a modality, the completions-interface background, prior work, and the contributions preview. |
| [02](wiki/02-activation-context-interface-training-and-engine.md) | Activation Context interface, training, and engine: the AC content part, the three write modes, online encoders and encoder-free ACs, reconstruction-first joint training, and cache-correct serving. |
| [03](wiki/03-retrieval-qa-and-corpus-compression.md) | Retrieval Q/A on HotpotQA, latent corpus compression on LongHealth, and agent trajectory compaction on Long Code Arena, each compared against text, full context, and untuned selection. |
| [04](wiki/04-trajectory-compaction-and-multi-agent-synthesis.md) | Multi-agent synthesis on DeepMath-103K: a frozen synthesizer picks the correct run from 10×-compressed AC trajectories plus final answers, against textual synthesis and majority vote. |
| [05](wiki/05-training-ablations-and-related-work.md) | Training ablations and related work: encoder-pass latency by encoder size and precomputation, reconstruction and frozen-reader results on controlled HotpotQA, related-work mapping, and conclusion. |
| [06](wiki/06-references-a-to-d.md) | Partial bibliography from D. through Su: 35 titled references on latent communication, KV/context compression, harness and agent optimization, reasoning training, and multimodal models. |
| [07](wiki/07-references-s-to-z.md) | References S to Z (22 entries from Sun et al. through Zweiger et al.), the AI-usage disclosure, and the opening of Appendix A on hyperparameters. |
| [08](wiki/08-appendix-hyperparameters.md) | Appendix hyperparameters: per-workload reader and encoder configurations, write modes and compression, training stages and updates, and evaluation protocols. |

## Original Source

- Original paper: [arXiv PDF](https://arxiv.org/pdf/2612.15697)
- Local copy: [source/source.md](source/source.md)
