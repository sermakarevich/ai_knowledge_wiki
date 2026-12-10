---
type: index
title: "The Spec as Source of Truth: Why Codebases Should Be Rebuildable from Documentation | Augment Code"
description: "Folder index for the Augment Code guide on treating specs as the primary artifact and code as regenerable output, with the rebuild test as the completeness benchmark."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-09T12:56:07Z
sources:
  - id: original
    resource: https://www.augmentcode.com/guides/spec-as-source-of-truth-rebuildable-codebase
  - id: local-copy
    resource: source/source.md
tags: [spec-driven-development, ai-coding-agents, api-contracts, rebuild-test]
---

# The Spec as Source of Truth: Why Codebases Should Be Rebuildable from Documentation | Augment Code

This folder distills the Augment Code guide on making codebases rebuildable from their specifications. The core claim: maintain the spec as the primary artifact, treat code as regenerable output, and use the rebuild test to find every implicit decision that was never written down.

## How to work through this

- Start with [summary](summary.md) (~2 min) for the TL;DR, problem, main ideas, and adoption path.
- Then read [beginner](beginner.md) (~5 min) for plain-words definitions of spec, codebase, agent, rebuild test, and contracts.
- Then read [intermediate](intermediate.md) (~10 min) for the failure modes, rebuild-test diagnostics, and how to apply the three rigor levels.
- Then read [expert](expert.md) (~10 min) for claims-vs-evidence scrutiny, blind spots, and applicability limits.
- Then go through the wiki pages in order for the deep dives (TL;DR expansion, then Level 3 spec-as-source).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, and adoption suggestions.
- [Beginner](beginner.md) — plain-words explanation of the spec-as-source idea, the rebuild test steps, and a jargon decoder.
- [Intermediate](intermediate.md) — problem diagnosis, rebuild-test fix order, generation-grade specs, and the incremental rollout sequence.
- [Expert](expert.md) — critical analysis of claims vs. evidence, weaknesses, applicability, and a trial verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-tl-dr.md) | TL;DR thesis, rebuild-test benchmark and outcome table, how stateless agents consume context files, decisions vs. requirements, session-fidelity failure, and rigor Levels 1–2 |
| [02](wiki/02-level-3-spec-as-source.md) | Level 3 spec-as-source, three-level comparison table, adoption sequence, generation-grade vs. documentation-grade specs, OpenAPI generation-grade extensions, and the Constitution Pattern |

## Original Source

- Original article: [The Spec as Source of Truth: Why Codebases Should Be Rebuildable from Documentation | Augment Code](https://www.augmentcode.com/guides/spec-as-source-of-truth-rebuildable-codebase)
- Local copy: [source/source.md](source/source.md)
