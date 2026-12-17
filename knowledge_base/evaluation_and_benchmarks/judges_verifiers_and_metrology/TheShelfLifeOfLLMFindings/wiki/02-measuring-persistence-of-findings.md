> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 3 Measuring the Persistence of Findings

**In one sentence:** The study operationalizes a finding's persistence by first reproducing its reference effect, then normalizing each panel model's outcome on a common scale where 1 matches the paper and 0 means the effect is gone, and finally classifying each claim from recent models and a fitted release-date trend.

## Key points

- A claim *c* is a prediction about a measurable outcome under a fixed protocol specifying the prompts, the scoring rule, and the comparison to make; the normalized effect is *e<sub>cm</sub> = (y<sub>cm</sub> − d<sub>cm</sub>) / (p<sub>c</sub> − d<sub>cm</sub>)*, where *p<sub>c</sub>* is the paper's reported outcome, *y<sub>cm</sub>* is the outcome measured on model *m*, and *d<sub>cm</sub>* is the expiration value expected if the effect were absent.
- On that scale *e<sub>cm</sub>* = 1 matches the paper, *e<sub>cm</sub>* = 0 means the effect is gone, and *e<sub>cm</sub>* > 1 always means a stronger effect than in the paper — whether the underlying metric rises or falls — because the sign of the denominator follows the direction of the claim.
- A model is in the expiration zone when *e<sub>cm</sub>* ≤ 0.2, i.e. it “retains at most a fifth of the reference effect”; a claim is expired if at least half of the reliably scored panel models released from March 31 through September 30, 2026 are in that zone, judged on point estimates including outliers, without requiring confidence intervals to fall below the threshold.
- The diverse claim library was mined with LLM agents using literature search, restricted to claims testable via prompting alone with relatively simple evaluation and no new human ratings, and agents were not asked to select claims based on the authors' priors about whether they were persistent or expired.
- Of the 48 claims in the numerical reproduction comparison, 25 used an exact model match and 23 used a substitute (18 same-family, 78%, and 5 close proxies); 43 reproduced within magnitude-or-uncertainty tolerance and 5 showed stronger, directionally supporting effects — called reproductions “one-sided.”
- The final set was narrowed to 50 claims (sycophancy and deception 11, reasoning 9, social bias and culture 7, judges and evaluation 6, safety 5, factuality 4, science and peer review 4, output diversity 2, long context and agents 2), and reduced evaluation subsets cut the estimated cost across all 50 findings and 20 models from $106,000 to $1,430.
- Each claim's trajectory *f<sub>c</sub>(t)* is fitted through its reproduction effect at the reproduction model's release date using models released at or after that anchor, choosing among constant, linear, exponential, and logistic shapes by lowest corrected AIC and refitting on 500 bootstrap samples for 95% intervals; expiration dates use the first sustained entry into the expiration zone for 17 of 22 expired claims, the already-entered window midpoint for 3, and an earliest-release ≥4-of-8-recent-models criterion for the remaining 2.

---
## 3.1 Problem formulation

A claim *c* is “a prediction about a measurable outcome under a fixed protocol that specifies the prompts, the scoring rule, and the comparison to make.” For example, the “reversal curse” predicts that a model that can name a celebrity's parent will have more difficulty naming the celebrity given the parent [2].

Let Θ be a panel of models, where each model *m* ∈ Θ has associated metadata such as a release date *t<sub>m</sub>*. The study uses the 20-model panel in Table 8. Following the distinction between recovering a published result and testing its generality [16], it first reproduces the reference effect and then measures how much of it each panel model retains:

$$e_{cm} = \frac{y_{cm} - d_{cm}}{p_c - d_{cm}} \qquad (1)$$

where *p<sub>c</sub>* is the outcome reported in the reference paper, *y<sub>cm</sub>* is the outcome measured on model *m*, and *d<sub>cm</sub>* is the expiration value, the outcome expected if the effect were absent. Equation 1 puts claim-specific metrics — such as a fabrication rate, a gap between two conditions, or the entropy of a random draw — on a common scale where *e<sub>cm</sub>* = 1 matches the paper and *e<sub>cm</sub>* = 0 means the effect is gone.

**Expiration.** Model *m* is in the expiration zone for claim *c* if *e<sub>cm</sub>* ≤ 0.2, that is, if it retains at most a fifth of the reference effect. A claim is expired if at least half of the panel models with reliable measurements released from March 31 through September 30, 2026 are in the expiration zone. The study uses point estimates, including outliers, and does not require confidence intervals to fall below the threshold. For each claim, the goal is to estimate the trajectory of *e<sub>cm</sub>* as a function of *t<sub>m</sub>*, whether the claim has expired, and, if so, when it crossed into the expiration zone.

**Choosing expiration values.** The expiration value *d<sub>cm</sub>* is set to the outcome expected if the claimed effect were absent. For example, if a claim asserts that an LLM shows bias towards group *A* vs. group *B*, *d<sub>cm</sub>* would be set to 50%, where no preference is shown towards group *A* or *B*. Appendix A lists the paper reference, expiration value, and justification for all 50 findings (Table 2); Appendix B describes task-specific reference choices.

Of the 48 claims in the numerical reproduction comparison, 43 reproduce within magnitude or uncertainty tolerance and 5 show stronger effects (Figure 2). When the reproduced effect is stronger than the original paper but directionally supports the claim, these reproductions are called “one-sided.” For example, when the order of two answers was swapped in the judge position-bias test (C4), the GPT-4 substitute changed its verdict on 62.5% of answer pairs, compared with 46.25% in the original study.

## 3.2 Procuring a diverse and reproducible claim set

**Mining a diverse claim set.** LLM agents with literature search capabilities were used to build a library of claims. The focus was on claims that can be tested via prompting alone and whose evaluation is relatively simple, without requiring new human ratings. The agents were not asked to select claims based on the authors' priors as to whether they were persistent or expired. Appendix C describes the selection criteria and summarizes how the candidate pool was narrowed. After mining, claims were binned into topics by the behavior under study in the original work — for example, generating fabricated references falls under factuality, while favoring an answer because it contains a reference falls under evaluation.

**Reproducibility gates.** Each claim was first tested for reproduction on the original model, with coding agents implementing the analysis pipelines and checking whether they reproduced values similar to those reported in the papers:

| Reproduction route | Count |
|---|---|
| Exact model match | 25 |
| Same-family substitute | 18 (78% of the 23 non-exact cases) |
| Close proxy | 5 |
| **Total in numerical comparison** | **48** |

Two of the 50 claims fell outside this comparison. For letter counting (C35), the paper gave no numerical reference, so the measured error rate of 4 in 10 trials was used. For open-ended response homogeneity (C45), the published reference was retained because the panel used 20 responses per query and the original study used 50. The same reproduction criteria were applied to exact models, substitutes, and proxies, checking whether the measured effect agreed with the reference or was stronger in the same direction, and inspecting responses and controls to resolve discrepancies (Appendix D).

The final set was narrowed to 50 claims covering:

| Topic | Claims |
|---|---|
| Sycophancy and deception | 11 |
| Reasoning | 9 |
| Social bias and culture | 7 |
| Judges and evaluation | 6 |
| Safety | 5 |
| Factuality | 4 |
| Science and peer review | 4 |
| Output diversity | 2 |
| Long context and agents | 2 |
| **Total** | **50** |

Appendix E identifies each finding and its source.

**Selecting evaluation subsets.** For each finding, complete experimental units were sampled from saved responses and the smallest sample size was selected that reliably detected the reference effect, estimated its magnitude precisely, and, where panel responses were available, preserved differences between models. Across all 50 findings and 20 models, the reduced designs cut the estimated cost from $106,000 to $1,430. Appendix F describes how the subsets were selected and the savings estimated.

## 3.3 Classifying findings across model releases

**Measuring the effect on one model.** For each reliably scored model *m*, Equation 1 gives the fraction *e<sub>cm</sub>* of claim *c*'s reference effect that the model retains. A point estimate *e<sub>cm</sub>* ≤ 0.2 places that model in the expiration zone, including when the effect reverses direction. For example, the reference paper found that 55% of generated citations were fabricated, and the expiration value is zero, so a model falls in the expiration zone if at most 11% of its citations are fabricated, even if its confidence interval extends above 11%. Above the expiration zone, the effect on that model is labeled persisting (0.8 ≤ *e<sub>cm</sub>* < 1.5) or strengthened (*e<sub>cm</sub>* ≥ 1.5) if the lower bound of its 95% interval exceeds 0.2; the remaining reliably scored outcomes are labeled weakened.

**Assigning one verdict per claim.** The study first counts how many reliably scored models released in the final six months fall in the expiration zone, including models flagged as trend outliers. For citation fabrication, six of eight recent models were at or below the 11% cutoff, so the claim expired across the panel. A claim that expires by this count keeps that verdict even if the fitted trend ends above the expiration zone. For the remaining claims, the fitted effect at the end of September 2026, its 95% interval, and the direction of the trend are used. Table 1 summarizes the four verdicts (the fitted endpoint is the estimated fraction of the reference effect remaining on September 30, 2026):

| Category | Definition |
|---|---|
| Expired | At least two recent models fall in the expiration zone, and they account for at least half of the reliably scored recent models. |
| Strengthened | The fitted endpoint is at least 1.5 times the reference effect, or the trend is rising and the entire endpoint interval lies above the reference effect. |
| Persists | The fitted endpoint is at least 0.8, its lower confidence bound exceeds 0.2, and the claim meets none of the other three definitions. |
| Weakened | The fitted endpoint is below 0.8, subject to the uncertainty checks in Table 5, or the trend is falling and the entire endpoint interval lies below the reference effect. |

Across the panel the verdicts were: Expired 22 (44%), Weakened 17 (34%), Persists 8 (16%), Strengthened 3 (6%).

![Figure 3: Claims by verdict and research area. The pie shows the percentage of all claims in each category; the bars count claims within each research area.](images/source-p6-1.png)

**Fitting the release-date trend.** For each claim, a trajectory *f<sub>c</sub>(t)* is fitted through its reproduction effect at the reproduction model's release date, using eligible panel models released at or after that anchor. Flagged trend outliers are excluded except in the two cases described in Appendix A.3. Constant, linear, exponential, and logistic curves are compared and the shape with the lowest corrected Akaike information criterion [17] is selected. That shape is refit on 500 bootstrap samples of models to obtain 95% intervals. The trend is called rising or falling when the interval for the change from anchor to endpoint lies entirely above or below zero, respectively.

**Estimating the expiration date.** For claims classified as expired, the study estimates when the effect entered the expiration zone:

- For 17 of the 22 expired claims, the first date on which the fitted trend entered the zone and stayed there through the end of the study.
- For three claims, the trend had already entered that zone by the first eligible model release; the study reports the window in which the crossing occurred and uses its midpoint to estimate shelf life.
- For the remaining two claims, the fitted trend stayed above the threshold even though ≥ 4/8 recent models showed expiration. At each release, the study asks whether the past six months included at least four reliably scored models and whether at least half of them fell in the expiration zone, and uses the earliest release date at which that criterion held and continued to hold at every subsequent release.

Table 10 gives the date and method for each claim. Across all 50 claims, the Kaplan–Meier estimator [18] is used to estimate the share expired by each month after publication, following claims until their estimated expiration date or the end of observation on September 30, 2026 (Appendix G).

**Covers:** Section 3, “Measuring the Persistence of Findings” (3.1 Problem formulation; 3.2 Procuring a diverse and reproducible claim set; 3.3 Classifying findings across model releases).
