> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** Repository-root files define ignored paths, lint/type/test hooks, Windows CI, release history, upgrade rules, pytest bootstrapping, OSS-to-internal sync, and the Dagster Plus Run API plan/spec.
## Key points
- `.dockerignore` excludes 8 patterns from Docker build context, including `.git/`, `**/__pycache__/`, `**/*.egg-info/`, `**/node_modules/`, and `**/venv/` (.dockerignore:1-9).
- `.gitattributes` marks `*.py` for Python diff and `uv.lock` plus `*.ambr` as linguist-generated (.gitattributes:1-3).
- `.gitignore` (196 lines) ignores build/test/IDE artifacts while explicitly un-ignoring `!docs/docs/guides/build` and `!examples/docs_snippets/docs_snippets/guides/build` (.gitignore:58-59).
- `.pre-commit-config.yaml` runs `ruff format` and `ruff check --fix --exit-non-zero-on-fix` on pre-commit and `just quick-ty` for `ty` on pre-push with `language: system` and `pass_filenames: false` (.pre-commit-config.yaml:4-28).
- `azure-pipelines.yml` runs Windows (`windows-2025`) tox suites for `dagster` core test groups (`api_tests`, `cli_tests`, `general_tests`, `launcher_tests`, `daemon_tests`, `daemon_sensor_tests`, `scheduler_tests`) plus `dagster-dg-cli` on Python 3.12 (azure-pipelines.yml:7-22).
- `conftest.py` conditionally registers `dagster._utils.test.quarantine` only when importable, silences `BetaWarning`/`PreviewWarning`/`SupersessionWarning`, and skips `integration`-marked tests when `CI_DISABLE_INTEGRATION_TESTS` is set (conftest.py:32-44, conftest.py:50-56, conftest.py:67-73).
- `copy.bara.sky` syncs `master` to `dagster-io/internal` with `mode = "ITERATIVE"`, `custom_rev_id = "Dagster-RevId"`, `origin_files = glob(["**"])`, `destination_files = glob(["dagster-oss/**"])`, and renames yarn files to `oss.*` (copy.bara.sky:9-16, copy.bara.sky:27-33, copy.bara.sky:46-52).
- `RUN_API_SPECIFICATION.md` / `RUN_API_IMPLEMENTATION_PLAN.md` define the `dg api run get <run-id>` and `dg api run-events get <run-id>` (plan) / `dg plus api run events <run-id>` (spec) interface with `--type`, `--step`, `--limit`, and `--json` options over a CLI → REST API → GraphQL 3-layer architecture (RUN_API_SPECIFICATION.md:1450-1464, RUN_API_IMPLEMENTATION_PLAN.md:1017-1039, RUN_API_IMPLEMENTATION_PLAN.md:1043).
---
## Ignore, attributes, and formatting exclusions
`.dockerignore` (9 lines, verbatim):

```
.git/
**/.tox/
**/__pycache__/
**/*.egg-info/
**/node_modules/
**/*.pyc
**/.next/
**/venv/
```

`.gitattributes` (4 lines, verbatim):

```
*.py diff=python
**/uv.lock linguist-generated
**/*.ambr linguist-generated
```

`.gitignore` selects (verbatim excerpts):

```
__pycache__/
*.py[cod]
*$py.class
*.so
.env*
!.env.example
.venv
venv/
.ruff_cache/
.mypy_cache/
.telemetry
*.duckdb
```

with documented exceptions preserving built guides:

```
!docs/docs/guides/build
!examples/docs_snippets/docs_snippets/guides/build
```

`.prettierignore` excludes only two broken-syntax fixtures from formatting (verbatim):

```
python_modules/dagster/dagster_tests/components_tests/integration_tests/integration_test_defs/validation/invalid_yaml_invalid_char/defs.yaml
python_modules/dagster/dagster_tests/components_tests/integration_tests/integration_test_defs/validation/invalid_yaml_missing_quote/defs.yaml
```

## Dev environment and pre-commit hooks
`.gitpod.yml` provisions a `/workspace/venv`, runs `just dev_install`, zips/unzips the venv across init/command phases, and opens port `3000` with `onOpen: open-browser` (.gitpod.yml:1-18, verbatim `tasks`/`ports` block in chunk).

`.mcp.json` is an empty server map (verbatim):

```json
{
  "mcpServers": {}
}
```

`.pre-commit-config.yaml` hook table:

| Hook id | Entry | Args | Stage | Language |
|---|---|---|---|---|
| `ruff-format` | `ruff` | `format` | pre-commit (`default_stages`) | `system`, `pass_filenames: false` |
| `ruff-lint` | `ruff` | `check, --fix, --exit-non-zero-on-fix` | pre-commit | `system`, `pass_filenames: false` |
| `ty` | `just quick-ty` | — | pre-push only | `system`, `pass_filenames: false`, `types: [python]` |

The `ty` entry explicitly avoids ty's provided hook in favor of `scripts/run-ty.py` environment management (.pre-commit-config.yaml:17-18).

## Windows CI
`azure-pipelines.yml` (60 lines): `trigger` on `master` and `windows/*`, `pr: none`, matrix over `py3_versions: ["3.12"]` × `dagster_core_py3_env_suffixes` (azure-pipelines.yml:1-22). Exact suffix list: `api_tests`, `cli_tests`, `general_tests`, `launcher_tests`, `daemon_tests`, `daemon_sensor_tests`, `scheduler_tests` (azure-pipelines.yml:15-21). Each matrix entry sets `PACKAGE_ROOT`, `PATH_BACK_TO_REPO_ROOT`, `DAGSTER_GIT_REPO_DIR`, `TOX_ENV`, and `PYTHON_VERSION`, with `PYTHONUTF8: "1"`, then runs `pip install "tox<4.0.0" uv` and `tox -e $env:TOX_ENV` under PowerShell `UsePythonVersion@0` (azure-pipelines.yml:23-59).

## Changelog and upgrade guide
`CHANGES.md` (7094 lines in chunk header) opens with `# Changelog` and `## 1.13.26 (core) / 0.29.26 (libraries)`, with `### Breaking Changes`, `### New`, `### Bugfixes`, `### Documentation` sections; e.g. `dagster-dbt` no longer installs `dbt-core` (use `dagster-dbt[dbt-core]` extra) (CHANGES.md:365-371). Content after 1.13.21 was truncated in the chunk — full release history beyond that point is not covered here.

`MIGRATION.md` (2010 lines in chunk header) opens with `# Upgrading Dagster` and per-release sections (e.g. `## Upgrading to 1.13.0`, `## Upgrading to 1.12.0`, `## Upgrading to 1.11.0`), with before/after Python rewrites such as replacing `external_assets_from_specs([AssetSpec("my_asset")])` with `Definitions(assets=[AssetSpec("my_asset")])` and `deps=AssetKey("upstream")` with `deps=[AssetDep("upstream")]` (MIGRATION.md:768-807). Content after 1.9.0-era `AssetExecutionContext` discussion was truncated in the chunk.

## Developer guide and pytest root
`CLAUDE.md` (121 lines) is the development guide: package locations in `.claude/python_packages.md`, workflows in `.claude/dev_workflow.md` and `.claude/ui_workflow.md`, mandatory `just ruff` after every Python edit, `uv` instead of `pip`, `DAGSTER_GIT_REPO_DIR` for absolute paths, `gt log` for PR stacks, and never `git push` directly (CLAUDE.md:492-612, verbatim commands `just dev_install`, `just ruff`, `just ty`, `just quick-ty`, `pytest path/to/tests/` in chunk).

`conftest.py` (59 lines, verbatim core):

```python
def _module_available(name: str) -> bool:
    try:
        return importlib.util.find_spec(name) is not None
    except ImportError:
        return False

pytest_plugins = (
    ["dagster._utils.test.quarantine"]
    if _module_available("dagster._utils.test.quarantine")
    else []
)
```

plus warning filters for `BetaWarning`, `PreviewWarning`, `SupersessionWarning` (guarded by `try/except ImportError`), `pytest_configure` printing `+++ Running :pytest: PyTest` on Buildkite, and `pytest_runtest_setup` skipping `integration`-marked tests when `CI_DISABLE_INTEGRATION_TESTS` is set (conftest.py:46-74).

## Copybara sync and Run API docs
`copy.bara.sky` (84 lines) defines `core.workflow(name="sync-internal", ...)` from `git.origin(url="file:///workspace/build/buildkite", ref="master", describe_version=False)` to `git.destination(url="https://github.com/dagster-io/internal.git", fetch="master", push="master")` (copy.bara.sky:9-25). Key transformations (verbatim names): `core.dynamic_transform(impl=_skip_synced_from_internal)` skipping commits with `Internal-RevId` label, `core.move("js_modules/.yarnrc.yml", "js_modules/.yarnrc.oss.yml")`, `core.move("js_modules/package.json", "js_modules/package.oss.json")`, `core.move("js_modules/yarn.lock", "js_modules/yarn.oss.lock")`, `core.move("", "dagster-oss")` (copy.bara.sky:18-34).

`RUN_API_IMPLEMENTATION_PLAN.md` (742 lines in chunk header) specifies the CLI → REST API → GraphQL 3-layer architecture for `dg api run get <run-id>` (`--json`) and `dg api run-events get <run-id>` (`--type`, `--step`, `--limit` default 100, `--json`), with Pydantic schemas (`Run`, `RunEvent`, `RunEventList`, `RunStatus`, `RunEventLevel`), GraphQL adapters (`RUN_METADATA_QUERY` on `runOrError(runId:)`, `RUN_EVENTS_QUERY`/`CliRunEventsQuery` on `logsForRun`), and `DgApiRunApi.get_run` / `DgApiRunEventApi.get_events` classes (RUN_API_IMPLEMENTATION_PLAN.md:1013-1047, RUN_API_IMPLEMENTATION_PLAN.md:1057-1128, RUN_API_IMPLEMENTATION_PLAN.md:1332-1421). CLI-command source after `cli/api/run.py` imports was truncated in the chunk.

`RUN_API_SPECIFICATION.md` (411 lines) specifies `dg plus api run events <run-id> [OPTIONS]` with option table (`--type` comma-separated event types, `--step` case-insensitive partial match, `--limit` integer default 100, `--json` flag), human-readable and JSON output/error examples, `RunEvent`/`RunEventLevel`/`RunEventList` models with `Config.from_attributes = True`, `CliRunEventsQuery($runId: ID!, $limit: Int, $afterCursor: String)` returning union `EventConnection | PythonError | RunNotFoundError`, client-side `_filter_events_by_type` / `_filter_events_by_step` helpers, cursor pagination (`cursor`/`hasMore`/`afterCursor`), and Plus auth headers `Dagster-Cloud-Api-Token`, `Dagster-Cloud-Organization`, `Dagster-Cloud-Deployment` against `{organization_url}/graphql` (RUN_API_SPECIFICATION.md:1447-1464, RUN_API_SPECIFICATION.md:1542-1584, RUN_API_SPECIFICATION.md:1592-1628, RUN_API_SPECIFICATION.md:1688-1721, RUN_API_SPECIFICATION.md:1818-1838).

`TODO.md` (3 lines, verbatim):

```
- Support top-level fields (e.g. post-processing) better
- Union fields (e.g. partitions_defs)
```

Truncated files in this chunk (contents beyond the cut are not covered): `CHANGES.md` (cut at 1.13.21 era, 584531 more characters noted), `MIGRATION.md` (cut at 1.9.0-era executor discussion, 96295 more characters noted), `RUN_API_IMPLEMENTATION_PLAN.md` (cut inside `cli/api/run.py`, 9733 more characters noted).

**Covers:** `.dockerignore`, `.gitattributes`, `.gitignore`, `.gitpod.yml`, `.mcp.json`, `.pre-commit-config.yaml`, `.prettierignore`, `azure-pipelines.yml`, `CHANGES.md`, `CLAUDE.md`, `conftest.py`, `copy.bara.sky`, `MIGRATION.md`, `RUN_API_IMPLEMENTATION_PLAN.md`, `RUN_API_SPECIFICATION.md`, `TODO.md` (repo root)
