[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Per-domain validation CE trajectories (Figure 7, 700M scale)
**In one sentence:** At 700M scale from 80B to 400B tokens, U-MoLT-700M leads OLMo3-700M on validation cross-entropy (CE) across all 11 domains from 12.6B tokens through 400B tokens, matching the baseline's final CE with 1.4×–2.1× input-token speedup (1.7× overall).
## Key points
- Figure 7 shows per-domain validation CE trajectories from 80B to 400B tokens for OLMo3-700M vs U-MoLT-700M, where lower is better.
- Teal arrows mark where U-MoLT reaches OLMo3's final 400B CE via linear interpolation; gray arrows show the final CE gap; annotated factors report 1.4× to 2.1× input-token speedup across domains.
- At 400B tokens, equal-domain mean CE drops by 0.045, from 2.598 to 2.553, a 4.40% reduction in geometric mean perplexity across the 11 domains.
- Per-domain perplexity reductions range from 3.01% on Stack to 7.15% on WikiText-103.
- Matching OLMo3's final CE yields 1.4–2.1× input-token speedup, or 1.7× overall, reaching 2.0× on WikiText-103 and 2.1× on ICE.
- On 11-domain mean validation CE, U-MoLT matches OLMo3's 400B endpoint at 232.8B tokens, a 1.7× token speedup, or 41.8% fewer tokens.
- With only +1.50% additional parameters (700.53M vs 711.02M), U-MoLT achieves a 1.5× token speedup on smoothed final-loop training CE with a final gap of 0.035.
- 2-loop training costs 2.01× theoretical FLOPs, 1.99× wall-clock runtime (110.1 vs 219.2 hours), 1.99× compute (7,049 vs 14,026 H20 GPU-hours on 64 GPUs), and 1.34× peak active GPU memory (43.6 vs 58.4 GiB).
---
## Figure 7: per-domain validation CE trajectories
> "Figure 7 Per-domain validation CE trajectories at 700M scale from 80B to 400B tokens. Each panel shows validation CE for OLMo3-700M and U-MoLT-700M, where lower is better. Teal arrows mark where U-MoLT reaches OLMo3's final 400B CE via linear interpolation, and gray arrows show the final CE gap. Annotated factors report the resulting input-token speedup, ranging from 1.4× to 2.1× across domains."

> "Fig. 7 and Table 10 report validation CE across all 11 domains. U-MoLT leads across all 11 domains from 12.6B tokens through 400B tokens. At 400B tokens, equal-domain mean CE drops by 0.045, from 2.598 to 2.553, corresponding to a 4.40% reduction in geometric mean perplexity across the 11 domains. Per-domain perplexity reductions range from 3.01% on Stack to 7.15% on WikiText-103. Across domains, matching OLMo3's final CE yields a 1.4–2.1× input-token speedup, or 1.7× overall, reaching 2.0× on WikiText-103 and 2.1× on ICE."

**Covers:** Figure 7 caption and per-domain validation CE summary (80B–400B trajectories; lead from 12.6B through 400B)

## Table 11: 700M / 400B configuration, training cost, and token efficiency
> "Table 11 Configuration, training cost, and token efficiency for the 700M models trained on 400B tokens. Wall-clock runtime and GPU-hours cover the complete 400B-token training run."

| Quantity | OLMo3 baseline | U-MoLT | Ratio / ∆ |
|---|---|---|---|
| Unique trainable parameters | 700.53M | 711.02M | +1.50% |
| Backbone organization | 38L (1 loop) | 19L + 19L (2 loops) | shared weights |
| Block execution (train / eval) | 38 / 38 | 76 / 57 | 2.00× / 1.50× |
| Theoretical training FLOPs (PFLOPs) | 2.446 × 106 | 4.918 × 106 | 2.01× |
| Total wall-clock runtime (hours) | 110.1 | 219.2 | 1.99× |
| Total compute (H20 GPU-hours, 64 GPUs) | 7,049 | 14,026 | 1.99× |
| Peak active GPU memory (GiB) | 43.6 | 58.4 | 1.34× |
| Tokens to match 400B baseline CE | 400.0B | 232.8B (1.7×) | −41.8% |

**Covers:** Table 11 values as listed in chunk

## A.1 Training convergence and compute cost (700M/400B setup)
> "Both models are trained from scratch on a deterministic 400B-token split of OLMo-mix-0625-official with 4,096-token contexts and a 4.19M-token global batch over 95,368 steps."

- Tokenizer / optimization per chunk: Dolma2 tokenizer with padded vocabulary size 100,352 and tied embeddings; AdamW with β1 = 0.9, β2 = 0.95, weight decay 0.1 excluding embeddings, gradient clipping 1.0; learning rate warms up over 2,000 steps to 3 × 10−4 and follows cosine decay to 3 × 10−5.
- OLMo3 baseline: 38-layer dense Transformer with width 1,024, 16 query heads, 8 KV heads, QK normalization, and 700.53M unique parameters.
- U-MoLT: partitions the 38 blocks into a 19-layer encoder and a 19-layer decoder, totaling 711.02M parameters, or +1.50%; runs N = 2 shared-weight loops with sparse MoLA placement at even encoder layers and full-history current-loop depth KV.
- Evaluation execution: "Because validation only uses the final-loop predictions, U-MoLT omits the first-loop decoder during evaluation and executes 57 blocks per token versus 38 in the baseline."
- Token efficiency / compute per chunk: "With only +1.50% additional parameters, U-MoLT achieves a 1.5× token speedup on smoothed final-loop training CE with a final gap of 0.035. On 11-domain mean validation CE, it matches OLMo3's 400B endpoint at 232.8B tokens, yielding a 1.7× token speedup, or 41.8% fewer tokens. In total compute, 2-loop training uses 2.01× theoretical FLOPs, 1.99× wall-clock runtime, and 1.34× peak active GPU memory. Because U-MoLT reaches the baseline's final FLOP budget at 198.9B tokens, midway through the 400B cosine schedule, an exact equal-compute comparison requires a dedicated run decayed to completion at that budget."

**Covers:** A.1 training setup, model sizes, loop/eval execution, and cost/token-efficiency claims

## Note on other text present in this chunk extraction
- The chunk file also contains garbled OCR axis/panel text plus a Figure 8 caption about downstream answer BPB trajectories (11 representative benchmarks, SciQ, SQuAD, MultiPL-E MBPP, SciRIFF, GSM8K, Minerva Math, NaturalQuestions, MBPP, HumanEval; 44 of 55 evaluations improved; mean BPB 1.094 to 1.075; 1.6× token speedup; per-benchmark speedups 1.4×–2.6×), plus A.2 downstream trajectory text and the opening of Section B on loop KV recurrence/loop forcing/efficiency.
- Those Figure 8 / A.2 / Section B passages are preserved in the chunk but belong to neighboring chunks, so they are noted here and not treated as Figure 7 claims.

**Covers:** chunk lines on Figure 8 caption/OCR, A.2 downstream answer-likelihood trajectories, and Section B intro (noted as out-of-scope carryover)
