# **Experimental setup.** We compare three admission

**Experimental setup.** We compare three admission rules on 4,000 growing and 2,000 certification
records from two datasets, and 3,000 test records from three datasets. The test records are the fixed
evaluation questions in Table 7: 1,000 each from NQ, HotpotQA, and 2WikiMultiHopQA. They
retain the main evaluation’s dataset revisions, exclusions, deterministic ID ordering, and answerindependent selection rule. For the GPT-5.4 criterion evaluation, we hold SNR, Cov, Con, and the
tree fixed and recompute only Conf. Applying the frozen thresholds therefore preserves membership
in the evidence-only regions _R_ 2 _, R_ 3 _, R_ 6 _, R_ 7 and the totals of the two confidence-split branches,
while allowing assignments to change only within ( _R_ 1 _, R_ 8) and ( _R_ 4 _, R_ 5). The resulting leaf counts
yield the reference routing proportions in Table 36; no answer or criterion outcome is used to select
or reweight test records. The eight-leaf tree and five-workflow library remain fixed during the
comparison. The auxiliary growing and certification folds use, respectively, 2,000/1,000 unused NQ
training IDs and 2,000/1,000 unused HotpotQA training IDs. A fixed answer-independent permutation
is applied after excluding every primary discovery, growing, certification, GRPO, development, and
evaluation ID and every normalized-question duplicate. These 6,000 auxiliary question IDs are
therefore disjoint from all source-map construction folds. Within the auxiliary study, all criteria share
the same question IDs, initial evidence, and frozen evidence-only features; target-executor confidence
is computed once before applying the three admission rules. Growing selects one candidate per leaf;
all three rules certify that candidate, with no candidate reselection from certification outcomes. Here
Acc uses the token-level F1 definition in Appendix B.2; the test score is the equally weighted mean
of the NQ, HotpotQA, and 2WikiMultiHopQA stratum means. Resource costs are calculated from
logged integer counts. The auxiliary analysis uses separate target-side continuations for growing,
certification, and criterion testing. Its test positions and routing states match the main evaluation,
while its outcome records and admission policies are separate. It neither updates the transferred 8B
map nor contributes to Table 35. Certification averages paired question-level gains within each leaf
over its NQ and HotpotQA questions.

**Criterion comparison.** The first alternative replaces normalized generation-and-retrieval cost with
normalized end-to-end latency,

_C_ lat( _τ_ ) = _[T]_ [e2e][(] _[τ]_ [)]

_T_ ref

_,_ _U_ lat( _τ_ ) = Acc( _τ_ ) _−_ _λ_ lat _C_ lat( _τ_ ) _,_ _λ_ lat = 0 _._ 1 _._ (17)

Regional deployment again requires a positive lower confidence bound on the paired gain in _U_ lat.
This criterion preserves the original linear accuracy–resource trade-off while expressing resource use
in seconds rather than generated-token and retrieval units.

49

Under review as a conference paper at ICLR 2027

The second alternative removes scalar utility altogether. For workflow _w_ at evidence state _e_, define
the paired improvement vector





**g** ( _w_ _| e_ ) =



E[Acc( _τ_ _[w]_ ) _−_ Acc( _τ_ [∅] ) _| e_ ]
E[( _B_ api( _τ_ [∅] ) _−_ _B_ api( _τ_ _[w]_ )) _/B_ api( _τ_ [∅] ) _| e_ ]

E[( _T_ e2e( _τ_ [∅] ) _−_ _T_ e2e( _τ_ _[w]_ )) _/T_ e2e( _τ_ [∅] ) _| e_ ]

 _._ (18)

The resource components average per-record relative reductions. Let _Lj_ ( _w_ _| e_ ) be the componentwise lower confidence bounds and prespecify _**ϵ**_ = (0 _._ 005 _,_ 0 _._ 02 _,_ 0 _._ 02). The Pareto-safe set is

_._ (19)

_W_ safe( _e_ ) =

_w_ _∈{w_ _[∗]_ ( _e_ ) _}_ : _Lj_ ( _w_ _| e_ ) _≥−ϵj_ _∀j,_ max

_Lj_ ( _w_ _| e_ ) _>_ 0
_j_

The Pareto rule admits the frozen candidate only when it belongs to the safe set; otherwise it returns
no intervention:

(20)

_π_ P( _e_ ) =

- _w_ _[∗]_ ( _e_ ) _,_ _w_ _[∗]_ ( _e_ ) _∈W_ safe( _e_ ) _,_

∅ _,_ otherwise _._

Unlike either scalar utility, this rule requires component-wise _ϵ_ -non-inferiority and at least one
certified improvement.

**Sampling and inference.** Each test stratum contains 1,000 records. Routing shares are computed
from the resulting leaf assignments rather than imposed by outcome-dependent resampling; score
gains are measured independently. The reference-map routing groups retain 47.5% evidence-gated
records in every condition; their no-intervention shares are 24.3%, 30.0%, and 34.0%, respectively.
Mean confidence is 0.41, 0.53, and 0.60.

Growing selects the candidate with the largest mean primary gain, breaking ties by workflow ID.
Certification falls back below 120 records. Within each supported leaf, 2,000 paired record-level
bootstrap resamples share indices across primary utility, latency utility, accuracy, billing, and latency
gains. Max- _t_ calibration across supported leaves and these five metrics gives simultaneous one-sided
95% lower bounds. The margins (0 _._ 005 _,_ 0 _._ 02 _,_ 0 _._ 02), _λ_ lat = 0 _._ 1, and _T_ ref = 15 _._ 33038 seconds
remain fixed. After admission, 2,000 paired within-stratum test resamples give marginal two-sided
95% percentile intervals for equally weighted alternative-minus-primary differences, conditional on
the fitted policies. All policies share resampling indices.

The certification and test supports for _R_ 1– _R_ 8 are (391 _,_ 180 _,_ 238 _,_ 279 _,_ 243 _,_ 285 _,_ 262 _,_ 122) and
(592 _,_ 228 _,_ 373 _,_ 428 _,_ 385 _,_ 473 _,_ 351 _,_ 170), respectively. The simultaneous critical value is 2.6795.

The evidence-gated test count is 228 + 373 + 473 + 351 = 1425, giving 1425 _/_ 3000 = 47 _._ 5%.

Table 38: **Comparison with routing matched to the reference proportions.** Changes are relative
to the primary rule on the same 3,000 test records. Accuracy changes and intervals use percentage
points; negative resource changes denote savings. Agreement compares eight leaf assignments.

Criterion Agreement ∆Acc. 95% CI ∆API US$/1k ∆E2E latency (ms)

Latency utility 8/8 0.00 [0 _._ 00 _,_ 0 _._ 00] 0.000 0.000
Pareto-safe 7/8 _−_ 1 _._ 27 [ _−_ 1 _._ 69 _, −_ 0 _._ 84] _−_ 0 _._ 102 _−_ 5 _._ 971

Mean count changes per test record, relative to the primary rule:

Rule ∆Input tokens ∆Output tokens ∆Requests ∆Retrievals

Latency utility 0.0000 0.0000 0.000000 0.000000
Pareto-safe _−_ 34 _._ 0390 _−_ 1 _._ 1143 0.033000 0.031667

**Results.** Latency utility retains all eight primary assignments and produces identical outcomes. The
only changed leaf is _R_ 4: the auxiliary primary-utility rule admits its frozen candidate on 428 of the
3,000 test questions, whereas Pareto-safe returns the bare protocol there. This target-side criterion
comparison does not alter the transferred 8B map, which already falls back in _R_ 4. The Pareto rule
retains 7 assignments, with an accuracy change of _−_ 1 _._ 27 percentage points (95% CI [ _−_ 1 _._ 69 _, −_ 0 _._ 84]),
an API-cost change of US$ _−_ 0 _._ 102 per 1,000 records, and a latency change of -5.971 ms per record
(Table 38).

50

Under review as a conference paper at ICLR 2027

C.8.3 INDEPENDENT TARGET-SIDE DISCOVERY COMPARISON

A separate GPT-5.4 Discover-and-Verify run reaches 0.618 F1. The transferred map reaches 0.601
versus a 0.548 bare protocol, recovering 76% of that gain without target-side rollout for map
construction. This reference is excluded from the transfer tables and does not recertify their map.
Corpus, retriever, data splits, candidate count, depth, support thresholds, and confidence level are
matched; only the base policy generating discovery and verification traces changes.

Post-hoc functional matching requires both the selected action set and the targeted deficiency to agree.
Four of five candidates and four of eight leaf labels match. Differences occur in admission at _R_ 2 _, R_ 4
and in workflow choice at _R_ 7 _, R_ 8: the 8B library separates contradiction resolution less sharply from
lightweight confirmation.

C.9 QUALITATIVE MISSING-HOP CASE

Figure 11 gives the matched missing-hop case referenced in the main text, including the initial
ranking and alternative continuations.

![](../images/source-p51-1.png)

Figure 11: **Entity-conditioned retrieval completes a missing hop.** The original query resolves the
director but favors unrelated father relations. The routed workflow retrieves for the resolved entity
and recovers direct support. Colors mark **support**, **distractors**, and **targeted retrieval** .

C.10 COMPARISON WITH RECENT SKILL-LEARNING METHODS

To assess whether evidence-conditioned workflow deployment improves performance relative to
recent skill-learning systems, we compare with SkillGen (Ma et al., 2026) and SkillRL (Xia et al.,
2026a) across the five general-domain QA benchmarks. Both baselines construct their own skills
from RAG trajectories using the shared eight-operation interface. Both baselines follow their original
skill-learning and deployment procedures within the shared eight-operation RAG interface.

All systems use Qwen3-8B, the same Wikipedia index, initial top-3 evidence, tool implementations,
context capacity, decoding settings, and limits of four retrievals, six interactions, and 1,024 generated
tokens. SkillGen-RAG and SkillRL-RAG use Qwen3-32B for offline skill construction; REMEDYRAG uses its frozen Qwen3-8B executor for Discover and Verify. Frozen methods access the same
8,000 construction questions; trained methods access the same 25,600-question pool, with each
method allocating questions across its own learning stages. Configurations and checkpoints are
selected on the shared 1,000-question development set by F1 _−_ 0 _._ 1 _C_ . Offline GPU-hours include
skill construction and all applicable training and skill-update stages.

In this comparison, REMEDY-RAG gains 3.3 macro-F1 points over SkillGen, while REMEDYRAG+RL gains 4.0 points over SkillRL. Normalized generation-and-retrieval cost is 0.686 versus
0.586 in the frozen comparison and 0.807 versus 0.646 in the trained comparison.

51

Under review as a conference paper at ICLR 2027

Table 39: **Recent skill-learning methods in the shared RAG environment.** F1 and EM are macroaveraged over fve benchmarks; _C_ follows Eq. 10. REMEDY-RAG entries reproduce Tables 1 and 10.

Method F1 _↑_ EM _↑_ _C_ _↓_ Offline GPU-h _↓_

_Frozen executor_
SkillGen-RAG 0.475 0.430 0.686 37.0
REMEDY-RAG **0.508** **0.463** **0.586** **27.8**

_Trained executor_
SkillRL-RAG 0.493 0.441 0.807 148.0
REMEDY-RAG+RL **0.533** **0.486** **0.646** **101.0**

D THEORY AND PROOFS

D.1 OPTIMAL-WORKFLOW INFORMATION BOUND FOR EXECUTOR-SIDE ROUTING

Human deficiency labels support the diagnostic comparison in Section 3.1, but their class-average
treatment contrasts need not identify the optimal workflow at each state. The following bounds
instead use state-conditional workflow utility.

Let _X_ = ( _q, D_ 0) take values in the measurable post-retrieval state space _X_, and let _S_ = _W_ _∪{_ ∅ _}_
the finite workflow set, including the no-guidance, full-registry control. Each candidate includes
guidance and an exposed action subset. Define

_µw_ ( _x_ ) = E[ _U_ ( _τ_ _[w]_ ) _| X_ = _x_ ] _._ (21)

Subtracting _µ_ ∅( _x_ ) recovers incremental utility without changing optimizers or regret. A router
observes _Z_ = _ψ_ ( _X_ ) _∈Z_, such as an executor signal or measured evidence state; any randomness
used to construct _Z_ is included in _X_ . A randomized _Z_ -measurable router _f_ ( _w_ _| Z_ ) has value

��   
_V_ ( _f_ ; _Z_ ) = E _f_ ( _w_ _| Z_ ) _µw_ ( _X_ )

_w∈S_

_,_ _V_ _[⋆]_

_Z_ [= sup]

_V_ ( _f_ ; _Z_ ) _._ (22)

_f_

**Proposition 2** (Value of a routing representation) **.** _For every representation Z_ = _ψ_ ( _X_ ) _,_

_≤_ E

max

_w∈S_ _[µ][w]_ [(] _[X]_ [)]

= _V_ _[⋆]_

_V_ _[⋆]_

max

max

_Z_ [=][ E]

max _w∈S_ [E][[] _[µ][w]_ [(] _[X]_ [)] _[ |][ Z]_ []]

_X_ _[.]_ (23)

_Choose_ _measurable,_ _deterministically_ _tie-broken_ _maximizers_ _w_ _[⋆]_
