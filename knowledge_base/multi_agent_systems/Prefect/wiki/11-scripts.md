[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` directory holds standalone dev, release, docs-generation, CI-guard, and test-harness helper scripts run from the repo root.
## Key points
- `all_links_should_be_ok.py` fails the build when any HTTP link is unreachable, probing with `HEAD` then `GET` on `405/403` and exiting `1` on broken links (scripts/all_links_should_be_ok.py:42-49, scripts/all_links_should_be_ok.py:143-145).
- Three release-notes scripts cover all-history backfill (`backfill_release_notes.py`), single upcoming core release (`prepare_release_notes.py`), and per-integration-package notes from `git log` + `gh` (`prepare_integration_release_notes.py`) (scripts/backfill_release_notes.py:1-20, scripts/prepare_release_notes.py:1-20, scripts/prepare_integration_release_notes.py:1-20).
- Six docs/schema generators are run together by `run_precommit_generation_scripts.py` via `ProcessPoolExecutor`: `generate_mintlify_openapi_docs.py`, `generate_settings_schema.py`, `generate_settings_ref.py`, `generate_settings_types.py`, `generate_api_ref.py`, `generate_prefect_yaml_schema.py` (scripts/run_precommit_generation_scripts.py:40-52).
- `generate_cli_docs.py` introspects the Cyclopts `_app` into `BuildDocsContext` trees and renders one MDX file per command through `templates/docs_template.jinja` with MDX escaping (scripts/generate_cli_docs.py:1097-1164, scripts/generate_cli_docs.py:1167-1230, scripts/templates/docs_template.jinja:1-30).
- CI guards catch silent no-ops and gaps: `check_pyright_report.py` fails on `filesAnalyzed==0` or `errorCount>0` or status `>1`, `pyright_diff.py` diffs base/new JSON to a markdown table of new errors, and `verify_test_selection.py` requires every `tests/**/*.py` file to be covered by the `run-tests` matrix in `python-tests.yaml` (scripts/check_pyright_report.py:51-56, scripts/check_pyright_report.py:64-80, scripts/pyright_diff.py:30-33, scripts/verify_test_selection.py:1-10).
- Dev/build/test helpers pin and run environments: `generate-lower-bounds.py` rewrites `requirements.txt` to `==` lower bounds, `build-all-dev-images` builds `3.11-3.14` × `''/conda` dev images, `entrypoint.sh` installs `$EXTRA_PIP_PACKAGES`, and `wait-for-server.py` polls `client.api_healthcheck()` until healthy or timeout (scripts/generate-lower-bounds.py:1-30, scripts/build-all-dev-images:6-12, scripts/entrypoint.sh:11-20, scripts/wait-for-server.py:8-21).
- `collections-manager` (typer app with `test`, `list_collections`, `run_function`) plus `validate_collection_view_content.py` (fastjsonschema `flow/worker/block` schemas) manage `src/integrations` packages, while `proxy-test/` (FastAPI echo server + squid `docker-compose.yml` + `client.py`) verifies websockets through a proxy (scripts/collections-manager:37-38, scripts/collections-manager:75-95, scripts/validate_collection_view_content.py:11-25, scripts/proxy-test/server.py:5-11, scripts/proxy-test/client.py:9-16).
---
## Link checker (`all_links_should_be_ok.py`)
Scans glob-selected files and fails the build if any HTTP link is unreachable (scripts/all_links_should_be_ok.py:103-105):

```python
parser = argparse.ArgumentParser(
    description="Fail the build if any HTTP link is unreachable."
)
parser.add_argument("include", nargs="+", help="Glob pattern(s) to scan.")
parser.add_argument(
    "--exclude", nargs="*", default=[], help="Glob pattern(s) to skip."
)
parser.add_argument(
    "--ignore-url",
    nargs="*",
    default=("http://localhost", "https://localhost"),
    metavar="PREFIX",
    help="URL prefixes to ignore.",
)
parser.add_argument("-c", "--concurrency", type=int, default=50)
```

| Flag | Default | Meaning |
|---|---|---|
| `include` (positional, `nargs="+"`) | — | Glob patterns to scan |
| `--exclude` | `[]` | Glob patterns to skip |
| `--ignore-url` | `("http://localhost", "https://localhost")` | URL prefixes to ignore |
| `-c` / `--concurrency` | `50` | AnyIO semaphore concurrency |

Probe logic (verbatim, scripts/all_links_should_be_ok.py:42-49):

```python
async def _probe(client: httpx.AsyncClient, url: str) -> LinkResult:
    try:
        r = await client.head(url, follow_redirects=True)
        if r.status_code in {405, 403}:
            r = await client.get(url, follow_redirects=True)
        return LinkResult(url, r.status_code, 200 <= r.status_code < 400, frozenset())
    except Exception as exc:
        return LinkResult(url, None, False, frozenset(), str(exc))
```

Extraction skips template tokens `{var}` and ignored prefixes, processes files in chunks of `100` with `anyio.create_task_group()` (scripts/all_links_should_be_ok.py:69-100). Exit contract: `sys.exit(2)` on no files to scan, `sys.exit(1)` with `N broken link(s) detected.` on failures (scripts/all_links_should_be_ok.py:125-127, scripts/all_links_should_be_ok.py:143-145).

## Release notes (`backfill_release_notes.py`, `prepare_release_notes.py`, `prepare_integration_release_notes.py`)
`backfill_release_notes.py` regenerates ALL historical `3.x` notes, run from repo root as `python scripts/backfill_release_notes.py` (scripts/backfill_release_notes.py:1-20):

```
docs/v3/release-notes/
├── index.mdx                    # Main release notes landing page
├── oss/
│   ├── version-3-0.mdx         # All 3.0.x releases
│   ├── version-3-1.mdx         # All 3.1.x releases
│   └── ...
└── cloud/
    └── index.mdx                # Placeholder for cloud releases
```

Shared formatting in both core scripts: remove `## New Contributors` sections, convert `###`/`####` headers to `**bold text**`, wrap version constraints in backticks, convert `@username` to GitHub links (excluding `docker,kubernetes,ecs,process,cloudrun,modal,azure_container`), and rewrite PR URLs `https://github.com/PrefectHQ/prefect/pull/1234` to `[#1234](...)` (scripts/backfill_release_notes.py:200-208, scripts/prepare_release_notes.py:28-33). Tag discovery filters `rc/dev/alpha/beta` from `git tag -l 3.*` and sorts numerically (scripts/backfill_release_notes.py:24-35); the single-release variant instead calls `gh api /repos/PrefectHQ/prefect/releases/generate-notes -X POST -f tag_name=<version> [-f previous_tag_name=<prev>]` and writes `## <tag> - <subtitle>` with `_Released on Month Day, Year_` plus `$EDITOR` review (scripts/prepare_release_notes.py:41-88).

`prepare_integration_release_notes.py` usage (verbatim, scripts/prepare_integration_release_notes.py:6-16):

```
Run this script to generate release notes for any integration package:
  `just prepare-integration-release PACKAGE`
  or
  `python scripts/prepare_integration_release_notes.py PACKAGE`
```

It lists packages from `src/integrations` directories starting with `prefect-` with `--list`, finds the latest `<package>-*` tag via `gh api repos/PrefectHQ/prefect/tags --paginate`, runs `git log <tag>..HEAD --oneline --pretty=format:%s -- src/integrations/<package>/`, extracts `Title (#NNNN)` PRs, fetches `author,labels` via `gh pr view`, categorizes into `Features/Bug Fixes/Documentation/Maintenance/Other` by label then title keywords, and bumps the micro version for the `## <next_version}` header (scripts/prepare_integration_release_notes.py:63-75, scripts/prepare_integration_release_notes.py:79-145, scripts/prepare_integration_release_notes.py:167-185, scripts/prepare_integration_release_notes.py:227-245).

Truncated in source chunk: `backfill_release_notes.py` (tail after `return f"{patch_title}` cut, ~2850 chars), `prepare_release_notes.py` (tail after fallback subtitle extraction cut, ~5701 chars), and `prepare_integration_release_notes.py` (tail after `latest_tag = get_latest_packag` cut, ~2041 chars) — `main()`/file-write details beyond those points are not covered here.

## Docs generation (`generate_api_ref.py`, `generate_cli_docs.py`, `generate_example_pages.py`, `generate_mintlify_openapi_docs.py`, `generate_oss_openapi_schema.py`, `generate_prefect_yaml_schema.py`, `generate_settings_*.py`, `templates/docs_template.jinja`)
`run_precommit_generation_scripts.py` imports each generator by path and calls its `main()` in a `ProcessPoolExecutor` over exactly (scripts/run_precommit_generation_scripts.py:40-52):

```python
[
    "generate_mintlify_openapi_docs.py",
    "generate_settings_schema.py",
    "generate_settings_ref.py",
    "generate_settings_types.py",
    "generate_api_ref.py",
    "generate_prefect_yaml_schema.py",
]
```

| Script | Command / output |
|---|---|
| `generate_api_ref.py` | `uvx --with-editable . mdxify>=0.2.45 --all --root-module prefect --output-dir docs/v3/api-ref/python --anchor-name "Python SDK Reference" --exclude prefect.agent --exclude prefect.analytics --include-inheritance --repo-url https://github.com/PrefectHQ/prefect` (scripts/generate_api_ref.py:11-30) |
| `generate_mintlify_openapi_docs.py` | `create_app().openapi()`, drop `/ui/*` paths, write `docs/<v>/api-ref/rest-api/server/schema.json`, run `npx --yes @mintlify/scraping@3.0.123 openapi-file <schema> -o <relpath>`, splice suggestions into `docs.json` `API Reference > API Reference > REST API > Server API` pages (scripts/generate_mintlify_openapi_docs.py:76-118) |
| `generate_oss_openapi_schema.py` | merge `create_api_app().openapi()` + `/ui-settings` path and `UISettings` schemas from `create_ui_app(ephemeral=True)`, write `oss_schema.json` (scripts/generate_oss_openapi_schema.py:5-25) |
| `generate_prefect_yaml_schema.py` | `PrefectYamlModel.model_json_schema(schema_generator=PrefectYamlGenerateJsonSchema)` with `title="Prefect YAML"`, `$id=https://github.com/PrefectHQ/prefect/schemas/prefect.yaml.schema.json`, write `schemas/prefect.yaml.schema.json` (scripts/generate_prefect_yaml_schema.py:9-25) |
| `generate_settings_schema.py` | `Settings.model_json_schema(schema_generator=SettingsGenerateJsonSchema)` with `title="Prefect Settings"`, write `schemas/settings.schema.json` (scripts/generate_settings_schema.py:9-25) |
| `generate_settings_types.py` | `_get_settings_accessors(Settings)` → sorted `SettingAccessor: TypeAlias = Literal[...]` in `src/prefect/settings/_types.py` (scripts/generate_settings_types.py:9-25) |
| `generate_settings_ref.py` | `Settings.model_json_schema()` → `docs/v3/api-ref/settings-ref.mdx` with per-property `Type/Default/Examples/Constraints/TOML dotted key path/Supported environment variables` sections (scripts/generate_settings_ref.py:169-203) |
| `generate_example_pages.py` | `# ---` frontmatter `.py` files in `examples/` → `docs/v3/examples/<slug>.mdx` + `index.mdx` `CardGroup` + `docs/docs.json` `Examples` tab pages, via `anyio.run(main)` (scripts/generate_example_pages.py:41-55, scripts/generate_example_pages.py:153-165) |

`generate_cli_docs.py` builds `BuildDocsContext(indent, command_name, title, help, usage_pieces, args, opts, examples, epilog, commands, subcommands)` recursively from `prefect.cli._app._app`, deriving usage `[OPTIONS] COMMAND [ARGS]...` for branch nodes and `[OPTIONS] <REQUIRED> [OPTIONAL]` for leaves, and `write_command_docs` / `write_subcommand_docs` render via `docs_template.jinja` (scripts/generate_cli_docs.py:36-64, scripts/generate_cli_docs.py:1097-1164, scripts/generate_cli_docs.py:1233-1268). `escape_mdx` preserves ```` ``` ```` and `` ` `` spans, then escapes `<>&{}`, backticks, pipes, `=>`, `$`, and leading `!` (scripts/generate_cli_docs.py:1167-1230). Template excerpt (scripts/templates/docs_template.jinja:11-22):

```
{% if cmd.usage_pieces and cmd.command_name %}```command
prefect {{ cmd.command_name | escape_mdx }} {{ cmd.usage_pieces | join(' ') | escape_mdx }}
```
```

Truncated in source chunk: `generate_cli_docs.py` tail after `file_stub = name_parts[-1]` (~985 chars) — final write/single-file assembly lines are not covered here.

## Type-check and CI-matrix guards (`check_pyright_report.py`, `pyright_diff.py`, `verify_test_selection.py`, `generate_integration_package_tests_matrix.py`)
`check_pyright_report.py` usage (verbatim, scripts/check_pyright_report.py:1-12):

```
Report on a pyright JSON report and fail if the run was not a clean, real run.

Pyright exits 0 when its configuration matches no files at all, so a
misconfigured `include` silently turns the CI check into a no-op. Running with
`--outputjson` and checking the summary here catches that case.

Usage: python scripts/check_pyright_report.py <report.json> [--pyright-status N]
```

Failure rules with `MAX_EXPECTED_PYRIGHT_STATUS = 1`: status `>1`, `filesAnalyzed==0`, or `errorCount>0` (scripts/check_pyright_report.py:9-10, scripts/check_pyright_report.py:64-80). `pyright_diff.py` usage is `python pyright_diff.py <base.json> <new.json`; it strips `time`/`version`, collects `typeCompleteness.symbols[].diagnostics[]` with `severity=="error"` into `Diagnostic(file,line,character,severity,message)` sets, and prints `| File | Location | Message |` markdown for `new - base` (scripts/pyright_diff.py:30-42).

`verify_test_selection.py` parses `.github/workflows/python-tests.yaml` `jobs.run-tests.strategy.matrix`, splits each `modules` string into `(paths, --ignore=, --ignore-glob=)`, exempts `tests/typesafety`, and exits non-zero listing uncovered `test_*.py`/`*_test.py` files or stale `exclude` entries (scripts/verify_test_selection.py:1-10, scripts/verify_test_selection.py:22-34, scripts/verify_test_selection.py:42-88). `generate_integration_package_tests_matrix.py` runs `git diff --name-only <commit_range default HEAD~1..HEAD>`, keeps `src/integrations/prefect-*` packages, emits `{"include": [{package, python-version, dependency-override}]}` over `PYTHON_VERSIONS = ["3.11","3.12","3.13"]` minus `SKIP_VERSIONS = {"prefect-ray": ["3.13"]}` plus `[ci.compat-matrix]` entries pinned at `COMPAT_PYTHON_VERSION = "3.12"` (scripts/generate_integration_package_tests_matrix.py:11-21, scripts/generate_integration_package_tests_matrix.py:36-55, scripts/generate_integration_package_tests_matrix.py:58-81).

## Dev, build, and test runners (`build-all-dev-images`, `entrypoint.sh`, `events-coverage`, `generate-lower-bounds.py`, `install-with-latest-dependencies`, `run-compatibility-tests`, `run-integration-flows.py`, `test-*-postgres`, `test_unc_paths.py`, `wait-for-*.sh/py`)
`build-all-dev-images` loops `python in 3.11 3.12 3.13 3.14` × `flavor in '' conda`, runs `prefect dev build-image --python-version=$python [--flavor conda]`, and asserts `python --version`, `prefect --version` (vs `expected_prefect=\`prefect --version\``), and `conda --version` in `prefecthq/prefect-dev:sha-<short>-python<ver>[-conda]` (scripts/build-all-dev-images:6-29). `entrypoint.sh` (default Docker entrypoint) sources `~/.bashrc`, runs `uv pip install --system $EXTRA_PIP_PACKAGES` with failure logs forwarded via `python -m prefect._internal.send_entrypoint_logs`, else `exec bash --login` (no args) or `exec "$@"` (scripts/entrypoint.sh:1-30). `generate-lower-bounds.py` regex `^([\w\d_\-\[\]]+).*(?:>=|==|~=)\s*([\d*\.?]+(\w+\d*)?)` pins each requirement to `name==lower` preserving `; markers`, default input `requirements.txt` (scripts/generate-lower-bounds.py:33-60, scripts/generate-lower-bounds.py:79-84).

| Helper | Verbatim behavior |
|---|---|
| `events-coverage` | `pytest -n auto --maxprocesses 6 --cov-reset --cov=src/prefect/events --cov=src/prefect/server/events --cov=tests/events --no-cov-on-fail --cov-branch --cov-report=term-missing tests/events/ $@` (scripts/events-coverage:1-14) |
| `install-with-latest-dependencies` | `pip uninstall \`pip freeze \| grep -v '\-e'\` --yes` then `pip install -U -e .[dev]` (scripts/install-with-latest-dependencies:2-3) |
| `run-compatibility-tests` | `cd compat-tests`, curl `https://api.prefect.cloud/api/openapi.json > cloud_schema.json`, `python ../scripts/generate_oss_openapi_schema.py`, `pytest -vv test_oss_cloud_api_compatibility.py` (scripts/run-compatibility-tests:1-5) |
| `run-integration-flows.py` | `uv run <script>` per `Path(search_path).glob("**/*.py")`, default `prefect.__development_base_path__ / "flows"`, `PREFECT_API_URL` usage `PREFECT_API_URL="http://localhost:4200/api" ./scripts/run-integration-flows.py` (scripts/run-integration-flows.py:1-20, scripts/run-integration-flows.py:27-45) |
| `test-collection-with-postgres` / `test-with-postgres` | `docker compose down -v; docker compose up -d test-db; DB_URL=postgresql+asyncpg://prefect:prefect@localhost:15432/prefect; PREFECT_API_DATABASE_CONNECTION_URL=$DB_URL pytest [$@ / --exclude-services $@]` (scripts/test-collection-with-postgres:1-7, scripts/test-with-postgres:1-7) |
| `wait-for-healthy-container.sh` | `wait-for-healthy-container.sh <container name> [timeout default 120]`, polls `docker inspect -f '{{ .State.Health.Status }}'` for `healthy` (scripts/wait-for-healthy-container.sh:42-60) |
| `wait-for-server.py` | `anyio.move_on_after(timeout default 120)`, loop `await client.api_healthcheck()` + `anyio.sleep(1)` until non-exception, exit `1` on timeout (scripts/wait-for-server.py:8-21, scripts/wait-for-server.py:29-45) |

`test_unc_paths.py` is Windows-only (`os.name != "nt"` → exit 1), creates `\\localhost\PrefectTest\src\app.py` with a `remote_test_flow`, and loads it via `flow.from_source(source=unc_path, entrypoint="src/app.py:remote_test_flow")` asserting `isinstance(remote_flow, Flow)` (scripts/test_unc_paths.py:8-25, scripts/test_unc_paths.py:43-60).

## Collections and proxy-test harness (`collections-manager`, `validate_collection_view_content.py`, `proxy-test/`)
`collections-manager` is a `typer.Typer(help="Utilities for managing Prefect collections en masse")` with `DEFAULT_ROOT = Path(os.environ.get("PREFECT_INSTALL_PATH", "~/src/github.com/PrefectHQ/prefect")).expanduser()`, `COLLECTIONS_DIR = DEFAULT_ROOT / "src" / "integrations"`, reading `docs/integrations/catalog/*.yaml` (minus `template.yaml`) filtered to `author == "Prefect"` (scripts/collections-manager:15-40). Commands: `test` (`pytest tests` per collection under `_default_profile()` which temporarily `prefect profile use default`), `list_collections`, and `run_function <module>:<function>` supporting sync or `asyncio.coroutinefunction` per collection path (scripts/collections-manager:42-95). `validate_collection_view_content.py` compiles `fastjsonschema` `flow_schema/worker_schema/block_schema` (with `EXCLUDE_TYPES = {"demo-flow"}`) and validates `src/prefect/server/api/collections_data/views/aggregate-worker-metadata.json` as `variety="worker"` (scripts/validate_collection_view_content.py:7-25, scripts/validate_collection_view_content.py:109-126).

`proxy-test/` sets up a squid-proxied websocket check (scripts/proxy-test/README.md:1-9): `Dockerfile` (`FROM python:3.14-slim`, `uv pip install --system -r requirements.txt`, `CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8000"]`), `server.py` FastAPI `@app.websocket("/ws")` echoing `Server received: <data>`, `client.py` setting `HTTP_PROXY=http://localhost:3128`, `WS_SERVER_URL=ws://server:8000/ws` via `prefect._internal.websockets.websocket_connect`, `docker-compose.yml` with `internal_net(internal: true)` + `external_net` and `forward_proxy: ubuntu/squid` on `3128:3128`, `squid.conf` allowing `CONNECT SSL_ports(443,8000)` and all, and pinned `requirements.txt` (`fastapi==0.141.1, uvicorn==0.52.4, uv==0.12.10, websockets==16.1.1, httpx==0.28.1`) (scripts/proxy-test/Dockerfile:1-11, scripts/proxy-test/server.py:1-11, scripts/proxy-test/client.py:5-16, scripts/proxy-test/docker-compose.yml:1-20, scripts/proxy-test/squid.conf:1-5, scripts/proxy-test/requirements.txt:1-5).

**Covers:** scripts/all_links_should_be_ok.py; scripts/backfill_release_notes.py (truncated in chunk); scripts/build-all-dev-images; scripts/check_pyright_report.py; scripts/collections-manager; scripts/entrypoint.sh; scripts/events-coverage; scripts/generate-lower-bounds.py; scripts/generate_api_ref.py; scripts/generate_cli_docs.py (truncated in chunk); scripts/generate_example_pages.py; scripts/generate_integration_package_tests_matrix.py; scripts/generate_mintlify_openapi_docs.py; scripts/generate_oss_openapi_schema.py; scripts/generate_prefect_yaml_schema.py; scripts/generate_settings_ref.py; scripts/generate_settings_schema.py; scripts/generate_settings_types.py; scripts/install-with-latest-dependencies; scripts/prepare_integration_release_notes.py (truncated in chunk); scripts/prepare_release_notes.py (truncated in chunk); scripts/proxy-test/Dockerfile; scripts/proxy-test/README.md; scripts/proxy-test/client.py; scripts/proxy-test/docker-compose.yml; scripts/proxy-test/requirements.txt; scripts/proxy-test/server.py; scripts/proxy-test/squid.conf; scripts/pyright_diff.py; scripts/run-compatibility-tests; scripts/run-integration-flows.py; scripts/run_precommit_generation_scripts.py; scripts/templates/docs_template.jinja; scripts/test-collection-with-postgres; scripts/test-with-postgres; scripts/test_unc_paths.py; scripts/validate_collection_view_content.py; scripts/verify_test_selection.py; scripts/wait-for-healthy-container.sh; scripts/wait-for-server.py
