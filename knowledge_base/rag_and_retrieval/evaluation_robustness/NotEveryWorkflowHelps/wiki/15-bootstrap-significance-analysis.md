> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Bootstrap Significance Analysis: Paired Inference, Matched-Coverage Admission, and Cross-Map Sensitivity
**In one sentence:** Retaining paired covariance tightens certification margins and admits far more truly positive regions, and simultaneous-LCB admission beats mean-gain / mean-ranking controls on utility and downside at matched intervention counts across fixed, null-calibrated, and cross-map checks.
## Key points
- 120 outer bootstrap samples preserved dataset-by-region counts, kept all continuations of a question together, and used 2,000 inner studentized max-_t_ resamples for simultaneous one-sided 95% lower bounds, with regions with fewer than 120 distinct original questions left unsupported.
- The paired procedure resampled workflow and bare together with outer/inner seeds 2026092100 + _r_ and 2026100100 + _r_ for _r_ = 0, ..., 119, while the covariance-ignored control resampled arms separately and used the sum of marginal variances with unchanged point estimates.
- Retaining covariance reduced the mean margin by 61.6% and increased positive-region admission from 30.7% to 99.4%, where admission is the fraction of the six supported regions with positive independent-audit mean gain that received a positive bound.
- At matched 75.31% intervention counts over 1,000 paired-bootstrap repetitions, the 95% simultaneous-LCB rule beats the mean-gain threshold by +0.64 utility points, cutting regressions by 53.2%, severe regressions by 70.8%, and 5% tail loss by 35.3%.
- Under the centered empirical null with zero stratum means, the 95% rule admitted at least one region in 47 of 1,000 null resamples (4.7%; 95% Wilson interval 3.6–6.2%), with no-admission rates of 89.4%, 95.3%, and 98.8% at nominal 90%, 95%, and 99% levels.
- In the fixed-library comparison at the same 75.93% coverage, simultaneous-LCB admission raises utility from 9.14 to 9.92 points and reduces negative assignments from 2.43% to 0.00%, with paired reductions of 0.93 points for regressions, 0.55 points for severe regressions, and 3.22 points for tail loss.
- LCB beats matched mean ranking on all three end-to-end reconstructions (_P_1–_P_3) and on nine of ten partition redraws, with positive hierarchical cluster-weighted improvements on all four outcomes; all five default candidates occupy certified regions, while at eight candidates two are pruned because they occupy no certified region.
---
## Paired bootstrap with covariance retained
**Covers:** C.5.8 tail — 120 outer samples and covariance control

The chunk states:

> "We drew 120 outer bootstrap samples, preserving dataset-by-region counts and keeping all continuations of a question together. Each outer sample used 2,000 inner studentized max-_t_ resamples for simultaneous one-sided 95% lower bounds; regions with fewer than 120 distinct original questions remained unsupported."

Details:

- For outer repetition _r_ = 0, ..., 119, outer and inner seeds were 2026092100 + _r_ and 2026100100 + _r_.
- "The paired procedure resampled workflow and bare together."
- "The covariance-ignored control resampled arms separately and used the sum of their marginal variances, leaving point estimates unchanged."
- "Margins were averaged across supported regions within each repetition."
- "Positive-region admission measured the fraction of the six supported regions with positive independent-audit mean gain that received a positive bound."
- "Retaining covariance reduced the mean margin by 61.6% and increased admission from 30.7% to 99.4% (Table 30b)."
- "Covariance-aware outcome inference gave the same bounds as paired inference on the same observations."

## Certification beyond reduced intervention
**Covers:** C.5.9 — admission at matched intervention counts and null calibration

The comparison used "the same frozen regions, candidate, and augmented fixed-candidate certification and test banks":

- "Each of 1,000 outer paired-bootstrap repetitions resampled certification questions within dataset-by-region strata and test questions within datasets."
- "All arm outcomes and continuation replicates remained attached to their question."
- "These repetitions measured resampling variability conditional on the fixed executor, library, regions, and recorded outputs."
- "Independent deterministic streams were used for certification, test, and inner bootstrap resampling."
- "Each certification sample used 2,000 studentized max-_t_ resamples, retaining the original 120-question support rule."
- "The same inner draws supplied 90%, 95%, and 99% simultaneous bounds over the supported frozen regions."
- "Candidates were never reselected."
- "The mean-gain control intervened on exactly the same number of test questions as the 95% rule within each repetition. It ranked questions by decreasing certification-fold regional mean gain. A precommitted random ordering resolved ties. Matching used test states without test outcomes."

Table 31: **Admission at matched intervention counts.** "Means over 1,000 paired-bootstrap repetitions of the augmented fixed-candidate certification and test banks. Utility is reported relative to mean-gain admission. Query-level regression and severe regression follow Eq. 13; tail loss follows Eq. 15; all rates use the full test set as the denominator and include zero-valued fallback."

| Rule | Intervene (%) | ∆ _U_ vs. mean | Regress (%) | Severe (%) | Tail loss |
|---|---|---|---|---|---|
| Mean-gain threshold | 75.31 | 0.00 | 1.58 | 0.72 | 9.04 |
| Simultaneous LCB, 95% | 75.31 | +0.64 | 0.74 | 0.21 | 5.85 |

Reported effects:

- "At matched intervention counts, the 95% rule improves both mean utility and query-level downside relative to the mean-gain threshold (Table 31). It reduces all regressions by 53.2%, severe regressions by 70.8%, and 5% tail loss by 35.3%."
- "The rule repairs 2.16% of test answers and regresses 0.74%; repairs change F1 < 1 to F1 = 1. Both percentages use all test questions as the denominator."
- "Using shared outer-bootstrap indices, the LCB-minus-mean differences are +0.64 utility points (95% CI [0.39, 0.89]), −0.84 percentage points for regression ([−1.08, −0.61]), −0.51 points for severe regression ([−0.67, −0.35]), and −3.19 tail-loss points ([−3.86, −2.52])."

Null calibration:

- "We assessed null calibration separately by centering the certification paired differences within each dataset-by-region stratum. The centered bank defined an empirical null with zero stratum means."
- "We drew 1,000 further outer bootstrap samples from this bank using independent deterministic streams and reapplied the LCB admission rule."
- "No-admission rates were 89.4%, 95.3%, and 98.8% at nominal levels of 90%, 95%, and 99%."
- "The 95% rule admitted at least one region in 47 of 1,000 null resamples, or 4.7% (95% Wilson interval, 3.6–6.2%)."
- "The calibration summarized rejection under the centered empirical null, conditional on the recorded certification sample."

## Fixed-library deployment components
**Covers:** C.5.10 — varying the deployment rule with workflows, scores, and regions fixed

Design:

- "Finally, we held the five workflows, four state scores, and eight regions fixed while varying the deployment rule."
- "This comparison reused the auxiliary 4,000/2,000/3,000 growing, certification, and test questions from Appendix C.5.8, with the same ten training/execution seeds."
- "Growing exposed one uniformly assigned candidate and bare per question."
- Selection used "the inverse-probability-weighted growing-fold gains in Appendix B.2, then froze those choices before certification."
- "Following SkillGen's paired net-gain gate (Ma et al., 2026), we first evaluated a utility-adapted positive-mean rule for one globally selected workflow. It admitted that workflow everywhere when its overall certification mean was positive."
- "Regional gating retained the same workflow only in regions with positive certification means."
- "After regional workflow selection, a development-threshold control chose a cutoff from {0, 0.002, 0.004, 0.008, 0.016} before test evaluation."
- "A second mean-based control ranked the frozen assignments by certification-fold regional mean gain and retained assignments until matching the simultaneous-LCB policy's intervention count."
- "The final control instead admitted assignments with positive simultaneous one-sided 95% lower bounds, using 2,000 max-_t_ resamples from a deterministic stream."
- "Coverage matching used only frozen test-state frequencies and certification scores; no test outcome entered ranking or count matching."
- "Unsupported or rejected assignments returned bare."
- "Each controller accessed only its frozen candidate and bare during certification. Four continuations per arm gave 32,000 exposed growing continuations and 16,000 certification continuations per controller and seed."
- "The shared certification bank recorded all six actions, totaling 48,000 continuations, without exposing unselected outcomes to a controller."
- "Test recorded one continuation per action; the separate audit bank recorded four."
- "Auxiliary collection and fitting were accounted separately from the primary 27.8 and 101.0 GPU-hour totals."
- "No target-executor data entered this Qwen3-8B comparison or updated the main transfer map."

Table 32: **Deployment controls sharing the candidate library.** "Means over the same ten training/execution seeds as the paired-learning comparison; gain is in utility points. Negative assignments are the percentage of all test questions assigned a workflow with negative independent-audit mean gain in its region. The denominator includes fallback questions, whose assigned gain is zero. Regression and severe regression are query-level outcomes defined in Eq. 13; tail loss follows Eq. 15."

| Deployment rule | Intervene (%) | ∆ _U_ | Negative (%) |
|---|---|---|---|
| Global net-gain gate | 100.00 | 3.35 | 23.83 |
| Same candidate + regional gate | 76.17 | 7.15 | 0.00 |
| Regional selection + dev. mean threshold | 77.21 | 9.58 | 1.24 |
| Regional selection + matched mean ranking | 75.93 | 9.14 | 2.43 |
| Regional selection + simultaneous LCB | 75.93 | 9.92 | 0.00 |

Reported effects:

- "Regional gating increased mean gain from 3.35 to 7.15 points while retaining the same workflow."
- "Regional selection with the development-selected mean threshold increased it to 9.58 points."
- "At the same 75.93% intervention coverage, simultaneous-LCB admission increases utility from 9.14 to 9.92 points and reduces negative assignments from 2.43% to zero (Table 32)."
- "The paired utility difference is +0.78 points (95% CI [0.51, 1.05])."
- "The two rules differ in two boundary regions: matched mean ranking retains weakly supported assignments, whereas the simultaneous bound replaces them with better-supported assignments at the same test-set intervention count."
- "On the same paired records, query-level regressions fall from 1.61% to 0.68%, severe regressions from 0.73% to 0.18%, and 5% tail loss from 8.37 to 5.15 points."
- "The corresponding paired reductions are 0.93 percentage points ([0.69, 1.17]), 0.55 percentage points ([0.38, 0.72]), and 3.22 tail-loss points ([2.56, 3.88])."
- "This _P_1 contribution is included in the _P_1 cluster of the cross-map analysis below."
- "The fixed-library comparison separated regional gating from candidate selection, while Appendix C.5.9 examined admission uncertainty at matched intervention counts."
- "These adapted controls are distinct from the native SkillGen comparison in Table 39."

## Cross-map split-sensitivity analysis
**Covers:** C.5.11 — thirteen fitted maps with nested dependence (Table 33)

Design:

- "The fixed _P_1 map shows a clear LCB advantage over matched regional mean ranking."
- Thirteen fitted maps were tested: "the three end-to-end reconstructions _P_1–_P_3 and ten redraws of the growing/certification partition."
- "The three reconstructions use independently built libraries and execution ledgers."
- "The ten redraws share the _P_1 workflow library and held-out paired execution ledger and therefore quantify split sensitivity rather than independent pipeline reconstruction."
- "Each fitted map freezes its assignments before evaluation; matched mean ranking is constrained to the LCB policy's intervention count."

Table 33: **Cross-map certification results with nested dependence.** "Differences are LCB minus matched mean ranking. Utility is in points; positive regression and tail reductions mean lower query-level downside under LCB. Regression uses Eq. 13; tail loss uses Eq. 15. Bracketed values are paired 95% intervals for the fixed _P_1 map. Counts indicate favorable end-to-end reconstructions, and the all-fitted row reports the signs of the hierarchical cluster-weighted estimates. The hierarchical block bootstrap treats _P_1–_P_3 as top-level clusters, samples redraws only within the _P_1 cluster, and resamples question IDs within their execution ledgers; redraws do not count as independent replications."

| Scope | Maps | ∆ _U_ | Regress. reduction | Severe reduction | Tail-loss reduction |
|---|---|---|---|---|---|
| Fixed _P_1 map | 1 | +0.780 [0.510, 1.050] | 0.93 [0.69, 1.17] | 0.55 [0.38, 0.72] | 3.22 [2.56, 3.88] |
| End-to-end reconstructions | 3 | +0.783 (3/3) | 3/3 | 3/3 | 3/3 |
| All fitted maps (cluster weighted) | 13 | Positive | Positive | Positive | Positive |

Reported effects:

- "LCB and matched ranking differ on all three end-to-end reconstructions and on nine of the ten partition redraws."
- "Every end-to-end reconstruction favors LCB in mean utility, regression rate, severe-regression rate, and 5% tail loss."
- "Across all fitted maps, the hierarchical analysis gives positive cluster-weighted improvements on all four outcomes (Table 33)."
- "The agreement between regional-mean and query-level metrics shows that the certification advantage is not produced by regional averaging alone."
- "The end-to-end row supplies the independent replication evidence; the ten _P_1 redraws establish split sensitivity without inflating the independent-replication count."

## Learned strategy profiles
**Covers:** C.6 opening — deployed action masks

- "All five default candidates occupy certified regions."
- "Their post-hoc labels describe targeted deficiencies and observed operations, and are neither discovery inputs nor router classes."
- "At eight candidates, two are pruned because they occupy no certified region."
- "Figure 10 reports routing proportions and deployed action masks; Table 5 gives the corresponding guidance."
- "The frequency-matched control above tests the contribution beyond the marginal assignment proportions."
- Heading present: "**Deployed action masks**"
