# Mays, Benjamin Kinsella, Wyatt Thompson, Johannes

Mays, Benjamin Kinsella, Wyatt Thompson, Johannes Heidecke, Amelia Glaese, and Tejal Patwardhan.
PaperBench: Evaluating AI’s Ability to Replicate AI Research, 2025. URL `[https://arxiv](https://arxiv.org/abs/2504.01848)` _._ `org/abs/`
`2504` _._ `[01848](https://arxiv.org/abs/2504.01848)` . arXiv preprint arXiv:2504.01848.

[38] Fanqing Meng, Lingxiao Du, Haocheng Lu, Qiguang Chen, Ziqi Zhao, Zijian Wu, Jiayuan Zhuo, Mengkang

Hu, and Michael Qizhe Shieh. RSIGym: A Flexible Environment for Recursive Self-Improvement, 2026.
URL `https://arxiv` _._ `[org/abs/2610](https://arxiv.org/abs/2610.10310)` _._ `10310` . arXiv preprint arXiv:2610.10310.

[39] Ben Rank, Hardik Bhatnagar, Ameya Prabhu, Shira Eisenberg, Karina Nguyen, Matthias Bethge, and

Maksym Andriushchenko. PostTrainBench: Can LLM Agents Automate LLM Post-Training?, 2026. URL
`https://arxiv` _._ `[org/abs/2603](https://arxiv.org/abs/2603.08640)` _._ `08640` . arXiv preprint arXiv:2603.08640.

[40] Xinming Tu, Tianze Wang, Yingzhou Lu, Kexin Huang, Yuanhao Qu, and Sara Mostafavi. Who Guards

the Benchmarks? Automated Auditing of LLM Agent Benchmarks, 2026. URL `[https://arxiv](https://arxiv.org/abs/2604.24955)` _._ `org/abs/`
`2604` _._ `[24955](https://arxiv.org/abs/2604.24955)` . arXiv preprint arXiv:2604.24955.

[41] Charlie Masters, Ziyuan Liu, and Stefano V. Albrecht. Rollout Cards: A Reproducibility Standard for

Agent Research, 2026. URL `https://arxiv` _._ `[org/abs/2605](https://arxiv.org/abs/2605.12131)` _._ `12131` . arXiv preprint arXiv:2605.12131.

21

StackEvolve: Autonomous Optimization of AI Systems Technical Report

**A1** **System Configurations and Verification Modules**

 - **Target Models and Hardware:** All training and serving runs execute on 8-GPU nodes evaluating **Qwen3.5-**

**35B-A3B** (hybrid Gated DeltaNet + 256 routed experts) and **Qwen3.5-9B** (dense, with preserve-thinking

chat formatting for multi-turn coding). Default milestones keep full BF16 precision across all modules,
while selective MoE-FP8 applies blockwise 128 _×_ 128 E4M3 quantization exclusively to inference-side 3D
routed `FusedMoE` GEMMs while keeping Learner, Attention, GDN, MoE routers, LM head, KV cache, and

the MTP drafter (explicitly guarded against quantization) in BF16/FP32. On dense Qwen3.5-9B RL, the
evolved stack executes in BF16 with native MTP ( _k_ =3).

 - `verl` **Milestone Progression:** Frozen tuned BF16 baseline _→_ Kernel & Scheduling Stage (25 AI-authored
BF16 patches) _→_ + Native MTP ( _k_ =3, contract-ratified) _→_ + Selective MoE-FP8 (contract-ratified; perblock replay receipts in Table 7) _→_ Final Release Stack (+ sticky least-loaded episode router + async

local-NVMe checkpointing).

 - **Cross-Stack Scope and** `Slime` **Per-Merge Breakdown:** Standalone `vLLM` `0.19.1` warm baseline _→_ evolved
trunk (4 verified merges: 3 steady-state serving plus 1 persistent-cache startup); `Slime` long-context multi
turn trunk (audit cohort: 32 proposals, 4 merges; extended campaign: 146 proposals, 10 merges): first-fit
decreasing (FFD) packing (+4 _._ 1%), TP+CP compaction (+2 _._ 6%), capacity-bounded bin packing (+9 _._ 4%),
suffix BPE tokenizer ( _−_ 84 _._ 0% env latency / 255 _×_ re-tokenization), zero-advantage backward skip (+45 _._ 3%),
runtime microbatch regrouping (+24 _._ 6%), shared-expert overlap (+4 _._ 5%), compact LM-head (+7 _._ 7% /

_−_ 24 _._ 6 GiB VRAM), SGLang `lpm` rollout ( _−_ 13 _._ 1% latency), and isolated forward skip (+62 _._ 5%; final trunk
max _|_ ∆logprob _|_ = 0 _._ 0158 _≤_ 0 _._ 15).

 - **Verification Core Modules:** The frozen verification core spans 6 modules totaling 3,266 lines of Python:
static AST invariants, zero-dependency Empirical-Bayes moderated- _t_ sequential AB/BA statistics, checksummed evidence bundling isolated from untrusted author notes, symlink-refusing ( `O_NOFOLLOW` ) read-only

mirroring and pre-tool hooks, post-merge whole-step accounting and rollback, and an offline incident

regression suite (17 sanitized fixtures).

 - **Project Page and Artifact Release:** [An interactive project page accompanies this preprint with sanitized](https://chihaya-anon-chan.github.io/StackEvolve/)

case walkthroughs, the 471-proposal audit explorer, and key AI-discovered patch summaries. Subsequent

open-source releases will package the cluster-agnostic StackEvolve verification harness, 3-stack adapters,

and incident regression fixtures alongside the evolved `verl` Qwen3.5 training recipes, the 5-stage ablation
harness, and the upstream `vLLM` `0.19.1` multi-turn alignment guard.

**A2** **Statistical Calibration, Per-Block Ablation Receipts, and FP8 Checks**

**Prior Calibration and Non-Inferiority Variant.** For each benchmark schema, StackEvolve estimates the
empirical noise scale _s_ 0 across recent scale-compatible historical proposals (excluding the candidate under test)
by normalizing each proposal’s within-batch log-ratio variance _s_ [2] [by the exact median] _[ m][χ]_ [2][(][df] _[j]_ [)][ of] _[ χ]_ [2] _[/]_ [df] _[j]_ [—a]

[2] _j_ [by the exact median] _[ m][χ]_ [2][(][df] _[j]_ [)][ of] _[ χ]_ [2]

df _j_ _[/]_ [df] _[j]_ [—a]

median _j_ ( _s_ [2] _j_ _[/m][χ]_ [2][(][df] _[j]_ [))][ (falling]

_χ_ [2] median correction keeping small-df scale estimates well-calibrated: _s_ 0 =

√︂

back to registered A/A null calibration when fewer than three historical anchors exist). Candidates clearing
_t_ eff _>_ 0 and _p_ one _<_ _α/|L|_ ( _α_ =0 _._ 05, nominal tail evaluated via the regularized incomplete-beta Student- _t_
CDF) advance with a Bayes-shrunk gain estimate ( _e_ _[d]_ [¯] _−_ 1) _t_ [2] ef [For memory or stability patches, the same]

1+ _t_ [2] eff [.]
moderated- _t_ machinery supports one-sided non-inferiority testing ( _H_ 0 : _µ_ _≤−δ_ NI vs. _H_ 1 : _µ_ _> −δ_ NI) using
smooth prior-df weighting dfeff = ( _n −_ 1) + _ν_ 0 _s_ [2] 0 _[/]_ [(] _[s]_ [2] 0 [+] _[ s]_ obs [2] [)][.]

**Per-Block Paired Ablation Receipts.** Each paired AB/BA block executes parent ( `A` ) and candidate ( `B` ) backto-back on the identical 8-GPU node with balanced order reversal (one `AB` and one `BA` block per stage), exact

workload conservation, and runtime activation checks. Table 7 records all 10/10 completed 262k-context

ablation blocks, original valid token denominators, and observed MTP acceptance rates; Table 8 records the

balanced 2-block (Block 0 AB + Block 1 BA) same-window whole-step comparison between the frozen BF16

baseline and the final release stack, including full per-block PPO KL and clip-fraction diagnostics; and Table 9

documents the follow-up deterministic 8-GPU multi-turn KL probe.

**Multi-Turn** **Rollout-to-Actor** **KL** **Probe** **(Upstream** `vLLM` `0.19.1` **Concurrency** **Guard).** Following the

Block 1 KL alert above, we audited why single-turn 9B math RL sustained low PPO KL while continuous multi
turn batching elevated rollout-to-actor KL. Code inspection identified an upstream `vLLM` `0.19.1` concurrency

bug under aligned Mamba caching with asynchronous scheduling and MTP: the accepted-token count buffer

22

StackEvolve: Autonomous Optimization of AI Systems Technical Report

Table 7: **Per-Block Full-Context (262k) Paired Ablation Receipts (8-GPU Node, 10/10 Blocks Complete).**

Update rows report actor-update wall time and median normalized latency (ms per 1k original valid tokens);

rollout rows report aggregate request-seconds and observed MTP acceptance rate.

**Ablation Stage** **Phase** **Block (Ord.)** **Orig. Valid Tok** **Parent (s)** **Cand (s)** **Speedup** **Runtime Activation / Median Norm. Latency**

**Compute & mem.** Update Block 1 (AB) 2,133,696 891.065 413.673 2.154 _×_ PASS; FA3 hit, 0 zero-adv skips
Block 2 (BA) 2,389,775 901.868 431.322 2.091 _×_ PASS; median 397 _._ 50 _→_ 187 _._ 18 ms/1k ( **2.124** _×_ )

**Lockstep sched.** Update Block 1 (AB) 2,133,696 412.582 106.911 3.859 _×_ PASS; zero-adv fold & redeal active
Block 2 (BA) 2,389,775 424.497 156.629 2.710 _×_ PASS; median 185 _._ 50 _→_ 57 _._ 82 ms/1k ( **3.208** _×_ )

**Direct update E2E** Update Block 1 (AB) 2,133,696 939.517 154.959 6.063 _×_ PASS; Base _→_ Evolved Learner (BF16+MTP)
Block 2 (BA) 2,389,775 899.197 154.166 5.833 _×_ PASS; median 408 _._ 30 _→_ 68 _._ 57 ms/1k ( **5.955** _×_ )

**BF16 + MTP** Rollout Block 1 (AB) 1,312,277 14487.190 10897.967 1.329 _×_ PASS; MTP acc 66.11%
Block 2 (BA) 1,311,653 14465.505 10865.363 1.331 _×_ PASS; median 11034 _._ 1 _→_ 8294 _._ 2 ms/1k ( **1.330** _×_ ), acc 66.67%

**MoE-FP8 replay** Rollout Block 1 (BA) 1,364,392 11227.421 10052.342 1.117 _×_ PASS; MTP acc 66.37%
Block 2 (AB) 1,364,695 11287.135 10027.922 1.126 _×_ PASS; median 8249 _._ 8 _→_ 7357 _._ 9 ms/1k ( **1.121** _×_ ), acc 66.95%

Table 8: **Balanced Same-Window Paired Whole-Step Evaluation (8-GPU Node, 262k Context, 192 Concur-**

**rency; Frozen Baseline vs. Release Stack).** Both blocks pass evidence, sandbox cleanup, identical input-stream
digest, and finite-gradient checks. Aggregate ratios report cross-block geometric means ( _A/B_ for timings;
_B/A_ for effective throughput).

**Block** **Arm** **Step (s)** **Non-Env (s)** **Actor (s)** **Gen (s)** **Env (s)** **ms/1k Non-Env** **Eff. Tok/h** **KL** max **/ Clip** max **Grad Norm**

Base BF16 1,950.9 1,374.5 881.3 477.7 576.4 636.8 3.98M 0.00190 / 0.00651 0.094
Block 0 (AB)
Release Stack 724.0 490.0 150.0 323.9 234.0 249.5 9.77M 0.00979 / 0.00861 0.116

Base BF16 1,479.7 1,221.3 862.8 342.7 258.5 581.5 5.11M 0.00211 / 0.00548 0.095
Block 1 (BA)
Release Stack 738.6 562.0 198.3 349.3 176.6 276.4 9.91M 0.01314 _[†]_ / 0.00917 0.102

**Geomean Speedup (A / B)** **2.32** _×_ **2.47** _×_ **5.06** _×_ **1.20** _×_ **(external)** **2.32** _×_ **2.18** _×_ **Clip** _≤_ 0 _._ 0092 _≪_ 0 _._ 030 **All fnite**

_†_ On Block 1, evidence, clip-fraction (0 _._ 00917 _≪_ 0 _._ 030), and finite-gradient checks passed (gradient norm 0 _._ 102 vs. 0 _._ 095
baseline), while KLmax = 0 _._ 01314 _>_ 0 _._ 010 triggered the KL monitor and traced to an upstream `vLLM` `0.19.1`

async-scheduling double-remap bug; the one-line alignment guard restores multi-turn mean PPO KL to BF16+MTP sync
parity (0 _._ 00128 vs. 0 _._ 00132, Table 9).

is already reordered during batch condensation and state swapping, then re-indexed a second time during

input preparation before updating the GPU buffer. Table 9 evaluates a one-line alignment guard preventing
that duplicate remap across 16 deterministic multi-turn coding episodes ( _×_ 3 turns, _≈_ 7 _._ 7k tokens): mean
PPO KL drops 19 _._ 1 _×_ on 9B (0 _._ 007165 _→_ 0 _._ 000375; generation 8 _._ 61 _→_ 8 _._ 42 s) and 11 _._ 0 _×_ on 35B Selective
MoE-FP8+MTP (0 _._ 014100 _→_ 0 _._ 001284, matching pure-BF16+MTP synchronous mean KL 0 _._ 001315; generation
9 _._ 81 _→_ 9 _._ 98 s across 7 _,_ 556 vs. 7 _,_ 672 scored tokens), eliminating tokens with an importance ratio above 3 while

keeping MTP, async scheduling, and selective MoE-FP8 intact.

Table 9: **Deterministic** **8-GPU** **Multi-Turn** **Coding** **KL** **Probe** **(16** **Episodes** _×_ **3** **Turns,** _≈_ 7 _._ 7 **k** **Tokens,**
**Aligned** **Mamba** **Caching).** Compares `vLLM` rollout logprobs against BF16 actor logprobs across BF16 and
selective MoE-FP8 arms with and without the alignment guard. `Ratio` _>_ 3 reports the fraction of tokens
whose actor/rollout importance ratio exceeds 3; `TIS` `ESS` denotes Truncated Importance Sampling effective

sample size.

**Model** **Rollout Configuration** **Tokens** **Mean PPO KL** **p99** _|_ ∆ _|_ **Max** _|_ ∆ _|_ **Clip (** 0 _._ 2 **)** **Ratio** _>_ 3 **TIS ESS**

9B (BF16) Frozen Baseline (no MTP) 7,672 0.000711 0.1164 0.3033 0.0008 0.00000 0.9994

9B (BF16) Evolved GDN kernels (no MTP) 7,672 0.000496 0.1156 0.3443 0.0007 0.00000 0.9993
