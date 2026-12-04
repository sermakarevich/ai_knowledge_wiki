---
type: folder-index
title: "agentjido/jido — research folder index"
description: "Index to the distilled research on agentjido/jido: summary, digest, wiki pages, and analysis files."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:58:57Z
sources:
  - id: original
    resource: https://github.com/agentjido/jido
  - id: local-copy
    resource: source/source.md
tags: [elixir, multi-agent-systems, otp, agent-runtime, directives]
---

# agentjido/jido

Jido is an Elixir agent framework where immutable agents decide via `cmd/2` and a GenServer runtime executes typed directives. This folder holds a distilled technical summary, a verbatim digest of nine wiki pages, and plain-language plus critical analysis. Start with the summary, then use the digest and wiki pages for evidence-backed detail.

## How to work through this

1. Read [summary](summary.md) first (~2 min) for the full technical picture: architecture, runtime pipeline, files, and trade-offs.
2. Then read [digest](digest.md) (~10 min) for the per-component breakdown with one-sentence takeaways and sourced key points.
3. Then go deep into the [wiki pages](wiki/01-overview.md) listed below for full per-area evidence, plus the explainer and critical analysis.

## Read This Folder

- [summary](summary.md) — full technical analysis (v2.3.3): architecture, agent model, signal-to-directive pipeline, files, deps, usage, extensibility, limitations.
- [digest](digest.md) — nine-section condensed digest with one-sentence takeaways and sourced bullets per wiki page.
- [explainer](explainer.md) — plain-language walkthrough: what Jido is, why it matters, how it works, where to use it.
- [critical_thinking](critical_thinking.md) — claims-vs-evidence check, new-vs-repackaged judgment, weaknesses, applicability, verdict.
- [questions](questions.md) — 13 retrieval-practice questions with answers covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source (short post plus long version).

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview.md) | Overview — autonomous agent framework, Agent/Action/Signal/Directive pattern, purity boundary, GenServer formalization |
| [02](wiki/02-agents.md) | .agents — hex-release and pr-review skills, release pre-flights and paths, PR review workflow |
| [03](wiki/03-github.md) | .github — PR template, Dependabot, CI/release/review workflows and release inputs |
| [04](wiki/04-spec.md) | .spec — Spec Led Development workspace, subject specs, verification styles, mix spec loop, ADRs |
| [05](wiki/05-config.md) | Config — default instance, time-zone DB, Logger metadata, dev-only git tooling, test logging |
| [06](wiki/06-guides.md) | Guides — agents, actions, signals, directives vs StateOps, routing, AgentServer lifecycle, persistence, observability |
| [07](wiki/07-lib.md) | Lib — Agent cmd/2, directives, AgentServer, StateOp/StateBudget, plugins, Await/InstanceManager/Pods, errors, storage, observability |
| [08](wiki/08-test.md) | Test — testing contract, JidoTest.Case and Eventually helpers, fixtures, exclusion tags, coverage |
| [09](wiki/09-top-level-files.md) | Top-Level Files — mix.exs build, Doctor gates, AGENTS.md and usage-rules.md contracts |

## Original Source

- Upstream repository: [agentjido/jido](https://github.com/agentjido/jido)
- Local copy: [source/source.md](source/source.md)
