---
type: index
title: trpc-group/trpc-agent-go
description: Go-native framework for production agent systems with LLM agents, graph workflows, tools, state, skills, evolution, evals, and observability
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T09:22:09Z
sources:
  - id: original
    resource: https://github.com/trpc-group/trpc-agent-go
  - id: local-copy
    resource: source/source.md
tags: [go-agents, graph-workflows, tool-calling, rag-memory, skill-evolution]
---

# trpc-group/trpc-agent-go

tRPC-Agent-Go is a Go-native framework for shipping production agent systems as observable, deployable Go services. It covers LLM agents, type-safe graph workflows, tool calling, session/memory/artifact/knowledge state, reusable `SKILL.md` skills with Hermes-style self-evolution, eval sets with metrics, and OpenTelemetry observability. Start with the summary for the shape of the system, then the digest for verbatim detail, then the wiki pages for per-area depth.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the architecture, runner turn, contracts, and gotchas.
2. Read [digest](digest.md) (~10 min) for verbatim key points per area plus the five-move synthesis.
3. Dive into the [wiki pages](#wiki) below for one area at a time, then test yourself with [questions](questions.md).

## Read This Folder

- [summary](summary.md) — technical analysis: overview, architecture, agent, runner turn, key files, usage, extensibility, gotchas.
- [digest](digest.md) — verbatim key points per wiki page plus the system in five moves.
- [explainer](explainer.md) — guided explanation of the source.
- [critical_thinking](critical_thinking.md) — critical reading: strengths, gaps, and open questions.
- [questions](questions.md) — retrieval practice: one question per wiki page plus an applied evaluation.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01 Overview](wiki/01-overview.md) | tRPC-Agent-Go is a Go framework for building production agent systems with LLM agents, graph workflows, tools, state, knowledge, self-evolution, evaluation, and observability in one Go-native stack. |
| [02 .github and .resource](wiki/02-github-and-resource.md) | `.github/` defines the repo's issue/PR templates, CI workflows, and check/benchmark scripts while `.resource/` is a `DO NOT USE` placeholder module that excludes binary assets from Go module hashing. |
| [03 Agent and Artifact](wiki/03-agent-and-artifact.md) | `agent/` defines the `Agent` runtime contract plus LLM, sequential, parallel, loop, graph, remote-service and CLI agents, and `artifact/` defines versioned binary-data storage behind a session-scoped `Service` interface. |
| [04 Codeexecutor and Docs](wiki/04-codeexecutor-and-docs.md) | `codeexecutor/` defines the `CodeExecutor` front-door API plus workspace, CodeAct, and local/container/E2E-Jupyter/sandbox backends for running model-generated code, and `docs/` holds the MkDocs user guides (English + Chinese) documenting it. |
| [05 Evaluation and Event](wiki/05-evaluation-and-event.md) | `evaluation/` runs agents against stored eval sets, scores the runs with deterministic and LLM-judge metrics, and persists results, while `event/` defines the streaming event envelope that carries every agent response through the run. |
| [06 Evolution and Examples](wiki/06-evolution-and-examples.md) | `evolution/` is an async self-learning pipeline that reviews completed sessions, gates candidate skill revisions through spec/safety/effectiveness/human checks, and publishes approved skills, while `examples/` holds runnable demos for nearly every framework capability. |
| [07 Graph and Internal](wiki/07-graph-and-internal.md) | The `graph/` package implements Pregel-style stateful workflow execution (nodes, edges, checkpoints, interrupts, resume) and `internal/` holds the shared private machinery (LLM flow processors, tool/schema helpers, state views, telemetry) it runs on. |
| [08 Knowledge and Log](wiki/08-knowledge-and-log.md) | The `knowledge/` tree implements the full RAG pipeline (sources → documents → chunking → embeddings → vector/graph stores → retriever → tools) and `log/` provides the shared zap-based logging helpers used across it. |
| [09 memory-and-model](wiki/09-memory-and-model.md) | `memory/` provides pluggable persistent-memory services (in-memory, ChromaDB, mem0, SQL/vector stores) with LLM-driven extraction, and `model/` provides the unified `Model` interface plus provider adapters and resilience wrappers. |
| [10 Openclaw and Planner](wiki/10-openclaw-and-planner.md) | `openclaw/` is a runnable OpenClaw-shaped gateway + channel + skills runtime built on `trpc-agent-go`, and `planner/` supplies the pluggable planning strategies (`react`, `builtin`, `a2ui`) that shape LLM instructions and responses. |
| [11 Plugin and Prompt](wiki/11-plugin-and-prompt.md) | `plugin/` provides runner-scoped hook extensions (logging, diagnostics, guardrails, identity, tool-flow fixes, deferred tool search) and `prompt/` provides text-template rendering plus a Langfuse prompt fetcher. |
| [12 Runner and Server](wiki/12-runner-and-server.md) | The `runner/` package executes agents turn-by-turn as a streaming event loop with session, plugin, and selection wrappers, while `server/` exposes that execution over HTTP through A2A, AG-UI, OpenAI-compatible, tRPC-Agent, evaluation, and prompt-iteration frontends. |
| [13 Session and Skill](wiki/13-session-and-skill.md) | `session/` persists conversational state, events, summaries, tracks, and event windows across pluggable backends, while `skill/` loads SKILL.md skill folders from filesystem or URL roots with scope- and context-aware repositories. |
| [14 Storage and Team](wiki/14-storage-and-team.md) | `storage/` supplies per-backend client builders, connection options, and named-instance registries for vector, relational, document, and object stores, while `team/` composes multiple agents into coordinator or swarm teams that themselves implement `agent.Agent`. |
| [15 Telemetry and Test](wiki/15-telemetry-and-test.md) | `telemetry/` provides OpenTelemetry tracing, metrics, semantic-convention keys, and Langfuse export while `test/` provides end-to-end server and session harnesses with mock models. |
| [16 Tool and Top-Level Files](wiki/16-tool-and-top-level-files.md) | The `tool/` ecosystem defines the Tool/ToolSet contracts plus function, agent-as-tool, and built-in tool implementations, while the repo-root files fix module identity, lint, and contributor conventions. |

## Original Source

- Upstream: [trpc-group/trpc-agent-go](https://github.com/trpc-group/trpc-agent-go)
- Local copy: [source/source.md](source/source.md)
