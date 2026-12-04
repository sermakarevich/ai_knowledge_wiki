PDF: https://github.com/VRSEN/agency-swarm
# VRSEN/agency-swarm
Source: https://github.com/VRSEN/agency-swarm
Kind: repo
Fetched: 2026-10-08T09:21:58.549067+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# VRSEN/agency-swarm

Commit: 75a725fd76531eabeccdaf4c9ec1f2cdd6e40b70

## README

## Overview

The **Agency Swarm** is a framework for building multi-agent applications. It leverages and extends the [OpenAI Agents SDK](https://github.com/openai/openai-agents-python), providing specialized features for creating, orchestrating, and managing collaborative swarms of AI agents.

This framework continues the original vision of Arsenii Shatokhin (aka VRSEN) to simplify the creation of AI agencies by thinking about automation in terms of real-world organizational structures, making it intuitive for both agents and users.

**Migrating from v0.x?** Please see our [Migration Guide](https://agency-swarm.ai/migration/guide) for details on adapting your project to this new SDK-based version.

[![Docs](https://img.shields.io/website?label=Docs&up_message=available&url=https://agency-swarm.ai/)](https://agency-swarm.ai)
[![Coverage](https://img.shields.io/badge/coverage-92%25-brightgreen)](https://github.com/VRSEN/agency-swarm/actions?query=branch%3Amain+event%3Apush)
[![Subscribe on YouTube](https://img.shields.io/youtube/channel/subscribers/UCSv4qL8vmoSH7GaPjuqRiCQ)](https://youtube.com/@vrsen/)
[![Follow on Twitter](https://img.shields.io/twitter/follow/__vrsen__.svg?style=social&label=Follow%20%40__vrsen__)](https://twitter.com/__vrsen__)
[![Join our Discord!](https://img.shields.io/discord/1200037936352202802?label=Discord)](https://discord.gg/cw2xBaWfFM)
[![Agents-as-a-Service](https://img.shields.io/website?label=Agents-as-a-Service&up_message=For%20Business&url=https%3A%2F%2Fvrsen.ai)](https://agents.vrsen.ai)



### Key Features

- **Customizable Agent Roles**: Define distinct agent roles (e.g., CEO, Virtual Assistant, Developer) with tailored instructions, tools, and capabilities within the Agency Swarm framework, leveraging the underlying OpenAI Agents SDK.
- **Full Control Over Prompts/Instructions**: Maintain complete control over each agent’s guiding prompts (instructions) for precise behavior customization.
- **Type-Safe Tools**: Develop tools using Pydantic models for automatic argument validation, compatible with the OpenAI Agents SDK’s `FunctionTool` format.
- **Orchestrated Agent Communication**: Agents communicate via a dedicated `send_message` tool, with interactions governed by explicit, directional `communication_flows` defined on the `Agency`.
- **Flexible State Persistence**: Manage conversation history by providing `load_threads_callback` and `save_threads_callback` to the `Agency`, enabling persistence across sessions (e.g., DB/file storage).
- **Multi-Agent Orchestration**: Build agent workflows on the OpenAI Agents SDK foundation, enhanced by Agency Swarm’s structured orchestration layer.
- **Production-Ready Focus**: Built for reliability and designed for easy deployment in real-world environments.



## Installation

```bash
pip install -U agency-swarm
```

> **v1.x note:** The framework targets the OpenAI Agents SDK + Responses API.
> Migrating from v0.x? See the [Migration Guide](https://agency-swarm.ai/migration/guide).



### Compatibility
- **Python**: 3.12+
- **Model backends:**
  - **OpenAI (native):** GPT-5 family, GPT-4o, etc.
  - **Via LiteLLM (router):** Anthropic (Claude), Google (Gemini), Grok (xAI), Azure OpenAI, **OpenRouter (gateway)**, etc.
- **OS**: macOS, Linux, Windows

If you hit environment issues, see the [Installation guide](https://agency-swarm.ai/welcome/installation).



## Getting Started

> **Recommended**: Start with the [Agency Starter Template](https://github.com/agency-ai-solutions/agency-starter-template) before you customize anything.

1. **Set Your OpenAI Key**:
    - Create a `.env` file with `OPENAI_API_KEY=your_key` (auto-loaded), or export it in your shell:
    ```bash
    export OPENAI_API_KEY="YOUR_API_KEY"
    ```

2. **Create Tools**:
Define tools using the modern `@function_tool` decorator (recommended), or extend `BaseTool` (compatible):
    ```python
    from agency_swarm import function_tool


    @function_tool
    def my_custom_tool(example_field: str) -> str:
        """A brief description of what the custom tool does."""
        return f"Result: {example_field}"
    ```

    or with `BaseTool`:

    ```python
    from agency_swarm.tools import BaseTool
    from pydantic import Field


    class MyCustomTool(BaseTool):
        """
        A brief description of what the custom tool does.
        The docstring should clearly explain the tool's purpose and functionality.
        It will be used by the agent to determine when to use this tool.
        """

        # Define the fields with descriptions using Pydantic Field
        example_field: str = Field(
            ..., description="Description of the example field, explaining its purpose and usage for the Agent."
        )

        def run(self):
            """
            The implementation of the run method, where the tool's main functionality is executed.
            """
            # Your custom tool logic goes here
            # do_something(self.example_field)

            # Return the result of the tool's operation
            return "Result of MyCustomTool operation"
    ```

    or convert from OpenAPI schemas:

    ```python
    from agency_swarm.tools import ToolFactory

    # using local file
    with open("schemas/your_schema.json") as f:
        tools = ToolFactory.from_openapi_schema(
            f.read(),
        )

    # using requests
    import requests

    tools = ToolFactory.from_openapi_schema(
        requests.get("https://api.example.com/openapi.json").json(),
    )
    ```


3. **Define Agent Roles**: Start by defining the roles of your agents. For example, a CEO agent for managing tasks and a developer agent for executing tasks.

    ```python
    from agency_swarm import Agent, ModelSettings

    ceo = Agent(
        name="CEO",
        description="Responsible for client communication, task planning and management.",
        instructions="You must converse with other agents to ensure complete task execution.",  # can be a file like ./instructions.md
        files_folder="./files",  # files to be uploaded to OpenAI
        schemas_folder="./schemas",  # OpenAPI schemas to be converted into tools
        tools=[my_custom_tool],  # FunctionTool returned by @function_tool (or adapt BaseTool via ToolFactory)
        model="gpt-6-luna",
        model_settings=ModelSettings(
            max_tokens=25000,
        ),
    )
    ```

    Working from examples:

    - Browse `./examples` for runnable demos and patterns you can adapt.
    - Use the `.cursorrules` file at the repo root with your AI coding agent (Cursor, Claude Code, etc.).
    - Follow the Cursor IDE guide: https://agency-swarm.ai/welcome/getting-started/cursor-ide


4. **Define Agency Communication Flows**:
Establish how your agents will communicate with each other.

    ```python
    from agency_swarm import Agency

    # if importing from local files
    from Developer import Developer
    from VirtualAssistant import VirtualAssistant

    dev = Developer()
    va = VirtualAssistant()

    agency = Agency(
        ceo,  # CEO will be the entry point for communication with the user
        communication_flows=[
            ceo > dev,  # CEO can initiate communication with Developer
            ceo > va,  # CEO can initiate communication with Virtual Assistant
            dev > va,  # Developer can initiate communication with Virtual Assistant
        ],
        shared_instructions="agency_manifesto.md",  # shared instructions for all agents
    )
    ```

     In Agency Swarm, communication flows are directional. The `>` operator defines allowed initiations (left can initiate a chat with right).

5. **Run a Demo**

Web UI:
```python
agency.copilot_demo()
```

Terminal:
```python
agency.tui()
```

On first run, Agency Swarm sets up the terminal app automatically, shows a short setup message, and reuses it on later runs.

See the terminal workflow guide: https://agency-swarm.ai/core-framework/agencies/agent-swarm-cli

Programmatic (async):
```python
import asyncio


async def main():
    resp = await agency.get_response("Create a project skeleton.")
    print(resp.final_output)


asyncio.run(main())
```

Need sync? `agency.get_response_sync(...)` exists, but async is recommended.



### Folder Structure

Recommended agent folder structure:

```
/your-specified-path/
│
├── agency_manifesto.md or .txt # Agency's guiding principles (created if not present)
└── AgentName/                  # Directory for the specific agent
    ├── files/                  # Directory for files that will be uploaded to OpenAI
    ├── schemas/                # Directory for OpenAPI schemas to be converted into tools
    ├── tools/                  # Directory for tools to be imported by default.
    ├── AgentName.py            # The main agent class file
    ├── __init__.py             # Initializes the agent folder as a Python package
    ├── instructions.md or .txt # Instruction document for the agent
    └── tools.py                # Custom tools specific to the agent's role.

```

This structure ensures that each agent has its dedicated space with all necessary files to start working on its specific tasks. The `tools.py` can be customized to include tools and functionalities specific to the agent's role.



## Learn More

- Installation: https://agency-swarm.ai/welcome/installation
- From Scratch guide: https://agency-swarm.ai/welcome/getting-started/from-scratch
- Cursor IDE workflow: https://agency-swarm.ai/welcome/getting-started/cursor-ide
- Tools overview: https://agency-swarm.ai/core-framework/tools/overview
- Agents overview: https://agency-swarm.ai/core-framework/agents/overview
- Agencies overview: https://agency-swarm.ai/core-framework/agencies/overview
- Communication flows: https://agency-swarm.ai/core-framework/agencies/communication-flows
- Running an agency: https://agency-swarm.ai/core-framework/agencies/running-agency
- Agent Swarm CLI: https://agency-swarm.ai/core-framework/agencies/agent-swarm-cli
- Observability: https://agency-swarm.ai/additional-features/observability



## Need Help?

If you need help creating custom agent swarms for your business, check out our [Agents-as-a-Service](https://agents.vrsen.ai/) subscription, or schedule a consultation with me at https://calendly.com/vrsen/ai-readiness-call

## pyproject.toml

```
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.hooks.custom]
path = "hatch_build.py"

[project]
name = "agency-swarm"
version = "1.12.0"
description = "Agency Swarm framework"
readme = "README.md"
requires-python = ">=3.12"
license = "MIT"
authors = [{ name = "Vrsen AI Solutions", email = "me@vrsen.ai" }]
dependencies = [
    "openai>=3,<4",
    # Exact pin: we patch private SDK seams (shared_http_client,
    # RunContextWrapper._copy_for_run_state, agents._debug), so any upstream
    # release must be reviewed before the pin moves.
    "openai-agents==0.22.3",
    "datamodel-code-generator>=0.56.0,<0.83.0",
    "docstring-parser>=0.16,<1.0.0",
    "fastmcp>=4.0.5,<5",
    "jsonref>=1.1.0,<2.0.0",
    "mcp>=2,<3",
    "pydantic>=2.11,<3",
    "python-dotenv>=1.1.1,<2.0.0",
    "rich>=13.9.4,<16.0.0",
    "prompt-toolkit>=3.0.0,<4.0.0",
    "typing-extensions>=4.13,<5",
    "watchfiles>=1.0.0,<2.0.0",
    "fastapi>=0.141.0",
    "uvicorn[standard]>=0.35.0",
    "ag-ui-protocol>=0.1.18,<1",
    "aiofiles>=23.2.1",
    "filetype>=1.2.0",
    "httpx2>=2.13,<3",
]
classifiers = [
    "Typing :: Typed",
    "Intended Audience :: Developers",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Programming Language :: Python :: 3.14",
    "Intended Audience :: Developers",
    "Operating System :: OS Independent",
    "Topic :: Software Development :: Libraries :: Python Modules",
    "License :: OSI Approved :: MIT License",
]

[project.urls]
Homepage = "https://github.com/VRSEN/agency-swarm"
Repository = "https://github.com/VRSEN/agency-swarm"

[project.scripts]
agency-swarm = "agency_swarm.cli.main:main"

[project.optional-dependencies]
voice = ["numpy>=2.2.0, <3; python_version>='3.10'", "websockets>=15.0,<17"]
viz = ["graphviz>=0.17"]
litellm = ["litellm>=1.83.0,!=1.92.*,!=1.93.*,!=1.94.*,!=1.95.*"]
jupyter = ["ipykernel>=6.29.0,<8.0.0", "jupyter_client>=8.0.0,<9.0.0", "nest_asyncio>=1.6.0,<2.0.0"]

fastapi = [
    "fastapi>=0.141.0",
    "uvicorn[standard]>=0.35.0",
    "ag-ui-protocol>=0.1.18,<1",
    "aiofiles>=23.2.1",
    "filetype>=1.2.0",
    "httpx2>=2.13,<3",
]

[dependency-groups]
dev = [
    "coverage>=7.16.1",
    "mypy>=2.3.1",
    "pre-commit>=4.2.0",
    "pytest>=8.4.0",
    "pytest-asyncio>=1.0.0",
    "pytest-mock>=3.14.1",
    "ruff>=0.16.8",
    "langchain-core>=1.6.3",
    "langchain-experimental>=0.0.50",
    "langchain-community>=0.0.20",
    "fastapi>=0.141.1",
    "uvicorn[standard]>=0.53.0",
    "ag-ui-protocol>=0.1.18,<1",
    "aiofiles>=23.2.1",
    "filetype>=1.2.0",
    "httpx2>=2.13,<3",
    "ipykernel>=6.29.0,<8.0.0",
    "jupyter_client>=8.0.0,<9.0.0",
]

[tool.uv]
# Every litellm release still pins `openai<3` (and `httpx<1`) even though the code
# runs fine against openai 3.x. Force openai>=3 through the stale pin so the
# optional `litellm` extra stays installable next to the httpx2-generation core.
override-dependencies = ["openai>=3,<4"]

[tool.hatch.build.targets.wheel]
packages = ["src/agency_swarm"]
exclude = ["**/node_modules/**", "**/.next/**"]
artifacts = [
    # Copilot frontend files
    "ui/demos/copilot/**/*.ts",
    "ui/demos/copilot/**/*.tsx",
    "ui/demos/copilot/**/*.css",
    "ui/demos/copilot/**/*.json",
    "ui/demos/copilot/**/*.mjs",
    "ui/demos/copilot/**/*.ico",
    "ui/demos/copilot/**/*.svg",
    # Pricing data file
    "data/model_prices_and_context_window.json",
]

[tool.hatch.build.targets.wheel.force-include]
"src/agency_swarm/cli/utils/generate-agent-from-settings.ts" = "agency_swarm/cli/utils/generate-agent-from-settings.ts"

[tool.hatch.build.targets.sdist]
include = [
    "src/agency_swarm/**/*.py",
    "src/agency_swarm/**/*.ts",
    "src/agency_swarm/ui/templates/**",
    "src/agency_swarm/ui/demos/copilot/**",
    "src/agency_swarm/data/model_prices_and_context_window.json",
]
exclude = ["**/node_modules/**", "**/.next/**"]

[tool.ruff]
line-length = 120
target-version = "py313"
exclude = [
    "docs/**",
]

[tool.ruff.lint]
select = [
    "E",
    "W",
    "F",
    "I",
    "B",
    "C4",
    "UP",
]
isort = { combine-as-imports = true, known-first-party = ["agency_swarm"] }

[tool.ruff.lint.pydocstyle]
convention = "google"

[tool.ruff.lint.per-file-ignores]
"examples/**/*.py" = ["E501"]

[tool.mypy]
# Relax strictness to get CI green without functional changes.
strict = false
ignore_missing_imports = true
disallow_incomplete_defs = false
disallow_untyped_defs = false
disallow_untyped_calls = false
warn_no_return = true
warn_redundant_casts = true
warn_unused_configs = true

[[tool.mypy.overrides]]
module = "sounddevice.*"
ignore_missing_imports = true

[[tool.mypy.overrides]]
module = [
    "ag_ui.*",
    "filetype",
    "jsonref",
    "aiofiles",
    "langchain_community.*",
    "fastmcp.*",
]
ignore_missing_imports = true

[tool.coverage.run]
source = ["tests", "src/agency_swarm"]

[tool.coverage.report]
show_missing = true
sort = "-Cover"
exclude_also = [
    "if TYPE_CHECKING:",
    "@abc.abstractmethod",
    "raise NotImplementedError",
    "logger.debug",
]

[tool.pytest.ini_options]
markers = [
    "asyncio: mark test as asyncio",
    "allow_call_model_methods: mark test as allowing calls to real model implementations",
    "fastapi: mark test as requiring FastAPI dependencies",
]
asyncio_mode = "auto"
asyncio_default_fixture_loop_scope = "session"
filterwarnings = [
    "ignore:coroutine 'test_async_input_filter_fails.<locals>.invalid_input_filter' was never awaited:RuntimeWarning",
]

testpaths = ["tests"]

[tool.inline-snapshot]
format-command = "ruff format --stdin-filename {filename}"

```

## package.json

```
{
    "name": "agency-swarm-agent-generator",
    "version": "1.8.0",
    "description": "Generate Agency Swarm v1.x agents from settings.json files",
    "private": true,
    "devDependencies": {
        "@types/node": "^20.0.0",
        "typescript": "^5.0.0",
        "ts-node": "^10.9.0"
    },
    "engines": {
        "node": ">=16.0.0"
    }
}

```

## Top-level layout

- .claude/ (dir, 7 files, ~1301 lines)
- .cursor/ (dir, 1 files, ~160 lines)
- .github/ (dir, 10 files, ~298 lines)
- .gitignore (~196 lines)
- .pre-commit-config.yaml (~22 lines)
- .prettierignore (~2 lines)
- .prettierrc (~11 lines)
- AGENTS.md (~70 lines)
- CLAUDE.md (~70 lines)
- CONTRIBUTING.md (~154 lines)
- docs/ (dir, 138 files, ~10529 lines)
- examples/ (dir, 47 files, ~4506 lines)
- hatch_build.py (~297 lines)
- LICENSE (~21 lines)
- Makefile (~129 lines)
- package.json (~14 lines)
- pyproject.toml (~211 lines)
- README.md (~249 lines)
- run/ (dir, 1 files, ~38 lines)
- src/ (dir, 187 files, ~73726 lines)
- tests/ (dir, 249 files, ~56693 lines)
- tsconfig.json (~25 lines)
- uv.lock (~4558 lines)

