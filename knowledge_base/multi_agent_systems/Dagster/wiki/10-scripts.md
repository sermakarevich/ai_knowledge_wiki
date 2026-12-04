[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** `scripts/` is the repo's build, release, codegen, and developer-maintenance toolbox for scaffolding packages, checking schemas/changelogs, generating GraphQL/Airbyte code, and benchmarking or profiling workflows.
## Key points
- `benchmark-dg-perf.py` times a full `create-dagster` + `dg scaffold/list/check` workflow against per-step thresholds overridable via `BENCHMARK_DG_PERF_<STEP>` env vars (scripts/benchmark-dg-perf.py:27-85).
- `build_and_publish.sh` releases one package via Buildkite metadata (`package-to-release-path`, `version-to-release`), detecting `pyproject.toml` vs `setup.py` type and rewriting `version`/`__version__` before `python3 -m build` and `twine upload` (scripts/build_and_publish.sh:294-391).
- `check_changelog.py` asserts a given `version` has an entry in `CHANGES.md`, optionally fetching it from the tip of a remote `--branch` with token-authenticated `git fetch` (scripts/check_changelog.py:482-508).
- `check_schemas.py` walks all `dagster._core.storage.*.schema` modules and rejects MySQL-incompatible columns: bare `db.String`, `db.Text` with `unique=True`, and `CURRENT_TIMESTAMP` server defaults (scripts/check_schemas.py:527-576).
- `create_dagster_package.py` scaffolds a new `dagster-*` library under `python_modules/libraries/` from Jinja templates in `scripts/templates_create_dagster_package` plus an Sphinx `api-docs` stub (scripts/create_dagster_package.py:610-717).
- `generate_graphql.py` regenerates OSS UI GraphQL artifacts (`schema.graphql`, `possibleTypes.generated.json`, `*.types.ts`, `permissions.json`) from `dagster_graphql.schema.create_schema`, and conditionally Cloud/REST artifacts when `dagster_cloud_dagit` is importable (scripts/generate_graphql.py:1496-1628).
- `install_dev_python_modules.py` installs the full dev checkout as editable `uv pip install -e` targets with `--system`, `--include-prebuilt-grpcio-wheel`, and `--config-settings editable-mode=compat` flags (scripts/install_dev_python_modules.py:1713-1868).
- `run-ty.py` runs the `ty` type-checker per declared `--env-dir` environment (`pyproject.toml` with `[tool.ty.*]` plus `uv.lock`, synced via `uv sync`), supporting `--all`, `--diff`, `--env`, `--rebuild`, `--update-pins`, and `--skip-typecheck` modes (scripts/run-ty.py:1984-2079).
---
## Performance benchmarking
Times `create-dagster project --uv-sync` plus `dg scaffold defs asset|resources|DefsFolderComponent`, `dg list components|component-tree|defs|envs|registry-modules`, and `dg check yaml|defs`, asserting each duration is under its `CommandThresholds` entry (scripts/benchmark-dg-perf.py:71-215):
```python
thresholds = CommandThresholds(
    create_project=float(os.getenv("BENCHMARK_DG_PERF_CREATE_PROJECT", "1.0")),
    scaffold_asset=float(os.getenv("BENCHMARK_DG_PERF_SCAFFOLD_ASSET", "2.0")),
    check_yaml=float(os.getenv("BENCHMARK_DG_PERF_CHECK_YAML", "2.0")),
    check_defs=float(os.getenv("BENCHMARK_DG_PERF_CHECK_DEFS", "2.0")),
)
```
Config / flags:

| Flag / env | Meaning |
|---|---|
| `--latest-release` | Use `uvx create-dagster@latest` instead of local checkout (scripts/benchmark-dg-perf.py:41-48) |
| `DAGSTER_GIT_REPO_DIR` | Required; locates local editable `dg` checkout (scripts/benchmark-dg-perf.py:56-61) |
| `BENCHMARK_DG_PERF_<STEP_NAME>` | Per-step threshold override in seconds, e.g. `BENCHMARK_DG_PERF_CREATE_PROJECT` (scripts/benchmark-dg-perf.py:27-33) |

Helpers `_time_command(cmd, cwd=None, timeout=120)` wraps `subprocess.run(..., capture_output=True, text=True, timeout=timeout, check=True)` and `_report_step_result(actual_time, threshold, command_name)` prints `✓`/`x` with `click.secho` (scripts/benchmark-dg-perf.py:223-253). Thresholds record is:
```python
@record
class CommandThresholds:
    create_project: float
    scaffold_asset: float
    # ... scaffold_resource, scaffold_defs_folder_component, list_defs,
    # list_components, list_component_tree, list_envs, list_registry_modules,
    # check_defs, check_yaml
```
(scripts/benchmark-dg-perf.py:256-270).
## Build and publish
`scripts/build_and_publish.sh:294-411` reads Buildkite metadata, checks out `$BUILDKITE_BRANCH`, validates `PACKAGE_TO_RELEASE_PATH`, detects `PACKAGE_TYPE="pyproject"|"setup_py"`, infers `VERSION_TO_RELEASE` by incrementing the patch field when unset, enforces `rc`/`post` suffixes for weekly (non-fixed-version) packages, rewrites versions via `$SED -i`, copies to `package_prerelease/`, builds and uploads, then commits and tags:
```sh
PACKAGE_TO_RELEASE_PATH=$(buildkite-agent meta-data get package-to-release-path)
VERSION_TO_RELEASE=$(buildkite-agent meta-data get version-to-release --default '')
python3 -m build
python3 -m twine upload --username "__token__" --password "$PYPI_TOKEN" --repository pypi dist/* --verbose
git tag "$PACKAGE_NAME/v$VERSION_TO_RELEASE"
```
Requires `gsed` on macOS (`brew install gnu-sed`) (scripts/build_and_publish.sh:281-292) and only pushes the branch back when `HAS_FIXED_VERSION=1` (scripts/build_and_publish.sh:406-410).
## Changelog checks and generation
`check_changelog.py` entrypoint takes positional `version` and optional `--branch` (scripts/check_changelog.py:482-489); helpers are `_get_release_version(change_name)` (`change_name.split(" ")[0]`), `_fetch_branch(branch)`, `_read_changes_from_branch_tip(branch)`, `_read_changes_from_local()` (scripts/check_changelog.py:424-479). Auth uses `ELEMENTL_DEVTOOLS_PAT` as a `AUTHORIZATION: basic` header with `url.https://github.com/.insteadOf=git@github.com:` rewrite, never embedding the token in the URL (scripts/check_changelog.py:428-457). Validation splits `CHANGES.md` on `re.split(r"\n#+ (\d+\.\d+\.\d+.*)\n", changes)` and asserts `version in release_name_by_version` (scripts/check_changelog.py:498-508).
`generate_changelog.py` (1435 lines; chunk content truncated after commit-message parsing at `scripts/generate_changelog.py:1462`) defines repo constants `GITHUB_URL="https://github.com/dagster-io"`, `OSS_ROOT`, `CHANGELOG_PATH = OSS_ROOT / "CHANGES.md"`, `CHANGELOG_HEADER="## Changelog"`, `IGNORE_TOKEN="NOCHANGELOG"`, `CATEGORY_ORDER=["New","Bugfixes","Documentation","Dagster Plus"]` (scripts/generate_changelog.py:1134-1158), plus `Author`/`ParsedCommit` dataclasses with `is_external`, `primary_author`, `pr_url`, and GitHub-API username/body fetchers (scripts/generate_changelog.py:1171-1389); remaining generation logic was cut in the chunk and is not summarized here.
## Schema compatibility check
`scripts/check_schemas.py:527-596` enumerates `dagster._core.storage` submodules ending in `schema` via `pkgutil.walk_packages` and calls `check_schema_compat` on each `db.Table`, delegating to `validate_column`:
```python
if (
    isinstance(column.type, db.String)
    and not isinstance(column.type, (db.Text, db.Unicode))
    and column.type.length is None
):
    raise Exception(f"Column {column} is type VARCHAR; ... Use either a fixed-length db.String(123) or db.Text instead.")
elif isinstance(column.type, db.Text) and column.unique:
    raise Exception(f"Column {column} is type TEXT and has a UNIQUE constraint; ... Use MySQLCompatibilityTypes.UniqueText ...")
```
A third rule rejects `server_default` `TextClause("CURRENT_TIMESTAMP")` without precision in favor of `dagster._core.storage.sql.py::get_sql_current_timestamp()` (scripts/check_schemas.py:566-575).
## New-library scaffolding
`create_dagster_package.py` exposes `@click.command() create_dagster_package` with required `--name/-n` (`type=click.STRING`) and internal `_make_dagster_package(package_name: str)` (scripts/create_dagster_package.py:729-743). It requires the name to start with `dagster-` and `DAGSTER_GIT_REPO_DIR` to be set, then creates `python_modules/libraries/<hyphen>/<{underscore},{underscore}_tests>/` and renders Jinja templates from `scripts/templates_create_dagster_package` (scripts/create_dagster_package.py:610-632):
```python
files_to_create = {
    "LICENSE": {...}, "README.md": {...}, "pyproject.toml": {...},
    "tox.ini": {...}, "py.typed": {...}, "version.py": {...},
    "test_version.py": {...}, "__init__.py": {...},
}
```
It also writes an empty `tests/__init__.py` and `docs/sphinx/sections/api/apidocs/libraries/<package>.rst` from `api-docs.rst.tmpl`, reporting TODO files in `pyproject.toml`, `tox.ini`, and the docs stub (scripts/create_dagster_package.py:696-726).
## Airbyte codegen (truncated)
`scripts/gen_airbyte_classes.py` (590 lines; chunk truncated after `create_connector_class_definition` header at `scripts/gen_airbyte_classes.py:1090-1100`, 9044 chars omitted) maps JSON-schema types via `TYPE_MAPPING={"string":"str","integer":"int","number":"float","boolean":"bool"}` and `CHECK_MAPPING` to `check.*_param` calls (scripts/gen_airbyte_classes.py:788-801), sanitizes names with `_remove_invalid_chars`/`_to_class_name` avoiding `KEYWORDS=["None","Any","Union","List","Dict","Optional","T"]` (scripts/gen_airbyte_classes.py:769-785), models fields as `SchemaType` subclasses `RawType|ListType|OptType|UnionType` with `annotation()`/`get_check()`/`add_description()` (scripts/gen_airbyte_classes.py:804-933), parses specs in `get_class_definitions(name, schema)` handling `oneOf`, `object`, list-typed, and `array` fields plus `required`→`OptType` wrapping (scripts/gen_airbyte_classes.py:936-1012), and emits code from `CLASS_TEMPLATE`, `SOURCE_TEMPLATE` (`GeneratedAirbyteSource`), `DESTINATION_TEMPLATE` (`GeneratedAirbyteDestination`) via `create_nested_class_definition` (scripts/gen_airbyte_classes.py:1015-1087). Connector-level emission and CLI details were cut and are not summarized.
## GraphQL codegen
`scripts/generate_graphql.py:1468-1634` sets `REPO_ROOT=Path(__file__).resolve().parent.parent`, `UI_CORE=REPO_ROOT/"js_modules"/"ui-core"`, `REST_RESOURCES=.../"dagster-rest-resources"`, plus internal `APP_CLOUD` paths (scripts/generate_graphql.py:1486-1493). Core helpers:
```python
def schema_to_sdl(graphql_schema: GraphQLSchema) -> str: ...
def write_and_prettify(path: Path, content: str, *, cwd: Path): ...
def generate_oss_schema(gql_schema: GraphQLSchema): ...
def generate_oss_possible_types(gql_schema: GraphQLSchema): ...
def generate_oss_types(): ...
def generate_oss_permissions(): ...
```
`generate_oss_types` deletes old `src/**/types` dirs, runs `yarn graphql-codegen`, then appends `{operation}Version` constants from `client.json`; `generate_oss_permissions` writes `permissions.json` from `[ {"permission": p.value} for p in Permissions ]` (scripts/generate_graphql.py:1538-1575). `main()` builds `create_schema().graphql_schema`, always regenerates OSS artifacts, and only regenerates App Cloud schema + `ariadne-codegen` REST artifacts when `dagster_cloud_dagit` imports successfully (scripts/generate_graphql.py:1609-1630).
## Dependency and environment utilities
`get_recent_pypi_changes.py` (61 lines) lists the venv via `uv pip list | cut -f1 -d ' '`, skips `dagster`-named libs, queries `https://pypi.org/pypi/<library>/json`, and prints releases newer than `LAST_N_DAYS = 7` (scripts/get_recent_pypi_changes.py:1650-1699). `install_dev_python_modules.py` (175 lines) declares `argparse` flags `-q/--quiet` (count), `packages` (nargs `*`), `--include-prebuilt-grpcio-wheel`, `--system` (scripts/install_dev_python_modules.py:1713-1726); `main(quiet, extra_packages, include_prebuilt_grpcio_wheel, system)` builds a single `uv pip install [-e <path> ...] [--system] [--find-links <grpcio wheels>] [--config-settings editable-mode=compat] [numpy>=2.1.0 on 3.13+]` covering `dagster[pyright,ruff,test]`, `dagster-graphql`, `dagster-webserver`, `dagit`, and dozens of `dagster-*` libraries, gating `clickhouse/duckdb/wandb/airflow` extras to `sys.version_info <= (3,12)` (scripts/install_dev_python_modules.py:1744-1868).
## Profiling helper
`scripts/object_profile.py:1883-1958` benchmarks instantiating `SerializableEntitySubset(key=fixed_key, value=False)` where `fixed_key = AssetKey("asset_key")`, via `make_one(i=0)`/`make_n(n)` plus `cpu_profile(n)` (`cProfile`), `mem_profile(n)` (`memray.Tracker` + `memray summary`), and `timing()` (`timeit.autorange`/`repeat(5)` with `fmt_time` ns/µs/ms/s formatting); `__main__` runs all three with `n = 50_000`.
## Type-check runner (truncated)
`scripts/run-ty.py` (868 lines; chunk truncated mid-`get_params` at `scripts/run-ty.py:2340-2345`, ~18548 chars omitted) declares `prog="run-ty"` with flags `--all`, `--diff`, `--env-dir` (append, needs `pyproject.toml` with `[tool.ty.*]` + `uv.lock`), `--env/-e`, `--json`, `--no-cache`, `--rebuild/-r`, `--update-pins`, `--skip-typecheck`, plus positional `paths` (scripts/run-ty.py:1984-2086), typed dicts `Params|Position|TyDiagnostic|Diagnostic|Summary|TyOutput|RunResult|EnvSpec` (scripts/run-ty.py:2093-2159), env registry `_TY_ENV_ROOT_DIR="ty"`, `_ENVS`, `_project_root_for_env` (OSS envs anchor at `dagster-oss/`, others at workspace root), `_build_env_spec`, `initialize_envs`, `get_env`, and pin resolution `get_dagster_ty_version()` (workspace `dependency-groups.dev ty==` first, else `python_modules/dagster` `[project.optional-dependencies].ty`) with `load_env_ty_config`/`load_env_include_paths` (scripts/run-ty.py:2165-2318). Diff-routing, execution, and reporting logic were cut and are not summarized.
## Package scaffolding templates
`scripts/templates_create_dagster_package/` holds 9 Jinja/license stubs rendered by `create_dagster_package.py` (scripts/create_dagster_package.py:631-694): `LICENSE.tmpl` (Apache-2.0, 202 lines, `scripts/templates_create_dagster_package/LICENSE.tmpl:2352-2552`), `README.md.tmpl` (`# {{ hyphen_name }}` + apidocs link, 5 lines), `__init__.py.tmpl` (`DagsterLibraryRegistry.register("{{ hyphen_name }}", __version__)`), `api-docs.rst.tmpl` (TODO docs stub), `py.typed.tmpl` (`partial`), `pyproject.toml.tmpl` (`name="{{ hyphen_name }}"`, `version="1!0+dev"`, `dagster==1!0+dev` dep, `requires-python=">=3.10,<3.15"`), `test_version.py.tmpl` (`assert __version__`), `tox.ini.tmpl` (`uv pip install`, `pytest -vv ./{{ underscore_name }}_tests`), `version.py.tmpl` (`__version__ = "1!0+dev"`) (scripts/templates_create_dagster_package/:2555-2673).
**Covers:** `scripts/benchmark-dg-perf.py`, `scripts/build_and_publish.sh`, `scripts/check_changelog.py`, `scripts/check_schemas.py`, `scripts/create_dagster_package.py`, `scripts/gen_airbyte_classes.py` (truncated), `scripts/generate_changelog.py` (truncated), `scripts/generate_graphql.py`, `scripts/get_recent_pypi_changes.py`, `scripts/install_dev_python_modules.py`, `scripts/object_profile.py`, `scripts/run-ty.py` (truncated), `scripts/templates_create_dagster_package/`
