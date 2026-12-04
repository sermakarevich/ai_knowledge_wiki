[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level Files
**In one sentence:** The repo root defines how Swarms is configured, installed, documented, and ignored — env template, dependency pins, contributor guides, packaging citation, and runnable entry example.
## Key points
- `.env.example` declares the full runtime configuration surface: `WORKSPACE_DIR`, `SWARMS_VERBOSE_GLOBAL`, `SWARMS_TELEMETRY_ON`, model keys, tool keys, and Azure settings (`.env.example:1-64`).
- `requirements.txt` pins the runtime stack on `litellm==1.76.1`, `pydantic==2.12.5`, `mcp>=1.28.1,<3.0.0`, plus `loguru`, `networkx`, `httpx`, and OpenTelemetry exporters (`requirements.txt:1-18`).
- `example.py` is the minimal runnable entry: `load_dotenv()` plus a single `Agent(agent_name="Quantitative-Trading-Agent", model_name="gpt-5.4", max_loops=1)` invoked via `agent.run(task=...)` (`example.py:1-37`).
- `CLAUDE.md` is the authoritative contributor/agent guide covering install, project layout, `Agent` params, memory, tools, streaming, and all multi-agent structures (`CLAUDE.md:1-420`, truncated).
- `SKILL.md` codifies golden rules — top-level imports, unique `agent_name`, `max_loops=1` default, `tools=None` not `[]`, and never combining `streaming_on` with `streaming_callback` (`SKILL.md:1-20`, truncated).
- `README_zh.md` is the Chinese mirror of the project README with pip/uv/poetry/source install paths, env setup, first-agent and first-swarm snippets, and the architecture table (`README_zh.md:1-378`, truncated).
- `.gitignore` excludes secrets and runtime state (`.env`, `.venv/`, `agent_workspace`, `*_state.json`, `conversations/`, `logs`) plus Python/build/IDE artefacts (`.gitignore:1-20`).
- `CITATION.cff` (`cff-version: 1.2.0`, `version: "7.8.6"`) and `SECURITY.md` give the citation metadata and the vulnerability reporting path `kye@swarms.world` (`CITATION.cff:1-12`, `SECURITY.md:25-31`).
---
## .env.example — Runtime Configuration Template
Framework, telemetry, model-provider, tool-provider, and cloud settings with empty-string defaults:

```
# Framework Configuration
WORKSPACE_DIR="agent_workspace"
SWARMS_VERBOSE_GLOBAL="False"
SWARMS_API_KEY=""
# Telemetry is ON by default. Set to false/0/no/off to opt out.
SWARMS_TELEMETRY_ON="true"
```

| Group | Variables |
|---|---|
| Framework | `WORKSPACE_DIR`, `SWARMS_VERBOSE_GLOBAL`, `SWARMS_API_KEY`, `SWARMS_TELEMETRY_ON`, `SWARMS_OUTPUT_FORMATTING_MARKDOWN_ENABLED` (`.env.example:1-4`, `.env.example:64`) |
| Model providers | `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `HUGGINGFACE_TOKEN`, `GROQ_API_KEY`, `PPLX_API_KEY`, `AI21_API_KEY` (`.env.example:19-38`) |
| Tool providers | `BING_BROWSER_API`, `BRAVESEARCH_API_KEY`, `TAVILY_API_KEY`, `YOU_API_KEY`, `EXA_API_KEY`, `MULTION_API_KEY`, `HCP_APP_ID` (`.env.example:40-53`) |
| Azure OpenAI | `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, `OPENAI_API_VERSION`, `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_AD_TOKEN` (`.env.example:55-61`) |

`CLAUDE.md` setup mirrors this: `export OPENAI_API_KEY="sk-..."`, `export ANTHROPIC_API_KEY="sk-ant-..."`, `export GROQ_API_KEY="..."`, `export WORKSPACE_DIR="agent_workspace"` (`CLAUDE.md:14-24`).

## requirements.txt — Pinned Dependencies
```
asyncio>=3.4.3,<5.0
toml
loguru
pydantic==2.12.5
tenacity
rich
psutil
python-dotenv
PyYAML
networkx
httpx
requests
litellm==1.76.1
mcp>=1.28.1,<3.0.0
schedule
opentelemetry-sdk
opentelemetry-exporter-otlp-proto-http
```
(`requirements.txt:1-18`). Load-bearing pins are `pydantic==2.12.5`, `litellm==1.76.1`, and `mcp>=1.28.1,<3.0.0` (`requirements.txt:5-15`).

## example.py — Minimal Runnable Agent
```python
from dotenv import load_dotenv
from swarms.structs.agent import Agent
load_dotenv()
agent = Agent(
    agent_name="Quantitative-Trading-Agent",
    agent_description="Advanced quantitative trading and algorithmic analysis agent",
    system_prompt=system_prompt,
    model_name="gpt-5.4",
    max_loops=1,
    top_p=None,
    temperature=None,
    reasoning_effort=None,
    persistent_memory=False,
)
out = agent.run(
    task="Analyze the best semiconductor ETFs and provide a detailed comparison. Include metrics such as performance, expense ratio, holdings, and any notable strategies.",
)
print(out)
```
(`example.py:1-37`). Exact parameter names: `agent_name`, `agent_description`, `system_prompt`, `model_name`, `max_loops`, `top_p`, `temperature`, `reasoning_effort`, `persistent_memory`, then `agent.run(task=...)` (`example.py:20-32`).

## CLAUDE.md — Framework Guide for Contributors and Agents
Truncated in chunk after ~420 lines; visible portion covers (`CLAUDE.md:1-420`):

- Install: `pip install swarms`; all imports from top-level `swarms` (`Agent`, `SequentialWorkflow`, `ConcurrentWorkflow`, `AgentRearrange`, `GraphWorkflow`, `SwarmRouter`, `MixtureOfAgents`, `HierarchicalSwarm`, `GroupChat`, `MajorityVoting`) (`CLAUDE.md:8-40`).
- Project layout: `swarms/structs/` (61 files: `agent.py`, `conversation.py`, `sequential_workflow.py`, `concurrent_workflow.py`, `agent_rearrange.py`, `graph_workflow.py`, `swarm_router.py`, plus `tools/` and `utils/`), `examples/` (586 runnable examples), `v12_examples/` (`CLAUDE.md:43-78`).
- `Agent` constructor table: `agent_name` (default `"swarm-worker-01"`), `model_name` (default `"gpt-5.4"`), `max_loops` (default `1`, `"auto"` = autonomous), `tools`, `streaming_on`, `interactive`, `context_length`, `context_compression` (default `True`), `persistent_memory` (default `False`), `temperature`, `max_tokens`, `reasoning_effort`, `thinking_tokens`, `output_type`, `mcp_url`, `handoffs`, `plan_enabled`, `autosave` (`CLAUDE.md:100-124`).
- Autonomous loop (`max_loops="auto"`): plan→execute→reflect with auto `think` and `grep` tools (`CLAUDE.md:125-140`).
- Memory: `persistent_memory=True` reads `{workspace}/agents/{agent_name}/MEMORY.md` on startup and appends each response; `context_compression=True` fires at 90% of `context_length`; `Conversation.compact(summary=...)` archives then collapses history (`CLAUDE.md:175-238`).
- Tools: any documented Python function becomes a tool; `AgentRearrange` flow DSL uses `->` (sequential) and `,` (parallel), e.g. `flow="Planner -> Coder -> Reviewer, Tester"`, where every name in `flow` must match an agent (`CLAUDE.md:242-416`).

## SKILL.md — Agent Skill Contract (v14.0.0)
Truncated in chunk after ~345 lines; visible portion covers (`SKILL.md:1-345`):

```
---
name: swarms
description: Build agents and multi-agent systems with the Swarms framework — the Agent class, tools, autonomous loops, memory, and the 15+ multi-agent architectures (SequentialWorkflow, ConcurrentWorkflow, GraphWorkflow, HierarchicalSwarm, SwarmRouter, and more). Use whenever writing, reviewing, or debugging code that imports `swarms`.
---
```

Golden rules (`SKILL.md:10-18`):
1. Import from top level (`from swarms import Agent`), except `PlannerWorkerSwarm`.
2. Every agent needs a unique `agent_name`.
3. Default to `max_loops=1`; `"auto"` only for open-ended work.
4. Pass `tools=None`, not `tools=[]`.
5. Check `examples/` first.
6. Never set `streaming_on=True` and `streaming_callback` together.

Key signatures preserved verbatim: `Agent.run` is `run(task=None, img=None, imgs=None, correct_answer=None, streaming_callback=None, n=1)`; `output_type` options include `"str"`, `"list"`, `"dict"`, `"json"`, `"yaml"`, `"final"`, `"last"`, `"all"`, `"basemodel"`, `"str-all-except-first"`, `"dict-all-except-first"`, `"dict-final"`, `"list-final"` (`SKILL.md:84-96`); autonomous built-ins span planning (`create_plan`, `think`, `subtask_done`, `complete_task`, `respond_to_user`), files (`create_file`, `update_file`, `read_file`, `list_directory`, `delete_file`), system (`run_bash`, `grep`), and delegation (`create_sub_agent`, `assign_task`, `check_sub_agent_status`, `cancel_sub_agent_tasks`), restrictable via `selected_tools` (`SKILL.md:191-223`).

## README_zh.md — Chinese Project README
Truncated in chunk after ~378 lines; visible portion covers (`README_zh.md:1-378`):

- Install paths: `pip3 install -U swarms`, `uv pip install swarms`, `poetry add swarms`, and `git clone https://github.com/kyegomez/swarms.git` + `pip install -r requirements.txt` (`README_zh.md:22-51`).
- Env setup: `OPENAI_API_KEY=""`, `WORKSPACE_DIR="agent_workspace"`, `ANTHROPIC_API_KEY=""`, `GROQ_API_KEY=""` (`README_zh.md:59-64`).
- First agent (`Agent(model_name="gpt-5.4", max_loops="auto", interactive=True, temperature=None)`) and autonomous variant with `autosave=True, verbose=True` (`README_zh.md:71-113`).
- MCP client (`mcp_url="https://mcp.deepwiki.com/mcp"`) and `MCPDeployer(researcher, api_keys=["sk-local-dev"], port=8000).run()` serving `http://127.0.0.1:8000/mcp` (`README_zh.md:128-164`).
- Architecture table: `SequentialWorkflow`, `ConcurrentWorkflow`, `AgentRearrange`, `GraphWorkflow`, `MixtureOfAgents (MoA)`, `GroupChat`, `ForestSwarm`, `HierarchicalSwarm`, `HeavySwarm`, `SwarmRouter` with use-case column (`README_zh.md:128-141` in table section).

## .gitignore — Excluded State and Artefacts
Secrets and environments first: `__pycache__/`, `.venv/`, `.env` (`.gitignore:1-4`); runtime state: `agent_workspace`, `conversations/`, `logs`, `json_logs`, `*_state.json` (e.g. `Financial-Analysis-Agent_state.json`, `swarm-worker-01_state.json`), `artifacts_*`, `databases`, `chroma` (`.gitignore:9-68`). Standard Python ignores follow: `*.py[cod]`, `*.so`, `build/`, `dist/`, `*.egg-info/`, `.pytest_cache/`, `.coverage*`, plus editor caches (`.vscode/settings.json`, `.DS_Store`) and user skill dirs (`/skills/`, `/my_skills/`, `/custom_skills/`, `/*_skills/` with `!example_skills/` exception) (`.gitignore:145-371`).

## CITATION.cff and SECURITY.md — Citation and Security Policy
```yaml
cff-version: 1.2.0
message: "If you use this software, please cite it using the following metadata."
title: "swarms"
version: "7.8.6"
url: "https://github.com/kyegomez/swarms"
date-released: "2023-05-11"
authors:
  - family-names: Gomez
    given-names: Kye
    email: "kye@swarms.world"
    affiliation: "The Galactic Swarm Corporation"
```
(`CITATION.cff:1-12`). `SECURITY.md` lists controls (environment variables, no-telemetry claim, encryption, authentication, dependency security, logging/monitoring) and directs vulnerability reports with reproduction steps to `kye@swarms.world` with 24-hour acknowledgement (`SECURITY.md:1-31`).

**Covers:** `.env.example`, `.gitignore`, `CITATION.cff`, `CLAUDE.md` (truncated), `example.py`, `README_zh.md` (truncated), `requirements.txt`, `SECURITY.md`, `SKILL.md` (truncated)
