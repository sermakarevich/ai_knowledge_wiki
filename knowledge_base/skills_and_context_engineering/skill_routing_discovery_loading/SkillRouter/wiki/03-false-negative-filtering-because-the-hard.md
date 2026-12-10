> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# False Negative Filtering, Cross-Encoder Reranking, and Key Ablations
**In one sentence:** Hard negatives mined from an overlapping skill pool contain functional duplicates that must be removed by a three-layer false-negative filter (+4.0pp Hit@1), and combined with listwise cross-encoder reranking (+30.7pp over pointwise) this lets the tuned compact 1.2B pipeline reach 74.0% Hit@1, beating the 16B base pipeline.
## Key points
- Hard negatives mined from a pool where the same capability is independently implemented under different names inevitably include functionally equivalent skills, so treating them as negatives corrupts the contrastive signal.
- A three-layer filter — name deduplication, body-text trigram Jaccard > 0.6, and embedding similarity > 0.92 — removes ~10% of mined negatives and contributes +4.0pp Hit@1 (+3.1pp MRR@10) to the encoder.
- The reranker is a fine-tuned Qwen3-Rank-0.6B scoring each query–skill pair on flattened all-field text, trained on 32,283 candidate lists of 20 skills with binary labels retrieved by SR-Emb-0.6B, with the same false-negative filtering applied.
- Listwise cross-entropy (not pointwise classification) is essential for reranking because the top-20 candidates are all topically plausible: listwise reaches 74.0% Hit@1 vs 43.3% pointwise, a +30.7pp gap.
- Inference pre-embeds skills offline so a live query needs one encoder forward pass plus ANN search plus reranking of 20 candidates; K=20 was selected by sweep over {10, 20, 50}.
- SR-Emb-0.6B reaches 65.3% average Hit@1 (+9.3pp over Qwen3-Emb-0.6B base) and 75.4% R@20, edging past Qwen3-Emb-8B (64.0% Hit@1, 72.6% R@20) despite a 13× parameter gap.
- The primary 1.2B pipeline (SR-Emb-0.6B × SR-Rank-0.6B) reaches 74.0% average Hit@1 vs 68.0% for the 16B base pipeline, with +8.0pp Easy / +4.0pp Hard gains, 5.8× lower latency and 15.8% less GPU memory; the 8B-component scaling variant reaches 76.0%.
---
## False negative filtering
The chunk states the mechanism verbatim:
> "Because the hard negatives above are mined from a pool where the same capability is often independently implemented by different authors under different names, the mined candidate set inevitably includes skills that are functionally equivalent to the ground truth. Treating these as negatives corrupts the contrastive signal."
- Three-layer filter: name deduplication, body-text overlap (trigram Jaccard > 0.6), and embedding similarity (> 0.92), removing approximately 10% of mined negatives.
- Filtering contributes +4.0pp Hit@1 (Section 5.3; Table 6: clean .653 vs raw .613); full mining/filtering details in Appendix F.
## Cross-encoder reranking
- Retriever supplies top-20 candidates to fine-tuned Qwen3-Rank-0.6B, scoring each query–skill pair on flattened all-field skill text.
- Training: 32,283 candidate lists retrieved by SR-Emb-0.6B, each with 20 skills and binary relevance labels; same false-negative filtering pipeline as encoder stage applied.
- Listwise cross-entropy rather than pointwise binary classification, because after narrowing to 20 candidates the remaining skills are often all topically plausible, so the reranker must compare candidates against one another.
- Listwise outperforms pointwise by 30.7pp Hit@1 (74.0% vs 43.3%).
## Implementation details
- Both models trained on a single GPU; at inference skills are pre-embedded offline, so a live query = one encoder forward pass + approximate nearest-neighbor search + reranking of 20 candidates.
- Encoder handles large-pool recall; reranker spends all-field capacity on fine-grained distinctions among similar candidates.
- Caps: encoder query / description / body = 1,500 / 300 / 2,500 characters with 2,048-token maximum; reranker description / body = 500 / 2,000 characters with 4,096-token maximum.
- Both train one epoch with AdamW on a single 96GB GPU; learning rates 2×10−5 (encoder) and 1×10−5 (reranker).
- K sweep over {10, 20, 50} selects K=20: matches or exceeds alternatives on both tiers while retaining candidate coverage; templates in Appendix G, top-K ablation in Appendix H.
## Experiments — setup
- Primary evaluation: 75 core queries over ~80K skill pool, Easy and Hard tiers averaged unless noted; supplementary benchmark in Section 5.4 for generalization.
- Primary metric Hit@1, secondary MRR@10; multi-skill queries add Recall@K and FC@10 (R@10 main shortlist-coverage, FC@10 stricter full-coverage); all main-result models use all-field inputs; rerankers operate on encoder top-20 unless stated.
- Input formats: all-field (name + description + body) vs nd (name+description only); tuned models in main tables use all-field.
- Encoder baselines: BM25; E5-Large-v2, GTE-Large-v1.5, BGE-Large-v1.5; Qwen3-Emb-0.6B/8B, NV-Embed-v2; OpenAI text-embedding-3-large, Gemini gemini-embedding-001.
- Reranker baselines: Qwen3 base rerankers and listwise LLM-as-judge, all on encoder top-20; own systems SR-Emb-0.6B / SR-Rank-0.6B (primary 1.2B) plus 8B-component scaling variants.

| Model | Params | E-Hit@1 | H-Hit@1 | A-Hit@1 | A-MRR@10 | A-R@20 |
|---|---|---|---|---|---|---|
| BM25 | – | .347 | .280 | .314 | .365 | .365 |
| BGE-Large-v1.5 | 335M | .613 | .587 | .600 | .653 | .668 |
| gemini-embedding-001 | – | .613 | .560 | .587 | .650 | .687 |
| text-embedding-3-large | – | .640 | .600 | .620 | .658 | .664 |
| Qwen3-Emb-0.6B | 0.6B | .587 | .533 | .560 | .638 | .637 |
| Qwen3-Emb-8B | 8B | .653 | .627 | .640 | .698 | .726 |
| SR-Emb-0.6B | 0.6B | .667 | .640 | .653 | .723 | .754 |
| SR-Emb-8B | 8B | .693 | .667 | .680 | .731 | .777 |

Table 3: Encoder-only retrieval on 80K benchmark; tuned 0.6B encoder outperforms 13× larger base encoder. E/H/A = Easy/Hard/Average.
## Experiments — main results
- Fine-tuning beats scale: SR-Emb-0.6B 65.3% avg Hit@1 = +9.3pp over same-size Qwen3-Emb-0.6B, edging past Qwen3-Emb-8B at 64.0% despite 13× gap.
- Retriever headroom: SR-Emb-0.6B 75.4% avg R@20 vs Qwen3-Emb-8B 72.6%; reranking only helps when the correct skill enters the candidate set.

| Encoder | Reranker | E-Hit@1 | H-Hit@1 | A-Hit@1 | A-MRR@10 | A-R@10 |
|---|---|---|---|---|---|---|
| Qwen3-Emb-0.6B | Qwen3-Rank-0.6B | .653 | .627 | .640 | .684 | .604 |
| Qwen3-Emb-8B | Qwen3-Rank-0.6B | .613 | .547 | .580 | .672 | .694 |
| Qwen3-Emb-8B | Qwen3-Rank-8B | .680 | .680 | .680 | .745 | .692 |
| SR-Emb-0.6B | Qwen3-Rank-0.6B | .720 | .693 | .707 | .769 | .724 |
| SR-Emb-0.6B | Qwen3-Rank-8B | .720 | .707 | .714 | .776 | .727 |
| SR-Emb-0.6B | SR-Rank-0.6B | .760 | .720 | .740 | .791 | .704 |
| SR-Emb-8B | SR-Rank-8B | .787 | .733 | .760 | .808 | .719 |

Table 4: End-to-end retrieve-and-rerank (top-20); compact 1.2B tuned pipeline highest Hit@1 among non-scaling configs, exceeding 16B base pipeline at 13× fewer parameters.

| Pipeline | Single Hit@1 | Single R@10 | Single FC@10 | Multi Hit@1 | Multi R@10 | Multi FC@10 |
|---|---|---|---|---|---|---|
| Qwen3-Emb-0.6B × Qwen3-Rank-0.6B | .625 | .708 | .708 | .647 | .556 | .324 |
| Qwen3-Emb-8B × Qwen3-Rank-8B | .667 | .812 | .812 | .686 | .636 | .382 |
| SR-Emb-0.6B × SR-Rank-0.6B | .729 | .875 | .875 | .745 | .624 | .353 |

Table 5: Single- vs multi-skill calibration; Hit@1 top-1 routing, R@10 shortlist coverage, FC@10 strict full coverage.
- Compact pipeline: 74.0% avg Hit@1 vs 68.0% strongest 16B base pipeline; +10.0pp over same-size 1.2B base, +8.7pp over encoder-only with same tuned encoder; Easy +8.0pp, Hard +4.0pp; 5.8× lower latency, 15.8% less GPU memory (Section 5.6).
- Tuned reranking matters: 1.2B tuned 74.0% vs SR-Emb-0.6B × Qwen3-Rank-8B 71.4% vs 16B base 68.0%; LLM-as-judge not competitive (GPT-4o-mini 67.3%, GPT-5.4-mini 66.0%, top-1 choice only); 8B-component scaling (SR-Emb-8B × SR-Rank-8B, 16B total) yields 76.0% but 1.2B captures most gain.
## Metric calibration and key ablations
- Hit@1 gains are top-1 routing gains: primary pipeline improves Hit@1 on single- and multi-skill queries, but strongest base pipeline remains better on strict multi-skill FC@10 (.382 vs .353), so the claim is strongest top-1 routing, not exhaustive set recovery.

| Component | Variant | Hit@1 | MRR@10 | R@10 |
|---|---|---|---|---|
| SR-Emb-0.6B | Clean negatives | .653 | .723 | .688 |
| SR-Emb-0.6B | Raw negatives | .613 | .692 | .672 |
| SR-Emb-0.6B | Encoder-only (no reranking) | .653 | .723 | .688 |
| SR-Emb-0.6B × Qwen3-Rank-0.6B | Base reranker | .707 | .769 | .724 |
| SR-Emb-0.6B × SR-Rank-0.6B (PW) | Pointwise BCE fine-tuning | .433 | .578 | .573 |
| SR-Emb-0.6B × SR-Rank-0.6B (LW) | Listwise CE fine-tuning | .740 | .791 | .704 |

Table 6: False-negative filtering +4.0pp encoder Hit@1 (+3.1pp MRR@10); listwise over pointwise +30.7pp.
**Covers:** Section 4 tail (false-negative filtering, cross-encoder reranking, implementation details) through Section 5.3 (setup, main results, metric calibration and key ablations, Tables 3–6)
