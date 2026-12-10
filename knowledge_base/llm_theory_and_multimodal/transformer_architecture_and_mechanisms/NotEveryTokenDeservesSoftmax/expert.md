> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Not Every Token Deserves Softmax

Attention Routing Kernels (Ark) reframe efficient attention as a per-entry
memory decision: each token in each KV group of each layer goes either to
a KV cache (exponential kernel) or to a fixed recurrent state (linear kernel),
with every query reading both under one shared decay and normalizer.
Headline: Transformer-class recall and QA at ~10% of KV memory and up to
3.8x faster long-context decoding. The expert question: what is load-bearing,
and where does it break?

## Claims vs. evidence

- **Claim: ~10% retention preserves recall.** Largely supported. At 400M/15B,
800M/32B, 2B/200B tokens on SlimPajama, Ark matches Transformers and 1:4/1:6
GLA/GDN hybrids on SWDE, FDA, SQuAD, NIAH-1/2/3 at 2K-8K while storing 25-42%
fewer elements than hybrids and ~90% less than Transformers.
- **Claim: smallest footprint on harder suites.** Supported with caveat. On 2B
RULER/BABILong Ark totals 25.3M elements vs 234.9M for the Transformer and leads
on aggregation/QA (FWE ~59-60, QA-Sq 42.6/38.6/30.3), but GDN 1:4 dominates
multi-item NIAH (MK2 97.8/93.8/84.4 vs Ark 50.2/33.0/15.6).
- **Claim: beats training-free eviction at equal memory.** Strongly supported,
the cleanest comparison. Vs StreamingLLM, H2O, SnapKV, AdaKV at matched
10.5M/15.7M/25.3M elements, Ark wins nearly every column (800M FDA 81.3 vs 41.9;
2B NIAH-3 8K 88.4 vs 37), even against the per-task best-policy oracle.
- **Claim: memory savings become speed.** True for decode, conditional for prefill.
On one H100 at 2B, decode is faster at every prompt length (1.8x over GLA 1:4,
3.8x over FlashAttention-4 at 64K); prefill overtakes full attention only from
~8K upward (1.98x at 64K, 1.20x over the hybrid).
- **Claim: selection matters more than budget.** Convincingly shown. Learned routing
at ~10% beats random/periodic by 1.8-4.7x on extraction and is the only ~10% policy
to solve UUID needles (70-75% vs <7%); random trails even with 4.6x more KV entries.
Rerouting answer tokens to recurrence cuts mean recall ~6x (52.1 to 8.4).
- **Claim: commonsense intact.** Plausible but weak for Ark specifically. Zero-shot LM
stays within ~1 point of best at every scale, yet all-recurrent routing retains
94-101% there — so commonsense tests the decay, not the router.

## Genuinely new vs. repackaged

- **Genuinely new: per-entry kernel choice with shared decay and denominator.**
Prior hybrids fix the split per layer (Jamba, Zamba, Samba, Nemotron-H) or per head
(Hymba, DuoAttention), or update both memories per token (Oryx). Ark assigns each
(layer, KV group, position) entry to exactly one memory, keeps positional weighting
identical either way, and merges by log-mass weighting. That is the real contribution.
- **Genuinely new: write-time router trained by sampled-softmax distillation plus
pooled floor.** Sigmoid-per-(layer,group) router sees only the current token; KL
between full decayed softmax and relaxed routed mixture on |Q|=10 sampled queries,
plus one-sided per-sequence floor (c*_lin=0.9) pooled over layers/groups with adaptive
weight and straight-through gradients. Backbone detached from router loss by design.
- **Repackaged with care: the efficient split.** Packed retained-key attention with
prefix-scan metadata and L(t)-L(p) offsets extends FoX/forgetting attention; log-space
chunkwise linear recurrence with masked retained keys and stable Merge follows
GLA/Mamba-2. Substantial Triton engineering (FP32 online softmax, no re-indexing),
but known primitives.
- **Repackaged: ablated defaults.** 1+elu, per-branch QK-RMSNorm, linear-only LoRA
adapters before norm, no convolutions, decay everywhere are selections, not inventions.
Value is the negatives: convolutions hurt recall, NoPE-every-sixth helps FDA but
collapses NIAH-2 (78.4 to 33.0), |Q|=0 collapses to ~99.8% compression.
- **Closest prior art handled honestly.** HAM is correctly distinguished: Ark routes
per KV group, excludes retained entries from recurrence, supervises from sampled full
softmax under one normalization and shared decay.

## Weaknesses and blind spots

- **Write-time prediction is fundamental.** Router commits before future queries arrive,
guessing recall need from the current token alone. No query-aware correction, no
rerouting, no recovery for tokens that become important late.
- **Soft train-time budget, still linear at inference.** Floor is an EMA-adapted penalty,
not a hard cap; measured retention overshoots nominal (10.6%). Cache still grows
linearly at ~0.1x the Transformer rate — better slope, same asymptotics, no adaptive budget.
- **Weakest-possible dynamics.** Single scalar gate vs GLA per-channel decay and GDN delta
rule. Paper attributes the hard-needle gap (multi-key UUID at 8K) to this, confounding
memory-saving and dynamics claims; routing plus richer updates is untested.
- **Evaluation stops short of the regime that matters.** Recall at 1K-8K; throughput to 64K
but no quality at 64K. No multi-turn shifting-query tests, no noisy real corpora beyond
needle haystacks and truncated NQ/DROP, no 32K+ recall curves.
- **Production costs under-accounted.** Carried-scalar math at T=8192 omits hybrid conv
caches, transient summaries, packing metadata, workspace traffic. One-H100 BF16/FP32-state
CUDA-graph numbers with custom Triton kernels do not transfer without porting effort.
- **All-KV result cuts both ways.** Forcing all entries to KV cache halves SWDE/FDA instead
of restoring them — proof of co-adaptation, but also proof Ark weights are no longer a usable
Transformer and cannot fall back to full attention. The 10% point is locked in.
- **Provenance gap.** Consulted notes record code at github.com/goombalab/ark but no authors
or affiliations, so credibility, maintenance, and license cannot be judged here.

## Applicability

Ark fits long-context, retrieval-heavy, decode-bandwidth-bound work: long-document QA,
extraction over heterogeneous lakes, multi-needle search, agentic traces re-reading tool
outputs. Poor fit for dense late-matter tokens (long reasoning chains, far-apart code
definitions), hard worst-case caps, or stacks without custom kernels.

**Relevance to my work**
- **AI/ML engineering:** use per-entry routing as the reference KV-budget design; replicate
|Q|-sampling distillation plus pooled one-sided loss before inventing sparsity losses;
benchmark at matched carried-elements and against best-eviction oracles as Ark does.
- **Agentic systems:** write-time routing is a caution — agent queries arrive late, so
commit-at-write risks evicting the tool output the next step needs; prefer query-aware or
re-routable variants and test UUID-style recall over full tool histories first.
- **Elisity data platform:** SWDE/FDA-style field-value extraction over network/identity
corpora is Ark's proven strength and maps to QA over device, policy, telemetry stores;
10x cache cut plus ~2-4x decode speedup matters for concurrency, pending 32K+ quality,
hard-cap, and Triton-on-fleet validation.

## What this changes

- **Decision granularity moves from layer to entry.** Allocate KV by learned per-token,
per-group need under a global floor, not hand-tuned layer ratios. Hybrids will copy this
even if they keep richer decays.
- **Eviction-after-training loses status.** Post-hoc discarding from full-cache-trained models
is dominated by joint learned retention plus readable compressed fallback. Compare future
methods against learned routing, not just bigger caches.
- **Decay richness reframed as orthogonal.** Hard-needle gap blamed on scalar gating predicts
the next step: routing plus per-channel/delta-rule updates, with GQA/MLA/YOCO stacked below.
- **Unchanged:** linear memory growth, write-time guessing of the future, and commonsense
benchmarks that cannot separate a good router from a good decay.

## Verdict

Ark is a well-evidenced, well-ablated step toward input-adaptive memory: best on extraction
and decode throughput, honest about the GDN gap and soft budget, novel in granularity and
supervision. Not a drop-in Transformer replacement — co-adaptation lock-in, linear growth,
untested 32K+ quality, and kernel dependence make wholesale adoption premature. Prototype on
proven ground (long-document extraction/QA) while watching routing-plus-richer-decay. **trial**
