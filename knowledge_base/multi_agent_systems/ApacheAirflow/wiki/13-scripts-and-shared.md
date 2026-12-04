[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts and Shared
**In one sentence:** `scripts/` holds Airflow's CI/utility automation (CI analysis, prek hooks, Docker/in-container helpers, compose files, coverage, systemd units) and `shared/` holds the vendored `airflow_shared` libraries (config, timezones, logging, observability, state, secrets, and more) consumed by the main distributions via symlinks.
## Key points
- `scripts/` is the largest automation surface in this chunk (486 source files) spanning `scripts/ci`, `scripts/docker`, `scripts/in_container`, `scripts/cov`, `scripts/systemd`, `scripts/tools`, and `scripts/tests` (chunks/16-scripts-and-shared.md:3).
- `shared/` holds 141 source files across ~14 `airflow_shared.<lib>` distributions that are symlinked (vendored) into consumers such as airflow-core and task-sdk rather than depended on via PyPI (shared/README.md:58735, shared/README.md:58750).
- CI watchdog scripts query the GitHub API via `gh` and emit Slack Block Kit payloads: job-duration regression detection with median baselines plus exclusions for image-build steps, and E2E flaky-test aggregation across chromium/firefox/webkit artifacts (scripts/ci/analyze_ci_job_durations.py:214-262, scripts/ci/analyze_e2e_flaky_tests.py:513-534).
- `scripts/ci/prek/` is the pre-commit hook library (Python-only, shared helpers in `common_prek_utils.py`, Breeze-container execution via `run_command_via_breeze_run`) enforcing repo-wide invariants from import layering to version sync to generated-spec drift (scripts/ci/prek/AGENTS.md:7425-7451).
- `scripts/ci/docker-compose/` composes the Breeze test matrix via per-backend overlays (mysql/postgres/sqlite/none/custom), per-integration overlays (kafka, redis, mongo, trino, …), and port/debug/observability overlays (scripts/ci/docker-compose/backend-mysql.yml:1002-1062, scripts/ci/docker-compose/backend-postgres.yml:1117-1173).
- `scripts/docker/` and `scripts/in_container/` split image build-time setup from in-container CI work (entrypoints, DB-client installs, dependency installs, constraint generation, provider verification), with `scripts/cov/` splitting coverage per distribution and `scripts/systemd/` shipping service units (scripts/docker/entrypoint_ci.sh:33657, scripts/in_container/run_generate_constraints.py:39014, scripts/cov/cov_runner.py:33072, scripts/systemd/airflow-scheduler.service:42686).
- Shared libraries each ship as `shared/<name>/src/airflow_shared/<name>/` plus `tests/`, must use relative imports between each other, and declare consumption via `[tool.airflow] shared_distributions` plus hatchling sdist `force-include` (shared/README.md:58767-58858).
- Many long files in this chunk are truncated in the source extract, so their bodies are not covered here; the cut files are listed under Truncated sources below instead of summarized.
---
## scripts/ci top-level analysis and helper scripts
Verbatim entry points (exact function/env names):
```python
def check_airflow_version(airflow_version: Version) -> tuple[str, bool]:  # scripts/ci/airflow_version_check.py:111
def normalize_version(version: str) -> Version:                            # scripts/ci/airflow_version_check.py:165
def print_both_outputs(output: str):                                       # scripts/ci/airflow_version_check.py:173
```
- `check_airflow_version` validates the version against `https://pypi.org/pypi/apache-airflow/json`, compares with `data["info"]["version"]`, reads `requires-python = ">=X.Y"` out of `pyproject.toml` via regex, and HEAD-checks `constraints-{airflow_version}/constraints-{min_version}.txt`, emitting `airflowVersion=` / `skipLatest=` outputs (scripts/ci/airflow_version_check.py:111-187).
- `analyze_ci_job_durations.py` watches `main` CI wall-clock drift: baseline is the median of the preceding window, regressed only when exceeding both `REL_THRESHOLD` and an absolute floor; image build/pull/push step time (`IMAGE_WORK_STEP_PREFIXES`) is excluded from work durations and watched separately with a persistence gate (scripts/ci/analyze_ci_job_durations.py:214-262).
```python
IMAGE_WORK_STEP_PREFIXES = (
    "Prepare breeze & CI image",
    "Prepare breeze & PROD image",
    "Push CI ",
    "Push PROD ",
)  # scripts/ci/analyze_ci_job_durations.py:280-285
MIN_VALID_RUN_SECONDS = 120  # scripts/ci/analyze_ci_job_durations.py:413
```
Config/flags table for `analyze_ci_job_durations.py` (scripts/ci/analyze_ci_job_durations.py:237-261):
| Env var | Default | Meaning |
|---|---|---|
| `GITHUB_REPOSITORY` / `GITHUB_TOKEN` | required | Owner/repo and API token used by `gh` |
| `WORKFLOW_NAME` | `ci-amd.yml` | Workflow file to query |
| `BRANCH` | `main` | Branch filter |
| `EVENT` | `schedule` | Trigger filter; empty = all events |
| `MAX_RUNS` / `LATEST_RUNS` / `MIN_BASELINE_RUNS` | `25` / `1` / `5` | Analysis window sizes |
| `REL_THRESHOLD` | `0.25` | Relative increase to flag |
| `MIN_ABS_INCREASE_MINUTES` / `JOB_MIN_ABS_INCREASE_MINUTES` | `5` / `3` | Absolute floors for run / per-job alerts |
| `IMAGE_BUILD_PERSISTENCE_DAYS` | `2` | Slow-image alert persistence gate |
| `MAX_LATEST_RUN_AGE_DAYS` | `3` | Skip analysis when newest run is older |
| `ANALYZE_JOBS` / `ONLY_SUCCESSFUL` | `true` / `true` | Per-job fetch; success-only filter |
| `SLACK_CHANNEL` / `OUTPUT_FILE` | `internal-airflow-ci-cd` / `slack-message.json` | Alert payload destination |
- `analyze_e2e_flaky_tests.py` downloads `e2e-test-report-{chromium,firefox,webkit}` artifacts over recent runs, aggregates `failures.json`/`fixme_tests.json`, flags candidates at `FLAKY_THRESHOLD = 0.3`, and formats a Block Kit `UI E2E Flaky Test Report` (scripts/ci/analyze_e2e_flaky_tests.py:513-548, scripts/ci/analyze_e2e_flaky_tests.py:640-732).
- Also at this level: `extract_e2e_test_results.py` (204 lines), `store_stable_versions.py` under `scripts/ci/docs/` (232 lines), `notify_uv_lock_conflicts.py` (477 lines), `slack_notification_state.py` (216 lines), `prek_cache_markers.py` (61 lines), `compute_remaining_test_timeout.py`, `get_min_airflow_version_for_python.py`, `run_unit_tests.sh` (179 lines), `summarize_captured_warnings.py`, `summarize_junit_failures.py`, `verify_helm_chart_package.py` (182 lines), `install_breeze.sh`, `make_mnt_writeable.sh`, `move_docker_to_mnt.sh`, `lang_sdk_serialization/{compare,serialize_python}.py` plus `test_dags.yaml`, and `kubernetes/{kind-cluster-conf,nodeport,volumes}.yaml` (scripts/ci:490-6029).
## scripts/ci/constraints
```bash
if [[ ${GITHUB_REF} == 'refs/heads/main' ]]; then
  echo "branch=constraints-main"                                   # scripts/ci/constraints/ci_branch_constraints.sh:854
elif [[ ${GITHUB_REF} =~ refs/heads/v([0-9\-]*)\-(test|stable) ]]; then
  echo "branch=constraints-${BASH_REMATCH[1]}"                     # scripts/ci/constraints/ci_branch_constraints.sh:856
```
- `ci_branch_constraints.sh` maps `main` to `constraints-main`, `vX-Y-(test|stable)` branches to `constraints-X-Y`, defaulting PRs to `constraints-main` (scripts/ci/constraints/ci_branch_constraints.sh:854-864).
- `ci_commit_constraints.sh` auto-commits regenerated constraints with the run id/SHA/actions URL in the message; `ci_diff_constraints.sh` copies `files/constraints-*/constraints*.txt` into `constraints/` and diffs ignoring `^#.*` comment lines (scripts/ci/constraints/ci_commit_constraints.sh:887-902, scripts/ci/constraints/ci_diff_constraints.sh:924-940).
## scripts/ci/docker-compose
Backend selection overlays (exact env wiring):
```yaml
# backend-mysql.yml
- BACKEND=mysql
- AIRFLOW__DATABASE__SQL_ALCHEMY_CONN=mysql://root@mysql/airflow?charset=utf8mb4  # scripts/ci/docker-compose/backend-mysql.yml:1025-1027
# backend-postgres.yml
- AIRFLOW__DATABASE__SQL_ALCHEMY_CONN=postgresql+${POSTGRES_DRIVER:-psycopg}://postgres:airflow@postgres/airflow  # scripts/ci/docker-compose/backend-postgres.yml:1141
# backend-sqlite.yml / backend-none.yml / backend-custom.yml
- AIRFLOW__DATABASE__SQL_ALCHEMY_CONN=${SQLITE_URL}   # scripts/ci/docker-compose/backend-sqlite.yml:1199
- AIRFLOW__DATABASE__SQL_ALCHEMY_CONN=none-backend:// # scripts/ci/docker-compose/backend-none.yml:1088
```
| File group | Purpose |
|---|---|
| `backend-{mysql,postgres,sqlite,sqlite-no-volume,none,custom}.yml`, `*-port.yml` | DB backend matrix incl. healthchecks (`mysqladmin status`, `psql … select 1`) and volume labels `org.apache.airflow.breeze` (scripts/ci/docker-compose:949-1227) |
| `base.yml`, `base-ports.yml`, `debug-ports.yml`, `ci-tests.yml`, `files.yml`, `local.yml`, `local-all-sources.yml` | Base image/env/volume wiring, SSH/web/flower and debug ports, uv cache mount, local source mounts (scripts/ci/docker-compose:1229-3794) |
| `integration-{cassandra,celery,drill,elasticsearch,kafka,kerberos,keycloak,localstack,mongo,mssql,openlineage,opensearch,otel,pinot,qdrant,redis,statsd,tinkerpop,trino,ydb}.yml` | One overlay per integration service under test (scripts/ci/docker-compose:2189-3481) |
| `otel-collector-config.yml`, `prometheus-config.yml`, `grafana/…`, `gremlin/…`, `drill/…`, `kafka/update_run.sh`, `keycloak/*.sh`, `marquez/init-marquez-db.sh` | Observability and third-party service fixtures (scripts/ci/docker-compose:1608-3826) |
| `remove-sources.yml` (146 lines), `tests-sources.yml` (155 lines), `providers-and-tests-sources.yml`, `mount-ui-dist.yml`, `mount-uv-lock.yml`, `mypy.yml`, `pycache.yml`, `docker-socket.yml`, `forward-credentials.yml`, `enable-tty.yml`, `ga.yml`, `devcontainer*.yml`, `devcontainer.env` | Source-mount variants, cache, socket/credential forwarding, and devcontainer/GA flavors (scripts/ci/docker-compose:1334-4071) |
## scripts/ci/dockerfiles, mysql, license templates
- Helper images: `apache-rat` (license check), `krb5-kdc-server` (Kerberos KDC incl. `kdc.conf`, `krb5.conf`, `supervisord.conf`, `utils/create_{admin,client,service}.sh`), `stress`, and `trino` (with 132-line `entrypoint.sh`), each with `build_and_push.sh` (scripts/ci/dockerfiles:4412-5371).
- `scripts/ci/mysql/conf.d/airflow.cnf` (32 lines); `scripts/ci/license-templates/` ships `LICENSE.{md,rst,txt}` plus `SHORT_LICENSE.{md,rst,txt}` (scripts/ci/mysql:6998, scripts/ci/license-templates:6815-6900).
## scripts/ci/prek (pre-commit hooks)
Rules verbatim from the directory guide (scripts/ci/prek/AGENTS.md:7423-7451):
```
Shared utilities live in `common_prek_utils.py` — always check there before duplicating logic.
Breeze-image scripts use `run_command_via_breeze_run` from `common_prek_utils.py`; do not shell out to `breeze` directly.
Register breeze hooks at the end of the relevant `.pre-commit-config.yaml` (they are slow).
Scripts must be Python (not bash).
```
- Breeze-dependent hooks (e.g. `mypy-providers`, OpenAPI generation, provider validation) run inside the CI image; `mypy-airflow-core`, `mypy-task-sdk`, `mypy-shared-<dist>` run locally via `run_mypy_full_dist_local_venv_or_breeze_in_ci.py` (venvs under `.build/mypy-venvs/`, `uv sync --frozen --project <X> --group mypy`) (scripts/ci/prek/AGENTS.md:7428-7435).
- `boring_cyborg.py` validates `.github/boring-cyborg.yml` `labelPRBasedOnFilePath` glob patterns exist in the repo (`CONFIG_KEY = "labelPRBasedOnFilePath"`, `next(Path(AIRFLOW_ROOT_PATH).glob(pattern))`) (scripts/ci/prek/boring_cyborg.py:7518-7542).
- Check families (each `check_*.py` plus unit tests under `scripts/tests/ci/prek/test_*.py`): import layering (`check_airflow_imports`, `check_airflow_imports_in_shared`, `check_sdk_imports_in_core`, `check_core_imports_in_sdk`, `check_imports_in_providers`, `check_conf_import_in_providers`, `check_test_only_imports_in_src`, `check_cli_definition_imports`); API/config sync (`check_applies_to_roots_in_sync`, `check_ci_workflows_in_sync`, `check_execution_api_versions`, `check_openapi_exception_doc_in_sync`, `check_partition_mapper_defaults_in_sync`, `check_provider_config_fallback_defaults`, `check_provider_conn_fields`, `check_provider_yaml_files`, `check_registry_types_json_sync`, `check_secrets_search_path_sync`, `check_security_doc_constants`, `check_shared_distributions_structure/usage`, `check_shared_mypy_hooks`, `check_supervisor_schemas_versions`, `check_template_context_variable_in_sync`, `check_template_fields`, `check_metrics_synced_with_the_registry`, `check_migration_patterns`, `check_xcom_model_columns`, `check_revision_heads_map`, `check_schema_defaults`, `check_default_configuration`, `check_conn_id_templated`, `check_connection_doc_labels`); style/deprecation guards (`check_lazy_logging`, `check_license`, `check_deprecations`, `check_new_airflow_exception_usage`, `check_no_conventional_commit_message`, `check_mapped_column_nullable_annotations`, `check_base_operator_partial_arguments`, `check_provide_session_kwargs`, `check_trigger_serialize_init`, `check_contextmanager_class_decorators`, `check_init_decorator_arguments`, `check_init_in_tests`, `check_tests_in_right_folders`, `check_deferrable_default`, `check_deferred_hook_configuration`, `check_dependency_lower_bounds`, `check_example_dag_tags`, `check_excluded_provider_markers`, `check_extra_packages_ref`, `check_first_limit`, `check_http_exception_import_from_fastapi`, `check_i18n_json`, `check_eval_hash`, `check_changelog_format`, `changelog_duplicates`, `check_common_ai_operators_index`, `check_common_compat_lazy_imports`, `check_common_sql_dependency`, `check_distribution_gitignore`, `check_documented_commands`, `check_airflow_bug_report_template`, `check_airflow_v_imports_in_tests`, `check_airflowctl_command_coverage`, `check_airflowctl_help_texts`, `check_min_python_version`, `check_no_new_airflow_core_utils_modules` against `known_airflow_core_utils_modules.txt`, `check_notice_files`, `check_order_dockerfile_extras`, `check_system_tests`, `check_system_tests_hidden_in_index`, `check_window_in_sync`, `check_go/k8s/java/ts sync` hooks, `check_ts_sdk_docs_package_version_in_sync`, `check_version_consistency`, `checkout_no_credentials`) (scripts/ci/prek:7475-22496).
- Generators/syncers (`generate_*`, `sync_*`, `update_*`, `upgrade_*`, `sort_*`, `lint_*`, `compile_*`, `migration_*`, `validate_*`, `vendor_*`, `download_*`, `dump_*`, `extract_*`, `inline_*`, `local_yml_mounts`, `replace_bad_characters`, `ruff_format`, `mypy*.py`, `newsfragments.py`, `supported_versions.py`, `update_tested_versions.py`, `update_source_date_epoch.py`, `update_notice_year.py`, `upgrade_dependency_floors.py`, `upgrade_important_versions.py`): OpenAPI/supervisor/k8s schemas, UI/provider assets, diagrams, permissions docs, translation namespaces, SDK schema sync (go/java/ts), README matrices, Helm values/schema sorting, Dockerfile lint, dependency floors (scripts/ci/prek:22496-31537).
## scripts/docker, scripts/in_container, scripts/cov, scripts/systemd, scripts/tools
- `scripts/docker/`: image build/runtime scripts — `entrypoint_ci.sh` (596 lines), `entrypoint_prod.sh` (355 lines), `entrypoint_exec.sh`, `common.sh` (230 lines), `clean-logs.sh`, `create_prod_venv.sh`, `install_{airflow_when_building_images,from_docker_context_files,additional_dependencies,mssql,mysql,postgres,os_dependencies (492 lines),packaging_tools}.sh`, `get_distribution_specs.py`, `airflow-scheduler-autorestart.sh`, `keys/{mariadb,microsoft,postgres}.asc`, `pip` wrapper (scripts/docker:33271-35619).
- `scripts/in_container/`: in-container CI workers — install (`install_airflow_and_providers.py` 1274 lines, `install_airflow_python_client.py`, `install_development_dependencies.py`, `run_pre_extras_install.py`, `run_prepare_airflow_distributions.py`), checks (`run_check_default_configuration.py`, `run_check_imports_in_providers.py`, `run_provider_yaml_files_check.py` 1264 lines, `run_schema_defaults_check.py`, `run_template_fields_check.py`, `run_resource_check.py`, `verify_providers.py` 802 lines), generation (`run_generate_constraints.py` 798 lines, `run_generate_openapi_spec*.py`, `run_generate_migration.sh`, `run_migration_reference.py`, `run_migration_round_trip.py`), test runners (`run_ci_tests.sh`, `run_system_tests.sh`, `run_docs_build.sh`, `run_agent_framework_tests.sh`, `run_anything.sh`), env (`check_environment.sh` 225 lines, `configure_environment.sh`, `check_connectivity.sh`, `get_dependency_status.py`, `in_container_utils.py`, `_in_container_{script_init,utils}.sh`), tmux/mprocs (`bin/run_tmux` 174 lines, `bin/generate_mprocs_config.py` 229 lines, `bin/install_{aws,az,gcloud,imgcat,java,kubectl,snowsql,terraform}.sh`), quarantine (`update_quarantined_test_status.py`, `quarantine_issue_header.md`), `check_junitxml_result.py`, `benchmark_cli_latency.py`, `provider_suspension.py`, `is_provider_excluded.py` (scripts/in_container:35620-42313).
- `scripts/cov/`: per-distribution coverage drivers — `cli_coverage.py`, `core_coverage.py` (155 lines), `restapi_coverage.py`, `other_coverage.py` over shared `cov_runner.py` (63 lines) (scripts/cov:32857-33270).
- `scripts/systemd/`: service units `airflow-{api,dag-processor,flower,kerberos,scheduler,triggerer,webserver,worker}.service` plus legacy `airflow` SysV script, `airflow.conf`, and README (scripts/systemd:42462-42866).
- `scripts/tools/`: `setup_breeze` (237 lines), `initialize_virtualenv.py` (202 lines), `generate-integrations-json.py`, `list-integrations.py`, `generate_yaml_format_for_hooks.py` (277 lines), `check_if_limited_dependencies.py`, `free_up_disk_space.sh`, `confirm` (scripts/tools:57588-58710); `scripts/pyproject.toml` (145 lines) pins the scripts tooling project (scripts/pyproject.toml:42314).
- `scripts/tests/`: mirrors of the above with unit tests per hook/util (`test_check_*.py`, `test_analyze_*.py`, `test_extract_e2e_test_results.py`, `test_notify_uv_lock_conflicts.py`, `test_prek_cache_optimizations.py`, `test_slack_notification_state.py`, `test_run_generate_constraints.py`, `test_get_distribution_specs.py`, `test_free_up_disk_space.py`, `test_react_plugin_bootstrap.py`, …) (scripts/tests:42867-57587).
## shared/ — mechanics
Quoted rules (shared/README.md:58733-58858):
```
This folder contains code shared across two or more of the Airflow distributions, such as airflow-core and task-sdk.
The primary mechanism by which we share code is to use in-repo symlinks.
Shared libraries _must_ use relative imports for other shared libraries …
from ..timezones.timezone import is_naive  # noqa: TID252
Shared libraries should be grouped one level beneath `airflow_shared/`
In the editable checkout … `task-sdk/src/airflow/sdk/_shared/timezones` is symlinked to `shared/timezones/src/airflow_shared/timezones`.
[tool.airflow] shared_distributions = ["apache-airflow-shared-timezones",]
[tool.hatch.build.targets.sdist.force-include] "../shared/timezones/…" = "src/airflow/sdk/_shared/timezones"
```
Rationale: avoid cross-distribution "version hell" by vendoring (static-link style) so co-installed distributions each ship the copy they were tested with; no ever-growing compatibility matrix (shared/README.md:58754-58765).
## shared/ — the libraries
| Library (`shared/<name>`) | What it provides (grounded in file names/signatures seen) |
|---|---|
| `configuration` | `parser.py` (2179 lines) + `exceptions.py`: layered AirflowConfig parsing incl. env/`_cmd` handling per README; `pyproject.toml` (64 lines) (shared/configuration:58861-59359) |
| `dagnode` | `node.py` (409 lines) + `cycle.py` (74 lines): DAG node/cycle primitives with `test_cycle.py`/`test_node.py` (shared/dagnode:59760-60547) |
| `listeners` | `listener.py` (125 lines) + `spec/{lifecycle,taskinstance}.py` + `test_listener_manager.py` (268 lines): listener manager and lifecycle/task-instance hook specs (shared/listeners:60548-61295) |
| `logging` | `_config.py`, `_noncaching.py`, `factory.py` (183 lines), `percent_formatter.py`, `remote.py`, `structlog.py` (881 lines), `types.py`; tests for factory/percent-remote/structlog (shared/logging:61296-63305) |
| `module_loading` | `__init__.py` (195 lines), `dag_file.py` (153 lines), `file_discovery.py` (212 lines) with entry-point/file-discovery/dag-file tests (shared/module_loading:63306-64585) |
| `observability` | `common.py`, `otel_env_config.py`, `metrics/{base_stats_logger,datadog_logger,otel_logger (549 lines),statsd_logger,stats (359 lines),metrics_registry,protocols,validators,metrics_template.yaml (906 lines)}`, `traces/__init__.py` (272 lines); otel/stats/traces tests (shared/observability:64586-68828) |
| `plugins_manager` | `plugins_manager.py` (387 lines) + `test_plugins_manager.py` (128 lines) (shared/plugins_manager:68829-69492) |
| `providers_discovery` | `providers_discovery.py` (383 lines) + 289-line test module (shared/providers_discovery:69493-70308) |
| `secrets_backend` | `base.py` (164 lines) + `test_base.py` (269 lines): secrets-backend base interface (shared/secrets_backend:70309-70948) |
| `secrets_masker` | `secrets_masker.py` (715 lines, `"""Mask sensitive information from logs."""`) exporting `SecretsMasker, mask_secret, redact, reset_secrets_masker, _is_v1_env_var, RedactedIO, merge, should_hide_value_for_key, _secrets_masker, DEFAULT_SENSITIVE_FIELDS, Redactable, Redacted` with a 1614-line test module (shared/secrets_masker:71058-71843) |
| `serialization` | `__init__.py` (52 lines) + `test_constants.py` (23 lines) (shared/serialization:71844-72077) |
| `state` | `__init__.py` (310 lines) defining frozen scope dataclasses: `TaskScope(dag_id, run_id, task_id, map_index=-1)` matching get/set/delete on `(dag_id, run_id, task_id, map_index)` exactly, and `AssetScope(asset_id=None, name=None, uri=None)` with server-side `asset_id` vs worker-side `name`/`uri` split (shared/state:72182-72250) |
| `template_rendering` | `__init__.py` (87 lines) + `test_truncate_rendered_value.py` (111 lines) (shared/template_rendering:72717-73049) |
| `timezones` | `timezone.py` (331 lines, pendulum-based): `utc = pendulum.UTC`, `_Timezone.initialized_timezone`, `is_localized`/`is_naive` via `value.utcoffset()`, `utcnow()`, overloaded `convert_to_utc` (shared/timezones:73178-73267) |
Each library ships its own `pyproject.toml` (`apache-airflow-shared-<name>`), `.gitignore` (`*.iml`), and `.pre-commit-config.yaml` (shared:58861-73560).
## Truncated sources (not summarized beyond headers)
The extract truncates these files' bodies, so no claims are made about their contents: `analyze_ci_job_durations.py`, `analyze_e2e_flaky_tests.py`, `compare.py` (lang_sdk_serialization), `test_dags.yaml`, `notify_uv_lock_conflicts.py`, `check_ci_workflows_in_sync.py`, `check_deferred_hook_configuration.py`, `check_documented_commands.py`, `check_metrics_synced_with_the_registry.py`, `check_migration_patterns.py`, `check_openapi_exception_doc_in_sync.py`, `check_partition_mapper_defaults_in_sync.py`, `check_shared_distributions_structure.py`, `check_shared_distributions_usage.py`, `common_prek_utils.py` (1213 lines), `update_airflow_pyproject_toml.py`, `upgrade_dependency_floors.py`, `upgrade_important_versions.py`, `validate_operators_init.py`, `test_check_metrics_synced_with_the_registry.py`, `test_check_migration_patterns.py`, `test_check_provide_session_kwargs.py`, `test_common_prek_utils.py`, `test_compile_ui_assets*.py`, `test_extract_permissions.py`, `test_upgrade_dependency_floors.py`, `test_upgrade_important_versions.py`, `test_validate_operators_init.py`, `test_analyze_ci_job_durations.py`, `entrypoint_ci.sh`, `entrypoint_prod.sh`, `install_os_dependencies.sh`, `install_airflow_and_providers.py`, `run_generate_constraints.py`, `run_pre_extras_install.py`, `run_provider_yaml_files_check.py`, `verify_providers.py`, `test_check_new_airflow_exception_usage.py`, `test_check_openapi_exception_doc_in_sync.py`, `test_check_order_dockerfile_extras.py`, `test_check_partition_mapper_defaults_in_sync.py`, plus per-file `... (truncated, N more characters)` markers throughout the chunk.
**Covers:** `scripts/ci/**`, `scripts/docker/**`, `scripts/in_container/**`, `scripts/cov/**`, `scripts/systemd/**`, `scripts/tools/**`, `scripts/tests/**`, `scripts/pyproject.toml`, `shared/README.md`, `shared/configuration/**`, `shared/dagnode/**`, `shared/listeners/**`, `shared/logging/**`, `shared/module_loading/**`, `shared/observability/**`, `shared/plugins_manager/**`, `shared/providers_discovery/**`, `shared/secrets_backend/**`, `shared/secrets_masker/**`, `shared/serialization/**`, `shared/state/**`, `shared/template_rendering/**`, `shared/timezones/**`
