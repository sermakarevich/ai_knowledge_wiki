---
type: index
title: Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows
description: Folder index for the AgentFail failure-lifecycle study of platform-orchestrated agentic workflows on Dify and Coze.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T04:56:34Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2509.23735
  - id: local-copy
    resource: source/source.md
tags: [agentic-workflows, failure-analysis, low-code-platforms, LLM-reliability]
---

# Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows

This folder distills the AgentFail study of 307 failures from ten Dify and Coze workflows. Its core claim is that failures start in one node but surface in another 32% of the time, so repair only becomes safe once location and root cause are known together. Use the paths below to move from the two-minute summary to the full wiki evidence.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, main ideas, and key findings.
2. Then read [digest](digest.md) (~10 min) for the verbatim per-chunk argument in five moves.
3. Then go deep in the wiki pages in order, use [explainer](explainer.md) for plain-language intuition, [critical_thinking](critical_thinking.md) for claims-vs-evidence scrutiny, and [questions](questions.md) for retrieval practice.

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, ideas, findings, and future directions.
- [digest](digest.md) — ten-chunk verbatim digest plus the argument in five moves.
- [explainer](explainer.md) — plain-language walkthrough with travel example and jargon decoder.
- [critical_thinking](critical_thinking.md) — critical analysis: claims vs. evidence, novelty, blind spots, applicability, verdict.
- [questions](questions.md) — fourteen retrieval questions covering every wiki page, with answers.
- [x_post](x_post.md) — the draft post for X about this source, with long version and reply.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-lifecycle-overview.md) | Lifecycle framing and AgentFail dataset of 307 failures |
| [02](wiki/02-error-exposure-stage.md) | Iceland-in-July travel example, Stage 1 error exposure |
| [03](wiki/03-platform-tools-background.md) | Platform fragility, repair difficulty, and prior-work gap |
| [04](wiki/04-qualitative-analysis-method.md) | Node types, failure definitions, decisive-action root rule, AgentFail scale |
| [05](wiki/05-system-selection-failure-taxonomy.md) | System selection, annotation method, origin and propagation statistics |
| [06](wiki/06-fine-grained-analysis-steps.md) | Two-step attribution pipeline and repair-oriented root-cause taxonomy |
| [07](wiki/07-evaluation-results.md) | Best-condition 45.6% diagnosis and repair-strategy examples |
| [08](wiki/08-workflow-repair.md) | Four-expert repair results, repairability by cause and node type |
| [09](wiki/09-validation-mitigation.md) | Local validation, progressive design, guidelines, and conclusions |
| [10](wiki/10-references.md) | Full bibliography [1]–[35] including [21] Ninja-X-DeepResearch |

## Original Source

- arXiv: [Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows](https://arxiv.org/abs/2509.23735)
- Local copy: [source/source.md](source/source.md)
