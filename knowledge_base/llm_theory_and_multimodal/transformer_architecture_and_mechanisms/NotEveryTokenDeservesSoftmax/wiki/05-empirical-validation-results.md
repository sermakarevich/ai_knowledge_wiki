> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 5 Empirical Validation
**In one sentence:** Ark matches Transformers and hybrids on recall, QA, and language modeling while storing only ~10% of KV entries, beating inference-time eviction at equal memory and decoding up to 3.8× faster at long context.
## Key points
- Setup trains ~400M/24-layer (15B tokens), ~800M/24-layer (32B tokens), and ~2B/28-layer (200B tokens) models from scratch on SlimPajama; Ark uses the same grouped-query layout as the Transformer at each scale with 10% KV-retention target and the simplest decay (single scalar data-dependent gate vs GLA per-channel decay and GDN delta-rule update).
- On recall (Table 1), Ark is competitive with 1:6 hybrids while storing 25–42% fewer elements; its main gap is hardest needles at long context where GDN 1:6 leads, hypothesized to stem from GDN's richer decay rather than memory budget.
- On the extended 2B RULER/BABILong suite at 2K–8K with the smallest footprint (25.3M total elements vs 234.9M Transformer), Ark is best on several aggregation/QA tasks (e.g., CWE 59.3/59.4/60.3, QA-Sq 42.6/38.6/30.3) while GDN 1:4 leads multi-item NIAH (e.g., NIAH-MK2 97.8/93.8/84.4 vs Ark 50.2/33.0/15.6).
- On open-book document QA (TriviaQA, DROP, NQ@512/1024/2048), Ark averages 39.5 vs 40.9 for best GDN 1:6 (within 1.4 points) and ahead of both GLA hybrids and NoPE/FoX Transformers, with the smallest footprint (25.3M).
- On zero-shot language modeling at 2B, Ark preserves quality with about a tenth of a Transformer's KV cache (within one point of best at every scale, exceeding RoPE Transformer at 2B) and stays within one point of GDN 1:4 while storing 45% fewer elements; forcing every entry into recurrent state retains 94–101% on these tasks.
- Against training-free eviction (StreamingLLM, H2O, SnapKV, AdaKV) at equal memory, Ark beats even the per-task best policy on nearly every task (e.g., 800M FDA 81.3 vs 41.9; 2B NIAH-3 8K 88.4 vs 37) because eviction discards entries chosen by a full-cache-trained model while Ark learns retention and compresses the rest into recurrent state.
- Throughput on one H100 (2B, batch 8, 256 generated tokens, BF16) is memory-bound in decode and compute-bound in prefill: Ark decodes faster at every prompt length (3.8× full attention with FlashAttention-4 and 1.8× GLA 1:4 hybrid at 64K) and first outpaces full attention in prefill at 8K, reaching 1.98× full attention and 1.20× GLA hybrid at 64K.
---
## Setup and table conventions
**Covers:** §5, p. 12

> "Ark stores a fraction of entries in the KV cache, so the central question is whether this saving costs quality, and whether it speeds up inference. We show that Ark is competitive with Transformers and hybrids on recall and language modeling and outperforms KV eviction at equal memory (§5.1), and that its smaller footprint makes it faster at long context (§5.2)."

- Hybrid baselines use 1:4 and 1:6 attention-to-recurrent ratios; each model's memory is reported rather than equalized.
- Scores are accuracy (%), with *contains* matching for extraction, QA, and retrieval; memory columns count millions of stored elements (recurrent state plus KV cache) at 8K context.
- Bold and underlining mark best and second-best per column.

## 5.1 Quality–Memory Trade-off — recall across scales (Table 1)
**Covers:** §5.1, Table 1, p. 12

Ark is competitive with 1:6 hybrids on SWDE/FDA/SQuAD and NIAH-1/2/3 (2K/4K/8K) while storing 25–42% fewer elements; GDN 1:6 leads on hardest long-context needles. Detailed numbers are in the source table figures:

![Table 1, 400M / 15B tokens](images/source-p12-1.png)

![Table 1, 800M / 32B tokens](images/source-p12-2.png)

![Table 1, 2B / 200B tokens](images/source-p12-3.png)

> "We hypothesize that this gap stems from GDN's richer decay rather than from Ark's memory budget, and that pairing routing with richer decays would close it."

## 5.1 Synthetic long-context tasks (Tables 2 and 3)
**Covers:** §5.1, Tables 2–3, pp. 12–13

Extended 2B suite from RULER and BABILong (multi-key/multi-value/multi-query needles, multi-hop tracing, aggregation, QA at 2K–8K).

Table 2 — RULER tracking, aggregation, QA, and BABILong (~2B / 200B tokens). VT: variable tracking; CWE/FWE: common/frequent-word extraction; QA-Sq/QA-Hp: SQuAD/HotpotQA-based QA:

| Model | #Params (M) | State (M) | KV Cache (M) | Total (M) | VT 2k/4k/8k | CWE 2k/4k/8k | FWE 2k/4k/8k | QA-Sq 2k/4k/8k | QA-Hp 2k/4k/8k | BABILong 2k/4k/8k |
|---|---|---|---|---|---|---|---|---|---|---|
| Transformer w. RoPE | 2091 | 0 | 234.9 | 234.9 | 79.0/3.1/11.0 | 27.5/46.7/12.2 | 58.3/22.7/3.2 | 36.0/34.2/28.4 | 32.6/30.6/30.8 | 29.2/21.6/7.1 |
| Transformer w. NoPE | 2091 | 0 | 234.9 | 234.9 | 60.2/55.4/53.6 | 38.6/37.0/16.9 | 55.5/49.3/49.7 | 33.7/30.7/26.7 | 30.8/27.2/27.6 | 31.9/23.0/15.4 |
| Transformer w. Gate (FoX) | 2092 | 0 | 239.5 | 239.5 | 56.6/47.7/25.2 | 27.3/46.3/23.5 | 29.2/3.1/0.0 | 32.3/35.4/25.8 | 30.6/32.4/28.4 | 34.2/27.1/20.6 |
| GLA 1:4 | 2344 | 3.8 | 41.9 | 45.7 | 19.5/3.0/4.6 | 40.1/34.5/8.7 | 46.9/44.5/41.0 | 31.9/29.5/21.0 | 28.8/25.2/22.4 | 25.8/13.1/3.7 |
| GDN 1:4 | 2335 | 3.8 | 41.9 | 45.7 | 47.3/36.2/17.1 | 30.2/53.9/28.6 | 32.1/20.5/19.3 | 38.0/36.6/29.1 | 33.0/31.6/28.2 | 34.8/28.0/19.1 |
| GLA 1:6 | 2344 | 3.9 | 33.6 | 37.5 | 3.5/1.2/0.0 | 32.1/27.9/3.4 | 36.3/16.0/6.9 | 34.7/34.8/23.5 | 28.4/28.0/25.4 | 22.4/14.5/4.0 |
| GDN 1:6 | 2345 | 3.9 | 33.6 | 37.5 | 18.6/22.9/24.8 | 38.9/60.0/35.9 | 51.3/41.3/44.7 | 30.8/31.9/26.6 | 28.6/27.8/31.6 | 34.4/25.7/18.0 |
| Ark | 2275 | 1.8 | 23.5 | 25.3 | 59.2/62.4/45.4 | 29.1/50.7/27.9 | 59.3/59.4/60.3 | 42.6/38.6/30.3 | 35.4/34.8/30.4 | 35.7/30.9/23.8 |

Table 3 — RULER NIAH accuracy (~2B). MK/MV/MQ: multi-key, multi-value, multi-query needles:

| Model | Total (M) | NIAH-MK1 2k/4k/8k | NIAH-MK2 2k/4k/8k | NIAH-MK3 2k/4k/8k | NIAH-MV 2k/4k/8k | NIAH-MQ 2k/4k/8k |
|---|---|---|---|---|---|---|
| Transformer w. RoPE | 234.9 | 91.2/88.6/66.0 | 65.4/35.6/14.6 | 21.2/17.0/7.2 | 86.0/56.2/31.6 | 84.9/68.2/43.3 |
| Transformer w. NoPE | 234.9 | 99.8/95.4/95.4 | 86.6/68.6/46.2 | 52.8/45.0/34.4 | 77.0/63.2/47.8 | 73.9/63.3/57.9 |
| Transformer w. Gate (FoX) | 239.5 | 87.0/80.4/66.6 | 80.8/59.0/26.4 | 44.2/46.6/30.8 | 72.3/76.3/60.5 | 62.2/75.2/68.3 |
| GLA 1:4 | 45.7 | 66.6/73.0/50.8 | 44.4/34.4/12.6 | 32.0/29.2/11.0 | 78.4/38.8/26.8 | 84.5/57.2/32.5 |
| GDN 1:4 | 45.7 | 93.0/92.8/81.0 | 97.8/93.8/84.4 | 49.2/50.4/36.6 | 96.0/86.4/75.8 | 96.4/92.0/83.9 |
| GLA 1:6 | 37.5 | 87.6/80.2/60.4 | 51.8/28.4/10.2 | 14.4/10.8/0.8 | 36.6/23.1/20.7 | 59.5/34.8/23.2 |
| GDN 1:6 | 37.5 | 95.6/92.4/74.0 | 72.0/48.2/22.8 | 57.4/55.4/33.8 | 91.4/85.0/54.8 | 89.2/80.7/56.7 |
| Ark (1.8 + 23.5 = 25.3) | 25.3 | 98.0/94.2/87.6 | 50.2/33.0/15.6 | 58.0/55.5/27.8 | 92.9/88.2/41.5 | 87.1/81.2/75.0 |

> "Ark uses the simplest decay among these models, a single scalar gate, whereas GLA uses a per-channel decay and GDN a delta-rule update. We hypothesize that GDN's lead on the harder needles stems from this richer decay rather than from Ark's memory budget."

## 5.1 Document QA (Table 4)
**Covers:** §5.1, Table 4, p. 13

QA over real documents (TriviaQA, DROP, Natural Questions truncated to 512–2048 tokens); answer is in the document, testing reading comprehension rather than search through distractors.

| Model (~2B/200B) | State | KV Cache | Total | TriviaQA | DROP | NQ@512 | NQ@1024 | NQ@2048 | Avg. |
|---|---|---|---|---|---|---|---|---|---|
| Transformer w. RoPE (2091M) | 0 | 234.9 | 234.9 | 64.5 | 25.3 | 33.2 | 31.9 | 29.5 | 40.4 |
| Transformer w. NoPE | 0 | 234.9 | 234.9 | 59.2 | 21.5 | 29.1 | 27.3 | 27.9 | 36.3 |
| Transformer w. Gate (FoX) | 0 | 239.5 | 239.5 | 63.8 | 20.9 | 31.7 | 32.3 | 31.7 | 38.9 |
| GLA 1:4 | 3.8 | 41.9 | 45.7 | 60.1 | 21.1 | 28.8 | 28.2 | 25.8 | 36.3 |
| GDN 1:4 | 3.8 | 41.9 | 45.7 | 64.9 | 25.4 | 32.0 | 31.2 | 31.6 | 40.6 |
| GLA 1:6 | 3.9 | 33.6 | 37.5 | 60.8 | 22.9 | 29.6 | 28.0 | 25.4 | 37.1 |
| GDN 1:6 | 3.9 | 33.6 | 37.5 | 63.4 | 24.8 | 35.6 | 33.5 | 34.1 | 40.9 |
| Ark (2275M) | 1.8 | 23.5 | 25.3 | 63.4 | 23.5 | 32.2 | 31.7 | 31.3 | 39.5 |

Avg. is mean over TriviaQA, DROP, and NQ with NQ first averaged over three lengths.

## 5.1 Language modeling (Table 5)
**Covers:** §5.1, Table 5, p. 13

Ark preserves language-modeling quality with about a tenth of a Transformer's KV cache; zero-shot average within one point of best at every scale, exceeding RoPE Transformer at 2B; outperforms both GLA hybrids and within one point of GDN 1:4 while storing 45% fewer elements. Commonsense tasks depend little on retrieval and can be solved by small recurrent state, whose quality depends mainly on decay; forcing every entry into recurrent state retains 94–101% (§7.1). Chunk text preserves only the Transformer rows of Table 5:

| Model (~2B/200B) | State | KV Cache | Total | LMB. ppl↓ | PIQA | Hella. | Wino. | ARC-e | ARC-c | Avg. |
|---|---|---|---|---|---|---|---|---|---|---|
| Transformer w. RoPE | 0 | 234.9 | 234.9 | 9.4 | 54.5 | 73.3 | 45.1 | 59.0 | 60.8 | 25.4 / 52.7* |
| Transformer w. NoPE | 0 | 234.9 | 234.9 | 16.6 | 45.1 | 70.1 | 42.2 | 54.1 | 55.8 | 26.2 / 49.7* |
| Transformer w. Gate (FoX) | 0 | 239.5 | 239.5 | 10.2 | 53.0 | 74.0 | 45.6 | 59.6 | 62.2 | 28.0 / 53.9* |

\*Avg. is mean of the five commonsense tasks; chunk parsing shows an extra leading value (25.4/26.2/28.0) before the Avg. column — transcribed as printed.

## 5.1 Learned routing vs. inference-time eviction (Table 6)
**Covers:** §5.1, Table 6, p. 14

Four training-free policies applied to full-cache Transformers at equal memory: StreamingLLM (sinks + recent window), H2O (most accumulated attention), SnapKV (attention from recent observation window), AdaKV (per-head budget). Best eviction is the per-task best policy (upper bound no single policy attains); baselines receive at least Ark's memory.

| Scale | Method | Memory (M elems.) | SWDE | FDA | NIAH-1 2K/4K | NIAH-2 2K/4K | NIAH-3 2K/4K |
|---|---|---|---|---|---|---|---|
| 400M | Best eviction | 10.5 | 50.4 | 31.6 | 97/23 | 90/24 | 46/8 |
| 400M | Ark | 10.5 | 53.8 | 71.9 | 100/100 | 100/89.9 | 70.1/81.8 |
| 800M | Best eviction | 15.7 | 59.5 | 41.9 | 100/98 | 94/46 | 50/25 |
| 800M | Ark | 15.7 | 65.1 | 81.3 | 100/100 | 100/100 | 99.8/99.6 |
| 2B | Best eviction | 25.3 | 78.8 | 71.1 | 100/100 | 100/96 | 100/37 |
| 2B | Ark | 25.3 | 78.0 | 79.5 | 100/100 | 100/100 | 92.2/88.4 |

> "Eviction discards entries chosen by a model trained with a full cache; Ark instead learns during training which entries to retain and compresses the rest into the recurrent state."

## 5.2 Throughput Comparison
**Covers:** §5.2, Figure 7, pp. 14–15

> "A smaller memory footprint matters only if it translates into speed."

2B models on one H100 vs full attention with FlashAttention-4 and GLA 1:4 hybrid (faster hybrid family, stronger speed baseline). Decode (batch 8, 256 generated tokens, BF16): each step bound by memory traffic; Ark reads only retained entries plus fixed-size recurrent state, so faster at every prompt length — 3.8× over full attention and 1.8× over GLA hybrid at 64K. Prefill: on short prompts attention is small share and FlashAttention-4 kernels win (full attention fastest, GLA hybrid trails); as prompts grow quadratic attention dominates and Ark's reduced pairwise work takes over — first outpaces full attention at 8K in batch-8 sweep, reaching 1.98× full attention and 1.20× GLA hybrid at 64K; Ark outpaces GLA hybrid at every measured prompt length.

![2B decode and prefill throughput, decode panels](images/source-p15-1.png)

![2B decode and prefill throughput, decode vs generation length](images/source-p15-2.png)

![2B decode and prefill throughput, prefill vs batch size](images/source-p15-3.png)

![2B decode and prefill throughput, prefill vs prompt length](images/source-p15-4.png)

Figure 7: 2B decode and prefill throughput. Top: decode throughput as prompt length varies (left; batch 8, 256 generated tokens) and as generation length varies (right; batch 8, 4K prompt). Bottom: prefill throughput as batch size varies (left; 16K prompt) and as prompt length varies (right; batch 8). Rates are generated tokens/s above and prompt tokens/s below, measured over whole batch. Ark-2B at 10% target retention vs full attention with FlashAttention-4 and Hybrid GLA 1:4 (width-4 short convolutions in recurrent layers) on one H100. Two prefill panels use separate sweeps, both with FlashAttention-4 in hybrid attention layers.
