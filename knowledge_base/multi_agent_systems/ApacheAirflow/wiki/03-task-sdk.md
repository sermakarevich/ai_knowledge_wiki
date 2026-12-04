[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Task SDK
**In one sentence:** The Task SDK (`task-sdk/`) is the Python authoring and execution runtime for Airflow 3.x — the `airflow.sdk` public namespace for defining DAGs/tasks plus the isolated Supervisor/Task-Runner subprocess machinery and Execution-API client that run tasks — with `task-sdk-integration-tests/` providing its Docker-based live-server test harness.
## Key points
- The SDK ships as `apache-airflow-task-sdk` (`pip install apache-airflow-task-sdk`), exposing DAG-authoring interfaces and task-execution logic while decoupling DAG code from scheduler/API-server internals (`task-sdk/README.md:30`, `task-sdk/README.md:36`, `task-sdk/docs/index.rst:41`).
- The stable authoring namespace is `airflow.sdk` (`DAG`, `dag`, `task`, operators, assets, timetables); legacy paths like `airflow.models.dag.DAG` and `airflow.decorators.task` are deprecated and slated for removal (`task-sdk/docs/index.rst:66`, `task-sdk/docs/index.rst:126`).
- At runtime each task runs in an isolated Task-Runner subprocess managed by a Supervisor parent process; the two talk over a length-prefixed msgpack protocol on stdin plus a line-based JSON logs socket, and only the Supervisor holds the identity JWT while proxying Execution-API calls (`task-sdk/src/airflow/sdk/execution_time/task_runner.py:18`, `task-sdk/src/airflow/sdk/execution_time/supervisor.py:18`, `task-sdk/src/airflow/sdk/execution_time/comms.py:22`, `task-sdk/src/airflow/sdk/execution_time/comms.py:34`).
- The `Client` in `task-sdk/src/airflow/sdk/api/client.py` wraps the generated `TIRunContext`/state-payload datamodels with tenacity-retried HTTP calls, and the generated models themselves are code-generated from the live Execution-API OpenAPI schema (`task-sdk/src/airflow/sdk/api/client.py:30`, `task-sdk/dev/generate_task_sdk_models.py:75`).
- Non-Python execution is bridged by coordinators (executable `AFBNDL01` binaries, Java JARs, Node `.min.mjs` bundles) and pluggable DAG importers (Python, ZIP), all versioned against a dated supervisor wire-schema (`task-sdk/src/airflow/sdk/coordinators/executable/coordinator.py:52`, `task-sdk/docs/ts-bundle-spec.rst:29`, `task-sdk/src/airflow/sdk/importers/__init__.py:17`).
- `task-sdk-integration-tests/` validates the SDK against a live stack (`LocalExecutor`, Postgres, API server) over Docker Compose, gating on minimum Docker/Compose versions and exercising XCom, Variable, Connection, Asset, and DagRun operations (`task-sdk-integration-tests/docker-compose.yaml:26`, `task-sdk-integration-tests/tests/task_sdk_tests/constants.py:26`, `task-sdk-integration-tests/tests/task_sdk_tests/test_xcom_operations.py:20`).
---
## Public API surface (`airflow.sdk`)
`task-sdk/src/airflow/sdk/__init__.py` (version `__version__ = "1.4.0"`, `task-sdk/src/airflow/sdk/__init__.py:124`) re-exports the whole public surface with lazy imports (`__lazy_imports`, `task-sdk/src/airflow/sdk/__init__.py:236`):

```python
__version__ = "1.4.0"
# ...
conf: AirflowSDKConfigParser
__lazy_imports: dict[str, str] = {
    "DAG": ".definitions.dag",
    "BaseOperator": ".bases.operator",
    "Connection": ".definitions.connection",
    "Context": ".definitions.context",
    "XComArg": ".definitions.xcom_arg",
    "NEVER_EXPIRE": ".execution_time.context",
    "get_current_context": ".definitions.context",
    # ...
}
```

- `task-sdk/docs/api.rst` states the page "documents the full public API exposed in Airflow 3.0+ via the Task SDK python module" and warns anything not listed is not public API (`task-sdk/docs/api.rst:21`).
- The `conf` object exposes Airflow configuration values to task code, and the `macros` module exposes `ds_add`, `ds_format`, `ds_format_locale`, `datetime_diff_for_humans` plus `json`, `time`, `uuid`, `dateutil`, `random` (`task-sdk/docs/api.rst:36`, `task-sdk/docs/api.rst:43`).
- Task decorators support `@task.run_if(condition, skip_message=None)` (run only if condition holds, else skip) and `@task.skip_if(condition, skip_message=None)` (skip if condition holds), with provider-specific spellings under `@task.<provider>` such as `@task.python` (`task-sdk/docs/api.rst:63`).
- Key import migration, verbatim (`task-sdk/docs/index.rst:126`):

```python
# Airflow 2.x
from airflow.models import DAG
from airflow.decorators import task
# Airflow 3.x
from airflow.sdk import DAG, task
```

## DAG authoring definitions (`definitions/`, `bases/`)
- `task-sdk/src/airflow/sdk/definitions/dag.py` defines `DAG`/`dag`, `ScheduleArg`, `TAG_MAX_LEN = 100` (`task-sdk/src/airflow/sdk/definitions/dag.py:88`) and terminal-state set (`task-sdk/src/airflow/sdk/definitions/dag.py:95`):

```python
TAG_MAX_LEN = 100
FINISHED_STATES = frozenset(
    [
        TaskInstanceState.SUCCESS,
        TaskInstanceState.FAILED,
        TaskInstanceState.SKIPPED,
        TaskInstanceState.UPSTREAM_FAILED,
        TaskInstanceState.REMOVED,
    ]
)
DagStateChangeCallback = Callable[[Context], None]
ScheduleInterval = None | str | timedelta | relativedelta
ScheduleArg = Union[ScheduleInterval, BaseTimetable, "CoreTimetable", BaseAsset, Collection[BaseAsset]]
```

- `task-sdk/src/airflow/sdk/bases/operator.py` carries `BaseOperator`/`BaseAsyncOperator` with DB-safe priority clamping (`task-sdk/src/airflow/sdk/bases/operator.py:74`):

```python
DB_SAFE_MINIMUM = -2147483648
DB_SAFE_MAXIMUM = 2147483647
def db_safe_priority(priority_weight: int) -> int:
    """Convert priority weight to a safe value for the database."""
    return max(DB_SAFE_MINIMUM, min(DB_SAFE_MAXIMUM, priority_weight))
```

- Companion base classes: `BaseSensorOperator`/`PokeReturnValue`, `BaseBranchOperator`/`BranchMixIn`, `SkipMixin`, `BaseHook`, `BaseNotifier`, `BaseOperatorLink`, `BaseXCom`, `ResumableJobMixin`, plus secrets-backend and timetable bases.
- `task-sdk/src/airflow/sdk/definitions/retry_policy.py` documents "a `retry_policy` parameter on any task or operator evaluates the actual exception at failure time and returns a `RetryDecision`" (`task-sdk/src/airflow/sdk/definitions/retry_policy.py:17`):

| Symbol | Meaning |
|---|---|
| `RetryAction.RETRY` | retry, still bounded by the task's `retries` count |
| `RetryAction.FAIL` | fail immediately, skip remaining retries |
| `RetryAction.DEFAULT` | fall back to default handling |
| `RetryPolicy` / `ExceptionRetryPolicy` / `ChainRetryPolicy` / `RetryRule` / `RetryDecision` | pluggable per-exception policy types |

- Dynamic task mapping: only keyword arguments go to `expand()`; mapped inputs arrive as lazy proxies (wrap in `list()` to materialize); combine static args via `partial()`, e.g. `add.partial(y=10).expand(x=[1, 2, 3])` (`task-sdk/docs/dynamic-task-mapping.rst:77`, `task-sdk/docs/dynamic-task-mapping.rst:82`).
- Supporting definition modules: `asset/` (+ `access_control.py`, `decorators.py` with `@asset`, `metadata.py`), `param.py` (`Param`, `ParamsDict`, `DagParam`), `timetables/` (cron/delta/interval/trigger/assets/events/simple), `partition_mappers/` (`IdentityMapper`, `ChainMapper`, `ProductMapper`, `FixedKeyMapper`, `AllowedKeyMapper`, temporal `StartOf*`/`FanOutMapper`, `*Window` rollups, `WaitForAll`/`MinimumCount`), `xcom_arg.py`, `mappedoperator.py`, `taskgroup.py`, `edges.py` (`EdgeModifier`, `Label`), `deadline.py`, `callback.py` (`AsyncCallback`, `SyncCallback`), `connection.py`, `variable.py`, `context.py`, `template.py` (`literal`), and `_internal/` helpers (cycle detection, `SetupTeardownContext`, templater, `NOTSET`/`ArgNotSet`).

## Execution runtime (`execution_time/`)
Lifecycle per `task-sdk/docs/concepts.rst` (`task-sdk/docs/concepts.rst:37`): Scheduled (scheduler enqueues, executor assigns workload token) → Queued (workers poll) → Subprocess Launch (Supervisor spawns Task Runner) → Run API call (`POST /run`, returns `TIRunContext` with `dag_run`, `max_tries`, `should_retry`, `task_reschedule_count`, `variables`, `connections`, `upstream_map_indexes`, `next_method`, `next_kwargs`, `xcom_keys_to_clear`) → Runtime Dependency Fetching (task writes request to STDOUT, Supervisor proxies to API, writes response to STDIN) → Heartbeats & Token Renewal (`POST /heartbeat`, refreshed token in `Refreshed-API-Token` header) → XCom Operations → State Patch (`PATCH /state`).
- `supervisor.py`: `"""Supervise and run Tasks in a subprocess."""` (`task-sdk/src/airflow/sdk/execution_time/supervisor.py:18`); spawns isolated Task-Runner subprocesses, owns STDIN/STDOUT/log pipes, proxies Execution-API calls, monitors liveness via heartbeats, and mints/refreshes JWTs (`task-sdk/docs/concepts.rst:62`).
- `task_runner.py`: `"""The entrypoint for the actual task execution process."""` (`task-sdk/src/airflow/sdk/execution_time/task_runner.py:18`); receives startup messages via STDIN, runs user code isolated, emits logs/events via the Supervisor, and performs final state transitions through it (`task-sdk/docs/concepts.rst:66`).
- `comms.py` protocol contract, verbatim excerpts (`task-sdk/src/airflow/sdk/execution_time/comms.py:22`):

```text
* All communication is done over the subprocesses stdin in the form of a binary length-prefixed msgpack frame
  (4 byte, big-endian length, followed by the msgpack-encoded _RequestFrame.)
* Log Messages from the subprocess are sent over the dedicated logs socket (which is line-based JSON)
* No messages are sent to task process except in response to a request.
* Every request returns a response, even if the frame is otherwise empty.
```

Rationale (`task-sdk/src/airflow/sdk/execution_time/comms.py:34`): (1) halve/reduce concurrent HTTP connections on the API server since the Supervisor already heartbeats; (2) user task code never directly sees the short-lived per-try identity JWT.
- `api/client.py` imports `httpx`, `msgspec`, `structlog`, OpenTelemetry trace propagation, `pydantic.BaseModel`/`JsonValue`, and tenacity (`retry`, `retry_if_exception`, `stop_after_attempt`, `wait_random_exponential`) (`task-sdk/src/airflow/sdk/api/client.py:30`); consumes generated models including `API_VERSION`, `TIRunContext`, `TIEnterRunningPayload`, `TIHeartbeatInfo`, `TISuccessStatePayload`, `TITerminalStatePayload`, `TIDeferredStatePayload`, `TIRetryStatePayload`, `XComResponse`, `VariableResponse`, `ConnectionResponse` (`task-sdk/src/airflow/sdk/api/client.py:47`); reads `conf` (`task-sdk/src/airflow/sdk/api/client.py:94`).
- `api/datamodels/_generated.py` is generated code (pydantic v2 models + `API_VERSION` const); regeneration flow in `dev/generate_task_sdk_models.py` builds `InProcessExecutionAPI()`, GETs `/openapi.json?version=<latest>`, runs `validate_spec(json.loads(openapi_schema))`, then `generate_models(openapi_schema, **args)` with the `[tool.datamodel-codegen]` config (`task-sdk/dev/generate_task_sdk_models.py:75`, `task-sdk/dev/generate_task_sdk_models.py:85`, `task-sdk/dev/generate_task_sdk_models.py:92`).
- `dev/datamodel_code_formatter.py` post-processes generated models: prepends the license header, swaps the local `JsonValue[RootValue]` class for the pydantic import, injects `API_VERSION: Final[str] = "<api_version>"`, rewrites `tasks` annotations to `list[str | tuple[str, int]]`, then runs `ruff check --fix-only --unsafe-fixes` (`task-sdk/dev/datamodel_code_formatter.py:40`, `task-sdk/dev/datamodel_code_formatter.py:56`).
- Remaining runtime modules: `context.py` (execution `Context`, accessors, `NEVER_EXPIRE`), `request_handlers.py`, `schema/` (versioned supervisor wire schema + `migrator.py`, owned per `schema/AGENTS.md`), `callback_supervisor.py`/`callback_runner.py`, `connection_test_supervisor.py`, `coordinator.py` + `get_coordinator_manager`, `bundles.py`/`initialize_ti_bundle`, `task_mapping.py`, `macros.py`, `secrets/` (+ `_SERVER_DEFAULT_SECRETS_SEARCH_PATH`), `secrets_masker.py`, `sentry/`, `tracing.py`, `timeout.py`, `cache.py` (`SecretCache`), `hitl.py`, `lazy_sequence.py`, `xcom.py`, `email_backend.py`.
- `execute_workload.py`: `"""Module for executing an Airflow task using the workload json provided by a input file. Usage: python execute_workload.py <input_file>"""` (`task-sdk/src/airflow/sdk/execution_time/execute_workload.py:20`); calls `BaseExecutor.run_workload(workload, subprocess_logs_to_stdout=True)` (`task-sdk/src/airflow/sdk/execution_time/execute_workload.py:53`):

| Flag | Meaning |
|---|---|
| `--json-path` | path to JSON file holding the execution workload payload |
| `--json-string` | inline JSON string holding the execution workload payload |

Exactly one is required (mutually exclusive group, `required=True`).

## Coordinators, importers, and language-bundle specs
- `coordinators/_subprocess.py` hosts the shared subprocess-launch base; `coordinators/executable/coordinator.py` is the "Native executable coordinator that launches a binary subprocess for task execution" with footer constants (`task-sdk/src/airflow/sdk/coordinators/executable/coordinator.py:52`):

```python
FOOTER_MAGIC = b"AFBNDL01"
FOOTER_SIZE = 64
FOOTER_VERSION = 1
```

- Executable bundle shape (`task-sdk/docs/executable-bundle-spec.rst:30`): bundle-spec version `1.0`; the bundle is the executable itself with a fixed 64-byte footer appended; regions `[0, source_start)` binary, `[source_start, metadata_start)` embedded sources, `[metadata_start, filesize-64)` manifest, `[filesize-64, filesize)` trailer; trailer layout is `source_len u32 | metadata_len u32 | footer_ver u32 (=1) | binary_sha256[32] | reserved[12]=0 | magic "AFBNDL01"` (`task-sdk/docs/executable-bundle-spec.rst:130`); reader seeks to `EOF-64`, checks magic, verifies SHA-256 over `[0, source_start)`, mismatch is a hard skip-with-log.
- Manifest schema (`task-sdk/docs/airflow-metadata.schema.json:4`): title `Airflow Executable SDK Bundle Metadata`, required `["airflow_bundle_metadata_version", "sdk", "dags"]` (`task-sdk/docs/airflow-metadata.schema.json:7`), with `sdk{language, version, supervisor_schema_version}` and per-DAG `tasks` lists.
- TypeScript bundles (`task-sdk/docs/ts-bundle-spec.rst:29`): name must end `.min.mjs`; four regions (`airflowBundle` layout line, `airflowMetadata` JSON line, `airflowSource` block comment, minified code); offsets are 16-lowercase-hex-digit half-open byte ranges; entrypoint source capped at 1 MiB (`task-sdk/docs/ts-bundle-spec.rst:116`); `task_handlers` maps Dag ID → handled task IDs.
- Language-SDK spec (`task-sdk/docs/lang-sdk-spec.rst:26`): spec version `1.0`; two features — mixed-language `TaskHandler(dagId, taskId, fn)` binding vs. native `Dag` ownership — unified by `bundle.register(...)` + `bundle.serve()` as the subprocess entrypoint; per-SDK spellings table covers Go (`airflow.TaskHandler`, `dag.Task(fn, opts...)`, `bundle.Serve()`), Java (`@Builder.TaskHandler`, `bundle.serve(args)`), TypeScript (`new TaskHandler(...)`, `await bundle.serve()`).
- `importers/`: `"""DAG Importer - pluggable mechanism for importing DAGs from different file formats."""` (`task-sdk/src/airflow/sdk/importers/__init__.py:17`) with `AbstractDagImporter`, `DagImporterRegistry`, `find_file_dag_definitions`, `get_file_suffix`, and built-ins `PythonDagImporter` + `ZipImporter`; `coordinators/` adds per-runtime `_dag_importer.py` and `_bundle_reader.py`/`_jar_manifest.py` pieces.

## Ops guides: async vs deferred, resumable jobs
- `deferred-vs-async-operators.rst` (`versionadded 3.2.0`, `task-sdk/docs/deferred-vs-async-operators.rst:23`): deferred operators free the worker slot while waiting for few/external events; async `@task` (`async`/`await` with `HttpAsyncHook`/`SFTPHookAsync`, `aiohttp`) multiplexes many concurrent I/Os in one slot via `asyncio.gather` + `asyncio.Semaphore(5)` (`task-sdk/docs/deferred-vs-async-operators.rst:59`, `task-sdk/docs/deferred-vs-async-operators.rst:185`); avoid async for long waits and deferred for many short waits.
- `resumable-job-mixin.rst` (`versionadded 3.3.0`): `ResumableJobMixin` persists the external job id to `task_state_store` after `submit_job` and reconnects on retry; six methods to implement (`task-sdk/docs/resumable-job-mixin.rst:46`):

```python
def submit_job(self, context: Context) -> JsonValue: ...
def get_job_status(self, external_id: JsonValue, context: Context) -> str: ...
def is_job_active(self, status: str) -> bool: ...
def is_job_succeeded(self, status: str) -> bool: ...
def poll_until_complete(self, external_id: JsonValue, context: Context) -> None: ...
def get_job_result(self, external_id: JsonValue, context: Context) -> Any: ...
```

`durable=False` opts a task out (always resubmits); `external_id_key` defaults to `"remote_job_id"` and must not be renamed on deployed operators with in-flight instances (`task-sdk/docs/resumable-job-mixin.rst:161`, `task-sdk/docs/resumable-job-mixin.rst:182`).

## Cross-cutting: config, serde, IO, lineage, observability
- `configuration.py`: SDK parser extends the shared parser; `_default_config_file_path()` falls back from installed `config_templates/` to monorepo `airflow-core/.../config_templates/`; `retrieve_configuration_description()` reads Core's `config.yml`; `create_default_config_parser()` expands only SDK-safe variables (`task-sdk/src/airflow/sdk/configuration.py:41`, `task-sdk/src/airflow/sdk/configuration.py:66`, `task-sdk/src/airflow/sdk/configuration.py:81`).
- `serde/__init__.py`: `MAX_RECURSION_DEPTH = sys.getrecursionlimit() - 1` (`task-sdk/src/airflow/sdk/serde/__init__.py:54`); `SUPPORTS_OPERATOR_DESERIALIZATION_WALKER = True` signals worker-side operator-declared deserialization walks (`task-sdk/src/airflow/sdk/serde/__init__.py:63`); serializers cover bignum, builtin, datetime, deltalake, iceberg, kubernetes, lazy-xcom-sequence, numpy, pandas, pydantic, timezone, uuid.
- `io/path.py`: `ObjectStoragePath` (UPath-based) with `_TrackingFileWrapper` intercepting `read`/`write` for lineage (`task-sdk/src/airflow/sdk/io/path.py:41`); `lineage.py` holds the hook lineage collector interfaces.
- Observability/metrics backends: `datadog_logger.py`, `otel_logger.py`, `statsd_logger.py`, `stats_utils.py`, `stats.py`; `log.py` configures logging; `plugins_manager.py` and `providers_manager_runtime.py` handle runtime provider discovery.
- Small utilities: `crypto.py`, `exceptions.py` (`ErrorType`, `TaskAlreadyRunningError`, `TaskDeferred`, `TaskAwaitingInput`, …), `listener.py`, `module_loading.py`, `state.py`, `timezone.py`, `types.py` (`TaskInstance`), `yaml.py`.
- Hygiene: `.pre-commit-config.yaml` runs `check_core_imports_in_sdk.py` over `^src/airflow/.*\.py$` with a TODO exclusion list, syncs decorator/`__init__` args for `dag.py`/`task_group.py`, and runs mypy for task-sdk (`task-sdk/.pre-commit-config.yaml:29`, `task-sdk/.pre-commit-config.yaml:61`); `pyproject.toml` sets `name = "apache-airflow-task-sdk"`, `requires-python = ">=3.11,!=3.15"`, core pin `apache-airflow-core<3.5.0,>=3.4.0`, and codegen `output = 'src/airflow/sdk/api/datamodels/_generated.py'` (`task-sdk/pyproject.toml:19`, `task-sdk/pyproject.toml:27`, `task-sdk/pyproject.toml:269`).

## Integration tests (`task-sdk-integration-tests/`)
Packaging: `name = "apache-airflow-task-sdk-integration-tests"`, classifier `Private :: Do Not Upload`, `requires-python = ">=3.11,!=3.15"` (`task-sdk-integration-tests/pyproject.toml:30`, `task-sdk-integration-tests/pyproject.toml:33`).
- Compose stack (`task-sdk-integration-tests/docker-compose.yaml:26`): `AIRFLOW__CORE__EXECUTOR: LocalExecutor`, `SimpleAuthManager` with all-admins, Postgres backend, `AIRFLOW__CORE__EXECUTION_API_SERVER_URL: 'http://airflow-apiserver:8080/execution/'`, seeded `AIRFLOW_VAR_TEST_VARIABLE_KEY` and `AIRFLOW_CONN_TEST_CONNECTION`, `./dags` + `./logs` mounts, `postgres:13` dependency (`task-sdk-integration-tests/docker-compose.yaml:34`).
- Gate constants (`task-sdk-integration-tests/tests/task_sdk_tests/constants.py:26`):

| Constant | Value / source |
|---|---|
| `MIN_DOCKER_VERSION` | `"25.0.0"` |
| `MIN_DOCKER_COMPOSE_VERSION` | `"2.20.2"` |
| `DOCKER_IMAGE` | `$DOCKER_IMAGE` or `ghcr.io/apache/airflow/main/prod/python3.11:latest` |
| `TASK_SDK_HOST_PORT` | `$TASK_SDK_HOST_PORT` or `localhost:8080` |
| compose paths | `docker-compose.yaml` / `docker-compose-local.yaml`, `.env`, `dags/`, `logs/` |

- `conftest.py` verifies Docker is running and meets the minimum Client/Compose versions before standing up the stack (`task-sdk-integration-tests/tests/task_sdk_tests/conftest.py:61`); `jwt_plugin.py` supports auth in tests.
- Suites assert live Execution-API behavior, e.g. health (`sdk_client.get("health/ping")` → `200` with `{"ok": [...JWTValidator...], "failing": {}}`, `task-sdk-integration-tests/tests/task_sdk_tests/test_task_sdk_health.py:25`) and XCom (`sdk_client.xcoms.get(dag_id=..., run_id=..., task_id="return_tuple_task", key="return_value")` returns serialized `{"__classname__": "builtins.tuple", "__version__": 1, ...}`, `task-sdk-integration-tests/tests/task_sdk_tests/test_xcom_operations.py:48`; missing keys return `XComResponse(value=None)` or `ErrorResponse`). Suites cover `get`/`set`/`delete` for XCom, plus Variable, Connection, Asset, Asset-event, DagRun, and TaskInstance operations.

## Truncation note
The chunk truncates the bodies of most large source and test files; only headers, imports, docstrings, and the fully shown small files above were used. Cut files (contents not guessed) include: `task-sdk/docs/executable-bundle-spec.rst`, `task-sdk/src/airflow/sdk/__init__.py`, `task-sdk/src/airflow/sdk/api/client.py`, `task-sdk/src/airflow/sdk/api/datamodels/_generated.py`, `task-sdk/src/airflow/sdk/bases/decorator.py`, `task-sdk/src/airflow/sdk/bases/operator.py`, `task-sdk/src/airflow/sdk/bases/resumablejobmixin.py`, `task-sdk/src/airflow/sdk/bases/sensor.py`, `task-sdk/src/airflow/sdk/bases/xcom.py`, `task-sdk/src/airflow/sdk/configuration.py`, `task-sdk/src/airflow/sdk/coordinators/_subprocess.py`, `task-sdk/src/airflow/sdk/coordinators/executable/coordinator.py`, `task-sdk/src/airflow/sdk/coordinators/java/coordinator.py`, `task-sdk/src/airflow/sdk/coordinators/node/_bundle_reader.py`, `task-sdk/src/airflow/sdk/definitions/_internal/abstractoperator.py`, `task-sdk/src/airflow/sdk/definitions/_internal/setup_teardown.py`, `task-sdk/src/airflow/sdk/definitions/_internal/templater.py`, `task-sdk/src/airflow/sdk/definitions/asset/__init__.py`, `task-sdk/src/airflow/sdk/definitions/connection.py`, `task-sdk/src/airflow/sdk/definitions/dag.py`, `task-sdk/src/airflow/sdk/definitions/deadline.py`, `task-sdk/src/airflow/sdk/definitions/decorators/__init__.pyi`, `task-sdk/src/airflow/sdk/definitions/mappedoperator.py`, `task-sdk/src/airflow/sdk/definitions/param.py`, `task-sdk/src/airflow/sdk/definitions/retry_policy.py`, `task-sdk/src/airflow/sdk/definitions/taskgroup.py`, `task-sdk/src/airflow/sdk/definitions/xcom_arg.py`, `task-sdk/src/airflow/sdk/exceptions.py`, `task-sdk/src/airflow/sdk/execution_time/callback_supervisor.py`, `task-sdk/src/airflow/sdk/execution_time/comms.py`, `task-sdk/src/airflow/sdk/execution_time/context.py`, `task-sdk/src/airflow/sdk/execution_time/coordinator.py`, `task-sdk/src/airflow/sdk/execution_time/request_handlers.py`, `task-sdk/src/airflow/sdk/execution_time/schema/schema.json`, `task-sdk/src/airflow/sdk/execution_time/supervisor.py`, `task-sdk/src/airflow/sdk/execution_time/task_runner.py`, `task-sdk/src/airflow/sdk/importers/base.py`, `task-sdk/src/airflow/sdk/importers/python_importer.py`, `task-sdk/src/airflow/sdk/importers/zip_importer.py`, `task-sdk/src/airflow/sdk/io/path.py`, `task-sdk/src/airflow/sdk/lineage.py`, `task-sdk/src/airflow/sdk/providers_manager_runtime.py`, `task-sdk/src/airflow/sdk/serde/__init__.py`, `task-sdk/tests/` (conftest, api/test_client.py, bases/test_operator.py, bases/test_sensor.py, coordinators/*, definitions/*, execution_time/*, importers/*, io/test_path.py, serde/*, test_lineage.py), and `task-sdk-integration-tests/tests/task_sdk_tests/conftest.py` + `test_xcom_operations.py`.
**Covers:** `task-sdk/README.md`, `task-sdk/pyproject.toml`, `task-sdk/.pre-commit-config.yaml`, `task-sdk/dev/` (model codegen + formatter), `task-sdk/docs/` (index, api, concepts, examples, dynamic-task-mapping, deferred-vs-async-operators, resumable-job-mixin, lang-sdk-spec, lang-sdk, executable-bundle-spec, ts-bundle-spec, airflow-metadata.schema.json), `task-sdk/src/airflow/sdk/__init__.py[i]`, `task-sdk/src/airflow/sdk/api/`, `task-sdk/src/airflow/sdk/bases/`, `task-sdk/src/airflow/sdk/configuration.py`, `task-sdk/src/airflow/sdk/coordinators/`, `task-sdk/src/airflow/sdk/definitions/`, `task-sdk/src/airflow/sdk/exceptions.py`, `task-sdk/src/airflow/sdk/execution_time/`, `task-sdk/src/airflow/sdk/importers/`, `task-sdk/src/airflow/sdk/io/`, `task-sdk/src/airflow/sdk/lineage.py`, `task-sdk/src/airflow/sdk/listener.py`, `task-sdk/src/airflow/sdk/log.py`, `task-sdk/src/airflow/sdk/observability/`, `task-sdk/src/airflow/sdk/plugins_manager.py`, `task-sdk/src/airflow/sdk/providers_manager_runtime.py`, `task-sdk/src/airflow/sdk/serde/`, `task-sdk/src/airflow/sdk/` (`crypto`, `module_loading`, `state`, `timezone`, `types`, `yaml`), `task-sdk/tests/task_sdk/`, `task-sdk-integration-tests/` (compose files, dags, `tests/task_sdk_tests/` suites)
