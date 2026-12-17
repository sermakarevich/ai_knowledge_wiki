> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# StackEvolve: Autonomous Optimization of AI Systems with Coding Agents — Overview and Problem

**In one sentence:** StackEvolve argues that coding agents can sustain end-to-end optimization of live distributed AI stacks without chasing cluster noise or introducing silent regressions only if autonomous multi-agent exploration is separated by a strict read/write trust boundary from a small frozen four-gate verification core that de-confounds external drift, order bias, and fidelity violations.

## Key points

- In one live 262k-context coding-agent RL campaign on an 8-GPU cluster, the GPU compute stack ran **3.32× faster** than baseline while the training step took **9.7% longer**, because an unmodified external container pool drifted by **+235%** across days — external drift can mask multi-fold compute gains.
- Isolated kernels and self-contained benchmarks have an inexpensive, deterministic oracle that checks a fixed function in milliseconds; live distributed training and serving stacks have no such oracle, and patches can change effective work, alter numerical or service behavior, or pass an isolated replay only to fail at the next distributed phase transition.
- Naive generate-and-benchmark search breaks in three recurring ways: confounded end-to-end telemetry, order-biased and fast-yet-invalid proposals, and cross-phase/distributed regressions such as OOM on colocated engine wake-up or deadlocked 3D-parallel collectives.
- StackEvolve separates proposal from verification: only target-repository code and read-only shared context evolve, while agent weights, benchmarks, and the verification harness remain fixed, and only a candidate git diff crosses the trust boundary.
- The frozen four-gate harness combines zero-GPU AST checks (Gate 1), order-balanced same-node `AB`/`BA` benchmarking under fixed equal-work denominators (Gate 2), evidence-only domain fidelity and SLO review (Gate 3), and periodic post-merge whole-step rollback (Gate 4).
- Concurrent ephemeral coding agents coordinate without chat via expiring file-scoped claim leases, shared subsystem maps, bounded hardware microprobes, and an asynchronous strategist that re-allocates attention as bottlenecks shift and separates fixable crashes from paired-falsified dead ends.
- In balanced same-window paired runs on an already-tuned `verl` coding-agent RL stack (Qwen3.5-35B-A3B), the evolved stack achieves **2.32× whole-step speedup (2.18× token-normalized; 2.47× non-environment)**, and **3.81× non-environment (3.09× whole-step)** across campaign snapshots, while preserving coding accuracy and BF16 rollout-to-actor alignment.
- The identical frozen verification core is deployed across three multi-GPU stacks — `verl` and `Slime` for long-context coding-agent RL and standalone `vLLM` for serving — with only a thin stack adapter supplying stack-specific scope, counters, fidelity checks, and an integration anchor.

---

## Figure 1: The motivating paradox and verified speedups

**Authors and affiliations (title page):** Haoyu Zheng, Zhengyu Chen, Huaisheng Zhu, Teng Xiao, Jingang Wang, and Wenqiao Zhang — Meituan LongCat Team, Zhejiang University, and Allen Institute for AI. The title page notes "Work done during an internship at Meituan" (†) and marks corresponding authors with (*).

![Figure 1: StackEvolve across distributed AI systems — (a) training-step time in campaign snapshots on 8-GPU 262k coding-agent RL (verl), with sandbox drift masking a faster compute stack, and (b) verified speedups by measurement regime](images/source-p1-1.png)

The Figure 1 caption states the paradox and the accounting that resolves it:

> "(a) Full-step wall time in campaign snapshots on 8-GPU 262k coding-agent RL (`verl`): sandbox drift (+235%) masked a 3.32× faster compute stack; separated stage accounting tracks gains through kernel/scheduling patches (2.89× non-env) and multi-token prediction (MTP) + selective MoE-FP8 (3.81× non-env, 3.09× step). (b) Verified speedups under each benchmark's native protocol across `verl`, 200-step math RL, `Slime`, and matched-topology `vLLM` serving."

Figure 1(a) labels include the frozen (tuned BF16) baseline, the `verl` 262k learner (BF16+MTP), the same-window whole-step comparison, mid-run drift (BF16 + sandbox), kernel & scheduling patches (25 AI patches), and the full evolved stack (+ MTP & MoE-FP8). Figure 1(b) is headed "Verified Speedups by Measurement Regime" and includes 9B Math 32k RL (200-step full), `Slime` 262k whole-step (rapid transfer), and `vLLM` 8-GPU serving (matched topology); its note reads: "Each row reports its exact measurement protocol."

### Verified speedups reported in the introduction

| Stack / setting | Reported speedup | Protocol / note in the chunk |
|---|---|---|
| `verl` 262k coding-agent RL (Qwen3.5-35B-A3B), already-tuned stack | **2.32×** whole-step; **2.18×** token-normalized; **2.47×** non-environment | Balanced same-window paired runs |
| `verl` 262k coding-agent RL, campaign snapshots | **3.81×** non-environment; **3.09×** whole-step | Kernel/scheduling patches plus MTP and selective MoE-FP8; Figure 1(a) gives **2.89×** non-env for kernel/scheduling patches alone |
| 200-step math RL (reuse unchanged) | **1.65×** faster at matched accuracy | Same evolved stack reused unchanged |
| `Slime` (transferred unchanged across engines) | **1.40×** paired whole-step; **6.58×** actor replay | **10 verified merges** landed on `Slime` |
| Mature `vLLM` serving (matched topology) | **1.214×** warm throughput; wins **6/6** matched-topology workloads | Transferred unchanged across engines |
| Offline gate replay | **471 proposals** audited | Static prechecks, order-balanced benchmarking, and evidence-only fidelity gates filter timing noise and fast-yet-invalid patches before the trunk |

## 1 Introduction: why live distributed stacks lack a cheap oracle

The introduction opens with the Figure 1(a) paradox: during one live 262k-context coding-agent RL campaign on an 8-GPU cluster, the GPU compute stack ran **3.32× faster** than baseline while the training step took **9.7% longer**, because an unmodified external container pool drifted by **+235%** across days. The authors state that this "captures why optimizing distributed AI systems end to end is fundamentally different from synthesizing fast standalone kernels."

Recent coding-agent and evolutionary optimizers achieve gains on isolated kernels and self-contained benchmarks [1–3], where an oracle checks a fixed function in milliseconds. Live distributed AI training and serving stacks have no such oracle [4, 5]: they tightly couple hybrid attention and Mixture-of-Experts (MoE) kernels, distributed collectives, colocated train–rollout memory handoffs, and shared external pools, so a candidate patch can change the effective work performed, alter numerical or service behavior, or pass an isolated replay only to fail at the next distributed phase transition. The paper frames its central systems question verbatim:

> "can coding agents sustain end-to-end optimization over live distributed AI stacks without chasing cluster noise or introducing silent regressions?"

### The three failure modes of naive generate-and-benchmark search

1. **Confounded end-to-end telemetry** — shared-pool jitter or changing token denominators swamp genuine multi-fold GPU gains.
2. **Order-biased and fast-yet-invalid proposals** — single-run speedups flip sign when baseline and candidate order is reversed on the same node, or win timing benchmarks precisely by violating gradient parity, random-seed diversity, or tail-latency contracts.
3. **Cross-phase and distributed regressions** — patches passing isolated stage replays trigger out-of-memory (OOM) failures during colocated engine wake-up or deadlock 3D-parallel collectives.

Prompt-level rules and generic LLM judges cannot close these gaps: "whenever an agent can touch the evaluation environment or commentary it is judged on, verification loses integrity."

### The StackEvolve answer: a two-plane closed loop

StackEvolve is presented as a "target-agnostic, verification-first framework that couples an autonomous multi-agent exploration plane with a small, frozen verification core across a strict read/write trust boundary (Figures 2–3)." Only target-repository code and read-only shared context evolve during a run; agent weights, benchmarks, and the verification harness remain fixed. In the authors' framing:

> "profile-guided exploration decides what gets tried, while independent verification decides what survives"

and every verdict doubles as grounded evidence directing subsequent search.

On the exploration side, concurrent ephemeral coding agents coordinate without chat via expiring file-scoped claim leases, shared subsystem maps, bounded hardware microprobes, and an asynchronous strategist that re-allocates attention as bottlenecks shift (for instance, from actor updates to rollout generation) while separating fixable crashes from paired-falsified dead ends.

Across the trust boundary, only a candidate git diff enters the frozen four-gate harness: zero-GPU abstract syntax tree (AST) checks; order-balanced same-node `AB`/`BA` benchmarking under fixed equal-work denominators; evidence-only domain fidelity and service-level objective (SLO) review; and periodic post-merge whole-step rollback. Because full-context multi-GPU runs permit only a handful of paired repeats per candidate, StackEvolve pairs balanced `AB`/`BA` blocks with conservative small-sample sequential gating to suppress timing false positives without discarding real speedups.

### Contributions claimed in the introduction

- **Closed-loop optimization architecture and cross-stack audit (Sections 2–3):** a two-plane architecture uniting asynchronous lease-based multi-agent exploration, bounded microprobing, and failure-aware knowledge compounding with a frozen four-gate verification core and a thin stack-adapter contract. Offline gate replay across **471 proposals** shows how the gates filter timing noise and fast-yet-invalid patches before they reach the trunk.
- **End-to-end RL gains, learning parity, and cross-stack transfer (Sections 4, 6, 7):** on the already-tuned `verl` stack (Qwen3.5-35B-A3B) the evolved stack combines kernel and scheduling patches with agent-engineered speculative decoding and selective routed-expert FP8, achieving the speedups in the table above while preserving coding accuracy and BF16 rollout-to-actor alignment; the same stack runs **1.65×** faster at matched accuracy on 200-step math RL, and the unchanged transfer reaches **1.214×** warm throughput and **6/6** workload wins on `vLLM`, with **10 verified merges** on `Slime` (**1.40×** paired whole-step; **6.58×** actor replay).
- **Autonomous systems discoveries and reusable stack insights (Sections 5, 7):** three-stage lockstep Fully Sharded Data Parallel (FSDP) scheduling (**3.21×** update latency cut), a cuBLASLt GEMV shape cliff (**N = 1024 → 1025**, **2.90×** bandwidth jump) with verified scoping, and zero-copy colocated weight views — alongside **65K** execution-path parity attribution and evidence that evolved stacks transfer across subsequent runs and models without additional search.

## 2 The StackEvolve Verification-First Architecture (opening)

StackEvolve separates proposal from verification behind a strict read/write trust boundary so the same unchanged optimization harness can govern heterogeneous AI training and serving systems (Figure 2 and Algorithm 1). Across every deployment, the frozen verification core owns four responsibilities:

| Gate | Responsibility |
|---|---|
| Gate 1 | Static invariant enforcement (zero-GPU AST checks) |
| Gate 2 | Order-balanced same-node sequential benchmarking (`AB`/`BA` under fixed equal-work denominators) |
| Gate 3 | Evidence-only semantic and fidelity review (domain fidelity and SLO) |
| Gate 4 | Periodic post-merge whole-step rollback |

Each target stack plugs in through a thin adapter supplying only four stack-specific definitions: (i) editable vs. frozen repository paths and precision contracts; (ii) stage decomposition and workload-conservation counters; (iii) deterministic parity, diversity, or SLO fidelity checks; and (iv) an end-to-end integration test. The harness keeps benchmark execution, metrics, and ledgers strictly outside every agent's write scope; coding agents edit only target code inside isolated git worktrees and read prior findings through a whitelisted read-only mirror, so only the patch diff crosses the trust boundary.

### 2.1 Confounding Model and De-Confounded Measurement (opening)

On live distributed AI infrastructure, end-to-end wall-clock execution time `T_wall(H, t)` over a measurement window for repository state `H` partitions into critical-path compute and boundary stages controlled by the target stack plus external wait outside the stack's control:

`T_wall(H, t) = T_ctrl(H, t) + T_ext(H, t) = Σ_{s ∈ S_ctrl} T_s^[exp](H, t) + T_ext(H, t)` — Equation (1)

Here each `T_s^[exp](H, t)` is the disjoint critical-path duration attributed to an adapter-declared stage `s ∈ S_ctrl` under a single attribution rule, so controlled stages, waits, and `T_ext(H, t)` partition `T_wall(H, t)` without double-counting overlapped work. In the colocated coding-agent RL deployments (`verl` and `Slime`), the adapter instantiates `T_ctrl ≡ T_non-env = T_actor + T_generation + T_boundary` (with host-side tokenization accounted separately from remote execution) and `T_ext ≡ T_env` for exposed repository unit-test waits inside a shared external container pool whose latency fluctuates by over **200%** across days. In disaggregated or fully asynchronous RL pipelines, `T_s^[exp]` attributes each elapsed critical-path interval to the active bottleneck stage. The chunk text ends mid-sentence at this point, so the remainder of §2.1 is not covered here.

**Covers:** Title page and Figure 1 (speedups and sandbox-drift paradox); §1 Introduction — why live distributed stacks lack a cheap oracle, the three failure modes, the two-plane StackEvolve design, and the three contributions; §2 opening (frozen four-gate core and thin stack adapter) and §2.1 opening (confounding model, Equation (1), and the colocated `T_non-env` / `T_env` decomposition, truncated mid-sentence at chunk end).
