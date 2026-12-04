> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Sensitivity and Robustness Results
**In one sentence:** Moderate retrieval depth (chunk 120 with top-k 3) maximizes EM/F1 while broader retrieval maximizes coverage but degrades generation, and retrieval corruption causes progressive, multi-stage degradation with small stability variance.
## Key points
- The strongest EM/F1 configuration in the baseline grid was chunk size 120 with top-k 3, for both rerank off and rerank on, with Hit@k 0.790, gold 0.766, EM 0.496, and F1 0.556.
- The highest Hit@k (0.850) occurred at chunk 140 with top-k 5 (gold 0.804, EM 0.454, F1 0.524), while the highest gold-in-packed-context rate (0.818) occurred at chunk 120 with top-k 5 (Hit@k 0.842, EM 0.196, F1 0.242).
- The chunk 120, top-k 5 case shows retrieval-generation divergence: it achieved the highest gold-in-packed-context rate yet EM/F1 dropped sharply versus top-k 3, attributed to increased packed-token load making the generator more vulnerable to context overload or truncation effects.
- Averaged across four robustness anchors, increasing retrieval noise from 10% to 30% decreased Hit@k from 0.711 to 0.561, mean F1 from 0.548 to 0.442, and increased retrieval failure from 0.289 to 0.439, with gold falling 0.672 to 0.541 and EM falling 0.421 to 0.339.
- Stability across three seeds per group was lower-variance for strict 80/k2 groups (EM std 0.0058, F1 std 0.0091) than for broader 140/k5 groups (EM std 0.0140, F1 std 0.0108), with identical results for rerank off versus on within each pair.
- Final-answer failure arises from three distinct stages — retrieval failure (no chunk from gold context id), packing failure (answer-bearing evidence absent from packed context), and generation failure (evidence available but answer mismatch) — which should not be collapsed into a single accuracy metric.
- Different configurations optimize different properties with no single universal optimum: broader retrieval improves coverage but increases context length and latency, moderate depth balances coverage and generation quality, and larger chunks reduce preprocessing answer loss but can contribute to heavier contexts.
---
## Strongest EM configuration and retrieval-generation mismatch
**Covers:** sensitivity configurations; Table 5 representative configurations

The strongest EM configuration in the baseline grid was chunk size 120 with top k=3, for both rerank off and rerank on. The strongest F1 region included chunk size 120 with top k=3 and chunk size 140 with top k=3.

| Observation | Chunk | top k | Rerank | Hit@k | Gold | EM | F1 |
|---|---|---|---|---|---|---|---|
| Strong EM/F1 region | 120 | 3 | off | 0.790 | 0.766 | 0.496 | 0.556 |
| Same region with rerank | 120 | 3 | on | 0.790 | 0.766 | 0.496 | 0.556 |
| Highest Hit@k | 140 | 5 | off | 0.850 | 0.804 | 0.454 | 0.524 |
| Highest gold-in-packed / mismatch | 120 | 5 | off | 0.842 | 0.818 | 0.196 | 0.242 |
| High-context degradation case | 140 | 4 | off | 0.820 | 0.812 | 0.260 | 0.322 |

Table 5 emphasizes tradeoffs rather than presenting the full 32-run grid: retrieval-oriented metrics can be strongest in broader regimes, while generation quality can peak elsewhere.

The chunk 120, top k=5 case is especially informative: it achieved the highest gold-in-packed-context rate in the baseline grid, yet its EM and F1 dropped sharply relative to the moderate-depth top k=3 setting. The chunk states:

> "This is not a retrieval failure in the usual sense; it is a case where evidence availability and generation quality diverge."

One plausible explanation given is that broader retrieval depth increased the packed-token load, making the generator more vulnerable to context overload or truncation effects, consistent with the token-growth trend in Table 4 and Figure 5. The result is summarized verbatim as:

> "placing answer-bearing evidence into the prompt is necessary, but not sufficient, for reliable generation."

## Robustness under retrieval noise
**Covers:** Section 5.4 Robustness Under Retrieval Noise; Table 6; Figures 6 and 7

Retrieval corruption caused progressive degradation. Random chunk replacement reduces the probability that retrieved evidence comes from the gold context, affecting downstream packing because fewer answer-bearing chunks are available, so generation quality declines because the generator receives weaker or missing evidence.

| Noise | Hit@k | Gold | EM | F1 | Ret. fail |
|---|---|---|---|---|---|
| 10% | 0.711 | 0.672 | 0.421 | 0.548 | 0.289 |
| 20% | 0.639 | 0.604 | 0.373 | 0.485 | 0.361 |
| 30% | 0.561 | 0.541 | 0.339 | 0.442 | 0.439 |

Table 6: Mean robustness metrics by retrieval noise level, averaged across the four robustness anchors. Retrieval failure increases as noise increases (Figure 7); F1 degradation under increasing retrieval corruption is shown in Figure 6.

Verbatim claim:

> "RAG degradation under retrieval corruption is progressive rather than binary. The system does not simply work or fail; instead, errors propagate across retrieval, packing, and generation."

The degradation is described as gradual rather than abrupt, which suggests that RAG reliability weakens as retrieval evidence is increasingly corrupted instead of failing only after a single threshold. This supports the need for robustness evaluation before deployment, especially for applications where retrieval quality may vary.

## Stability across repeated seeded runs
**Covers:** Section 5.5 Stability Across Repeated Seeded Runs; Table 7; Figure 8

| Group | EM | EM std | F1 | F1 std |
|---|---|---|---|---|
| A 80 k2 off | 0.357 | 0.0058 | 0.456 | 0.0091 |
| B 80 k2 on | 0.357 | 0.0058 | 0.456 | 0.0091 |
| C 140 k5 off | 0.381 | 0.0140 | 0.491 | 0.0108 |
| D 140 k5 on | 0.381 | 0.0140 | 0.491 | 0.0108 |

Table 7: Stability summary across three seeds per group. F1 standard deviation across repeated seeded runs is shown in Figure 8.

The small strict retrieval groups exhibited lower observed variance, while the broader 140/k5 groups showed moderately higher variance. Broader retrieval regimes include more chunks and therefore more opportunities for random corruption to alter the packed context. Because each group uses three seeds, the stability results should be read as observed variance under a controlled stress condition rather than as a broad statistical claim. A lower-variance configuration can still perform poorly, and a higher-performing configuration can show greater variability.

## Multi-stage failure analysis
**Covers:** Section 5.6 Multi-Stage Failure Analysis

Failure analysis is described as one of the core contributions of the study. A final answer failure can arise from at least three distinct stages:

- Retrieval failure: no retrieved chunk comes from the gold context id.
- Packing failure: answer-bearing evidence is not present in the final packed context.
- Generation failure: answer-bearing evidence is available, but the generated answer does not match the gold answer.

These failure modes should not be collapsed into a single final accuracy metric. For example, an EM-zero result caused by retrieval failure has a different engineering implication from an EM-zero result caused by generation failure after successful retrieval: the first suggests retrieval or indexing issues; the second suggests context use, prompting, or model limitations. The chunk states this distinction is central to diagnosing RAG behavior, and reinforces the tradeoff framing that configurations differ across coverage, generation quality, robustness, latency, and stability.
