> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Langflow is a visual platform for building and deploying AI-powered agents and workflows with built-in API and MCP servers that turn every workflow into an integrable tool.
## Key points
- Langflow is a platform for building and deploying AI-powered agents and workflows with both a visual authoring experience and built-in API and MCP servers (chunks/01-overview.md:22).
- Every workflow becomes a tool integrable into applications on any framework or stack, supporting all major LLMs, vector databases, and a growing library of AI tools (chunks/01-overview.md:22).
- The visual builder enables quick start and iteration, with Python source-code access for customizing any component (chunks/01-overview.md:28-29).
- An interactive playground allows immediate testing and refinement of flows with step-by-step control (chunks/01-overview.md:30).
- Flows support multi-agent orchestration with conversation management and retrieval (chunks/01-overview.md:31).
- Flows deploy as an API or export as JSON for Python apps, and deploy as an MCP server turning flows into tools for MCP clients (chunks/01-overview.md:32-33).
- Observability is provided via LangSmith, LangFuse, and other integrations, with enterprise-ready security and scalability claims (chunks/01-overview.md:34-35).
- Local install requires Python 3.10–3.14 and `uv`, serving by default at `http://127.0.0.1:7860` (chunks/01-overview.md:50-69).
---
## Positioning
> [Langflow](https://langflow.org) is a powerful platform for building and deploying AI-powered agents and workflows. It provides developers with both a visual authoring experience and built-in API and MCP servers that turn every workflow into a tool that can be integrated into applications built on any framework or stack. Langflow comes with batteries included and supports all major LLMs, vector databases and a growing library of AI tools. (chunks/01-overview.md:22)

## Highlight features
- **Visual builder interface** to quickly get started and iterate. (chunks/01-overview.md:28)
- **Source code access** lets you customize any component using Python. (chunks/01-overview.md:29)
- **Interactive playground** to immediately test and refine your flows with step-by-step control. (chunks/01-overview.md:30)
- **Multi-agent orchestration** with conversation management and retrieval. (chunks/01-overview.md:31)
- **Deploy as an API** or export as JSON for Python apps. (chunks/01-overview.md:32)
- **Deploy as an MCP server** and turn your flows into tools for MCP clients. (chunks/01-overview.md:33)
- **Observability** with LangSmith, LangFuse and other integrations. (chunks/01-overview.md:34)
- **Enterprise-ready** security and scalability. (chunks/01-overview.md:35)

## Install and run
Requires Python 3.10–3.14 and [uv](https://docs.astral.sh/uv/getting-started/installation/) (recommended package manager). (chunks/01-overview.md:50)

| Mode | Command | Default address / note |
|---|---|---|
| Install (recommended, fresh directory) | `uv pip install langflow -U` | Installs latest Langflow package (chunks/01-overview.md:56-59) |
| Run | `uv run langflow run` | Starts at `http://127.0.0.1:7860` (chunks/01-overview.md:66-69) |
| Run from source (repo root) | `make run_cli` | See `DEVELOPMENT.md` (chunks/01-overview.md:78-80) |
| Docker (default settings) | `docker run -p 7860:7860 langflowai/langflow:latest` | Available at `http://localhost:7860/` (chunks/01-overview.md:87-89) |

Verbatim excerpts:
```shell
uv pip install langflow -U
``` (chunks/01-overview.md:56)
```shell
uv run langflow run
``` (chunks/01-overview.md:66)
```shell
make run_cli
``` (chunks/01-overview.md:78)
```shell
docker run -p 7860:7860 langflowai/langflow:latest
``` (chunks/01-overview.md:87)

Langflow Desktop is described as the easiest way to get started, with all dependencies included and no manual Python environment or package management, available for Windows and macOS. (chunks/01-overview.md:41-42)

## Security, deployment, contributing
- For security information, see `SECURITY.md`. (chunks/01-overview.md:96)
- Langflow is completely open source and deployable to all major deployment clouds; deployment guidance is in the Langflow deployment guides. (chunks/01-overview.md:102)
- Contributions are welcomed from developers of all levels via the contributing guidelines in `CONTRIBUTING.md`. (chunks/01-overview.md:108)

## Macro components
The repo is decomposed into these top-level macro components (chunks/01-overview.md:114-128):

- `.agents/` (chunks/01-overview.md:116)
- `.cursor/` (chunks/01-overview.md:117)
- `.devcontainer/` (chunks/01-overview.md:118)
- `.github/` (chunks/01-overview.md:119)
- `.release-artifacts/` (chunks/01-overview.md:120)
- `deploy/` (chunks/01-overview.md:121)
- `docker/` (chunks/01-overview.md:122)
- `docker_example/` (chunks/01-overview.md:123)
- `docs/` (chunks/01-overview.md:124)
- `regressions/` (chunks/01-overview.md:125)
- `scripts/` (chunks/01-overview.md:126)
- `src/` (chunks/01-overview.md:127)
- `top-level-files/` (chunks/01-overview.md:128)

No files were noted as truncated in this chunk.

**Covers:** README positioning and feature list; install/run/Docker instructions; `SECURITY.md`, `CONTRIBUTING.md`, `DEVELOPMENT.md` references; top-level macro-component directory listing
