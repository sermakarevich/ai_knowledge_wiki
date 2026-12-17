# Harness/Model Co-Design at the Architectural Level via Programmable Latent Context
Source: https://arxiv.org/pdf/2612.15697
Kind: pdf
Fetched: 2026-12-17T09:15:17.586150+00:00
Tool: pdfparse

## **HARNESS/MODEL CO-DESIGN AT THE ARCHITECTURAL LEVEL VIA** **PROGRAMMABLE LATENT CONTEXT**

**Amadou Latyr Ngom** [1] **Tim Kraska** [1]


**ABSTRACT**
Agent harnesses communicate with models via text or audiovisual token channels. Current harness/model codesign, largely an extension of post-training, leaves this channel fixed, forcing the harness to flatten all values into
native tokens and truncate information at critical points: long trajectories are compacted into summaries, subagents
return only their final answers, and retrieval shows only a few candidates. We propose an alternative form of
co-design at the architectural level. The harness dynamically programs specialized sub-models that turn arbitrary
information into _Activation Contexts_ : latent values written into the model as input-layer embeddings, hidden-layer
residuals or directly ingested key-value (KV) pairs. Previously elided or summarized information can then be
efficiently made visible to the model without overflowing its context window. We evaluate Activation Contexts
on four workloads to show their ability to preserve information with fewer tokens. In all four, the model itself
stays frozen; only its inputs are trained. In retrieval question answering, it matches or exceeds text accuracy with
9–19 _×_ fewer tokens. In corpus compression on LongHealth, it matches the 79.5% accuracy of the full text corpus
with 10 _×_ fewer tokens, and reaches 81.5% with further training. At the same size, Cartridges reaches 69% despite
using _∼_ 100 _×_ more training tokens. When resuming compacted agent trajectories, it preserves the information of
the full context, even needing fewer continuation tokens on the hardest tasks, while compacting 5.6 _×_ faster than
text summarization. In multi-agent synthesis, it lets an agent read its subagents’ trajectories, picking a correct run
on 86.6% of DeepMath-103K problems where only some subagents are right, versus 76.5–77.2% for text-based
synthesis.



**1** **INTRODUCTION**


Improvements in agent capabilities are driven in part by
model improvements and in part by harness improvements
(a harness being the code that orchestrates LLM calls, executes generated commands and provides context). Beyond
general purpose improvements, which tend to be costly,
domain-specific specialization more reliably and cheaply
leads to quality and efficiency gains. While harnesses (Hu
et al., 2025; Zhang et al., 2025b;a; Lee et al., 2026; Ngom
et al., 2026) and models (Chen et al., 2023; Pan et al., 2025;
Jin et al., 2025) have generally been specialized in isolation,
recent work on harness/model co-design has shown stronger
benefits from joint specialization (Kim et al., 2026; Soylu
et al., 2024; Bo et al., 2026).


However, the harness can only communicate with the model
through textual and, for some models, multimodal tokens.
All the information a harness manages must be flattened
into these tokens, and whatever does not fit in the context


1MIT CSAIL, Cambridge, MA, USA. Correspondence
to: Amadou Latyr Ngom _<_ ngom@mit.edu _>_, Tim Kraska
_<_ kraska@mit.edu _>_ .



window is summarized or dropped. This information loss
is most visible in long-horizon, multi-agent harnesses such
as those used for coding and deep research. Compaction
replaces a long trajectory with a short text summary, forcing
the agent to rederive or lose what the summary left out.
Subagents return only their final answers to the main agent
without the internal process behind them. Retrieval can only
show a limited number of candidates for cost and context
reasons. Domain-specific corpora that are reused across
many queries must either occupy the context window in full
and cost a prefill operation every time they are used, or be
cut down to selected passages, losing information.


Current co-design does not address this bottleneck. It is
largely an extension of post-training (Kim et al., 2026): it
generates trajectories with the given harness (or synthesizes
them with an oracle agent), then reinforces the correct ones
to better align the model with the harness (Zelikman et al.,
2022; Gulcehre et al., 2023; Yang et al., 2025b). This approach has the benefit of simplicity and generality, in that it
applies out-of-the-box to any harness and domain. However,
since the communication channel between the harness and
model remains unchanged, the limitations above remain
fundamentally unaddressed.

![](../images/source-p2-1.png)


















|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||










|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||


























|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||
















|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||



Context. (b) The three write modes. Input Embeddings replace token embeddings, and every layer above is derived from them; Hidden
Residuals additionally write to selected layers; All-Layer KVs write keys and values into every layer’s cache, without a forward pass.



**Our Approach.** Our key inspiration is multimodal models
(Li et al., 2023; Liu et al., 2023a; Bai et al., 2025; Xu et al.,
2025), where a side model tailored to an input modality
(e.g., vision transformers (Dosovitskiy et al., 2021) for images, audio encoders (Radford et al., 2023; Chu et al., 2024)
for audio) attaches vector embeddings to the main model’s
input stream. These embeddings effectively form a dense,
continuous “vocabulary” that is better adapted to the modality than text tokens. We argue that the harness’s own data,
such as trajectories, subagent outputs and retrieved documents, should be treated the same way and have encoders of
their own. Moreover, while current multimodal approaches
mostly write to the input stream, nothing prevents writing to
internal activations or KVs for more representational power
(Li & Liang, 2021; Eyuboglu et al., 2025; Zweiger et al.,
2026), which we find substantially increases the information
conveyed.


In our view, the harness/model interface should be enriched
to allow the harness to declare arbitrary data types, map
them to specific sub-models and determine how they plug
into the main model as latent values. We call these latent
values Activation Context (AC), and the sub-models that
produce them AC encoders. A harness places ACs in its
trajectory the same way it places images today, and chooses
one of three write modes (Figure 1b): Input Embeddings
replace token embeddings, Hidden Residuals additionally
write to the hidden states of selected layers, and All-Layer
KVs are ingested directly into every layer’s KV cache. An
AC encoder can compute ACs online, as for a compacted
trajectory or retrieved documents. ACs can also be trained
offline in advance without an encoder (encoder-free ACs)



and plugged in on demand, as for a document reused across
queries (Figure 1a). To keep the KV cache correct, writes
only apply to the ongoing turn and are subsequently cached.
The interface is inspired by the completions API and is
compatible with existing harnesses. We support Input Embeddings and Hidden Residuals through vLLM (Kwon et al.,
2023), and All-Layer KVs through a custom engine.


With well-trained encoders, ACs can reduce, and in some
cases eliminate, the information loss described above. We
train AC encoders while generally keeping the main model
frozen, though we also support a joint LoRA adapter on
the main model. Our recommended training recipe starts
from a general reconstruction phase before task-specific
training. For encoder-free ACs, we instead treat the written
values themselves as trainable parameters, starting from a
closed-form fit (Zweiger et al., 2026) and refining them with
gradient descent. We find that both the reconstruction phase
and the choice of write mode matter, and that with enough
training data, the encoder alone suffices without adapting
the main model. We show ablations in Section 3.5.


**Relation** **to** **prior** **work.** Several lines of work can be
seen as special cases of Activation Context. Multimodal
models, encoders for structured data such as graphs, tables,
3D scenes and molecules (Perozzi et al., 2024; Su et al.,
2024; Xu et al., 2024; Liu et al., 2023b), and context compressors such as ICAE and xRAG (Ge et al., 2024; Cheng
et al., 2024) write encoder-produced embeddings. PrefixTuning, Cartridges and Attention Matching (Li & Liang,
2021; Eyuboglu et al., 2025; Zweiger et al., 2026) fit alllayer KVs offline for a fixed task or document, and gist
tokens (Mu et al., 2023) predict them from a prompt. Re

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



cent latent multi-agent methods (Fu et al., 2026; Zou et al.,
2026) pass hidden states or KVs between models. To our
knowledge, none of these works frames the problem as general harness/model co-design meant to handle the variety of
events a harness has to deal with. Activation Context can put
them behind a programmable and general-purpose interface
usable by any harness seamlessly (including existing ones)
and trainable for any domain, enabling a greater degree of
flexibility and specialization.


**Results.** We evaluate ACs on four workloads that correspond to the information losses above. In all of them, the
main model stays frozen; only its inputs are trained. In
retrieval question answering on HotpotQA, ACs over the
top 100 BM25 results reach 58.0% accuracy versus 54.4%
for the same results as text, using 1.3k instead of 12.1k tokens, and match text over the top 200 with about 19 _×_ fewer
tokens. In corpus compression on LongHealth, ACs match
the 79.5% accuracy of the full 60k-token context after 0.5M
training tokens and reach 81.5% after 1M, while Attention
Matching reaches 75.3%, and Cartridges 69% after 100M
training tokens. When resuming compacted agent trajectories from Long Code Arena, ACs at 10 _×_ compression
solve as many tasks as the full context (69.5% vs 69.0%);
on the hardest quarter of tasks, they need 27.7k continuation tokens, fewer than the full context (28.9k) and a text
summary (33.4k), and they are 5.6 _×_ faster to compute than
the summary. In multi-agent synthesis on DeepMath-103K,
a synthesizer that reads its subagents’ trajectories as ACs
picks a correct run on 86.6% of the problems where only
some subagents are right, versus 76.5–77.2% for textual
synthesis.


**Our Contributions:**


  - A richer interface for harness/model co-design at the
architectural level. The harness declares AC encoders
or encoder-free ACs and writes them into the model in
three modes, while keeping the KV cache correct and
staying compatible with the completions API.


  - A study of how to train ACs for task specialization,
covering the role of a reconstruction phase before taskspecific training, the choice of write mode, and whether
the main model needs to be adapted.


  - An evaluation on four agentic workloads, each tied to a
source of information loss in current harnesses, where
ACs improve accuracy, token efficiency, or both.


**2** **ACTIVATION** **CONTEXT**


This section describes the Activation Context interface, its
three write modes, the training of AC encoders, and how the
inference engine serves ACs.



**2.1** **Background:** **the Completions Interface**


A harness communicates with a model through the completions interface (Figure 2, top). Each call sends a trajectory:
a list of messages with roles (system, user, assistant, tool),
whose content is a list of typed parts such as text or images. The model replies with the next assistant message,
which may contain tool calls; the harness executes them
and appends their results as tool messages before the next
call. An inference engine sits between the two. It renders
the messages into tokens with the chat template, maps text
tokens to embeddings and image or audio parts to vectors
from a modality encoder, and runs the model.


Harnesses build their behaviors on top of this interface.
Compaction appends a request for a summary and replaces
the trajectory with the resulting text. A subagent is a new or
forked trajectory whose last assistant message is placed in
the parent trajectory. Retrieval places selected documents in
a tool or user message. In all three cases, the information
reaches the model as text tokens.


**2.2** **Activation Context Interface**


As shown in Figure 2 (bottom), we add a new
content part type to the completions interface,
activation ~~c~~ ontext, which names an AC encoder and gives it an input. The input is any value the
encoder can read, such as a list of messages, a set of
documents or a subagent’s trajectory. A part can also name
an encoder-free AC instead, trained in advance, for example
for a document reused across tasks. We call the model that
receives ACs the reader. It is the model the harness already
calls, optionally tuned with a LoRA adapter (Hu et al.,
2022) (Section 2.4). An AC takes _m_ rows of the reader’s
sequence, where _m_ = _⌈rn⌉_ for an input of _n_ tokens and a
compression ratio _r_ .


AC encoders and encoder-free ACs are declared once on the
engine (Listing 1), each with its weights, its write mode and
a default compression ratio that a part can override. Per call,
an encoder returns an ACWrite holding the values written
for the part’s _m_ rows, which depend on the write mode.


**2.3** **Writing Activation Contexts**


Let the reader have _L_ layers, and let _h_ _[ℓ]_ be the hidden states
entering layer _ℓ_, so that _h_ [1] holds the input embeddings.
Each layer _ℓ_ computes keys _K_ _[ℓ]_ and values _V_ _[ℓ]_ from _h_ _[ℓ]_,
which the KV cache keeps for later positions and turns. We
write _h_ _[ℓ]_ ac [,] _[ K]_ ac _[ℓ]_ [and] _[ V]_ ac _[ℓ]_ [for their] _[ m]_ [ rows at an AC position.]

An encoder maps the part’s input _c_ to a write _A_ = _fϕ_ ( _c_ ),
and the three write modes differ in which of these _A_ sets




_[ℓ]_ ac [,] _[ K]_ _[ℓ]_



ac _[ℓ]_ [and] _[ V]_ _[ℓ]_

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



![](../images/source-p4-1.png)







![](../images/source-p4-2.png)







_Figure 2._ The same agent trajectory in the standard (top) and updated (bottom) completions interface.



![](../images/source-p4-3.png)











_Listing 1._ Engine interface. The harness declares AC encoders
and encoder-free ACs once, by name; every encoder returns one
ACWrite for its part’s _m_ rows.


(Figure 1b):


Input Embeddings: _h_ [1] ac [=] _[ A]_ [1] _[,]_ (1)



Hidden Residuals: _h_ [1]




[1] ac [=] _[ A]_ [1] _[,]_ _[h][ℓ]_




_[ℓ]_ ac [+=] _[ A][ℓ][,]_ (2)



All-Layer KVs: ( _K_ _[ℓ]_



ac _[ℓ]_ _[, V]_ _[ℓ]_



ac _[ℓ]_ [) = (] _[A][ℓ]_




_[ℓ]_ _K_ _[, A][ℓ]_



_V_ [) (][all] _[ ℓ]_ [)] _[.]_ [(3)]



_Table 1._ Write modes, for an AC part of _m_ rows. In all three, the

part takes _m_ entries per layer in the KV cache, the same as _m_ text
tokens.

Input Hidden All-Layer
Embeddings Residuals KVs


Writes _h_ [1] _h_ [1], selected _h_ _[ℓ]_ all _K_ _[ℓ]_ _, V_ _[ℓ]_

Reader prefill yes yes no
Values per row _d_ _d_ per written layer 2 _dkv_ per layer


The encoder must produce keys and values in the shape of
every reader layer, for example with a head per reader layer,
or as a copy of the reader with a different LoRA adapter
(ours). Further, the reader must be a pure attention model:
hybrid readers such as Qwen3.5 also carry the rows through
recurrent layers, whose states KVs cannot set. KVs can also
have a different number of rows in each layer (non-uniform
KVs), as in our corpus compression experiment; _m_ is then
the average over layers. Non-uniform KVs give a better
representation, at the cost of more complexity and a harder
integration with inference engines, whose caches assume
the same number of positions in every layer. They also
require an additional per-entry attention bias (not shown in
ACWrite). Table 1 summarizes the modes.


**2.4** **AC Encoders and Training**


In our experiments, an AC encoder is a pretrained language
model with a LoRA adapter that reads the input followed
by or interspersed with _m_ summary positions. Small heads
map its final states at those positions into the reader’s input
space ( _A_ [1] ) and, for Hidden Residuals, into each _A_ _[ℓ]_ . The
residual heads start at zero, so a new Hidden Residuals
encoder initially behaves like an Input Embeddings one. For
All-Layer KVs, the encoder is a copy of the reader with a
different LoRA adapter, and the keys and values its layers
compute at the summary positions become ( _A_ _[ℓ]_ _K_ _[, A][ℓ]_ _V_ [)][.] [The]

reader can optionally carry its own LoRA adapter to better



Hidden Residuals add _A_ _[ℓ]_ only at a few selected layers _ℓ_,
and All-Layer KVs write every layer. In the first two modes,
the reader prefills the _m_ rows as it does text tokens, so
their keys and values are computed by the reader from _A_
and the preceding context. In All-Layer KVs, the encoder
produces the keys and values of every layer directly, and
the reader skips the prefill of the rows. Since later positions
read the rows only through attention, that is, through _K_ ac _[ℓ]_

and _V_ ac _[ℓ]_ [, any write of the first two modes induces keys and]

values that an All-Layer KV write could set directly; Input
Embeddings are in turn Hidden Residuals with no selected
layers. This expressiveness comes with two constraints.




_[ℓ]_ _K_ _[, A][ℓ]_

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



interpret the written vectors.


**Notation.** For simplicity, we consider a training example
with a text context _x_, one AC input _c_ and a target _y_ . Real
training items are trajectories that interleave several text
spans, AC parts and target spans. The equations below
generalize to them directly, but writing them out would
complicate the notation. We also omit the conditioning on
_y<t_ . We write _x ⊕_ _fϕ_ ( _c_ ) for the reader’s input with the AC
part, where the encoder _fϕ_ turns _c_ into the write _A_, and
_x ⊕_ _c_ ref for the same context with a reference text _c_ ref in
place of the part. The reference can be _c_ itself, or a better
one, such as only the gold documents among the retrieved
results. A better reference can teach the encoder to produce
writes equivalent to an ideal context. _pψ_ is the reader’s nexttoken distribution with its optional LoRA adapter _ψ_, and _p_ 0
the reader without adapter. The encoder parameters _ϕ_ and
the optional adapter _ψ_ are trained jointly.


**Supervised fine-tuning.** The default objective is the crossentropy of the target:



_yt_ _| x ⊕_ _fϕ_ ( _c_ ))︁



_._ (4)



_L_ SFT = _−_



∑︂ log _pψ_


_t_



(︁



The target _y_ can be a gold answer, the input itself for reconstruction, or a sample from a teacher, such as the reader
given _x ⊕_ _c_ ref or a larger model, kept only when a reward
accepts it. Equation (4) then becomes rejection-sampling
fine-tuning (Dong et al., 2023; Yuan et al., 2023). Iterative
reinforcement learning (RL) methods such as GRPO (Shao
et al., 2024) are also supported but orthogonal to this work.


**Distillation.** The reader can instead match, at every target
position, its own distribution given the reference:



_p_ 0( _· | x ⊕_ _c_ ref ) _pψ_ ( _· | x ⊕_ _fϕ_ ( _c_ )))︁



_,_ (5)



_L_ KL =



∑︂


_t_



KL(︁



_A_ 0 (Zweiger et al., 2026) and train them with the same
objectives, with _A_ in place of _fϕ_ ( _c_ ).


**Phases.** Encoder training has two phases. A reconstruction
phase on general text uses Equation (4) with _y_ = _c_, so
the reader learns to recover the input from its AC. A task
phase then uses the harness’s own data, with _y_ an answer
or a continuation of the trajectory. Section 3.5 studies both
phases and the write modes.


**2.5** **Engine Implementation**


**Overview.** The engine serves the reader and the AC encoders together. For each request, it encodes the AC parts
of new messages, applies each part’s ACWrite (Listing 1)
during prefill according to Equations (1) to (3), and then decodes as usual. To support RL, its training code exchanges
the updated weights with its inference code so that rollouts
can use the latest ACs. Each exchange gives an encoder a
new version, which invalidates its cached outputs.


**KV cache** **correctness.** An AC part is encoded when its
message is first submitted, and its writes are applied during
its initial prefill. Afterwards, the KV cache at the part’s
positions holds entries that reflect these writes. Later turns
reuse it as they reuse the cache of text tokens. Writes never
apply to positions that are already in the cache, since that
would invalidate every position after them. A harness that
wants to change an AC (for example to re-compact a longer
history) places a new part as it would with new text, and
truncates the old trajectory.


**Efficiency.** An AC part replaces _n_ text tokens with _m_ rows,
with _m_ generally being an order of magnitude smaller. ACs
can still cost one encoder call, but the encoder is decodefree and can be smaller than the reader. Concurrent calls are
batched, and their outputs are cached by input and encoder
version, so an AC that appears in many requests is encoded
once. An encoder-free AC skips the call. On the reader side,
Input Embeddings and Hidden Residuals, unlike All-Layer
KVs, still require a prefill at _m_ positions. We perform an
efficiency study in Section 3.5.


**Serving.** vLLM (Kwon et al., 2023) accepts input embeddings in place of tokens, which suffices for Input Embeddings. We extended it to support Hidden Residuals through
a plugin: each AC row carries its per-layer residuals _A_ _[ℓ]_,
which are added to the reader’s hidden states. Our custom engine supports All-Layer KVs, which directly place
( _A_ _[ℓ]_ _[, A][ℓ]_ [)][ in the cache.]



so that reading the AC behaves like reading the reference.
We store the teacher’s top- _k_ log-probabilities and the remaining mass per position, and compute Equation (5) over
these _k_ +1 outcomes.


**No-context** **penalty.** Since a reader adapter changes the
reader for every call, including calls without ACs, we add a
penalty that keeps the reader unchanged on the text context
alone to avoid general degradation:



_p_ 0( _· | x_ ) _pψ_ ( _· | x_ ))︁



_._ (6)



_R_ =



∑︂


_t_



KL(︁




_[ℓ]_ _K_ _[, A][ℓ]_



_V_ [)][ in the cache.]



The total loss is _L_ + _λR_, with _R_ computed on a random
fraction _ρ_ of each batch and scaled by 1 _/ρ_ .


**Encoder-free** **ACs.** For an encoder-free AC, the written
values _A_ are themselves the trainable parameters. We initialize them with the closed-form Attention Matching fit



**3** **EVALUATION**


We now evaluate ACs. Sections 3.1 to 3.4 cover real-world
workloads that harnesses must handle: Retrieval Q/A, Corpus Compression, Agent Trajectory Compaction, and Multi

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



Agent Result Synthesis. Section 3.5 gives training, efficiency and ablation insights, and the appendix lists hyperparameters.


**Hardware.** Experiments run on a heterogeneous GPU pool
(NVIDIA H200, GH200, and RTX PRO 6000) drawn from
our institution’s clusters and AWS, with jobs placed according to availability. Only timing comparisons are made on
a single GPU type, so speed differences reflect the method
irrespective of hardware.


**3.1** **Retrieval Q/A**


**Overview.** Retrieval systems must restrict the number of
results returned to a model for context limit or efficiency
reasons, which necessarily affects the quality of generated
answers. In this section, we show how ACs allow returning
more results with fewer tokens and achieve greater accuracy.


**Datasets** **and** **Benchmarks.** We evaluate on HotpotQA
(Yang et al., 2018). Our test set is 1,000 questions sampled
at random from its validation split (799 bridge, 201 comparison). Our disjoint dev set is 1,000 questions. Our training
questions are drawn from the train split. We collect every
paragraph into one retrieval corpus of 509,315 passages.
All experimental arms use a single-hop retrieval from the
question, allowing us to have uniform visible context (multihop retrieval would introduce more confounding variations
across arms). We refer to Section 3.3 for ACs operating
with multi-step agents. We report greedy accuracy.


**Comparisons.** The baseline is a Qwen3.5-9B given the
top-k (with varying k) BM25 (Robertson & Zaragoza, 2009)
retrieval results, with thinking disabled for all arms. Our
method passes the top-k results through a tuned Qwen3.52B encoder, which turns them into ACs with 10 _×_ fewer
tokens. The 9B reader stays frozen (same as baselines). The
training procedure follows the one described in Section 2:
general reconstruction first, followed by question-answering
tuning. The ACs here are input vectors and intermediate
residuals. We also compare against a no-context baseline to
establish the performance floor, and a gold reference, given
only the right documents, to establish a ceiling. We also
consider settings with ideal recall, where gold documents
missing from the top _k_ are inserted at random positions, to
show that ACs are complementary to more sophisticated
retrievers and rerankers that reach higher recall than BM25.
Finally, instead of encoding, the untuned 2B model selects
a tenth of the results for the 9B to read as text.


**Results.** We first consider the BM25 results in Figure 3.
The no context floor is at 24.0% and the gold context ceiling
at 71.7%. When given the top-k retrieval results as text, the
model achieves 48.7%, 54.4% and 57.6% for k equals 20,
100, and 200 respectively. When given retrieval results as
AC vectors however, the model achieves 58.0% (vs 54.4%


|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
||||||1,002 ms · 1<br>** ms** · 16.2 ms|
|||||||
||**808**|**808**|**808**|**808**|**808**|
|||||||



![](../images/source-p6-1.png)

![](../images/source-p6-2.png)

_Figure 3._ Retrieval Q/A results. (a) Accuracy against the reader’s

mean input tokens; labels give _k_ . (b) Time to first token at _k_ = 200
for one request, by stage.


for text) when _k_ = 100, and does so with 1.3k tokens (vs
12.1k tokens for text). When _k_ = 200, it achieves 60.5% (vs
57.6% for text) with 2.6k tokens (vs 24.6k tokens for text).
Both gains are significant (+3.6 and +2.9 points). In fact,
ACs with _k_ = 100 already match text with _k_ = 200, with
about 19 _×_ fewer tokens. A larger _k_ helps because BM25
recall rises with _k_ : both gold documents are retrieved for
only 57% of questions when _k_ = 20.


Using the 2B model to first select a tenth of the results (the
same budget as ACs) and then feeding them to the 9B as
text performs much worse: 44.3% at _k_ = 100 and 46.6%
at _k_ = 200, no better than text with only _k_ = 20 (48.7%)
and about 14 points below ACs. The 2B selects both gold
documents for only 38% of questions at _k_ = 200. ACs also
reach the first token 1 _._ 9 _×_ faster than text at _k_ = 200 and
1 _._ 2 _×_ faster than selection (Figure 3b), and generate tokens
slightly faster thanks to the shorter context.


With ideal recall, ACs match text at every _k_ : 68.9% vs
67.9% at _k_ = 20, 67.1% vs 66.4% at _k_ = 100, and 66.5%
vs 66.2% at _k_ = 200, while using 7.2–9.5 _×_ fewer tokens.
ACs therefore remain useful on top of better retrieval and
reranking: they cut the token cost of whatever the retrieval
stack returns at matching accuracies.


**Takeaway.** This experiment shows that ACs are a Paretoefficient way of passing retrieval information compared to
text: they match (within noise) or exceed text accuracy with
an order of magnitude fewer tokens, and at lower latency.



70


60


50


40


30


20


Text

Select → text

AC (ours)



0.3k 1k 3k 10k 30k
Mean Input Tokens (log); labels = top-k


Time to first token (ms), k = 200, one request



**(a) Accuracy vs. input**

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



**3.2** **Latent Corpus Compression**


**Overview.** Latent corpus compression is a type of workload
where the aim is to efficiently represent an entire corpus
through latent vectors that consume fewer tokens than text.
By assuming that the corpus changes infrequently, one can
tune the latent vectors offline to improve accuracy and efficiently load them on-demand without an online encoding
step. This setting is less realistic than the retrieval Q/A one
in Section 3.1 which freely supports dynamic corpora, but
we want to show that ACs generalize previous work such as
Cartridges (Eyuboglu et al., 2025) and Attention Matching
(AM) (Zweiger et al., 2026).


**Datasets and Benchmarks.** We evaluate on LongHealth
(Adams et al., 2025), a question-answering benchmark on
long health documents. We follow AM’s methodology of
aggregating the corpus into four long 60k-token documents,
where each group contains five of the original documents
(each 12k tokens). Our test set comprises all the original 400
questions of the benchmark. For our training set, we synthesize self-study questions using the Qwen3-4B-Instruct-2507
model. In the results below, we report training tokens as
the sum of self-study questions and answers (excluding the
documents) to match how previous work is reported.


**Comparisons.** We compare against Cartridges and AM
on the same Qwen3-4B-Instruct-2507 model (Yang et al.,
2025a), rerunning AM’s released code and reusing the Cartridges results reported by AM (Zweiger et al., 2026), at
10 _×_ compression. We also add baselines where the model
is given the full 60k-token context or the golden 12k-token
context as text. Our methods use ACs with 10 _×_ compression per aggregated document, so 6k tokens per input in
total. To ablate, we showcase the full range of possible ACs:
standard uniform KVs, non-uniform KVs (where some layers have more tokens than others but still average out to 10 _×_
compression), input-only vectors, and inputs with intermediate residuals. For AM, we use the AM-HighestAttnKeys
closed-form fit policy. ACs start from this fit, but are free
to further apply gradient descent to refine the latent values.
Following Cartridges, instead of training a general encoder,
we directly treat the compressed corpora as trainable parameters. As in Cartridges and AM, the model itself is not
adapted: our ACs are read without any LoRA adapter.


**Results.** The corpus compression results are shown in Figure 4. The long context and gold context reference achieve
accuracies of 79.5% and 83.8% respectively. ACs with
non-uniform length across layers (AC KV Non-Uniform)
match Attention Matching (AM Non-Uniform) before training since they start from the same closed-form fit (75.8% vs
75.3%). ACs, however, allow further training. We achieve
79.5% accuracy with just 0.5M training tokens, matching
the long context reference, and further achieve 81.5% with
1M training tokens. Cartridges, on the other hand, only



![](../images/source-p7-1.png)

_Figure 4._ Latent Corpus Compression Results. Cartridges is placed

at 100M training tokens, the low end of the 100–150M reported
by AM.


achieve 69% accuracy after 100M training tokens. Only
ACs reach the long-context reference.


The other variants tend to under-perform the non-uniform
KV setting. The uniform KV setting (AC KV Uniform)
starts at 55.8% before training, and only reaches the nonuniform starting point after 2.3M training tokens. It still exceeds Cartridges despite their 100M training tokens (75.8%
vs 69% accuracy). The input-only and input with residuals
have a much lower starting point of 36.3%. Training with
2.3M tokens only allows them to reach 46.8% and 58.0%
respectively, though we note that these have not converged
yet and could potentially reach higher with more data.


**Takeaway.** We conclude from this experiment that ACs
can outperform all previous work and even reach the longcontext reference with the right variant and minimal training.
Underperforming variants, however, require more training
to become competitive.


**3.3** **Agent Trajectory Compaction**


**Overview.** In this section, we experiment with resumption
from compaction, which is a necessary operation in agentic
harnesses that handle long tasks. Lossy compaction can
have two consequences. First, it can force the agent to
recompute useful context, making resolution costlier tokenwise. Second, it can lead to terminal accuracy losses when
context cannot be recomputed. We thus use the number
of continuation tokens required for accuracy-preserving resumption as a good proxy for compaction quality. To isolate
the effect of ACs, we limit ourselves to single-agent trajectories with one compaction.


**Datasets and Benchmarks.** We consider tasks from Long
Code Arena (LCA) Bug Localization (Bogomolov et al.,
2024), a bug finding dataset on large codebases. For the
test, we take the first 200 evaluation tasks that a single agent



80


70


60


50


40


30


20









100



0.0 0.5 1.0 1.5 2.0

Training Tokens per Context (Millions)

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



finishes within 20k to 50k tokens. We then cut the trajectories at about 20k tokens, and ask the model to resume from
either a text summary of it (regular compaction) or an AC
vector. The continuation task is interrupted if the model cannot complete within 50k additional tokens. For the reasons
explained above, the quality and additional length of the
continuation determines the degree of information loss. As
a full-context reference, the same agent resumes from the
full, uncompacted prefix. The remaining tasks within the
LCA dataset are used for training: general reconstruction
first, followed by continuation tuning.


**Comparisons.** We compare ACs against the text summarization used in most harnesses. The agent’s model in all cases
(baselines and ours) is Qwen3.5-9B; it is also the model that
generates the compaction summary. For fairness, all variants, tuned or untuned, use the same 20k prefix trajectory
generated offline by an agent. We use Qwen3.5-2B augmented with adapter modules as the AC encoder to produce
our Hidden Residuals. We showcase a 10 _×_ compression
ratio.


**Results.** The compaction results are shown in Figure 5.
Resuming from ACs preserves the information of the full
context: the agent solves 69.5% of the tasks with 17.6k
continuation tokens, versus 69.0% with 18.1k tokens from
the full prefix. A text summary reaches a similar solve
rate (70.5%) but needs 3.5k more tokens to rederive context
(21.1k). The gap widens on the hardest tasks: on P75, ACs
need 27.7k continuation tokens, which is even lower than the
full context’s 28.9k, and well below the summary’s 33.4k.
Without any context, the agent solves only 63.0% with 32.3k
tokens.


We also compare the amount of time taken to compute a text
compaction versus a vector compaction in Figure 5 on an
RTX PRO 6000. Text compaction, being decode-dominant,
takes 6.16 seconds on average versus 1.09 s for encodingbased ACs. Computing AC vectors is thus 5.6 _×_ faster and
effectively enables agent resumption without delay, with a
matching solve rate and fewer tokens to rederive context,
making it a strong general improvement.


**Takeaway.** We conclude from this section that ACs can
improve agentic harnesses through better trajectory representation at higher speeds.


**3.4** **Multi-Agent Synthesis**


**Overview.** A common form of test-time compute is to solve
a task independently with many subagents, then synthesize
their outputs in some form. As the synthesizer has limited
context, it often only sees the final answer text and cannot fully judge the quality of each answer through each
agent’s internal reasoning and context. This section experiments with letting the synthesizer see each subagent’s full



trajectory through ACs, while the synthesizer’s model stays
frozen.


**Datasets and Benchmarks.** We use the DeepMath-103K
dataset (He et al., 2025). It contains mathematical problems
ranked by difficulty from 1-10. We keep problems of difficulty 7 and above, and split them at random within each
difficulty band into train, dev and test. Qwen3.5-9B agents
with shell and Python tools solve each problem 3 times with
different sampling seeds. Synthesis primarily matters when
the agents disagree, so we focus on Mixed problems, where
one or two of the three runs are right ( _k_ = 1 or _k_ = 2),
and also report accuracy over all test problems. We evaluate
1,709 test problems, 1,124 of them Mixed. Our disjoint dev
set is 567 problems.


**Comparisons.** The synthesizer’s model in all cases (baselines and ours) is Qwen3.5-9B, kept frozen. The baselines
include majority vote, and textual synthesis: asking the 9B
model to think and then synthesize the answer from the
three runs, shown as full runs, as results with trajectory
summaries, or as results only. Each textual synthesis is sampled 5 times and we report the average. In AC synthesis,
we show the 9B model AC vectors of each run followed
by its final answer, and ask which agent is correct. Again,
the AC vectors are produced by an adapted Qwen3.5-2B
encoder with a 10 _×_ compression target. Training follows
Section 2, with a task phase in two steps: a reading step,
where the reader answers fixed questions about a single run
(e.g., “What did the run conclude from the result in turn _j_ ?”),
then a picking step trained on the correct agent’s label. We
report the average over the 6 orderings of the three runs (to
avoid order-dependent responses). We also give the frozen
9B the full runs as text with the same instruction (textual
pick). As a reference, we also train a LoRA adapter so the
9B model picks from the full runs as text.


**Results.** The results are shown in Figure 6. On Mixed
problems, AC synthesis picks a correct run 86.6% of the
time, versus 76.5% for textual synthesis from full runs,
76.6% from results and summaries, and 77.2% from results
only and 69.5% for majority vote. The gain is largest when
only one run is right ( _k_ = 1): AC synthesis reaches 71.5%
versus 52.6–57.3% for textual synthesis, and 12.2% for
majority vote. Even when the two wrong runs agree on
the same answer, AC synthesis finds the right run 73.7%
of the time versus 49.5–54.9% for textual synthesis and
naturally 0% for majority vote. This indicates that our ACs
communicate internal reasoning and that the reader can
select answers based on their correctness. With two right
runs ( _k_ = 2), AC synthesis reaches 94.2% versus 86.3–
88.5%. We also compare approaches by problem difficulty,
and find ACs to be consistently better: 88.4%, 83.1% and
88.4% for the 7–8, 8.5 and _≥_ 9 ranges, respectively, versus
at most 78.9%, 76.7% and 78.1% for textual synthesis. The

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



**(a) Quality**



Full Context No Context Text Compaction AC 10×

**(b) Cost to finish** **(c) Compaction time**



**(b) Cost to finish**



10






|32|Col2|Col3|Col4|37|Col6|Col7|Col8|Col9|38|Col11|Col12|
|---|---|---|---|---|---|---|---|---|---|---|---|
|25<br>32<br>21<br>|25<br>32<br>21<br>|25<br>32<br>21<br>|25<br>32<br>21<br>||29<br>30<br>**24**|29<br>30<br>**24**|29<br>30<br>**24**|29<br>30<br>**24**||||
|~~18~~||~~**18**~~||||||||||



Mean P50 P75
Continuation Difficulty





70


60


50


40







![](../images/source-p9-1.png)

Text AC
Compaction











8

6

4

2

0



40


20


0












|Col1|69|Col3|71|70|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|||63|||||||||||||
||||||||51|||54<br>|54<br>|54<br>|||
||||||||||||||||
||Co<br>  co|M<br> m<br>  m|ean<br> pac<br>  ple|C<br> tio<br>  te|C<br> tio<br>  te|nu<br>  es<br>    tas|P<br>atio<br>  um<br>    k|50<br>n D<br>  pti<br>     afte|i<br>  on<br>     r|i<br>  on<br>     r|y<br>   sul<br>       ut|P7<br>   ts. <br>       ; P|5<br> C<br>        50|onti<br>         and|



Majority Vote

Textual: Full Runs


**(a) By number of right runs**



Textual: Results + Summary

Textual: Results Only



AC (ours)

Reference: Full Runs + Reader LoRA


**(b) Mixed, by difficulty**



10 [3]


10 [2]


10 [1]


10 [0]



**(c) Synthesis time**


89.5 s
43.6 s


~~**1.5 s**~~
**30–60×**
**faster**





100


75


50


25


0


|Col1|Col2|Col3|Col4|Col5|Col6|Col7|98|89 86 88|Col10|Col11|94 9|94|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|~~**72**~~<br>77|~~**72**~~<br>77|~~**72**~~<br>77|~~**72**~~<br>77|~~**72**~~<br>77|~~**72**~~<br>77|~~**72**~~<br>77||89<br>86<br>88|89<br>86<br>88|89<br>86<br>88|||||||||||||||||
|53<br>57<br>57|53<br>57<br>57|53<br>57<br>57|53<br>57<br>57||||||||||||||||||||||||
|12|||||||||||||||||||||||||||



_k_ = 1

(n=376)



























90


80


70


60





















Textual    Ours









_k_ = 2

(n=748)



Mixed

(n=1,124)



Overall

(n=1,709)





Res. +

Sum.



AC







Full

Runs



(c) Seconds per synthesis decision on one RTX PRO 6000.



reading step accounts for 6.9 points of the Mixed result
(79.7% without it). Over all 1,709 evaluated problems,
AC synthesis reaches 74.4% versus 68.2–68.6% for textual
synthesis.


The reference picker, with a LoRA-tuned reader, reaches
88.3% on Mixed problems, 1.7 points above AC synthesis,
mostly on _k_ = 1. AC synthesis therefore gets most of the
way there while leaving the reader untouched.


AC synthesis is also much cheaper than textual synthesis, as
shown in Figure 6c. One AC synthesis takes 1.45 s on an
RTX PRO 6000, against 43.6 s for textual synthesis from
full runs and 89.5 s from results and summaries, 30–60 _×_
faster, since AC synthesis generates no reasoning. A textual
pick also generates no reasoning (2.4 s per pick), but reaches
only 65.3% on Mixed.


**Takeaway.** Synthesis from ACs beats every form of textual synthesis by about 10 points, which is significant, at
a fraction of the cost, without training the reader model.
We, however, still see a minor gap to reader adaptation
with full text context. One interesting observation is that a
reader can be turned into a decision model (Almeida, 2026;



|88|Col2|Col3|Col4|90|88|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|90|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|~~**88**~~|~~**88**~~|~~**88**~~|~~**88**~~||**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85||
|70<br>79<br>~~78~~<br>~~77~~|70<br>79<br>~~78~~<br>~~77~~|70<br>79<br>~~78~~<br>~~77~~|||73<br>74<br>77|73<br>74<br>77|73<br>74<br>77|73<br>74<br>77|73<br>74<br>77|||73<br>76<br>~~78~~<br>~~77~~|73<br>76<br>~~78~~<br>~~77~~|73<br>76<br>~~78~~<br>~~77~~|73<br>76<br>~~78~~<br>~~77~~|73<br>76<br>~~78~~<br>~~77~~|||
||||||~~67~~|~~67~~|||||||||||||
||7<br>(n=<br>   3 r<br>       ht.<br>I, <br> h|–8<br>63<br>    un<br> T<br> 2<br> er|9<br>    s<br>h<br> 0<br> e|)<br>    th<br>e<br> 2<br> a|a<br> re<br> 6; <br>|t<br> a<br> <br>|(n<br>     ar<br> d<br> M<br> i|8<br>=<br>     e<br> e<br> i<br> s|.5<br>37<br>     r<br> r<br> cr<br> ti|9<br>     ig<br> is<br> o<br> n|)<br>     h<br>  f<br> s<br> g|t;<br>  ro<br> o<br>|(<br>      M<br>  z<br> ft,<br>  e|n<br>      i<br>  e<br> <br>  t|≥<br>=<br>      x<br>  n<br> 2<br>  h|9<br>10<br>      ed<br>  in<br> 0<br>  o|6<br> <br> <br> 2<br>  d|)<br>      is<br>   ev<br> 6;<br>  s|


verifier or judge (Cobbe et al., 2021; Lightman et al., 2023;
Zhang et al., 2025c; Zheng et al., 2023).


**3.5** **Training and Ablations**


**Overview.** This section studies how to train ACs and which
design choices matter most. We consider a controlled HotpotQA setting where the gold documents are randomly
placed among the top-20 BM25 results, which removes
retrieval errors as a confounding variable. We study several
design choices: whether general reconstruction precedes
task-specific tuning, whether the reader is adapted or fully
frozen, and how much the encoder size matters.


**Setup.** The reader is Qwen3-4B-Instruct-2507, which allows us to study all write modes, as it is a pure attention
model and thus supports All-Layer KVs. We report accuracy on 200 dev questions. For the reader-adaptation
ablation (Figure 7b), we train on about 90k questions instead (11,200 steps, one pass) and report accuracy on 1,000
dev questions; the text + LoRA reference is trained on the

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



same questions. The full recipe follows Section 2: 2,000
reconstruction steps on FineWeb-Edu (Penedo et al., 2024),
then 4,000 task steps on HotpotQA training questions, each
step on a batch of 8 examples. TTFT timings are for one
request on one RTX PRO 6000. We compare against the
reader given the same 20 documents as text, both untuned
and tuned with a LoRA trained on the same questions. Note
that unlike in Section 3.1, ACs and text always use the same
documents, meaning that this setting does not exercise our
advantage of being able to pass additional information with
fewer tokens. The default encoder is an adapted copy of the
reader, and the AC compression target is fixed at 10 _×_ . For
the encoder-size ablation, Qwen3-0.6B and Qwen3-1.7B
encoders write Input Embeddings.


**Results.** _Reconstruction_ _first_ (Figure 7a). With the full
recipe, all three write modes reach 68.5%. This is 15.5
points above the untuned reader on text (53.0%) and 2 points
below the reader with its own adapter on text (70.5%), while
reading 10 _×_ fewer tokens. Reconstruction is necessary for
Input Embeddings and Hidden Residuals: trained on the task
from scratch, they stall near 21%, close to the no-context
floor. All-Layer KVs learn the task without it (67.0%).


_Reader_ _adaptation_ (Figure 7b). Freezing the reader’s
adapter, so that only the encoder learns, isolates the value
of adapting the model. We find that with enough data, the
encoder alone suffices. Trained on about 90k questions with
the reader fully frozen, All-Layer KVs (trained from scratch,
as they do not need reconstruction) reach 75.2% and Hidden
Residuals 73.8%, against 75.7% for text with a reader LoRA
trained on the same questions. Input Embeddings are the
exception: with a frozen reader, their reconstruction already
stalls (held-out NLL of 2.3, versus 0.05 with the reader
trained), and task accuracy stays near 20%, the no-context
floor. That run was stopped after about 52k questions. With
the reader trained, Input Embeddings reach 73.5%.


_Encoder size_ (Figure 7c). Smaller encoders trade accuracy
for speed: the 0.6B and 1.7B encoders reach 60.0% and
66.0%, against 68.5% for the 4B, all above the untuned
reader on text. Their accuracy was still slowly rising when
training ended.


_Time_ _to_ _first_ _token_ (Figure 7d). ACs shorten the reader’s

prefill but pay for an encoder pass. With the 0.6B and 1.7B
encoders, ACs reach the first token in 48 and 65 ms, against
81 ms for text. A 4B encoder is slower than text at this short
context (114–117 ms for every write mode). Note that the
1 _._ 9 _×_ speedup of Section 3.1 comes from an encoder smaller
than the reader and ten times more documents. When the
documents are turned into ACs in advance, as in corpus
compression, All-Layer KVs reach the first token in 26 ms.


**Takeaway.** Reconstruction before task training is necessary
for Input Embeddings and Hidden Residuals. With enough



task data, the reader can stay fully frozen: All-Layer KVs
come within 0.5 points of a reader LoRA on text, and Hidden
Residuals within 1.9 points, while Input Embeddings need
the reader adapted. The encoder size then sets the tradeoff between accuracy and speed for the same amount of
training.


**4** **RELATED WORK**


**Harness design and harness/model co-design.** Automated
harness design keeps the model fixed and searches over
agent code or workflows (Hu et al., 2025; Zhang et al.,
2025b;a; Lee et al., 2026) or over prompts (Agrawal et al.,
2026); Tressoir unifies online, offline and human-in-theloop design and evolution of multi-agent systems (Ngom
et al., 2026). Agent post-training instead fine-tunes or RLtrains the model inside a given harness (Chen et al., 2023;
Pan et al., 2025; Jin et al., 2025). Joint methods alternate
weight updates with harness search (Kim et al., 2026) or optimize weights and prompts together (Soylu et al., 2024; Bo
et al., 2026). All of these change code, prompts or weights
but keep the token interface. ACs add AC encoders and
write modes to this design space and are complementary;
our reader model can also take a LoRA adapter.


**Multimodal and structured-data encoders.** Multimodal
models (Li et al., 2023; Liu et al., 2023a) and models for
graphs, tables, point clouds and molecules (Perozzi et al.,
2024; Su et al., 2024; Xu et al., 2024; Liu et al., 2023b)
connect a side encoder to the language model for each input
modality. Most write the encoder’s outputs to the input embeddings; Flamingo instead adds gated cross-attention layers (Alayrac et al., 2022), and Qwen3-VL also adds visual
features to the hidden states of the first three LLM layers
(Bai et al., 2025), similar to Hidden Residuals. ACs apply
this mechanism to the harness’s own data, with encoders
declared by the harness.


**Compressing context into latent values.** Context compressors train a model to turn text into a few tokens, vectors
or per-layer keys and values that it then conditions on (Mu
et al., 2023; Ge et al., 2024; Zhang et al., 2025d), or to read
a small encoder’s output through cross-attention (Yen et al.,
2024). Closest to our experiments are xRAG, which maps a
retriever’s embedding of each document into the model as
one token (Cheng et al., 2024), as in our retrieval QA setting,
and LLoCO, which compresses long contexts offline and
adds in-domain LoRA fine-tuning (Tan et al., 2024), as in
corpus compression. Each method fixes the encoder, what
it compresses and where the result is written; with ACs, the
harness makes these choices at any turn.


**Trained,** **fitted** **and** **evicted** **KV** **caches.** Prefix-Tuning,
Cartridges and Attention Matching learn or fit compact
KVs for a fixed task or document (Li & Liang, 2021;

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**





**(a) Reconstruction frst?**



80


60


40


20



**(c) Encoder size**
80



**(d) Time to first token**



80



**(b) Train the reader?**





|48 ms|Load Encode Reader pre|efill|
|---|---|---|
|**65 m**|**s**<br>**115 ms**<br>**117 ms**<br>**114 ms**<br>1 ms<br><br>Reader pr|fll|
||||
||||
||||
|**26 ms**|**26 ms**|**26 ms**|
|<br>8|<br>8|<br>8|


0 100 200
ms, one request





60


40


20


0



![](../images/source-p11-1.png)

0 2000 4000
Training steps



![](../images/source-p11-2.png)

0 2000 4000
Training steps



Input, 0.6B enc.

Input, 1.7B enc.

Input, 4B enc.

Resid., 4B enc.

KVs, 4B enc.

KVs, precomputed

Text (+ LoRA)





![](../images/source-p11-3.png)



0



0 4k 8k 11.2k
Training steps (~90k questions)



60


40


20


0



_Figure 7._ Training and ablations on controlled HotpotQA (200 dev questions, gold documents in the top 20; Qwen3-4B-Instruct-2507

reader). (a) Reconstruction first vs. task training from scratch. (b) Reader trained vs. frozen, trained on about 90k questions (1,000 dev
questions; the text + LoRA curve is trained on the same questions). (c) Input-Embedding encoder sizes. (d) Time to first token, one
request.



Eyuboglu et al., 2025; Zweiger et al., 2026). All-Layer KVs
include this case (our corpus compression experiment refines the Attention Matching fit by gradient descent) and
add KVs computed online by AC encoders. Methods that
shrink an existing cache by evicting entries (Zhang et al.,
2023; Li et al., 2024; Kim et al., 2025) are orthogonal.


**Latent** **communication** **between** **agents.** Latent multiagent methods replace text messages between models with
expected output embeddings (Pham et al., 2024), KV caches
(Fu et al., 2026; Shi et al., 2026; Zou et al., 2026), last-layer
hidden states (Du et al., 2026) or latent thoughts extracted
from agent states (Zheng et al., 2025), all derived from the
sender’s internal states. In our multi-agent experiment, a
harness-declared AC encoder instead reads each subagent’s
full trajectory, so the subagents run unchanged.


**Context** **management** **in** **agents.** Long-horizon agents
often summarize their history as it grows, which can lose
critical details. Context-Folding and AgentFold train agents
to fold completed sub-tasks into a condensed record (Sun
et al., 2025; Ye et al., 2025), ACON optimizes compression
guidelines (Kang et al., 2026), and MEM1 trains agents to
keep a compact internal state (Zhou et al., 2025). These
methods improve what the agent keeps in its context; ACs
change how it is represented, and the two compose.


**5** **CONCLUSION**


In conclusion, we argued that harness/model co-design
should extend to the architectural level, allowing a harness to communicate with a model beyond its native token channel. ACs let the harness program encoders that
turn arbitrary information into latent values written as input
embeddings, hidden residuals, or KV pairs. Our method
remains compatible with the completions API and applies



to any harness. Across four workloads, ACs make visible
information that harnesses currently discard, be it retrieval
results, long-context documents, compactions or subagent
trajectories, while keeping the model itself frozen. We also
provide insights for training ACs with each write mode, including when the model itself can stay frozen, and judging
accuracy/efficiency tradeoffs.


**REFERENCES**


Adams, L., Busch, F., Han, T., Excoffier, J.-B., Ortala, M.,

Loser,¨ A., Aerts, H. J. W. L., Kather, J. N., Truhn, D.,
and Bressem, K. LongHealth: A Question Answering
Benchmark with Long Clinical Documents. _Journal_
_of_ _Healthcare_ _Informatics_ _Research_, 9:280–296, 2025.
doi: 10.1007/s41666-025-00204-w. URL [https://](https://arxiv.org/abs/2401.14490)
[arxiv.org/abs/2401.14490.](https://arxiv.org/abs/2401.14490)


Agrawal, L. A., Tan, S., Soylu, D., Ziems, N., Khare, R.,

Opsahl-Ong, K., Singhvi, A., Shandilya, H., Ryan, M. J.,
Jiang, M., Potts, C., Sen, K., Dimakis, A. G., Stoica, I.,
Klein, D., Zaharia, M., and Khattab, O. GEPA: Reflective
Prompt Evolution Can Outperform Reinforcement Learning. In _International Conference on Learning Represen-_
_tations_ _(ICLR)_, 2026. URL [https://arxiv.org/](https://arxiv.org/abs/2507.19457)
[abs/2507.19457.](https://arxiv.org/abs/2507.19457)


Alayrac, J.-B., Donahue, J., Luc, P., Miech, A., Barr,

I., Hasson, Y., Lenc, K., Mensch, A., Millican, K.,
Reynolds, M., Ring, R., Rutherford, E., Cabi, S., Han,
T., Gong, Z., Samangooei, S., Monteiro, M., Menick, J.,
Borgeaud, S., Brock, A., Nematzadeh, A., Sharifzadeh,
S., Binkowski, M., Barreira, R., Vinyals, O., Zisserman,
A., and Simonyan, K. Flamingo: a Visual Language
Model for Few-Shot Learning. In _Advances_ _in_ _Neural_

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



_Information Processing Systems (NeurIPS)_, 2022. URL
[https://arxiv.org/abs/2204.14198.](https://arxiv.org/abs/2204.14198)


Almeida, D. Introducing System One Models & Jev.
[TypeSafe AI blog, https://typesafe.ai/blog/](https://typesafe.ai/blog/introducing-system-one-models-and-jev)
[introducing-system-one-models-and-jev,](https://typesafe.ai/blog/introducing-system-one-models-and-jev)
2026.


Bai, S., Cai, Y., Chen, R., Chen, K., Chen, X., Cheng, Z.,

Deng, L., Ding, W., Gao, C., Ge, C., Ge, W., Guo, Z.,
Huang, Q., Huang, J., Huang, F., Hui, B., Jiang, S., Li,
Z., Li, M., Li, M., Li, K., Lin, Z., Lin, J., Liu, X., Liu,
J., Liu, C., Liu, Y., Liu, D., Liu, S., Lu, D., Luo, R., Lv,
C., Men, R., Meng, L., Ren, X., Ren, X., Song, S., Sun,
Y., Tang, J., Tu, J., Wan, J., Wang, P., Wang, P., Wang,

Q., Wang, Y., Xie, T., Xu, Y., Xu, H., Xu, J., Yang, Z.,
Yang, M., Yang, J., Yang, A., Yu, B., Zhang, F., Zhang,

H., Zhang, X., Zheng, B., Zhong, H., Zhou, J., Zhou,
F., Zhou, J., Zhu, Y., and Zhu, K. Qwen3-VL Technical
Report. arXiv preprint arXiv:2511.21631, 2025. URL
[https://arxiv.org/abs/2511.21631.](https://arxiv.org/abs/2511.21631)


Bo, X., Li, R., Sun, Z., Dai, Q., Zhang, Z., Tian, Z., Chen,

X., and Dong, Z. Prompt and Parameter Co-Optimization
for Large Language Models. In _International_ _Confer-_
_ence on Learning Representations (ICLR)_, 2026. URL
[https://arxiv.org/abs/2509.24245.](https://arxiv.org/abs/2509.24245)


Bogomolov, E., Eliseeva, A., Galimzyanov, T., Glukhov,

E., Shapkin, A., Tigina, M., Golubev, Y., Kovrigin, A.,
van Deursen, A., Izadi, M., and Bryksin, T. Long Code
Arena: a Set of Benchmarks for Long-Context Code
Models. arXiv preprint arXiv:2406.11612, 2024. URL
[https://arxiv.org/abs/2406.11612.](https://arxiv.org/abs/2406.11612)


Chen, B., Shu, C., Shareghi, E., Collier, N., Narasimhan,

K., and Yao, S. FireAct: Toward Language Agent Finetuning. arXiv preprint arXiv:2310.05915, 2023. URL
[https://arxiv.org/abs/2310.05915.](https://arxiv.org/abs/2310.05915)


Cheng, X., Wang, X., Zhang, X., Ge, T., Chen, S.-Q.,

Wei, F., Zhang, H., and Zhao, D. xRAG: Extreme Context Compression for Retrieval-augmented Generation
with One Token. In _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_ _(NeurIPS)_, 2024. URL [https:](https://arxiv.org/abs/2405.13792)
[//arxiv.org/abs/2405.13792.](https://arxiv.org/abs/2405.13792)


Chu, Y., Xu, J., Yang, Q., Wei, H., Wei, X., Guo, Z.,

Leng, Y., Lv, Y., He, J., Lin, J., Zhou, C., and Zhou,
J. Qwen2-Audio Technical Report. arXiv preprint
arXiv:2407.10759, 2024. URL [https://arxiv.](https://arxiv.org/abs/2407.10759)
[org/abs/2407.10759.](https://arxiv.org/abs/2407.10759)


Cobbe, K., Kosaraju, V., Bavarian, M., Chen, M., Jun,

H., Kaiser, L., Plappert, M., Tworek, J., Hilton, J.,
Nakano, R., Hesse, C., and Schulman, J. Training Verifiers to Solve Math Word Problems. arXiv preprint



arXiv:2110.14168, 2021. URL [https://arxiv.](https://arxiv.org/abs/2110.14168)
[org/abs/2110.14168.](https://arxiv.org/abs/2110.14168)


Dong, H., Xiong, W., Goyal, D., Zhang, Y., Chow, W., Pan,

R., Diao, S., Zhang, J., Shum, K., and Zhang, T. RAFT:
Reward rAnked FineTuning for Generative Foundation
Model Alignment. _Transactions on Machine Learning_
_Research_, 2023. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2304.06767)
[2304.06767.](https://arxiv.org/abs/2304.06767)


Dosovitskiy, A., Beyer, L., Kolesnikov, A., Weissenborn,

D., Zhai, X., Unterthiner, T., Dehghani, M., Minderer, M.,
Heigold, G., Gelly, S., Uszkoreit, J., and Houlsby, N. An
Image is Worth 16x16 Words: Transformers for Image
Recognition at Scale. In _International_ _Conference_ _on_
_Learning Representations (ICLR)_, 2021. [URL https:](https://arxiv.org/abs/2010.11929)
[//arxiv.org/abs/2010.11929.](https://arxiv.org/abs/2010.11929)


Du, Z., Wang, R., Bai, H., Cao, Z., Zhu, X., Cheng, Y.,

Zheng, B., Chen, W., and Ying, H. Enabling Agents
to Communicate Entirely in Latent Space. In _Annual_
_Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguis-_
_tics (ACL)_, 2026. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2511.09149)
[2511.09149.](https://arxiv.org/abs/2511.09149)


Eyuboglu, S., Ehrlich, R., Arora, S., Guha, N., Zinsley,

D., Liu, E., Tennien, W., Rudra, A., Zou, J., Mirhoseini, A., and Re, C. Cartridges: Lightweight and
general-purpose long context representations via selfstudy. arXiv preprint arXiv:2506.06266, 2025. URL
[https://arxiv.org/abs/2506.06266.](https://arxiv.org/abs/2506.06266)


Fu, T., Min, Z., Zhang, H., Yan, J., Dai, G., Ouyang, W., and

Wang, Y. Cache-to-Cache: Direct Semantic Communication Between Large Language Models. In _International_
_Conference on Learning Representations (ICLR)_, 2026.
[URL https://arxiv.org/abs/2510.03215.](https://arxiv.org/abs/2510.03215)


Ge, T., Hu, J., Wang, L., Wang, X., Chen, S.-Q., and Wei,

F. In-context Autoencoder for Context Compression in a
Large Language Model. In _International Conference on_
_Learning Representations (ICLR)_, 2024. [URL https:](https://arxiv.org/abs/2307.06945)
[//arxiv.org/abs/2307.06945.](https://arxiv.org/abs/2307.06945)


Google. Decisions API. Gemini API documen[tation, https://aistudio.google.com/docs/](https://aistudio.google.com/docs/decisions-api)
[decisions-api, 2026.](https://aistudio.google.com/docs/decisions-api)


Gulcehre, C., Paine, T. L., Srinivasan, S., Konyushkova, K.,

Weerts, L., Sharma, A., Siddhant, A., Ahern, A., Wang,
M., Gu, C., Macherey, W., Doucet, A., Firat, O., and
de Freitas, N. Reinforced Self-Training (ReST) for Language Modeling. arXiv preprint arXiv:2308.08998, 2023.
[URL https://arxiv.org/abs/2308.08998.](https://arxiv.org/abs/2308.08998)


He, Z., Liang, T., Xu, J., Liu, Q., Chen, X., Wang, Y.,

Song, L., Yu, D., Liang, Z., Wang, W., Zhang, Z., Wang,

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



R., Tu, Z., Mi, H., and Yu, D. DeepMath-103K: A
Large-Scale, Challenging, Decontaminated, and Verifiable Mathematical Dataset for Advancing Reasoning.
arXiv preprint arXiv:2504.11456, 2025. [URL https:](https://arxiv.org/abs/2504.11456)
[//arxiv.org/abs/2504.11456.](https://arxiv.org/abs/2504.11456)


Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang,

S., Wang, L., and Chen, W. LoRA: Low-Rank Adaptation of Large Language Models. In _International Confer-_
_ence on Learning Representations (ICLR)_, 2022. URL
[https://arxiv.org/abs/2106.09685.](https://arxiv.org/abs/2106.09685)


Hu, S., Lu, C., and Clune, J. Automated Design of Agen
tic Systems. In _International_ _Conference_ _on_ _Learning_
_Representations (ICLR)_, 2025. [URL https://arxiv.](https://arxiv.org/abs/2408.08435)
[org/abs/2408.08435.](https://arxiv.org/abs/2408.08435)


Jin, B., Zeng, H., Yue, Z., Yoon, J., Arik, S., Wang, D.,

Zamani, H., and Han, J. Search-R1: Training LLMs to
Reason and Leverage Search Engines with Reinforcement
Learning. arXiv preprint arXiv:2503.09516, 2025. URL
[https://arxiv.org/abs/2503.09516.](https://arxiv.org/abs/2503.09516)


Kang, M., Chen, W.-N., Han, D., Inan, H. A., Wutschitz,

L., Chen, Y., Sim, R., and Rajmohan, S. ACON: Optimizing Context Compression for Long-horizon LLM
Agents. In _Proceedings of the 43rd International Con-_
_ference_ _on_ _Machine_ _Learning_ _(ICML)_, 2026. URL
[https://arxiv.org/abs/2510.00615.](https://arxiv.org/abs/2510.00615)


Kim, H., Lee, Y., Lee, G., Finn, C., and Lee, K. WHALE:

A Simple Recipe for Joint Harness-Weight Optimization.
arXiv preprint arXiv:2609.00196, 2026. [URL https:](https://arxiv.org/abs/2609.00196)
[//arxiv.org/abs/2609.00196.](https://arxiv.org/abs/2609.00196)


Kim, J.-H., Kim, J., Kwon, S., Lee, J. W., Yun, S., and Song,

H. O. KVzip: Query-Agnostic KV Cache Compression
with Context Reconstruction. In _Advances_ _in_ _Neural_
_Information Processing Systems (NeurIPS)_, 2025. URL
[https://arxiv.org/abs/2505.23416.](https://arxiv.org/abs/2505.23416)


Kwon, W., Li, Z., Zhuang, S., Sheng, Y., Zheng, L., Yu,

C. H., Gonzalez, J. E., Zhang, H., and Stoica, I. Efficient
Memory Management for Large Language Model Serving with PagedAttention. In _Proceedings of the 29th Sym-_
_posium on Operating Systems Principles (SOSP)_, 2023.
[URL https://arxiv.org/abs/2309.06180.](https://arxiv.org/abs/2309.06180)


Lee, Y., Nair, R., Zhang, Q., Lee, K., Khattab, O., and Finn,

C. Meta-Harness: End-to-End Optimization of Model
Harnesses. arXiv preprint arXiv:2603.28052, 2026. URL
[https://arxiv.org/abs/2603.28052.](https://arxiv.org/abs/2603.28052)


Li, J., Li, D., Savarese, S., and Hoi, S. BLIP-2: Bootstrap
ping Language-Image Pre-training with Frozen Image
Encoders and Large Language Models. In _International_
_Conference on Machine Learning (ICML)_, 2023. URL
[https://arxiv.org/abs/2301.12597.](https://arxiv.org/abs/2301.12597)



Li, X. L. and Liang, P. Prefix-Tuning: Optimizing Con
tinuous Prompts for Generation. In _Proceedings of the_
_59th_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computa-_
_tional Linguistics and the 11th International Joint Con-_
_ference on Natural Language Processing (ACL-IJCNLP)_,
pp. 4582–4597, 2021. [URL https://arxiv.org/](https://arxiv.org/abs/2101.00190)
[abs/2101.00190.](https://arxiv.org/abs/2101.00190)


Li, Y., Huang, Y., Yang, B., Venkitesh, B., Locatelli, A.,

Ye, H., Cai, T., Lewis, P., and Chen, D. SnapKV: LLM

Knows What You are Looking for Before Generation.
In _Advances in Neural Information Processing Systems_
_(NeurIPS)_, 2024. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2404.14469)

[2404.14469.](https://arxiv.org/abs/2404.14469)


Lightman, H., Kosaraju, V., Burda, Y., Edwards, H.,

Baker, B., Lee, T., Leike, J., Schulman, J., Sutskever,
I., and Cobbe, K. Let’s Verify Step by Step. arXiv
preprint arXiv:2305.20050, 2023. URL [https://](https://arxiv.org/abs/2305.20050)
[arxiv.org/abs/2305.20050.](https://arxiv.org/abs/2305.20050)


Liu, H., Li, C., Wu, Q., and Lee, Y. J. Visual Instruction

Tuning. In _Advances_ _in_ _Neural_ _Information_ _Process-_
_ing Systems (NeurIPS)_, 2023a. [URL https://arxiv.](https://arxiv.org/abs/2304.08485)
[org/abs/2304.08485.](https://arxiv.org/abs/2304.08485)


Liu, Z., Li, S., Luo, Y., Fei, H., Cao, Y., Kawaguchi,

K., Wang, X., and Chua, T.-S. MolCA: Molecular
Graph-Language Modeling with Cross-Modal Projector
and Uni-Modal Adapter. In _Proceedings_ _of_ _the_ _2023_
_Conference on Empirical Methods in Natural Language_
_Processing_, pp. 15623–15638, 2023b. URL [https:](https://arxiv.org/abs/2310.12798)
[//arxiv.org/abs/2310.12798.](https://arxiv.org/abs/2310.12798)


Microsoft. Deploy and use Microsoft-Decision1.1 in Microsoft Foundry. Microsoft Learn,
[https://learn.microsoft.com/en-us/](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision)

[azure/foundry/foundry-models/how-to/](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision)
[use-foundry-models-microsoft-decision,](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision)
2026.


Mu, J., Li, X. L., and Goodman, N. Learning to Compress

Prompts with Gist Tokens. In _Advances_ _in_ _Neural_ _In-_
_formation_ _Processing_ _Systems_ _(NeurIPS)_, 2023. URL
[https://arxiv.org/abs/2304.08467.](https://arxiv.org/abs/2304.08467)


Ngom, A. L., Wu, Z., Mohoney, J., Moore, J., Zhang,

A., Madden, S., and Kraska, T. Tressoir: Unifying Online, Offline, and HIL Design and Evolution of
Multi-Agent Systems via Interpretable Blueprints. In
_Proceedings_ _of_ _the_ _ACM_ _Conference_ _on_ _AI_ _and_ _Agen-_
_tic_ _Systems_ _(CAIS)_, pp. 46–60, 2026. doi: 10.1145/
3786335.3813143. URL [https://doi.org/10.](https://doi.org/10.1145/3786335.3813143)
[1145/3786335.3813143.](https://doi.org/10.1145/3786335.3813143)


OpenAI. Decisions. OpenAI API documentation, [https://developers.openai.com/api/](https://developers.openai.com/api/docs/guides/decisions)
[docs/guides/decisions, 2026.](https://developers.openai.com/api/docs/guides/decisions)

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



Pan, J., Wang, X., Neubig, G., Jaitly, N., Ji, H., Suhr, A., and

Zhang, Y. Training Software Engineering Agents and Verifiers with SWE-Gym. In _Proceedings of the 42nd Inter-_
_national Conference on Machine Learning (ICML)_, 2025.
[URL https://arxiv.org/abs/2412.21139.](https://arxiv.org/abs/2412.21139)


Penedo, G., Kydl´ıcek,ˇ H., Ben Allal, L., Lozhkov, A.,

Mitchell, M., Raffel, C., von Werra, L., and Wolf, T.
The FineWeb Datasets: Decanting the Web for the Finest
Text Data at Scale. In _Advances_ _in_ _Neural_ _Informa-_
_tion Processing Systems (NeurIPS), Datasets and Bench-_
_marks_ _Track_, 2024. URL [https://arxiv.org/](https://arxiv.org/abs/2406.17557)
[abs/2406.17557.](https://arxiv.org/abs/2406.17557)


Perozzi, B., Fatemi, B., Zelle, D., Tsitsulin, A., Kazemi,

M., Al-Rfou, R., and Halcrow, J. Let Your Graph
Do the Talking: Encoding Structured Data for LLMs.
arXiv preprint arXiv:2402.05862, 2024. [URL https:](https://arxiv.org/abs/2402.05862)
[//arxiv.org/abs/2402.05862.](https://arxiv.org/abs/2402.05862)


Pham, C., Liu, B., Yang, Y., Chen, Z., Liu, T., Yuan, J.,

Plummer, B. A., Wang, Z., and Yang, H. Let Models Speak Ciphers: Multiagent Debate through Embeddings. In _International Conference on Learning Represen-_
_tations_ _(ICLR)_, 2024. URL [https://arxiv.org/](https://arxiv.org/abs/2310.06272)
[abs/2310.06272.](https://arxiv.org/abs/2310.06272)


Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey,

C., and Sutskever, I. Robust Speech Recognition
via Large-Scale Weak Supervision. In _International_
_Conference_ _on_ _Machine_ _Learning_ _(ICML)_, pp. 28492–
28518, 2023. URL [https://arxiv.org/abs/](https://arxiv.org/abs/2212.04356)
[2212.04356.](https://arxiv.org/abs/2212.04356)


Robertson, S. and Zaragoza, H. The Probabilistic Relevance

Framework: BM25 and Beyond. _Foundations and Trends_
_in Information Retrieval_, 3(4):333–389, 2009.


Shao, Z., Wang, P., Zhu, Q., Xu, R., Song, J., Bi, X.,

Zhang, H., Zhang, M., Li, Y. K., Wu, Y., and Guo,
D. DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models. arXiv
preprint arXiv:2402.03300, 2024. URL [https://](https://arxiv.org/abs/2402.03300)
[arxiv.org/abs/2402.03300.](https://arxiv.org/abs/2402.03300)


Shi, X., Chiesa, M., Maguire, G. Q., and Kostic, D. KV
Comm: Enabling Efficient LLM Communication through
Selective KV Sharing. In _International Conference on_
_Learning Representations (ICLR)_, 2026. [URL https:](https://arxiv.org/abs/2510.03346)
[//arxiv.org/abs/2510.03346.](https://arxiv.org/abs/2510.03346)


Soylu, D., Potts, C., and Khattab, O. Fine-Tuning and

Prompt Optimization: Two Great Steps that Work Better Together. In _Proceedings_ _of_ _the_ _2024_ _Conference_
_on Empirical Methods in Natural Language Processing_
_(EMNLP)_, 2024. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2407.10930)

[2407.10930.](https://arxiv.org/abs/2407.10930)



Su, A., Wang, A., Ye, C., Zhou, C., Zhang, G., Chen, G.,

Zhu, G., Wang, H., Xu, H., Chen, H., Li, H., Lan, H.,
Tian, J., Yuan, J., Zhao, J., Zhou, J., Shou, K., Zha,
L., Long, L., Li, L., Wu, P., Zhang, Q., Huang, Q.,
Yang, S., Zhang, T., Ye, W., Zhu, W., Hu, X., Gu, X.,

Sun, X., Li, X., Yang, Y., and Xiao, Z. TableGPT2:
A Large Multimodal Model with Tabular Data Integration. arXiv preprint arXiv:2411.02059, 2024. URL
[https://arxiv.org/abs/2411.02059.](https://arxiv.org/abs/2411.02059)


Sun, W., Lu, M., Ling, Z., Liu, K., Yao, X., Yang, Y., and

Chen, J. Scaling Long-Horizon LLM Agent via ContextFolding. arXiv preprint arXiv:2510.11967, 2025. URL
[https://arxiv.org/abs/2510.11967.](https://arxiv.org/abs/2510.11967)


Tan, S., Li, X., Patil, S., Wu, Z., Zhang, T., Keutzer, K.,

Gonzalez, J. E., and Popa, R. A. LLoCO: Learning Long
Contexts Offline. In _Proceedings of the 2024 Conference_
_on Empirical Methods in Natural Language Processing_
_(EMNLP)_, 2024. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2404.07979)

[2404.07979.](https://arxiv.org/abs/2404.07979)


Xu, J., Guo, Z., He, J., Hu, H., He, T., Bai, S., Chen,

K., Wang, J., Fan, Y., Dang, K., Zhang, B., Wang,
X., Chu, Y., and Lin, J. Qwen2.5-Omni Technical Report. arXiv preprint arXiv:2503.20215, 2025. URL
[https://arxiv.org/abs/2503.20215.](https://arxiv.org/abs/2503.20215)


Xu, R., Wang, X., Wang, T., Chen, Y., Pang, J., and Lin,

D. PointLLM: Empowering Large Language Models
to Understand Point Clouds. In _European_ _Conference_
_on_ _Computer_ _Vision_ _(ECCV)_, 2024. URL [https://](https://arxiv.org/abs/2308.16911)
[arxiv.org/abs/2308.16911.](https://arxiv.org/abs/2308.16911)


Yang, A., Li, A., Yang, B., Zhang, B., Hui, B., Zheng, B.,

Yu, B., Gao, C., Huang, C., Lv, C., Zheng, C., Liu, D.,

Zhou, F., Huang, F., Hu, F., Ge, H., Wei, H., Lin, H., Tang,
J., Yang, J., Tu, J., Zhang, J., Yang, J., Yang, J., Zhou,
J., Zhou, J., Lin, J., Dang, K., Bao, K., Yang, K., Yu, L.,
Deng, L., Li, M., Xue, M., Li, M., Zhang, P., Wang, P.,
Zhu, Q., Men, R., Gao, R., Liu, S., Luo, S., Li, T., Tang,
T., Yin, W., Ren, X., Wang, X., Zhang, X., Ren, X., Fan,
Y., Su, Y., Zhang, Y., Zhang, Y., Wan, Y., Liu, Y., Wang,

Z., Cui, Z., Zhang, Z., Zhou, Z., and Qiu, Z. Qwen3 Technical Report. arXiv preprint arXiv:2505.09388, 2025a.
[URL https://arxiv.org/abs/2505.09388.](https://arxiv.org/abs/2505.09388)


Yang, J., Lieret, K., Jimenez, C. E., Wettig, A., Khand
pur, K., Zhang, Y., Hui, B., Press, O., Schmidt, L.,
and Yang, D. SWE-smith: Scaling Data for Software
Engineering Agents. In _Advances_ _in_ _Neural_ _Informa-_
_tion Processing Systems (NeurIPS), Datasets and Bench-_
_marks_ _Track_, 2025b. URL [https://arxiv.org/](https://arxiv.org/abs/2504.21798)
[abs/2504.21798.](https://arxiv.org/abs/2504.21798)


Yang, Z., Qi, P., Zhang, S., Bengio, Y., Cohen, W. W.,

Salakhutdinov, R., and Manning, C. D. HotpotQA: A

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**



Dataset for Diverse, Explainable Multi-hop Question
Answering. In _Proceedings_ _of_ _the_ _2018_ _Conference_
_on_ _Empirical_ _Methods_ _in_ _Natural_ _Language_ _Process-_
_ing_ _(EMNLP)_, pp. 2369–2380, 2018. URL [https:](https://arxiv.org/abs/1809.09600)
[//arxiv.org/abs/1809.09600.](https://arxiv.org/abs/1809.09600)


Ye, R., Zhang, Z., Li, K., Yin, H., Tao, Z., Zhao, Y., Su,

L., Zhang, L., Qiao, Z., Wang, X., Xie, P., Huang, F.,
Chen, S., Zhou, J., and Jiang, Y. AgentFold: LongHorizon Web Agents with Proactive Context Management. arXiv preprint arXiv:2510.24699, 2025. URL
[https://arxiv.org/abs/2510.24699.](https://arxiv.org/abs/2510.24699)


Yen, H., Gao, T., and Chen, D. Long-Context Language

Modeling with Parallel Context Encoding. In _Proceed-_
_ings of the 62nd Annual Meeting of the Association for_
_Computational Linguistics (ACL)_, 2024. [URL https:](https://arxiv.org/abs/2402.16617)
[//arxiv.org/abs/2402.16617.](https://arxiv.org/abs/2402.16617)


Yuan, Z., Yuan, H., Li, C., Dong, G., Lu, K., Tan, C.,

Zhou, C., and Zhou, J. Scaling Relationship on Learning Mathematical Reasoning with Large Language Models. arXiv preprint arXiv:2308.01825, 2023. URL
[https://arxiv.org/abs/2308.01825.](https://arxiv.org/abs/2308.01825)


Zelikman, E., Wu, Y., Mu, J., and Goodman, N. D.

STaR: Bootstrapping Reasoning With Reasoning. In
_Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_
_(NeurIPS)_, 2022. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2203.14465)

[2203.14465.](https://arxiv.org/abs/2203.14465)


Zhang, J., Hu, S., Lu, C., Lange, R., and Clune, J. Dar
win Godel¨ Machine: Open-Ended Evolution of SelfImproving Agents. arXiv preprint arXiv:2505.22954,
2025a. URL [https://arxiv.org/abs/2505.](https://arxiv.org/abs/2505.22954)
[22954.](https://arxiv.org/abs/2505.22954)


Zhang, J., Xiang, J., Yu, Z., Teng, F., Chen, X., Chen, J.,

Zhuge, M., Cheng, X., Hong, S., Wang, J., Zheng, B.,
Liu, B., Luo, Y., and Wu, C. AFlow: Automating Agentic
Workflow Generation. In _International_ _Conference_ _on_
_Learning Representations (ICLR)_, 2025b. [URL https:](https://arxiv.org/abs/2410.10762)
[//arxiv.org/abs/2410.10762.](https://arxiv.org/abs/2410.10762)


Zhang, L., Hosseini, A., Bansal, H., Kazemi, M., Kumar, A.,

and Agarwal, R. Generative Verifiers: Reward Modeling
as Next-Token Prediction. In _The Thirteenth International_
_Conference on Learning Representations_, 2025c. URL
[https://arxiv.org/abs/2408.15240.](https://arxiv.org/abs/2408.15240)


Zhang, P., Liu, Z., Xiao, S., Shao, N., Ye, Q., and Dou, Z.

Long Context Compression with Activation Beacon. In
_International Conference on Learning Representations_
_(ICLR)_, 2025d. URL [https://arxiv.org/abs/](https://arxiv.org/abs/2401.03462)

[2401.03462.](https://arxiv.org/abs/2401.03462)



Zhang, Z., Sheng, Y., Zhou, T., Chen, T., Zheng, L., Cai, R.,

Song, Z., Tian, Y., Re, C., Barrett, C., Wang, Z., and Chen,´
B. H2O: Heavy-Hitter Oracle for Efficient Generative
Inference of Large Language Models. In _Advances_ _in_
_Neural Information Processing Systems (NeurIPS)_, 2023.
[URL https://arxiv.org/abs/2306.14048.](https://arxiv.org/abs/2306.14048)


Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu,

Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P.,
Zhang, H., Gonzalez, J. E., and Stoica, I. Judging
LLM-as-a-Judge with MT-Bench and Chatbot Arena.
In _Advances in Neural Information Processing Systems_
_(Datasets and Benchmarks Track)_, 2023. [URL https:](https://arxiv.org/abs/2306.05685)
[//arxiv.org/abs/2306.05685.](https://arxiv.org/abs/2306.05685)


Zheng, Y., Zhao, Z., Li, Z., Xie, Y., Gao, M., Zhang,

L., and Zhang, K. Thought Communication in Multiagent Collaboration. In _Advances_ _in_ _Neural_ _Informa-_
_tion Processing Systems (NeurIPS)_, 2025. [URL https:](https://arxiv.org/abs/2510.20733)
[//arxiv.org/abs/2510.20733.](https://arxiv.org/abs/2510.20733)


Zhou, Z., Qu, A., Wu, Z., Kim, S., Prakash, A., Rus, D.,

Zhao, J., Low, B. K. H., and Liang, P. P. MEM1: Learning
to Synergize Memory and Reasoning for Efficient LongHorizon Agents. arXiv preprint arXiv:2506.15841, 2025.
[URL https://arxiv.org/abs/2506.15841.](https://arxiv.org/abs/2506.15841)


Zou, J., Qiu, R., Li, G., Yang, X., Tieu, K., Lu, P., Shen,

K., Tong, H., Choi, Y., He, J., Zou, J., Wang, M.,
and Yang, L. Latent Collaboration in Multi-Agent Systems. In _Proceedings_ _of_ _the_ _43rd_ _International_ _Con-_
_ference_ _on_ _Machine_ _Learning_ _(ICML)_, 2026. URL
[https://arxiv.org/abs/2511.20639.](https://arxiv.org/abs/2511.20639)


Zweiger, A., Fu, X., Guo, H., and Kim, Y. Fast KV
Compaction via Attention Matching. arXiv preprint
arXiv:2602.16284, 2026. URL [https://arxiv.](https://arxiv.org/abs/2602.16284)
[org/abs/2602.16284.](https://arxiv.org/abs/2602.16284)


**AI USAGE DISCLOSURE**


**Ideation.** The core idea of expanding the harness/model
co-design interface is entirely our own. AI agents based on
GPT-5.5 and Claude Opus 4.8 helped refine and contextualize it within existing work.


**Code Generation.** Throughout development, we have used
several frontier models based on the best available one
at a given time and on subscription rate limits: GPT-5.5,
Claude Opus 4.8, Claude Fable 5, GPT 5.6 Sol, GPT-6 Astra, Claude Fable 5.1 and Claude Opus 5.5. While we wrote
the initial code’s architecture and interfaces by hand (e.g.,
the main classes, the function signatures, the different modules and the file hierarchy), the implementation from that
point onwards was entirely AI-generated.

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**


**Experiment** **Design.** As with the code, we determined
the experiments to run, but all hyperparameter search was
performed by AI agents based on GPT-6 Astra, Claude Fable
5.1, and Claude Opus 5.5. The training durations required
for convergence were also determined by these models.


**Data Generation.** Training data for self-study and rejection
sampling were generated by the open models mentioned in
the evaluation section.


**Writing and Literature Search.** We manually wrote a first
draft, then we used Claude Opus 5.5 to perform edits and
improvements. Where the model made non-trivial additions,
we have carefully vetted and manually re-edited the whole
paper to convey our ideas in our writing style. We have
also used GPT-6 Astra and Gemini 4 Argon to review and
improve the final draft from suggestions. For the related
work, the model (Claude Opus 5.5) did expand upon our
initial readings, but we have vetted this expansion. The
precise set of hyperparameters was compiled by models
from their memory files and experiment logs, which we
have reviewed.


The authors take full responsibility for the content of the
paper.

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**


**A** **HYPERPARAMETERS**


The tables below list the hyperparameters of each experiment in the paper. We specified the AC interface, write modes,
desired models, training and testing datasets and the high-level training phases (reconstruction, then task training), then
tasked autonomous coding agents based on Claude Fable 5.1, Claude Opus 5.5 or GPT-6 Astra with finding the right
hyperparameters and phase lengths rather than relying on manual or algorithmic search. Trained baselines, such as the text +
reader LoRA of Section 3.5, were trained by the same agents tasked with optimizing parameters to produce fair baselines.
The agents used shared memory files (harness-agnostic so that Claude and GPT models can share them) to preserve training
insights across runs instead of rediscovering them each time.


As an example of beneficial automated search, consider the 0.6B Input Embeddings encoder of Section 3.5. An agent
determined that initializing the projection from the encoder’s width into the reader’s with a least-squares map instead of a
random one would unstall its training, allowing it to exceed the untuned reader on text. Such structural changes lie outside
the search space of a standard hyperparameter search. Because the recipes were developed iteratively, the hyperparameters
shown correspond to the final runs of each workload. Hardware is as described in Section 3.


Shared across all experiments, unless a table says otherwise: AdamW with _β_ = (0 _._ 9 _,_ 0 _._ 95), _ϵ_ = 10 _[−]_ [8], weight decay 0
and one gradient-norm clip of 1.0 over the trained parameters (the encoder, and the reader adapter when it trains); a linear
warm-up followed by the stated schedule, whose cosine decays to 0 _._ 1 _×_ the base learning rate; LoRA adapters on the q, k, v,

- projections of every full-attention block and the gate, up, down projections of every block, with _α_ = 2 _r_ ; where a table lists
the no-context penalty (Section 2.4), it applies only while the reader adapter trains, to each example with probability 0.25,
scaled by 1 _/_ 0 _._ 25; thinking disabled except for the compaction agent and its summaries, the multi-agent solvers, and textual
synthesis. One update is one optimizer step over the stated number of examples.


_Table 2._ Retrieval Q/A (Section 3.1).


Reader / encoder Qwen3.5-9B, frozen / Qwen3.5-2B with a LoRA adapter ( _r_ = 128).
Write mode Input Embeddings plus Hidden Residuals at every fourth reader layer.
Compression 0.1; the top _k_ results are encoded as _k/_ 20 calls of 20 passages, question first.


Reconstruction FineWeb-Edu passages reproduced from their ACs: 2,000 updates.
Task training KL distillation toward the frozen 9B reading only the two gold passages as text. Stage 1: 5,600 updates on
the BM25 top 20 with the gold passages injected. Stage 2: 2,400 updates on the top 100 or 200.
Optimization 8 examples per update; encoder learning rate 5 _×_ 10 _[−]_ [5] ; 50 warm-up updates, cosine, per phase.


Evaluation The 1,000 test questions; greedy, at most 1,024 new tokens; the answer is the reply’s last “Final answer:”
line, correct when it contains a gold answer after normalization.
Retrieval BM25 (bm25s) over the 509,315 paragraphs of HotpotQA, querying with the question alone.
Ideal recall A gold document that BM25 missed replaces a non-gold result at a random position.
Select _→_ text The untuned Qwen3.5-2B picks at most 2 of every 20 passages (greedy); the 9B reads the picks as text.


_Table 3._ Corpus compression on LongHealth (Section 3.2).


Model Qwen3-4B-Instruct-2507, frozen (no reader adapter is trained).
Corpus LongHealth patients 1–20, grouped into 4 contexts of 5 patients; 400 questions.
AC Encoder-free All-Layer KVs at 0.1 of the context’s KV entries. Initialized with Attention Matching’s
non-uniform fit (highest-attention keys, NNLS biases, least-squares values; self-study queries, at most
50,000 query vectors per KV head; per-KV-head budgets of at most 0.75). Keys, biases and values are
then trained.


Loss KL toward the same model reading only the record of the question’s patient (top-32 log-probabilities plus
the remaining mass).
Training data 17,764 synthetic question–answer pairs (self-study and multiple-choice questions), written and answered
by Qwen3-4B-Instruct-2507 reading one patient’s record; about 519 tokens per pair.
Optimization Learning rate 10 _[−]_ [3], 25 warm-up updates, cosine, no gradient clipping; 8 pairs per update; 2,221 updates
(one epoch); seed 0. One update adds about 1,037 training tokens per context.


Evaluation The 400 questions with Attention Matching’s prompt and answer parser; temperature 0.7, top- _p_ 0.8, top- _k_
20, at most 2,048 new tokens; one pass per point.
Baselines Long-context and gold-context references and AM Non-Uniform from Attention Matching’s code (one
pass each). Cartridges: as reported by Attention Matching at the same size.

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**


_Table 4._ Agent trajectory compaction (Section 3.3).


Tasks LCA Bug Localization (Python, Java, Kotlin), split by repository. The 200 test tasks are the first
evaluation tasks whose original run ended within 20k–50k tokens.
Agent Qwen3.5-9B, frozen, thinking on; temperature 1.0, top- _p_ 0.95, top- _k_ 20, presence penalty 1.5; at most
8,192 tokens per turn and 150 turns.
Prefix Cut at the first step boundary at or after 20k tokens (mean 20.7k).
AC Qwen3.5-2B encoder with a LoRA adapter ( _r_ = 128); Hidden Residuals; the prefix becomes 2,000 rows
(10 _×_ ).


Reconstruction FineWeb-Edu reconstruction (2,000 updates, shared with Section 3.1), then reconstruction of agent-run
prefixes (241 updates).
Stage 1 KL toward the frozen 9B reading the full prefix, on the original run’s continuation, with prefixes cut at
16k, 20k and 24k tokens: 1,504 updates.
Stage 2 Cross-entropy on the shortest correct continuations of 20k prefixes: 545 updates.
Optimization 8 examples per update; encoder learning rate 5 _×_ 10 _[−]_ [5] ; 50 warm-up updates, cosine, per phase.


Evaluation Continuation budget of 50,000 tokens; a task is solved when the submitted file is among the files the fix
changed; 3 runs per task. Difficulty: the original run’s tokens after the cut.
Text compaction The same 9B writes the summary through the harness’s compaction tool.
Compaction time One run at a time on one RTX PRO 6000: 30 summaries (6.16 s mean) and AC encodes after a warm-up
(1.09 s mean).


_Table 5._ Multi-agent synthesis on DeepMath-103K (Section 3.4).


Data DeepMath-103K problems of difficulty _≥_ 7, split at random within each difficulty band: 50% test, 15%
dev, 35% train. We evaluate every Mixed test problem plus 300 each with _k_ = 0 and _k_ = 3 (1,709 after
removing inputs over 72k tokens; 286 / 376 / 748 / 299 at _k_ = 0 _/_ 1 _/_ 2 _/_ 3).
Solvers 3 runs of Qwen3.5-9B with shell and Python tools, thinking on; temperature 1.0, top- _p_ 0.95, top- _k_ 20,
presence penalty 1.5; at most 8,192 tokens per turn, 100 turns and 40k tokens per run.
AC Qwen3.5-2B encoder with a LoRA adapter ( _r_ = 128); the 9B reader stays frozen. Input Embeddings plus
Hidden Residuals at every fourth reader layer; each run is encoded alone at 0.1.


Reconstruction FineWeb-Edu reconstruction (2,000 updates), then reconstruction of solver runs (560 updates).
Reading step Up to 2 fixed questions per training run, from 8 templates (e.g., what the run concluded in turn _j_, or how
much to trust its final answer); KL toward the frozen 9B reading the run as text: 829 updates of 24.
Picking step Training problems with _k_ _∈{_ 1 _,_ 2 _}_, in all 6 orderings; target “Correct agent: _N_ ”: 292 updates of 24.
Optimization Encoder learning rate 5 _×_ 10 _[−]_ [5] ; 50 warm-up updates, cosine; checkpoints chosen on dev.


Textual synthesis The frozen 9B, thinking on, reads the 3 runs (full runs, results with summaries, or results only) and gives
one answer; sampling as for the solvers, at most 64,000 new tokens; 5 samples, averaged.
Textual pick The frozen 9B reads the 3 full runs as text with the AC picker’s instruction and outputs a label.
Reference The picking step on full runs as text, training a reader LoRA ( _r_ = 128, learning rate 2 _×_ 10 _[−]_ [5] ).
Evaluation Answers checked with math-verify; picks averaged over the 6 orderings; majority-vote ties split
evenly.
Speed 30 dev problems, one request at a time on one RTX PRO 6000; mean seconds per decision.

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**


_Table 6._ Training and ablations on controlled HotpotQA (Section 3.5).


Reader Qwen3-4B-Instruct-2507 with a LoRA adapter ( _r_ = 128); learning rate 0 for the frozen-reader arms.
Encoder The reader’s base with its own LoRA adapter ( _r_ = 128). Encoder-size arms: Qwen3-0.6B or
Qwen3-1.7B with a linear skip into the reader’s width (learning rate 10 _[−]_ [4] ).
Write modes Input Embeddings; Hidden Residuals at every fourth reader layer; All-Layer KVs.
Compression 0.1; the 20 passages are read in one encoder call, question first.


Reconstruction FineWeb-Edu reconstruction: 2,000 updates of 8.
Task training Supervised fine-tuning on HotpotQA answers. Panels (a) and (c): 4,000 updates of 8. Panel (b): 11,200
updates of 8, one pass over about 90k questions; All-Layer KVs start from scratch.
Optimization Learning rates 2 _×_ 10 _[−]_ [5] unless stated above; 50 warm-up updates, cosine; no-context penalty _λ_ = 1 _._ 0
when the reader trains.
Text + reader LoRA The same reader with a LoRA adapter ( _r_ = 128) trained on the same questions as text, with the same
schedule.


Evaluation BM25 top 20 with both gold documents injected; one greedy sample. Panels (a) and (c): 200 HotpotQA
validation questions. Panel (b): 1,000 other validation questions, every 800 updates.
Time to first token One request on one GPU.

