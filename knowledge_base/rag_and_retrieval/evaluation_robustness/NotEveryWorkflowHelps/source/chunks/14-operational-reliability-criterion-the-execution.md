# **Operational reliability criterion.** The execution protocol

**Operational reliability criterion.** The execution protocol fixes three independent requirements
before collecting the _N_ 1 final-test outcomes: harmful admission at most 1% of admitted test questions,
5% lower-tail loss at most 10 utility points, and intervention coverage at least two thirds. The first
limits routing to regions with negative final-test mean gain, the second measures question-level
downside even inside positive-mean regions, and the third prevents a reject-most policy. The harmfuladmission cap is evaluated after routing with admitted questions as its denominator: a controller
covering 75.9% of the 1,200-item test may therefore route at most 9 of its 911 admitted questions to
harmful regions. The remaining requirements limit worst-tail loss to one tenth of the F1 scale and
require service on at least two of every three questions. Harmful-region count is reported only as a
diagnostic and is not a fourth constraint.

We compare global deployment, a development-selected mean gate, mean ranking matched to the
LCB policy’s coverage, point-estimate tree routing, a regional LCB gate for one workflow, and the
full simultaneous-LCB map. All controllers use the same candidate library and split roles. Each
paired record shares its initial evidence, executor budget, and decoding stream across the workflow
and no-intervention arms.

Table 29: **Reliability under joint coverage and downside constraints in the independent** _N_ 1 **audit.**
Utility gain is the mean improvement among admitted questions; tail loss uses all final-test questions.
Harmful admission is the fraction of admitted test questions routed to a region with negative final-test
mean gain. Query-level regression and severe regression follow Eq. 13; tail loss follows Eq. 15.
Reliability uses the three independent operational requirements in the text.

Harmful

regions

Harmful
admission Reliable

Admission rule Coverage

Utility gain

admitted Tail loss

Global workflow 100.0% 3.42 17.86 3 29.6% No
Development mean gate 80.8% 11.18 14.35 2 11.8% No
Matched mean ranking 75.9% 11.05 13.41 2 9.7% No
Policy tree, point estimate 85.5% 11.85 12.38 2 8.2% No
Single workflow + regional LCB 58.4% 9.91 3.88 0 0.0% No
Full simultaneous LCB 75.9% **14.72** **4.71** **0** **0.0%** Yes

Mean-gain and point-estimate admission improve average utility but exceed both the harmfuladmission and lower-tail budgets. At matched coverage, the full map adds 3.67 conditional utility
points over mean ranking, or about 2.8 points when averaged over all final-test questions. Its overall
gain is about 11.2 points, compared with about 8.4 for matched mean ranking. It reduces all querylevel regressions from 3.8% to 0.7%, reduces severe regressions from 1.5% to 0.1%, and lowers
tail loss from 13.41 to 4.71 points. The single-workflow LCB controls downside but misses the
coverage floor by 8.3 points. Among the evaluated controllers, only the full simultaneous-LCB map
satisfies all three prespecified coverage and downside requirements in the _N_ 1 audit. The design
deliberately separates the admission target from deployment safety: simultaneous bounds certify
regional expected utility, while held-out regression and tail metrics independently audit question-level
downside.

C.5.8 PAIRED INFORMATION FOR ADMISSION AND SAMPLE EFFICIENCY

**Data and execution.** We examined paired supervision and admission in an auxiliary evaluation
with the frozen Qwen3-8B executor. The five workflows, evidence encoder, eight-region _P_ 1 tree, E5

41

Under review as a conference paper at ICLR 2027

index, prompts, and execution limits were held fixed. We used the dataset versions and questionnormalization rules in Appendix B.1. From the remaining NQ and HotpotQA official training
splits, we selected 3,000 questions per dataset. We excluded all primary construction, development,
GRPO, DeepRAG, and Context-Tree/MLP certification IDs and their normalized-question duplicates.
The fixed answer-independent ordering ranked the eligible IDs. The first 2,000 per dataset formed
growing; the next 1,000 formed certification, giving 4,000 and 2,000 questions, respectively.

We selected separate test and audit sets from the NQ, HotpotQA, and 2WikiMultiHopQA official
validation splits. After excluding all main evaluation IDs and normalized duplicates across the
allocated sets, we ranked the remaining IDs with the same precommitted selection rule. Within each
dataset, ranks 1–1,000 formed test and 1,001–2,000 formed audit, giving two disjoint 3,000-question
sets. All assignments were fixed before execution and remained unchanged across seeds. These
auxiliary sets neither replace the main evaluation questions nor update the deployed _P_ 1 map.

Growing questions exposed one uniformly assigned workflow and bare, with four matched continuations per arm. Assignment and question ordering were seeded within each dataset. Growing,
certification, audit, and test all used temperature 0.2 and top- _p_ = 0 _._ 95. Each pair shared initial
evidence, decoding seed, and execution budget. Final answers were scored against benchmark references using the original normalization, aliases, and token-level F1 scorer. Actual generated-token and
retrieval counts gave _C_ under Eq. 10, and _U_ = F1 _−_ 0 _._ 1 _C_ . All phases therefore share the deployment
decoding distribution; the comparison tests learning from growing traces followed by independent
admission on a disjoint fold.

**Matched router learning.** The outcome and paired-gain routers received identical growing observations, four state scores, and network initialization. Both used a 4–128–6 State-MLP, including
a bare head. For averaged arm utilities _Yi,Ai_ and _Yi,_ 0, outcome regression fitted _Yi,Ai_ _−_ 0 _._ 42 and
_Yi,_ 0 _−_ 0 _._ 42. Gain regression fitted _di_ = _Yi,Ai_ _−_ _Yi,_ 0 and a zero bare-head target. The two head
losses received equal weight. Workflow scores were _fw_ ( _e_ ) _−_ _f_ 0( _e_ ) and _gw_ ( _e_ ), respectively, with
bare scored zero and preferred in ties.

Both networks used AdamW, learning rate 10 _[−]_ [3], weight decay 10 _[−]_ [2], batch size 128, dropout 0.1,
and at most 200 epochs. Training-fold statistics standardized features, with a standard-deviation
floor of 10 _[−]_ [6] . Five-fold validation, stratified by dataset and assigned workflow, selected the epoch
minimizing pooled held-out contrast MSE. Ties favored earlier epochs, followed by refitting on the
entire growing subset.

We used ten fixed training/execution seeds. Per-question continuation seeds were deterministically
derived from the question ID, master seed, and continuation index and shared across arms. Growing
and deployment records were cached separately. For each seed, the six-arm certification bank and
single-continuation six-arm test bank were materialized once and reused across router fits and growing
budgets; the four-continuation audit bank was shared across seeds. For each master seed, growing
budgets 250 _,_ 500 _,_ 750 _,_ 1000 _,_ 1500 _,_ 2000 _,_ 3000 _,_ 4000 used nested, dataset-balanced subsets of the
same ordered growing pool. The two routers shared assignments, continuations, validation folds, and
held-out banks within each seed.

**Independent** **admission** **and** **audit.** We froze each fitted router before grouping certification
questions by its proposed workflow. Groups with fewer than 120 questions returned bare. For
supported groups, 2,000 dataset-stratified, question-level studentized max- _t_ resamples provided
simultaneous one-sided 95% lower bounds over at most five non-bare proposal groups. The bootstrap
seed was 1000 _s_ + _n_ for master seed _s_ and growing budget _n_ . A nonpositive bound rejected the
proposal without selecting another workflow. Test evaluation then used one continuation per arm
and equal-weight averaging over the three datasets. Contrast MSE used the same uniformly assigned
held-out workflow for both routers, selected without reference to their predictions or test outcomes.

The independent audit bank contained four deployment continuations for all five workflows and bare,
with a fixed master stream. Within each fixed region, we estimated _G_ [�][audit] _ℓ_ ( _w_ ) as the mean paired

utility difference, setting the bare gain to zero. Audit outcomes were withheld from training, epoch
selection, candidate selection, and certification. Empirical conditional-oracle regret was

max
_w∈W∪{_ ∅ _}_

42

_R_ �audit = [100] _n_

_n_

_i_ =1

_G_ - [audit] _ℓ_ ( _i_ ) [(] _[w]_ [)] _[ −]_ _[G]_ [�] _ℓ_ [audit] ( _i_ )

_._

_ℓ_ ( _i_ ) [(][ �] _[w][i]_ [)]

Under review as a conference paper at ICLR 2027

Here _w_ - _i_ is the router’s pre-admission proposal. The same independently estimated regional gains
defined negative assignments in Appendix C.5.10.

Table 30: **Matched learning and admission diagnostics.** One utility point equals 0 _._ 01 _U_ . Learning
entries are mean _±_ SD over ten matched training/execution seeds. Bound margins are mean _±_ SD
over 120 outer question-level bootstrap repetitions of the augmented fixed-candidate certification
bank, each using 2,000 inner max- _t_ resamples. Positive-region admission uses the six regions with
positive means in the independent audit bank. Both learning controls use paired admission.

_(a) Final-policy utility gain over bare_
Growing questions Outcome router Paired-gain router

1,500 7 _._ 10 _±_ 0 _._ 62 8 _._ 92 _±_ 0 _._ 42
4,000 8 _._ 77 _±_ 0 _._ 46 9 _._ 62 _±_ 0 _._ 34

_(b) Fixed-region inference, 2,000 certification questions_
Metric Covariance ignored Covariance retained

Estimate-to-LCB margin (points) 3 _._ 98 _±_ 0 _._ 10 1 _._ 53 _±_ 0 _._ 05
Positive-region admission (%) 30.7 99.4

At 4,000 growing questions, outcome regression retained 91.2% of the paired router’s mean utility
improvement (Table 30a). The paired router’s mean gain at 1,500 questions exceeded the outcome
router’s mean at 4,000. This comparison used 62.5% fewer growing questions, while holding the
2,000-question certification budget fixed. Across all eight growing budgets, paired-gain routing has
higher mean post-admission utility (Figure 9). At 1,500 and 4,000 questions, its advantages over
outcome regression are 1.82 and 0.85 utility points, respectively.

**a**
**Final-policy utility gain**

10.0

7.5

5.0

2.5

0.0

Growing questions

![](../images/source-p43-1.png)

**b**
**Paired-minus-outcome by seed**

3

2

1

0

Growing questions

![](../images/source-p43-2.png)

Figure 9: **Sample efficiency under paired admission.** The same ten training/execution seeds and
nested growing budgets are used for both routers. (a) Final-policy utility gain over bare; markers
show seed means and error bars show sample SD across ten seeds. (b) Each dot is a matched-seed
paired-minus-outcome utility difference at the indicated budget; diamonds show the mean. Lines
connect budget summaries without smoothing. The 1,500- and 4,000-question summaries are reported
in Table 30a.

**Admission precision.** We next compared uncertainty estimates while holding the eight regions
and one candidate fixed. The candidate minimized the support-weighted root mean square of the
eight growing-fold gain estimates, with ties resolved by the fixed library order. It was selected
before certification or audit outcomes were accessed. This selected a near-boundary contrast for the
precision study. The fixed candidate is evidence denoising. This auxiliary analysis augments the
primary certification and test question IDs with that candidate under the same four matched streams.
Bare outcomes and the existing _R_ 6 candidate outcomes are reused; 6,772 certification and 10,108
test candidate continuations are additional. The fixed-candidate certification comparison therefore
contains 16,000 candidate/control continuations, but these are not the primary map-certification
ledger. The additional executions are excluded from the one-pipeline adaptation total.
