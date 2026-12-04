---
type: index
title: 'When Does a Skill Add Value? Task-Conditional Gain Prediction for Selective Skill Use'
description: Folder index for the SKILL DELTA paper predicting task-conditional skill gain from paired with/without-skill history for selective pre-execution skill use.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-10-19T09:08:30Z'
sources:
  - id: original
    resource: https://arxiv.org/abs/2609.32274v1
  - id: local-copy
    resource: source/source.md
tags:
  - agent-skills
  - selective-skill-use
  - gain-prediction
  - evaluation
---
# When Does a Skill Add Value? Task-Conditional Gain Prediction for Selective Skill Use

This folder curates the SKILL DELTA paper on predicting whether a skill will raise a fixed agent's success chance before execution. It reframes skill value as task-conditional gain estimated from paired with/without-skill history and transferred via nearby task embeddings. Use the summary for the headline claim, the digest for verbatim key points, and the wiki pages for the estimator, theory, benchmarks, and uncertainty analysis.

## How to work through this

- Start with [summary](summary.md) (~2 min) for the TL;DR, problem, method, and findings.
- Then read [digest](digest.md) (~10 min) for verbatim key points plus the five-move argument.
- Then go deep in order with the wiki table below, using [questions](questions.md) for retrieval practice.

## Read This Folder

- [Summary](summary.md) — human TL;DR, method, findings, and future directions.
- [Digest](digest.md) — verbatim per-page key points and five-move argument.
- [Explainer](explainer.md) — plain-language guide to gain prediction and selective skill use.
- [Critical thinking](critical_thinking.md) — claims vs evidence, novelty, weaknesses, applicability.
- [Questions](questions.md) — Q1–Q15 retrieval practice covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-when-does-a-skill-add-value.md) | SKILL DELTA overview, task-conditional gain framing, headline 12/15 ranking and +4.3% decision results |
| [02](wiki/02-execution-conditions.md) | Gain definition, paired estimator, SKILL DELTA kNN rule, Theorem 1 error bound and decision regret |
| [03](wiki/03-sra-bench-evaluation-domains.md) | Five-benchmark inventory, three fixed agent stacks, RQ1 ranking and RQ2 decision protocol and results |
| [04](wiki/04-model-results.md) | Support, neighborhood, and repetition scaling, representation limits, deployment costs, conclusion |
| [05](wiki/05-ai-use-statement.md) | AI-use, ethics, and reproducibility declarations plus references and appendix start |
| [06](wiki/06-proof-joint-support-outcome-distribution.md) | Indistinguishability counterexample, gain-prediction bound, regret, abstention, and fresh-task generalization |
| [07](wiki/07-balancing-analysis.md) | Coverage-noise rate balance, frozen and leave-one-task-out unbiased evaluation, k=6 protocol details |
| [08](wiki/08-task-bootstrap-intervals.md) | Table 5 task-bootstrap intervals, within/between-group decomposition, Ridge policy controls |
| [09](wiki/09-task-skill-structure.md) | Task-skill inventories, sparse BigCodeBench groups, prospective shift stress tests |

## Original Source

- arXiv: [When Does a Skill Add Value? Task-Conditional Gain Prediction for Selective Skill Use](https://arxiv.org/abs/2609.32274v1)
- Local copy: [source/source.md](source/source.md)
