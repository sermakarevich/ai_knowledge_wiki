[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Plans
**In one sentence:** The `plans/` directory holds design documents that specify future or in-progress refactors and features — per-node dbt orchestration, typed deployment SDK generation, deployment CRUD events, Typer-to-Cyclopts CLI migration, Runner decomposition, and Docker BuildKit support — without shipping runtime code itself.
## Key points
- Per-node dbt orchestration replaces reactive `PrefectDbtRunner` (dbt controls DAG traversal, concurrency, retries) with proactive `PrefectDbtOrchestrator` that parses the manifest upfront, computes waves, and creates per-node tasks with retries, caching, concurrency limits, and asset lineage (plans/2025-01-31-per-node-dbt-orchestration.md:5-20).
- Custom deployment SDKs are generated solely from server-side metadata via `prefect sdk generate --output ./my_sdk.py [--flow NAME] [--deployment NAME]`, emitting a `DeploymentName` Literal, per-work-pool TypedDicts, per-deployment classes with `with_options()`/`with_infra()`/`run()`/`run_async()`, and a `from_name()` namespace with `@overload` dispatch (plans/2026-01-06-custom-deployment-sdks.md:1-63).
- Deployment CRUD events add OSS `prefect.deployment.created`, `prefect.deployment.updated`, and `prefect.deployment.deleted` to match Cloud `Auditor` shape (minus actor resources), enabling automations on deployment lifecycle changes (plans/2026-01-12-deployment-crud-events.md:4-37).
- CLI Cyclopts migration is incremental and reversible: commands are either `migrated` (native handler in `src/prefect/cli/_cyclopts/<command>.py`) or `delegated` (stub forwarding via `_delegate()` to Typer), gated by internal `PREFECT_CLI_FAST=1`, with Typer as default until parity (plans/2026-02-05-cli-cyclopts-migration.md:6-62).
- Runner refactor decomposes the 1757-line `Runner` (`src/prefect/runner/runner.py`) into two mode classes (`_ScheduledRunPoller` for `start()`, `_FlowRunExecutor` for `execute_flow_run()`/`execute_bundle()`) plus shared services, keeping `Runner` as a thin backward-compatible facade with no public API change (plans/completed/2026-02-18-runner-refactor.md:4-24).
- Docker BuildKit support is opt-in via `build_backend="buildx"` (default stays `"docker-py"`), adding `src/prefect/docker/buildx.py` on `python-on-whales>=0.81` (optional `buildx` extra) to enable secrets, SSH, multi-platform builds, and `--mount` syntax (plans/completed/2026-03-25-buildkit-support.md:4-27).
---
## Per-Node dbt Orchestration
Proactive orchestration where Prefect (not dbt) controls execution, defined in `plans/2025-01-31-per-node-dbt-orchestration.md:1-28`.

Current vs new (plans/2025-01-31-per-node-dbt-orchestration.md:9-20):

- Reactive `PrefectDbtRunner`: registers callbacks, dbt handles DAG traversal, concurrency, retries.
- Proactive `PrefectDbtOrchestrator`: parse manifest upfront, compute waves, per-node retries, per-node caching, global concurrency limits, per-node task observability.

Architecture (plans/2025-01-31-per-node-dbt-orchestration.md:22-62):

```
ManifestParser ──▶ ExecutionWave (wave 0..N) ──▶ Per-Node/Wave Tasks (retries, cache, concurrency, assets)
DbtExecutor (Protocol): DbtCoreExecutor (dbtRunner.invoke(), local, state flags) | DbtCloudExecutor (ephemeral job, trigger, poll, delete)
Cache System: DbtNodeCachePolicy (SQL hash, config hash, upstream keys, NO run ID) + cache_expiration=timedelta(days=1)
```

Execution flow (plans/2025-01-31-per-node-dbt-orchestration.md:64-102): `run_build()` → parse manifest (or `dbt parse`) → compute waves (Wave 0: seeds, Wave 1: staging, Wave 2: marts) → apply `select`/`exclude` filters → per wave create tasks (`PER_NODE`: one task per node; `PER_WAVE`: one invocation with multiple selectors) → submit/wait → return `{ node_id: { status, result/error } }`.

Manifest strategy is to delegate parsing/selection to dbt and build only minimal graph utilities (plans/2025-01-31-per-node-dbt-orchestration.md:104-128):

- dbt provides: `dbt parse → manifest.json`, `dbt ls --select ...`, `nodes/sources`, `parent_map`/`child_map`.
- Prefect builds: `ManifestParser`, wave computation (topological sort), ephemeral resolution.

Verbatim interfaces (plans/2025-01-31-per-node-dbt-orchestration.md:161-250):

```python
@dataclass
class DbtNode:
    unique_id: str                              # e.g., "model.analytics.stg_users"
    name: str                                   # e.g., "stg_users"
    resource_type: NodeType                     # Model, Seed, Snapshot, Test
    depends_on: list[str]                       # List of upstream node unique_ids
    materialization: Optional[str]              # "view", "table", "incremental", "ephemeral"
    relation_name: Optional[str]                # Full database relation name
    original_file_path: Optional[str]           # Path to SQL file
    config: dict[str, Any]                      # Node configuration

@dataclass
class ExecutionWave:
    nodes: list[DbtNode]
    wave_number: int

class ManifestParser:
    def __init__(self, manifest_path: Path): ...
    def get_executable_nodes(self) -> dict[str, DbtNode]: ...
    def compute_execution_waves(self) -> list[ExecutionWave]: ...
    def filter_nodes(self, select: Optional[str] = None, exclude: Optional[str] = None) -> dict[str, DbtNode]: ...
    def get_node_dependencies(self, node_id: str) -> list[str]: ...
```

Executor protocol (plans/2025-01-31-per-node-dbt-orchestration.md:244-298):

```python
@dataclass
class ExecutionResult:
    success: bool
    node_ids: list[str]
    error: Optional[Exception] = None
    artifacts: Optional[dict[str, Any]] = None

@runtime_checkable
class DbtExecutor(Protocol):
    def execute_node(self, node: DbtNode, command: str, full_refresh: bool = False) -> ExecutionResult: ...
    def execute_wave(self, nodes: list[DbtNode], full_refresh: bool = False) -> ExecutionResult: ...

class DbtCoreExecutor:
    def __init__(self, settings: PrefectDbtSettings, threads: Optional[int] = None, state_path: Optional[Path] = None, defer: bool = False, defer_state_path: Optional[Path] = None, favor_state: bool = False): ...
```

## Custom Deployment SDKs
Typed SDK generation from workspace deployments for autocomplete and static checking (plans/2026-01-06-custom-deployment-sdks.md:1-8).

Before/after (plans/2026-01-06-custom-deployment-sdks.md:11-40):

```python
# Before: no autocomplete, typo caught only at runtime
from prefect.deployments import run_deployment
run_deployment(name="my-etl-flow/production", parameters={"sorce": "s3://bucket"})

# After: autocomplete + type checking
from my_sdk import deployments
deployments.from_name("my-etl-flow/production").with_options(timeout=60).with_infra(memory="8Gi").run(source="s3://bucket", batch_size=100)
```

`from_name()` uses `@overload` so each deployment name returns its correctly-typed class (plans/2026-01-06-custom-deployment-sdks.md:37-37).

CLI (plans/2026-01-06-custom-deployment-sdks.md:41-52):

```bash
prefect sdk generate --output ./my_sdk.py [--flow NAME] [--deployment NAME]
```

| Flag | Description |
|------|-------------|
| `--output`, `-o` | Output file path (required) |
| `--flow`, `-f` | Filter to specific flow (multiple allowed) |
| `--deployment`, `-d` | Filter to specific deployment (multiple allowed) |

Generated file contains `DeploymentName` Literal, per-work-pool `{WorkPoolName}JobVariables` TypedDicts, per-deployment class with `with_options()`/`with_infra()`/`run()`/`run_async()`, and `deployments.from_name()` namespace; all types come from server-side JSON Schema, never flow source inspection (plans/2026-01-06-custom-deployment-sdks.md:54-64).

Design choice is direct kwargs over TypedDict params for Pythonic call sites, better IDE autocomplete, and consistency with `@flow(retries=3)` / `task.with_options(timeout=60)` (plans/2026-01-06-custom-deployment-sdks.md:66-92).

Private layout only via CLI, no public Python API (plans/2026-01-06-custom-deployment-sdks.md:93-108):

```
Public: prefect sdk generate
Private src/prefect/_sdk/: schema conversion, name utilities, data models, API fetching, Jinja2 rendering, generator orchestration
```

Phase 1 schema converter excerpt (plans/2026-01-06-custom-deployment-sdks.md:114-169):

| JSON Schema | Python Type |
|-------------|-------------|
| `{"type": "string"}` | `str` |
| `{"type": "integer"}` | `int` |
| `{"type": "array", "items": {...}}` | `list[T]` |
| `{"type": "object", "additionalProperties": true}` | `dict[str, Any]` |
| `{"anyOf": [{"type": "T"}, {"type": "null"}]}` | `T \| None` |
| `{"enum": ["A","B","C"], "type": "string"}` | `Literal["A","B","C"]` |
| `{"prefixItems": [...], "type": "array"}` | `tuple[T1, T2, ...]` |
| `{}` (empty) / no `type` | `Any` |

Required = listed in `required` AND has no `default`; otherwise `NotRequired[T]`, matching server validation in `actions.py:287-304` (plans/2026-01-06-custom-deployment-sdks.md:146-154). Handles `$ref`/`definitions`/`$defs` resolution and circular refs → `Any` with warning (plans/2026-01-06-custom-deployment-sdks.md:140-145).

Phase 2 naming/data models (plans/2026-01-06-custom-deployment-sdks.md:204-244):

| Input | Identifier | Class Name |
|-------|------------|------------|
| `my-flow` | `my_flow` | `MyFlow` |
| `123-start` | `_123_start` | `_123Start` |
| `class` | `class_` | `Class_` |

Rules: non-ASCII handling, `-`/space → `_`, collapse `__`, leading-digit `_` prefix, keyword `_` suffix, empty → `_unnamed`; collisions get `_2`, `_3` suffixes. Models: `WorkPoolInfo`, `DeploymentInfo`, `FlowInfo`, `SDKData` (plans/2026-01-06-custom-deployment-sdks.md:218-244).

## Deployment CRUD Events
Emit OSS events for deployment create/update/delete so automations can react to lifecycle changes (plans/2026-01-12-deployment-crud-events.md:1-6). Tracks `https://github.com/PrefectHQ/prefect/issues/20176` (plans/2026-01-12-deployment-crud-events.md:4-4).

Current OSS emits `prefect.deployment.{status}`, `prefect.work-pool.updated`, `prefect.work-queue.updated`; missing `prefect.deployment.created/updated/deleted` (plans/2026-01-12-deployment-crud-events.md:10-21). Cloud emits via `Auditor` with `prefect.` prefix for orchestration objects (`deployment`, `flow`, `work-pool`), so OSS shape is identical minus actor resources for portability (plans/2026-01-12-deployment-crud-events.md:23-37).

Event specs (plans/2026-01-12-deployment-crud-events.md:39-99):

```python
Event(event="prefect.deployment.created",
  resource={"prefect.resource.id": f"prefect.deployment.{deployment.id}", "prefect.resource.name": deployment.name},
  related=[{"prefect.resource.id": f"prefect.flow.{flow.id}", "prefect.resource.name": flow.name, "prefect.resource.role": "flow"}],  # + work-queue/work-pool if present
  payload={...})

Event(event="prefect.deployment.updated",
  resource={...}, related=[...],
  payload={"updated_fields": ["description", "parameters"], "updates": {"description": {"from": "...", "to": "..."}}})

Event(event="prefect.deployment.deleted",
  resource={...}, related=[...])  # captured before deletion
```

Implementation (plans/2026-01-12-deployment-crud-events.md:101-154):

- Phase 1 in `src/prefect/server/models/events.py`: `deployment_created_event(session, deployment, occurred)`, `deployment_updated_event(session, deployment, changed_fields, occurred)`, `deployment_deleted_event(session, deployment, occurred)`, plus `_deployment_related_resources(session, deployment)` following `work_pool_updated_event` / `_flow_run_related_resources_from_orm` patterns.
- Phase 2 in `src/prefect/server/models/deployments.py`: `emit_deployment_created_event`, `emit_deployment_updated_event` (no-op when `changed_fields` empty), `emit_deployment_deleted_event` via `PrefectServerEventsClient().emit(... occurred=now("UTC"))` following `emit_work_queue_updated_event`.
- Phase 3 integration: `create_deployment` distinguishes new (`created >= invocation_time`) vs existing for created/updated; `update_deployment` diffs before/after; `delete_deployment` reads before delete; tested in `tests/server/api/test_deployments.py`.

Edge cases (plans/2026-01-12-deployment-crud-events.md:157-168):

| Scenario | Behavior |
|----------|----------|
| Upsert creates new deployment | Emit `created` event |
| Upsert updates existing deployment | Emit `updated` event |
| Update with no actual changes | No event emitted (changed_fields empty) |
| Delete non-existent deployment | No event (404 returned) |
| Deployment without work pool | Events still emitted, work-pool not in related |
| Bulk delete | Emit `deleted` event for each deployment |

Out of scope: actor tracking, audit-log UI, events for other resources (plans/2026-01-12-deployment-crud-events.md:183-187).

## CLI Cyclopts Migration
Migrate CLI from Typer to Cyclopts incrementally without behavior/output changes and with improved help/discovery startup via native lazy-loading (plans/2026-02-05-cli-cyclopts-migration.md:1-18).

Non-goals: one-PR rewrite, behavior changes (differences are regressions unless approved), solving the broader import-graph problem (plans/2026-02-05-cli-cyclopts-migration.md:8-11). Reference: FastMCP `jlowin/fastmcp#1062` Typer→Cyclopts migration as shape/test-coverage reference (plans/2026-02-05-cli-cyclopts-migration.md:14-17).

Terminology (plans/2026-02-05-cli-cyclopts-migration.md:19-36):

```python
# delegated (stub that forwards to typer)
deploy_app = cyclopts.App(name="deploy", help="Create and manage deployments.")
_app.command(deploy_app)
@deploy_app.default
def deploy_default(*tokens: str):
    _delegate("deploy", tokens)

# migrated (real cyclopts implementation)
@config_app.command()
def view(*, show_defaults: Annotated[bool, cyclopts.Parameter("--show-defaults", negative="--hide-defaults")] = False,
  show_sources: Annotated[bool, cyclopts.Parameter("--show-sources", negative="--hide-sources")] = True): ...
```

Toggle is internal `PREFECT_CLI_FAST=1` enables Cyclopts, unset uses Typer; wired in `src/prefect/cli/__init__.py` routing to `prefect.cli._cyclopts.app` vs `prefect.cli.root.app` (plans/2026-02-05-cli-cyclopts-migration.md:51-68):

```python
_USE_CYCLOPTS = os.environ.get("PREFECT_CLI_FAST", "").lower() in ("1", "true")
def app() -> None:
    if _should_delegate_to_typer(sys.argv[1:]):
        load_typer_commands()
        typer_app()
    else:
        cyclopts_app()
```

Phase 0 mirrors Typer root callback in `src/prefect/cli/_cyclopts/__init__.py` (profile via `prefect.context.use_profile(...)`, `PREFECT_CLI_PROMPT`, console/logging, Windows event-loop policy) so `prefect --profile <x>` and `--prompt/--no-prompt` match (plans/2026-02-05-cli-cyclopts-migration.md:70-86). Phase 1 registers groups explicitly, delegates unmigrated commands via `def _delegate(command: str, tokens: tuple[str, ...])`, centralizes Typer loading in `src/prefect/cli/_typer_loader.py`, keeps help/version/completion on Typer until parity (plans/2026-02-05-cli-cyclopts-migration.md:88-104).

Phase 2 waves (plans/2026-02-05-cli-cyclopts-migration.md:122-186): Wave 1 `config`, `profile`, `version`; Wave 2 `server`, `worker`, `shell`; Wave 3 `deploy`, `flow-run`, `flow`, `deployment`; Wave 4 `work-pool`, `work-queue`, `variable`, `block`, `concurrency-limit`/`global-concurrency-limit`; Wave 5 `cloud`, `artifact`, `automation`, `event`, `task`/`task-run`, `api`, `dashboard`, `dev`, `transfer`, `sdk`. Each group adds parity tests in `tests/cli/test_cyclopts_parity.py` and benchmarks in `benches/cli-bench.toml` (plans/2026-02-05-cli-cyclopts-migration.md:116-130).

Phase 3 flips default to Cyclopts (`PREFECT_CLI_FAST` → removed, `PREFECT_CLI_TYPER` opt-in), promotes `src/prefect/cli/_cyclopts/` (29 files, ~11,850 lines) over Typer originals (~20 files, ~9,200 lines + `root.py`/`_typer_loader.py`/`cloud/`), inverts `src/prefect/testing/cli.py` runner selection (plans/2026-02-05-cli-cyclopts-migration.md:188-233).

## Runner Refactor
Goal is to split 1757-line `Runner` (`src/prefect/runner/runner.py`) into mode classes backed by shared services, with `Runner` as thin facade and no public API change (plans/completed/2026-02-18-runner-refactor.md:1-13).

Three tangled operations today: polling `start()` (`_get_and_submit_flow_runs` + poll loop + webserver), single-run `execute_flow_run()` (subprocess or `python -m prefect.engine`), bundle `execute_bundle()` (`multiprocessing.SpawnProcess`), sharing `_flow_run_process_map`, `_limiter`, `_cancelling_observer`, state proposals, hooks, events (plans/completed/2026-02-18-runner-refactor.md:17-24). Test gate is `tests/runner/test_runner.py` (4185 lines, 154 tests) passing unmodified (plans/completed/2026-02-18-runner-refactor.md:32-32).

Mapping (plans/completed/2026-02-18-runner-refactor.md:46-51):

| Runner Operation | Public Method | Mode Class | Notes |
|---|---|---|---|
| Polling mode | `start()` | `_ScheduledRunPoller` | Owns poll loop, run discovery, scheduling |
| Single-run mode | `execute_flow_run()` | `_FlowRunExecutor` | Owns full flow run lifecycle |
| Bundle mode | `execute_bundle()` | `_FlowRunExecutor` | Same lifecycle, different process starter |

Shared lifecycle with injected `ProcessStarter` (plans/completed/2026-02-18-runner-refactor.md:54-84):

```python
starter = _DirectSubprocessStarter(flow) if flow else _EngineSubprocessStarter()
await self._executor.submit(flow_run, starter, entrypoint=entrypoint, ...)
starter = _BundleSubprocessStarter(bundle=bundle, cwd=cwd, env=env)
await self._executor.submit(flow_run, starter)
```

Shared services composed by modes: `_ProcessManager` (map, PID, SIGTERM/SIGKILL grace), `_LimitManager` (`anyio.CapacityLimiter`), `_StateProposer`, `_HookRunner`, `_EventEmitter`, `_CancellationManager`, `_DeploymentRegistry` (plans/completed/2026-02-18-runner-refactor.md:87-97). `_ScheduledRunPoller` delegates to `_FlowRunExecutor` and touches only `_LimitManager.has_slots_available()` + API client (plans/completed/2026-02-18-runner-refactor.md:148-148).

Init order constraint with LIFO teardown `cancellation_manager → runs_task_group → event_emitter → limit_manager → process_manager → client` (plans/completed/2026-02-18-runner-refactor.md:152-164):

```
1. client  2. process_manager  3. limit_manager  4. event_emitter  5. runs_task_group  6. cancellation_manager
```

Phase 1 leaf services verbatim (plans/completed/2026-02-18-runner-refactor.md:169-213):

```python
class _ProcessManager:
    def __init__(self, *, on_process_added: Callable[[UUID], None] | None = None, on_process_removed: Callable[[UUID], None] | None = None) -> None: ...
    async def add(self, flow_run_id: UUID, entry: ProcessMapEntry) -> None: ...
    async def kill(self, pid: int, grace_seconds: int = 30) -> None: ...

class _LimitManager:
    def __init__(self, *, limit: int | None) -> None: ...
    def acquire_nowait(self, flow_run_id: UUID) -> bool: ...
    def has_slots_available(self) -> bool: ...
```

## Docker BuildKit Support
Opt-in BuildKit via `python-on-whales` as alternative backend; `docker-py` stays default (plans/completed/2026-03-25-buildkit-support.md:1-14).

Two current docker-py paths gain a parallel buildx path via new `src/prefect/docker/buildx.py` dispatched on `build_backend` (plans/completed/2026-03-25-buildkit-support.md:25-36):

| Path | Entry point | Builds via |
|------|-------------|------------|
| **SDK** | `flow.deploy()` → `DockerImage.build()` | `dockerutils.build_image()` → `client.api.build()` |
| **YAML steps** | `prefect deploy` → `build_docker_image()` | `client.api.build()` directly |

```
DockerImage(name="myimage", build_backend="buildx", platforms=["linux/amd64"])
  ├── build_backend="docker-py" (default) ──→ dockerutils.build_image() ──→ docker-py
  └── build_backend="buildx" ──→ buildx.build_image() ──→ python-on-whales ──→ docker CLI
```

Optional dep `buildx = ["python-on-whales>=0.81"]` in `pyproject.toml` and `prefect-docker` extras, with module-level import guard raising install instructions (plans/completed/2026-03-25-buildkit-support.md:38-43).

File changes (plans/completed/2026-03-25-buildkit-support.md:45-83):

- New `src/prefect/docker/buildx.py`: `buildx_build_image(context, dockerfile, tag, pull, platform, stream_progress_to, push, **kwargs) -> str` (wraps `python_on_whales.docker.buildx.build()`, `--iidfile` for ID, `--push` for multi-platform manifest list, `IMAGE_LABELS` via `labels`, buildx kwargs `secrets`/`ssh`/`cache_from`/`cache_to`/`platforms`) and `buildx_push_image(name, tag, stream_progress_to)`.
- `src/prefect/docker/docker_image.py`: `DockerImage.__init__(..., build_backend: str = "docker-py")`, `build()`/`push()` dispatch, `build(push=True)` single-step build-and-push (subsequent `push()` no-op); `build_kwargs` go to `client.api.build()` vs `buildx.build()` per backend.
- `src/integrations/prefect-docker/prefect_docker/deployments/steps.py`: `build_docker_image(..., build_backend: str = "docker-py")` and `push_docker_image(..., build_backend)` dispatch.
- Tests: new `tests/docker/test_buildx.py` (mocked daemon, labels, import guard, kwargs), `tests/docker/test_docker_image.py` (dispatch, invalid `build_backend → ValueError`), `test_steps.py` (parameterized buildx), `tests/docker/test_image_builds.py` service tests.

Rollout is Phase 1 opt-in, Phase 2 consider auto-default when installed, Phase 3 deprecate docker-py if legacy builder removed; no `PREFECT_DOCKER_BUILD_BACKEND` setting yet (plans/completed/2026-03-25-buildkit-support.md:131-141).

**Truncation note:** The source chunk truncates four files, so claims above use only the visible prefix: `plans/2025-01-31-per-node-dbt-orchestration.md` (1300 lines, visible ~306 lines), `plans/2026-01-06-custom-deployment-sdks.md` (994 lines, visible ~274 lines), `plans/2026-02-05-cli-cyclopts-migration.md` (367 lines, visible ~272 lines), and `plans/completed/2026-02-18-runner-refactor.md` (726 lines, visible ~183 lines); `plans/2026-01-12-deployment-crud-events.md` (288 lines) and `plans/completed/2026-03-25-buildkit-support.md` (145 lines) appear complete.

**Covers:** plans/2025-01-31-per-node-dbt-orchestration.md, plans/2026-01-06-custom-deployment-sdks.md, plans/2026-01-12-deployment-crud-events.md, plans/2026-02-05-cli-cyclopts-migration.md, plans/completed/2026-02-18-runner-refactor.md, plans/completed/2026-03-25-buildkit-support.md
