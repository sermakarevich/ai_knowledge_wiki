---
type: Index
title: 'MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution'
description: Index of the distilled folder for the MemRSI paper (arXiv 2611.36706), which trains a self-improving personal memory agent via a source-linked Memory Bank, State-Conditioned GRPO, and recursive policy-harness evolution.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:44:27Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2611.36706
  - id: local-copy
    resource: source/source.md
tags: [memory-agents, reinforcement-learning, multimodal-memory, self-improvement]
---

# MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution

This folder distills the MemRSI paper on self-improving memory agents for long-horizon multimodal personal assistance. A trainable memory manager writes a source-linked Memory Bank while a frozen reader answers from it, and recursive policy-harness evolution lets the manager revise its own training loop with validation-gated retention.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the problem, ideas, and headline findings.
2. Read the [beginner](beginner.md) (about 5 minutes) for a plain-language walkthrough of the memory loop and self-improvement.
3. Read the [intermediate](intermediate.md) (about 10 minutes) for the environment, training method, evidence, and how to apply it.
4. Read the [expert](expert.md) (about 10 minutes) for claims vs evidence, novelty, weaknesses, and verdict.
5. Open the wiki pages below for figure-level detail on any topic.

## Read This Folder

- [summary](summary.md): short overview of the paper
- [beginner](beginner.md): plain-language explanation
- [intermediate](intermediate.md): problem, mechanism, evidence, and application guidance
- [expert](expert.md): critical analysis of claims, novelty, weaknesses, and verdict
- [x_post](x_post.md): draft post for X about this source

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-memrsi-intro-framework.md) | Intro and framework overview: memory agent, Memory Environment, policy learning, recursive evolution |
| [02](wiki/02-scalability-across-model-sizes.md) | Scalability across 4B, 9B, and 27B managers, transfer and reader generality |
| [03](wiki/03-memory-environment-figure.md) | Memory Environment and manager: sessions, transactions, Memory Bank, frozen retrieval and answering |
| [04](wiki/04-sc-grpo-method.md) | SC-GRPO method: state-conditioned rollouts, reward, and recursive policy-harness evolution loop |
| [05](wiki/05-memory-quality-rq1.md) | Memory quality (RQ1): environment vs training gains, compactness, visual-evidence ablation |
| [06](wiki/06-generalization-rq2.md) | Generalization (RQ2): seven unseen settings, manager sizes, diverse readers |
| [07](wiki/07-limitations-future-work.md) | Limitations and future work: scope, narrow evolution search, residual errors |
| [08](wiki/08-references-related-work.md) | References and related work cited (pp. 16-17) |
| [09](wiki/09-appendix-implementation-details.md) | Appendix A implementation details: benchmarks, inference, policy learning, evolution protocol |
| [10](wiki/10-appendix-results-tables.md) | Appendix results tables: memory efficiency, generalization, recursive evolution gains |
| [11](wiki/11-appendix-revision-record.md) | Appendix revision record: harness revision classes and E4 vs E0 case studies |
| [12](wiki/12-case-study-session-questions.md) | Case study session questions, error analysis, and manager/revision/answer/judge prompts |

## Original Source

- Paper: [https://arxiv.org/pdf/2611.36706](https://arxiv.org/pdf/2611.36706)
- Local copy: [source/source.md](source/source.md)
