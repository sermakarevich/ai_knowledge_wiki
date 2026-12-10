> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix B: Additional Evaluation & Ablation Tables
**In one sentence:** Appendix B reports full zero-shot language-modeling results at ~400M/800M/2B scales, specifies fully-recurrent recall baselines, and shows the approximation-loss sampling choice (|Q| = 10) preserves ~89% compression and ~12.6 PPL while |Q| = 0 collapses retrieval.
## Key points
- Table 17 follows the conventions of §5 and reports zero-shot language-modeling results at every scale (~400M/15B tokens, ~800M/32B tokens, ~2B/200B tokens) over LMB perplexity plus PIQA, Hella., Wino., ARC-e, ARC-c and their mean Avg.
- At ~400M scale, Transformer w. Gate (FoX) reaches 42.1 Avg. vs 41.7 for w. RoPE, while Mamba-2 reaches 43.1 Avg. and GDN reaches 42.4 Avg.; State/Total memory is 12.9M numel for GLA/Mamba-2/GDN vs 100.7–103.8M KV Cache for Transformers.
- At ~800M scale, Transformer w. Gate (FoX) reaches 46.2 Avg. vs 44.9 for w. RoPE, matching GDN at 46.2 Avg. and Mamba-2 at 46.1 Avg.; LMB ppl ranges 18.6–25.3 for Transformers vs 21.3–24.6 for SSMs.
- At ~2B scale (reported rows only), Transformer w. RoPE has LMB ppl 9.4 and 52.7 Avg., w. NoPE has 16.6 ppl and 49.7 Avg., and w. Gate (FoX) has 10.2 ppl and 53.9 Avg. with 74.0 Hella. and 62.2 ARC-e.
- Table 18 compares Ark with fully recurrent baselines on the recall tasks of Table 1 (SWDE, FDA, SQuAD, NIAH-1/2/3 at 2k/4k/8k), with GLA and GDN baselines using the expanded configurations of Raven (Appendix A) and State including their convolution caches; the chunk parse contains only the table header, no data rows.
- Varying |Q|, the number of query positions drawn with replacement per sequence for the approximation loss: for |Q| ≥ 1 realized compression (89.25–89.66%) and PPL (12.63–12.65) barely change while recall varies without monotone trend (e.g., FDA 63.2–71.9), so the paper uses |Q| = 10 to keep the approximation loss cheap.
- With |Q| = 0 the router compresses 99.76% of entries and retrieval collapses, and Table 8 compares which projections receive LoRA, where convolution is applied, and LoRA's placement and branch scope as discussed in Section 6.
---
**Covers:** Appendix B, Sections B.1–B.2 (chunk pp. 30–31): additional evaluation tables and additional ablation details
## B.1 Additional evaluation tables
**Covers:** Section B.1 (chunk p. 30): Tables 17–18 conventions and results

> "Tables follow the conventions of §5. Table 17 reports zero-shot language-modeling results at every scale. Table 18 compares Ark with fully recurrent baselines on the recall tasks of Table 1."

Table 17 — Zero-shot results for ~400M (15B tokens), ~800M (32B tokens), and ~2B (200B tokens) models (Avg. is mean over the five commonsense tasks; for fully recurrent baselines, State includes recurrent and convolution caches; task details in Appendix A.2):

| Scale / Model | # Params (M) | State numel (M) | KV Cache | Total | LMB. ppl↓ | PIQA acc↑ | Hella. acc↑ | Wino. acc↑ | ARC-e acc↑ | ARC-c acc↑ | Avg. acc↑ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ~400M / 15B tokens — Transformer w. RoPE | 340 | 0 | 100.7 | 100.7 | 42.0 | 31.0 | 64.4 | 30.2 | 51.0 | 44.3 | 18.7 / 41.7 (parse order as listed) |
| ~400M — Transformer w. Gate (FoX) | 376 | 0 | 103.8 | 103.8 | 48.1 | 30.6 | 64.9 | 30.7 | 51.1 | 44.7 | 18.9 / 42.1 (parse order as listed) |
| ~400M — GLA | 475 | 12.9 | 0 | 12.9 | 42.1 | 30.7 | 64.4 | 30.1 | 52.7 | 43.8 | 19.6 / 42.1 (parse order as listed) |
| ~400M — Mamba-2 | 382 | 12.9 | 0 | 12.9 | 43.0 | 29.9 | 65.0 | 31.5 | 51.2 | 47.5 | 20.5 / 43.1 (parse order as listed) |
| ~400M — GDN | 475 | 12.9 | 0 | 12.9 | 40.1 | 31.6 | 65.6 | 31.4 | 50.2 | 45.7 | 19.3 / 42.4 (parse order as listed) |
| ~800M / 32B tokens — Transformer w. RoPE | 693 | 0 | 151.0 | 151.0 | 18.6 | 41.4 | 66.3 | 34.3 | 52.2 | 49.9 | 21.9 / 44.9 (parse order as listed) |
| ~800M — Transformer w. Gate (FoX) | 694 | 0 | 155.7 | 155.7 | 25.3 | 42.1 | 68.4 | 35.6 | 53.1 | 51.2 | 22.6 / 46.2 (parse order as listed) |
| ~800M — GLA | 892 | 16.9 | 0 | 16.9 | 23.6 | 38.3 | 67.0 | 33.4 | 52.4 | 48.5 | 21.3 / 44.5 (parse order as listed) |
| ~800M — Mamba-2 | 711 | 17.1 | 0 | 17.1 | 24.6 | 36.0 | 68.1 | 35.4 | 52.6 | 52.3 | 22.3 / 46.1 (parse order as listed) |
| ~800M — GDN | 892 | 16.9 | 0 | 16.9 | 21.3 | 39.4 | 68.1 | 35.2 | 53.0 | 52.5 | 22.1 / 46.2 (parse order as listed) |
| ~2B / 200B tokens — Transformer w. RoPE | 2091 | 0 | 234.9 | 234.9 | 9.4 | 54.5 | 73.3 | 45.1 | 59.0 | 60.8 | 25.4 / 52.7 (parse order as listed) |
| ~2B — Transformer w. NoPE | 2091 | 0 | 234.9 | 234.9 | 16.6 | 45.1 | 70.1 | 42.2 | 54.1 | 55.8 | 26.2 / 49.7 (parse order as listed) |
| ~2B — Transformer w. Gate (FoX) | 2092 | 0 | 239.5 | 239.5 | 10.2 | 53.0 | 74.0 | 45.6 | 59.6 | 62.2 | 28.0 / 53.9 (parse order as listed) |

Note on column order: the chunk header lists columns as Model, # Params (M), State numel (M), KV Cache, Total, LMB. ppl↓, PIQA acc↑, Hella. acc↑, Wino. acc↑, ARC-e acc↑, ARC-c acc↑, Avg. acc↑, but each data row parses with one extra leading number (e.g. 42.0 before 31.0 for the 400M RoPE row); values above preserve the parsed row order verbatim without reassigning which number belongs to LMB. vs PIQA.

Table 18 — Retrieval accuracy of fully recurrent baselines:

> "Table 18: Retrieval accuracy of fully recurrent baselines. Same tasks and memory accounting as Table 1, whose Ark rows are repeated for reference. The GLA and GDN baselines use the expanded configurations of Raven (Appendix A); State includes their convolution caches."

- Header present in chunk: Model, # Params (M), State numel (M), KV Cache, Total, Recall tasks SWDE / FDA / SQuAD, NIAH-1 (2k/4k/8k), NIAH-2 (2k/4k/8k), NIAH-3 (2k/4k/8k); scale subheads ~400M / 15B tokens and ~800M / 32B tokens appear with no data rows in the parsed chunk text.
## B.2 Additional ablation details
**Covers:** Section B.2 (chunk p. 31): number of sampled query positions and block architecture

Number of sampled query positions (Table 10):

> "Table 10 varies |Q|, the number of query positions drawn with replacement per sequence for the approximation loss. For |Q| ≥ 1, realized compression (89.25–89.66%) and PPL (12.63–12.65) barely change, while recall varies without a monotone trend (e.g., FDA 63.2–71.9). With |Q| = 0, the router compresses 99.76% of entries and retrieval collapses. We therefore use |Q| = 10, which keeps the approximation loss cheap."

Block architecture (Table 8):

> "Table 8 compares which projections receive LoRA, where convolution is applied, and LoRA's placement and branch scope, as discussed in Section 6."

- No Table 8 numbers appear in this chunk; the chunk only states what Table 8 compares and defers discussion to Section 6.
