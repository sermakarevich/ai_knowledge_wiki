> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component automates lint, typecheck, multi-matrix testing, docs deployment, and PyPI publishing for the `julep` distribution via three GitHub Actions workflows.
## Key points
- The `CI` workflow runs on every `push` and `pull_request` with four jobs (`lint`, `bare-import`, `wheel-wasm`, `test`) (`.github/workflows/ci.yml:1-7`).
- The `lint` job pins Python `3.12`, runs `scripts/check_rename_inventory.py`, installs `.[dev]`, then runs `ruff check julep` and `mypy --no-incremental --cache-dir=/dev/null julep` (`.github/workflows/ci.yml:8-22`).
- The `bare-import` job installs only the base package (`pip install -e .`) and asserts `c.HAVE_TEMPORAL is False` to catch unconditional optional imports (`.github/workflows/ci.yml:36-38`).
- The `wheel-wasm` job builds a wheel with `uv build --wheel`, installs it with `wasmtime>=45,<46`, and asserts `WasmExecutor().run("double", source, 21, {}) == 42` from the installed wheel (`.github/workflows/ci.yml:48-62`).
- The `test` job uses a `temporal: ["off", "minimum", "on"]` matrix with `fail-fast: false`, installing `.[test-no-temporal]`, `.[dev]`, or `.[dev]` plus `temporalio==1.20.0`, then runs `pytest -q` (`.github/workflows/ci.yml:66-92`).
- The `Docs (GitHub Pages)` workflow builds only on `main` for `docs-site/**` changes or manual dispatch, using Node 20, `NEXT_PUBLIC_BASE_PATH`/`NEXT_PUBLIC_SITE_URL`, and a `build` → `deploy` job chain (`.github/workflows/docs-pages.yml:4-52`).
- The `Publish` workflow triggers on `v*` tags or `workflow_dispatch` with a `publish` boolean input, serializes releases with `concurrency: publish-pypi`, verifies tag-vs-`pyproject.toml` version, wheel contents, installability, and PyPI resolvability before/after `uv publish` (`.github/workflows/publish.yml:13-30`).
---
## CI (`ci.yml`)
Runs lint, bare-import, wheel-wasm, and matrix tests on `push` and `pull_request`:

```yaml
on:
  push:
  pull_request:
```

| Job | Python | Install | Check |
|---|---|---|---|
| `lint` | `3.12` | `.[dev]` | `python scripts/check_rename_inventory.py`, `ruff check julep`, `python -m mypy --no-incremental --cache-dir=/dev/null julep` |
| `bare-import` | `3.12` | `-e .` (no extras) | `python -c "import julep as c; assert c.HAVE_TEMPORAL is False"` |
| `wheel-wasm` | `3.12` | `uv build --wheel` + `wasmtime>=45,<46` | `VENDORED_WASM.exists()` and `WasmExecutor().run("double", source, 21, {}) == 42` |
| `test` (`temporal: off`) | `3.12` | `.[test-no-temporal]` | assert `HAVE_TEMPORAL is False`, then `pytest -q` |
| `test` (`temporal: minimum`) | `3.12` | `.[dev]` + `temporalio==1.20.0` | assert `HAVE_TEMPORAL is True`, then `pytest -q` |
| `test` (`temporal: on`) | `3.12` | `.[dev]` | assert `HAVE_TEMPORAL is True`, then `pytest -q` |

Verbatim guards (`.github/workflows/ci.yml:24-30`, `.github/workflows/ci.yml:36-38`, `.github/workflows/ci.yml:77-92`):

```yaml
- name: Rename hard-cutover guard
  run: python scripts/check_rename_inventory.py
- name: Ruff
  run: ruff check julep
- name: Mypy
  run: python -m mypy --no-incremental --cache-dir=/dev/null julep
```

```yaml
- name: Install base package only
  run: python -m pip install -e .
- name: Public package import must not require any optional extra
  run: python -c "import julep as c; assert c.HAVE_TEMPORAL is False"
```

```yaml
strategy:
  fail-fast: false
  matrix:
    python-version: ["3.12"]
    temporal: ["off", "minimum", "on"]
```

## Docs Pages (`docs-pages.yml`)
Builds and deploys the `docs-site/` Next.js static export to GitHub Pages (`.github/workflows/docs-pages.yml:4-16`):

```yaml
on:
  push:
    branches: [main]
    paths:
      - "docs-site/**"
      - ".github/workflows/docs-pages.yml"
  workflow_dispatch:
```

| Setting | Value |
|---|---|
| `permissions.contents` | `read` |
| `permissions.pages` | `write` |
| `permissions.id-token` | `write` |
| `concurrency.group` | `pages` (`cancel-in-progress: true`) |
| `build` runner | `ubuntu-latest`, `actions/checkout@v6`, `actions/configure-pages@v5`, `actions/setup-node@v6` (`node-version: 20`, `cache: npm`) |
| `Install` | `npm ci` in `docs-site` |
| `Build (static export)` | `npm run build` in `docs-site` with `NEXT_PUBLIC_BASE_PATH` and `NEXT_PUBLIC_SITE_URL` from `steps.pages.outputs` |
| `deploy` | `needs: build`, `environment: github-pages`, `actions/deploy-pages@v4`, artifact path `docs-site/out` via `actions/upload-pages-artifact@v4` |

The workflow notes that Pages must be enabled with source `GitHub Actions` and deliberately avoids `enablement: true` because it needs a non-`GITHUB_TOKEN` credential (`.github/workflows/docs-pages.yml:23-26`).

## Publish (`publish.yml`)
Publishes the `julep` distribution to PyPI from `v*` tags, with a manual build-only path (`.github/workflows/publish.yml:13-22`):

```yaml
on:
  push:
    tags:
      - "v*"
  workflow_dispatch:
    inputs:
      publish:
        description: "Upload to PyPI (leave false to build and verify only)"
        type: boolean
        default: false
```

| Setting | Value |
|---|---|
| `concurrency.group` | `publish-pypi` (`cancel-in-progress: false`) |
| `permissions.contents` | `read` |
| `build` runner | `ubuntu-latest`, Python `3.12`, `uv` installed via `pip` (first-party `actions/*` only) |
| `publish` condition | `(github.event_name == 'push' && startsWith(github.ref, 'refs/tags/v')) \|\| inputs.publish`, `needs: build` |
| Upload | `uv publish dist/* --check-url https://pypi.org/simple/` with `UV_PUBLISH_TOKEN` |

Build-and-verify steps in order (`.github/workflows/publish.yml:38-73`):

1. `Tag must match the packaged version` — strips `v` from `GITHUB_REF_NAME` and compares against `pyproject.toml` `project.version`, failing loudly on mismatch.
2. `Build sdist and wheel` — `uv build`.
3. `Validate distribution metadata` — `uvx twine check dist/*`.
4. `Wheel must contain its package data` — asserts `julep/py.typed` and `julep/execution/_wasm/executor.wasm` are in the wheel:

```python
missing = [
    expected
    for expected in ("julep/py.typed", "julep/execution/_wasm/executor.wasm")
    if expected not in names
]
```

5. `Built wheel must install and import` — clean `uv venv`, install `dist/*.whl` with no extras, run `import julep` and `julep --version`.
6. `Built wheel must execute a wasm pure` — installs `wasmtime>=45,<46` and asserts `WasmExecutor().run("double", source, 21, {}) == 42`.
7. Uploads `dist/` via `actions/upload-artifact@v4` (`if-no-files-found: error`); `publish` job downloads it and, after upload, retries `pip install julep==$version` from PyPI up to 5 times before asserting `import julep` and `julep --version` (`.github/workflows/publish.yml:115-171`).

**Covers:** `.github/workflows/ci.yml`, `.github/workflows/docs-pages.yml`, `.github/workflows/publish.yml`
