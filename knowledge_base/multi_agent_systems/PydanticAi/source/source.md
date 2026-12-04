PDF: https://github.com/pydantic/pydantic-ai (repo source; no PDF snapshot copied)

# pydantic/pydantic-ai
Source: https://github.com/pydantic/pydantic-ai
Kind: repo
Fetched: 2026-10-10T05:13:45.411586+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/2026-10-10
Topic: multi_agent_systems

# pydantic/pydantic-ai

Commit: 4c6fc3ce0ae28d4a69533ff1aa20695210b03d97

## README

<div align="center">
  <a href="https://pydantic.dev/docs/ai/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://pydantic.dev/docs/ai/img/pydantic-ai-dark.svg">
      <img src="https://pydantic.dev/docs/ai/img/pydantic-ai-light.svg" alt="Pydantic AI">
    </picture>
  </a>
</div>
<div align="center">
  <h3>How Python does AI</h3>
</div>
<div align="center">
  <a href="https://github.com/pydantic/pydantic-ai/actions/workflows/ci.yml?query=branch%3Amain"><img src="https://github.com/pydantic/pydantic-ai/actions/workflows/ci.yml/badge.svg?event=push" alt="CI"></a>
  <img src="https://img.shields.io/badge/coverage-100%25-brightgreen.svg" alt="Coverage">
  <a href="https://pypi.python.org/pypi/pydantic-ai"><img src="https://img.shields.io/pypi/v/pydantic-ai.svg" alt="PyPI"></a>
  <a href="https://github.com/pydantic/pydantic-ai"><img src="https://img.shields.io/pypi/pyversions/pydantic-ai.svg" alt="versions"></a>
  <a href="https://github.com/pydantic/pydantic-ai/blob/main/LICENSE"><img src="https://img.shields.io/github/license/pydantic/pydantic-ai.svg?v" alt="license"></a>
  <a href="https://logfire.pydantic.dev/docs/join-slack/"><img src="https://img.shields.io/badge/Slack-Join%20Slack-4A154B?logo=slack" alt="Join Slack" /></a>
</div>
<p align="center">
  Agents, realtime voice, image generation, embeddings. Every model, every interface, typed end to end.
</p>

---

**Pydantic AI** is the Python AI SDK: a typed, [extensible](https://pydantic.dev/docs/ai/guides/extensibility/) agent loop with [every model](https://pydantic.dev/docs/ai/models/overview/) a string swap away. The same agent [runs everywhere you need it](https://pydantic.dev/docs/ai/overview/interfaces/): behind a [web frontend](https://pydantic.dev/docs/ai/integrations/ui/overview/), in the [terminal](https://pydantic.dev/docs/ai/integrations/cli/), on a [voice call](https://pydantic.dev/docs/ai/realtime/overview/), on a [durable background queue](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/), in [GitHub Actions](https://pydantic.dev/docs/ai/harness/gh-aw/), or as a plain object you call [`run()`](https://pydantic.dev/docs/ai/core-concepts/agent/#running-agents) on. [Image generation](https://pydantic.dev/docs/ai/guides/image-generation/) and [embeddings](https://pydantic.dev/docs/ai/guides/embeddings/) come in the same box; [Pydantic Graph](https://pydantic.dev/docs/ai/graph/graph/) and [Pydantic Evals](https://pydantic.dev/docs/ai/evals/evals/) are separate packages, for typed control flow and for testing agent behavior the way pytest tests code.

**[Pydantic AI Harness](https://pydantic.dev/docs/ai/harness/)** has everything an agent needs for complex, long-running work, snapped on as [capabilities](https://pydantic.dev/docs/ai/capabilities/overview/), from [memory](https://pydantic.dev/docs/ai/harness/memory/), [guardrails](https://pydantic.dev/docs/ai/harness/guardrails/), and [sub-agents](https://pydantic.dev/docs/ai/harness/subagents/) to [planning](https://pydantic.dev/docs/ai/harness/planning/), [context management](https://pydantic.dev/docs/ai/harness/compaction/), and [persistence](https://pydantic.dev/docs/ai/core-concepts/persistence/), up to a complete [coding agent](https://pydantic.dev/docs/ai/harness/coder/).

[Pydantic Logfire](https://pydantic.dev/logfire?utm_source=github&utm_medium=readme&utm_campaign=pydantic-ai) is the AI observability platform that sees your whole app, not just the LLM calls, and the [Pydantic AI Gateway](https://pydantic.dev/ai-gateway?utm_source=github&utm_medium=readme&utm_campaign=pydantic-ai) is one key for every model with real-time cost monitoring and budget control; the Gateway self-hosts if you would rather, and our [instrumentation](https://pydantic.dev/docs/ai/integrations/logfire/) is plain OpenTelemetry, so any backend you already run works. Underneath both, [genai-prices](https://github.com/pydantic/genai-prices) keeps model pricing current, and [Monty](https://github.com/pydantic/monty) is the sandboxed Python interpreter that runs model-written code.

View the complete documentation at [pydantic.dev/docs/ai](https://pydantic.dev/docs/ai/).



## What are you building?

From simple typed data extraction to complex, long-running multi-agent collaboration, Pydantic AI and [Pydantic AI Harness](https://pydantic.dev/docs/ai/harness/) have got you covered.



### Coding agent

A complete coding agent in your terminal: workspace-rooted [file access](https://pydantic.dev/docs/ai/harness/filesystem/), allowlisted [shell](https://pydantic.dev/docs/ai/harness/shell/), [repo orientation](https://pydantic.dev/docs/ai/harness/repo-context/), [planning](https://pydantic.dev/docs/ai/harness/planning/), and [context management](https://pydantic.dev/docs/ai/harness/compaction/) that survives long sessions. Here with [web search](https://pydantic.dev/docs/ai/capabilities/web-search/) and a second-opinion [advisor](https://pydantic.dev/docs/ai/harness/advisor/) snapped on alongside:

```bash
uv add pydantic-ai pydantic-ai-harness
```

```python
from pydantic_ai import Agent
from pydantic_ai.capabilities import WebSearch
from pydantic_ai_harness import Advisor, Coder

agent = Agent(
    'anthropic:claude-fable-5-1',
    capabilities=[
        Coder(),  # files, shell, repo context, sub-agents, context management
        WebSearch(),  # look up docs and error messages on the web
        Advisor('openai:gpt-6-sol'),  # a second opinion from another model when stuck
    ],
)
agent.to_cli_sync()
```

[`Coder`](https://pydantic.dev/docs/ai/harness/coder/) is a regular [combined capability](https://pydantic.dev/docs/ai/capabilities/custom/#composition-and-middleware-semantics), not a black box: use it whole, or use the blocks it bundles directly; the two are equivalent:

```python
capabilities = [
    FileSystem('.'), Shell(cwd='.'), RepoContext(), SubAgents(...),
    ClearToolResults(), WarnNearLimits(), ToolOutputLimits(), RepairToolArguments(),
]
```

Run the file and you're chatting with the agent in your terminal. To try it before writing any code, run the exported [`coder_agent`](https://pydantic.dev/docs/ai/harness/coder/) with [`clai`](https://pydantic.dev/docs/ai/integrations/cli/#custom-agents) (the Pydantic AI CLI), via [`uvx`](https://docs.astral.sh/uv/guides/tools/):

```bash
uvx --with pydantic-ai-harness clai -a pydantic_ai_harness.coder:coder_agent -m anthropic:claude-fable-5
```

**Build this →** [Coder](https://pydantic.dev/docs/ai/harness/coder/), from the [Harness](https://pydantic.dev/docs/ai/harness/)

**Run it on GitHub →** [GitHub Agentic Workflows](https://pydantic.dev/docs/ai/harness/gh-aw/), on issues, pull requests or a schedule



### Data extraction

Give the agent an [output type](https://pydantic.dev/docs/ai/core-concepts/output/) and [tools](https://pydantic.dev/docs/ai/tools-toolsets/tools/), and every run comes back validated and typed:

```bash
uv add pydantic-ai
```

```python
from typing import Literal

from pydantic import BaseModel, Field

from pydantic_ai import Agent, RunContext


class Sentiment(BaseModel):
    label: Literal['positive', 'negative', 'neutral']
    score: float = Field(ge=-1, le=1)


agent = Agent('openai:gpt-6-sol', output_type=Sentiment)


@agent.tool
def recent_reviews(ctx: RunContext, product: str) -> list[str]:
    """Fetch recent review snippets for a product."""
    return ['The new release fixed everything I complained about!']


result = agent.run_sync('How are people feeling about the Extract app?')
print(result.output)
#> label='positive' score=0.9
```

The [`@agent.tool`](https://pydantic.dev/docs/ai/tools-toolsets/tools/) function receives a [`RunContext`](https://pydantic.dev/docs/ai/core-concepts/dependencies/) that carries your dependencies in; the rest of its signature and its docstring become the tool schema, arguments are validated before your code runs, and the run is guaranteed to return a `Sentiment`, so your IDE, type checker, and the LLM all agree on the returned type.

**Build this →** [Agents](https://pydantic.dev/docs/ai/core-concepts/agent/), [Function Tools](https://pydantic.dev/docs/ai/tools-toolsets/tools/), and [Structured Output](https://pydantic.dev/docs/ai/core-concepts/output/)



### Durable workflow

Attach [`TemporalDurability`](https://pydantic.dev/docs/ai/capabilities/durable_execution/temporal/) and the same agent runs inside a [Temporal](https://pydantic.dev/docs/ai/capabilities/durable_execution/temporal/) workflow under [durable execution](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/): every model and tool call becomes a durable activity, so a run working through a background queue survives restarts, failures, and long waits:

```bash
uv add "pydantic-ai[temporal]"
```

```python
from temporalio import workflow

from pydantic_ai import Agent
from pydantic_ai.capabilities import WebFetch, WebSearch
from pydantic_ai.durable_exec.temporal import PydanticAIWorkflow, TemporalDurability

agent = Agent(
    'openai:gpt-6-sol',
    instructions='Research the topic and write a structured brief.',
    name='researcher',
    capabilities=[WebSearch(), WebFetch(), TemporalDurability()],
)


@workflow.defn
class ResearchWorkflow(PydanticAIWorkflow):
    __pydantic_ai_agents__ = [agent]

    @workflow.run
    async def run(self, topic: str) -> str:
        result = await agent.run(f'Write a brief on: {topic}')
        return result.output
```

[DBOS](https://pydantic.dev/docs/ai/capabilities/durable_execution/dbos/) and [Prefect](https://pydantic.dev/docs/ai/capabilities/durable_execution/prefect/) attach the same way, first-party and co-maintained, with [Restate, AWS Lambda, Kitaru, Airflow, and Absurd](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/) integrations besides.

**Build this →** [Durable Execution](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/)



### Realtime voice

Put the same agent on a live voice session, [tools](https://pydantic.dev/docs/ai/realtime/tools/) and [capabilities](https://pydantic.dev/docs/ai/realtime/capabilities/) included:

```bash
uv add "pydantic-ai[openai-realtime]"
```

```python
import asyncio

from pydantic_ai import Agent
from pydantic_ai.capabilities import MCP

agent = Agent(
    instructions='You are a helpful voice assistant.',
    capabilities=[MCP('https://internal.example.com/mcp')],  # capabilities work in voice too
)

@agent.tool_plain
def order_status(order_id: str) -> str:
    """Look up the status of an order."""
    return f'Order {order_id}: shipped, arriving Thursday.'

async with agent.realtime('openai:gpt-realtime-2.1').session() as session:
    microphone = asyncio.create_task(session.send_audio(microphone_chunks()))  # your microphone → the model
    speaker = asyncio.create_task(play_audio(session.stream_audio()))  # model audio → your speaker
    async for part in session.stream_transcripts():
        print(f'{part.speaker}: {part.transcript}')
```

The model calls your tools mid-conversation while it keeps talking, and every session is [instrumented](https://pydantic.dev/docs/ai/integrations/logfire/); voice is just another frontend, on OpenAI Realtime, Gemini Live, Azure, and xAI Grok Voice.

**Build this →** [Realtime Voice](https://pydantic.dev/docs/ai/realtime/overview/)



### Image generation

Generate an image with a dedicated image model, no agent run required:

```bash
uv add pydantic-ai
```

```python
from pathlib import Path

from pydantic_ai import ImageGenerator

generator = ImageGenerator('openai:gpt-image-2')
result = generator.generate_sync('A minimalist logo for a coffee shop called Extract.')
Path('logo.png').write_bytes(result.image.data)
```

That [standalone image API](https://pydantic.dev/docs/ai/guides/image-generation/) is for when your application decides; when an agent run decides, there is [provider-native generation](https://pydantic.dev/docs/ai/tools-toolsets/native-tools/#image-generatio

... (truncated, 12337 more characters)

## pyproject.toml

```
[build-system]
requires = ["hatchling", "uv-dynamic-versioning>=0.7.0"]
build-backend = "hatchling.build"

[tool.hatch.version]
source = "uv-dynamic-versioning"

[tool.uv-dynamic-versioning]
vcs = "git"
style = "pep440"
bump = true

[project]
name = "pydantic-ai"
dynamic = ["version", "dependencies", "optional-dependencies"]
description = "AI Agent Framework, the Pydantic way"
authors = [
    { name = "Douwe Maan", email = "douwe@pydantic.dev" },
    { name = "David Sanchez", email = "david.sanchez@pydantic.dev" },
    { name = "Aditya Vardhan", email = "aditya@pydantic.dev" },
    { name = "David Montague", email = "david@pydantic.dev" },
    { name = "Marcelo Trylesinski", email = "marcelotryle@gmail.com" },
    { name = "Alex Hall", email = "alex@pydantic.dev" },
    { name = "Samuel Colvin", email = "samuel@pydantic.dev" },
]
license = "MIT"
license-files = ["LICENSE"]
readme = "README.md"
classifiers = [
    "Development Status :: 5 - Production/Stable",
    "Programming Language :: Python",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3 :: Only",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Programming Language :: Python :: 3.14",
    "Programming Language :: Python :: 3.15",
    "Intended Audience :: Developers",
    "Intended Audience :: Information Technology",
    "Operating System :: OS Independent",
    "Topic :: Internet",
    "Topic :: Scientific/Engineering :: Artificial Intelligence",
    "Topic :: Software Development :: Libraries :: Python Modules",
    "Framework :: Pydantic",
    "Framework :: Pydantic :: 2",
]
requires-python = ">=3.11"

[tool.hatch.metadata.hooks.uv-dynamic-versioning]
dependencies = [
    "pydantic-ai-slim[openai,anthropic,google,cli,mcp,evals,web,logfire]=={{ version }}",
]

[tool.hatch.metadata.hooks.uv-dynamic-versioning.optional-dependencies]
examples = ["pydantic-ai-examples=={{ version }}"]
dbos = ["pydantic-ai-slim[dbos]=={{ version }}"]
prefect = ["pydantic-ai-slim[prefect]=={{ version }}"]
sentence-transformers = ["pydantic-ai-slim[sentence-transformers]=={{ version }}"]
voyageai = ["pydantic-ai-slim[voyageai]=={{ version }}"]
# Opt-in extras forwarded from `pydantic-ai-slim` (some previously included in the
# default `pydantic-ai` install, others newly exposed here for convenience).
# Exposed at the root so users (and CI's `uv run --all-extras` matrix entry) can
# pull them through `pydantic-ai[<name>]`.
cohere = ["pydantic-ai-slim[cohere]=={{ version }}"]
mistral = ["pydantic-ai-slim[mistral]=={{ version }}"]
bedrock = ["pydantic-ai-slim[bedrock]=={{ version }}"]
bedrock-mantle = ["pydantic-ai-slim[bedrock-mantle]=={{ version }}"]
xai = ["pydantic-ai-slim[xai]=={{ version }}"]
groq = ["pydantic-ai-slim[groq]=={{ version }}"]
openrouter = ["pydantic-ai-slim[openrouter]=={{ version }}"]
huggingface = ["pydantic-ai-slim[huggingface]=={{ version }}"]
typesafe = ["pydantic-ai-slim[typesafe]=={{ version }}"]
ag-ui = ["pydantic-ai-slim[ag-ui]=={{ version }}"]
ui = ["pydantic-ai-slim[ui]=={{ version }}"]
duckduckgo = ["pydantic-ai-slim[duckduckgo]=={{ version }}"]
tavily = ["pydantic-ai-slim[tavily]=={{ version }}"]
exa = ["pydantic-ai-slim[exa]=={{ version }}"]
web-fetch = ["pydantic-ai-slim[web-fetch]=={{ version }}"]
retries = ["pydantic-ai-slim[retries]=={{ version }}"]
temporal = ["pydantic-ai-slim[temporal]=={{ version }}"]
spec = ["pydantic-ai-slim[spec]=={{ version }}"]
mcp-tasks = ["pydantic-ai-slim[mcp-tasks]=={{ version }}"]
realtime = ["pydantic-ai-slim[realtime]=={{ version }}"]
openai-realtime = ["pydantic-ai-slim[openai-realtime]=={{ version }}"]
google-realtime = ["pydantic-ai-slim[google-realtime]=={{ version }}"]
xai-realtime = ["pydantic-ai-slim[xai-realtime]=={{ version }}"]

[project.urls]
Homepage = "https://pydantic.dev/docs/ai/"
Source = "https://github.com/pydantic/pydantic-ai"
Documentation = "https://pydantic.dev/docs/ai/"
Changelog = "https://github.com/pydantic/pydantic-ai/releases"

[project.scripts]
pai = "pydantic_ai._cli:cli_exit" # TODO(v3): remove this alias; clai has been on PyPI since 2025-05. https://pypi.org/project/clai/#history

[tool.uv.sources]
pydantic-ai = { workspace = true }
pydantic-ai-slim = { workspace = true }
pydantic-evals = { workspace = true }
pydantic-graph = { workspace = true }
pydantic-ai-examples = { workspace = true }
pydantic-ai-harness = { workspace = true }
pydantic-clai2 = { workspace = true }

[tool.uv.workspace]
members = [
    "pydantic_ai_slim",
    "pydantic_evals",
    "pydantic_graph",
    "clai",
    "examples",
    "src/pydantic_ai_harness",
    "src/pydantic_clai2",
]

[tool.uv]
# `exclude-newer` relative durations need >= 0.9.17, `exclude-newer-package` `false` needs >= 0.9.25
required-version = ">=0.9.25"
default-groups = ["dev", "lint"]
exclude-newer = "7 days"
conflicts = [
    # The `mcp-tasks` extra lives in the FastMCP 4 / MCP SDK v2 universe, while the dev group
    # deliberately locks FastMCP 3 (the FastMCP 4 CI job layers `--with` overrides onto the
    # frozen lock). Lock-side forks only: pip resolves `[mcp,mcp-tasks]` together fine — in the
    # mcp-tasks fork the extra's pre-release floor opts the shared `fastmcp-slim` range into the
    # FastMCP 4 betas. Every `--all-extras` invocation in CI and the Makefile carries
    # `--no-extra mcp-tasks` to stay on the dev side of the fork.
    [
        { package = "pydantic-ai-slim", extra = "mcp-tasks" },
        { group = "dev" },
    ],
    [
        { package = "pydantic-ai", extra = "mcp-tasks" },
        { group = "dev" },
    ],
    # `pydantic-ai-harness[stackone]` needs FastMCP 3.
    [
        { package = "pydantic-ai-slim", extra = "mcp-tasks" },
        { package = "pydantic-ai-harness", extra = "stackone" },
    ],
    [
        { package = "pydantic-ai", extra = "mcp-tasks" },
        { package = "pydantic-ai-harness", extra = "stackone" },
    ],
]
constraint-dependencies = [
    "ray>=2.55.0",
    "authlib>=1.6.7",
    # Security-driven floors for purely transitive deps. Each line lifts the
    # minimum to the first patched release flagged by Dependabot so we don't
    # have to wait for upstream packages to bump.
    "urllib3>=2.7.0",
    "idna>=3.15",
    "cryptography>=48.0.1",
    "lxml>=6.1.0",
    "mako>=1.3.12",
    "pillow>=12.3.0",
    "pyarrow>=23.0.1",
    "pyasn1>=0.6.4",
    "pymdown-extensions>=10.21.3",
    "python-dotenv>=1.2.2",
    "pygments>=2.20.0",
    "xgrammar>=0.1.32",
    "langchain-core>=1.3.3",
    "langchain-text-splitters>=1.1.2",
    "langsmith>=0.8.18",
    "joserfc>=1.6.7",
    "pydantic-settings>=2.14.2",
    "setuptools>=83.0.0",
    "starlette>=1.3.1",
    "aiohttp>=3.14.1",
    "python-multipart>=0.0.31",
    "pyjwt>=2.13.0",
    "torch>=2.13.0",
    "transformers>=5.5.0",
]
# `browser-use` pins every one of its dependencies exactly (anyio, openai, anthropic, groq, pillow, ...),
# so resolving `pydantic-ai-harness[browser-use]` here would hold the whole workspace to those versions.
# The extra stays in the published metadata; this lock leaves it out, and the `harness browser-use`
# CI job installs it on its own to run and type-check `BrowserUse` against the versions users get.
exclude-dependencies = ["browser-use"]
build-constraint-dependencies = [
    # hatchling 1.32.0 (2026-08-11) bumped its default core metadata version to 2.5,
    # which the pinned gh-action-pypi-publish validator rejects as "not a valid
    # metadata version". Ceiling until the publish action (or PyPI's own validator)
    # catches up. Affects `uv build`'s PEP 517 build isolation, not runtime installs.
    # Not covered by `exclude-newer` above: hatchling 1.32.0 rolls out of that
    # 7-day window on 2026-08-18, so this needs its own explicit ceiling.
    "hatchling<1.32",
]

[tool.uv.exclude-newer-package]
# These are our own packages, not worth defending from supply chain attacks on them.
# `listentome` and `ca

... (truncated, 22594 more characters)
```

## Top-level layout

- .agents/ (dir, 9 files, ~1327 lines)
- .claude/ (dir, 5 files, ~327 lines)
- .gemini/ (dir, 1 files, ~2 lines)
- .gitattributes (~1 lines)
- .github/ (dir, 141 files, ~59672 lines)
- .gitignore (~78 lines)
- .macroscope/ (dir, 2 files, ~210 lines)
- .pre-commit-config.yaml (~91 lines)
- agent_docs/ (dir, 6 files, ~367 lines)
- AGENTS.md (~157 lines)
- CITATION.cff (~35 lines)
- clai/ (dir, 6 files, ~242 lines)
- CLAUDE.md (~157 lines)
- CONTRIBUTING.md (~214 lines)
- docs/ (dir, 354 files, ~70233 lines)
- examples/ (dir, 63 files, ~7599 lines)
- LICENSE (~21 lines)
- Makefile (~133 lines)
- pydantic_ai_slim/ (dir, 435 files, ~160939 lines)
- pydantic_evals/ (dir, 33 files, ~9703 lines)
- pydantic_graph/ (dir, 18 files, ~4756 lines)
- pyproject.toml (~667 lines)
- README.md (~364 lines)
- scripts/ (dir, 11 files, ~2969 lines)
- src/ (dir, 534 files, ~120282 lines)
- tests/ (dir, 2587 files, ~1719083 lines)
- uv.lock (~9575 lines)

