> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Not Every Token Deserves Softmax — Intermediate

## The problem

Long-context Transformers slow down and run out of memory because softmax attention compares every
query against every past key through an exponential kernel that does not factorize. That design
forces the model to keep every past key and value in a KV cache that grows linearly with context
length, so cache size dominates long-context inference memory, while training pays quadratic
pairwise cost in sequence length.

Linear attention and related state-space models fix the memory side by replacing the exponential
kernel with a factorizable linear kernel through a non-negative feature map. Because the kernel
factorizes, the whole past compresses into fixed-size recurrent states that are cheap to carry,
updated incrementally token by token. The price is recall: a bounded state cannot recover individual
tokens exactly, so precise copying and associative recall suffer.

Existing hybrids interleave whole attention layers with whole recurrent layers, but that split is
too coarse. Every attention layer still caches every token, so memory still grows with length, and
capacity cannot concentrate where retrieval actually needs it. The paper builds on evidence that
retrieval depends on exact attention running through only a handful of heads and, within them, only
a few tokens. In other words, the capability that separates attention from recurrence lives in a
small set of tokens, not spread evenly across layers. The problem is therefore how to give exact
memory to the few entries that need it and compressed memory to everything else, decided per token
rather than per layer.

## Main ideas

1. **Per-entry kernel routing with shared decay and shared denominator.** Ark defines an entry as one token within one KV group of one layer and routes each entry to exactly
   one kernel: retained entries stay in a KV cache read through the exponential kernel, while all
   other entries fold into a fixed-size recurrent state read through the linear kernel. Both
   branches share one temporal decay and one normalizer, so positional weighting is identical
   whichever memory holds an entry and routing changes only how content is compared.

2. **Causal write-time router trained by distillation under a compression floor.** The router is a per-layer, per-KV-group sigmoid score with a threshold, decided from the current
   token alone before any future query arrives, so decoding can commit each entry to one memory
   immediately and the decision is shared by all query heads in the group. It is supervised by a
   relaxed mixture of branch-normalized distributions against the full decayed softmax teacher with
   KL averaged over a small sampled query set, plus a one-sided squared shortfall penalty enforcing
   at least a target fraction of entries to the recurrent state pooled over all layers and groups.

3. **Complementary branch design for exact retrieval plus compression.** Each Ark layer pairs the mixer with a gated MLP, projecting to values, router scores, decay gates,
   and per-branch queries and keys, then routing, joint readout, RMS normalization, swish output
   gating, and projection back. The linear branch alone receives low-rank query-key adapters before
   per-branch query-key RMS normalization with 1-plus-elu features and no short convolutions,
   because one shared projection cannot serve both exact retrieval over few entries and compression
   of all others.

4. **Exact efficient split into packed attention and masked chunkwise recurrence.** Once routing is fixed the branches run independently and interact only through the shared
   denominator, with no re-indexing of time so decay covers intervening tokens in both branches. The
   exponential branch packs retained entries with prefix-scan metadata and original positions plus
   cumulative log-forget offsets and skips future tiles with FP32 online softmax, while the linear
   branch runs a three-stage log-space chunkwise recurrence over the full sequence with retained
   keys masked out, storing normalized means and log-masses and merging branches by softmax over
   log-masses.

5. **Homogeneous allocation without hand-tuned layer ratios.** Because the router sets how much each layer and KV group keeps, every layer is the same Ark block
   and KV-cache size can vary across layers, groups, and inputs, concentrating where the linear
   kernel would represent entries poorly. Training cost is a linear recurrent pass plus pairwise
   attention over retained keys only, and inference cost is a fixed recurrent state plus retained
   entries, giving about one-tenth the pairwise work of full attention at the default 10% retention
   target compared with 100% retention in a Transformer.

## How it works

At write time, each new token is scored once per layer and KV group. A score above threshold keeps
the entry in the KV cache for exponential-kernel reads; a score at or below threshold folds it into
the recurrent state for linear-kernel reads. Every later query in that KV group then reads both
memories under one shared normalizer: the retained set contributes pairwise exponential terms with
cumulative forget-factor decay, and the compressed set contributes through recurrent states that
accumulate feature-mapped keys and values with the same decay. Because decay applies equally to both
branches, an entry keeps the same positional weight either way.

Router training never sees future queries at decision time, so it learns to predict which entries
the linear kernel would represent poorly. The approximation loss mixes the two branch-normalized
distributions with the soft router scores and penalizes deviation from the decayed softmax teacher
on sampled queries, using 10 sampled queries per sequence compared with 0 queries when only the
budget loss is active. The budget loss measures the realized linear fraction over all entries in a
sequence pooled across layers and groups and penalizes only shortfall below the target compression
rate, with an adaptive weight that grows while the batch compresses too little and shrinks once it
compresses enough. Backbone representations, branch scores, and decay factors are detached so only
the router learns from these losses, trained solely by language modeling for the backbone, with
straight-through gradients for the hard decision.

For computation, routing is fixed first and the two branches separate exactly. The exponential
branch gathers retained keys into a contiguous packed buffer with original positions, per-query
retained counts for causal frontiers, total retained counts for padding masks, and cumulative log-
forget values for decay offsets, then runs tiled attention where future-only tiles are skipped and
only boundary tiles need masking. The linear branch instead runs over the full sequence with no
packing metadata because about 90% of entries take this path compared with about 10% taking the
exponential path, masking retained keys to negative infinity in log space while keeping forget gates
on the full timeline. Prefill runs local attention plus chunk summaries, a sequential state scan
combining log-masses and normalized means, and a query readout combining decayed boundary state with
local keys. Each branch returns a normalized output plus a log-mass, merged by softmax over log-
masses so the result equals the jointly normalized routed output without forming raw sums. At
decoding, an entry routed to recurrence updates the state while an entry routed to the cache appends
key, value, position, and log-forget value while the existing state still decays, and every query
reads both memories.

## Evidence

Across models trained from scratch on SlimPajama at about 400M parameters for 15B tokens compared
with about 800M parameters for 32B tokens and about 2B parameters for 200B tokens, with grouped-
query layouts matched to Transformer baselines and a 10% KV-retention target compared with 100%
caching in Transformers, Ark matches Transformers and 1-to-4 and 1-to-6 gated-linear-attention and
gated-delta-net hybrids on SWDE, FDA, SQuAD, and needle-in-a-haystack probes at 2K to 8K context
while storing 25% to 42% fewer elements than hybrids on recall tables. Its main gap is on the
hardest UUID needles at long context where gated-delta-net hybrids lead, which the paper attributes
to richer per-channel and delta-rule decay rather than to memory budget.

On the extended 2B RULER and BABILong suite at 2K to 8K context, Ark carries the smallest footprint
at 25.3M total elements compared with 234.9M total elements for the RoPE Transformer, a reduction to
about one-tenth the Transformer memory. It leads on several aggregation and question-answering tasks
such as frequent-word extraction at 59.3 to 60.3 accuracy across 2K to 8K compared with much lower
hybrid scores on the same task, and SQuAD-based QA at 42.6 stepping down to 30.3 from 2K to 8K
compared with lower Transformer and hybrid scores at matched lengths, while trailing gated-delta-net
1-to-4 on multi-item needle retrieval such as NIAH-MK2 at 50.2 stepping down to 15.6 for Ark
compared with 97.8 stepping down to 84.4 for gated-delta-net 1-to-4 across 2K to 8K.

On open-book document QA over TriviaQA, DROP, and Natural Questions truncated to 512 to 2048 tokens,
Ark averages 39.5 accuracy compared with 40.9 accuracy for the best gated-delta-net 1-to-6 hybrid, a
gap of within 1.4 points, while sitting ahead of both gated-linear-attention hybrids and NoPE and
forgetting-Transformer baselines at the smallest footprint of 25.3M elements compared with 37.5M to
239.5M elements for baselines. On zero-shot commonsense language modeling Ark stays within one point
of the best model at every scale while using about one-tenth the Transformer KV memory compared with
full caching, and stores 45% fewer elements than 1-to-4 hybrids at 2B scale.

Against StreamingLLM, H2O, SnapKV, and AdaKV applied post-hoc to full-cache Transformers at matched
memory, Ark beats even the per-task best eviction policy on nearly every task because eviction
discards entries chosen by a full-cache-trained model while Ark learns retention and keeps the rest
readable in recurrence. For example, at 800M scale Ark reaches 81.3 FDA accuracy compared with 41.9
FDA accuracy for the best eviction policy at the same 15.7M-element budget, and at 2B scale Ark
reaches 88.4 NIAH-3 accuracy at 8K compared with 37 accuracy for the best eviction policy at the
same 25.3M-element budget.

Throughput on one H100 GPU for 2B models shows smaller memory turning into speed: decoding is faster
at every prompt length and reaches 3.8 times the throughput of FlashAttention-4 full attention at
64K context compared with equal-accuracy full attention, and 1.8 times the throughput of the gated-
linear-attention 1-to-4 hybrid at 64K compared with the stronger hybrid baseline. Prefill first
outpaces full attention at 8K prompt length compared with shorter prompts where tiled full attention
wins, reaching 1.98 times full attention and 1.20 times the hybrid at 64K compared with the same
baselines at the same length. The decode memory model predicts Ark uses fewer logical accesses than
full attention beyond about 136 tokens of average context compared with longer contexts where the
recurrent-state overhead dominates, for head dimensions of 128 and 10% retention.

Ablations at 400M show 1-plus-elu beating ReLU on SWDE at every query-group size compared with ReLU
losing at every size, query-key RMS normalization helping all three extraction scores compared with
no normalization, linear-only adapters before normalization giving the best SWDE and FDA accuracy
compared with adapting both branches or adapting after normalization, no benefit from convolutions
compared with the convolution-free default, decay needed in every layer compared with sparse NoPE
variants that trade gains for losses, and router supervision needing only one sampled query to avoid
collapse compared with zero queries that compress 99.76% of entries and collapse retrieval, with 10
queries chosen as cheap and sufficient compared with up to 200 queries that add only mild gains.
Analysis of the trained model shows the roughly 10% retained entries carry nearly all retrieval
ability compared with forcing all entries to one memory: forcing everything to recurrence keeps 94%
to 101% accuracy on commonsense tasks compared with learned routing but drops FDA to 0% compared
with 71.9% under learned routing, forcing everything to KV cache roughly halves SWDE and FDA
compared with learned routing, and moving only answer tokens to recurrence cuts mean recall about
sixfold from 52.1% mean accuracy to 8.4% mean accuracy compared with learned routing, confirming
learned content-dependent selection matters more than cache size alone since random and periodic
allocation trail even with 4.6 times more KV entries than the learned router.

## How to apply it

Use Ark when long-context serving is memory- or bandwidth-bound and recall concentrates in sparse
answer spans rather than in every token. Set the compression target near the paper default of 90% to
recurrence with 10% retention compared with full caching, then let the per-sequence pooled budget
decide where retention goes instead of fixing per-layer quotas, so layers and KV groups that need
exact recall keep more while others keep almost none.

Train the router jointly from scratch with distillation against the decayed softmax teacher on a
small sampled query set such as 10 queries per sequence compared with full quadratic supervision
over all queries, keeping backbone representations detached and using straight-through gradients for
the hard decision. Keep the shared scalar decay in every layer for the default build compared with
sparse NoPE variants that hurt some needle tasks even when they help loss, use 1-plus-elu features
with per-branch query-key normalization and linear-branch-only low-rank adapters before
normalization compared with ReLU, exponential features, or shared projections, and omit short
convolutions compared with convolution-augmented variants that did not improve recall here.

For serving, plan capacity as a fixed recurrent state plus a retained-entry cache that grows at
roughly one-tenth the full-attention rate compared with linear growth at the full rate, and expect
the win to appear in decode throughput first at long prompts such as 8K and beyond compared with
short prompts where attention is a small share of work. Do not replace learned routing with post-hoc
eviction at the same memory budget: at matched element counts such as 15.7M at 800M and 25.3M at 2B,
eviction trails by tens of points on extraction and UUID-needle recall compared with Ark because
discarded tokens are gone rather than compressed. If harder multi-key long-context needles dominate
the workload, consider pairing per-entry routing with richer per-channel or delta-rule decay
compared with the current single scalar gate, since that is where gated-delta-net hybrids still lead
despite Ark using less memory.
