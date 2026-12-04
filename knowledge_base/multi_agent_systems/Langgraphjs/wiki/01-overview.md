[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** LangGraph.js is a low-level orchestration framework for building controllable, stateful, long-running agents and workflows.
## Key points
- LangGraph.js is a low-level orchestration framework for building controllable agents, positioned as agent orchestration complementing LangChain's integrations and composable components (01-overview.md:28).
- The install entry point is `npm install @langchain/langgraph @langchain/core` (01-overview.md:31).
- Durable execution lets agents persist through failures and resume from exactly where they left off for extended runs (01-overview.md:45).
- Human-in-the-loop support allows inspecting and modifying agent state at any point during execution (01-overview.md:46).
- Comprehensive memory provides short-term working memory for ongoing reasoning plus long-term persistent memory across sessions (01-overview.md:47).
- Debugging uses LangSmith tracing of execution paths, state transitions, and runtime metrics, with production-ready deployment for stateful long-running workflows (01-overview.md:48-49).
- The repo layout's macro components are `.changeset/`, `.devcontainer/`, `.github/`, `.yarn/`, `docs/`, `examples/`, `internal/`, `libs/`, `scripts/`, `top-level-files/` (01-overview.md:76-85).
---
## Positioning
LangGraph — used by Replit, Uber, LinkedIn, GitLab and more — is a low-level orchestration framework for building controllable agents (01-overview.md:28).

> While langchain provides integrations and composable components to streamline LLM application development, the LangGraph library enables agent orchestration — offering customizable architectures, long-term memory, and human-in-the-loop to reliably handle complex tasks. (01-overview.md:28)

Tagline from README header:

> Low-level orchestration framework for building stateful agents. (01-overview.md:18)

## Install
Verbatim install command (01-overview.md:30-32):

```bash
npm install @langchain/langgraph @langchain/core
```

Related pointers in chunk (01-overview.md:35-37):

- Higher-level quick-start option: **[Deep Agents](https://docs.langchain.com/oss/javascript/deepagents/overview)** — a higher-level package built on LangGraph for agents that can plan, use subagents, and leverage file systems.
- Equivalent Python library: [LangGraph](https://github.com/langchain-ai/langgraph).

## Why LangGraph
Intro claim (01-overview.md:43):

> LangGraph provides low-level supporting infrastructure for *any* long-running, stateful workflow or agent:

| Capability | Claim in chunk |
|---|---|
| Durable execution | Build agents that persist through failures and can run for extended periods, automatically resuming from exactly where they left off (01-overview.md:45) |
| Human-in-the-loop | Seamlessly incorporate human oversight by inspecting and modifying agent state at any point during execution (01-overview.md:46) |
| Comprehensive memory | Create truly stateful agents with both short-term working memory for ongoing reasoning and long-term persistent memory across sessions (01-overview.md:47) |
| Debugging with LangSmith | Gain deep visibility into complex agent behavior with visualization tools that trace execution paths, capture state transitions, and provide detailed runtime metrics (01-overview.md:48) |
| Production-ready deployment | Deploy sophisticated agent systems confidently with scalable infrastructure designed to handle the unique challenges of stateful, long-running workflows (01-overview.md:49) |

## Ecosystem
Chunk states LangGraph can be used standalone but integrates with LangChain products (01-overview.md:58):

| Product | Role stated in chunk |
|---|---|
| Deep Agents (JS) | Higher-level package built on top of LangGraph; agents that can plan, use subagents, and leverage file systems (01-overview.md:60) |
| LangChain | Provides integrations and composable components to streamline LLM application development (01-overview.md:61) |
| LangSmith | Agent evals and observability; debug runs, evaluate trajectories, gain production visibility (01-overview.md:62) |

## Additional resources
Verbatim resource list from chunk (01-overview.md:68-72):

- LangChain Forum: community questions, ideas, feedback.
- LangChain Academy: free structured Intro to LangGraph course.
- Streaming Cookbook: documentation and examples for streaming.
- API Reference: core classes, methods, graph and checkpointing APIs, prebuilt components.
- Built with LangGraph: industry production use cases.

## Macro components
Verbatim layout list (01-overview.md:74-85):

- `.changeset/`
- `.devcontainer/`
- `.github/`
- `.yarn/`
- `docs/`
- `examples/`
- `internal/`
- `libs/`
- `scripts/`
- `top-level-files/`

No truncated files are noted in this chunk.

**Covers:** `README.md` (repo purpose, install, features, ecosystem, resources); repo top-level macro-component layout
