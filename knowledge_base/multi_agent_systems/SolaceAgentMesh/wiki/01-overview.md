> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Solace Agent Mesh is an open-source framework for building event-driven multi-agent AI systems where specialized agents collaborate over Solace Platform messaging.
## Key points
- Solace Agent Mesh builds teams of specialized AI agents (e.g. Database Agent, MultiModal Agent) that delegate tasks, share data and artifacts, and execute multi-step workflows over a standardized event-driven communication layer (README.md:50-60).
- The Python version of this repository is deprecated, archived read-only, and receives no new features, bug fixes, or security updates; users are directed to the new Agent Mesh docs and desktop app (README.md:7-15).
- The runtime is a "Universal A2A Agent Host" integrating Google's Agent Development Kit (ADK) for agent logic with the Solace AI Connector (SAC) for broker connectivity, configuration, and lifecycle (README.md:62,169-170).
- Agents communicate and discover peers via the Solace Event Mesh using the standard Agent-to-Agent (A2A) protocol transport, with the Orchestrator agent breaking down and delegating complex tasks (README.md:77-81,175-177).
- Local execution requires Python 3.10.16–3.13.x, pip, macOS/Linux/Windows-with-WSL, and an LLM API key, installed via `pip3 install solace-agent-mesh` and scaffolded/run with `sam init --gui` and `sam run` (README.md:100-145).
- Built-in capabilities include file-artifact management with metadata injection, SQL/JQ/visualization data tools, and dynamic embeds for context-dependent placeholder resolution (README.md:178-180,189-190).
- The repository is organized into macro components `.github/`, `.hooks/`, `cli/`, `client/`, `config_portal/`, `docs/`, `evaluation/`, `examples/`, `preset/`, `scripts/`, `src/`, `templates/`, `tests/`, `THIRD_PARTY_LICENSES/`, and `top-level-files/` (README.md:260-274).
---
## Status and positioning
> ⚠️ **Solace Agent Mesh in Python is now deprecated** (README.md:7)

Verbatim notice (README.md:7-15):

```text
Solace Agent Mesh in Python is now deprecated — it's no longer under active development and won't receive new features, bug fixes or security updates.
Check out the new version of Solace Agent Mesh → https://docs.solace.com/Agent-Mesh/agent-mesh.htm
A free edition of the Solace Agent Mesh desktop app is available: https://solace.com/products/agent-mesh/download
This repository will be archived (read-only) but stays available for reference, so your existing links and installs keep working.
```

Positioning claims (README.md:50-62):

- Framework for AI applications where multiple specialized agents work together, using Solace Platform event messaging for scalability and reliability (README.md:50).
- Example team: a Database Agent making SQL queries, or a MultiModal Agent creating images, audio files, and reports (README.md:52).
- Communication between agents handled automatically (README.md:54).
- Standardized layer where agents can delegate tasks to peers, share data and artifacts, connect with UIs/external systems, and execute multi-step workflows with minimal coupling (README.md:56-60).
- Built on Solace AI Connector (SAC) plus Google's Agent Development Kit (ADK) (README.md:62).
- Result is a fully asynchronous, event-driven, decoupled architecture for production deployment (README.md:69).

## Key features
Feature list (README.md:77-82):

| Feature | Claim (README.md:77-82) |
|---|---|
| Multi-Agent Event-Driven Architecture | Agents communicate via the Solace Event Mesh for true scalability |
| Agent Orchestration | Complex tasks automatically broken down and delegated by the Orchestrator agent |
| Flexible Interfaces | Integrate with REST API, web UI, Slack, or build your own integration |
| Extensible | Add your own agents, gateways, or services with minimal code |
| Agent-to-Agent Communication | Agents discover and delegate tasks via the Agent2Agent (A2A) Protocol |
| Dynamic Embeds | Embed dynamic content like real-time data, calculations, and file contents in responses |

## System requirements and setup
Requirements (README.md:98-103):

| Requirement | Value (README.md:100-103) |
|---|---|
| Python | `3.10.16 – 3.13.x` |
| Installer | `pip` (comes with Python) |
| OS | MacOS, Linux, or Windows (with WSL) |
| LLM | Any major provider API key or custom endpoint |

Verbatim setup steps (README.md:114-147):

```bash
mkdir my-sam && cd my-sam
```

```bash
python3 -m venv .venv && source .venv/bin/activate
```

```bash
sam -v
```

```bash
pip3 uninstall solace-agent-mesh
```

```bash
pip3 install solace-agent-mesh
```

```bash
sam init --gui
```

```bash
sam run
```

Notes preserved from chunk (README.md:131,141,147):

- Upgrade via `pip3 install --upgrade solace-agent-mesh` is not officially supported; fresh install preferred (README.md:131).
- `sam init --gui` runs on port `5002` (README.md:141).
- Verify by opening Web UI at `http://localhost:8000` (README.md:147).
- Vibe-coding path documented at `docs/docs/documentation/vibe_coding.md` (README.md:108).

Customize commands (README.md:153-161):

```bash
sam add agent --gui
```

```bash
sam plugin add <your-component-name> --plugin <plugin-name>
```

## Architecture overview
Verbatim system capabilities (README.md:169-180):

```text
Solace Agent Mesh provides a "Universal A2A Agent Host," a flexible and configurable runtime environment built by integrating Google's Agent Development Kit (ADK) with the Solace AI Connector (SAC) framework.
```

The system allows (README.md:171-180):

- Host AI agents developed with Google ADK within the SAC framework (README.md:173).
- Define agent capabilities (LLM model, instructions, tools) primarily through SAC YAML configuration (README.md:174).
- Use Solace Platform as the transport for standard Agent-to-Agent (A2A) protocol communication (README.md:175).
- Enable dynamic discovery of peer agents within the same ecosystem (README.md:176).
- Allow delegation to discovered peers via A2A over Solace (README.md:177).
- Manage file artifacts with built-in tools plus automatic metadata injection (README.md:178).
- Perform data analysis with built-in SQL, JQ, and visualization tools (README.md:179).
- Use dynamic embeds for context-dependent information resolution (README.md:180).

Key components (README.md:186-190):

| Component | Role (README.md:186-190) |
|---|---|
| SAC | Handles broker connections, configuration loading, and component lifecycle |
| ADK | Provides agent runtime, LLM interaction, tool execution, and state management |
| A2A Protocol | Enables client-agent and peer-agent communication |
| Dynamic Embeds | Placeholders in responses resolved with context-dependent information |
| File Management | Built-in tools for artifact creation, listing, loading, and metadata handling |

## Next steps and tests
Tutorial table (README.md:200-206):

| Integration | Est. Time (README.md:200-206) | Tutorial |
|---|---|---|
| Weather Agent | ~15 min | Custom-agent plugin tutorial |
| SQL Database Integration | ~10–15 min | SQL-database tutorial (sample coffee company database) |
| MCP Integration | ~10–15 min | MCP-server integration tutorial |
| Slack Integration | ~20–30 min | Slack-integration tutorial |
| Microsoft Teams Integration (Enterprise) | ~30–40 min | Teams-integration tutorial with Azure AD auth |

Testing (README.md:226-256):

```bash
hatch test
```

```bash
hatch test -m "<tag>"
```

```bash
pip install -e .[test]
```

Notes: `pytest` is the test runner; `hatch` is the recommended managed-dependency path; direct `pytest` requires installing `test` extras first (README.md:226-256). The chunk truncates the pytest-direct section after `pip install -e .[test]` (README.md:256), so remaining test instructions were cut instead of guessed.

**Covers:** README (`README.md:7-256`), repo macro-component layout (`.github/`, `.hooks/`, `cli/`, `client/`, `config_portal/`, `docs/`, `evaluation/`, `examples/`, `preset/`, `scripts/`, `src/`, `templates/`, `tests/`, `THIRD_PARTY_LICENSES/`, `top-level-files/` per README.md:260-274)
