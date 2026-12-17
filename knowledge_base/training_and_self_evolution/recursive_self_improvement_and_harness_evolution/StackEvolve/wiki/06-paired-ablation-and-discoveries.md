> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Paired Ablation and Discoveries

**In one sentence:** A same-node paired ablation shows a 3.21× scheduler latency cut, and two scoped kernel discoveries plus long-horizon parity checks show that StackEvolve's speed gains survive only when bit-exact scoping, per-patch rollback diagnosis, and matched learning outcomes verify them.

## Key points
- In the same-node paired ablation with identical original valid tokens, the combined scheduler reduced update latency from 185.50 to 57.82 ms per thousand tokens (3.21×; individual paired blocks 3.86× and 2.71×).
- Folding and re-dealing require β_KL = β_ent = 0 so zero-advantage tokens contribute strictly zero gradient; when β_KL > 0 or β_ent > 0, Stage 1 alignment (−29.8%) remains exact via the explicit fallback branch.
- On vLLM MoE `shared_expert.gate_up_proj`, the cuBLASLt TN GEMV at N=1024 reached only 295 GiB/s (13.24 µs), whereas N=1025 reached 855 GiB/s (4.58 µs), a 2.90× effective-bandwidth jump from one extra column.
- The whitelisted fix — a transposed weight view only for that projection at M≤4, costing 160 MiB per replica to dispatch a bit-exact NNT kernel — gave +2.65% throughput and was merged, while generalizing to five additional GEMV families gave −8.90% regression (variant A) or a startup crash (variant B), both rejected by Gate 2.
- A zero-copy fused QKVZ/β-α projection recovered after a batch rollback by pointing original tensors to row views of one contiguous buffer (7.5 MB metadata overhead), once a sibling offload patch retaining 35.95 GB per rank of GPU staging buffers was stripped; re-landed, it reduced paired rollout latency by 3.0% and passed whole-step checks.
- Long-horizon parity on Qwen3.5-35B-A3B matches baseline at Step 66 on SWE-Pro 730 (44.32% evolved vs. 44.42% baseline, −0.10 pp; +11.00 pp over Step-0 init), with rollout-side speculative MTP (k=3) and selective routed-expert FP8 preserving BF16 rollout-to-actor alignment (0.00128 vs. 0.00132 mean multi-turn PPO KL, zero ratio >3 outliers).
- The 200-step dense Qwen3.5-9B DAPO-Math-17k control (32k horizon, MTP k=3, 8-GPU node) cuts mean step wall time from 374.53 s to 227.28 s (1.65×; 166.5 → 101.0 GPU-h, 1.81× effective throughput at 8,169 → 14,759 tok/s) while Step-200 Macro Avg@64 converges to 75.36% evolved vs. 75.40% baseline (−0.035 pp, a difference of two responses out of 5,760).

---
## Same-node paired ablation and contract boundary

> "In our same-node paired ablation (identical original valid tokens), the combined scheduler reduced update latency from 185.50 to 57.82 ms per thousand tokens (3.21×; individual paired blocks 3.86× and 2.71×)."

Contract boundary:

> "folding and re-dealing require β_KL = β_ent = 0 so zero-advantage tokens contribute strictly zero gradient; when β_KL > 0 or β_ent > 0, Stage 1 alignment (−29.8%) remains exact via the explicit fallback branch."

## 5.2 One Extra Column Changes the Kernel

On standalone `vLLM` serving for Qwen3.5-35B-A3B, a worker used nine bounded diagnostic microprobes (Section 2.4) and uncovered a sharp hardware dispatch anomaly on the MoE shared-expert gate/up projection (`shared_expert.gate_up_proj`). At N=1024, cuBLASLt's default transpose-layout (TN) GEMV achieved only 295 GiB/s (13.24 µs), whereas adding a single column (N=1025) jumped effective bandwidth 2.90× to 855 GiB/s (4.58 µs; Figure 6b). Padding or concatenating weights introduced numerical drift and was discarded. Instead, the worker retained a transposed weight view exclusively for that projection at small batch sizes (M≤4, costing 160 MiB per replica) to dispatch a bit-exact transposed-weight (NNT) kernel.

Table 4: **Whitelisted GEMV shape-cliff fix vs. failed blind generalization across GEMV families on `vLLM`.** The exact same bit-exact transpose mechanism wins when scoped to the N=1024 cliff and fails when generalized without per-layer measurement.

| Candidate Scope | Microkernel / Cost | Paired End-to-End Effect | Verification Verdict |
|---|---|---|---|
| Whitelisted projection (`shared_expert.gate_up_proj`, M≤4) | 1.96–2.49× (160 MiB/replica) | +2.65% **throughput** | **Merged** (bit-exact parity) |
| Generalized to 5 additional GEMV families (variant A) | Extra transpose views | −8.90% regression | **Rejected** (Gate 2 paired stats) |
| Generalized to 5 additional GEMV families (variant B) | Startup layout error | Startup crash | **Rejected** (Gate 2 crash guard) |

Table 4's lesson, as stated in the source: scoping the transposed view strictly to the measured N=1024 cliff delivered a bit-exact end-to-end gain, whereas two attempts to generalize it across five additional GEMV families regressed throughput or crashed and were blocked by Gate 2 — verification matters as much as discovery.

## 5.3 Recovering Valid Kernel Gains After a Batch Rollback

In colocated RL, rollout weights refresh in place after every policy update. Naive fusion of the linear-attention query-key-value-gate (`QKVZ`) and recurrent-decay (β/α) projections copied parameters into a fused matrix that silently went stale on step 1 (producing large logprob drift) or broke CUDA graph capture. After two rejected attempts, a worker allocated a single contiguous weight buffer and pointed the original parameter tensors to zero-copy row views (Figure 6c), so in-place weight synchronization refreshed the fused GEMM transparently at every step for only 7.5 MB of metadata overhead.

Shortly after merging alongside two other patches, Gate 4's periodic whole-step check hit a CUDA out-of-memory failure during colocated engine wake-up, and StackEvolve automatically reverted the entire three-patch batch. Rather than abandoning the kernel work — reflecting StackEvolve's separation between repairable engineering crashes and falsified mechanisms (Section 2.4) — a different worker audited the rollback ledger and separated each patch's memory footprint: the zero-copy rollout kernels added only 7.5 MB, whereas a sibling optimizer-offload patch had retained 35.95 GB per rank of GPU staging buffers past phase offload. Stripping the offending offload patch allowed the zero-copy fusion to re-land cleanly, reducing paired rollout latency by 3.0% and passing subsequent whole-step checks without error.

## 6 Long-Horizon Learning Parity

The optimization goal is systems speedup with *no measurable learning degradation*. Because short-window gradient and logprob checks can miss slow drift that compounds over dozens or hundreds of RL updates, long-horizon learning outcomes are verified across matched baseline-versus-evolved pairs on both long-context multi-turn coding-agent RL (`SWE-Smith`) and a zero-sandbox 200-step math RL control (Table 5; multi-turn rollout KL diagnostics appear in Appendix A2).

### 6.1 Multi-Turn Coding-Agent RL Parity and Stability

Table 5A–B reports fixed-denominator evaluations across five software-engineering (`SWE-bench` variants) and algorithmic suites — including `LiveCodeBench` `Lite` (`LCB-test6`) and `LeetCode-228` (protocol in Appendix A3). On the primary matched Qwen3.5-35B-A3B comparison, 4-run fixed-denominator `SWE-Pro` `730` evaluations show the evolved `verl` stack matches the frozen baseline at Step 66 (44.32% vs. 44.42%, −0.10 percentage points (pp); +11.00 pp over Step-0 initialization). Rollout-side speculative MTP (k=3) and selective routed-expert FP8 preserve BF16 rollout-to-actor alignment (0.00128 vs. 0.00132 mean multi-turn PPO KL, zero ratio >3 outliers; Appendix A2) with the learner in BF16/FP32.

As an additional multi-turn stability check under MTP (k=3), 66 full-context coding-agent steps on dense Qwen3.5-9B using preserve-thinking chat formatting (template protocol and Step-0 SWE reference scores in Appendix A3) achieve strong Step-66 accuracy across all five suites — climbing from Step-0 initialization to 30.27% (+16.3 pp) on `SWE-Pro` `730`, 56.60% (+18.6 pp) on `SWE-Verified` `500`, and 39.33% (+24.7 pp) on `SWE-Multilingual` `300`, alongside 48.00% on `LCB-test6` and 48.68% on `LeetCode-228`.

### 6.2 Cross-Domain Long-Horizon Control: 200-Step 32k Math RL

To test whether the evolved `verl` stack sustains matched-accuracy convergence over 200 continuous Group Relative Policy Optimization (GRPO) updates without external sandbox confounding, the frozen baseline is compared against the evolved MTP (k=3) stack on `DAPO-Math-17k` (32k response horizon) using dense Qwen3.5-9B on an 8-GPU node (routed-expert FP8 is inactive on dense models). Across three competition mathematics benchmarks — `AIME` `2024` (30), `AIME` `2025` (30), and `HMMT` `Feb` `2025` (30) — with 64 deduplicated rollouts per problem (1,920 distinct responses per benchmark; Figure 7 and Table 5C), mean step wall time drops from 374.53 to 227.28 s (1.65×, saving 65.4 GPU-hours: 166.5 → 101.0 GPU-h; effective throughput 1.81×, 8,169 → 14,759 tok/s). Training reward tracks closely across all 200 steps (0.7375 baseline vs. 0.7355 evolved; final 20 steps 0.7754 vs. 0.7914), and Step-200 deduplicated Macro Avg@64 converges to 75.36% evolved versus 75.40% baseline (a difference of two responses out of 5,760, −0.035 pp; Macro Maj@64 88.89% vs. 87.78%). Across all 200 training steps, mean truncation matches closely (5.72% evolved vs. 5.74% baseline; final 20 steps 1.95% vs. 1.78%; decoding protocol in Appendix A3), confirming matched training truncation behavior and evaluation accuracy.

Table 5: **Long-horizon learning outcomes across multi-turn coding-agent RL and a 200-step zero-sandbox math RL control.** Coding suites use fixed full denominators and are reported per suite (overlap audit in Appendix A3). Math scores use 64 distinct responses per problem (1,920/suite).

**A. 35B-A3B Matched Long-Horizon Coding Trajectory (`SWE-Pro` `730`, 4-Run Fixed Denominator)**

| System | Step 0 (Init) | Step 66 | Δ vs. Base | 66-Step Evaluation Summary |
|---|---|---|---|---|
| 35B-A3B Baseline | 33.32% | 44.42% | Ref. | Matched 66-step baseline control (+11.10 pp vs. init) |
| **35B-A3B Evolved** | **33.32%** | **44.32%** | **−0.10 pp** | **Matches baseline at Step 66 (+11.00 pp vs. init)** |

**B. Full Five-Suite Coding Coverage (`SWE-Smith`; Fixed Full Denominators)**

| Model / System | Step | SWE-Pro (730) | SWE-Ver. (500) | Multiling. (300) | LCB-test6 (175) | LeetCode-228 | Coverage / Role |
|---|---|---|---|---|---|---|---|
| 35B-A3B Base init | 0 | 33.32% | 56.80% | 38.33% | 62.86% | 58.77% | Full 5/5 init reference |
| 35B-A3B Baseline | 66 | 44.42% | 62.60% | 52.33% | 63.43% | 60.53% | Full 5/5 baseline control |
| **9B (think-fmt.)** ‡ **+ MTP** | **66** | **30.27%** | **56.60%** | **39.33%** | **48.00%** | **48.68%** | **Stable 5/5 MTP convergence** |

**C. Cross-Domain Long-Horizon Control: 200-Step Dense Math RL (Qwen3.5-9B, `DAPO-Math-17k`, 32k, MTP k=3)**

| System / Checkpoint | Run Mean Step | Eff. Tok/s | AIME 24 | AIME 25 | HMMT 25 | Macro Avg@64 | Macro Maj@64 |
|---|---|---|---|---|---|---|---|
| Base init (Step 0) | Init | Init | 71.82% | 65.36% | 55.00% | 64.06% | 87.78% |
| Baseline (Step 200) | 374.5 s | 8,169 | 83.85% | 76.61% | 65.73% | **75.40%** | 87.78% |
| **Evolved + MTP (Step 200)** | **227.3 s (1.65×)** | **14,759 (1.81×)** | **84.69%** | **75.99%** | **65.42%** | **75.36%** | **88.89%** |

‡ Dense Qwen3.5-9B using preserve-thinking chat formatting (Appendix A3). 200-step mean training truncation is 5.74% Baseline vs. 5.72% Evolved (protocol in Appendix A3).

Figure 7(a), 200-step 9B Math RL training dynamics (10-step rolling mean), is referenced in the chunk alongside panel (b), Step-200 Competition Math Parity (5,760 Responses):

![200-step 9B Math RL training dynamics (10-step rolling mean)](images/source-p15-1.png)

**Covers:** Opening same-node paired-ablation fragment and contract boundary; §5.2 "One Extra Column Changes the Kernel" (Table 4, Figure 6b); §5.3 "Recovering Valid Kernel Gains After a Batch Rollback" (Figure 6c); §6 "Long-Horizon Learning Parity" through §6.2, including Table 5A–C and Figure 7 panels (a)–(b) headings, where the chunk ends.
