> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Relevance Scoring Function, Experimental Setup, and Results
**In one sentence:** Doc2Query-- keeps only generated queries with relevance score s(q,d) ≥ t (e.g. top 30%, t = 3.215 for ELECTRA on MS MARCO), and this filtering significantly improves retrieval effectiveness while reducing index size and query latency even after accounting for extra GPU filtering cost.
## Key points
- Filtering rule is `D0 = Concat d, q | q ∈ e(d) ∧ s(q, d) ≥ t | d ∈ D` (Eq. 1): only expansion queries meeting threshold t are concatenated to each document.
- Threshold t depends on the scoring function and is set from the score distribution or operational criteria; at p = 0.3 only the top 30% are kept, which is t = 3.215 for the ELECTRA scoring model on MS MARCO.
- Tests use MS MARCO v1 passage corpus with five collections: Dev small (6,980 queries, 1.1 qrels/query), Dev2 (4,281, 1.1 qrels/query), Eval (6,837 queries, held-out leaderboard), TREC DL'19/DL'20 (43/54 queries, 215/211 qrels/query), evaluated with RR@10 (Dev/Dev2/Eval) and nDCG@10 (DL'19/'20), tuned on Dev.
- Expansion uses the T5 Doc2Query model from Nogueira and Lin with 80 inferred queries per passage; three neural filters are tested — ELECTRA and MonoT5 (cross-encoders) plus TCT-ColBERT (bi-encoder) — while generation-probability filters were ineffective and omitted.
- All filters significantly improve Dev/Dev2 at n = 40 and n = 80 (paired t-test, p < 0.05); e.g. at n = 80 Dev rises from 0.279 to 0.323 with ELECTRA 30% (a 16% gain), with a large Eval boost (0.325), while DL'19/DL'20 gains (e.g. 0.627 to 0.670) are not statistically significant.
- Best setting (n = 80 with ELECTRA 30%) cuts index size 33% (1.41 GB down to 0.95 GB) and mean response time 23% (30 ms down to 23 ms).
- Filtering adds indexing GPU cost (up to 78% extra at n = 10), but at equal GPU budgets filtered runs beat unfiltered runs by 4% (34 hrs) up to 12% (216 hrs), and unfiltered Doc2Query needs 2.9× GPU hours to match filtered effectiveness.
---
## Relevance filtering rule
**Covers:** Relevance scoring function used to filter generated queries

> "relevance). The relevance scoring function is used to filter down the queries to those that meet a certain score threshold t as follows: D0 = Concat d, q | q ∈ e(d) ∧ s(q, d) ≥ t | d ∈ D (1)"

- `t` is dependent on the relevance scoring function.
- It can be set empirically, chosen on operational criteria (e.g. target index size), or determined a priori for a well-calibrated scorer.
- This work combines the first two: `t` is picked from the distribution of relevance scores across all expansion queries.
- Example: "at p = 0.3 we only keep queries with relevance scores in the top 30%, which is t = 3.215 for the ELECTRA [31] scoring model on the MS MARCO dataset [26]."

## Experimental setup
**Covers:** Section 4 Experimental Setup — RQs, datasets/measures, models, tools

Research questions:

- "RQ1 Does Doc2Query-- improve the effectiveness of document expansion?"
- "RQ2 What are the trade-offs in terms of effectiveness, efficiency, and storage when using Doc2Query--?"

Datasets and measures:

| Collection | Queries | Qrels/query | Measure |
|---|---|---|---|
| MS MARCO Dev (small) | 6,980 | 1.1 | RR@10 |
| Dev2 | 4,281 | 1.1 | RR@10 |
| MS MARCO Eval (held-out leaderboard) | 6,837 | — | RR@10 |
| TREC DL'19 | 43 | 215 | nDCG@10 |
| TREC DL'20 | 54 | 211 | nDCG@10 |

- Systems tuned on Dev; remaining collections are held-out test sets.
- BM25's k1, b, and stopword removal tuned for all systems; filtering percentage (p) also tuned for filtered systems.

Models:

- T5 Doc2Query model from Nogueira and Lin, using released inferred queries (80 per passage); described as the highest-performing Doc2Query model available to the authors' knowledge.
- Three neural relevance filters: ELECTRA, MonoT5, and TCT-ColBERT, covering two strong cross-encoder models and one strong bi-encoder model.
- Filters using generation-process probabilities were explored but "found them to be ineffective and therefore omit these results due to space constraints."

Tools and environment:

- PyTerrier toolkit with PISA index; PISA Block-Max WAND for BM25 retrieval.
- Inference on NVIDIA 3090 GPU; evaluation with ir-measures package.

## Results: effectiveness and efficiency (RQ1/RQ2)
**Covers:** Section 5 Results — Table 1, Figure 2, Table 2; index size, latency, GPU cost

Table 1. Effectiveness (RR@10 / nDCG@10), mean response time (ms/q), index size (GB). `*` = significant vs. corresponding Doc2Query on Dev, Dev2, DL'19, DL'20 (paired t-test, p < 0.05); `†` = leaderboard submissions.

| System | Dev RR@10 | Dev2 RR@10 | Eval RR@10 | DL'19 nDCG@10 | DL'20 nDCG@10 | MRT ms/q | Index GB |
|---|---|---|---|---|---|---|---|
| BM25 | 0.185 | 0.182 | 0.186 † | 0.499 | 0.479 | 5 | 0.71 |
| Doc2Query (n=40) | 0.277 | 0.265 | 0.272 † | 0.626 | 0.607 | 30 | 1.17 |
| w/ ELECTRA Filter (30%) | *0.316 | *0.310 | — | 0.667 | 0.611 | 23 | 0.89 |
| w/ MonoT5 Filter (40%) | *0.308 | *0.298 | 0.306 | 0.650 | 0.611 | 29 | 0.93 |
| w/ TCT Filter (50%) | *0.287 | *0.280 | — | 0.640 | 0.599 | 30 | 0.94 |
| Doc2Query (n=80) | 0.279 | 0.267 | — | 0.627 | 0.605 | 30 | 1.41 |
| w/ ELECTRA Filter (30%) | *0.323 | *0.316 | 0.325 | 0.670 | 0.614 | 23 | 0.95 |
| w/ MonoT5 Filter (40%) | *0.311 | *0.298 | — | 0.665 | 0.609 | 28 | 1.04 |
| w/ TCT Filter (50%) | *0.293 | *0.283 | — | 0.642 | 0.588 | 28 | 1.05 |

RQ1 findings (chunk verbatim claims):

- "all the filters significantly improve the retrieval effectiveness on the Dev and Dev2 datasets at both n = 40 and n = 80."
- "We also observe a large boost in performance on the Eval dataset."
- "Though the differences in DL'19 and DL'20 appear to be considerable (e.g., 0.627 to 0.670), these differences are not statistically significant."
- "performing relevance filtering at each value of n improves the retrieval effectiveness. For instance, keeping only 30% of expansion queries at n = 80, performance is increased from 0.279 to 0.323 – a 16% improvement."
- "Doc2Query-- filtering can significantly improve the retrieval effectiveness of Doc2Query across various scoring models, numbers of generated queries (n) and thresholds (p)."

Figure 2 (Dev RR@10 vs. total indexed tokens): generation phase in dotted black at various n; ELECTRA filtering phase in solid blue at various p (30%–90% filtering labels; n=5, n=10, n=20, n=40, n=80 generation points).

RQ2 trade-offs:

- "filtering reduces the index size since fewer terms are stored. For the best-performing setting (n = 80 with ELECTRA filter), this amounts to a 33% reduction in index size (1.41 GB down to 0.95 GB)."
- "it yields a 23% reduction in mean response time (30ms down to 23ms)."
- "Doc2Query-- filtering adds substantial cost an indexing time, mostly due to scoring each of the generated queries."
- "ELECTRA filtering can yield up to a 78% increase in GPU time (n = 10)."

Table 2. Equal-compute comparison (GPU hours Gen+Filt=Tot; RR@10). `*` = significant RR@10 difference (paired t-test, p < 0.05).

| n | Filter | GPU Hours Gen+Filt=Tot | Dev | Dev2 | Comment |
|---|---|---|---|---|---|
| 5 | ELECTRA | 20+15=34 | 0.273 | 0.270 | — |
| 11 | None | 34+0=34 | *0.261 | *0.256 | −4% Dev RR for sim. GPU hrs |
| 31 | None | 99+0=99 | 0.273 | 0.265 | ×2.9 GPU hrs to match Dev RR |
| 10 | ELECTRA | 32+25=57 | 0.292 | 0.292 | — |
| 18 | None | 59+0=59 | *0.270 | *0.260 | −8% Dev RR for sim. GPU hrs |
| 20 | ELECTRA | 66+47=113 | 0.307 | 0.303 | — |
| 36 | None | 113+0=113 | *0.275 | *0.265 | −10% Dev RR for sim. GPU hrs |
| 40 | ELECTRA | 128+86=214 | 0.316 | 0.310 | — |
| 68 | None | 216+0=216 | *0.279 | *0.267 | −12% Dev RR for sim. GPU hrs |

- "when comparing against an unfiltered n that closely approximates the total time when filtering, the filtered results consistently yield significantly higher retrieval effectiveness."
- "As the computational budget increases, so does the margin between Doc2Query and Doc2Query--, from 4% at 34 hours up to 12% at 216 hours."
- "Doc2Query consumes 2.9× or more GPU time than Doc2Query-- to achieve similar effectiveness (n = 13 with no filter vs. n = 5 with ELECTRA filter)." [Note: Table 2 row lists n = 31 for the 2.9× match; the text states n = 13 vs. n = 5.]
- "the effectiveness of Doc2Query flattens out between n = 40 and n = 80 (as seen in Figure 2), it likely requires a massive amount of additional compute to reach the effectiveness of Doc2Query-- at n ≥ 10, if that effectiveness is achievable at all."
- "Doc2Query-- provides higher effectiveness at lower query-time costs, even when controlling for the additional compute required at index time."
