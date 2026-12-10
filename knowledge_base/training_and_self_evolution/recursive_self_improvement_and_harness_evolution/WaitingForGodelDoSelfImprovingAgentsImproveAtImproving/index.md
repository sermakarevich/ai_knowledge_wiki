---
type: index
title: 'Waiting for Gödel: Do Self-Improving Agents Improve at Improving?'
description: Folder index for the Waiting for Gödel paper, guiding readers from summary to expert analysis and detailed wiki notes on editor advantage, harness evolution, and the Hyperagents audit.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:40:08Z
sources:
- id: original
  resource: https://arxiv.org/pdf/2612.06167
- id: local-copy
  resource: source/source.md
tags:
- recursive-self-improvement
- ai-agents
- evaluation
- harness-evolution
---

# Waiting for Gödel: Do Self-Improving Agents Improve at Improving?

This folder distills the paper's test of whether harness self-edits make agents better at improving, not just better at benchmark tasks. Fixed-target editor comparisons show task reward rises everywhere while editing ability barely improves, with efficiency gains instead. Start with the summary, then go deeper as needed.

## How to work through this

Read in this order: [summary](summary.md) (~2 min) for the result, [beginner](beginner.md) (~5 min) for plain-language intuition, [intermediate](intermediate.md) (~10 min) for methods and evidence, [expert](expert.md) (~10 min) for claims grading and limits, then the wiki pages below for section-by-section detail.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [Beginner](beginner.md) — plain-words explanation with a jargon decoder.
- [Intermediate](intermediate.md) — problem, ideas, mechanism, evidence, and how to apply it.
- [Expert](expert.md) — claims vs. evidence, novelty, blind spots, applicability, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-waiting-for-godel-overview.md) | Paper overview, abstract, introduction, RSI mechanism versus trajectory, and editor-advantage method. |
| [02](wiki/02-trajectory-based-criterion.md) | Why successive self-edit gains mislead, composite-index limits, editor-advantage definition, and generation protocol. |
| [03](wiki/03-mean-reward-of-agents.md) | Multi-target swap results, token-use efficiency, benchmark setups, and the Hyperagents prompt-sensitivity rerun. |
| [04](wiki/04-self-improving-llm-agents.md) | Related work on self-improving agents, benchmarks, discussion conclusions, and sustained-feedback outlook. |
| [05](wiki/05-experimental-design.md) | Sandboxed harness-only restrictions and the limited scope of the editor-advantage finding. |
| [06](wiki/06-references-zhang-duan.md) | Bibliography span from GLM-5 through h1 with running headers only and no results. |
| [07](wiki/07-references-wagner-shirobokov.md) | Bibliography span from AlphaEvolve onward plus Appendix A opening on agents and patch storage. |
| [08](wiki/08-editor-modification-scope.md) | Editable versus trusted code, initial harness and prompts, history logs, parent selection, and benchmarks. |
| [09](wiki/09-hyperagents-ablation.md) | Hyperagents ablation prompts, joint scoring, and per-benchmark narrowing of the full-versus-ablation gap. |
| [10](wiki/10-appendix-figures.md) | Selected self-edits: interface checks, ARC-AGI-3 control probes, and Terminal-Bench deliverables checks. |

## Original Source

- ArXiv paper: [Waiting for Gödel: Do Self-Improving Agents Improve at Improving? (PDF)](https://arxiv.org/pdf/2612.06167)
- Local copy: [source/source.md](source/source.md)
