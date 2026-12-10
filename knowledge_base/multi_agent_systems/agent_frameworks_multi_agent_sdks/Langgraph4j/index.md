---
type: folder-index
title: langgraph4j/langgraph4j
description: Java port of LangGraph — stateful cyclical agent graphs with checkpoint persistence, framework adapters, and Studio debugging.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:13:57Z
sources:
  - id: original
    resource: https://github.com/langgraph4j/langgraph4j
  - id: local-copy
    resource: source/source.md
tags: [java, ai-agents, langgraph, persistence]
---

# langgraph4j/langgraph4j

Java port of Python LangGraph for stateful, cyclical LLM workflows (v1.9.3 analyzed). `StateGraph` compiles to a runnable `CompiledGraph` with channel-reduced state, conditional edges, hooks, subgraphs, and pluggable checkpoint savers across eight backends, plus LangChain4j/Spring AI adapters and an embeddable Studio debugger.

## How to work through this

Start with [summary](summary.md) (~2 min) for the architecture, key files, and trade-offs. Then read [digest](digest.md) (~10 min) for 24 verbatim-sourced sections plus the system in five moves. Then go deep into the [wiki pages](wiki/01-overview.md) as needed, testing yourself with [questions](questions.md).

## Read This Folder

- [summary](summary.md) — technical analysis: architecture, StateGraph core, adapters, pipelines, dependencies, limits.
- [digest](digest.md) — 24 verbatim bullet sections plus the system in five moves.
- [explainer](explainer.md) — plain-language guide: what it is, why it matters, how it works, where to use it.
- [critical_thinking](critical_thinking.md) — claims vs evidence, novelty, weaknesses, applicability, verdict.
- [questions](questions.md) — 20 retrieval questions with answers covering all 24 wiki pages.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki table

| Page | Covers |
|---|---|
| [01-overview](wiki/01-overview.md) | Core model: StateGraph, nodes/edges, compile, checkpoints |
| [02-agent](wiki/02-agent.md) | Agent automation config, skills, feature specs |
| [03-github](wiki/03-github.md) | Funding metadata and GitHub Actions automation |
| [04-mvn](wiki/04-mvn.md) | Maven config and wrapper distribution pin |
| [05-ag-ui](wiki/05-ag-ui.md) | AG-UI protocol bridge for CopilotKit over SSE |
| [06-how-tos](wiki/06-how-tos.md) | Notebook demos and StubTest vs ITest patterns |
| [07-javelit](wiki/07-javelit.md) | Javelit data-app widgets and helpers |
| [08-langchain4j](wiki/08-langchain4j.md) | LangChain4j adapters and ReAct executors |
| [09-langgraph4j-bom](wiki/09-langgraph4j-bom.md) | BOM version alignment for all modules |
| [10-langgraph4j-cockroachdb-saver](wiki/10-langgraph4j-cockroachdb-saver.md) | CockroachDB checkpoint saver |
| [11-langgraph4j-core](wiki/11-langgraph4j-core.md) | Graph execution engine: StateGraph, CompiledGraph, state, savers |
| [12-langgraph4j-dsl](wiki/12-langgraph4j-dsl.md) | JSON DSL export and schema for visualizers |
| [13-langgraph4j-dynamodb-saver](wiki/13-langgraph4j-dynamodb-saver.md) | DynamoDB saver with S3 offload |
| [14-langgraph4j-hazelcast-saver](wiki/14-langgraph4j-hazelcast-saver.md) | Hazelcast distributed-map saver |
| [15-langgraph4j-mysql-saver](wiki/15-langgraph4j-mysql-saver.md) | MySQL saver V1 vs V2 schemas |
| [16-langgraph4j-opentelemetry](wiki/16-langgraph4j-opentelemetry.md) | OpenTelemetry node/edge tracing |
| [17-langgraph4j-oracle-saver](wiki/17-langgraph4j-oracle-saver.md) | Oracle saver V1 vs V2 schemas |
| [18-langgraph4j-postgres-saver](wiki/18-langgraph4j-postgres-saver.md) | Postgres saver V1 vs V2 schemas |
| [19-langgraph4j-redis-saver](wiki/19-langgraph4j-redis-saver.md) | Redis saver via Redisson |
| [20-langgraph4j-sqlite-saver](wiki/20-langgraph4j-sqlite-saver.md) | SQLite saver V1 vs V2 schemas |
| [21-spring-ai](wiki/21-spring-ai.md) | Spring AI adapters and ReAct executors |
| [22-src](wiki/22-src.md) | MkDocs site: builder, core guides, streaming, subgraphs, hooks |
| [23-studio](wiki/23-studio.md) | Studio embeddable debugger and web UI |
| [24-top-level-files](wiki/24-top-level-files.md) | Root build, docs, and release scaffolding |

## Original Source

- Upstream: [langgraph4j/langgraph4j](https://github.com/langgraph4j/langgraph4j)
- Local copy: [source/source.md](source/source.md)
