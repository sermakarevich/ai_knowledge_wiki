> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component standardizes contributions and automates the repo with issue/PR templates, weekly `uv` dependency updates, CI lint/typecheck/test jobs, stale-issue closing, manual live OpenAI tests, and PyPI publishing on release.
## Key points
- Provides three issue templates that pre-label reports as `bug`, `enhancement`, or `question` and require reading docs and searching existing issues first (`.github/ISSUE_TEMPLATE/bug_report.md:1-13`, `.github/ISSUE_TEMPLATE/feature_request.md:2-6`, `.github/ISSUE_TEMPLATE/question.md:2-6`).
- Requires bug reports to include Agency Swarm version, Python version, minimal reproduction script, and expected behavior (`.github/ISSUE_TEMPLATE/bug_report.md:18-24`).
- Requires pull requests to supply Summary, Test plan, Issue number, and checks for new tests, docs updates, `make lint` plus `make format`, and passing tests (`.github/PULL_REQUEST_TEMPLATE/pull_request_template.md:1-18`).
- Configures Dependabot for weekly updates of the `uv` ecosystem at the repo root (`.github/dependabot.yml:1-6`).
- Runs `CI` on `push` to `main` and filtered `pull_request` paths with parallel `lint` (`make lint`), `typecheck` (`make mypy`), and `tests` jobs on Python 3.13 plus a main-only Python 3.12 coverage job (`.github/workflows/tests.yml:1-21`, `.github/workflows/tests.yml:51-82`).
- Splits test execution by secrets availability: full `make coverage` with `OPENAI_API_KEY`/`ANTHROPIC_API_KEY` versus secrets-free `uv run pytest tests/test_*_modules` for Dependabot/fork PRs (`.github/workflows/tests.yml:70-78`).
- Maintains two stale-closing schedules (`30 1 * * *`): a broad 30-day-stale/14-day-close policy ignoring PRs and a stricter 7-day-stale/3-day-close policy for `question,needs-more-info` issues plus 30-day PR staleness (`.github/workflows/close-issues.yml:1-21`, `.github/workflows/issues.yml:1-24`).
- Publishes to PyPI on `release: published` via trusted publishing (`id-token: write`) with `uv build` and `pypa/gh-action-pypi-publish@release/v1`, and provides a manual `workflow_dispatch` live-OpenAI test job using `make coverage` with `CI: "false"` (`.github/workflows/publish.yml:3-17`, `.github/workflows/live-openai-tests.yml:3-29`).
---
## Issue templates
Templates live in `.github/ISSUE_TEMPLATE/` and share the same preface:

```
### Please read this first

- **Have you read the docs?**[Agency Swarm docs](https://agency-swarm.ai/)
- **Have you searched for related issues?** Others may have faced similar issues.
```
`.github/ISSUE_TEMPLATE/bug_report.md:10-13`

| Template file | `name` | `about` | `labels` |
|---|---|---|---|
| `bug_report.md` | `Bug report` | `Report a bug` | `bug` |
| `feature_request.md` | `Feature request` | `Suggest an idea for this project` | `enhancement` |
| `question.md` | `Question` | `Questions about the framework` | `question` |
`.github/ISSUE_TEMPLATE/bug_report.md:2-5`, `.github/ISSUE_TEMPLATE/feature_request.md:2-6`, `.github/ISSUE_TEMPLATE/question.md:2-6`

Bug reports additionally require:

```
### Debug information
- Agency Swarm version: (e.g. `v1.0.0`)
- Python version (e.g. Python 3.13)

### Repro steps

Ideally provide a minimal python script that can be run to reproduce the bug.


### Expected behavior
A clear and concise description of what you expected to happen.
```
`.github/ISSUE_TEMPLATE/bug_report.md:18-28`

Feature requests ask `What is the feature you're requesting? How would it work? Please provide examples and details if possible.` (`.github/ISSUE_TEMPLATE/feature_request.md:15-16`); question template asks `Describe your question. Provide details if available.` (`.github/ISSUE_TEMPLATE/question.md:15-16`).

## Pull request template
File `.github/PULL_REQUEST_TEMPLATE/pull_request_template.md:1-18`:

```
### Summary

<!-- Please give a short summary of the change and the problem this solves. -->

### Test plan

<!-- Please explain how this was tested -->

### Issue number

<!-- For example: "Closes #1234" -->

### Checks

- [ ] I've added new tests (if relevant)
- [ ] I've added/updated the relevant documentation
- [ ] I've run `make lint` and `make format`
- [ ] I've made sure tests pass
```

## Dependabot
File `.github/dependabot.yml:1-6`:

```
version: 2
updates:
  - package-ecosystem: "uv"
    directory: "/"
    schedule:
      interval: "weekly"
```

| Parameter | Value |
|---|---|
| `package-ecosystem` | `"uv"` |
| `directory` | `"/"` |
| `schedule.interval` | `"weekly"` |

## Workflows: stale-issue automation
Two workflows share `name: Close inactive issues` and `cron: "30 1 * * *"` (`.github/workflows/close-issues.yml:1-4`, `.github/workflows/issues.yml:1-4`).

`close-issues.yml` uses `actions/stale@v5` with PR handling disabled (`.github/workflows/close-issues.yml:15-24`):

```
- uses: actions/stale@v5
  with:
    days-before-issue-stale: 30
    days-before-issue-close: 14
    stale-issue-label: "stale"
    stale-issue-message: "This issue is stale because it has been open for 30 days with no activity. Please upgrade to the latest version and test it again."
    close-issue-message: "This issue was closed because it has been inactive for 14 days since being marked as stale. If the issue still persists, please reopen."
    days-before-pr-stale: -1
    days-before-pr-close: -1
    repo-token: ${{ secrets.GITHUB_TOKEN }}
```

`issues.yml` uses `actions/stale@v9` with targeted labels and PR staleness (`.github/workflows/issues.yml:13-25`):

```
- uses: actions/stale@v9
  with:
    days-before-issue-stale: 7
    days-before-issue-close: 3
    stale-issue-label: "stale"
    stale-issue-message: "This issue is stale because it has been open for 7 days with no activity."
    close-issue-message: "This issue was closed because it has been inactive for 3 days since being marked as stale."
    any-of-issue-labels: 'question,needs-more-info'
    days-before-pr-stale: 30
    days-before-pr-close: -1
    stale-pr-label: "stale"
    stale-pr-message: "This PR is stale because it has been open for 30 days with no activity."
    repo-token: ${{ secrets.GITHUB_TOKEN }}
```

| Workflow | Stale action | Issue stale / close | PR stale / close | Scope |
|---|---|---|---|---|
| `close-issues.yml` | `actions/stale@v5` | `30` / `14` | `-1` / `-1` (disabled) | all issues, manual `workflow_dispatch` also allowed |
| `issues.yml` | `actions/stale@v9` | `7` / `3` | `30` / `-1` | only `question,needs-more-info` issues; PRs marked `stale` but never auto-closed |

Both request `permissions: issues: write, pull-requests: write` (`.github/workflows/close-issues.yml:11-13`, `.github/workflows/issues.yml:9-11`).

## Workflows: CI tests
File `.github/workflows/tests.yml:1-18`:

```
name: CI

on:
  push:
    branches:
      - main
  pull_request:
    paths:
      - ".github/workflows/tests.yml"
      - "Makefile"
      - "pyproject.toml"
      - "uv.lock"
      - "src/**"
      - "tests/**"
      - "examples/**"

env:
  UV_FROZEN: "1"
```

Jobs (`.github/workflows/tests.yml:20-82`):

| Job | Python | Key steps |
|---|---|---|
| `lint` | `3.13` via `astral-sh/setup-uv@v5` | `make sync`, `make lint` |
| `typecheck` | `3.13` via `astral-sh/setup-uv@v5` | `make sync`, `make mypy` |
| `tests` | `3.13` via `astral-sh/setup-uv@v5` | `uv sync --all-extras --dev`, `make test-base-install`, conditional `make coverage` or `uv run pytest tests/test_*_modules` |
| `tests_py312` | `3.12` via `astral-sh/setup-uv@v5`, only `push` to `refs/heads/main` | `make sync`, `make coverage` |

Exact gating for the `tests` job (`.github/workflows/tests.yml:70-78`):

```
- name: Run tests with coverage
  if: github.event_name != 'pull_request' || (github.event.pull_request.user.login != 'dependabot[bot]' && !github.event.pull_request.head.repo.fork)
  env:
    OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
    ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
  run: make coverage

- name: Run unit tests for PRs without secrets
  if: github.event_name == 'pull_request' && (github.event.pull_request.user.login == 'dependabot[bot]' || github.event.pull_request.head.repo.fork)
  run: uv run pytest tests/test_*_modules
```

## Workflows: live OpenAI tests
Manual-only job, file `.github/workflows/live-openai-tests.yml:1-29`:

```
name: Live OpenAI Tests

on:
  workflow_dispatch:

env:
  UV_FROZEN: "1"

jobs:
  live_openai_tests:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Set up uv (Python 3.13)
        uses: astral-sh/setup-uv@v5
        with:
          enable-cache: true
          python-version: "3.13"

      - name: Install dependencies
        run: make sync

      - name: Run tests with coverage (live OpenAI enabled)
        env:
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          CI: "false"
        run: make coverage
```

## Workflows: PyPI publish
Triggered on published GitHub releases with trusted publishing, file `.github/workflows/publish.yml:3-17`:

```
on:
  release:
    types:
      - published

permissions:
  contents: read

jobs:
  publish:
    environment:
      name: pypi
      url: https://pypi.org/p/agency-swarm
    permissions:
      id-token: write # Important for trusted publishing to PyPI
    runs-on: ubuntu-latest
    env:
      OPENAI_API_KEY: fake-for-tests
```

Build and publish steps (`.github/workflows/publish.yml:22-36`):

```
steps:
  - name: Checkout repository
    uses: actions/checkout@v4
  - name: Setup uv
    uses: astral-sh/setup-uv@v5
    with:
      enable-cache: true
  - name: Install dependencies
    run: make sync
  - name: Build package
    run: uv build
  - name: Publish to PyPI
    uses: pypa/gh-action-pypi-publish@release/v1
    with:
      password: ${{ secrets.PYPI_API_TOKEN }}
```

**Covers:** `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/ISSUE_TEMPLATE/question.md`, `.github/PULL_REQUEST_TEMPLATE/pull_request_template.md`, `.github/dependabot.yml`, `.github/workflows/close-issues.yml`, `.github/workflows/issues.yml`, `.github/workflows/live-openai-tests.yml`, `.github/workflows/publish.yml`, `.github/workflows/tests.yml`
