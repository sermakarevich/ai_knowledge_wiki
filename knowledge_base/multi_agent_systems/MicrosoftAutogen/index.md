---
type: index
title: "microsoft/autogen"
description: "Layered Python/.NET multi-agent framework (Core, AgentChat, Extensions) with Studio and Bench tooling, now in community-managed maintenance mode with succession to Microsoft Agent Framework."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T05:11:42Z
sources:
  - id: original
    resource: https://github.com/microsoft/autogen
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, llm-orchestration, python, dotnet]
---
# microsoft/autogen

Microsoft AutoGen is a layered event-driven framework for building multi-agent LLM applications across Python and .NET, with Core messaging, AgentChat team orchestration, Extensions integrations, plus Studio and Bench tooling. It is in community-managed maintenance mode with no new features, and new work is directed to Microsoft Agent Framework. Use this folder to study its architecture and team topologies, not as a basis for new production builds.

## How to work through this

Start with [summary](summary.md) (~2 min) for the technical overview, then read [digest](digest.md) (~10 min) for verbatim key points per component, then go deep into the [wiki pages](#wiki) in order for full component detail.

## Read This Folder

- [summary](summary.md) — technical analysis: architecture, agents, orchestration, dependencies, limitations
- [digest](digest.md) — verbatim key points per wiki page plus the system in five moves
- [explainer](explainer.md) — plain-language explanation of the framework
- [critical_thinking](critical_thinking.md) — claims vs. evidence analysis
- [questions](questions.md) — retrieval practice questions covering every wiki page
- [x_post](x_post.md) — the draft post for X about this source

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Layered framework overview, maintenance status, Core/AgentChat/Extensions APIs, Studio and Bench, Magentic-One |
| [02](wiki/02-python.md) | Python `uv` workspace: autogen-core, autogen-agentchat, autogen-ext, autogen-studio, agbench, samples, dev tooling |
| [03](wiki/03-dotnet.md) | .NET port: legacy conversable-agent stack plus new event-driven runtime, LLM providers, tool calling, packaging |
| [04](wiki/04-protos.md) | Cross-language Protobuf contracts: agent RPC messages, CloudEvent envelopes, AgentRpc gRPC service |
| [05](wiki/05-docs.md) | Design specs for the publish-subscribe programming model and .NET docs site sources |
| [06](wiki/06-top-level-files.md) | Repo-root policies: git attributes, ignores, Codecov, license, security, support, FAQs, Responsible-AI |
| [07](wiki/07-github.md) | GitHub automation: issue/PR templates, Copilot instructions, Python/.NET CI, docs, security, releases |
| [08](wiki/08-azure.md) | Azure DevOps 1ES pipeline building, signing, and publishing .NET NuGet packages on a daily schedule |
| [09](wiki/09-devcontainer.md) | Reproducible Docker Compose dev container with Python, .NET, Docker, Azure tooling and bootstrap script |

## Original Source

- Upstream: [microsoft/autogen](https://github.com/microsoft/autogen)
- Local copy: [source/source.md](source/source.md)
