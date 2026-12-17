> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References Continued and Appendix A1–A2: System Configurations, Verification, and Ablation Receipts

**In one sentence:** This chunk finishes the bibliography ([38]–[41]) and then specifies in Appendix A1–A2 the exact 8-GPU models, precision rules, milestone progressions, verification core, statistical calibration, and per-block ablation receipts (Tables 7–9) behind the evolved `verl`, `vLLM`, and `Slime` stacks.

## Key points

- The bibliography closes with [38] RSIGym (arXiv:2610.10310), [39] PostTrainBench (arXiv:2603.08640), [40] Who Guards the Benchmarks? (arXiv:2604.24955), and [41] Rollout Cards (arXiv:2605.12131), preceded by a fragment of the PaperBench entry (Mays, Kinsella, Thompson, Heidecke, Glaese, and Patwardhan, 2025, arXiv:2504.01848).
- All training and serving runs execute on 8-GPU nodes evaluating Qwen3.5-35B-A3B (hybrid Gated DeltaNet + 256 routed experts) and dense Qwen3.5-9B with preserve-thinking chat formatting for multi-turn coding; default milestones keep full BF16, and selective MoE-FP8 applies blockwise 128 × 128 E4M3 quantization only to inference-side 3D routed `FusedMoE` GEMMs.
- Selective MoE-FP8 explicitly keeps the Learner, Attention, GDN, MoE routers, LM head, KV cache, and the MTP drafter in BF16/FP32, while dense Qwen3.5-9B RL executes in BF16 with native MTP (`k` = 3).
- The `verl` progression is frozen tuned BF16 baseline → Kernel & Scheduling Stage (25 AI-authored BF16 patches) → + Native MTP (`k` = 3, contract-ratified) → + Selective MoE-FP8 (contract-ratified; per-block replay receipts in Table 7) → Final Release Stack (+ sticky least-loaded episode router + async local-NVMe checkpointing).
- The `Slime` long-context multi-turn trunk went from an audit cohort of 32 proposals / 4 merges to an extended campaign of 146 proposals / 10 merges, ending with isolated forward skip (+62.5%) and a final-trunk max |∆logprob| = 0.0158 ≤ 0.15.
- The frozen verification core spans 6 modules totaling 3,266 lines of Python — static AST invariants, zero-dependency Empirical-Bayes moderated-_t_ sequential AB/BA statistics, checksummed evidence bundling isolated from untrusted author notes, symlink-refusing (`O_NOFOLLOW`) read-only mirroring and pre-tool hooks, post-merge whole-step accounting and rollback, and an offline incident regression suite (17 sanitized fixtures).
- Table 7 records all 10/10 completed 262k-context ablation blocks, Table 8 gives a geomean whole-step speedup of 2.32× (release vs. frozen BF16 baseline), and the Table 9 follow-up shows a one-line `vLLM` 0.19.1 alignment guard dropping mean multi-turn PPO KL 19.1× on 9B and 11.0× on 35B selective MoE-FP8+MTP.

---
## References (continued, [38]–[41])

The chunk opens mid-bibliography:

- Mays, Benjamin Kinsella, Wyatt Thompson, Johannes Heidecke, Amelia Glaese, and Tejal Patwardhan. *PaperBench: Evaluating AI's Ability to Replicate AI Research*, 2025. arXiv:2504.01848.
- [38] Fanqing Meng, Lingxiao Du, Haocheng Lu, Qiguang Chen, Ziqi Zhao, Zijian Wu, Jiayuan Zhuo, Mengkang Hu, and Michael Qizhe Shieh. *RSIGym: A Flexible Environment for Recursive Self-Improvement*, 2026. arXiv:2610.10310.
- [39] Ben Rank, Hardik Bhatnagar, Ameya Prabhu, Shira Eisenberg, Karina Nguyen, Matthias Bethge, and Maksym Andriushchenko. *PostTrainBench: Can LLM Agents Automate LLM Post-Training?*, 2026. arXiv:2603.08640.
- [40] Xinming Tu, Tianze Wang, Yingzhou Lu, Kexin Huang, Yuanhao Qu, and Sara Mostafavi. *Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks*, 2026. arXiv:2604.24955.
- [41] Charlie Masters, Ziyuan Liu, and Stefano V. Albrecht. *Rollout Cards: A Reproducibility Standard for Agent Research*, 2026. arXiv:2605.12131.

## A1 System Configurations and Verification Modules

### Target Models and Hardware

All training and serving runs execute on 8-GPU nodes evaluating **Qwen3.5-35B-A3B** (hybrid Gated DeltaNet + 256 routed experts) and **Qwen3.5-9B** (dense, with preserve-thinking chat formatting for multi-turn coding).

- Default milestones keep full BF16 precision across all modules.
- Selective MoE-FP8 applies blockwise 128 × 128 E4M3 quantization exclusively to inference-side 3D routed `FusedMoE` GEMMs, while keeping Learner, Attention, GDN, MoE routers, LM head, KV cache, and the MTP drafter (explicitly guarded against quantization) in BF16/FP32.
- On dense Qwen3.5-9B RL, the evolved stack executes in BF16 with native MTP (_k_ = 3).

### `verl` Milestone Progression

Frozen tuned BF16 baseline → Kernel & Scheduling Stage (25 AI-authored BF16 patches) → + Native MTP (_k_ = 3, contract-ratified) → + Selective MoE-FP8 (contract-ratified; per-block replay receipts in Table 7) → Final Release Stack (+ sticky least-loaded episode router + async local-NVMe checkpointing).

### Cross-Stack Scope and `Slime` Per-Merge Breakdown

Standalone `vLLM` 0.19.1 warm baseline → evolved trunk (4 verified merges: 3 steady-state serving plus 1 persistent-cache startup).

`Slime` long-context multi-turn trunk (audit cohort: 32 proposals, 4 merges; extended campaign: 146 proposals, 10 merges):

| Merge / optimisation | Measured effect in chunk |
|---|---|
| First-fit decreasing (FFD) packing | +4.1% |
| TP+CP compaction | +2.6% |
| Capacity-bounded bin packing | +9.4% |
| Suffix BPE tokenizer | −84.0% env latency / 255× re-tokenization |
| Zero-advantage backward skip | +45.3% |
| Runtime microbatch regrouping | +24.6% |
| Shared-expert overlap | +4.5% |
| Compact LM-head | +7.7% / −24.6 GiB VRAM |
| SGLang `lpm` rollout | −13.1% latency |
| Isolated forward skip | +62.5%; final trunk max \|∆logprob\| = 0.0158 ≤ 0.15 |

### Verification Core Modules

The frozen verification core spans 6 modules totaling 3,266 lines of Python:

1. Static AST invariants.
2. Zero-dependency Empirical-Bayes moderated-_t_ sequential AB/BA statistics.
3. Checksummed evidence bundling isolated from untrusted author notes.
4. Symlink-refusing (`O_NOFOLLOW`) read-only mirroring and pre-tool hooks.
5. Post-merge whole-step accounting and rollback.
6. Offline incident regression suite (17 sanitized fixtures).

### Project Page and Artifact Release

An interactive project page accompanies this preprint with sanitized case walkthroughs, the 471-proposal audit explorer, and key AI-discovered patch summaries: https://chihaya-anon-chan.github.io/StackEvolve/

Subsequent open-source releases will package the cluster-agnostic StackEvolve verification harness, 3-stack adapters, and incident regression fixtures alongside the evolved `verl` Qwen3.5 training recipes, the 5-stage ablation harness, and the upstream `vLLM` 0.19.1 multi-turn alignment guard.

## A2 Statistical Calibration, Per-Block Ablation Receipts, and FP8 Checks

### Prior Calibration and Non-Inferiority Variant

For each benchmark schema, StackEvolve estimates the empirical noise scale _s_0 across recent scale-compatible historical proposals (excluding the candidate under test) by normalizing each proposal's within-batch log-ratio variance _s_j_² by the exact median _m_χ²(_df_j_) of χ²/_df_j_ — a χ² median correction keeping small-_df_ scale estimates well-calibrated: _s_0 = √ median__j__ (_s_j_² / _m_χ²(_df_j_)), falling back to registered A/A null calibration when fewer than three historical anchors exist.

Candidates clearing _t_eff_ > 0 and _p_one_ < _α_/|L| (_α_ = 0.05, nominal tail evaluated via the regularized incomplete-beta Student-_t_ CDF) advance with a Bayes-shrunk gain estimate involving _t_eff_²/(1 + _t_eff_²) shrinkage, as rendered in the chunk.

For memory or stability patches, the same moderated-_t_ machinery supports one-sided non-inferiority testing (_H_0: _µ_ ≤ −_δ_NI_ vs. _H_1: _µ_ > −_δ_NI_) using smooth prior-_df_ weighting _df_eff_ = (_n_ − 1) + _ν_0 _s_0² / (_s_0² + _s_obs_²).

### Per-Block Paired Ablation Receipts

> "Each paired AB/BA block executes parent (`A`) and candidate (`B`) back-to-back on the identical 8-GPU node with balanced order reversal (one `AB` and one `BA` block per stage), exact workload conservation, and runtime activation checks."

- Table 7 records all 10/10 completed 262k-context ablation blocks, original valid token denominators, and observed MTP acceptance rates.
- Table 8 records the balanced 2-block (Block 0 AB + Block 1 BA) same-window whole-step comparison between the frozen BF16 baseline and the final release stack, including full per-block PPO KL and clip-fraction diagnostics.
- Table 9 documents the follow-up deterministic 8-GPU multi-turn KL probe.

#### Table 7: Per-Block Full-Context (262k) Paired Ablation Receipts (8-GPU Node, 10/10 Blocks Complete)

Update rows report actor-update wall time and median normalized latency (ms per 1k original valid tokens); rollout rows report aggregate request-seconds and observed MTP acceptance rate.

| Ablation Stage | Phase | Block (Ord.) | Orig. Valid Tok | Parent (s) | Cand (s) | Speedup | Runtime Activation / Median Norm. Latency |
|---|---|---|---|---|---|---|---|
| Compute & mem. | Update | Block 1 (AB) | 2,133,696 | 891.065 | 413.673 | 2.154× | PASS; FA3 hit, 0 zero-adv skips |
| Compute & mem. | Update | Block 2 (BA) | 2,389,775 | 901.868 | 431.322 | 2.091× | PASS; median 397.50 → 187.18 ms/1k (2.124×) |
| Lockstep sched. | Update | Block 1 (AB) | 2,133,696 | 412.582 | 106.911 | 3.859× | PASS; zero-adv fold & redeal active |
| Lockstep sched. | Update | Block 2 (BA) | 2,389,775 | 424.497 | 156.629 | 2.710× | PASS; median 185.50 → 57.82 ms/1k (3.208×) |
| Direct update E2E | Update | Block 1 (AB) | 2,133,696 | 939.517 | 154.959 | 6.063× | PASS; Base → Evolved Learner (BF16+MTP) |
| Direct update E2E | Update | Block 2 (BA) | 2,389,775 | 899.197 | 154.166 | 5.833× | PASS; median 408.30 → 68.57 ms/1k (5.955×) |
| BF16 + MTP | Rollout | Block 1 (AB) | 1,312,277 | 14487.190 | 10897.967 | 1.329× | PASS; MTP acc 66.11% |
| BF16 + MTP | Rollout | Block 2 (BA) | 1,311,653 | 14465.505 | 10865.363 | 1.331× | PASS; median 11034.1 → 8294.2 ms/1k (1.330×), acc 66.67% |
| MoE-FP8 replay | Rollout | Block 1 (BA) | 1,364,392 | 11227.421 | 10052.342 | 1.117× | PASS; MTP acc 66.37% |
| MoE-FP8 replay | Rollout | Block 2 (AB) | 1,364,695 | 11287.135 | 10027.922 | 1.126× | PASS; median 8249.8 → 7357.9 ms/1k (1.121×), acc 66.95% |

#### Table 8: Balanced Same-Window Paired Whole-Step Evaluation (8-GPU Node, 262k Context, 192 Concurrency; Frozen Baseline vs. Release Stack)

Both blocks pass evidence, sandbox cleanup, identical input-stream digest, and finite-gradient checks. Aggregate ratios report cross-block geometric means (_A/B_ for timings; _B/A_ for effective throughput).

| Block | Arm | Step (s) | Non-Env (s) | Actor (s) | Gen (s) | Env (s) | ms/1k Non-Env | Eff. Tok/h | KL max / Clip max | Grad Norm |
|---|---|---|---|---|---|---|---|---|---|---|
| Block 0 (AB) | Base BF16 | 1,950.9 | 1,374.5 | 881.3 | 477.7 | 576.4 | 636.8 | 3.98M | 0.00190 / 0.00651 | 0.094 |
| Block 0 (AB) | Release Stack | 724.0 | 490.0 | 150.0 | 323.9 | 234.0 | 249.5 | 9.77M | 0.00979 / 0.00861 | 0.116 |
| Block 1 (BA) | Base BF16 | 1,479.7 | 1,221.3 | 862.8 | 342.7 | 258.5 | 581.5 | 5.11M | 0.00211 / 0.00548 | 0.095 |
| Block 1 (BA) | Release Stack | 738.6 | 562.0 | 198.3 | 349.3 | 176.6 | 276.4 | 9.91M | 0.01314 † / 0.00917 | 0.102 |
| Geomean Speedup (_A/B_) | | **2.32×** | **2.47×** | **5.06×** | **1.20×** | (external) | **2.32×** | **2.18×** | Clip ≤ 0.0092 ≪ 0.030 | All finite |

† On Block 1, evidence, clip-fraction (0.00917 ≪ 0.030), and finite-gradient checks passed (gradient norm 0.102 vs. 0.095 baseline), while KLmax = 0.01314 > 0.010 triggered the KL monitor and traced to an upstream `vLLM` 0.19.1 async-scheduling double-remap bug; the one-line alignment guard restores multi-turn mean PPO KL to BF16+MTP sync parity (0.00128 vs. 0.00132, Table 9).

### Multi-Turn Rollout-to-Actor KL Probe (Upstream `vLLM` 0.19.1 Concurrency Guard)

Following the Block 1 KL alert, the authors audited why single-turn 9B math RL sustained low PPO KL while continuous multi-turn batching elevated rollout-to-actor KL. Code inspection identified an upstream `vLLM` 0.19.1 concurrency bug under aligned Mamba caching with asynchronous scheduling and MTP: the accepted-token count buffer is already reordered during batch condensation and state swapping, then re-indexed a second time during input preparation before updating the GPU buffer.

Table 9 evaluates a one-line alignment guard preventing that duplicate remap across 16 deterministic multi-turn coding episodes (× 3 turns, ≈ 7.7k tokens):

- Mean PPO KL drops 19.1× on 9B (0.007165 → 0.000375; generation 8.61 → 8.42 s).
- Mean PPO KL drops 11.0× on 35B Selective MoE-FP8+MTP (0.014100 → 0.001284, matching pure-BF16+MTP synchronous mean KL 0.001315; generation 9.81 → 9.98 s across 7,556 vs. 7,672 scored tokens).
- The guard eliminates tokens with an importance ratio above 3 while keeping MTP, async scheduling, and selective MoE-FP8 intact.

#### Table 9: Deterministic 8-GPU Multi-Turn Coding KL Probe (16 Episodes × 3 Turns, ≈ 7.7k Tokens, Aligned Mamba Caching) — as far as the chunk goes

Compares `vLLM` rollout logprobs against BF16 actor logprobs across BF16 and selective MoE-FP8 arms with and without the alignment guard. `Ratio` > 3 reports the fraction of tokens whose actor/rollout importance ratio exceeds 3; `TIS` `ESS` denotes Truncated Importance Sampling effective sample size.

| Model | Rollout Configuration | Tokens | Mean PPO KL | p99 \|∆\| | Max \|∆\| | Clip (0.2) | Ratio > 3 | TIS ESS |
|---|---|---|---|---|---|---|---|---|
| 9B (BF16) | Frozen Baseline (no MTP) | 7,672 | 0.000711 | 0.1164 | 0.3033 | 0.0008 | 0.00000 | 0.9994 |
| 9B (BF16) | Evolved GDN kernels (no MTP) | 7,672 | 0.000496 | 0.1156 | 0.3443 | 0.0007 | 0.00000 | 0.9993 |

The chunk file ends mid-Table 9; rows after the two above are in the next chunk (chunk 11).

**Covers:** Bibliography entries [38]–[41] (with PaperBench fragment) and Appendix A1–A2 — System Configurations and Verification Modules; Statistical Calibration, Per-Block Ablation Receipts (Tables 7–8 complete), and FP8 Checks / Multi-Turn Rollout-to-Actor KL Probe (Table 9 partial, chunk-truncated).
