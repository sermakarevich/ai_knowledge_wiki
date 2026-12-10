---
type: index
title: Not Every Token Deserves Softmax — Folder Index
description: Index for the Attention Routing Kernels (Ark) distillation folder: per-entry routing between KV cache and recurrent state for Transformer-class recall at ~10% memory.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:40:13Z
sources:
- id: original
  resource: https://arxiv.org/pdf/2612.06276
- id: local-copy
  resource: source/source.md
tags:
- attention-routing
- kv-cache-compression
- linear-attention
- long-context-inference
---

# Not Every Token Deserves Softmax

Attention Routing Kernels (Ark) route each token in each KV group of each layer to either a KV cache (softmax kernel) or a recurrent state (linear kernel), keeping Transformer-class recall at about one-tenth of KV memory. This folder distills the paper into a summary, three reading levels, and thirteen wiki pages. Start with the summary, then go as deep as you need.

## How to work through this

- Summary (~2 min): the one-page TL;DR, key ideas, and findings in [summary](summary.md).
- Beginner (~5 min): plain-words version with every term defined in [beginner](beginner.md).
- Intermediate (~10 min): problem, mechanism, evidence, and how to apply it in [intermediate](intermediate.md).
- Expert (~10 min): claims vs. evidence, novelty, weaknesses, and verdict in [expert](expert.md).
- Wiki pages: section-by-section deep dives listed in the table below, in paper order.

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, problem, ideas, findings, directions.
- [Beginner](beginner.md) — plain-words explanation with jargon decoder.
- [Intermediate](intermediate.md) — problem, ideas, mechanism, evidence, application.
- [Expert](expert.md) — claims vs. evidence, novelty, blind spots, verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview-ark-routing.md) | Paper overview and Ark routing idea (Abstract, p. 1) |
| [02](wiki/02-background-softmax-vs-linear.md) | Background: softmax vs linear kernels, shared decay, costs (§2) |
| [03](wiki/03-ark-token-routing-router.md) | Per-entry routing, router training, block design (§3) |
| [04](wiki/04-efficient-computation-packed-linear.md) | Exact split: packed attention + chunkwise recurrence (§4) |
| [05](wiki/05-empirical-validation-results.md) | Recall, QA, LM, eviction, throughput results (§5) |
| [06](wiki/06-design-ablations.md) | Feature maps, norms, adapters, decay, router, routing (§6) |
| [07](wiki/07-related-work.md) | Related work: SSMs, hybrids, sparsity, eviction (§8) |
| [08](wiki/08-references.md) | Bibliography of cited works |
| [09](wiki/09-appendix-experimental-details.md) | Training recipes, eval protocol, memory accounting (App. A) |
| [10](wiki/10-appendix-evaluation-tables.md) | Extra LM and ablation tables (App. B) |
| [11](wiki/11-appendix-implementation-details.md) | Branch split, prefill/decode, memory model (App. C.1–C.3) |
| [12](wiki/12-appendix-algorithms-pseudocode.md) | Prefill/decode pseudocode, Merge primitive (App. C.4–C.6) |
| [13](wiki/13-appendix-log-derivations.md) | Log-space notes and decode access model (App. tail, C.7) |

## Original Source

- [Paper PDF (arXiv)](https://arxiv.org/pdf/2612.06276)
- [Local copy](source/source.md)
