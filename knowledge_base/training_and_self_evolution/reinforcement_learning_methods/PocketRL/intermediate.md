> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090 — Intermediate

## The problem

Reinforcement learning with verifiable rewards (RLVR), in which a language model is rewarded when a
program checks its answer as correct, has become a standard post-training stage for reasoning models,
following the recipe popularized by GRPO, the group-relative policy optimizer, and its use in
DeepSeek-R1, the influential open reasoning model. In practice this stage is dominated by memory cost
rather than raw computation, and that memory cost directly determines how many GPUs you must rent.
The paper frames two bottlenecks that together push typical 7B training onto multiple datacenter cards:
the Adam optimizer state for dense gradients, which stores two auxiliary buffers of the same size as
the weights, and the weight precision strategy, where training keeps a 32-bit master copy so that tiny
updates are not lost to rounding while inference keeps a separate 16-bit copy for fast generation.
Concretely, standard 7B training in the paper totals about 113 GiB of persistent memory, with 56.74 GiB
of optimizer state plus 28.37 GiB of FP32 master weights on top of 14.19 GiB each for training and
inference weights, which is why prior efforts such as Oat-Zero, the research-friendly alignment
framework, and SimpleRL-Zero, the zero-RL training codebase, used eight A100s and sixteen H100s
respectively for 7B models, while 27B fits previously needed up to eight H100s.

What makes this painful for a practitioner is not just the absolute size but the coupling between memory,
GPU choice, and cost per experiment. Consumer cards such as the RTX 5090, the 32 GB gaming-class GPU,
are roughly five times cheaper per hour than an H100 SXM, the 80 GB datacenter GPU, with mean rental
rates around $0.645 versus $3.282 per GPU-hour in the paper's equal-weighted average across Vast.ai,
RunPod, AutoDL, and Lambda, yet they cannot hold the standard 113 GiB footprint even with sharding or
CPU offloading without large slowdowns. Existing memory savers only partly help: LoRA, the low-rank
adapter method that trains a small side matrix instead of the full weights, removes most optimizer
state but confines the weight change to a fixed low-rank subspace, while gradient-compression methods
such as LoGRA, the low-rank gradient-sketch method using random projections, and GaLore, the gradient
low-rank projection method, and Flora, the resampled random-direction compressor, allow full-weight
updates but a random projection retains only a small fraction of each gradient on average. PocketRL asks
whether both memory costs can be cut at once without losing accuracy or speed, so that RLVR runs on far
fewer GPUs or on consumer hardware you can actually afford to iterate on.

## Main ideas

1. **ActGRA, activation-fitted gradient projection.** The core observation is that the gradient of a
linear layer is a weighted sum of that layer's input activations, and those activations are concentrated
in a few dominant directions, so the gradient itself usually concentrates in the same subspace. ActGRA
finds those directions with a single QR factorisation of sketched activations and projects both the
gradient and its optimizer state onto that small fitted basis, rather than onto a random basis as LoGRA
does. At rank 128 this retains about 45.5% of squared gradient norm versus about 7.3% for random
projection, which closely matches the theoretical r/k prediction, and swapping only the fitted basis for
a random one collapses 1.5B MATH-500 accuracy from 68.2% to 55.4% at update 500, showing the fit carries
most of the benefit while keeping the per-step cost at dr + d + kr scalars instead of 2dk.

2. **Quantized rounding remainder with shared training-inference weights.** The second idea replaces the
heavy FP32 master copy with BF16 training weights plus a tiny signed 4-bit counter per weight that stores
the rounding leftover in units of one-sixteenth of the local BF16 gap, updated with stochastic rounding
so small RL updates accumulate instead of vanishing. Because inference in modern serving stacks typically
uses 16-bit weights already, the same 16-bit training weights are reused directly for generation, which
saves a full separate 14.19 GiB inference copy that public codebases such as verl, the HybridFlow-based
RLHF framework, OpenRLHF, the distributed RLHF framework, and TRL, the Hugging Face RL library, would
otherwise hold. Together with ActGRA this cuts 7B persistent memory from 113 GiB to 18 GiB, with optimizer
state falling from 56.74 GiB to 0.61 GiB and the 28.37 GiB master copy replaced by a 3.04 GiB remainder,
for 2.5 bytes per weight total, and ablations show 4-bit, 8-bit, and FP32 master perform similarly while
removing the remainder drops MATH-500 from 69.05% to 60.9% at step 500.

3. **PocketRL low-cost RLVR system and cost-aware evaluation.** The paper combines the two mechanisms in
an open-source codebase built around Dr. GRPO, the debiased variant of GRPO that corrects length and
difficulty biases, and evaluates cost on a fixed workload of 16 prompts with eight sampled answers each
of up to 3,000 tokens, taking the cheaper of RTX 5090 and H100 configurations and converting time to
dollars with the provider-average rates quoted on 25 November 2026. This systems lens is what turns two
compression tricks into a usable recipe: 7B fits at 22.5 GiB peak on one RTX 5090 without CPU offloading
and 27B fits on four RTX 5090s, with measured 47% to 88% lower cost per step than the average across other
codebases at each model size and a full 7B run at $4.71 in 7.3 hours, less than 9% of the $54 to $1,077
range for comparable released 7B models.

## How it works

For a linear layer with weight matrix W in R^{d x k}, the batch gradient can be written as a sum over
tokens of outer products between output gradients and input activations, G = sum_t g_t x_t^T, which means
each row of G lies in the span of the activations seen in that batch. ActGRA exploits this by stacking N
sampled token activations into X_fit, drawing a small Gaussian sketch Omega, forming Z = (1/sqrt(N)) Omega
X_fit, and taking Q from Z^T = QR, so Q holds r orthonormal directions that emphasize activation directions
with large squared norm without ever forming G or running an SVD. The projected gradient S = GQ is then
computed directly from projected activations Q^T x_t as S = sum_t g_t (Q^T x_t)^T, which needs only dr
entries instead of dk, and the retention ratio rho(Q) = ||GQ||^2_F / ||G||^2_F measures how much squared
gradient energy survives; theory shows a random r-dimensional subspace keeps only E[rho] = r/k on average,
while the fitted basis provably recovers rho = 1 when rank(X) <= r and otherwise its miss is bounded by
missed activation energy weighted by output-gradient scale.

The optimizer built on top of S is a compressed form of Adam, the adaptive moment optimizer, with first
moment M tracked on S and a single scalar second moment v_i per row in the style of LoGRA's RowAdam,
updated as M <- beta1 M + (1-beta1) S with beta1 = 0.9 and v_i <- beta2 v_i + (1-beta2)(1/r) sum_j S_{ij}^2
with beta2 = 0.95 and epsilon = 1e-8. After bias correction the compressed update U is lifted back with
W <- W - eta c U Q^T, where eta is the learning rate, by default 1e-6 constant, and c = k/r compensates for
projection energy loss, and the basis is refit every T = 8 updates with momentum carried as M <- M Q_old^T
Q_new so direction information survives the change of subspace. In parallel, each BF16 weight w_t carries a
signed 4-bit count n_t initialized at zero, the tentative update u_t = w_t + (n_t/16) h(w_t) + Delta w_t is
rounded to BF16 as w_{t+1}, where h(w) is the BF16 spacing at that magnitude, and the leftover is stored via
stochastic rounding as n_{t+1} = sround(16 (u_t - w_{t+1}) / h(w_{t+1})), which is sufficient to accumulate
updates far smaller than one BF16 step without a full FP32 copy.

In the reference setup the method targets attention and MLP weights at rank r = 128, uses gradient-norm
clipping, a 4,096-token context with 3,000-token max response, sampling temperature 1 and top-p 1, 16 prompts
per rollout with eight responses each, and Dr. GRPO as the objective, training Qwen2.5-Math-1.5B and
Qwen2.5-Math-7B, the math-specialized Qwen base models, for 700 and 500 updates respectively, plus
Qwen3.8-27B, the larger Qwen chat model, for 100 updates. The 1.5B runs use a one-byte remainder variant with
factor 254 clipped to [-127, 127] rather than the 4-bit version, and evaluation throughout is avg@8, the
fraction correct across eight samples per question at temperature 1, which rewards consistent reasoning rather
than a single lucky greedy decode. Peak footprints of 15.8 GiB at 1.5B, 22.5 GiB at 7B, and 31.1 GiB per GPU
at 27B are what let the small runs stay on a single 32 GB card while competing baselines need two to four
GPUs at 7B or fail with out-of-memory on eight RTX 5090s at 27B.

## Evidence & results

The headline memory result is direct: persistent 7B memory falls by 84% from 113 GiB to 18 GiB, driven by
optimizer state shrinking from 56.74 GiB to 0.61 GiB and the FP32 master disappearing in favor of a 3.04 GiB
remainder, with shared 16-bit weights removing the duplicate inference copy. That translates into speed and
cost on the fixed 16x8x3000-token workload: on one H100 PocketRL completes 100 RL updates in 1.8 hours, 61%
less than the 4.6 hours for TRL as next fastest at 7B, and moving to RTX 5090s cuts PocketRL cost by 72% at
7B and 51% at 27B to $1.40 per 100 steps on one card at 7B and $23.59 per 100 steps on four cards at 27B,
which are 78% below Oat at $6.42 for 7B and 77% below LoGRA at $102.82 for 27B. At 27B the paper reports
PocketRL taking 4.3 hours on four H100s, only 9% more than LoGRA's 3.9 hours on eight H100s, so the saving
comes with roughly matched throughput rather than a large slowdown.

Accuracy is measured by training on 8,552 level 3-5 problems from MATH, the competition-math training set,
and reporting avg@8 at temperature 1 on six sets spanning MATH-500, the 500-problem MATH subset, AIME 2024
and AIME 2025, the American Invitational Mathematics Examination sets, AMC 2023, the American Mathematics
Competition set, Minerva Math, the quantitative-reasoning suite, and OlympiadBench, the olympiad-level
multimodal benchmark, averaged over three seeds with seeds 42, 7, and 101. At 1.5B ActGRA finishes at 32.9%
six-set mean versus 32.5% for LoGRA and 30.3% for Dense uncompressed Adam, and at 7B it finishes at 43.0%
versus 41.8% and 40.1%, with 7B MATH-500 at 79.9% versus 77.6% for LoGRA, supporting the claim of no observed
loss versus dense and even a small edge that the authors hypothesize comes from low-rank updates fitting less
noise in sampled rewards. Released-model comparison puts PocketRL-1.5B at 32.9% versus a 33.2% released mean
and PocketRL-7B at 43.0% versus a 42.1% released mean, while full-run cost is $5.31 at 1.5B and $4.71 at 7B
against next-cheapest released costs 18.7x and 11.5x higher, and at 27B ActGRA lifts the base from 80.85% to
94.3% on MATH-500 and from 47.87% to 64.7% mean, confirming the recipe scales beyond small models.

Ablations isolate why each piece matters and where it is robust. Retention measurements show LoGRA at rank
128 keeps 7.3%, near the 7.35% random theory prediction, while ActGRA keeps 45.5%, and LoGRA needs rank 512 to
match ActGRA at rank 32, yet final accuracy is fairly flat in rank with 68.2% at rank 128 versus 67.7% at rank
32 on 1.5B MATH-500 at update 500. Learning rate is the sensitive knob: raising ActGRA from 1e-6 to 4e-6 gives
68.8% but 1e-5 collapses to 51.7%, the Predicted-KL controller variant scores 65.9% below the 68.2% default,
and for reference LoRA peaks at 68.8% at 2e-5 but crashes at 2e-4. Answer length shortens for all RL methods
relative to roughly 1,100-token base outputs, with ActGRA slightly shortest at 648 versus 672 and 673 tokens
at 1.5B and 593 versus 625 and 625 tokens at 7B for ActGRA, LoGRA, and Dense, so efficiency gains do not come
from verbose exploitation, and 4-bit versus 8-bit versus FP32 master train similarly, indicating 4 bits suffice.

## How to apply it

If you already run RLVR with a GRPO-family objective, treat PocketRL as a drop-in memory upgrade rather than
a new algorithm: keep your reward verifier and rollout logic, switch the optimizer for linear layers to the
ActGRA compressed Adam, and switch weight storage to shared BF16 plus the 4-bit remainder. Start from the
paper defaults of rank 128, refit every 8 steps on sampled batch activations, beta1 0.9, beta2 0.95, epsilon
1e-8, constant learning rate 1e-6 with gradient clipping, and the 16-prompts by 8-responses rollout with up to
3,000-token responses, since those are the settings behind the $1.40 per 100-step 7B figure on one RTX 5090.
Monitor retention rho if you expose it, because a large drop toward the r/k random baseline signals that your
activations are not concentrated or your sketch batch is too small, in which case increasing N or refitting
more often is cheaper than blindly raising rank, given the flat 32-versus-128 accuracy result.

Use the cost logic explicitly when planning runs: profile ten updates after one warm-up on the smallest GPU
count that completes a step, extrapolate linearly to your target update count, here 500 at 7B or 100 at 27B,
and multiply by current per-GPU-hour means rather than trusting the paper's November 2026 snapshot, since
Vast.ai medians, RunPod Community, AutoDL, and Lambda move independently. Prefer a single RTX 5090 for 1.5B
and 7B iteration and four RTX 5090s for 27B exploration, and only fall back to H100s when throughput dominates
budget, because the paper's 44% time increase from 7.6 to 10.9 hours when moving 7B from H100 SXM to RTX 5090
is outweighed by the 72% cost drop from $24.79 to $7.01 in that profile. Evaluate with avg@8 at temperature 1
across more than just MATH-500, ideally the full six-set suite of 1,547 questions with one greedy plus eight
sampled responses per question and the Qwen-Math prompt or native chat template as appropriate, so you detect
regressions on harder sets like AIME that a single MATH-500 number can hide.

## Limitations & open questions

The empirical scope is narrow by the authors' own account: all accuracy evidence comes from six mathematics
test sets on one model family at 1.5B, 7B, and 27B scales, with Qwen2.5-Math and Qwen3.8-27B as the only bases,
so transfer to other domains such as code, science QA, or instruction following, to other families with
different activation spectra, and to even larger models remains unproven and was noted as beyond available
resources. Cost savings are similarly contingent, because they depend on volatile GPU rental prices and
availability outside the authors' control, including the roughly 5x RTX 5090 versus H100 gap and the absence
of Lambda RTX 5090 quotes at the time, so a practitioner should re-estimate with live quotes and with their
own cluster's power and queue-time costs before promising a fixed $4.71 budget. Open technical questions
include why compressed updates slightly beat dense on the six-set mean, whether higher ranks, different refit
schedules, or combinations with quantization methods such as QLoRA, the quantized low-rank adapter, CompAct,
the compressed-activation trainer, or FlashOptim, the memory-efficient optimizer, would stack or interfere,
and how the shortening of answers interacts with reward hacking on longer reasoning tasks that the current
3,000-token cap and 8,552-problem MATH slice may not stress.
