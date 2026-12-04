[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Dev tooling (dev + devel-common)
**In one sentence:** `dev/` holds Airflow's release manuals, Breeze development CLI, perf DAGs, registry/mypy helpers and contributor scripts, while `devel-common/` holds the shared Sphinx docs-build machinery and `tests_common` test utilities.
## Key points
- `dev/` scripts must be standalone Python (not bash) with inline `requires-python` metadata after the license header and are run via `uv run dev/my_script.py` (dev/AGENTS.md:67-92).
- The repo ships two release kinds — the `apache-airflow` package and per-provider distributions installed as `pip install apache-airflow-providers-<PROVIDER>[<EXTRAS>]` — plus convenience PyPI/Docker artifacts that are not official ASF source releases (dev/README.md:802-834, dev/README.md:845-849).
- Breeze is the Docker-based dev environment whose entrypoint `breeze = "airflow_breeze.breeze:main"` (dev/breeze/pyproject.toml:60-61) wires `testing`, `kubernetes`, `ci`, `ci-image`, `prod-image`, `setup`, `registry`, `release-management`, `sbom`, `ui`, `issues` and `workflow-run` groups (dev/breeze/src/airflow_breeze/breeze.py:31-64).
- Breeze branch defaults pin the current line with `AIRFLOW_BRANCH = "main"`, `DEFAULT_AIRFLOW_CONSTRAINTS_BRANCH = "constraints-main"`, `DEBIAN_VERSION = "bookworm"` (dev/breeze/src/airflow_breeze/branch_defaults.py:38-44) and global constants pin `ALLOWED_PYTHON_MAJOR_MINOR_VERSIONS = ["3.11", "3.12", "3.13", "3.14"]`, `CI_AMD_PLATFORM = "linux/amd64"`, `CI_ARM_PLATFORM = "linux/arm64"` (dev/breeze/src/airflow_breeze/global_constants.py:37-48).
- `dev/airflow_perf/` provides configurable performance DAGs (`elastic_dag.py` with `RE_TIME_DELTA`, `parse_time_delta`, `parse_schedule_interval`, `safe_dag_id`, `chain_as_binary_tree`) plus `scheduler_dag_execution_timing.py` and `sql_queries.py` (dev/airflow_perf/dags/elastic_dag.py:19-68).
- `devel-common` (`apache-airflow-devel-common`, version `0.1.0`) exposes a `build-docs = "docs.build_docs:build_docs"` script and extras for `coverage`, `pytest`, `mypy`, `docs`, `sqlalchemy` and more (devel-common/pyproject.toml:19-25, devel-common/pyproject.toml:108-110).
- Docs are built with `breeze build-docs [--spellcheck-only | --docs-only] [PACKAGE_ID...] [--package-filter ...]` and previewed via Breeze (devel-common/src/docs/README.rst:57-110); the builder entry is `devel-common/src/docs/build_docs.py` with `ERRORS_ELIGIBLE_TO_REBUILD` handling inventory/toctree/label errors (devel-common/src/docs/build_docs.py:29-76).
- Shared test support lives in `devel-common/src/tests_common/` (`pytest_plugin.py` 3377 lines, `test_utils/db.py` 1065 lines, plus `test_utils/` helpers for `db`, `mock_executor`, `mock_operators`, `taskinstance`, `system_tests`, `otel_utils`), while provider-registry extraction lives in `dev/registry/extract_*.py` (devel-common/src/tests_common/pytest_plugin.py:1-30, dev/registry/extract_metadata.py:1-40).
---
## dev/ root: guidelines, releases, error catalog
Release/policy docs at the `dev/` root (dev/README.md:273 lines, dev/README_AIRFLOW3_DEV.md:326 lines, dev/README_HELM_CHART2_DEV.md:253 lines, dev/README_RELEASE_AIRFLOW.md:1842 lines, dev/README_RELEASE_PROVIDERS.md:2290 lines, dev/MANUALLY_BUILDING_IMAGES.md:194 lines, dev/MANUALLY_GENERATING_IMAGE_CACHE_AND_CONSTRAINTS.md:440 lines, dev/PROJECT_GUIDELINES.md:85 lines, dev/AIRFLOW_ERROR_GUIDE.md:132 lines).

Verbatim rules:

```python
# dev/AGENTS.md:67-92
# New scripts in `dev/` must be standalone Python scripts (not bash). Each script must include
# [inline script metadata](https://packaging.python.org/en/latest/specifications/inline-script-metadata/)
# placed **after** the Apache License header, so that `uv run` can execute it without any prior
# installation:
# /// script
# requires-python = ">=3.9"
# dependencies = [
#     "some-package",
# ]
# ///
# Run scripts with:
# uv run dev/my_script.py [args...]
```

```yaml
# dev/.pre-commit-config.yaml:32-45
default_stages: [pre-commit, pre-push]
minimum_prek_version: '0.3.4'
default_language_version:
  python: python3
repos:
  - repo: local
    hooks:
      - id: mypy-dev
        entry: ../scripts/ci/prek/run_mypy_full_dist_local_venv_or_breeze_in_ci.py dev
        pass_filenames: false
        files: ^.*\.py$
        require_serial: true
```

| Topic | File | Fact |
|---|---|---|
| Release types | dev/README.md:802-805 | `Releases of the Apache Airflow package` + `Releases of the Providers Packages` |
| Provider install | dev/README.md:845-849 | `pip install apache-airflow-providers-<PROVIDER>[<EXTRAS>]` with `<PROVIDER>` = provider id |
| Preinstalled providers | dev/README.md:877-882 | `dev/preinstalled-providers.json` lists pre-installed ids dynamically added to wheels, not in `pyproject.toml` |
| Release-manager setup | dev/README.md:893-963 | GPG `KEYS` + `~/.pypirc` twine token + `gh` CLI (`setup_breeze`) |
| Backport CLI | dev/README.md:978-1005 | `uv tool install cherry-picker`; `cherry_picker COMMIT_SHA BRANCH_NAME1 [BRANCH_NAME2 ...] [--upstream-remote NAME]`; `GH_AUTH={token}` auto-opens PRs |
| Branch policy (3.x) | dev/README_AIRFLOW3_DEV.md:1089-1114 | `main` = 3.x next minor; `v3-2-stable` cuts 3.2.x; `v2-11-test` for 2.11 bridge (EOL 2026-04-22); `backport-to-v3-2-test` label |
| Helm policy | dev/README_HELM_CHART2_DEV.md:1324-1331 | `main` = Helm Chart 2.x prep; `chart/v1-2x-test` = 1.2x.x maintenance; `backport-to-chart/v1-2x-test` label via `automatic-backport.yml` |
| Error catalog | dev/AIRFLOW_ERROR_GUIDE.md:129-149 | Table `AERR001..AERR019` mapping `Error Code | Exception Type | User-facing Error Message | Description | First Steps | Documentation` |
| Cherry-pick templates | dev/CHERRY_PICK_SUMMARY.txt.jinja2:175-200, dev/ISSUE_TEMPLATE.md.jinja2:225-241 | `{{ previous_release }} / {{ current_release }}`, `changelog_changes / doc_only_changes / excluded_changes`; RC test issue lists `pull_requests[pr_number]`, `linked_issues`, `all_user_logins` |
| Image builds | dev/MANUALLY_BUILDING_IMAGES.md:280-310 | Requires `buildx` + `regctl`; `docker login` first; `.dockerignore` keeps context small; `breeze release-management release-prod-images --airflow-version "${VERSION}" [--slim-images] [--platform linux/amd64|linux/arm64]` |

## dev/breeze: CLI entry, constants, params
`dev/breeze/` (501 `dev/` files total; Breeze package `apache-airflow-breeze 0.0.1`, entry `breeze`, `requires-python = ">=3.11,!=3.15"`) (dev/breeze/pyproject.toml:21-40, dev/breeze/pyproject.toml:60-61).

```python
# dev/breeze/src/airflow_breeze/__init__.py:19-21
NAME = "breeze"
VERSION = "0.9.0"
```

```python
# dev/breeze/src/airflow_breeze/branch_defaults.py:38-44
AIRFLOW_BRANCH = "main"
DEFAULT_AIRFLOW_CONSTRAINTS_BRANCH = "constraints-main"
DEBIAN_VERSION = "bookworm"
```

```python
# dev/breeze/src/airflow_breeze/breeze.py:31-64
from airflow_breeze.commands.main_command import main
from airflow_breeze.commands.workflow_commands import workflow_run_group
main.add_command(testing_group)
main.add_command(kubernetes_group)
main.add_command(ci_group)
main.add_command(ci_image_group)
main.add_command(prod_image_group)
main.add_command(setup_group)
main.add_command(registry_group)
main.add_command(release_management_group)
main.add_command(sbom_group)
main.add_command(ui_group)
main.add_command(issues_group)
main.add_command(workflow_run_group)
```

| Constant group | File | Values |
|---|---|---|
| Python versions | dev/breeze/src/airflow_breeze/global_constants.py:37-44 | `ALLOWED_PYTHON_MAJOR_MINOR_VERSIONS = ["3.11","3.12","3.13","3.14"]`, default `3.11`, images default `3.13` |
| Platforms | dev/breeze/src/airflow_breeze/global_constants.py:40-43 | `CI_AMD_PLATFORM = "linux/amd64"`, `CI_ARM_PLATFORM = "linux/arm64"` |
| Backends | dev/breeze/src/airflow_breeze/global_constants.py:47-54 | `sqlite / mysql / postgres / none / custom`; prod only `mysql, postgres`; default `sqlite` |
| Testable integrations | dev/breeze/src/airflow_breeze/global_constants.py:61-95 | Core `kerberos, otel, redis`; providers `celery, cassandra, drill, elasticsearch, ...`; disabled on CI `mssql, localstack`, on ARM `kerberos, drill, tinkerpop, pinot, trino, ydb` |
| Command modules | dev/breeze/src/airflow_breeze/commands/ | `ci_commands.py` (1622 lines), `kubernetes_commands.py` (3153 lines), `testing_commands.py` (2020 lines), `release_candidate_command.py` (862 lines), `sbom_commands.py` (1106 lines), `developer_commands.py` (1495 lines), `production_image_commands.py` (900 lines) |
| Params | dev/breeze/src/airflow_breeze/params/ | `shell_params.py` (913 lines), `build_ci_params.py` (83 lines), `build_prod_params.py` (259 lines), `common_build_params.py` (220 lines), `doc_build_params.py` (58 lines) |
| Utils | dev/breeze/src/airflow_breeze/utils/ | `selective_checks.py` (2523 lines), `packages.py` (1422 lines), `docker_command_utils.py` (1362 lines), `shell_params` dataclass imports `AIRFLOW_BRANCH, DEFAULT_AIRFLOW_CONSTRAINTS_BRANCH` (dev/breeze/src/airflow_breeze/params/shell_params.py:30-70) |

Breeze docs: `dev/breeze/doc/01_installation.rst` (602 lines), `03_developer_tasks.rst` (873 lines), `05_test_commands.rst` (884 lines), `09_release_management_tasks.rst` (1247 lines), `ci/04_selective_checks.md` (727 lines), plus ADRs `0001`-`0018` (e.g. root-user/ownership fix, docker-images-as-test-env, `uv tool` install) and per-command `output_*.txt` snapshots (dev/breeze/doc/README.rst:1-60, dev/breeze/doc/adr/0006-using-root-user-and-fixing-ownership-for-ci-container.md:1-60).

## dev/airflow_perf, registry, mypy, helpers
Performance harness (dev/airflow_perf/__init__.py:17 lines, dev/airflow_perf/dags/elastic_dag.py:202 lines, dev/airflow_perf/scheduler_dag_execution_timing.py:332 lines, dev/airflow_perf/sql_queries.py:226 lines):

```python
# dev/airflow_perf/dags/elastic_dag.py:24-68
RE_TIME_DELTA = re.compile(
    r"^((?P<days>[.\d]+?)d)?((?P<hours>[.\d]+?)h)?((?P<minutes>[.\d]+?)m)?((?P<seconds>[.\d]+?)s)?$"
)
def parse_time_delta(time_str: str): ...
def parse_schedule_interval(time_str: str): ...  # "None" -> None, "@once" -> "@once"
def safe_dag_id(s: str) -> str: ...
def chain_as_binary_tree(*tasks: BashOperator): ...
```

| Helper group | Files | Job |
|---|---|---|
| Registry extraction | dev/registry/extract_metadata.py (920 lines), dev/registry/extract_parameters.py (1426 lines), dev/registry/extract_versions.py (709 lines), dev/registry/extract_connections.py (291 lines), dev/registry/merge_registry_data.py (115 lines), dev/registry/registry_contract_models.py (513 lines) | Build provider-registry JSON/schemas/param tables consumed by docs |
| mypy plugin distro | dev/mypy/src/airflow_mypy/plugins/decorators.py (84 lines), dev/mypy/src/airflow_mypy/plugins/outputs.py (80 lines), dev/mypy/tests/test_plugins.py (53 lines), dev/README_RELEASE_MYPY.md (495 lines) | Custom mypy plugin + its own release playbook |
| Cherry-pick/backport scripts | dev/assign_cherry_picked_prs_with_milestone.py (392 lines), dev/backport/update_backport_status.py (124 lines), dev/airflow-github (586 lines), dev/airflow-license (84 lines) | Milestone assignment, backport status, GitHub/license helpers |
| IDE/React helpers | dev/ide_setup/setup_idea.py (1225 lines), dev/ide_setup/setup_vscode.py (130 lines), dev/react-plugin-tools/bootstrap.py (199 lines), dev/react-plugin-tools/react_plugin_template/ | IDE setup + UI plugin scaffolding template (`vite.config.ts`, `package.json`, `ColorModeProvider`, `HomePage`) |
| Ops scripts | dev/refresh_images.sh (60 lines), dev/remove_artifacts.sh (85 lines), dev/retag_docker_images.py (88 lines), dev/send_email.py (341 lines), dev/sign.sh (42 lines), dev/verify_airflow_ctl_rc.sh (100 lines), dev/check_changelog_entries.py (238 lines) | Image-cache refresh (`PLATFORM=linux/amd64|linux/arm64`), artifact cleanup, RC verification |
| Eval/stats | dev/skill-evals/eval.py (470 lines), dev/stats/get_important_pr_candidates.py (1121 lines), dev/system_tests/update_issue_status.py (239 lines) | Skill evals, PR-candidate mining, system-test issue sync |

## devel-common: docs build + sphinx extensions
`devel-common/` (152 files; `name = "apache-airflow-devel-common"`, `version = "0.1.0"`, script `build-docs`) (devel-common/pyproject.toml:19-25, devel-common/pyproject.toml:108-110).

```bash
# devel-common/src/docs/README.rst:70-110
breeze build-docs
breeze build-docs --spellcheck-only
breeze build-docs --docs-only
breeze build-docs PACKAGE_ID
breeze build-docs apache.beam
breeze build-docs PACKAGE1_ID PACKAGE2_ID
breeze build-docs --package-filter "apache-airflow-providers-apache-*"
breeze build-docs --help
```

```python
# devel-common/src/docs/build_docs.py:60-76
ERRORS_ELIGIBLE_TO_REBUILD = [
    "failed to reach any of the inventories with the following issues",
    "toctree contains reference to nonexisting document",
    "undefined label:",
    "unknown document:",
    "Error loading airflow.providers",
]
```

| Docs-build module | File | Job |
|---|---|---|
| Builder | devel-common/src/sphinx_exts/docs_build/docs_builder.py (481 lines) | `AirflowDocsBuilder`, `get_available_packages`, `get_long_form/get_short_form` |
| CLI + filter | devel-common/src/docs/build_docs.py (801 lines), devel-common/src/sphinx_exts/docs_build/package_filter.py (86 lines) | `find_packages_to_build`, `BetterChoice`, `partition`, `with_group` |
| Spelling/inventory | devel-common/src/sphinx_exts/docs_build/spelling_checks.py (205 lines), devel-common/src/sphinx_exts/docs_build/fetch_inventories.py (233 lines), devel-common/src/sphinx_exts/docs_build/third_party_inventories.py (55 lines) | `SpellingError`, inventory fetch |
| Provider docs | devel-common/src/docs/provider_conf.py (363 lines), devel-common/src/sphinx_exts/operators_and_hooks_ref.py (694 lines), devel-common/src/sphinx_exts/providers_extensions.py (523 lines), devel-common/src/sphinx_exts/metrics_tables_from_registry.py (31 lines) | Operator/hook refs, provider commit/changelog wiring |
| Search/redirects | devel-common/src/sphinx_exts/pagefind_search/builder.py (223 lines), devel-common/src/sphinx_exts/redirects.py (95 lines), devel-common/src/sphinx_exts/removemarktransform.py (76 lines) | Pagefind offline search modal, redirect map |
| CSS/templates | devel-common/sphinx_design/static/custom.css (150 lines), devel-common/src/sphinx_exts/templates/*.rst.jinja2 | `openlineage.rst.jinja2` (144 lines), `cli-commands / configuration / connections / queues / executors` (~22-33 lines each) |

## devel-common: tests_common shared fixtures
`devel-common/src/tests_common/` ships `pytest_plugin.py` (3377 lines), `test_utils/db.py` (1065 lines), plus focused helpers (devel-common/src/tests_common/test_utils/asserts.py:285 lines, devel-common/src/tests_common/test_utils/logs.py:317 lines, devel-common/src/tests_common/utils/run_tests.py cross-ref via Breeze).

| Helper | File | Provides |
|---|---|---|
| DB reset | devel-common/src/tests_common/test_utils/db.py (1065 lines) | Metadata-DB init/cleanup used by core/provider tests |
| Mock execution | devel-common/src/tests_common/test_utils/mock_executor.py (151 lines), devel-common/src/tests_common/test_utils/mock_operators.py (201 lines), devel-common/src/tests_common/test_utils/mock_context.py (70 lines) | Fake executor/operators/context for unit tests |
| Task/DAG | devel-common/src/tests_common/test_utils/taskinstance.py (203 lines), devel-common/src/tests_common/test_utils/dag.py (86 lines), devel-common/src/tests_common/test_utils/timetables.py (63 lines) | Task-instance/DAG factories |
| API/system | devel-common/src/tests_common/test_utils/api_fastapi.py (105 lines), devel-common/src/tests_common/test_utils/system_tests.py (98 lines), devel-common/src/tests_common/test_utils/system_tests_class.py (149 lines) | FastAPI client + system-test base class |
| Warnings/time | devel-common/src/tests_common/_internals/capture_warnings.py (266 lines), devel-common/src/tests_common/_internals/forbidden_warnings.py (149 lines), devel-common/src/tests_common/test_utils/fake_datetime.py (28 lines) | Warning capture/forbidden-warning lists, frozen time |
| Perf kit | devel-common/src/tests_common/test_utils/perf/perf_kit/ (`memory.py` 87 lines, `sqlalchemy.py` 238 lines, `repeat_and_time.py` 155 lines) | Memory/SQL/timing micro-benchmarks |

Truncation note: the chunk truncates most large files, so claims above use only visible heads. Cut files include `dev/README_RELEASE_AIRFLOW.md` (1842 lines), `dev/README_RELEASE_PROVIDERS.md` (2290 lines), `dev/breeze/src/airflow_breeze/commands/*` (e.g. `ci_commands.py`, `kubernetes_commands.py`, `testing_commands.py`), `dev/breeze/src/airflow_breeze/utils/selective_checks.py` (2523 lines), `dev/registry/extract_*.py`, `devel-common/src/tests_common/pytest_plugin.py` (3377 lines), `devel-common/src/docs/build_docs.py` (801 lines) and nearly all other files over ~100 lines — see `... (truncated, N more characters)` markers in the chunk rather than guessed bodies.
**Covers:** `dev/` (guidelines, release manuals, `airflow_perf/`, `breeze/`, `registry/`, `mypy/`, `react-plugin-tools/`, `ide_setup/`, root helper scripts) and `devel-common/` (`src/docs/build_docs.py`, `src/sphinx_exts/`, `src/tests_common/`, `sphinx_design/`, `tests/`)
