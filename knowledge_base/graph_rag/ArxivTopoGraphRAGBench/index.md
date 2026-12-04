---
type: index
title: "TopoGraphRAG-Bench: Evaluating Multimodal GraphRAG on Layout-Grounded Evidence Reasoning"
description: "Folder index for TopoGraphRAG-Bench: 2,024 layout-grounded questions over 201 documents testing single-hop, bridge-chain, and synthesis evidence-topology recovery across text-only, page-level visual, and multimodal GraphRAG."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T16:02:44Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2610.09360
  - id: local-copy
    resource: source/source.md
tags: [graph-rag, multimodal-rag, benchmark, evidence-reasoning]
---

# TopoGraphRAG-Bench: Evaluating Multimodal GraphRAG on Layout-Grounded Evidence Reasoning

TopoGraphRAG-Bench tests whether GraphRAG systems recover layout-grounded evidence topology — single-hop grounding, entity-mediated bridge chains, and multi-source synthesis — over 2,024 questions across 201 visually rich documents. Multimodal GraphRAG leads overall but still degrades on cross-modal composition, while text-only and page-level baselines miss fine-grained visual and tabular dependencies. Use this folder to go from the two-minute overview to the validated digest and then the detailed wiki evidence.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, findings, and future directions.
2. Then read [digest](digest.md) (~10 min) for eight verbatim condensations of the wiki pages plus the five-move argument.
3. Then work through the wiki pages in order via the table below, using [questions](questions.md) for retrieval practice, [explainer](explainer.md) for plain-language background, and [critical_thinking](critical_thinking.md) for claims-versus-evidence analysis.

## Read This Folder

- [Summary](summary.md) — two-minute TL;DR and key findings.
- [Digest](digest.md) — ten-minute verbatim condensation of all wiki pages.
- [Explainer](explainer.md) — plain-language walkthrough with jargon decoder.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability.
- [Questions](questions.md) — retrieval-practice questions with answers covering every wiki page.
- [X post draft](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-topographrag-bench-overview.md) | TopoGraphRAG-Bench overview: scale, topologies, gap, and main finding |
| [02](wiki/02-evidence-topologies-and-question-construction.md) | Multi-evidence reasoning topologies and bottom-up question construction with counterfactual validation |
| [03](wiki/03-retrieval-and-generation-tasks-metrics.md) | Retrieval and generation tasks and metrics with main Table 2 results |
| [04](wiki/04-bridge-chain-reasoning-results.md) | Bridge-chain reasoning results across text-only, mixed, and visual-only paths |
| [05](wiki/05-references-and-related-work.md) | References [16]–[32], appendix structure, and baseline indexing and retrieval configurations |
| [06](wiki/06-baseline-configuration-and-efficiency.md) | Baseline configuration and efficiency, topology-enriched reference, and step-coverage reliability |
| [07](wiki/07-additional-experimental-results.md) | Additional experimental results: uncertainty intervals, path-level breakdowns, and UniDoc-Bench extension |
| [08](wiki/08-system-comparison-and-synthesis-results.md) | System comparison and synthesis results, generalizability, bounds, and data use |

## Original Source

- arXiv: [TopoGraphRAG-Bench: Evaluating Multimodal GraphRAG on Layout-Grounded Evidence Reasoning](https://arxiv.org/abs/2610.09360)
- Local copy: [source.md](source/source.md)
