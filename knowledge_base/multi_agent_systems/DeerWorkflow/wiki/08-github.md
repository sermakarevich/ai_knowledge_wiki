> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github/` component publishes the package to GitHub Packages when a release is published (or on manual dispatch) via a single Bun-based workflow.
## Key points
- The component consists of one workflow file, `.github/workflows/publish-github-package.yml` (.github/workflows/publish-github-package.yml:1).
- The workflow is named `Publish GitHub Package` (.github/workflows/publish-github-package.yml:1).
- It triggers on `release` events of type `published` and on `workflow_dispatch` (.github/workflows/publish-github-package.yml:3–6).
- It requests `contents: read` and `packages: write` permissions (.github/workflows/publish-github-package.yml:8–10).
- It serializes concurrent runs per ref with `concurrency.group: publish-github-package-${{ github.ref }}` and `cancel-in-progress: false` (.github/workflows/publish-github-package.yml:12–14).
- Its single `publish` job runs on `ubuntu-latest` (.github/workflows/publish-github-package.yml:16–18).
- The job checks out the release with `actions/checkout@v6`, sets up Bun `1.3.14` with `oven-sh/setup-bun@v2`, installs with `bun install --frozen-lockfile`, and gates publishing on `bun run check` (.github/workflows/publish-github-package.yml:20–33).
- Publishing runs `bun publish --access public --tolerate-republish --ignore-scripts` against the GitHub Packages registry `https://npm.pkg.github.com` authenticated with `secrets.GITHUB_TOKEN` (.github/workflows/publish-github-package.yml:35–40).
---
## Workflows / publish-github-package.yml
Trigger and permissions excerpt (verbatim):
```yaml
name: Publish GitHub Package

on:
  release:
    types: [published]
  workflow_dispatch:

permissions:
  contents: read
  packages: write
```
Concurrency excerpt (verbatim):
```yaml
concurrency:
  group: publish-github-package-${{ github.ref }}
  cancel-in-progress: false
```
Job steps excerpt (verbatim):
```yaml
jobs:
  publish:
    runs-on: ubuntu-latest

    steps:
      - name: Check out the release
        uses: actions/checkout@v6

      - name: Set up Bun
        uses: oven-sh/setup-bun@v2
        with:
          bun-version: 1.3.14

      - name: Install dependencies
        run: bun install --frozen-lockfile

      - name: Run quality checks
        run: bun run check

      - name: Publish to GitHub Packages
        run: bun publish --access public --tolerate-republish --ignore-scripts
        env:
          BUN_CONFIG_REGISTRY: https://npm.pkg.github.com
          NPM_CONFIG_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```
| Config / flag | Value |
|---|---|
| `runs-on` | `ubuntu-latest` (.github/workflows/publish-github-package.yml:18) |
| `actions/checkout` | `v6` (.github/workflows/publish-github-package.yml:22) |
| `oven-sh/setup-bun` | `v2` (.github/workflows/publish-github-package.yml:25) |
| `bun-version` | `1.3.14` (.github/workflows/publish-github-package.yml:27) |
| Install | `bun install --frozen-lockfile` (.github/workflows/publish-github-package.yml:30) |
| Quality gate | `bun run check` (.github/workflows/publish-github-package.yml:33) |
| Publish | `bun publish --access public --tolerate-republish --ignore-scripts` (.github/workflows/publish-github-package.yml:36) |
| `BUN_CONFIG_REGISTRY` | `https://npm.pkg.github.com` (.github/workflows/publish-github-package.yml:38) |
| `NPM_CONFIG_TOKEN` | `${{ secrets.GITHUB_TOKEN }}` (.github/workflows/publish-github-package.yml:39) |
**Covers:** `.github/workflows/publish-github-package.yml`
