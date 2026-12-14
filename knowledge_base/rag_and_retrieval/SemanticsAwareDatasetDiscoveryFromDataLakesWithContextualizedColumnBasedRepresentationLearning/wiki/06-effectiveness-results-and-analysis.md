[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Effectiveness Results and Analysis
**In one sentence:** Varying the number of negative classes and comparing design choices shows Starmie keeps MAP/precision/recall high while HNSW indexing and LB/UB pruning cut query time dramatically and pre-training overhead stays below existing systems.
## Key points
- MAP@60 rises from 0.99 at 2 negative classes to 1.0 at 3–9 negative classes, while MAP@120 peaks at 0.95 with 5 negatives (0.89 at 2, 0.93–0.94 at 3–4 and 6–7, 0.92 at 8–9).
- Table 5 on SANTOS Small reports Starmie Linear at MAP@10 0.993, P@10 0.984, R@10 0.737 with 96 s query time, identical scores for Pruning but faster at 61 s.
- Starmie HNSW Index reaches MAP@10 0.945, P@10 0.810, R@10 0.606 in 4 s, versus LSH Index at 0.932 / 0.780 / 0.580 in 12 s.
- Baselines are lower and slower in Table 5: SATO 0.878 / 0.806 / 0.594 in 252 s, Sherlock 0.782 / 0.672 / 0.493 in 264 s, SingleCol 0.891 / 0.798 / 0.588 in 108 s.
- LB/UB pruning cuts average verifications per query on SANTOS Small from 550 (Linear, no pruning) to 342 (Pruning), a 38% reduction.
- Preprocessing for Starmie is 3.1 hours pre-training plus 4.4 min inference plus 10–30 sec indexing, versus 7.6 hours for _D_ [3] L indexes and 17 hours for SANTOS indexes.
- The chunk's Figure 9 text is garbled OCR and only the caption/bins are recoverable: MAP@k for Starmie, SATO, Sherlock, and SingleCol across # columns, # rows, and % numeric columns on SANTOS Small.
---
## Effect of number of negative classes
**Covers:** chunk lines 1–7 ("of Negative Classes" table fragment)

The chunk preserves only a small effectiveness-vs-negatives table, without surrounding prose:

| # of Negative Classes | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| MAP@60 | 0.99 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| MAP@120 | 0.89 | 0.93 | 0.94 | 0.95 | 0.93 | 0.94 | 0.92 | 0.92 |

No claim about why a particular count is chosen survives in this chunk fragment.

## Figure 9: in-depth analysis by table shape (garbled)
**Covers:** chunk lines 9–14 (Figure 9 caption and axis-bin fragments)

Much of this region is garbled OCR / table-extract noise, so only the following is stated without inventing trends:

> "re 9: In-depth analysis of Starmie, SATO, Sherlock, and SingleCol as we vary the number of columns, number of row[s] [p]ercentage of numerical columns on the SANTOS Small benchmark."

Recoverable bins and panels:

- (a) "MAP@k of different # Cols": 3–7, 8–9, 9–11, 11–19, 19–41 vs. Number of Columns.
- (b) "MAP@k of different # Rows": 15–300, 500–1K, 1K–6K, 6K–30K, 30K–157K vs. Number of Rows.
- (c) "MAP@k of different % Num. Cols": 0–7, 7–14, 14–20, 22–36, 37–90 vs. Percentage of Numeric Columns (%).
- Y-axis fragments show MAP@k from 0.5 to 1.0 for all three panels.

No per-method curve values are legible in the chunk, so no winner/loser claim by bin is made here.

## Scalability — Table 5: effectiveness of different design choices
**Covers:** Section 5.3 Scalability, Table 5 (chunk lines 16–31)

> "**Table** **5:** **Effectiveness** **of** **different** **design** **choices.** **The** **first** **four methods are for** Starmie**.**"

| Method | MAP@10 | P@10 | R@10 | Query Time (s) |
|---|---|---|---|---|
| Linear | 0.993 | 0.984 | 0.737 | 96 |
| Pruning | 0.993 | 0.984 | 0.737 | 61 |
| LSH Index | 0.932 | 0.780 | 0.580 | 12 |
| HNSW Index | 0.945 | 0.810 | 0.606 | 4 |
| SATO | 0.878 | 0.806 | 0.594 | 252 |
| Sherlock | 0.782 | 0.672 | 0.493 | 264 |
| SingleCol | 0.891 | 0.798 | 0.588 | 108 |

## Impacts on effectiveness
**Covers:** Section 5.3 "Impacts on effectiveness" paragraph (chunk lines 32–38)

- The comparison is Starmie basic linear scan versus three other design choices (above the horizontal line), plus baselines SATO, Sherlock, and SingleCol; full results are said to be in Appendix C.
- Verbatim takeaway (spelling as in chunk):

> "The main takeaway is that HSNW preserves the effectiveness as much if not better than the LSH index that is widely used in previous studies, while having tremendous speed improvement."

- The chunk then states:

> "This suggests HSNW is a very promising direction for providing real-time search over massive data lakes."

## Preprocessing time
**Covers:** Section 5.3 "Preprocessing time" paragraph (chunk lines 39–49)

- Starmie preprocessing consists of pre-training taking 3.1 hours, model inference taking 4.4 min, and indexing taking 10–30 sec.
- Comparison given: "_D_ [3] L takes 7.6 hours to create four indexes for each column feature and SANTOS takes 17 hours to create indexes using a knowledge base and the data lake."
- Chunk conclusion:

> "Thus, pre-training a language model in Starmie does not incur too much overhead compared to existing systems."

## Time efficiency and pruning
**Covers:** Section 5.3 "Time efficiency" paragraph (chunk lines 50–69)

- Design choices "can speed up the online query time while sufficiently preserving the effectiveness scores."
- Scalability protocol stated: evaluate four Starmie variations on SANTOS Large as returned tables k grows from 10 to 60 (Figure 10(a)); evaluate query time as the lake grows to ~11K tables / ~120K columns; on WDC as the lake grows to 1M tables / 5M columns (Figure 10(b)) and to 50M tables / 250M columns (Figure 10(c)).
- Timeout rule: "if a data point's query time does not finish within 24 hours, then we consider it as timeout and omit the result from the corresponding figures."
- LB/UB pruning evidence (Section 4.3 mechanisms, numbers measured on SANTOS Small): "the average number of verifications for Linear (without LB/UB pruning) is 550, while that of Pruning is 342 (38% reduction)."
- Chunk conclusion: "This result shows that the pruning heuristic indeed helps significantly reduce the unnecessary verification and thus improves the overall performance."

No Figure 10 plot values are present in this chunk, so no Figure 10 trend numbers are reported here. No `../images/*.png` filename is referenced in this chunk, so no figure is embedded.
