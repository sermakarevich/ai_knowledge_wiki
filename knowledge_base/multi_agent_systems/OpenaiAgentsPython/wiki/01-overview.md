> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** The OpenAI Agents SDK is a lightweight, provider-agnostic Python framework for building multi-agent workflows over text, sandbox, realtime, and voice run modes.
## Key points
- The SDK is a lightweight yet powerful framework for building multi-agent workflows, provider-agnostic across OpenAI Responses/Chat Completions APIs plus 100+ other LLMs (README.md:9).
- Core building blocks are Agents, Sandbox agents, Realtime agents, Voice agents, agents-as-tools/handoffs, Tools, Guardrails, Human in the loop, Sessions, and Tracing (README.md:20-29).
- Setup requires Python 3.10 or newer and `pip install openai-agents` or `uv add openai-agents`, with optional `voice`, `redis`, and `docker` extras (README.md:37-62).
- The SDK supports four primary run modes — text `Agent`, `SandboxAgent`, `RealtimeAgent`, and `VoicePipeline` — all requiring `OPENAI_API_KEY` (README.md:68-68).
- A text agent is created with `Agent(name="Assistant", instructions="...")` and run with `Runner.run_sync(agent, "...")` returning `result.final_output` (README.md:77-82).
- A sandbox agent uses `SandboxAgent` with `default_manifest`/`Manifest`/`GitRepo` entries and `RunConfig(sandbox=SandboxRunConfig(client=...))`, using `UnixLocalSandboxClient` on macOS/Linux or `DockerSandboxClient` on Windows (README.md:95-117).
- A realtime agent uses `RealtimeAgent` plus `RealtimeRunner(...).run()` over WebSocket with `session.send_message(...)` and `audio` / `history_added` / `agent_end` events (README.md:126-150).
- A voice agent uses `VoicePipeline(workflow=SingleAgentVoiceWorkflow(agent))` with `AudioInput` and `pipeline.run(audio_input)` streamed via `voice_stream_event_audio` events (README.md:160-180).
---
## Core concepts
The repo positions ten concepts as the SDK surface (README.md:18-29):

| Concept | What the chunk says it is |
|---|---|
| Agents | LLMs configured with instructions, tools, guardrails, and handoffs (README.md:20) |
| Sandbox agents | Agents preconfigured to work with a container over long time horizons (README.md:21) |
| Realtime agents | Voice agents with `gpt-realtime-2.1` and full agent features (README.md:22) |
| Voice agents | Pipelines combining speech-to-text, an agent workflow, and text-to-speech (README.md:23) |
| Agents as tools / Handoffs | Delegating to other agents for specific tasks (README.md:24) |
| Tools | Let agents take actions: functions, MCP, hosted tools (README.md:25) |
| Guardrails | Configurable safety checks for input and output validation (README.md:26) |
| Human in the loop | Built-in mechanisms for involving humans across agent runs (README.md:27) |
| Sessions | Automatic conversation history management across agent runs (README.md:28) |
| Tracing | Built-in tracking of agent runs to view, debug and optimize workflows (README.md:29) |

Pointer claims in the chunk: examples live in `examples/` and full details in the docs site (README.md:31, README.md:187).

## Get started
Requires Python 3.10 or newer (README.md:37):

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install openai-agents
```
verbatim from (README.md:44-46).

Or with `uv` (README.md:55-60):

```bash
uv init
uv add openai-agents
```
verbatim from (README.md:58-59).

| Optional group | Install flag | Purpose stated in chunk |
|---|---|---|
| `voice` | `pip install 'openai-agents[voice]'` / `uv add 'openai-agents[voice]'` | Voice support (README.md:49, README.md:62) |
| `redis` | `pip install 'openai-agents[redis]'` / `uv add 'openai-agents[redis]'` | Redis session support (README.md:49, README.md:62) |
| `docker` | `openai-agents[docker]` extra | `DockerSandboxClient` on Windows (README.md:97) |

## Run modes
Set `OPENAI_API_KEY` before running any example (README.md:68). Four primary ways to run agents (README.md:68):

| Mode | Entry point | When to use per chunk |
|---|---|---|
| Text agent | `Agent` + `Runner` | Workflows without a persistent realtime connection or sandbox workspace (README.md:74) |
| Sandbox agent | `SandboxAgent` + `Runner` + `RunConfig`/`SandboxRunConfig` | Inspect files, run commands, apply patches, preserve workspace state (README.md:95) |
| Realtime agent | `RealtimeAgent` + `RealtimeRunner` | Low-latency server-side voice and multimodal over WebSocket (README.md:126) |
| Voice agent | `VoicePipeline` + `SingleAgentVoiceWorkflow` | Audio to text, agent workflow, streamed speech (README.md:160) |

### Run a text agent
Verbatim minimal example (README.md:77-82):

```python
from agents import Agent, Runner

agent = Agent(name="Assistant", instructions="You are a helpful assistant")

result = Runner.run_sync(agent, "Write a haiku about recursion in programming.")
print(result.final_output)
```

Exact parameter names: `name`, `instructions` on `Agent`; positional `agent` and prompt string on `Runner.run_sync`; output attribute `final_output` (README.md:79-82). Jupyter users are pointed at `examples/basic/hello_world_jupyter.ipynb` (README.md:89).

### Run a sandbox agent
Verbatim example (README.md:100-119):

```python
from agents import Runner
from agents.run import RunConfig
from agents.sandbox import Manifest, SandboxAgent, SandboxRunConfig
from agents.sandbox.entries import GitRepo
from agents.sandbox.sandboxes import UnixLocalSandboxClient

agent = SandboxAgent(
    name="Workspace Assistant",
    instructions="Inspect the sandbox workspace before answering.",
    default_manifest=Manifest(
        entries={"repo": GitRepo(repo="openai/openai-agents-python", ref="main")}
    ),
)

result = Runner.run_sync(
    agent,
    "Inspect the repo README and summarize what this project does.",
    run_config=RunConfig(sandbox=SandboxRunConfig(client=UnixLocalSandboxClient())),
)
print(result.final_output)
```

Exact parameter names: `name`, `instructions`, `default_manifest` on `SandboxAgent`; `entries` on `Manifest` with `{"repo": GitRepo(repo=..., ref=...)}`; `run_config=RunConfig(sandbox=SandboxRunConfig(client=...))` on `Runner.run_sync` (README.md:106-117). Client selection: `UnixLocalSandboxClient` on macOS/Linux, `DockerSandboxClient` with the `openai-agents[docker]` extra or a hosted sandbox client on Windows (README.md:97).

### Run a realtime agent
Verbatim example (README.md:129-154):

```python
import asyncio
from agents.realtime import RealtimeAgent, RealtimeRunner


async def main() -> None:
    agent = RealtimeAgent(
        name="Assistant", instructions="You are a helpful voice assistant. Keep responses short."
    )
    runner = RealtimeRunner(starting_agent=agent)
    session = await runner.run()

    async with session:
        await session.send_message("Say hello in one short sentence.")
        async for event in session:
            if event.type == "audio":
                # Forward or play event.audio.data.
                pass
            elif event.type == "history_added":
                print(event.item)
            elif event.type == "agent_end":
                break


if __name__ == "__main__":
    asyncio.run(main())
```

Exact parameter names: `name`, `instructions` on `RealtimeAgent`; `starting_agent` on `RealtimeRunner`; `session.send_message(...)`, `event.type` values `"audio"` / `"history_added"` / `"agent_end"`, `event.audio.data`, `event.item` (README.md:134-149).

### Run a voice agent
Verbatim example (README.md:163-185):

```python
import asyncio

import numpy as np

from agents import Agent
from agents.voice import AudioInput, SingleAgentVoiceWorkflow, VoicePipeline


async def main() -> None:
    agent = Agent(name="Assistant", instructions="You are a helpful voice assistant.")
    pipeline = VoicePipeline(workflow=SingleAgentVoiceWorkflow(agent))
    audio_input = AudioInput(buffer=np.zeros(24000 * 3, dtype=np.int16))

    result = await pipeline.run(audio_input)
    async for event in result.stream():
        if event.type == "voice_stream_event_audio":
            # Forward or play event.data.
            pass


if __name__ == "__main__":
    asyncio.run(main())
```

Exact parameter names: `name`, `instructions` on `Agent`; `workflow` on `VoicePipeline`; `SingleAgentVoiceWorkflow(agent)`; `buffer` on `AudioInput`; `result.stream()` with `event.type == "voice_stream_event_audio"` and `event.data` (README.md:172-180).

## Macro components
Top-level tree listed by the chunk (README.md:191-198):

- `.agents/` (README.md:191)
- `.github/` (README.md:192)
- `docs/` (README.md:193)
- `examples/` (README.md:194)
- `integration_tests/` (README.md:195)
- `src/` (README.md:196)
- `tests/` (README.md:197)
- `top-level-files/` (README.md:198)

No truncated files are noted in this chunk.

**Covers:** README (`README.md` purpose, core concepts, install, four run modes); repo top-level macro-component list (`.agents/`, `.github/`, `docs/`, `examples/`, `integration_tests/`, `src/`, `tests/`, `top-level-files/`)
