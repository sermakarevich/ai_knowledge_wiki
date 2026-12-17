# In our same-node paired ablation (identical

In our same-node paired ablation (identical original valid tokens), the combined scheduler reduced update
latency from 185 _._ 50 to 57 _._ 82 ms per thousand tokens ( **3.21** _×_ ; individual paired blocks 3 _._ 86 _×_ and 2 _._ 71 _×_ ).
_Contract boundary:_ folding and re-dealing require _β_ KL = _β_ ent = 0 so zero-advantage tokens contribute strictly
zero gradient; when _β_ KL _>_ 0 or _β_ ent _>_ 0, Stage 1 alignment ( _−_ 29 _._ 8%) remains exact via the explicit fallback

branch.

**5.2** **One Extra Column Changes the Kernel**

On standalone `vLLM` serving for Qwen3.5-35B-A3B, a worker used nine bounded diagnostic microprobes

(Section 2.4) and uncovered a sharp hardware dispatch anomaly on the MoE shared-expert gate/up projection
( `shared_expert.gate_up_proj` ). At _N_ =1024, cuBLASLt’s default transpose-layout ( `TN` ) general matrix-vector

multiplication (GEMV) kernel achieved only **295 GiB/s** (13 _._ 24 _µ_ s), whereas adding a single column ( _N_ =1025)
jumped effective bandwidth 2 _._ 90 _×_ to **855 GiB/s** (4 _._ 58 _µ_ s; Figure 6b). Padding or concatenating weights

introduced numerical drift and was discarded. Instead, the worker retained a transposed weight view exclusively
for that projection at small batch sizes ( _M_ _≤_ 4, costing 160 MiB per replica) to dispatch a bit-exact transposedweight ( `NNT` ) kernel.

Table 4: **Whitelisted GEMV shape-cliff fix vs. failed blind generalization across GEMV families on** `vLLM` **.** The
exact same bit-exact transpose mechanism wins when scoped to the _N_ =1024 cliff and fails when generalized

without per-layer measurement.

**Candidate Scope** **Microkernel /**

**Cost**

**Paired End-to-End**

**Effect**

**Verification Verdict**

Whitelisted projection

( `shared_expert.gate_up_proj`,

_M_ _≤_ 4)

Generalized to 5 additional GEMV

families (variant A)

Generalized to 5 additional GEMV

families (variant B)

1 _._ 96–2 _._ 49 _×_
(160 MiB/replica)

Extra transpose

views

Startup layout

error

+2 _._ 65% **throughput** **Merged** (bit-exact parity)

_−_ 8 _._ 90% regression **Rejected** (Gate 2 paired stats)

Startup crash **Rejected** (Gate 2 crash guard)

Table 4 shows why verification matters as much as discovery: scoping the transposed view strictly to the
measured _N_ =1024 cliff delivered a bit-exact end-to-end gain, whereas two attempts to generalize it across

five additional GEMV families regressed throughput or crashed and were blocked by Gate 2.

13

StackEvolve: Autonomous Optimization of AI Systems Technical Report

**5.3** **Recovering Valid Kernel Gains After a Batch Rollback**

In colocated RL, rollout weights refresh in place after every policy update. Naive fusion of the linear-attention
query-key-value-gate ( `QKVZ` ) and recurrent-decay ( _β_ / _α_ ) projections copied parameters into a fused matrix

that silently went stale on step 1 (producing large logprob drift) or broke CUDA graph capture. After two

rejected attempts, a worker allocated a single contiguous weight buffer and pointed the original parameter

tensors to zero-copy row views (Figure 6c), so in-place weight synchronization refreshed the fused GEMM
transparently at every step for only 7 _._ 5 MB of metadata overhead.

Shortly after merging alongside two other patches, Gate 4’s periodic whole-step check hit a `CUDA` out-of-memory

failure during colocated engine wake-up, and StackEvolve automatically reverted the entire three-patch batch.

Rather than abandoning the kernel work—reflecting StackEvolve’s separation between repairable engineering

crashes and falsified mechanisms (Section 2.4)—a different worker audited the rollback ledger and separated
each patch’s memory footprint: the zero-copy rollout kernels added only 7 _._ 5 MB, whereas a sibling optimizeroffload patch had retained 35 _._ 95 GB per rank of GPU staging buffers past phase offload. Stripping the offending
offload patch allowed the zero-copy fusion to re-land cleanly, reducing paired rollout latency by 3 _._ 0% and

passing subsequent whole-step checks without error.

**6** **Long-Horizon Learning Parity**

Our optimization goal is systems speedup with _no measurable learning degradation_ . Because short-window

gradient and logprob checks can miss slow drift that compounds over dozens or hundreds of RL updates, we

verify long-horizon learning outcomes across matched baseline-versus-evolved pairs on both **long-context**

**multi-turn coding-agent RL** ( `SWE-Smith` ) and a zero-sandbox **200-step math RL** control (Table 5; multi-turn

rollout KL diagnostics appear in Appendix A2).

**6.1** **Multi-Turn Coding-Agent RL Parity and Stability**

Table 5A–B reports fixed-denominator evaluations across five software-engineering ( `SWE-bench` variants)
and algorithmic suites—including `LiveCodeBench` `Lite` `(LCB-test6)` and `LeetCode-228` (protocol in Appendix A3). On our primary matched **Qwen3.5-35B-A3B** comparison, 4-run fixed-denominator `SWE-Pro` `730`
evaluations show that the evolved `verl` stack matches the frozen baseline at Step 66 (44 _._ 32% vs. 44 _._ 42%,

_−_ 0 _._ 10 percentage points (pp); +11 _._ 00 pp over Step-0 initialization). In addition, rollout-side speculative MTP
( _k_ =3) and selective routed-expert FP8 preserve BF16 rollout-to-actor alignment (0 _._ 00128 vs. 0 _._ 00132 mean

multi-turn PPO KL, zero ratio _>_ 3 outliers; Appendix A2) with the learner in BF16/FP32.

As an additional multi-turn stability check under MTP ( _k_ =3), 66 full-context coding-agent steps on dense

**Qwen3.5-9B** using preserve-thinking chat formatting (template protocol and Step-0 SWE reference scores

in Appendix A3) achieve strong Step-66 accuracy across all five suites—climbing from Step-0 initialization
to 30 _._ 27% (+16 _._ 3 pp) on `SWE-Pro` `730`, 56 _._ 60% (+18 _._ 6 pp) on `SWE-Verified` `500`, and 39 _._ 33% (+24 _._ 7 pp) on
`SWE-Multilingual` `300`, alongside 48 _._ 00% on `LCB-test6` and 48 _._ 68% on `LeetCode-228` .

**6.2** **Cross-Domain Long-Horizon Control:** **200-Step 32k Math RL**

To test whether the evolved `verl` stack also sustains matched-accuracy convergence over 200 continuous

Group Relative Policy Optimization (GRPO) updates without external sandbox confounding, we compare the
frozen baseline against the evolved MTP ( _k_ =3) stack on `DAPO-Math-17k` (32k response horizon) using dense

**Qwen3.5-9B** on an 8-GPU node (routed-expert FP8 is inactive on dense models). Across three competition

mathematics benchmarks— `AIME` `2024` (30), `AIME` `2025` (30), and `HMMT` `Feb` `2025` (30)—with 64 deduplicated

rollouts per problem (1,920 distinct responses per benchmark; Figure 7 and Table 5C), mean step wall time
drops from 374 _._ 53 to 227 _._ 28 s ( **1.65** _×_, saving 65 _._ 4 GPU-hours: 166 _._ 5 _→_ 101 _._ 0 GPU-h; effective throughput
1 _._ 81 _×_, 8 _,_ 169 _→_ 14 _,_ 759 tok/s). Training reward tracks closely across all 200 steps (0 _._ 7375 baseline vs. 0 _._ 7355
evolved; final 20 steps 0 _._ 7754 vs. 0 _._ 7914), and Step-200 deduplicated Macro Avg@64 converges to **75.36%**
evolved versus **75.40%** baseline (a difference of two responses out of 5,760, _−_ 0 _._ 035 pp; Macro Maj@64 88 _._ 89%
vs. 87 _._ 78%). Across all 200 training steps, mean truncation matches closely (5 _._ 72% evolved vs. 5 _._ 74% baseline;
final 20 steps 1 _._ 95% vs. 1 _._ 78%; decoding protocol in Appendix A3), confirming matched training truncation

behavior and evaluation accuracy.

14

StackEvolve: Autonomous Optimization of AI Systems Technical Report

Table 5: **Long-horizon learning outcomes across multi-turn coding-agent RL and a 200-step zero-sandbox**

**math** **RL** **control.** Coding suites use fixed full denominators and are reported per suite (overlap audit in

Appendix A3). Math scores use 64 distinct responses per problem (1,920/suite).

**A. 35B-A3B Matched Long-Horizon Coding Trajectory (** `SWE-Pro` `730` **, 4-Run Fixed Denominator)**

**System** **Step 0 (Init)** **Step 66** ∆ **vs. Base** **66-Step Evaluation Summary**

35B-A3B Baseline 33.32% 44.42% Ref. Matched 66-step baseline control (+11 _._ 10 pp vs. init)
**35B-A3B Evolved** **33.32%** **44.32%** _−_ **0.10 pp** **Matches baseline at Step 66 (** +11 _._ 00 **pp vs. init)**

**B. Full Five-Suite Coding Coverage (** `SWE-Smith` **; Fixed Full Denominators)**

**Model / System** **Step** **SWE-Pro (730)** **SWE-Ver. (500)** **Multiling. (300)** **LCB-test6 (175)** **LeetCode-228** **Coverage / Role**

35B-A3B Base init 0 33.32% 56.80% 38.33% 62.86% 58.77% Full 5/5 init reference

35B-A3B Baseline 66 44.42% 62.60% 52.33% 63.43% 60.53% Full 5/5 baseline control
**9B (think-fmt.)** _[‡]_ **+ MTP** **66** **30.27%** **56.60%** **39.33%** **48.00%** **48.68%** **Stable 5/5 MTP convergence**

**C. Cross-Domain Long-Horizon Control:** **200-Step Dense Math RL (Qwen3.5-9B,** `DAPO-Math-17k` **, 32k, MTP** _k_ =3 **)**

**System / Checkpoint** **Run Mean Step** **Eff. Tok/s** **AIME 24** **AIME 25** **HMMT 25** **Macro Avg@64** **Macro Maj@64**

Base init (Step 0) Init Init 71.82% 65.36% 55.00% 64.06% 87.78%

Baseline (Step 200) 374.5 s 8,169 83.85% 76.61% 65.73% **75.40%** 87.78%

**Evolved + MTP (Step 200)** **227.3 s (1.65** _×_ **)** **14,759 (1.81** _×_ **)** **84.69%** **75.99%** **65.42%** **75.36%** **88.89%**

_‡_ Dense Qwen3.5-9B using preserve-thinking chat formatting (Appendix A3). 200-step mean training truncation is 5 _._ 74%

Baseline vs. 5 _._ 72% Evolved (protocol in Appendix A3).

**(a) 200-Step 9B Math RL Training Dynamics (10-Step Rolling Mean)**

500

400

300

200

0.8

0.6

0.4

0.2

![](../images/source-p15-1.png)

**(b) Step-200 Competition Math Parity (5,760 Responses)**
