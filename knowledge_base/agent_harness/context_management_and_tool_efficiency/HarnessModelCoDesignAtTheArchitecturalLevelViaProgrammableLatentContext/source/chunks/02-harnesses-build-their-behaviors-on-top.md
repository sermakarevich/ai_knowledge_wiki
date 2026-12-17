# Harnesses build their behaviors on top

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
