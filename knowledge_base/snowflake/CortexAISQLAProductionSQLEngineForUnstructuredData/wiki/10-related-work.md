[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Classify Rewrite Time, Quality Trade-offs, and Related Work
**In one sentence:** The AI_CLASSIFY rewrite replaces quadratic binary AI_FILTER calls with linear multi-label calls, cutting mean time from 2330.56s to 40.96s (30.7x speedup) and raising mean F1 by 44.7% (0.412 to 0.596) via comparative reasoning, at the cost of recall drops on some datasets, continuing prior AI4DB, learned-component, and expensive-predicate work.
## Key points
- Mean result across datasets: Cross Join takes 2330.56s with F1 0.412 and Prec./Rec. 0.388 / 0.761, while Classify Rewrite takes 40.96s with 30.7x speedup, Score 0.596 (+44.7%) and Prec./Rec. 0.745 / 0.540.
- For the CNN dataset with 500 rows per table, the rewrite reduces 250,000 binary classifications to just 1,000 multi-label classifications, cutting execution time from 4.4 hours to 3.8 minutes.
- Speedup magnitude correlates strongly with dataset scale; larger Cartesian products yield proportionally greater benefits, ranging from 15.24x (ARXIV) to 69.52x (CNN 500x500) in Table 4.
- On ABTBUY both approaches achieve near-identical F1 scores (≈0.97), demonstrating that the rewrite preserves quality when matches are unambiguous.
- On NASDAQ the baseline precision of 0.029 yields F1 0.056, while the rewrite achieves precision 0.851 and F1 0.788, attributed to presenting all candidate labels simultaneously enabling better comparative reasoning than isolated binary decisions in AI_FILTER.
- Mean precision increases from 0.388 to 0.745 alongside the mean F1 gain from 0.412 to 0.596.
- Recall degrades on EURLEX (0.833 → 0.21) and BIODEX (0.585 → 0.2) despite improved precision, occurring when the model conservatively selects matches from the full set of candidates.
---
## Method time and speedup
**Covers:** chunk 10-f1-7-related-work-method-time, Method Time table + scale effect + Table 4

| Method | Time [s] | Speedup | Score | Δ | Prec. / Rec. |
|---|---|---|---|---|---|
| Cross Join | 2330.56 | — | 0.412 | — | 0.388 / 0.761 |
| Classify Rewrite | 40.96 | 30.7x | 0.596 | +44.7% | 0.745 / 0.540 |

- "For the CNN dataset with 500 rows per table, this reduces 250,000 binary classifications to just 1,000 multi-label classifications, cutting execution time from 4.4 hours to 3.8 minutes."
- "The speedup magnitude correlates strongly with dataset scale; larger Cartesian products yield proportionally greater benefits."

## Quality analysis
**Covers:** chunk 10-f1-7-related-work-method-time, quality paragraph

- "On entity matching tasks with clear semantic signals (ABTBUY), both approaches achieve near-identical F1 scores (≈0.97), demonstrating that the rewrite preserves quality when matches are unambiguous."
- "For NASDAQ, the extremely low precision of the baseline (0.029) results in an F1 score of 0.056, while the rewrite achieves a precision of 0.851 and an F1 score of 0.788."
- "We attribute this to the multi-label classification paradigm: by presenting all candidate labels simultaneously, AI_CLASSIFY enables better comparative reasoning than isolated binary decisions in AI_FILTER."
- "The mean F1 improves by 44.7% (from 0.412 to 0.596), with precision increasing from 0.388 to 0.745."

## Trade-offs
**Covers:** chunk 10-f1-7-related-work-method-time, trade-offs paragraph

- "Datasets like EURLEX and BIODEX show recall degradation (0.833 → 0.21 and 0.585 → 0.2, respectively) despite improved precision."
- "Recall degradation occurs when the model conservatively selects matches from the full set"

## Related Work
**Covers:** chunk 10-f1-7-related-work-method-time, Related Work text

- "The AI4DB line of research applies ML algorithms to internal database components such as query optimization, indexing, and configuration tuning."
- "Early systems like LEO [32] used feedback learning to refine cost estimates for the DB2 optimizer."
- "Later, OtterTune [34] and CDBTune [38] used large-scale supervised and reinforcement learning to automatically tune database parameters, inspiring the vision of self-driving databases [30]."
- "Learned Indexes [19] replaced traditional index structures with neural networks, while ALEX [7] extended these ideas to support dynamic workloads."
- "In query optimization, learned cardinality estimation models, such as MSCN [17], Naru [36], and DeepDB [12], achieved notable improvements in selectivity prediction by learning correlations across attributes and tables."
- "Reinforcement learning has also been applied to plan search and join ordering, exemplified by ReJOIN [26], Neo [25], and Bao [24]."
- "These works culminate in the SageDB [18], which proposes a learned database system where each component is automatically specialized for a given data distribution and workload."
- "Systems such as BlazeIt [14] and TASTI [16] optimize queries involving expensive ML-based predicates using model cascades, semantic indexes, and query-specific proxy models."
- "Model cascades that combine cheap approximate models with expensive accurate ones [5, 15, 37] have influenced the design of AISQL's approach to managing expensive AI operations."
- "Earlier in-database ML frameworks such as MADLib [10] extended SQL with support for descriptive statistics and simple ML"

## Table 4: Cross Join (AI_FILTER) vs AI_CLASSIFY Rewrite
**Covers:** chunk 10-f1-7-related-work-method-time, Table 4

Table 4: Performance comparison between the Cross Join with AI_FILTER and the AI_CLASSIFY rewrite across all datasets.

| Dataset | L | R | Cross Join Calls | Cross Join Time | Cross Join Precision | Cross Join Recall | Cross Join F1 | Rewrite Calls | Rewrite Time | Rewrite Precision | Rewrite Recall | Rewrite F1 | Speed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NASDAQ | 100 | 100 | 10000 | 51.46 | 0.029 | 0.96 | 0.056 | 100 | 2.69 | 0.851 | 0.731 | 0.788 | 19.13x |
| EURLEX | 50 | 194 | 9700 | 39.93 | 0.172 | 0.833 | 0.286 | 50 | 2.37 | 0.86 | 0.21 | 0.338 | 16.84x |
| BIODEX | 50 | 197 | 9850 | 79.6 | 0.118 | 0.585 | 0.195 | 50 | 2.81 | 0.409 | 0.2 | 0.269 | 28.32x |
| ABTBUY | 100 | 100 | 10000 | 60.27 | 0.967 | 0.967 | 0.967 | 100 | 2.51 | 0.968 | 0.968 | 0.968 | 24.01x |
| AG NEWS | 100 | 100 | 10000 | 63.21 | 0.565 | 0.87 | 0.685 | 100 | 2.57 | 0.91 | 0.61 | 0.731 | 24.59x |
| AG NEWS | 200 | 200 | 40000 | 192.27 | 0.505 | 0.8 | 0.619 | 200 | 6.08 | 0.905 | 0.61 | 0.728 | 31.62x |
| ARXIV | 500 | 500 | 250000 | 646.67 | 0.55 | 0.18 | 0.27 | 1500 | 42.31 | 0.549 | 0.2 | 0.293 | 15.24x |
| NYT | 500 | 500 | 250000 | 1618.58 | 0.034 | 0.775 | 0.065 | 1500 | 39.39 | 0.609 | 0.414 | 0.493 | 41.09x |
| CNN | 500 | 500 | 250000 | 15955.67 | 0.729 | 0.99 | 0.84 | 1000 | 229.48 | 0.807 | 0.984 | 0.887 | 69.52x |
