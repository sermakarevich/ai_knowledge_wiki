[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** The repo-root files define how Prefect is built, packaged, ignored, linted, type-checked, reviewed, and secured.
## Key points
- `.dockerignore` (57 lines) and `.gitignore` (103 lines) exclude Python, test, type-check, environment, UI-build, database, and editor artifacts from Docker builds and git (`.dockerignore:1`, `.gitignore:1`).
- `.gitignore` additionally excludes generated build metadata (`src/prefect/_build_info.py`, `src/prefect/_version.py`) and local `prefect.toml` / `prefect.yaml` files (`.gitignore:15`, `.gitignore:82`).
- `.gitmodules` registers a single `compat-tests` submodule pointing at `https://github.com/PrefectHQ/compat-tests.git` (`.gitmodules:1`).
- `.pre-commit-config.yaml` (112 lines) wires ruff, codespell, mypy (scoped), uv-lock, and local UI/settings hooks, and blocks commits directly to `main` (`.pre-commit-config.yaml:5`, `.pre-commit-config.yaml:195`).
- `AGENTS.md` (172 lines) is the agent/developer contract: directory map, essential `uv`/`just`/`prefect` commands, tech stack, three user-facing surfaces, and anti-patterns (`.gitignore:170`, `AGENTS.md:1`).
- `hatch_build.py` (62 lines) enforces that `sdist`/`wheel` builds contain both UI bundles via `PACKAGED_UI_INDEX_FILES` and `PREFECT_REQUIRE_PACKAGED_UI_BUNDLES` (`hatch_build.py:15`, `hatch_build.py:19`).
- `Dockerfile.sqlite-builder` pins and compiles SQLite from source (`SQLITE_VERSION=3.50.4`) for reuse by the main Docker build (`Dockerfile.sqlite-builder:9`).
- `SECURITY.md` (34 lines) supports 3.x and 2.x, requires private GitHub-advisory reporting, and scopes fixes to in-repo SDK/server/UI code (`SECURITY.md:7`, `SECURITY.md:11`).
---
## Ignore files: .dockerignore, .gitignore, .prefectignore
Verbatim excerpts (full files in chunk):

`.dockerignore` (57 lines) excludes:
```
__pycache__/
*.py[cod]
*$py.class
*.egg-info/
dist/
sdist/
.coverage*
.pytest_cache/
.mypy_cache/
.env
.venv
site/
src/prefect/server/ui/*
src/prefect/server/ui_build/*
src/prefect/server/ui-v2/*
src/prefect/server/ui_v2_build/*
*.db
.DS_Store
dask-worker-space/
.idea/
.vscode/
```
`.dockerignore:1` — Python artifacts (`__pycache__/`, `*.py[cod]`, `dist/`, `sdist/`); `.dockerignore:11` — test artifacts (`.coverage*`, `.pytest_cache/`); `.dockerignore:33` — environments (`.env`, `.venv`, `venv/`); `.dockerignore:45` — UI artifacts (`src/prefect/server/ui*`, `ui/node_modules`); `.dockerignore:53` — databases (`*.db`).

`.gitignore` (103 lines) mirrors `.dockerignore` plus development-only entries (`.gitignore:1`):
```
src/integrations/**/uv.lock
src/prefect/_build_info.py
src/prefect/_version.py
src/prefect/_internal/analytics/_config.py
.benchmarks/
.prefect-results
local.duckdb
prefect.toml
prefect.yaml
!src/prefect/deployments/recipes/*/**
!src/prefect/deployments/templates/prefect.yaml
*.log
prefect-analysis.json
.planning/
repros/
```
`.gitignore:12` — `src/integrations/**/uv.lock`; `.gitignore:15` — generated `_build_info.py` / `_version.py`; `.gitignore:82` — `prefect.toml`, `prefect.yaml`; `.gitignore:84` — negated deployment-recipe paths kept in git; `.gitignore:103` — `.planning/`, `repros/`.

`.prefectignore` (42 lines) controls flow-file collection, excluding Python artifacts, `.env`/`.venv`, `.git/`/`.hg/`, and editors (`.prefectignore:1`):
```
.prefectignore
__pycache__/
*.py[cod]
.mypy_cache/
.venv
env/
venv/
.DS_Store
dask-worker-space/
.idea/
.vscode/
.git/
.hg/
```

| File | Purpose | Notable entries |
|---|---|---|
| `.dockerignore` | Docker build context pruning | `site/`, `src/prefect/server/ui*`, `*.db` (`.dockerignore:42`) |
| `.gitignore` | Git exclusion + generated-file exclusion | `_version.py`, `local.duckdb`, `prefect-analysis.json` (`.gitignore:15`) |
| `.prefectignore` | Deployment file collection | `.git/`, `.hg/` excluded (`.prefectignore:45`) |

## Repo plumbing: .gitmodules, .nvmrc, renovate.json
`.gitmodules` (4 lines) (`.gitmodules:1`):
```
[submodule "compat-tests"]
	path = compat-tests
	url = https://github.com/PrefectHQ/compat-tests.git
```

`.nvmrc` (2 lines): pins Node to `24.20.0` (`.nvmrc:1`).

`renovate.json` (23 lines) extends `github>PrefectHQ/renovate-config` and `:python`, then adds two `packageRules` (`renovate.json:1`):
| Description | Manager | Constraint |
|---|---|---|
| Hold TypeScript below 6.1.0 until lint peer ranges support it | `npm`, `typescript` | `allowedVersions: <6.1.0` (`renovate.json:6`) |
| Keep old-SQLite compat image on Python 3.11 | `dockerfile`, `.github/docker/old-sqlite.Dockerfile` | `enabled: false` (`renovate.json:11`) |

## Pre-commit and hooks: .pre-commit-config.yaml
`default_install_hook_types: [pre-commit, pre-push]` (`.pre-commit-config.yaml:1`). Repos and hooks:

| Repo@rev | Hook id | Scope / args |
|---|---|---|
| `pre-commit-hooks@v4.3.0` | `no-commit-to-branch` | `args: [--branch, main]` (`.pre-commit-config.yaml:9`) |
| `ruff-pre-commit@v0.15.19` | `ruff-check`, `ruff-format` | `args: [--fix, --exit-non-zero-on-fix, --show-fixes]` (`.pre-commit-config.yaml:14`) |
| `codespell@v2.4.1` | `codespell` | `exclude: package-lock.json\|_vendor/.*\|docs/styles/.*` (`.pre-commit-config.yaml:21`) |
| `mirrors-mypy@v1.14.1` | `mypy` | only `src/prefect/server/models/.*`, `concurrency/.*`, `events/.*`, `input/.*` (`.pre-commit-config.yaml:27`) |
| `uv-pre-commit@0.6.17` | `uv-lock` | lockfile check (`.pre-commit-config.yaml:30`) |
| local | `no-double-backticks` | `entry: '(?<!`)``(?!`)'`, `types: [python]` (`.pre-commit-config.yaml:37`) |
| local | `generate-settings-types` | `uv run --isolated -p 3.11 --with pydantic>=2.9.0 scripts/generate_settings_types.py`, `pass_filenames: false` (`.pre-commit-config.yaml:43`) |
| local | `check-ui-v2` | `cd ui-v2 && nvm use && npm ci && npm run check:staged` on `ui-v2/.*` (`.pre-commit-config.yaml:65`) |
| local | `service-sync-ui-v2-openapi` (`stages: [pre-push]`) | `npm run service-sync` on `src/prefect/server/api/.*`, `schemas/.*`, `events/.*` (`.pre-commit-config.yaml:80`) |

## Agent and review contracts: AGENTS.md, REVIEW.md
`AGENTS.md` (172 lines) opens: `Prefect is a workflow orchestration platform that coordinates and observes data pipelines` (`AGENTS.md:1`). Verbatim directory map (`AGENTS.md:15`):
```
prefect/
├── benches/                         # Benchmarks (CLI, flows, tasks, imports)
├── client/                          # prefect-client build: subset of src/prefect/ published as a separate PyPI package
├── compat-tests/                    # Tests for REST API compatibility with Prefect Cloud
├── Dockerfile                       # Production container image
├── docs/                            # Mintlify documentation (see docs/AGENTS.md)
├── examples/                        # Example flows (auto-published to docs)
├── formal/                          # Executable formal models (see formal/tla/AGENTS.md)
├── integration-tests/               # End-to-end integration tests (require running server)
├── justfile                         # Task runner (just <command>)
├── load_testing/                    # Load/performance testing
├── plans/                           # Design/implementation plan documents
├── pyproject.toml                   # Root package config
├── schemas/                         # JSON schemas (prefect.yaml, settings)
├── scripts/                         # Code generation and release scripts
├── src/
│   ├── integrations/                # External service integrations (see src/integrations/AGENTS.md)
│   └── prefect/                     # Core package: SDK, server, CLI (see src/prefect/AGENTS.md)
├── tests/                           # Test suite, mirrors src/prefect/ (see tests/AGENTS.md)
├── tools/                           # Build tools
├── ui/                              # Vue UI (legacy, will be replaced by ui-v2)
├── ui-v2/                           # React UI rewrite (see ui-v2/AGENTS.md)
└── uv.lock                          # Lockfile (auto-generated, do not edit manually)
```
Essential commands (`AGENTS.md:41`): `uv sync`, `uv run -s my_script.py`, `prefect server start`, `prefect config view`, `uv run pytest tests/path.py -k name`, `uv run ruff check --fix .`, `just docs`, `just ui-v2`, `docker build -t prefect .`. Quick-reference table maps Core SDK → `src/prefect/`, engines → `flow_engine.py`/`task_engine.py`, server → `src/prefect/server/`, CLI → `src/prefect/cli/`, settings → `src/prefect/settings/` (`AGENTS.md:79`). Tech stack (`AGENTS.md:90`): Python `>=3.11,<3.15`, FastAPI, Pydantic v2, SQLAlchemy 2.0 async, Alembic, PostgreSQL/SQLite, React+TypeScript, Ruff, pre-commit. Architecture (`AGENTS.md:102`): three surfaces (SDK `@flow`/`@task`, CLI, REST API); server is source of truth for flow state transitions; two packages (`prefect`, `prefect-client`); integrations versioned independently. Anti-patterns (`AGENTS.md:110`): never bypass server for flow transitions, never `pip install`/`uv pip`, never deferred imports except cycles/optionals, never commit to `main`, never `--no-verify`, never `--amend`. Repro convention (`AGENTS.md:145`): `repros/<issue>.py`, one file per issue, never delete without being asked.

`REVIEW.md` (69 lines) requires every diff to be judged on two independent axes — Standards vs Spec (`REVIEW.md:7`). Standards review reads all in-scope `AGENTS.md`/`REVIEW.md` plus `docs/contribute/` and cites file+rule per finding (`REVIEW.md:17`); Spec review resolves authority as linked issue → linked spec → `docs/`/`plans/` → PR description (`REVIEW.md:33`); with no spec, do not invent one (`REVIEW.md:46`).

## Build and packaging: hatch_build.py, Dockerfile.sqlite-builder
`hatch_build.py` (62 lines) (verbatim, `hatch_build.py:15`):
```python
PACKAGED_UI_INDEX_FILES = (
    Path("src/prefect/server/ui/index.html"),
    Path("src/prefect/server/ui-v2/index.html"),
)
REQUIRE_PACKAGED_UI_ENV_VAR = "PREFECT_REQUIRE_PACKAGED_UI_BUNDLES"
```
- `_truthy_env_var(name: str)` returns true unless value is `""`, `"0"`, `"false"`, `"no"`, `"off"` (`hatch_build.py:22`).
- `should_validate_packaged_ui_index_files(root: str | Path)` returns true if the env var is truthy, else if either UI bundle parent directory exists (`hatch_build.py:26`).
- `validate_packaged_ui_index_files(root: str | Path)` raises `RuntimeError("Prefect package builds require both UI bundles to be built...")` listing missing `index.html` files (`hatch_build.py:34`).
- `CustomBuildHook.initialize(version: str, build_data: dict[str, Any])` runs validation only when `version != "editable"` and `target_name in {"sdist", "wheel"}` (`hatch_build.py:52`).

`Dockerfile.sqlite-builder` (28 lines) builds SQLite `3.50.4` (`SQLITE_FILE_VERSION=3500400`, year `2025`) from `debian:bookworm-slim` via `./configure --prefix=/usr/local && make -j$(nproc) && make install`, published as `prefecthq/prefect-sqlite:<SQLITE_VERSION>` (`Dockerfile.sqlite-builder:5`).

## Type-check and security: pyrightconfig-ci.json, SECURITY.md
`pyrightconfig-ci.json` (165 lines): `include: ["src/"]`, `typeCheckingMode: standard`, strict list/dict/set inference, most `report*` rules set to `error`, unknown-type rules to `warning` (`pyrightconfig-ci.json:1`). `strict: []`; long `ignore` list covers `_version.py`, migrations, `src/integrations/`, `_experimental/`, vendored/compat internals, most of `src/prefect/` (blocks, cli, deployments, events, server subtrees, runner, workers), plus `tests/` and `client/` (`pyrightconfig-ci.json:47`); sets `reportUnnecessaryTypeIgnoreComments: true` (`pyrightconfig-ci.json:62`).

`SECURITY.md` (34 lines) support table (`SECURITY.md:3`):
| Version | Supported |
|---|---|
| 3.x | :white_check_mark: |
| 2.x | :white_check_mark: |
| 1.x | :x: |
| 0.x | :x: |
Reporting via GitHub security advisories, never public issues (`SECURITY.md:11`); in scope: in-repo Python SDK, self-hosted server/API, web UI; out of scope: third-party dependency CVEs (fix upstream) and attacks requiring existing server access/config control (`SECURITY.md:13`); disclosure: triage → private-branch fix → CVE via GitHub → advisory + patched release + reporter credit (`SECURITY.md:19`).

**Covers:** `.dockerignore`, `.gitignore`, `.gitmodules`, `.nvmrc`, `.pre-commit-config.yaml`, `.prefectignore`, `AGENTS.md`, `Dockerfile.sqlite-builder`, `hatch_build.py`, `pyrightconfig-ci.json`, `renovate.json`, `REVIEW.md`, `SECURITY.md`
