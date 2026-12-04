[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** CrewAI is an open-source Python framework for production-ready multi-agent workflows that pairs autonomous role-based Crews with precise event-driven Flows, plus install/scaffold tooling and a commercial AMP control plane.
## Key points
- CrewAI is "an open-source Python framework with high-level abstractions and low-level APIs for building production-ready multi-agent workflows" offering "autonomous agent collaboration through Crews and precise, event-driven control through Flows" (`README.md:9-10`).
- `CrewAI Crews` "optimize for autonomy and collaborative intelligence with role-based AI agents" while `CrewAI Flows` "build event-driven automations that combine precise workflow control, single LLM calls, and native support for Crews" (`README.md:12-13`).
- Crews and Flows are "two powerful, complementary approaches that work seamlessly together", with Crews enabling autonomous decision-making/delegation/specialized roles and Flows providing execution-path control, state management, Python integration, and conditional branching (`README.md:108-122`).
- The commercial CrewAI AMP Suite adds "managed deployment, observability, governance, security, and enterprise support" around the framework, with a free-to-try Crew Control Plane (`README.md:22-24`).
- AI coding agents are taught CrewAI via four auto-activating skills (`getting-started`, `design-agent`, `design-task`, `ask-docs`) installed with `/plugin marketplace add crewAIInc/skills` + `/plugin install crewai-skills@crewai-plugins` + `/reload-plugins` for Claude Code or `npx skills add crewaiinc/skills` for Cursor/Codex/Windsurf (`README.md:48-64`).
- Setup requires `Python >=3.10 and <3.14`, installs `uv` then the CLI with `uv tool install crewai` (verify with `uv tool list`, upgrade with `uv tool install crewai --upgrade`), and scaffolds a JSON-first crew with `crewai create crew <project_name>` (or `--classic` for the older Python/YAML scaffold) (`README.md:141-234`).
- The repo decomposes into five macro components: `.github/`, `docs/`, `lib/`, `scripts/`, `top-level-files/` (`README.md:243-249`).
---
## Crews and Flows positioning
CrewAI's core positioning, verbatim (`README.md:9-13`):

```text
CrewAI is an open-source Python framework with high-level abstractions and low-level APIs for building production-ready multi-agent workflows.
It gives developers autonomous agent collaboration through Crews and precise, event-driven control through Flows.
- CrewAI Crews: Optimize for autonomy and collaborative intelligence with role-based AI agents.
- CrewAI Flows: Build event-driven automations that combine precise workflow control, single LLM calls, and native support for Crews.
```

Complementary behavior, verbatim (`README.md:110-122`):

- Crews: "Teams of AI agents with true autonomy and agency, working together to accomplish complex tasks through role-based collaboration" — "natural, autonomous decision-making between agents", "dynamic task delegation and collaboration", "specialized roles with defined goals and expertise", "flexible problem-solving approaches" (`README.md:110-115`).
- Flows: "Production-ready, event-driven workflows that deliver precise control over complex automations" — "fine-grained control over execution paths", "secure, consistent state management between tasks", "clean integration of AI agents with production Python code", "conditional branching for complex business logic" (`README.md:117-122`).
- Combined payoff: "build complex, production-grade applications", "balance autonomy with precise control", "handle sophisticated real-world scenarios", "maintain clean, maintainable code structure" (`README.md:124-129`).

**Covers:** `README.md:9-16`, `README.md:106-130`

## AMP Suite and Control Plane
For organizations needing "a commercial control plane around CrewAI", the AMP Suite "adds managed deployment, observability, governance, security, and enterprise support" (`README.md:22-24`).

Crew Control Plane key features, verbatim (`README.md:30-36`):

- "Tracing & Observability: Monitor and track your AI agents and workflows in real-time, including metrics, logs, and traces."
- "Unified Control Plane: A centralized platform for managing, monitoring, and scaling your AI agents and workflows."
- "Seamless Integrations: Easily connect with existing enterprise systems, data sources, and cloud infrastructure."
- "Advanced Security: Built-in robust security and compliance measures ensuring safe deployment and management."
- "Actionable Insights: Real-time analytics and reporting to optimize performance and decision-making."
- "24/7 Support: Dedicated enterprise support to ensure uninterrupted operation and quick resolution of issues."
- "On-premise and Cloud Deployment Options: Deploy CrewAI AMP on-premise or in the cloud, depending on your security and compliance requirements."

**Covers:** `README.md:20-39`

## Build with AI skills
Install commands, verbatim (`README.md:48-64`):

```shell
/plugin marketplace add crewAIInc/skills
/plugin install crewai-skills@crewai-plugins
/reload-plugins
```

```shell
npx skills add crewaiinc/skills
```

| Skill | When it runs |
|-------|--------------|
| `getting-started` | Scaffolding new projects, choosing between `LLM.call()` / `Agent` / `Crew` / `Flow`, wiring `crew.jsonc` / `main.py` (`README.md:57`) |
| `design-agent` | Configuring agents — role, goal, backstory, tools, LLMs, memory, guardrails (`README.md:58`) |
| `design-task` | Writing task descriptions, dependencies, structured output (`output_pydantic`, `output_json`), human review (`README.md:59`) |
| `ask-docs` | Querying the live CrewAI docs MCP server for up-to-date API details (`README.md:60`) |

**Covers:** `README.md:45-67`

## Why CrewAI
Claim, verbatim (`README.md:77-85`):

- "Purpose-built architecture: Designed specifically for agent orchestration, with a lightweight Python core and clean primitives for real-world automation." (`README.md:79`)
- "High Performance: Optimized for speed and minimal resource usage, enabling faster execution." (`README.md:80`)
- "Flexible Low-Level Customization: Complete freedom to customize everything from workflows and system architecture to agent behaviors, internal prompts, and execution logic." (`README.md:81`)
- "Ideal for Every Use Case: Proven effective for simple tasks, complex workflows, and production-grade automation." (`README.md:82`)
- "Robust Community: Backed by a rapidly growing community of over 100,000 certified developers offering comprehensive support and resources." (`README.md:83`)

**Covers:** `README.md:71-85`

## Installation
Prerequisite, verbatim (`README.md:141-144`):

```bash
python3 --version
```

Requirement: `Python >=3.10 and <3.14` (`README.md:141`).

| Step | Command | Notes |
|---|---|---|
| Install `uv` (macOS/Linux) | `curl -LsSf https://astral.sh/uv/install.sh \| sh` (or `wget -qO- https://astral.sh/uv/install.sh \| sh` without `curl`) | (`README.md:149-159`) |
| Install `uv` (Windows) | `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 \| iex"` | (`README.md:161-164`) |
| Install CLI | `uv tool install crewai` | Fix `PATH` warning with `uv tool update-shell` (`README.md:169-179`) |
| Verify | `uv tool list` | Expect `crewai v0.102.0` + `- crewai` (`README.md:183-194`) |
| Upgrade global CLI | `uv tool install crewai --upgrade` | Upgrades only the global CLI tool, not a project's venv version (`README.md:196-202`) |

Learning resources in chunk: "Multi AI Agent Systems with CrewAI" (fundamentals) and "Practical Multi AI Agents and Advanced Use Cases" (advanced implementations) (`README.md:99-102`); full walkthrough "lives in the installation guide" (`README.md:135`).

**Covers:** `README.md:89-103`, `README.md:133-203`

## Crew scaffolding
JSON-first scaffold, verbatim (`README.md:208-228`):

```shell
crewai create crew <project_name>
```

```
my_project/
├── .gitignore
├── .env
├── agents/
│   └── researcher.jsonc
├── crew.jsonc
├── knowledge/
├── pyproject.toml
├── README.md
├── skills/
└── tools/
```

Behavior: "`crewai create crew` creates a JSON-first crew project. Agents live in `agents/*.jsonc`, tasks and crew-level settings live in `crew.jsonc`, and `crewai run` loads that JSON definition directly." (`README.md:208`); classic Python/YAML scaffold (`crew.py`, `config/agents.yaml`, `config/tasks.yaml`) via `crewai create crew <project_name> --classic` (`README.md:230-234`).

Customization section is truncated in the chunk at "`Modif`" (`README.md:238-241`): the visible head says "To customize your project, you can:" with bullets "Modify `agents/*.jsonc` to define each agent's role, goal, backstory, LLM, tools, and behavior." before the cutoff, so remaining bullets were not captured and are not guessed here.

**Covers:** `README.md:206-241`

## Macro components
Chunk's component map, verbatim (`README.md:243-249`):

```text
- .github/
- docs/
- lib/
- scripts/
- top-level-files/
```

**Covers:** `README.md:243-249`
