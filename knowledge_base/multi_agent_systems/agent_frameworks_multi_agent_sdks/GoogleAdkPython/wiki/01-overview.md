[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Agent Development Kit (ADK) 2.0 is an open-source, code-first Python framework for building, evaluating, and deploying sophisticated AI agents with flexibility and control.
## Key points
- ADK is a flexible and modular framework applying software development principles to agent creation, designed to simplify building, deploying, and orchestrating workflows from simple tasks to complex systems (README.md:38-42).
- ADK is optimized for Gemini but is model-agnostic, deployment-agnostic, and compatible with other frameworks (README.md:41-42).
- The two main building classes are `Agent` (instructions, tools, behavior) and `Workflow` (graph-based orchestration of agents and tasks) (README.md:125-127).
- The Workflow Runtime is a graph-based execution engine supporting routing, fan-out/fan-in, loops, retry, state management, dynamic nodes, human-in-the-loop, and nested workflows (README.md:48-51).
- The Task API provides structured agent-to-agent delegation with multi-turn task mode, single-turn controlled output, mixed delegation patterns, human-in-the-loop, and task agents as workflow nodes (README.md:53-55).
- Installation is `pip install google-adk` requiring Python 3.11+, with optional `pip install "google-adk[extensions]"` and per-version constraints files, on a roughly bi-weekly release cadence (README.md:79-107).
- Local execution uses `adk run`, `adk web`, and `adk eval`, while deployment uses `adk deploy docker` and `adk deploy cloud_run` with `--with_ui` and `--env` flags (README.md:168-225).
---
## Identity: what ADK is
Verbatim (README.md:21-22,38-42):

```
An open-source, code-first Python framework for building, evaluating, and deploying sophisticated AI agents with flexibility and control.
```

```
Agent Development Kit (ADK) is a flexible and modular framework that applies
software development principles to AI agent creation. It is designed to
simplify building, deploying, and orchestrating agent workflows, from simple
tasks to complex systems. While optimized for Gemini, ADK is model-agnostic,
deployment-agnostic, and compatible with other frameworks.
```

Sibling implementations (README.md:31-36):

| Language | Repo |
|---|---|
| Java | `https://github.com/google/adk-java` |
| Kotlin | `https://github.com/google/adk-kotlin` |
| Go | `https://github.com/google/adk-go` |
| Typescript | `https://github.com/google/adk-js` |

Important links (README.md:24-29): Docs at `https://adk.dev/`, Samples at `https://github.com/google/adk-recipes`, ADK Web at `https://github.com/google/adk-web`.

## Key features
Verbatim feature list (README.md:46-73):

- **Workflow Runtime**: graph-based execution engine for deterministic flows with `routing`, `fan-out/fan-in`, `loops`, `retry`, `state management`, `dynamic nodes`, `human-in-the-loop`, `nested workflows`.
- **Task API**: structured agent-to-agent delegation with `multi-turn task mode`, `single-turn controlled output`, `mixed delegation patterns`, `human-in-the-loop`, `task agents as workflow nodes`.
- **Modular Multi-Agent Systems**: compose multiple specialized agents into flexible hierarchies (README.md:57-58).
- **Rich Tool Ecosystem**: pre-built tools, custom functions, OpenAPI specs, MCP tools, existing-tool integration, tight Google-ecosystem integration (README.md:60-62).
- **Code-First Development**: agent logic, tools, and orchestration directly in Python for flexibility, testability, versioning (README.md:64-65).
- **Agent Config**: build agents without code via `https://adk.dev/agents/config/` (README.md:67-68).
- **Tool Confirmation**: HITL flow guarding tool execution with explicit confirmation and custom input via `https://adk.dev/tools-custom/confirmation/` (README.md:70).
- **Deploy Anywhere**: containerize on Cloud Run or scale with Vertex AI Agent Engine (README.md:72-73).

## Install: stable and development
Stable (README.md:77-107):

```bash
pip install google-adk
```

| Config | Value (README.md:85-107) |
|---|---|
| Requirements | `Python 3.11+` |
| Constraints files | `constraints-3.11.txt` through `constraints-3.14.txt` via `curl -o constraints-3.11.txt https://raw.githubusercontent.com/google/adk-python/main/constraints-3.11.txt` then `pip install google-adk -c constraints-3.11.txt` |
| Optional integrations | `pip install "google-adk[extensions]"` |
| Release cadence | roughly bi-weekly |

Development (README.md:111-119):

```bash
pip install git+https://github.com/google/adk-python.git@main
```

> Note: built directly from latest commits; includes newest fixes/features but may contain experimental changes or bugs not in stable; use primarily for testing upcoming changes or critical pre-release fixes (README.md:119).

## Quick start: Agent and Workflow
Beginner note verbatim (README.md:125-127): applications use `Agent` (defines instructions, tools, behavior) and `Workflow` (orchestrates agents and tasks in graph-based flow).

Agent excerpt, exact parameter names (README.md:133-141):

```python
from google.adk import Agent

root_agent = Agent(
    name="greeting_agent",
    model="gemini-3.5-flash",
    instruction="You are a helpful assistant. Greet the user warmly.",
)
```

Workflow excerpt, exact parameter names (README.md:147-164):

```python
from google.adk import Agent, Workflow

generate_fruit_agent = Agent(
    name="generate_fruit_agent",
    instruction="Return the name of a random fruit. Return only the name.",
)

generate_benefit_agent = Agent(
    name="generate_benefit_agent",
    instruction="Tell me a health benefit about the specified fruit.",
)

root_agent = Workflow(
    name="root_agent",
    edges=[("START", generate_fruit_agent, generate_benefit_agent)],
)
```

## Run, evaluate, deploy
Run locally (README.md:168-180):

```bash
# Interactive CLI
adk run path/to/my_agent

# Web UI (supports multi-agent directories or pointing directly to a single agent folder)
adk web path/to/agents_dir
```

Development UI helps test, evaluate, debug, and showcase agents (README.md:184-186).

Evaluate (README.md:194-203):

```bash
adk eval \
    contributing/samples/evaluation/home_automation_agent \
    contributing/samples/evaluation/basic_criteria/home_automation.evalset.json \
    --config_file_path contributing/samples/evaluation/basic_criteria/eval_config.json
```

| Command | Exact form (README.md:207-225) |
|---|---|
| Local Docker | `adk deploy docker --with_ui <agent-folder>` |
| Cloud Run | `adk deploy cloud_run --with_ui <agent-folder>` |
| Cloud Run with env | `adk deploy cloud_run --with_ui --env GOOGLE_GENAI_USE_ENTERPRISE=1 <agent-folder>` |

Environment variables may be set in the `adk` command or in a `.env` file (README.md:221).

## Documentation, community, repo layout
Documentation pointers (README.md:229-238):

| Kind | Location |
|---|---|
| Getting Started | `https://adk.dev/` |
| Guides | `docs/guides/` for agents, tools, events, plugins, workflows |
| Samples | `contributing/samples/` runnable example agents |

Community repo `https://github.com/google/adk-python-community` hosts community tools, third-party integrations, and deployment scripts extending core ADK (README.md:242-246). Vibe-coding context files are `https://adk.dev/llms.txt` (summarized) and `https://adk.dev/llms-full.txt` (full, needs large context window) (README.md:250-252).

Macro components listed for this codebase (README.md:260-270): `.agents/`, `.gemini/`, `.github/`, `contributing/`, `docs/`, `scripts/`, `src/`, `tests/`, `top-level-files/`.

**Covers:** README.md (repo root overview, features, install, quick-start, run/eval/deploy, docs/community pointers)
