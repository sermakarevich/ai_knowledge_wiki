# Table 26: **Frequency-matched counterfactual analysis.** All

Table 26: **Frequency-matched counterfactual analysis.** All three rows average the same three fixed
execution streams on the same test questions. Each run first macro-averages NQ, HotpotQA, and
2WikiMultiHopQA equally; the table then averages those run scores. Utility uses _λ_ = 0 _._ 1. Maintable reference results retain the primary run. The counterfactual preserves the region-conditioned
marginal operation and trace-length distributions estimated from held-out validation traces; learned
workfow structure is removed.

Method F1 _↑_ _C_ _↓_ _U_ �F1 _↑_

Bare action protocol 0.4477 0.7740 0.3703
Frequency-matched control 0.4826 0.6152 0.4211

**Full method** **0.5307** **0.5941** **0.4713**

0.4826 and utility from 0.3703 to 0.4211. The full method retains advantages of 4.8 F1 and 5.0 utility
points while reducing mean cost from 0.6152 to 0.5941 (3.43%). Higher F1 and utility, together with
lower cost, hold in all three seeds (Table 27). This supports the contribution of workflow structure
collectively.

Across these three runs, the bare-protocol cost mean is 0.7740 and its sample SD is 0.0023. Every
row uses the same 3,000 question IDs, parser, token limits, timeout, retry policy, and treatment of
failed or truncated requests. The question-level cost ledger stores generated-token count, retrieval
count, terminal status, and retry count before any run mean is formed; failed attempts are charged
through the recorded stopping point rather than dropped.

C.5.6 CONTEXT-AUGMENTED ROUTING UNDER MATCHED SUPERVISION

**Inputs and scope.** The empirical comparison evaluates the _P_ 1 state router against Context-Tree and
Context-MLP. Both controls receive _z_ = [ _h_ ( _q, D_ 0); _e_ 0], where _e_ 0 = (SNR _,_ Cov _,_ Con _,_ Conf). We
reuse the frozen 184M encoder and its original 2,000-question discovery-stage distillation. We meanpool the final hidden states over non-padding, non-special tokens in the coverage sequence and three
contradiction-pair sequences, then concatenate the four vectors. Sequence order is coverage, (1 _,_ 2),
(1 _,_ 3), (2 _,_ 3); tokenization, passage order, and truncation match the original extractor. Both controls

augment _e_ 0 with frozen-encoder representations of the same truncated inputs. Encoder-visible inputs

38

Under review as a conference paper at ICLR 2027

Table 27: **Frequency-matched counterfactual analysis by seed.** Each row macro-averages the
same 1,000 test questions per dataset across NQ, HotpotQA, and 2WikiMultiHopQA. Utility is

_U_ �F1 = F1 _−_ 0 _._ 1 _C_ . Utility and the three-seed means appear in Table 26. Utilities are calculated
before rounding the displayed F1 and cost.

Run Method F1 _↑_ _C_ _↓_ _U_ �F1 _↑_

1 Bare action protocol 0.4481 0.7740 0.3707
1 Frequency-matched control 0.4840 0.6090 0.4231
1 Full method 0.5284 0.5890 0.4695

2 Bare action protocol 0.4437 0.7718 0.3665
2 Frequency-matched control 0.4790 0.6143 0.4176
2 Full method 0.5315 0.5925 0.4722

3 Bare action protocol 0.4513 0.7763 0.3737
3 Frequency-matched control 0.4849 0.6225 0.4226
3 Full method 0.5322 0.6008 0.4721

follow the original extractor specification in Appendix A.1; reused continuations follow the controls
in Appendix B.3.

**Training.** The five workflows, frozen Qwen3-8B executor, utility, and 4,000 growing questions are
shared. Each question has four paired continuations for one uniformly assigned workflow _wi_ and the
bare, full-registry control. Their mean utility difference is the observed target � _gi_ . Context-Tree uses
_z_ with the original fitting objective and split procedure, maximum depth three, and minimum leaf
size 120. Context-MLP has one 128-unit GELU hidden layer, dropout 0.1, and five linear outputs. It
minimizes

( _fϕ,wi_ ( _zi_ ) _−_ _g_ - _i_ ) [2] _._

_L_ ( _ϕ_ ) = [1]

_n_

_n_

_i_ =1

Only the observed workflow contributes to each question’s loss. We use AdamW, learning rate 10 _[−]_ [3],
weight decay 10 _[−]_ [2], batch size 128, and a fixed initialization stream, for at most 200 epochs. Five-fold
validation within growing is stratified by dataset and assigned workflow. Training-fold statistics
standardize features, with a standard-deviation floor of 10 _[−]_ [6] ; all continuations of a question remain
together. Architecture and optimization settings are fixed before validation. The epoch minimizing
pooled out-of-fold observed-arm squared error is selected, with earlier epochs preferred in ties; we
then refit on all growing questions. No additional development, certification, or test outcomes enter
fitting. The proposed action maximizes predicted gain, with no intervention assigned zero gain; ties
favor no intervention, then a fixed workflow order.

**Independent** **admission.** Both controls are frozen before evaluation on a new 2,000-question
certification set, comprising 1,000 NQ and 1,000 HotpotQA questions. This set is shared by the
two controls and disjoint from all previously used construction, development, RL, and evaluation
sets. It provides the same certification sample budget as the original _P_ 1 protocol; _P_ 1 and its original
decisions remain unchanged. Context-Tree certifies its own provisional leaf assignments. ContextMLP certifies its frozen proposal groups _Aw_ = _{X_ : _w_ �( _X_ ) = _w}_ . Each nonempty proposal is paired
with the bare control using four matched continuations per arm, temperature 0.2, top- _p_ = 0 _._ 95, and
the original execution limits. Groups with fewer than 120 paired questions return no intervention. For
supported groups, 2,000 dataset-stratified, question-level studentized max- _t_ bootstrap resamples yield
one-sided simultaneous 95% lower bounds. Each controller uses its own group family and critical
value; only groups with positive bounds retain their proposed workflows. Certification does not refit
the controller or change its proposed workflow. Bounds concern group-average utility gains. The
MLP has at most five proposal groups; a depth-three tree has at most eight leaves.

**Empirical evaluation protocol and accounting.** After admission decisions are fixed, we evaluate
on the same NQ, HotpotQA, and 2WikiMultiHopQA questions and fixed per-question seeds as
Table 2. Missing selected-workflow or bare-control outcomes are executed; previously computed
outcomes are reused only when all settings in Appendix B.3 match exactly. Test outcomes never
enter training, controller selection, or certification. We evaluate both prespecified controls using

39

Under review as a conference paper at ICLR 2027

balanced utility _U_ [�] F1 = F1 _−_ 0 _._ 1 _C_ . Empirical paired differences are defined as Full REMEDY-RAG
minus each control. Their percentile 95% CIs require 10,000 question-level resamples within each
benchmark, with identical sampled indices for both methods, followed by equal-weight benchmark
averaging. Those intervals condition on the fixed library, fitted controllers, and evaluation seed.
For each benchmark, the evaluation additionally records intervention coverage before and after
certification. Group counts, support, and certification outcomes are recorded separately. The two
controls share 2,000 additional certification questions outside the primary 25,600-question pool. Four
matched continuations per question provide 8,000 shared bare traces and 8,000 candidate traces for
each controller. Fitting both controllers uses 0.2 GPU-hours, and their additional evaluations use
6.3 GPU-hours, for 6.5 in total. These costs are excluded from the primary totals of 27.8 and 101.0
GPU-hours. Normalized _C_ measures generation and retrieval work.

**Results.** Under matched paired-gain supervision, the compact state router reaches 52.8 F1, compared with 51.0 for Context-Tree and 51.6 for Context-MLP. The paired gains are 1.8 points (95% CI

[1 _._ 02 _,_ 2 _._ 53]) and 1.2 points ([0 _._ 47 _,_ 1 _._ 97]), respectively. Normalized cost is 0.589, versus 0.625 and
0.618, corresponding to reductions of 5.8% and 4.7%. At _λ_ = 0 _._ 1, the paired utility gains are 0.0216
(95% CI [0 _._ 0128 _,_ 0 _._ 0301]) and 0.0149 ([0 _._ 0071 _,_ 0 _._ 0227]), respectively.

Under the matched supervision budget, the compact state router outperforms both context-augmented
controls in F1 and normalized cost.

Table 28: **Context-augmented routing under matched supervision.** Differences are Full REMEDY
RAG minus each control, with paired 95% bootstrap intervals in brackets.

∆F1
Controller F1 _↑_ _C_ _↓_ _U_ �F1 _↑_ (95% CI)

0.018
Context-Tree 0.510 0.625 0.448 [0 _._ 010 _,_ 0 _._ 025]

∆ _U_ [�]
(95% CI)

0.022

[0 _._ 013 _,_ 0 _._ 030]

0.012 0.015
Context-MLP 0.516 0.618 0.454 [0 _._ 005 _,_ 0 _._ 020] [0 _._ 007 _,_ 0 _._ 023]

Full REMEDY-RAG 0.528 0.589 0.469 - 

C.5.7 HELD-OUT RELIABILITY AUDIT UNDER JOINT COVERAGE AND DOWNSIDE
CONSTRAINTS

The independent reliability audit _N_ 1 compares certification rules under joint coverage and downside
requirements. It uses 3,000 held-out benchmark questions—1,000 each from NQ, HotpotQA, and
2WikiMultiHopQA—selected from the remaining official validation pools by the answer-independent
rule in Appendix B.1. The audit preserves the naturally observed evidence-state proportions of these
questions; it does not reweight states or generate question text. Workflow and no-intervention utilities
come from the same paired execution protocol under matched decoding streams, and no final-test
utility enters question selection or policy fitting.

**Query-level regression and lower-tail metrics.** For a frozen deployment rule _a_ and evaluation
question _i_, let _Ki_ be the number of matched decoding streams available in the analysis and define

[F1] _i_ [(] _[a]_ [) =] [1]

∆ [F1]

_Ki_

_ir_ [ ∅][)]

- _,_ (13)

�F1( _τ_ _[a]_

_ir_ _[a]_ [)] _[ −]_ [F1(] _[τ]_ _ir_ [ ∅]

_[U]_ _i_ [(] _[a]_ [) =] [1]

_ir_ [ ∅][)]

∆ _[U]_

_Ki_

- _._ (14)

_Ki_

_r_ =1

_Ki_

_r_ =1

- _U_ ( _τ_ _[a]_

_ir_ _[a]_ [)] _[ −]_ _[U]_ [(] _[τ]_ _ir_ [ ∅]

We first average matched streams within a question and then give every question equal weight. A
regression is ∆ [F1] _i_ [(] _[a]_ [)] _[ <]_ [ 0][; a severe regression is][ ∆] _i_ [F1][(] _[a]_ [)] _[ ≤−]_ [0] _[.]_ [25][.] [Rates use all] _[ n]_ [ final-test questions]

as the denominator, including rejected or unsupported questions. A fallback executes ∅ in both arms
and therefore contributes exactly zero to both differences and neither indicator. With _m_ = _⌈_ 0 _._ 05 _n⌉_
and ordered utility differences ∆ _[U]_ _[≤· · · ≤]_ [∆] _[U]_ [, lower-tail loss is]

[F1] _i_ [(] _[a]_ [)] _[ <]_ [ 0][; a severe regression is][ ∆] _i_ [F1]

_[U]_ (1) _[≤· · · ≤]_ [∆] ( _[U]_

( _n_ ) [, lower-tail loss is]

_L_ 0 _._ 05( _a_ ) = _−_ [100]

_m_

40

_m_

_j_ =1

∆ _[U]_ ( _j_ ) [(] _[a]_ [)] _[.]_ (15)

Under review as a conference paper at ICLR 2027

All indicators and order statistics use unrounded question-level values. Bootstrap intervals resample
question IDs and keep all streams and paired arms for a question together; continuation streams are
never treated as independent test observations.

**Mutually exclusive splits.** Within each dataset, the precommitted ordering assigns 200 questions
to development, 400 to certification, and 400 to final testing. The resulting 600/1,200/1,200 splits are
question-disjoint after normalized-duplicate removal. Development selects thresholds and freezes
provisional candidate assignments; certification computes simultaneous bounds for those frozen
assignments; the final test is opened once for the reported coverage, utility, harmful-admission, and
tail metrics.
