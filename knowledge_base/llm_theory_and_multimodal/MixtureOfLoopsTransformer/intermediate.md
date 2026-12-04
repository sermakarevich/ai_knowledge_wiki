> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Mixture-of-Loops Transformer — Intermediate

This guide is for someone who already builds or tunes Transformers and wants to decide whether looped reuse
with explicit memory is worth trying. It assumes you know attention, residual streams, and key-value caching,
and focuses on what to build, what it costs, and where the wins were actually measured.

## The problem

Looped Transformers reuse the same block of layers several times to get more depth without adding parameters,
which sounds ideal for reasoning and long contexts. In practice the usual way of passing information between
loops, called loop residual, feeds the whole output of one loop as the input to the next, and that creates two
bottlenecks. First, everything is squeezed through a single residual stream, so fine detail from earlier
layers and earlier loops gets diluted and is hard to recover later. Second, every new token must run all loops
in order because each token depends on its own previous-loop result, so generating text costs roughly N times
a single pass.

Earlier fixes helped only partly. Some work shared or compressed key-value caches across layers, replayed only
selected loops, overlapped loops across token positions, or attended to the first loop's cache, but most
designs still ran multiple loops per generated token or kept the same-position dependence that forces
sequential execution. The paper reframes the question as what a loop should retain for the next loop, and
answers that already-computed keys and values should be kept as readable memory. That shift lets later layers
selectively pick what they need through attention, instead of relying on one compressed stream, and it opens a
way to remove the sequential dependence that makes decoding slow.

## Main ideas

1. **Mixture-of-Loops Attention as joint sequence-and-depth attention.** The core operation, called Mixture-of-Loops Attention (MoLA), lets each layer query both the usual sequence
   history and a set of depth sources from the same or earlier loops in one normalized attention distribution.
   There is no separate gate over loops; the query decides how much weight goes to each source through ordinary
   softmax, with per-head query-key normalization and rotary position embeddings (RoPE, a standard way of
   encoding token order) keeping scores stable. Because already-projected local keys and values are reused,
   adding depth sources costs only a small amount of extra attention work.

2. **Two feedback interfaces for different goals.** MoLT-R, the loop-residual variant, keeps the residual stream across loops and adds direct reads of
   current-loop and preceding-loop local keys and values at the same token, which maximizes expressivity with
   zero added parameters. MoLT-KV, the loop-KV variant, instead restarts every loop from token embeddings and
   reads memory keys and values projected from the previous loop's normalized output at strictly earlier
   positions, plus current-loop local keys and values including the layer's own. The restart plus strict-prefix
   rule removes same-position cross-loop dependence while keeping contextual feedback, which is what makes
   single-pass decoding possible.

3. **Loop forcing for parallel multi-loop training.** Training supervises next-token prediction at every loop with a weighted sum over the shared ground-truth
   sequence, rather than only at the final loop. For loop-KV models each feedback loop trains in parallel across
   tokens from the preceding loop's strict-prefix memory, instead of waiting for sequentially decoded prefixes,
   so training needs N parallel passes rather than T sequential steps. Gradients may flow back through the
   feedback so later-loop losses can improve earlier computation, while embedding restart plus output and
   query-key normalization keeps activations bounded when the model later reads its own generated memory.

4. **Single-traversal decoding with triangular guarantees.** Three schedules share the same weights: fixed-loop decoding that runs N traversals per token and is exact,
   empty-cache Mixture-of-Loops (MoL) decoding that processes the prompt token by token with one shared-stack
   traversal each, and MoL-Hybrid decoding that combines parallel fixed-loop prefill with single-traversal
   decoding. Because each loop restarts from embeddings and reads only earlier positions, the recurrence is
   strictly triangular: position zero stabilizes by loop two and each later position stabilizes one loop after
   its prefix. That means empty-cache decoding reaches the same stabilized solution as any unroll deeper than
   position plus two, so one traversal per token still carries multi-loop prefix depth.

5. **U-shaped split between memory and readout.** U-MoLT, the U-shaped variant, separates a loop-KV encoder that builds feedback memory from a causal cross-only
   decoder that reads the normalized encoder output through independent per-layer decoder projections. The
   decoder stays outside the encoder feedback path, so its work at unrequested loops and unrequested prompt
   positions can be skipped without changing predictions. This decoupling resolves a conflict where deep hidden
   states must both collapse toward the next-token prediction and preserve clean history for future keys and
   values; the encoder output sits mid-network as high-fidelity memory while decoder states specialize for
   prediction.

## How it works

A looped model applies the same shared stack of L layers for r = 1, 2, and further loops, producing a
normalized loop output used for prediction and feedback. In MoLT-R the next loop starts from the previous
loop's output and each layer attends to current-layer inputs at positions up to and including the current
token, plus current-loop earlier-layer and all preceding-loop local keys and values at the current token. In
MoLT-KV every loop starts fresh from the token embedding, attends to memory keys and values projected per
layer from the previous normalized output at strictly earlier positions, and also attends to current-loop
local keys and values including its own, so the current token always has a direct same-position path even
though cross-loop memory excludes it.

Training uses two loops in most experiments, with a 1:1 weighting of loop losses as the default for fair
architecture comparison. Small-scale ablations use S-size models of about 113M parameters with 12 layers,
width 768, grouped-query attention, and 3B training tokens from FineWeb (a large filtered web-text dataset)
with 1,024-token contexts. Larger runs scale to 700M and 1.5B dense models and 3B mixture-of-experts models
with 660M active parameters, trained on 400B tokens with the OLMo3 pipeline (the open training recipe used for
the OLMo3 baseline family), the OLMo-mix-0625-official data mixture, Dolma2 tokenization, and 4,096-token
contexts. Continued pretraining starts from Qwen3.5-0.8B-Base (a small pretrained open model) and trains 100B
further tokens with the same tokenizer and context length.

At inference time the cheapest accurate recipe is MoL-Hybrid-2: run two-loop parallel prefill over the prompt,
project prompt memory and decoder keys from the second-loop output, then generate each new token with one
encoder-plus-decoder pass that reads cached prefix memory and appends new memory. With an equal split such as
19 encoder plus 19 decoder layers for a 38-layer-equivalent model, or 6 plus 6 for the 12-layer S-size model,
this matches a non-looped model on full-prompt block depth, quadratic prefill attention, decoding traversals,
and persistent key-value storage. The remaining overhead is small: a few extra memory projections per step and
depth attention that scales as encoder depth divided by sequence length, which is negligible for long
contexts.

## Evidence & results

Small-scale ablations on 32 configurations show that looping alone matters and depth access adds more. Moving
from one loop to two loops lowers validation cross-entropy from 3.318 to 3.299 with no added parameters,
adding current-loop cross-layer sources lowers it further to 3.293, and adding preceding-loop sources reaches
3.284 in the dense MoLT-R setting. Loop-KV models without depth access perform worse than the two-loop
baseline because strict-prefix attention cannot read the current position, which confirms why including the
layer's own key-value is required. Placement interacts with feedback form: dense MoLA at every layer is best
for MoLT-R, while sparse alternating-layer placement gives MoLT-KV lower loss with 1.77M fewer parameters and
faster updates. For the decoder, independent per-layer re-projection of encoder outputs consistently beats
shared projections and plain self-attention by 0.014 to 0.021 cross-entropy points.

At scale the gains hold across sizes and architectures after 400B tokens. At 700M dense scale both MoLT-R and
U-MoLT lower mean perplexity (a standard language-modeling error where lower is better) across all 10 text
domains from about 15.64 to about 14.85, and raise mean accuracy across 10 downstream tasks including PIQA
(physical commonsense), HellaSwag (sentence completion), ARC-Easy and ARC-Challenge (grade-school science),
BoolQ (yes/no questions), and MMLU (broad multitask understanding) by about 2.5 percentage points. The 1.5B
dense U-MoLT improves mean accuracy by 1.4 points and the 3B mixture-of-experts U-MoLT improves it by 2.1
points while cutting mean perplexity from 13.99 to 13.24. A paired 700M run shows U-MoLT reaching the
baseline's final mean validation loss at only 232.8B tokens, a 1.7-times token efficiency with per-domain
speedups from 1.4-times on Books to 2.1-times on ICE (a corpus of English varieties), and continued
pretraining of Qwen3.5-0.8B-Base lowers loss in all 11 domains with 1.4-times mean token efficiency at only
0.42% added parameters.

Decoding studies show the latency win costs almost no quality. On matched continuation text of 128-token
prompts with 895 decoding steps, switching from fixed two-loop to hybrid schedules cuts total time by about
47% for MoLT-KV and 28 to 32% for U-MoLT, with cross-entropy changes between minus 0.0005 and plus 0.0014. On
long 4,096-token prompts with 64 decoding steps, sequential single-traversal decoding is very slow at 73.8
seconds for MoLT-KV and 47.2 seconds for U-MoLT because it processes the prompt token by token, while hybrid
schedules stay near one second: about 0.99 to 1.01 seconds, matching the 1.00-second non-looped OLMo3 baseline
and cutting fixed two-loop time by 32 to 50%.

## How to apply it

Choose the variant by your bottleneck. Use MoLT-R when you need maximum quality under fixed multi-loop
execution and cannot add parameters, such as reranking or short scoring passes where latency is less critical.
Use MoLT-KV when generation dominates and you want a plain stack with one traversal per token and one
persistent key-value history. Use U-MoLT as the default for general-purpose pure-attention models because it
matches the non-looped baseline on prefill depth and decoding cost while beating MoLT-KV on validation loss in
every matched setting.

When implementing, start from two loops, current-loop depth access, sparse MoLA placement for loop-KV stacks,
and independent per-layer decoder projections for U-shaped models. Keep the 1:1 loop-loss weighting unless
your final-loop metric clearly benefits from upweighting loop two, since heavier final-loop weight lowers
second-loop loss but raises first-loop loss. For serving, implement MoL-Hybrid-2 with decoder omission: skip
decoder work at intermediate loops and non-final prompt positions, project prompt memory once after prefill,
then run one encoder-plus-decoder pass per generated token. Validate with a latency test at your real prompt
length, because the hybrid advantage is largest on long prompts and the pure sequential schedule should be
avoided there.

## Limitations & open questions

The largest runs stop at 700M and 1.5B dense plus 3B mixture-of-experts scales, so it is open whether the 1.4
to 1.7-times token-efficiency advantage persists or grows at tens of billions of parameters. Two-loop training
costs about twice the theoretical FLOPs, twice the wall-clock time, and about 1.34-times peak memory in the
700M setup, and an exact equal-compute comparison with decay to completion at the matched FLOP budget was not
run. Only current-loop variants support single-traversal decoding because cross-loop variants read
same-position preceding-loop keys and values; if you need that extra cross-loop depth signal you must pay for
fixed-loop decoding.

Hybrid backbones need care: on Qwen3.5 continued pretraining, forcing gated-delta decoder layers to read only
encoder-projected memory lagged the version that retained decoder-state recurrence by 0.003 mean
cross-entropy, so plain stacks or hybrid adaptations that keep decoder recurrence remain important
alternatives. The three-stage encoder-neck-decoder idea, where only a middle neck is looped, showed promising
early results but was left for future work. Finally, the theory assumes deterministic evaluation and fixed
inputs for its stabilization proofs, so behavior under aggressive sampling, quantization, or very long
recursive histories beyond the tested windows still needs empirical checks before production use.
