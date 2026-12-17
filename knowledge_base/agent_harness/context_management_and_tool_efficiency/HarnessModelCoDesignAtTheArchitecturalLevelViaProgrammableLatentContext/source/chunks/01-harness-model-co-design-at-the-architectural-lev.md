# **HARNESS/MODEL CO-DESIGN AT THE ARCHITECTURAL LEVEL VIA** **PROGRAMMABLE LATENT CONTEXT**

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
