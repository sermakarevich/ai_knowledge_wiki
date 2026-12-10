> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Understanding Transformers and Attention Mechanisms: An Introduction for Applied Mathematicians — Intermediate

## The problem

Modern language models all depend on the Transformer architecture introduced by Vaswani et al. [Vas+17], yet most descriptions either stay
at the level of diagrams and intuition or dive straight into code. For an applied mathematician who wants to reason about cost,
approximation, and randomization, neither is enough. This paper, written by Michel Fabrice Serret of the Paul Scherrer Institute as
supporting material for the IPAM Research Collaboration Workshop on Randomized Numerical Linear Algebra, fills that gap by writing the full
pipeline in consistent matrix notation with explicit dimensions.

The central difficulty it addresses is that attention dominates both modeling power and inference cost. Text must first become vectors,
relations between positions must be encoded differentiably, order and causality must be respected, and generation must run fast enough for
long conversations. Each of those choices changes the arithmetic and memory bill, so the paper makes the trade-offs quantitative: how
vocabulary size and embedding dimension drive table size, how attention scales with sequence lengths and projection dimensions, and how
caching and compression exchange memory for repeated computation.

## Main ideas

**1. Tokenization and learned embeddings as vectorization of text.** Text is split into successive substrings called tokens drawn from a
fixed ordered vocabulary, mapped to integer indices, and then to rows of a learned embedding matrix. Vocabulary size controls semantic
resolution while embedding dimension controls expressiveness and memory, and positional or feature information is added or kept separate
when order matters.

**2. Attention as a differentiable database lookup.** An attention layer treats keys and values as a database queried by an input vector:
learned linear projections produce queries, keys, and values, a pairwise kernel gives a score matrix, row-sum normalization turns scores
into a distribution over key-value positions, and the output is the corresponding weighted sum of values. The scaled-exponential kernel
yields the familiar softmax form.

**3. Multi-head attention with learned output mixing.** Instead of one lookup, several heads run in parallel on the same inputs with their
own projections and a shared per-head width, each potentially capturing a different relation type. Their outputs are concatenated
column-wise and mixed through a learned output matrix.

**4. Full encoder-decoder layers with residuals, normalization, masking, and variants.** Complete layers interleave multi-head
self-attention with position-wise feed-forward sublayers, skip connections, and layer normalization, then specialize into encoders, decoders
with masked causal self-attention and encoder-fed cross-attention, and the widely used encoder-only and decoder-only families. Pretraining
on large self-supervised tasks followed by fine-tuning with a new output head unifies them, and shared embedding spaces extend the same idea
to multimodal models over text and images.

**5. KV caching and Grouped Query Attention for affordable generation.** Autoregressive generation can either recompute everything at each
step or store and reuse key and value vectors, and sharing key-value heads across query heads shrinks that stored cache. Multi-Query
Attention is the extreme of a single shared key-value head.

**6. Multi-Head Latent Attention with merged projections.** Queries come from a low-rank latent space and all heads share one low-rank
latent embedding for keys and values, so only one latent vector per token is cached and small latent-to-head maps merge into fewer matrices.
Rotary positional codes complicate this picture and motivate a decoupled positional path and approximate conversion methods.

## How it works

The pipeline starts from text. A vocabulary of distinct tokens is fixed in advance, where a token may be a word piece, a short character
group, or a whole word depending on language and task. The running example tokenizes "The quick brown fox jumps over the lazy dog" into
short character groups and maps the phrase "the lazy dog" to vocabulary indices and then to stacked rows of an embedding matrix in real
space of vocabulary size by embedding dimension. Scale is set by real models: Llama 3 70B, an open-weight large language model from Meta,
uses about 128k vocabulary entries with embedding dimension 8192, while Gemma 3 27B, Google's open-weight model family, uses about 262k
entries with dimension 5376. Because token order carries meaning, positional or sentence-membership signals are added to token vectors,
while models such as DeBERTa, a disentangled-attention encoder, and DeepSeek V2, DeepSeek's mixture-of-experts model with latent attention,
keep position handling structurally separate.

Attention then operates on three matrices: query inputs, key inputs, and value inputs, each with its own row count and a shared input width
in the common self-attention case. In a ChatGPT-style conversation, a helpful mental picture is that query rows correspond to tokens of the
latest question while key and value rows cover the whole conversation history, all derived from the same token embeddings. Cross-attention
generalizes this by letting keys and values come from one object and queries from another, for instance source-language sentence tokens
versus predicted target-language tokens in translation. Learned projections map these inputs to queries, keys, and values with separate
query-key and value widths that are often equal in practice.

Scores, weights, and outputs follow one compact pattern. A kernel applied to each query-key pair fills a query-by-key-value score matrix,
most often as a function of the inner product. Row sums form a diagonal normalizer, the normalized rows become attention weights that act as
a distribution over key-value positions, and multiplying by the value matrix gives the output whose width equals the value width. The
standard choice is the scaled-exponential kernel from the original Transformer, where the inner product is divided by the square root of the
query-key width before exponentiation. The scaling keeps unit variance when vector entries are independent with zero mean and unit variance,
and each normalized row is then exactly a softmax over scaled query-key products.

Multi-head attention repeats this pattern in parallel. Each head has its own query, key, and value projections with a common per-head output
width, produces its own score, normalizer, and head output, and all head outputs are concatenated and multiplied by a learned output matrix
that mixes relation types. An encoder layer wraps this self-attention, where query, key, and value inputs all come from the previous layer,
together with layer normalization that recenters each vector to zero mean and unit variance and then applies a learned gain and shift.

Full layers add the remaining machinery. The feed-forward sublayer applies an affine map followed by a nonlinearity from the ReLU family,
increasingly in gated linear unit (GLU) parametric variants in state-of-the-art models. Skip connections add each sublayer's input to its
output so information and gradients survive depth, countering vanishing gradients. The original design uses post-layer normalization after
each sublayer, while the pre-layer alternative normalizes before attention so skips pass through unnormalized and training becomes easier at
some cost in quality; Gemma 3 uses both, and many models replace layer normalization with the cheaper root-mean-square normalization
(RMSNorm), which rescales by the root-mean-square norm without recentering or bias.

Decoders add two ingredients. Because output tokens are built one at a time, masked causal self-attention restricts each query to itself and
earlier keys, implemented either by adding negative infinity to forbidden positions before the exponential kernel so softmax assigns them
zero probability, or by zeroing them after the kernel. A second cross-attention sublayer then takes keys and values from the final encoder
state so generation stays grounded in the source sentence, a mechanism whose shared-space generalization underlies modern multimodal models
that relate text and images through attention or direct embedding products. Encoder-only models such as BERT (Bidirectional Encoder
Representations from Transformers), suited to classification and extraction, keep bidirectional context and pretrain by masked completion,
while decoder-only models such as GPT (Generative Pre-trained Transformers), suited to generation, keep causal masking and pretrain by
next-token prediction before fine-tuning with a task-specific head.

Inference efficiency comes from reusing work across steps. Single-head attention costs on the order of query count times key-value count
times the sum of projection widths, with widths small relative to lengths. Recomputing all projections for every prefix as a conversation
grows costs cubic in token count times width, while keeping key and value vectors in a KV cache gives linear cost per new token, quadratic
total, or query-length times context-length times width for each new sentence, because past queries can be discarded once their keys and
values are stored. That cache costs twice the number of layers times heads times context length times width times bits per float, which
becomes prohibitive for long contexts. Streaming attention names the regime where queries are a subset of key-value inputs and therefore
depends on such caching. Grouped Query Attention (GQA), the sharing scheme used in Llama 3 and Gemma 3, keeps fewer key-value heads than
query heads and shares each across a group, with Multi-Query Attention (MQA) as the single-head limit.

Latent attention pushes sharing further through low-rank factorization. Multi-head projections are first rewritten as concatenations over
heads, then factored into a shared latent map plus small per-head latent-to-query, latent-to-key, and latent-to-value maps with latent
widths at or below the input width. Only the shared latent vector per token is cached instead of full keys and values, and because latent
widths are small, the latent-to-query and latent-to-key maps merge into one combined map while the latent-to-value map merges with the
output matrix into a single output map. In DeepSeek V2 the factored form is trained directly rather than derived from a dense model, leaving
only four weight groups plus the latent cache. The key numbers underline why this matters: Llama 3 70B uses 80 layers, 64 query heads with 8
key-value heads, and hidden width 8192; Gemma 3 27B uses 62 layers, 32 query heads with 16 key-value heads, and hidden width 5376, both with
per-head width 128; DeepSeek V2 uses 60 layers, 128 heads, hidden width 5120, and a latent width around 512. Stored-float counts make the
saving explicit, with standard multi-head attention needing head-scaled key-value caches plus separate query, key, value, and output
weights, while latent attention needs one latent cache plus the smaller latent and merged maps, with grouped-query variants interpolating by
replacing head counts with key-value head counts in cache and key-value weight terms.

## Evidence & results

This is an expository paper rather than an empirical study, so there are no new benchmarks, ablations, or measured accuracies; the evidence
is definitional consistency plus closed-form cost formulas and tabulated model configurations. The paper shows that tokenization,
embeddings, kernel attention, normalization, residuals, masking, and caching can all be written with matching dimensions, which makes it
possible to read off where computation and memory go without running code. The cubic-versus-quadratic comparison for uncached versus
KV-cached generation is the central quantitative result, followed by the cache-size formula that explains why long contexts hurt even when
per-token arithmetic looks linear.

Comparisons across model families carry the practical message. The tables contrast standard multi-head attention against latent attention in
both cached vectors and stored matrices, showing that sharing key-value heads in GQA and MQA, and moving to a single shared latent cache in
MLA, substantially cut both terms. Llama 3 70B and Gemma 3 27B serve as grouped-query reference points with 8 and 16 key-value heads
respectively, while DeepSeek V2 serves as the latent-attention mixture-of-experts reference point. A sharp theoretical comparison concerns
positional codes: without them, latent attention is exactly equivalent to a grouped-query or multi-head model through its low-rank factors,
but rotary positional embeddings (RoPE), the rotation-based position codes applied after key construction, insert a position-dependent
rotation between query and key projections that blocks merging and forces repeated position handling. The practical workaround appends a
separate non-latent positional path for queries and keys, preserving most of the efficiency gain while giving up exact equivalence, and
approximate converters such as TransMLA extend similar savings to pretrained grouped-query and multi-head models.

## How to apply it

A practitioner who knows basic machine learning can use this paper as a checklist before touching code. Start by writing down vocabulary
size, embedding dimension, head count, per-head width, layer count, and context length for the target model, then evaluate the attention,
cache, and weight formulas to see whether a workload is compute-bound or memory-bound at the intended context length. When generation is too
slow, first consider KV caching and measure whether the cache fits; when the cache is the bottleneck, move from dense multi-head attention
to grouped-query or multi-query sharing, or to a latent-attention model such as the DeepSeek family, and account for the merged projection
structure when counting parameters.

Use the architectural distinctions to choose a starting point: encoder-only BERT-style models for span labeling, classification, and
extraction where bidirectional context helps; decoder-only GPT-style models for open-ended generation and next-token prediction; and the
full encoder-decoder with cross-attention when an explicit source representation must condition each output step, including multimodal
extensions that share text and image subspaces. Treat normalization placement and type as training levers rather than fixed truths:
post-layer normalization follows the original design, pre-layer normalization eases optimization by leaving skips unnormalized, combined
schemes appear in models like Gemma 3, and RMSNorm trims cost when recentering and bias are expendable. For positional information, expect
rotary codes to interact with any factorization that merges query and key maps, so plan for the decoupled positional path or an approximate
conversion route such as TransMLA when retrofitting existing checkpoints. Finally, because every large product in attention is an explicit
matrix multiplication with low-rank structure, the paper's framing points directly to randomized numerical linear algebra techniques —
sketching, sampling, and low-rank approximation of the score, weight, and cache matrices — as the natural next optimization layer.

## Limitations & open questions

The paper introduces no new method and reports no experiments, so its claims about savings rest on parameter and cache counts rather than
wall-clock time, quality retention, or downstream task scores. Hardware effects such as communication overhead, quantization to fewer bits
per float, kernel fusion, and memory bandwidth are acknowledged only implicitly through the bit-width factor and the remark that cache size
drives communication cost. Architectural guidance on gated feed-forward variants, normalization placement, and multimodal sharing is
descriptive rather than prescriptive, leaving open when each choice actually helps.

Several technical questions remain open. The exact-equivalence result for latent attention holds only without positional embeddings, so
characterizing how much the decoupled rotary path or approximate TransMLA-style conversion degrades quality across tasks and scales is left
for future work. The paper does not compare grouped-query, multi-query, and latent attention on equal quality budgets, nor does it quantify
the interaction between low-rank caching and randomization-based acceleration that motivated the workshop. Those gaps define the natural
follow-ups: benchmark converted versus natively trained latent models, profile cache versus compute trade-offs on long-context workloads,
and test whether sketching and sampling can compress the explicit factorizations further without breaking the attention distribution.
