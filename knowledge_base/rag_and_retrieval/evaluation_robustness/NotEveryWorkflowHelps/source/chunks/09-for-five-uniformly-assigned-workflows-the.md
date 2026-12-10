# For five uniformly assigned workflows, the

For five uniformly assigned workflows, the contribution weight is 5. The denominator is the total leaf
size _Nℓ_, including questions assigned to other workflows. All tree variants sharing this objective use
these weights. Certification uses the direct mean of the four-repetition paired differences over its own
questions routed to the leaf’s frozen candidate; its denominator is that certification question count,
and no assignment weight is applied. A question is observed only for its assigned workflow and
matched control; unobserved question–workflow outcomes are handled by using only the observed
assigned-workflow contrast in the weighted sum; no counterfactual answer, reward, or continuation
is imputed. Writing _nℓw_ = [�] _i_ : _ei∈Rℓ_ **[1]** _[{][A][i]_ [=] _[w][}]_ [,] [a] [candidate] [with] _[n][ℓw]_ [=] [0] [is] [excluded] [from]

leaf-level maximization. If no supported candidate has a positive estimated gain, the leaf returns
∅. The 120-observation growing constraint applies to _Nℓ_ ; certification independently requires 120
paired questions for the frozen candidate.

**Tree fitting and simultaneous bounds.** The depth-3 tree admits splits only when every resulting
leaf contains at least 120 growing questions. Tree fitting uses the assignment-weighted objective
above and assigns each leaf its largest positive estimated-gain candidate, otherwise ∅. On the
independent certification fold, fewer than 120 question-level pairs forces fallback to ∅. For supported
leaves, the one-sided Sid [ˇ] ak critical value´ Φ _[−]_ [1] (0 _._ 95 [1] _[/]_ [8] ) _≈_ 2 _._ 49 yields approximate simultaneous
95% bounds under independent, normally approximated leaf estimates. Only positive lower bounds
permit deployment.

26

Under review as a conference paper at ICLR 2027

The growing fold selects both regions and provisional actions; certification tests those fixed choices
on independent questions. No certification outcome changes the selected tree or candidate before its
bound is evaluated.

The selected candidate in each leaf is the largest positive growing-fold estimate under the inverseprobability-weighted objective. Candidate cells use different uniformly assigned question subsets.
Figures 7 and 8 show the regional contrasts; selected estimates and standard errors appear in Table 20.

Table 11: **Independent leaf certification under deployment decoding.** The provisional strategy
in each row is the largest positive growing-fold estimate in its leaf (Figure 8). Tree growing and
certification both use temperature 0.2 and top- _p_ = 0 _._ 95; the question folds are disjoint. LCBs are
approximate one-sided simultaneous 95% bounds across eight provisional assignments, using the
normal-approximation Sid [ˇ] ak critical value 2.49; estimates and standard errors are shown to three´
decimals. Certification uses NQ and HotpotQA; subsequent held-out audits span all five generaldomain benchmarks, including three unseen during construction. The audit repetition and aggregation
protocol is specified below. Audit gains refer to the provisional strategy in the second column,
including rejected candidates. _R_ 1 and _R_ 4 return no intervention after certification. _Bounds use the_
_displayed leaf estimates and question-level standard errors._

Region Provisional strategy Pairs Point est. S.E. LCB Deployed action / audit gain of
provisional strategy

_R_ 1 Lightweight
confirmation

_R_ 2 Contradiction
resolution

324 0.010 0.015 _−_ 0 _._ 027 No intervention / +0 _._ 004

151 0.139 0.025 0 _._ 077 Contradiction resolution / 0 _._ 109

_R_ 3 Query repair 228 0.161 0.020 0 _._ 111 Query repair / 0 _._ 151
_R_ 4 Query repair 169 0.045 0.027 _−_ 0 _._ 022 No intervention / _−_ 0 _._ 079
_R_ 5 Multi-hop completion 381 0.205 0.017 0 _._ 163 Multi-hop completion / 0 _._ 176
_R_ 6 Evidence denoising 307 0.176 0.020 0 _._ 126 Evidence denoising / 0 _._ 148
_R_ 7 Contradiction 254 0.191 0.021 0 _._ 139 Contradiction resolution / 0 _._ 174
resolution

_R_ 8 Lightweight
confirmation

186 0.153 0.026 0 _._ 088 Lightweight confirmation / 0 _._ 121

**Held-out** **audit** **aggregation.** The audit-gain columns in Tables 11 and 12 use the 5,000
general-domain evaluation positions and four matched continuations per question, with four fixed
matched decoding streams. Average utility differences are computed within questions first and
then pooled over the questions selected by each router. These audit continuations are separate from the primary-run, three-benchmark transfer records in Table 36. F1, cost, and routing
columns retain their primary-run evaluation scope. The five-benchmark audit has _R_ 1– _R_ 8 supports
(658 _,_ 338 _,_ 603 _,_ 405 _,_ 859 _,_ 886 _,_ 751 _,_ 500); router Gain weights the leaf audit gains in Table 11 over

admitted audit questions.

**Reliability and post-hoc interpretation.** Tables 12 and 13 report held-out coverage and gain; oneshot and discovered libraries use the same growing/certification protocol. Routing variants disagree
on _R_ 1 and _R_ 4, together covering 24.3% of three-benchmark evaluation questions. Lightweight
confirmation in _R_ 1 has point estimate +0.010, simultaneous LCB _−_ 0 _._ 027, and held-out advantage
+0 _._ 004. Query repair in _R_ 4 has point estimate +0.045, simultaneous LCB _−_ 0 _._ 022, and held-out

advantage _−_ 0 _._ 079. Both regions have higher executor confidence, with different evidence coverage.
Their simultaneous lower bounds fall below zero, so certification returns no intervention in both
regions. Contradiction resolution in _R_ 2 targets conflicting evidence and retains a positive bound.
Fallback improves combined-subset F1 by 6 _._ 6 points and aggregate F1 by 1 _._ 6. A separate per-leaf
95% normal bound would be approximately +0.001 and admit _R_ 4. The simultaneous procedure
adjusts for all eight provisional assignments. All six retained leaves have positive audit gains, 0 _._ 010–
0 _._ 032 below certification estimates. The growing, certification, and audit estimates are all produced
at temperature 0.2, so their differences cannot be attributed to decoding temperature. The remaining
shift in _R_ 4 occurs between disjoint samples and an audit expanded from the two construction domains
to all five general-domain benchmarks; its certification estimate already has S.E. 0.027 and a negative

27

Under review as a conference paper at ICLR 2027

simultaneous LCB. Temperature 0.7 is confined to subsequent GRPO training and cannot affect the
frozen map. The one-shot library gains 3.6 F1 from certification.

Table 12: **Point-estimate** **and certified** **routing reliability.** Coverage is the fraction receiving a
strategy in the reported three-benchmark run. Gain is conditional workflow-minus-control utility
from the separate five-benchmark, four-continuation audit defined above. The final columns pool the
729 questions in _R_ 1 and _R_ 4 from the same primary-run, 3,000-question paired evaluation used in
Table 2. Each question has equal weight; these are pooled subset means.

**Router** **Cov.** _↑_ **Gain** _↑_ **F1** dis _↑_ _U_ �dis _↑_

Point estimate 100.0% 0.114 0.541 0.478
Simultaneous LCB 75.7% 0.153 0.607 0.532

The corresponding disagreement-subset costs are 0 _._ 627 for point-estimate routing and 0 _._ 750 for LCB
routing. Outside this subset, both policies reuse identical trajectories. With 1,000 questions per
benchmark, the full-set macro-average equals the pooled mean. Thus,

_C_ point _−_ _C_ LCB = [729] - _C_ point _,_ dis _−_ _C_ LCB _,_ dis

3000

- = _−_ 0 _._ 030 _._

The subset utility uses the same _λ_ = 0 _._ 1. For the same _R_ 1 _∪_ _R_ 4 questions, global multi-hop
deployment has mean F1 0 _._ 471 and cost 0 _._ 952, compared with F1 0 _._ 607 and cost 0 _._ 750 under ∅.
This subset accounts for the cost difference between global and region-gated deployment of the same
workflow.

Table 13: **Certification with strong and weak libraries.** Within each library, simultaneous-LCB
assignments are a subset of point-estimate assignments.

**Library** **Router** **F1** _↑_ _U_ �F1 _↑_ **Cov.** _↑_

Discovered Point estimate 0.512 0.456 100.0%
Discovered Simultaneous LCB 0.528 0.469 75.7%
One-shot Point estimate 0.453 0.379 79.6%
One-shot Simultaneous LCB 0.489 0.420 61.2%

For interpretation only, two annotators apply a multilabel scheme to the same 800 traces as Appendix C.2.1 (Cohen’s _κ_ = 0 _._ 71). Noise, contradiction, or low confidence characterize 73–84% of
the respective _R_ 6 _, R_ 7 _, R_ 8 traces; 82% of _R_ 1 has sufficient evidence and 68% of _R_ 5 an unresolved
hop. These labels never enter routing. _R_ 2 is both low-coverage and high-contradiction. Across the
low-coverage diagnostic subset ( _R_ 2– _R_ 5), the re-entry probability is _p_ = 0 _._ 312, giving 0.44 expected
wasted visits (Eq. 12).

B.3 PORTED REUSE CONTROLLERS AND PIPELINE REPETITION

**Rollout reuse controls.** The reported _P_ 1 pipeline executes its five exact workflows and control
on all 5,000 general-domain evaluation questions under fixed per-question seeds. Ports compare
routers over this same intervention set. Each independently constructed pipeline freezes its library
and certification decisions before evaluation. A previously computed continuation is reused only
when the question, complete serialized workflow prompt, executor, decoding configuration, budget,
and seed are identical. A change to any of these settings requires a new execution, and functional
labels never determine reuse.

**Ported controllers.** Ports share candidates, executor, retriever, top-3 evidence, registry, decoding,
budgets, and questions. _Similarity reuse_ selects the recommendation-cluster centroid nearest the
frozen E5 question embedding, without admission testing or abstention (Zhao et al., 2024; Wang
et al., 2025b; Xia et al., 2026a). _Success-ranked reuse_ retains candidates whose discovery-trajectory
success fraction exceeds the pooled base rate, then selects the highest. _Executor selection_ presents
all five descriptions, selected actions, use conditions, question, and passages; the executor chooses
or declines. In Table 2, the query-keyed ports intervene on every question, with success ranking
0.008 F1 below similarity ranking. Executor selection declines 18.6% and trails state routing by

28

Under review as a conference paper at ICLR 2027

0.032 F1. The success-ranked port operationalizes the credit mismatch in §3.3; its lower F1 agrees
with the weak success–gain rank correlation. Executor selection is the system-level counterpart of
§3.1, testing whether the executor can choose from explicit workflow descriptions after observing the
evidence.

**Independent pipeline construction.** Unlike the fixed-harness runs in Appendix C.1, three pipelines
redraw discovery trajectories, regenerate recommendations and clusters, redraw growing/certification
splits, and re-estimate gains and bounds. Corpus, retriever, pool sizes, _|W|_ = 5, _d_ max = 3,
support thresholds, one-sided 95% level, _λ_ = 0 _._ 1, and evaluation questions remain fixed. Each
pipeline evaluates its own workflow objects under the rollout reuse controls above; _P_ 1 supplies
the main results. Construction costs 27.8, 29 _._ 4, and 26 _._ 9 GPU-hours for _P_ 1 _, P_ 2 _, P_ 3. Across their
5,000-question evaluations, 80,000 new traces and 10,000 reused bare-control continuations cost
16 _._ 1 GPU-hours, bringing the robustness audit to 100 _._ 2. Table 10 separately reports one-pipeline
adaptation, excluding test evaluation and robustness-only repetitions for all methods.

Table 14: **Exact** **continuation-reuse** **ledger.** Each pipeline evaluates six arms over 5,000 fixed
questions. Reuse requires an identical question, complete serialized prompt, executor, decoding
stream, and budget. Independent reconstructions reuse only the shared bare-control arm.

Evaluation block New Reused Reuse source
