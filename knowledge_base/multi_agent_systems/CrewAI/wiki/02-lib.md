[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# lib
**In one sentence:** `lib/` holds the five shippable Python packages of CrewAI — the `crewai` agent/flow runtime, `crewai-tools`, `crewai-core` shared utilities, `crewai-cli`, and `crewai-files` — plus `devtools`.
## Key points
- `lib/crewai` is the framework itself, described as "a lean, lightning-fast Python framework built entirely from scratch — completely **independent of LangChain or other agent frameworks**", with `CrewAI Crews` for autonomy/collaboration and `CrewAI Flows` for event-driven control (`lib/crewai/README.md:20843-20847`).
- The public API is re-exported from `crewai/__init__.py` (`Agent`, `Crew`, `Flow`, `Task`, `LLM`, `BaseLLM`, `Knowledge`, `Memory`, `Process`, `CrewOutput`, `TaskOutput`, `LLMGuardrail`, `PlanningConfig`, `ExecutionContext`, `RuntimeState`, `Entity`, `__version__ = "1.15.25"`), with `Memory` lazily imported to defer the lancedb import (`lib/crewai/src/crewai/__init__.py:21285-21298`, `lib/crewai/src/crewai/__init__.py:21328-21343`, `lib/crewai/src/crewai/__init__.py:21464-21482`).
- `Crew` is a Pydantic model wiring `Agent`, `Task`, `Knowledge`, `Memory`, `SecurityConfig`, `Fingerprint`, `CheckpointConfig`, planning (`CrewPlanner`), training (`CrewTrainingHandler`), RPM control, and the `crewai_event_bus` (`lib/crewai/src/crewai/crew.py:38534-38627`); `Process` allows only `sequential` and `hierarchical` (`lib/crewai/src/crewai/process.py:72141-72148`).
- `Flow` is a thin re-export layer: implementation split across `crewai.flow.dsl` (`@start`/`@listen`/`@router`, `or_`/`and_`), `crewai.flow.flow_definition`, `crewai.flow.runtime`, and `crewai.flow.conversational_mixin`, with `FlowConfig` exposing `hitl_provider` and `input_provider` (`lib/crewai/src/crewai/flow/flow.py:52543-52589`, `lib/crewai/src/crewai/flow/flow_config.py:52611-52626`).
- The LLM stack is `LLM` (provider-dispatching facade importing model lists `ANTHROPIC_MODELS`, `AZURE_MODELS`, `BEDROCK_MODELS`, `GEMINI_MODELS`, `OPENAI_MODELS`) over abstract `BaseLLM`, which emits `LLMCallStartedEvent`/`LLMCallCompletedEvent`/`LLMCallFailedEvent`/`LLMStreamChunkEvent`/`LLMThinkingChunkEvent` (`lib/crewai/src/crewai/llm.py:61905-61916`, `lib/crewai/src/crewai/llms/base_llm.py:62554-62593`).
- `crewai-core` is the shared leaf layer (`crewai_core==1.15.25` pinned by both CLI and framework): OAuth2 auth providers, `Settings` at `~/.config/crewai/settings.json` (0o700 dir / 0o600 file), and anonymous OTLP telemetry to `https://telemetry.crewai.com:4319` that never collects prompts, task descriptions, backstories/goals, or responses (`lib/cli/pyproject.toml:49-50`, `lib/crewai/pyproject.toml:21121-21122`, `lib/crewai-core/src/crewai_core/settings.py:251703`, `lib/crewai-core/src/crewai_core/telemetry.py:25159-25167`, `lib/crewai-core/src/crewai_core/telemetry.py:25203-25204`).
- The CLI (`crewai = "crewai_cli.cli:crewai"`, `crewai = "crewai.cli:crewai"` entry points) scaffolds `crew`/`flow`/`tool`/`skill`/`template` projects, runs/trains/tests/replays crews, and inspects checkpoints defaulting to `./.checkpoints` (dir) / `./.checkpoints.db` (SQLite), preferring the `.db` when the dir is absent (`lib/cli/pyproject.toml:73-74`, `lib/crewai/pyproject.toml:21264-21265`, `lib/cli/src/crewai_cli/cli.py:1336-1392`, `lib/cli/src/crewai_cli/checkpoint_cli.py:450-466`).
---
## crewai runtime: Agent, Crew, Task
`Agent` lives in `crewai/agent/core.py` ("Core agent implementation for the CrewAI framework"), composing `PlanningConfig`, knowledge-retrieval helpers (`ahandle_knowledge_retrieval`, `handle_knowledge_retrieval`, `prepare_tools`, `process_tool_results`), `CrewAgentExecutor`, `CacheHandler`, and the event bus (`lib/crewai/src/crewai/agent/core.py:33081-33137`).

`Crew` (`lib/crewai/src/crewai/crew.py`, 2560 lines — body truncated in chunk, see note) imports, verbatim (`lib/crewai/src/crewai/crew.py:38534-38627`):

```python
from crewai.agent import Agent
from crewai.crew import Crew
from crewai.flow.flow import Flow
from crewai.task import Task
from crewai.knowledge.knowledge import Knowledge, _resolve_knowledge_sources
from crewai.memory.memory_scope import MemoryScope, MemorySlice, _ensure_memory_kind
from crewai.memory.unified_memory import Memory
from crewai.process import Process
from crewai.state.checkpoint_config import (
    CheckpointConfig,
    _coerce_checkpoint,
    apply_checkpoint,
)
from crewai.tools.tool_failure import ToolFailurePolicy
from crewai.utilities.planning_handler import CrewPlanner
from crewai.utilities.rpm_controller import RPMController
from crewai.utilities.training_handler import CrewTrainingHandler
```

Execution modes (`lib/crewai/src/crewai/process.py:72141-72148`):

```python
class Process(str, Enum):
    sequential = "sequential"
    hierarchical = "hierarchical"
    # TODO: consensual = 'consensual'
```

`Task` (`lib/crewai/src/crewai/task.py`, 1567 lines — body truncated) emits `TaskStartedEvent`/`TaskCompletedEvent`/`TaskFailedEvent`, supports `ConditionalTask`, `LLMGuardrail`/`hallucination_guardrail`, `OutputFormat`, and tool-failure collection (`ToolFailurePolicy`, `ToolFailureRecord`, `merge_tool_failures`, `tool_failure_collector`) (`lib/crewai/src/crewai/task.py:84028-84049`).

**Covers:** `lib/crewai/src/crewai/__init__.py`, `lib/crewai/src/crewai/agent/core.py`, `lib/crewai/src/crewai/crew.py`, `lib/crewai/src/crewai/task.py`, `lib/crewai/src/crewai/tasks/`, `lib/crewai/src/crewai/process.py`, `lib/crewai/src/crewai/project/`

## Flow framework
`crewai/flow/flow.py` (48 lines, fully visible) is only a compatibility surface (`lib/crewai/src/crewai/flow/flow.py:52543-52589`):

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

`FlowConfig` singleton holds `_hitl_provider` and `_input_provider` (console defaults, overridable by deployments) (`lib/crewai/src/crewai/flow/flow_config.py:52611-52626`). Persistence backends are `JsonProvider`/`SqliteProvider` via `crewai.state.provider`; the DSL pieces are `_start`, `_listen`, `_router`, `_conditions`, `_human_feedback` (`lib/crewai/src/crewai/state/checkpoint_config.py:82409-82410`, `lib/crewai/src/crewai/flow/flow.py:52547-52552`).

**Covers:** `lib/crewai/src/crewai/flow/`

## LLM layer
`crewai/llm.py` (2715 lines — body truncated) is the user-facing facade; `crewai/llms/base_llm.py` (1189 lines — body truncated) is the abstract base "for all LLM implementations in CrewAI, including common functionality for native SDK implementations", with `JsonResponseFormat` (`{"type": "json_object"}`) and `LLMCallBlockedError` (`lib/crewai/src/crewai/llms/base_llm.py:62554-62627`). Per-provider completions live under `lib/crewai/src/crewai/llms/providers/` (`openai`, `anthropic`, `azure`, `bedrock`, `gemini`, …), plus `llm_overlay.py`, `llm_cache.py`, `context_window.py`, and `hooks/` (`LLMCallHookContext`, `HookAborted`).

**Covers:** `lib/crewai/src/crewai/llm.py`, `lib/crewai/src/crewai/llms/`, `lib/crewai/src/crewai/hooks/`

## Memory, knowledge, RAG
`Knowledge` is a Pydantic model (`sources`, `storage`, `embedder`, `collection_name`) with `_KNOWN_SOURCES` mapping `source_type` tags to classes (`lib/crewai/src/crewai/knowledge/knowledge.py:59819-59905`):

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

| Area | Files |
|---|---|
| Unified memory | `memory/unified_memory.py` ("single intelligent memory with LLM analysis and pluggable storage"), `memory/types.py` (`MemoryConfig`, `MemoryMatch`, `MemoryRecord`, `ScopeInfo`, `compute_composite_score`, `embed_text`), `memory/storage/backend.py` (`lib/crewai/src/crewai/memory/unified_memory.py:71637-71674`) |
| Knowledge sources | `knowledge/source/` (`base_knowledge_source.py`, `csv/excel/json/pdf/string/text_file`, `crew_docling_source.py`), `knowledge/storage/`, `knowledge/knowledge_config.py` |
| Embeddings/RAG | `rag/embeddings/` (providers + factory `build_embedder`), `rag/core/` (`base_client.py`, `base_embeddings_callable.py`), `rag/config/`, `rag/chromadb|qdrant|lancedb` |

**Covers:** `lib/crewai/src/crewai/memory/`, `lib/crewai/src/crewai/knowledge/`, `lib/crewai/src/crewai/rag/`

## Tools (built-in)
`BaseTool` (`lib/crewai/src/crewai/tools/base_tool.py`, 787 lines — body truncated) keeps a `_TOOL_TYPE_REGISTRY: dict[str, type]` populated by `__init_subclass__` "for checkpoint deserialization so that `list[BaseTool]` fields resolve the concrete class" (`lib/crewai/src/crewai/tools/base_tool.py:87929-87936`). Agent-facing delegation tools live in `tools/agent_tools/` (`delegate_work_tool.py`, `ask_question_tool.py`, `read_file_tool.py`, `add_image_tool.py`, `base_agent_tools.py`); failures use `ToolFailure`/`ToolFailurePolicy`/`ToolFailureReason`; `tools/structured_tool.py` provides `CrewStructuredTool` with schema serialize/deserialize helpers (`lib/crewai/src/crewai/tools/base_tool.py:87912-87923`).

**Covers:** `lib/crewai/src/crewai/tools/`

## Events, tracing, telemetry
The event bus (`events/event_bus.py`, 955 lines — body truncated) is "a singleton event bus that allows registration and handling of events … supporting both synchronous and asynchronous event handlers with optional dependency management", with scope helpers (`push_event_scope`/`pop_event_scope`, `SCOPE_STARTING_EVENTS`/`SCOPE_ENDING_EVENTS`, `VALID_EVENT_PAIRS`) and `build_execution_plan` for handler graphs (`lib/crewai/src/crewai/events/event_bus.py:39798-39844`). Typed events cover agents, crews, tasks, flows, LLM calls, guardrails, tools, memory, knowledge, MCP, A2A, checkpoints, skills, observations, reasoning, hooks, env, logging, system (`lib/crewai/src/crewai/events/types/`). Tracing listeners (`trace_listener.py`, `trace_batch_manager.py`, `first_time_trace_handler.py`) feed the Control Plane; `crewai.telemetry` extends the `crewai_core.telemetry` leaf layer.

**Covers:** `lib/crewai/src/crewai/events/`, `lib/crewai/src/crewai/telemetry/`

## A2A, MCP, skills, security, state
- **A2A** (`a2a/`, bodies truncated): `config.py` holds `A2AConfig`/`A2AClientConfig`/`A2AServerConfig` built on `a2a-sdk` agent-card types (`AgentCapabilities`, `AgentCardSignature`, `AgentInterface`, `AgentProvider`, `AgentSkill`, `SecurityScheme`) plus `ServerExtension`/`UpdateConfig`; optional extra `a2a = ["a2a-sdk~=0.3.10", "httpx-auth~=0.23.1", "httpx-sse~=0.4.0", "aiocache[redis,memcached]~=0.12.3"]` (`lib/crewai/src/crewai/a2a/config.py:22657-22703`, `lib/crewai/pyproject.toml:21224-21229`).
- **MCP**: `mcp/client.py`, `mcp/config.py`, `mcp/tool_resolver.py`, `mcp/filters.py`, transports `stdio`/`http`/`sse` (`lib/crewai/src/crewai/mcp/`).
- **Skills**: Agent Skills standard with `DisclosureLevel = Literal[1, 2, 3]` (`METADATA = 1` frontmatter only, `INSTRUCTIONS = 2` full body, `RESOURCES = 3` scripts/references/assets cataloged), `SkillFrontmatter` (name 1–64 chars, lowercase alphanumeric + hyphens), `MAX_DESCRIPTION_LENGTH = 1024` (`lib/crewai/src/crewai/skills/models.py:81461-81507`).
- **Security**: `security/fingerprint.py` (`Fingerprint`), `security/security_config.py` (`SecurityConfig`).
- **State/checkpoints**: `CheckpointConfig` with `CheckpointEventType` literal covering `task_started/completed/failed`, `crew_kickoff_*`, `crew_train_*`, `crew_test_*`, `agent_execution_*`, `flow_created/started/finished/failed/paused`, `method_execution_*`, `human_feedback_*`, `flow_input_*`, `llm_call_*`, `llm_guardrail_*` (`lib/crewai/src/crewai/state/checkpoint_config.py:82400-82456`); providers `JsonProvider`/`SqliteProvider`; `RuntimeState` with `Entity = Annotated[Flow | Crew | Agent, Field(discriminator="entity_type")]` (`lib/crewai/src/crewai/__init__.py:21440-21448`).

**Covers:** `lib/crewai/src/crewai/a2a/`, `lib/crewai/src/crewai/mcp/`, `lib/crewai/src/crewai/skills/`, `lib/crewai/src/crewai/security/`, `lib/crewai/src/crewai/state/`, `lib/crewai/src/crewai/experimental/`

## crewai-core (shared leaf)
`crewai-core` is imported by both `crewai` and `crewai-cli` (`crewai-core==1.15.25` in both dependency lists) and re-exported through thin CLI shims (`crewai_cli/authentication/*`, `crewai_cli/config.py` re-export `crewai_core.settings`) (`lib/crewai-core/src/crewai_core/settings.py:25178-25198`, `lib/cli/src/crewai_cli/config.py:1660-1689`, `lib/cli/src/crewai_cli/authentication/main.py:202-213`).

| Module | Role |
|---|---|
| `auth/` (`oauth2.py`, `token.py`, `utils.py` + providers `auth0/okta/entra_id/keycloak/workos/base_provider`) | OAuth2 login; CLI `_post_login` also logs into the tool repository via `ToolCommand().login()` |
| `settings.py` | `DEFAULT_CONFIG_PATH = Path.home() / ".config" / "crewai" / "settings.json"`, 0o700 dir (`_ensure_dir_mode`), atomic 0o600 writes (`_write_secure_json`) |
| `telemetry.py` | OTLP to `https://telemetry.crewai.com:4319`, service `crewAI-telemetry`, tracer `crewai.telemetry`; `DeploySource = Literal["cli", "tui"]` |
| `plus_api.py` / `platform_apps.py` / `project.py` (`get_project_id`) / `runtime_env.py` (`detect_coding_agent`, `detect_cpu_band`, `detect_runtime_context`) / `token_manager.py` / `tool_credentials.py` / `user_data.py` / `printer.py` / `lock_store.py` / `paths.py` / `constants.py` / `version.py` | Platform API, project identity, runtime detection, credential/token storage, console output |

**Covers:** `lib/crewai-core/src/crewai_core/`

## crewai-cli
Standalone package `crewai-cli==1.15.25` (`crewai-core` pulled in, framework not required for offline commands). Entry `crewai = "crewai_cli.cli:crewai"`; `crewai version` tries `get_version("crewai")` then `get_version("crewai-cli")` (`lib/cli/pyproject.toml:40-74`, `lib/cli/src/crewai_cli/cli.py:1286-1301`).

| Command | Signature / behavior |
|---|---|
| `create` | `create(type: crew\|flow\|tool\|skill\|template, name, provider, skip_provider, classic, declarative, in_project, output_dir)`; `--classic` = Python/YAML crew vs JSON crew; `--declarative` flow-only; `--no-project` skill-only; `--output-dir` template-only; interactive `pick()` picker unless `CREWAI_DMN` (`lib/cli/src/crewai_cli/cli.py:1335-1477`) |
| `train` | `-n/--n-iterations` default `5`, `-f/--filename` default `trained_agents_data.pkl`; calls `get_or_create_project_id()` (`lib/cli/src/crewai_cli/cli.py:1501-1539`) |
| `version [--tools]`, `uv` passthrough, `train/evaluate/replay/run/eval` shims | lazy `train_crew`/`evaluate_crew`/`replay_task_command`/`run_crew`/`eval_crew`/`eval_models` imports; `uv` requires `pyproject.toml` and injects tool credentials env (`lib/cli/src/crewai_cli/cli.py:1210-1244`, `lib/cli/src/crewai_cli/cli.py:1304-1333`, `lib/cli/src/crewai_cli/cli.py:1480-1498`) |
| checkpoints | `_DEFAULT_DIR = "./.checkpoints"`, `_DEFAULT_DB = "./.checkpoints.db"`; `_detect_location` prefers `.db` when dir missing; SQLite magic `b"SQLite format 3\x00"`; queries `_SELECT_ALL/_SELECT_ONE/_SELECT_LATEST/_DELETE_OLDER_THAN/_DELETE_KEEP_N/_COUNT_CHECKPOINTS/_SELECT_LIKE`; Textual TUI (`CheckpointTUI`, bindings `q`uit/`r`efresh/(r)`e`sume/`f`ork) (`lib/cli/src/crewai_cli/checkpoint_cli.py:389-466`, `lib/cli/src/crewai_cli/checkpoint_tui.py:1036-1050`) |
| other modules | `deploy/` (`archive.py`, `main.py`, `validate.py`), `organization/`, `remote_template/`, `skills/`, `triggers/`, `tools/`, `enterprise/`, `settings/`, `add_crew_to_flow.py` (requires `pyproject.toml` + `src/<flow>/crews`, templates `agents.yaml`/`tasks.yaml`/`crew.py`), `provider.py`, `model_catalog.py`, `plus_api.py`, `command.py` (`BaseCommand`, `PlusAPIMixin`, `AuthenticationRequiredError`), `constants.py` (enterprise URL + OAuth2 defaults + per-provider `ENV_VARS` key prompts) |

**Covers:** `lib/cli/src/crewai_cli/`, `lib/cli/tests/`

## crewai-tools
Optional extra (`tools = ["crewai-tools==1.15.25"]`). `__init__.py` re-exports one class per integration: `EnterpriseActionTool`, `MCPServerAdapter`, `ZapierActionTool`, `BedrockInvokeAgentTool`, `BedrockKBRetrieverTool`, `S3ReaderTool`/`S3WriterTool`, `AIMindTool`, `ApifyActorsTool`, `ArxivPaperTool`, Brave family (`BraveSearchTool`, `BraveWebSearchTool`, `BraveImageSearchTool`, `BraveNewsSearchTool`, `BraveVideoSearchTool`, `BraveLLMContextTool`, `BraveLocalPOIsTool/DescriptionTool`), BrightData (`BrightDataDatasetTool`, `BrightDataSearchTool`, `BrightDataWebUnlockerTool`), `BrowserbaseLoadTool`, `CodeDocsSearchTool`, `ComposioTool`, ContextualAI (`CreateAgent/Parse/Query/Rerank`), `CouchbaseFTSVectorSearchTool`, `CrewaiPlatformTools`, `CSVSearchTool`, `DallETool`, `DatabricksQueryTool`, Daytona (`Exec/File/Python`), `DB2VectorSearchTool`, `DirectoryReadTool`/`DirectorySearchTool`, `DOCXSearchTool`, … (`lib/crewai-tools/src/crewai_tools/__init__.py:263750-263826`, `lib/crewai/pyproject.toml:21169-21171`). Supporting layers: `rag/` (chunkers, loaders for csv/docx/pdf/json/mdx/xml/text/webpage/docs-site/github/mysql/postgres/youtube, `embedding_service.py`), `adapters/` (`mcp_adapter.py`, `rag_adapter.py`, `crewai_rag_adapter.py`, `lancedb_adapter.py`, `enterprise_adapter.py`, `zapier_adapter.py`, `tool_collection.py`), `aws/` (bedrock agents/browser/code-interpreter/knowledge-base, S3), `security/` (`safe_path.py`, `safe_requests.py`, `ssrf_adapter.py`).

**Covers:** `lib/crewai-tools/src/crewai_tools/`, `lib/crewai-tools/tests/`

## crewai-files
"File handling utilities for crewAI tasks": typed sources (`FileBytes`, `FilePath`, `FileSource`, `FileSourceInput`, `FileStream`, `FileUrl`, `RawFileInput`), resolved refs (`FileReference`, `InlineBase64`, `InlineBytes`, `ResolvedFile`, `ResolvedFileType`, `UrlReference`), typed files (audio/image/pdf/text/video + extensions/MIME), multimodal formatters (`format_multimodal_content`, `aformat_multimodal_content`), per-provider processing constraints/validators/transformers, resolution (`resolver.py`), per-provider uploaders (openai/anthropic/gemini/bedrock + factory), and upload cache (`UploadCache`, `CachedUpload`, `get_upload_cache`) (`lib/crewai-files/src/crewai_files/__init__.py:254086-254142`). Consumed optionally via `file-processing = ["crewai-files"]` extra with `HAS_CREWAI_FILES` guards in `crew.py`/`base_llm.py` (`lib/crewai/pyproject.toml:21230-21232`, `lib/crewai/src/crewai/crew.py:38521-38529`, `lib/crewai/src/crewai/llms/base_llm.py:62609-62614`).

**Covers:** `lib/crewai-files/src/crewai_files/`, `lib/crewai-files/tests/`

## devtools
Repo tooling package (`lib/devtools/`): `cli.py` (2549 lines — body truncated), `docs_check.py`, `docs_versioning.py`, `prompts.py`, with tests `test_docs_versioning.py`/`test_toml_updates.py` (`lib/devtools/README.md:309485-309563`, `lib/devtools/src/crewai_devtools/cli.py:309617-310007`).

**Covers:** `lib/devtools/`

## Truncation note
The chunk marks ~547 of its 2000 files with inline `... (truncated, N more characters)` cutoffs, so only the visible heads were used here; bodies below the cutoff were not guessed. Cut files include (chunk lines of the marker in parentheses): `checkpoint_cli.py` (756), `checkpoint_tui.py` (1178), `cli.py` (1568), `constants.py` (2026), `create_json_crew.py` (2865), `crew_run_tui.py` (3255), `deploy/main.py` (3797), `deploy/validate.py` (4179), `experimental/eval_crew.py` (4691), `run_crew.py` (7145), `run_declarative_flow.py` (7472), `crewai/README.md` (21105), `a2a/config.py` (23023), `a2a/task_helpers.py` (28850), `agent/core.py` (33394), `agents/agent_builder/base_agent.py` (35731), `crew.py` (38790), `events/event_bus.py` (40139), `flow/runtime/__init__.py` (54904), `lite_agent.py` (61699), `llm.py` (62220), `llms/base_llm.py` (62902), plus most other files over a few hundred lines. Fully visible short files relied on above: `process.py` (72135-72149), `flow/flow.py` (52540-52590), `flow/flow_config.py` (52592+), `knowledge/knowledge.py` head (59794+), `skills/models.py` head (81458+), `state/checkpoint_config.py` head (82397+), `crewai/__init__.py` (21275-21483), `crewai-core/settings.py` head (251675+), `crewai-core/telemetry.py` head (251956+), `crewai-files/__init__.py` head (254083+), `crewai-tools/__init__.py` head (263747+), `cli/pyproject.toml` (37-85), `crewai/pyproject.toml` (21108-21273).
