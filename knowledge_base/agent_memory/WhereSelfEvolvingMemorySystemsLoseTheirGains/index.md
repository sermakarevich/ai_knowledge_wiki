---
type: folder-index
title: Where Self-Evolving Memory Systems Lose Their Gains
description: Index for the distillation of arXiv 2611.39847 on why self-evolving memory loops plateau.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:41:19Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.39847
  - id: local-copy
    resource: source/source.md
tags: [llm-memory, self-evolution, evaluation-noise, prompt-optimization]
---

# Where Self-Evolving Memory Systems Lose Their Gains: Failure Modes of the Evolution Loop

This folder distills the paper on why memory systems that rewrite their own rules climb fast and then stall. Use the layered notes below to go from a two-minute gist to the full expert analysis, then dive into the per-section wiki pages for evidence and numbers.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the core claim and numbers.
2. Read [beginner](beginner.md) (~5 min) for a plain-language walkthrough of the loop.
3. Read [intermediate](intermediate.md) (~10 min) for methods, mechanisms, and key figures.
4. Read [expert](expert.md) (~10 min) for claims-vs-evidence judgment and weaknesses.
5. Then browse the wiki pages in order for section-by-section detail.

## Read This Folder

- [summary](summary.md) — one-page TL;DR, findings, and recommendations.
- [beginner](beginner.md) — plain-language explainer of the loop and its three failure modes.
- [intermediate](intermediate.md) — methods, results with numbers, and how to apply them.
- [expert](expert.md) — critical appraisal: what is new, what is weak, verdict.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-title-abstract-early-gains-plateau.md) | Title, abstract, and early gains that plateau |
| [02](wiki/02-introduction-loop-assumptions.md) | Introduction: LLM memory systems and the three assumptions of the evolution loop |
| [03](wiki/03-measuring-loop-stages-and-repairs.md) | Measuring the loop: stages, bottleneck, and repairs |
| [04](wiki/04-revision-breaks-untargeted-questions.md) | Revisions break questions they do not target (Failure Mode II) |
| [05](wiki/05-retention-repairs-do-not-accumulate.md) | Retention: repairs do not accumulate across rounds |
| [06](wiki/06-interventions-and-heldout-gains.md) | Interventions and held-out gains |
| [07](wiki/07-references.md) | References (K–Z) and appendix contents |
| [08](wiki/08-appendix-full-tables-by-method.md) | Full tables by method, notation and setup (F, A–B) |
| [09](wiki/09-appendix-system-departures-configs.md) | Departures from released systems and configs (EvolveMem, MemPro, GEPA) |
| [10](wiki/10-appendix-repetition-protocol.md) | Repetition protocol: what is repeated at each level |
| [11](wiki/11-appendix-probe-agreement.md) | Agreement of the probe (Table 13) |
| [12](wiki/12-appendix-gold-evidence-probe.md) | Dataset-level gold-evidence probe and stage annotators |
| [13](wiki/13-appendix-evidence-ledger-template.md) | Per-version evidence ledger template (harness-measured) |
| [14](wiki/14-appendix-stable-transitions.md) | Parent-to-version change in stable transitions only |
| [15](wiki/15-appendix-locomo-setup.md) | ARC loop on Omni-SimpleMem: setup, published vs weak starts, and model substitutions |
| [16](wiki/16-appendix-gpt4o-diagnoser.md) | GPT-4o diagnoser agreement comparison |
| [17](wiki/17-appendix-stage-judgment-rubric.md) | ARC diagnosis funnels, gold-evidence probe and judge sensitivity |
| [18](wiki/18-appendix-mempro-dev-resolution.md) | Table 23: development-set resolution for MemPro |
| [19](wiki/19-appendix-counts-tables-27-29.md) | Appendix Tables 27–29: counts report (early vs late repairs and regressions) |
| [20](wiki/20-appendix-single-pass-flips.md) | Appendix Table 30: single-pass flips per LoCoMo revision |
| [21](wiki/21-appendix-targeting-labeled-runs.md) | Targeting of every labeled run (Table 34) plus repair, budget, case studies, and limitations |

## Original Source

- arXiv: [Where Self-Evolving Memory Systems Lose Their Gains: Failure Modes of the Evolution Loop](https://arxiv.org/abs/2611.39847)
- Local copy: [source/source.md](source/source.md)
