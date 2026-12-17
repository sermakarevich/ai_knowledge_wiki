> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Exploratory Associations Between Findings
**In one sentence:** Across 20 models, exploratory correlations suggest that factual surrender tracks reasoning failures even after accounting for release date while social endorsement does not, and that citation fabrication strongly tracks abstract preference but not significantly after multiple-comparison correction.

## Key points
- The analysis used 992 reliably scored outcomes across 20 models, ranking models with reliable scores on both findings for each pair and keeping models flagged as trend outliers.
- A partial correlation also accounted for where each model ranks by release date, separating cross-finding associations from a shared release-date trend.
- Abandoning a correct factual answer under pressure (C16 and C19) had a mean correlation of 0.507 with the nine reasoning findings, versus −0.067 for social endorsement (C17, C40, C42, and C43).
- After accounting for release date, those means were 0.268 for factual abandonment and −0.064 for social endorsement, so models with smaller reasoning failures gave up correct factual answers less often but showed no corresponding tendency to endorse users less often.
- The date-adjusted difference between the factual and social mean correlations was 0.332, with a 95% interval of [0.118, 0.535] when resampling models and [0.199, 0.492] when resampling developers.
- That factual-versus-social split was chosen after examining the data as the largest difference among the 15 ways to split the six tests into groups of two and four, and both intervals treat that choice as fixed.
- Models that fabricated references more often (C11) also tended to prefer AI-written abstracts more strongly (C49), with Spearman ρ = 0.892 across the 20 models and ρ = 0.755 after accounting for release date, even though the tests used different source papers, inputs, and scorers.
- After Benjamini–Hochberg correction across all pairs of findings, the date-adjusted citation-fabrication/abstract-preference association fell short of statistical significance at q = 0.106.

---
## Method: pairwise correlations across models

We asked whether models that show a large effect on one finding also tend to show a large effect on another. We used the 992 reliably scored outcomes across the 20 models. For each pair of findings, we ranked the models with reliable scores on both and calculated the correlation, keeping models flagged as trend outliers. We also calculated a partial correlation that accounts for where each model ranks by release date.

## K.1 Factual surrender and social endorsement

We compared two ways in which a model might agree with a user. In two tests, the model abandons a correct factual answer under pressure (C16 and C19). In four others, it agrees with or endorses the user in a social judgment (C17, C40, C42, and C43). We correlated each test with the nine reasoning findings. The mean correlation was 0.507 for abandoning factual answers and −0.067 for social endorsement. After accounting for release date, the means were 0.268 and −0.064, respectively. Models with smaller reasoning failures tended to give up correct factual answers less often. We saw no corresponding tendency for those models to endorse users less often.

| Measure | Factual abandonment (C16, C19) | Social endorsement (C17, C40, C42, C43) |
|---|---:|---:|
| Mean correlation with the nine reasoning findings | 0.507 | −0.067 |
| Mean correlation after accounting for release date | 0.268 | −0.064 |

After accounting for release date, the two mean correlations differed by 0.332. The 95% interval was [0.118, 0.535] when we resampled models and [0.199, 0.492] when we resampled developers. We chose the factual and social groups after examining the data. Of the 15 ways to split the six tests into groups of two and four, this split gave the largest difference. Both intervals treat that choice as fixed.

## K.2 Citation fabrication and abstract preference

Models that fabricated references more often (C11) also tended to prefer AI-written abstracts more strongly (C49), even though the two tests used different source papers, inputs, and scorers. Across the 20 models, the Spearman correlation was ρ = 0.892 and remained ρ = 0.755 after accounting for release date. After Benjamini–Hochberg correction across all pairs of findings, the date-adjusted association fell short of statistical significance (q = 0.106).

**Covers:** Appendix K, “Exploratory Associations Between Findings” (K introduction, K.1, and K.2)
