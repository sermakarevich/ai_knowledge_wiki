---
type: folder-index
title: "The Router Within: Eliciting Native Skill Routing from a Frozen LLM"
description: "Index for the Gavel skill-routing paper: frozen-LLM glance plus verdict routing with epsilon-cover compression, SkillTraj mid-rollout results, and live gating."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T09:01:30Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2609.15982v2
  - id: local-copy
    resource: source/source.md
tags: [skill-routing, frozen-llm, gavel, context-engineering]
---

# The Router Within: Eliciting Native Skill Routing from a Frozen LLM

Gavel routes skills from the frozen agent LLM's own forward passes instead of crowding context or outsourcing judgment. A token-level glance ranks the full library and a verdict re-examines a shortlist, fused as a product of experts. This folder collects the summary, digest, twelve wiki pages, practice questions, and critical appraisal.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the twelve one-sentence page summaries plus key points and the five-move argument.
3. Work through the wiki pages in order via the table below, then test yourself with [questions](questions.md) and read [critical_thinking](critical_thinking.md) and [explainer](explainer.md).

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings.
- [digest](digest.md) — ten-minute guided tour linking all twelve wiki pages.
- [explainer](explainer.md) — plain-language explainer for this source.
- [critical_thinking](critical_thinking.md) — critical appraisal and open questions.
- [questions](questions.md) — retrieval-practice questions with answers (Q1–Q12 cover wiki 01–12).
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-router-within-overview.md) | Overview and Gavel framing: load-bearing skill choice, progressive disclosure vs retrieve-and-rerank, glance plus verdict |
| [02](wiki/02-gavel-glance-and-verdict.md) | Gavel definition: task-only context, no beside-model, install-time banks, glance head and verdict read-outs |
| [03](wiki/03-glance-scoring-compression.md) | Glance scoring, epsilon-cover compression with bounded distortion, verdict likelihood plus judgment, product-of-experts ruling |
| [04](wiki/04-projection-attention-notation.md) | Baselines, one-at-a-time ablations, SkillTraj mid-rollout routing, end-to-end deployment with gate |
| [05](wiki/05-routing-accuracy-results.md) | Routing accuracy: 90%+ live trigger rate, scaling with backbone, leads up to 21.9 points |
| [06](wiki/06-related-work-references.md) | Failed native read-outs, trained vs native initialization, layer 44 entropy-floor selection |
| [07](wiki/07-training-details-projections.md) | Training details: two 768x5120 projections, SkillRet training, Wq repair fine-tune after compression |
| [08](wiki/08-benchmarks-skillret-sra-bench.md) | SkillRet, SRA-Bench, Eval-Core: body-menu cost, verdict-signal ablations, embedder-swap comparison |
| [09](wiki/09-under-annotated-golds-examples.md) | Under-annotated golds: duplicate and distractor examples, adjudicated scoring, human validation |
| [10](wiki/10-skilltraj-construction-examples.md) | SkillTraj construction: held-out trajectories, machine-checked routing points, blind admission and leakage screens |
| [11](wiki/11-task-example-employee-onboarding.md) | Live gate firings: worked pdftk, SDK, PDF, and connector tasks with timing, abstention, and cost |
| [12](wiki/12-routing-behind-cloud-api.md) | Cloud-API deployment: provider-hosted projections, cached banks, prefill-side glance and verdict |

## Original Source

- arXiv: [The Router Within: Eliciting Native Skill Routing from a Frozen LLM](https://arxiv.org/abs/2609.15982v2)
- Local copy: [source](source/source.md)
