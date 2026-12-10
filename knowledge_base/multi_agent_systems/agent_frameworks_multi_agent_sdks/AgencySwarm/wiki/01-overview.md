[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Agency Swarm is a framework for building multi-agent applications that leverages and extends the OpenAI Agents SDK to create, orchestrate, and manage collaborative swarms of AI agents.
## Key points
- Agency Swarm leverages and extends the OpenAI Agents SDK to create, orchestrate, and manage collaborative swarms of AI agents (`README.md:9`).
- The framework continues Arsenii Shatokhin (aka VRSEN)'s vision of simplifying AI-agency creation around real-world organizational structures (`README.md:11`).
- Agent roles carry tailored instructions, tools, and capabilities, with full control over prompts/instructions and Pydantic-based type-safe tools compatible with `FunctionTool` (`README.md:26-28`).
- Agents communicate via a dedicated `send_message` tool governed by explicit directional `communication_flows` defined on the `Agency` (`README.md:29`).
- Conversation persistence is managed by passing `load_threads_callback` and `save_threads_callback` to the `Agency` for DB/file storage across sessions (`README.md:30`).
- Installation is `pip install -U agency-swarm`, requires Python 3.12+, targets the OpenAI Agents SDK + Responses API in v1.x, and supports macOS, Linux, and Windows (`README.md:39`, `README.md:42`, `README.md:48`, `README.md:52`).
- The quickstart path is starter template → `OPENAI_API_KEY` setup → tools via `@function_tool`/`BaseTool`/`ToolFactory` → `Agent` roles → `Agency` with `communication_flows` → `copilot_demo()`/`tui()`/`get_response` (`README.md:60`, `README.md:62-63`, `README.md:69`, `README.md:132`, `README.md:169`, `README.md:184-208`).
- No files were noted as truncated in this chunk; grounding is the README excerpt plus the macro-component directory list (`01-overview.md:257-268`).
---
## Positioning on the OpenAI Agents SDK
Agency Swarm is a framework for building multi-agent applications that leverages and extends the OpenAI Agents SDK, providing specialized features for creating, orchestrating, and managing collaborative swarms (`README.md:9`).

> "This framework continues the original vision of Arsenii Shatokhin (aka VRSEN) to simplify the creation of AI agencies by thinking about automation in terms of real-world organizational structures, making it intuitive for both agents and users." (`README.md:11`)

Migrating from v0.x must follow the Migration Guide (`README.md:13`):

> "**Migrating from v0.x?** Please see our [Migration Guide](https://agency-swarm.ai/migration/guide) for details on adapting your project to this new SDK-based version."

v1.x note, verbatim (`README.md:42-43`):

> "**v1.x note:** The framework targets the OpenAI Agents SDK + Responses API."

## Key features
Verbatim feature list (`README.md:26-32`):

- **Customizable Agent Roles**: Define distinct agent roles (e.g., CEO, Virtual Assistant, Developer) with tailored instructions, tools, and capabilities within the Agency Swarm framework, leveraging the underlying OpenAI Agents SDK.
- **Full Control Over Prompts/Instructions**: Maintain complete control over each agent's guiding prompts (instructions) for precise behavior customization.
- **Type-Safe Tools**: Develop tools using Pydantic models for automatic argument validation, compatible with the OpenAI Agents SDK's `FunctionTool` format.
- **Orchestrated Agent Communication**: Agents communicate via a dedicated `send_message` tool, with interactions governed by explicit, directional `communication_flows` defined on the `Agency`.
- **Flexible State Persistence**: Manage conversation history by providing `load_threads_callback` and `save_threads_callback` to the `Agency`, enabling persistence across sessions (e.g., DB/file storage).
- **Multi-Agent Orchestration**: Build agent workflows on the OpenAI Agents SDK foundation, enhanced by Agency Swarm's structured orchestration layer.
- **Production-Ready Focus**: Built for reliability and designed for easy deployment in real-world environments.

## Installation and compatibility
Install, verbatim (`README.md:39`):

```bash
pip install -U agency-swarm
```

| Requirement | Value (`README.md:48-52`) |
|---|---|
| Python | 3.12+ |
| OpenAI (native) | GPT-5 family, GPT-4o, etc. |
| Via LiteLLM (router) | Anthropic (Claude), Google (Gemini), Grok (xAI), Azure OpenAI, OpenRouter (gateway), etc. |
| OS | macOS, Linux, Windows |

Environment issues point to the Installation guide (`README.md:54`).

## Getting started
Recommended entry is the Agency Starter Template before customizing anything (`README.md:60`).

### 1. API key
Create a `.env` file with `OPENAI_API_KEY=your_key` (auto-loaded), or export it (`README.md:62-66`):

```bash
export OPENAI_API_KEY="YOUR_API_KEY"
```

### 2. Tools
Define tools with the modern `@function_tool` decorator (recommended), or extend `BaseTool` (compatible) (`README.md:68-69`):

```python
from agency_swarm import function_tool


@function_tool
def my_custom_tool(example_field: str) -> str:
    """A brief description of what the custom tool does."""
    return f"Result: {example_field}"
```

`BaseTool` alternative, verbatim skeleton (`README.md:83-107`):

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

Convert from OpenAPI schemas via `ToolFactory` (`README.md:112-127`):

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

### 3. Agent roles
Define roles such as a CEO agent for managing tasks and a developer agent for executing tasks (`README.md:130`), verbatim example (`README.md:133-146`):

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

| `Agent(...)` parameter | Meaning in chunk (`README.md:135-145`) |
|---|---|
| `name` | `"CEO"` |
| `description` | `"Responsible for client communication, task planning and management."` |
| `instructions` | Prompt string, or a file like `./instructions.md` |
| `files_folder` | `"./files"`, files to be uploaded to OpenAI |
| `schemas_folder` | `"./schemas"`, OpenAPI schemas to be converted into tools |
| `tools` | `[my_custom_tool]`, `FunctionTool` from `@function_tool` (or adapt `BaseTool` via `ToolFactory`) |
| `model` | `"gpt-6-luna"` |
| `model_settings` | `ModelSettings(max_tokens=25000)` |

Working from examples: browse `./examples` for runnable demos, use the `.cursorrules` repo-root file with an AI coding agent (Cursor, Claude Code, etc.), and follow the Cursor IDE guide (`README.md:149-153`).

### 4. Agency communication flows
Establish how agents communicate (`README.md:156-177`):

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

Flows are directional: the `>` operator defines allowed initiations (left can initiate a chat with right) (`README.md:180`).

| `Agency(...)` argument | Meaning (`README.md:169-177`) |
|---|---|
| positional `ceo` | Entry point for communication with the user |
| `communication_flows` | List of `ceo > dev`, `ceo > va`, `dev > va` allowed initiations |
| `shared_instructions` | `"agency_manifesto.md"`, shared instructions for all agents |

### 5. Run a demo
| Mode | Call (`README.md:184-211`) |
|---|---|
| Web UI | `agency.copilot_demo()` |
| Terminal | `agency.tui()` |
| Programmatic (async, recommended) | `await agency.get_response("Create a project skeleton.")` then `resp.final_output` |
| Sync alternative | `agency.get_response_sync(...)` exists, but async is recommended |

First terminal run sets up the terminal app automatically, shows a short setup message, and reuses it on later runs (`README.md:194`). Terminal workflow guide: `https://agency-swarm.ai/core-framework/agencies/agent-swarm-cli` (`README.md:196`).

## Folder structure
Recommended agent folder structure, verbatim (`README.md:219-231`):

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

Each agent gets a dedicated space with all necessary files; `tools.py` holds tools specific to the agent's role (`README.md:234`).

## Learn-more links and macro-component map
Learn-more list carried verbatim (`README.md:240-249`): Installation, From Scratch guide, Cursor IDE workflow, Tools overview, Agents overview, Agencies overview, Communication flows, Running an agency, Agent Swarm CLI, and Observability URLs.

Macro components enumerated at the end of the chunk (`01-overview.md:257-268`):

| Entry | Role in plan |
|---|---|
| `.claude/` | Assistant configuration (chunk 02) |
| `.cursor/` | IDE assistant rules (chunk 03) |
| `.github/` | CI workflows and automation (chunk 04) |
| `docs/` | Guides (chunk 05) |
| `examples/` | Runnable demos (chunk 06) |
| `run/` | Local run helper (chunk 07) |
| `src/` | Core package (chunk 08) |
| `tests/` | Test suites (chunk 09) |
| `top-level-files/` | Root packaging/build/config (chunk 10) |

Business help points to the Agents-as-a-Service subscription and consultation scheduling (`README.md:255`).

**Covers:** `README.md` (purpose, OpenAI Agents SDK positioning, key features, install/compatibility, quickstart, folder structure, learn-more links); macro-component directory list (`.claude/`, `.cursor/`, `.github/`, `docs/`, `examples/`, `run/`, `src/`, `tests/`, `top-level-files/`)
