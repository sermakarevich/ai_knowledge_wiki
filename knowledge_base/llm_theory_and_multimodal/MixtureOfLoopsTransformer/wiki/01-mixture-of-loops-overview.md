[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Mixture-of-Loops Transformer — Overview
**In one sentence:** The paper introduces Mixture-of-Loops Transformer (MoLT), whose Mixture-of-Loops Attention (MoLA) uses keys and values as memory for selective reuse across depths and loops, with MoLT-R for expressivity, MoLT-KV for efficiency and single-traversal decoding beyond the training loop horizon, and U-MoLT to balance both.
## Key points
- Looped Transformers reuse shared layers across loops to boost expressivity, but at the cost of efficiency; MoLT rethinks what should be passed as a Transformer loops.
- Mixture-of-Loops Attention (MoLA) uses keys and values (KV) as memory for selective reuse across depths and loops.
- MoLT-R retains the residual stream under loop residual and reads local KV across loops (current-loop and preceding-loop local KV) for expressivity.
- MoLT-KV restarts from embeddings under loop KV and reads current-loop local KV with preceding-loop memory KV at earlier positions (j < t) for efficiency.
- MoLT-KV eliminates same-position cross-loop dependence and, paired with loop forcing for parallel training, unlocks single-traversal Mixture-of-Loops (MoL) decoding beyond the training loop horizon.
- U-shaped MoLT (U-MoLT) separates memory construction (loop KV MoLT Encoder) from prediction readout (causal, cross-only MoLT Decoder) and skips unused decoder traversals without changing predictions.
- In 400B-token pretraining, U-MoLT achieves 1.7× validation cross-entropy token efficiency at 700M and improves 3B MoE 10-domain perplexity by 0.75 and 10-task accuracy by 2.1 percentage points over OLMo3.
---
## Paper header
**Covers:** Title block, authors, arXiv ID (lines 1–9)

| Field | Value from chunk |
|---|---|
| Title | Mixture-of-Loops Transformer |
| Authors | Lianghui Zhu (1,2), Shijie Wang (2), Xinggang Wang (1), Jinze Bai (2), Bo Wang (3), Xiang Bai (1) |
| Affiliations | 1 Huazhong University of Science & Technology, 2 ByteDance Seed, 3 University of Toronto |
| arXiv | arXiv:2611.34923v1 [cs.LG] 25 Nov 2026 |
| Code | https://github.com/hustvl/MoLT |

## MoLT family (Figure 1)
**Covers:** Figure 1 panels (a)–(d) and caption (lines 10–38)

| Panel | Configuration in chunk |
|---|---|
| (a) Loop Model | Residual-loop reference; carries preceding-loop computation through its recurrent state; path: Embedding → Attn Layer(s) → LM head, with loop residual |
| (b) MoLT-R | Loop residual + MoLA; combines loop residual with direct MoLA reads of current-loop and preceding-loop local KV; all-layer MoLA; path includes Attn Layer / MoLA Layer + Local KV |
| (c) MoLT-KV | Loop KV + MoLA; restarts from embeddings and reads preceding-loop memory KV at j < t and current-loop local KV via MoLA; enables single-traversal MoL decoding |
| (d) U-MoLT | MoLT Encoder + MoLT Decoder; pairs a loop KV MoLT Encoder with a causal, cross-only MoLT Decoder; separates memory construction from prediction readout |

Verbatim caption claims:
> "(a) A residual-loop reference carries preceding-loop computation through its recurrent state."
> "(b) MoLT-R combines loop residual with direct MoLA reads of current-loop and preceding-loop local KV for expressivity."
> "(c) MoLT-KV restarts from embeddings and reads preceding-loop memory KV at j < t and current-loop local KV via MoLA for efficiency, enabling single-traversal MoL decoding."
> "(d) U-MoLT pairs a loop KV MoLT Encoder with a causal, cross-only MoLT Decoder, separating memory construction from prediction readout for balanced efficiency and quality."

Note from caption: "MoLT-R, MoLT-KV, and the U-MoLT encoder show all-layer MoLA under their feedback forms. Feed-forward sublayers and normalization are omitted."

## Abstract claims
**Covers:** Abstract paragraph (lines 40–58)

Verbatim core question:
> "What should be passed as a Transformer loops?"

Verbatim mechanism definitions:
> "We introduce Mixture-of-Loops Transformer (MoLT), whose Mixture-of-Loops Attention (MoLA) uses keys and values (KV) as memory for selective reuse across depths and loops."
> "Under loop residual, MoLT-R retains the residual stream and reads local KV across loops for expressivity."
> "Under loop KV, MoLT-KV instead restarts from embeddings and reads current-loop local KV with preceding-loop memory KV at earlier positions for efficiency."
> "MoLT-KV eliminates same-position cross-loop dependence and, paired with loop forcing for parallel training, unlocks single-traversal Mixture-of-Loops (MoL) decoding beyond the training loop horizon."
> "To balance efficiency and quality, we introduce U-shaped MoLT (U-MoLT), which separates memory construction from prediction readout and skips unused decoder traversals without changing predictions."

Reported results (exact numbers from chunk):
- 400B-token pretraining: U-MoLT outperforms OLMo3 across 700M/1.5B dense and 3B MoE models.
- 700M: 1.7× validation cross-entropy (CE) token efficiency.
- 3B MoE: 10-domain perplexity improved by 0.75; 10-task accuracy improved by 2.1 percentage points.
- 100B-token continued pretraining of Qwen3.5-0.8B-Base: U-MoLT adaptation lowers CE on all 11 domains over the matched baseline with 1.4× mean token efficiency.
- Inference: U-MoLT with MoL-Hybrid-2 matches non-looped OLMo3 latency at 996.6 vs. 1,000.6 ms on S-size (∼113M) models.

## Partial results figure (garbled)
**Covers:** Page-2 figure fragment on validation perplexity / accuracy / inference time (lines 61–100)

The chunk tail contains a partially garbled figure with legible latency numbers only; perplexity/accuracy tokens are fragmented and not quoted as facts here except for the readable latency values:

| Config (as labeled in chunk) | Total time (ms) |
|---|---|
| OLMo3 · Fixed 1-loop | 1,000.6 |
| Loop OLMo3 · Fixed 2-loop | 1,974.3 |
| MoLT-R · Fixed 2-loop | 1,976.8 |
| MoLT-KV · Fixed 2-loop | 1,980.1 |
| MoLT-KV · MoL-Hybrid-1 | 989.5 |
| MoLT-KV · MoL-Hybrid-2 | 1,006.6 |
| U-MoLT · Fixed 2-loop | 1,467.5 |

Note: the perplexity/accuracy panel text in this chunk is garbled/OCR-fragmented (e.g. dataset labels C4, MMLU, COPA, ARC-C, ARC-E, SciQ, BoolQ, OpenBookQA appear but values are split across lines) and is covered by chunk 02 per plan.md, so no per-dataset numbers are stated on this page.
**Covers:** Paper header, MoLT family figure and abstract claims
