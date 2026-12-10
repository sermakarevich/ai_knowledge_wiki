[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 18 Comparison ∆ Help/hurt 95% interval
**In one sentence:** Paired accuracy-point differences with help/hurt counts, 95% bootstrap intervals, and exact paired p-values show that extra judgments, repeats, roles, and rankers add no reliable gain, while relevance scoring minus no-filtering helps strongly at small k and reordering by score does not.
## Key points
- All additional-judgment and role contrasts on CONFLICTS and RAMDocs with Mistral-7B at k = 3 are small and non-significant, e.g. RelOnce − RelScore −1.7 [−4.6, +1.3] p = .388 on CONFLICTS and −0.8 [−1.6, −0.2] p = .125 on RAMDocs.
- Repeat/re-query contrasts are near zero with p = 1.000 in most rows, e.g. RepeatRel − RelOnce +0.4 [−2.1, +3.4] on CONFLICTS Mistral-7B k = 3 and 0.0 [−1.0, +1.0] on RAMDocs.
- Relevance scoring minus no-filtering (NF) is large and significant at k = 3: CONFLICTS Mistral-7B +7.6 [+2.5, +12.7] p = .006, Llama-3.1-70B +11.4 [+6.3, +16.5] p < .001, Qwen3-8B +13.5 [+8.4, +19.0] p < .001, RAMDocs Mistral-7B +2.8 [+0.6, +5.0] p = .020.
- The document-budget gain shrinks at k = 10 on CONFLICTS: Mistral-7B +1.3 [−2.5, +5.1] p = .664 and Llama-3.1-70B +2.1 [−0.4, +4.6] p = .180.
- Selection by RelScore in initial order minus NF helps on CONFLICTS k = 3 (+8.9 [+3.4, +14.3] p = .002), NQ Open (+3.6 [+1.0, +6.4] p = .013), RAMDocs (+1.8 [+0.4, +3.4] p = .035), but not CONFLICTS k = 5 (−0.4 [−5.5, +4.6] p = 1.000).
- Score order minus initial order after RelScore selection is null or negative, including NQ Open −2.4 [−4.4, −0.6] p = .023 with Mistral-7B.
- Pooled over five models, RelScore minus NF is +3.29 [+0.34, +6.41] on CONFLICTS (n=237), +1.04 [+0.28, +1.84] on RAMDocs (n=500), and +2.69 [+1.06, +4.39] on NQ Open (n=618).
---
## Table 21: Additional judgments, roles, budgets, order controls
**Covers:** Table 21, page 18

Table 21: Paired effects for the additional judgments and roles, the document budgets, and the order controls, in accuracy points with bootstrap intervals and exact paired probabilities.

| Comparison | ∆ | Help/hurt | 95% interval | p |
|---|---|---|---|---|
| Additional judgments and roles on CONFLICTS, Mistral-7B, k = 3 |||||
| RelOnce − RelScore | −1.7 | 4/8 | [−4.6, +1.3] | .388 |
| RepeatRel − RelOnce | +0.4 | 6/5 | [−2.1, +3.4] | 1.000 |
| QualityOnce − RelScore | +0.8 | 14/12 | [−3.4, +5.1] | .845 |
| RepeatScore − QualityOnce | −0.4 | 3/4 | [−2.5, +1.7] | 1.000 |
| RoleScore − RelScore | +2.1 | 12/7 | [−1.3, +5.9] | .359 |
| RepeatAnswer − NF | 0.0 | 3/3 | [−2.1, +2.1] | 1.000 |
| Additional judgments and roles on RAMDocs, Mistral-7B, k = 3 |||||
| RelOnce − RelScore | −0.8 | 0/4 | [−1.6, −0.2] | .125 |
| RepeatRel − RelOnce | 0.0 | 3/3 | [−1.0, +1.0] | 1.000 |
| QualityOnce − RelScore | −1.4 | 8/15 | [−3.4, +0.4] | .210 |
| RepeatScore − QualityOnce | +0.6 | 7/4 | [−0.6, +2.0] | .549 |
| RoleScore − RelScore | −0.6 | 13/16 | [−2.8, +1.4] | .711 |
| RepeatAnswer − NF | 0.0 | 7/7 | [−1.4, +1.4] | 1.000 |
| Additional judgments and roles on CONFLICTS, Qwen3-8B |||||
| RelOnce − RelScore, k = 3 | −0.8 | 0/2 | [−2.1, 0.0] | .500 |
| RelOnce − RelScore, k = 5 | +0.4 | 1/0 | [+0.0, +1.3] | 1.000 |
| RepeatRel − RelOnce, k = 3 | +0.4 | 2/1 | [−0.8, +2.1] | 1.000 |
| RepeatRel − RelOnce, k = 5 | 0.0 | 1/1 | [−1.3, +1.3] | 1.000 |
| QualityOnce − RelScore, k = 3 | −1.3 | 8/11 | [−5.1, +2.1] | .648 |
| QualityOnce − RelScore, k = 5 | −2.5 | 7/13 | [−6.3, +1.3] | .263 |
| RepeatScore − QualityOnce, k = 3 | −0.4 | 0/1 | [−1.3, 0.0] | 1.000 |
| RepeatScore − QualityOnce, k = 5 | −0.4 | 3/4 | [−2.5, +1.7] | 1.000 |
| RoleScore − RelScore, k = 3 | −1.3 | 10/13 | [−5.1, +2.5] | .678 |
| RoleScore − RelScore, k = 5 | −2.1 | 6/11 | [−5.5, +1.3] | .332 |
| RepeatAnswer − NF, k = 3 | −0.4 | 0/1 | [−1.3, 0.0] | 1.000 |
| RepeatAnswer − NF, k = 5 | 0.0 | 1/1 | [−1.3, +1.3] | 1.000 |
| Document budget, relevance scoring minus NF |||||
| CONFLICTS, Mistral-7B, k = 3 | +7.6 | 29/11 | [+2.5, +12.7] | .006 |
| CONFLICTS, Mistral-7B, k = 10 | +1.3 | 12/9 | [−2.5, +5.1] | .664 |
| CONFLICTS, Llama-3.1-70B, k = 3 | +11.4 | 34/7 | [+6.3, +16.5] | < .001 |
| CONFLICTS, Llama-3.1-70B, k = 10 | +2.1 | 7/2 | [−0.4, +4.6] | .180 |
| CONFLICTS, Qwen3-8B, k = 3 | +13.5 | 38/6 | [+8.4, +19.0] | < .001 |
| RAMDocs, Mistral-7B, k = 3 | +2.8 | 23/9 | [+0.6, +5.0] | .020 |
| RAMDocs, Llama-3.1-70B, k = 3 | +1.2 | 11/5 | [−0.4, +2.8] | .210 |
| Selection by RelScore in the initial order minus NF, Mistral-7B |||||
| CONFLICTS, k = 3 | +8.9 | 32/11 | [+3.4, +14.3] | .002 |
| CONFLICTS, k = 5 | −0.4 | 17/18 | [−5.5, +4.6] | 1.000 |
| NQ Open | +3.6 | 33/15 | [+1.0, +6.4] | .013 |
| RAMDocs | +1.8 | 12/3 | [+0.4, +3.4] | .035 |
| RAMDocs, N > 5 | +3.8 | 12/3 | [+0.8, +7.1] | .035 |
| Score order minus initial order after selection by RelScore, Mistral-7B |||||
| CONFLICTS, k = 3 | −1.3 | 1/4 | [−3.0, +0.4] | .375 |
| CONFLICTS, k = 5 | −1.7 | 3/7 | [−4.2, +0.8] | .344 |
| NQ Open | −2.4 | 6/18 | [−4.4, −0.6] | .023 |
| RAMDocs | +0.6 | 12/9 | [−1.2, +2.4] | .664 |
| RAMDocs, N > 5 | 0.0 | 5/5 | [−2.5, +2.5] | 1.000 |

## Table 22: Sampled recipes and held-out benchmarks
**Covers:** Table 22, page 19

Table 22: Paired effects for the sampled recipes on NQ Open and the two held-out benchmarks, in accuracy points with bootstrap intervals and exact paired probabilities.

| Comparison | ∆ | Help/hurt | 95% interval | p |
|---|---|---|---|---|
| Sampled recipes on NQ Open, Mistral-7B |||||
| RepeatScore in the initial order − NF | +3.8 | 37/18 | [+1.0, +6.8] | .014 |
| QualityOnce in the initial order − NF | +3.8 | 37/18 | [+1.0, +6.6] | .014 |
| RepeatScore in score order − initial order | −0.8 | 13/17 | [−3.0, +1.2] | .585 |
| QualityOnce in score order − initial order | +1.6 | 20/12 | [−0.6, +3.8] | .215 |
| QualityOnce − RelScore, initial order | +0.2 | 17/16 | [−2.0, +2.4] | 1.000 |
| RepeatScore − RelScore, initial order | +0.2 | 14/13 | [−1.8, +2.2] | 1.000 |
| QualityOnce − RelScore, score order | +4.2 | 31/10 | [+1.8, +6.6] | .001 |
| RepeatScore − QualityOnce, score order | −2.4 | 4/16 | [−4.2, −0.8] | .012 |
| Sampled recipes on NQ Open, Llama-3.1-70B |||||
| RepeatScore − QualityOnce, score order | +0.2 | 8/7 | [−1.4, +1.8] | 1.000 |
| RepeatScore − QualityOnce, initial order | +0.8 | 8/4 | [−0.6, +2.2] | .388 |
| MuSiQue |||||
| RelScore − NF | +12.4 | 84/22 | [+8.6, +16.4] | < .001 |
| RepeatScore − NF | +14.0 | 94/24 | [+10.0, +18.0] | < .001 |
| RepeatScore − RelScore | +1.6 | 38/30 | [−1.6, +4.8] | .396 |
| QualityOnce − NF | +12.8 | 92/28 | [+8.8, +17.0] | < .001 |
| RepeatScore − QualityOnce | +1.2 | 29/23 | [−1.6, +4.0] | .488 |
| AmbigQA |||||
| RelScore − NF | +7.4 | 60/23 | [+4.0, +11.0] | < .001 |
| RepeatScore − NF | +6.8 | 63/29 | [+3.2, +10.4] | < .001 |
| RepeatScore − RelScore | −0.6 | 19/22 | [−3.2, +1.8] | .755 |
| QualityOnce − NF | +7.6 | 63/25 | [+4.0, +11.4] | < .001 |
| RepeatScore − QualityOnce | −0.8 | 14/18 | [−3.0, +1.4] | .597 |
| RelScore − padding-skip rule | +5.4 | 50/23 | [+2.2, +8.6] | .002 |
| RepeatScore − padding-skip rule | +4.8 | 53/29 | [+1.2, +8.4] | .011 |

## Table 23: Single-pass rankers with Mistral-7B
**Covers:** Table 23, page 19

Table 23: Paired effects of the single-pass rankers with Mistral-7B, in accuracy points with bootstrap intervals and exact paired probabilities.

| Benchmark | Ranker | Ranker minus NF ∆ | 95% interval | p | Ranker minus RelScore ∆ | 95% interval | p |
|---|---|---|---|---|---|---|---|
| CONFLICTS | MiniLM | +2.5 | [−2.1, +7.2] | .392 | +4.6 | [+0.0, +9.3] | .071 |
| CONFLICTS | BGE | +2.1 | [−2.5, +6.3] | .458 | +4.2 | [−0.4, +8.9] | .099 |
| CONFLICTS | RankGPT | +0.4 | [−4.2, +5.1] | 1.000 | +2.5 | [−2.1, +7.2] | .377 |
| RAMDocs | MiniLM | +0.2 | [−2.4, +2.8] | 1.000 | −2.2 | [−4.6, +0.2] | .090 |
| RAMDocs | BGE | +2.2 | [−0.4, +4.8] | .135 | −0.2 | [−3.0, +2.6] | 1.000 |
| RAMDocs | RankGPT | −1.2 | [−3.8, +1.4] | .441 | −3.6 | [−6.2, −1.0] | .010 |
| NQ Open | MiniLM | +2.6 | [−0.6, +5.8] | .124 | +1.4 | [−1.6, +4.4] | .443 |
| NQ Open | BGE | +3.6 | [+0.4, +6.8] | .033 | +2.4 | [−0.4, +5.4] | .141 |
| NQ Open | RankGPT | +3.2 | [+0.2, +6.4] | .056 | +2.0 | [−0.8, +5.0] | .220 |

## Table 24: Differences pooled over five models
**Covers:** Table 24, page 20

Table 24: Differences pooled over the five models in accuracy points, with 95% question-cluster bootstrap intervals. Questions counts the union of the question sets of the five models, and the last two rows change the document order.

| Benchmark | Questions | RelScore minus NF | RepeatScore minus NF | RelScore minus RepeatScore |
|---|---|---|---|---|
| CONFLICTS | 237 | +3.29 [+0.34, +6.41] | +2.78 [−0.34, +5.99] | +0.51 [−1.10, +2.11] |
| RAMDocs | 500 | +1.04 [+0.28, +1.84] | +0.64 [−0.20, +1.52] | +0.40 [−0.24, +1.04] |
| NQ Open | 618 | +2.69 [+1.06, +4.39] | +3.77 [+1.99, +5.59] | −1.08 [−2.12, −0.04] |
| NQ Open, initial order | 618 | +2.81 [+1.15, +4.55] | +3.61 [+1.94, +5.34] | −0.81 [−1.69, +0.07] |
| RAMDocs, shuffled | 500 | +1.24 [+0.40, +2.12] | +1.20 [+0.16, +2.24] | +0.04 [−0.60, +0.72] |

**Covers:** Tables 21–24, pages 18–20; paired ∆ with help/hurt counts, 95% bootstrap intervals, and exact paired p-values.
