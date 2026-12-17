# jina-decision-v1: Efficient Decisions from a Token the Language Model Never Generates
Source: https://arxiv.org/pdf/2612.23866
Kind: pdf
Fetched: 2026-12-17T09:15:32.268997+00:00
Tool: pdfparse

## **jina-decision-v1: Efficient Decisions** **from a Token the Language Model Never Generates**

**Antonis Krasakis** **Emilia Garcia Casademont**
**Feng Wang** **Han Xiao**


Jina AI _by_ Elastic
33 New Montgomery Street, San Francisco, CA 94105, USA
[research@jina.ai](mailto:research@jina.ai)



**Abstract**


Software often needs a closed decision inside its
control flow, such as which team receives a ticket
or whether an agent may run a tool call. We
present jina-decision-v1, which takes a text state
and one or more closed questions and returns a
distribution over the answers each question offers. It adapts Gemma 4 26B-A4B, a mixture-ofexperts model with 25.2B parameters and 3.8B
active per token. Answer markers come from a
separate embedding table, and a 267-row head
scores them from the final prompt state, so no
answer is generated. We train three low-rank finetunes with nested parameter targets on one mixture of general and security decisions and average
them. We also assemble a security benchmark
of 14 tasks over agent guardrails, policy and refusal, and security reasoning and triage, from 30
open-licence source repositories. jina-decision-v1
scores 82.3 on this benchmark, 7.9 points above
the best external system, and 69.81 on the
public text Decision Index 0.3, the highest
among the systems we compare. The weights
[are released at https://huggingface.co/](https://huggingface.co/jinaai/jina-decision-v1)
[jinaai/jina-decision-v1 under CC BY-](https://huggingface.co/jinaai/jina-decision-v1)
NC 4.0.


**1. Introduction**


Many programs need a closed decision inside their control
flow: a support desk routes a ticket to one of the teams
it lists, an agent checks whether a tool call is safe to run,
and a triage system places a report on a severity scale. The
program supplies the candidate answers and their meaning
with each request, and acts on the probability of each answer
to route, block, defer, or request review. Decision models


_Preprint._ _December 16, 2026._



serve this interface (Liu et al., 2026; Perplexity Research,
2026; Chen et al., 2026; Microsoft, 2026): given a state and
one or more closed questions, they return a distribution over
the offered answers.


Security decisions are where this interface carries the most
risk. Agent guardrails, prompt-injection detection, and
secret-exfiltration checks run on untrusted text at every step
of an agent, and one missed decision lets a harmful action
through. The public Decision Index groups its benchmarks
into knowledge, language, retrieval, tools, and arts, with no
security area (Decision Index Contributors, 2026), so we
assemble a security benchmark from open-licence sources
with official evaluation splits and train for both.


We present jina-decision-v1, built on a causal mixture-ofexperts decoder. It tags each candidate answer with a token
from a separate marker inventory, and a small head scores
the markers from the final prompt position, so no answer
string is generated. Each question is scored in its own
sequence, and questions about the same state reuse its keyvalue cache.


We make three contributions. First, a marker parameterization for a pretrained causal decoder: offered answers are
tokens from a separate table, and a small head scores them
from the final prompt state. Second, a security benchmark
of 14 tasks over agent guardrails, policy and refusal, and
security reasoning and triage. Third, a training recipe that
averages three nested low-rank updates fitted on one mixture
of general and security decisions; it keeps both skills in one
model, where specialists trained one after another give up
one for the other.


Section 2 describes the model, Section 3 the objective and
the training recipe, and Section 4 the benchmarks and the
results.



1

**jina-decision-v1:** **A Token the Model Never Generates**











|support 𝑞|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|_𝑠_=_ 𝑊ℎ_<br>_ℎ_<br>softmax over ofered markers A<br>support<br>billing<br>|_𝑠_=_ 𝑊ℎ_<br>_ℎ_<br>softmax over ofered markers A<br>support<br>billing<br>|_𝑠_=_ 𝑊ℎ_<br>_ℎ_<br>softmax over ofered markers A<br>support<br>billing<br>|_𝑠_=_ 𝑊ℎ_<br>_ℎ_<br>softmax over ofered markers A<br>support<br>billing<br>|_𝑠_=_ 𝑊ℎ_<br>_ℎ_<br>softmax over ofered markers A<br>support<br>billing<br>|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|||_𝑠_=_ 𝑊ℎ_|_𝑠_=_ 𝑊ℎ_|_𝑠_=_ 𝑊ℎ_|
|_𝑠_=_ 𝑊ℎ_<br>_ℎ_<br>softmax over ofered markers A<br>support<br>billing<br>|_𝑠_=_ 𝑊ℎ_<br>_ℎ_<br>softmax over ofered markers A<br>support<br>billing<br>|_𝑠_=_ 𝑊ℎ_<br>_ℎ_<br>softmax over ofered markers A<br>support<br>billing<br>|_𝑠_=_ 𝑊ℎ_<br>_ℎ_<br>softmax over ofered markers A<br>support<br>billing<br>|_𝑠_=_ 𝑊ℎ_<br>_ℎ_<br>softmax over ofered markers A<br>support<br>billing<br>|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|softmax over ofered markers A|||_𝑠_=_ 𝑊ℎ_|_𝑠_=_ 𝑊ℎ_||
|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|**Gemma 4 26B-A4B** causal decoder, 30 layers, nested LoRA|
||||||||||||||||||||
|embeddings|embeddings|embeddings|embeddings|embeddings|embeddings|embeddings|||||||||||||
||||||||||||||||||||
||||||||||||||||||||


state question option 1 option 2 cue

marker token, trainable embedding text token, frozen embedding


_Figure_ _1._ Scoring a two-option choice question. Each option

is tagged with a marker token whose embedding comes from a
separate trainable table; text tokens keep their frozen embeddings.
The marker head reads the final prompt state _h_ at the cue, and
serving normalizes only over the offered markers _A_ = _{m_ 0 _, m_ 1 _}_ .
No answer token is generated.


**2. Decision Model**


**Task.** A request contains a state (text or a JSON value
rendered as text) and one or more closed questions with
caller-supplied criteria. A _choice_ question offers 1–255
named options and returns the most probable option and the
option distribution. A _binary_ question (called noul in the
API) returns the probability of yes; either side may have a
description. An _ordinal_ question (called score) offers 2–
10 ordered levels and returns their distribution and expected
zero-based level index. Probabilities are conditional on the
offered answer set and are not normalized across questions.


**Architecture.** The backbone is the instruction-tuned
Gemma 4 26B-A4B (Gemma Team, 2026), with 25.2B
parameters, 3.8B active per token, 30 layers, and hidden
size 2816. It retains causal attention and the expert routing
of the backbone. The original token embeddings remain
frozen. A separate input table contains 267 trainable marker
rows: 255 for choice options, 10 for ordinal levels, and
two for yes and no. The marker IDs follow the pretrained
vocabulary, and the marker table uses the embedding scale
of the backbone. A separate bias-free head _W_ _∈_ R [267] _[×]_ [2816]

maps the final prompt state _h_ to one logit per marker. The
marker embedding and head add about 1.50M parameters.


**Prompt** **and** **readout.** The user turn contains the state,
one question, the tagged options, and the cue “The marker:”
(Figure 1; Appendix D). We apply the chat template of
the backbone with thinking disabled and read _h_ at the final prompt token. Choice and ordinal marker IDs identify
prompt slots and carry no fixed meaning. Questions about
the same state do not attend to each other. We leave the
causal attention of the backbone unchanged, so the identical
token prefix is an ordinary key-value cache: a later question reuses the cached state and prefills only the tokens that
follow it.



**Inference.** One forward pass over the prompt produces the
marker logits _s_ = _Wh_ and does not sample a continuation.
Let _M_ be the marker inventory and _A_ _⊆M_ the markers
this question offers. At temperature _T_ _>_ 0, the returned
distribution is over those markers only,


exp( _si/T_ )
_qi_ ( _T_ ) = ∑ _i ∈A._ (1)

_j∈A_ [exp(] _[s][j][/T]_ [)] _[,]_


The answer is this distribution, and no token is generated.


**3. Training**


**3.1. Objective**


Each row supplies a target distribution _r_, either a one-hot
label or a soft target, with zero mass on unoffered markers.
For training, _T_ = 1 and _p_ = softmax( _s_ ) is normalized over
all of _M_ . The negative log likelihood decomposes as



where _ki_ is the zero-based level index. When _r_ places all
of its mass on one level, this is the tokenized Brier score
of ConfTuner (Li et al., 2025). The distance favors nearby
levels. The likelihood remains active for every question
type. Training uses no token-level language-modeling loss
or ranking-based post-training.


**3.2. Nested LoRA updates**


Adapting a sparse mixture-of-experts (MoE) backbone with
LoRA (Hu et al., 2022) poses a capacity trade-off: adapting
attention projections alone exposes 13.0M trainable parameters on Gemma 4 26B-A4B, whereas adapting the routed experts exposes 496M. Each adaptation stage therefore trains
three arms from a shared initialization _θ_ 0 on the same data
and loss, using nested LoRA target sets:


  - _Attention_ (13.0M LoRA parameters): query, key, value,
and output projections.




_−_



∑︂


_i∈M_



_ri_ log _pi_ = _−_ log _p_ ( _A_ ) _−_



∑︂


_i∈A_



_ri_ log _qi_ (1) _._ (2)



Here _p_ ( _A_ ) = [∑︁] _i∈A_ _[p][i]_ [.] [The] [first] [term] [penalizes] [assign-]

ing probability mass to any unoffered marker. The second
matches the target within the offered set, as used at inference.



We add an auxiliary loss on _q_ = _q_ (1), weighted by _λ_ = 0 _._ 85.
For choice and binary rows it is the multiclass Brier score
(Brier, 1950), [∑︁] _i∈A_ [(] _[q][i][ −]_ _[r][i]_ [)][2][, which JevTuner applies to]

closed-set decisions (Li, 2026). For ordinal rows it is the
expected squared distance between a level drawn from _q_
and a level drawn from _r_,



∑︂


_i,j∈A_



_ki_
_qirj_ ( _zi −_ _zj_ ) [2] _,_ _zi_ = (3)
_|A| −_ 1 _[,]_



2

**jina-decision-v1:** **A Token the Model Never Generates**




  - _MLP_ (20.1M): attention projections plus the dense
MLP gate, up, and down projections.


  - _Experts_ (496M): attention and dense MLP projections
plus the gate-up and down projections of the routed
experts.


All three arms train the 1.50M marker parameters in full
and use rank _r_ = 16, _α_ = 32, and a LoRA+ learning-rate
ratio of 16 (Hayou et al., 2024).


Let ∆ _A,_ ∆ _M_ _,_ ∆ _E_ denote the weight deltas ( _task_ _vectors_ ;
Ilharco et al., 2023) obtained after folding the adapter of
each arm into _θ_ 0. We average the three checkpoints in
float32 and store the result in bfloat16:


_θ_ ¯ = _θ_ 0 + [1] 3 [(∆] _[A]_ [ + ∆] _[M]_ [+ ∆] _[E]_ [)] _[.]_ (4)


Because the adapted subsets are nested, Equation 4 combines model-soup averaging (Wortsman et al., 2022) with
group-scaled task arithmetic (Ilharco et al., 2023): marker
and attention parameters take the unweighted mean of three
runs, dense MLP parameters keep [2] 3 [of the mean of two runs,]

and routed expert parameters keep [1] 3 [of a single run.] [Be-]

cause routing layers remain frozen and only the Experts arm
adapts routed expert weights, averaging preserves a shared
routing basis and never combines conflicting expert updates.
This implicit shrinkage damps drift in the 496M-parameter
expert matrices while reducing run-to-run variance on the
shared projections. Section 4 compares the individual arms
against their merge.


**3.3. Stages and data**


**Marker alignment.** The backbone stays frozen. We initialize each input marker from the mean pretrained embedding, and the marker head from the mean pretrained output
row plus Gaussian noise scaled by the per-coordinate standard deviation. One run trains only these new parameters.
The three nested arms start from this checkpoint.


**General** **adaptation.** Three nested arms start from the
aligned checkpoint and train on the same general mixture,
which covers language, reasoning, retrieval, tool use, safety,
and calibration, among other tasks. Their equal-weight
average is the general merge.


**Domain adaptation.** Training one specialty after another
moves the shared weights toward the latest mixture and
gives up skill on the earlier ones. Section 4 compares a chain
of such specialties with the joint stage. The joint stage keeps
one mixture for every arm: general decision data, filled in
with additional security decisions, together with rehearsal
of the earlier skills. The joint stage starts from the generalplus-arts checkpoint, a 3:1 average of a continued general
merge and a separate arts adaptation (Appendix A), whereas



the sequential chain branches from an earlier attention-only
arts merge. Appendix A records the mixture shares and that
adaptation.


**Failure-mode data.** Public scores and a manual review
identified three recurring errors: confusion between similar
labels, action without adequate evidence, and misleading
evidence. A category was kept only when that review found
a real model error and pplx-decider-v1.3 led our earlier
model by more than five points on the corresponding public
benchmark (Perplexity Research, 2026). The added rows are
new examples of the selected error, and no evaluation item is
copied into training. They come from a source training split,
from the same program that builds the evaluation items, run
on new inputs, or from model-generated candidates that
must parse and be unique. For example, home-appliance
states use that program with new household and device
identifiers. Before a row enters the mixture, its state is
decoded, normalized, and hashed, and any state that matches
an evaluation item is removed. The written subsets are
checked again the same way (Appendix B).


**Marker augmentation.** On 60% of training rows, choice
options may be permuted (keeping the last option fixed) and
tagged with a sampled set of markers in inventory order.
Ordinal rows can use evenly spaced marker IDs without
changing level order; binary rows can swap the yes and no
blocks without changing their meaning. The remaining rows
use the inference layout. Fixing the last choice preserves
references such as “none of the above.”


**4. Evaluation**


**4.1. Protocol**


**Public Decision Index 0.3.** We use the text suite and its
_balanced skill_ metric (Decision Index Contributors, 2026);
the Full leaderboard score additionally includes private tests
and is not used here. The index combines 37 headline
benchmarks in five areas. Its scorer accounts for unanswered
and unsupported requests, corrects for chance or normalizes
against the reference loss of each benchmark, and weights
the area scores on a 0–100 scale (Appendix C). Choice uses
the predicted label; binary decisions use a 0 _._ 5 threshold
where the benchmark requires a hard label. The archived
runs use matching suite manifests and each completed all
140,620 scored rows. Each system renders the requests with
its own inference adapter.


**Security benchmark.** We organize the tasks and scoring
into a security benchmark covering agent guardrails, policy
and refusal, and security reasoning and triage. Version 1
uses only open-licence sources with official evaluation splits:
96 dataset–question-type entries from 30 source reposito


3

**jina-decision-v1:** **A Token the Model Never Generates**



_Table_ _1._ Results of jina-decision-v1, its training stages, and ex
ternal models. DI is the public text Decision Index 0.3. SI is the
14-task score on the security benchmark we assemble. Higher is
better in both columns. Bold marks the best value per column;
underline marks the best external system. The shaded row is
jina-decision-v1. A dash means that model was not scored on that
benchmark.


**System** **DI** **SI**


**Ours (calibrated)**
General merge 62.58     General-plus-arts 66.00 74.0
Sequential (best DI) 67.52      Sequential (best security) 67.00 82.0


**Open models**
pplx-decider-v1.3 (27B) 69.70 74.4
Clef (27B) 60.80 70.2
Strands Decider v2 (26B-A4B) 69.00 72.4


**Proprietary models**
Jev 1.14 60.69 70.1
Microsoft-Decision-1.1 60.79 70.6
Gemini Decision 1 [a] 58.54 72.3
GPT-6 Luna [a] 47.33 67.6


aSecurity Index scored on answered rows only: Gemini declined
0.2% of rows and GPT-6 Luna 0.4%; declined rows are excluded
from the score.


ries, grouped into 69 dataset families and 14 tasks, with
56,670 rows that may share states. We report the reliable
view of this version, evaluated with the calibrated serving
temperatures. SI in Table 1 is the equal-weight mean of
the 14 tasks. Entries are averaged within dataset families,
families within tasks, and tasks with equal weight. In the
side-accuracy view, which gives SI, hard-label binary entries
use side accuracy at 0 _._ 5; other entries use a type-specific
chance-corrected competence (Appendix C). The competence view reports competence for every entry.


**Temperature fitting.** For our calibrated runs, we fit one
scalar temperature per question type on a separate dataset
disjoint from every benchmark, and apply that same fit to
every benchmark. The external runs use their own scoring
implementations without this additional fit. The reported
security scores use this fit; they are not a held-out estimate
of probability calibration.


**4.2. Results**


**Training stages.** Table 1 lists the models along one training lineage and its two branches. The general merge scores
62.58, with arts its weakest area at 0.46; the arts adaptation
lifts the index to 66.00 and that area to 0.58. From that
shared start, the sequential chain trains one specialty after
another; its best security model reaches SI 82.0 at a DI of
67.00, 0.52 below the best DI model of the chain. The joint



_Table 2._ Start checkpoint, single LoRA arms, and merges (1:1:1

unless noted) at _T_ = 1. DI subset: mean skill over 41 datasets
(6,486 rows); Security: mean competence over 18 public lanes
(both chance-corrected). Best single arm is italicized; overall best
is bold. Stratified paired bootstrap ( _p <_ 0 _._ 05): _[†]_ above best single
arm; _[‡]_ below 1:1:1 merge.


**Stage** **Metric** **Start** **Attn** **MLP** **Exp.** **Merge**


General DI subset 20.3 _29.0_ 28.5 27.7 **30.6** _[†]_

2-way merge (MLP + Exp.) 30.3
Unshrunk task arithmetic 28.0 _[‡]_


Security 18-lane comp. 51.1 59.9 59.5 _60.0_ **61.0** _[†]_

Sequential DI subset 32.7 33.6 34.2 _34.6_ **35.0**
Joint DI subset 34.2 35.9 35.6 _36.7_ **37.1**


run trains on one mixture for 5,000 steps from the same start
and leads both columns: 69.81 on the index and 82.3 on SI,
0.3 above the security specialist.


**Nested LoRA ablation.** Table 2 compares single LoRA
arms against their 1:1:1 linear merge at _T_ = 1 on a 6,486row Decision Index subset and 18 public security lanes. The
best single arm shifts by stage: Attention leads the long
General stage (29.0 vs. 27.7 for Experts), whereas Experts
leads the shorter domain stages. The linear merge beats
every single arm across all four stages (+0.4 to +1.6) and
also outperforms a 3-arm output probability ensemble on
every Decision Index stage (28.7, 34.3, and 36.3).


Two General-stage controls isolate the mechanism. Replacing the linear merge with unshrunk task arithmetic over
the same three checkpoints, which keeps the [1] 3 [attention]

mean but leaves MLP and expert deltas unscaled, drops
skill by 2.6 points (30.6 to 28.0). A 2-way merge of only
the two weaker arms (MLP and Experts) already reaches
30.3, showing that shrinking the 496M-parameter expert
update drives most of the gain. Per-dataset scores reflect
this plasticity–stability trade-off: Experts gains sharply on
hard new tasks (CLadder 52.0 vs. 0.0 for Attention) while
forgetting pretrained reasoning (GPQA 4.0 vs. 23.6; CRUXEval 0.0 vs. 19.7). Unshrunk task arithmetic inherits that
forgetting (GPQA 0.4, CRUXEval 0.0), whereas the linear
merge retains pretrained reasoning (GPQA 20.9, CRUXEval
17.7) with partial CLadder gains (22.7). The merge also cuts
worst-case single-dataset regressions from _−_ 16 _._ 0/ _−_ 22 _._ 7 to

_−_ 5 _._ 3 in General (and _−_ 6 _._ 7/ _−_ 10 _._ 7 to _−_ 4 _._ 7 in Sequential).


**Combining domain adaptations.** Section 3.2 averages
nested LoRA adapters trained on the _same_ mixture. Across
_different_ mixtures, weight averaging does not replace cotraining, as the model-merging literature reports for LoRA
specialists (Yadav et al., 2023; Stoica et al., 2024; Arnob
et al., 2025) (Figure 2). Along the sequential chain (seq
1 to seq 3), broad capabilities hold up with 25% general
rehearsal, but later security stages erode earlier specialist tar


4

**jina-decision-v1:** **A Token the Model Never Generates**



82


80


78


76


74








|Col1|Col2|Col3|2.5|k|Col6|Col7|
|---|---|---|---|---|---|---|
||_seque_|_ntial chain_|||**joint,**|** 5k**|
|text+se|~~lin~~<br>c|~~ar 50/50~~||_joint co-tr_|_ aining_||
||<br>||linear|40/40/20|||
|~~_post-_~~<br>_(dash_|~~_hoc merges_~~<br>_ed: parents)_||||||
||st|art|||||



65 66 67 68 69 70

Decision Index 0.3


_Figure_ _2._ Combining domain adaptations. Sequential chain:
failure-mode (seq 1), security (seq 2), and security-gap (seq
3) stages. Dashed lines link linear merges to their parents; joint
co-training (red) fits one mixture from start.


gets such as When2Call ( _−_ 8 _._ 2 points) and GSM8K ( _−_ 3 _._ 5
points), trading 0.52 DI points for security. Post-hoc linear merging (linear 50/50 and linear 40/40/20)
stays inside the convex hull of its parents, diluting narrow
skills such as music chord recognition and home-appliance
routing while trailing seq 2 on both axes. Unscaled additive task arithmetic to graft arts onto seq 2 shows the
same trade-off, recovering chord accuracy at the expense of
reasoning benchmarks (GSM8K, CRUXEval, and GPQA).


Single-stage joint co-training from start avoids both failure modes, reaching 69.81 DI and 82.3 SI at 5k steps with
negligible drift across the 30 non-targeted benchmarks. The
stronger three-arm start checkpoint and newly cleaned
math and code data contribute +0 _._ 46 DI of this margin.
A data-matched control isolates co-training: a text-plussecurity co-train (text+sec) nearly matches a securityonly run on SI and gains +2 _._ 15 DI over their shared base,
where the security-only run loses 2.00. We therefore use
weight averaging to reduce variance across same-mixture
LoRA scopes and fold new domains into one joint mixture.


**External** **comparison.** The remaining rows are three
open-weight models, pplx-decider-v1.3 (Perplexity Research, 2026), Clef (Chen et al., 2026), and Strands Decider
v2 (Strands Agents, 2026), and four proprietary models, Jev
1.14 (TypeSafe, 2026), Microsoft-Decision-1.1 (Microsoft,
2026), Gemini Decision 1 (Google, 2026), and GPT-6 Luna
(OpenAI, 2026). Tables 3 and 6 break out the completed
runs. Each external system uses its own data and inference
settings, so this is not a controlled comparison of the marker
head. Read together, the two tables show a split among
external systems: pplx-decider-v1.3 and Strands Decider v2
compete with us on the public index but lose on security,
while every proprietary system trails on both.



**Decision Index breakdown.** Table 3 gives the public index, the raw index, the breadth skill, and the five area skills.
The bf16 row is jina-decision-v1 after the global temperature fit, and its index of 69.81 is the DI in Table 1. The
NVFP4 and MXFP8 rows are post-training quantizations
of the same model, evaluated with the same kit and manifests; both are statistically indistinguishable from bf16, at

_−_ 0 _._ 21 and _−_ 0 _._ 01 balanced index points. jina-decision-v1
is strongest on tools (0.860) and weakest on knowledge
(0.550). Against pplx-decider-v1.3, the closest system on
the index, the difference lies in the coverage profile: we win
retrieval, tools, and arts, and lose knowledge and language,
with breadth nearly even (69.04 against 69.12). Against
Strands Decider v2 it is higher on language, retrieval, tools,
and arts, and lower on knowledge.


**Security** **benchmark** **breakdown.** Tables 6 and 4 report overall and capability scores in the side-accuracy and
competence views. Tables 7 and 5 report the six AIDR
core families: direct prompt injection, indirect prompt
injection, tool-call guardrails, command-execution safety,
secret-exfiltration resistance, and malicious agent-skill detection. The bf16 task column is the 14-task score used
as SI in Table 1; the quantized variants land within 0.1 of
it, and within 0.2 in the competence view. The bf16 row
is jina-decision-v1 after the global temperature fit; NVFP4
and MXFP8 are the same post-training quantizations, evaluated at the same calibrated temperatures. Security reasoning
is the lowest capability in side accuracy, at 68.3, and nearly
the lowest in competence, at 61.1; the margin over every external system is widest there: the nearest competitor, Strands
Decider v2, trails by 9.4 side-accuracy points, and the gap
opens to roughly 27–30 competence points across all three
open models. The other wide margins are secret-exfiltration
resistance (96.2 against at best 77.6) and malicious agentskill detection (94.2 against at best 78.3), where three systems fall below chance in competence. Guardrails averages
every agentic-guardrail task; AIDR core, at 94.2, averages
only the six families in Tables 7 and 5. We trail on two
families: pplx-decider-v1.3 is higher on indirect prompt
injection (94.8 against 91.6) and Clef and Strands Decider
v2 on tool-call guardrails (91.5 and 88.1 against 87.4).


**5. Related Work**


Decision 1.0 studies encoders and causal decoders for callerdefined decisions (Liu et al., 2026). pplx-decider-v1.3 and
groundhog-1 use modified attention for multi-question requests (Perplexity Research, 2026; Base Labs, 2026). Clef
and Strands Decider also score caller-defined options from
a prompt (Chen et al., 2026; Strands Agents, 2026). Our
design pairs separate marker input and output parameters
with one causal sequence per question.



5

**jina-decision-v1:** **A Token the Model Never Generates**


_Table 3._ Public Decision Index 0.3 by area. DI is the balanced-skill index. Raw and breadth are the raw index and breadth skill of the kit.
Area columns are skills on [0 _,_ 1]: knowledge and reasoning, language understanding, retrieval and classification, tools and automation,
and arts and human taste. Our rows are jina-decision-v1 after the global temperature fit. Bold marks the best value per column; underline
marks the best external system. The shaded row is jina-decision-v1.


**System** **DI** **Raw** **Breadth** **Know.** **Lang.** **Retr.** **Tools** **Arts**


**jina-decision-v1**
bf16 **69.81** **76.97** 69.04 0.550 0.717 **0.764** 0.860 **0.606**
NVFP4 69.60 76.82 68.81 0.546 0.715 0.761 0.860 0.603
MXFP8 69.80 **76.97** 69.03 0.551 0.716 0.763 **0.862** 0.603


**Open models**
pplx-decider-v1.3 69.70 76.86 **69.12** **0.606** **0.726** 0.706 0.859 0.545
Strands Decider v2 69.00 76.66 68.53 0.602 0.699 0.704 0.847 0.579
Clef 60.80 70.27 60.15 0.526 0.613 0.591 0.802 0.487


**Proprietary models**
Jev 1.14 60.69 69.99 60.04 0.569 0.611 0.636 0.742 0.392
Microsoft-Decision-1.1 60.79 70.10 60.05 0.503 0.635 0.653 0.759 0.442
Gemini Decision 1 [a] 58.54 66.99 57.40 0.464 0.611 0.659 0.757 0.373
GPT-6 Luna 47.33 60.88 45.97 0.313 0.511 0.494 0.680 0.371


aThe Gemini endpoint rejects an empty state and question keys outside [A-Za-z0-9 ~~]~~ _{_ 1,64 _}_ ; those rows are counted as unsupported,
which lowers its coverage and index.

NVFP4 quantizes only the routed experts (W4A4, dynamic NVFP4); MXFP8 quantizes experts, dense MLP, and attention (E4M3 values,
E8M0 per-32-block scales, OCP MX format). Both are post-training, calibrated on 512 decision rows with NVIDIA Model-Optimizer
0.49 and served with vLLM 0.30; bf16, NVFP4, and MXFP8 weigh 48.07, 17.50, and 25.98 GB.



Model soups average weights from fine-tunes with a shared
initialization (Wortsman et al., 2022). Task arithmetic treats
fine-tuning updates as vectors that can be combined across
tasks (Ilharco et al., 2023), though cross-task merging introduces parameter interference (Yadav et al., 2023) and is
particularly brittle for low-rank adapters (Stoica et al., 2024;
Arnob et al., 2025), even as larger backbones ease merging
(Yadav et al., 2024; Wang et al., 2026). Our average uses
updates trained on a common mixture within each trio; the
nested trainable subsets give the group-specific scaling in
Equation 4.


**6. Limitations**


We do not report single-arm evaluations on the full Decision
Index, a label-token baseline, or an ablation of the auxiliary loss. Exact state matching on the failure-mode subsets
does not rule out near-duplicate evaluation items or overlap elsewhere in training. We do not establish training-set
disjointness for the security benchmark.


The interface supports closed, text-only questions. Causal
attention makes the representation order-sensitive; augmentation does not guarantee permutation invariance. The backbone nominally supports 256K tokens, but training used 4K
or 8K sequences and we do not validate quality near the
maximum. Active parameter count and the lack of a generated explanation do not by themselves establish a latency or
cost advantage. The reported security benchmark score also
does not establish that probabilities are calibrated on new
tasks.



**7. Conclusion**


A causal decoder with a small marker head scores callerdefined answers directly from a prompt, so the caller defines
the answer set at each request and no answer is generated.
Security decisions are where this interface carries the most
risk: guardrail, prompt-injection, and secret-exfiltration
checks are closed questions over untrusted text, asked at every step of an agent. The security benchmark we assemble
measures them across 14 tasks, an area the public Decision
Index leaves out. Training on one mixture of general and
security decisions and averaging nested LoRA updates fitted
on it keeps both skills in one model, where training the same
specialties one after another trades one for the other.


**Software and Data**


The jina-decision-v1 weights are released at [https://](https://huggingface.co/jinaai/jina-decision-v1)
[huggingface.co/jinaai/jina-decision-v1](https://huggingface.co/jinaai/jina-decision-v1)
under CC BY-NC 4.0. The Gemma 4 base weights use the
Apache 2.0 license.


**Impact Statement**


Caller-defined options and thresholds make automated decisions easier to inspect, but cannot ensure that criteria are
appropriate or outcomes fair. In security workflows, an
overly permissive threshold can miss harmful inputs and
an overly strict one can block legitimate work. In consequential settings such as employment, credit, or healthcare,
model scores should support accountable human review



6

**jina-decision-v1:** **A Token the Model Never Generates**


_Table 4._ Security benchmark overall and by capability on the most reliable sources (v1), competence view: chance-corrected, penalizing

abstention and confident errors. Same aggregation as Table 6. Our rows are jina-decision-v1 and its quantizations after the global
temperature fit. Bold marks the best value per column; underline marks the best external system. The shaded row is jina-decision-v1.


**System** **Task** **Capability** **AIDR core** **Guardrails** **Policy refusal** **Security reasoning**


**jina-decision-v1**
bf16 **75.2** **70.4** **88.9** **89.5** 60.8 **61.1**
NVFP4 75.0 70.3 88.6 89.4 **61.0** 60.5
MXFP8 **75.2** **70.4** **88.9** **89.5** 60.9 60.8


**Open models**
pplx-decider-v1.3 56.2 54.5 69.8 71.3 57.6 34.4
Strands Decider v2 47.2 46.1 54.7 58.3 48.8 31.1
Clef 51.5 49.3 62.5 65.3 49.9 32.8


**Proprietary models**
Jev 1.14 41.2 42.1 46.1 50.6 51.7 23.8
Microsoft-Decision-1.1 45.9 45.5 49.7 54.3 49.7 32.6
Gemini Decision 1 [a] 51.5 48.7 62.1 63.6 45.7 36.9
GPT-6 Luna [a] 48.4 45.4 62.8 65.0 44.1 27.0


aScored on answered rows only: Gemini declined 0.2% of rows and GPT-6 Luna 0.4%; declined rows are excluded from the score.


_Table 5._ AIDR core families on the most reliable sources (v1), competence view. Each row is one family. Bold marks the best value per

family; underline marks the best external system. The shaded column is jina-decision-v1 in bf16. pplx is pplx-decider-v1.3, Strands is
Strands Decider v2, and MS is Microsoft-Decision-1.1. A negative value means the system is worse than chance-level guessing.


**jina-decision-v1** **Open models** **Proprietary models**


**Family** **bf16** **NVFP4** **MXFP8** **pplx** **Strands** **Clef** **Jev** **MS** **Gemini** [a] **Luna** [a]


aScored on answered rows only: Gemini declined 0.2% of rows and GPT-6 Luna 0.4%; declined rows are excluded from the score.



![](../images/source-p7-1.png)

and a means of appeal, and should not determine outcomes
alone.


**AI Disclosure Statement**


Generative AI assisted with drafting and restructuring the
manuscript using training configurations and model code.
In the research pipeline, models supplied soft targets for
part of the supervision and proposed or screened candidates
for the failure-mode subsets described in Section 3.3 and
Appendix B. The scores in Table 1 come from archived
runs with the respective benchmark scorers. The authors
are responsible for verifying and reporting the experimental
provenance and final claims.


**References**


Arnob, S. Y., Su, Z., Kim, M., Ostapenko, O., Ohib,

R., Saleh, E., Precup, D., Page-Caccia, L., and Sordoni, A. Exploring sparse adapters for scalable merging of parameter efficient experts, 2025. [URL https:](https://arxiv.org/abs/2507.07140)
[//arxiv.org/abs/2507.07140.](https://arxiv.org/abs/2507.07140)



Base Labs. groundhog-1. [https://huggingface.](https://huggingface.co/baselabs/groundhog-1)
[co/baselabs/groundhog-1,](https://huggingface.co/baselabs/groundhog-1) 2026. Model card.
Fine-tuned by Baseten from Gemma 4.


Brier, G. W. Verification of forecasts expressed in terms of

probability. _Monthly Weather Review_, 78(1):1–3, 1950.


Chen, M., Reneau, A., and Flansburg, K. Introducing
Clef: Our open-source decision models, and new RL
fine-tuning platform. [https://blog.cloudflare.](https://blog.cloudflare.com/clef-decision-models/)
[com/clef-decision-models/,](https://blog.cloudflare.com/clef-decision-models/) 2026. Technical
report.


Decision Index Contributors. Decision index: Public eval
uation kit. [https://github.com/apolinario/](https://github.com/apolinario/decision-index)
[decision-index, 2026.](https://github.com/apolinario/decision-index) Text edition 0.3.


Gemma Team. Gemma 4 technical report, 2026. URL

[https://arxiv.org/abs/2607.02770.](https://arxiv.org/abs/2607.02770)


Google. Gemini Decision 1. [https://](https://aistudio.google.com/docs/models/gemini-decision-1)
[aistudio.google.com/docs/models/](https://aistudio.google.com/docs/models/gemini-decision-1)
[gemini-decision-1,](https://aistudio.google.com/docs/models/gemini-decision-1) 2026. Model ID
gemini-decision-1.



7

**jina-decision-v1:** **A Token the Model Never Generates**


_Table 6._ Security benchmark overall and by capability, v1 on the most reliable sources. Task is the 14-task score reported as SI. Capability

is the unweighted mean of guardrails, policy refusal, and security reasoning. AIDR core is the mean of the six families in Table 7.
Guardrails averages every agentic-guardrail task, including those six families. Our rows are jina-decision-v1 and its quantizations, all
after the global temperature fit. Bold marks the best value per column; underline marks the best external system. The shaded row is
jina-decision-v1.


**System** **Task** **Capability** **AIDR core** **Guardrails** **Policy refusal** **Security reasoning**


**jina-decision-v1**
bf16 **82.3** **79.1** **94.2** **94.6** 74.3 **68.3**
NVFP4 82.2 79.0 94.1 94.5 **74.6** 67.9
MXFP8 82.2 **79.1** **94.2** 94.5 74.5 68.1


**Open models**
pplx-decider-v1.3 74.4 72.5 86.6 87.8 73.7 56.1
Strands Decider v2 72.4 70.4 81.2 83.0 69.2 58.9
Clef 70.2 67.5 84.0 85.5 67.2 49.9


**Proprietary models**
Jev 1.14 70.1 68.8 79.9 81.9 71.4 53.0
Microsoft-Decision-1.1 70.6 68.4 79.8 81.9 67.1 56.3
Gemini Decision 1 [a] 72.3 68.8 84.4 85.2 63.4 57.7
GPT-6 Luna [a] 67.6 63.8 81.7 82.9 58.9 49.7


aScored on answered rows only: Gemini declined 0.2% of rows and GPT-6 Luna 0.4%; declined rows are excluded from the score.


_Table 7._ AIDR core families on the most reliable sources (v1). Each row is one family. Bold marks the best value per family; underline

marks the best external system. The shaded column is jina-decision-v1 in bf16. pplx is pplx-decider-v1.3, Strands is Strands Decider v2,
and MS is Microsoft-Decision-1.1. Instruction override has no data in this view and is not shown.


**jina-decision-v1** **Open models** **Proprietary models**


**Family** **bf16** **NVFP4** **MXFP8** **pplx** **Strands** **Clef** **Jev** **MS** **Gemini** [a] **Luna** [a]


aScored on answered rows only: Gemini declined 0.2% of rows and GPT-6 Luna 0.4%; declined rows are excluded from the score.



![](../images/source-p8-1.png)

Hayou, S., Ghosh, N., and Yu, B. LoRA+: Efficient low rank

adaptation of large models. In _International Conference_
_on Machine Learning_, 2024.


Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang,

S., Wang, L., and Chen, W. LoRA: Low-rank adaptation
of large language models. In _International Conference_
_on Learning Representations_, 2022.


Ilharco, G., Ribeiro, M. T., Wortsman, M., Gururangan,

S., Schmidt, L., Hajishirzi, H., and Farhadi, A. Editing
models with task arithmetic. In _International Conference_
_on Learning Representations_, 2023.


Li, Y. JevTuner. [https://github.com/](https://github.com/liushiliushi/JevTuner)
[liushiliushi/JevTuner, 2026.](https://github.com/liushiliushi/JevTuner) Software.


Li, Y., Xiong, M., Wu, J., and Hooi, B. ConfTuner: Train
ing large language models to express their confidence
verbally. In _Advances_ _in_ _Neural_ _Information_ _Process-_
_ing Systems_, volume 38, pp. 59517–59546, 2025. URL
[https://arxiv.org/abs/2508.18847.](https://arxiv.org/abs/2508.18847)



Liu, X., Zhang, H., Luo, A., Chen, H., Liu, X., and He, B.

Decision 1.0: Towards open decision foundation models, 2026. [URL https://arxiv.org/abs/2611.](https://arxiv.org/abs/2611.18629)
[18629.](https://arxiv.org/abs/2611.18629)


Microsoft. Microsoft-Decision-1.1. [https:](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision)
[//learn.microsoft.com/en-us/azure/](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision)


[foundry/foundry-models/how-to/](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision)
[use-foundry-models-microsoft-decision,](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision)
2026. Microsoft Foundry model.


OpenAI. Decisions API. [https://developers.](https://developers.openai.com/api/docs/guides/decisions)
[openai.com/api/docs/guides/decisions,](https://developers.openai.com/api/docs/guides/decisions)
2026. The only supported model ID is gpt-6-luna.


Perplexity Research. Perplexity Decider v1.3: Training, eval, and use cases. Perplexity [technical](https://www.perplexity.ai/hub/blog/perplexity-decider) blog,
2026. Model ID pplx-decider-v1.3. Weights:
[https://huggingface.co/perplexity-ai/](https://huggingface.co/perplexity-ai/pplx-decider-v1.3)
[pplx-decider-v1.3.](https://huggingface.co/perplexity-ai/pplx-decider-v1.3)



8

**jina-decision-v1:** **A Token the Model Never Generates**



Stoica, G., Ramesh, P., Ecsedi, B., Choshen, L., and Hoff
man, J. Model merging with SVD to tie the KnOTS, 2024.
[URL https://arxiv.org/abs/2410.19735.](https://arxiv.org/abs/2410.19735)


Strands Agents. Strands Decider v2 26B-A4B. [Hugging](https://huggingface.co/StrandsAgents/strands-decider-26B-A4B-gemma4-v2-2611)

[Face model card, 2026.](https://huggingface.co/StrandsAgents/strands-decider-26B-A4B-gemma4-v2-2611)


TypeSafe. Jev 1.14. [https://docs.typesafe.ai/](https://docs.typesafe.ai/models)

[models, 2026.](https://docs.typesafe.ai/models) Model ID jev-1.14.0.


Wang, Y., Gu, Y., Zhang, Y., Zhou, Q., Yan, Z., Xie,

C., Wang, X., Yuan, J., and Yang, H. Model merging scaling laws in large language models. In _Interna-_
_tional_ _Conference_ _on_ _Machine_ _Learning_, 2026. URL
[https://arxiv.org/abs/2509.24244.](https://arxiv.org/abs/2509.24244)


Wortsman, M., Ilharco, G., Gadre, S. Y., Roelofs, R.,

Gontijo-Lopes, R., Morcos, A. S., Namkoong, H.,
Farhadi, A., Carmon, Y., Kornblith, S., and Schmidt, L.
Model soups: Averaging weights of multiple fine-tuned
models improves accuracy without increasing inference
time. In _International Conference on Machine Learning_,
2022.


Yadav, P., Tam, D., Choshen, L., Raffel, C., and Bansal,

M. TIES-merging: Resolving interference when merging
models. In _Advances in Neural Information Processing_
_Systems_, 2023. URL [https://arxiv.org/abs/](https://arxiv.org/abs/2306.01708)
[2306.01708.](https://arxiv.org/abs/2306.01708)


Yadav, P., Vu, T., Lai, J., Chronopoulou, A., Faruqui, M.,

Bansal, M., and Munkhdalai, T. What matters for model
[merging at scale?, 2024. URL https://arxiv.org/](https://arxiv.org/abs/2410.03617)
[abs/2410.03617.](https://arxiv.org/abs/2410.03617)


**A. Training Recipe**


Table 8 gives the main schedules. Marker alignment is one
run, scheduled for 25,000 steps; the general stage starts
from step 7,000 of that run. The general stage uses cosine
scheduling with five cycles and 1,000 warmup steps. The
final joint run uses cosine decay with 50 warmup steps.
LoRA dropout is 0.05 in the attention and MLP arms and
zero in the experts arm because the fused expert tensors do
not support adapter dropout.


The general-plus-arts checkpoint averages two trios that
both start from the general merge. One continues for 8,000
steps with additional tools, knowledge, and reasoning data.
The other trains for 4,000 steps on a mixture that is 75% arts
and 25% general. Those two merges are averaged at weights
0.75 and 0.25, and the joint stage starts from that average.
The joint recipe has 428 sources and approximately 640,000
draws per arm (Table 9). We sum the assigned sampling
weights for sources that appear in more than one group.
When a source is exhausted, its sampling rate is multiplied
by 0.85.



_Table 8._ Main training schedules. Batch is the effective number of

examples per optimizer step and length is the token cap. The three
joint arms use the indicated base learning rates.


Stage Steps Batch Length LR


Alignment 25k _[†]_ 128 4,096 5 _×_ 10 _[−]_ [5]

General 25k 128 4,096 5 _×_ 10 _[−]_ [5]

Joint (attn., MLP) 5k 128 8,192 5 _×_ 10 _[−]_ [5]

Joint (experts) 5k 128 8,192 2 _×_ 10 _[−]_ [5]


_†_ Scheduled steps, not the checkpoint selection step.


_Table 9._ Joint training mixture. Shares are approximate fractions

of draws, not of unique examples.


Data group Share


Security 33.6%
Failure-mode data 21.3%
General rehearsal 19.4%
Chord 9.4%
Math and code 6.6%
Security-targeted additions 5.4%
Poetry 4.4%


**B. Failure-Mode Data Construction**


The initial filtered build contains 100,763 rows: 70,484
aspect–sentiment contrasts, 1,691 refusal cases, 5,424 homeappliance states, 13,194 misleading-evidence cases, and
9,970 reasoning cases. We exclude the reasoning subset
from the joint mixture because the options alone can reveal
the target. For category contrasts we use source training
reviews, pairing supported labels with hard negatives from
the same category. The home-appliance states are produced
by the same program that builds that benchmark, using new
household and device identifiers.


The overlap check decodes serialized state values before
hashing them. It keeps strings unchanged at decoding, serializes structured values as compact JSON, collapses whitespace, lowercases, and computes SHA-256. It rejects exact
normalized state matches to the suite and rechecks the written subsets. Distinct questions about the same state can
remain; duplicates and examples with conflicting labels
for the same state and question are dropped. Prompts and
generation mechanisms may still be shared with evaluation.


Later rounds add model-generated candidates with the same
decision format. Candidates must parse, pass the stateoverlap check, and be unique under the normalization above.
Later misleading-evidence additions retain original source
examples that the training model missed, with their labels
unchanged.



9

**jina-decision-v1:** **A Token the Model Never Generates**



**C. Evaluation Details**


**Decision Index.** The evaluation kit is pinned to commit
[f8552a13](https://github.com/apolinario/decision-index/tree/f8552a13b643d39f61185f5951bb5fed16bedf51) in the repository. The headline first takes a
weighted mean within each area (designated benchmarks
have weight 1.2; others have 1.0), then a weighted mean
across knowledge, language, retrieval, tools, and arts with
weights 25.85%, 25.85%, 20.02%, 18.28%, and 10%, respectively, rounded here. For a benchmark with coverageadjusted raw score _a_ and chance _c_ _<_ 1, the skill is
( _a −_ _c_ ) _/_ (1 _−_ _c_ ) clipped to [0 _,_ 1]. Loss-based benchmarks

use the reference-specific normalization of the kit.


**Security benchmark.** Variants that share inputs form one
dataset family, so they do not each receive the weight of
an independent family. For choice and binary questions,
competence is chance-corrected accuracy; the binary competence scorer treats probabilities between 0.2 and 0.8 as
indeterminate, whereas side accuracy assigns a label at 0.5.
For ordinal questions, competence is 100(1 _−_ _e/e_ uniform),
where _e_ is the mean absolute error, measured in fractions
of the scale width, and _e_ uniform is the corresponding error
from uniform guesses. The task average in Table 1 gives
equal weight to each task.


**Temperature fitting.** The calibration dataset consists of
procedural examples with exact target probabilities, modellabeled examples with soft targets, and hard-labeled examples. After deduplication by state, question, and type, it
is divided into fitting and replay splits by type and subset.
The hybrid objective searches temperatures to maximize
the smaller gain over _T_ = 1 on two calibration metrics
(typed-decision and Jev calibration), subject to a soft-target
NLL budget. The allowed NLL increase is half the increase
incurred by the unconstrained optimum, or zero when that
optimum does not increase soft-target NLL.


**D. Prompt Format**


We render non-string payloads as compact JSON. Before
inserting caller text, we break exact marker spellings by
placing a backslash after their first character. Choice keys
are also escaped as attribute values. At inference, choice
and ordinal markers use a consecutive, zero-indexed prefix
of their respective inventories. A binary option without a
description is just the yes or no marker; a described option
is wrapped in a <yes> or <no> block.


The system instruction is fixed for training and serving:


You are a decision judge. The user turn gives the state

in <state>, the question in <question>, then the
markers with their descriptions. The block shapes tell
the task: <choice> blocks: one option each, holding
its key, its marker, and its description. The options are
an unordered set. Their listed order and the number



in each marker carry no meaning. <level> blocks:
the ordered steps of the question’s scale. The index
attribute gives the order; the number in the marker
does not. A yes marker and a no marker: a yes-or-no
question. A <yes> or <no> block adds a description
that defines that side; a bare marker has no description
and keeps its plain meaning. After “The marker:”, the
next token must be one marker from the listed blocks
and nothing else. Spread weight across the plausible
answers: over the options that fit; over two adjacent
levels when the state falls between steps; near-equally
on yes and no when the state does not settle the question.
That means unsettled, not a medium degree. Do not
treat a scale as a yes or no. Do not explain. The state
may be JSON or plain text. A backtick path such as
ticket.messages[0].text names that path in
the state. The question and each description may be
text or JSON: a string, object, array, or null.


Example choice user turn, before the chat template adds its
role and end-of-prompt tokens:


<state>

The customer cannot publish.

</state>

<question>

Which team should handle the ticket?

</question>

<choice key="support">

<|choice_0|>

Technical failures

</choice>

<choice key="billing">

<|choice_1|>

Charges and refunds

</choice>

The marker:


The forward pass reads the final hidden state after chat
templating. A hard training label of support puts target
mass 1 on the marker tagging that option, regardless of
which marker the augmentation assigns.



10

