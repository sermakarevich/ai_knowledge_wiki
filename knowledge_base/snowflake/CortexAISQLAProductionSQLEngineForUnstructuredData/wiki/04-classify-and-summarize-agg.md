> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Classify and Hierarchical Summarize Aggregation
**In one sentence:** AI_CLASSIFY constrains per-row LLM output to a finite candidate set for SQL-composable classification, while AI_SUMMARIZE_AGG reduces oversized text columns via hierarchical batched Extract–Combine–Summarize aggregation.
## Key points
- AI_CLASSIFY projects each row into a discrete category selected from a finite candidate set `{c1, ..., ck}` based on natural-language instruction, unlike AI_COMPLETE which freely generates text.
- Each classification is computed independently, supporting distributed execution, and its output column can be used as an ordinary categorical attribute in downstream `GROUP BY`, `FILTER`, or `AGG` clauses.
- The chunk's example classifies product-review sentiment with `AI_CLASSIFY(review,['positive','neutral','negative'],'Classify the sentiment of this product review.') AS sentiment` followed by `COUNT(*) AS review_count ... GROUP BY sentiment`.
- The operator generalizes beyond sentiment to any natural-language classification such as intent detection, topic tagging, severity rating, or customer-status identification while keeping SQL composable semantics.
- AISQL provides two aggregates, AI_SUMMARIZE_AGG and AI_AGG, that reduce a column of text values to a single result, e.g. `AI_SUMMARIZE_AGG(review)` grouped by `product_id` over `ad_feedback`.
- Aggregation uses a hierarchical strategy because tables/columns often exceed a single model's context window: it accumulates rows in buffer `R`, emits intermediate states via `LLM.Extract(R)` when `(R ∪ {t}).size() > BATCH_SIZE`, and recursively combines states in buffer `S` via `LLM.Combine(S)` when `S.size() > BATCH_SIZE`.
- The three phases are (1) Extract key information into intermediate states, (2) recursively combine intermediate states discarding extraneous information while synthesizing similar data, and (3) Summarize the combined state in a style/tone appropriate to user context, ending with `return LLM.Summarize(S[0])` after reducing to `len(S) == 1`.
---
## 3.4 Classify
**Covers:** Section 3.4

AI_CLASSIFY constrains output to one of the predefined categories `{c1, ..., ck}`, effectively performing supervised classification in natural language.

Verbatim SQL example from chunk:

```sql
SELECT AI_CLASSIFY(review,['positive','neutral','negative'],
           'Classify the sentiment of this product review.')
                AS sentiment,
        COUNT(*) AS review_count
   FROM product_reviews
  GROUP BY sentiment;
```

Properties stated in chunk:
- Computed independently per row, supporting distributed execution.
- Output usable as ordinary categorical attribute in `GROUP BY`, `FILTER`, or `AGG`.
- Generalizes to intent detection, topic tagging, severity rating, or customer status identification.

## 3.5 Reduce — AI_SUMMARIZE_AGG (Algorithm 1)
**Covers:** Section 3.5 through Algorithm 1 and three-phase description

Example from chunk:

```sql
SELECT product_id,
       AI_SUMMARIZE_AGG(review)
  FROM ad_feedback
 GROUP BY product_id;
```

Algorithm 1 as given in chunk (`Require: Column of text values texts`, `Ensure: Aggregated text string`):

1. `R ← ∅` — buffer for text rows
2. `S ← ∅` — buffer for intermediate states
3. `for t in texts do`
4. `if (R ∪ {t}).size() > BATCH_SIZE then`
5. `S ← S ∪ LLM.Extract(R)`
6. `R ← ∅`
7. `end if`
8. `R ← R ∪ {t}`
9. `while S.size() > BATCH_SIZE do`
10. `S ← LLM.Combine(S)`
11. `end while`
12. `end for`
13. `if R.size() > 0 then`
14. `S ← S ∪ LLM.Extract(R)`
15. `end if`
16. `while len(S) > 1 do`
17. `S ← LLM.Combine(S)`
18. `end while`
19. `return LLM.Summarize(S[0])`

Mechanism restated in chunk text:
- Once row buffer `R` exceeds the `BATCH_SIZE` token limit, `LLM.Extract(R)` generates intermediate states containing the most important information, inserted into `S`.
- Once state buffer `S` exceeds `BATCH_SIZE`, `LLM.Combine(S)` synthesizes as many intermediate states as possible (based on context-window limit) into combined states; this repeats until `S` is sufficiently small.
- After all rows are processed, `LLM.Extract` and `LLM.Combine` are executed until `R.empty()` and `len(S) == 1`; final summary is `LLM.Summarize(S[0])`.

Three phases quoted in chunk:
- `(1) Extract key information from a subset of the text rows into intermediate states`
- `(2) Recursively combine intermediate states, discarding extraneous information while synthesizing similar data`
- `(3) Summarize the combined state in a style and tone appropriate for the user's context`

## Chunk-tail figure captions
Figure 2 caption in chunk: `Percentage composition of AISQL workloads by statement type. SELECT queries constitute the majority of production workloads.` with values `SELECT (85.0%)`, `INSERT (7.7%)`, `UPDATE (4.2%)`, `MERGE (1.8%)`, `OTHER (1.2%)`. Figure 3 caption in chunk: `AISQL query execution time distribution by number of tables. Multi-table queries exhibit higher execution times than single-table queries.` with values `1 table (40.6%)`, `2-10 tables (56.1%)`, `11-20 tables (2.6%)`, `>21 tables (0.7%)`.
