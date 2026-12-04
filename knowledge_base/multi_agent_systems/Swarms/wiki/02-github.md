> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# .github

**In one sentence:** The `.github/` component defines repo governance and automation — code ownership, issue/PR templates, a shared test-environment action, dependency automation, path-based labeling, and CI/release/lifecycle workflows.

## Key points

- `CODEOWNERS` assigns `@kyegomez` as default owner for `*` and explicitly for supply-chain paths (`/pyproject.toml`, `/.github/`, `/.github/workflows/`, `/.github/dependabot.yml`, `/.github/CODEOWNERS`), data-egress paths (`/swarms/telemetry/`), execution-surface paths (`/swarms/tools/`, `/swarms/structs/autonomous_loop_utils.py`), and `/SECURITY.md` (`.github/CODEOWNERS:23-52; 02-github.md:23-52`).
- `FUNDING.yml` declares `github: [kyegomez]` as the only enabled funding platform with all other platforms commented out (`.github/FUNDING.yml:3; 02-github.md:59`).
- The bug-report template sets `labels: bug` and `assignees: kyegomez` with `title: "[BUG] "`, while the feature-request template sets `assignees: 'kyegomez'` with sections for problem, solution, alternatives, and context (`.github/ISSUE_TEMPLATE/bug_report.md:4-6; 02-github.md:78-80`, `.github/ISSUE_TEMPLATE/feature_request.md:4-6; 02-github.md:110-112`).
- `PULL_REQUEST_TEMPLATE.md` requires description/issue/dependencies/maintainer-tag/Twitter-handle, requires `make format`, `make lint`, `make test` before submitting, requires a test plus example notebook for new integrations, and routes all listed maintainer areas to `kye@swarms.world` (`.github/PULL_REQUEST_TEMPLATE.md:3-25; 02-github.md:134-156`).
- `action.yml` defines a composite action named `Init Environment` that checks out code, sets up `matrix.python-version`, installs Poetry with in-project venvs, caches `.venv` by `poetry.lock` hash, runs `poetry install --no-interaction --no-root --with test --with dev --all-extras` on cache miss, and exports the venv `PATH` to `$GITHUB_ENV` (`.github/action.yml:1-33; 02-github.md:167-199`).
- `dependabot.yml` (v2) schedules weekly updates for `github-actions` and `pip` ecosystems at `directory: "/"`, `labeler.yml` maps 9 labels to path globs (e.g. `agents: swarms/agents/**`, `structs: swarms/structs/**`), and `workflows/label.yml` runs `actions/labeler@v6` on `pull_request_target` (`.github/dependabot.yml:5-11; 02-github.md:207-215`, `.github/labeler.yml:1-15; 02-github.md:222-255`, `.github/workflows/label.yml:8-21; 02-github.md:364-376`).
- CI enforces `black . --check --diff` plus `ruff check .` on push/PR (`lint.yml`), `flake8` syntax checks plus `pytest` on Python 3.10–3.12 (`python-package.yml`), full `pytest tests/ -v` on master (`tests.yml`), Pyre type checking via `facebook/pyre-action` with `repo-directory: './'` (`pyre.yml`), and `dependency-review-action@v4` with `comment-summary-in-pr: always` (`dependency-review.yml`) (`.github/workflows/lint.yml:23-30; 02-github.md:404-413`, `.github/workflows/python-package.yml:15-45; 02-github.md:483-515`, `.github/workflows/tests.yml:1-32; 02-github.md:728-760`, `.github/workflows/pyre.yml:34-47; 02-github.md:447-465`, `.github/workflows/dependency-review.yml:21-35; 02-github.md:321-350`).
- Release only happens on a merged master PR touching `pyproject.toml` that carries the `release` label, then builds with Poetry 1.4.2, tags `v<poetry version --short>`, attaches `dist/*` via `ncipollo/release-action@v1`, and runs `poetry publish` with `POETRY_PYPI_TOKEN_PYPI` (`RELEASE.yml:2-48; 02-github.md:262-307`); `test-main-features.yml` separately installs Poetry, injects seven `*_API_KEY` secrets, runs `tests/test_main_features.py`, uploads `test_runs/`, comments a PR summary, and runs a Codecov coverage job on PRs (`test-main-features.yml:56-150; 02-github.md:629-723`).

---

## Ownership and funding

`CODEOWNERS` header states the last matching pattern wins, owners are auto-requested on matching PRs, and blocking enforcement depends on a `master` branch ruleset (`.github/CODEOWNERS:1-8; 02-github.md:9-16`):

```text
# The LAST matching pattern wins. Owners are auto-requested for review on any
# PR that touches a matching path. Enforcement (blocking merge until a code
# owner approves) only takes effect once a branch ruleset for `master` turns on
# "Require review from Code Owners" — this file defines *who*, the ruleset
# defines *whether it's mandatory*.
```

| Path pattern | Owner |
|---|---|
| `*` (default) | `@kyegomez` (`.github/CODEOWNERS:23; 02-github.md:23`) |
| `/pyproject.toml`, `/.github/`, `/.github/workflows/`, `/.github/dependabot.yml`, `/.github/CODEOWNERS` | `@kyegomez` (`.github/CODEOWNERS:29-33; 02-github.md:29-33`) |
| `/swarms/telemetry/` | `@kyegomez` (`.github/CODEOWNERS:39; 02-github.md:39`) |
| `/swarms/tools/`, `/swarms/structs/autonomous_loop_utils.py` | `@kyegomez` (`.github/CODEOWNERS:45-46; 02-github.md:45-46`) |
| `/SECURITY.md` | `@kyegomez` (`.github/CODEOWNERS:51; 02-github.md:51`) |

Funding (`.github/FUNDING.yml:1-14; 02-github.md:56-70`):

```yaml
github: [kyegomez]
# patreon: # Replace with a single Patreon username
# open_collective: # Replace with a single Open Collective username
# ko_fi: # Replace with a single Ko-fi username
```

## Issue and PR templates

Bug report front matter (`.github/ISSUE_TEMPLATE/bug_report.md:1-6; 02-github.md:75-80`):

```yaml
name: Bug report
about: Create a report to help us improve
title: "[BUG] "
labels: bug
assignees: kyegomez
```

Body sections are `Describe the bug`, `To Reproduce` (4 numbered steps), `Expected behavior`, `Screenshots`, `Additional context` (`.github/ISSUE_TEMPLATE/bug_report.md:11-28; 02-github.md:84-102`).

Feature request front matter (`.github/ISSUE_TEMPLATE/feature_request.md:1-6; 02-github.md:106-112`):

```yaml
name: Feature request
about: Suggest an idea for this project
title: ''
labels: ''
assignees: 'kyegomez'
```

PR template requirements verbatim (`.github/PULL_REQUEST_TEMPLATE.md:5-18; 02-github.md:134-149`):

```text
Replace this comment with:
  - Description: a description of the change,
  - Issue: the issue # it fixes (if applicable),
  - Dependencies: any dependencies required for this change,
  - Tag maintainer: for a quicker response, tag the relevant maintainer (see below),
  - Twitter handle: we announce bigger features on Twitter. If your PR gets announced and you'd like a mention, we'll gladly shout you out!

Please make sure your PR is passing linting and testing before submitting. Run `make format`, `make lint` and `make test` to check this locally.
```

| PR-template maintainer area | Contact |
|---|---|
| General / Misc / unknown | `kye@swarms.world` (`.github/PULL_REQUEST_TEMPLATE.md:22; 02-github.md:152`) |
| DataLoaders / VectorStores / Retrievers | `kye@swarms.world` (`.github/PULL_REQUEST_TEMPLATE.md:23; 02-github.md:153`) |
| `swarms.models` | `kye@swarms.world` (`.github/PULL_REQUEST_TEMPLATE.md:24; 02-github.md:154`) |
| `swarms.memory` | `kye@swarms.world` (`.github/PULL_REQUEST_TEMPLATE.md:25; 02-github.md:155`) |
| `swarms.structures` | `kye@swarms.world` (`.github/PULL_REQUEST_TEMPLATE.md:26; 02-github.md:156`) |

New integrations must include `1. a test for the integration, preferably unit tests that do not rely on network access, 2. an example notebook showing its use` (`.github/PULL_REQUEST_TEMPLATE.md:16-18; 02-github.md:146-148`).

## Shared action and supply-chain automation

Composite action (`.github/action.yml:1-6; 02-github.md:166-171`):

```yaml
name: "Init Environment"
description: "Initialize environment for tests"
runs:
  using: "composite"
```

| Step | Exact behavior |
|---|---|
| Checkout | `uses: actions/checkout@v3` (`.github/action.yml:9; 02-github.md:173`) |
| Python | `uses: actions/setup-python@v4` with `python-version: ${{ matrix.python-version }}` (`.github/action.yml:11-14; 02-github.md:174-177`) |
| Poetry | `uses: snok/install-poetry@v1` with `virtualenvs-create: true`, `virtualenvs-in-project: true`, `installer-parallel: true` (`.github/action.yml:15-20; 02-github.md:178-183`) |
| Cache | `uses: actions/cache@v3` with `path: .venv`, `key: venv-${{ runner.os }}-${{ steps.setup-python.outputs.python-version }}-${{hashFiles('**/poetry.lock') }}` (`.github/action.yml:21-25; 02-github.md:184-189`) |
| Install | `run: poetry install --no-interaction --no-root --with test --with dev --all-extras`, gated on `steps.cached-poetry-dependencies.outputs.cache-hit != 'true'` (`.github/action.yml:26-29; 02-github.md:190-193`) |
| Activate | `source .venv/bin/activate` then `echo PATH=$PATH >> $GITHUB_ENV` (`.github/action.yml:30-33; 02-github.md:194-198`) |

Dependabot (`.github/dependabot.yml:1-11; 02-github.md:204-215`):

```yaml
version: 2
updates:
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"
```

Dependency review (`dependency-review.yml:21-35; 02-github.md:321-335`) runs on `pull_request` to `master`, with `permissions: contents: read, pull-requests: write`, step `uses: actions/dependency-review-action@v4` and `with: comment-summary-in-pr: always`; `fail-on-severity`, `deny-licenses`, and `retry-on-snapshot-warnings` are present only as commented-out options (`.github/workflows/dependency-review.yml:36-40; 02-github.md:346-350`).

## Labeling

Workflow (`.github/workflows/label.yml:1-21; 02-github.md:355-376`):

```yaml
name: Labeler
on: [pull_request_target]
jobs:
  label:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pull-requests: write
    steps:
      - uses: actions/labeler@v6
        with:
          repo-token: "${{ secrets.GITHUB_TOKEN }}"
```

Label-to-path table from `.github/labeler.yml:1-15; 02-github.md:220-255`:

| Label | Glob |
|---|---|
| `documentation` | `docs/**`, `*.md` |
| `tests` | `tests/**` |
| `agents` | `swarms/agents/**` |
| `artifacts` | `swarms/artifacts/**` |
| `memory` | `swarms/memory/**` |
| `models` | `swarms/models/**` |
| `prompts` | `swarms/prompts/**` |
| `structs` | `swarms/structs/**` |
| `telemetry` | `swarms/telemetry/**` |
| `tools` | `swarms/tools/**` |
| `utils` | `swarms/utils/**` |

## Continuous integration: lint, types, tests

| Workflow | Trigger | Runner / matrix | Steps |
|---|---|---|---|
| `lint.yml` (`Lint`; `02-github.md:382-383`) | `on: [push, pull_request]` (`02-github.md:383`) | `ubuntu-latest`, Python `3.10` (`02-github.md:387-394`) | pip cache keyed on `pyproject.toml`; `pip install black==24.2.0 ruff==0.2.1`; `black . --check --diff`; `ruff check .` (`02-github.md:396-413`) |
| `python-package.yml` (`Python package`; `02-github.md:475`) | push/PR to `master` (`02-github.md:477-481`) | `ubuntu-latest`, `timeout-minutes: 20`, matrix `["3.10", "3.11", "3.12"]` with `fail-fast: false` (`02-github.md:486-491`) | `pip install flake8 pytest`, optional `requirements.txt`, `pip install -e . --no-deps`; `flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics` then advisory `--exit-zero --max-complexity=10 --max-line-length=127`; `pytest` (`02-github.md:499-514`) |
| `tests.yml` (`Run Tests`; `02-github.md:728`) | push/PR to `master` (`02-github.md:730-734`) | `ubuntu-latest`, `timeout-minutes: 20` (`02-github.md:738-739`) | checkout, Python `3.10`, install Poetry via `install.python-poetry.org`, `poetry install --with test`, `poetry run pytest tests/ -v` (`02-github.md:742-759`) |
| `pyre.yml` (`Pyre`; `02-github.md:434`) | `workflow_dispatch`, push/PR to `master` (`02-github.md:436-441`) | `ubuntu-latest`, `contents: read` + job `security-events: write` (`02-github.md:443-451`) | checkout with `submodules: true`, `uses: facebook/pyre-action@12b8d923443ea66cb657facc2e5faac1c8c86e64` with `repo-directory: './'`, `requirements-path: 'requirements.txt'` (`02-github.md:455-464`) |

## Release and main-features testing

Release gate (`.github/workflows/RELEASE.yml:2-9; 02-github.md:262-269`):

```yaml
on:
  pull_request:
    types:
      - closed
    branches:
      - master
    paths:
      - "pyproject.toml"
```

Job `if_release` condition verbatim (`02-github.md:274-276`):

```yaml
if: |
  ${{ github.event.pull_request.merged == true }}
  && ${{ contains(github.event.pull_request.labels.*.name, 'release') }}
```

Then with `POETRY_VERSION: "1.4.2"` (`02-github.md:271`): checkout, `pipx install poetry==$POETRY_VERSION`, Python `3.10` with `cache: "poetry"`, `poetry build`, `echo version=$(poetry version --short) >> $GITHUB_OUTPUT`, `ncipollo/release-action@v1` with `artifacts: "dist/*"`, `draft: false`, `generateReleaseNotes: true`, `tag: v${{ steps.check-version.outputs.version }}`, `commit: master`, and `poetry publish` with `POETRY_PYPI_TOKEN_PYPI: ${{ secrets.PYPI_API_TOKEN }}` (`.github/workflows/RELEASE.yml:28-48; 02-github.md:279-307`).

`test-main-features.yml` triggers on push/PR to `master` for paths `tests/test_main_features.py`, `swarms/**`, `requirements.txt`, `pyproject.toml`, plus `workflow_dispatch` (`02-github.md:576-591`); job `test-main-features` (`timeout-minutes: 30`) installs Poetry, runs `poetry install --only main,test`, exports seven secrets (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GOOGLE_API_KEY`, `COHERE_API_KEY`, `HUGGINGFACE_API_KEY`, `REPLICATE_API_KEY`, `TOGETHER_API_KEY`) to `$GITHUB_ENV`, runs `poetry run python tests/test_main_features.py`, uploads `test_runs/` for 7 days, and comments the PR with the `## Summary` extract from the latest `.md` report (`02-github.md:594-687`); PR-only job `test-coverage` (needs `test-main-features`) runs `pytest tests/test_main_features.py --cov=swarms --cov-report=xml --cov-report=html` and uploads via `codecov/codecov-action@v5` with `flags: main-features`, `fail_ci_if_error: false` (`02-github.md:689-722`).

## Lifecycle automation: stale and welcome

`stale.yml` runs on `cron: "0 0 * * *"` (comment says 1:30 UTC everyday) with `issues: write, pull-requests: write` and `uses: actions/stale@v10` (`.github/workflows/stale.yml:7-24; 02-github.md:527-538`):

| Setting | Value |
|---|---|
| `days-before-issue-stale` / `days-before-issue-close` | `14` / `14` (`02-github.md:541-542`) |
| `stale-issue-label` / `close-issue-reason` | `status:stale` / `not_planned` (`02-github.md:543-544`) |
| `any-of-labels` | `status:awaiting user response,status:more data needed` (`02-github.md:545`) |
| `exempt-issue-labels` / `exempt-pr-labels` | `override-stale` / `override-stale` (`02-github.md:566-568`) |
| `days-before-pr-stale` / `days-before-pr-close` | `14` / `14` (`02-github.md:554-555`) |
| `stale-pr-label` | `status:stale` (`02-github.md:556`) |

`welcome.yml` triggers on `issues: [opened]` and `pull_request_target: [opened]`, job `👋 Welcome` with `permissions: write-all` on `ubuntu-latest`, step `uses: actions/first-interaction@v3.1.0` with `issue_message: "Hello there, thank you for opening an Issue ! 🙏🏻 The team was notified and they will get back to you asap."` and `pr_message: "Hello there, thank you for opening an PR ! 🙏🏻 The team was notified and they will get back to you asap."` (`.github/workflows/welcome.yml:1-19; 02-github.md:764-783`).

No truncated files were noted in the chunk; all 18 source files were fully shown.

**Covers:** `.github/CODEOWNERS`, `.github/FUNDING.yml`, `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/action.yml`, `.github/dependabot.yml`, `.github/labeler.yml`, `.github/workflows/RELEASE.yml`, `.github/workflows/dependency-review.yml`, `.github/workflows/label.yml`, `.github/workflows/lint.yml`, `.github/workflows/pyre.yml`, `.github/workflows/python-package.yml`, `.github/workflows/stale.yml`, `.github/workflows/test-main-features.yml`, `.github/workflows/tests.yml`, `.github/workflows/welcome.yml`
