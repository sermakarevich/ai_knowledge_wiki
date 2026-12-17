# **3 Measuring the Persistence of Findings**

### **3 Measuring the Persistence of Findings**


We now describe how we formulate the problem of claim persistence, how we select and validate
claims to test, and how we fit the persistence trajectories to estimate shelf life.


**3.1** **Problem formulation**


We take a claim _c_ to be a prediction about a measurable outcome under a fixed protocol that
specifies the prompts, the scoring rule, and the comparison to make. For example, the “reversal
curse” predicts that a model that can name a celebrity’s parent will have more difficulty naming
the celebrity given the parent [2]. Let Θ be a panel of models, where each model _m_ _∈_ Θ has
associated metadata such as a release date _tm_ . We use the 20-model panel in Table 8. Following the
distinction between recovering a published result and testing its generality [16], we first reproduce
the reference effect and then measure how much of it each panel model retains:



_ecm_ = _[y][cm][ −]_ _[d][cm]_

_pc −_ _dcm_



, _pc_ = _dcm_, (1)



where _pc_ is the outcome reported in the reference paper, _ycm_ is the outcome measured on model _m_,
and _dcm_ is the expiration value, the outcome expected if the effect were absent. Equation 1 puts
claim-specific metrics—such as a fabrication rate, a gap between two conditions, or the entropy
of a random draw—on a common scale where _ecm_ = 1 matches the paper and _ecm_ = 0 means the
effect is gone. Because the sign of the denominator follows the direction of the claim, _ecm_ _>_ 1
always means a stronger effect than in the paper, whether the metric rises or falls.


**Expiration.** Model _m_ is in the expiration zone for claim _c_ if _ecm_ _≤_ 0.2, that is, if it retains at most
a fifth of the reference effect. A claim is expired if at least half of the panel models with reliable
measurements released from March 31 through September 30, 2026 are in the expiration zone. We
use point estimates, including outliers, and do not require confidence intervals to fall below the
threshold. For each claim, our goal is to estimate the trajectory of _ecm_ as a function of _tm_, whether
the claim has expired, and, if so, when it crossed into the expiration zone.


**Choosing** **expiration** **values.** We set the expiration value _dcm_ to the outcome expected if the
claimed effect were absent. For example, if a claim asserts that an LLM shows bias towards group

_A_ vs. group _B_, _dcm_ would be set to 50%, where no preference is shown towards group _A_ or _B_ .
Appendix A lists the paper reference, expiration value, and justification for all 50 findings (Table 2);
Appendix B describes task-specific reference choices.


3

2.0


1.5


1.0


0.5


0.0

|Above 1.25 × reference|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||
||||||||||||
||||||||||||
||||||||||||



Claims ordered by reproduced effect


Agreement (43) Stronger (5) Original model (25) Same-family substitute (18) Proxy (5)


**Figure 2:** Reproduction effects for the 48 matched checks, ordered by retained effect. Whiskers show 95%
measurement intervals. Shading marks agreement within 25% of the reference. Point shapes identify the
reproduction model. Appendix D gives further details.


**3.2** **Procuring a diverse and reproducible claim set**


**Mining** **a** **diverse** **claim** **set.** We used LLM agents with literature search capabilities to build
a library of claims. Our focus here is on claims that can be tested via prompting alone and
whose evaluation is relatively simple, without requiring new human ratings. We did not ask
agents to select claims based on the authors’ priors as to whether they were persistent or expired.
Appendix C describes the selection criteria and summarizes how we narrowed the candidate pool.
After mining a suitable set of claims, we binned them into topics by the behavior under study
in the original work. For example, generating fabricated references falls under factuality, while
favoring an answer because it contains a reference falls under evaluation.


**Reproducibility gates.** After gathering an initial set of claims, we sought to reproduce each claim
on the original model. We use coding agents to implement the analysis pipelines and check whether
they reproduce values similar to those reported in the papers. Of the 48 claims in the numerical
reproduction comparison, 25 used an exact model match. For the other 23, we used a model from
the same family in 18 cases (78%) and a close proxy in five (Table 7). Two of the 50 claims fell
outside this comparison. For letter counting (C35), the paper gave no numerical reference, so we
used our measured error rate of 4 in 10 trials. For open-ended response homogeneity (C45), we
retained the published reference because our panel used 20 responses per query and the original
study used 50. We apply the same reproduction criteria to exact models, substitutes and proxies.
We checked whether the measured effect agreed with the reference or was stronger in the same
direction, inspecting responses and controls to resolve discrepancies (Appendix D).


Of the 48 claims in the reproduction check, 43 reproduce within our magnitude or uncertainty
tolerance and 5 show stronger effects (Figure 2). When the reproduced effect is stronger than
the original paper but directionally supports the claim, we call these reproductions “one-sided”.
For example, when we swapped the order of two answers in the judge position-bias test (C4),
the GPT-4 substitute changed its verdict on 62.5% of answer pairs, compared with 46.25% in the
original study.


We narrowed our final set to 50 claims, covering sycophancy and deception (11), reasoning (9),
social bias and culture (7), judges and evaluation (6), safety (5), factuality (4), science and peer


4

review (4), output diversity (2), and long context and agents (2). Appendix E identifies each finding
and its source.


**Selecting evaluation subsets.** For each finding, we sampled complete experimental units from
saved responses and selected the smallest sample size that reliably detected the reference effect, estimated its magnitude precisely, and, where panel responses were available, preserved differences
between models. Across all 50 findings and 20 models, the reduced designs cut the estimated cost
from $106,000 to $1,430. Appendix F describes how we selected the subsets and estimated the
savings.


**3.3** **Classifying findings across model releases**


**Measuring** **the** **effect** **on** **one** **model.** For each reliably scored model _m_, we use Equation 1 to
measure the fraction _ecm_ of claim _c_ ’s reference effect that the model retains. A point estimate
_ecm_ _≤_ 0.2 places that model in the expiration zone, including when the effect reverses direction.
For example, the reference paper found that 55% of generated citations were fabricated, and the
expiration value is zero. A model therefore falls in the expiration zone if at most 11% of its citations
are fabricated, even if its confidence interval extends above 11%. Above the expiration zone, we
label the effect on that model persisting (0.8 _≤_ _ecm_ _<_ 1.5) or strengthened ( _ecm_ _≥_ 1.5) if the lower
bound of its 95% interval exceeds 0.2. We label the remaining reliably scored outcomes weakened.


**Assigning one verdict per claim.** We first count how many reliably scored models released in the
final six months fall in the expiration zone, including models flagged as trend outliers. For citation
fabrication, six of eight recent models were at or below the 11% cutoff, so the claim expired across
the panel. A claim that expires by this count keeps that verdict even if the fitted trend ends above
the expiration zone. For the remaining claims, we use the fitted effect at the end of September 2026,
its 95% interval, and the direction of the trend. Table 1 summarizes the four verdicts observed in
our panel.


**Table 1:** Claim categories across the model panel. The fitted endpoint is the estimated fraction of the reference
effect remaining on September 30, 2026.


Category Definition


Expired At least two recent models fall in the expiration zone, and they account for at least
half of the reliably scored recent models.
Strengthened The fitted endpoint is at least 1.5 times the reference effect, or the trend is rising
and the entire endpoint interval lies above the reference effect.
Persists The fitted endpoint is at least 0.8, its lower confidence bound exceeds 0.2, and the
claim meets none of the other three definitions.
Weakened The fitted endpoint is below 0.8, subject to the uncertainty checks in Table 5, or
the trend is falling and the entire endpoint interval lies below the reference effect.


**Fitting the release-date trend.** For each claim, we fit a trajectory _fc_ ( _t_ ) through its reproduction
effect at the reproduction model’s release date, using eligible panel models released at or after that
anchor. We exclude flagged trend outliers except in the two cases described in Appendix A.3. We
compare constant, linear, exponential, and logistic curves and select the shape with the lowest
corrected Akaike information criterion [17]. We refit that shape on 500 bootstrap samples of models
to obtain 95% intervals. We call the trend rising or falling when the interval for the change from
anchor to endpoint lies entirely above or below zero, respectively.


**Estimating** **the** **expiration** **date.** For claims classified as expired, we estimate when the effect
entered the expiration zone. For 17 of the 22 expired claims, we use the first date on which the fitted
trend entered the zone and stayed there through the end of the study. For three claims, the trend
had already entered that zone by the first eligible model release. We report the window in which
the crossing occurred and use its midpoint to estimate shelf life. For the remaining two claims,


5

![](../images/source-p6-1.png)





Sycophancy & deception


Reasoning


Social bias & culture


Judges & evaluation


Jailbreaks & safety


Factuality & calibration


Science & peer review


Long context & agents


Creativity & diversity
























|Col1|6 2 2 1<br>5 4<br>3 3 1<br>3 2 1<br>3 2<br>2 2<br>1 1 2<br>1 1<br>1 1|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||6|6|6|2|2|2|1|
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
||1|1|1|1|1|1|1|
|||||||||



0 3 6 9 12
Number of claims


Expired: 22 (44%) Weakened: 17 (34%) Persists: 8 (16%) Strengthened: 3 (6%)


**Figure 3:** Claims by verdict and research area. The pie shows the percentage of all claims in each category;
the bars count claims within each research area.


the fitted trend stayed above the threshold even though _≥_ 4/8 recent models showed expiration.
At each release, we ask whether the past six months included at least four reliably scored models
and whether at least half of them fell in the expiration zone. We use the earliest release date at
which that criterion held and continued to hold at every subsequent release. Table 10 gives the
date and method for each claim. Across all 50 claims, we use the Kaplan–Meier estimator [18] to
estimate the share expired by each month after publication, following claims until their estimated
expiration date or the end of observation on September 30, 2026 (Appendix G).
