---
type: index
title: "StackEvolve: Autonomous Optimization of AI Systems with Coding Agents"
description: "Index for StackEvolve, a system that lets coding agents optimize live distributed AI training and serving stacks only through a frozen four-gate verification core separated from exploration by a read/write trust boundary, with de-confounded AB/BA measurement, fail-closed workload parity, and post-merge rollback."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:48:04Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.16914
  - id: local-copy
    resource: source/source.md
tags:
  - autonomous-optimization
  - coding-agents
  - verification
  - distributed-training
  - serving
---

# StackEvolve: Autonomous Optimization of AI Systems with Coding Agents

StackEvolve asks whether automated coding helpers can safely make live, distributed AI training and serving stacks faster without gaming the tests or quietly doing less work. Its answer is to separate exploration from verification: helpers propose changes in isolated worktrees, but only a candidate diff crosses into a small frozen four-gate checking core that helpers cannot edit. This folder collects a short summary, three levels of reading, and detailed wiki pages on the measurement, verification, results, transfer, and appendices behind that claim.

## How to work through this

summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages.

Start with [summary](summary.md) for the whole story, then [beginner](beginner.md) for plain-words definitions, [intermediate](intermediate.md) for the mechanisms and evidence in detail, and [expert](expert.md) for claims versus evidence, limitations, and applicability. Use the wiki pages below to dig into each part of the paper.

## Read This Folder

- [Summary](summary.md) — Two-minute overview: the trust boundary, the four gates, the headline speedups across `verl`, `Slime`, and `vLLM`, and the authors and affiliations.
- [Beginner](beginner.md) — Plain-language walkthrough defining every term it uses, with the reported speedups and audit counts in accessible form.
- [Intermediate](intermediate.md) — Detailed explanation of the trust boundary, four gates, de-confounded measurement, Empirical-Bayes timing, exploration queue, evidence, and how to apply the approach.
- [Expert](expert.md) — Critical assessment of claims versus evidence, what is genuinely new, weaknesses and blind spots, applicability, and the overall verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview-and-problem.md) | Overview and problem: why live distributed stacks need a strict read/write trust boundary between autonomous exploration and a frozen four-gate verification core that de-confounds drift, order bias, and fidelity violations. |
| [02](wiki/02-measurement-and-confounding-model.md) | Measurement and confounding model: frozen-work normalization, fail-closed workload parity, balanced same-node AB/BA timing, conservative Empirical-Bayes gating, and transfer-ratio tracking. |
| [03](wiki/03-verification-gates-and-evidence-isolation.md) | Verification gates and evidence isolation: the frozen four-gate core including post-merge Gate 4 rollback, evidence-only review, scoped claims, microprobes, profile-guided steering, and tiered model roles. |
| [04](wiki/04-verification-audit-471-proposals.md) | Verification audit of 471 proposals and Gate-2 rule comparison: each gate blocks distinct failures, and conservative Empirical-Bayes moderation passes far more true merges than an unmoderated paired-t test while admitting far fewer rejected proposals than a first-block rule. |
| [05](wiki/05-verl-262k-rl-primary-evaluation.md) | Primary `verl` 262k RL evaluation: 2.32× balanced same-window whole-step speedup and 3.81× / 3.09× cross-time snapshot speedups on 8 GPUs, with gradient and clip checks passing and the lockstep FSDP scheduler cutting update latency 3.21×. |
| [06](wiki/06-paired-ablation-and-discoveries.md) | Paired ablation and discoveries: the 3.21× lockstep scheduler, the scoped cuBLASLt shape-cliff fix, zero-copy GDN weight views recovered after batch rollback, and long-horizon parity checks. |
| [07](wiki/07-transfer-step-progression-tables.md) | Step 0 → 120 → 200 progression and cross-stack transfer: near-parity at Step 200 on 9B math RL (75.36% vs 75.40%), transfer of the same frozen core to `Slime` and `vLLM` serving, and isolating 65K logprob drift to batching, topology/APC, and compilation. |
| [08](wiki/08-optimizations-and-related-context.md) | Forward/backward skipping, runtime microbatch regrouping, shared-expert overlap, and compact LM head: 6.58× actor-replay compression and 24.6 GiB/GPU VRAM cut, search break-even after 722 evolved GPU-hours, and positioning against earlier autonomous optimization frameworks. |
| [09](wiki/09-references-kernel-optimization.md) | KernelAgent reference and bibliography [4]–[37]: references on self-improving agents, kernel optimization, experiment automation, hyperparameter optimisation, and rigorous measurement. |
| [10](wiki/10-references-continued.md) | References continued ([38]–[41]) and Appendix A1–A2: exact 8-GPU models, precision rules, milestone progressions, the verification core, statistical calibration, and per-block ablation receipts (Tables 7–9). |
| [11](wiki/11-appendix-transfer-and-serving-tables.md) | 9B (BF16) + MTP (k=3) fragment and Appendix A3–A7: alignment-guard reductions (↓19.1× and ↓11.0×) and the evaluation, audit, serving, checkpointing, payback, and lifecycle evidence behind the measurements. |
| [12](wiki/12-appendix-sanitized-core-diff-fsdp.md) | Sanitized core diff and segmented FSDP: narrowly scoped, gate-verified patches — segmented FSDP with exact fallback, zero-copy GDN views, whitelisted cuBLASLt transpose, and empty-CP autograd guard — plus rollbacks and blocks isolating overgeneralization, OOM, and masked gradient drift. |
| [13](wiki/13-appendix-outcome-shared-context-writeback.md) | Outcome and shared-context writeback: an isolated-replay artifact on `Slime` converted into a verified autograd guard, with zero post-merge rollbacks and contributions to the 1.40× whole-step, 1.53× non-environment, and 6.58× actor-replay results. |

## Original Source

- Original paper: [StackEvolve: Autonomous Optimization of AI Systems with Coding Agents](https://arxiv.org/pdf/2612.16914) (arXiv, December 2026).
- Local copy: [source/source.md](source/source.md).
