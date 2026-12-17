# **jina-decision-v1: Efficient Decisions** **from a Token the Language Model Never Generates**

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
