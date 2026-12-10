---
type: index
title: "GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance"
description: "Folder index for the GUARD paper — summary, digest, wiki pages, and study aids on grader-free harness evolution with regret guidance."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:39:26Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.23476
  - id: local-copy
    resource: source/source.md
tags: [recursive-self-improvement, agent-harness, regret-guidance, continual-learning]
---

# GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance

GUARD is a grader-free loop for improving a frozen-model agent's editable harness without forgetting or memory bloat. It derives pre-execution checklists, grades rollouts with two-layer self-review, ranks criteria by paired regret, and promotes edits only through a Soft-HURT gate. This folder holds the summary, digest, 23 wiki pages, and study aids for the paper.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the problem, key ideas, and headline results.
2. Read [digest](digest.md) (~10 min) for the full per-chunk argument in five moves with verbatim key bullets.
3. Work through the wiki pages in order (table below), using [questions](questions.md) for retrieval practice, [explainer](explainer.md) for intuition, and [critical_thinking](critical_thinking.md) for claims-vs-evidence checks.

## Read This Folder

- [summary](summary.md) — human-readable and technical TL;DR, problem, ideas, findings, future directions.
- [digest](digest.md) — per-chunk digest with in-one-sentence headers and the five-move argument.
- [explainer](explainer.md) — intuitive explainer for the GUARD loop.
- [critical_thinking](critical_thinking.md) — critical analysis of claims versus evidence.
- [questions](questions.md) — retrieval-practice questions with answers covering every wiki page.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-overview-and-problem.md) | Overview and problem: closed-loop grader-free harness evolution with self-checks and regret |
| [02](wiki/02-background-offline-regularization.md) | Background: why persistent-harness self-editing degrades; frozen-model text-space policy framing |
| [03](wiki/03-rollout-steering.md) | Rollout steering with fixed solver weights and evolving Markdown playbook |
| [04](wiki/04-regret-score-and-strict-gate.md) | Regret score S(τ), strict gate, paired hurt-plus-gap priority and regret bundle |
| [05](wiki/05-promotion-update-rule.md) | Promotion update rule: group fitness, contrastive prompt evolution, Soft-HURT promotion |
| [06](wiki/06-repaired-candidates-and-suite-params.md) | Repaired candidates, single conditional repair, rejection ledger, Theorem 1 setup |
| [07](wiki/07-theory-zero-condition.md) | Theory: zero left-hand-side condition, concentration bound, factored speedup, Theorem 2 |
| [08](wiki/08-dominance-criterion.md) | Dominance criterion: regression ranking, exact trade-off, exact pinning |
| [09](wiki/09-past-bench-results.md) | PAST-Bench results across 12 families vs persistent baselines |
| [10](wiki/10-method-gemini-adaptation-family.md) | Unified Gemini 4 adaptation family: EvoHarnessBench accuracy and efficiency |
| [11](wiki/11-robustness-tool-schema-shift.md) | Robustness under tool-schema shift on Drift Gauntlet streams |
| [12](wiki/12-offline-summary.md) | Offline summary: self-reviewer calibration and gate fidelity |
| [13](wiki/13-optimization-references-grpo.md) | References fragment [4]–[29], no optimizer claims |
| [14](wiki/14-references-memory-agents.md) | References [30]–[62] on memory agents plus appendix and Theorem 1 proof opening |
| [15](wiki/15-promotion-threshold-hurt-vs-delta.md) | Promotion threshold Hurt vs Delta, noise bound, repair-vs-discovery bounds |
| [16](wiki/16-rubric-and-rounds.md) | Rubric and experiment rounds setup with rollout controls |
| [17](wiki/17-framework-vs-environment-optimization.md) | Framework comparison table: optimization targets and closed-loop controls |
| [18](wiki/18-arms-candidates-rollouts-selection.md) | Arms, candidates, rollouts, selection rule, and shared seed prompt |
| [19](wiki/19-learnings-trigger-scope.md) | Learnings: narrow [iff]-scoped triggers win, broad rules regress |
| [20](wiki/20-pre-execution-checklist-derivation.md) | Pre-execution checklist derivation cost model and memory tiers |
| [21](wiki/21-suite-train-frozen-split.md) | Professional suites: 24 TRAIN to 16 frozen DEV results |
| [22](wiki/22-continual-drift-stream.md) | Continual drift streams per-group dynamics with zero forgetting |
| [23](wiki/23-sequential-search-comparison.md) | Parallel M=2 pooling vs equal-budget sequential search ablation |

## Original Source

- arXiv: [2611.23476](https://arxiv.org/abs/2611.23476)
- Local copy: [source/source.md](source/source.md)
