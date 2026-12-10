> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` directory is a collection of small, runnable end-to-end Dagster projects that demonstrate assets, jobs, schedules/sensors, integrations (dbt, Airflow/Airlift, Spark, W&B, OpenAI), and deployment targets.
## Key points
- `examples/README.md:3` states the directory "contains some example projects that showcase how Dagster is used in some small projects", with some actively maintained and some tagged `UNMAINTAINED`, and points at the larger `dagster-open-platform` project (`examples/README.md:7`).
- The chunk covers 2297 source files, dominated by `examples/docs_snippets` (1270 files) and `examples/docs_projects` (303 files), plus ~36 smaller runnable projects (`examples/airlift-*`, `examples/assets_*`, `examples/deploy_*`, `examples/with_*`, `examples/project_*`, `examples/quickstart_etl`, and others).
- The Airlift tutorials demonstrate Airflow-to-Dagster migration paths: `airlift-migration-tutorial/README.md:3-5` describes peer/observe/migrate stages for one DAG (`rebuild_customers_list`), while `airlift-federation-tutorial/README.md:5` unifies two Airflow instances (`warehouse` on `:8081`, `metrics` on `:8082`) under Dagster as a single control plane with federated execution.
- Asset/integration demos follow a repeated `definitions.py` + `assets/` + IO-manager/resource + schedule/sensor shape, e.g. `assets_dbt_python` wires `DuckDBPandasIOManager`, `FilesystemIOManager`, and `DbtCliResource` into `Definitions(assets=..., schedules=[@weekly, @daily], sensors=[freshness_check_sensor])` (`examples/assets_dbt_python/assets_dbt_python/definitions.py:37-57`).
- Deployment examples are config-first: `deploy_docker` ships `Dockerfile_dagster`, `Dockerfile_user_code`, `dagster.yaml`, `docker-compose.yml`, and `workspace.yaml`, while `deploy_ecs` adds Terraform under `terraform/dagster-deployment/` and `terraform/dagster-code-location/` plus `dagster_cloud.yaml`-style code-location configs.
- `docs_snippets/README.md:4-6` states that directory "contains code referenced in Dagster docs" and "exists only to enable testing docs snippets/examples in CI, and should not be installed otherwise", with snippet tests in `docs_snippets_tests/` and `tox -e all` as the full test entrypoint (`examples/docs_snippets/README.md:47-50`).
- Repo-level `examples/pyproject.toml:4-6` makes each example package first-party for Ruff via `extend = "../pyproject.toml"`, and loosens lint for illustrative code with `extend-ignore = ["TID251", "TID252"]` so snippets may call `yaml.safe_load`/`yaml.load` directly (`examples/pyproject.toml:13-16`).
---
## Scope and layout
The top-level contract is minimal:

```
# Examples                                          # examples/README.md:1
This directory contains some example projects that showcase how Dagster is used in some small projects.  # examples/README.md:3
```

| Project group | Directories (all under `examples/`) | What it demonstrates |
|---|---|---|
| Airlift (Airflow) | `airlift-migration-tutorial/`, `airlift-federation-tutorial/`, `airlift-mwaa-example/` | Peer → observe → migrate; two-instance federation; MWAA variant |
| Asset stacks | `assets_dbt_python/`, `assets_modern_data_stack/`, `assets_dynamic_partitions/`, `assets_pandas_pyspark/`, `assets_pandas_type_metadata/`, `assets_smoke_test/` | dbt+DuckDB+ML, Airbyte+dbt, dynamic partitions, Spark/pandas, type-metadata IO managers |
| Quality/dev-flow | `data-quality-patterns/`, `development_to_production/`, `ingestion-patterns/` | Asset checks, env-swappable resources, poll/pull/push ingestion |
| Quickstarts | `quickstart_etl/`, `tutorial_notebook_assets/` | HackerNews ETL (`topstory_ids` → `topstories` → `most_frequent_words`), notebook assets |
| Full projects | `project_fully_featured/`, `project_multi_tenant/`, `project_analytics/`, `project_databricks_and_snowflake/` | Multi-asset, multi-tenant, analytics, Databricks/Snowflake medallion |
| Deploy | `deploy_docker/`, `deploy_ecs/`, `deploy_k8s/` (+ `from_source/` variants) | Docker Compose, ECS+Terraform, K8s |
| Integrations | `with_wandb/`, `with_openai/`, `with_pyspark*/`, `with_great_expectations/`, `snowflake_cortex/`, `starlift-demo/`, `google_drive_factory/`, `feature_graph_backed_assets/` | Vendor-specific assets/ops/jobs |
| Docs corpus | `docs_snippets/` (1270 files), `docs_projects/` (303 files) | Every docs code reference + full docs-backed projects, CI-tested |
| Experimental | `experimental/` (e.g. `assets_yaml_dsl/`) | YAML/DSL asset experiments |
| Root config | `examples/pyproject.toml`, `examples/temp_pins.txt` | Shared Ruff base + pinned refs |

**Covers:** `examples/README.md`, `examples/pyproject.toml`, `examples/temp_pins.txt`

## Airlift tutorials
`airlift-migration-tutorial/README.md:3` says the repo "demonstrates how to migrate an Airflow DAG to Dagster using the `dagster-airlift` package" through "peer, observe, and migrate" stages for DAG `rebuild_customers_list`:

```
tutorial_example
├── shared: Contains shared Python & SQL code used Airflow and proxied Dagster code  # examples/airlift-migration-tutorial/README.md:12
├── dagster_defs: Contains Dagster definitions                                        # examples/airlift-migration-tutorial/README.md:14
│   ├── stages: Contains reference implementations of each stage of the migration process
│   ├── definitions.py: Empty starter file for following along with the tutorial
├── airflow_dags: Contains the Airflow DAG and associated files
```

The starter definitions file is intentionally empty (`examples/airlift-migration-tutorial/tutorial_example/dagster_defs/definitions.py:1-6`, same shape in the federation tutorial):

```python
import dagster as dg

defs = dg.Definitions()

# Use this empty file to follow along with the tutorial
```

`airlift-federation-tutorial/README.md:5` extends the pattern to two Airflow instances unified "as a single control plane, and then federate execution between those Airflow instances":

```
airlift_federation_tutorial
├── constants.py: Contains constant values used throughout both Airflow and Dagster  # examples/airlift-federation-tutorial/README.md:12
├── dagster_defs: Contains Dagster definitions
│   ├── definitions.py: Empty starter file for following along with the tutorial
│   └── stages: Contains reference implementations for each stage of the migration process.
├── metrics_airflow_dags: Contains the Airflow DAGs for the "downstream" airflow instance
└── warehouse_airflow_dags: Contains the Airflow DAGs for the "upstream" airflow instance
```

Shared constants pin the DuckDB-backed warehouse (`examples/airlift-federation-tutorial/airlift_federation_tutorial/constants.py:4-13`):

```python
FEDERATION_TUTORIAL_ROOT_DIR = Path(__file__).parent.parent
DUCKDB_PATH = FEDERATION_TUTORIAL_ROOT_DIR / "federation_tutorial.db"
CUSTOMERS_CSV_PATH = FEDERATION_TUTORIAL_ROOT_DIR / "raw_customers.csv"
CUSTOMERS_COLS = ["id", "first_name", "last_name"]
CUSTOMERS_SCHEMA = "raw_data"
CUSTOMERS_DB_NAME = "federation_tutorial"
METRICS_SCHEMA = "metrics"
METRICS_TABLE_NAME = "customer_count"
```

The staged `dagster_defs` progress from observation to federated execution. `observe_complete.py` loads both DAGs as asset specs and polls each instance (`examples/airlift-federation-tutorial/airlift_federation_tutorial/dagster_defs/stages/observe_complete.py:28-52`); `observe_with_deps.py` adds `deps=[load_customers_dag_asset]` via `.replace_attributes(...)` (`examples/airlift-federation-tutorial/airlift_federation_tutorial/dagster_defs/stages/observe_with_deps.py:23-25`); `executable_and_da.py` turns the downstream spec into a `@multi_asset` that triggers/waits on the remote DAG and adds `AutomationCondition.eager()` plus an `AutomationConditionSensorDefinition(name="automation_sensor", target="*", default_status=RUNNING, minimum_interval_seconds=1)` (`examples/airlift-federation-tutorial/airlift_federation_tutorial/dagster_defs/stages/executable_and_da.py:35-54`):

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

Both tutorials ship `Makefile` targets `airflow_setup`, `airflow_run`/`warehouse_airflow_run`+`metrics_airflow_run`, `dagster_run` (`dagster dev -m <defs> -p 3000`), `clean`, and `wipe`, with `DAGSTER_HOME`, `AIRFLOW_HOME`/`WAREHOUSE_AIRFLOW_HOME`/`METRICS_AIRFLOW_HOME`, and `DAGSTER_URL=http://localhost:3000` exported (`examples/airlift-migration-tutorial/Makefile:8-12`, `examples/airlift-federation-tutorial/Makefile:8-13`).

**Covers:** `examples/airlift-migration-tutorial/`, `examples/airlift-federation-tutorial/`, `examples/airlift-mwaa-example/`

## Asset and integration demos
`assets_dbt_python` is the canonical dbt+Python shape (`examples/assets_dbt_python/assets_dbt_python/definitions.py:1-15`):

```python
raw_data_assets = load_assets_from_modules([raw_data], group_name="raw_data", key_prefix=["duckdb", "raw_data"])
forecasting_assets = load_assets_from_modules([forecasting], group_name="forecasting")
all_assets_checks = [*forecasting.forecasting_freshness_checks]
freshness_check_sensor = build_sensor_for_freshness_checks(freshness_checks=all_assets_checks)
everything_job = define_asset_job("everything_everywhere_job", selection="*")
forecast_job = define_asset_job("refresh_forecast_model_job", selection="*order_forecast_model")
```

| Resource key | Class | Config |
|---|---|---|
| `io_manager` | `DuckDBPandasIOManager` | `database=os.path.join(dbt_project.project_dir, "example.duckdb")` |
| `model_io_manager` | `FilesystemIOManager` | default |
| `dbt` | `DbtCliResource` | `project_dir=dbt_project` (`DbtProject` with `project_dir` + `packaged_project_dir`, `prepare_if_dev()`) |

Schedules are `ScheduleDefinition(job=everything_job, cron_schedule="@weekly")` and `ScheduleDefinition(job=forecast_job, cron_schedule="@daily")` (`examples/assets_dbt_python/assets_dbt_python/definitions.py:34-38`).

Other demos reuse the same skeleton with different backends: `development_to_production` swaps `hn_client` + `snowflake_io_manager` per `DAGSTER_DEPLOYMENT` in `{"local", "staging", "production"}` with `database` in `{"LOCAL", "STAGING", "PRODUCTION"}` (`examples/development_to_production/development_to_production/definitions.py:9-47`); its `items` asset uses `config_schema={"N": int}`, `required_resource_keys={"hn_client"}`, `io_manager_key="snowflake_io_manager"` (`examples/development_to_production/development_to_production/assets/hacker_news_assets.py:6-10`). `assets_dynamic_partitions` pairs `assets.py` with `release_sensor.py` and `test_release_sensor.py`.

**Covers:** `examples/assets_dbt_python/`, `examples/assets_modern_data_stack/`, `examples/assets_dynamic_partitions/`, `examples/assets_pandas_pyspark/`, `examples/assets_pandas_type_metadata/`, `examples/assets_smoke_test/`, `examples/data-quality-patterns/`, `examples/development_to_production/`, `examples/ingestion-patterns/`

## Quickstarts and full projects
`quickstart_etl/README.md:1-5` defines the HackerNews starter: "fetches the current top stories from HackerNews, pulls their details into a DataFrame, and plots the most frequent words in their titles", started with `uv sync` then `dg dev` and **Materialize all** (`examples/quickstart_etl/README.md:8-19`):

| Path | Contents |
|---|---|
| `src/quickstart_etl/defs/assets.py` | The three HackerNews assets |
| `src/quickstart_etl/defs/schedules.py` | A daily schedule that materializes them |
| `src/quickstart_etl/definitions.py` | Autoloads everything under `defs/` |
| `tests/` | Tests |

Assets in dependency order are `topstory_ids` → `topstories` → `most_frequent_words` (Markdown bar chart in metadata); everything under `defs/` autoloads so new files and `defs/*/defs.yaml` components go live without editing `definitions.py`, with custom component types under `components/` via `registry_modules` (`examples/quickstart_etl/README.md:24-49`). Deploy is `dg plus deploy` via `.github/workflows/dagster-plus-deploy.yml` on branch push/PR (`examples/quickstart_etl/README.md:57-59`).

**Covers:** `examples/quickstart_etl/`, `examples/tutorial_notebook_assets/`, `examples/project_fully_featured/`, `examples/project_multi_tenant/`, `examples/project_analytics/`, `examples/project_databricks_and_snowflake/`, `examples/use_case_repository/`

## Deployment targets
`deploy_docker` and `deploy_ecs` each ship image, instance-config, compose, and workspace files, with `from_source/` variants; `deploy_ecs` additionally vendors Terraform:

- `deploy_docker`: `Dockerfile_dagster`, `Dockerfile_user_code`, `dagster.yaml`, `docker-compose.yml`, `workspace.yaml`, `definitions.py`, `requirements.txt`.
- `deploy_ecs`: `Dockerfile`, `dagster.yaml`, `docker-compose.yml`, `defs.py`, `workspace.yaml`, plus `terraform/dagster-code-location/{main,outputs,variables}.tf` and `terraform/dagster-deployment/{alb,cloudwatch,iam,main,outputs,variables}.tf`.
- `deploy_k8s`: `deploy_k8s/definitions.py` + `pyproject.toml`.

**Covers:** `examples/deploy_docker/`, `examples/deploy_ecs/`, `examples/deploy_k8s/`

## Docs corpus (`docs_snippets` + `docs_projects`)
`docs_snippets` is the largest module (1270 files) and is docs-owned, not installable:

```
# Docs snippets                                                    # examples/docs_snippets/README.md:1
This directory contains code referenced in Dagster docs.           # examples/docs_snippets/README.md:3
This module exists only to enable testing docs snippets/examples in CI, and should not be installed otherwise.  # examples/docs_snippets/README.md:5-6
```

Code style is `import dagster as dg` with `@dg.asset` (`examples/docs_snippets/README.md:11-23`); tests live in `docs_snippets_tests/`, full runs are `tox -e all`, single-file runs use `TOX_TESTENV_PASSENV=PYTEST_ADDOPTS PYTEST_ADDOPTS="docs_snippets_tests/<PATH>" tox -e all`, and un-loadable files go in `EXCLUDED_FILES` in `test_all_files_load.py`/`test_integration_files_load.py` (`examples/docs_snippets/README.md:27-50`). `docs_projects` (303 files) holds full docs-backed projects (`project_ask_ai_dagster`, `project_ml`, `project_dspy`, `project_datastage`, and others).

**Covers:** `examples/docs_snippets/`, `examples/docs_projects/`

## Vendor integrations and experimental
`with_wandb/with_wandb/definitions.py:14-32` wires `load_assets_from_package_module(assets)`, four jobs (`simple_job_example`, `partitioned_job_example`, `run_launch_agent_example`, `run_launch_job_example`), and `wandb_config` (`entity`/`project` from `WANDB_ENTITY`/`WANDB_PROJECT`), `wandb_resource` (`api_key` from `WANDB_API_KEY`), and `wandb_artifacts_io_manager` (`cache_duration_in_minutes=60`). Partitioned W&B assets use `DailyPartitionsDefinition(start_date="2023-01-01", end_date="2023-02-01")` with `compute_kind="wandb"` and `wandb_artifact_configuration` metadata (`type: dataset`).

**Covers:** `examples/with_wandb/`, `examples/with_openai/`, `examples/with_pyspark/`, `examples/with_pyspark_emr/`, `examples/with_great_expectations/`, `examples/snowflake_cortex/`, `examples/starlift-demo/`, `examples/google_drive_factory/`, `examples/feature_graph_backed_assets/`, `examples/oss-metadata-to-plus/`, `examples/experimental/`

## Truncated files in this chunk
The chunk truncates long-file bodies instead of omitting them; the following 19 files were cut and their full contents are not evidenced here: `examples/data-quality-patterns/src/data_quality_patterns/defs/assets/python_checks.py`, `examples/docs_projects/project_ask_ai_dagster/src/project_ask_ai_dagster/defs/ingestion.py`, `examples/docs_projects/project_components_pdf_extraction/project_components_pdf_extraction/lib/pdf_extraction_resource.py`, `examples/docs_projects/project_datastage/src/project_datastage/components/data_stage_job_component.py`, `examples/docs_projects/project_dspy/src/project_dspy/components/ds_py_model_builder.py`, `examples/docs_projects/project_llm_fine_tune/src/project_llm_fine_tune/defs/assets.py`, `examples/docs_projects/project_ml/src/project_ml/defs/assets/model_assets.py`, `examples/docs_snippets/docs_snippets/guides/components/integrations/dbt-component/8-list-defs.txt`, `examples/docs_snippets/docs_snippets/guides/components/post-processing-components/attr_json_schema.json`, `examples/docs_snippets/docs_snippets/integrations/airbyte/airbyte.py`, `examples/docs_snippets/docs_snippets/integrations/dbt/dbt.py`, `examples/docs_snippets/docs_snippets_tests/snippet_checks/guides/components/integrations/test_dbt_component.py`, `examples/docs_snippets/docs_snippets_tests/snippet_checks/guides/components/test_customizing_existing_component.py`, `examples/docs_snippets/docs_snippets_tests/snippet_checks/guides/dg/test_migrating_project/test_migrating_project.py`, `examples/docs_snippets/docs_snippets_tests/snippet_checks/guides/dg/test_using_env.py`, `examples/docs_snippets/docs_snippets_tests/snippet_checks/utils.py`, `examples/docs_snippets/docs_snippets_tests/test_integration_files_load.py`, `examples/project_multi_tenant/shared/resources.py`, `examples/snowflake_cortex/dagster_snowflake/src/dagster_snowflake_ai/defs/ingestion/resources.py`. No claims about their cut portions are made above.
**Covers:** `examples/` (chunk 08-examples, 2297 files)
