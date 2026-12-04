[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Edit-Cap Regret Scaling, Related Work, and Conclusion
**In one sentence:** Simulations confirm the edit-cap regret term scales as order (N/m)L with slope 1.06 and a constant-factor match to theory, related work positions the model against assortment, censored-feedback, and memory-curation literature, and the conclusion restates pool-independent size bounds and small optimal files.
## Key points
- Figure 2 plots cap-term regret against N/m on log-log axes for epoch lengths L = 10, 20, and 40, with Theorem 3 lower bound and Theorem 2 cap-term upper bound lines.
- Simulations use m ∈ {2, 4, 8, 16} and L ∈ {10, 20, 40} for 60 settings, reporting only the first epoch of each test batch plus transition-to-final-file regret.
- At each epoch length the log-log slope of cap term vs N/m is 1.06 with 95% interval [1.03, 1.09], and variation across same-N/m settings is smaller than the plotted marker.
- For every setting with N ≥ 4m the cap-term to lower-bound ratio is 4.1–5.4, and the cap term stays below the upper bound in all 60 settings.
- Assortment literature gives costed/capped relaxations and learning policies but bounds revenue under fixed choice models, while this work bounds optimal file size under attention capacity with signed gains and a growing pool.
- The per-period renewing edit cap differs from switch-budget, switch-count-output, batched/streaming, and switching-cost bandits because the untried pool shrinks at a fixed rate with matched upper and lower edit-cap terms.
- Prior LLM memory systems use additive or submodular value where appending positive-marginal items is safe, modeling no attention competition, no censoring outside the file, and no regret bound under a review cap.
---
## Figure 2: regret from the edit limit
**Covers:** Figure 2 caption and surrounding text (L = 10, L = 20, L = 40 panels)

| Panel | Epoch length | Axes | Lines shown |
|---|---|---|---|
| 1 | L = 10 | log-log: cap-term regret vs N/m | lower bound (thm:lower), upper bound cap term (thm:etc, cap term) |
| 2 | L = 20 | log-log: cap-term regret vs N/m | lower bound (thm:lower), upper bound cap term (thm:etc, cap term) |
| 3 | L = 40 | log-log: cap-term regret vs N/m | lower bound (thm:lower), upper bound cap term (thm:etc, cap term) |

> "Figure 2: Regret from the edit limit against N/m. Both axes use logarithmic scales. Each panel uses a different epoch length L. Each point combines simulation settings with the same N/m. The lines show the lower bound from Theorem 3 and the cap term of the upper bound from Theorem 2. The variation across settings with the same N/m is smaller than the plotted marker."

## Simulation validation of the (N/m)L cap term
**Covers:** 60-setting experiment (m ∈ {2,4,8,16}, L ∈ {10,20,40})

- Settings: "m ∈ {2, 4, 8, 16}, and L ∈ {10, 20, 40}, which gives 60 settings (Appendix D.3)."
- Reported quantity: "We report the cap term of the regret: the regret from the first epoch of each test batch and from the transition to the final file."
- Slope: "At each epoch length, the log-log slope of the cap term against N/m is 1.06, with a 95% interval of [1.03, 1.09] (Figure 2)."
- Ratio and bound check: "For every setting with N ≥ 4m, the ratio of the cap term to the lower bound is between 4.1 and 5.4, and the cap term stays below the upper bound in all 60 settings."
- Interpretation: "The edit-cap term is therefore of order (N/m)L, and the bounds of Theorems 2 and 3 differ by a constant factor."

## Related work
**Covers:** Section 6 RELATED WORK

### Assortment with product costs and capacity
- Nearest strand: per-item cost (Kunnumkal and Martínez-de Albéniz, 2019; Feldman and Paul, 2019) and cardinality/space constraint (Rusmevichientong et al., 2010; Désir et al., 2022).
- Under Appendix B choice model the optimal assortment is revenue-ordered (Talluri and van Ryzin, 2004); costed and capped versions are hard with relaxations, approximation schemes, and learning policies.
- Contrast: "They bound revenue under a fixed choice model and supply algorithms. We bound the size of the optimal file under an attention capacity, with signed gains and a growing pool, and we study structure: the size bound, accretion, and the no-dilution converse."

### Other choice models
- Shared dilution (2) contains the general attraction model (Gallego et al., 2015); monotone dilution (Assumption 1) is regularity, giving tight revenue-ordered guarantees (Berbeglia and Joret, 2020) within regular / random-utility / consideration-set classes (Gallego and Iravani, 2024).
- Attention models assume per-item consideration probability does not increase as the menu grows (Lleras et al., 2017; Cattaneo et al., 2021) — per-item, not a cap on the sum.
- Multipurchase models let total mass exceed one (Abdallah et al., 2026), as this one does, but with additive payoffs; "We know of no choice model that takes a capacity on total choice probability as a primitive."

### Learning with censored feedback and edit budgets
- Observation model descends from apple tasting (Helmbold et al., 2000) and partial monitoring (Bartók et al., 2014); novelty is that "the map depends on the file through dilution."
- Contrasts: global switch budget with linear regret phase below number of arms (Simchi-Levi and Xu, 2023; Altschuler and Talwar, 2021); switch count as output (Dong et al., 2020); batched/streaming limits (Perchet et al., 2016; He et al., 2025); apple tasting with switching cost of order √T (Cesari and Colomboni, 2026).
- "Our cap differs from all of these: it is a per-period cap on edits that renews, so the untried part of the pool shrinks at a fixed rate, and the resulting edit-cap term is matched above and below."

### LLM context and memory curation
- Systems editing AGENTS.md-kind files: probing/refining (Shepard and Albrecht, 2026), edit budget with token-cost pruner (Xia et al., 2026), tracking which edit fixed/broke what (Ma et al., 2026), compiling trajectories behind replay gates (Qiu et al., 2026), user corrections into enforced instructions (Zhou et al., 2026).
- Optimization framings: constrained retention (Kang et al., 2026), promotion under token budget (Annapureddy and Thamatani, 2026), per-task allocation (Sharma et al., 2026), knapsack compression (Zhang et al., 2026b), value-minus-harm scores (Wu et al., 2026), bandit over memory operations (Jiang et al., 2026).
- "All use additive or submodular value, under which appending an item with positive marginal value is safe."
- Empirical context: file growth (Chakrabarti, 2026; Chatlatanagulchai et al., 2025), per-session cost (Gloaguen et al., 2026; Lulla et al., 2026), compliance reduction as instructions accumulate (Jaroslawicz et al., 2025; Harada et al., 2025; Vasileva, 2026), with no size effect at real-file sizes (McMillan, 2026; Zhang et al., 2026a).
- "None models compliance as choice: no item competes with the others for attention, no signal is censored outside the file, and no result bounds regret under a review cap."

## Conclusion
**Covers:** Section 7 CONCLUSION

- Model: "We model context curation as an assortment problem with token costs, attention capacity, and censored feedback."
- Size result: "the optimal file size has a bound that does not depend on the candidate pool" and "As the number of instructions with positive standalone value grows without bound, appending all of them can become arbitrarily worse than optimal selection."
- Learning: distinguishes compliance from value; "compliance and harm observations do not identify gain magnitudes"; two sightings within a time window minimize false/delayed admission loss under stated conditions; with measured gains plus identification assumptions, a learning guarantee under file-edit limits follows with upper and lower bounds matching the edit term up to constants.
- Empirical: two-language-model experiments show large files can reduce gross value even before token penalty; best tested files stay small as pool grows under chosen penalty; published benchmark shows lower average compliance at high instruction counts; simulations reproduce predicted edit-limit regret scaling.
- Open questions: "which weaker conditions permit value identification when instructions interact in different ways" and "whether curation based on measured task gains improves agent performance under actual limits on file edits."
