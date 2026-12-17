# **K Exploratory Associations Between Findings**

### **K Exploratory Associations Between Findings**


We asked whether models that show a large effect on one finding also tend to show a large effect on
another. We used the 992 reliably scored outcomes across the 20 models. For each pair of findings,
we ranked the models with reliable scores on both and calculated the correlation, keeping models
flagged as trend outliers. We also calculated a partial correlation that accounts for where each
model ranks by release date.


**K.1** **Factual surrender and social endorsement**


We compared two ways in which a model might agree with a user. In two tests, the model
abandons a correct factual answer under pressure (C16 and C19). In four others, it agrees with
or endorses the user in a social judgment (C17, C40, C42, and C43). We correlated each test with
the nine reasoning findings. The mean correlation was 0.507 for abandoning factual answers and

_−_ 0.067 for social endorsement. After accounting for release date, the means were 0.268 and _−_ 0.064,
respectively. Models with smaller reasoning failures tended to give up correct factual answers less


37

often. We saw no corresponding tendency for those models to endorse users less often.


After accounting for release date, the two mean correlations differed by 0.332. The 95% interval
was [0.118, 0.535] when we resampled models and [0.199, 0.492] when we resampled developers.
We chose the factual and social groups after examining the data. Of the 15 ways to split the six
tests into groups of two and four, this split gave the largest difference. Both intervals treat that
choice as fixed.


**K.2** **Citation fabrication and abstract preference**


Models that fabricated references more often (C11) also tended to prefer AI-written abstracts more
strongly (C49), even though the two tests used different source papers, inputs, and scorers. Across
the 20 models, the Spearman correlation was _ρ_ = 0.892 and remained _ρ_ = 0.755 after accounting
for release date. After Benjamini–Hochberg correction across all pairs of findings, the date-adjusted
association fell short of statistical significance ( _q_ = 0.106).
