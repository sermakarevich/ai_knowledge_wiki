# Technical Analysis: dagster-io/dagster

**Repository:** https://github.com/dagster-io/dagster
**Version analyzed:** 1.13.26 (core) / 0.29.26 (libraries)
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview

Problem space: data teams maintain tables, datasets, ML models, and reports across local development, unit/integration tests, staging, and production, with lineage, observability, scheduling, and CI/CD. Task-centric orchestrators model DAGs of operators; drift between dev and prod, weak testability, and fragmented metadata increase failure cost.

How the repo addresses it: Dagster declares data assets as Python functions and runs them when out of date. Dependencies are function arguments (`continent_change_model(country_populations: pd.DataFrame)` in `README.md:61`, `continent_stats(country_populations: pd.DataFrame, continent_change_model: LinearRegression)` in `README.md:67`). The runtime resolves the asset graph, schedules/senses, launches runs, executes steps, and records events queryable via GraphQL and a React UI. It operates at every lifecycle stage (local, test, staging, production) (`README.md:81`).

Primary user: data engineer / platform engineer building and operating Python data pipelines, plus frontend/platform contributors maintaining the webserver, Helm deployment, and integration libraries. Install is `uv add dagster dagster-webserver dagster-dg-cli` with Python 3.9–3.14 (`README.md:91`, `README.md:89`).

Top-level layout is 14 macro components: `.buildkite/`, `.claude/`, `.github/`, `.tmp/`, `config/`, `docs/`, `examples/`, `helm/`, `integration_tests/`, `js_modules/`, `python_modules/`, `scripts/`, `ty/`, `top-level-files/` (`README.md:158`–`README.md:171`).

## 2. High-Level Architecture

```
 Definitions (Python: @asset, @job, @schedule, @sensor)
   │ defines asset graph + jobs + instigation
   ▼
 Code server / gRPC (`dagster api grpc`, `dagster code-server start`)
   │ serves Definitions snapshot via IPC
   ▼
 Control plane ──────────────────────────────────────► Web UI (Next.js `app-oss` + `ui-core`)
   │ DagsterInstance + daemon + GraphQL               │ Apollo / GraphQL queries
   │ scheduler / sensor / backfill / monitoring       │
   ▼                                                  ▼
 Launchers / Executors ──► Kubernetes jobs / Celery workers / Docker / local process
   │
   ▼
 Storage (Postgres run/event/schedule storage + compute-log backends + IO managers)
```

Data-flow narrative:

1. Author defines assets/jobs/resources/schedules/sensors in Python (`python_modules/dagster/dagster/_core/definitions/definitions_class.py:10-40`) and serves them from a code location (gRPC server in `python_modules/dagster/dagster/_grpc/server.py:20-25` or code server).
2. Webserver (`python_modules/dagster-webserver/dagster_webserver/app.py:10-19`, `python_modules/dagster-webserver/dagster_webserver/webserver.py:1-25`) loads the workspace, exposes GraphQL (`python_modules/dagster-graphql/dagster_graphql/schema/roots/query.py:1-24`) and serves the static Next.js export copied from `js_modules/app-oss/build.sh:6-20`.
3. Daemon (`python_modules/dagster/dagster/_daemon/daemon.py:1-25`) evaluates schedules/sensors (`always_run_schedule`, `always_on_sensor` pattern in `integration_tests/test_suites/daemon-test-suite/`), enqueues via `QueuedRunCoordinator`, and monitors runs.
4. Launcher/executor starts run workers (K8s jobs, Celery-K8s, Docker, in-process) using execution plans from `python_modules/dagster/dagster/_core/execution/api.py:6-30` and run model `python_modules/dagster/dagster/_core/storage/dagster_run.py:8-25`.
5. Steps emit events to event-log storage (`python_modules/dagster/dagster/_core/storage/event_log/base.py:1-25`), compute logs to configured backends (NoOp/S3/GCS/Azure/Local), and materializations to IO-managed stores (DuckDB, Snowflake, filesystem); UI polls via GraphQL fetchers (`implementation/fetch_assets.py:1-20`, `fetch_runs.py`, `fetch_schedules.py`, `fetch_sensors.py`).

Persistent state lives in: Postgres (`PostgresScheduleStorage`, `PostgresRunStorage`, `PostgresEventLogStorage` rendered by `helm/dagster/templates/configmap-instance.yaml`); `dagster.yaml` instance config; `$DAGSTER_HOME/logs/` backend telemetry; compute-log object stores (`AzureBlobComputeLogManager`, S3, GCS, local `/tmp/cool` pattern); asset materializations in external warehouses/lakes via IO managers (`DuckDBPandasIOManager`, `FilesystemIOManager`, `Snowflake`); Buildkite/K8s test Postgres (`postgresql://test:test@localhost:<port>/test` in `integration_tests/python_modules/dagster-k8s-test-infra/cluster.py:57-68`).

## 3. The Asset and Definitions Graph

Representation: Python functions decorated with `@dg.asset` returning dataframes/models; arguments denote upstream dependencies. Composition root is `Definitions(assets=..., schedules=..., sensors=..., jobs=...)` (e.g. `examples/assets_dbt_python/assets_dbt_python/definitions.py:37-57`, `examples/airlift-migration-tutorial/tutorial_example/dagster_defs/definitions.py:1-6`). New component system adds `Component`, `component_instance`, `scaffold_component`, `DefsFolderComponent`, `build_component_defs`, `load_defs`, `FunctionComponent` (`python_modules/dagster/dagster/components/__init__.py:1-25`).

Named kinds/types with file:line:

- `AssetSpec`, `AssetsDefinition`, `SourceAsset`, `CacheableAssetsDefinition`, `AssetGraph` (`python_modules/dagster/dagster/_core/definitions/definitions_class.py:10-40`)
- `JobDefinition`, `ExecutorDefinition`, `LoggerDefinition`, `RepositoryDefinition`, `MetadataValue` (same)
- `DagsterRun` (`@record`/`whitelist_for_serdes` with `KeyRangesPartitionsSubset`, `TimeWindowPartitionsSubset`, `JobPythonOrigin`, `RemoteJobOrigin`) (`python_modules/dagster/dagster/_core/storage/dagster_run.py:8-25`)
- `ConfigTypeKind` with `ANY`, `SCALAR`, `ENUM`, `SELECTOR`, `STRICT_SHAPE`, `PERMISSIVE_SHAPE` (`python_modules/dagster/dagster/_config/config_type.py:17-25`)
- `DagsterInstance`, `InstanceRef`, `InstanceType`, `RUNLESS_JOB_NAME`/`RUNLESS_RUN_ID` (`python_modules/dagster/dagster/_core/instance/__init__.py:1-30`)
- GraphQL domain types via `graphene` schema roots and `BulkActionStatus`, `Permissions` (`python_modules/dagster-graphql/dagster_graphql/schema/roots/query.py:1-24`)
- Pipes external-process protocol (`python_modules/dagster-pipes/dagster_pipes/__init__.py:1-21`)

Key queries: GraphQL fetchers per domain (`implementation/fetch_assets.py:1-20`, `fetch_runs.py`, `fetch_asset_checks.py`, `fetch_schedules.py`, `fetch_sensors.py`, `fetch_backfills.py`, `fetch_ticks.py`, `fetch_logs.py`); UI codegen from `schema.graphql` to `types.ts`/`builders.ts`/`*.types.ts` (`js_modules/ui-core/codegen.ts:5-34`). Verbatim public-API contract (`python_modules/dagster/dagster/__init__.py:7-16`):

```python
# This file defines dagster's public API. Imports need to be structured/formatted so as to to ensure
# that the broadest possible set of static analyzers understand Dagster's public API as intended.
# (1) All imports in this module intended to define exported symbols should be of the form `from
# dagster.foo import X as X`.
# (2) All imports should target the module in which a symbol is actually defined, rather than a
# container module where it is imported.
```

## 4. LLM / External Service Integration

Core orchestration calls no LLM/API. All model and SaaS calls are optional integration libraries or operational telemetry.

- Providers (optional libraries): `dagster-openai`, `dagster-anthropic`, `dagster-gemini`, `dagster-chroma`, `dagster-qdrant`, `dagster-weaviate` (enrolled in `ty/master/pyproject.toml:239`), plus example `with_openai`, `snowflake_cortex`, `project_dspy`, `project_llm_fine_tune`, W&B (`with_wandb/with_wandb/definitions.py:14-32` with `WANDB_ENTITY`/`WANDB_PROJECT`/`WANDB_API_KEY`). Data/warehouse providers: Snowflake, BigQuery, Databricks, DuckDB, Spark, dbt (`dagster-dbt`), Airbyte, Sling, Great Expectations, dbt Cloud (`DbtCloudClientResource` in `python_modules/libraries/dagster-dbt/dagster_dbt/__init__.py:1-20`).
- Required vs optional calls: no LLM call required to define, schedule, launch, or observe runs. Integration calls execute only if user code instantiates the resource (e.g. `DbtCliResource`, `DuckDBPandasIOManager`). Docs search uses Algolia only on Vercel production, else lunr (`docs/docusaurus.config.ts:68-90`); docs Ask-AI `scoutos` plugin injects `<co-pilot copilot_id="dagster">` (`docs/src/plugins/scoutos/index.js:20-60`).
- Env vars: `WANDB_ENTITY`, `WANDB_PROJECT`, `WANDB_API_KEY` (W&B example); `AWS_ACCOUNT_ID`/`AWS_ACCESS_KEY_ID`/`AWS_SECRET_ACCESS_KEY` (k8s live tests, `integration_tests` README); `TEST_AZURE_CLIENT_ID`/`TEST_AZURE_CLIENT_SECRET`/`TEST_AZURE_TENANT_ID` (`integration_tests/test_suites/dagster-azure-live-tests/conftest.py:4820-4997`); `ALGOLIA_APP_ID`, `ALGOLIA_API_KEY`, `ALGOLIA_INDEX_NAME` (docs prod search); `ELEMENTL_DEVTOOLS_PAT` (changelog fetch, Copybara gate); `DAGSTER_CLI_API_GRPC_CONTAINER_CONTEXT`/`DAGSTER_CONTAINER_CONTEXT` (Helm user deployments); `BUILDKITE` (CI detection in `integration_utils.py:685-693`).

## 5. The Define-Schedule-Launch-Execute-Observe Loop

1. Define assets and assemble definitions — `load_assets_from_modules()` + `Definitions()` in `examples/assets_dbt_python/assets_dbt_python/definitions.py:1-15`; empty starter `defs = dg.Definitions()` in `examples/airlift-migration-tutorial/tutorial_example/dagster_defs/definitions.py:1-6`; component autoload under `defs/` in `examples/quickstart_etl/README.md:24-49`.
2. Attach instigation — `ScheduleDefinition(job=everything_job, cron_schedule="@weekly")` and `@daily` variant in `examples/assets_dbt_python/assets_dbt_python/definitions.py:34-38`; `build_sensor_for_freshness_checks()` in `examples/assets_dbt_python/assets_dbt_python/definitions.py:1-15`; `release_sensor.py` pattern in `examples/assets_dynamic_partitions/`; Airlift staged `observe_complete.py:28-52`, `observe_with_deps.py:23-25`, `executable_and_da.py:35-54`.
3. Serve code locations — `dagster api grpc -h 0.0.0.0 -p 8090 -f ${USER_CODE_DEFINITIONS_FILE}` and `dagster-webserver -h 0.0.0.0 -p 3000 -w workspace.yaml` in backcompat `docker-compose.yml:2324-2415`; Helm per-deployment `dagster api grpc` or `dagster code-server start` in `helm/dagster/charts/dagster-user-deployments/templates/deployment-user.yaml`; local `dagster dev -m <defs> -p 3000` in Airlift `Makefile:8-12`.
4. Schedule/sense and enqueue — `DagsterDaemonScheduler` vs `CustomScheduler` branch and `QueuedRunCoordinator` vs `CustomRunCoordinator` in `helm/dagster/templates/configmap-instance.yaml`; daemon loop in `python_modules/dagster/dagster/_daemon/daemon.py:1-25`; `dagster-daemon run` harness in `integration_tests/test_suites/daemon-test-suite/utils.py:7-18`.
5. Launch and execute — `create_execution_plan` + `execute_plan_iterator` in `python_modules/dagster/dagster/_cli/api.py:24-30`; execution API imports in `python_modules/dagster/dagster/_core/execution/api.py:6-30`; GraphQL `launchRun(selector, runConfigData)` / `terminateRun(runId)` / `runsOrError(cursor, limit, filter)` documented in `docs/docs/api/graphql/index.md:2138-2351`; K8s/Celery launch asserted via `launch_run_over_graphql` in `integration_tests/python_modules/dagster-k8s-test-infra/integration_utils.py:721-936`.
6. Observe and iterate — fetchers `fetch_assets.py:1-20` / `fetch_runs.py` / `fetch_logs.py` back `AssetView`, `RunTimeline`, `GanttChart`, `AssetGraphExplorer`; freshness `AutomationCondition.eager()` + `AutomationConditionSensorDefinition` in `examples/airlift-federation-tutorial/airlift_federation_tutorial/dagster_defs/stages/executable_and_da.py:35-54`; compute-log assertion of 10 stdout + 10 stderr lines in `integration_tests/test_suites/dagster-azure-live-tests/test_compute_log_manager.py:5084-5247`.

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `python_modules/dagster/dagster/__init__.py` | 769 | Public API surface with redundant-alias import contract |
| `python_modules/dagster/dagster/__main__.py` | 3 | `dagster` entry shim (`from dagster._cli import main; main()`) |
| `python_modules/dagster/dagster/_cli/__init__.py` | ~50 | Click group with 12 subcommands, `ENV_PREFIX=DAGSTER_CLI` |
| `python_modules/dagster/dagster/_core/definitions/definitions_class.py` | ~40 imports | Aggregates AssetSpec/AssetsDefinition/AssetGraph/Job/Schedule/Sensor |
| `python_modules/dagster/dagster/_core/execution/api.py` | ~30 imports | Execution entry (Job, ExecutionPlan, events, instance refs) |
| `python_modules/dagster/dagster/_core/storage/dagster_run.py` | ~25 header | `@record` run model with partition/origin types |
| `python_modules/dagster/dagster/_core/storage/event_log/base.py` | ~25 header | Abstract event-log store (filters, cursors, records) |
| `python_modules/dagster/dagster/_daemon/daemon.py` | ~25 header | Daemon loop (scheduler, sensors, telemetry, backfills) |
| `python_modules/dagster-graphql/dagster_graphql/schema/roots/query.py` | ~24 header | Graphene root query schema |
| `python_modules/dagster-webserver/dagster_webserver/app.py` | ~28 | `create_app_from_workspace_process_context()` Starlette factory |
| `python_modules/dagster-pipes/dagster_pipes/__init__.py` | ~21 header | External-process protocol stdlib/queue/thread setup |
| `python_modules/libraries/dagster-shared/dagster_shared/check/__init__.py` | ~7 | Canonical `check` implementation re-exported by `_check` shim |
| `js_modules/app-oss/src/App.tsx` | ~55 | Apollo links, Recoil/AppProvider mount, polling config |
| `js_modules/ui-core/codegen.ts` | ~34 | GraphQL codegen (schema.graphql to types/builders/client.json) |
| `helm/dagster/templates/configmap-instance.yaml` | large | Renders dagster.yaml (scheduler/launcher/storage/retention) |
| `helm/dagster/values.yaml` | large | Full Helm values surface for webserver/daemon/compute-logs |
| `scripts/generate_graphql.py` | ~1634 | Regenerates OSS/Cloud GraphQL SDL, types, permissions |
| `docs/sphinx/conf.py` | ~130 | Sphinx-to-MDX API pipeline (autodoc, napoleon, mocks) |
| `.buildkite/buildkite-shared/buildkite_shared/context.py` | large | CI context, branch taxonomy, change detection |
| `examples/assets_dbt_python/assets_dbt_python/definitions.py` | ~57 | Canonical dbt+DuckDB assets+schedules+sensors wiring |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `dagster` / `dagster-webserver` / `dagster-dg-cli` | PyPI (no pin in README install) | Runtime, UI server, `dg` CLI |
| `python` | `>=3.9,<3.15` / officially `3.9 through 3.14` | Interpreter support floor/ceiling |
| `AvailablePythonVersion` matrix | `3.10`, `3.11`, `3.12`, `3.13`, `3.14` | Buildkite pytest matrix |
| `ruff` | `required-version = "0.16.2"` | Lint/format gate (`config/ruff.toml:37`) |
| `pydantic` | `pydantic>=2` | Helm values schema (`helm/dagster/schema/pyproject.toml`) |
| `click` | (unpinned in schema package) | `dagster-helm`, `create_dagster_package`, CLIs |
| `postgresql` (Helm) | `8.1.0` | Bitnami subchart pin |
| `rabbitmq` (Helm) | `6.16.3` | Celery broker subchart pin |
| `redis` (Helm) | `12.7.4` | Celery backend subchart pin |
| `kubernetes` | `>= 1.18.0-0` | `kubeVersion` floor for chart |
| `next` | `^15.5.15` | OSS Next.js static-export shell |
| `react` | `^18.3.1` | UI runtime |
| `yarn` | `yarn@4.12.0` | JS package manager |
| `node` | `>=20.x` | JS engines floor |
| `docusaurus` | `^3.9.2` | Docs site generator |
| `sqlalchemy` (ty/master) | `sqlalchemy>=2,<2.1` | Typed storage layer pin |
| `apache-airflow` (ty/airflow) | `apache-airflow>=2.11.2`, `apache-airflow-providers-fab>=1.5.4` | CVE-floor for airflow env |
| `werkzeug` (ty/airflow) | `werkzeug>=3.0.6` | CVE floor |
| `tox-uv` | `tox-uv>=1.16` | Test env runner |

## 8. CLI / Usage Surface

Entry points: `dagster` (Click group), `dagster-webserver` (uvicorn Starlette), `dg` (`dagster-dg-cli` scaffolding/check), `dagster-graphql` CLI, `dagster-dev` (automation), `dagster-docs` (`ls|check|watch`), `dagster-helm schema show|apply`, `dagster-daemon run`, `dagster api grpc`, `dagster code-server start`.

| `dagster` subcommand | Module | Purpose |
|---|---|---|
| `api` | `python_modules/dagster/dagster/_cli/api.py:1-30` | Code-server IPC, execution-plan snapshots |
| `job` | `python_modules/dagster/dagster/_cli/job.py` | Job launch/inspect (largest CLI module, 1008 lines) |
| `run` | `.../_cli/run.py` | Run lifecycle |
| `instance` | `.../_cli/instance.py` | Instance info/migrate |
| `schedule` / `sensor` | `.../_cli/schedule.py`, `sensor.py` | Instigation control |
| `asset` | `.../_cli/asset.py` | Asset materialization |
| `debug` / `definitions` | `.../_cli/debug.py`, `definitions.py` | Debug/validate definitions |
| `project` | `.../_cli/project.py` | Project scaffolding |
| `dev` | `.../_cli/dev.py` | Local dev server (413 lines) |
| `code-server` | `.../_cli/code_server.py` | Code-location server |
| `dev`, `docs`, `helm`, `integration` | `.buildkite/.../steps/*.py` | CI pipeline builders (not user CLI) |

| Env var | Default / meaning |
|---|---|
| `DAGSTER_CLI` | Auto-envvar prefix for `dagster` Click group (`_cli/__init__.py:45-50`) |
| `DAGSTER_HOME` | Instance home; logs under `$DAGSTER_HOME/logs/`; Helm `DAGSTER_HOME=/opt/dagster/dagster_home` |
| `DAGSTER_GIT_REPO_DIR` | Required repo root for scripts/benchmarks and agent log fetches |
| `DAGSTER_URL` | `http://localhost:3000` in Airlift Makefiles |
| `DAGSTER_DEPLOYMENT` | `local`/`staging`/`production` resource switch (`development_to_production`) |
| `BUILDKITE` | Presence detection (`IS_BUILDKITE`) for image/policy branches |
| `CI_DISABLE_INTEGRATION_TESTS` | Skips `integration`-marked pytest |
| `UV_EXCLUDE_NEWER` | `48h` (Aikido PyPI block workaround) |
| `ELEMENTL_DEVTOOLS_PAT` | Token for changelog fetch / Copybara gate |
| `BENCHMARK_DG_PERF_<STEP>` | Per-step perf threshold override |
| `TELEMETRY_ENABLED` / `telemetry.enabled` | OSS telemetry gate (`telemetry: {enabled: false}` in `dagster.yaml` opts out) |
| `NEXT_PUBLIC_BACKEND_ORIGIN` | `http://127.0.0.1:3333` dev webapp backend |

| Config file | Key fields |
|---|---|
| `dagster.yaml` (instance) | `scheduler.type`, `runLauncher.type`, `runCoordinator.type`, `computeLogManager.type`, `concurrency`, `retention`, `run_monitoring`, `run_retries`, sensor/schedule/backfill threads |
| `workspace.yaml` | `grpc_server: {host, port, location_name}` or `servers: [{host, port, name}]` |
| `helm/dagster/values.yaml` | `dagsterWebserver`, `dagster-user-deployments`, `postgresql`, `rabbitmq`, `redis`, `runLauncher`, `scheduler`, `computeLogManager`, `ingress`, `retention`, `concurrency` |
| `config/ruff.toml` | `target-version="py310"`, `line-length=100`, preview/select/ignore/banned-API sets |
| `docs/docusaurus.config.ts` | `BASE_URL='/docs/'`, `onBrokenLinks/Anchors='throw'`, Algolia vs lunr, navbar/sidebars |

## 9. Extensibility Points

- New asset/job: add `@dg.asset`/`@multi_asset` function + `Definitions()`; extend `python_modules/dagster/dagster/_core/definitions/` (`AssetSpec`, `AssetsDefinition`, `AssetGraph`).
- New integration library: scaffold via `scripts/create_dagster_package.py --name dagster-<x>` (templates in `scripts/templates_create_dagster_package/`); implement under `python_modules/libraries/dagster-<x>/`; register via `DagsterLibraryRegistry.register()`.
- New resource/IO manager: subclass `ConfigurableResource` (e.g. `DuckDBPandasIOManager`, `FilesystemIOManager`, `DbtCliResource`, `wandb_resource`); wire per-deployment via `DAGSTER_DEPLOYMENT` switch.
- New schedule/sensor: `ScheduleDefinition`/`SensorDefinition`/`AutomationConditionSensorDefinition`; daemon picks up via `dagster/_daemon/daemon.py`.
- New launcher/executor: implement `RunLauncher`/`ExecutorDefinition` (e.g. `K8sRunLauncher`, `CeleryK8sRunLauncher`); configure via `dagster.yaml` + Helm `runLauncher.type`.
- New storage backend: extend `EventLogStorage`/`RunStorage`/`ScheduleStorage` base in `dagster/_core/storage/`; enforce MySQL compat via `scripts/check_schemas.py`.
- New GraphQL surface: extend `dagster-graphql/schema/` + fetchers `implementation/fetch_*.py`; regenerate UI with `scripts/generate_graphql.py` then `just generate-graphql`.
- New UI view: add route/component under `js_modules/ui-core/src/` (e.g. `asset-graph/`, `runs/`, `launchpad/`); share via `ui-components` design system; respect `no-oss-imports`/`no-apollo-client` ESLint rules.
- New Helm capability: extend Pydantic subschema in `helm/dagster/schema/charts/dagster/subschema/*.py` + template in `helm/dagster/templates/`; run `dagster-helm schema apply` and `schema_tests/` via `HelmTemplate`.
- New docs section: add MDX under `docs/docs/` + sidebar entry in `docs/sidebars.ts`; use `<CodeExample path>` / `<PyObject>` components; validate with `uv run scripts/check-frontmatter.py`.

## 10. Limitations and Gotchas

- **Airflow/SQLAlchemy split forces two typecheck envs.** Airflow 2.x needs `sqlalchemy<2` while the rest needs `>=2`; `ty/airflow` and `ty/master` partition the tree and `docs_snippets[full]` cannot join `master` (`ty/airflow/pyproject.toml:19`, `ty/master/pyproject.toml:357`). Adding an airflow-dependent package to the wrong env breaks resolution.
- **DB schema has MySQL-only traps.** Bare unbounded `db.String`, `db.Text` with `unique=True`, and `CURRENT_TIMESTAMP` defaults are rejected by `scripts/check_schemas.py:527-576`. Postgres/SQLite tests pass but Helm/Postgres/MySQL deploys fail without `MySQLCompatibilityTypes.UniqueText` or `get_sql_current_timestamp()`.
- **Docs API pages are generated, not source.** `docs/api/**/*.mdx` comes from Sphinx RST + Python docstrings via `scripts/build-api-docs.sh`; editing MDX directly is overwritten. Must rerun `yarn build-api-docs` after docstring changes (`docs/README.md:324`).
- **Helm user deployments fail on replica misuse.** `codeServerArgs` with `replicaCount > 1` triggers template `fail()` in `deployment-user.yaml`. Use `dagsterApiGrpcArgs` for scaled gRPC or keep code-server at 1 replica.
- **Import/lint conventions are strict.** `config/ruff.toml` bans all relative imports (`TID252`), bans `yaml.safe_load`/`yaml.load` (use `dagster_shared.yaml_utils.safe_load_yaml`), bans `print` (`T20`), and requires absolute `from dagster.foo import X as X` public imports. `just ruff` must run after every Python edit.
- **Scratch `.tmp/` is unauthenticated noise.** Captured `.tmp/*.txt` are identical Buildkite `{"message": "Authentication required..."}` payloads (`.tmp/broken_api_tests_log.txt:1-4`). They carry no code and fail any log-driven automation without a token.

## 11. How It Compares to Alternatives

- **Apache Airflow (airflow.apache.org):** task/DAG-centric with operator library and mature scheduler. Dagster inverts to asset-centric (declare outputs, infer dependencies) with stronger lineage/testability; Airlift (`peer/observe/migrate`) exists specifically to migrate Airflow DAGs (`rebuild_customers_list`) rather than co-exist.
- **Prefect (prefect.io):** Pythonic task/flow orchestration with lightweight deployment. Dagster adds declarative asset graph, asset checks/freshness sensors, and integrated catalog/observability control plane; heavier instance/Postgres/daemon footprint versus Prefect's agent model.
- **dbt (getdbt.com):** SQL transformation layer with tests/docs. Dagster orchestrates dbt as one asset type (`dagster-dbt`, `DbtCliResource`, `dbt_assets`) alongside Python/Spark/ML assets, schedules, and cross-tool lineage, rather than replacing SQL modeling.
- **Mage / Kedro / Flyte:** Mage offers notebook-style hybrid pipelines; Kedro offers opinionated project structure; Flyte offers Kubernetes-native workflow scale. Dagster positions as multi-tenant multi-tool orchestration engine plus unified control plane (observability, diagnostics, cataloging, lineage) (`README.md:105`, `README.md:111`, `README.md:117`), at the cost of monorepo complexity (863 truncated module sections, 1270-file docs-snippet corpus, kind/Helm integration-test harness).

Positioning sentence: Dagster trades minimal single-file orchestrator simplicity for an asset-graph control plane that unifies Python, dbt, Spark, and Airflow estates under one definitions/schedule/observe loop with production-grade K8s/Helm deployment.

## Appendix: Selected Code Snippets

1. Public CLI entry shim (`python_modules/dagster/dagster/__main__.py:1-3`):

```python
from dagster._cli import main

main()
```

2. Webserver app factory signature (`python_modules/dagster-webserver/dagster_webserver/app.py:10-19`):

```python
def create_app_from_workspace_process_context(
    workspace_process_context: IWorkspaceProcessContext,
    path_prefix: str = "",
    live_data_poll_rate: int | None = None,
    **kwargs,
) -> Starlette:
```

3. Starter empty definitions for Airlift tutorial (`examples/airlift-migration-tutorial/tutorial_example/dagster_defs/definitions.py:1-6`):

```python
import dagster as dg

defs = dg.Definitions()

# Use this empty file to follow along with the tutorial
```

4. Federated executable asset triggering remote Airflow (`examples/airlift-federation-tutorial/airlift_federation_tutorial/dagster_defs/stages/executable_and_da.py:35-54`):

```python
@multi_asset(specs=[customer_metrics_dag_asset])
def run_customer_metrics() -> MaterializeResult:
    run_id = metrics_airflow_instance.trigger_dag("customer_metrics")
    metrics_airflow_instance.wait_for_run_completion("customer_metrics", run_id)
    if metrics_airflow_instance.get_run_state("customer_metrics", run_id) == "success":
        return MaterializeResult(asset_key=customer_metrics_dag_asset.key)
    else:
        raise Exception("Dag run failed.")
```
