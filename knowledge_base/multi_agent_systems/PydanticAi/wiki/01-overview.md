> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Pydantic AI is the typed Python AI SDK — an extensible agent loop plus image generation, embeddings, voice, and durable execution that runs the same agent behind any interface against any model.
## Key points
- Pydantic AI is described as `the Python AI SDK: a typed, extensible agent loop with every model a string swap away` (`README.md:32`).
- The same agent runs behind a web frontend, in the terminal, on a voice call, on a durable background queue, in GitHub Actions, or as a plain object you call `run()` on (`README.md:32`).
- Image generation and embeddings ship in the same box, while Pydantic Graph (typed control flow) and Pydantic Evals (pytest-style agent testing) are separate packages (`README.md:32`).
- Pydantic AI Harness snaps on capabilities for complex, long-running work — memory, guardrails, sub-agents, planning, context management, persistence, up to a complete coding agent (`README.md:34`).
- Observability and model access are covered by Pydantic Logfire (whole-app observability), Pydantic AI Gateway (one key for every model with cost monitoring, self-hostable), plain-OpenTelemetry instrumentation, `genai-prices` pricing data, and the Monty sandboxed Python interpreter (`README.md:36`).
- The documented scope runs `from simple typed data extraction to complex, long-running multi-agent collaboration` via Pydantic AI plus Pydantic AI Harness (`README.md:44`).
- Complete documentation is published at `pydantic.dev/docs/ai` (`README.md:38`).
---
## Positioning (`README.md`)
> `Agents, realtime voice, image generation, embeddings. Every model, every interface, typed end to end.` (`README.md:27`).
> `How Python does AI` (`README.md:16`).

Verbatim positioning claim (`README.md:32`):
> `**Pydantic AI** is the Python AI SDK: a typed, [extensible](https://pydantic.dev/docs/ai/guides/extensibility/) agent loop with [every model](https://pydantic.dev/docs/ai/models/overview/) a string swap away. The same agent [runs everywhere you need it](https://pydantic.dev/docs/ai/overview/interfaces/): behind a [web frontend](https://pydantic.dev/docs/ai/integrations/ui/overview/), in the [terminal](https://pydantic.dev/docs/ai/integrations/cli/), on a [voice call](https://pydantic.dev/docs/ai/realtime/overview/), on a [durable background queue](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/), in [GitHub Actions](https://pydantic.dev/docs/ai/harness/gh-aw/), or as a plain object you call [`run()`](https://pydantic.dev/docs/ai/core-concepts/agent/#running-agents) on. [Image generation](https://pydantic.dev/docs/ai/guides/image-generation/) and [embeddings](https://pydantic.dev/docs/ai/guides/embeddings/) come in the same box; [Pydantic Graph](https://pydantic.dev/docs/ai/graph/graph/) and [Pydantic Evals](https://pydantic.dev/docs/ai/evals/evals/) are separate packages, for typed control flow and for testing agent behavior the way pytest tests code.`

Harness claim (`README.md:34`):
> `[**Pydantic AI Harness**](https://pydantic.dev/docs/ai/harness/) has everything an agent needs for complex, long-running work, snapped on as [capabilities](https://pydantic.dev/docs/ai/capabilities/overview/), from [memory](https://pydantic.dev/docs/ai/harness/memory/), [guardrails](https://pydantic.dev/docs/ai/harness/guardrails/), and [sub-agents](https://pydantic.dev/docs/ai/harness/subagents/) to [planning](https://pydantic.dev/docs/ai/harness/planning/), [context management](https://pydantic.dev/docs/ai/harness/compaction/), and [persistence](https://pydantic.dev/docs/ai/core-concepts/persistence/), up to a complete [coding agent](https://pydantic.dev/docs/ai/harness/coder/).`

Platform claim (`README.md:36`):
> `[Pydantic Logfire](https://pydantic.dev/logfire?utm_source=github&utm_medium=readme&utm_campaign=pydantic-ai) is the AI observability platform that sees your whole app, not just the LLM calls, and the [Pydantic AI Gateway](https://pydantic.dev/ai-gateway?utm_source=github&utm_medium=readme&utm_campaign=pydantic-ai) is one key for every model with real-time cost monitoring and budget control; the Gateway self-hosts if you would rather, and our [instrumentation](https://pydantic.dev/docs/ai/integrations/logfire/) is plain OpenTelemetry, so any backend you already run works. Underneath both, [genai-prices](https://github.com/pydantic/genai-prices) keeps model pricing current, and [Monty](https://github.com/pydantic/monty) is the sandboxed Python interpreter that runs model-written code.`

| Interface / surface | Where the same agent runs |
|---|---|
| Web frontend | `behind a [web frontend](https://pydantic.dev/docs/ai/integrations/ui/overview/)` (`README.md:32`) |
| Terminal | `in the [terminal](https://pydantic.dev/docs/ai/integrations/cli/)` (`README.md:32`) |
| Voice call | `on a [voice call](https://pydantic.dev/docs/ai/realtime/overview/)` (`README.md:32`) |
| Durable background queue | `on a [durable background queue](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/)` (`README.md:32`) |
| GitHub Actions | `in [GitHub Actions](https://pydantic.dev/docs/ai/harness/gh-aw/)` (`README.md:32`) |
| Plain object | `as a plain object you call [`run()`](https://pydantic.dev/docs/ai/core-concepts/agent/#running-agents) on` (`README.md:32`) |

## What are you building? (`README.md:42-44`)
> `From simple typed data extraction to complex, long-running multi-agent collaboration, Pydantic AI and [Pydantic AI Harness](https://pydantic.dev/docs/ai/harness/) have got you covered.` (`README.md:44`).

### Coding agent (`README.md:48-89`)
Workspace-rooted file access, allowlisted shell, repo orientation, planning, and context management that survives long sessions, shown here with web search and a second-opinion advisor snapped on alongside (`README.md:50`).

Install (`README.md:52-54`):
```
uv add pydantic-ai pydantic-ai-harness
```

Verbatim construction (`README.md:56-70`):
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

Exact parameter names: `Agent('anthropic:claude-fable-5-1', capabilities=[...])` with entries `Coder()`, `WebSearch()`, `Advisor('openai:gpt-6-sol')`, then `agent.to_cli_sync()` (`README.md:61-69`).

`Coder` is `a regular [combined capability](https://pydantic.dev/docs/ai/capabilities/custom/#composition-and-middleware-semantics), not a black box: use it whole, or use the blocks it bundles directly; the two are equivalent` (`README.md:72`):
```python
capabilities = [
    FileSystem('.'), Shell(cwd='.'), RepoContext(), SubAgents(...),
    ClearToolResults(), WarnNearLimits(), ToolOutputLimits(), RepairToolArguments(),
]
```
(`README.md:75-79`).

Try-before-code via the exported `coder_agent` with `clai` (the Pydantic AI CLI) through `uvx` (`README.md:81`):
```bash
uvx --with pydantic-ai-harness clai -a pydantic_ai_harness.coder:coder_agent -m anthropic:claude-fable-5
```
(`README.md:83-85`).

| Next step | Target |
|---|---|
| Build this | `Coder`, from the Harness (`README.md:87`) |
| Run it on GitHub | `GitHub Agentic Workflows`, on issues, pull requests or a schedule (`README.md:89`) |

### Data extraction (`README.md:93-130`)
Give the agent an output type and tools, and every run comes back validated and typed (`README.md:95`).

Install (`README.md:97-99`):
```
uv add pydantic-ai
```

Verbatim construction (`README.md:101-126`):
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

Exact parameter names: `Agent('openai:gpt-6-sol', output_type=Sentiment)`; tool signature `recent_reviews(ctx: RunContext, product: str) -> list[str]`; run call `agent.run_sync('How are people feeling about the Extract app?')` with `result.output` (`README.md:114-125`).

Tool contract (`README.md:128`):
> `The [`@agent.tool`](https://pydantic.dev/docs/ai/tools-toolsets/tools/) function receives a [`RunContext`](https://pydantic.dev/docs/ai/core-concepts/dependencies/) that carries your dependencies in; the rest of its signature and its docstring become the tool schema, arguments are validated before your code runs, and the run is guaranteed to return a `Sentiment`, so your IDE, type checker, and the LLM all agree on the returned type.`

| Next step | Target |
|---|---|
| Build this | `Agents`, `Function Tools`, and `Structured Output` (`README.md:130`) |

### Durable workflow (`README.md:134-169`)
Attach `TemporalDurability` and the same agent runs inside a Temporal workflow under durable execution: every model and tool call becomes a durable activity, so a run working through a background queue survives restarts, failures, and long waits (`README.md:136`).

Install (`README.md:138-140`):
```
uv add "pydantic-ai[temporal]"
```

Verbatim construction (`README.md:142-164`):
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

Exact parameter names: `Agent('openai:gpt-6-sol', instructions='Research the topic and write a structured brief.', name='researcher', capabilities=[WebSearch(), WebFetch(), TemporalDurability()])`; workflow class `ResearchWorkflow(PydanticAIWorkflow)` with `__pydantic_ai_agents__ = [agent]` and `@workflow.run async def run(self, topic: str) -> str` (`README.md:149-164`).

Attachment variants (`README.md:167`):
> `[DBOS](https://pydantic.dev/docs/ai/capabilities/durable_execution/dbos/) and [Prefect](https://pydantic.dev/docs/ai/capabilities/durable_execution/prefect/) attach the same way, first-party and co-maintained, with [Restate, AWS Lambda, Kitaru, Airflow, and Absurd](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/) integrations besides.`

| Next step | Target |
|---|---|
| Build this | `Durable Execution` (`README.md:169`) |

### Realtime voice (`README.md:173-206`)
Put the same agent on a live voice session, tools and capabilities included (`README.md:175`).

Install (`README.md:177-179`):
```
uv add "pydantic-ai[openai-realtime]"
```

Verbatim construction (`README.md:181-201`):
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

Exact parameter names: `Agent(instructions='You are a helpful voice assistant.', capabilities=[MCP('https://internal.example.com/mcp')])`; `@agent.tool_plain def order_status(order_id: str) -> str`; `agent.realtime('openai:gpt-realtime-2.1').session()` with `session.send_audio`, `session.stream_audio`, `session.stream_transcripts()` (`README.md:187-201`).

Runtime claim (`README.md:204`):
> `The model calls your tools mid-conversation while it keeps talking, and every session is [instrumented](https://pydantic.dev/docs/ai/integrations/logfire/); voice is just another frontend, on OpenAI Realtime, Gemini Live, Azure, and xAI Grok Voice.`

| Next step | Target |
|---|---|
| Build this | `Realtime Voice` (`README.md:206`) |

### Image generation (`README.md:210-228`) — source sentence truncated
Generate an image with a dedicated image model, no agent run required (`README.md:212`).

Install (`README.md:214-216`):
```
uv add pydantic-ai
```

Verbatim construction (`README.md:218-225`):
```python
from pathlib import Path

from pydantic_ai import ImageGenerator

generator = ImageGenerator('openai:gpt-image-2')
result = generator.generate_sync('A minimalist logo for a coffee shop called Extract.')
Path('logo.png').write_bytes(result.image.data)
```

Exact parameter names: `ImageGenerator('openai:gpt-image-2')`, `generator.generate_sync('A minimalist logo for a coffee shop called Extract.')`, `result.image.data` (`README.md:222-225`).

Truncation note: the chunk cuts the follow-up sentence mid-link at `That [standalone image API](https://pydantic.dev/docs/ai/guides/image-generation/) is for when your application decides; when an agent run decides, there is [provider-native generation](https://pydantic.dev/docs/ai/tools-toolsets/native-tools/#image-generatio` (`README.md:228`), so the provider-native-generation clause past `image-generatio` is not covered here.

## Macro components (`01-overview.md:230-247`)
Chunk-level directory inventory (`01-overview.md:232-247`):

| Entry | Chunk line |
|---|---|
| `.agents/` | `01-overview.md:232` |
| `.claude/` | `01-overview.md:233` |
| `.gemini/` | `01-overview.md:234` |
| `.github/` | `01-overview.md:235` |
| `.macroscope/` | `01-overview.md:236` |
| `agent_docs/` | `01-overview.md:237` |
| `clai/` | `01-overview.md:238` |
| `docs/` | `01-overview.md:239` |
| `examples/` | `01-overview.md:240` |
| `pydantic_ai_slim/` | `01-overview.md:241` |
| `pydantic_evals/` | `01-overview.md:242` |
| `pydantic_graph/` | `01-overview.md:243` |
| `scripts/` | `01-overview.md:244` |
| `src/` | `01-overview.md:245` |
| `tests/` | `01-overview.md:246` |
| `top-level-files/` | `01-overview.md:247` |

No other truncated files were noted in this chunk besides the `README.md:228` image-generation sentence cut above.

**Covers:** `README.md`, repo-root macro-component inventory (`.agents/`, `.claude/`, `.gemini/`, `.github/`, `.macroscope/`, `agent_docs/`, `clai/`, `docs/`, `examples/`, `pydantic_ai_slim/`, `pydantic_evals/`, `pydantic_graph/`, `scripts/`, `src/`, `tests/`, `top-level-files/`)
