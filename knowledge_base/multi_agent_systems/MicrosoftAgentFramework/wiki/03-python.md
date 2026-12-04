> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Python SDK

**In one sentence:** The `python/` tree is a uv-workspace monorepo whose `agent-framework-core` package holds agents, chat clients, tools, sessions, vector stores, and workflows while ~40 provider, storage, protocol, and hosting packages plus a large `samples/` tree extend it.

## Key points

- `agent-framework-core` is the foundation package with core abstractions plus built-in OpenAI/Azure OpenAI support, and provider packages (`foundry`, `anthropic`, etc.) extend it with specific integrations (python/AGENTS.md:78-80).
- The root `agent_framework` public API is lazy-loaded from `packages/core/agent_framework/__init__.py` with typing in `__init__.pyi`, and all three (`_LAZY_MODULE_EXPORTS`, `_LAZY_EXPORTS`/`__all__`, `.pyi`) must be kept in sync (python/AGENTS.md:80-82).
- Lifecycle state is tracked in `python/PACKAGE_STATUS.md`, with `agent-framework`, `agent-framework-core`, `agent-framework-ag-ui`, `agent-framework-declarative`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations`, `agent-framework-github-copilot` at `released` and most connectors at `beta`/`alpha` (python/PACKAGE_STATUS.md:17-60).
- Root `agent-framework==1.21.0` pins `agent-framework-core[all]==1.21.0`, requires Python `>=3.10`, and the uv workspace covers `packages/*` excluding `packages/lab` (python/pyproject.toml:1-28, python/pyproject.toml:60-74).
- Orchestrations are builder-constructed workflows (`SequentialBuilder`, `ConcurrentBuilder`, `HandoffBuilder`, `GroupChatBuilder`, `MagenticBuilder`), each ending in `.build()` to produce a `Workflow` (python/packages/orchestrations/README.md:13-93).
- App-owned hosting state lives in `agent-framework-hosting` via `AgentState` (agent + `SessionStore`) and `WorkflowState` (workflow target + `CheckpointStorage`), keeping framework state separate from web-framework routing/auth (python/packages/hosting/README.md:3-30).
- Samples are organized as `01-get-started`, `02-agents`, `03-workflows`, `04-hosting`, `05-end-to-end` plus migration guides, with per-package samples (e.g. `packages/*/samples/`) for alpha connectors (python/AGENTS.md:76-82; python/README.md:249-254).

---

## Packages and lifecycle

Monorepo layout (python/AGENTS.md:74-88):

```
python/
├── packages/
│   ├── core/                 # agent-framework-core (main package)
│   │   ├── agent_framework/  # Public API exports
│   │   └── tests/
│   ├── foundry/              # agent-framework-foundry
│   ├── lab/                  # Standalone experimental Lab project
│   ├── anthropic/            # agent-framework-anthropic
│   ├── ollama/               # agent-framework-ollama
│   └── ...                   # Other provider packages
├── samples/                  # Sample code and examples
├── .github/skills/           # Agent skills for Copilot
└── tests/                    # Integration tests
```

Package inventory by directory (from chunk `## python/packages/<dir>` headings): `a2a`, `ag-ui`, `anthropic`, `azure-ai-search`, `azure-contentunderstanding`, `azure-cosmos`, `azure-cosmos-memory`, `azure-documentdb`, `bedrock`, `chatkit`, `claude`, `copilotstudio`, `core`, `declarative`, `devui`, `duckdb`, `foundry`, `foundry_hosting`, `foundry_local`, `gemini`, `github_copilot`, `hosting`, `hosting-a2a`, `hosting-mcp`, `hosting-responses`, `hosting-telegram`, `hyperlight`, `lab`, `mem0`, `mistral`, `mongodb`, `monty`, `ollama`, `openai`, `oracle`, `orchestrations`, `postgres`, `purview`, `qdrant`, `redis`, `sql-server`, `tools`, `typesafe`.

Lifecycle states (python/PACKAGE_STATUS.md:5-11, python/PACKAGE_STATUS.md:17-60):

| State | Meaning | Members (excerpt) |
|---|---|---|
| `released` | Stable, no breaking changes between versions | `agent-framework`, `agent-framework-core`, `agent-framework-ag-ui`, `agent-framework-declarative`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations`, `agent-framework-github-copilot` |
| `beta` | Prerelease, not a release candidate | `agent-framework-a2a`, `agent-framework-anthropic`, `agent-framework-bedrock`, `agent-framework-foundry-hosting`, `agent-framework-redis`, `agent-framework-tools`, `agent-framework-lab` et al. |
| `alpha` | Early development, not ready for general use | `agent-framework-azure-documentdb`, `agent-framework-azure-cosmos-memory`, `agent-framework-duckdb`, `agent-framework-hosting`, `agent-framework-hosting-a2a/mcp/responses/telegram`, `agent-framework-mongodb`, `agent-framework-oracle`, `agent-framework-postgres`, `agent-framework-qdrant`, `agent-framework-sql-server`, `agent-framework-typesafe` |
| `deprecated` | Do not use for new work | `agent-framework-azure-ai` (moved to `agent-framework-foundry`) (python/PACKAGE_STATUS.md:64-66) |

Feature-stage decorators are exceptions, not the default: in a beta package everything is experimental by default, so `@experimental(...)` is only added when a feature lags behind its package default (e.g. `@experimental(feature_id=ExperimentalFeature.MY_FEATURE)`); `@release_candidate(...)`, undecorated released APIs, and `@deprecated("... use Y instead")` cover the other stages (python/.github/skills/python-feature-lifecycle/SKILL.md:8-40, python/.github/skills/python-feature-lifecycle/SKILL.md:96-120). Tracked experimental feature IDs include `AGENT_HOOKS`, `DECLARATIVE_AGENTS`, `EVALS`, `FILE_HISTORY`, `FIDES`, `FOUNDRY_TOOLS`, `FOUNDRY_PREVIEW_TOOLS`, `FUNCTIONAL_WORKFLOWS`, `HARNESS`, `MCP_LONG_RUNNING_TASKS`, `MCP_SKILLS`, `PROGRESSIVE_TOOLS`, `SESSION_STORE`, `TO_PROMPT_AGENT`, with no release-candidate APIs currently listed (python/PACKAGE_STATUS.md:68-161).

## Core abstractions (`agent-framework-core`)

Module map (python/packages/core/AGENTS.md:8-27):

```
agent_framework/
├── __init__.py          # Lazy runtime public API exports
├── __init__.pyi         # Public API typing surface for lazy root exports
├── security.py          # Public security primitives, middleware, and tools
├── _agents.py           # Agent implementations
├── _clients.py          # Chat client base classes and protocols
├── _types.py            # Core types (Message, ChatResponse, Content, etc.)
├── _tools.py            # Tool definitions and function invocation
├── _vectors.py          # Vector store models, CRUD/search abstractions, and protocols
├── _middleware.py       # Middleware system for request/response interception
├── _sessions.py         # AgentSession and context provider abstractions
├── _filesystem.py       # Private filesystem safety helpers (link detection, storage-key derivation)
├── _skills.py           # Agent Skills system (models, executors, provider)
├── _mcp.py              # Model Context Protocol support
├── _telemetry.py        # User-Agent identity and internal feature-usage mask
├── _workflows/          # Workflow orchestration (sequential, concurrent, handoff, etc.)
├── openai/              # Built-in OpenAI client
├── azure/               # Lazy-loading entry point for Azure integrations
└── <provider>/          # Other lazy-loading provider folders
```

Key classes (python/packages/core/AGENTS.md:32-100):

- Agents: `SupportsAgentRun` protocol, `BaseAgent`, and `Agent` (chat client + `tools`, `instructions`, middleware); `RawAgent.open()`/`close()` enter client and MCP-tool async contexts, with `async with agent` delegating to them.
- Chat clients: `SupportsChatGetResponse` protocol; `BaseChatClient` with middleware support where subclasses implement `_inner_get_response()` and `_inner_get_streaming_response()`.
- Types: `Message` (role, content, metadata), `ChatResponse`, `ChatResponseUpdate` (streaming), `AgentResponse`/`AgentResponseUpdate`, `Content` (text, function calls, images), `ChatOptions` TypedDict.
- Tools: `ToolProtocol`, `FunctionTool`, `@tool` decorator, `use_function_invocation()` for automatic function calling.
- Vectors: `@vectorstoremodel`, `register_vectorstoremodel`, `VectorStoreField`, `Filter`/`FilterGroup`, `Param`, `BaseVectorCollection`, `BaseVectorStore`, `BaseVectorSearch`, `create_vector_search_tool`, `create_upsert_tool`/`create_get_tool`/`create_delete_tool`, `VectorStoreHistoryProvider`, `VectorCollectionContextProvider`, `InMemoryCollection`/`InMemoryStore`.

Minimal agent (python/README.md:86-112):

```python
import asyncio
from agent_framework import Agent
from agent_framework.openai import OpenAIChatClient

async def main():
    agent = Agent(
        client=OpenAIChatClient(),
        instructions="""...""",
    )
    result = await agent.run("Summarize the Three Laws of Robotics")
    print(result)

asyncio.run(main())
```

Tools attach as plain functions (python/README.md:145-180):

```python
agent = Agent(
    client=OpenAIChatClient(),
    instructions="You are a helpful assistant that can provide weather and restaurant information.",
    tools=[get_weather, get_menu_specials],
)
response = await agent.run("What's the weather in Amsterdam and what are today's specials?")
```

Settings and secrets (python/packages/core/AGENTS.md:42-51): `SecretString` is a non-`str` wrapper whose `str()`/formatting/concatenation show a mask — pass credentials via `get_secret_value()`; `load_settings` accepts plain-string overrides for `SecretString` fields and raises `ValueError` naming field and source for invalid numeric/boolean env values. Connector pattern (python/CODING_STANDARD.md:163-189):

```python
settings = load_settings(
    ProviderSettings,
    env_prefix="PROVIDER_",
    required_fields=[] if client is not None else ["api_key"],
    api_key=api_key,
    env_file_path=env_file_path,
    env_file_encoding=env_file_encoding,
)
```

Provider lazy loading from core namespaces (python/.github/skills/python-package-management/SKILL.md:110-134):

```python
# In agent_framework/foundry/__init__.py
_IMPORTS: dict[str, tuple[str, str]] = {
    "FoundryChatClient": ("agent_framework_foundry", "agent-framework-foundry"),
}

def __getattr__(name: str) -> Any:
    if name in _IMPORTS:
        import_path, package_name = _IMPORTS[name]
        try:
            return getattr(importlib.import_module(import_path), name)
        except ModuleNotFoundError as exc:
            raise ModuleNotFoundError(
                f"The package {package_name} is required to use `{name}`. "
                f"Install it with: pip install {package_name}"
            ) from exc
```

## Providers and integrations

Provider index from `python/AGENTS.md` (python/AGENTS.md:89-124):

| Area | Packages |
|---|---|
| LLM providers | `anthropic` (Claude API), `bedrock` (AWS Bedrock), `claude` (Claude Agent SDK), `foundry_local` (Foundry Local), `ollama` (local inference), plus `openai`, `gemini`, `mistral`, `foundry` |
| Azure | `foundry` (chat, agent, memory, embedding), `azure-contentunderstanding` (context provider), `azure-ai-search` (RAG), `azure-cosmos` (NoSQL vector/history/checkpoint) |
| Protocols & UI | `a2a` (Agent-to-Agent), `hosting-a2a`/`hosting-mcp` (conversion helpers), `ag-ui` (AG-UI protocol), `chatkit` (OpenAI ChatKit), `devui` (developer UI) |
| Storage & memory | `mem0`, `redis`, plus vector stores (`duckdb`, `mongodb`, `oracle`, `postgres`, `qdrant`, `sql-server`, `azure-documentdb`, `azure-cosmos`) |
| Infrastructure | `copilotstudio`, `declarative` (YAML/JSON agent definitions), `github_copilot`, `purview` (data governance) |
| Experimental | `lab` (standalone uv project, own lockfile), `monty` (Monty-backed CodeAct, alpha), `hyperlight`, `typesafe`, `tools` (shell/docker) |

Install paths (python/README.md:5-38):

```bash
pip install agent-framework            # core + standard integration set
pip install agent-framework-lab        # experimental Lab modules, separately
pip install agent-framework-core       # core only (includes OpenAI/Azure OpenAI, workflows, orchestrations)
pip install agent-framework-foundry    # core + Foundry integration
pip install --pre agent-framework-copilotstudio agent-framework-foundry
```

Supported platforms: Python 3.10+, Windows/macOS/Linux (python/README.md:40-44). Root package metadata: `name = "agent-framework"`, `version = "1.21.0"`, `requires-python = ">=3.10"`, dependency `agent-framework-core[all]==1.21.0` (python/pyproject.toml:1-28).

Environment configuration (python/.env.example:1-57):

| Variable(s) | Used by |
|---|---|
| `FOUNDRY_PROJECT_ENDPOINT`, `FOUNDRY_MODEL`, `FOUNDRY_AGENT_NAME`, `FOUNDRY_AGENT_VERSION` | `FoundryChatClient`, Foundry agents |
| `FOUNDRY_MODELS_ENDPOINT`, `FOUNDRY_MODELS_API_KEY`, `FOUNDRY_EMBEDDING_MODEL`, `FOUNDRY_IMAGE_EMBEDDING_MODEL` | Foundry Models inference, `FoundryEmbeddingClient` |
| `BING_CONNECTION_ID` | Web-search samples |
| `AZURE_SEARCH_ENDPOINT`, `AZURE_SEARCH_API_KEY`, `AZURE_SEARCH_INDEX_NAME`, `AZURE_SEARCH_SEMANTIC_CONFIG`, `AZURE_SEARCH_KNOWLEDGE_BASE_NAME` | `AzureAISearchContextProvider` samples |
| `OPENAI_API_KEY`, `OPENAI_CHAT_COMPLETION_MODEL`, `OPENAI_CHAT_MODEL` | OpenAI |
| `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_CHAT_COMPLETION_MODEL`, `AZURE_OPENAI_CHAT_MODEL` | Azure OpenAI |
| `MEM0_API_KEY` | Mem0 |
| `COPILOTSTUDIOAGENT__ENVIRONMENTID/SCHEMANAME/TENANTID/AGENTAPPID` | Copilot Studio |
| `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, `GOOGLE_API_KEY`, `GOOGLE_MODEL`, `OLLAMA_ENDPOINT`, `OLLAMA_MODEL`, `MISTRAL_API_KEY`, `MISTRAL_CHAT_MODEL`, `MISTRAL_EMBEDDING_MODEL`, `MISTRAL_SERVER_URL` | Other providers |
| `ENABLE_SENSITIVE_DATA`, `OTEL_EXPORTER_OTLP_ENDPOINT` | Observability (instrumentation on by default) |

OpenAI client resolution order: explicit Azure inputs (`credential`, `azure_endpoint`) first, then `OPENAI_API_KEY`/explicit key params, then Azure env fallback (`AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`); pass an explicit Azure input such as `credential=AzureCliCredential()` to force Azure routing (python/README.md:61-69).

## Workflows and orchestrations

Core `_workflows/` modules include `_agent.py`, `_agent_executor.py`, `_checkpoint.py`, `_edge.py`, `_edge_runner.py`, `_events.py`, `_executor.py`, `_function_executor.py`, `_functional.py` (with `RunContext`, `step`, `FunctionalWorkflowDefinition`, `FunctionalWorkflow`, `workflow`, `FunctionalWorkflowAgent`), `_runner.py`, `_runner_context.py`, `_state.py`, `_validation.py`, `_viz.py`, `_workflow.py`, `_workflow_builder.py`, `_workflow_context.py`, `_workflow_executor.py` (from chunk `## python/packages/core/agent_framework/_workflows/*` headings).

Orchestration builders (python/packages/orchestrations/README.md:13-93):

```python
from agent_framework.orchestrations import SequentialBuilder
workflow = SequentialBuilder(participants=[agent1, agent2, agent3]).build()

from agent_framework.orchestrations import ConcurrentBuilder
workflow = ConcurrentBuilder(participants=[agent1, agent2, agent3]).build()

from agent_framework.orchestrations import HandoffBuilder
workflow = (
    HandoffBuilder()
    .participants([triage, billing, support])
    .with_start_agent(triage)
    .build()
)

from agent_framework.orchestrations import GroupChatBuilder
workflow = GroupChatBuilder(
    participants=[agent1, agent2],
    selection_func=my_selector,
    intermediate_output_from=[agent1, agent2],
).build()

from agent_framework.orchestrations import MagenticBuilder
workflow = MagenticBuilder(
    participants=[researcher, writer, reviewer],
    manager_agent=manager_agent,
    intermediate_output_from=[researcher, writer, reviewer],
).build()
```

Output selection contract (python/packages/orchestrations/README.md:95-130): `output_from` is an allow-list for Workflow Output (`type='output'`), `intermediate_output_from` selects Intermediate Output (`type='intermediate'`); defaults are Sequential → last participant, Concurrent/GroupChat/Magentic → aggregator/orchestrator/manager output, Handoff → participants; `output_from="all_other"` and `intermediate_output_from="all"` are invalid, as are duplicates, unknown participants, same participant in both lists, or both lists empty.

`declarative` (`agent_framework_declarative`) loads YAML/JSON agent and workflow definitions via `_loader.py` (`AgentFactory`, `DeclarativeLoaderError`, `ProviderLookupError`, `ProviderTypeMapping`) and `_workflows/` executors (agents, basic, control-flow, external-input, HTTP, MCP, tools) plus a PowerFx function subset (from chunk `## python/packages/declarative/agent_framework_declarative/*` headings; python/PACKAGE_STATUS.md:87-92).

## Hosting and serving

`agent-framework-hosting` quickstart (python/packages/hosting/README.md:73-87):

```python
from agent_framework import FileSessionStore
from agent_framework.openai import OpenAIChatClient
from agent_framework_hosting import AgentState

agent = OpenAIChatClient().as_agent(name="Assistant")
state = AgentState(agent, session_store=FileSessionStore("storage/sessions"))
session = await state.get_or_create_session("conversation-1")
result = await (await state.get_target()).run("Hello", session=session)
await state.set_session("conversation-1", session)
```

Rules: `get_or_create_session(...)` returns a working copy that must be saved after each successful run; response-keyed patterns (`previous_response_id` → new `response_id`) support branches, while a stable `conversation_id` needs app-level locking that `AgentState` does not provide; targets may be direct instances, sync/async factories, or awaitables (`AgentState(create_agent, cache_target=False)`); `WorkflowState` mirrors this and also accepts `WorkflowBuilder` or orchestration builders (`SequentialBuilder`, `ConcurrentBuilder`, `HandoffBuilder`, `GroupChatBuilder`, `MagenticBuilder`) because they expose zero-argument `build() -> Workflow` (python/packages/hosting/README.md:87-146). Serialization: `FileSessionStore("storage/sessions", serialization_format="msgpack")` for binary files; register custom state types at import time with `register_state_type(MyState, type_id="my_state")`; core `SessionStore` is a non-evicting in-memory dict (python/packages/hosting/README.md:31-71).

Adjacent hosting packages: `foundry_hosting` (agent/workflow sources, invocations, Responses-API mapping, toolbox, state store), `hosting-a2a` (`_adapters.py`, `_conversion.py`), `hosting-mcp` (`_agent_tool.py`, `_workflow_tool.py`, `_conversion.py`), `hosting-responses` (`_parsing.py`), `hosting-telegram` (`_parsing.py`, `_rendering.py`) (from chunk `## python/packages/foundry_hosting|hosting-a2a|hosting-mcp|hosting-responses|hosting-telegram` headings). `devui` (`agent_framework_devui`) provides a local developer UI: CLI (`_cli.py`), discovery (`_discovery.py`), executor (`_executor.py`), conversations (`_conversations.py`), deployment (`_deployment.py`), server (`_server.py`), sessions, tracing, mapping, plus a React/Vite frontend under `frontend/src/` (from chunk `## python/packages/devui/*` headings).

## Samples

Top-level sample groups by file count: `02-agents` (404 files), `04-hosting` (221), `03-workflows` (127), `05-end-to-end` (69), `semantic-kernel-migration`, `autogen-migration`, `01-get-started` (10 files: `01_hello_agent.py`, `02_add_tools.py`, `03_multi_turn.py`, `04_memory.py`, `05a_functional_workflow_basics.py`, `05b_functional_workflow_with_agents.py`, `05c_first_graph_workflow.py`, `06_agent_harness.py`, `07_hosting.py`, `README.md`), `shared` (from chunk `## python/samples/*` headings).

`02-agents` covers: `a2a/`, `chat_client/` (`built_in_chat_clients.py`, `custom_chat_client.py`, `chat_response_cancellation.py`), `compaction/`, `context_providers/` (agent-mode, Foundry memory, Azure AI Search semantic/agentic, Content Understanding 01-05, CodeAct/Monty, file-access, file-memory, mem0, redis, todo), `conversations/` (cosmos/file/redis/vector-store history providers, suspend-resume), `declarative/` (inline YAML, weather, MCP tools, Learn agent), `devui/`, `embeddings/`, `evaluation/`, `harness/` (from chunk `## python/samples/02-agents/*` headings).

## Tooling, quality, and release

Repo conventions: every `.py` file starts with `# Copyright (c) Microsoft. All rights reserved.`; annotations use `Type | None`, `from __future__ import annotations`, `T`-suffixed TypeVars, `Mapping` for read-only inputs, Google-style docstrings, ≤3 positional params with keyword-only optionals, string-based enum overrides, async-by-default, 120-char lines (python/.github/skills/python-development/SKILL.md:9-30, python/.github/skills/python-development/SKILL.md:108-116). Connector method names use `_prepare_<object>_for_<purpose>` and `_parse_<object>_from_<source>` (python/.github/skills/python-development/SKILL.md:114-118).

Checks run from `python/` with `uv run poe` (python/.github/skills/python-code-quality/SKILL.md:12-60):

```bash
uv run poe syntax            # ruff format + checks, parallel across packages
uv run poe pyright -P core   # strict pyright over source
uv run poe test-typing -P core --checker mypy
uv run poe check-packages    # syntax + pyright, all packages
uv run poe check              # packages + samples + tests + markdown
uv run poe markdown-code-lint
```

Type architecture: pyright-strict over source (`[tool.pyright]`), relaxed/basic pyright+mypy+pyrefly+ty+zuban over tests, pyright+pyrefly+ty over samples; CI splits into pre-commit hooks, package checks, samples+markdown, and change-detected test typing (python/.github/skills/python-code-quality/SKILL.md:78-138). Spell checking uses `python/.cspell.json` (locale `en-US`, ignores `samples/**` and `notebooks/**`) (python/.cspell.json:1-30). Changing the root public API requires syncing the lazy export registry, explicit `__all__`, and `__init__.pyi`, with deprecation behavior in the owning module (python/.github/instructions/python.instructions.md:1-11).

Releases are CHANGELOG-driven: only packages with a new `python/CHANGELOG.md` entry bump (except root `agent-framework`, which follows `core` via the `agent-framework-core[all]==X.Y.Z` pin); feature/fix PRs never edit the CHANGELOG themselves; commands use `uv run` and new sections are inserted above existing ones without renaming old headers (python/.github/skills/agent-framework-py-release/SKILL.md:8-50). PRs open as drafts against `main`, follow `.github/pull_request_template.md` (`Motivation & Context`, `Description & Review Guide`, `Related Issue`, `AI Assistance`, `Contribution Checklist`), and review threads are replied-to and resolved by the author after a user-approved plan (python/.github/skills/pull-requests/SKILL.md:15-60, python/.github/skills/pull-requests/SKILL.md:87-105).

## Truncated files (not fully visible in chunk)

The chunk renders most large sources as `... (truncated, N more characters)` excerpts, so claims above avoid their internals. The truncated set includes, among others: `python/.github/skills/agent-framework-py-release/SKILL.md`, `python/.github/skills/python-package-management/SKILL.md`, `python/CODING_STANDARD.md`, `python/packages/a2a/agent_framework_a2a/_agent.py`, `python/packages/ag-ui/agent_framework_ag_ui/_agent_run.py`, `python/packages/anthropic/agent_framework_anthropic/_chat_client.py`, `python/packages/core/agent_framework/__init__.py`, `__init__.pyi`, `_agent_hooks.py`, `_agents.py`, `_clients.py`, `_compaction.py`, `_evaluation.py`, `_middleware.py`, `_sessions.py`, `_vectors.py`, `_workflows/_functional.py`, `_workflow.py`, `observability.py`, `python/packages/devui` server/executor/mapper sources, and the bulk of per-package `tests/` and `samples/` files.

**Covers:** `python/.cspell.json`, `python/.env.example`, `python/.github/instructions/python.instructions.md`, `python/.github/skills/`, `python/AGENTS.md`, `python/CODING_STANDARD.md`, `python/DEV_SETUP.md`, `python/PACKAGE_STATUS.md`, `python/README.md`, `python/pyproject.toml`, `python/agent_framework_meta/`, `python/packages/*` (core, providers, storage/vector stores, protocols, hosting variants, orchestrations, declarative, devui, tools, lab), `python/samples/`
