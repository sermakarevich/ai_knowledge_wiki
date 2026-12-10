# **Executor prompt and decoding.** Controlled runs

**Executor prompt and decoding.** Controlled runs serialize question, numbered evidence, available
registry, and history in that order. Bare instructions expose the full registry, require valid operations
and passage citations, and terminate with ANSWER or ABSTAIN. Routed runs expose only selected
operations and a <strategy> block, without demonstrations or region features. Baseline-specific
control instructions preserve the shared input and answer formats. Tree growing, frozen certification,
held-out audit, and testing all use the deployment decoding policy (temperature 0.2, top- _p_ = 0 _._ 95).
Each tree-growing comparison retains four continuations per arm and the same output-token cap as
certification, so changing the decoding policy does not increase the paired rollout budget. Paired arms

23

Under review as a conference paper at ICLR 2027

use matched seeds; within each evaluation run, methods share fixed per-question seeds. Temperature
0.7 is used only for GRPO training and never enters tree construction or workflow admission.

**GRPO** **and** **serving** **configuration.** We implement GRPO using Hugging Face TRL v0.27.2
with loss type="grpo" and scale ~~r~~ ewards="group". Token-level policy-ratio clipping
uses _ϵ_ = 0 _._ 2. KL regularization uses coefficient _β_ = 0 _._ 001 against a frozen copy of the
initial Qwen/Qwen3-8B executor. Each sampled rollout batch receives one optimizer update
(num ~~i~~ terations=1). Our GRPO uses AdamW with ( _β_ 1 _, β_ 2) = (0 _._ 9 _,_ 0 _._ 95), weight decay 0.1,
gradient clipping 1.0, learning rate 1 _×_ 10 _[−]_ [6], global batch 128, and eight rollouts per group. Global
batch 128 counts question groups. We cycle through shuffled permutations of the 17,600-question
pool. Then 200 updates present 25,600 question groups: all 17,600 unique questions once and 8,000
repeated presentations. Eight rollouts per group give 204,800 rollouts. Training uses temperature
0.7 and top- _p_ = 0 _._ 95; training rollouts never enter certification. Prompt and environment-inserted
passage tokens are masked, so only policy-generated tokens are optimized. We run 200 updates with
3% linear warm-up and cosine decay, selecting once by development balanced utility. Training uses
bfloat16, activation checkpointing, and ZeRO-3 on eight 80-GB H100 GPUs; all Qwen3 calls set
enable ~~t~~ hinking=False. Rollout throughput uses continuous batching. Latency calibration
uses batch size 1 after 50 warm-up requests on the same stack, solely to estimate _κ_ .

**Inference** **budgets** **and** **cost.** Every method allows four retrievals, six interactions, and 1,024
generated tokens; our initial probe replaces the baseline’s first retrieval and counts toward this limit.
For GPT-5.4, the single confidence token is included in the 1,024-token budget, leaving at most 1,023
continuation tokens. The question-only diagnostic is outside the six registered-operation interactions;
its request and tokens remain included in serving costs. With generated-token and retrieval counts
_N_ gen( _τ_ ) and _N_ ret( _τ_ ) and corresponding maxima,

![](../images/source-p24-1.png)

_C_ ( _τ_ ) = _[N]_ [gen][(] _[τ]_ [) +] _[ κ N]_ [ret][(] _[τ]_ [)]

_,_ _κ_ = 5 _._ (10)

_N_ gen [max] [+] _[ κ N]_ ret [ max]

ret

Retrieval takes 41 ms and decoding 8.2 ms/token, giving denominator 1 _,_ 024 + 5 _·_ 4 = 1 _,_ 044 and
roughly 2% retrieval weight. Varying _κ ∈_ [2 _._ 5 _,_ 10] changes the observed costs by less than 2% and
leaves certified actions unchanged. Development utility selects _λ_ = 0 _._ 1 from _{_ 0 _,_ 0 _._ 05 _,_ 0 _._ 1 _,_ 0 _._ 2 _,_ 0 _._ 4 _}_,
then fixes it for verification, tree construction, GRPO, and testing (Appendix C.4). _C_ measures
generation and retrieval work, not total serving cost. Workflow guidance increases input-token counts,
which are reported in Table 10; Appendix C.8.1 additionally charges both input and output tokens at
the API rates.

**Cost-accounting boundary.** Offline adaptation is accumulated at the job level as allocated GPU
count multiplied by elapsed execution time, excluding scheduler wait, failed jobs, and debugging

24

Under review as a conference paper at ICLR 2027

runs. For trained baselines it includes method-specific SFT, rollout generation, optimization, and
development checkpoint evaluation. For REMEDY-RAG, the 27.8 GPU-hour total includes state-head
fitting, bare-protocol discovery rollouts, Qwen3-8B recommendation generation and cluster-toworkflow synthesis, paired growing runs, and certification. The +RL total additionally includes
executor post-training. Shared model acquisition, corpus preparation, FAISS indexing, and final
test evaluation are excluded for every method because they are identical evaluation infrastructure
rather than adaptation. Robustness-only repetitions are reported separately and are not folded into
the primary total. The separate 6.5 GPU-hour control study and 3.0 GPU-hour diagnostic study are
auxiliary analyses; the 80.1% comparison covers adaptation of one deployable pipeline, not total
research compute. The fixed-candidate precision audit in Appendix C.5.9 adds 16,880 candidate
continuations and 4.2 GPU-hours outside that total. CPU preprocessing and tree fitting are recorded
separately and are not converted into GPU-hours. Online counts are computed from the same
evaluated questions after parsing: every generated token and retrieval call is charged, including the
initial probe, retrievals returning no passages, tokens emitted before a tool error, and the diagnostic
prefill; fallback after rejection adds no workflow-execution charge. We report input tokens separately
rather than hiding them in _C_, and do not amortize offline adaptation over an assumed deployment
volume. The recorded job-level accounting is summarized below. The shared maximum budget does
not imply equal realized lengths or batching across stages. The held-out audit uses 5,000 questions,

Table 9: **Stage-level GPU accounting.** Counts and mean generation refer to rollout continuations.
Discovery GPU-hours also include recommendation generation and workflow synthesis. The first
four rows sum to one-map adaptation; other rows are separate workloads.

Stage New traces Mean gen. tok. Active seq./GPU GPU-h

Discovery and synthesis 4,000 900 4 6.4
Paired growing 32,000 650 4 12.6
Primary certification 16,000 665 4 8.6
State-head fitting - - - 0.2

Incremental GRPO 204,800 618 32 73.2
Diagnostic study 7,680 580 8 3.0
Robustness evaluation 80,000 574 32 16.1
Context controls 16,000 450 24 6.5
Fixed-candidate audit 16,880 430 24 4.2
Four-stream held-out audit 40,000 670 32 9.0
Ten-seed router study 1,052,000 560 32 211.0

two paired arms, and four continuations per arm. The ten-seed study comprises 320,000 growing,
480,000 certification-bank, 180,000 test-bank, and 72,000 shared audit continuations. Both workloads
are auxiliary and excluded from one-map adaptation compute. The context controls reuse 8,000
bare continuations averaging 790 generated tokens and execute 8,000 candidate continuations per
controller, averaging 450 generated tokens; the 24,000-trace pooled mean is 563 tokens. In the
growing, certification, and four-stream audit jobs, the candidate-arm means are 510, 525, and 550
generated tokens, respectively; their paired bare arms average 790, 805, and 790 tokens.

The frozen pipeline requires 27.8 GPU-hours of offline adaptation; the +RL variant requires 101.0,
compared with 139.8 for CW-GRPO. These totals include construction and the applicable training
stages. The +RL total is 27.8% below CW-GRPO. Frozen and RL variants attain normalized costs
0.586 and 0.646 versus 0.855. Input counts sum the serialized context of every executor request,
including repeated evidence and history. Total tokens remain 5.7% and 1.8% below CW-GRPO for
the frozen and +RL variants, respectively. Evidence denoising reduces remaining-trajectory cost from
0.951 to 0.431, including compression (54.7%).

Charging the diagnostic overhead reported in Appendix A.1 changes the frozen and +RL cost savings
from 31.5%/24.4% to 31.3%/24.3%.

B.2 PAIRED VERIFICATION AND CERTIFICATION

Growing questions receive uniformly assigned candidates. Each question has _N_ roll = 4 continuations
under its workflow and four under ∅, with matched initial evidence _x_ 0 _,i_ = ( _qi, D_ 0 _,i_ ), executor,
retriever, decoding, seeds, and budget. Treatment adds guidance and selected operations; control

25

Under review as a conference paper at ICLR 2027

Table 10: **Adaptation and per-query generation-and-retrieval costs.** Offline GPU-hours follow the
job-level accounting boundary above. For every method, offline cost excludes shared pretraining, corpus indexing, test evaluation, and robustness-only repetitions; the latter costs appear in Appendix B.3.
Input tokens include executor prompts, history, retrieved passages, and our closed-book confidence
prefill, but are excluded from _C_ ; total tokens add generation. Compact-encoder inputs are reported
in Appendix A.1. All retrievals, including the initial probe, are counted. All runs use Qwen3-8B;
CW-GRPO uses matched settings. Bold marks the best value among the trained systems and ours.

**Method** **Offline (GPU-h)** _↓_ **Input tok.** _↓_ **Gen.** **tok.** _↓_ **Total tok.** _↓_ **Retrievals** _↓_ _C_ _↓_ **Macro F1** _↑_

Standard RAG 0.0 980 320 1,300 1.00 0.311 0.2744
SeaKR 0.0 3,580 490 4,070 2.22 0.480 0.4023

Search-R1 67.8 **5,310** 771 **6,081** 3.17 0.754 0.4328
DeepRAG-RLon 78.6 5,600 823 6,423 3.38 0.805 0.4614
HiPRAG 146.3 6,010 907 6,917 3.71 0.887 0.4941
CW-GRPO 139.8 5,860 875 6,735 3.46 0.855 0.4970

**REMEDY-RAG** **27.8** 5,754 **597** 6,351 **2.94** **0.586** 0.5083
**REMEDY-RAG+RL** 101.0 5,955 659 6,614 3.05 0.646 **0.5332**

retains bare instructions and the full registry, including retrieval and reasoning. Growing uses the
deployment decoding policy (temperature 0.2, top- _p_ = 0 _._ 95). Here, _i_ indexes question–candidate
comparisons; Acc( _τ_ ) is the token-level F1 of each final answer against its reference.

Independent certification estimates the same workflow-versus-control contrast on a disjoint fold
under the identical deployment decoding policy. After freezing the tree and provisional actions, each
question is paired only under its leaf’s proposed workflow and ∅. Question-level pairs average four
matched-seed continuations per arm with identical initial evidence and budgets. Table 11 counts
all 2,000 questions, including 324 questions paired under the provisional lightweight-confirmation
workflow in _R_ 1. Every leaf has a positive provisional assignment before certification. For a frozen
leaf _Rℓ_,

_Gℓ_ ( _w_ ) = E� _U_ ( _τ_ _[w]_ ) _−_ _U_ ( _τ_ [∅] ) _| e_ 0 _∈Rℓ_           - _,_ (11)

where continuations follow the frozen deployment policy.

- _U_ ( _τ_ _[w]_ ) _−_ _U_ ( _τ_ [∅] ) _| e_ 0 _∈Rℓ_

_Gℓ_ ( _w_ ) = E

**Leaf-level gain estimation.** For each leaf _ℓ_ and candidate _w_, _G_ [¯] _ℓ_ ( _w_ ) is computed by the inverseprobability-weighted mean over all questions in the leaf. Let _Ai_ = _wi_ denote the assigned workflow,
_pi_ ( _w_ ) = Pr( _Ai_ = _w_ ) = 1 _/|W|_, and _di_ = _G_ [�] ( _Ai_ _|_ _ei_ ) = 4 [1] �4 _r_ =1 [[] _[U]_ [(] _[τ]_ _ir_ _[ A][i]_ [)] _[ −]_ _[U]_ [(] _[τ]_ _ir_ [ ∅][)]][.] [With] _[N][ℓ]_

4 [1] �4 _r_ =1 [[] _[U]_ [(] _[τ]_ _ir_ _[ A][i]_

_ir_ _[ A][i]_ [)] _[ −]_ _[U]_ [(] _[τ]_ _ir_ [ ∅]

_pi_ ( _w_ ) = Pr( _Ai_ = _w_ ) = 1 _/|W|_, and _di_ = _G_ [�] ( _Ai_ _|_ _ei_ ) = 4 - _r_ =1 [[] _[U]_ [(] _[τ]_ _ir_ _[i]_ [)] _[ −]_ _[U]_ [(] _[τ]_ _ir_ [ ∅][)]][.] [With] _[N][ℓ]_

denoting all growing questions in leaf _ℓ_,

_G_ ¯ _ℓ_ ( _w_ ) = [1]

_Nℓ_

_i_ : _ei∈Rℓ_

**1** _{Ai_ = _w}_
_di._
_pi_ ( _w_ )
