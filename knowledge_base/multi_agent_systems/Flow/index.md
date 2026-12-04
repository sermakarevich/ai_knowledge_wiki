---
type: folder-index
title: lmnr-ai/flow — Research Folder Index
description: Orientation map for the lmnr-ai/flow research folder: summary, digest, wiki pages, and analysis notes.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T11:06:07Z
sources:
  - id: original
    resource: https://github.com/lmnr-ai/flow
  - id: local-copy
    resource: source/source.md
tags: [browser-agent, web-automation, playwright, structured-output]
---
# lmnr-ai/flow

Index is a vision-grounded open-source browser agent that turns arbitrary websites into promptable APIs via a one-action-per-step LLM loop over Playwright. This folder holds a layered write-up of the repo: a quick summary, a verbatim digest, six per-component wiki pages, and analysis notes. Start here to find the fastest path to what you need.

## How to work through this

1. Read [summary.md](summary.md) first (~2 min) for the technical overview: problem, architecture, run pipeline, and limitations.
2. Then read [digest.md](digest.md) (~10 min) for the verbatim per-component key points plus the five-move system view.
3. Then go deep into the [wiki pages](wiki/01-overview.md): [01](wiki/01-overview.md), [02](wiki/02-github.md), [03](wiki/03-evals.md), [04](wiki/04-index.md), [05](wiki/05-tests.md), [06](wiki/06-top-level-files.md) — or use the table below to jump to one component.
4. Use [explainer.md](explainer.md) for the plain-language version, [critical_thinking.md](critical_thinking.md) for claims-vs-evidence scrutiny, and [questions.md](questions.md) for retrieval practice.

## Read This Folder

- [summary.md](summary.md) — technical analysis of the repo (overview, architecture, pipeline, files, limits).
- [digest.md](digest.md) — verbatim digest of all six wiki pages plus the system in five moves.
- [explainer.md](explainer.md) — plain-language explainer (what it is, why it matters, how the loop works).
- [critical_thinking.md](critical_thinking.md) — critical analysis: claims vs. evidence, gaps, and risks.
- [questions.md](questions.md) — ten retrieval-practice Q&A covering every wiki page.
- [x_post.md](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01 — Overview](wiki/01-overview.md) | What Index is, supported vision models, install/run/tracing entries, repo macro-components |
| [02 — .github](wiki/02-github.md) | Tag-gated `Publish Python Package` PyPI workflow, version-match gate, trusted publishing |
| [03 — evals](wiki/03-evals.md) | Laminar JSON-repair and country-extraction harnesses, executors, exact-match evaluators |
| [04 — Index](wiki/04-index.md) | Core `index/` package: Agent loop, MessageManager, Browser, Controller, providers, CLI session |
| [05 — tests](wiki/05-tests.md) | `MockLLMProvider` pytest cases for `validate_json` parsing, cleaning, repair, and failures |
| [06 — Top-Level Files](wiki/06-top-level-files.md) | Root `.gitignore` coverage: build outputs, venvs, secrets, test and tool caches |

## Original Source

- Upstream repository: [lmnr-ai/flow on GitHub](https://github.com/lmnr-ai/flow)
- Local copy: [source/source.md](source/source.md)
