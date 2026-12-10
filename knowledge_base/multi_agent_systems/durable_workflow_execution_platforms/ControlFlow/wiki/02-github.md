[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component provides issue templates, label automation, release-notes configuration, and CI workflows for testing, analysis, security scanning, and PyPI publishing.
## Key points
- Provides a `🐛 Bug Report` issue form that applies `labels: [bug, pending]` and requires `description` and `version` textareas, including a `controlflow version` diagnostic step (`.github/ISSUE_TEMPLATE/bug.yml:1`, `.github/ISSUE_TEMPLATE/bug.yml:3`, `.github/ISSUE_TEMPLATE/bug.yml:45`).
- Provides a `💡 Enhancement Request` issue form that applies `labels: [enhancement, pending]` with required `description` plus `use_case` and `example` / `Proposed Implementation` fields (`.github/ISSUE_TEMPLATE/enhancement.yml:1`, `.github/ISSUE_TEMPLATE/enhancement.yml:3`, `.github/ISSUE_TEMPLATE/enhancement.yml:87`).
- Defines the AI-labeler vocabulary (`bug`, `breaking change`, `documentation`, `feature`, `enhancement`, `question`, `example`, `good first issue`, `tests`) plus an `ignore in release notes` rule for administrative, non-behavioral changes (`.github/ai-labeler.yml:1`, `.github/ai-labeler.yml:10`).
- Maps changed paths to labels via `actions/labeler`: `docs/**` to `documentation`, `examples/**` and `docs/examples/**` to `example`, and `tests/**` to `tests` (`.github/labeler.yml:1`, `.github/labeler.yml:6`, `.github/labeler.yml:11`).
- Configures generated release notes that exclude `ignore in release notes` and group labels into `New Features 🎉`, `Fixes 🐞`, `Breaking Changes 🛫`, `Docs 📚`, and `Other Changes 🦾` (`.github/release.yml:1`, `.github/release.yml:6`, `.github/release.yml:13`).
- Runs `pytest -vv` on `push` to `main` and on `pull_request` across Python `["3.9", "3.12"]` on `ubuntu-latest`, installing with `uv pip install --system ".[tests]"` and skipping fork PRs via `github.event.pull_request.head.repo.fork` (`.github/workflows/run-tests.yml:9`, `.github/workflows/run-tests.yml:26`, `.github/workflows/run-tests.yml:45`).
- Runs pre-commit static analysis on `push` to `main` and on `pull_request` with Python `3.9` via `pre-commit/action@v3.0.1`, and scans Python with CodeQL (`build-mode: none`) on `push` to `main` and weekly via `cron: '0 0 * * 0'` (`.github/workflows/static-analysis.yml:1`, `.github/workflows/static-analysis.yml:29`, `.github/workflows/codeql.yml:13`).
- Publishes to PyPI on `release: types: [published]` (or `workflow_dispatch`) with Python `3.11`, `python -m build`, and `pypa/gh-action-pypi-publish@release/v1` under the `release` environment (`.github/workflows/publish-pypi.yml:1`, `.github/workflows/publish-pypi.yml:19`, `.github/workflows/publish-pypi.yml:29`).
---
## Issue templates
Issue forms live in `.github/ISSUE_TEMPLATE/` (`.github/ISSUE_TEMPLATE/bug.yml:1`, `.github/ISSUE_TEMPLATE/enhancement.yml:1`).

Bug report header (`.github/ISSUE_TEMPLATE/bug.yml:1`):

```yaml
name: 🐛 Bug Report
description: Report a bug or unexpected behavior in ControlFlow
labels: [bug, pending]
```

It defines three `textarea` inputs — `description`, `example`, and `version` — plus `additional_context` (`.github/ISSUE_TEMPLATE/bug.yml:19`, `.github/ISSUE_TEMPLATE/bug.yml:30`, `.github/ISSUE_TEMPLATE/bug.yml:45`, `.github/ISSUE_TEMPLATE/bug.yml:63`):

```yaml
  - type: textarea
    id: description
    attributes:
      label: Description
```

```yaml
  - type: textarea
    id: example
    attributes:
      label: Example Code
      placeholder: |
        import controlflow as cf

        ...
      render: Python
```

```yaml
  - type: textarea
    id: version
    attributes:
      label: Version Information
      render: Text
    validations:
      required: true
```

The `version` field instructs the reporter to paste the output of (`.github/ISSUE_TEMPLATE/bug.yml:51`):

```bash
controlflow version
```

Enhancement request header (`.github/ISSUE_TEMPLATE/enhancement.yml:1`):

```yaml
name: 💡 Enhancement Request
description: Suggest an idea or improvement for ControlFlow
labels: [enhancement, pending]
```

Its fields are `description` (required), `use_case`, and `example` / `Proposed Implementation` (`.github/ISSUE_TEMPLATE/enhancement.yml:87`, `.github/ISSUE_TEMPLATE/enhancement.yml:99`, `.github/ISSUE_TEMPLATE/enhancement.yml:108`):

| Field `id` | Field `label` | Required |
|---|---|---|
| `description` | `Enhancement Description` | yes (`validations: required: true`) |
| `use_case` | `Use Case` | no |
| `example` | `Proposed Implementation` | no |

## Label automation
Two label configs plus two labeler workflows (`.github/ai-labeler.yml:1`, `.github/labeler.yml:1`, `.github/workflows/ai-labeler.yml:1`, `.github/workflows/labeler.yml:1`).

`.github/ai-labeler.yml` vocabulary (`.github/ai-labeler.yml:1`):

```yaml
labels:
  - bug
  - breaking change
  - documentation
  - feature
  - enhancement
  - question
  - example
  - good first issue
  - tests
  - ignore in release notes:
```

The `ignore in release notes` entry carries explicit instructions (`.github/ai-labeler.yml:10`):

```yaml
  - ignore in release notes:
    description: "Ignore this PR in release notes"
    instructions: |
      Administrative changes that don't need to be mentioned in release notes,
      such as CI configuration changes. Small changes, including typos, SHOULD
      be kept in the release notes; only changes that aren't relevant to
      behavior should be ignored.
```

`.github/labeler.yml` path rules consumed by `actions/labeler@v5` (`.github/labeler.yml:1`, `.github/workflows/labeler.yml:9`):

```yaml
documentation:
  - changed-files:
      - any-glob-to-any-file: "docs/**"

example:
  - changed-files:
      - any-glob-to-any-file:
          - "examples/**"
          - "docs/examples/**"

tests:
  - changed-files:
      - any-glob-to-any-file: "tests/**"
```

| Label | Glob |
|---|---|
| `documentation` | `docs/**` |
| `example` | `examples/**`, `docs/examples/**` |
| `tests` | `tests/**` |

The AI labeler workflow triggers on `issues` and `pull_request` `types: [opened, reopened]`, runs on `ubuntu-latest`, and calls `jlowin/ai-labeler@v0.4.0` with `include-repo-labels: true` and `openai-api-key: ${{ secrets.OPENAI_API_KEY }}` (`.github/workflows/ai-labeler.yml:3`, `.github/workflows/ai-labeler.yml:8`, `.github/workflows/ai-labeler.yml:17`):

```yaml
name: AI Labeler

on:
  issues:
    types: [opened, reopened]
  pull_request:
    types: [opened, reopened]
```

The path labeler workflow is minimal, triggering on `pull_request_target` with `pull-requests: write` permission (`.github/workflows/labeler.yml:1`):

```yaml
name: "Pull Request Labeler"
on:
  - pull_request_target
```

## Release-notes configuration
`.github/release.yml` drives changelog grouping and exclusion (`.github/release.yml:1`):

```yaml
changelog:
  exclude:
    labels:
      - ignore in release notes
```

Categories (`.github/release.yml:5`):

```yaml
  categories:
    - title: New Features 🎉
      labels:
        - feature
        - enhancement
      exclude:
        labels:
          - breaking change

    - title: Fixes 🐞
      labels:
        - bug
      exclude:
        labels:
          - breaking change

    - title: Breaking Changes 🛫
      labels:
        - breaking change

    - title: Docs 📚
      labels:
        - documentation

    - title: Other Changes 🦾
      labels:
        - "*"
```

| Category title | Included labels | Excluded labels |
|---|---|---|
| `New Features 🎉` | `feature`, `enhancement` | `breaking change` |
| `Fixes 🐞` | `bug` | `breaking change` |
| `Breaking Changes 🛫` | `breaking change` | — |
| `Docs 📚` | `documentation` | — |
| `Other Changes 🦾` | `"*"` | — |

## CI workflows
Four workflows: test, static analysis, CodeQL, and PyPI publish (`.github/workflows/run-tests.yml:1`, `.github/workflows/static-analysis.yml:1`, `.github/workflows/codeql.yml:12`, `.github/workflows/publish-pypi.yml:1`).

Triggers and runners:

| Workflow | `on:` | Runner / matrix |
|---|---|---|
| `Run tests` | `push: branches: ["main"]`, `pull_request`, `workflow_dispatch` | `ubuntu-latest`, Python `["3.9", "3.12"]`, `timeout-minutes: 15` |
| `Run static analysis` | `push: branches: ["main"]`, `pull_request`, `workflow_dispatch` | `ubuntu-latest`, Python `3.9`, `timeout-minutes: 1` |
| `CodeQL` | `push: branches: ["main"]`, `schedule: cron: '0 0 * * 0'` | `ubuntu-latest`, `language: python`, `build-mode: none` |
| `Publish ControlFlow to PyPI` | `release: types: [published]`, `workflow_dispatch` | `ubuntu-latest`, Python `3.11`, `environment: release` |

Test workflow verbatim setup (`.github/workflows/run-tests.yml:1`, `.github/workflows/run-tests.yml:34`):

```yaml
name: Run tests

env:
  # enable colored output
  # https://github.com/pytest-dev/pytest/issues/7443
  PY_COLORS: 1
```

```yaml
      - name: download uv
        run: curl -LsSf https://astral.sh/uv/install.sh | sh

      - name: Install ControlFlow
        run: uv pip install --system ".[tests]"

      - name: Run tests
        run: pytest -vv
        if: ${{ !(github.event.pull_request.head.repo.fork) }}
```

It exports `OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}` to the job environment (`.github/workflows/run-tests.yml:30`).

Static-analysis workflow (`.github/workflows/static-analysis.yml:1`):

```yaml
name: Run static analysis
```

```yaml
      - name: Run pre-commit
        uses: pre-commit/action@v3.0.1
```

CodeQL workflow analyzes `python` with `build-mode: none` and a manual-build guard (`.github/workflows/codeql.yml:12`, `.github/workflows/codeql.yml:44`):

```yaml
name: "CodeQL"

on:
  push:
    branches: [ "main" ]
  schedule:
    - cron: '0 0 * * 0'
```

```yaml
        include:
        - language: python
          build-mode: none
```

Publish workflow build and publish steps (`.github/workflows/publish-pypi.yml:22`):

```yaml
      - name: Install dependencies
        run: |
          pip install setuptools wheel build
      - name: Build
        run: |
          python -m build
      - name: Publish
        uses: pypa/gh-action-pypi-publish@release/v1
        with:
          verbose: true
```

No truncated files were noted in the chunk; all 11 source files listed were fully present.

**Covers:** `.github/ISSUE_TEMPLATE/bug.yml`, `.github/ISSUE_TEMPLATE/enhancement.yml`, `.github/ai-labeler.yml`, `.github/labeler.yml`, `.github/release.yml`, `.github/workflows/ai-labeler.yml`, `.github/workflows/codeql.yml`, `.github/workflows/labeler.yml`, `.github/workflows/publish-pypi.yml`, `.github/workflows/run-tests.yml`, `.github/workflows/static-analysis.yml`
