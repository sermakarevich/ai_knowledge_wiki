---
type: index
title: SolaceLabs/solace-agent-mesh
description: Event-driven multi-agent AI framework hosting ADK agents over Solace messaging with A2A discovery.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T10:33:00Z
sources:
  - id: original
    resource: https://github.com/SolaceLabs/solace-agent-mesh
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, event-driven-architecture, a2a-protocol, ai-orchestration]
---

# SolaceLabs/solace-agent-mesh

Solace Agent Mesh is an open-source Universal A2A Agent Host that runs Google ADK agents over the Solace Event Mesh, with an Orchestrator delegating tasks to discoverable specialist agents. The Python tree analyzed here (v1.28.8) is deprecated and archived read-only, so use this folder as a design reference for event-driven agent topology, artifact handling, and evaluation patterns.

## How to work through this

Start with the summary (~2 min) for the architecture and verdict, then read the digest (~10 min) for verbatim key points per component, then go deep into the wiki pages in order for full file-level evidence.

## Read This Folder

- [Summary](summary.md) — technical analysis: architecture, pipeline, CLI, extensibility, and limitations.
- [Digest](digest.md) — key points per component, verbatim from the wiki pages.
- [Explainer](explainer.md) — plain-language guide to what it is, why it matters, and how it works.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, and applicability verdict.
- [Questions](questions.md) — 16 retrieval-practice questions covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview — event-driven multi-agent framework, Universal A2A Host, deprecated status |
| [02](wiki/02-src.md) | src — ADK host runtime, artifact backends, callbacks, embed resolution |
| [03](wiki/03-client.md) | client — sam-rest-client SDK/CLI and React WebUI chat app |
| [04](wiki/04-cli.md) | cli — sam Click app: init, run, add, plugin, eval, docs, tools, task |
| [05](wiki/05-config-portal.md) | config-portal — Flask + Remix scaffolding wizard and plugin catalog |
| [06](wiki/06-docs.md) | docs — Docusaurus site, components, tools, deployment, legacy marking |
| [07](wiki/07-examples.md) | examples — copy-paste YAML for agents, gateways, workflows, shared config |
| [08](wiki/08-evaluation.md) | evaluation — scripted suites, tool-match/ROUGE/LLM judges, HTML reports |
| [09](wiki/09-tests.md) | tests — eval configs, API harnesses, declarative/programmatic scenarios, stress |
| [10](wiki/10-templates.md) | templates — placeholder scaffolds for agents, gateways, proxies, plugins |
| [11](wiki/11-preset.md) | preset — ready-made orchestrator, gateway, specialist, env and logging defaults |
| [12](wiki/12-scripts.md) | scripts — declarative-test migration and a2a.json schema-sync utilities |
| [13](wiki/13-top-level-files.md) | top-level-files — ignores, versioning, release process, scanning, indexing rules |
| [14](wiki/14-github.md) | .github — CI, release-please, security gates, Docker/PyPI publishing |
| [15](wiki/15-hooks.md) | .hooks — conditional frontend-only pre-commit guard |
| [16](wiki/16-third-party-licenses.md) | third-party-licenses — LibreOffice attribution for Office-to-PDF conversion |

## Original Source

- Upstream repository: https://github.com/SolaceLabs/solace-agent-mesh
- Local copy: [source/source.md](source/source.md)
