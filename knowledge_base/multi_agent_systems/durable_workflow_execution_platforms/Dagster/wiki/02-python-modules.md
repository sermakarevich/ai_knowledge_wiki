> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# python_modules
**In one sentence:** `python_modules/` is the Python monorepo holding the Dagster runtime (`dagster/`), its GraphQL API (`dagster-graphql/`), webserver (`dagster-webserver/`), external-process protocol (`dagster-pipes/`), cloud agent (`dagster-cloud/`), integration libraries (`libraries/`), and repo automation (`automation/`).
## Key points
- `dagster/dagster/__init__.py` defines the public API and mandates the redundant-alias import form `from dagster.foo import X as X` plus importing from the defining module so static analyzers treat symbols as public (`python_modules/dagster/dagster/__init__.py:7-16`, `python_modules/dagster/dagster/__init__.py:40-45`).
- The `dagster` entry point is a 3-line shim (`from dagster._cli import main; main()`) onto a Click group of 12 subcommands (`api`, `job`, `run`, `instance`, `schedule`, `sensor`, `asset`, `debug`, `project`, `dev`, `code-server`, `definitions`) with env prefix `DAGSTER_CLI` (`python_modules/dagster/dagster/__main__.py:1-3`, `python_modules/dagster/dagster/_cli/__init__.py:18-32`, `python_modules/dagster/dagster/_cli/__init__.py:45-50`).
- The runtime core is `dagster/_core/` with the largest subareas being `definitions` (211 files), `storage` (156 files), and `execution` (57 files), plus `instance`, `types`, `remote_representation`, `executor`, and `snap` (`python_modules/dagster/dagster/_core/definitions/definitions_class.py:1-29`, `python_modules/dagster/dagster/_core/execution/api.py:1-29`, `python_modules/dagster/dagster/_core/storage/dagster_run.py:1-25`, `python_modules/dagster/dagster/_core/instance/__init__.py:1-23`).
- `dagster/_check` is a thin shim that re-exports `dagster_shared.check` (`copy of dagster_shared/check/__init__.py to ease migration`), and the canonical check/record/serdes implementations live in `libraries/dagster-shared` (`python_modules/dagster/dagster/_check/__init__.py:1-10`, `python_modules/libraries/dagster-shared/dagster_shared/check/__init__.py:1-7`, `python_modules/libraries/dagster-shared/dagster_shared/record/__init__.py:1-22`).
- `dagster-graphql/` implements the Graphene schema (`schema/roots/query.py`), per-domain fetchers (`implementation/fetch_assets.py`, `fetch_runs.py`, `fetch_schedules.py`, `fetch_sensors.py`), execution helpers (`implementation/execution/`), and a `DagsterGraphQLClient` re-exported at package top level (`python_modules/dagster-graphql/dagster_graphql/__init__.py:1-14`, `python_modules/dagster-graphql/dagster_graphql/schema/roots/query.py:1-24`, `python_modules/dagster-graphql/dagster_graphql/implementation/fetch_assets.py:1-20`, `python_modules/dagster-graphql/dagster_graphql/cli.py:1-10`).
- `dagster-webserver/` serves the UI/API over Starlette via `create_app_from_workspace_process_context(workspace_process_context, path_prefix="", live_data_poll_rate=None, **kwargs)` in `app.py`, with `webserver.py` (`DagsterWebserver`), `graphql.py`, `cli.py`, and the `js_modules/` build output copied in by `build_js.sh` (`python_modules/dagster-webserver/dagster_webserver/app.py:10-28`, `python_modules/dagster-webserver/dagster_webserver/webserver.py:1-25`, `python_modules/dagster-webserver/dagster_webserver/cli.py:1-24`).
- `libraries/` is the largest area by file count (dominated by `dagster-dbt`, `dagster-dg-cli`, `dagster-rest-resources`, `dagster-airlift`, `dagster-aws`, plus `dagster-shared` foundations), while `automation/` holds the `dagster-dev` and `dagster-docs` CLIs, Docker/ECR tooling, serdes inspectors, and monorepo-sync audit (`python_modules/libraries/dagster-dbt/dagster_dbt/__init__.py:1-20`, `python_modules/automation/automation/dagster_dev/cli.py:60-99`, `python_modules/automation/DAGSTER_DOCS_CLI.md:28-35`).
---
## Runtime package and public API
`dagster/dagster/__init__.py` (769 lines) opens with the import-format contract (`python_modules/dagster/dagster/__init__.py:7-16`):

```python
# This file defines dagster's public API. Imports need to be structured/formatted so as to to ensure
# that the broadest possible set of static analyzers understand Dagster's public API as intended.
# (1) All imports in this module intended to define exported symbols should be of the form `from
# dagster.foo import X as X`.
# (2) All imports should target the module in which a symbol is actually defined, rather than a
# container module where it is imported.
```

Verbatim entry point (`python_modules/dagster/dagster/__main__.py:1-3`):

```python
from dagster._cli import main

main()
```

Top-level `dagster/` also ships `components/` (new component system: `Component`, `component_instance`, `scaffold_component`, `DefsFolderComponent`, `build_component_defs`, `load_defs`, `FunctionComponent`) (`python_modules/dagster/dagster/components/__init__.py:1-25`), `_config/` (`config_type.py`, `field.py`, `field_utils.py`, `pythonic_config/`), `_utils/`, `_grpc/`, `_daemon/`, `_api/`, and `dagster_tests/` mirrors (`components_tests`, `core_tests`, `cli_tests`, `definitions_tests`, `execution_tests`, `storage_tests`).

## CLI — the `dagster` command
`dagster/_cli/__init__.py` builds the group (`python_modules/dagster/dagster/_cli/__init__.py:18-50`):

```python
def create_dagster_cli():
    commands = {
        "api": api_cli,
        "job": job_cli,
        "run": run_cli,
        "instance": instance_cli,
        "schedule": schedule_cli,
        "sensor": sensor_cli,
        "asset": asset_cli,
        "debug": debug_cli,
        "project": project_cli,
        "dev": dev_command,
        "code-server": code_server_cli,
        "definitions": definitions_cli,
    }
ENV_PREFIX = "DAGSTER_CLI"
cli = create_dagster_cli()
def main():
    cli(auto_envvar_prefix=ENV_PREFIX)
```

| Subcommand module | File |
|---|---|
| `api` (code-server IPC, execution-plan snapshots) | `python_modules/dagster/dagster/_cli/api.py:1-30` |
| `job` (1008 lines, largest CLI module) | `python_modules/dagster/dagster/_cli/job.py` header listing |
| `dev` (local dev server, 413 lines) | `python_modules/dagster/dagster/_cli/dev.py` header listing |
| `asset` / `schedule` / `sensor` / `run` / `instance` / `project` / `debug` / `definitions` / `code-server` | `python_modules/dagster/dagster/_cli/asset.py`, `schedule.py`, `sensor.py`, `run.py`, `instance.py`, `project.py`, `debug.py`, `definitions.py`, `code_server.py` headers |
| Workspace target resolution (`PythonPointerOpts`, `workspace_opts_to_load_target`, `WORKSPACE_TARGET_WARNING`) | `python_modules/dagster/dagster/_cli/workspace/cli_target.py` header listing |

`_cli/api.py` wires `create_execution_plan` and `execute_plan_iterator` plus run-cancellation/metrics threads (`python_modules/dagster/dagster/_cli/api.py:24-30`).

## `_core/` — definitions, execution, storage, instance
`_core/` subarea sizes observed in the chunk: `definitions` 211 files, `storage` 156, `execution` 57, `instance` 19, plus `types`, `remote_representation`, `executor`, `snap`, `pipes`, `workspace`, `asset_graph_view`, `run_coordinator`, `launcher`, `scheduler`, `events`.

- Definitions aggregator imports `AssetSpec`, `AssetsDefinition`, `SourceAsset`, `CacheableAssetsDefinition`, `AssetGraph`, `JobDefinition`, `ExecutorDefinition`, `LoggerDefinition`, `MetadataValue`, schedules/sensors, and `RepositoryDefinition` (`python_modules/dagster/dagster/_core/definitions/definitions_class.py:10-40`).
- Execution entry imports `IJob`/`JobDefinition`, `ReconstructableJob`, `DagsterEvent`/`DagsterEventType`, `ExecutionPlan`, `KnownExecutionState`, `RetryMode`, `DagsterInstance`/`InstanceRef` (`python_modules/dagster/dagster/_core/execution/api.py:6-30`).
- Run model uses `@record`/`whitelist_for_serdes` `DagsterRun` with partition-subset types (`KeyRangesPartitionsSubset`, `TimeWindowPartitionsSubset`) and origin types (`JobPythonOrigin`, `RemoteJobOrigin`) (`python_modules/dagster/dagster/_core/storage/dagster_run.py:8-25`).
- Event-log base defines the abstract store over `AssetRecordsFilter`, `EventRecordsFilter`, `EventLogCursor`, `EventLogRecord` (`python_modules/dagster/dagster/_core/storage/event_log/base.py:1-25`).
- `instance/__init__.py` re-exports `DagsterInstance`, `InstanceRef`, `InstanceType`, `RUNLESS_JOB_NAME`/`RUNLESS_RUN_ID`, and the `DagsterInstanceOverrides` type alias (`python_modules/dagster/dagster/_core/instance/__init__.py:1-30`).
- Config types use `@whitelist_for_serdes class ConfigTypeKind` with `ANY`, `SCALAR`, `ENUM`, `SELECTOR`, `STRICT_SHAPE`, `PERMISSIVE_SHAPE` (`python_modules/dagster/dagster/_config/config_type.py:17-25`).
- Daemon loop (`dagster/_daemon/daemon.py`) imports `DagsterInstance`, `RemoteSensor`, `DagsterDaemonScheduler`, telemetry `DAEMON_ALIVE`, and `execute_backfill_iteration_loop` (`python_modules/dagster/dagster/_daemon/daemon.py:1-25`); gRPC server (`dagster/_grpc/server.py`) builds on `grpc`, `open_ipc_subprocess`, `DagsterLibraryRegistry`, and `DefsStateInfo` (`python_modules/dagster/dagster/_grpc/server.py:20-25`).

## `dagster-graphql/` — schema, fetchers, client
Package top level re-exports the client (`python_modules/dagster-graphql/dagster_graphql/__init__.py:1-14`):

```python
from dagster_graphql.client import (
    DagsterGraphQLClient as DagsterGraphQLClient,
    DagsterGraphQLClientError as DagsterGraphQLClientError,
    ...
)
DagsterLibraryRegistry.register("dagster-graphql", __version__)
```

| Area | Files in chunk |
|---|---|
| Schema roots (`query.py` over `graphene`, selectors, `BulkActionStatus`, `Permissions`) | `python_modules/dagster-graphql/dagster_graphql/schema/roots/query.py:1-24` |
| Domain fetchers | `implementation/fetch_assets.py:1-20`, plus `fetch_runs.py` (715 lines), `fetch_asset_checks.py`, `fetch_schedules.py`, `fetch_sensors.py`, `fetch_backfills.py`, `fetch_ticks.py`, `fetch_logs.py` headers |
| Execution | `implementation/execution/__init__.py`, `backfill.py`, `launch_execution.py`, `run_lifecycle.py`, `dynamic_partitions.py` headers |
| Client | `client/client.py` (478 lines), `client/query.py` (496 lines), `client/client_queries.py`, `client/utils.py` headers |
| Server CLI | `dagster_graphql/cli.py` header (`asyncio`, `urljoin`, …) (`python_modules/dagster-graphql/dagster_graphql/cli.py:1-10`) |

## `dagster-webserver/` and `dagit/`
`create_app_from_workspace_process_context` is the app factory with exact parameters (`python_modules/dagster-webserver/dagster_webserver/app.py:10-19`):

```python
def create_app_from_workspace_process_context(
    workspace_process_context: IWorkspaceProcessContext,
    path_prefix: str = "",
    live_data_poll_rate: int | None = None,
    **kwargs,
) -> Starlette:
```

- `webserver.py` defines `DagsterWebserver` over Starlette/Graphene (`create_schema`), compute-log managers, and `BaseWorkspaceRequestContext` (`python_modules/dagster-webserver/dagster_webserver/webserver.py:1-25`).
- `cli.py` launches via `uvicorn` with `WorkspaceOpts` / `workspace_opts_to_load_target` and telemetry (`START_DAGSTER_WEBSERVER`) (`python_modules/dagster-webserver/dagster_webserver/cli.py:1-24`); `graphql.py` (447 lines), `external_assets.py` (362 lines), `debug.py`, and `build_js.sh` (18 lines, copies the `js_modules/` build) round out the package.
- `dagit/` is a thin legacy shim: `__init__.py` registers `dagit` in `DagsterLibraryRegistry` and re-exports `__version__`, with `pyproject.toml`/`tox.ini` and one CLI test (`python_modules/dagit/dagit/__init__.py:1-6`).

## `dagster-pipes/`
Single-package protocol for external processes; `dagster_pipes/__init__.py` opens with stdlib imports (`argparse`, `base64`, `datetime`, `json`, `logging`, `os`, `subprocess`, `sys`, `tempfile`, `threading`, `time`, `traceback`, `warnings`, `zlib`) plus `ABC`/`abstractmethod`, `ExitStack`/`contextmanager`, and `Queue`/`Event`/`Thread` machinery (`python_modules/dagster-pipes/dagster_pipes/__init__.py:1-21`).

## `libraries/` — integrations and shared foundations
`libraries/` dominates the chunk by file count; largest integrations observed: `dagster-dbt` (585 files), `dagster-dg-cli` (380), `dagster-rest-resources` (171), `dagster-airlift` (164), `dagster-aws` (130), plus `dagster-gcp`, `dagster-azure`, `dagster-k8s`, `dagster-snowflake`, `dagstermill`, `dagster-shared` (70 files). `dagster-dbt` top level re-exports `dbt_assets`, `build_dbt_asset_specs`, asset-selection/schedule/group/metadata helpers, and the `DbtCloudClientResource` family (`python_modules/libraries/dagster-dbt/dagster_dbt/__init__.py:1-20`). `dagster-shared` holds the canonical `check`, `record` (`@record`, `ImportFrom`, `RECORD_MARKER_FIELD`), `serdes` (`whitelist_for_serdes`), `seven`, `cli` (`python_pointer_options`), and `libraries` (`DagsterLibraryRegistry`) helpers (`python_modules/libraries/dagster-shared/dagster_shared/check/__init__.py:1-7`, `python_modules/libraries/dagster-shared/dagster_shared/record/__init__.py:1-24`).

## `dagster-cloud/`, `dagster-test/`, `automation/`
- `dagster-cloud/` (242 files) holds the agent (`agent/dagster_cloud_agent.py`, 1399 lines), `api/dagster_cloud_api.py`, `instance/__init__.py` (722 lines), `pex/grpc/` server/manager/registry, anomaly detection, insights (BigQuery/Snowflake), and run-launcher/monitoring helpers (chunk header census + `dagster_cloud/agent/dagster_cloud_agent.py`, `dagster_cloud/instance/__init__.py` headers).
- `dagster-test/` (137 files) holds test fixtures/utilities under `dagster_test/` (111 files) plus `dagster_test_tests/`.
- `automation/` (149 files) holds two Click CLIs plus tooling: `dagster-dev` auto-discovers commands from `commands/` via `pkgutil.iter_modules` + `inspect.getmembers` for `click.Command`, with a generated `list` command showing options/arguments (`python_modules/automation/automation/dagster_dev/cli.py:60-99`); `dagster-docs` groups `ls | check | watch` with exact flags `--package/--all/--symbol/--changed` and `--verbose` (`python_modules/automation/DAGSTER_DOCS_CLI.md:28-65`); `ai-review-update` takes exact options `--title` (required), `--body` (required), `--commit-title`, `--auto-prepare`, `--from-context` and syncs PR title/body with the amended commit message (`python_modules/automation/automation/dagster_dev/commands/ai_review_update.py:1097-1117`); `monorepo-sync audit` takes `-s/--sync`, `-p/--property`, `-f/--format`, `--dagster-repo/--skills-repo/--internal-repo`, `--check` (`python_modules/automation/automation/dagster_dev/commands/monorepo_sync.py:2510-2561`); `bk-build-status` takes `BUILD_NUMBER?`, `--org` (default `dagster`), `--pipeline` (default `dagster-dagster`), `--json` (`python_modules/automation/automation/dagster_dev/commands/bk_build_status.py:1362-1369`); `serdes list/show/tree` inspects `_WHITELIST_MAP` with `--scan/--verbose/--detailed/--json/--html` (`python_modules/automation/automation/dagster_dev/commands/serdes.py:2632-2642`).

## Truncated files (not fully covered)
The chunk marks 863 file sections with `... (truncated, N more characters)` cut markers; content past each cut is not covered here. Affected sections include (representative, not exhaustive): `automation/dagster_dev/commands/ai_review_analyze.py`, `diff_summarizer.py`, `monorepo_sync.py`, `monorepo_sync/audit.py`, `monorepo_sync/config.py`, `dagster_docs/commands/check.py`, `exclude_lists.py`, `public_api_validator.py`, `validator.py`, `serdes/format_html.py`, `dagster/dagster/__init__.py`, `dagster/_cli/api.py`, `asset.py`, `dev.py`, `job.py`, `schedule.py`, `sensor.py`, `workspace/cli_target.py`, `dagster/_config/config_type.py`, `errors.py`, `field.py`, `field_utils.py`, plus most long `dagster/_core/`, `dagster-graphql/`, `libraries/`, and `dagster-cloud/` modules (863 sections total with truncation markers).

**Covers:** `python_modules/dagster/` (public API `__init__.py`, `__main__.py`, `_cli/`, `_config/`, `_core/definitions|execution|storage|instance|events|scheduler|launcher|remote_representation|executor|snap|pipes|workspace`, `_daemon/`, `_grpc/`, `_api/`, `components/`, `dagster_tests/`), `python_modules/dagster-graphql/` (`__init__.py`, `cli.py`, `client/`, `implementation/`, `schema/`), `python_modules/dagster-webserver/` (`app.py`, `webserver.py`, `cli.py`, `graphql.py`, `build_js.sh`), `python_modules/dagit/` (registry shim), `python_modules/dagster-pipes/` (external-process protocol), `python_modules/dagster-cloud/` (agent, api, instance, pex/grpc, insights), `python_modules/dagster-test/` (fixtures), `python_modules/libraries/` (`dagster-dbt`, `dagster-dg-cli`, `dagster-rest-resources`, `dagster-airlift`, `dagster-aws/gcp/azure/k8s/snowflake`, `dagstermill`, `dagster-shared`), `python_modules/automation/` (`dagster-dev` CLI + `ai-review-*`/`bk-*`/`gt-stack`/`monorepo-sync`/`serdes` commands, `dagster-docs` CLI, `docker/`, `serdes/`, `graphql/python_client/`)
