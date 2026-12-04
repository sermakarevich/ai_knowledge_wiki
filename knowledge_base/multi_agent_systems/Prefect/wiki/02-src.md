[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# src — Core runtime
**In one sentence:** `src/` holds the entire Prefect runtime — the `src/prefect` flow/task/state/engine/client/server implementation plus the `src/integrations` family of external-service packages.
## Key points
- `src/` contains 1413 source files split across exactly two top-level trees, `src/prefect` and `src/integrations` (`15-src.md:5`, `src/prefect/__init__.py:87276`, `src/integrations/AGENTS.md:6`).
- The user-facing API (`flow`, `Flow`, `task`, `Task`, `State`, `serve`, `pause_flow_run`, `get_client`, `Transaction`, …) is assembled in `src/prefect/main.py` and re-exported through `src/prefect/__init__.py` (`src/prefect/main.py:144202`, `src/prefect/__init__.py:87290`).
- Workflows are defined by the generic `Flow[P, R]` class and the `@flow` decorator in `src/prefect/flows.py`, with `FlowStateHook.__call__(flow, flow_run, state)` as the state-hook protocol (`src/prefect/flows.py:138588`, `src/prefect/flows.py:138711` per chunk lines `138711-138720`).
- Units of work are defined by the `@task` decorator / `Task` class in `src/prefect/tasks.py`, with `TaskRunNameCallbackWithParameters.__call__(parameters)` and `StateHookCallable(Task, TaskRun, State)` as the hook types (`src/prefect/tasks.py:208876`, `src/prefect/tasks.py:208983`).
- State/result plumbing lives in `src/prefect/states.py`: `to_state_create(state)`, `get_state_result(state, raise_on_failure=True, retry_result_failure=True)`, and the `RESULT_READ_MAXIMUM_ATTEMPTS = 10` / `RESULT_READ_RETRY_DELAY = 0.25` retry constants (`src/prefect/states.py:207228`, `src/prefect/states.py:207260`, `src/prefect/states.py:207278`).
- Execution is driven by three engine layers — `src/prefect/flow_engine.py` (2411 lines), `src/prefect/task_engine.py` (1930 lines), and the legacy/generator shim `src/prefect/engine.py` with `_drive_run_flow_result(flow, run_result)` (`src/prefect/flow_engine.py:137844`, `src/prefect/task_engine.py:207558`, `src/prefect/engine.py:134005`).
- The self-hosted backend lives under `src/prefect/server/`, lazily re-exporting `models, orchestration, schemas, services`, with ~30 REST routers (`flows`, `flow_runs`, `task_runs`, `deployments`, `events`, `workers`, `concurrency_limits`, …) registered in `src/prefect/server/api/__init__.py` (`src/prefect/server/__init__.py:151138`, `src/prefect/server/api/__init__.py:151163`).
- Each integration is a separate pre-1.0 PyPI package released by a `prefect-<name>-<semver>` tag, laid out as `prefect_<name>/ + tests/ + pyproject.toml + justfile + README.md`, with GA infrastructure decorators in `decorators.py` and bundle steps in `bundles/` (`src/integrations/AGENTS.md:15`, `src/integrations/AGENTS.md:25`, `src/integrations/AGENTS.md:61`).
---
## Public entry points
`src/prefect/__init__.py:87276` sets version/path constants and boots plugins on import; `src/prefect/main.py:144199` assembles the public API.

Verbatim (chunk lines `144202-144210`):
```python
from prefect.states import State
from prefect.logging import get_run_logger
from prefect.flows import FlowDecorator, flow, Flow, serve, aserve
from prefect.transactions import Transaction
from prefect.tasks import task, Task
from prefect.context import tags
```
Verbatim `__all__` (chunk lines `144267-144288`): `allow_failure`, `apause_flow_run`, `aresume_flow_run`, `aserve`, `asuspend_flow_run`, `flow`, `Flow`, `get_client`, `get_cloud_client`, `get_run_logger`, `pause_flow_run`, `resume_flow_run`, `serve`, `State`, `suspend_flow_run`, `tags`, `task`, `Task`, `Transaction`, `unmapped`.

Verbatim plugin bootstrap (chunk lines `87356-87369`):
```python
def _initialize_plugins() -> None:
    ...
    from prefect.settings import get_current_settings
    if not get_current_settings().plugins.enabled:
        return
```
Path constants pinned at import (`src/prefect/__init__.py:87334`): `__module_path__`, `__development_base_path__`, `__ui_static_path__` (`server/ui`), `__ui_v2_static_path__` (`server/ui-v2`).

## Flows (`src/prefect/flows.py`)
3699-line module (`src/prefect/flows.py:138588`); docstring: "Module containing the base workflow class and decorator - for most use cases, using the `@flow` decorator is preferred" (chunk line `138592`).

Verbatim state-hook protocol (chunk lines `138711-138720`):
```python
class FlowStateHook(Protocol, Generic[P, R]):
    __name__: str
    def __call__(
        self, flow: Flow[P, R], flow_run: FlowRun, state: State
    ) -> Awaitable[None] | None: ...
```
Class under study: `class Flow(Generic[P, R]):` — "A Prefect workflow definition" (chunk lines `138735-138737`).

## Tasks (`src/prefect/tasks.py`)
2276-line module (`src/prefect/tasks.py:208876`); docstring mirrors flows: "using the `@task` decorator is preferred" (chunk line `208880`).

Verbatim (chunk lines `208983-208995`):
```python
class TaskRunNameCallbackWithParameters(Protocol):
    def __call__(self, parameters: dict[str, Any]) -> str: ...

StateHookCallable: TypeAlias = Callable[
    ["Task[..., Any]", TaskRun, State], Union[Awaitable[None], None]
]
```
Other exact names in this section: `NUM_CHARS_DYNAMIC_KEY = 8` (chunk line `208973`), `FutureOrResult`, `OneOrManyFutureOrResult`, `RetryConditionCallable` (chunk lines `208977-208995`).

## States and results (`src/prefect/states.py`)
955-line module (`src/prefect/states.py:207180`). Exact signatures (chunk lines `207228-207264`):
```python
def to_state_create(state: State) -> "StateCreate": ...
async def get_state_result(
    state: "State[R]",
    raise_on_failure: bool = True,
    retry_result_failure: bool = True,
) -> "R": ...
```
Retry policy constants (chunk lines `207278-207279`):
```python
RESULT_READ_MAXIMUM_ATTEMPTS = 10
RESULT_READ_RETRY_DELAY = 0.25
```
`to_state_create` drops non-result `data` and, for persisted `ResultRecord`s, ships only `state.data.metadata` (chunk lines `207228-207257`).

## Execution engines
| Module | Size (per chunk header) | Job |
|---|---|---|
| `src/prefect/flow_engine.py` | 2411 lines (`137844`) | Flow-run orchestration; imports `Task`, `__version__`, suspension helpers, `PrefectClient`, concurrency leases (`137892-137918`) |
| `src/prefect/task_engine.py` | 1930 lines (`207558`) | Task-run orchestration; imports `uuid7`, `CachePolicy`, `PrefectClient`/`SyncPrefectClient`, `ConcurrencyLeaseHolder`, `RunInput` (`207597-207617`) |
| `src/prefect/engine.py` | 191 lines (`133967`) | Compat shim incl. generator-flow driver |
| `src/prefect/context.py` | 1130 lines (`130672`) | `FlowRunContext` / `TaskRunContext` (rebuilt with `Task`/`Flow` namespaces in `main.py:144241`) |
| `src/prefect/futures.py` | 895 lines (`138876`) | `PrefectFlowRunFuture`, `PrefectFuture` |

Verbatim shim (chunk lines `134005-134024`):
```python
def _drive_run_flow_result(flow: Any, run_result: object) -> None:
    """Execute deferred work for generator flows returned by `run_flow()`."""
```

## Server (`src/prefect/server/`)
396 chunk sections — the largest subtree in this chunk (`src/prefect/server/__init__.py:151136` onward). Lazy-export pattern (chunk lines `151150-151160`):
```python
def __getattr__(name: str) -> object:
    module_name = f"{__name__}.{name}"
```
`__all__ = ["models", "orchestration", "schemas", "services"]` (chunk line `151147`). REST surface (`src/prefect/server/api/__init__.py:151163`, chunk lines `151206-151238`) includes `admin`, `artifacts`, `automations`, `block_*`, `deployments`, `events`, `flow_runs`, `flow_run_states`, `flows`, `logs`, `task_runs`, `task_workers`, `variables`, `work_queues`, `workers`, and others. Model submodules observed include `server/models/flows.py`, `flow_runs.py`, `task_runs.py`, `deployments.py`, `events.py`, `concurrency_limits*.py`, `artifacts.py`, `logs.py` (chunk lines `185856-190286`).

## Integrations (`src/integrations/`)
Conventions from `src/integrations/AGENTS.md:8` (chunk lines `9-72`): separate PyPI package per integration; `prefect-<name>-<semver>` release tags; blocks for credentials, never hardcoded secrets; `decorators.py` + `bundles/` for no-deployment infrastructure runs; `settings.py` with `build_settings_config(("integrations", "<name>", ...))`; tests via `uv run pytest`, release notes via `just prepare-integration-release <pkg>`.

AWS example (`src/integrations/prefect-aws/`): package exports `AwsCredentials, AwsClientParameters, LambdaFunction, MinIOCredentials, S3Bucket, AwsSecret, ECSWorker` (chunk lines `1822-1844`); `AwsCredentials(CredentialsBlock)` caches boto3 clients for `S3/ECS/BATCH/SECRETS_MANAGER` via `_get_client_cached(ctx, client_type)` with `@lru_cache(maxsize=8, typed=True)` (chunk lines `3542-3579`); `prefect_aws/decorators.py` exposes only `ecs(work_pool, include_files=None, launcher=None)` binding flows via `bind_flow_to_infrastructure` (chunk lines `3925-3931`); settings classes `EcsObserverSqsSettings(queue_name="prefect-ecs-tasks-events")`, `EcsObserverSettings(enabled=True, forward_crashed_run_logs=True, forward_crashed_run_logs_max_events=500)`, `EcsWorkerSettings(create_task_run_max_attempts=3)` map to `PREFECT_INTEGRATIONS_AWS_ECS_*` env vars (chunk lines `6073-6128`); ECS deploy CLI is `prefect-aws ecs-worker` with `deploy-service`, `deploy-events`, `list` commands and `--dry-run` / `--wait/--no-wait` flags, defaulting to `docker_image="prefecthq/prefect-aws:latest"`, `desired_count=1`, `min_capacity=1`, `max_capacity=10`, `task_cpu=1024`, `task_memory=2048`, `log_retention_days=30` (chunk lines `1883-1973`); CDK infra in `infra/worker/service_stack.py` + `events_stack.py` generates `prefect_aws/templates/ecs/{service,events-only}.json` via `just generate-cfn` (chunk lines `93-109`, `869-876`).

Truncation note: the chunk flags most files over ~100 lines as `(truncated, N more characters)` — only headers and leading excerpts were readable. Cut files relied on above include `service_stack.py` (truncated past chunk line `1794`), `workers/ecs_worker.py` (past `7545`), `s3.py` (past `7545` region), `flows.py` (past `138738`), `flow_engine.py` (past `137924`), `task_engine.py` (past `207618`), `states.py` (past `207330`), `tasks.py` (past `208996`), `templates/ecs/service.json`, `tests/observers/test_ecs_observer.py`, and the databricks `models/jobs.py` / `schemas/jobs-2.1-aws.yaml` blobs. Claims above use only the readable prefixes; nothing beyond the truncation points is asserted.

**Covers:** `src/prefect/__init__.py`, `src/prefect/main.py`, `src/prefect/flows.py`, `src/prefect/tasks.py`, `src/prefect/states.py`, `src/prefect/flow_engine.py`, `src/prefect/task_engine.py`, `src/prefect/engine.py`, `src/prefect/context.py`, `src/prefect/futures.py`, `src/prefect/server/`, `src/integrations/AGENTS.md`, `src/integrations/prefect-aws/`
