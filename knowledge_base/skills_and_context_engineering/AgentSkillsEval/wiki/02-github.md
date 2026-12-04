> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component defines issue/PR templates, dependency updates, and CI/docs/publish/security automation for the repo.
## Key points
- Bug-report form (`.github/ISSUE_TEMPLATE/bug_report.yml:9`) collects `summary`, `reproduction` (rendered as `shell`), `version`, and `logs or artifacts`, with `summary` and `reproduction` marked `required: true` (`.github/ISSUE_TEMPLATE/bug_report.yml:19`).
- Feature-request form (`.github/ISSUE_TEMPLATE/feature_request.yml:1`) collects `problem`, `proposal`, and `alternatives`, with `problem` and `proposal` marked `required: true` (`.github/ISSUE_TEMPLATE/feature_request.yml:12`).
- Pull-request template (`.github/PULL_REQUEST_TEMPLATE.md:5`) requires `Summary`, `Validation` with `npm test` and `npm pack --dry-run`, and `Notes` sections (`.github/PULL_REQUEST_TEMPLATE.md:7`).
- Dependabot config (`.github/dependabot.yml:1`) schedules weekly updates for `npm` (`directory: /`, `open-pull-requests-limit: 5`) and `github-actions` (`.github/dependabot.yml:7`).
- CI workflow (`.github/workflows/ci.yml:1`) runs on `pull_request` and `push` to `main` across Node `[18, 20, 22]` with `fail-fast: false`, executing `npm ci`, `npm run typecheck`, `npm test`, and `npm pack --dry-run` (`.github/workflows/ci.yml:18`).
- CodeQL workflow (`.github/workflows/codeql.yml:1`) is gated by `vars.CODEQL_ADVANCED_ENABLED == 'true'`, analyzes `actions` and `javascript-typescript` with `build-mode: none` and a 30-minute timeout (`.github/workflows/codeql.yml:10`).
- Docs workflow (`.github/workflows/pages.yml:1`) deploys `docs` to GitHub Pages on `push` to `main` touching `docs/**`, plus `workflow_dispatch`, using `pages: write` / `id-token: write` permissions (`.github/workflows/pages.yml:12`).
- Publish workflow (`.github/workflows/publish.yml:1`) runs on `release: [published]`, uses Node 22 with `registry-url: https://registry.npmjs.org`, and runs `npm publish --provenance --access public` with `NODE_AUTH_TOKEN: ${{ secrets.NPM_TOKEN }}` (`.github/workflows/publish.yml:22`).
---
## Issue templates
Bug-report form requires a summary and reproduction; feature-request form requires a problem and proposal.

Verbatim excerpts:

`.github/ISSUE_TEMPLATE/bug_report.yml:9`:
```yaml
name: Bug report
description: Report something broken in the SDK, CLI, or reports.
labels: [bug]
body:
  - type: textarea
    id: summary
    attributes:
      label: Summary
      description: What happened?
    validations:
      required: true
  - type: textarea
    id: reproduction
    attributes:
      label: Reproduction
      description: Minimal commands, skill files, or config needed to reproduce.
      render: shell
    validations:
      required: true
  - type: input
    id: version
    attributes:
      label: Version
      placeholder: agent-skills-eval 0.1.0, Node 22
  - type: textarea
    id: logs
    attributes:
      label: Logs or artifacts
      description: Paste relevant output, JSONL events, or artifact paths.
```

`.github/ISSUE_TEMPLATE/feature_request.yml:1`:
```yaml
name: Feature request
description: Suggest an improvement for skill evaluation workflows.
labels: [enhancement]
body:
  - type: textarea
    id: problem
    attributes:
      label: Problem
      description: What are you trying to evaluate or automate?
    validations:
      required: true
  - type: textarea
    id: proposal
    attributes:
      label: Proposal
      description: What should agent-skills-eval do?
    validations:
      required: true
  - type: textarea
    id: alternatives
    attributes:
      label: Alternatives
      description: Any current workaround or competing approach?
```

| Parameter | File:line | Value |
|---|---|---|
| `labels` (bug report) | `.github/ISSUE_TEMPLATE/bug_report.yml:11` | `[bug]` |
| `id: summary validations.required` | `.github/ISSUE_TEMPLATE/bug_report.yml:19` | `true` |
| `id: reproduction render` | `.github/ISSUE_TEMPLATE/bug_report.yml:25` | `shell` |
| `id: reproduction validations.required` | `.github/ISSUE_TEMPLATE/bug_report.yml:27` | `true` |
| `id: version placeholder` | `.github/ISSUE_TEMPLATE/bug_report.yml:30` | `agent-skills-eval 0.1.0, Node 22` |
| `labels` (feature request) | `.github/ISSUE_TEMPLATE/feature_request.yml:3` | `[enhancement]` |
| `id: problem validations.required` | `.github/ISSUE_TEMPLATE/feature_request.yml:9` | `true` |
| `id: proposal validations.required` | `.github/ISSUE_TEMPLATE/feature_request.yml:15` | `true` |

## Pull-request template and Dependabot
PRs must declare validation via `npm test` and `npm pack --dry-run`; Dependabot keeps npm and Actions dependencies current weekly.

Verbatim excerpts:

`.github/PULL_REQUEST_TEMPLATE.md:1`:
```md
## Summary

-

## Validation

- [ ] `npm test`
- [ ] `npm pack --dry-run`

## Notes

-
```

`.github/dependabot.yml:1`:
```yaml
version: 2
updates:
  - package-ecosystem: npm
    directory: /
    schedule:
      interval: weekly
    open-pull-requests-limit: 5
  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: weekly
```

| Parameter | File:line | Value |
|---|---|---|
| `package-ecosystem` | `.github/dependabot.yml:3` | `npm` |
| `directory` | `.github/dependabot.yml:4` | `/` |
| `schedule.interval` | `.github/dependabot.yml:6` | `weekly` |
| `open-pull-requests-limit` | `.github/dependabot.yml:7` | `5` |
| `package-ecosystem` | `.github/dependabot.yml:8` | `github-actions` |

## CI workflow
Matrix-tested typecheck, unit tests, and pack dry-run on every PR and `main` push.

Verbatim excerpt (`.github/workflows/ci.yml:1`):
```yaml
name: CI

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  test:
    name: Node ${{ matrix.node }}
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      matrix:
        node: [18, 20, 22]
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: ${{ matrix.node }}
          cache: npm
      - run: npm ci
      - run: npm run typecheck
      - run: npm test
      - run: npm pack --dry-run
```

| Config | File:line | Value |
|---|---|---|
| `on.pull_request` | `.github/workflows/ci.yml:4` | runs on all PRs |
| `on.push.branches` | `.github/workflows/ci.yml:6` | `[main]` |
| `permissions.contents` | `.github/workflows/ci.yml:9` | `read` |
| `strategy.fail-fast` | `.github/workflows/ci.yml:16` | `false` |
| `matrix.node` | `.github/workflows/ci.yml:18` | `[18, 20, 22]` |
| `runs-on` | `.github/workflows/ci.yml:15` | `ubuntu-latest` |
| `setup-node cache` | `.github/workflows/ci.yml:24` | `npm` |

## CodeQL workflow
Advanced CodeQL analysis for Actions and JavaScript/TypeScript, gated off until enabled on `main`.

Verbatim excerpt (`.github/workflows/codeql.yml:1`):
```yaml
name: CodeQL advanced

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  schedule:
    - cron: '31 6 * * 1'
  workflow_dispatch:

permissions:
  contents: read

jobs:
  analyze:
    # Keep default setup active until this workflow has landed on main.
    # See CONTRIBUTING.md for the one-time switch to advanced setup.
    if: vars.CODEQL_ADVANCED_ENABLED == 'true'
    name: Analyze (${{ matrix.language }})
    runs-on: ubuntu-latest
    timeout-minutes: 30
    permissions:
      contents: read
      security-events: write
    strategy:
      fail-fast: false
      matrix:
        language: [actions, javascript-typescript]
    steps:
      - uses: actions/checkout@v7
        with:
          persist-credentials: false
      - uses: github/codeql-action/init@v4
        with:
          languages: ${{ matrix.language }}
          build-mode: none
      - uses: github/codeql-action/analyze@v4
        with:
          category: /language:${{ matrix.language }}
```

| Config | File:line | Value |
|---|---|---|
| `if` | `.github/workflows/codeql.yml:20` | `vars.CODEQL_ADVANCED_ENABLED == 'true'` |
| `timeout-minutes` | `.github/workflows/codeql.yml:23` | `30` |
| `matrix.language` | `.github/workflows/codeql.yml:30` | `[actions, javascript-typescript]` |
| `init build-mode` | `.github/workflows/codeql.yml:37` | `none` |
| `schedule cron` | `.github/workflows/codeql.yml:10` | `31 6 * * 1` |

## Docs and publish workflows
Pages deploy publishes `docs/`; npm publish runs with provenance on GitHub releases.

Verbatim excerpts:

`.github/workflows/pages.yml:1`:
```yaml
name: Docs

on:
  push:
    branches: [main]
    paths:
      - docs/**
      - .github/workflows/pages.yml
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: true

jobs:
  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/configure-pages@v6
      - uses: actions/upload-pages-artifact@v5
        with:
          path: docs
      - id: deployment
        uses: actions/deploy-pages@v5
```

`.github/workflows/publish.yml:1`:
```yaml
name: Publish

on:
  release:
    types: [published]

permissions:
  contents: read
  id-token: write

jobs:
  npm:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: 22
          cache: npm
          registry-url: https://registry.npmjs.org
      - run: npm ci
      - run: npm test
      - run: npm publish --provenance --access public
        env:
          NODE_AUTH_TOKEN: ${{ secrets.NPM_TOKEN }}
```

| Config | File:line | Value |
|---|---|---|
| `pages on.push.paths` | `.github/workflows/pages.yml:7` | `docs/**`, `.github/workflows/pages.yml` |
| `pages permissions` | `.github/workflows/pages.yml:12` | `contents: read`, `pages: write`, `id-token: write` |
| `pages concurrency.group` | `.github/workflows/pages.yml:17` | `pages` |
| `pages upload path` | `.github/workflows/pages.yml:30` | `docs` |
| `pages environment.name` | `.github/workflows/pages.yml:22` | `github-pages` |
| `publish on.release.types` | `.github/workflows/publish.yml:5` | `[published]` |
| `publish node-version` | `.github/workflows/publish.yml:15` | `22` |
| `publish registry-url` | `.github/workflows/publish.yml:18` | `https://registry.npmjs.org` |
| `publish run` | `.github/workflows/publish.yml:22` | `npm publish --provenance --access public` |
| `publish NODE_AUTH_TOKEN` | `.github/workflows/publish.yml:24` | `${{ secrets.NPM_TOKEN }}` |

**Covers:** `.github/ISSUE_TEMPLATE/bug_report.yml`, `.github/ISSUE_TEMPLATE/feature_request.yml`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/dependabot.yml`, `.github/workflows/ci.yml`, `.github/workflows/codeql.yml`, `.github/workflows/pages.yml`, `.github/workflows/publish.yml`
