---
type: index
title: openai/openai-agents-js
description: Folder index for the openai-agents-js research — TypeScript multi-agent SDK with Runner turn loop, handoffs, guardrails, sessions, and realtime voice.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T11:20:40Z
sources:
  - id: original
    resource: https://github.com/openai/openai-agents-js
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, typescript-sdk, tool-use, guardrails, realtime-voice]
---

# openai/openai-agents-js

This folder distills `openai/openai-agents-js` (v0.19.0), a TypeScript-native, provider-agnostic multi-agent runtime with an OpenAI-default facade. Start here to orient, then go deeper via the summary, digest, and per-area wiki pages below.

The core idea is one `Runner.run()` turn loop — call model, then handoff, tool calls, or final output — wrapped with guardrails, human approval, sessions, sandbox execution, and tracing.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the technical overview: architecture, Runner loop, key files, and gotchas.
2. Read [digest](digest.md) (~10 min) for verbatim key points per area plus the system in five moves.
3. Go deeper via the [wiki pages](#wiki) below, then test yourself with [questions](questions.md) and read the [critical analysis](critical_thinking.md).

## Read This Folder

- [summary](summary.md) — technical analysis: architecture, Agent abstraction, Runner pipeline, files, dependencies, gotchas.
- [digest](digest.md) — verbatim key points per area plus the system in five moves.
- [explainer](explainer.md) — plain-language introduction for non-specialists.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses and blind spots.
- [questions](questions.md) — retrieval practice: one question per wiki page plus an adoption evaluation.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview.md) | Overview — SDK concepts, runtimes, install, and repo layout |
| [02](wiki/02-packages.md) | Packages — five npm packages, facade wiring, subpaths, test doubles |
| [03](wiki/03-docs.md) | Docs — Starlight site, TypeDoc API reference, guides, translations |
| [04](wiki/04-examples.md) | Examples — runnable demos for patterns, tools, MCP, sandbox, realtime |
| [05](wiki/05-integration-tests.md) | integration-tests — Verdaccio registry validation across runtimes and profiles |
| [06](wiki/06-helpers.md) | helpers — stdio guards, tracing bootstrap, Vitest/CI tooling |
| [07](wiki/07-scripts.md) | Scripts — changesets, API contract, example and integration runners |
| [08](wiki/08-github-workflows.md) | .github — ownership, issue/PR templates, Dependabot, CI/CD workflows |
| [09](wiki/09-agents-config.md) | .agents — implementation contracts and contributor automation skills |
| [10](wiki/10-top-level-files.md) | Top-Level Files — checkout, format, workspace, build, test, security |
| [11](wiki/11-changeset.md) | .changeset — release workflow state, config, pending bumps |
| [12](wiki/12-patches.md) | Patches — vendored Prisma better-sqlite3 transaction fix |
| [13](wiki/13-husky.md) | .husky — pre-commit Prettier/ESLint/changeset/secrets hook |

## Original Source

- Upstream repository: https://github.com/openai/openai-agents-js
- Local copy: [source/source.md](source/source.md)
