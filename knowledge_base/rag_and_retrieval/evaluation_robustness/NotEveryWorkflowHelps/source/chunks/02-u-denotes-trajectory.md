# _U_ ( _τ_ ) denotes trajectory

_U_ ( _τ_ ) denotes trajectory utility (Sec. 4.3). A workflow _w_ supplies guidance and restricts available
actions; ∅ uses default instructions with all eight actions. We analyze two annotated deficiencies:
_D_ hop lacks a required relation; in _D_ noise, an answer-bearing passage is outranked by same-pattern
passages about another entity. The vector _u_ comprises answer confidence, predictive entropy,
verbalized confidence, sufficiency self-report, and a hidden-state score. The measured evidence state
is _e_ = (SNR _,_ Cov _,_ Con _,_ Conf). Labels serve analysis only, not pointwise workflow selection.

3.1 WORKFLOW REVERSAL AND AMBIGUOUS EXECUTOR SIGNALS

**Workflow Reversal.** A fixed workflow’s gain changes sign across evidence states: _G_ ( _w_ _|_ _e_ +) _>_
0 _> G_ ( _w_ _| e−_ ) (Appendix Figure 7a). Analogously, the operation-level audit finds retrieval gains of
+0 _._ 186 on _D_ hop and _−_ 0 _._ 147 on _D_ noise; denoising reverses both signs (Figure 2a). Both repairs incur

costs outside their beneficial classes (Appendix C.2).

Deficiency AUC is 0 _._ 601 for _u_ versus 0 _._ 861 for (SNR _,_ Cov _,_ Con) (Figure 2b); correctness AUC
with the same probe and folds instead favors _u_ (0 _._ 746 versus 0 _._ 665). Larger probes, hidden-state
access, and Qwen3-32B improve prediction but leave deficiency discrimination weak (Figure 2c).
These rankings argue against uniformly weak probing: predicting correctness need not identify repair
needs, and ambiguous signals can reduce deployment utility (Appendices C.2.2 and D.1).

3.2 SIMILAR RETRIEVAL CHOICES DESPITE DIFFERENT REPAIR NEEDS

Given the discovered workflow library, the executor selects retrieval at 67 _._ 2% of decision steps, with
no detectable difference between deficiency subsets. Only retrieval adds evidence; other operations
reweight, compress, or verify it. Treating low confidence as a need for new evidence therefore favors
retrieval without distinguishing repair needs.

For this loop diagnostic, low-coverage means Cov0 _≤_ _t_ 0 ( _R_ 2– _R_ 5), while noise-dominated means
Cov0 _>_ _t_ 0, Con0 _>_ _t_ 4, and SNR0 _≤_ _t_ 6 ( _R_ 6). Recomputing states after each operation shows
that retrieval improves coverage in low-coverage states but lowers SNR and raises contradiction
in noise-dominated states (Appendix Figure 5a). Noise-dominated states have a first-opportunity
same-region re-entry rate of 68 _._ 4%, versus 31 _._ 2% for low-coverage states. In this _Noise Amplification_
_Loop_, retrieval amplifies noise while execution repeatedly returns to the same deficient region.

**Proposition 1** (Expected exit cost under a retrieval budget) **.** _Under a homogeneous two-state Markov_
_model with fixed retrieval cost χ >_ 0 _and regional re-entry probability p <_ 1 _, the expected exit cost_
_is χ/_ (1 _−_ _p_ ) _._ _It exceeds the remaining budget B_ _>_ 0 _if and only if p >_ 1 _−_ _χ/B._

With three retrievals remaining after the initial probe, _p_ _>_ 2 _/_ 3 is narrowly exceeded by the noisedominated point estimate, but not the low-coverage estimate. The finite-budget model predicts 1 _._ 47
re-entries before exit or budget exhaustion, below the observed mean of 1 _._ 9. Without diagnosing the
repair need, repeated retrieval may worsen the evidence and trap execution in a loop that exhausts the
budget without resolving the deficiency. This motivates diagnosis before further evidence operations.

3.3 TRAJECTORY SUCCESS AND WORKFLOW CREDIT

Procedural-memory systems retain guidance using episode outcomes or rewards (Zhao et al., 2024;
Wang et al., 2025b; Xia et al., 2026a), but success alone does not establish workflow contribution.
Across discovered workflow–region pairs, _Success Mismatch_ appears as a weak Spearman correlation
between success and paired gain: 0 _._ 02 (95% interval [ _−_ 0 _._ 34 _,_ 0 _._ 59]; Appendix Figure 5c). Success
correlates more strongly with regional base success (Spearman correlation 0 _._ 67; Appendix Figure 5d).
Ranking by outcome can therefore favor workflows in easier regions despite small or negative
incremental gains. A hand-designed library shows the same dissociation (Appendix C.2.4). These
results suggest that success poorly reflects incremental workflow utility in the audited settings.

4

Under review as a conference paper at ICLR 2027

4 METHOD

To turn past RAG executions into useful guidance for new questions, REMEDY-RAG learns when
a workflow improves on running without intervention. The initial retrieval may return missing,
conflicting, or already sufficient evidence. These conditions call for different responses, so a workflow
is admitted only after its benefit has been tested under the corresponding evidence conditions.

4.1 SETUP AND OVERVIEW

Given a question _q_, the executor _πθ_ first retrieves passages _D_ 0. The fixed function State represents
the question and retrieved passages as a four-dimensional evidence state:

![](../images/source-p5-1.png)

- _._ (1)

_e_ 0 = State( _q, D_ 0) =

�SNR0 _,_ Cov0 _,_ Con0 _,_ Conf 0

SNR measures retrieval relevance; Cov and Con estimate evidence coverage and contradiction; Conf
measures closed-book confidence. Scores lie in [0 _,_ 1] without reference answers.

Let _W_ denote the candidate workflow
set. Each workflow _w_ provides guidance and specifies permitted operations (e.g., retrieval, rewriting, or verification), while leaving their order to
the executor. ∅ runs the bare protocol:
default instructions, eight operations,
no workflow guidance or masking.

**Algorithm 1** REMEDY-RAG
**Require:** past traces _D_ hist; disjoint tree-growing and certification question
sets _Q_ grow and _Q_ cert; frozen executor _πθ_ ; continuations per arm _N_ roll.

_i_ indexes questions; _D_ 0 _,i_ is initial evidence; _ei_ its state; _wi_ the sampled
workflow. PAIREDGAIN computes mean paired utility difference. _T_ : policy
tree; _ℓ_ : leaf. _Gℓ_ ( _w_ ) estimates growing-fold gain, with _Gℓ_ (∅) = 0 and ties
favoring ∅. CERTIFY jointly checks frozen choices (Sec. 4.3); LCB _ℓ_ is the
simultaneous lower bound, set to 0 for skipped or insufficiently supported
leaves. ASSEMBLE stores retained leaf choices in _M_ .

![](../images/source-p5-2.png)

workflows from past executions to _i_ indexes questions; _D_ 0 _,i_ is initial evidence; _ei_ its state; _wi_ the sampled
build _W_ . Verify (Sec. 4.3) identi- workflow. PAIREDGAIN computes mean paired utility difference. _T_ : policy
fies regional gains under the corre- tree;favoring _ℓ_ : leaf. ∅. C _G_ ERTIFY _ℓ_ ( _w_ ) estimates growing-fold gain, with jointly checks frozen choices (Sec. 4.3); _Gℓ_ (∅) = 0 LCB and ties _ℓ_ is the
sponding evidence conditions through simultaneous lower bound, set to 0 for skipped or insufficiently supported
paired runs and independently cer- leaves. ASSEMBLE stores retained leaf choices in _M_ .
tifies region–workflow assignments.
Assemble (Sec. 4.4) stores assignments with certified positive gains in _M_ for deployment without executor retraining. Optional post-training optimizes the executor under the fixed map.

4.2 DISCOVER

Discover uses the same frozen Qwen3-8B checkpoint as the executor. It reads successful and failed
bare-protocol traces, reference answers, and evaluation feedback, then writes reusable operational
recommendations. Question-specific entities, answers, and retrieved facts are removed from this
advice before workflow construction.

We embed the recommendations with a frozen encoder and cluster similar recommendations. For
each cluster, it writes guidance, selects the permitted operations, and explains how they should be
used. A deterministic formatter attaches the selected operations’ definitions and interfaces. The
resulting workflow set _W_ is passed to Verify. The proposed use conditions are part of the advice;
they do not yet determine deployment. Appendix A.2 provides the prompts and format.

5

Under review as a conference paper at ICLR 2027

Figure 3: Overview of REMEDY-RAG. Discover reads historical RAG executions and extracts,
clusters, and formats general recommendations as candidate workflows. Verify compares each
candidate with no intervention for the same question and initial evidence, retaining only assignments
with reliably positive gain. Assemble stores assignments in the workflow map. For a new question, a
single initial retrieval produces the evidence state used to look up a workflow or no intervention.

4.3 VERIFY

Verify pairs each candidate with ∅ using the same frozen Qwen3-8B executor, question, initial
passages, retriever, operations, decoding, and budget. The workflow arm uses its guidance and
selected operations; the control uses the bare instructions and full registry.

**Measuring** **workflow** **gain.** We define trace utility as _U_ ( _τ_ ) = Acc( _τ_ ) _−_ _λC_ ( _τ_ ), where
Acc( _τ_ ) _, C_ ( _τ_ ) _∈_ [0 _,_ 1] denote token-level F1 and normalized generation and retrieval cost, and
_λ_ weights cost. The expected workflow gain at evidence state _e_ is

![](../images/source-p6-1.png)

- _U_ ( _τ_ _[w]_ ) _−_ _U_ ( _τ_ [∅] ) _| e_

_G_ ( _w_ _| e_ ) = E

- _._ (2)

Here, _τ_ _[w]_ and _τ_ [∅] denote matched workflow and control runs; the expectation is over questions and
stochastic continuations conditional on _e_ .

**Estimating** **gain** **from** **paired** **runs.** For each tree-growing question _i_, we sample _wi_ uniformly
from _W_ and run _N_ roll paired continuations from the same initial passages. The mean paired utility
difference estimates _G_ [�] ( _wi_ _| ei_ ) for tree construction; certification uses a disjoint question set.

**Grouping states with similar gains.** A shallow policy tree _T_ partitions questions by evidence scores
to maximize sample-weighted positive regional gain (Zhou et al., 2023):

_G_ ¯ _ℓ_ ( _w_ ) _._ (3)

_ℓ∈_ Leaves( _T_ )

_Nℓ_ max

0 _,_ max
_w∈W_

Each leaf _ℓ_ has _Nℓ_ growing questions and estimated workflow gain _G_ [¯] _ℓ_ ( _w_ ). We enforce a maximum
depth and minimum leaf size. Each leaf provisionally selects its highest-gain workflow _wℓ_ if the
mean is positive, or ∅ otherwise.

**Checking choices on unused questions.** We freeze the tree and provisional choices, then compare
each selected workflow with ∅ on certification questions routed to its leaf. Within each leaf, we
average paired continuation differences within questions before computing the certification mean

_G_ - [cert] _ℓ_ and question-level standard error _sℓ_ . We use

LCB _ℓ_ = _G_ [�][cert] _ℓ_ _−_ 2 _._ 49 _sℓ_ (4)

6

Under review as a conference paper at ICLR 2027

Table 1: **Results.** Appendix E lists the correct-answer counts. The first five benchmarks share the
Wikipedia retrieval setting; Macro Avg. is their unweighted mean. OTT-QA and MedHop change
the evidence interface and the domain. RL marks policy optimization; REMEDY-RAG is frozen and
REMEDY-RAG+RL is optimized. Best and second-best results per column are bold and underlined,
respectively. Scores use the first evaluation run; our rows use the first independently constructed
workflow map. Significance and stability analyses appear in Appendices C.1 and B.3. Macro averages
are calculated before rounding dataset scores.

for eight frozen assignments. The one-sided Sid [ˇ] ak critical value gives approximate simultaneous´
95% coverage under independent, normally approximated leaf estimates. Leaves with fewer than 120
paired questions return ∅; certification never reselects workflows. Appendices B.1 and B.2 specify
the rollout, cost, tree, and calibration settings.

4.4 ASSEMBLE
