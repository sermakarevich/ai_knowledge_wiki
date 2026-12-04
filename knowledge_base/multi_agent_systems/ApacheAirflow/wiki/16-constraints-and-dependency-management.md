[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Constraints and Contributing Docs
**In one sentence:** This component pins reproducible dependency sets through `constraints/` and documents the dependency, schema-migration, static-check, test-matrix, and merge engineering used to build and verify Airflow.
## Key points
- `constraints/README.md` defines a dev-only override workflow that stores a local constraint file and passes it as `--airflow-constraints-location constraints/constraints.txt` to avoid repeated pip backtracking rebuilds (constraints/README.md, chunk lines 33-35).
- CI image builds consume pinned constraints via `breeze ci-image build --python 3.11 --airflow-constraints-location constraints/constraints-3.11.txt`, regenerate them with a `pip freeze`-based pipeline, and require removing the local file before merge to `main` (constraints/README.md, chunk lines 44-63).
- Dependency evolution is governed by root-workspace `pyproject.toml` + `uv.lock` rules and `provider.yaml` + `pre_extras_install.yaml` manifests, with `prek update-providers-dependencies --all-files` finalizing provider dependency changes before a `breeze ci-image build` (contributing-docs/13_airflow_dependencies_and_extras.rst, chunk lines 3035-3094; contributing-docs/12_provider_distributions.rst, chunk lines 2854-2868).
- Metadata schema evolution uses Alembic migrations generated via `breeze generate-migration-file`, `disable_sqlite_fkeys(op)` placement for SQLite round-trips, and Cadwyn CalVer (`vYYYY_MM_DD`) `VersionChange` classes for Execution API versioning (contributing-docs/14_metadata_database_updates.rst, chunk lines 3190-3206; contributing-docs/26_migration_round_trip_check.rst, chunk lines 4892-4923; contributing-docs/19_execution_api_versioning.rst, chunk lines 4129-4137).
- Static checks run through `prek` (`uv tool install prek`, `prek install`, `prek --from-ref main`), with per-distribution mypy splits and Docker-based hooks that may require local image rebuilds (contributing-docs/08_static_code_checks.rst, chunk lines 1905-1974; chunk lines 2016-2068).
- The test matrix is invoked via `breeze testing` (`core-tests`, `helm-tests`, `docker-compose-tests`, `airflow-ctl-integration-tests`, `task-sdk-integration-tests`, `airflow-e2e-tests`, `system-tests`), with pytest conventions (plain `assert`, `parametrize`, `time-machine.travel`, `AIRFLOW__CORE__UNIT_TEST_MODE=True`) and DB/integration gating (`--skip-db-tests`, `--integration`) (contributing-docs/09_testing.rst, chunk lines 2176-2213; contributing-docs/testing/unit_tests.rst, chunk lines 10253-10445).
- Merging is squash-and-merge with rebase-over-merge, Draft-until-green, a 5-open-PR cap for authors without write access, Apache license headers via prek, imperative titles with Gen-AI disclosure, and `{pr_number}.{significant|feature|bugfix|doc|misc}.rst` newsfragments validated by CI (contributing-docs/05_pull_requests.rst, chunk lines 1270-1383; contributing-docs/18_contribution_workflow.rst, chunk lines 3889-4076; contributing-docs/32_open_pull_request_limit.rst, chunk lines 5939-5981).
---
## Constraints
Development-only pinned dependency files used to iterate on CI image builds without `--upgrade-to-newer-dependencies`:

```bash
breeze ci-image build --python 3.11 --airflow-constraints-location constraints/constraints-3.11.txt
```
(constraints/README.md, chunk lines 44-46)

Regenerate from installed packages:

```bash
pip freeze | sort | \
    grep -v "apache_airflow" | \
    grep -v "apache-airflow==" | \
    grep -v "@" | \
    grep -v "/opt/airflow" > /opt/airflow/constraints/constraints-3.11.txt
```
(constraints/README.md, chunk lines 52-58)

Rule: the file may be committed for collaboration on a branch/fork but must be removed before merge to `main` (constraints/README.md, chunk lines 60-63).

## Merge entry requirements
Contribution workflow (contributing-docs/04_how_to_contribute.rst, chunk lines 1066-1134; contributing-docs/18_contribution_workflow.rst, chunk lines 3889-4076):
- PRs may open without a prior issue; parallel PRs for one issue are allowed and the better PR wins on technical merit.
- Entry labels: `kind:bug`, `kind:feature`, `good first issue`; providers explicitly extensible (operators/hooks/macros/executors welcome).
- Newsfragments `{pr_number}.{significant|feature|improvement|bugfix|doc|misc}.rst` in `airflow-core/newsfragments` or `chart/newsfragments` (CI validates the PR number; skip with the `skip newsfragment check` label).
- Keep PRs green and non-Draft for review; sync via rebase onto `upstream/main` (`git fetch upstream`, rebase, `git push --force-with-lease`).
- Remotes: `upstream` = `apache/airflow` (fetch), `origin` = personal fork (push); `main` = Airflow 3 (all PRs target it).

## Pull requests, commit identity, and open-PR limit
Before-PR checklist (contributing-docs/05_pull_requests.rst, chunk lines 1267-1353):
- Max 5 open PRs for contributors without write access; start as Draft until quality gates pass; include doctests/unit tests; follow coding style; no lint/CI regressions; no unresolved conversations; prefer `rebase` over merge; maintainer merges with Squash and Merge; Apache license header on new files (via prek); update docs/docstrings in same PR; small focused PRs; cherry-pick notes for Airflow 3.

Commit identity (chunk lines 1219-1258): merged author/co-author name+email become permanently public; verify with `git config --get user.name` / `git config --get user.email`; use GitHub `noreply` (`<id>+<username>@users.noreply.github.com`) via *Keep my email addresses private*; anonymization never retroactive and never covers co-authors.

Quality criteria (chunk lines 1360-1392): descriptive imperative title (no `feat:`/past tense), meaningful body, passing static checks (`prek run --from-ref main`), Gen-AI disclosure, coherent changes; failing PRs auto-converted to draft with explanatory comment.

Open-PR limit (contributing-docs/32_open_pull_request_limit.rst, chunk lines 5939-6087):
| Aspect | Rule |
|---|---|
| Limit | 5 concurrent open PRs, users without write access only |
| Counting | Drafts not yet counted (GitHub limitation); do not use drafts to evade |
| Freeing a slot | Merge or close |
| One-time closure | `dev/close_prs_over_open_pr_limit.py` closes excess, keeps maintainer-engaged PRs, labels `closed because of open PR limit` |
| Reopen | `gh pr reopen <PR_NUMBER> --repo apache/airflow` or push branch anew; restore deleted branch via `git fetch upstream pull/<PR_NUMBER>/head:<BRANCH_NAME>` |
| Bypass/exception | Via `.asf.yaml` bypass list (pending `apache/infrastructure-asfyaml#135`); appeals to PMC private list |

## Docs, chart, and language-SDK build notes
Doc builds (contributing-docs/11_documentation_building.rst, chunk lines 2523-2723): per-distro `conf.py` + shared `devel-common/doc` + `sphinx_ext`; commands `uv run --group docs build-docs [--autobuild] [PACKAGE_1 PACKAGE_2]`, `breeze build-docs --doc-only --clean fab`; Python 3.11 pin, inventory flags `--clean-inventory-cache` / `--clean-build` / `--refresh-airflow-inventories`.

## Static checks (prek)
Install/enable (contributing-docs/08_static_code_checks.rst, chunk lines 1905-1974):
```bash
uv tool install prek   # or: pipx install prek
prek install
prek install --hook-type pre-push
prek install -f   # replace legacy pre-commit
```

Run (chunk lines 2016-2068):
```bash
prek
prek mypy-airflow-core mypy-dev
prek mypy-airflow-core --all-files
prek --all-files
prek --last-commit
prek --from-ref main
prek --show-diff-on-failure
SKIP=ruff,rst-backticks prek --all-files
```
Prerequisites `xmllint` + `golang` (`sudo apt install libxml2-utils golang` / `brew install libxml2 golang`); Docker-based hooks may require local image rebuild; disable via `SKIP` list or `SKIP_BREEZE_PREK_HOOKS=true`; Go proxy failures fixed with `export GOPROXY=direct`; manual hooks via `prek --stage manual <hook-id>`; mypy split into `mypy-airflow-core`/`mypy-dev`/per-provider `breeze run mypy path/to/code` plus agent commands (`prek run ruff --from-ref <branch>`, `breeze verify`, `breeze ci selective-check`) embedded at chunk lines 2076-2089.

## Testing map
Index (contributing-docs/09_testing.rst, chunk lines 2176-2213): `unit_tests`, `integration_tests` (Breeze-only, needs Postgres/MySQL/Kerberos), `docker_compose_tests`, `k8s_tests`, `helm_unit_tests`, `system_tests` (GCP/AWS end-to-end), `task_sdk_integration_tests`, `airflow_ctl_tests`, plus `testing_packages` (RC distributions), `python_client_tests`, `dag_testing` (`dag.test()` / `airflow dags test example_branch_operator 2018-01-01`).

Frequently used commands:
```bash
breeze testing core-tests --skip-db-tests --backend none --use-xdist
pytest airflow-core/tests --skip-db-tests -n auto
breeze testing helm-tests [--test-type airflow_aux]
pytest chart/tests -n auto
breeze testing docker-compose-tests
breeze testing airflow-ctl-integration-tests
breeze testing task-sdk-integration-tests
breeze testing airflow-e2e-tests
breeze prod-image build --python 3.11
breeze release-management prepare-airflow-distributions
breeze release-management prepare-provider-distributions <PROVIDER...>
breeze k8s setup-env | create-cluster | build-k8s-image | deploy-airflow | tests | shell | k9s | dev [--deploy]
```
(contributing-docs/testing/*, chunk lines 8585, 8638-8650, 8798-8799, 8909-8943, 9127-9179, 9337-9406, 9931-9939, 10154-10160, 9447-9480)

Unit-test conventions (contributing-docs/testing/unit_tests.rst, chunk lines 10253-10445): pytest with plain `assert`, `parametrize`, `pytest.warns` (never `recwarn`); banned uncaptured `AirflowProviderDeprecationWarning`; mock `time.sleep`/`asyncio.sleep`; freeze time with `time-machine.travel(..., tick=False)`; `AIRFLOW__CORE__UNIT_TEST_MODE=True` loads `unit_tests.cfg`; test types `Always/API/CLI/Core/Operators/WWW/Providers/Other` + `All-Postgres/All-MySQL/All-Quarantined/All` + `Integration`; DB vs non-DB split (`--skip-db-tests`, `--backend none`, `-n auto`).

Integration specifics (chunk lines 8998-9205): enable via `breeze --integration mongo [--integration cassandra|all-testable|all]`; mark `@pytest.mark.integration("celery")`; run `pytest --integration mongo tests/integration`; new integrations add `scripts/ci/docker-compose/integration-<INTEGRATION>.yml` with pinned image, `restart: on-failure`, volume, and `2`-prefixed host ports.

System tests (contributing-docs/testing/system_tests.rst, chunk lines 9641-9787): `SYSTEM_TESTS_ENV_ID=SOME_RANDOM_VALUE`, opt-in executor `export _AIRFLOW__SYSTEM_TEST_USE_EXECUTOR=1`, run `pytest --system airflow-core/tests/system/example_empty.py` or `breeze testing system-tests ...`, forward host creds with `--forward-credentials` (`~/.aws`, `~/.azure`, `~/.config`, `~/.docker`, `~/.snowsql`).

## Dependencies, providers, and generated wiring
`pyproject.toml` sections (contributing-docs/13_airflow_dependencies_and_extras.rst, chunk lines 3038-3049): `[project.dependencies]`, `[project.optional-dependencies]` (e.g. `pip install apache-airflow[ssh]`), `[dependency-group.dev]` (installed by `uv sync`); >100 distributions linked by root-workspace `uv`; rules: never bump `project.version` (release manager only, except new distro `0.0.1/0.1.0/1.0.0`), never hand-add future cross-package `>=x.y.z` (release manager adds at joint release), keep specifiers open with commented upper-bounds and realistic lower-bounds, verify with `uv sync [--all-packages --all-extras]`.

Provider layout (contributing-docs/12_provider_distributions.rst, chunk lines 2805-2846):
```
PROVIDER
 |- pyproject.toml
 |- provider.yaml
 |- src/airflow/providers/PROVIDER   # hooks, operators, sensors, transfers
 |- docs
 \- tests/unit|integration|system
```
`provider.yaml` holds user-facing name, released versions, integrations/operators/hooks/sensors/transfers, connection types/extra-links/secret/auth/email/logging backends; auto-regenerated at release — do not hand-edit except dependencies; dependency changes finalized with `prek update-providers-dependencies --all-files` + `breeze ci-image build` (chunk lines 2854-2868).

Non-default extras (chunk lines 2873-2975): Shape A (apt-needed, e.g. `leveldb`/`libleveldb-dev`) adds a `[dependency-groups]` entry included from aggregate `ci-image` + `scripts/docker/install_os_dependencies.sh`; Shape B (proprietary SDK build, e.g. `ibmmq`) keeps the extra out of `ci-image`, registers in `PROVIDERS_NEEDING_PRE_EXTRAS_INSTALL` (`scripts/docker/entrypoint_ci.sh`), ships declarative `providers/<id>/pre_extras_install.yaml` (pinned `https://` + 64-char `sha256`, `extract_to` under `/opt/` or `/tmp/`, optional `fallback_ips`, `env` names `^[A-Z][A-Z0-9_]*$`) interpreted by `scripts/in_container/run_pre_extras_install.py`.

Hook-to-YAML migration (contributing-docs/23_provider_hook_migration_to_yaml.rst, chunk lines 4471-4578): replaces `get_connection_form_widgets()` / `get_ui_field_behaviour()` (+ `flask_appbuilder`/`wtforms`) with `provider.yaml: connection-types.{ui-field-behaviour,external-services,conn-fields}`; extract with `python scripts/generate_yaml_format_for_hooks.py [--provider docker|--hook-class airflow.providers.docker.hooks.docker.DockerHook|--update-yaml]`.

## Database migrations and API/CLI evolution
Alembic (contributing-docs/14_metadata_database_updates.rst, chunk lines 3190-3244):
```bash
breeze generate-migration-file -m "Add new field to db."
prek update-migration-references --all-files
```
Filenames normalized to `1234_A_B_C_<name>.py`; never reference ORM classes in migrations; rebase conflicts in `migrations-ref.rst` / version files resolved by re-running the hook; external apps subclass `airflow.utils.db_manager.BaseDBManager` + `alembic init` with separate `version_table`/`include_object`, wired via `[database] external_db_managers`.

SQLite round-trip (contributing-docs/26_migration_round_trip_check.rst, chunk lines 4871-4997): manual hook `prek run migration-round-trip --hook-stage manual --all-files` (CI job `Migration round-trip check` gated on `has-migrations`); convention `with disable_sqlite_fkeys(op):` as outermost block before any DML/DDL in any `upgrade`/`downgrade` using `op.batch_alter_table` on a parent table; driver `scripts/in_container/run_migration_round_trip.py` walks base→head→base per-revision on fresh engines; new NOT NULL columns require `SEED_VALUES` updates.

Execution API versioning (contributing-docs/19_execution_api_versioning.rst, chunk lines 4102-4175): Cadwyn CalVer; principles (new version per breaking schema/behavior change, keep all versions, migrations encapsulate changes, core logic version-agnostic); add `v2025_04_28.py`-style `VersionChange` (e.g. `AddConsumedAssetEventsField` with `schema(DagRun).field("consumed_asset_events").didnt_exist` + `@convert_response_to_previous_version_for(TIRunContext)`), cover old+new in tests; code under `airflow-core/src/airflow/api_fastapi/execution_api/versions/{head,v2025_04_28}`.

API endpoints (contributing-docs/16_adding_api_endpoints.rst, chunk lines 3682-3755): sources `api_fastapi/core_api/routes/{public,ui}` (public = stable/backward-compatible, UI = disposable); example `@dags_router.get("/dags") async def get_dags(*, limit: int = 100, offset: int = 0, tags: Annotated[list[str] | None, Query()] = None, ... session: SessionDep) -> DagCollectionResponse`; verify at `/docs`, extend Pydantic models, run `prek --all-files` to refresh `v2-rest-api-generated.yaml`.

CLI guide AIP-94 (contributing-docs/27_cli_implementation_guide.rst, chunk lines 5045-5149):
| Scenario | Where |
|---|---|
| New command achievable via Public API | `airflowctl` only (`airflow-ctl/src/airflowctl/ctl/commands/`, via `airflowctl.api.client/operations`) |
| New command not via Public API (db shell, migrations, process mgmt) | `airflow` CLI admin group, help marked `(admin only)` |
| Existing `airflow` remote command | Rewire to `airflowctl` HTTP client, drop SQLAlchemy/`session` |
Tests: `airflow-ctl/tests/` + `breeze testing airflow-ctl-integration-tests`; admin rewires: `airflow-core/tests/cli/`.

Node/UI build (contributing-docs/15_node_environment_setup.rst, chunk lines 3343-3418): `airflow/ui` React + Vite, `pnpm>=9`, `node>=20`; commands `pnpm install|dev|build|format|lint|test|coverage|codegen`; never hand-edit `/openapi-gen` output.

Helm chart engineering (contributing-docs/29_helm_chart_development.rst, chunk lines 5318-5508): chart keeps scheduler/api-server/dag-processor/triggerer/workers plus Flower, Redis-under-celery, PgBouncer, k8s-executor Jobs, OTel, per-component ingress; migration invariant (never remove without a working overlay); authoring rules: env-var config, bundles persistence model, owning-component params, single definition path, least-privilege defaults.

Language SDKs + execution arch (contributing-docs/30_new_language_sdk.rst, chunk lines 5562-5634; contributing-docs/31_task_execution_architecture.rst, chunk lines 5846-5891): coordinator `BaseCoordinator.execute_task` (`ExecutableCoordinator` + `AFBNDL01` trailer, `SubprocessCoordinator._build_execute_task_command(*, what: TaskInstanceDTO) -> tuple[list[str], str]`); supervisor binds two `127.0.0.1` TCP sockets, appends `--comm=<host>:<port> --logs=<host>:<port>`, contract `task-sdk/src/airflow/sdk/execution_time/schema/schema.json`; new coordinators live `task-sdk/src/airflow/sdk/coordinators/<language>/coordinator.py`.

## Truncated sources not fully quoted
The chunk explicitly truncates 17 files; claims above for those files use only the visible prefix, not guessed continuations: `03_contributors_quick_start.rst` (+20684 chars, chunk line 783), `05_pull_requests.rst` (+16283, line 1393), `07_local_virtualenv.rst` (+3464, line 1843), `08_static_code_checks.rst` (+3743, line 2146), `10_working_with_git.rst` (+2702, line 2476), `11_documentation_building.rst` (+3343, line 2744), `12_provider_distributions.rst` (+14274, line 2976), `13_airflow_dependencies_and_extras.rst` (+15323, line 3156), `15_node_environment_setup.rst` (+518, line 3646), `18_contribution_workflow.rst` (+6531, line 4076), `25_maintainer_pr_triage.md` (+5153, line 4830), `30_new_language_sdk.rst` (+10951, line 5804), `quick-start-ide/contributors_quick_start_pycharm_intellij.rst` (+1608, line 8332), `testing/integration_tests.rst` (+3362, line 9206), `testing/k8s_tests.rst` (+22225, line 9518), `testing/task_sdk_integration_tests.rst` (+2840, line 10090), `testing/unit_tests.rst` (+59145, line 10456).

**Covers:** `constraints/README.md`, `contributing-docs/01_roles_in_airflow_project.rst`, `02_how_to_communicate.rst`, `03_contributors_quick_start.rst`, `03a_contributors_quick_start_beginners.rst`, `04_how_to_contribute.rst`, `05_pull_requests.rst`, `06_development_environments.rst`, `07_local_virtualenv.rst`, `08_static_code_checks.rst`, `09_testing.rst`, `10_working_with_git.rst`, `11_documentation_building.rst`, `12_provider_distributions.rst`, `13_airflow_dependencies_and_extras.rst`, `14_metadata_database_updates.rst`, `15_node_environment_setup.rst`, `16_adding_api_endpoints.rst`, `17_architecture_diagrams.rst`, `18_contribution_workflow.rst`, `19_execution_api_versioning.rst`, `20_debugging_airflow_components.rst`, `21_keycloak_client_settings.rst`, `23_provider_hook_migration_to_yaml.rst`, `24_proposing_best_practices_and_air_rules.rst`, `25_maintainer_pr_triage.md`, `26_migration_round_trip_check.rst`, `27_cli_implementation_guide.rst`, `28_example_dag_review_checklist.rst`, `29_helm_chart_development.rst`, `30_new_language_sdk.rst`, `31_task_execution_architecture.rst`, `32_open_pull_request_limit.rst`, `README.rst`, `images/diagram_*.py` + `.md5sum`, `mprocs/MPROCS_QUICK_REFERENCE.md`, `mprocs/mprocs.yaml`, `quick-start-ide/README.rst` + `contributors_quick_start_{codespaces,gitpod,pycharm_intellij,vscode}.rst`, `testing/{README,airflow_ctl_tests,airflow_e2e_tests,dag_testing,docker_compose_tests,helm_unit_tests,integration_tests,k8s_tests,python_client_tests,system_tests,task_sdk_integration_tests,testing_packages,unit_tests}.rst`
