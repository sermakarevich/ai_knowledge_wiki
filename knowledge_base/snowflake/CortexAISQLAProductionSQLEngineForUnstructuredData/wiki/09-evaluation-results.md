> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation Results: Mean Performance Comparison
**In one sentence:** The AI_FILTER cascade achieves 2.9× speedup (336.4s vs 975.9s) while retaining 95.7% of baseline F1 (0.777 vs 0.812, -4.3%), and the AI_CLASSIFY rewrite achieves a mean 30.7× speedup on semantic joins by reducing LLM calls from O(|L| × |R|) to O(|L|).
## Key points
- Cascade mean time is 336.4s (2.9× speedup over llama3.3-70B baseline at 975.9s) with F1 0.777 (-4.3% delta) and Prec./Rec. 0.784 / 0.794.
- Proxy-only (llama3.1-8B) mean time is 296.2s (3.3× speedup) but F1 drops 18.8% to 0.659 with Prec./Rec. 0.704 / 0.686.
- Baseline (llama3.3-70B) mean is 975.9s with F1 0.812 and Prec./Rec. 0.813 / 0.829, the highest F1 at 2.9× higher computational cost than cascade.
- Speedup varies by dataset: NQ achieves highest at 5.85×, while QUORA (1.22×) and FARL (1.30×) show moderate improvements, reflecting how threshold learning partitions data and proxy confidence routes more rows to proxy on easier workloads.
- Quality varies by dataset: NQ maintains near-identical F1 (0.845 → 0.840), BOOLQ experiences largest drop (0.760 → 0.716), with IMDB, SST2, and QUORA between extremes.
- Cascade gain stems from routing majority of predictions through lightweight proxy model and reserving oracle model only for uncertain cases where proxy confidence is unreliable.
- Semantic-join query rewriting achieves large speedups across all eight benchmarks, ranging from 15.24× (ARXIV) to 69.52× (CNN) with mean 30.7×, plus Figure 12 reports 15.2–69.5× with mean F1 improving by 44.7%.
---
## Table 2: AI_FILTER mean performance
**Covers:** Table 2 mean comparison

| Method | Time [s] | Speedup | F1 Score | Δ | Prec. / Rec. |
|---|---|---|---|---|---|
| llama3.3-70B | 975.9 | — | 0.812 | — | 0.813 / 0.829 |
| llama3.1-8B | 296.2 | 3.3x | 0.659 | -18.8% | 0.704 / 0.686 |
| Cascade | 336.4 | 2.9x | 0.777 | -4.3% | 0.784 / 0.794 |

Mechanism stated in chunk:

> "stems from routing the majority of predictions through the lightweight proxy model, reserving the oracle model only for uncertain cases."

> "For comparison, the proxy model alone runs in 296.2 seconds (3.3× speedup), as expected from its smaller model size, though at a significant quality cost."

## Per-dataset variation (Figure 11)
**Covers:** Figure 11 speedup and quality spread

- Highest speedup: NQ at 5.85×; moderate: QUORA 1.22× and FARL 1.30×.
- Chunk explanation: variations "reflect differences in how the threshold learning algorithm partitions the data" and "Easier workloads, where the proxy model exhibits stronger confidence scores, yield higher routing rates to the proxy and thus greater speedups."
- Quality spread: "NQ maintains near-identical F1 (0.845 → 0.840), while BOOLQ experiences the largest drop (0.760 → 0.716). IMDB, SST2, and QUORA fall between these extremes."
- Interpretation given: "cascade effectiveness depends on dataset characteristics: tasks where the proxy model's uncertainty correlates well with prediction difficulty benefit most from the adaptive routing strategy."

## Quality analysis
**Covers:** cascade quality retention vs proxy-only

- Cascade: "F1 score decreases by 4.3% (from 0.812 to 0.777), with balanced precision and recall remaining at 0.784 and 0.794, respectively."
- Claim: "The result confirms that the threshold learning logic identifies rows where the proxy model's confidence scores are reliable."
- Contrast: "using the proxy model exclusively degrades quality considerably, with F1 dropping by 18.8% to 0.659, underscoring that the oracle model is essential for handling predictions in the uncertainty region."

## Discussion: balance
**Covers:** discussion paragraph

Verbatim guidance in chunk:

> "The cascade offers an attractive balance between the baseline and proxy-only approaches."

- Near-optimal quality: "the baseline achieves the highest F1 score (0.812) but at a 2.9× higher computational cost."
- Latency-critical: "the cascade delivers 65.5% speedup while retaining 95.7% of baseline F1 performance."
- Speed-paramount: "The proxy-only configuration is suitable only when speed is paramount and substantial quality degradation is tolerable."

## Query rewriting for semantic joins (Section 6.3 start)
**Covers:** Section 6.3 intro and Table 3 reference

- Evaluated on "eight semantic join benchmarks, all publicly available on HuggingFace, that cover entity matching (ABTBUY, NASDAQ), document categorization (ARXIV, EURLEX, NYT, CNN), news classification (AG NEWS), and biomedical concept linking (BIODEX)."
- Each benchmark "consists of two tables with natural language content, where the join task is to identify semantically related row pairs."
- Example given: "in ABTBUY the predicate matches product descriptions from different e-commerce sites that refer to the same item, while in NYT it links news articles to their topical categories."
- Scale: "The left table (denoted as 𝐿 in Table 4) and the right table (𝑅) span 50 to 500 rows, yielding up to 250,000 candidate pairs that must be considered by the naive join approach using filtering."
- Reference: "Table 3 summarizes the mean performance across all benchmarks" for "Mean performance comparison between the Cross Join with AI_FILTER and the AI_CLASSIFY rewrite across all datasets."
- Performance gains: "ranging from 15.24× (ARXIV) to 69.52× (CNN), with a mean speedup of 30.7×."
- Mechanism: "These improvements stem directly from reducing LLM invocations: the baseline requires 𝑂 (|𝐿| × |𝑅|) calls, while the rewrite needs only 𝑂 (|𝐿|) classifications."

## Figure 12 caption and values (as in chunk, partially garbled layout)
**Covers:** Figure 12

Verbatim caption:

> "Figure 12: Performance comparison of AI_CLASSIFY rewrite optimization on eight semantic join benchmarks. Left: Execution time (in seconds) with speedup factors annotated. Right: F1 scores with exact values labeled. The rewrite reduces execution time by 15.2–69.5× with mean F1 improving by 44.7%."

Transcribed labels as appearing in chunk layout without inferring missing pairings beyond caption claim.

**Covers:** Table 2 mean performance comparison of AI_FILTER; Figure 11 per-dataset speedup/quality; Discussion; Section 6.3 query rewriting intro, Table 3 reference, and Figure 12 caption
