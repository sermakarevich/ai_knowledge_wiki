[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** LangGraph is a low-level orchestration framework for building, managing, and deploying long-running, stateful agents (01-overview.md:18, 01-overview.md:30).
## Key points
- LangGraph is a low-level orchestration framework for building stateful agents, with the tagline stated verbatim in the README header (01-overview.md:18).
- LangGraph is described as infrastructure for building, managing, and deploying long-running, stateful agents, trusted by companies including Klarna, Replit, and Elastic (01-overview.md:30).
- LangGraph is installed with `pip install -U langgraph` (01-overview.md:32-34).
- LangGraph provides durable execution that persists through failures and resumes from where it left off (01-overview.md:47).
- LangGraph supports human-in-the-loop oversight by inspecting and modifying agent state at any point during execution (01-overview.md:48).
- LangGraph provides comprehensive memory with short-term working memory and long-term persistent memory across sessions (01-overview.md:49).
- LangGraph pairs debugging via LangSmith visualization with production-ready deployment for stateful, long-running workflows (01-overview.md:50, 01-overview.md:51).
---
## Installation
Verbatim install command (01-overview.md:32-34):
```bash
pip install -U langgraph
```
The chunk states the JS/TS equivalent is LangGraph.js with separate JS docs (01-overview.md:39), and that users wanting quickly-built agents are directed to Deep Agents, a higher-level package built on LangGraph (01-overview.md:36-37).
## Why use LangGraph
The README frames LangGraph as low-level supporting infrastructure for *any* long-running, stateful workflow or agent (01-overview.md:45). Capabilities table (01-overview.md:47-51):

| Capability | Claim in chunk |
|---|---|
| Durable execution | Persist through failures and run for extended periods, automatically resuming from exactly where they left off (01-overview.md:47) |
| Human-in-the-loop | Incorporate human oversight by inspecting and modifying agent state at any point (01-overview.md:48) |
| Comprehensive memory | Short-term working memory for ongoing reasoning and long-term persistent memory across sessions (01-overview.md:49) |
| Debugging with LangSmith | Trace execution paths, capture state transitions, and provide detailed runtime metrics (01-overview.md:50) |
| Production-ready deployment | Scalable infrastructure for stateful, long-running workflows (01-overview.md:51) |

No parameters, flags, or config keys appear in this chunk; there are no exact parameter names to list.
## Ecosystem
LangGraph can be used standalone but integrates with LangChain products (01-overview.md:60). Pairings listed (01-overview.md:64-67):

| Product | Role stated in chunk |
|---|---|
| Deep Agents | Plan, use subagents, and leverage file systems for complex tasks (01-overview.md:64) |
| LangChain | Integrations and composable components for LLM application development (01-overview.md:65) |
| LangSmith | Agent evals and observability; debug runs, evaluate trajectories, gain production visibility (01-overview.md:66) |
| LangSmith Deployment | Deploy and scale agents; discover, reuse, configure, and share agents; visual prototyping in LangSmith Studio (01-overview.md:67) |

## Documentation and resources
Documentation entry points listed (01-overview.md:75-78):

| Resource | Target stated in chunk |
|---|---|
| docs.langchain.com | Conceptual overviews and guides (01-overview.md:75) |
| reference.langchain.com/python/langgraph | API reference docs (01-overview.md:76) |
| LangGraph Quickstart | Get started building with LangGraph (01-overview.md:77) |
| Chat LangChain | Chat with documentation and get answers (01-overview.md:78) |

Additional resources listed are Guides for streaming, memory/persistence, and design patterns such as branching and subgraphs (01-overview.md:86), LangChain Academy intro-to-LangGraph course (01-overview.md:87), case studies (01-overview.md:88), Contributing Guide (01-overview.md:89), and Code of Conduct (01-overview.md:90). Discussions are directed to the LangChain Forum (01-overview.md:80).
## Top-level layout
Macro components enumerated in the chunk (01-overview.md:94-100):
- `.github/` (01-overview.md:96)
- `docs/` (01-overview.md:97)
- `examples/` (01-overview.md:98)
- `libs/` (01-overview.md:99)
- `top-level-files/` (01-overview.md:100)

No file contents beyond these directory names are present in this chunk; no truncated files are noted in the chunk.
**Covers:** README (as captured in 01-overview.md:5-90); top-level macro-component layout: `.github/`, `docs/`, `examples/`, `libs/`, `top-level-files/` (01-overview.md:94-100)
