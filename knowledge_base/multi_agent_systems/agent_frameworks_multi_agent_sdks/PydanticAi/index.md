---
type: index
title: "pydantic/pydantic-ai — folder index"
description: "Orientation index for the pydantic/pydantic-ai research folder: summary, digest, wiki pages, and source."
generated:
  by: claude/opencode
  at: 2026-10-10T05:32:56Z
sources:
  - id: original
    resource: https://github.com/pydantic/pydantic-ai
  - id: local-copy
    resource: source/source.md
tags: [ai-agents, pydantic, llm-framework, evals]
---
# pydantic/pydantic-ai

Pydantic AI is the typed Python SDK for building LLM agents — one provider-agnostic agent loop with structured output, tools, voice, images, and durable execution. This folder distills the repository into a summary, a verbatim digest, and seventeen wiki pages covering the core packages, docs, examples, tests, and repo automation.

## How to work through this

Start with the [summary](summary.md) (~2 min) for the architecture and key files, then read the [digest](digest.md) (~10 min) for verbatim evidence grouped by component, then go deep in the wiki pages below. Use [questions](questions.md) for retrieval practice, [critical_thinking](critical_thinking.md) to stress-test the claims, and [x_post](x_post.md) as the draft X post.

## Read This Folder

- [summary](summary.md) — technical analysis: architecture, agent loop, providers, files, gotchas (~2 min).
- [digest](digest.md) — section-by-section evidence digest with verbatim bullets (~10 min).
- [explainer](explainer.md) — plain-language explainer of what the repo does and why it matters.
- [critical_thinking](critical_thinking.md) — challenges, limits, and counterarguments.
- [questions](questions.md) — seventeen retrieval questions, one per wiki page.
- [x_post](x_post.md) — draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview.md) | Typed Python AI SDK: extensible agent loop plus images, embeddings, voice, durable execution behind any interface |
| [02](wiki/02-pydantic-ai-slim.md) | Core `pydantic-ai-slim` package: Agent execution, tools/toolsets, capabilities, model/provider/profile layers |
| [03](wiki/03-pydantic-graph.md) | Standalone type-hint-driven graph/FSM library with builder-produced `Graph`/`GraphRun` |
| [04](wiki/04-pydantic-evals.md) | Stochastic-function evaluation via `Case`/`Dataset` offline runs plus `@evaluate` online path |
| [05](wiki/05-docs.md) | Published docs corpus: task guides, per-provider setup pages, MkDocs API stubs |
| [06](wiki/06-examples.md) | Runnable example catalogue: chat, multi-agent, RAG/SQL, realtime voice+camera, evals, Slack template |
| [07](wiki/07-tests.md) | VCR-first verification suite: recorded cassettes, scrubbing, cache-prefix and cost guards |
| [08](wiki/08-src.md) | Shippable `pydantic_ai_harness` capability library and `pydantic_clai2` terminal client |
| [09](wiki/09-agent-docs.md) | Agent-facing coding guidelines: API design, style, concurrency, docs, slim ownership |
| [10](wiki/10-top-level-files.md) | Top-level governance: git attributes/ignore, pre-commit hooks, contributor doctrine, citation metadata |
| [11](wiki/11-github.md) | Repo automation: issue templates, CI, agentic `gh-aw` workflows, triage and guardrail scripts |
| [12](wiki/12-scripts.md) | Dev/CI utilities: cassette checks, review context, narrowed typecheck, budget audits, test-file uploads |
| [13](wiki/13-agents.md) | Agent skills: adding models, provider API features, partial PRs, docs parity, pushing commits |
| [14](wiki/14-claude.md) | Claude Code permissions plus review/testing skills and cassette-inspection helper |
| [15](wiki/15-clai.md) | `clai` CLI wrapper: interactive chat, one-shot prompt, and web-chat modes |
| [16](wiki/16-macroscope.md) | Macroscope review discipline: introduced-lines scoping, verified-fact rule, ignore policy |
| [17](wiki/17-gemini.md) | Gemini code review disabled via a single YAML setting |

## Original Source

- Upstream repository: <https://github.com/pydantic/pydantic-ai>
- Local copy: [source/source.md](source/source.md)
