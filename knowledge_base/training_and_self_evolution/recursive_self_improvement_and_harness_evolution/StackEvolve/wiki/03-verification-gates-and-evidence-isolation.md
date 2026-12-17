> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Verification Gates and Evidence Isolation
**In one sentence:** StackEvolve forbids stylistic rejections under a closed-world rubric requiring sealed evidence or a registered check for every veto, runs a frozen four-gate verification core including post-merge Gate 4 whole-step rollback, and pairs it with a stateless asynchronous exploration plane (profile-guided steering, scoped claims, microprobes, and failure-aware evidence handoffs with tiered models) so strict gating sustains rather than stalls autonomous discovery across 471 audited proposals.

## Key points
- The isolated reviewer vetoes only on sealed evidence: an early `verl` proposal gained 20–35% on actor updates with exit code 0 but hid a 54% relative gradient-norm deviation behind a permissive branch, and it was vetoed after reading only the sealed measurements and diff.
- Runtime-reachability audits separate dead wiring bugs from falsified optimization ideas, and between runs each new class of bug caught in review becomes a deterministic check plus one of 17 sanitized incident regression tests (Appendix A4).
- Gate 4 runs after merge onto trunk on the full multi-phase lifecycle — FSDP Update → Param Offload → Weight Sync → Engine Wake → Multi-Turn Rollout → Sleep — auto-reverting the offending commit batch to the last verified anchor on any OOM, crash, correctness error, or regression.
- Profile-guided steering is asynchronous and stateless: a strategist reading de-confounded stage shares (Eq. (1)) and rolling transfer ratios ρk refreshes a one-page brief, shifting attention from actor updates to rollout generation once actor share shrank, and no region may be declared hardware-bound while measured latency is more than 2× its theoretical roofline.
- Workers run short single-ticket sessions in isolated git worktrees under expiring atomic `(area, path-glob)` claim leases, submit diffs in under a second without waiting for verification, and a serial head compare-and-swap (CAS) queue commits only if trunk head matches the tested parent `_H_`.
- Before expensive 8-GPU paired benchmarking, workers audit _submitted → executed → effective_ work and run bounded microprobes (1–8 GPUs, ≤2 min on committed `HEAD`), e.g. isolating the single _N_ =1024 cuBLASLt projection cliff in nine rapid sweeps.
- Every verdict returns through the read-only mirror as structured memory separating _repairable engineering failures_ (OOMs, crashes, collective deadlocks, unreachable wiring bugs) from _paired-falsified mechanisms_ keyed by `(mechanism, parent, bench)`.
- The audited cohort totals 471 proposals (366 benchmarked, 1,460.4 paired-bench GPU-h, 36 surviving merges, 6 rollbacks) across `verl` (297), `vLLM` 0.19.1 (142), and `Slime` (32), all targeting Qwen3.5-35B-A3B on 8-GPU nodes.

---
## Closed-world rubric, sealed evidence, and runtime reachability

The chunk opens mid-argument: review proceeds "under a closed-world rubric (forbidding stylistic rejections and requiring every veto or follow-up action to cite sealed evidence or a registered check)", and audits runtime reachability so dead wiring bugs are separated from falsified optimization ideas.

Worked example: an early `verl` proposal accelerated actor updates by 20–35% with exit code 0, yet hid a 54% relative gradient-norm deviation behind a permissive branch; reading only the sealed measurements and diff, the isolated reviewer vetoed the merge. Between runs, each new class of bug caught during review is converted into a deterministic check plus one of 17 sanitized incident regression tests (Appendix A4), steadily shrinking what requires LLM judgment.

## Gate 4: post-merge whole-step checks

Single-stage benchmarks cannot fully capture multi-phase distributed lifecycles such as colocated RL:

> FSDP Update → Param Offload → Weight Sync → Engine Wake → Multi-Turn Rollout → Sleep

Patches that pass isolated replays can still retain gigabytes of staging buffers across offload, erase speculative drafter weights on sleep/wake, or deadlock 3D-parallel collectives on sparse live microbatches. Gate 4 therefore runs _after_ patches merge onto trunk: periodic whole-step checks run the full loop and auto-revert the offending commit batch to the last verified anchor on any OOM, crash, correctness error, or regression.

## 2.4 Autonomous Exploration, Coordination, and Knowledge Compounding

Strict gating alone cannot sustain discovery: if concurrent coding agents collide on the same files, waste scarce 8-GPU paired benches on unverified guesses, or abandon high-upside directions after a fixable crash, the loop stalls. StackEvolve therefore pairs the frozen verification core with a stateless, non-blocking exploration plane designed around four systems abstractions (Figure 3).

![Figure 3: Autonomous exploration, coordination, and knowledge-compounding plane of StackEvolve](images/source-p7-1.png)

Figure 3 trust rule, as captioned in the chunk: "All diffs verified identically" — primary workers and verifier: DeepSeek-V4.1-Flash-1017; sparse steering and escalation: GPT-6.2-Sol. Asynchronous profile-guided steering (1) directs an elastic pool of ephemeral coding agents coordinating via atomic `(area, path-glob)` claim leases and shared subsystem maps (2), which run bounded diagnostic microprobes (3) before submitting diffs asynchronously across the trust boundary into the frozen four-gate core and serial head-CAS merge queue. Sealed outcomes return strictly through the read-only mirror (4), separating verified profiles and repairable crashes from scoped paired-falsified dead ends.

### Profile-Guided Asynchronous Steering

Rather than assigning tasks through a blocking central planner, a stateless strategist runs asynchronously whenever new whole-step profiles land. Reading de-confounded stage shares (Eq. (1)) and rolling transfer ratios _ρk_, it refreshes a concise one-page strategic brief highlighting top exposed bottlenecks and cross-subsystem gaps — naturally shifting attention from actor updates to rollout generation once actor share shrank.

Two anti-stagnation guards govern this brief:

- Subsystems holding significant step share cannot be closed on inconclusive noise.
- No region may be declared hardware-bound while measured latency remains more than 2× above its theoretical roofline.

### Asynchronous Scoped Claims and Serial CAS Commits

A configurable pool of concurrent coding agents runs short, single-ticket sessions inside isolated git worktrees, avoiding long-context degradation and multi-agent chat overhead. Before editing, each worker acquires an expiring atomic `(area, path-glob)` claim lease. Claiming serves two purposes simultaneously: it prevents concurrent workers from colliding on the same files, and it automatically returns area-scoped prior art (past merges, rejections, and shared subsystem code maps) so each worker begins with exact local history.

Completed diffs submit asynchronously in under a second — workers release GPU and claim leases immediately rather than waiting for verification — while a serial head compare-and-swap (CAS) merge queue commits accepted patches only if trunk head matches the tested parent _H_, superseding stale overlapping commits cleanly.

### Discriminating Microprobes and Work Audits

Before committing a candidate to expensive 8-GPU paired benchmarking, workers audit _submitted → executed → effective_ work along the hot path (checking outputs, normalization denominators, gradients, and stateful caches) and execute bounded on-node diagnostic microprobes (1–8 GPUs, ≤2 min on committed `HEAD`). Cheap microprobes falsify microarchitectural hypotheses directly on target hardware — such as isolating the single _N_ =1024 cuBLASLt projection cliff in nine rapid sweeps before entering full serving evaluation (Section 5.2).

### Failure-Aware Evidence Handoffs and Tiered Model Roles

Every verdict serves both as a merge decision and as structured memory returning across the read-only mirror (Figure 3, bottom). The ledger separates:

| Category | Contents | Disposition |
|---|---|---|
| _Repairable engineering failures_ | OOMs, crashes, collective deadlocks, and unreachable wiring bugs | Remain open for iterative recovery |
| _Paired-falsified mechanisms_ | Scoped stop-chasing entry keyed by `(mechanism, parent, bench)` | Later workers neither repeat disproved ideas nor permanently seal a direction whose hot-path preconditions later change |

To keep exploration economical without weakening verification, StackEvolve uses a tiered model assignment across the same trust boundary: the parallel coding workforce and the primary isolated evidence reviewer run on a fast coding model (**DeepSeek-V4.1-Flash-1017**), which authors the large majority of proposals and verified merges across all three stacks, whereas **GPT-6.2-Sol** serves only in sparse, bounded escalation roles — periodic asynchronous strategic synthesis and stalled multi-file deep-water cases — whose edits pass through the identical untrusted four-gate harness (campaign setup in Table 2).

Human operator intervention is restricted to two lightweight governance protocols: (i) infrastructure recovery (re-queuing preempted elastic-queue jobs and sandbox uptime), and (ii) contract-policy ratification when coding agents propose optimizations that alter precision or decoding contracts — specifically multi-token prediction (MTP, _k_ =3) and selective routed-expert FP8 — which Gate 1 holds until parity and drift checks clear (Section 4).

## 3 Verification Audit Across Three Systems

Before examining per-stack speedups, StackEvolve evaluates its verification core itself across all three 8-GPU stacks targeting Qwen3.5-35B-A3B: `verl` coding-agent RL (297 proposals), standalone `vLLM` `0.19.1` serving (142 proposals), and `Slime` multi-turn RL (32 proposals). Table 2 summarizes the unified campaign setup and resource footprint across all **471 proposals**. To measure how often each defense layer mattered without rerunning benchmarks, the authors ran a zero-GPU offline gate replay across the full 471-proposal cohort; Figure 4a partitions every proposal into seven mutually exclusive final dispositions summing to 471 (per-stack breakdown in Appendix A4).

### Table 2: Unified campaign setup and resource summary

All stacks ran on 8-GPU nodes using `DeepSeek-V4.1-Flash-1017` for parallel coding workers and primary isolated verifiers, with sparse `GPT-6.2-Sol` strategic and deep-water escalation (Section 2.4). Paired Bench GPU-h measures completed paired subsystem benchmark compute under the unified verification harness (December 8, 2026 audited cohort).

| Target Stack | Proposals | Benchmarked | Paired Bench GPU-h † | Surviving Merges | Rollbacks |
|---|---:|---:|---:|---:|---:|
| `verl` 262k Coding RL | 297 | 223 | 953.5 | 28 | 6 |
| `vLLM` 8-GPU Serving | 142 | 125 | 409.1 | 4 | 0 |
| `Slime` 262k Coding RL | 32 | 18 | 97.8 | 4 ‡ | 0 |
| **Total (Audited Cohort)** | **471** | **366** | **1,460.4** | **36** | **6** |

† Completed paired subsystem benchmark compute under the unified harness; see Appendix A6 for cluster overhead and payback scope. ‡ Audit cohort cutoff; `Slime` continued to 10 verified merges across 146 proposals (Section 7.2).

### Figure 4: offline gate replay and Gate 2 validation (chunk truncates mid-caption)

The chunk includes Figure 4's body text in garbled form and the start of its caption, which reads in part: "**Offline verification audit across 471 proposals and Gate 2 validation across 239 multi-block runs.** (a) Mutually exclusive final dispositions summing to 471 (parentheticals denote in-column subsets). (b) Block 0 (`AB`) vs. Block 1 (`BA`) speedups across 239 multi-block proposals (axes clipped to [−15%, +42%]; 17 …" — the caption is cut off at the chunk boundary.

Legible Figure 4 labels in the chunk name the seven disposition categories of panel (a) — Gate 1 · Static (0 GPU), Gate 2 · Slower / crash, Gate 2 · False pos. (AB/BA), Gate 3 · Fidelity / SLO, Gate 4 · Post-merge rollback, Other (cluster / rebase), and Merged (surviving) — and panels (b)/(c) as "Paired AB vs. BA Replay (N = 239)" and "Gate-2 Empirical Ablation (N = 239)". Panel (a)'s axis is labeled "Proposals (Mutually Exclusive; N = 471)".

**Covers:** Tail of the section preceding 2.4 (closed-world rubric, sealed-evidence veto example, runtime-reachability audit, 17 incident regression tests, Gate 4 post-merge rollback), §2.4 Autonomous Exploration, Coordination, and Knowledge Compounding (profile-guided asynchronous steering, scoped claims and serial CAS commits, discriminating microprobes, failure-aware evidence handoffs and tiered model roles, human governance protocols), and §3 Verification Audit Across Three Systems through Table 2 and the start of Figure 4 (471-proposal offline gate replay; Gate 2 validation on 239 multi-block runs).
