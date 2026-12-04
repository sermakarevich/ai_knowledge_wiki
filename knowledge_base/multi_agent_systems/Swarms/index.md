---
type: Repository Index
title: "kyegomez/swarms"
description: "Enterprise-grade multi-agent orchestration framework: Agent primitive plus prebuilt Swarm topologies with bidirectional MCP, LiteLLM routing, and offline-first tests."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T09:35:59Z
sources:
  - id: original
    resource: https://github.com/kyegomez/swarms
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, orchestration, llm-agents, mcp]
---

# kyegomez/swarms

Swarms is an enterprise-grade multi-agent orchestration framework built around a single `Agent` primitive composed into prebuilt Swarm topologies. A string-dispatched `SwarmRouter` selects patterns like sequential chains, concurrent fan-out, custom rearrange flows, and graph or council variants. This folder distills the repo into a summary, digest, wiki pages, and critical analysis.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the main ideas.
2. Read the [digest](digest.md) (about 10 minutes) for the key points of each wiki page.
3. Open the wiki pages below for the details, then use questions to test yourself.

## Read This Folder

- [Summary](summary.md): technical overview of the Agent loop, topologies, MCP, and gotchas.
- [Digest](digest.md): one-sentence takeaway and key points for every wiki page.
- [Explainer](explainer.md): plain-language walkthrough for non-experts.
- [Critical thinking](critical_thinking.md): strengths, weaknesses, and applicability caveats.
- [Questions](questions.md): retrieval-practice questions with answers.
- [X post](x_post.md): the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Enterprise positioning, Agent and Swarm primitives, MCP both ways, prebuilt architectures, top-level layout |
| [02](wiki/02-github.md) | Governance and automation: CODEOWNERS, issue/PR templates, test-env action, dependabot, labeler, CI/release workflows |
| [03](wiki/03-examples.md) | 866 runnable demos: single-agent, multi-agent patterns, tools, MCP, models, CLI, per-release changelog reproductions |
| [04](wiki/04-scripts.md) | Build and maintenance: publish flow, Docker builds and Compose, Poetry setup, docs and commit utils, test helpers |
| [05](wiki/05-swarms.md) | Runtime core: Agent loop, Sequential and Concurrent workflows, SwarmRouter factory, BaseTool and MCP plumbing, prompts, schemas, utils, telemetry, CLI |
| [06](wiki/06-tests.md) | Offline-first pytest harness: mocked LLM seams, autonomous-loop regressions, orchestration plumbing, packaging and CLI pins |
| [07](wiki/07-top-level-files.md) | Repo root: env template, dependency pins, example entry, contributor guides, Chinese README mirror, ignore, citation and security |

## Original Source

- [kyegomez/swarms on GitHub](https://github.com/kyegomez/swarms)
- [Local copy](source/source.md)
