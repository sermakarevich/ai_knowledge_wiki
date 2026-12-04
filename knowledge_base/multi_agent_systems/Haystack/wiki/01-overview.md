[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Haystack is an open-source AI orchestration framework for building production-ready LLM applications in Python (README.md:18).
## Key points
- Haystack is an open-source AI orchestration framework for building production-ready LLM applications in Python (README.md:18).
- It supports designing modular pipelines and agent workflows with explicit control over retrieval, routing, memory, and generation (README.md:20).
- It is used to build scalable RAG systems, multimodal applications, semantic search, question answering, and autonomous agents in a transparent architecture (README.md:20).
- Installation is via `pip install haystack-ai`, with nightly pre-releases via `pip install --pre haystack-ai` and additional Docker images documented separately (README.md:28-38).
- Agents built for production extend behavior with lifecycle hooks and track `step_count`, `token_usage`, and tool calls, with ready-made agents and `SkillToolset` for progressive skill discovery (README.md:57).
- One `Pipeline` runs synchronously or asynchronously and streams token by token, while `Agent` can run concurrent tool calls (README.md:62-63).
- It is model- and vendor-agnostic, integrating with OpenAI, Mistral, Anthropic, Cohere, Hugging Face, Google, Azure OpenAI, AWS Bedrock, local models and others without rewriting the system to swap models (README.md:68-69).
- Haystack collects anonymous usage statistics of pipeline components on initialization, with opt-out documented in the telemetry docs (README.md:94-96).
---
## Installation
The simplest way to get Haystack is via pip (README.md:26):
```sh
pip install haystack-ai
```
Install nightly pre-releases to try the newest features (README.md:32-35):
```sh
pip install --pre haystack-ai
```
Haystack supports multiple installation methods, including Docker images, with the comprehensive guide in the installation documentation (README.md:37-38).

## Documentation entry points
New users are directed to "What is Haystack?" then the "Get Started Guide" to build a first LLM application in minutes, plus tutorials and Cookbook recipes (README.md:44-48).
At any point the documentation covers what Haystack can do and the technology behind it (README.md:50).

## Features
**Agents built for production** (README.md:56-57):
> Extend agent behavior with lifecycle hooks (`before_llm`, `before_tool`, `on_exit`, …) for guardrails and custom logic, and track `step_count`, `token_usage`, and tool calls out of the box for monitoring and cost control.

Ready-made agents come from `Agent Pack` (e.g., deep research agent, advanced RAG agent) or progressive skill discovery via `SkillToolset` (README.md:57).

**Built for context engineering** (README.md:59-60):
> Design flexible systems with explicit control over how information is retrieved, ranked, filtered, combined, structured, and routed before it reaches the model.

**Native Async Support** (README.md:62-63):
> One `Pipeline` runs synchronously or asynchronously and streams token by token. `Agent` can run concurrent tool calls.

**Modular and customizable** (README.md:65-66): use built-in components for retrieval, indexing, tool calling, memory, and evaluation, or create your own, with loops, branches, and conditional logic controlling context flow.

**Model- and vendor-agnostic** (README.md:68-69): OpenAI, Mistral, Anthropic, Cohere, Hugging Face, Google, Azure OpenAI, AWS Bedrock, local models, and many others.

**Extensible ecosystem** (README.md:71-72): build and share custom components through a consistent interface for community and third-party extension.

Serving tip (README.md:76): `Hayhooks` wraps pipelines and agents with custom logic and exposes them as REST APIs or MCP servers, including OpenAI-compatible chat completion endpoints.

## Enterprise, telemetry, and community
Haystack Enterprise Starter provides expert support, enterprise-grade templates, and deployment guides for cloud and on-prem (README.md:82); Haystack Enterprise Platform adds observability, collaboration, governance, and access controls as managed cloud or self-hosted (README.md:86).
Haystack collects **anonymous** usage statistics of pipeline components on initialization to know which components are most relevant (README.md:94).
Feature requests and bug reports go to GitHub issues, with discussion via Github Discussions, Discord, 𝕏 (Twitter), and Stack Overflow (README.md:102).

## Macro-component map
The repository top level decomposes into these macro components (README.md:104-118):

| Directory | Planned coverage |
|---|---|
| `.clusterfuzzlite/` | fuzzing harness and security testing configuration |
| `.github/` | CI workflows, issue templates, repo automation |
| `docker/` | build and deployment configuration |
| `docs-website/` | reference documentation source |
| `e2e/` | end-to-end pipeline and integration test scenarios |
| `examples/` | RAG and agent pipeline usage patterns |
| `haystack/` | core package: pipelines, components, agents, RAG runtime |
| `pydoc/` | API documentation configuration |
| `releasenotes/` | version history and migration notes |
| `scripts/` | dev utilities and repo tooling |
| `test/` | unit and integration coverage |
| `top-level-files/` | root build, packaging, lint, repo-level configuration |

No truncated files are noted in this chunk; all claims above come from the full README excerpt and macro-component list included here (chunks/01-overview.md:1-118).
**Covers:** README.md (repo purpose, installation, documentation, features, enterprise, telemetry, community); top-level macro-component directory list
