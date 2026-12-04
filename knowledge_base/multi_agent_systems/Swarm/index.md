---
type: index
title: "openai/swarm — research index"
description: "Orientation map for the openai/swarm research folder: summary, digest, wiki pages, and source."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:42:54Z
sources:
  - id: original
    resource: https://github.com/openai/swarm
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, orchestration, tool-calling, handoffs]
---

# openai/swarm

Swarm is OpenAI's experimental, educational multi-agent orchestration layer over the stateless Chat Completions API. It coordinates lightweight `Agent`s and handoffs through a small client-run loop, and is superseded by the OpenAI Agents SDK for production use. This folder holds a summary, a verbatim digest, six wiki pages, and practice questions for working through it.

## How to work through this

Start with [summary](summary.md) (~2 min) for the architectural overview, then read [digest](digest.md) (~10 min) for verbatim key points per component, then go deep into the [wiki pages](wiki/01-overview.md) one by one with [questions](questions.md) for retrieval practice.

## Read This Folder

- [summary](summary.md) — technical overview of the whole repository.
- [digest](digest.md) — verbatim key points per wiki page plus the system in five moves.
- [explainer](explainer.md) — longer narrative explanation.
- [critical_thinking](critical_thinking.md) — analysis, limits, and trade-offs.
- [questions](questions.md) — retrieval-practice questions covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview.md) | Experimental orchestration layer: Agents plus handoffs over stateless Chat Completions, `client.run()` loop, no saved state. |
| [02](wiki/02-swarm.md) | `swarm/` client loop: Chat Completions calls, tool dispatch, handoff normalization, streaming, and demo REPL. |
| [03](wiki/03-examples.md) | `examples/` demos: basic, airline, triage, weather, personal_shopper, and support_bot wiring with evals. |
| [04](wiki/04-tests.md) | `tests/` mock client and pytest suites for round-trips, tools, handoffs, and schema generation. |
| [05](wiki/05-logs.md) | `logs/` single-line JSON session traces pairing user prompts with assistant responses. |
| [06](wiki/06-top-level-files.md) | Top-level hygiene files: git exclusions, autopep8 hook, and security pointer. |

## Original Source

- Upstream repository: [openai/swarm](https://github.com/openai/swarm)
- Local copy: [source](source/source.md)
