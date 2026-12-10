---
type: index
title: activepieces/activepieces — Research Folder Index
description: Orientation and navigation for the Activepieces self-hostable automation platform research folder.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:34:45Z
sources:
  - id: original
    resource: https://github.com/activepieces/activepieces
  - id: local-copy
    resource: source/source.md
tags: [automation, ipaas, typescript, mcp, self-hosting]
---
# activepieces/activepieces

Activepieces is an open-source, self-hostable Zapier replacement built on a type-safe TypeScript pieces framework. This folder distills the repository (v0.92.0) into a summary, a verbatim digest, and 17 wiki pages covering packages, execution, deploy, and governance. Start with the summary, then use the digest and wiki pages for evidence-backed detail.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the technical overview: problem, architecture, pieces, execution, and trade-offs.
2. Read [digest](digest.md) (~10 min) for verbatim evidence per area, each line copied from its wiki page.
3. Dive into the wiki pages below for full per-area detail with key points and file:line citations.

## Read This Folder

- [Summary](summary.md) — technical analysis of the repo.
- [Digest](digest.md) — verbatim per-area evidence digest.
- [Explainer](explainer.md) — plain-language explainer.
- [Critical thinking](critical_thinking.md) — critical reading and limits.
- [Questions](questions.md) — retrieval practice (Q1–Q17 cover each wiki page, Q18 is evaluative).
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview.md) | Overview — open-source Zapier replacement, type-safe pieces framework, MCP toolkit, builder features |
| [02](wiki/02-packages.md) | Packages — monorepo CLI, core contracts, server backend, pieces framework, web builder |
| [03](wiki/03-brain.md) | Brain — knowledge Areas, Decisions, playbooks, agents and execution rules |
| [04](wiki/04-docs.md) | Docs — Mintlify site, product guides, piece authoring, install/operate, embedding/MCP |
| [05](wiki/05-deploy.md) | Deploy — Helm chart and Pulumi AWS provisioning with secrets wiring |
| [06](wiki/06-tools.md) | Tools — codemods, bundle/heap analyzers, publish pipeline, CI gates |
| [07](wiki/07-github.md) | .github — ownership, templates, actions, CI, delivery, E2E/security checks |
| [08](wiki/08-benchmark.md) | Benchmark — load-test rigs, setup, experiments on throughput and scaling |
| [09](wiki/09-smoke-test.md) | Smoke-test — bash HTTP sanity suite for health, webhooks, delay, isolation, memory, perf, S3 |
| [10](wiki/10-scripts.md) | Scripts — chat-log reconstructor and sandbox e2e Docker runner |
| [11](wiki/11-agents.md) | .agents — agent-operating layer, plans, designs, and 15+ skills |
| [12](wiki/12-claude.md) | .claude — subagents, guardrail rules, and tool/plugin settings |
| [13](wiki/13-devcontainer.md) | .devcontainer — reproducible Docker Compose dev environment and Codespaces bootstrap |
| [14](wiki/14-zap.md) | .zap — OWASP ZAP DAST plan against staging |
| [15](wiki/15-husky.md) | .husky — commit-msg, pre-commit, and pre-push git hooks |
| [16](wiki/16-verdaccio.md) | .verdaccio — local npm registry proxying npmjs |
| [17](wiki/17-top-level-files.md) | Top-level-files — ignores, env defaults, lint, entrypoints, aliases, Turbo tasks |

## Original Source

- Upstream: [activepieces/activepieces](https://github.com/activepieces/activepieces)
- Local copy: [source/source.md](source/source.md)
