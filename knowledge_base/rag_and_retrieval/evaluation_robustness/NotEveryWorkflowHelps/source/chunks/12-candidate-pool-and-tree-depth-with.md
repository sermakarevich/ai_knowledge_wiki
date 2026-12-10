# **Candidate** **pool** **and** **tree** **depth.** With

**Candidate** **pool** **and** **tree** **depth.** With three candidates, two default functional roles have no
counterpart: three leaves change to another strategy or ∅, costing 1.9 F1 points. Eight candidates add
0.3 F1 points, within the reported seed variation, and change one leaf; six candidates are deployed
and two occupy no certified region. The default five-candidate library covers all five recurring roles.

Under maximum-overlap matching, depth two changes two labels and merges low-coverage regions
_R_ 3 _, R_ 4 _, R_ 5 with different deployment decisions, leaves one of four regions at ∅, and loses 2.1 F1
points despite larger per-leaf samples. Depth four changes three matched labels, yields 16 leaves,
loses 0.4 F1 points, and lowers coverage: roughly 125 certification pairs per leaf leave three leaves
below the 120-pair threshold despite positive point estimates. Depth three is the largest tested partition
reliably supported by this budget.

**Accuracy–cost weight.** The cost term rewards efficiency at matched answer accuracy. For a fixed
region and workflow,

_Gλ_ ( _w_ ) = ∆F1 _−_ _λ_ ∆ _C._

When expected accuracy is equal and the workflow reduces cost, ∆F1 = 0 and ∆ _C_ _<_ 0, every _λ >_ 0
assigns positive expected utility to the cost saving. Deployment requires a positive lower bound on
the paired utility gain.

Table 22 presents the sensitivity results for the frozen Qwen3-8B setting on NQ, HotpotQA, and
2WikiMultiHopQA in Table 2. The default row repeats the F1, cost, and utility at _λ_ = 0 _._ 1; the
alternative rows report the corresponding results at other weights. The analysis uses five workflows
and eight fixed regions, with independent growing, certification, and evaluation records. Regional
assignments are reselected and independently certified as the weight changes. The reported default’s
regional certification results appear in Table 11.

In this comparison, including the cost term at _λ_ = 0 _._ 1 reduces normalized cost from 0 _._ 666 to 0 _._ 589
(11.6%), with F1 increasing from 0 _._ 523 to 0 _._ 528. Across positive weights, F1 ranges from 0 _._ 523 to
0 _._ 528 and cost from 0 _._ 575 to 0 _._ 602. The results show that including efficiency in verification favors
lower-cost deployment while preserving similar accuracy across positive weights.

35

Under review as a conference paper at ICLR 2027

Table 22: **Accuracy–cost sensitivity.** The default row reproduces the three-benchmark results in
Tables 2 and 21. Utility uses the weight in each row.

_λ_ F1 _↑_ _C_ _↓_ _U_ �F1

0 0.523 0.666 0.523
0.05 0.526 0.602 0.496
0.1 (default) **0.528** **0.589** **0.469**
0.2 0.527 0.583 0.410
0.4 0.523 0.575 0.293

C.5 ADDITIONAL WORKFLOW-STRUCTURE ANALYSIS

C.5.1 DETAILED COMPONENT AND ROUTING ABLATIONS

Table 2 uses NQ, HotpotQA, and 2WikiMultiHopQA with frozen Qwen3-8B unless stated otherwise.
All variants receive and are charged for the same probe, five candidates, and verification budget.

**Action** **access** **and** **discovery.** The bare protocol keeps probe context and the full registry but
removes the map and workflow assignment, losing 8.0 F1 and 0.099 utility. The format-only control
retains the bare protocol and eight-operation registry, adds demonstrations of the action-call schema
and response fields, and omits workflow-specific instructions, region routing, and action masks.
Format-only demonstrations recover 1.0 F1, leaving 7.0 F1 and 0.088 utility gaps. They control
interface formatting; Table 23 separates action masking from guidance. At the same candidate and
verification budgets, a one-shot library reaches 0.489 F1 and 0.420 utility, 3.9 and 4.9 points below
Discover. Only three candidates survive and cover 61.2% of questions, versus five and 75.7%.

Point-estimate and simultaneous-LCB routing differ in _R_ 1 and _R_ 4; Appendix B.2 and Tables 12
and 13 report the corresponding coverage and gains.

**Global verification and conditional deployment.** Independent global certification retains the fixed
single workflow because its global mean utility gain has a positive lower confidence bound.

The matched control separates verifying whether a workflow is useful on average from learning
the evidence conditions under which it should be deployed. A single candidate _w_ _[⋆]_ is selected by
mean paired utility on the growing fold and frozen before certification. The global and region-gated
single-workflow controls must use this same exact candidate, including its guidance, action mask,
and stopping rules. The global control compares _w_ _[⋆]_ with the bare protocol on 2,000 independent
certification questions, using four matched continuations per arm and the same executor, initial
evidence, deployment decoding, and execution budgets as regional certification. A positive one-sided
95% lower bound on the global mean gain permits deployment on every question; otherwise, the
control uses no intervention everywhere. Its certificate therefore tests one global assignment, whereas
Region-gated single tests conditional assignments of the same workflow.

The globally certified strategy scores 0.470 F1, 0.650 normalized cost, and 0.405 balanced utility.
Relative to this global baseline, the Region-gated single scores of 0.503 F1 and 0.443 utility correspond to gains of 3.3 F1 points and approximately 0.038 utility while holding workflow content fixed.
Allowing different regions to select different workflows then reaches the reported full-method scores
of 0.528 F1 and 0.469 utility, adding 2.5 F1 points and approximately 0.026 utility under regional
certification.

**Query-side realizability.** Replacing _e_ 0 with a four-dimensional frozen E5 query projection, under
the same tree depth, folds, paired data, and simultaneous test, gives 0.491 F1, 0.428 utility, and 70.8%
coverage: gaps of 3.7 F1 and 4.1 utility points. With deterministic retrieval, this comparison evaluates
the tested query representations and routing models. Stronger controls follow below.

C.5.2 GUIDANCE AND MASKING WITH FIXED DEPLOYMENT

The certified workflow contrast jointly changes guidance and the registry: GUIDANCE + MASK
versus NO GUIDANCE + NO MASK. Guidance supplies routed action advice and the workflow
description; masking exposes only selected registry entries. Their absence removes that advice or

36

Under review as a conference paper at ICLR 2027

restores the full registry, respectively. All four cells use the Full method’s frozen per-question route
and admission decision, as well as the same executor, context, decoding, and budget. The guidanceonly and mask-only variants are not re-certified. This isolates execution-time guidance and masking
conditional on the deployed policy rather than mixing component removal with a changed admission
set. Guidance adds 5 _._ 5 F1 points without masking (95% CI [4 _._ 24 _,_ 6 _._ 79]) and 4 _._ 7 with masking

Table 23: **Guidance and masking under fixed deployment.** Entries report observed macro tokenlevel F1 over NQ, HotpotQA, and 2WikiMultiHopQA. All cells use the same 75.7% intervention
coverage and the same per-question assignments.

**No Guidance** **Guidance**

No Mask 0.448 0.503
Mask 0.481 **0.528**

([3 _._ 40 _,_ 6 _._ 02]). Masking adds 3 _._ 3 without guidance ([2 _._ 00 _,_ 4 _._ 62]) and 2 _._ 5 with guidance ([1 _._ 23 _,_ 3 _._ 81]).
The combined gain is 8 _._ 0 ([6 _._ 72 _,_ 9 _._ 32]); the F1-scale interaction is _−_ 0 _._ 8 ([ _−_ 2 _._ 64 _,_ 1 _._ 04]). Intervals
use 10,000 dataset-stratified paired resamples of 3,000 questions. Neither component alone matches
the complete workflow.

C.5.3 CAPACITY-STRENGTHENED QUERY-ONLY CONTROLS

Beyond E5-4D, E5-MLP uses a three-layer nonlinear classifier on the full frozen embedding;
QUERY-TO-STATE predicts _e_ ( _q_ ) for the frozen tree _M_ ; QWEN-QUERY predicts _M_ ( _e_ ) through a

           small head on frozen Qwen3-8B question representations. All share the library, executor, downstream
top-3 evidence, budgets, decoding, and test questions. Routers receive no retrieved passages or
retrieval-derived features; no predictor is fitted on certification or test questions.

Table 24: **Query-only routing comparisons.** Results use the same primary run as Table 27. Differences are Full REMEDY-RAG minus each control, with paired 95% bootstrap intervals in brackets.

∆F1
Router F1 _↑_ _C_ _↓_ _U_ �F1 _↑_ (95% CI)

0.037
Query-only: E5-4D 0.491 0.632 0.428 [0 _._ 030 _,_ 0 _._ 045]

0.028
Query-only: full E5 + MLP 0.500 0.630 0.437 [0 _._ 020 _,_ 0 _._ 035]

0.023
Query-only: E5 _→_ _e →_ _M_ 0.505 0.618 0.443 [0 _._ 016 _,_ 0 _._ 031]

0.020
Query-only: frozen Qwen3-8B 0.508 0.612 0.447 [0 _._ 013 _,_ 0 _._ 026]

∆ _U_ [�]
(95% CI)

0.041

[0 _._ 033 _,_ 0 _._ 050]

0.032

[0 _._ 024 _,_ 0 _._ 040]

0.026

[0 _._ 018 _,_ 0 _._ 033]

0.022

[0 _._ 015 _,_ 0 _._ 030]

Full REMEDY-RAG 0.528 0.589 0.469 - 

**Results.** With the shared workflow library and verification protocol, evidence-state routing reaches
52.8 F1, compared with 50.0 for the query-only E5-MLP. The paired gain is 2.8 F1 points (95%
CI [2 _._ 02 _,_ 3 _._ 51]). Normalized cost decreases from 0.630 to 0.589, a 6.5% reduction, while balanced
utility increases from 0.4370 to 0.4695. The paired utility gain is 0.0325 (95% CI [0 _._ 0236 _,_ 0 _._ 0404]).

Greater query-only capacity improves F1 from 49.1 for E5-4D to 50.0 for E5-MLP and 50.8 for the
frozen Qwen3-8B query controller. The latter still trails evidence-state routing by 2.0 points (95%
CI [1 _._ 34 _,_ 2 _._ 62]). These comparisons support making the retrieved evidence explicit in the tested
deployment representations. They connect workflow selection to the evidence available after retrieval,
beyond what the tested query-only controllers recover from question representations.

C.5.4 JOINT ACCURACY AND COST DECOMPOSITION OF CERTIFIED ADVANTAGES

Table 25 separates accuracy and cost on the deployment-policy certification fold. Accuracy gain is
positive in every deployed region and contributes 0.1133 of the 0.1334 coverage-weighted advantage
(about 85%); none has a positive mean solely from saving cost. Held-out audit gains are reported
separately in Table 11.

37

Under review as a conference paper at ICLR 2027

Table 25: **Decomposition of certified regional advantages.** ∆acc is the paired change in token-level
F1 and _−λ_ ∆ _C_ is the contribution from trajectory cost, so their sum is the certification-fold paired
workfow advantage _G_ [�] _r_ . Shares are certifcation-fold leaf proportions.

Region Assigned strategy Share ∆acc _−λ_ ∆ _C_ _G_ - _r_

_R_ 2 Contradiction resolution 7.55% 0.113 0.026 0.139
_R_ 3 Query repair 11.40% 0.136 0.025 0.161
_R_ 5 Multi-hop completion 19.05% 0.178 0.027 0.205
_R_ 6 Evidence denoising 15.35% 0.146 0.030 0.176
_R_ 7 Contradiction resolution 12.70% 0.165 0.026 0.191
_R_ 8 Lightweight confirmation 9.30% 0.129 0.024 0.153

Coverage-weighted contribution 75.35% 0.1133 0.0201 0.1334
Certification-fold mean among intervened questions 0.1770

C.5.5 FREQUENCY-MATCHED COUNTERFACTUAL CONTROL

Held-out validation traces estimate each verified region’s operation marginals _p_ val( _o | r_ ) and tracelength distribution. At test time, a scheduler receives the same probe state and region as the full
method and samples valid operations from these distributions. It preserves regional preferences and
expected length in expectation while removing learned transition dependencies, evidence-dependent
ordering, and adaptive stopping. Executor, retriever, interface, probe, and budget are matched
across three fixed execution streams. Only accepted post-probe actions estimate these distributions.
Requested, rejected, and initial-probe actions have separate log fields; a hard assertion checks every
executed action against its workflow mask. Matching marginals improves mean F1 from 0.4477 to
