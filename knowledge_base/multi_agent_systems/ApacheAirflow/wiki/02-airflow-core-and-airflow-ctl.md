[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# airflow-core-and-airflow-ctl
**In one sentence:** airflow-core is the scheduler/DAG-model/executor/API-server runtime invoked via the `airflow` CLI, and airflow-ctl is a separate remote CLI that drives the same deployments through the REST API.
## Key points
- airflow-core declares itself as `name = "apache-airflow-core"`, `description = "Core packages for Apache Airflow, schedule and API server"`, `requires-python = ">=3.11,!=3.15"` (airflow-core/pyproject.toml:37-46).
- The `airflow` package is version `3.4.0` (`__version__ = "3.4.0"`, airflow-core/src/airflow/__init__.py:28), is a namespace package via `__path__ = __import__("pkgutil").extend_path(__path__, __name__)` (airflow-core/src/airflow/__init__.py:26), and eagerly imports `configuration` then calls `settings.initialize()` unless `_AIRFLOW__AS_LIBRARY` is set (airflow-core/src/airflow/__init__.py:78-79).
- The `airflow` entry point builds the parser with `parser = cli_parser.get_parser()` (airflow-core/src/airflow/__main__.py:46), applies kerberos env vars (`KRB5CCNAME`, `KRB5_KTNAME`) when `core/security == "kerberos"` (airflow-core/src/airflow/__main__.py:43-45), and dispatches with `args.func(args)` (airflow-core/src/airflow/__main__.py:61).
- The scheduler command constructs `SchedulerJobRunner(job=Job(), num_runs=args.num_runs, only_idle=args.only_idle)` (airflow-core/src/airflow/cli/commands/scheduler_command.py:43-47) and runs it via `run_job(job=job_runner.job, execute_callable=job_runner._execute)` (airflow-core/src/airflow/cli/commands/scheduler_command.py:50).
- `ExecutorLoader.executors` maps exactly three built-ins: `LocalExecutor`, Celery (`airflow.providers.celery...CeleryExecutor`), Kubernetes (`airflow.providers.cncf.kubernetes...KubernetesExecutor`) (airflow-core/src/airflow/executors/executor_loader.py:58-63).
- The `Job` ORM (`class Job(Base, LoggingMixin)`, `__tablename__ = "job"`, airflow-core/src/airflow/jobs/job.py:84-91) tracks scheduler/triggerer/processor processes, with `JobState` of `running/success/restarting/failed` (airflow-core/src/airflow/jobs/job.py:47-52).
- airflow-ctl (`name = "apache-airflow-ctl"`, airflow-ctl/pyproject.toml:22; `__version__ = "0.1.5"`, airflow-ctl/src/airflowctl/__init__.py:22) "interact[s] with Apache Airflow instances through the Airflow REST API" without direct scheduler/webserver access (airflow-ctl/README.md:22), dispatching via `safe_call_command(args.func, args=args)` (airflow-ctl/src/airflowctl/__main__.py:34).
---
## Package entry and version
> `__path__ = __import__("pkgutil").extend_path(__path__, __name__)` (airflow-core/src/airflow/__init__.py:26)
> `__version__ = "3.4.0"` (airflow-core/src/airflow/__init__.py:28)

Lazy top-level names (`airflow-core/src/airflow/__init__.py:64-68`):

| `local_name` | `target_module` | `target_name` |
|---|---|---|
| `DAG` | `.sdk` | `DAG` |
| `Asset` | `.sdk` | `Asset` |
| `XComArg` | `.sdk` | `XComArg` |
| `version` | `.version` | (module) |

`airflow/version.py` is only a compat shim (airflow-core/src/airflow/version.py:21):

> `from airflow import __version__ as version`

`airflowctl/__init__.py` mirrors the namespace-package line and pins `__version__ = "0.1.5"` (airflow-ctl/src/airflowctl/__init__.py:20-22).

## Core CLI (`airflow ...`)
Entry (`airflow-core/src/airflow/__main__.py:43-61, verbatim excerpts`):

> `conf = configuration.conf`
> `if conf.get("core", "security") == "kerberos":`
> `os.environ["KRB5CCNAME"] = conf.get("kerberos", "ccache")`
> `os.environ["KRB5_KTNAME"] = conf.get("kerberos", "keytab")`
> `parser = cli_parser.get_parser()`
> `argcomplete.autocomplete(parser)`
> `args = parser.parse_args()`
> `args.func(args)`

Parser construction (`airflow-core/src/airflow/cli/cli_parser.py:58-67`):

> `airflow_commands = core_commands.copy()  # make a copy to prevent bad interactions in tests`
> provider commands extend it via `for cli_function in providers_manager.cli_command_functions:`

Command modules present in the chunk (each a `airflow-core/src/airflow/cli/commands/<name>_command.py` file):

| Module | Lines |
|---|---|
| `api_server_command.py` | 307 |
| `asset_command.py` | 176 |
| `backfill_command.py` | 125 |
| `cheat_sheet_command.py` | 67 |
| `config_command.py` | 1118 |
| `connection_command.py` | 478 |
| `dag_command.py` | 908 |
| `dag_processor_command.py` | 100 |
| `db_command.py` | 407 |
| `db_manager_command.py` | 67 |
| `info_command.py` | 343 |
| `jobs_command.py` | 67 |
| `kerberos_command.py` | 43 |
| `partition_command.py` | 140 |
| `plugins_command.py` | 47 |
| `pool_command.py` | 170 |
| `provider_command.py` | 277 |
| `rotate_fernet_key_command.py` | 72 |
| `scheduler_command.py` | 108 |
| `standalone_command.py` | 350 |
| `state_store_command.py` | 61 |
| `task_command.py` | 543 |
| `team_command.py` | 374 |
| `triggerer_command.py` | 120 |
| `variable_command.py` | 216 |
| `version_command.py` | 27 |

The version command is one call (airflow-core/src/airflow/cli/commands/version_command.py:22-24):

> `def version(args):`
> `"""Display Airflow version at the command line."""`
> `print(airflow.__version__)`

Scheduler flags observed as `argparse.Namespace` attributes in `scheduler(args)` (airflow-core/src/airflow/cli/commands/scheduler_command.py:55-84):

| Attribute | Behaviour in chunk |
|---|---|
| `args.num_runs` | Passed to `SchedulerJobRunner(... num_runs=args.num_runs, ...)`; `--only-idle` with `num_runs <= 0` raises `SystemExit("The --only-idle flag requires --num-runs to be set to a positive number.")` |
| `args.only_idle` | Passed to `SchedulerJobRunner(... only_idle=args.only_idle)` |
| `args.skip_serve_logs` | Controls `_serve_logs(args.skip_serve_logs)` log-serving subprocess |
| daemon option | `run_command_with_daemon_option(args=args, process_name="scheduler", callback=..., should_setup_logging=True)` |

## Scheduler job and Job ORM
`Job` states (airflow-core/src/airflow/jobs/job.py:47-52):

> `class JobState(str, Enum):`
> `RUNNING = "running"`, `SUCCESS = "success"`, `RESTARTING = "restarting"`, `FAILED = "failed"`

`Job` table columns (airflow-core/src/airflow/jobs/job.py:84-103): `id`, `dag_id`, `state`, `job_type`, `start_date`, `end_date`, `latest_heartbeat`, `executor_class`, `hostname`, `unixname`, `bundle_names`, with indexes `job_type_heart`, `idx_job_state_heartbeat`, `idx_job_dag_id`. `Job.__init__` records `hostname = get_hostname()`, `start_date = latest_heartbeat = timezone.utcnow()`, `unixname = getuser()`, `max_tis_per_query = conf.getint("scheduler", "max_tis_per_query")` (airflow-core/src/airflow/jobs/job.py:155-163).

Health thresholds (airflow-core/src/airflow/jobs/job.py:70-80):

| `job_type` | Config key read |
|---|---|
| `SchedulerJob` | `scheduler/scheduler_health_check_threshold` (int) |
| `TriggererJob` | `triggerer/triggerer_health_check_threshold` (float) |
| `DagProcessorJob` | `dag_processor/health_check_threshold` (int) |
| other | `heartrate * 2.1` (`grace_multiplier = 2.1`) |

Job runner modules in the chunk: `jobs/job.py` (426 lines), `jobs/base_job_runner.py` (71), `jobs/dag_processor_job_runner.py` (72), `jobs/triggerer_job_runner.py` (1806), plus `jobs/JOB_LIFECYCLE.md` (159).

## Executors
> `"""Base executor - this is the base class for all the implemented executors."""` (airflow-core/src/airflow/executors/base_executor.py:17)

`ExecutorLoader` registry (airflow-core/src/airflow/executors/executor_loader.py:58-63, verbatim):

> `executors = {`
> `LOCAL_EXECUTOR: "airflow.executors.local_executor.LocalExecutor",`
> `CELERY_EXECUTOR: "airflow.providers.celery.executors.celery_executor.CeleryExecutor",`
> `KUBERNETES_EXECUTOR: "airflow.providers.cncf.kubernetes.executors.kubernetes_executor.KubernetesExecutor",`
> `}`

Executor config syntax supports `name`, `module.path`, and `alias:module.or.name` forms resolved against `CORE_EXECUTOR_NAMES`, per-team via `_get_team_executor_configs(validate_teams=...)` (airflow-core/src/airflow/executors/executor_loader.py:76-95). Executor files in the chunk: `executors/base_executor.py` (946 lines), `executors/executor_loader.py` (408), `executors/local_executor.py` (380), `executors/executor_constants.py` (40), `executors/executor_utils.py` (60), `executors/workloads/` (7 files).

## DAG models and state
Model files in the chunk (`airflow-core/src/airflow/models/`, selected sizes): `dagrun.py` (2634 lines), `taskinstance.py` (3035), `dag.py` (947), `asset.py` (1020), `serialized_dag.py` (1024), `backfill.py` (852), `trigger.py` (738), `xcom.py` (668), `connection.py` (644), `variable.py` (566), `deadline.py` (564), `pool.py` (402), `log.py` (170), plus `dagbag.py` (349), `dagbundle.py` (171), `dagcode.py` (235), `dag_version.py` (423), `task_state_store.py` (70), `asset_state_store.py` (65).

Data-interval compat helper in `models/dag.py` (chunk lines 112700-112760): `get_next_data_interval(timetable, dag_model)` returns `None` when `dag_model.next_dagrun is None`, else `dag_model.next_dagrun_data_interval`, else infers via `infer_automated_data_interval(timetable, dag_model.next_dagrun)` for pre-AIP-39 runs.

## DAG processing
> `"""Processes DAGs."""` (airflow-core/src/airflow/dag_processing/manager.py:18)

Files: `dag_processing/manager.py` (1887 lines), `dag_processing/collection.py` (1339), `dag_processing/processor.py` (769), `dag_processing/dagbag.py` (694), `dag_processing/bundles/manager.py` (738), `dag_processing/bundles/base.py` (524), `dag_processing/lang_sdk_processor.py` (594), `dag_processing/bundles/local.py` (51), `dag_processing/importer_routing.py` (53), `dag_processing/bundles/provider.yaml` (51).

## Configuration
`configuration.py` defines `class AirflowConfigParser(_SharedAirflowConfigParser):` (airflow-core/src/airflow/configuration.py:169). Canonical options live in `config_templates/config.yml` (3599 lines); `core.dags_folder` defaults to `"{AIRFLOW_HOME}/dags"` (airflow-core/src/airflow/config_templates/config.yml:23-30, paraphrased structure with verbatim default).

| Section / key | Value seen in chunk |
|---|---|
| `core/dags_folder` default | `"{AIRFLOW_HOME}/dags"` |
| `core/security` | Compared to `"kerberos"` in `__main__`; selects `kerberos/ccache`, `kerberos/keytab` |
| `api/base_url` | Read as `API_BASE_URL = conf.get("api", "base_url", fallback="")`, trailing `/` enforced (airflow-core/src/airflow/api_fastapi/app.py:48) |
| `scheduler/ENABLE_HEALTH_CHECK` | `conf.getboolean("scheduler", "ENABLE_HEALTH_CHECK")` gates `_serve_health_check` subprocess (scheduler_command.py:48-50) |
| `scheduler/max_tis_per_query` | `conf.getint(...)` in `Job.__init__` |
| `scheduler/scheduler_health_check_threshold` | int threshold for `SchedulerJob` |
| `triggerer/triggerer_health_check_threshold` | float threshold for `TriggererJob` |
| `dag_processor/health_check_threshold` | int threshold for `DagProcessorJob` |

## API servers (FastAPI)
`api_fastapi/app.py` (307 lines) mounts both the core API (`init_config, init_flask_plugins, init_middlewares, init_views` from `core_api/app.py`) and the task-execution API (`create_task_execution_api_app` from `execution_api/app.py`, import at airflow-core/src/airflow/api_fastapi/app.py:40). `API_BASE_URL = conf.get("api", "base_url", fallback="")` with trailing `/` enforced (airflow-core/src/airflow/api_fastapi/app.py:48). Sub-trees in the chunk: `api_fastapi/core_api/` (125 files incl. `routes/public/` and `datamodels/`), `api_fastapi/execution_api/` (49), `api_fastapi/auth/` (85), `api_fastapi/common/` (29), plus legacy `api/common/` (`airflow_health.py`, `delete_dag.py`, `mark_tasks.py`, `trigger_dag.py`) and `api/client/local_client.py` (108).

## airflow-ctl CLI
Purpose and requirements (airflow-ctl/README.md:22-36, verbatim excerpts): `A command-line tool for interacting with Apache Airflow instances through the Airflow REST API. It offers a convenient interface for performing common operations remotely without direct access to the Airflow scheduler or webserver.` Features: REST-API communication, API-token auth, remote execution, group-based command organization. Requires `Python 3.11 or later (compatible with 3.11 <= Python <= 3.14)` plus network access and (recommended) keyring backend.

Entry (airflow-ctl/src/airflowctl/__main__.py:31-34):

> `parser = cli_parser.get_parser()`
> `argcomplete.autocomplete(parser)`
> `args = parser.parse_args()`
> `safe_call_command(args.func, args=args)`

Parser groups vs commands via `ALL_COMMANDS_DICT` built from `core_commands`, with `AirflowHelpFormatter` rendering `Groups` and `Commands:` sections separately (airflow-ctl/src/airflowctl/ctl/cli_parser.py:58-84). `cli_config.py` (1352 lines) mirrors core's `Arg`/`ActionCommand`/`GroupCommand` pattern with `lazy_load_command(import_path)` and `safe_call_command` (honours `AIRFLOW_CLI_DEBUG_MODE`, prints credential warning to stderr).

Command modules (`airflow-ctl/src/airflowctl/ctl/commands/`):

| Module | Lines |
|---|---|
| `auth_command.py` | 206 |
| `config_command.py` | 843 |
| `connection_command.py` | 76 |
| `dag_command.py` | 299 |
| `jobs_command.py` | 51 |
| `pool_command.py` | 123 |
| `task_command.py` | 161 |
| `variable_command.py` | 90 |
| `version_command.py` | 33 |

API layer: `api/client.py` (573 lines; `ClientKind` enum, `Credentials` with `token_key_for_environment(api_environment)`, `save(skip_keyring)`, correlation-id + 4xx/5xx handlers, tenacity retry), `api/operations.py` (944 lines; `*Operations` classes such as `AssetsOperations, BackfillOperations, ConfigOperations, ConnectionsOperations, DagRunOperations, DagsOperations`), `api/datamodels/generated.py` (3223 lines). Commands are auto-generated from `operations.py` methods when mapped to datamodel/response models, the rest hand-implemented under `ctl/commands/` (airflow-ctl/README.md:62-70). Version command prints `{"airflowctl_version": ...}` and, with `--remote` (`arg.remote`), merges the server `version.get()` response (airflow-ctl/src/airflowctl/ctl/commands/version_command.py:24-31).

## Truncated files (not guessed)
The chunk cuts many files with `... (truncated, N more characters)`; their full contents are not covered here. Ones touched by this page: `airflow-core/.pre-commit-config.yaml` (2148 chars cut); ADR decisions `0001` (4327), `0002` (8717), `0004` (10301), `0006` (11504), `0010` (4189), `0011` (5577), `0012` (2963), `0013` (19281); docs `plugins.rst` (29590), `best-practices.rst` (48264), `assets.rst` (40597), `dynamic-task-mapping.rst` (29010), `deferring.rst` (17695), `event-scheduling.rst` (16739), `language-sdks/java.rst` (46955), `go.rst` (18975), `typescript.rst` (18696), `multi-team.rst` (36102), `dags.rst` (30690), `executor/index.rst` (12508), `scheduler.rst` (3140), `production-deployment.rst` (3579), `modules_management.rst` (7294), `dag-bundles.rst` (11668), `asset-scheduling.rst` (6184), `timetable.rst` (9304), `config.yml.schema.json` handling in `docs/conf.py` (2169), metrics/logging/migration docs cuts. UI (`ui/src` 945 files, `ui/public` 213), `migrations/versions` (144 files), and most `api_fastapi` route/datamodel bodies appear only as headers/sizes in this chunk and are not detailed above.

**Covers:** airflow-core/src/airflow/__init__.py, __main__.py, version.py, pyproject.toml; airflow-core/src/airflow/cli/ (cli_config.py, cli_parser.py, commands/*); airflow-core/src/airflow/jobs/; airflow-core/src/airflow/executors/ (+workloads); airflow-core/src/airflow/models/; airflow-core/src/airflow/dag_processing/ (+bundles); airflow-core/src/airflow/configuration.py, config_templates/config.yml; airflow-core/src/airflow/api_fastapi/ (+api/); airflow-ctl/README.md, pyproject.toml, src/airflowctl/__init__.py, __main__.py, api/ (client.py, operations.py, datamodels/), ctl/ (cli_config.py, cli_parser.py, commands/*)
