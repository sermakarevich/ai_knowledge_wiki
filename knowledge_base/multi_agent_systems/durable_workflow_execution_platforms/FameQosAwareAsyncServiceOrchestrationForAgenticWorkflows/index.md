---
type: index
title: "FAME: QoS-aware Async Service Orchestration for Agentic Workflows"
description: "Folder index for the FAME paper: FaaS role-decomposed orchestration, agent memory, MCP payload reduction, and timeout-safe async bridges."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:03:02Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2601.14735
  - id: local-copy
    resource: source/source.md
tags: [agentic-workflows, serverless-faas, mcp-tools, qos-orchestration]
---

# FAME: QoS-aware Async Service Orchestration for Agentic Workflows

FAME is a FaaS-based middleware that runs ReAct, Reflexion, LLM Compiler, and MLZero as modular serverless roles with externalized agent memory and timeout-safe async suspend/resume. This folder distills the paper into a quick summary, a verbatim digest, and 14 wiki pages covering architecture, MCP optimizations, and short- and long-running evaluations. Start here to find the right depth before diving into the details.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, problem, main ideas, and key findings.
2. Read [digest.md](digest.md) (~10 min) for the full argument in 14 verbatim chunks with key points.
3. Go deep in the wiki pages below in numeric order, then test yourself with [questions.md](questions.md) and the [explainer.md](explainer.md) / [critical_thinking.md](critical_thinking.md) companions.

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, problem, ideas, findings, future directions.
- [Digest](digest.md) — 14 verbatim chunks with In-one-sentence plus Key points and the five-move argument.
- [Explainer](explainer.md) — plain-language walkthrough of the paper.
- [Critical thinking](critical_thinking.md) — strengths, limits, and open questions.
- [Questions](questions.md) — 14 retrieval-practice questions, one per wiki page.
- [X post draft](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-fame-qos-aware-async-service-orchestration.md) | Paper overview: FaaS middleware with role orchestration, state management, I/O reduction, async invocation |
| [02](wiki/02-background-agentic-workflows-and-service-tradeoffs.md) | Agentic patterns, memory scopes, MCP costs, and FaaS vs VM/AgentCore trade-offs |
| [03](wiki/03-fame-architecture-and-role-decomposed-orchestration.md) | FaaS orchestrator and roles, Client vs Agent Memory, DynamoDB/S3 state restore |
| [04](wiki/04-mcp-service-automation-caching-and-emcp-bridges.md) | FaaS MCP wrapping, S3 handles, TTL caching, layouts, dual-bridge selective checkpointing |
| [05](wiki/05-service-workloads-and-experimental-setup.md) | Short- vs long-running workloads, baselines, memory configs, metrics, cost accounting |
| [06](wiki/06-short-running-evaluation-latency-and-tool-calls.md) | Multi-turn completion and per-turn latency wins from persisted state |
| [07](wiki/07-mcp-payload-reduction-tokens-and-cost.md) | Token/cost savings (~85% tokens, up to ~9.3x cost) and when caching helps |
| [08](wiki/08-payload-size-and-memory-cache-ablations.md) | FAME vs Durable Functions checkpoint/operation/storage costs and scope limits |
| [09](wiki/09-long-running-emcp-async-execution-and-checkpointing.md) | Execution-fabric gap and timeout-safe suspend/resume at both bridges |
| [10](wiki/10-related-work-and-references.md) | QoS reference plus DynamoDB memory and ReAct/Reflexion/Compiler implementation details |
| [11](wiki/11-long-running-cost-latency-and-dnf-results.md) | Per-iteration Tabular-2022 DNF (3/10 SFN) vs systematic async cost gap |
| [12](wiki/12-per-turn-latency-and-actor-level-splits.md) | Reflexion vs LLM Compiler latency splits and parity with AgentCore under MC |
| [13](wiki/13-token-usage-and-total-cost-analysis.md) | Reflexion/Compiler tokens and FAME ~3.7x/2.5x op and ~95x/142x storage wins |
| [14](wiki/14-appendix-implementation-details-and-extra-figures.md) | MCP caching/consolidation figures and FAME vs AgentCore/DF/Step Functions comparison |

## Original Source

- arXiv: [FAME: QoS-aware Async Service Orchestration for Agentic Workflows](https://arxiv.org/abs/2601.14735)
- Local copy: [source/source.md](source/source.md)
