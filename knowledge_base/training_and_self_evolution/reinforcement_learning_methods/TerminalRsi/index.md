---
type: index
title: 'Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine'
description: Index for the Terminal-RSI distillation folder: summary, leveled guides, and nine wiki pages.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:42:24Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2610.22192
  - id: local-copy
    resource: source/source.md
tags:
  - terminal-agents
  - reinforcement-learning
  - self-improvement
  - reward-shaping
---

# Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine

This folder distills the Terminal-RSI paper into a short summary, three leveled guides, and nine wiki pages. The work trains terminal agents by alternating actor-only rewriting with critic-preserving policy refinement, turn-boundary credit, and dense-to-success-prioritized rewards. Start with the summary, then go deeper as needed.

## How to work through this

Read [summary](summary.md) (~2 min) for the full picture, then [beginner](beginner.md) (~5 min) for plain-words intuition, then [intermediate](intermediate.md) (~10 min) for mechanisms and evidence, then [expert](expert.md) (~10 min) for claims-versus-evidence critique, then the wiki pages below for section-level detail.

## Read This Folder

- [summary](summary.md) — human-readable TL;DR, problem, ideas, findings, and limits.
- [beginner](beginner.md) — plain-words explanation with a jargon decoder.
- [intermediate](intermediate.md) — problem, ideas, how it works, evidence, and how to apply it.
- [expert](expert.md) — claims versus evidence, novelty, weaknesses, applicability, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01 — Introduction: terminal agents evaluated](wiki/01-introduction-terminal-agents-evaluated.md) | Terminal evaluation framing, temporal dilation, value drift, proxy-outcome mismatch, and Terminal-RSI overview |
| [02 — Offline recalibration and TB-GAE](wiki/02-offline-recalibration-high-reward-failure.md) | SPR ordering and stability, TB-GAE turn-boundary credit, continuation and critic error, RPR objectives, and RPR-1/RPR-2 results |
| [03 — Evaluation protocol and retained gains](wiki/03-evaluation-protocol-retained-gains.md) | Benchmarks and Mean@3 protocol, retained-stage gains, frontier comparison, and RPR-1/RPR-2 training dynamics |
| [04 — Critic EV, long-horizon, and reward sensitivity](wiki/04-numeric-thresholds.md) | Critic explained variance, LHTB strict completion, SWR100 plateau, difficulty strata, rescoring, and drift/Rust-C case studies |
| [05 — Variants, systems, limits, conclusion](wiki/05-variants-systems-limitations-conclusion.md) | Alternative update and critic variants, async training systems, task curricula, limitations, and conclusion |
| [06 — References and training configuration](wiki/06-references-authors.md) | References [30]–[56], optimization and sampling, execution and monitoring, benchmark protocol, and reproducibility |
| [07 — Reproducible definitions and appendices](wiki/07-reproducible-definitions-equations.md) | Reward assumptions, calibration tables, radar scaling, trajectory populations, TB-GAE derivations, KL interpretation, and evaluation provenance |
| [08 — Hard results and diagnostics](wiki/08-terminal-bench-hard-results.md) | RSR-first comparison, data coverage and prospective controls, supplementary diagnostics, auxiliary evaluation, and trajectory evolution |
| [09 — Second RPR-2 trial and closure](wiki/09-second-rpr-2-trial.md) | RPR-2 trial implementation details, embedding-drift closure, and Rust-C FFI exact-output closure |

## Original Source

- Original paper: <https://arxiv.org/pdf/2610.22192>
- Local copy: [source.md](source/source.md)
