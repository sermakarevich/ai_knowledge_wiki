[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Experiment Setup: Benchmarks, Metrics, and Baselines
**In one sentence:** Effectiveness is measured with MAP@k, P@k and R@k (averaged over 5 runs) against generative ground truth on TUS and manual annotations on SANTOS Small, with efficiency as average time per query, comparing Starmie against D3L, SANTOS, Sherlock, SATO and SingleCol using empirically chosen sampling and augmentation operators.
## Key points
- Effectiveness uses ground truth from the first three benchmarks: TUS tables are synthetically partitioned from distinct-domain tables with generatively created ground truth, while SANTOS Small tables are manually annotated with expected unionable tables per query.
- Metrics follow previous studies [2, 23, 35, 40]: MAP@k, P@k and R@k for top-k results, each score averaged over 5 repeated runs; efficiency is average time per query.
- Effectiveness baselines are D3L (column-name feature omitted for fairness), SANTOS, Sherlock, SATO, and SingleCol, where SingleCol is the Section 3.2 encoder with single-column input, i.e. Starmie without Section 3.3 contextual information.
- Efficiency experiments compare 4 methods: basic linear search (Linear), pruning on estimated bounds (Pruning), search with LSH index (LSH), and search with HNSW index (HNSW).
- Column-encoder settings are chosen empirically: cell-level TF-IDF sampling is best on SANTOS Small and TUS Large while alphabetical alphaHead is best on TUS Small; drop_col is best on SANTOS Small while drop_cell is best on the two TUS benchmarks.
- Evaluation uses k=10 on SANTOS Small and k=60 on TUS benchmarks, with IDEAL R@k of 0.75 (SANTOS Small), 0.341 (TUS Small) and 0.277 (TUS Large); SANTOS results are unavailable on TUS Large for lack of annotated intent columns.
- Starmie achieves MAP@k / R@k of 0.993 / 0.737 on SANTOS Small, 0.991 / 0.277 on TUS Small, and 0.965 / 0.238 on TUS Large, staying closest to IDEAL across k and remaining robust as arity, cardinality and numeric-column share vary.
---
## 5.1.3 Metrics
**Covers:** Section 5.1.3

For effectiveness, evaluation is based on the ground truth from the first three benchmarks. For the TUS benchmarks, tables are synthetically partitioned from tables of distinct domains, so ground truth is created in a generative manner. For SANTOS Small, tables were manually annotated to list expected unionable tables for each query table.

Following previous studies [2, 23, 35, 40], the chunk uses:

- Mean Average Precision at k (MAP@k)
- Precision at k (P@k)
- Recall at k (R@k)

to evaluate effectiveness in returning the top-k results. Each score is computed by averaging 5 repeated runs. For efficiency, the chunk measures average time per query.

## 5.1.4 Baselines
**Covers:** Section 5.1.4

For effectiveness, Starmie is compared with:

- **D3L [2]** — extends Table Union Search [40] using table features such as column names, value overlap, and formatting; the column-name feature is omitted to compare fairly with Starmie.
- **SANTOS [23]** — leverages both columns and relationships between columns by using external and self-curated knowledge bases.
- **Sherlock [21]** — representation learning using column features such as table statistics and word embeddings to learn the embedding vector of a column.
- **SATO [54]** — extends Sherlock by capturing table context using LDA, thus performing multi-column prediction.
- **SingleCol** — the column encoder from Section 3.2 using only a single column as encoder input in training; described as Starmie without the contextual information from Section 3.3.

For efficiency, 4 methods are compared to explore design choices in the Starmie framework: basic linear search (Linear), pruning based on estimated bounds (Pruning), search with an LSH index (LSH), and search with an HNSW index (HNSW).

## 5.1.5 Column encoder settings
**Covers:** Section 5.1.5

The sampling method (Section 3.4) and augmentation operator (Section 3.3, details in Appendix A) are chosen empirically:

- Sampling: cell-level TF-IDF performs best when pre-training on SANTOS Small and TUS Large; column-ordered alphaHead, which sorts tokens in alphabetical order, performs best on TUS Small.
- Augmentation: the `drop_col` operator performs best on SANTOS Small, while `drop_cell` performs best on the two TUS benchmarks.

## 5.2 Results for Effectiveness
**Covers:** Section 5.2 (Table 3, Figure 8, arity/cardinality/numeric analysis)

Experiments run up to k=10 on SANTOS Small following [23], and up to k=60 on TUS benchmarks consistent with [40]. SANTOS results are unavailable for TUS Large because SANTOS, which requires labeled query-table intent columns [23], was not evaluated on that benchmark due to absent annotated intent columns.

The chunk notes recall cannot reach 100% when k is smaller than the number of correct unionable tables in the labeled ground truth. Example given: for SANTOS Small with k=10, ground truth includes on average around 13 tables per query, so even the best technique can return (recall) at most 75% of these. Table 3 reports maximum recall as IDEAL for each setting.

Table 3: MAP@k and R@k results on all benchmarks with ground truth, where k=10 for SANTOS Small and k=60 for TUS benchmarks. IDEAL R@k for SANTOS Small is 0.75, for TUS Small is 0.341, and for TUS Large is 0.277.

| Method | SANTOS Small MAP@k | SANTOS Small R@k | TUS Small MAP@k | TUS Small R@k | TUS Large MAP@k | TUS Large R@k |
|---|---|---|---|---|---|---|
| SingleCol | 0.891 | 0.588 | 0.954 | 0.255 | 0.902 | 0.208 |
| SATO | 0.878 | 0.594 | 0.966 | 0.271 | 0.930 | 0.223 |
| Sherlock | 0.782 | 0.493 | 0.984 | 0.265 | 0.744 | 0.119 |
| SANTOS | 0.930 | 0.690 | 0.885 | 0.230 | - | - |
| D3L | 0.523 | 0.422 | 0.794 | 0.215 | 0.484 | 0.124 |
| Starmie | **0.993** | **0.737** | **0.991** | **0.277** | **0.965** | **0.238** |

Reported observations:

- On SANTOS Small, Starmie achieves MAP@10 of 99.3% and R@10 of 73.7% (close to IDEAL), outperforming SATO, Sherlock, SANTOS and D3L baselines by margins of 13%, 27%, 6.8% and 90% respectively, and outperforming SingleCol by 11%.
- On TUS Small, Starmie outperforms the highest-achieving baseline, Sherlock, by 0.7% and SingleCol by 4% in MAP@k.
- On TUS Large, Starmie outperforms SATO by 4% and SingleCol by 7% in MAP@k.

Figure 8 shows P@k and R@k of Starmie and baselines as k increases on all benchmarks. Throughout all k values, Starmie outperforms all baselines for both P@k and R@k. In Figures 8(b), (d) and (f), Starmie is closest to IDEAL, with R@10 only 1.8% below IDEAL on SANTOS Small, R@60 18.8% below IDEAL on TUS Small, and R@60 14.1% below IDEAL on TUS Large.

![P@k on SANTOS Small](images/source-p9-1.png)

![R@k on SANTOS Small](images/source-p9-2.png)

![P@k and R@k on TUS Small](images/source-p9-3.png)

![P@k and R@k on TUS Large](images/source-p9-4.png)

**Figure 8:** P@k and R@k results on different benchmarks.

The chunk also analyzes performance by arity, cardinality, and percentage of numerical columns in query tables: query tables are evenly split into five groups per setting, comparing Starmie with SATO, Sherlock and SingleCol. As shown in Figure 9(a)/(c), Starmie consistently outperforms the baselines as column counts and numeric-column percentages vary. As row count increases (Figure 9(b)), Starmie remains consistently high while SATO, Sherlock and SingleCol generally decrease, which the chunk attributes to table preprocessing techniques (Section 3.4). SingleCol is much worse than Starmie under all settings, illustrating the importance of contextual information in training column encoders. Methods have similar trends on TUS Small and TUS Large (Appendix B).

## 5.2.1 Micro Benchmarking Experiment
**Covers:** Section 5.2.1

To evaluate the effect of self-supervision — specifically randomly drawing two tables to create negative examples — a microbenchmark of eight data lakes drawn from TUS Small is created. In each data lake there are 470 tables, of which 25% have the same class as the query table while the remaining 75% are evenly divided among 2–9 negative classes.

As shown in Table 4, for data lakes with fewer classes it is less likely that two random tables are not unionable (counterexamples), resulting in lower MAP scores than lakes with more classes. Still, MAP remains high, showing the effect of assuming random tables are not unionable is negligible — even in the extreme case of a data lake with only 3 classes of tables.

The chunk reports MAP for K of 60 (consistent with other TUS Small experiments) and K of 120 (showing a clearer trend of MAP increasing and stabilizing as class count increases). It notes this benchmark contains up to only 10 class labels, so the fluctuating trend is only among a limited set of classes, while real lakes would contain many magnitudes more classes. Table 4 numeric rows are not present in this chunk beyond the table caption.
