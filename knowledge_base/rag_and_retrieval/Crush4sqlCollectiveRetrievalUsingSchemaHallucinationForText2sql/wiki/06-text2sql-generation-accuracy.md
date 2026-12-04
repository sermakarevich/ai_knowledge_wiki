> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SQL Using the Schema Subset Selected
**In one sentence:** Better schema-subset recall improves downstream Text-to-SQL Exact Match and Execution Match accuracy up to a budget of 30, after which extra irrelevant schema distracts the generator and accuracy drops.
## Key points
- Downstream SQL is evaluated with standard Exact Match (EM) and Execution Match (EX) accuracy.
- Improved schema-subset recall translates to improved Text-to-SQL generation accuracy, as seen in Table 3.
- Beyond a budget of 30, generated-SQL accuracy drops, presumably because the Text-to-SQL method gets distracted by irrelevant schema in the input.
- For BirdUnion, the RESDSQL system could not handle the larger schema at budget 100, though a similar trend is expected.
- The CRUSH schema-hallucination prompt beats Variables and Relations decomposition prompts, e.g. at r@10: 0.83 vs 0.73 and 0.80.
- Even zero-shot or 2-shot CRUSH outperforms the Single DPR baseline on SpiderUnion, while on the more complex SocialDB few-shot context significantly boosts performance.
- Shuffling prompt order or changing the in-context example set leaves Recall and EM/EX stable, with low standard deviation.
---
## SQL generation evaluation
Following standard practice, the chunk evaluates generated SQL with Exact Match (EM) and Execution Match (EX) accuracy for SQL generated using the schema subset selected by various systems.

> "Following standard practice, we use Exact Match (EM) and Execution Match (EX) accuracy to evaluate the quality of the generated SQL."

As seen in Table 3, the improved recall of schema subsetting translates to improved accuracy of Text-to-SQL generation. However:

> "beyond a budget of 30, we see a drop in the accuracy of the generated SQL, presumably because the Text-to-SQL method gets distracted by the irrelevant schema in the input."

> "For the BirdUnion dataset, the RESDSQL system could not handle the larger schema at budget 100, but we expect a similar trend."

## Prompt-type comparison
Before schema hallucination, the authors tried prompts motivated by question-decomposition literature, presented in Table 5:

- (1) Variables: seeks to identify key isolated variables mentioned in x.
- (2) Relations: relates the variables to a subject, roughly analogous to a table name.

| Prompt type | r@3 | r@5 | r@10 | r@20 | r@30 |
|---|---|---|---|---|---|
| Variables | 0.43 | 0.56 | 0.73 | 0.84 | 0.89 |
| Relations | 0.57 | 0.66 | 0.80 | 0.89 | 0.92 |
| CRUSH | 0.57 | 0.71 | 0.83 | 0.90 | 0.92 |

> "Observe that the schema-based prompts of CRUSH are consistently better than both the earlier prompts."

## Number of in-context examples
In CRUSH, six hallucinated-schema examples were used for in-context learning, with variation including zero-shot shown in Table 6.

| Dataset / Method | r@3 | r@5 | r@10 | r@20 | r@30 |
|---|---|---|---|---|---|
| SpiderUnion — Single DPR (OpenAI) | 0.55 | 0.64 | 0.77 | 0.86 | 0.90 |
| SpiderUnion — CRUSH (0 shots) | 0.58 | 0.72 | 0.84 | 0.90 | 0.92 |
| SpiderUnion — CRUSH (2 shots) | 0.52 | 0.67 | 0.81 | 0.88 | 0.90 |
| SpiderUnion — CRUSH (4 shots) | 0.58 | 0.70 | 0.82 | 0.89 | 0.92 |
| SpiderUnion — CRUSH (6 shots) | 0.59 | 0.72 | 0.83 | 0.90 | 0.92 |
| SocialDB — Single DPR (OpenAI) | 0.39 | 0.44 | 0.49 | 0.56 | 0.60 |
| SocialDB — CRUSH (0 shots) | 0.33 | 0.43 | 0.52 | 0.65 | 0.68 |
| SocialDB — CRUSH (6 shots) | 0.40 | 0.52 | 0.58 | 0.67 | 0.69 |

> "We observe that, even with as few as two examples or without any examples, CRUSH outperforms the baseline, demonstrating its inherent strength."

This is particularly evident in SpiderUnion, which consists of simpler schema elements, where zero-shot CRUSH clearly shows improved performance. For the more complex SocialDB dataset, CRUSH shows competitive zero-shot performance versus Single DPR, and:

> "performance significantly increases with the inclusion of a few-shot learning examples."

> "for more complex datasets like SocialDB, the additional context provided by few-shot examples can significantly boost the performance of CRUSH."

## Robustness across prompt variations
Section 5.4 tests two variations on SpiderUnion: Shuffling order and Different example sets, reported in Table 7.

| Prompt Variation | Metric | Budget 3 | Budget 5 | Budget 10 | Budget 20 | Budget 30 |
|---|---|---|---|---|---|---|
| Shuffling (SpiderUnion) | Recall | 0.58 ± 0.01 | 0.70 ± 0.01 | 0.82 ± 0.00 | 0.89 ± 0.00 | 0.92 ± 0.01 |
| Shuffling (SpiderUnion) | EM | 0.33 ± 0.02 | 0.45 ± 0.00 | 0.51 ± 0.01 | 0.51 ± 0.01 | 0.51 ± 0.02 |
| Shuffling (SpiderUnion) | EX | 0.38 ± 0.01 | 0.52 ± 0.00 | 0.60 ± 0.01 | 0.61 ± 0.02 | 0.60 ± 0.02 |
| Different (SpiderUnion) | Recall | 0.60 ± 0.02 | 0.70 ± 0.01 | 0.80 ± 0.01 | 0.90 ± 0.01 | 0.90 ± 0.01 |
| Different (SpiderUnion) | EM | 0.34 ± 0.01 | 0.46 ± 0.02 | 0.52 ± 0.01 | 0.52 ± 0.02 | 0.51 ± 0.02 |
| Different (SpiderUnion) | EX | 0.38 ± 0.01 | 0.53 ± 0.01 | 0.60 ± 0.01 | 0.62 ± 0.02 | 0.61 ± 0.02 |
| Shuffling (SocialDB) | Recall | 0.37 ± 0.03 | 0.47 ± 0.03 | 0.56 ± 0.04 | 0.65 ± 0.02 | 0.69 ± 0.02 |

> "For 'Shuffling', the low standard deviation in Recall, and EM/EX metrics shows that changing the order of prompts doesn't significantly affect performance."

> "In the 'Different' variation, despite changing the set of in-context examples, the performance remains stable."

**Covers:** downstream Text-to-SQL accuracy (EM/EX) on retrieved schema subsets.
