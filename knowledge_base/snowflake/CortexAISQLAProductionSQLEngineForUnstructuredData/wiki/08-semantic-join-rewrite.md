[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Predicate Ordering, AI-Aware Join Placement, and Adaptive Cascades
**In one sentence:** Evaluating AI_FILTER last after cheap predicates and placing AI predicates relative to joins by total LLM cost yields up to 7× speedup, while adaptive proxy/oracle cascades cut mean time 65.5% (2.9×) with a 4.3% mean F1 drop.
## Key points
- Reordering evaluation so `AI_FILTER` on NYT article titles runs last after the `IN` predicate yields up to a 7× speedup when `IN` selectivity is varied between 0.1 and 1.0.
- Actual predicate-reordering speedup depends on the relative costs of the different predicates and their selectivities.
- For the `NYT_ARTICLES_V1 JOIN NYT_ARTICLES_V2 ON l.id = r.id` query with an `AI_FILTER`, total-LLM-cost-aware placement beats both Always Pull-up and Always Push-down across output/input ratios from 0.1 to 2.
- When output/input ratio is < 1 (selective join), Always Pull-up (AI above joins) wins; when ratio is > 1 (explosive joins), Always Push-down (Snowflake default, AI below joins) wins.
- AI-aware optimization effectiveness relies on accurately estimating join selectivity, which is non-trivial in complex multi-join queries, motivating future adaptive optimization using sample-data runtime statistics.
- Adaptive cascades route predictions between proxy `Llama3.1-8B` and oracle `Llama3.3-70B` via adaptive threshold learning across six HuggingFace benchmarks (NQ, BOOLQ, IMDB, SST2, QUORA, FARL, ~3,500–400,000 rows).
- Cascade mean execution time falls 65.5% from 975.9 to 336.4 seconds (2.9× speedup) over the oracle-only baseline, with per-dataset speedups of 1.22–5.85× and mean F1 decreasing by 4.3%.
---
## Predicate ordering: AI_FILTER last
**Covers:** AI_FILTER vs IN experiment, Figure 9

Query under test:

```sql
SELECT year, title FROM NYT_ARTICLES
      WHERE id_group IN (<list of group ids>) AND AI_FILTER(
           PROMPT('The article title is about finance: {0}',
           title), {'model': 'llama3.1-70b'});
```

- Varied selectivity of the `IN` predicate between 0.1 and 1, with 1 meaning all input rows satisfy `IN`.
- Measured speedup from reordering predicate evaluation so the `AI_FILTER` predicate is evaluated last.
- Verbatim result: “The normalized results in Figure 9 show that applying the `AI_FILTER` last yields up to a 7× speedup in our experiment.”
- Verbatim caveat: “In practice, the actual speedup will depend on several factors, such as the relative costs of the different predicates and their selectivities.”

## AI-aware placement relative to joins
**Covers:** join-placement experiment, Figure 10

Query under test:

```sql
SELECT * FROM NYT_ARTICLES_V1 AS l JOIN NYT_ARTICLES_V2 AS r
      ON l.id = r.id AND
AI_FILTER(PROMPT('The article title is about finance: {0}',
     l.title), {'model': 'llama3.1-70b'});
```

- Varied the ratio of left-input rows (where `AI_FILTER` applies) to total join output rows between 0.1 and 2, where 2 means the join produces twice as many rows as the left-input cardinality.
- Compared three strategies:
  - Total-LLM-cost-aware placement (proposed).
  - a) Always Pull-up: always “pulls” AI predicates on top of joins.
  - b) Always Push-down: default Snowflake optimizer behavior that always “pushes” predicates below joins.
- Verbatim result: “Figure 10 shows that neither Always Pull-up nor Always Push-down is optimal across the different output/input ratios.”
- When ratio < 1 (selective join), Always Pull-up performs better; when ratio > 1 (explosive joins), Always Push-down is better.
- Verbatim conclusion: “deciding the placement of AI_FILTER predicates (termed AI-aware Optimization) achieves the best performance across the entire range of measured output/input ratios.”
- Verbatim limitation: “In practice, the effectiveness of this technique relies on the compiler’s ability to accurately estimate join selectivity, which is not a trivial problem, especially in complex queries with many joins.”
- Verbatim future work: “Future efforts will explore adaptive optimization techniques, which involve evaluating various execution plans during compilation while collecting runtime statistics, such as the cost and selectivity of AI operators, from sample data to improve decisions regarding AI operator placement.”

## Adaptive model cascades (Section 6.2)
**Covers:** Section 6.2 Adaptive Model Cascades, Table 2, Figure 11

- Evaluates `AI_FILTER` cascades across six Boolean classification datasets: public NLP benchmarks on HuggingFace spanning question answering (NQ, BOOLQ), sentiment analysis (IMDB, SST2), duplicate question detection (QUORA), and news veracity classification (FARL).
- Dataset sizes range from approximately 3,500 to 400,000 rows.
- Cascading uses adaptive threshold learning to route predictions between a lightweight proxy model and a powerful oracle model.
- Three configurations compared: (1) baseline using only oracle `Llama3.3-70B`, (2) cascade combining both models with adaptive threshold learning, (3) using only proxy `Llama3.1-8B`.
- Method: “We execute each query five times and report the mean. We measure both execution efficiency (query time) and prediction quality using standard classification metrics: accuracy, precision, recall, and F1 score. All quality assessments use ground-truth labels from the evaluation datasets as a reference.”
- Table 2 reports mean performance across all datasets, including execution time, speedup relative to baseline, F1 score with delta relative to baseline, and precision/recall metrics; all speedup percentages and delta F1 values are computed with respect to the baseline approach.
- Verbatim performance gain: “The cascade approach achieves substantial speedup with mean execution time reduced by 65.5% (from 975.9 to 336.4 seconds), corresponding to a 2.9× speedup.”

| Dataset | Speedup (cascade ON vs OFF) | F1 pair shown in Figure 11 |
|---|---|---|
| NQ | 5.85× | 0.840 / 0.845 |
| IMDB | 3.53× | 0.929 / 0.947 |
| SST2 | 2.50× | 0.872 / 0.918 |
| BOOLQ | 2.43× | 0.716 / 0.760 |
| FARL | 1.30× | 0.617 / 0.655 |
| QUORA | 1.22× | 0.779 / 0.829 |

- Figure 11 caption (verbatim in substance): performance comparison on six benchmarks; cascade uses adaptive threshold learning to route between proxy (`Llama3.1-8B`) and oracle (`Llama3.3-70B`); left shows execution time in seconds with speedup factors annotated; right shows F1 scores with exact values labeled; the cascade reduces execution time by 1.2–5.9× with average F1 decreasing by 4.3%.

**Covers:** chunk 08-select-year-title-from-nyt-articles-where, predicate-ordering and join-placement experiments (Figures 9–10) plus Section 6.2 adaptive cascades setup, Table 2 mean (975.9→336.4s), and Figure 11 per-dataset speedups/F1
