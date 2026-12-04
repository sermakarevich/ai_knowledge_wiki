PDF: https://github.com/SolaceLabs/solace-agent-mesh (no local source.pdf; remote only)
# SolaceLabs/solace-agent-mesh
Source: https://github.com/SolaceLabs/solace-agent-mesh
Kind: repo
Fetched: 2026-10-08T10:21:52.556694+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# SolaceLabs/solace-agent-mesh

Commit: f71e744842a66331a7dbb33e5fba8319dc892d12

## README

> ⚠️ **Solace Agent Mesh in Python is now deprecated**
>
> 👋 Thank you to everyone who has built with Solace Agent Mesh! This Python version is now **deprecated** — it's no longer under active development and won't receive new features, bug fixes or security updates.
>
> 🚀 **Check out the new version of Solace Agent Mesh** → https://docs.solace.com/Agent-Mesh/agent-mesh.htm
>
> 🖥️ A free edition of the Solace Agent Mesh desktop app is available: https://solace.com/products/agent-mesh/download
>
> This repository will be archived (read-only) but stays available for reference, so your existing links and installs keep working.

<p align="center">
  <img src="https://raw.githubusercontent.com/SolaceLabs/solace-agent-mesh/refs/heads/main/docs/static/img/logo.png" alt="Solace Agent Mesh Logo" width="100"/>
</p>
<h2 align="center">
  Solace Agent Mesh
</h2>
<h3 align="center">Open-source framework for building event driven multi-agent AI systems</h3>
<h5 align="center">Star ⭐️ this repo to stay updated as we ship new features and improvements.</h5>

<p align="center">
  <a href="https://github.com/SolaceLabs/solace-agent-mesh/blob/main/LICENSE">
    <img src="https://img.shields.io/github/license/SolaceLabs/solace-agent-mesh" alt="License">
  </a>
  <a href="https://pypi.org/project/solace-agent-mesh">
    <img src="https://img.shields.io/pypi/v/solace-agent-mesh.svg" alt="PyPI - Version">
  </a>
  <a href="https://pypi.org/project/solace-agent-mesh">
    <img src="https://img.shields.io/pypi/pyversions/solace-agent-mesh.svg" alt="PyPI - Python Version">
  </a>
  <a href="https://pypi.org/project/solace-agent-mesh">
      <img alt="PyPI - Downloads" src="https://img.shields.io/pypi/dm/solace-agent-mesh?color=00C895">
  </a>
</p>
<p align="center">
  <a href="#-key-features">Key Features</a> •
  <a href="#-quick-start-5-minutes">Quickstart</a> •
  <a href="#️-next-steps">Next Steps</a> •
  <a href="https://solacelabs.github.io/solace-agent-mesh/">Docs</a>
</p>


---

**Solace Agent Mesh** is a framework that supports building AI applications where multiple specialized AI agents work together to solve complex problems. It uses the event messaging of [Solace Platform](https://solace.com) for true scalability and reliability.

With Solace Agent Mesh (SAM), you can create teams of AI agents, each having distinct skills and access to specific tools. For example, you could have a Database Agent that can make SQL queries to fetch data or a MultiModal Agent that can help create images, audio files and reports.

The framework handles the communication between agents automatically, so you can focus on building great AI experiences.

SAM creates a standardized communication layer where AI agents can:
* Delegate tasks to peer agents
* Share data and artifacts
* Connect with diverse user interfaces and external systems
* Execute multi-step workflows with minimal coupling

SAM is built on top of the Solace AI Connector (SAC) which allows Solace Platform Event Brokers to connect to AI models and services and Google's Agent Development Kit (ADK) for AI logic and tool integrations.

<p align="center">
<img src="docs/static/img/Solace_AI_Framework_With_Broker.png" width="640" alt="SAM Architecture Diagram" />
</p>


The result? A fully asynchronous, event-driven and decoupled AI agent architecture ready for production deployment. It is robust, reliable and easy to maintain. 


---



## 🔑 Key Features 
- **[Multi-Agent Event-Driven Architecture](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/getting-started/architecture)** – Agents communicate via the Solace Event Mesh for true scalability
- **[Agent Orchestration](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/components/agents)** – Complex tasks are automatically broken down and delegated by the [Orchestrator](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/components/orchestrator) agent
- **[Flexible Interfaces](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/components/gateways)** – Integrate with REST API, web UI, [Slack](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/developing/tutorials/slack-integration), or build your own integration
- **[Extensible](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/components/plugins)** – Add your own agents, gateways, or services with minimal code
- **[Agent-to-Agent Communication](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/getting-started/architecture)** – Agents can discover and delegate tasks to each other seamlessly using the Agent2Agent (A2A) Protocol
- **[Dynamic Embeds](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/components/builtin-tools/embeds)** – Embed dynamic content like real-time data, calculations and file contents in responses

📚 **Want to know more?** Check out the full Solace Agent Mesh [documentation](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/getting-started/introduction/).

---



## 🚀 Quick Start (5 minutes)

Set up Solace Agent Mesh in just a few steps.



### ⚙️ System Requirements

To run Solace Agent Mesh locally, you'll need:

- **Python 3.10.16 – 3.13.x**
- **pip** (comes with Python)
- **OS**: MacOS, Linux, or Windows (with [WSL](https://learn.microsoft.com/en-us/windows/wsl/))
- **LLM API key** (any major provider or custom endpoint)



### 🎸 Vibe Coding
To quickly setup and customize your Agent Mesh, check out the [Vibe Coding Quickstart Guide](docs/docs/documentation/vibe_coding.md). This guide walks you through the essential steps to get Solace Agent Mesh up and running with minimal effort.



### 💻 Setup Steps

#### 1. Create a directory for a new project
```bash
mkdir my-sam && cd my-sam
```
#### 2. Create and activate a Python virtual environment
```bash
python3 -m venv .venv && source .venv/bin/activate
```
#### 3. Install Solace Agent Mesh (SAM)
Check if you have a version of SAM already installed.
```bash
sam -v
```
If you have an earlier version, uninstall it and **start from scratch**:
```bash
pip3 uninstall solace-agent-mesh
```
Note: Optionally, you can try to upgrade versions but this action is not officially supported at this time. (`pip3 install --upgrade solace-agent-mesh`)

If no previous version exists, install the latest version with:
```bash
pip3 install solace-agent-mesh
```
#### 4. Initialize the new project via a GUI tool
```bash
sam init --gui
```
Note: This initialization UI runs on port 5002
#### 5. Run the project
```bash
sam run
```
#### 6. Verify SAM is running
Open the Web UI at [http://localhost:8000](http://localhost:8000) for the chat interface and ask a question



### 🔧 Customize SAM

#### New agents can be added via a GUI interface
```bash
sam add agent --gui
```

#### Existing plugins can be installed
```bash
sam plugin add <your-component-name> --plugin <plugin-name>
```

---



## 🏗️ Architecture Overview

Solace Agent Mesh provides a "Universal A2A Agent Host," a flexible and configurable runtime environment built by integrating Google's Agent Development Kit (ADK) with the Solace AI Connector (SAC) framework.

The system allows you to:

- Host AI agents developed with Google ADK within the SAC framework
- Define agent capabilities (LLM model, instructions, tools) primarily through SAC YAML configuration
- Use Solace Platform as the transport for standard Agent-to-Agent (A2A) protocol communication
- Enable dynamic discovery of peer agents running within the same ecosystem
- Allow agents to delegate tasks to discovered peers via the A2A protocol over Solace
- Manage file artifacts using built-in tools with automatic metadata injection
- Perform data analysis using built-in SQL, JQ, and visualization tools
- Use dynamic embeds for context-dependent information resolution



### Key Components

- **SAC** handles broker connections, configuration loading, and component lifecycle
- **ADK** provides the agent runtime, LLM interaction, tool execution, and state management
- **A2A Protocol** enables communication between clients and agents, and between peer agents
- **Dynamic Embeds** allow placeholders in responses that are resolved with context-dependent information
- **File Management** provides built-in tools for artifact creation, listing, loading, and metadata handling

---



## ➡️ Next Steps

Want to go further? Here are some hands-on tutorials to help you get started:

| 🔧 Integration | ⏱️ Est. Time | 📘 Tutorial |
|----------------|--------------|-------------|
| 🌤️ **Weather Agent**<br>Learn how to build an agent that gives Solace Agent Mesh the ability to access real-time weather information.  | **~15 min** | [Weather Agent Plugin](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/developing/tutorials/custom-agent) |
| 🗃️ **SQL Database Integration**<br>Enable Solace Agent Mesh to answer company-specific questions using a sample coffee company database.| **~10–15 min** | [SQL Database Tutorial](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/developing/tutorials/sql-database) |
| 🧠 **MCP Integration**<br>Integrating a Model Context Protocol (MCP) Servers into Solace Agent Mesh. | **~10–15 min** | [MCP Integration Tutorial](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/developing/tutorials/mcp-integration) |
| 💬 **Slack Integration**<br>Chat with Solace Agent Mesh directly from Slack. | **~20–30 min** | [Slack Integration Tutorial](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/developing/tutorials/slack-integration) |
| 👔 **Microsoft Teams Integration (Enterprise)**<br>Connect Solace Agent Mesh Enterprise to Microsoft Teams with Azure AD authentication. | **~30–40 min** | [Teams Integration Tutorial](https://solacelabs.github.io/solace-agent-mesh/docs/documentation/developing/tutorials/teams-integration) |

---



## 👥 Contributors

Solace Agent Mesh is built with the help of our amazing community. Thanks to everyone who has contributed ideas, code and time to make this project better!

View the full list of contributors here: [GitHub Contributors](https://github.com/SolaceLabs/solace-agent-mesh/graphs/contributors) 💚

**Looking to contribute?** Check out [CONTRIBUTING.md](CONTRIBUTING.md) to get started and see how you can help!

---



## 🧪 Running Tests

This project uses `pytest` for testing. You can run tests using either `hatch` or `pytest` directly.



### Using Hatch

The recommended way to run tests is through the `hatch` environment, which ensures all dependencies are managed correctly.

```bash


# Run all tests
hatch test



# Run tests with tags
hatch test -m "<tag>"
```



### Using Pytest Directly

If you prefer to use `pytest` directly, you must first install the project with its test dependencies.

```bash


# Install the project in editable mode with the 'test' extras
pip install -e .[test]

## pyproject.toml

```
[build-system]
requires = ["hatchling<1.32"]  # 1.32 defaults core metadata to 2.5, which current PyPI upload tooling rejects
build-backend = "hatchling.build"

[project]
name = "solace-agent-mesh"
dynamic = ["version"]
description = "Solace Agent Mesh is an open-source framework for building event-driven, multi-agent AI systems where specialized agents collaborate on complex tasks."
readme = "README.md"
requires-python = ">=3.10.16,<3.14"
license = { file = "LICENSE" }
authors = [
  { name="SolaceLabs", email="solacelabs@solace.com" },
]
classifiers = [
    "Development Status :: 7 - Inactive",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.13",
    "License :: OSI Approved :: Apache Software License",
    "Operating System :: OS Independent",
    "Topic :: Software Development :: Libraries :: Application Frameworks",
]
dependencies = [
    "google-adk==1.18.0",
    "mcp==1.28.1",  # [CVE-2026-59950, CVE-2026-52870, CVE-2026-52869] Security fix: pins transitive dep (from google-adk) to 1.28.1
    "a2a-sdk[http-server]==0.3.7",
    "pydantic==2.12.5",
    "click==8.3.3",  # [CVE-2026-7246] Security fix
    "python-dotenv==1.2.2",
    "google-genai==1.49.0",
    "httpx==0.28.1",
    "idna==3.15",  # [CVE-2026-45409] Security fix (transitive from httpx, requests)
    "jwcrypto==1.5.7",  # [CVE-2026-39373] Security fix
    "python-jwt==4.1.0",
    "pyjwt>=2.13.0",  # [CVE-2026-48526] Security fix: rejects JWK JSON passed as an HMAC secret
    "asteval==1.0.6",
    "pystache==0.6.8",
    "python-liquid==2.2.1",  # [CVE-2026-55865] Security fix: DoS via malformed {% case %} tag (parse-time infinite loop)
    "pandas==2.3.2",
    "numpy==2.2.6",
    "plotly==6.3.0",
    "kaleido==0.2.1",
    "PyYAML==6.0.2",
    "python-multipart==0.0.30",  # [CVE-2026-53539] Security fix: DoS via malformed multipart input
    "wheel==0.46.2",
    "jaraco.context==6.1.0",
    "protobuf==6.33.6",
    "setuptools==80.10.2",
    "markitdown[all]==0.1.4",
    "jmespath==1.0.1",
    "mermaid_cli==0.1.2",
    "playwright==1.58.0",
    "litellm==1.84.0",  # bumped from 1.83.14 to relax its aiohttp==3.13.4 pin, allowing aiohttp >=3.14.0 (locked to 3.14.1) [CVE-2026-34993, CVE-2026-47265]
    "markdownify==1.2.0",
    "beautifulsoup4==4.13.5",
    "soupsieve==2.8.4",  # [CVE-2026-49476, CVE-2026-49477] Security fix (transitive from beautifulsoup4): DoS via unbounded memory in selector-list compile & regex catastrophic backtracking
    "jsonpath-ng==1.7.0",
    "pydub==0.25.1",
    "toml==0.10.2",
    "GitPython==3.1.59",
    "Flask==3.1.3",
    "flask-cors==6.0.1",
    "werkzeug==3.1.6",
    "fastapi==0.120.1",
    "starlette==0.49.1",  # [CVE-2026-48818, CVE-2026-54283] only fixed in starlette 1.x, which google-adk caps out (<1.0.0); cannot upgrade until google-adk supports it
    "uvicorn[standard]==0.37.0",
    "sse-starlette==3.0.2",
    "itsdangerous==2.2.0",
    "solace_ai_connector==3.3.12",
    "holidays==0.81.0",
    "rouge==1.0.1",
    "SQLAlchemy==2.0.40",
    "alembic==1.16.5",
    "mako>=1.3.12",  # [CVE-2026-44307, CVE-2026-41205] Security fix: path traversal vulnerabilities (transitive from alembic)
    "openai==2.24.0",
    "rich==13.9.4",
    "boto3==1.40.37",
    "psycopg2-binary==2.9.10",
    "azure-cognitiveservices-speech==1.41.1",
    "cryptography==48.0.1",  # [CVE-2026-39892, GHSA-537c-gmf6-5ccf] Security fix: addresses vulnerabilities in older versions (transitive dependency from multiple packages)
    "pillow==12.3.0",  # [CVE-2026-54058, CVE-2026-54059, CVE-2026-54060, CVE-2026-55379, CVE-2026-55380, CVE-2026-55798, CVE-2026-59198, CVE-2026-59203, CVE-2026-59204] Security fix: addresses vulnerabilities in older versions (transitive dependency from python-pptx)
    "bm25s==0.2.14",
    "pypdf==6.15.0",  # Security fix: multiple vulnerabilities resolved in 6.15.0
    "lxml==6.1.0",
    "python-pptx==1.0.2",
    "python-docx==1.2.0",
    "google-cloud-storage==3.9.0",
    "azure-identity>=1.17.0",
    "azure-storage-blob==12.28.0",
    "authlib>=1.6.12",  # [CVE-2026-27962, CVE-2026-41425, CVE-2026-44681] Security fixes
    "pyasn1>=0.6.4",  # [CVE-2026-30922, CVE-2026-59884, CVE-2026-59885, CVE-2026-59886] Security fixes
    "cachetools==7.0.1",
    "openfeature-sdk==0.8.4",
    "filelock==3.20.3",
    "uuid-utils>=0.11.1",
    "nanoid==2.0.0",
    "APScheduler==3.10.4",
    "croniter==2.0.5",
]

[project.optional-dependencies]
vertex = ["google-cloud-aiplatform==1.133.0"]
employee_tools = ["holidays==0.81.0"]
test = [
    "pytest-asyncio",
    "pytest>=8.0.0",
    "pytest-mock>=3.0.0",
    "pytest-cov>=4.0.0",
    "pytest-xdist>=3.5.0",
    "pytest-httpx>=0.35.0",
    "fastmcp>=3.2.0",  # Upgrade to fix SSRF/path traversal (GHSA-vv7q-7jx5-f767)
    "httpx>=0.25",
    "respx",
    "ruff",
    "testcontainers[postgres,mysql]>=4.0.0",
    "aiosqlite",
    "psycopg2-binary",
    "asyncpg",
    "pymysql>=1.1.0",  # Required for MySQL migration tests
]

[tool.hatch.envs.hatch-test]
parallel = false
installer = "uv"
dependencies = [
    "solace-agent-mesh[vertex,employee_tools]",
    "pytest-asyncio",
    "pytest>=8.0.0",
    "pytest-mock>=3.0.0",
    "pytest-cov>=4.0.0",
    "pytest-xdist>=3.5.0",
    "pytest-httpx>=0.35.0",
    "fastmcp>=3.2.0",  # Upgrade to fix SSRF/path traversal (GHSA-vv7q-7jx5-f767)
    "httpx>=0.25",
    "respx",
    "ruff",
    "testcontainers[postgres,mysql]>=4.0.0",
    "aiosqlite",
    "psycopg2-binary",
    "asyncpg",
    "bm25s==0.2.14",
    "pymysql>=1.1.0",  # Required for MySQL testcontainers
    "pypdf==6.15.0",
    "python-pptx==1.0.2",
    "python-docx==1.2.0",
    "sam-test-infrastructure @ {root:uri}/tests/sam-test-infrastructure"
]
post-install-commands = [
  "playwright install"
]

[[tool.hatch.envs.hatch-test.matrix]]
python = ["3.10", "3.13"]

[tool.hatch.envs.hatch-test.scripts]
run = "pytest {args}"
run-cov = "coverage run -m pytest --cov=cli --cov=src {args}"
cov-combine = "coverage combine"
cov-report = "coverage report"


[project.urls]
Homepage = "https://github.com/SolaceLabs/solace-agent-mesh"
Repository = "https://github.com/SolaceLabs/solace-agent-mesh"

[project.scripts]
solace-agent-mesh = "solace_agent_mesh.cli.main:cli"
sam = "solace_agent_mesh.cli.main:cli"

[tool.ruff]
line-length = 88
select = ["E", "W", "F", "I", "UP", "B", "C4", "SIM"]
ignore = ["E501", "B008"]

[tool.ruff.format]
quote-style = "double"

[tool.pytest.ini_options]
asyncio_mode = "auto"
asyncio_default_fixture_loop_scope = "function"
addopts = "--tb=short --strict-markers --disable-warnings -p pytest_asyncio --ignore=tests/system --ignore=tests/stress"
testpaths = ["tests"]
pythonpath = [".", "src", "tests/sam-test-infrastructure/src"]
python_files = ["test_*.py", "*_test.py", "tests.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
markers = [
    "all: marks all tests",
    "asyncio: marks tests as async (deselect with '-m \"not asyncio\"')",
    "default: marks tests that are basic or foundational",
    "stress: marks tests as stress tests (long-running, resource-intensive)",
    "long_soak: marks tests as very long-running soak tests for memory leak detection",
    "slow: marks tests as slow-running (used by integration migration suites)",

    # Core Components
    # Markers for the main components of the Solace Agent Mesh.
    "agent: marks tests related to the agent component",
    "common: marks tests related to the common component",
    "core_a2a: marks tests related to the core_a2a component",
    "gateway: marks tests related to the gateway component",

    # Common Components
    # Markers for sub-components within the 'common' directory.
    "middleware: marks tests related to the middleware component",
    "server: marks tests related to the server component",
    "services: marks tests related to the services",

    # Features
    # Markers for specific features.
    "callbacks: marks tests related to agent callbacks",
    "da

... (truncated, 4240 more characters)
```

## Top-level layout

- .dockerignore (~68 lines)
- .fossa.yml (~26 lines)
- .github/ (dir, 19 files, ~3545 lines)
- .gitignore (~183 lines)
- .hooks/ (dir, 1 files, ~25 lines)
- .release-please-manifest.json (~3 lines)
- .versionrc.json (~23 lines)
- .vscode/ (dir, 2 files, ~364 lines)
- CHANGELOG.md (~356 lines)
- cli/ (dir, 40 files, ~7275 lines)
- client/ (dir, 840 files, ~125928 lines)
- CODE_OF_CONDUCT.md (~132 lines)
- config_portal/ (dir, 70 files, ~27297 lines)
- context7.json (~83 lines)
- CONTRIBUTING.md (~115 lines)
- Dockerfile (~266 lines)
- docs/ (dir, 130 files, ~48362 lines)
- evaluation/ (dir, 25 files, ~7953 lines)
- examples/ (dir, 40 files, ~12530 lines)
- LICENSE (~201 lines)
- Makefile (~183 lines)
- preset/ (dir, 9 files, ~529 lines)
- pyproject.toml (~294 lines)
- README.md (~234 lines)
- release-please-config.json (~74 lines)
- RELEASE_PROCESS.md (~409 lines)
- scripts/ (dir, 2 files, ~434 lines)
- src/ (dir, 423 files, ~129997 lines)
- templates/ (dir, 20 files, ~1983 lines)
- tests/ (dir, 878 files, ~176968 lines)
- THIRD_PARTY_LICENSES/ (dir, 1 files, ~49 lines)
- uv.lock (~5849 lines)
- wss-unified-agent.config (~48 lines)

