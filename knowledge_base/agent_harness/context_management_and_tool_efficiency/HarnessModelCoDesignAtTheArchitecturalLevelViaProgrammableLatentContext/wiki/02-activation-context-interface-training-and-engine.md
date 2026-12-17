> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Activation Context Interface, Training, and Engine

**In one sentence:** Harnesses already build compaction, subagents, and retrieval on a text-token interface, and an activation context (AC) content part lets an encoder — or a pre-trained encoder-free AC — write a compressed set of *m* = ⌈*rn*⌉ rows directly into the reader's embeddings, hidden residuals, or KV cache, with encoders trained jointly with an optional reader LoRA and served by an engine that applies those writes only at initial prefill.

## Key points
- Existing harness behaviors are all text-token operations: compaction appends a summary request and replaces the trajectory with the resulting text, a subagent is a new or forked trajectory whose last assistant message is placed in the parent, and retrieval places selected documents in a tool or user message.
- The new activation context part names an AC encoder plus its input — a list of messages, a set of documents, or a subagent's trajectory — or names an encoder-free AC trained in advance, for example for a document reused across tasks; the receiving model, the reader, is the model the harness already calls, optionally tuned with a LoRA adapter.
- An AC occupies *m* = ⌈*rn*⌉ rows of the reader's sequence for an *n*-token input at compression ratio *r*; encoders and encoder-free ACs are declared once on the engine with their weights, write mode, and a default compression ratio that a part can override, and each encoder call returns an ACWrite holding the values for that part's *m* rows.
- The three write modes place those rows differently: Input Embeddings sets the input embeddings, Hidden Residuals adds per-layer residuals at selected layers, and All-Layer KVs write keys and values for every layer directly and skip reader prefill of the rows — while in all three modes the part takes *m* entries per layer in the KV cache, the same as *m* text tokens.
- All-Layer KVs are the most expressive mode because later positions read AC rows only through attention keys and values, so any write from the first two modes induces keys and values that an All-Layer KV write could set directly, and Input Embeddings are Hidden Residuals with no selected layers — at the cost of producing per-layer shapes for every reader layer and requiring a pure-attention reader, since hybrid readers such as Qwen3.5 carry recurrent-layer states that KVs cannot set.
- Encoder parameters φ and the optional reader adapter ψ are trained jointly: supervised fine-tuning (Equation 4) is the default objective, distillation (Equation 5) matches the reader's reference distribution over the teacher's top-*k* log-probabilities plus remaining mass (*k*+1 outcomes), and a no-context penalty (Equation 6) with total loss *L* + *λR* — *R* computed on a random fraction *ρ* of each batch and scaled by 1/*ρ* — keeps AC-free calls unchanged; training runs a reconstruction phase (*y* = *c*) on general text, then a task phase on the harness's own data.
- The engine encodes AC parts of new messages, applies each part's ACWrite during initial prefill, and then decodes as usual; writes never touch already-cached positions, outputs are cached by input and encoder version and concurrent calls are batched, an encoder-free AC skips the encoder call entirely, and *m* is generally an order of magnitude smaller than *n* with a decode-free encoder that can be smaller than the reader.

---
## Harnesses build their behaviors on top of the text-token interface

Harnesses build their behaviors on top of the existing completions interface. Compaction appends a request for a summary and replaces the trajectory with the resulting text. A subagent is a new or forked trajectory whose last assistant message is placed in the parent trajectory. Retrieval places selected documents in a tool or user message. In all three cases, as the chunk puts it, "the information reaches the model as text tokens."

## 2.2 Activation Context Interface

As shown in Figure 2 (bottom), a new content part type, activation context, is added to the completions interface. A part names an AC encoder and gives it an input; the input is any value the encoder can read, such as a list of messages, a set of documents, or a subagent's trajectory. A part can instead name an encoder-free AC, trained in advance — for example for a document reused across tasks.

The model that receives ACs is called the reader. It is the model the harness already calls, optionally tuned with a LoRA adapter (Hu et al., 2022) (Section 2.4). An AC takes *m* rows of the reader's sequence, where *m* = ⌈*rn*⌉ for an input of *n* tokens and a compression ratio *r*.

AC encoders and encoder-free ACs are declared once on the engine (Listing 1), each with its weights, its write mode, and a default compression ratio that a part can override. Per call, an encoder returns an ACWrite holding the values written for the part's *m* rows, which depend on the write mode.

![Figure 2. The same agent trajectory in the standard (top) and updated (bottom) completions interface.](images/source-p4-1.png)

![Figure 2. The same agent trajectory in the standard (top) and updated (bottom) completions interface.](images/source-p4-2.png)

_Figure 2._ The same agent trajectory in the standard (top) and updated (bottom) completions interface.

![Listing 1. Engine interface.](images/source-p4-3.png)

_Listing 1._ Engine interface. The harness declares AC encoders and encoder-free ACs once, by name; every encoder returns one ACWrite for its part's *m* rows.

## 2.3 Writing Activation Contexts

Let the reader have *L* layers, and let *h*[ℓ] be the hidden states entering layer ℓ, so that *h*[1] holds the input embeddings. Each layer ℓ computes keys *K*[ℓ] and values *V*[ℓ] from *h*[ℓ], which the KV cache keeps for later positions and turns. The chunk writes *h*ac[ℓ], *K*ac[ℓ] and *V*ac[ℓ] for their *m* rows at an AC position.

An encoder maps the part's input *c* to a write *A* = *f*φ(*c*), and the three write modes differ in which of these the write sets:

- **Input Embeddings** (Equation 1): `h_ac[1] = A[1]`
- **Hidden Residuals** (Equation 2): `h_ac[1] = A[1]`, and `h_ac[ℓ] += A[ℓ]` at selected layers ℓ
- **All-Layer KVs** (Equation 3): `(K_ac[ℓ], V_ac[ℓ]) = (A_K[ℓ], A_V[ℓ])` for all ℓ

Hidden Residuals add *A*[ℓ] only at a few selected layers ℓ, and All-Layer KVs write every layer. In the first two modes, the reader prefills the *m* rows as it does text tokens, so their keys and values are computed by the reader from *A* and the preceding context. In All-Layer KVs, the encoder produces the keys and values of every layer directly, and the reader skips the prefill of the rows. Since later positions read the rows only through attention — that is, through *K*ac[ℓ] and *V*ac[ℓ] — any write of the first two modes induces keys and values that an All-Layer KV write could set directly; Input Embeddings are in turn Hidden Residuals with no selected layers.

This expressiveness comes with two constraints. First, the encoder must produce keys and values in the shape of every reader layer, for example with a head per reader layer, or as a copy of the reader with a different LoRA adapter (the authors' choice). Second, the reader must be a pure attention model: hybrid readers such as Qwen3.5 also carry the rows through recurrent layers, whose states KVs cannot set. KVs can also have a different number of rows in each layer (non-uniform KVs), as in the corpus compression experiment; *m* is then the average over layers. Non-uniform KVs give a better representation, at the cost of more complexity and harder integration with inference engines, whose caches assume the same number of positions in every layer, and they require an additional per-entry attention bias (not shown in ACWrite).

_Table 1._ Write modes, for an AC part of *m* rows. In all three, the part takes *m* entries per layer in the KV cache, the same as *m* text tokens.

|  | Input Embeddings | Hidden Residuals | All-Layer KVs |
| --- | --- | --- | --- |
| Writes | *h*[1] | *h*[1], selected *h*[ℓ] | all *K*[ℓ], *V*[ℓ] |
| Reader prefill | yes | yes | no |
| Values per row | *d* | *d* per written layer | 2*d*kv per layer |

## 2.4 AC Encoders and Training

In the experiments, an AC encoder is a pretrained language model with a LoRA adapter that reads the input followed by, or interspersed with, *m* summary positions. Small heads map its final states at those positions into the reader's input space (*A*[1]) and, for Hidden Residuals, into each *A*[ℓ]. The residual heads start at zero, so a new Hidden Residuals encoder initially behaves like an Input Embeddings one. For All-Layer KVs, the encoder is a copy of the reader with a different LoRA adapter, and the keys and values its layers compute at the summary positions become (*A*K[ℓ], *A*V[ℓ]). The reader can optionally carry its own LoRA adapter to better interpret the written vectors.

**Notation.** For simplicity, the chunk considers a training example with a text context *x*, one AC input *c*, and a target *y*. Real training items are trajectories that interleave several text spans, AC parts, and target spans; the equations generalize to them directly, but writing them out would complicate the notation, and conditioning on *y*<*t* is omitted. *x* ⊕ *f*φ(*c*) is the reader's input with the AC part, where the encoder *f*φ turns *c* into the write *A*, and *x* ⊕ *c*ref is the same context with a reference text *c*ref in place of the part. The reference can be *c* itself, or a better one, such as only the gold documents among the retrieved results; a better reference can teach the encoder to produce writes equivalent to an ideal context. *p*ψ is the reader's next-token distribution with its optional LoRA adapter ψ, and *p*0 is the reader without adapter. The encoder parameters φ and the optional adapter ψ are trained jointly.

**Supervised fine-tuning.** The default objective is the cross-entropy of the target (Equation 4):

`L_SFT = − Σ_t log p_ψ(y_t | x ⊕ f_φ(c))`

The target *y* can be a gold answer, the input itself for reconstruction, or a sample from a teacher — such as the reader given *x* ⊕ *c*ref or a larger model — kept only when a reward accepts it. Equation (4) then becomes rejection-sampling fine-tuning (Dong et al., 2023; Yuan et al., 2023). Iterative reinforcement learning (RL) methods such as GRPO (Shao et al., 2024) are also supported but orthogonal to this work.

**Distillation.** The reader can instead match, at every target position, its own distribution given the reference (Equation 5):

`L_KL = Σ_t KL( p_0(· | x ⊕ c_ref) ‖ p_ψ(· | x ⊕ f_φ(c)) )`

so that reading the AC behaves like reading the reference. The teacher's top-*k* log-probabilities and the remaining mass per position are stored, and Equation (5) is computed over these *k*+1 outcomes.

**No-context penalty.** Since a reader adapter changes the reader for every call, including calls without ACs, a penalty keeps the reader unchanged on the text context alone to avoid general degradation (Equation 6):

`R = Σ_t KL( p_0(· | x) ‖ p_ψ(· | x) )`

The total loss is *L* + *λR*, with *R* computed on a random fraction *ρ* of each batch and scaled by 1/*ρ*.

**Encoder-free ACs.** For an encoder-free AC, the written values *A* are themselves the trainable parameters. They are initialized with the closed-form Attention Matching fit (Zweiger et al., 2026) and trained with the same objectives, with *A* in place of *f*φ(*c*).

**Phases.** Encoder training has two phases. A reconstruction phase on general text uses Equation (4) with *y* = *c*, so the reader learns to recover the input from its AC. A task phase then uses the harness's own data, with *y* an answer or a continuation of the trajectory. Section 3.5 studies both phases and the write modes.

## 2.5 Engine Implementation

**Overview.** The engine serves the reader and the AC encoders together. For each request, it encodes the AC parts of new messages, applies each part's ACWrite (Listing 1) during prefill according to Equations (1) to (3), and then decodes as usual. To support RL, its training code exchanges the updated weights with its inference code so that rollouts can use the latest ACs. Each exchange gives an encoder a new version, which invalidates its cached outputs.

**KV cache correctness.** An AC part is encoded when its message is first submitted, and its writes are applied during its initial prefill. Afterwards, the KV cache at the part's positions holds entries that reflect these writes, and later turns reuse it as they reuse the cache of text tokens. "Writes never apply to positions that are already in the cache, since that would invalidate every position after them." A harness that wants to change an AC — for example to re-compact a longer history — places a new part as it would with new text, and truncates the old trajectory.

**Efficiency.** An AC part replaces *n* text tokens with *m* rows, with *m* generally being an order of magnitude smaller. ACs can still cost one encoder call, but the encoder is decode-free and can be smaller than the reader. Concurrent calls are batched, and their outputs are cached by input and encoder version, so an AC that appears in many requests is encoded once. An encoder-free AC skips the call. On the reader side, Input Embeddings and Hidden Residuals, unlike All-Layer KVs, still require a prefill at *m* positions. An efficiency study is performed in Section 3.5.

**Serving.** vLLM (Kwon et al., 2023) accepts input embeddings in place of tokens, which suffices for Input Embeddings. The authors extended it to support Hidden Residuals through a plugin: each AC row carries its per-layer residuals *A*[ℓ], which are added to the reader's hidden states. Their custom engine supports All-Layer KVs, which directly place (*A*K[ℓ], *A*V[ℓ]) in the cache.

## Closing transition into Evaluation

The chunk ends with the opening of Section 3, **Evaluation**. Sections 3.1 to 3.4 cover the real-world workloads harnesses must handle — Retrieval Q/A, Corpus Compression, Agent Trajectory Compaction, and Multi-Agent Result Synthesis — Section 3.5 gives training, efficiency, and ablation insights, and the appendix lists hyperparameters. Experiments run on a heterogeneous GPU pool (NVIDIA H200, GH200, and RTX PRO 6000) drawn from the authors' institution's clusters and AWS, with jobs placed according to availability; only timing comparisons are made on a single GPU type, so speed differences reflect the method irrespective of hardware. Section 3.1 opens with the observation that retrieval systems must restrict the number of results returned to a model for context-limit or efficiency reasons, which necessarily affects answer quality, and shows how ACs allow returning more results with fewer tokens and greater accuracy.

**Covers:** The standard-token-interface discussion preceding Section 2.2 (compaction, subagents, retrieval), Sections 2.2–2.5 (Activation Context Interface, Writing Activation Contexts, AC Encoders and Training, Engine Implementation), and the opening lines of Section 3 Evaluation through the start of Section 3.1 Retrieval Q/A.
