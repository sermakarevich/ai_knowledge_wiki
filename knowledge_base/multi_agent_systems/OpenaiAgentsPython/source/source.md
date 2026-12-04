PDF: https://github.com/openai/openai-agents-python
# openai/openai-agents-python
Source: https://github.com/openai/openai-agents-python
Kind: repo
Fetched: 2026-10-08T11:23:44.298627+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# openai/openai-agents-python

Commit: 26345c1e45ebede8e2fc9b0bc7341dedab5e01fc

## README

# OpenAI Agents SDK [![PyPI](https://img.shields.io/pypi/v/openai-agents?label=pypi%20package)](https://pypi.org/project/openai-agents/)

The OpenAI Agents SDK is a lightweight yet powerful framework for building multi-agent workflows. It is provider-agnostic, supporting the OpenAI Responses and Chat Completions APIs, as well as 100+ other LLMs.

<img src="https://cdn.openai.com/API/docs/images/orchestration.png" alt="Image of the Agents Tracing UI" style="max-height: 803px;">

> [!NOTE]
> Looking for the JavaScript/TypeScript version? Check out [Agents SDK JS/TS](https://github.com/openai/openai-agents-js).



### Core concepts:

1. [**Agents**](https://openai.github.io/openai-agents-python/agents): LLMs configured with instructions, tools, guardrails, and handoffs
1. [**Sandbox agents**](https://openai.github.io/openai-agents-python/sandbox_agents): Agents preconfigured to work with a container to perform work over long time horizons.
1. [**Realtime agents**](https://openai.github.io/openai-agents-python/realtime/quickstart/): Build powerful voice agents with `gpt-realtime-2.1` and full agent features
1. [**Voice agents**](https://openai.github.io/openai-agents-python/voice/quickstart/): Build voice pipelines that combine speech-to-text, an agent workflow, and text-to-speech
1. **[Agents as tools](https://openai.github.io/openai-agents-python/tools/#agents-as-tools) / [Handoffs](https://openai.github.io/openai-agents-python/handoffs/)**: Delegating to other agents for specific tasks
1. [**Tools**](https://openai.github.io/openai-agents-python/tools/): Various Tools let agents take actions (functions, MCP, hosted tools)
1. [**Guardrails**](https://openai.github.io/openai-agents-python/guardrails/): Configurable safety checks for input and output validation
1. [**Human in the loop**](https://openai.github.io/openai-agents-python/human_in_the_loop/): Built-in mechanisms for involving humans across agent runs
1. [**Sessions**](https://openai.github.io/openai-agents-python/sessions/): Automatic conversation history management across agent runs
1. [**Tracing**](https://openai.github.io/openai-agents-python/tracing/): Built-in tracking of agent runs, allowing you to view, debug and optimize your workflows

Explore the [examples](https://github.com/openai/openai-agents-python/tree/main/examples) directory to see the SDK in action, and read our [documentation](https://openai.github.io/openai-agents-python/) for more details.



## Get started

To get started, set up your Python environment (Python 3.10 or newer required), and then install OpenAI Agents SDK package.



### venv

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install openai-agents
```

For voice support, install with the optional `voice` group: `pip install 'openai-agents[voice]'`. For Redis session support, install with the optional `redis` group: `pip install 'openai-agents[redis]'`.



### uv

If you're familiar with [uv](https://docs.astral.sh/uv/), installing the package would be even easier:

```bash
uv init
uv add openai-agents
```

For voice support, install with the optional `voice` group: `uv add 'openai-agents[voice]'`. For Redis session support, install with the optional `redis` group: `uv add 'openai-agents[redis]'`.



## Run your first agents

The SDK supports four primary ways to run agents. Set the `OPENAI_API_KEY` environment variable before running any of these examples.



### Run a text agent

Use a text `Agent` for workflows that do not need a persistent realtime connection or a sandbox workspace.

```python
from agents import Agent, Runner

agent = Agent(name="Assistant", instructions="You are a helpful assistant")

result = Runner.run_sync(agent, "Write a haiku about recursion in programming.")
print(result.final_output)



# Infinite loop's dance.
```

(_For Jupyter notebook users, see [hello_world_jupyter.ipynb](https://github.com/openai/openai-agents-python/blob/main/examples/basic/hello_world_jupyter.ipynb)_)



### Run a sandbox agent

Use a [`SandboxAgent`](https://openai.github.io/openai-agents-python/sandbox_agents) when the agent needs to inspect files, run commands, apply patches, or preserve workspace state across longer tasks.

This example uses `UnixLocalSandboxClient`, which is supported on macOS and Linux. On Windows, use `DockerSandboxClient` with the `openai-agents[docker]` extra or a hosted sandbox client instead; see [Sandbox clients](https://openai.github.io/openai-agents-python/sandbox/clients/) for setup details.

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



### Run a realtime agent

Use a [`RealtimeAgent`](https://openai.github.io/openai-agents-python/realtime/quickstart/) for low-latency, server-side voice and multimodal experiences over WebSocket.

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



### Run a voice agent

Use a [`VoicePipeline`](https://openai.github.io/openai-agents-python/voice/quickstart/) to turn audio into text, run an agent workflow, and stream generated speech.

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

Explore the [examples](https://github.com/openai/openai-agents-python/tree/main/examples) directory to see the SDK in action, and read our [documentation](https://openai.github.io/openai-agents-python/) for more details.

## pyproject.toml

```
[project]
name = "openai-agents"
version = "0.23.1"
description = "OpenAI Agents SDK"
readme = "README.md"
requires-python = ">=3.10"
license = "MIT"
authors = [{ name = "OpenAI", email = "support@openai.com" }]
dependencies = [
    "openai>=3.0.0,<4",
    "pydantic>=2.12.2, <3",
    "griffelib>=2, <3",
    "typing-extensions>=4.12.2, <5",
    "requests>=2.0, <3",
    "websockets>=15.0, <17",
    "mcp>=1.19.0, <3; python_version >= '3.10'",
    # Security floors for transitive runtime dependencies.
    "httpx2>=2.12.0",
    "pyjwt>=2.15.0",
    "python-multipart>=0.0.31",
    "starlette>=1.3.1",
    "urllib3>=2.8.0",
]
classifiers = [
    "Typing :: Typed",
    "Intended Audience :: Developers",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Programming Language :: Python :: 3.14",
    "Operating System :: OS Independent",
    "Topic :: Software Development :: Libraries :: Python Modules",
    "License :: OSI Approved :: MIT License",
]

[project.urls]
Homepage = "https://openai.github.io/openai-agents-python/"
Repository = "https://github.com/openai/openai-agents-python"

[project.optional-dependencies]
# Protobuf exclusions retain patched 5.x and 6.x releases (GHSA-7gcm-g887-7qv7).
voice = ["numpy>=2.2.0, <3; python_version>='3.10'", "websockets>=15.0, <17"]
viz = ["graphviz>=0.17"]
litellm = ["litellm>=1.83.0", "aiohttp>=3.14.3,<4", "filelock>=3.20.3"]
any-llm = [
    "any-llm-sdk>=1.11.0, <2; python_version >= '3.11'",
    "pygments>=2.20.0; python_version >= '3.11'",
]
realtime = ["websockets>=15.0, <17"]
sqlalchemy = ["SQLAlchemy[asyncio]>=2.0", "asyncpg>=0.29.0"]
encrypt = ["cryptography>=45.0,<51"]
redis = ["redis>=7"]
dapr = [
    "dapr>=1.16.0",
    "grpcio>=1.60.0",
    "aiohttp>=3.14.3,<4",
    "protobuf>=5.29.6,!=6.30.*,!=6.31.*,!=6.32.*,!=6.33.0.*,!=6.33.1.*,!=6.33.2.*,!=6.33.3.*,!=6.33.4.*",
]
mongodb = ["pymongo>=4.14"]
docker = ["docker>=6.1"]
blaxel = ["blaxel>=0.2.50", "aiohttp>=3.14.3,<4"]
daytona = [
    "daytona>=0.155.0",
    "aiohttp>=3.14.3,<4",
    "protobuf>=5.29.6,!=6.30.*,!=6.31.*,!=6.32.*,!=6.33.0.*,!=6.33.1.*,!=6.33.2.*,!=6.33.3.*,!=6.33.4.*",
]
cloudflare = ["aiohttp>=3.14.3,<4"]
e2b = [
    "e2b==2.31.0",
    "e2b-code-interpreter==2.8.1",
    "h2>=4.4.1",
    "protobuf>=5.29.6,!=6.30.*,!=6.31.*,!=6.32.*,!=6.33.0.*,!=6.33.1.*,!=6.33.2.*,!=6.33.3.*,!=6.33.4.*",
    "pygments>=2.20.0",
]
modal = [
    "modal==1.4.3",
    "aiohttp>=3.14.3,<4",
    "cbor2>=5.9.0",
    "h2>=4.4.1",
    "protobuf>=5.29.6,!=6.30.*,!=6.31.*,!=6.32.*,!=6.33.0.*,!=6.33.1.*,!=6.33.2.*,!=6.33.3.*,!=6.33.4.*",
    "pygments>=2.20.0",
]
runloop = ["runloop_api_client>=1.16.0,<2.0.0"]
vercel = ["vercel-sandbox>=0.7.0,<0.8", "cbor2>=5.9.0"]
s3 = ["boto3>=1.34"]
temporal = [
    "temporalio==1.33.0",
    "textual>=8.2.3,<8.3",
    "protobuf>=5.29.6,!=6.30.*,!=6.31.*,!=6.32.*,!=6.33.0.*,!=6.33.1.*,!=6.33.2.*,!=6.33.3.*,!=6.33.4.*",
    "pygments>=2.20.0",
]

[dependency-groups]
dev = [
  "mypy",
  "ruff==0.16.8",
  "pytest>=9.0.3",
  "pytest-asyncio",
  "pytest-mock>=3.14.0",
  "pytest-xdist",
  "rich>=13.1.0, <15",
  "mkdocs>=1.6.0",
  "mkdocs-material>=9.7.7",
  "pymdown-extensions>=11.0.1",
  "pygments>=2.20.0",
  "mkdocstrings[python]>=0.28.0",
  "mkdocs-static-i18n",
  "coverage>=7.6.12",
  "playwright==1.50.0",
  "inline-snapshot>=0.20.7",
  "pynput",
  "types-pynput",
  "sounddevice",
  "textual",
  "websockets",
  "graphviz",
  "mkdocs-static-i18n>=1.3.0",
  "eval-type-backport>=0.2.2",
  "fastapi >= 0.110.0, <1",
  "aiosqlite>=0.21.0",
  "cryptography>=45.0,<51",
  "fakeredis>=2.31.3",
  "dapr>=1.14.0",
  "aiohttp>=3.14.3,<4",
  "protobuf>=5.29.6,!=6.30.*,!=6.31.*,!=6.32.*,!=6.33.0.*,!=6.33.1.*,!=6.33.2.*,!=6.33.3.*,!=6.33.4.*",
  "grpcio>=1.60.0",
  "pyright==1.1.408",
  "pymongo>=4.14",
  "twilio>=9,<10",
]

[tool.uv.workspace]
members = ["agents"]

[tool.uv.sources]
agents = { workspace = true }

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build]
exclude = [
    "/.agents",
    "/.github",
    "/.tmp*",
    "/.uv*",
    "/integration_tests",
]

[tool.hatch.build.targets.wheel]
packages = ["src/agents"]


[tool.ruff]
line-length = 100
target-version = "py310"

[tool.ruff.format]
# Translated documentation is generated; format only the English source.
exclude = ["docs/ja/**", "docs/ko/**", "docs/zh/**"]

[tool.ruff.lint]
select = [
  "E",  # pycodestyle errors
  "W",  # pycodestyle warnings
  "F",  # pyflakes
  "I",  # isort
  "B",  # flake8-bugbear
  "C4", # flake8-comprehensions
  "ASYNC", # flake8-async
  "DTZ005", # datetime.now() without a timezone
  "G004", # logging statement uses f-string
  "RUF006", # unowned asyncio tasks
  "RUF012", # mutable class attributes without ClassVar
  "RUF100", # unused noqa directives
  "TRY201", # needless exception name in raise statements
  "UP", # pyupgrade
]
isort = { combine-as-imports = true, known-first-party = ["agents"] }
logger-objects = ["agents.logger.logger"]

[tool.ruff.lint.pydocstyle]
convention = "google"

[tool.ruff.lint.per-file-ignores]
"examples/**/*.py" = ["ASYNC", "DTZ005", "E501", "G004", "RUF006", "RUF012", "RUF100"]
"examples/**/*.ipynb" = ["RUF100"]
"tests/**/*.py" = ["ASYNC", "RUF006", "RUF012", "RUF100"]

[tool.mypy]
strict = true
disallow_incomplete_defs = false
disallow_untyped_defs = false
disallow_untyped_calls = false

[[tool.mypy.overrides]]
module = "sounddevice.*"
ignore_missing_imports = true

[[tool.mypy.overrides]]
module = ["modal", "modal.*"]
ignore_missing_imports = true

[[tool.mypy.overrides]]
module = ["e2b", "e2b.*"]
ignore_missing_imports = true

[[tool.mypy.overrides]]
module = ["daytona", "daytona.*"]
ignore_missing_imports = true

[[tool.mypy.overrides]]
module = ["runloop_api_client", "runloop_api_client.*"]
ignore_missing_imports = true

[[tool.mypy.overrides]]
module = ["blaxel", "blaxel.*"]
ignore_missing_imports = true

[[tool.mypy.overrides]]
module = ["vercel", "vercel.*"]
ignore_missing_imports = true

[tool.coverage.run]
source = ["src/agents"]
omit = [
  "tests/*",
  "src/agents/sandbox/sandboxes/*.py",
  "src/agents/sandbox/task_context.py",
  "src/agents/sandbox/task_runtime.py",
  "src/agents/sandbox/materialization.py",
  "src/agents/sandbox/entries/artifacts.py",
  "src/agents/sandbox/entries/mounts/*.py",
  "src/agents/sandbox/util/checksums.py",
  "src/agents/sandbox/util/deep_merge.py",
  "src/agents/sandbox/util/github.py",
  "src/agents/sandbox/util/iterator_io.py",
  "src/agents/sandbox/util/parse_utils.py",
  "src/agents/sandbox/util/tar_utils.py",
]

[tool.coverage.report]
show_missing = true
sort = "-Cover"
exclude_also = [
  # This is only executed while typechecking
  "if TYPE_CHECKING:",
  "@abc.abstractmethod",
  "raise NotImplementedError",
  "logger.debug",
]

[tool.pytest.ini_options]
asyncio_mode = "auto"
asyncio_default_fixture_loop_scope = "session"
testpaths = ["tests"]
filterwarnings = [
  # This is a warning that is expected to happen: we have an async filter that raises an exception
  "ignore:coroutine 'test_async_input_filter_fails.<locals>.invalid_input_filter' was never awaited:RuntimeWarning",
]
markers = [
  "allow_call_model_methods: mark test as allowing calls to real model implementations",
  "requires_native_macos_sandbox: mark test as requiring its own macOS sandbox-exec process",
  "review_optional: mark a slow subsystem-specific test that an unrelated iterative review check may omit",
  "serial: mark test as requiring exclusive execution after all xdist workers exit",
]

[tool.inline-snapshot]
format-command = "ruff format --stdin-filename {filename}"

[tool.uv]
exclude-newer = "7 days"
exclude-newer-package = { openai = false }
index-strategy = "first-index"

[tool.uv.pip]
exclude-newer = "7 days"
exclude-newer-package = { openai = false }
index-strategy = "first-index"

```

## Top-level layout

- .agents/ (dir, 68 files, ~12033 lines)
- .gitattributes (~2 lines)
- .github/ (dir, 32 files, ~4551 lines)
- .gitignore (~165 lines)
- .prettierrc (~11 lines)
- .release-please-manifest.json (~3 lines)
- .vscode/ (dir, 2 files, ~21 lines)
- AGENTS.md (~214 lines)
- CHANGELOG.md (~160 lines)
- CLAUDE.md (~214 lines)
- CONTRIBUTING.md (~82 lines)
- docs/ (dir, 410 files, ~44896 lines)
- examples/ (dir, 321 files, ~37056 lines)
- integration_tests/ (dir, 40 files, ~9553 lines)
- LICENSE (~21 lines)
- Makefile (~239 lines)
- mkdocs.yml (~376 lines)
- PLANS.md (~100 lines)
- pyproject.toml (~282 lines)
- pyrightconfig.json (~16 lines)
- README.md (~194 lines)
- release-please-config.json (~32 lines)
- SECURITY.md (~42 lines)
- src/ (dir, 328 files, ~137165 lines)
- tests/ (dir, 465 files, ~350503 lines)
- uv.lock (~5000 lines)

