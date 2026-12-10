# Technical Analysis: apache/airflow

**Repository:** https://github.com/apache/airflow
**Version analyzed:** 3.4.0 (airflow-core; `__version__ = "3.4.0"`, airflow-core/src/airflow/__init__.py:28)
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Problem space: batch orchestration of mostly static, slowly changing workflows where the DAG structure is similar run to run, so the unit of work and continuity across runs stays explicit (README.md:95). Ad-hoc scripts fail on retries, dependencies, backfills, and auditability; streaming engines solve a different problem (Airflow is not a streaming solution, though it processes real-time data by pulling off streams in batches, README.md:101).

How the repo addresses it: users author workflows (DAGs) as Python code (maintainable, versionable, testable, collaborative, README.md:55); the scheduler executes tasks on an array of workers following declared dependencies; CLI utilities perform DAG surgery; the UI visualizes production pipelines, monitors progress, and supports troubleshooting (README.md:57). Design opinions: tasks should be idempotent, should not pass large data task-to-task (metadata via XCom; high-volume work delegates to external services), and DAGs support dynamic generation, Jinja templating, and extension via built-in plus provider operators (README.md:99, README.md:107-109). ML/AI orchestration (training, retraining, evaluation, deployment; data prep, tool calls, model invocation, evaluation) is an established use via the AI/ML provider ecosystem, not a separate agent runtime (README.md:97).

Primary user: the data/platform engineer (and ML engineer) who owns scheduled batch pipelines and their production operation.

## 2. High-Level Architecture

```
  DAG authors (Python / Go / Java / TS stubs + bundles)
          │
          ▼
  Dag Processor ──► Serialized DAGs ──► Metastore (Postgres/MySQL)
          │                                    │
          ▼                                    ▼
  Scheduler (SchedulerJobRunner) ──► Executors (Local / Celery / Kubernetes)
          │                                    │
          ▼                                    ▼
  API Server (core API + Execution API) ◄── Supervisor ──► Task Runner subprocess
          │                                    │
          ▼                                    ▼
  UI / airflowctl (REST)                XCom / Variables / Connections / Logs
```

Data-flow narrative:

1. Author and parse: DAG files in `AIRFLOW_HOME/dags` (default `"{AIRFLOW_HOME}/dags"`, airflow-core/src/airflow/config_templates/config.yml:23-30) are parsed by the Dag Processor (`airflow-core/src/airflow/dag_processing/manager.py:18`, 1887 lines; `collection.py`, `processor.py`, `bundles/manager.py`) and serialized (`models/serialized_dag.py`, 1024 lines).
2. Schedule: `SchedulerJobRunner` (constructed as `SchedulerJobRunner(job=Job(), num_runs=args.num_runs, only_idle=args.only_idle)`, airflow-core/src/airflow/cli/commands/scheduler_command.py:43-47) reads serialized DAGs and enqueues work via `run_job(job=job_runner.job, execute_callable=job_runner._execute)` (airflow-core/src/airflow/cli/commands/scheduler_command.py:50).
3. Execute: `ExecutorLoader.executors` resolves exactly three built-ins — `LocalExecutor`, Celery, Kubernetes (airflow-core/src/airflow/executors/executor_loader.py:58-63) — with `name` / `module.path` / `alias:module` syntax and per-team configs (airflow-core/src/airflow/executors/executor_loader.py:76-95).
4. Run task in isolation: the Supervisor spawns a Task Runner subprocess; the two communicate over a length-prefixed msgpack frame on stdin plus line-based JSON logs, and only the Supervisor holds the identity JWT while proxying Execution-API calls (task-sdk/src/airflow/sdk/execution_time/task_runner.py:18, task-sdk/src/airflow/sdk/execution_time/supervisor.py:18, task-sdk/src/airflow/sdk/execution_time/comms.py:22, task-sdk/src/airflow/sdk/execution_time/comms.py:34). Runtime lifecycle is Scheduled → Queued → Subprocess Launch → `POST /run` (`TIRunContext`) → dependency fetch → heartbeats/token renewal (`POST /heartbeat`, `Refreshed-API-Token`) → XCom ops → `PATCH /state` (task-sdk/docs/concepts.rst:37).
5. Observe and operate: the FastAPI app mounts the core API and the task-execution API (`API_BASE_URL = conf.get("api", "base_url", fallback="")`, airflow-core/src/airflow/api_fastapi/app.py:48); the UI, `airflow` CLI, and remote `airflowctl` CLI (REST-only, no scheduler access, airflow-ctl/README.md:22) read/write the same metastore.

Persistent state lives in the metadata database (PostgreSQL 14-18 / MySQL 8.0, 8.4, Innovation / SQLite 3.15.0+ for dev/tests only; `MariaDB is not tested/recommended`, README.md:116-132), including `job`, `dagrun` (2634 lines), `taskinstance` (3035 lines), `xcom`, `variable`, `connection`, `pool`, `log`, `trigger`, `backfill`, `asset`, and serialized-DAG tables (airflow-core/src/airflow/models/; airflow-core/src/airflow/jobs/job.py:84-103). DAG sources live in bundle storage (local path, S3 via `S3DagBundle`, OCI/artifact buckets); task logs live in `logs/` or remote backends (S3/Elasticsearch/OpenSearch); generated/registry artifacts are disposable build output (`generated/.gitignore:1-5`).

## 3. The DAG as Code

Representation: the stable authoring namespace is `airflow.sdk` (`DAG`, `dag`, `task`, operators, assets, timetables); legacy `airflow.models.dag.DAG` / `airflow.decorators.task` paths are deprecated (task-sdk/docs/index.rst:66, task-sdk/docs/index.rst:126). Migration is verbatim (task-sdk/docs/index.rst:126):

```python
# Airflow 2.x
from airflow.models import DAG
from airflow.decorators import task
# Airflow 3.x
from airflow.sdk import DAG, task
```

Top-level re-exports are lazy via `__lazy_imports` (`DAG`, `BaseOperator`, `Connection`, `Context`, `XComArg`, …) with `__version__ = "1.4.0"` (task-sdk/src/airflow/sdk/__init__.py:124, task-sdk/src/airflow/sdk/__init__.py:236). Non-Python shape uses `@task.stub(queue="golang")` / `@task.stub(queue="java")` stubs routed by queue to coordinators (go-sdk/README.md:28; kubernetes-tests/lang_sdk/dags/lang_sdk_combined.py:348-411).

Named kinds/types with file:line:

- `DAG` / `dag`, `ScheduleArg`, `TAG_MAX_LEN = 100` (task-sdk/src/airflow/sdk/definitions/dag.py:88); terminal set `FINISHED_STATES` over `SUCCESS/FAILED/SKIPPED/UPSTREAM_FAILED/REMOVED` (task-sdk/src/airflow/sdk/definitions/dag.py:95).
- `BaseOperator` / `BaseAsyncOperator` with `db_safe_priority` clamping to `[-2147483648, 2147483647]` (task-sdk/src/airflow/sdk/bases/operator.py:74); `BaseSensorOperator`/`PokeReturnValue`, `BaseBranchOperator`/`BranchMixIn`, `SkipMixin`, `BaseHook`, `BaseNotifier`, `BaseOperatorLink`, `BaseXCom`, `ResumableJobMixin`.
- `RetryPolicy` / `ExceptionRetryPolicy` / `ChainRetryPolicy` / `RetryRule` / `RetryDecision` with `RetryAction.RETRY/FAIL/DEFAULT` (task-sdk/src/airflow/sdk/definitions/retry_policy.py:17).
- `Param` / `ParamsDict` / `DagParam`, timetables (cron/delta/interval/trigger/assets/events/simple), partition mappers (`IdentityMapper`, `ChainMapper`, `ProductMapper`, `FixedKeyMapper`, temporal `StartOf*`/`FanOutMapper`, `WaitForAll`/`MinimumCount`), `XComArg`, mapped operators, `TaskGroup`, `EdgeModifier`/`Label`, deadlines, `AsyncCallback`/`SyncCallback` (task-sdk definitions inventory).
- Runtime ORM: `class Job(Base, LoggingMixin)`, `__tablename__ = "job"` (airflow-core/src/airflow/jobs/job.py:84-91) with `JobState` `running/success/restarting/failed` (airflow-core/src/airflow/jobs/job.py:47-52); `DagRun`, `TaskInstance`, `Asset`, `Trigger`, `Backfill`, `Pool`, `Variable`, `Connection`, `XCom` models.
- Task-instance state store scoping: `TaskScope(dag_id, run_id, task_id, map_index=-1)` and `AssetScope(asset_id/name/uri)` (shared/state:72182-72250).
- Go: `airflow.Context` (itself a `context.Context`) with `Logger()` / `Client()` / `TaskInstance()` / `DagRun()` (go-sdk/airflow/context.go:20); `TaskHandler(dagID, taskID, fn)` + `Bundle()` / `Register()` / `Serve()` (go-sdk/airflow/bundle.go:42). Java: `Bundle` + `Server.create(args).serve(bundle)` over `--comm`/`--logs` (java-sdk/sdk/src/main/kotlin/org/apache/airflow/sdk/Server.kt:60). TypeScript: `Dag`, `Bundle`, `TaskHandler`, `withArgNames`, `getClient`/`getContext` (ts-sdk/src/index.ts:20-57).

Key queries (verbatim protocol contract, task-sdk/src/airflow/sdk/execution_time/comms.py:22):

```text
* All communication is done over the subprocesses stdin in the form of a binary length-prefixed msgpack frame
  (4 byte, big-endian length, followed by the msgpack-encoded _RequestFrame.)
* Log Messages from the subprocess are sent over the dedicated logs socket (which is line-based JSON)
* No messages are sent to task process except in response to a request.
* Every request returns a response, even if the frame is otherwise empty.
```

Rationale: halve concurrent HTTP connections (Supervisor already heartbeats) and keep the short-lived per-try JWT away from user code (task-sdk/src/airflow/sdk/execution_time/comms.py:34).

## 4. LLM / External Service Integration

The core runtime calls no LLM and no model API. All external-service access is delegated to provider packages and to task code; core only stores connection metadata and proxies Execution-API reads/writes (Variables, Connections, XCom, state store).

Providers: 90+ independent integration packages, each with its own `pyproject.toml`, `provider.yaml`, tests, and docs, built from Hooks, Operators, Sensors, Transfers blocks. Lifecycle is Incubation → Production → Attic/Deprecation with quantitative PR/issue/contributor thresholds; releases ship in batches roughly every 2 weeks under SEMVER with `not-ready`/`ready`/`suspended`/`removed` states. Example: `airbyte` 6.2.0 (`state: ready`, `lifecycle: production`, `apache-airflow>=2.11.0`, `airbyte-api>=1.0.0,<2.0`, `httpx>=0.28.1`) registers `AirbyteHook` + `AirbyteTriggerSyncOperator` + `AirbyteJobSensor` + trigger and an `airbyte` connection type. Guardrails include the `no-httpx-import` ast-grep rule (use `httpx2` except `airbyte`, `common/ai`, `weaviate`, `microsoft/azure`) and the rule never to forward whole `Connection.extra` dicts into clients.

Required vs optional calls: metastore + Execution API + heartbeats are required on every task run; every provider hook/operator/trigger call (S3, Postgres, Kubernetes, Airbyte, ML services) is optional and present only when a DAG imports that provider.

| Env var | Required? | Purpose |
|---|---|---|
| `AIRFLOW_HOME` | Optional (default `/opt/airflow`) | DAGs/logs/SQLite base path (chart/values.yaml:31068-31070) |
| `AIRFLOW__DATABASE__SQL_ALCHEMY_CONN` | Required in production | Metastore URL (e.g. `postgresql+psycopg://postgres:airflow@postgres/airflow`) |
| `AIRFLOW__CORE__EXECUTOR` | Optional (default per chart `CeleryExecutor`) | `LocalExecutor` / `CeleryExecutor` / `KubernetesExecutor` |
| `AIRFLOW__CORE__EXECUTION_API_SERVER_URL` | Required for workers | Execution API base (e.g. `http://airflow-apiserver:8080/execution/`) |
| `AIRFLOW_CONN_<ID>` / `AIRFLOW_VAR_<KEY>` | Optional | File-free connection/variable injection; Go SDK checks `AIRFLOW_VAR_<KEY>` first |
| `AIRFLOW_VAR_TEST_VARIABLE_KEY` / `AIRFLOW_CONN_TEST_CONNECTION` | Test-only | Seeded values in `task-sdk-integration-tests/docker-compose.yaml:26` |
| `AIRFLOW_CLI_TOKEN` / `AIRFLOW_CLI_ENVIRONMENT` / `AIRFLOW_CLI_DEBUG_MODE` | Optional | `airflowctl` token auth, keyring bypass (`nokeyring`/`no-auth`), debug |
| `AIRFLOW_CTL_TEST_DAG_RUN_TIMEOUT` | Optional (default `300`) | `airflow-ctl-tests` DAG-run wait budget |
| `PERF_DAGS_COUNT` / `PERF_TASKS_COUNT` / `PERF_SHAPE` / `PERF_START_DATE` | Required (perf harness) | Synthetic DAG generation; shapes `no_structure/linear/binary_tree/star/grid` |
| `E2E_TEST_MODE` | Optional (default `basic`) | `airflow-e2e-tests` overlay selector (S3, search, Kafka, OpenLineage, Go/Java/TS) |
| `KRB5CCNAME` / `KRB5_KTNAME` | Kerberos only | Set when `core/security == "kerberos"` (airflow-core/src/airflow/__main__.py:43-45) |

## 5. The Scheduling and Task-Execution Pipeline

1. Define DAG as code — author `from airflow.sdk import DAG, task` (task-sdk/docs/index.rst:126); non-Python tasks declare `@task.stub(queue="golang")` / `@task.stub(queue="java")` stubs (kubernetes-tests/lang_sdk/dags/lang_sdk_combined.py:348-411); Go handlers bind via `airflow.TaskHandler(dagID, taskID, fn)` and `bundle.Register(...)` / `bundle.Serve()` (go-sdk/airflow/bundle.go:42); TS via `new TaskHandler(dagId, taskId, handler)` and `bundle.register(...)` / `await bundle.serve()` (ts-sdk/src/sdk/bundle.ts:130-145).
2. Parse and bundle — Dag Processor scans bundle storage (`dag_processing/bundles/manager.py`, 738 lines; `bundles/base.py`, 524 lines; `bundles/local.py`, 51 lines), imports via `AbstractDagImporter` / `DagImporterRegistry` / `PythonDagImporter` / `ZipImporter` (task-sdk/src/airflow/sdk/importers/__init__.py:17), serializes (`models/serialized_dag.py`, 1024 lines; `models/dag.py`, 947 lines; compat helper `get_next_data_interval(timetable, dag_model)`).
3. Start scheduler — `scheduler(args)` builds `SchedulerJobRunner(job=Job(), num_runs=args.num_runs, only_idle=args.only_idle)` (airflow-core/src/airflow/cli/commands/scheduler_command.py:43-47) and calls `run_job(job=job_runner.job, execute_callable=job_runner._execute)` (airflow-core/src/airflow/cli/commands/scheduler_command.py:50), optionally serving logs/health (`args.skip_serve_logs`, `scheduler/ENABLE_HEALTH_CHECK`).
4. Heartbeat as a Job — `Job.__init__` records `hostname`, `start_date = latest_heartbeat = timezone.utcnow()`, `unixname`, `max_tis_per_query` (airflow-core/src/airflow/jobs/job.py:155-163); health thresholds come from `scheduler/scheduler_health_check_threshold`, `triggerer/triggerer_health_check_threshold`, `dag_processor/health_check_threshold` (airflow-core/src/airflow/jobs/job.py:70-80).
5. Dispatch to executor — `ExecutorLoader.executors` maps `LocalExecutor` / Celery / Kubernetes paths (airflow-core/src/airflow/executors/executor_loader.py:58-63); base contract is `"""Base executor - this is the base class for all the implemented executors."""` (airflow-core/src/airflow/executors/base_executor.py:17).
6. Supervise isolated run — Supervisor (`"""Supervise and run Tasks in a subprocess."""`, task-sdk/src/airflow/sdk/execution_time/supervisor.py:18) forks the Task Runner (`"""The entrypoint for the actual task execution process."""`, task-sdk/src/airflow/sdk/execution_time/task_runner.py:18); workload entry is `BaseExecutor.run_workload(workload, subprocess_logs_to_stdout=True)` via `execute_workload.py` with `--json-path` / `--json-string` (task-sdk/src/airflow/sdk/execution_time/execute_workload.py:20, task-sdk/src/airflow/sdk/execution_time/execute_workload.py:53).
7. Exchange with Execution API — `Client` in `task-sdk/src/airflow/sdk/api/client.py:30` wraps `TIRunContext`/state payloads with tenacity-retried HTTP; models are code-generated from the live OpenAPI schema (`task-sdk/dev/generate_task_sdk_models.py:75`); non-Python coordinators speak msgpack-over-TCP (`--comm`/`--logs`) with frames `[id, body]` / `[id, body, error]` and `AFBNDL01` / JAR / `bundle.min.mjs` bundles (task-sdk/src/airflow/sdk/coordinators/executable/coordinator.py:52; task-sdk/docs/ts-bundle-spec.rst:29).
8. Record outcome — heartbeats renew tokens (`Refreshed-API-Token`), XCom/state writes go through the Supervisor, final transition is `PATCH /state`; CLI/E2E poll `GET dags/{id}/dagRuns/{run}/taskInstances/{task}` and `monitor_task` / `ensure_dag_expected_state` / `wait_until_task_in_executor` until `success`/`failed`.

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `airflow-core/src/airflow/__init__.py` | ~80 | Namespace package, `__version__`, lazy `DAG`/`Asset`/`XComArg`, `settings.initialize()` |
| `airflow-core/src/airflow/__main__.py` | ~61 | `airflow` entry: kerberos env, `cli_parser.get_parser()`, `args.func(args)` |
| `airflow-core/src/airflow/cli/cli_parser.py` | — | Builds parser; merges provider `cli_command_functions` |
| `airflow-core/src/airflow/cli/commands/scheduler_command.py` | 108 | `SchedulerJobRunner` construction and `run_job` dispatch |
| `airflow-core/src/airflow/jobs/job.py` | 426 | `Job` ORM, `JobState`, heartbeats, health thresholds |
| `airflow-core/src/airflow/executors/executor_loader.py` | 408 | Three-executor registry and `alias:module` resolution |
| `airflow-core/src/airflow/executors/base_executor.py` | 946 | Base executor contract |
| `airflow-core/src/airflow/models/dagrun.py` | 2634 | DagRun model and run lifecycle |
| `airflow-core/src/airflow/models/taskinstance.py` | 3035 | TaskInstance model and state machine |
| `airflow-core/src/airflow/dag_processing/manager.py` | 1887 | DAG parsing manager |
| `airflow-core/src/airflow/configuration.py` + `config_templates/config.yml` | 169 + 3599 | `AirflowConfigParser` and canonical options |
| `airflow-core/src/airflow/api_fastapi/app.py` | 307 | Mounts core API + Execution API; `API_BASE_URL` |
| `task-sdk/src/airflow/sdk/__init__.py` | — | Public `airflow.sdk` surface (`__version__ = "1.4.0"`) |
| `task-sdk/src/airflow/sdk/execution_time/supervisor.py` + `task_runner.py` + `comms.py` | — | Isolated execution protocol (msgpack stdin, JSON logs, JWT proxying) |
| `task-sdk/src/airflow/sdk/api/client.py` + `api/datamodels/_generated.py` | — | Retried Execution-API client; generated `TIRunContext`/payloads |
| `task-sdk/src/airflow/sdk/definitions/dag.py` | — | `DAG`, `ScheduleArg`, `TAG_MAX_LEN`, `FINISHED_STATES` |
| `providers/airbyte/.../hooks/airbyte.py` etc. | — | Exemplar provider: hook/operator/sensor/trigger + `provider.yaml` |
| `chart/values.yaml` + `chart/templates/_helpers.yaml` | large | Helm defaults (`CeleryExecutor`, `3.3.2`) and shared rendering |
| `shared/timezones/src/airflow_shared/timezones/timezone.py` + 13 sibling libs | 331 + … | Vendored `airflow_shared.*` libs consumed via symlinks |
| `dev/breeze/src/airflow_breeze/breeze.py` | — | Breeze dev CLI (`testing`, `k8s`, `release-management`, …) |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `python` | `>=3.11,!=3.15` (core/SDK/tests); stable supports `3.10-3.14` | Runtime interpreter |
| `apache-airflow-core` | `<3.5.0,>=3.4.0` (task-sdk pin) | Scheduler/API/DAG-model runtime consumed by SDK |
| `apache-airflow-task-sdk` | `pip install apache-airflow-task-sdk` | DAG authoring + isolated execution runtime |
| `apache-airflow-ctl` | `0.1.5` (`__version__ = "0.1.5"`, airflow-ctl/src/airflowctl/__init__.py:22) | Remote REST CLI |
| `apache-airflow-client` | `3.3.2` (clients/python/version.txt) | OpenAPI-generated Python client |
| `postgres` / `mysql` / `sqlite` | `PostgreSQL 14-18`; `MySQL 8.0, 8.4, Innovation`; `SQLite 3.15.0+` | Metastore backends (SQLite dev/tests only) |
| `pydantic` | `>=2.11.0` | Generated Execution-API/client models |
| `urllib3` | `>=2.1.0,!=2.6.0` | HTTP transport (pin avoids kubernetes-client breakage) |
| `httpx` / `httpx2` | `httpx>=0.28.1` (airbyte); repo rule prefers `httpx2` | Provider HTTP (airbyte stays on `httpx` for `airbyte-api`) |
| `kubernetes` client | via `apache-airflow-providers-cncf-kubernetes` | KubernetesExecutor / pod operator |
| `celery` | via `apache-airflow-providers-celery` | CeleryExecutor broker/backend |
| `testcontainers` | `>=4.12.0` | E2E test orchestration |
| `boto3` | `>=1.42.79` | E2E S3 (localstack) access |
| `requests` | `>=2.32.0,<3` | Kubernetes/docker test HTTP |
| `node` / `pnpm` | `node>=22`, `pnpm@10.28.1`, `@11ty/eleventy ^3.1.6` | TS SDK + provider registry site |
| `go 1.25.0` / `Java 11+` / `golang:1.25-alpine`, `node:22-slim`, `localstack/localstack:4.7` | pinned in `go.mod`/Dockerfiles/compose | Non-Python SDK toolchains and test fixtures |

## 8. CLI / Usage Surface

Entry points: `airflow` (in-cluster admin + operations), `airflowctl` (remote REST), `breeze` (dev/CI), `airflow-go-pack` / `airflow-ts-pack` (bundle packers), `bundle.serve()` / `bundle.Serve()` / `Server.create(args).serve(bundle)` (coordinator runtimes), Helm (`helm install airflow .`), Docker (`FROM apache/airflow:3.4.0`).

| Command | Representative subcommands / flags |
|---|---|
| `airflow scheduler` | `--num-runs`, `--only-idle`, `--skip-serve-logs`, daemon option |
| `airflow dags|tasks|backfill|dag-processor|triggerer|api-server|standalone` | `dags list/get/trigger/state/pause/unpause/test/reserialize`; `tasks failed-deps/states/clear/run`; `db migrate/check/downgrade`; `standalone` quick-start |
| `airflow connections|variables|pools|assets|providers|plugins|config|info|version` | `connections create/list/get/update/import/delete`; `config get/list/lint`; `version` prints `airflow.__version__` (airflow-core/src/airflow/cli/commands/version_command.py:22-24) |
| `airflowctl <group> <cmd>` | `auth login/token/list-envs`; `assets/dags/dagrun/tasks/taskinstances/xcom/jobs/pools/variables/plugins/config/connections/version --remote`; auto-generated from `api/operations.py` when mapped to datamodels, else hand-implemented |
| `breeze ...` | `breeze start-airflow`, `breeze testing core-tests/helm-tests/docker-compose-tests/e2e-tests`, `breeze k8s create-cluster/deploy-airflow/tests`, `breeze build-docs`, `breeze release-management prepare-provider-distributions`, `breeze ci-image/prod-image build` |
| `go tool airflow-go-pack ./example/bundle -- -trimpath` | `--source`, `--executable`, `--airflow-metadata`, `--goos/--goarch`, `--output`; introspection via `--airflow-metadata` |
| `airflow-ts-pack <entry> [--outdir <dir> \| --outfile <path>]` | Output must end `.min.mjs` (default `dist/bundle.min.mjs`); metadata re-read from the bundle itself |

| Env var / config | Meaning |
|---|---|
| `AIRFLOW_HOME` / `AIRFLOW__CORE__DAGS_FOLDER` (`core.dags_folder`) | Repo/dag root; default `"{AIRFLOW_HOME}/dags"` |
| `AIRFLOW__DATABASE__SQL_ALCHEMY_CONN` | Metastore URL |
| `AIRFLOW__CORE__EXECUTOR` vs forbidden `config.core.executor` | Executor must be set via top-level `executor` (chart `fail` guard) |
| `[sdk] coordinators` / `queue_to_coordinator` JSON | `{"go-sdk": {"classpath": "...ExecutableCoordinator", ...}}`, `{"golang": "go-sdk", "java": "java-sdk"}` queue routing |
| `AIRFLOW__LOGGING__LOGGING_LEVEL` / `namespace_levels` | Task log filtering (`WithGroup` longest-prefix match in Go) |
| `AIRFLOW__OPENLINEAGE__TRANSPORT` | Lineage transport (e.g. `VariableTransport` in E2E) |
| `XCOM_BACKEND` / `XCOM_OBJECTSTORAGE_PATH` | Pluggable XCom backend (e.g. `s3://.../xcom`) |

## 9. Extensibility Points

- New integration → new provider package: add `providers/<id>/` with `pyproject.toml` + `provider.yaml` + `src/airflow/providers/<id>/{hooks,operators,sensors,triggers}` + `tests/{unit,integration,system}` + `docs/`; expose `apache_airflow_provider` entry point returning `provider_info.schema.json`-shaped dict (`auth-backends`, `connection-types`, `executors`, `hooks`, `notifications`, `cli`, …); verify with `airflow providers` CLI. Never spread `**conn.extra_dejson`; allowlist named extras.
- New operator/sensor/transfer → subclass `BaseOperator` / `BaseSensorOperator` / `BaseHook` (task-sdk/src/airflow/sdk/bases/operator.py) with `db_safe_priority`, `RetryPolicy`, `ResumableJobMixin` (`submit_job`/`get_job_status`/`is_job_active`/`is_job_succeeded`/`poll_until_complete`/`get_job_result`); templated `conn_id` fields validated by prek.
- New executor → subclass `BaseExecutor` (airflow-core/src/airflow/executors/base_executor.py:17) and register in `ExecutorLoader.executors` (airflow-core/src/airflow/executors/executor_loader.py:58-63) or team `executor_configs`.
- New language runtime → Python coordinator under `task-sdk/src/airflow/sdk/coordinators/<language>/coordinator.py`: self-contained binary → reuse `ExecutableCoordinator` + `AFBNDL01` footer packer; single shell command (`node`, `ruby`) → subclass `SubprocessCoordinator` implementing `_build_execute_task_command`; daemon/gRPC → subclass `BaseCoordinator`. Add bundle reader/importer (`PythonDagImporter`/`ZipImporter` pattern, task-sdk/src/airflow/sdk/importers/__init__.py:17), pin `supervisor_schema_version` (`2026-10-30`) in `capabilities.yaml`, add E2E suite under `airflow-e2e-tests/tests/airflow_e2e_tests/<language>_sdk_tests/`.
- New CLI command → if achievable via public API, add to `airflow-ctl/src/airflowctl/ctl/commands/` via `airflowctl.api.client/operations`; else add admin-only `airflow` command under `airflow-core/src/airflow/cli/commands/` marked `(admin only)` (AIP-94).
- Secrets/logging/metrics/auth → implement `secrets_backend/base.py`, `logging/factory.py` + `observability/metrics/*_logger.py`, auth-manager or `auth-backends` provider keys; connection UI via `provider.yaml: connection-types.{ui-field-behaviour,conn-fields}` (hook `get_connection_form_widgets` migration).
- Docs/registry/UI → add Sphinx pages under the owning `docs/` + summary entries in `providers-summary-docs/core-extensions/` via `airflow-*` directives; registry categories/search via `registry/src/_data/exploreCategories.js` + `providerKeywordMatch.js`; UI locales under `airflow-core/src/airflow/ui/public/i18n/locales/<locale>/` with `breeze ui check-translation-completeness`.

## 10. Limitations and Gotchas

- **Static-DAG bias; dynamic/mapped work needs care.** Structure-similar-run-to-run is the sweet spot (README.md:95). Dynamic mapping only sends kwargs to `expand()` (lazy proxies; wrap in `list()` to materialize), and cross-language handlers warn-but-continue on arity mismatch with zero-value fills.
- **Do not pass bulk data through XCom.** Tasks should be idempotent and exchange metadata only; high-volume payloads belong in external stores (object storage via `XComObjectStorageBackend`, S3 buckets) reached by reference (README.md:99).
- **SQLite is dev-only; production needs Postgres/MySQL.** `SQLite is used in Airflow tests. Do not use it in production` (README.md:131-132); `MariaDB is not tested/recommended` (README.md:129); Windows runs only under WSL2/Linux containers (README.md:134-138).
- **Do not run pytest/python/airflow on the host.** Repo rule (`AGENTS.md:5-32`, runtime-invocation): everything runs in Breeze (`breeze run/shell/testing`); the sole exception is pure-unit `uv run --project <PROJECT> pytest`. Temp scripts go in `dev/` or `files/`.
- **Never hand-edit generated code.** `generated/` (`provider_dependencies.json`, `PYPI_README.md`, `dep_tree.txt`, …) is pre-commit output (generated/README.md:1-5); `api/datamodels/_generated.py` regenerates from the live OpenAPI schema; `openapi-gen/`, coordinator `src/generated/`, and `bundle.min.mjs` digests are equally off-limits.
- **Provider dependency floors are release-manager-owned.** Do not upper-bound deps without justification and never edit an `apache-airflow-providers-*` `>=` floor (use `# use next version` marker); provider `provider.yaml` versions auto-regenerate at release.
- **Go/Java/TS SDKs are capability-gated.** `capabilities.yaml` (`supervisor_schema_version: "2026-10-30"`) is the conformance truth: Go lacks native-DAG authoring and `RescheduleTask`/`AwaitInputTask`; TS lacks native-DAG authoring; check the matrix before relying on retry-policy/asset/dynamic-mapping/object-store features.

## 11. How It Compares to Alternatives

Named in-repo peers are Luigi, Oozie, and Azkaban (README.md:95).

- **Luigi (Spotify):** Python task-centric with local-execution ergonomics and a visualiser; narrower scheduler/backfill/pool model and smaller integration catalog than Airflow's 90+ providers and three-executor (Local/Celery/Kubernetes) runtime.
- **Apache Oozie:** Hadoop-native XML workflow engine for MapReduce/Pig/Hive actions; strong where YARN is the substrate, but DAG-as-XML is less testable/versionable than Airflow's DAG-as-Python plus Jinja/dynamic-mapping model.
- **Azkaban (LinkedIn):** Simple web UI + job-file batch scheduling withthrift operational overhead; suited to static Hadoop jobs, whereas Airflow adds XCom/metadata passing, timetables/assets/event-driven triggers (Kafka), deferrable operators, and multi-language (Go/Java/TS) task execution.

Positioning: Airflow occupies the general-purpose batch-orchestration center — code-defined static-ish DAGs, pluggable executors and providers, file/API/Helm/Docker deployment surfaces, and production observability — rather than the streaming, Hadoop-only, or single-binary niches.

## Appendix: Selected Code Snippets

1. Core CLI dispatch (airflow-core/src/airflow/__main__.py:43-61):

```python
conf = configuration.conf
if conf.get("core", "security") == "kerberos":
    os.environ["KRB5CCNAME"] = conf.get("kerberos", "ccache")
    os.environ["KRB5_KTNAME"] = conf.get("kerberos", "keytab")
parser = cli_parser.get_parser()
argcomplete.autocomplete(parser)
args = parser.parse_args()
args.func(args)
```

2. Executor registry (airflow-core/src/airflow/executors/executor_loader.py:58-63):

```python
executors = {
    LOCAL_EXECUTOR: "airflow.executors.local_executor.LocalExecutor",
    CELERY_EXECUTOR: "airflow.providers.celery.executors.celery_executor.CeleryExecutor",
    KUBERNETES_EXECUTOR: "airflow.providers.cncf.kubernetes.executors.kubernetes_executor.KubernetesExecutor",
}
```

3. Supervisor protocol rationale (task-sdk/src/airflow/sdk/execution_time/comms.py:22-34, excerpt):

```text
* All communication is done over the subprocesses stdin in the form of a binary length-prefixed msgpack frame
  (4 byte, big-endian length, followed by the msgpack-encoded _RequestFrame.)
* Log Messages from the subprocess are sent over the dedicated logs socket (which is line-based JSON)
* No messages are sent to task process except in response to a request.
```

4. Mixed-language stub DAG shape (kubernetes-tests/lang_sdk/dags/lang_sdk_combined.py:348-411, excerpt):

```python
@task.stub(queue="golang")
def go_extract(): ...

@task.stub(queue="java")
def java_extract(): ...

@dag(dag_id="lang_sdk_combined")
def lang_sdk_combined():
    (
        python_task_1()
        >> go_extract()
        >> go_transform()
        >> java_extract()
        >> java_transform()
        >> python_task_2()
    )
```
