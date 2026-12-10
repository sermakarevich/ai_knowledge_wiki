> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Index is a state-of-the-art open-source browser agent that autonomously executes complex web tasks, turning any website into an accessible API integrable with a few lines of code (01-overview.md:9).
## Key points
- Index is a browser agent that autonomously executes complex web tasks and turns any website into an accessible API (01-overview.md:9).
- Index is powered by reasoning LLMs with vision capabilities: Gemini 2.5 Pro, Claude 3.7 Sonnet with extended thinking, OpenAI o4-mini, and Gemini 2.5 Flash (01-overview.md:11-15).
- Index installs via `pip install lmnr-index` for project use and runs interactively via `index run` (01-overview.md:16-17).
- Index supports structured output via Pydantic schemas for reliable data extraction (01-overview.md:18).
- Index is available as a serverless API and via Chat UI, and supports advanced browser-agent observability powered by Laminar (01-overview.md:19-21).
- Index is used via code (`Agent`, providers), via CLI (`index run`, `--local-chrome`), and via API (`LaminarClient.agent.run`), with tracing enabled via `Laminar.initialize()` (01-overview.md:62-99, 01-overview.md:103-114, 01-overview.md:146-155, 01-overview.md:172-193, 01-overview.md:198-206).
- The repo's macro components are `.github/`, `evals/`, `index/`, `tests/`, and top-level files (01-overview.md:218-225).
---
## Purpose and features
Index autonomously executes complex web tasks and turns any website into an accessible API integrable with just a few lines of code (01-overview.md:9).

Supported models (01-overview.md:11-15):

| Model | Note in chunk |
|---|---|
| Gemini 2.5 Pro | really fast and accurate |
| Claude 3.7 Sonnet with extended thinking | reliable and accurate |
| OpenAI o4-mini | depending on the reasoning effort, provides good balance between speed, cost and accuracy |
| Gemini 2.5 Flash | really fast, cheap, and good for less complex tasks |

Distribution and integrations (01-overview.md:16-21):

| Entry point | Verbatim excerpt |
|---|---|
| pip install | `pip install lmnr-index` |
| interactive CLI | `index run` |
| structured output | Supports structured output via Pydantic schemas for reliable data extraction. |
| serverless API | Index is also available as a serverless API. |
| Chat UI | You can also try out Index via Chat UI. |
| observability | Supports advanced browser agent observability powered by open-source platform Laminar. |

Full documentation is referenced as `https://docs.lmnr.ai/index-agent/getting-started` (01-overview.md:31).

## Install dependencies
Verbatim install block (01-overview.md:35-43):
```bash
pip install lmnr-index 'lmnr[all]'


# Install playwright
playwright install chromium
```

## Setup model API keys
API keys are set up in `.env` in the project root (01-overview.md:49-58). Verbatim:
```
GEMINI_API_KEY=
ANTHROPIC_API_KEY=
OPENAI_API_KEY=


# Optional, to trace the agent's actions and record browser session
LMNR_PROJECT_API_KEY=
```

| Env var | Purpose per chunk |
|---|---|
| `GEMINI_API_KEY` | model API key |
| `ANTHROPIC_API_KEY` | model API key |
| `OPENAI_API_KEY` | model API key |
| `LMNR_PROJECT_API_KEY` | Optional, to trace the agent's actions and record browser session |

## Run Index with code
Verbatim example (01-overview.md:62-99):
```python
import asyncio
from index import Agent, GeminiProvider
from pydantic import BaseModel
from lmnr import Laminar
import os



# to trace the agent's actions and record browser session
Laminar.initialize()



# Define Pydantic schema for structured output
class NewsSummary(BaseModel):
    title: str
    summary: str

async def main():

    llm = GeminiProvider(model="gemini-2.5-pro-preview-05-06")
    agent = Agent(llm=llm)

    # Example of getting structured output
    output = await agent.run(
        prompt="Navigate to news.ycombinator.com, find a post about AI, extract its title and provide a concise summary.",
        output_model=NewsSummary
    )
    
    summary = NewsSummary.model_validate(output.result.content)
    print(f"Title: {summary.title}")
    print(f"Summary: {summary.summary}")
    
if __name__ == "__main__":
    asyncio.run(main())
```

Exact parameter names in this flow are `llm=llm` on `Agent`, `model="gemini-2.5-pro-preview-05-06"` on `GeminiProvider`, and `prompt=` plus `output_model=NewsSummary` on `agent.run` (01-overview.md:84-91), with result read via `output.result.content` validated by `NewsSummary.model_validate` (01-overview.md:93).

## Run Index with CLI
Index CLI features (01-overview.md:105-109):
- Browser state persistence between sessions
- Follow-up messages with support for "give human control" action
- Real-time streaming updates
- Beautiful terminal UI using Textual

Run command (01-overview.md:111-114):
```bash
index run
```

Example output excerpt (01-overview.md:118-142):
```
Loaded existing browser state
╭───────────────────── Interactive Mode ─────────────────────╮
│ Index Browser Agent Interactive Mode                       │
│ Type your message and press Enter. The agent will respond. │
│ Press Ctrl+C to exit.                                      │
╰────────────────────────────────────────────────────────────╯

Choose an LLM model:
1. Gemini 2.5 Flash
2. Claude 3.7 Sonnet
3. OpenAI o4-mini
Select model [1/2] (1): 3
Using OpenAI model: o4-mini
Loaded existing browser state

Your message: go to lmnr.ai, summarize pricing page

Agent is working...
Step 1: Opening lmnr.ai
Step 2: Opening Pricing page
Step 3: Scrolling for more pricing details
Step 4: Scrolling back up to view pricing tiers
Step 5: Provided concise summary of the three pricing tiers
```

## Running CLI with a personal Chrome instance
Index can use a personal Chrome browser instance instead of launching a new browser, with the stated advantage that all existing logged-in sessions will be available (01-overview.md:148). Verbatim (01-overview.md:150-155):
```bash


# Basic usage with default Chrome path
index run --local-chrome
```

| Flag | Meaning per chunk |
|---|---|
| `--local-chrome` | use personal Chrome browser instance instead of launching a new browser |

## Use Index via API
The chunk states the easiest way to use Index in production is with serverless API, which manages remote browser sessions, agent infrastructure and browser observability, and that to get started a project API key is created in Laminar (01-overview.md:161).

Install Laminar (01-overview.md:165-168):
```bash
pip install lmnr
```

Verbatim API use (01-overview.md:172-193):
```python
from lmnr import Laminar, LaminarClient


# Initialize tracing
Laminar.initialize(project_api_key="your_api_key")



# Initialize the client
client = LaminarClient(project_api_key="your_api_key")

for chunk in client.agent.run(
    stream=True,
    model_provider="gemini",
    model="gemini-2.5-pro-preview-05-06",
    prompt="Navigate to news.ycombinator.com, find a post about AI, and summarize it"
):
    print(chunk)
    
```

Exact parameter names are `project_api_key="your_api_key"` on `Laminar.initialize` and `LaminarClient`, and `stream=True`, `model_provider="gemini"`, `model="gemini-2.5-pro-preview-05-06"`, `prompt=` on `client.agent.run` (01-overview.md:178-190).

## Browser agent observability
Both code run and API run provide advanced browser observability; tracing and browser-session recording require initializing Laminar tracing before running the agent (01-overview.md:200). Verbatim (01-overview.md:202-206):
```python
from lmnr import Laminar

Laminar.initialize(project_api_key="your_api_key")
```

This yields full observability on the agent's actions synced with the browser session in the Laminar platform (01-overview.md:208).

## Macro components
Repo macro components listed in the chunk (01-overview.md:218-225):
- `.github/`
- `evals/`
- `index/`
- `tests/`
- top-level-files/

**Covers:** `01-overview.md` chunk (README purpose/features at 01-overview.md:9-21, install at 01-overview.md:35-43, env setup at 01-overview.md:49-58, code run at 01-overview.md:62-99, CLI at 01-overview.md:103-142, local Chrome at 01-overview.md:146-155, API use at 01-overview.md:159-193, observability at 01-overview.md:198-208, macro components at 01-overview.md:218-225)
