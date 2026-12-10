# _P_ 1: control + five workflows

_P_ 1: control + five workflows 30,000 0 _P_ 2: control + five workflows 25,000 5,000 bare control from _P_ 1
_P_ 3: control + five workflows 25,000 5,000 bare control from _P_ 1

Total 80,000 10,000 90,000 continuations

Table 15: **Three** **independently** **constructed** **pipelines.** Macro F1 covers five general-domain
benchmarks; F13 covers NQ, HotpotQA, and 2WikiMultiHopQA. Agreements compare with _P_ 1
on 3,000 fixed held-out probe states. Routing compares functional action labels across different
partitions; role agreement is post-hoc, and exact workflow agreement requires identical serialized
guidance and action constraints. Each performance row uses its own pipeline; role labels never
determine trace reuse. Performance summaries include all three pipelines; agreement summaries
average the independent _P_ 2 and _P_ 3 comparisons against _P_ 1.

Pipeline Macro F1 F13 Cov. Role agr. Exact wf. agr. Routing agr.

_P_ 1 (primary run) 0.508 0.528 75.7% 5/5 5/5 1.00
_P_ 2 0.515 0.537 68.7% 4/5 0/5 0.82
_P_ 3 0.510 0.529 80.3% 3/5 0/5 0.74

Mean _±_ std. 0 _._ 511 _±_ 0 _._ 004 0 _._ 531 _±_ 0 _._ 005 74 _._ 9 _±_ 5 _._ 8% 3.5/5 0/5 0.780

Low exact-specification agreement does not imply equally low functional agreement: role and routing
agreement are reported separately. Stable macro F1 supports performance repeatability, not a unique
rule set or identical per-question decisions. Each reconstructed pipeline therefore uses its own
independent certification.

Query repair, multi-hop completion, and denoising certify in all three pipelines; contradiction
resolution certifies in two, and confirmation in one. Target-side discovery differs in admission at
_R_ 2 _, R_ 4 and in workflow choice at _R_ 7 _, R_ 8 (Appendix C.8.3). Holding _P_ 1 gains fixed and redrawing
the 4,000/2,000 split ten times yields F13 = 0 _._ 527 _±_ 0 _._ 004 and routing agreement 0 _._ 92 _±_ 0 _._ 05, less
variation than reconstruction. The primary verification design uses one deployment decoding policy
and spans all 6,000 questions, five workflows plus one shared control, and four matched continuation
seeds. The complete but unmaterialized Cartesian grid would contain 6 _,_ 000 _×_ 6 _×_ 4 = 144 _,_ 000
possible question–workflow–seed combinations. The primary run does not execute this full grid.
Growing materializes one uniformly assigned workflow and its matched control per question (32,000
continuations), while certification materializes the frozen leaf candidate and its matched control
(16,000 continuations). The separate 320-question diagnostic study below is not used to fit the tree; it
materializes 7,680 continuations and consumes 3.0 GPU-hours, which are excluded from the primary
27.8 GPU-hour total. A redraw reuses a previously computed continuation only when all settings
specified above are identical. On the three-benchmark suite, every pipeline exceeds the bare protocol

29

Under review as a conference paper at ICLR 2027

by at least 8 _._ 0 F1 points. All three obtain higher five-benchmark macro F1 than CW-GRPO’s 0.497
under the shared evaluation setting. Mean macro F1 across independently constructed pipelines is
0 _._ 511 _±_ 0 _._ 004. The paired-bootstrap comparison with CW-GRPO uses the fixed _P_ 1 map and yields a
95% CI of [0 _._ 73 _,_ 2 _._ 41] F1 points (Table 16).

C ADDITIONAL EXPERIMENTAL RESULTS

C.1 STATISTICAL SIGNIFICANCE AND RUN-TO-RUN VARIABILITY

Three runs use fixed execution streams with fixed partitions, retrieval indices, evaluation questions,
and budgets. For REMEDY-RAG, the first run’s library and region map remain fixed, so these runs
measure execution variability. The RL variant also repeats optimization. Appendix B.3 separately
repeats the complete pipeline and evaluation-bank construction. For statistical comparisons, we
average each question’s score over seeds, resample paired questions 10,000 times using identical
indices for both methods, and recompute each benchmark’s F1 before taking the five-benchmark
macro-average. Table 16 reports percentile 95% confidence intervals and Holm-adjusted two-sided
_p_ -values within panel (c). CW-GRPO comparisons use matched per-question runs.

C.2 EXTENDED MOTIVATION STUDY

C.2.1 MATCHED DIAGNOSTIC AUDIT AND ANNOTATION

All diagnostic arms branch from the same _x_ 0 = ( _q, D_ 0). Single-operation comparisons change
only the forced next action under a fixed registry and measure ∆( _a_ _|_ _e_ ) = E[ _Ya −_ _Y_ ∅ _|_ _e_ ]. Here,
_Ya_ = _U_ ( _τ_ _[a]_ ) and _Y_ ∅ = _U_ ( _τ_ [∅] ) denote final trajectory utilities after forcing the next operation _a_ and
under the matched bare continuation, respectively. Workflow comparisons measure _G_ ( _w_ _|_ _e_ ) =
E[ _U_ ( _τ_ _[w]_ ) _−_ _U_ ( _τ_ [∅] ) _| e_ ]: executor, retriever, evidence, budget, and seeds are matched, while guidance
and the exposed registry change jointly.

Two annotators independently label 800 post-retrieval traces by the deficiency blocking the answer;
pre-adjudication Cohen’s _κ_ = 0 _._ 79. The two-class analysis retains agreed traces with one dominant
deficiency: _D_ hop ( _n_ = 312) resolves an intermediate relation but omits the requested relation,
whereas _D_ noise ( _n_ = 289) contains answer-bearing evidence outranked by same-pattern passages
about another entity. Other, multiple, or disputed deficiencies are excluded. These post-hoc labels are
unavailable to the deployed router and executor and are not pointwise optimal-workflow labels. The
classes favor opposite repairs on average. Acquiring a missing relation helps _D_ hop, while suppressing
retrieved distractors helps _D_ noise. Applying both still incurs cost and intervention risk where a repair
is unnecessary. Class means allow local effect reversals within either class.

C.2.2 EXECUTOR-DERIVED SIGNAL AND CAPACITY AUDIT

The executor-derived vector _u_ contains answer confidence, predictive entropy over eight sampled
answers, verbalized confidence, sufficiency self-report, and a hidden-state eigenscore. We compare
it with the evidence coordinates (SNR _,_ Cov _,_ Con), reserving Conf for closed-book parametric
confidence. All probes use the same question-level out-of-fold evaluation splits. The baseline
comparisons match the probe family for deficiency and correctness prediction. The ordering reverses
between the two targets: _u_ better predicts correctness, whereas evidence features better discriminate
the annotated deficiencies. For Qwen3-8B, gradient boosting on the same _u_ reaches deficiency
AUC 0 _._ 612, an increase of 0 _._ 011 over the baseline readout. A three-layer head additionally given
final-layer hidden states reaches 0 _._ 620, an increase of 0 _._ 019. Qwen3-32B reaches correctness AUC
0 _._ 768 but deficiency AUC 0 _._ 617. Direct self-report reaches 41 _._ 3% three-way accuracy versus a
39 _._ 0% majority baseline, with _κ_ = 0 _._ 09 against the human audit. These results concern the tested
readouts; task-directed encoder teachers are specified in Appendix A.1.

**Five-way workflow-choice readout.** For questions evaluated under all five candidates, the candidate with the largest measured paired gain supplies an empirical proxy for the theoretical optimalworkflow label. Internal signals reach 28 _._ 1% accuracy versus a 24 _._ 7% majority baseline; the evidence
coordinates reach 47 _._ 2%. Adding Conf changes deficiency discrimination only marginally: its role is
whether to intervene rather than which evidence deficiency is present. This readout uses a separate

30

Under review as a conference paper at ICLR 2027

Table 16: **Run-to-run variability and paired statistical tests.** **(a)** General-domain macro scores
are unweighted means over NQ, HotpotQA, 2WikiMultiHopQA, TriviaQA, and MuSiQue. **(b)**
Direct-transfer results compare REMEDY-RAG with IRCoT on OTT-QA and MedHop, and with the
corresponding bare protocol for cross-executor transfer. **(c)** Differences and intervals are in F1 points;
positive values favor REMEDY-RAG. Means and sample SDs use displayed run scores; differences,
CIs, and _p_ -values use seed-averaged per-question scores. Main tables report Run 1.

_(a) General-domain run variability_
Method Metric Run 1 Run 2 Run 3 Mean _±_ std.

SeaKR F1 0.4023 0.4056 0.3999 0 _._ 4026 _±_ 0 _._ 0029
EM 0.3622 0.3666 0.3584 0 _._ 3624 _±_ 0 _._ 0041

HiPRAG F1 0.4941 0.4920 0.4982 0 _._ 4948 _±_ 0 _._ 0032
EM 0.4476 0.4444 0.4506 0 _._ 4475 _±_ 0 _._ 0031

CW-GRPO F1 0.4970 0.4870 0.4989 0 _._ 4943 _±_ 0 _._ 0064
EM 0.4490 0.4358 0.4514 0 _._ 4454 _±_ 0 _._ 0084

_(b) Direct-transfer run variability (token-level F1)_
Target Control Run 1 Run 2 Run 3 Mean _±_ std.

OTT-QA IRCoT 0.2813 0.2754 0.2862 0 _._ 2810 _±_ 0 _._ 0054
**R** **EMEDY** **-RAG (transferred map)** 0.4158 0.4071 0.4115 **0** _._ **4115** _±_ **0** _._ **0044**

MedHop IRCoT 0.2422 0.2506 0.2368 0 _._ 2432 _±_ 0 _._ 0070
**R** **EMEDY** **-RAG (transferred map)** 0.3513 0.3581 0.3627 **0** _._ **3574** _±_ **0** _._ **0057**

Qwen3-32B Bare protocol 0.5122 0.5094 0.5179 0 _._ 5132 _±_ 0 _._ 0043
**R** **EMEDY** **-RAG (map from 8B)** 0.5738 0.5806 0.5712 **0** _._ **5752** _±_ **0** _._ **0049**

GPT-5.4 Bare protocol 0.5478 0.5521 0.5587 0 _._ 5529 _±_ 0 _._ 0055
**R** **EMEDY** **-RAG (map from 8B)** 0.6012 0.5944 0.6065 **0** _._ **6007** _±_ **0** _._ **0061**

_(c) Paired-bootstrap signifcance tests_
Comparison Evaluation ∆F1 95% CI Holm-adjusted _p_

REMEDY-RAG vs. SeaKR General Macro + **10** _._ **73** [9 _._ 84 _,_ 11 _._ 61] _<_ 0 _._ 001
REMEDY-RAG vs. HiPRAG General Macro + **1** _._ **51** [0 _._ 66 _,_ 2 _._ 38] _<_ 0 _._ 001
REMEDY-RAG+RL vs. HiPRAG General Macro + **3** _._ **24** [2 _._ 39 _,_ 4 _._ 08] _<_ 0 _._ 001
REMEDY-RAG vs. CW-GRPO General Macro + **1** _._ **56** [0 _._ 73 _,_ 2 _._ 41] _<_ 0 _._ 001
REMEDY-RAG+RL vs. CW-GRPO General Macro + **3** _._ **28** [2 _._ 46 _,_ 4 _._ 11] _<_ 0 _._ 001

REMEDY-RAG vs. IRCoT OTT-QA + **13** _._ **05** [10 _._ 23 _,_ 15 _._ 92] _<_ 0 _._ 001
REMEDY-RAG vs. IRCoT MedHop + **11** _._ **42** [8 _._ 32 _,_ 14 _._ 63] _<_ 0 _._ 001
REMEDY-RAG (map from 8B) vs. bare pro- Qwen3-32B + **6** _._ **20** [5 _._ 28 _,_ 7 _._ 15] _<_ 0 _._ 001
tocol

![](../images/source-p31-1.png)

REMEDY-RAG (map from 8B) vs. bare protocol

GPT-5.4 + **4** _._ **78** [3 _._ 92 _,_ 5 _._ 66] _<_ 0 _._ 001

Table 17: **Opposite class-average repair effects in the annotated diagnostic audit.** Values are
class-conditional mean paired utilities relative to the matched no-intervention control. The reported
contrast is a difference of class means, not a lower bound on the loss at every state.

Deficiency class _n_ Targeted retrieval Denoising Mean contrast

_D_ hop 312 +0 _._ 186 _−_ 0 _._ 204 0 _._ 390
_D_ noise 289 _−_ 0 _._ 147 +0 _._ 171 0 _._ 318

31

Under review as a conference paper at ICLR 2027

Table 18: **What** **executor-** **and** **evidence-derived** **signals** **make** **readable.** Values are baselinereadout, question-level out-of-fold AUCs and correspond to Figure 2.

Readout Deficiency AUC _↑_ Correctness AUC _↑_

Executor-derived _u_, Qwen3-8B 0.601 0.746
Evidence state (SNR _,_ Cov _,_ Con) 0.861 0.665
Frozen encoder on ( _q, D_ 0) 0.812 0.627
Executor-derived _u_, Qwen3-32B 0.617 0.768

320-question held-out diagnostic bank, not the 4,000-question tree-growing fold. It contains 40
question-disjoint examples from each of the eight leaves and evaluates all five candidates plus one
shared bare control at temperature 0.2 and top- _p_ = 0 _._ 95, with four matched continuation seeds.
The resulting 7,680 full continuations consume 3.0 GPU-hours and are excluded from the primary
adaptation total. Labels and probe predictions are constructed out of fold at the question level. Exact
gain ties are resolved by lower mean cost and then by the fixed candidate order.

C.2.3 NOISE AMPLIFICATION LOOP: DYNAMICS AND CONTROLS
