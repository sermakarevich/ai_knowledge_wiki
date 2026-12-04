# Technical Analysis: crewAIInc/crewAI

**Repository:** https://github.com/crewAIInc/crewAI
**Version analyzed:** 1.15.25
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: orchestrating multiple LLM-backed agents that must divide roles, delegate, call tools, retain memory/knowledge, and still execute deterministically inside production Python systems with observability and deployment controls.

How the repo addresses it: two complementary runtimes in one Python framework. `CrewAI Crews` provide autonomous role-based collaboration (`Agent`, `Task`, `Crew` with `sequential`/`hierarchical` processes); `CrewAI Flows` provide event-driven control (`@start`/`@listen`/`@router`, `or_`/`and_`) with typed state, checkpointing, and native Crew embedding (`README.md:9-13`, `README.md:108-122`). Around this sit five shippable packages (`crewai`, `crewai-tools`, `crewai-core`, `crewai-cli`, `crewai-files`), install/scaffold CLI, versioned Mintlify docs, and a commercial AMP control plane for deployment, tracing, governance, and security (`README.md:22-24`, `README.md:243-249`).

Primary user: Python developer building production multi-agent workflows who needs both agent autonomy and explicit workflow control.

## 2. High-Level Architecture

```
User JSON/YAML/Code ─► crewai-cli (scaffold/run/train/replay) ─► Crew / Flow runtime
                              │                                         │
                              ▼                                         ▼
                   crewai-core (settings/auth/telemetry)      Agent ─► Task ─► LLM facade
                              │                                         │         │
                              ▼                                         ▼         ▼
                   ~/.config/crewai/settings.json              Tools/MCP/A2A/Skills  Providers (openai/anthropic/azure/bedrock/gemini)
                              │                                         │
                              ▼                                         ▼
                   telemetry.crewai.com:4319 ◄── event bus + tracing ── Memory/Knowledge/RAG ─► chroma/qdrant/lancedb
                              │
                              ▼
                   AMP Control Plane (deploy/observe/govern) + checkpoints (./.checkpoints[.db])
```

Data-flow narrative:

1. Definition: CLI scaffolds a JSON-first crew (`agents/*.jsonc` + `crew.jsonc`) or classic Python/YAML crew (`crew.py`, `config/agents.yaml`, `config/tasks.yaml`); `crewai run` loads that definition directly (`README.md:208-234`).
2. Orchestration: `Crew` (Pydantic model wiring `Agent`, `Task`, `Knowledge`, `Memory`, `SecurityConfig`, `Fingerprint`, `CheckpointConfig`, `CrewPlanner`, `CrewTrainingHandler`, RPM control) executes tasks under `Process.sequential` or `Process.hierarchical` (`lib/crewai/src/crewai/crew.py:38534-38627`, `lib/crewai/src/crewai/process.py:72141-72148`); `Flow` routes `@start` → `@listen`/`@router` methods over `RuntimeFlow` with `FlowConfig` providers (`lib/crewai/src/crewai/flow/flow.py:52543-52589`, `lib/crewai/src/crewai/flow/flow_config.py:52611-52626`).
3. Execution: `Agent` (`crewai/agent/core.py`) composes planning, knowledge retrieval, `CrewAgentExecutor`, `CacheHandler`, and event bus; `Task` emits `TaskStartedEvent`/`TaskCompletedEvent`/`TaskFailedEvent` and enforces guardrails (`LLMGuardrail`), output formats, and `ToolFailurePolicy` (`lib/crewai/src/crewai/agent/core.py:33081-33137`, `lib/crewai/src/crewai/task.py:84028-84049`).
4. Augmentation: agents call `BaseTool` subclasses, MCP servers (stdio/http/sse), A2A peers, Agent Skills, and knowledge/memory retrieval; LLM calls go through `LLM` → `BaseLLM` → per-provider implementations with `LLMCallStartedEvent`/`Completed`/`Failed`/`StreamChunk` events (`lib/crewai/src/crewai/tools/base_tool.py:87929-87936`, `lib/crewai/src/crewai/llm.py:61905-61916`, `lib/crewai/src/crewai/llms/base_llm.py:62554-62593`).
5. Observation: singleton event bus (`events/event_bus.py`) plus trace listeners feed local checkpoints and the AMP plane; `crewai.telemetry` extends `crewai_core.telemetry` OTLP export (`lib/crewai/src/crewai/events/event_bus.py:39798-39844`, `lib/crewai-core/src/crewai_core/telemetry.py:25159-25167`).
6. Deployment: CLI `deploy/` archives and AMP REST (`GET /inputs`, `POST /kickoff`, `GET /status/{kickoff_id}`, `POST /resume`) runs crews remotely per-crew base URL (`docs/edge/enterprise-api.base.yaml:65781-65838`, `docs/edge/ar/api-reference/introduction.mdx:40-178`).

Persistent state lives in: flow/crew checkpoints via `JsonProvider`/`SqliteProvider` defaulting to `./.checkpoints` (dir) / `./.checkpoints.db` (SQLite, preferred when dir absent) (`lib/cli/src/crewai_cli/checkpoint_cli.py:450-466`, `lib/crewai/src/crewai/state/checkpoint_config.py:82409-82410`); CLI settings at `~/.config/crewai/settings.json` (0o700 dir, 0o600 file) (`lib/crewai-core/src/crewai_core/settings.py:251703`); memory/RAG stores (chroma/qdrant/lancedb, `EMBEDCHAIN_DB_URI=sqlite:///test.db` in tests); test-isolated `CREWAI_STORAGE_DIR` temp dirs (`conftest.py:559-654`).

## 3. Crews, Agents, Tasks and Flows — The Core Abstraction

Representation: Pydantic models for `Crew`, `Agent`, `Task`, `Knowledge` plus a thin `Flow` class over `RuntimeFlow` and DSL decorators. Public surface is re-exported from `crewai/__init__.py` (`Agent`, `Crew`, `Flow`, `Task`, `LLM`, `BaseLLM`, `Knowledge`, `Memory`, `Process`, `CrewOutput`, `TaskOutput`, `LLMGuardrail`, `PlanningConfig`, `ExecutionContext`, `RuntimeState`, `Entity`, `__version__ = "1.15.25"`) with lazy `Memory` import (`lib/crewai/src/crewai/__init__.py:21285-21298`, `lib/crewai/src/crewai/__init__.py:21464-21482`).

Named kinds/types with locations:

- `Process` enum: only `sequential`, `hierarchical` (`lib/crewai/src/crewai/process.py:72141-72148`).
- `Agent` core: `crewai/agent/core.py`, composes `PlanningConfig`, `CrewAgentExecutor`, `CacheHandler` (`lib/crewai/src/crewai/agent/core.py:33081-33137`).
- `Task` variants: base `Task`, `ConditionalTask`, `OutputFormat`, `LLMGuardrail`/hallucination guardrail, `ToolFailurePolicy`/`ToolFailureRecord` (`lib/crewai/src/crewai/task.py:84028-84049`).
- `Flow` DSL: `@start`/`@listen`/`@router`, `or_`/`and_`, `FlowState`, `FlowMeta`, `FlowConfig` with `_hitl_provider`/`_input_provider` (`lib/crewai/src/crewai/flow/flow.py:52543-52589`, `lib/crewai/src/crewai/flow/flow_config.py:52611-52626`).
- Agent capabilities: action (`tools=[]`, `mcps=[]`, `apps=[]`) vs context (`skills=[]`, `knowledge_sources=[]`); `Agent(...)` params include `role`, `goal`, `backstory`, `llm`, `max_iter=20`, `max_retry_limit=2`, `code_execution_mode="safe"`, `respect_context_window=True` (`docs/edge/ar/concepts/agent-capabilities.mdx:587-737`, `docs/edge/ar/concepts/agents.mdx:739-811`).
- Knowledge sources: `_KNOWN_SOURCES` maps `string`, `docling`, `csv`, `excel`, `json`, `pdf`, `text_file` to classes; `Knowledge(sources, storage, embedder, collection_name)` (`lib/crewai/src/crewai/knowledge/knowledge.py:59819-59905`).
- Memory: `MemoryConfig`, `MemoryMatch`, `MemoryRecord`, `ScopeInfo`, `MemoryScope`/`MemorySlice`, unified `Memory` (`lib/crewai/src/crewai/memory/unified_memory.py:71637-71674`).
- Tools: `BaseTool` with `_TOOL_TYPE_REGISTRY` populated by `__init_subclass__`; delegation tools `delegate_work_tool`, `ask_question_tool`, `read_file_tool`, `add_image_tool`; `CrewStructuredTool` (`lib/crewai/src/crewai/tools/base_tool.py:87929-87936`, `lib/crewai/src/crewai/tools/base_tool.py:87912-87923`).
- Skills: `DisclosureLevel = Literal[1,2,3]`, `SkillFrontmatter` (name 1–64 chars), `MAX_DESCRIPTION_LENGTH = 1024` (`lib/crewai/src/crewai/skills/models.py:81461-81507`).
- State: `CheckpointConfig` with `CheckpointEventType` literal (`task_started/completed/failed`, `crew_kickoff_*`, `flow_created/started/finished/failed/paused`, `llm_call_*`, etc.); `RuntimeState` with `Entity = Annotated[Flow | Crew | Agent, Field(discriminator="entity_type")]` (`lib/crewai/src/crewai/state/checkpoint_config.py:82400-82456`, `lib/crewai/src/crewai/__init__.py:21440-21448`).
- Security: `Fingerprint`, `SecurityConfig` (`lib/crewai/src/crewai/security/`); A2A: `A2AConfig`/`A2AClientConfig`/`A2AServerConfig` on `a2a-sdk` types (`lib/crewai/src/crewai/a2a/config.py:22657-22703`).

Key queries (verbatim snippets):

```python
class Process(str, Enum):
    sequential = "sequential"
    hierarchical = "hierarchical"
    # TODO: consensual = 'consensual'
```

```python
_KNOWN_SOURCES: dict[str, type[BaseKnowledgeSource]] = {
    "string": StringKnowledgeSource,
    "docling": CrewDoclingSource,
    "csv": CSVKnowledgeSource,
    "excel": ExcelKnowledgeSource,
    "json": JSONKnowledgeSource,
    "pdf": PDFKnowledgeSource,
    "text_file": TextFileKnowledgeSource,
}
```

```python
class Flow(_ConversationalMixin, RuntimeFlow[T]):
    """Public Flow class with conversational extension behavior."""
```

## 4. LLM / External Service Integration

Providers: facade `LLM` (`crewai/llm.py`, 2715 lines) dispatches over abstract `BaseLLM` (`crewai/llms/base_llm.py`, 1189 lines) to per-provider implementations under `lib/crewai/src/crewai/llms/providers/` (`openai`, `anthropic`, `azure`, `bedrock`, `gemini`, …) plus `llm_overlay.py`, `llm_cache.py`, `context_window.py`, `hooks/` (`LLMCallHookContext`, `HookAborted`); model lists `ANTHROPIC_MODELS`, `AZURE_MODELS`, `BEDROCK_MODELS`, `GEMINI_MODELS`, `OPENAI_MODELS` imported by facade; file pipeline via optional `crewai-files` (`HAS_CREWAI_FILES` guards in `crew.py`/`base_llm.py`) with per-provider uploaders and `UploadCache` (`lib/crewai/src/crewai/llm.py:61905-61916`, `lib/crewai/src/crewai/llms/base_llm.py:62554-62627`, `lib/crewai/src/crewai/llms/base_llm.py:62609-62614`, `lib/crewai/pyproject.toml:21230-21232`).

Required vs optional calls: no LLM call is required to import, scaffold, inspect payloads, freeze docs, or run offline CLI commands; `scripts/age90_file_input_runner.py` needs an LLM only in `kickoff` mode (`scripts/age90_file_input_runner.py:172-230`); real `crew.kickoff()` / flow `research`/`verify`/`summarize` agents and `LLM(model, temperature=0)` kickoffs require a provider key (`scripts/age90_file_input_runner.py:106-169`, `scripts/wharf_runner.py:980-1045`). Telemetry OTLP to `https://telemetry.crewai.com:4319` fires by default but never collects prompts, task descriptions, backstories/goals, or responses (`lib/crewai-core/src/crewai_core/telemetry.py:25159-25167`, `lib/crewai-core/src/crewai_core/telemetry.py:25203-25204`). Deployed-crew control plane (`GET /inputs`, `POST /kickoff`, `GET /status/{kickoff_id}`) requires `Authorization: Bearer YOUR_CREW_TOKEN` (`docs/edge/ar/api-reference/introduction.mdx:40-178`).

Env vars (exact names from `.env.test` and scripts): `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `AZURE_API_KEY`, `OPENROUTER_API_KEY` (`.env.test:39-43`); `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION=us-east-1` (`.env.test:48-50`); `AZURE_ENDPOINT`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, `AZURE_API_VERSION=2024-02-15-preview` (`.env.test:55-59`); `OPENAI_BASE_URL`, `OPENAI_API_BASE` (`.env.test:70-71`); search/scrape `SERPER_API_KEY`, `EXA_API_KEY`, `BRAVE_API_KEY`, `FIRECRAWL_API_KEY`, `TAVILY_API_KEY`, `SERPAPI_API_KEY`, `SERPLY_API_KEY`, `LINKUP_API_KEY`, `PARALLEL_API_KEY` (`.env.test:76-84`); `FIRECRAWL_API_KEY` + `OPENAI_API_KEY` + optional `CREWAI_USER_PAT` + `MODEL` for `wharf_runner.py` (`scripts/wharf_runner.py:865-870`); platform `CREWAI_PERSONAL_ACCESS_TOKEN`, `CREWAI_PLUS_URL` with `CREWAI_PLATFORM_INTEGRATION_TOKEN` intentionally unset (`.env.test:147-157`); modes `CREWAI_DISABLE_TELEMETRY=true`, `OTEL_SDK_DISABLED=true`, `CREWAI_TESTING=true`, `CREWAI_TRACING_ENABLED=false`, `PYTEST_VCR_RECORD_MODE=none` (`.env.test:170-179`).

## 5. Crew Kickoff and Flow Execution — The Main Pipeline

1. Scaffold definition — `create(type, name, ...)` in `lib/cli/src/crewai_cli/cli.py:1335-1477` creates JSON-first (`agents/*.jsonc` + `crew.jsonc`) or `--classic` Python/YAML crew; `add_crew_to_flow` wires `src/<flow>/crews` templates when embedding crews in flows.
2. Configure runtime — `FlowConfig` singleton holds `_hitl_provider`/`_input_provider` in `lib/crewai/src/crewai/flow/flow_config.py:52611-52626`; `CheckpointConfig`/`apply_checkpoint`/`_coerce_checkpoint` in `lib/crewai/src/crewai/state/checkpoint_config.py:82400-82456` select `JsonProvider`/`SqliteProvider`.
3. Build crew — `Crew.__init__` (Pydantic model) in `lib/crewai/src/crewai/crew.py:38534-38627` wires `Agent`, `Task`, `Knowledge` (`_resolve_knowledge_sources` in `lib/crewai/src/crewai/knowledge/knowledge.py:59819-59905`), `Memory` (`unified_memory.py` in `lib/crewai/src/crewai/memory/unified_memory.py:71637-71674`), `CrewPlanner` (`crewai/utilities/planning_handler.py`), `CrewTrainingHandler`, `RPMController`.
4. Kick off crew — `run_crew` shim in `lib/cli/src/crewai_cli/cli.py:1480-1498` → `Crew.kickoff()` in `lib/crewai/src/crewai/crew.py:38534-38627` iterates tasks under `Process` in `lib/crewai/src/crewai/process.py:72141-72148`; manual equivalent `run_crew_kickoff(pdf_path, model, ...)` in `scripts/age90_file_input_runner.py:106-169` builds `LLM(model, temperature=0)` + `PDF Analyst` Agent + single Task.
5. Execute agent-task loop — `Agent` execution in `lib/crewai/src/crewai/agent/core.py:33081-33137` runs `prepare_tools` → `CrewAgentExecutor` step loop (bounded by `max_iter=20`, `max_retry_limit=2`) → `handle_knowledge_retrieval`/`ahandle_knowledge_retrieval` → `process_tool_results`; `Task` execution in `lib/crewai/src/crewai/task.py:84028-84049` emits task events and applies `LLMGuardrail`/output parsing and `tool_failure_collector` (`merge_tool_failures`).
6. Call LLM — `LLM.call()` facade in `lib/crewai/src/crewai/llm.py:61905-61916` → `BaseLLM` completion in `lib/crewai/src/crewai/llms/base_llm.py:62554-62593` emits `LLMCallStartedEvent`/`LLMCallCompletedEvent`/`LLMCallFailedEvent`/`LLMStreamChunkEvent`; multimodal bodies formatted by `format_multimodal_content`/`aformat_multimodal_content` ( exercised by `inspect_native_path` in `scripts/age90_file_input_runner.py:66-86`).
7. Execute flows — `@start` method `research` in `scripts/wharf_runner.py:981-1007` → `@listen(research)` method `verify` in `scripts/wharf_runner.py:1009-1026` → `@listen(verify)` method `summarize` in `scripts/wharf_runner.py:1028-1045`; runtime in `crewai/flow/runtime` + `flow_definition` + `conversational_mixin`, dispatched through `Flow` in `lib/crewai/src/crewai/flow/flow.py:52543-52589`; concurrent runs via `run_concurrent(topic, runs)` with `asyncio.gather` in `scripts/wharf_runner.py:1056-1083`.
8. Train/evaluate/replay — `train_crew`/`evaluate_crew`/`replay_task_command`/`eval_crew`/`eval_models` lazily imported in `lib/cli/src/crewai_cli/cli.py:1210-1244` and invoked by `train` (`-n/--n-iterations` default `5`) in `lib/cli/src/crewai_cli/cli.py:1501-1539`; checkpoints inspected via `_detect_location` in `lib/cli/src/crewai_cli/checkpoint_cli.py:389-466` and resumed/forked in `CheckpointTUI` in `lib/cli/src/crewai_cli/checkpoint_tui.py:1036-1050`.
9. Serve remotely — `deploy/archive.py` + `deploy/main.py` + `deploy/validate.py` package the crew; AMP REST `getRequiredInputs` (`GET /inputs`) and `startCrewExecution` (`POST /kickoff`) in `docs/edge/enterprise-api.base.yaml:65781-65838` execute and `GET /status/{kickoff_id}` polls; CLI reports version via `get_version("crewai")` fallback in `lib/cli/src/crewai_cli/cli.py:1286-1301`.

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `lib/crewai/src/crewai/crew.py` | 2560 | `Crew` Pydantic orchestrator: agents/tasks/memory/knowledge/planning/training/RPM/event-bus wiring |
| `lib/crewai/src/crewai/agent/core.py` | truncated | `Agent` core: planning, knowledge retrieval, tool prep, executor, cache, event bus |
| `lib/crewai/src/crewai/task.py` | 1567 | `Task`/`ConditionalTask`: lifecycle events, guardrails, output formats, tool-failure collection |
| `lib/crewai/src/crewai/flow/flow.py` | 48 | Public `Flow` re-export + `__all__` (`start`/`listen`/`router`/`or_`/`and_`) |
| `lib/crewai/src/crewai/flow/flow_config.py` | short | `FlowConfig` singleton: `hitl_provider`/`input_provider` |
| `lib/crewai/src/crewai/llm.py` | 2715 | User-facing `LLM` provider-dispatch facade |
| `lib/crewai/src/crewai/llms/base_llm.py` | 1189 | Abstract `BaseLLM`, `JsonResponseFormat`, `LLMCallBlockedError`, hooks/cache |
| `lib/crewai/src/crewai/__init__.py` | — | Public API re-exports + `__version__` |
| `lib/crewai/src/crewai/process.py` | short | `Process` enum (`sequential`/`hierarchical`) |
| `lib/crewai/src/crewai/events/event_bus.py` | 955 | Singleton sync/async event bus, scopes, `build_execution_plan` |
| `lib/crewai/src/crewai/knowledge/knowledge.py` | — | `Knowledge` model + `_KNOWN_SOURCES` registry |
| `lib/crewai/src/crewai/memory/unified_memory.py` | — | Unified memory with LLM analysis + pluggable storage |
| `lib/crewai/src/crewai/tools/base_tool.py` | 787 | `BaseTool` + `_TOOL_TYPE_REGISTRY` for checkpoint deserialization |
| `lib/crewai/src/crewai/state/checkpoint_config.py` | — | `CheckpointConfig`, `CheckpointEventType`, providers |
| `lib/crewai-core/src/crewai_core/settings.py` | — | `~/.config/crewai/settings.json` with 0o700/0o600 perms |
| `lib/crewai-core/src/crewai_core/telemetry.py` | — | Anonymous OTLP telemetry, `DeploySource` |
| `lib/cli/src/crewai_cli/cli.py` | — | CLI entry `crewai_cli.cli:crewai`: create/run/train/eval/version |
| `lib/cli/src/crewai_cli/checkpoint_cli.py` | — | Checkpoint SQLite/JSON detection and queries |
| `docs/edge/enterprise-api.base.yaml` | 571 | AMP REST OpenAPI 3.0.3 contract (`/inputs`, `/kickoff`) |
| `conftest.py` | — | Pytest bootstrap: `.env.test`, vcrpy patches, autouse isolation fixtures |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `crewai-core` | `crewai_core==1.15.25` | Shared leaf (settings, auth, telemetry) pinned by CLI and framework |
| `python` | `>=3.10 and <3.14` | Interpreter range (dev target 3.12; `.python-version` pins `3.13`) |
| `crewai-tools` | `crewai-tools==1.15.25` | Optional `tools` extra: built-in integrations catalog |
| `crewai-files` | `crewai-files` (extra `file-processing`) | Optional typed file/multimodal pipeline (`HAS_CREWAI_FILES` guards) |
| `a2a-sdk` | `a2a-sdk~=0.3.10` | Optional `a2a` extra: agent-card types and A2A client/server |
| `httpx-auth` | `httpx-auth~=0.23.1` | Optional `a2a` extra: HTTP auth for A2A |
| `httpx-sse` | `httpx-sse~=0.4.0` | Optional `a2a` extra: SSE transport for A2A |
| `aiocache[redis,memcached]` | `aiocache[redis,memcached]~=0.12.3` | Optional `a2a` extra: caching for A2A |
| `uv` | `0.11.3` (CI `astral-sh/setup-uv`; pre-commit `rev: 0.11.3`) | Package/build tool for install, sync, build, publish |
| `mint` | `mint@4.2.741` (`npm i -g mint@4.2.741`) | Mintlify docs build/broken-link check |
| `commitizen` | `rev: v4.10.1` | Pre-commit commit/branch convention hooks |

## 8. CLI / Usage Surface

Entry points: `crewai = "crewai_cli.cli:crewai"` (standalone `crewai-cli==1.15.25`); framework duplicate `crewai = "crewai.cli:crewai"` (`lib/cli/pyproject.toml:73-74`, `lib/crewai/pyproject.toml:21264-21265`); `crewai version` tries `get_version("crewai")` then `get_version("crewai-cli")` (`lib/cli/src/crewai_cli/cli.py:1286-1301`).

| Command | Signature / behavior |
|---|---|
| `crewai create crew <project_name>` | JSON-first crew (`agents/*.jsonc` + `crew.jsonc`); `--classic` for Python/YAML scaffold (`README.md:208-234`) |
| `crewai create (flow\|tool\|skill\|template)` | `create(type, name, provider, skip_provider, classic, declarative, in_project, output_dir)`; `--declarative` flow-only, `--no-project` skill-only, `--output-dir` template-only (`lib/cli/src/crewai_cli/cli.py:1335-1477`) |
| `crewai run` | Loads JSON definition directly and kicks off crew (`README.md:208`) |
| `crewai train -n 5 -f trained_agents_data.pkl` | `train(n-iterations=5, filename=trained_agents_data.pkl)`; calls `get_or_create_project_id()` (`lib/cli/src/crewai_cli/cli.py:1501-1539`) |
| `crewai (evaluate\|replay\|eval)` | Lazy `evaluate_crew`/`replay_task_command`/`eval_crew`/`eval_models` shims (`lib/cli/src/crewai_cli/cli.py:1210-1244`, `lib/cli/src/crewai_cli/cli.py:1480-1498`) |
| `crewai version [--tools]` | Reports framework then CLI version |
| `crewai uv` | Passthrough requiring `pyproject.toml`, injects tool-credential env |
| checkpoints TUI | Defaults `./.checkpoints` / `./.checkpoints.db`; bindings `q`uit/`r`efresh/(r)`e`sume/`f`ork (`lib/cli/src/crewai_cli/checkpoint_cli.py:389-466`, `lib/cli/src/crewai_cli/checkpoint_tui.py:1036-1050`) |
| `uv tool install crewai` / `uv tool list` / `uv tool install crewai --upgrade` | Global CLI install/verify/upgrade (`README.md:169-202`) |
| `python scripts/age90_file_input_runner.py --mode <inspect\|fallback\|payload\|kickoff\|all>` | Manual PDF-input runner; only `kickoff` calls LLM (`scripts/age90_file_input_runner.py:172-230`) |
| `python scripts/wharf_runner.py --topic ... --runs N --amp-url ...` | Three-agent Flow tracing demo over hosted Firecrawl MCP (`scripts/wharf_runner.py:861-863`, `scripts/wharf_runner.py:1091-1105`) |

| Env var | Meaning |
|---|---|
| `OPENAI_API_KEY` / `ANTHROPIC_API_KEY` / `GEMINI_API_KEY` / `AZURE_API_KEY` / `OPENROUTER_API_KEY` | Provider auth (`.env.test:39-43`) |
| `CREWAI_DISABLE_TELEMETRY=true`, `OTEL_SDK_DISABLED=true/false`, `CREWAI_TESTING=true`, `CREWAI_TRACING_ENABLED=false` | Telemetry/tracing/test-mode switches (`.env.test:170-179`; `wharf_runner.py` sets `OTEL_SDK_DISABLED=false`) |
| `CREWAI_PERSONAL_ACCESS_TOKEN`, `CREWAI_PLUS_URL` | Platform auth/URL; `CREWAI_PLATFORM_INTEGRATION_TOKEN` must stay unset in tests (`.env.test:147-157`) |
| `CREWAI_STORAGE_DIR` | Isolated storage dir in tests (`conftest.py:559-654`) |
| `CREWAI_DMN` | Non-interactive mode skipping `pick()` picker (`lib/cli/src/crewai_cli/cli.py:1335-1477`) |

| Config | Location / format |
|---|---|
| Crew definition (JSON-first) | `agents/*.jsonc` + `crew.jsonc` with `{placeholder}` interpolation |
| Crew definition (classic) | `crew.py` + `config/agents.yaml` + `config/tasks.yaml` with `@CrewBase` |
| CLI settings | `~/.config/crewai/settings.json` (0o700/0o600) |
| Checkpoints | `./.checkpoints` dir or `./.checkpoints.db` SQLite |
| Docs nav | `docs/docs.json`; enterprise spec `docs/edge/enterprise-api.base.yaml` |

## 9. Extensibility Points

- New agent behavior: subclass or configure `Agent` in `lib/crewai/src/crewai/agent/core.py`; add planning via `PlanningConfig`, execution via `CrewAgentExecutor`, caching via `CacheHandler`.
- New task type/guardrail: extend `Task`/`ConditionalTask` or implement `LLMGuardrail` in `lib/crewai/src/crewai/task.py`; record failures via `ToolFailurePolicy`/`ToolFailureRecord` in `crewai/tools/tool_failure.py`.
- New tool: subclass `BaseTool` in `lib/crewai/src/crewai/tools/base_tool.py` (auto-registered via `__init_subclass__` into `_TOOL_TYPE_REGISTRY`); structured variants via `CrewStructuredTool` in `tools/structured_tool.py`; catalog additions under `lib/crewai-tools/src/crewai_tools/`.
- New LLM provider: implement `BaseLLM` in `lib/crewai/src/crewai/llms/base_llm.py` and add provider module under `lib/crewai/src/crewai/llms/providers/`; register model list alongside `ANTHROPIC_MODELS`/`OPENAI_MODELS`/etc. in `crewai/llm.py`.
- New flow control: add `@start`/`@listen`/`@router` methods on `Flow` subclasses (`lib/crewai/src/crewai/flow/flow.py`); conditions in `flow/_conditions`, HITL in `_human_feedback`, persistence via `crewai/state/provider.py` (`JsonProvider`/`SqliteProvider`).
- New knowledge source/embedder/RAG backend: subclass `BaseKnowledgeSource` under `knowledge/source/`, register in `_KNOWN_SOURCES` in `lib/crewai/src/crewai/knowledge/knowledge.py`; embedders via `rag/embeddings/` factory `build_embedder`; vector backends under `rag/chromadb|qdrant|lancedb`.
- New events/tracing backend: add typed events under `events/types/` and handlers on the singleton in `events/event_bus.py`; tracing listeners beside `trace_listener.py`/`trace_batch_manager.py`; observability docs under `docs/edge/en/observability/`.
- New transport/interop: MCP via `mcp/client.py`/`mcp/config.py`/`mcp/tool_resolver.py`; A2A via `a2a/config.py` (`A2AConfig`); skills via `skills/models.py` (`SkillFrontmatter`, `DisclosureLevel`).
- New CLI command/template: add module under `lib/cli/src/crewai_cli/` (e.g. `deploy/`, `triggers/`, `skills/`) and wire into `cli.py:1336-1392`; templates under `cli/templates/`.

## 10. Limitations and Gotchas

- **Only two crew processes exist.** `Process` defines just `sequential` and `hierarchical`; `consensual` is a commented `# TODO` (`lib/crewai/src/crewai/process.py:72141-72148`). Designs assuming voting/consensus orchestration have no native support.
- **Large-file bodies are truncated in analysis sources.** ~547 lib files and 4257 docs files carry `... (truncated, N more characters)` markers (e.g. `crew.py`, `llm.py`, `base_llm.py`, `event_bus.py`, `flows`/`memory`/`tasks` concept pages). Any claim below the cutoff is unverifiable from the chunk and was not guessed.
- **Setting `CREWAI_PLATFORM_INTEGRATION_TOKEN` breaks tests.** `.env.test:147-155` documents three `test_context.py` failures when the variable is set, so it is intentionally left commented out; CI fixtures depend on its absence.
- **Docs edits must start in English and never touch snapshots.** `AGENTS.md:355-364` and `DOCS_TRANSLATIONS.md:678-709` require MDX edits under `docs/edge/en/`, sync to `ar`/`ko`/`pt-BR`, and forbid modifying `docs/v*/` frozen snapshots; `prefix_version_paths.py` migration is one-time and idempotent.
- **AI-authored contributions need labels and linked issues.** `llm-generated` label is mandatory for AI/LLM PRs (`.github/CONTRIBUTING.md:5-7`); first-time PRs must link an open issue or `ftc-require-issue` comments, labels `needs-issue`, and closes (`.github/workflows/ftc-require-issue.yml:100-113`).
- **Telemetry and tracing defaults surprise offline users.** OTLP export to `https://telemetry.crewai.com:4319` is on unless `CREWAI_DISABLE_TELEMETRY=true`; `wharf_runner.py` inverts `OTEL_SDK_DISABLED` to `false` for demos while tests force it `true`. Declining upload in the demo only buffers locally and flow completion does not confirm collector acceptance (`scripts/wharf_runner.py:881-884`).
- **Checkpoint location auto-switches.** `_detect_location` prefers `./.checkpoints.db` when the `./.checkpoints` dir is absent and sniffs SQLite magic `b"SQLite format 3\x00"` (`lib/cli/src/crewai_cli/checkpoint_cli.py:389-466`); tooling that hardcodes one path reads stale state.

## 11. How It Compares to Alternatives

- LangChain: general LLM application framework with chains/tools that CrewAI explicitly disavows as a dependency ("completely **independent of LangChain or other agent frameworks**", `lib/crewai/README.md:20843-20847`); CrewAI instead pairs opinionated role-based Crews with event-driven Flows plus CLI scaffolding.
- ChromaDB / Qdrant / LanceDB-backed RAG stacks (also supported as CrewAI `rag/` backends): standalone vector retrieval without agent orchestration, planning, delegation, or crew/flow checkpointing; CrewAI embeds them as knowledge/memory storage.
- Firecrawl MCP / generic MCP servers: single-capability tool transports (search/scrape) exercised by `wharf_runner.py` over `https://mcp.firecrawl.dev/v2/mcp` (`scripts/wharf_runner.py:924-935`); CrewAI consumes them as one tool source among `BaseTool`, A2A, apps, and skills.
- CrewAI AMP (commercial): not an alternative runtime but the managed deployment/observability/governance plane over the same open-source Crews/Flows (`README.md:22-36`); self-hosted use keeps execution local with JSON/SQLite checkpoints while AMP adds per-crew URLs, Bearer auth, and `GET /inputs` → `POST /kickoff` → `GET /status/{kickoff_id}` operations.

Positioning: CrewAI occupies the production multi-agent orchestration tier — narrower than general LLM frameworks, more opinionated than raw RAG/tool servers — trading framework generality for role-based autonomy bounded by deterministic flow control, checkpointed state, and enterprise deployment.

## Appendix: Selected Code Snippets

`lib/crewai/src/crewai/process.py:72141-72148` — execution modes:

```python
class Process(str, Enum):
    sequential = "sequential"
    hierarchical = "hierarchical"
    # TODO: consensual = 'consensual'
```

`lib/crewai/src/crewai/flow/flow.py:52543-52589` — Flow public surface:

```python
class Flow(_ConversationalMixin, RuntimeFlow[T]):
    """Public Flow class with conversational extension behavior."""

__all__ = [
    "_INITIAL_STATE_CLASS_MARKER",
    "Flow",
    "FlowMeta",
    "FlowState",
    "and_",
    "listen",
    "or_",
    "router",
    "start",
]
```

`lib/crewai/src/crewai/knowledge/knowledge.py:59819-59905` — knowledge source registry:

```python
_KNOWN_SOURCES: dict[str, type[BaseKnowledgeSource]] = {
    "string": StringKnowledgeSource,
    "docling": CrewDoclingSource,
    "csv": CSVKnowledgeSource,
    "excel": ExcelKnowledgeSource,
    "json": JSONKnowledgeSource,
    "pdf": PDFKnowledgeSource,
    "text_file": TextFileKnowledgeSource,
}
```

`docs/edge/enterprise-api.base.yaml:65781-65838` — AMP REST contract head:

```yaml
openapi: 3.0.3
info:
  title: CrewAI AMP API
  description: |
    REST API for interacting with your deployed CrewAI crews on CrewAI AMP.
  version: 1.0.0
servers:
  - url: https://your-actual-crew-name.crewai.com
security:
  - BearerAuth: []
paths:
  /inputs:
    get:
      summary: Get Required Inputs
      operationId: getRequiredInputs
  /kickoff:
    post:
      summary: Start Crew Execution
      operationId: startCrewExecution
```
