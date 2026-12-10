> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** AutoGen is a layered Python/.NET framework for building multi-agent AI applications, now in community-managed maintenance mode with new work directed to Microsoft Agent Framework.
## Key points
- AutoGen is defined as a framework for creating multi-agent AI applications that can act autonomously or work alongside humans (01-overview.md:24).
- AutoGen is in maintenance mode, will not receive new features or enhancements, and is community managed going forward (01-overview.md:29).
- New users are directed to start with Microsoft Agent Framework and existing users to migrate via the AutoGen to Microsoft Agent Framework migration guide (01-overview.md:31).
- AutoGen requires Python 3.10 or later and installs via `autogen-agentchat`, `autogen-ext[openai]`, and `autogenstudio` packages (01-overview.md:39-55).
- The framework uses a layered, extensible design where Core, AgentChat, and Extensions APIs build on lower layers with divided responsibilities (01-overview.md:209-212).
- Core API, AgentChat API, and Extensions API plus the AutoGen Studio GUI and AutoGen Bench suite form the framework and developer tools (01-overview.md:211-222).
- Magentic-One, built with AgentChat and Extensions APIs, is given as a state-of-the-art multi-agent team example handling web browsing, code execution, and file handling (01-overview.md:224).
- The repo macro structure spans `.azure/`, `.devcontainer/`, `.github/`, `docs/`, `dotnet/`, `protos/`, `python/`, and `top-level-files/` (01-overview.md:243-250).
---
## Status — maintenance mode and successor
Covers maintenance-mode notice and Microsoft Agent Framework succession (01-overview.md:22-33).

Verbatim excerpts:

```
AutoGen is now in maintenance mode. It will not receive new features or enhancements and is community managed going forward. (01-overview.md:29)
```

```
New users should start with [Microsoft Agent Framework](https://github.com/microsoft/agent-framework). Existing users are encouraged to migrate using the [AutoGen → Microsoft Agent Framework migration guide](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/). (01-overview.md:31)
```

```
Microsoft Agent Framework (MAF) is the enterprise‑ready successor to AutoGen. Microsoft Agent FrameworkAF in now available as a production-ready release: stable APIs, and a commitment to long-term support. Whether you're building a single assistant or orchestrating a fleet of specialized agents, Microsoft Agent Framework 1.0 gives you enterprise-grade multi-agent orchestration, multi-provider model support, and cross-runtime interoperability via A2A and MCP. (01-overview.md:33)
```

| Statement | Detail cited |
|---|---|
| Project definition | `AutoGen is a framework for creating multi-agent AI applications that can act autonomously or work alongside humans` (01-overview.md:24) |
| Status badge | `Maintenance Mode` pointing to `https://github.com/microsoft/agent-framework` (01-overview.md:22) |
| Support model | Community managed, responses may be limited; support via Discord and GitHub Discussions (01-overview.md:29, 01-overview.md:226) |

## Installation — Python version and packages
Covers Python prerequisite, Extension installs, Studio install, and v0.2 migration pointer (01-overview.md:37-55).

Verbatim excerpts:

```
AutoGen requires **Python 3.10 or later**. (01-overview.md:39)
```

```
pip install -U "autogen-agentchat" "autogen-ext[openai]" (01-overview.md:45)
```

```
pip install -U "autogenstudio" (01-overview.md:54)
```

| Artifact | Install string / pointer (verbatim) |
|---|---|
| AgentChat + OpenAI client | `pip install -U "autogen-agentchat" "autogen-ext[openai]"` (01-overview.md:45) |
| No-code GUI | `pip install -U "autogenstudio"` (01-overview.md:54) |
| Stable version | Found in `releases` at `https://github.com/microsoft/autogen/releases` (01-overview.md:48) |
| v0.2 upgrade | `Migration Guide` at `https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/migration-guide.html` (01-overview.md:48) |

## Quickstart — Hello World agent
Covers minimal AssistantAgent sample with OpenAI client (01-overview.md:59-81).

Verbatim:

```python
import asyncio (01-overview.md:70)
from autogen_agentchat.agents import AssistantAgent (01-overview.md:71)
from autogen_ext.models.openai import OpenAIChatCompletionClient (01-overview.md:72)
async def main() -> None: (01-overview.md:74)
    model_client = OpenAIChatCompletionClient(model="gpt-4.1") (01-overview.md:75)
    agent = AssistantAgent("assistant", model_client=model_client) (01-overview.md:76)
    print(await agent.run(task="Say 'Hello World!'")) (01-overview.md:77)
    await model_client.close() (01-overview.md:78)
asyncio.run(main()) (01-overview.md:80)
```

| Parameter | Value (verbatim) |
|---|---|
| `model` | `"gpt-4.1"` (01-overview.md:75) |
| `agent name` | `"assistant"` (01-overview.md:76) |
| `task` | `"Say 'Hello World!'"` (01-overview.md:77) |
| Prerequisite | `export OPENAI_API_KEY="sk-..."` (01-overview.md:61) |

## Quickstart — MCP web-browsing assistant
Covers Playwright MCP server workbench wired into AssistantAgent (01-overview.md:85-124).

Verbatim:

```python
from autogen_agentchat.agents import AssistantAgent (01-overview.md:94)
from autogen_agentchat.ui import Console (01-overview.md:95)
from autogen_ext.models.openai import OpenAIChatCompletionClient (01-overview.md:96)
from autogen_ext.tools.mcp import McpWorkbench, StdioServerParams (01-overview.md:97)
    server_params = StdioServerParams( (01-overview.md:102)
        command="npx", (01-overview.md:103)
        args=[ (01-overview.md:104)
            "@playwright/mcp@latest", (01-overview.md:105)
            "--headless", (01-overview.md:106)
        ], (01-overview.md:107)
    ) (01-overview.md:108)
    async with McpWorkbench(server_params) as mcp: (01-overview.md:109)
        agent = AssistantAgent( (01-overview.md:110)
            "web_browsing_assistant", (01-overview.md:111)
            model_client=model_client, (01-overview.md:112)
            workbench=mcp, # For multiple MCP servers, put them in a list. (01-overview.md:113)
            model_client_stream=True, (01-overview.md:114)
            max_tool_iterations=10, (01-overview.md:115)
        ) (01-overview.md:116)
        await Console(agent.run_stream(task="Find out how many contributors for the microsoft/autogen repository")) (01-overview.md:117)
```

| Parameter | Value (verbatim) |
|---|---|
| `command` | `"npx"` (01-overview.md:103) |
| `args` | `["@playwright/mcp@latest", "--headless"]` (01-overview.md:104-107) |
| `workbench` | `mcp`, with comment `For multiple MCP servers, put them in a list` (01-overview.md:113) |
| `model_client_stream` | `True` (01-overview.md:114) |
| `max_tool_iterations` | `10` (01-overview.md:115) |
| Setup prerequisite | `npm install -g @playwright/mcp@latest` (01-overview.md:92) |
| Trust warning | `Only connect to trusted MCP servers as they may execute commands in your local environment or expose sensitive information` (01-overview.md:123-124) |

## Quickstart — multi-agent orchestration via AgentTool
Covers general assistant delegating to math and chemistry expert sub-agents (01-overview.md:128-178).

Verbatim:

```python
from autogen_agentchat.agents import AssistantAgent (01-overview.md:135)
from autogen_agentchat.tools import AgentTool (01-overview.md:136)
from autogen_agentchat.ui import Console (01-overview.md:137)
from autogen_ext.models.openai import OpenAIChatCompletionClient (01-overview.md:138)
    math_agent = AssistantAgent( (01-overview.md:144)
        "math_expert", (01-overview.md:145)
        model_client=model_client, (01-overview.md:146)
        system_message="You are a math expert.", (01-overview.md:147)
        description="A math expert assistant.", (01-overview.md:148)
        model_client_stream=True, (01-overview.md:149)
    ) (01-overview.md:150)
    math_agent_tool = AgentTool(math_agent, return_value_as_last_message=True) (01-overview.md:151)
    chemistry_agent = AssistantAgent( (01-overview.md:153)
        "chemistry_expert", (01-overview.md:154)
        model_client=model_client, (01-overview.md:155)
        system_message="You are a chemistry expert.", (01-overview.md:156)
        description="A chemistry expert assistant.", (01-overview.md:157)
        model_client_stream=True, (01-overview.md:158)
    ) (01-overview.md:159)
    chemistry_agent_tool = AgentTool(chemistry_agent, return_value_as_last_message=True) (01-overview.md:160)
    agent = AssistantAgent( (01-overview.md:162)
        "assistant", (01-overview.md:163)
        system_message="You are a general assistant. Use expert tools when needed.", (01-overview.md:164)
        model_client=model_client, (01-overview.md:165)
        model_client_stream=True, (01-overview.md:166)
        tools=[math_agent_tool, chemistry_agent_tool], (01-overview.md:167)
        max_tool_iterations=10, (01-overview.md:168)
    ) (01-overview.md:169)
    await Console(agent.run_stream(task="What is the integral of x^2?")) (01-overview.md:170)
    await Console(agent.run_stream(task="What is the molecular weight of water?")) (01-overview.md:171)
```

| Parameter | Value (verbatim) |
|---|---|
| `math_expert.system_message` | `"You are a math expert."` (01-overview.md:147) |
| `chemistry_expert.system_message` | `"You are a chemistry expert."` (01-overview.md:156) |
| `AgentTool` flag | `return_value_as_last_message=True` (01-overview.md:151, 01-overview.md:160) |
| `assistant.tools` | `[math_agent_tool, chemistry_agent_tool]` (01-overview.md:167) |
| `max_tool_iterations` | `10` (01-overview.md:168) |

Advanced orchestrations are pointed to `AgentChat documentation` at `https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/index.html` (01-overview.md:177-178).

## AutoGen Studio — no-code GUI
Covers Studio prototyping scope, non-production caution, and launch command (01-overview.md:182-197).

Verbatim:

```
Use AutoGen Studio to prototype and run multi-agent workflows without writing code. (01-overview.md:184)
```

```
autogenstudio ui --port 8080 --appdir ./my-app (01-overview.md:196)
```

| Flag | Value (verbatim) |
|---|---|
| `--port` | `8080` (01-overview.md:196) |
| `--appdir` | `./my-app` (01-overview.md:196) |
| URL | `http://localhost:8080` (01-overview.md:196) |

Studio is explicitly not production-ready and lacks deployed-app authentication/security, with a pointer to the `security note` at `https://microsoft.github.io/autogen/dev/user-guide/autogenstudio-user-guide/index.html#a-note-on-security` (01-overview.md:186-190).

## Why AutoGen — layered framework and developer tools
Covers Core, AgentChat, Extensions layers plus Studio, Bench, and Magentic-One (01-overview.md:201-224).

| Layer / tool | Role stated (verbatim summary) |
|---|---|
| Core API (`./python/packages/autogen-core/`) | Implements message passing, event-driven agents, and local and distributed runtime; also supports cross-language support for .NET and Python (01-overview.md:211) |
| AgentChat API (`./python/packages/autogen-agentchat/`) | Implements simpler but opinionated API for rapid prototyping built on Core API, closest to v0.2, supports two-agent chat and group chats (01-overview.md:212) |
| Extensions API (`./python/packages/autogen-ext/`) | Enables first- and third-party extensions; supports LLM clients such as OpenAI and AzureOpenAI and capabilities such as code execution (01-overview.md:213) |
| AutoGen Studio (`./python/packages/autogen-studio/`) | Provides no-code GUI for building multi-agent applications (01-overview.md:221) |
| AutoGen Bench (`./python/packages/agbench/`) | Provides benchmarking suite for evaluating agent performance (01-overview.md:222) |
| Magentic-One (`./python/packages/magentic-one-cli/`) | State-of-the-art multi-agent team built with AgentChat and Extensions APIs handling web browsing, code execution, and file handling (01-overview.md:224) |

Pioneering context is stated verbatim as `Pioneered in Microsoft Research, AutoGen opened the door to experimental multi-agent orchestration patterns that inspired the community` (01-overview.md:207).

## Where to go next and macro components
Covers language entry points and the eight top-level macro components (01-overview.md:230-250).

New-project guidance points to Microsoft Agent Framework and existing users to the migration guide at `https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/`, with current AutoGen docs as fallback (01-overview.md:232-234). Language entry points shown are Python (`./python`), .NET (`./dotnet`), and Studio (`./python/packages/autogen-studio`) (01-overview.md:238).

Macro-component list verbatim (01-overview.md:243-250):

```
.azure/ (01-overview.md:243)
.devcontainer/ (01-overview.md:244)
.github/ (01-overview.md:245)
docs/ (01-overview.md:246)
dotnet/ (01-overview.md:247)
protos/ (01-overview.md:248)
python/ (01-overview.md:249)
top-level-files/ (01-overview.md:250)
```

No truncated files were noted in the chunk; all claims above are grounded in the README and macro-component list in `01-overview.md:1-251`.

**Covers:** README project definition, maintenance-mode status, installation, Hello World / MCP / AgentTool quickstarts, AutoGen Studio launch, layered framework design, Magentic-One example, next-step links, macro-component list
