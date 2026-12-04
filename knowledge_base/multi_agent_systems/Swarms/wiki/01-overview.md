[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Swarms is an enterprise-grade, production-ready multi-agent orchestration framework built around Agents and prebuilt Swarm topologies.
## Key points
- Swarms is described as "The Enterprise-Grade Production-Ready Multi-Agent Orchestration Framework" (README.md:58).
- It claims to be a "reliable, scalable, and adaptive multi-agent orchestration framework" with "production-ready, prebuilt multi-agent architectures, including sequential, concurrent, and hierarchical systems" (README.md:60).
- It offers "backward compatibility with leading agent frameworks and interoperability with protocols such as MCP, x402, skills, and much more" (README.md:60).
- An `Agent` is "the fundamental building block of a swarm — an autonomous entity powered by an LLM + Tools + Memory" (README.md:146).
- A `Swarm` "consists of multiple agents working together," exemplified by a two-agent `SequentialWorkflow` where "the researcher's output feeds into the writer's input" (README.md:284, README.md:311).
- Agents are made MCP-enabled by setting `mcp_url` or `mcp_urls`, while `MCPDeployer` performs the reverse by turning "any agent, or any swarm, into an MCP server" (README.md:212, README.md:238).
- The repository top-level layout comprises `.github/`, `examples/`, `scripts/`, `swarms/`, `tests/`, and `top-level-files/` (README.md:342, README.md:343, README.md:344, README.md:345, README.md:346, README.md:347).
---
## Positioning
> Swarms, The Enterprise-Grade Production-Ready Multi-Agent Orchestration Framework (README.md:58)

Verbatim positioning claim (README.md:60):

```text
Swarms is the most reliable, scalable, and adaptive multi-agent orchestration framework available today. We provide a comprehensive suite of production-ready, prebuilt multi-agent architectures, including sequential, concurrent, and hierarchical systems. Additionally, Swarms offers backward compatibility with leading agent frameworks and interoperability with protocols such as MCP, x402, skills, and much more.
```

## Installation
Four install paths are documented (README.md:65, README.md:73, README.md:83, README.md:91):

```bash
$ pip3 install -U swarms (README.md:68)
$ uv pip install swarms (README.md:78)
$ poetry add swarms (README.md:86)
$ git clone https://github.com/kyegomez/swarms.git (README.md:97)
$ cd swarms (README.md:98)
$ pip install -r requirements.txt (README.md:99)
```

## Environment configuration
Documented variables (README.md:130, README.md:135):

```text
OPENAI_API_KEY=""
WORKSPACE_DIR="agent_workspace"
ANTHROPIC_API_KEY=""
GROQ_API_KEY=""
```

| Variable | Value shown |
|---|---|
| `OPENAI_API_KEY` | `""` |
| `WORKSPACE_DIR` | `"agent_workspace"` |
| `ANTHROPIC_API_KEY` | `""` |
| `GROQ_API_KEY` | `""` |

## Agent primitive
An **Agent** is "the fundamental building block of a swarm—an autonomous entity powered by an LLM + Tools + Memory" (README.md:146):

```python
from swarms import Agent


# Initialize a new agent
agent = Agent(
    model_name="gpt-5.4", # Specify the LLM
    max_loops="auto",              # Set the number of interactions
    interactive=True,         # Enable interactive mode for real-time feedback
    temperature=None,
)


# Run the agent with a task
agent.run("What are the key benefits of using a multi-agent system?") (README.md:148, README.md:154, README.md:164)
```

Autonomous mode: setting `max_loops="auto"` "lets the agent decide for itself when the task is complete — it keeps reasoning and acting until it reaches a stopping condition, rather than halting after a fixed number of iterations" (README.md:171):

```python
agent = Agent(
    agent_name="Autonomous-Research-Agent",
    agent_description="An autonomous agent that conducts multi-step research independently.",
    system_prompt=(
        "You are an autonomous research agent. Break down complex tasks into steps, "
        "execute each step thoroughly, and signal completion only when the full task is done."
    ),
    model_name="gpt-5.4",
    max_loops="auto",       # Agent decides when it's done — no fixed iteration cap
    autosave=True,
    verbose=True,
) (README.md:176, README.md:184)
```

Guidance given: use `max_loops="auto"` for "Open-ended research or analysis tasks," "Tasks that require iterative refinement (e.g., write → review → revise)," and "Any workflow where the number of steps depends on intermediate results"; use fixed `max_loops` for "Latency-sensitive or cost-sensitive production pipelines" and "Tasks with a well-defined, bounded number of steps" (README.md:199, README.md:204).

## Swarm primitive
"A **Swarm** consists of multiple agents working together. This simple example creates a two-agent workflow for researching and writing a blog post" (README.md:284):

```python
from swarms import Agent, SequentialWorkflow


# Agent 1: The Researcher
researcher = Agent(
    agent_name="Researcher",
    system_prompt="Your job is to research the provided topic and provide a detailed summary.",
    model_name="gpt-5.4",
)


# Agent 2: The Writer
writer = Agent(
    agent_name="Writer",
    system_prompt="Your job is to take the research summary and write a beautiful, engaging blog post about it.",
    model_name="gpt-5.4",
)


# Create a sequential workflow where the researcher's output feeds into the writer's input
workflow = SequentialWorkflow(agents=[researcher, writer])


# Run the workflow on a task
final_post = workflow.run("The history and future of artificial intelligence")
print(final_post) (README.md:289, README.md:294, README.md:303, README.md:312, README.md:317)
```

## MCP integration
"The [Model Context Protocol (MCP)](https://modelcontextprotocol.io) lets agents easily access external tools and data by pointing to an MCP server URL, which automatically provides tools to the agent as needed. Agents become MCP-enabled by setting `mcp_url` or `mcp_urls`" (README.md:212):

```python
agent = Agent(
    agent_name="MCP-Agent",
    model_name="claude-sonnet-5",
    mcp_url="https://mcp.deepwiki.com/mcp",
    max_loops=1,
    temperature=None,
    max_tokens=16_000,
    reasoning_effort=None,
) (README.md:217)
```

Reverse direction: "`MCPDeployer` turns any agent, or any swarm, into an MCP server that other agents and MCP hosts can call, with an auth layer in front of it. Each target becomes one tool; pass a list or a dict to serve several from one server" (README.md:238):

```python
MCPDeployer(researcher, api_keys=["sk-local-dev"], port=8000).run() (README.md:253)
```

| Example | What it shows (README.md:273) |
|---|---|
| `single_agent_api_key.py` | One agent behind a static key |
| `multiple_agents_one_server.py` | Two agents, a `SequentialWorkflow` and two functions as separate tools |
| `custom_auth_per_tenant.py` | Your own async auth callable reading an `x-tenant` header |
| `token_verifier_with_scopes.py` | `TokenVerifier` with required scopes |
| `background_server_and_client_agent.py` | Serve, call from a second agent, and stop, all in one process |
| `examples/mcp/mcp_deployer/` | Every target kind, auth mode and transport |

Auth modes: "static API keys, your own `auth` callable that reads the request headers, or an `mcp` `TokenVerifier` with required scopes. A server with no auth configured refuses to start unless you pass `allow_anonymous=True`. Transports: streamable HTTP (default), SSE, or stdio for desktop MCP hosts" (README.md:271).

## Available multi-agent architectures
"`swarms` provides a variety of powerful, pre-built multi-agent architectures enabling you to orchestrate agents in various ways" (README.md:328):

| Architecture | Description | Best For |
|---|---|---|
| `SequentialWorkflow` | Agents execute tasks in a linear chain; the output of one agent becomes the input for the next. | Step-by-step processes such as data transformation pipelines and report generation. |
| `ConcurrentWorkflow` | Agents run tasks simultaneously for maximum efficiency. | High-throughput tasks such as batch processing and parallel data analysis. |
| `AgentRearrange` | Dynamically maps complex relationships (e.g., `a -> b, c`) between agents. | Flexible and adaptive workflows, task distribution, and dynamic routing. |
| `GraphWorkflow` | Orchestrates agents as nodes in a Directed Acyclic Graph (DAG). | Complex projects with intricate dependencies, such as software builds. |
| `MixtureOfAgents (MoA)` | Utilizes multiple expert agents in parallel and synthesizes their outputs. | Complex problem-solving and achieving state-of-the-art performance through collaboration. |
| `GroupChat` | Agents collaborate and make decisions through a conversational interface. | Real-time collaborative decision-making, negotiations, and brainstorming. |

Truncated in chunk: the `ForestSwarm` row is cut off at "Dynamically selects the mo" (README.md:338), so its full description and any further architecture rows are not included here.

## Top-level layout
Macro components listed (README.md:340):

```text
.github/
examples/
scripts/
swarms/
tests/
top-level-files/ (README.md:342, README.md:343, README.md:344, README.md:345, README.md:346, README.md:347)
```

**Covers:** README purpose/positioning/install/agent/swarm/MCP/architectures; top-level directories `.github/`, `examples/`, `scripts/`, `swarms/`, `tests/`, `top-level-files/`
