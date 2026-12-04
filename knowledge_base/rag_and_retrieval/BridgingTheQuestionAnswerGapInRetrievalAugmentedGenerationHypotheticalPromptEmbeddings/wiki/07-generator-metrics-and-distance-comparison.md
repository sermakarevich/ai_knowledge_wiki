> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Generator Metrics and Distance Comparison
**In one sentence:** At k = 5 the chunk reports Euclidean vs cosine retriever scores, aggregate generator gains for HyPE in Table 4, and Wilcoxon tests showing those HyPE gains are statistically reliable except on irrelevant-context noise sensitivity, with MS MARCO as an outlier where all methods converge.
## Key points
- Figure 6 measures Retriever Claim Recall and Context Precision at k = 5 with both Euclidean and cosine distance, reporting Naive recall 54.1% (Euclidean) vs 53.6% (cosine) and HyPE recall 70.2% vs 71.5%.
- Figure 6 precision at k = 5 is Naive 42.6% vs 42.3%, HyDE 41.7% vs 41.6%, and HyPE 63.3% vs 63.5%, so the distance metric changes results by only ~0.1–0.5pp while the method changes them by ~20pp.
- MS MARCO is an outlier where Naive, HyDE, and HyPE have comparable retrieval efficacy because its short answer-centric passages (typically around 60 tokens) give strong baseline query-passage matching with high lexical overlap.
- Table 4 aggregate means show HyPE leading on claim recall (71.5 ± 12.5 vs Naive 53.6 ± 19.0 vs HyDE 52.6 ± 17.8), context precision (63.5 ± 13.8 vs 42.3 ± 17.4 vs 41.6 ± 15.9), context utilisation (53.5 ± 7.8), faithfulness (69.3 ± 6.0), and lower hallucination (19.9 ± 8.2).
- The only Table 4 rows where HyPE does not lead are noise sensitivity (relevant), where HyPE is worse at 21.0 ± 4.4 vs Naive 13.8 ± 7.8 and HyDE 14.2 ± 6.6, while irrelevant-context noise sensitivity is tied (Naive 7.5 ± 3.8, HyDE 7.2 ± 2.7, HyPE 7.2 ± 4.0).
- Because of small paired sample size and no evidence for normality, the authors use the distribution-free Wilcoxon signed-rank test with Holm–Bonferroni adjustment instead of a paired t-test.
- Nine metrics achieve adjusted p < 0.10 in both comparisons (HyPE vs each baseline) and five satisfy the stricter p < 0.065 step, with Cliff's |δ| from 0.44 to 0.72, meaning a random HyPE sample exceeds baseline in roughly 70–85% of paired datasets; noise-sensitivity in irrelevant context shows no difference (padj = 1.0, |δ| < 0.11).
---
## Figure 6: Euclidean vs cosine at k = 5
**Covers:** Figure 6 Recall Score@5 and Precision Score@5 for Naive, HyDE, HyPE under Euclidean and cosine distance.

Reconstructed values as printed in the chunk body:

- Recall Score@5: Naive 54.1% (Euclidean) / 53.6% (cosine); HyDE 51.4% / 52.6%; HyPE 70.2% / 71.5%.
- Precision Score@5: Naive 42.6% / 42.3%; HyDE 41.7% / 41.6%; HyPE 63.3% / 63.5%.
- Axes run 0–70 for recall and 0–60 for precision.

Verbatim caption:

> "FIGURE 6: Comparison of Retriever Claim Recall and Context Precision across three retrieval methods using two distance metrics: Euclidean and Cosine. Performance measured at k = 5."

## MS MARCO outlier and saturation effect
**Covers:** MS MARCO convergence paragraph and saturation-effect paragraph.

Verbatim claims:

> "The MS MARCO benchmark stands out as an outlier in our results, exhibiting comparable retrieval efficacy across the Naive RAG, HyDE, and HyPE pipelines."

Attributed causes present in the chunk:

- MS MARCO uses short, answer-centric passages (typically around 60 tokens), which facilitates strong baseline performance via direct query-passage matching.
- High lexical overlap between web search-derived queries and passages reduces the query-document style gap that HyPE aims to mitigate.
- High baseline scores with a powerful dense embedding model suggest a saturation effect where further refinements yield little marginal improvement.
- Therefore HyPE offers substantial gains on datasets with longer documents and greater stylistic divergence, but less advantage on MS MARCO passage retrieval.

## Table 4 aggregate performance and Figure 7 generator metrics
**Covers:** Table 4 mean ± sd across six datasets and Figure 7 box-plot description.

Table 4 as printed (best value in each row marked bold in source):

| Metric | Naive | HyDE | HyPE |
|---|---|---|---|
| Retriever claim recall ↑ | 53.6 ± 19.0 | 52.6 ± 17.8 | 71.5 ± 12.5 |
| Retriever context precision ↑ | 42.3 ± 17.4 | 41.6 ± 15.9 | 63.5 ± 13.8 |
| Generator context utilisation ↑ | 40.0 ± 13.1 | 39.0 ± 15.7 | 53.5 ± 7.8 |
| Generator faithfulness ↑ | 52.2 ± 15.0 | 51.4 ± 14.8 | 69.3 ± 6.0 |
| Generator hallucination ↓ | 26.0 ± 11.9 | 25.1 ± 11.4 | 19.9 ± 8.2 |
| Noise sensitivity (irrelevant) ↓ | 7.5 ± 3.8 | 7.2 ± 2.7 | 7.2 ± 4.0 |
| Noise sensitivity (relevant) ↓ | 13.8 ± 7.8 | 14.2 ± 6.6 | 21.0 ± 4.4 |
| Self-knowledge ↓ | 6.0 ± 3.4 | 5.4 ± 2.6 | 3.3 ± 1.4 |
| Overall F1 ↑ | 27.9 ± 9.7 | 27.2 ± 9.6 | 37.6 ± 7.7 |
| Overall precision ↑ | 35.2 ± 8.4 | 33.8 ± 7.5 | 42.6 ± 7.6 |
| Overall recall ↑ | 37.9 ± 14.1 | 38.5 ± 13.9 | 50.4 ± 6.8 |

Note: "For metrics marked ↑, higher is better; for those marked ↓, lower is better."

Verbatim Figure 7 caption:

> "FIGURE 7: Comparative box plot analysis of various generator metrics when using one of the three retrieval methods, highlighting the performance differences among the methods in terms of their effectiveness and reliability in generating accurate and contextually relevant responses."

## Wilcoxon significance and effect sizes
**Covers:** Wilcoxon signed-rank test with Holm–Bonferroni adjustment, Table 5 summary, Cliff's delta.

Verbatim method choice:

> "Given the small paired sample size and the absence of any firm evidence for normality, we adopt the distribution-free Wilcoxon signed-rank test with Holm–Bonferroni adjustment instead of a paired t-test."

Reported outcomes:

- "Across all eleven metrics, the Wilcoxon results in Table 5 indicate a consistent advantage for HyPE over both baselines."
- "Nine metrics achieve an adjusted p < 0.10 in both comparisons, and five of those also satisfy the stricter p < 0.065 step that corresponds to the minimum attainable exact level."
- "Effect sizes are uniformly medium to large: Cliff's |δ| ranges from 0.44 to 0.72, implying that a random sample from HyPE exceeds its baseline counterpart in roughly 70–85% of the paired datasets."
- "The only metric without a discernible difference is noise-sensitivity in irrelevant context (padj = 1.0, |δ| < 0.11), indicating that all methods degrade equally when faced with distractor passages."
- "Taken together with the statistics in Table 4, these findings show that HyPE's improvements are both statistically reliable and practically meaningful."

## Truncated F1-by-k panels
**Covers:** Partially legible per-dataset F1 Score (%) vs retrieved chunks (k = 1, 3, 5, 10) panels for Single-Topic RAG dataset, RAG-dataset-12000, MS MARCO, RAGBench, WikiQA, and MultiHopRAG by Naive, HyDE, and HyPE method.

Only the panel titles, axis labels ("F1 Score (%)", "Retrieved Chunks (k)", "Method"), and tick labels (0–80% and k = 1, 3, 5, 10) are legible in this chunk; no per-cell F1 values can be extracted, so no claims beyond the panel structure are made here.

**Covers:** Generator metrics (faithfulness, hallucination, noise sensitivity) and cosine vs Euclidean comparison
