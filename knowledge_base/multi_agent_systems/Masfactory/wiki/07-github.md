> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** `.github/` provides three manual or tag-triggered GitHub Actions workflows that publish the docs site, the VS Code visualizer extension, and the Python package.
## Key points
- `.github/` contains exactly 3 source files, all under `.github/workflows/` (`.github/workflows/docs-pages.yml`, `.github/workflows/publish-visualizer.yml`, `.github/workflows/publish.yml`) (02-github.md:5).
- `docs-pages.yml` builds and deploys the VitePress docs site to GitHub Pages via a two-job `build` → `deploy` pipeline (`.github/workflows/docs-pages.yml:11`, `.github/workflows/docs-pages.yml:22`, `.github/workflows/docs-pages.yml:48`).
- `docs-pages.yml` runs only on manual `workflow_dispatch` and requests `contents: read`, `pages: write`, and `id-token: write` permissions (`.github/workflows/docs-pages.yml:13-19`).
- `publish-visualizer.yml` packages and optionally publishes the `masfactory-visualizer` VS Code extension to both Open VSX and the VS Marketplace, gated by `target` and `dry_run` dispatch inputs (`.github/workflows/publish-visualizer.yml:65-81`, `.github/workflows/publish-visualizer.yml:126-140`).
- `publish-visualizer.yml` always packages a VSIX with `HaaLeo/publish-vscode-extension@v2` in dry-run mode and uploads it as the `masfactory-visualizer-vsix` artifact before any publish step (`.github/workflows/publish-visualizer.yml:111-123`).
- `publish.yml` builds the Python distribution with `python -m build` and `twine check dist/*` on `v*` tags or manual dispatch, then publishes to PyPI via trusted publishing (`.github/workflows/publish.yml:149-153`, `.github/workflows/publish.yml:170-177`, `.github/workflows/publish.yml:201-202`).
- `publish.yml` splits work into a `build` job (Python 3.10, `upload-artifact@v4`) and a dependent `publish` job using the `pypi` environment and `id-token: write` (`.github/workflows/publish.yml:157-159`, `.github/workflows/publish.yml:179-192`, `.github/workflows/publish.yml:195-199`).
---
## .github/workflows/docs-pages.yml
Deploys the VitePress site in `./docs` to GitHub Pages (`.github/workflows/docs-pages.yml:11`).

Trigger and permissions (`.github/workflows/docs-pages.yml:13-19`):

```
on:
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
```

| Setting | Value (`.github/workflows/docs-pages.yml:13-19`) |
|---|---|
| Trigger | `workflow_dispatch` only (manual; no push/pull_request trigger) |
| `contents` | `read` |
| `pages` | `write` |
| `id-token` | `write` |

Build job on `ubuntu-latest` (`.github/workflows/docs-pages.yml:22-46`):

```
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: 'npm'
          cache-dependency-path: docs/package-lock.json
      - name: Install dependencies
        working-directory: ./docs
        run: npm ci
      - name: Build
        working-directory: ./docs
        run: npm run docs:build 
      - name: Setup Pages
        uses: actions/configure-pages@v5
      - name: Upload artifact
        uses: actions/upload-pages-artifact@v3
        with:
          path: docs/.vitepress/dist
```

| Step | Exact parameters (`.github/workflows/docs-pages.yml:24-46`) |
|---|---|
| `Checkout` | `actions/checkout@v4`, `fetch-depth: 0` |
| `Setup Node.js` | `actions/setup-node@v4`, `node-version: 20`, `cache: 'npm'`, `cache-dependency-path: docs/package-lock.json` |
| `Install dependencies` | `working-directory: ./docs`, `run: npm ci` |
| `Build` | `working-directory: ./docs`, `run: npm run docs:build` |
| `Setup Pages` | `actions/configure-pages@v5` |
| `Upload artifact` | `actions/upload-pages-artifact@v3`, `path: docs/.vitepress/dist` |

Deploy job (`.github/workflows/docs-pages.yml:48-57`):

```
deploy:
    needs: build
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to GitHub Pages
        id: deployment
        uses: actions/deploy-pages@v4
```

## .github/workflows/publish-visualizer.yml
Packages the VS Code extension in `masfactory-visualizer/` and publishes it to Open VSX and/or the VS Marketplace (`.github/workflows/publish-visualizer.yml:63`, `.github/workflows/publish-visualizer.yml:103-109`).

Dispatch inputs (`.github/workflows/publish-visualizer.yml:65-81`):

```
on:
  workflow_dispatch:
    inputs:
      target:
        description: Publish target
        required: true
        default: both
        type: choice
        options:
          - both
          - vscode-marketplace
          - open-vsx
      dry_run:
        description: Package only and skip actual publishing
        required: true
        default: false
        type: boolean
```

| Input | `description` | `required` | `default` | `type` | Options (`.github/workflows/publish-visualizer.yml:68-81`) |
|---|---|---|---|---|---|
| `target` | `Publish target` | `true` | `both` | `choice` | `both`, `vscode-marketplace`, `open-vsx` |
| `dry_run` | `Package only and skip actual publishing` | `true` | `false` | `boolean` | — |

Setup steps on `ubuntu-latest` with `contents: read` (`.github/workflows/publish-visualizer.yml:83-109`):

```
permissions:
  contents: read
jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout source
        uses: actions/checkout@v4
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: npm
          cache-dependency-path: |
            masfactory-visualizer/package-lock.json
            masfactory-visualizer/webview-ui/package-lock.json
      - name: Install extension dependencies
        working-directory: masfactory-visualizer
        run: npm ci
      - name: Install webview dependencies
        working-directory: masfactory-visualizer/webview-ui
        run: npm ci
```

Package-then-publish flow (`.github/workflows/publish-visualizer.yml:111-140`):

```
- name: Package VSIX
  id: package_extension
  uses: HaaLeo/publish-vscode-extension@v2
  with:
    pat: dry-run-token
    packagePath: ./masfactory-visualizer
    dryRun: true
- name: Upload VSIX artifact
  uses: actions/upload-artifact@v4
  with:
    name: masfactory-visualizer-vsix
    path: ${{ steps.package_extension.outputs.vsixPath }}
- name: Publish to Open VSX
  if: ${{ !inputs.dry_run && (inputs.target == 'both' || inputs.target == 'open-vsx') }}
  uses: HaaLeo/publish-vscode-extension@v2
  with:
    pat: ${{ secrets.OPEN_VSX_TOKEN }}
    extensionFile: ${{ steps.package_extension.outputs.vsixPath }}
    skipDuplicate: true
- name: Publish to Visual Studio Marketplace
  if: ${{ !inputs.dry_run && (inputs.target == 'both' || inputs.target == 'vscode-marketplace') }}
  uses: HaaLeo/publish-vscode-extension@v2
  with:
    pat: ${{ secrets.VS_MARKETPLACE_TOKEN }}
    registryUrl: https://marketplace.visualstudio.com
    extensionFile: ${{ steps.package_extension.outputs.vsixPath }}
    skipDuplicate: true
```

| Step | Gate / secret (`.github/workflows/publish-visualizer.yml:125-140`) |
|---|---|
| `Publish to Open VSX` | `if: ${{ !inputs.dry_run && (inputs.target == 'both' \|\| inputs.target == 'open-vsx') }}`, `pat: ${{ secrets.OPEN_VSX_TOKEN }}`, `skipDuplicate: true` |
| `Publish to Visual Studio Marketplace` | `if: ${{ !inputs.dry_run && (inputs.target == 'both' \|\| inputs.target == 'vscode-marketplace') }}`, `pat: ${{ secrets.VS_MARKETPLACE_TOKEN }}`, `registryUrl: https://marketplace.visualstudio.com`, `skipDuplicate: true` |

## .github/workflows/publish.yml
Builds and publishes the Python package to PyPI (`.github/workflows/publish.yml:146`).

Triggers (`.github/workflows/publish.yml:149-152`):

```
on:
  push:
    tags:
      - "v*"
  workflow_dispatch:
```

Build job (`.github/workflows/publish.yml:157-183`):

```
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout source
        uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.10"
      - name: Install build tools
        run: python -m pip install --upgrade build twine
      - name: Build distributions
        run: python -m build
      - name: Check distributions
        run: python -m twine check dist/*
      - name: Upload build artifacts
        uses: actions/upload-artifact@v4
        with:
          name: python-package-dists
          path: dist/
```

Publish job with trusted publishing (`.github/workflows/publish.yml:185-202`):

```
publish:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: pypi
      url: https://pypi.org/p/masfactory
    permissions:
      id-token: write
    steps:
      - name: Download build artifacts
        uses: actions/download-artifact@v4
        with:
          name: python-package-dists
          path: dist/
      - name: Publish to PyPI
        uses: pypa/gh-action-pypi-publish@release/v1
```

| Job | Key config (`.github/workflows/publish.yml:157-202`) |
|---|---|
| `build` | `runs-on: ubuntu-latest`, Python `"3.10"`, `run: python -m build`, `run: python -m twine check dist/*`, artifact `name: python-package-dists`, `path: dist/` |
| `publish` | `needs: build`, `environment.name: pypi`, `url: https://pypi.org/p/masfactory`, `permissions.id-token: write`, `uses: pypa/gh-action-pypi-publish@release/v1` |

**Covers:** `.github/workflows/docs-pages.yml`, `.github/workflows/publish-visualizer.yml`, `.github/workflows/publish.yml`
