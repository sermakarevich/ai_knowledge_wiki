> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Step 0 → 120 → 200 Progression and Cross-Stack Transfer to vLLM and Slime
**In one sentence:** At Step 200 the base and evolved Qwen3.5-9B math-RL runs reach near parity (75.40% vs. 75.36% Macro Avg@64 on 5,760 graded responses), while the same frozen verification core transfers to Qwen3.5-35B-A3B `vLLM` serving and `Slime` coding RL with measured speedups, and 65K logprob drift is isolated to batching, topology/APC, and compilation rather than the custom kernels.

## Key points
- Step progression, Macro Avg@64: Base 64.06% → 74.79% → 75.40% at Steps 0 → 120 → 200, versus Evolved 64.06% → 73.61% → 75.36%; totals were Base 4,343 vs. Evolved 4,341 correct out of 5,760, with train truncation 5.74% vs. 5.72%.
- Figure 7 is a 200-step control on Qwen3.5-9B math RL (32k context, 8-GPU): ten-step rolling means with raw per-step traces of step wall time and training reward, plus Step-200 deduplicated evaluation on AIME 2024/2025, HMMT Feb 2025, Macro Avg@64, and Macro Maj@64.
- The same frozen verification core was deployed on two additional Qwen3.5-35B-A3B stacks: standalone `vLLM` 0.19.1 serving (142 proposals) and `Slime` multi-turn coding RL pairing Megatron-LM with SGLang (32 audited proposals; 146 proposals and 10 merges overall).
- On mature stock `vLLM`, three landed optimizations — axis-corrected MoE Triton tiles (+1.18% paired), the *N* =1024 cuBLASLt GEMV fix (+2.65% paired), and a piecewise compilation bundle (+12.90% paired) — lifted warm steady-state throughput 1.214× (1,772.6 → 2,152.4 tok/s; 1.194× paired), cutting prefill time 2.36× and p50 TTFT at *C* =1 by 3.03×.
- Under matched 8× TP1 with APC disabled and prefix-cache resets between tiers, the evolved `vLLM` configuration won 5/5 standard workloads (1.029×–1.071×, geomean 1.041×, 60.245 → 57.878 s) and 1.277× on the auxiliary search workload (8.964 → 7.022 s), and still led an unmatched 4× TP2+APC baseline overall (1.018×).
- At 65K context, custom BF16 kernels with `torch.compile` off were bit-exact (0.000000, 100.0% top-1 across 16 probes, 71,971 tokens), whereas stock `vLLM`'s own concurrency change (*C* =1 → 8) gave max |Δlogprob| = 22.82 and topology+prefix-cache switching gave 24.14 — the evolved stack with `torch.compile` (23.70) stayed in that same stock divergence envelope.
- In the initial `Slime` profiling snapshot (5,462.2 s/step), actor updates were 47.9% (2,616.8 s), external sandboxes 26.4% (1,444.4 s), rollout generation 23.3% (1,274.7 s), and weight synchronization only 0.9% (47.7 s); StackEvolve landed 10 verified merges spanning all three subsystems (8 Megatron actor, 1 SGLang rollout, 1 environment adapter).
- Two quantified `Slime` transfer wins: a host-side incremental suffix BPE tokenizer cut 213k-history re-tokenization 255× (562 → 2.2 ms; −84.0% paired environment latency, 6.23×) without touching frozen containers, and SGLang longest-prefix-match routing (`--sglang-schedule-policy lpm`) cut generation latency 13.1% (139.4 → 121.1 s; 1.15× throughput).

---
## Step 0 → 120 → 200: 200-step 9B math RL control (Figure 7)

The legible header of the garbled progression table in this chunk reads:

| | Step 0 → 120 → 200 Macro Avg@64 | Totals |
|---|---|---|
| Base | 64.06% → 74.79% → 75.40% | 4,343 / 5,760 correct; train trunc. 5.74% |
| Evolved | 64.06% → 73.61% → 75.36% | 4,341 / 5,760 correct; train trunc. 5.72% |

The body of that table is garbled in the chunk — the same values (**83.9**, **84.7**, ~~**76.6**~~, **87.8**, **88.9**, and ~~**76.0**~~, **65.7**, **65.4**, ~~**75.4**~~) repeat identically across rows and columns — so they cannot be reliably assigned to individual benchmarks and are not presented as a per-benchmark table here.

![Figure 7: Cross-domain 200-step 9B math RL control dynamics](images/source-p15-2.png)

> Figure 7: **Cross-domain** **200-step** **9B** **math** **RL** **control** **dynamics** **and** **Step-200** **parity** **(5,760** **graded** **responses).** (a) Ten-step rolling means (with raw per-step traces) of step wall time (top) and training reward (bottom) across 200 steps on an 8-GPU node. (b) Step-200 deduplicated evaluation accuracy across AIME 2024/2025, HMMT Feb 2025, Macro Avg@64, and Macro Maj@64.

The figure's training axis is labelled "RL Training Step (Qwen3.5-9B, 32k Context, 8-GPU)" (25 to 200).

## 7 Cross-Stack Transfer of the Verification Core

> We deployed the same frozen verification core across two additional Qwen3.5-35B-A3B stacks: standalone `vLLM` `0.19.1` serving (142 proposals) and `Slime` multi-turn coding RL pairing Megatron-LM with SGLang (32 audited proposals; 146 proposals and 10 merges overall).

## 7.1 Standalone `vLLM` Serving and 65K Numerical Parity Attribution

> On mature stock `vLLM`, steady-state serving gains came from three landed optimizations: two pure-AI kernel patches (axis-corrected MoE Triton tiles, +1 _._ 18% paired; and the _N_ =1024 cuBLASLt GEMV fix from Section 5.2, +2 _._ 65% paired) and a piecewise compilation bundle (+12 _._ 90% paired).

| Landed optimization | Paired gain |
|---|---|
| Axis-corrected MoE Triton tiles (pure-AI kernel patch) | +1.18% |
| *N* =1024 cuBLASLt GEMV fix (pure-AI kernel patch, §5.2) | +2.65% |
| Piecewise compilation bundle | +12.90% |

> That bundle combines an AI-authored opaque PyTorch custom-operator wrapper for `GemmaRMSNorm` (preventing a compile-time fallback that silently de-fused _∼_ 81 norms into _∼_ 800 eager ops; Appendix A5) with an upstream FLA tracing backport and piecewise compilation configuration. Together, these changes lifted warm steady-state throughput by **1.214** _×_ (1 _,_ 772 _._ 6 _→_ 2 _,_ 152 _._ 4 tok/s; 1 _._ 194 _×_ paired), cutting prefill time 2 _._ 36 _×_ and median (p50) time-to-first-token (TTFT) at concurrency _C_ =1 by 3 _._ 03 _×_ .

### External generalization: five public serving workloads plus auxiliary search

Evaluated with explicit `POST` `/reset_prefix_cache` flushes between concurrency tiers (preventing cross-tier cache carryover; five-workload serving matrix in Appendix A5). Workloads: ShareGPT mixed, SWE-Pro 65K, Input/output length grid, Coding long-prefix, Math long-CoT, plus the auxiliary search load, and the SWE-65K vs. 4×TP2+APC cross-topology comparator.

| Condition | Result |
|---|---|
| Matched 8× TP1, APC disabled — 5/5 standard workloads | 1.029×–1.071×, geomean **1.041×** (60.245 → 57.878 s) |
| Auxiliary search workload (excl. from 5-suite geomean) | **1.277×** (8.964 → 7.022 s) |
| Unmatched 4× TP2 + APC baseline (58.892 s geomean) vs. evolved 8× TP1 APC-off | Evolved still leads overall, 1.018× (57.878 s) |
| Shared-prefix 65K `SWE-Pro` vs. matched APC-off stock | +4.0% (55.29 → 53.17 s; Table 12) |

> Figure 8: **On mature** `vLLM` **, StackEvolve wins 6/6 matched-topology workloads and isolates 65K logprob** **drift** **to** **batching,** **topology/APC,** **and** **compilation** **rather than** **custom** **kernels.** (a) Matched-topology (8 _×_ TP1, APC-off) workload speedups (stock time _÷_ evolved time) after prefix-cache resets alongside the cross-topology 4 _×_ TP2+APC comparator (where APC-on favors shared-prefix SWE-65K while our patches still gain +4 _._ 0% over matched APC-off; `Math` `long-CoT` uses chain-of-thought prompts). (b) Maximum absolute logprob difference and top-1 agreement across 16 teacher-forced 65K probes (71,971 tokens, BF16).

Figure 8b conditions listed in the chunk: Stock repeat / restart (same config); Custom BF16 kernels (`torch.compile` off); Stock vLLM batching (*C*=8 vs. *C*=1); Custom + `torch.compile` (same topology); Stock topology + APC (TP1 off vs. TP2 on). Axis: "Max |Δ logprob| Across 71,971 Tokens (16 65K Probes)".

### Execution-Path Numerical Parity at 65K Context

> Infrastructure teams often treat batch concurrency, tensor/data parallelism (TP/DP) topology, prefix caching, and compilation as semantics-invariant switches once BF16 weights match. Testing 16 fixed-token teacher-forced 65K `SWE-Pro` probes (71,971 tokens total, Figure 8b) reveals a sharper picture.

| Condition (16 probes, 71,971 tokens) | Max \|Δlogprob\| | Top-1 agreement |
|---|---|---|
| Repeated runs, single stock `vLLM` configuration | 0.000000 (bit-exact) | — |
| Custom MoE + GEMV BF16 kernels, `torch.compile` disabled | **0.000000 (bit-exact)** | **100.0%** |
| Unmodified stock `vLLM`, concurrency *C* =1 → *C* =8 | 22.82 | 96.3% overall; 93.0% on long-history tokens >16k |
| Joint topology + prefix-caching switch (stock) | 24.14 | 90.18% overall; 88.91% shared-prefix |
| Evolved stack with `torch.compile` enabled | 23.70 | 90.34% |

> By contrast, raising concurrency from _C_ =1 to _C_ =8 on _unmodified stock_ `vLLM` produces max _|_ ∆logprob _|_ = 22 _._ 82 … Jointly switching topology and prefix caching produces 24 _._ 14 … and enabling `torch.compile` in the evolved stack stays within the same divergence envelope (23 _._ 70, 90 _._ 34% top-1) as stock `vLLM` ’s own concurrency and topology switches (22 _._ 82–24 _._ 14).

## 7.2 Cross-Architecture Transfer to `Slime` (Megatron + SGLang)

> Porting StackEvolve to `Slime` (3D-parallel Megatron-LM plus SGLang) on full-context multi-turn coding tests whether the unchanged verification core generalizes across structurally distinct training and serving engines.

Initial profiling snapshot:

| Stage | Share of 5,462.2 s/step | Time |
|---|---|---|
| Actor updates | 47.9% | 2,616.8 s |
| External sandboxes | 26.4% | 1,444.4 s |
| Rollout generation | 23.3% | 1,274.7 s |
| Weight synchronization | 0.9% | 47.7 s |

> Across this rapid transfer campaign, StackEvolve landed **10** **verified** **merges** **spanning** **all** **three** **subsystems** (8 Megatron actor, 1 SGLang rollout, and 1 environment adapter; initial 4-merge audit cutoff in Table 2 and full per-merge breakdown in Appendix A1).

Verified optimizations named in the chunk, by stage:

- **Environment adapter:** host-side incremental suffix byte-pair encoding (BPE) tokenizer cut 213k-history re-tokenization **255** _×_ (562 _→_ 2 _._ 2 ms; _−_ 84 _._ 0% paired environment latency, 6 _._ 23 _×_ ) without touching frozen containers.
- **SGLang rollout replay:** enabling longest-prefix-match routing (`--sglang-schedule-policy` `lpm` ) cut generation latency **13.1%** (139 _._ 4 _→_ 121 _._ 1 s; 1 _._ 15 _×_ throughput).
- **Megatron actor updates:** tensor- and context-parallel (TP+CP) zero-loss-mask compaction, with a zero-contribution autograd guard preventing empty-CP-rank collective deadlocks, and zero-advantage [chunk ends mid-sentence here].

**Covers:** Figure 7 and the garbled Step 0 → 120 → 200 progression table preceding it; §7 Cross-Stack Transfer of the Verification Core, §7.1 Standalone `vLLM` Serving and 65K Numerical Parity Attribution (including Figure 8 caption and Execution-Path Numerical Parity at 65K Context), and §7.2 Cross-Architecture Transfer to `Slime` (Megatron + SGLang) up to the chunk's mid-sentence cutoff.
