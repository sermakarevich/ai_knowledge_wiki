PDF: https://github.com/google/adk-python (no source.pdf; see repo URL)
# google/adk-python
Source: https://github.com/google/adk-python
Kind: repo
Fetched: 2026-10-10T05:08:46.468400+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/2026-10-10
Topic: multi_agent_systems

# google/adk-python

Commit: 15486dbb2ac26284f4384857acc0d4002f4e4fc4

## README

# Agent Development Kit (ADK) 2.0

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![PyPI version](https://img.shields.io/pypi/v/google-adk.svg)](https://pypi.org/project/google-adk/)
[![Python versions](https://img.shields.io/pypi/pyversions/google-adk.svg)](https://pypi.org/project/google-adk/)
[![PyPI downloads](https://static.pepy.tech/badge/google-adk/month)](https://pepy.tech/project/google-adk)
[![Continuous Integration](https://github.com/google/adk-python/actions/workflows/continuous-integration.yml/badge.svg)](https://github.com/google/adk-python/actions/workflows/continuous-integration.yml)
[![Docs](https://img.shields.io/badge/docs-latest-blue.svg)](https://adk.dev/)
[![r/agentdevelopmentkit](https://img.shields.io/badge/Reddit-r%2Fagentdevelopmentkit-FF4500?style=flat&logo=reddit&logoColor=white)](https://www.reddit.com/r/agentdevelopmentkit/)
<a href="https://codewiki.google/github.com/google/adk-python"><img src="https://www.gstatic.com/_/boq-sdlc-agents-ui/_/r/Mvosg4klCA4.svg" alt="Ask Code Wiki" height="20"></a>

<h2 align="center">
  <img src="https://raw.githubusercontent.com/google/adk-python/main/assets/agent-development-kit.png" width="256"/>
</h2>
<h3 align="center">
  An open-source, code-first Python framework for building, evaluating, and deploying sophisticated AI agents with flexibility and control.
</h3>
<h3 align="center">
  Important Links:
  <a href="https://adk.dev/">Docs</a>,
  <a href="https://github.com/google/adk-recipes">Samples</a> &
  <a href="https://github.com/google/adk-web">ADK Web</a>.
</h3>
<h3 align="center">
  ADK in other languages:
  <a href="https://github.com/google/adk-java">ADK Java</a>,
  <a href="https://github.com/google/adk-kotlin">ADK Kotlin</a>,
  <a href="https://github.com/google/adk-go">ADK Go</a> &
  <a href="https://github.com/google/adk-js">ADK Typescript</a>.
</h3>

Agent Development Kit (ADK) is a flexible and modular framework that applies
software development principles to AI agent creation. It is designed to
simplify building, deploying, and orchestrating agent workflows, from simple
tasks to complex systems. While optimized for Gemini, ADK is model-agnostic,
deployment-agnostic, and compatible with other frameworks.



## ✨ Key Features

- **Workflow Runtime**: A graph-based execution engine for composing
  deterministic execution flows for agentic apps, with support for routing,
  fan-out/fan-in, loops, retry, state management, dynamic nodes,
  human-in-the-loop, and nested workflows.

- **Task API**: Structured agent-to-agent delegation with multi-turn task
  mode, single-turn controlled output, mixed delegation patterns,
  human-in-the-loop, and task agents as workflow nodes.

- **Modular Multi-Agent Systems**: Design scalable applications by composing
  multiple specialized agents into flexible hierarchies.

- **Rich Tool Ecosystem**: Utilize pre-built tools, custom functions,
  OpenAPI specs, MCP tools or integrate existing tools to give agents diverse
  capabilities, all for tight integration with the Google ecosystem.

- **Code-First Development**: Define agent logic, tools, and orchestration
  directly in Python for ultimate flexibility, testability, and versioning.

- **Agent Config**: Build agents without code. Check out the
  [Agent Config](https://adk.dev/agents/config/) feature.

- **Tool Confirmation**: A [tool confirmation flow (HITL)](https://adk.dev/tools-custom/confirmation/) that can guard tool execution with explicit confirmation and custom input.

- **Deploy Anywhere**: Easily containerize and deploy agents on Cloud Run or
  scale seamlessly with Vertex AI Agent Engine.



### Stable Release (Recommended)

You can install the latest stable version of ADK using `pip`:

```bash
pip install google-adk
```

**Requirements:** Python 3.11+.

For transitive dependency protection, we recommend to install with our companion
constraints files (for python 3.11 to 3.14).

Choose the constraints file matching your Python version:

```bash


# For example, for Python 3.11
curl -o constraints-3.11.txt https://raw.githubusercontent.com/google/adk-python/main/constraints-3.11.txt
pip install google-adk -c constraints-3.11.txt
rm constraints-3.11.txt
```

To install optional integrations, you can use the following command:

```bash
pip install "google-adk[extensions]"
```

The release cadence is roughly bi-weekly.



### Development Version

Bug fixes and new features are merged into the main branch on GitHub first. If you need access to changes that haven't been included in an official PyPI release yet, you can install directly from the main branch:

```bash
pip install git+https://github.com/google/adk-python.git@main
```

Note: The development version is built directly from the latest code commits. While it includes the newest fixes and features, it may also contain experimental changes or bugs not present in the stable release. Use it primarily for testing upcoming changes or accessing critical fixes before they are officially released.



## Quick Start

> **Beginner Note:** ADK applications are built using two main classes:
> **`Agent`** (defines an AI's instructions, tools, and behavior) and
> **`Workflow`** (orchestrates agents and tasks in a graph-based flow).



### Agent

```python
from google.adk import Agent

root_agent = Agent(
    name="greeting_agent",
    model="gemini-3.5-flash",
    instruction="You are a helpful assistant. Greet the user warmly.",
)
```



### Workflow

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



### Run Locally

```bash


# Interactive CLI
adk run path/to/my_agent



# Web UI (supports multi-agent directories or pointing directly to a single agent folder)
adk web path/to/agents_dir
```



### Development UI

A built-in development UI to help you test, evaluate, debug, and showcase your agent(s).

[![ADK Web UI](https://raw.githubusercontent.com/google/adk-python/main/assets/adk-web-dev-ui.png)](https://youtu.be/TEjqk0eeNy8)

[![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch%20ADK%20Web%20Demo-FF0000?style=flat&logo=youtube&logoColor=white)](https://youtu.be/TEjqk0eeNy8)



### Evaluate Agents

Run the bundled evaluation sample from the repo root:

```bash
adk eval \
    contributing/samples/evaluation/home_automation_agent \
    contributing/samples/evaluation/basic_criteria/home_automation.evalset.json \
    --config_file_path contributing/samples/evaluation/basic_criteria/eval_config.json
```



### 🚀 Deployment Options

Deploying the Agent Locally with Docker Container:

```bash
adk deploy docker --with_ui <agent-folder>
```

Deploying the Agent in Google Cloud (Cloud Run)

```bash
adk deploy cloud_run --with_ui <agent-folder>
```

You may set the following environment variables in adk command, or in a .env file instead.

```bash
adk deploy cloud_run --with_ui --env GOOGLE_GENAI_USE_ENTERPRISE=1 <agent-folder>
```



## 📚 Documentation

- **Getting Started**: https://adk.dev/
- **Guides**: See
  [`docs/guides/`](https://github.com/google/adk-python/tree/main/docs/guides)
  for task-oriented walkthroughs of agents, tools, events, plugins, and
  workflows.
- **Samples**: See
  [`contributing/samples/`](https://github.com/google/adk-python/tree/main/contributing/samples)
  for runnable example agents.



## Community Repo

We have the [adk-python-community repo](https://github.com/google/adk-python-community) that is home to a growing ecosystem of community-contributed tools, third-party
service integrations, and deployment scripts that extend the core capabilities
of the ADK.



## Vibe Coding

If you want to develop an agent via vibe coding the [llms.txt](https://adk.dev/llms.txt) and the [llms-full.txt](https://adk.dev/llms-full.txt) published on the ADK documentation site can be used as context to an LLM. While the former one is a summarized one and the latter one has the full information in case your LLM has a big enough context window.



## Community Events

- [Completed] ADK's 1st community meeting on Wednesday, October 15, 2025. Remember to [join our group](https://groups.google.com/g/adk-community) to get access to the [recording](https://drive.google.com/file/d/1rpXDq5NSH8-MyMeYI6_5pZ3Lhn0X9BQf/view), and [deck](https://docs.google.com/presentation/d/1_b8LG4xaiadbUUDzyNiapSFyxanc9ZgFdw7JQ6zmZ9Q/edit?slide=id.g384e60cdaca_0_658&resourcekey=0-tjFFv0VBQhpXBPCkZr0NOg#slide=id.g384e60cdaca_0_658).

## pyproject.toml

```
[build-system]
build-backend = "flit_core.buildapi"
# Build system specify which backend is used to build/install the project (flit,
# poetry, setuptools,...). All backends are supported by `pip install`
requires = [ "flit-core>=3.8,<4" ]

[project]
# Project metadata. Available keys are documented at:
# https://packaging.python.org/en/latest/specifications/declaring-project-metadata
name = "google-adk"
description = "Agent Development Kit"
readme = "README.md"
license = { file = "LICENSE" }
authors = [ { name = "Google LLC", email = "googleapis-packages@google.com" } ]
requires-python = ">=3.11"
classifiers = [
  "Intended Audience :: Developers",
  "Intended Audience :: Science/Research",
  "License :: OSI Approved :: Apache Software License",
  "Operating System :: OS Independent",
  "Programming Language :: Python",
  "Programming Language :: Python :: 3 :: Only",
  "Programming Language :: Python :: 3.11",
  "Programming Language :: Python :: 3.12",
  "Programming Language :: Python :: 3.13",
  "Programming Language :: Python :: 3.14",
  "Topic :: Software Development :: Libraries :: Python Modules",
  # List of https://pypi.org/classifiers/
  "Typing :: Typed",
]
dynamic = [ "version" ]
dependencies = [
  "aiosqlite>=0.21",
  "authlib>=1.6.6,<2",
  "click>=8.1.8,<9",
  "cryptography>=42",
  "fastapi>=0.133,<1",
  "google-auth[pyopenssl]>=2.47",
  "google-genai>=2.19,<3",
  "graphviz>=0.20.2,<1",
  "httpx>=0.27,<1",
  "jsonschema>=4.23,<5",
  "opentelemetry-api>=1.39,<=1.42.1",
  "opentelemetry-sdk>=1.39,<=1.42.1",
  "packaging>=21",
  "pydantic>=2.12,<3",
  "python-dotenv>=1,<2",
  "python-multipart>=0.0.9,<1",
  "pyyaml>=6.0.2,<7",
  "requests>=2.32.4,<3",
  "starlette>=1.3.1,<2",
  "tenacity>=9,<10",
  "typing-extensions>=4.5,<5",
  "uvicorn>=0.34,<1",
  "watchdog>=6,<7",
  "websockets>=15.0.1,<16",
]
optional-dependencies.a2a = [
  "a2a-sdk[http-server]>=0.3.4,<2",
]
optional-dependencies.agent-identity = [
  "google-cloud-agentidentitycredentials>=0.1,<0.2",
  "google-cloud-iamconnectorcredentials>=0.1,<0.2",
]
# Union of every extra that unlocks a runtime feature. Excludes benchmark,
# community, dev, docs and test, which exist to build, test or document ADK
# itself.
optional-dependencies.all = [
  "a2a-sdk[http-server]>=0.3.4,<2",
  "aiohttp!=3.14.2",
  "anthropic>=0.78",
  "anyio>=4.9,<5",
  "beautifulsoup4>=3.2.2",
  "crewai[tools]; python_version>='3.11' and python_version<'3.12'", # chromadb/pypika fail on 3.12+
  "daytona>=0.191",
  "docker>=7",
  "e2b>=2,<3",
  "elevenlabs>=2.22.1,<3",
  "gepa>=0.1",
  "google-antigravity>=0.1.7,<0.2",
  "google-api-python-client>=2.157,<3",
  "google-cloud-agentidentitycredentials>=0.1,<0.2",
  # Keep this range identical to google-cloud-aiplatform below. Both
  # distributions install the top-level `agentplatform` package and share 63
  # files, so whichever lands last owns them; holding the pair to one release
  # is what keeps that from mattering. PEP 508 cannot say "same version as
  # that other distribution", so uv.lock and the constraints files are what
  # actually pin them together -- this comment is why not to let them drift.
  "google-cloud-agentplatform[agent_engines]>=2.2,<3",
  # Still needed alongside agentplatform for the Evaluation SDK, which stays
  # on the GAPIC-backed `vertexai` surface. The deprecated Code Interpreter
  # executor needs this distribution too, but no extra declares it for that
  # purpose: it is on its way out, so VertexAiCodeExecutor tells the caller to
  # install it directly rather than widening an extra to carry it.
  "google-cloud-aiplatform[evaluation]>=2.2,<3",
  "google-cloud-bigquery>=2.2",
  "google-cloud-bigquery-storage>=2",
  "google-cloud-bigtable>=2.39.1",
  "google-cloud-dataplex>=1.7,<3",
  "google-cloud-discoveryengine>=0.13.12,<0.14",
  "google-cloud-eventarc-publishing>=0.10,<1",
  "google-cloud-firestore>=2.11,<3",
  "google-cloud-iamconnectorcredentials>=0.1,<0.2",
  "google-cloud-kms>=3,<4",
  "google-cloud-modelarmor>=0.7,<1",
  "google-cloud-parametermanager>=0.4,<1",
  "google-cloud-pubsub>=2,<3",
  "google-cloud-resource-manager>=1.12,<2",
  "google-cloud-secret-manager>=2.22,<3",
  "google-cloud-spanner>=3.64,<4",
  "google-cloud-speech>=2.30,<3",
  "google-cloud-storage>=2.18,<4",
  "google-cloud-texttospeech>=2.37",
  "jinja2>=3.1.4,<4",
  "k8s-agent-sandbox>=0.1.1.post3",
  "kubernetes>=29",
  "langgraph>=1.0.10,<2",
  "langgraph-checkpoint>=4.1.1,<5",
  "litellm>=1.84",
  "livekit>=1,<2",
  "livekit-api>=1,<2",
  "llama-index-embeddings-google-genai>=0.3",
  "llama-index-readers-file>=0.4",
  "lxml>=5.3",
  "mcp>=1.24,<3",
  "nltk!=3.10.1",
  "oci>=2.126",
  "openai>=2.20,<3",
  "openpyxl>=3.1.5,<4",
  "opensandbox>=0.1.15,<0.2",
  "opentelemetry-exporter-gcp-logging>=1.9.0a0,<=1.12.0a0",
  "opentelemetry-exporter-gcp-monitoring>=1.9.0a0,<2",
  "opentelemetry-exporter-gcp-trace>=1.9,<2",
  "opentelemetry-exporter-otlp-proto-http>=1.36",
  "opentelemetry-instrumentation-google-genai>=0.7b1,<1",
  "opentelemetry-instrumentation-grpc>=0.43b0,<1",
  "opentelemetry-instrumentation-httpx>=0.54b0,<1",
  "opentelemetry-resourcedetector-gcp>=1.9.0a0,<2",
  "pandas>=2.2.3",
  "pillow>=10.3",
  "protobuf>=6",
  "pyarrow>=14",
  "pymongo>=4.9,<5",
  "pypika>=0.50",
  "python-dateutil>=2.9.0.post0,<3",
  "redis>=4.2",
  "rouge-score>=0.1.2",
  "slack-bolt>=1.22",
  "sqlalchemy[asyncio]>=2,<3",
  "sqlalchemy-spanner>=1.14",
  "tabulate>=0.9",
  "toolbox-adk>=1,<2",
  "xlrd>=2,<3",
]
optional-dependencies.antigravity = [
  "google-antigravity>=0.1.7,<0.2",
  "protobuf>=6",
]
optional-dependencies.benchmark = [
  "google-benchmark>=1.9",
]
# Everything BigQueryAgentAnalyticsPlugin needs. Separate from gcp because
# pyarrow is a third of that extra's install size and only this plugin uses it.
optional-dependencies.bigquery-analytics = [
  "google-cloud-bigquery>=2.2",
  "google-cloud-bigquery-storage>=2",
  "google-cloud-storage>=2.18,<4",
  "pyarrow>=14",
]
optional-dependencies.community = [
  "google-adk-community",
]
optional-dependencies.daytona = [
  "daytona>=0.191", # For DaytonaEnvironment remote sandbox.
]
optional-dependencies.db = [
  "sqlalchemy[asyncio]>=2,<3",
  "sqlalchemy-spanner>=1.14",
]
optional-dependencies.dev = [
  "codespell[toml]==2.4.2",
  "flit>=3.10",
  # Lint tools used by scripts/run_precommit_checks.sh (which runs them directly,
  # without the pre-commit framework). Formatters that rewrite files are pinned
  # to the exact versions in .pre-commit-config.yaml so local runs produce
  # byte-identical output to CI.
  "isort==8.0.1",
  "mdformat==0.7.22",
  "mdformat-gfm",
  "mypy>=1.15",
  "pre-commit>=4",
  "pre-commit-hooks==4.6",
  "pyink==25.12",
  "pylint>=2.6",
  "pyproject-fmt==2.24",
  "ruff==0.15.17",
  "tox>=4.23.2",
  "tox-uv>=1.33.2",
]
optional-dependencies.docs = [
  "autodoc-pydantic",
  "furo",
  "myst-parser",
  "sphinx<9",
  "sphinx-autodoc-typehints",
  "sphinx-click",
  "sphinx-rtd-theme",
]
optional-dependencies.e2b = [
  "e2b>=2,<3", # For E2BEnvironment remote sandbox.
]
optional-dependencies.elevenlabs = [
  "elevenlabs>=2.22.1,<3", # 2.22.1 added RealtimeEvents.COMMITTED_TRANSCRIPT.
]
optional-dependencies.eval = [
  "gepa>=0.1",
  "google-cloud-aiplatform[evaluation]>=2.2,<3",
  "google-cloud-texttospeech>=2.37",
  "jinja2>=3.1.4,<4",                            # For eval template rendering
  "nltk!=3.10.1",                                # Transitive via rouge-score; 3.10.1's import hook breaks any venv living inside the working directory (reverted upstream in nltk/nltk#3732).
  "openpyxl>=3.1.5,<4",
  "pandas>=2.2.3",
  "rouge-score>=0.1.2",
  "tabulate>=0.9",
  "xlrd>=2,<3",
]
optional-dependencies.extensions = [
  "anthropic>=0.78",                                                 # For anthropic model support; 0.78 introduced ThinkingConfigAdaptiveParam (required for Claude Opus 4.7).
  "beautifulsoup4>=3.2.2",                                           # For load_web_page tool.
  "crew

... (truncated, 10765 more characters)
```

## Top-level layout

- .agents/ (dir, 62 files, ~8200 lines)
- .gemini/ (dir, 1 files, ~3 lines)
- .github/ (dir, 25 files, ~2486 lines)
- .gitignore (~123 lines)
- .pre-commit-config.yaml (~101 lines)
- AGENTS.md (~30 lines)
- assets/ (dir, 3 files, ~0 lines)
- CHANGELOG.md (~4036 lines)
- constraints-3.11.txt (~2325 lines)
- constraints-3.12.txt (~2008 lines)
- constraints-3.13.txt (~1988 lines)
- constraints-3.14.txt (~1988 lines)
- contributing/ (dir, 853 files, ~76525 lines)
- CONTRIBUTING.md (~301 lines)
- docs/ (dir, 79 files, ~17031 lines)
- LICENSE (~202 lines)
- llms-full.txt (~11 lines)
- llms.txt (~11 lines)
- pylintrc (~400 lines)
- pyproject.toml (~483 lines)
- README.md (~236 lines)
- scripts/ (dir, 10 files, ~2929 lines)
- src/ (dir, 951 files, ~242599 lines)
- tests/ (dir, 923 files, ~467222 lines)
- tox.ini (~10 lines)

