[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** ControlFlow is a Python framework for building agentic AI workflows by defining observable tasks, assigning specialized agents, and combining tasks into flows (01-overview.md:16, 01-overview.md:20-22).
## Key points
- ControlFlow is described as "a Python framework for building agentic AI workflows" (01-overview.md:16).
- The framework's workflow model is: create discrete observable tasks, assign one or more specialized agents per task, and combine tasks into a flow (01-overview.md:20-22).
- The repo is archived: the next-generation ControlFlow engine was merged into the Marvin agentic framework (01-overview.md:8).
- The simplest workflow is one task with a default agent and automatic thread management via `cf.run("...")` (01-overview.md:27, 01-overview.md:30-34).
- ControlFlow supports structured, type-safe results, e.g. `result_type=ResearchProposal` with a Pydantic `BaseModel` (01-overview.md:50, 01-overview.md:84-91, 01-overview.md:104-108).
- ControlFlow supports interactive tasks (`interactive=True`), task dependencies (`depends_on=[user_input]`), and flow-shared context via `@cf.flow` (01-overview.md:98-108, 01-overview.md:148).
- Installation is `pip install controlflow` with OpenAI as default provider requiring `OPENAI_API_KEY`, and other providers covered by LLM configuration docs (01-overview.md:62-74).
- Native observability is via full Prefect 3.0 support, alongside ecosystem integration with existing code, tools, and the broader AI ecosystem (01-overview.md:54-55).
---
## Status
> [!IMPORTANT] "Please note: next-generation ControlFlow engine was merged into the [Marvin](https://github.com/prefecthq/marvin) agentic framework, and this repo has been archived." (01-overview.md:8)

## Definition
"ControlFlow is a Python framework for building agentic AI workflows." (01-overview.md:16)

"ControlFlow provides a structured, developer-focused framework for defining workflows and delegating work to LLMs, without sacrificing control or transparency:" (01-overview.md:18)

| Capability | Chunk wording |
|---|---|
| Tasks | "Create discrete, observable [tasks](https://controlflow.ai/concepts/tasks) for an AI to work on." (01-overview.md:20) |
| Agents | "Assign one or more specialized AI [agents](https://controlflow.ai/concepts/agents) to each task." (01-overview.md:21) |
| Flows | "Combine tasks into a [flow](https://controlflow.ai/concepts/flows) to orchestrate more complex behaviors." (01-overview.md:22) |

## Minimal example
"The simplest ControlFlow workflow has one task, a default agent, and automatic thread management:" (01-overview.md:27)

```python
import controlflow as cf

result = cf.run("Write a short poem about artificial intelligence")

print(result)
```
(01-overview.md:30-34)

Result quoted in chunk (01-overview.md:36-42):
```
In circuits and code, a mind does bloom,
With algorithms weaving through the gloom.
A spark of thought in silicon's embrace,
Artificial intelligence finds its place.
```

## Why ControlFlow
"ControlFlow addresses the challenges of building AI-powered applications that are both powerful and predictable:" (01-overview.md:47)

| Claim | Chunk wording |
|---|---|
| Task-centric architecture | "Break complex AI workflows into manageable, observable steps." (01-overview.md:49) |
| Structured results | "Bridge the gap between AI and traditional software with type-safe, validated outputs." (01-overview.md:50) |
| Specialized agents | "Deploy task-specific AI agents for efficient problem-solving." (01-overview.md:51) |
| Flexible control | "Continuously tune the balance of control and autonomy in your workflows." (01-overview.md:52) |
| Multi-agent orchestration | "Coordinate multiple AI agents within a single workflow or task." (01-overview.md:53) |
| Native observability | "Monitor and debug your AI workflows with full Prefect 3.0 support." (01-overview.md:54) |
| Ecosystem integration | "Seamlessly work with your existing code, tools, and the broader AI ecosystem." (01-overview.md:55) |

## Installation and configuration
"Install ControlFlow with `pip`:" (01-overview.md:62)

```bash
pip install controlflow
```
(01-overview.md:64-66)

| Setting | Value / meaning |
|---|---|
| Default LLM provider | "ControlFlow's default provider is OpenAI" (01-overview.md:68) |
| `OPENAI_API_KEY` | Required environment variable for the default OpenAI provider: `export OPENAI_API_KEY=your-api-key` (01-overview.md:68-72) |
| Other providers | "To use a different LLM provider, [see the LLM configuration docs](https://controlflow.ai/guides/configure-llms)." (01-overview.md:74) |

## Multi-step workflow example
"Here's a more involved example that showcases user interaction, a multi-step workflow, and structured outputs:" (01-overview.md:81)

```python
import controlflow as cf
from pydantic import BaseModel


class ResearchProposal(BaseModel):
    title: str
    abstract: str
    key_points: list[str]


@cf.flow
def research_proposal_flow():

    # Task 1: Get the research topic from the user
    user_input = cf.Task(
        "Work with the user to choose a research topic",
        interactive=True,
    )

    # Task 2: Generate a structured research proposal
    proposal = cf.run(
        "Generate a structured research proposal",
        result_type=ResearchProposal,
        depends_on=[user_input]
    )

    return proposal


result = research_proposal_flow()

print(result.model_dump_json(indent=2))
```
(01-overview.md:83-116)

Exact parameter names used in this example: `interactive=True` (01-overview.md:100), `result_type=ResearchProposal` (01-overview.md:106), `depends_on=[user_input]` (01-overview.md:107).

Flow semantics quoted: "ControlFlow is automatically managing a `flow`, or a shared context for a series of tasks. You can switch between standard Python functions and agentic tasks at any time, making it easy to incrementally build out complex workflows." (01-overview.md:148)

The chunk also quotes the example conversation (`Agent: Hello! I'm here to help you choose a research topic...` / `User: Yes, I'm interested in LLM agentic workflows`) and the resulting JSON proposal with `title`, `abstract`, and `key_points` (01-overview.md:121-144).

## Learn more
"To dive deeper into ControlFlow:" (01-overview.md:154)

- "[Read the full documentation](https://controlflow.ai)" (01-overview.md:156)
- "[Explore example projects](https://controlflow.ai/examples)" (01-overview.md:157)
- "[Join our community on Slack](https://prefect.io/slack)" (01-overview.md:158)

## Macro components
The chunk lists top-level macro components (01-overview.md:160-167):

- `.github/` (01-overview.md:162)
- `docs/` (01-overview.md:163)
- `examples/` (01-overview.md:164)
- `src/` (01-overview.md:165)
- `tests/` (01-overview.md:166)
- `top-level-files/` (01-overview.md:167)

**Covers:** README repo overview in `chunks/01-overview.md` (ControlFlow definition, minimal `cf.run` example, why-ControlFlow claims, `pip install controlflow` + `OPENAI_API_KEY` setup, `@cf.flow` / `cf.Task(interactive=True)` / `result_type` / `depends_on` workflow example, archived-into-Marvin notice, macro-component list: `.github/`, `docs/`, `examples/`, `src/`, `tests/`, `top-level-files/`)
