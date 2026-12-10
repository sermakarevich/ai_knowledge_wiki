---
type: folder-index
title: Interpretable weight-space programming builds transparent transformers and brain encoding models
description: Index to the summary, digest, wiki pages, and supporting notes for the iWSP paper (arXiv:2611.18114).
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:36:00Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.18114
  - id: local-copy
    resource: source/source.md
tags: [interpretable-ml, brain-encoding, transformers, llm-agents, weight-space]
---

# Interpretable weight-space programming builds transparent transformers and brain encoding models

An LLM agent hand-writes model weights and stimulus features directly in code — no backpropagation — revising them over many iterations against a fixed evaluator score. The same loop builds exact compact transformers for algorithmic tasks and interpretable brain-encoding models for vision, language, and audition, with readability enforced by an LLM audit and a rebuild-from-a-≤200-word-description test.

## How to work through this

1. Start with [summary.md](summary.md) (~2 min) for the TL;DR, problem, key ideas, and findings.
2. Then read [digest.md](digest.md) (~10 min) for the section-by-section argument in five moves.
3. Then go through the wiki pages in order via the table below for full detail.

## Read This Folder

- [summary.md](summary.md) — human-readable TL;DR, problem, ideas, findings, future work.
- [digest.md](digest.md) — section-by-section digest plus the argument in five moves.
- [explainer.md](explainer.md) — background explainer for the paper's concepts.
- [critical_thinking.md](critical_thinking.md) — critical reading: strengths, limits, open questions.
- [questions.md](questions.md) — study/discussion questions, at least one per wiki page.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01 — iWSP overview](wiki/01-iwsp-overview.md) | The iWSP loop: agent hand-writes weights in code, evaluator scores, audit plus rebuild test. |
| [02 — Benchmark evaluation](wiki/02-benchmark-evaluation.md) | Setup: 13 algorithmic + 4 NLP tasks without training, brain encoding via fixed ridge readout. |
| [03 — Accuracy results](wiki/03-accuracy-results.md) | 100% hidden accuracy on algorithmic tasks, crude approximations on NLP, verified by rebuilds. |
| [04 — Vision encoding from V1 filtering](wiki/04-vision-encoding-v1.md) | 600-iteration search recovering Gabor front end into an 865-line, 9,996-feature program. |
| [05 — Visual cortex analysis + scan confound](wiki/05-visual-cortex-analysis.md) | Area-wise feature shares and the story-listening scan-edge timing confound. |
| [06 — Auditory encoding features](wiki/06-auditory-language-features.md) | Modulation/scattering features that add unique ECoG variance beyond Whisper. |
| [07 — Discussion](wiki/07-discussion.md) | Main advance, limitations (shallow motifs, slow search), future work. |
| [08 — References: language neuroscience](wiki/08-references-language-neuro.md) | References [20]–[44]: language mapping, concept bottlenecks, LLM discovery, compiled transformers. |
| [09 — References: ML theory](wiki/09-references-ml-theory.md) | References [45]–[67]: hypernetworks, circuits, benchmarks, brain-encoding background. |
| [10 — References: vision](wiki/10-references-vision.md) | References [68]–[116]: vision/scene, datasets, audio, interpretability sources. |
| [11 — References: interpretability + task tables](wiki/11-references-interpretability.md) | References [117]–[133] plus appendix task definitions and audit table. |
| [12 — Robustness: rebuilds from descriptions](wiki/12-robustness-paraphrase.md) | 200-word-description rebuilds reproduce algorithmic models exactly, NLP closely. |
| [13 — Model cascade](wiki/13-model-cascade.md) | V1-like frontend into five mid-level modules; exact correlation-share attribution. |
| [14 — Datasets, baselines, text rebuild](wiki/14-datasets-laion-nsd.md) | Combined baseline, NSD gains, area readouts, 185-word rebuild test. |
| [15 — Baseline comparisons vs AlexNet](wiki/15-baseline-comparisons.md) | Checkpoint rebuilds keep 96% performance and agree with originals over baselines. |
| [16 — Ablation: scan-timing jump](wiki/16-ablation-performance.md) | Iteration-239 gain traced to edge-of-scan signal via TR-removal ablation. |
| [17 — Iteration progress + rebuilds](wiki/17-iteration-progress.md) | Models 76–242, 87%-average language rebuilds, redundant audio feature families. |
| [18 — Generalization + patient rebuilds](wiki/18-generalization-patients.md) | Cross-patient transfer, Whisper-complementary variance, 197-word rebuild. |
| [19 — Experiment cost](wiki/19-experiment-cost.md) | ~$17,500 total, dominated by exploratory and brain-encoding searches. |

## Original Source

- arXiv: [Interpretable weight-space programming builds transparent transformers and brain encoding models](https://arxiv.org/abs/2611.18114)
- Local copy: [source/source.md](source/source.md)
