> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component automates build, documentation regeneration, and cross-platform testing of the GraphAI monorepo via two GitHub Actions workflows.
## Key points
- The `Update Build` workflow triggers only on `push` to the `main` branch (`.github/workflows/build.yml:11-14`).
- The `Update Build` workflow requests `contents: write` permission so it can push regenerated files back to `main` (`.github/workflows/build.yml:16-17`).
- The `Update Build` job runs on `ubuntu-latest` with a Node.js `22.x` matrix and only executes when `github.repository_owner == 'receptron'` (`.github/workflows/build.yml:20-25`).
- Its steps reinstall, rebuild, reformat, and regenerate docs with `yarn install`, `yarn run build`, `yarn run format`, `yarn run doc`, `yarn run markdown`, and `yarn run monoRepoAgentDoc` (`.github/workflows/build.yml:33-38`).
- It stages and conditionally commits regenerated `packages/*/lib/*`, `docs/agentDocs/*`, `docs/apiDoc/*`, and package/agent `README.md` files, pushing only when the staged diff is non-empty (`.github/workflows/build.yml:39-50`).
- It performs a second conditional commit of any remaining working-tree diff with message `format`, otherwise logging `No change format` (`.github/workflows/build.yml:51-58`).
- The `Node.js CI` workflow triggers on `pull_request` with read-only `contents: read` permission (`.github/workflows/node.js.yml:69-73`).
- The `Node.js CI` job tests a matrix of `os: [ubuntu-latest, macos-latest, windows-latest]` by `node-version: [24.x, 22.x]` with `fail-fast: false` and `bash` shell, then runs install, build, background test servers, `yarn run test`, `http_test`, and `eslint` (`.github/workflows/node.js.yml:78-102`).
---
## Update Build workflow
Rebuilds and self-commits generated build output and documentation on every push to `main`:

```yaml
on:
  push:
    branches:
      - main
```
`.github/workflows/build.yml:11-14`

```yaml
permissions:
  contents: write
```
`.github/workflows/build.yml:16-17`

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    if: github.repository_owner == 'receptron'
    strategy:
      matrix:
        node-version: [22.x]
```
`.github/workflows/build.yml:19-25`

| Step | Command / use | Source |
|---|---|---|
| Checkout | `actions/checkout@v6` | `.github/workflows/build.yml:27` |
| Setup Node | `actions/setup-node@v6` with `node-version: ${{ matrix.node-version }}`, `cache: 'npm'` | `.github/workflows/build.yml:28-32` |
| Install | `yarn install` | `.github/workflows/build.yml:33` |
| Build | `yarn run build` | `.github/workflows/build.yml:34` |
| Format | `yarn run format` | `.github/workflows/build.yml:35` |
| Docs | `yarn run doc` | `.github/workflows/build.yml:36` |
| Markdown | `yarn run markdown` | `.github/workflows/build.yml:37` |
| Agent docs | `yarn run monoRepoAgentDoc` | `.github/workflows/build.yml:38` |

Staging and conditional push-back:

```bash
git config user.name "GitHub Actions Bot"
git config user.email "<>"
git add packages/*/lib/* docs/agentDocs/* docs/apiDoc/* llm_agents/*/README.md agents/*/README.md packages/*/README.md
```
`.github/workflows/build.yml:39-42`

```bash
if [ $(git diff --name-only --cached | wc -l) != 0 ]; then
  git commit -m "Update lib or docs" packages/*/lib/ docs/agentDocs/* docs/apiDoc/* llm_agents/*/README.md agents/*/README.md packages/*/README.md
  git push origin main
else
  echo "No change on lib"
fi
```
`.github/workflows/build.yml:45-50`

```bash
if [ $(git diff | wc -l) != 0 ]; then
  git commit -m "format" .
  git push origin main
else
  echo "No change format"
fi
```
`.github/workflows/build.yml:53-58`

## Node.js CI workflow
Validates pull requests across operating systems and Node versions:

```yaml
name: Node.js CI

on:
  pull_request

permissions:
  contents: read
```
`.github/workflows/node.js.yml:67-73`

```yaml
runs-on: ${{ matrix.os }}
defaults:
  run:
    shell: bash
strategy:
  fail-fast: false
  matrix:
    os: [ubuntu-latest, macos-latest, windows-latest]
    node-version: [24.x, 22.x]
```
`.github/workflows/node.js.yml:78-87`

| Step | Command / use | Source |
|---|---|---|
| Checkout | `actions/checkout@v6` | `.github/workflows/node.js.yml:90` |
| Setup Node | `actions/setup-node@v6` with `node-version: ${{ matrix.node-version }}`, `cache: 'npm'` | `.github/workflows/node.js.yml:91-95` |
| Install | `yarn install` | `.github/workflows/node.js.yml:96` |
| Build | `yarn run build` | `.github/workflows/node.js.yml:97` |
| Express fixture | `cd packages/agent_filters/ && npx ts-node tests/express/server.ts &` | `.github/workflows/node.js.yml:98` |
| HTTP fixture | `cd packages/graphai/ && npx http-server tests/http-server/docs &` | `.github/workflows/node.js.yml:99` |
| Tests | `yarn run test` | `.github/workflows/node.js.yml:100` |
| Agent HTTP tests | `cd packages/agents/ && yarn http_test` | `.github/workflows/node.js.yml:101` |
| Lint | `yarn run eslint` | `.github/workflows/node.js.yml:102` |

**Covers:** `.github/workflows/build.yml`, `.github/workflows/node.js.yml`
