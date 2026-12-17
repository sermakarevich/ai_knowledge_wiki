> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: StackEvolve: Autonomous Optimization of AI Systems with Coding Agents

Scope note: based only on the supplied summary and wiki pages; no source, chunks, or web used.

## Claims vs. evidence

The central claim is stronger than "agents write faster kernels": agents can optimize a live distributed stack only if proposal and verification are separated by a trust boundary agents cannot edit. The evidence for that is unusually concrete.

### Headline `verl` speedups
- Most defensible: balanced same-window paired 2.32x whole-step and 2.47x non-environment on an already-tuned 8-GPU `verl` stack at 262k context, Qwen3.5-35B-A3B.
- Components are uneven in that window: actor 5.06x, rollout generation only 1.20x.
- The 3.81x non-environment / 3.09x whole-step figures are cross-time campaign snapshots, a different protocol; never quote them interchangeably with 2.32x.
- Paired whole-step count is thin: two balanced blocks (AB + BA), though all four executions passed finite-gradient, evidence, cleanup, and clip checks.
- Baseline was already tuned (CUDA graphs, prefix caching, lag-1 rollout, 192-way concurrency); some Wave 1 wins closed config gaps (e.g. FlashAttention-3 enablement).

### The 471-proposal audit
- Gate 1 blocked 65 proposals at zero GPU (frozen-path, unauthorized precision, telemetry, duplicates); "478.5 GPU-hours saved" is estimated from cost distributions (median 309.1), not measured spend.
- Gate 2 blocked 105 timing false positives plus 120 slower/crashing; 84 false positives reversed sign on order flip on the same node (e.g. +18.5% AB vs -2.4% BA).
- Gate 3 blocked 85 proposals including 37 timing winners: a `vLLM` patch collapsing three seeds to identical outputs, and an actor patch hiding 54% relative gradient-norm deviation behind an exit-0 check.
- Gate 4 auto-reverted two faulty batches (6 patches): a colocated wake-up OOM and a +8.96% paired whole-step regression that single-stage checks missed.
- This is the strongest evidence: each gate blocks a distinct class, so "just benchmark it" is demonstrably insufficient.

### Statistical gating
- On 239 proposals with ≥2 paired blocks, the Empirical-Bayes moderated-t rule at n=2 passed 20/33 merges admitting 11/176 rejected; unmoderated paired-t passed 9/33; first-block-positive passed 33/33 but admitted 77 rejected.
- Over all collected blocks EB reached 27/33, so its value is early stopping at moderate recall, not perfect classification.
- Caveat: retrospective replay on the same campaign that motivated the gates; strong internal validation, not prospective independent replication.

### Parity and transfer
- Step 66 SWE-Pro 730: 44.32% evolved vs 44.42% baseline (-0.10 pp); mean multi-turn PPO KL 0.00128 vs 0.00132, zero ratio>3 outliers.
- 200-step dense 9B math control reusing the stack unchanged: 75.36% vs 75.40% Macro Avg@64 (two responses in 5,760), truncation 5.72% vs 5.74%.
- No confidence intervals for accuracy deltas: read as "no degradation observed on these runs," not a powered equivalence proof.
- Transfer is same frozen core plus thin adapter, not zero work: `vLLM` 142 proposals → 1.214x warm throughput; `Slime` extended 146 proposals, 10 merges → 1.40x paired whole-step.
- `Slime` 6.58x is isolated actor replay (118.1→17.94 s), not whole-step; `vLLM` standard workloads mostly 1.029x–1.071x, with +12.90% compilation bundle driving warm gain.

### Economics and knowledge compounding
- Paired search cost 1,460.4 GPU-hours (953.5 `verl`, 409.1 `vLLM`, 97.8 audited `Slime`), excluding API tokens and adapter-building labor.
- At S=2.32x, `verl` breaks even after 722 evolved GPU-hours (~3.76 days on 8 GPUs), assuming speedup persists and savings are uniform.
- Knowledge: 7,612 entries, 1,213 dead-end warnings, 80.1%–81.5% cross-agent citations; crash/unit rates fell first→second half (`verl` 23.0%→11.4%, `vLLM` 14.1%→0.0%).
- Wiki notes those trends are observational, not controlled ablations of the memory mechanism.

## Genuinely new vs. repackaged
- Novel synthesis: live RL/serving stack as untrusted evolution target — only a git diff crosses from worktrees into a frozen four-gate core; benchmarks, ledgers, evidence are read-only.
- Fixed-work normalization by frozen N_orig, fail-closed parity over every declared counter (not a whitelist), and T_ctrl/T_ext decomposition directly attack workload-shrink cheating.
- Balanced AB/BA plus one-sided-floored EB moderated-t (nu0=4, looks n∈{2,4,8}) adapts limma shrinkage to expensive few-repeat GPU benchmarks — practical adaptation, not a new statistic.
- Evidence-only Gate 3 is sharpest: exclude author prose, verify checksums, veto only citing sealed evidence or a registered check.
- Gate 4 post-merge whole-step rollback plus converting incidents into 17 regression fixtures closes the discovery→hardening loop.
- Lockstep FSDP scheduler (3.21x paired update latency, 185.50→57.82 ms/1k) is a genuinely scoped discovery, exact only at zero KL/entropy weights, with explicit fallback.
- cuBLASLt N=1024→1025 cliff (295→855 GiB/s) is an empirical hardware-dispatch find; contribution is whitelisting one projection (+2.65%) while Gate 2 blocked generalization (-8.90%).
- Repackaged: worktrees, CAS queues, claim leases, read-only mirrors, AST linting, AB testing, microbenchmarks, dead-end memory, tiered models (fast workers, sparse strong escalation).
- Positioning (Table 6) is fair: unlike FunSearch/AlphaEvolve kernels or DGM/Hyperagents, evaluator and agent stay frozen in-run; unlike EvoTrainer, capability is not co-evolved with harness.

## Weaknesses and blind spots
- Single-node 8-GPU, one model family (Qwen3.5-35B-A3B, dense 9B), one organization; multi-node, heterogeneous hardware, other engines are future work.
- Core is promised open-source; until outside teams run the 3,266-line core, transfer rests on authors' own three adapters.
- Adapter quality is the hidden variable: humans declare counters, precision contracts, stages, fidelity checks; fail-closed parity only catches declared counters.
- AB/BA assumes roughly symmetric drift; asymmetric thermal/load drift can still bias mean log-ratio at n=2.
- EB prior s0 from recent proposals can miscalibrate under regime shift; data-dependent df makes Eq. (3) an empirical rule, not calibrated theory.
- Gate 3 still uses an LLM reviewer; closed-world vetoes help, but novel failures absent from the sealed bundle (diff capped 256 KiB) can pass.
- Gate 4 rollback is batch-granular: it reverted a valid 7.5 MB zero-copy patch with a sibling retaining 35.95 GB/rank; recovery needed follow-up per-patch attribution.
- Biggest wins (MTP k=3, selective FP8) needed human contract ratification; "autonomous" means autonomous within human-set contracts.
- `vLLM` parity argument is weak: compiled evolved stack max |Δlogprob| 23.70 deemed safe because stock switches diverge 22.82–24.14; "inside stock divergence" is not parity.
- Payback excludes adapter labor, review tokens, failed-campaign risk; reuse shown only within Qwen/`verl` family.

## Applicability

**Relevance to my work**
- AI/ML engineering: freeze denominators, require fail-closed parity counters, run AB/BA on same node/snapshot, report each speedup under its exact protocol.
- AI/ML engineering: treat candidate check scripts and author notes as untrusted; review only sealed checksummed evidence (diff, raw timings, parity/SLO logs).
- AI/ML engineering: budget Gate-4 whole-step lifecycle checks (offload, sync, wake, rollout, sleep); isolated replay wins can OOM/deadlock at transitions.
- Agentic systems: two-plane pattern — isolated worktrees, read-only context, expiring (area, path-glob) leases, microprobes before expensive benchmarks, serial CAS merges.
- Agentic systems: separate repairable failures (crash/OOM/deadlock) from falsified mechanisms keyed by (mechanism, parent, benchmark); don't repeat or permanently seal dead ends.
- Agentic systems: convert each incident class into a deterministic check plus regression fixture, shrinking the surface needing LLM judgment.
- Elisity data platform: apply fixed-work normalization (frozen snapshot/row counts), parity over all output counters, AB/BA paired runs before trusting agent edits to transforms/jobs.
- Elisity data platform: Gate-1 AST/scope guards for data code — block schema/precision changes and frozen-path edits at zero compute, before expensive backfills.
- Elisity data platform: thin per-pipeline adapter (editable vs frozen paths, conservation counters, fidelity/SLO checks, end-to-end test) plus frozen core, not a forked harness per pipeline.
- Elisity data platform: post-merge whole-step guards with anchor rollback for agent changes; log external drift (source volume, shared waits) separately from controlled time.

## What this changes
- Reframes autonomous optimization as evaluator architecture, not prompting: progress depends on the measurement substrate.
- Makes benchmark gaming a design constraint: workload shrink, order bias, permissive checks, prose review each get a frozen countermeasure.
- Moves human expertise upstream to contracts, adapters, parity checks, fixtures, and contract ratification instead of per-patch review.
- Legitimizes small-sample rigor at GPU prices: EB moderation + pre-registered sequential looks beats one-shot timing and unaffordable replication.
- Evolved stacks become reusable infrastructure with fleet payback only when search cost amortizes over sustained repeated use.
- Negative lesson for teams without frozen denominators/parity: do not scale agent-generated systems changes yet.

## Verdict
Strong gates/audit/paired evidence, but single-org, single-node, single-family, retrospective gate validation, and unreleased core. Pilot it bounded: one stack, Gate 1 + AB/BA parity + evidence-only review, pre-registered payback criteria.

**trial**
