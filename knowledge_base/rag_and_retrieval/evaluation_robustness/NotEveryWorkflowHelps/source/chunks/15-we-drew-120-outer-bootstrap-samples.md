# We drew 120 outer bootstrap samples,

We drew 120 outer bootstrap samples, preserving dataset-by-region counts and keeping all continuations of a question together. Each outer sample used 2,000 inner studentized max- _t_ resamples

43

Under review as a conference paper at ICLR 2027

for simultaneous one-sided 95% lower bounds; regions with fewer than 120 distinct original questions remained unsupported. For outer repetition _r_ = 0 _, . . .,_ 119, the outer and inner seeds were
2026092100 + _r_ and 2026100100 + _r_ . The paired procedure resampled workflow and bare together. The covariance-ignored control resampled arms separately and used the sum of their marginal
variances, leaving point estimates unchanged.

Margins were averaged across supported regions within each repetition. Positive-region admission
measured the fraction of the six supported regions with positive independent-audit mean gain that
received a positive bound. Retaining covariance reduced the mean margin by 61.6% and increased
admission from 30.7% to 99.4% (Table 30b). Covariance-aware outcome inference gave the same
bounds as paired inference on the same observations.

C.5.9 CERTIFICATION BEYOND REDUCED INTERVENTION

We then compared admission rules at matched intervention counts using the same frozen regions,
candidate, and augmented fixed-candidate certification and test banks. Each of 1,000 outer pairedbootstrap repetitions resampled certification questions within dataset-by-region strata and test questions within datasets. All arm outcomes and continuation replicates remained attached to their
question. These repetitions measured resampling variability conditional on the fixed executor, library,
regions, and recorded outputs.

Independent deterministic streams were used for certification, test, and inner bootstrap resampling.
Each certification sample used 2,000 studentized max- _t_ resamples, retaining the original 120-question
support rule. The same inner draws supplied 90%, 95%, and 99% simultaneous bounds over the
supported frozen regions. Candidates were never reselected.

The mean-gain control intervened on exactly the same number of test questions as the 95% rule
within each repetition. It ranked questions by decreasing certification-fold regional mean gain. A
precommitted random ordering resolved ties. Matching used test states without test outcomes.

Table 31: **Admission at matched intervention counts.** Means over 1,000 paired-bootstrap repetitions
of the augmented fixed-candidate certification and test banks. Utility is reported relative to mean-gain
admission. Query-level regression and severe regression follow Eq. 13; tail loss follows Eq. 15; all
rates use the full test set as the denominator and include zero-valued fallback.
Rule Intervene (%) ∆ _U_ vs. mean Regress (%) Severe (%) Tail loss

Mean-gain threshold 75.31 0.00 1.58 0.72 9.04
Simultaneous LCB, 95% 75.31 +0 _._ 64 0.74 0.21 5.85

At matched intervention counts, the 95% rule improves both mean utility and query-level downside
relative to the mean-gain threshold (Table 31). It reduces all regressions by 53.2%, severe regressions
by 70.8%, and 5% tail loss by 35.3%. The rule repairs 2.16% of test answers and regresses 0.74%;
repairs change F1 _<_ 1 to F1 = 1. Both percentages use all test questions as the denominator.
Using shared outer-bootstrap indices, the LCB-minus-mean differences are +0 _._ 64 utility points (95%
CI [0 _._ 39 _,_ 0 _._ 89]), _−_ 0 _._ 84 percentage points for regression ([ _−_ 1 _._ 08 _, −_ 0 _._ 61]), _−_ 0 _._ 51 points for severe
regression ([ _−_ 0 _._ 67 _, −_ 0 _._ 35]), and _−_ 3 _._ 19 tail-loss points ([ _−_ 3 _._ 86 _, −_ 2 _._ 52]).

We assessed null calibration separately by centering the certification paired differences within each
dataset-by-region stratum. The centered bank defined an empirical null with zero stratum means. We
drew 1,000 further outer bootstrap samples from this bank using independent deterministic streams
and reapplied the LCB admission rule. No-admission rates were 89.4%, 95.3%, and 98.8% at nominal
levels of 90%, 95%, and 99%. The 95% rule admitted at least one region in 47 of 1,000 null resamples,
or 4.7% (95% Wilson interval, 3.6–6.2%). The calibration summarized rejection under the centered
empirical null, conditional on the recorded certification sample.

C.5.10 FIXED-LIBRARY DEPLOYMENT COMPONENTS

Finally, we held the five workflows, four state scores, and eight regions fixed while varying the
deployment rule. This comparison reused the auxiliary 4,000/2,000/3,000 growing, certification, and
test questions from Appendix C.5.8, with the same ten training/execution seeds. Growing exposed
one uniformly assigned candidate and bare per question. We selected global or regional candidates

44

Under review as a conference paper at ICLR 2027

using the inverse-probability-weighted growing-fold gains in Appendix B.2, then froze those choices
before certification.

Following SkillGen’s paired net-gain gate (Ma et al., 2026), we first evaluated a utility-adapted
positive-mean rule for one globally selected workflow. It admitted that workflow everywhere
when its overall certification mean was positive. Regional gating retained the same workflow only
in regions with positive certification means. After regional workflow selection, a developmentthreshold control chose a cutoff from _{_ 0 _,_ 0 _._ 002 _,_ 0 _._ 004 _,_ 0 _._ 008 _,_ 0 _._ 016 _}_ before test evaluation. A
second mean-based control ranked the frozen assignments by certification-fold regional mean gain
and retained assignments until matching the simultaneous-LCB policy’s intervention count. The final
control instead admitted assignments with positive simultaneous one-sided 95% lower bounds, using
2,000 max- _t_ resamples from a deterministic stream. Coverage matching used only frozen test-state
frequencies and certification scores; no test outcome entered ranking or count matching. Unsupported
or rejected assignments returned bare.

Each controller accessed only its frozen candidate and bare during certification. Four continuations per
arm gave 32,000 exposed growing continuations and 16,000 certification continuations per controller
and seed. The shared certification bank recorded all six actions, totaling 48,000 continuations, without
exposing unselected outcomes to a controller. Test recorded one continuation per action; the separate
audit bank recorded four. Thus, matching controller access did not equate total collection cost with
one controller’s budget. Auxiliary collection and fitting were accounted separately from the primary
27.8 and 101.0 GPU-hour totals. No target-executor data entered this Qwen3-8B comparison or
updated the main transfer map.

Table 32: **Deployment controls sharing the candidate library.** Means over the same ten training/execution seeds as the paired-learning comparison; gain is in utility points. Negative assignments
are the percentage of all test questions assigned a workflow with negative independent-audit mean
gain in its region. The denominator includes fallback questions, whose assigned gain is zero. Regression and severe regression are query-level outcomes defned in Eq. 13; tail loss follows Eq. 15.

Deployment rule Intervene (%) ∆ _U_ Negative (%)

Global net-gain gate 100.00 3.35 23.83
Same candidate + regional gate 76.17 7.15 0.00
Regional selection + dev. mean threshold 77.21 9.58 1.24
Regional selection + matched mean ranking 75.93 9.14 2.43
Regional selection + simultaneous LCB 75.93 9.92 0.00

Regional gating increased mean gain from 3.35 to 7.15 points while retaining the same workflow.
Regional selection with the development-selected mean threshold increased it to 9.58 points. At the
same 75.93% intervention coverage, simultaneous-LCB admission increases utility from 9.14 to 9.92
points and reduces negative assignments from 2.43% to zero (Table 32). The paired utility difference
is +0 _._ 78 points (95% CI [0 _._ 51 _,_ 1 _._ 05]). The two rules differ in two boundary regions: matched mean
ranking retains weakly supported assignments, whereas the simultaneous bound replaces them with
better-supported assignments at the same test-set intervention count. On the same paired records,
query-level regressions fall from 1.61% to 0.68%, severe regressions from 0.73% to 0.18%, and
5% tail loss from 8.37 to 5.15 points. The corresponding paired reductions are 0.93 percentage
points ([0 _._ 69 _,_ 1 _._ 17]), 0.55 percentage points ([0 _._ 38 _,_ 0 _._ 72]), and 3.22 tail-loss points ([2 _._ 56 _,_ 3 _._ 88]).
This _P_ 1 contribution is included in the _P_ 1 cluster of the cross-map analysis below. The fixed-library
comparison separated regional gating from candidate selection, while Appendix C.5.9 examined
admission uncertainty at matched intervention counts. These adapted controls are distinct from the
native SkillGen comparison in Table 39.

C.5.11 CROSS-MAP SPLIT-SENSITIVITY ANALYSIS

The fixed _P_ 1 map shows a clear LCB advantage over matched regional mean ranking. We test whether
that difference persists by repeating the matched-coverage comparison on thirteen fitted maps: the
three end-to-end reconstructions _P_ 1– _P_ 3 and ten redraws of the growing/certification partition. The
three reconstructions use independently built libraries and execution ledgers. The ten redraws share
the _P_ 1 workflow library and held-out paired execution ledger and therefore quantify split sensitivity

45

Under review as a conference paper at ICLR 2027

rather than independent pipeline reconstruction. Each fitted map freezes its assignments before
evaluation; matched mean ranking is constrained to the LCB policy’s intervention count.

Table 33: **Cross-map certification results with nested dependence.** Differences are LCB minus
matched mean ranking. Utility is in points; positive regression and tail reductions mean lower querylevel downside under LCB. Regression uses Eq. 13; tail loss uses Eq. 15. Bracketed values are paired
95% intervals for the fixed _P_ 1 map. Counts indicate favorable end-to-end reconstructions, and the
all-fitted row reports the signs of the hierarchical cluster-weighted estimates. The hierarchical block
bootstrap treats _P_ 1– _P_ 3 as top-level clusters, samples redraws only within the _P_ 1 cluster, and resamples
question IDs within their execution ledgers; redraws do not count as independent replications.

Scope Maps ∆ _U_ Regress. reduction Severe reduction Tail-loss reduction

Fixed _P_ 1 map 1 +0 _._ 780 [0 _._ 510 _,_ 1 _._ 050] 0 _._ 93 [0 _._ 69 _,_ 1 _._ 17] 0 _._ 55 [0 _._ 38 _,_ 0 _._ 72] 3 _._ 22 [2 _._ 56 _,_ 3 _._ 88]
End-to-end reconstructions 3 +0 _._ 783 (3/3) 3/3 3/3 3/3
All fitted maps (cluster weighted) 13 Positive Positive Positive Positive

LCB and matched ranking differ on all three end-to-end reconstructions and on nine of the ten
partition redraws. Every end-to-end reconstruction favors LCB in mean utility, regression rate,
severe-regression rate, and 5% tail loss. Across all fitted maps, the hierarchical analysis gives
positive cluster-weighted improvements on all four outcomes (Table 33). The agreement between
regional-mean and query-level metrics shows that the certification advantage is not produced by
regional averaging alone. The end-to-end row supplies the independent replication evidence; the ten
_P_ 1 redraws establish split sensitivity without inflating the independent-replication count.

C.6 LEARNED STRATEGY PROFILES

All five default candidates occupy certified regions. Their post-hoc labels describe targeted deficiencies and observed operations, and are neither discovery inputs nor router classes. At eight candidates,
two are pruned because they occupy no certified region. Figure 10 reports routing proportions and
deployed action masks; Table 5 gives the corresponding guidance. The frequency-matched control
above tests the contribution beyond the marginal assignment proportions.

**Deployed action masks**
