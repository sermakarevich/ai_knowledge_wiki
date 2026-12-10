---
type: folder-index
title: "TimeTravelContainer: A Live Forking Sandbox for Stateful Agent Exploration"
description: "Folder index for the TimeTravelContainer paper: live in-memory forking of stateful tool sessions via a userspace kernel, with copy-on-write sharing, pause/dehydrate lifecycle, and 84x cloning speedups on agentic EDA flows."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:40:23Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.32255
  - id: local-copy
    resource: source/source.md
tags: [agent-sandbox, live-forking, copy-on-write, eda-agents, stateful-exploration]
---

# TimeTravelContainer: A Live Forking Sandbox for Stateful Agent Exploration

TimeTravelContainer (TTC) clones a running tool session — live process memory included — in about one to three seconds, so agents can try alternatives in parallel instead of saving to disk and restarting. It builds on the gVisor userspace kernel and shares unchanged memory pages and files copy-on-write across branches. On chip-design agent flows it cuts cloning from minutes to seconds and turns multi-day repair campaigns into sub-hour runs.

## How to work through this

- Start with [summary](summary.md) (~2 min): the TL;DR, problem, ideas, and headline numbers.
- Then read [digest](digest.md) (~10 min): the full argument in seven moves, one section per wiki page.
- Then go deep page by page through the [wiki pages](#wiki-table) for mechanisms, tables, and evaluation details.

## Read This Folder

- [Summary](summary.md) — TL;DR, motivation, ideas, findings.
- [Digest](digest.md) — section-by-section argument map with links into the wiki.
- [Explainer](explainer.md) — plain-language walkthrough of the design.
- [Critical thinking](critical_thinking.md) — strengths, limits, and open questions.
- [Questions](questions.md) — retrieval practice, one or more per wiki page.

## Wiki table

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview-live-forking-sandbox.md) | Paper title, authors, and abstract start (truncated chunk) |
| [02](wiki/02-problem-cloning-stateful-sessions.md) | Stateful-exploration problem and why current cloning paths fail |
| [03](wiki/03-design-comparison-of-agent-sandboxes.md) | TABLE I sandbox comparison plus fork/CRIU limits and Sentry foundation |
| [04](wiki/04-implementation-cow-memory-filesystem-network.md) | CoW memory/filesystem, pause vs dehydrate, portability, cross-node fork |
| [05](wiki/05-evaluation-benchmark-designs-mage.md) | TABLE II benchmarks, MAGE/Innovus latency and memory results |
| [06](wiki/06-results-evodrc-klayout-end-to-end.md) | EvoDRC/KLayout end-to-end results (TABLE V) |
| [07](wiki/07-related-work-references.md) | Related work and reference list (refs [2]–[32]) |

## Original Source

- arXiv: [TimeTravelContainer: A Live Forking Sandbox for Stateful Agent Exploration](https://arxiv.org/abs/2611.32255)
- Local copy: [source/source.md](source/source.md)
