> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` directory defines all repository automation for Apache Burr — issue/PR scaffolding, dependency updates, path-based labeling, CI test matrices, docs/site publishing, release-artifact validation, and stale/milestone governance.
## Key points
- Issue intake is scaffolded by `bug_report.md` (sections Current/Expected behavior, Steps to replicate, Library & System Information) plus `feature_request.md` and a Discord contact link in `config.yml` (`.github/ISSUE_TEMPLATE/bug_report.md:18-35`, `.github/ISSUE_TEMPLATE/feature_request.md:66-77`, `.github/ISSUE_TEMPLATE/config.yml:2-5`).
- Every PR is held to a 7-item checklist (informative title, single goal, pre-commit, tests, docs, TODO flags) in `PULL_REQUEST_TEMPLATE.md` (`.github/PULL_REQUEST_TEMPLATE.md:92-98`).
- Dependabot watches only `github-actions` in `/` with `open-pull-requests-limit: 2`, `interval: monthly`, `labels: [dependencies, area/ci]`, `commit-message: {prefix: ci, include: scope}`, reviewer `apache/burr-committers`, and a 7-day cooldown (`.github/dependabot.yml:121-142`).
- PRs are auto-labeled by path via `labeler.yml` (11 `area/*` keys) applied by `auto-label.yml`, which also triages new issues with `status/needs-triage` and adds/removes `pr/needs-rebase` on mergeability (`.github/labeler.yml:151-224`, `.github/workflows/auto-label.yml:271-339`).
- The main Python CI (`python-package.yml`) runs `pre-commit` plus 4-way Python matrix `['3.9','3.10','3.11','3.12']` across `test`, `test-tracking-server-s3`, `test-bedrock`, and `test-persister-dbs` (mongo:7.0/postgres:15/redis:7 services), plus `validate-examples` (`.github/workflows/python-package.yml:888-1028`).
- Publishing is split across `build-site.yml` (Next.js + Sphinx merged into `asf-site`/`asf-staging`), `docs.yml` (PR previews + `gh-pages`), and `sphinx-docs.yml` (build-only, 5-day artifacts), all pinned to Python `3.12` and Node `22` (`.github/workflows/build-site.yml:365-527`, `.github/workflows/docs.yml:551-617`, `.github/workflows/sphinx-docs.yml:1385-1456`).
- Release safety is enforced by `release-validation.yml` with path-gated `check-paths`, `build-artifacts` (RAT 0.18 + `generate_wheel_license.py --check`), `install-and-smoke` (Python 3.10–3.12), `bare-install`, and `sdist-wheel-equivalence` jobs (`.github/workflows/release-validation.yml:1086-1353`).
- Governance bots enforce a 14-day warn / 21-day unassign issue policy (`stale-assignments.yml`, `WARN_DAYS`/`UNASSIGN_DAYS`), a 14-day stale-to-draft / 90-day close PR policy (`stale-prs.yml`, `STALE_DAYS`/`CLOSE_DAYS`), and semver milestone auto-assignment for `main` plus release/test branches (`milestone-management.yml`) (`.github/workflows/stale-assignments.yml:1514-1516`, `.github/workflows/stale-prs.yml:1713-1716`, `.github/workflows/milestone-management.yml:663-780`).
---
## Issue and PR scaffolding
Bug reports (`bug_report.md:10-15`) set front-matter verbatim:
```yaml
name: Bug report
about: Create a bug report to help us improve Apache Burr.
title: Bug Report
labels: triage
assignees: ''
```
Body sections are `Short description`, `# Current behavior` (with `Stack Traces`, `Screenshots`, `Steps to replicate behavior`), `Library & System Information`, `# Expected behavior`, `# Additional context` (`.github/ISSUE_TEMPLATE/bug_report.md:18-42`).

Feature requests (`feature_request.md:58-63`) use `name: Feature request`, empty `title`/`labels`/`assignees`, and prompts `Is your feature request related to a problem?`, `Describe the solution you'd like`, `Describe alternatives you've considered`, `Additional context` (`.github/ISSUE_TEMPLATE/feature_request.md:66-77`).

`config.yml:47-52` keeps blank issues enabled and adds one contact link:
```yaml
blank_issues_enabled: true
contact_links:
  - name: Burr Open Source Discord Server
    url: https://discord.gg/SEjkgvYHRb
```

The PR template (`PULL_REQUEST_TEMPLATE.md:82-98`) requires `[Short description]`, `## Changes`, `## How I tested this`, `## Notes`, and a `## Checklist` of: informative title, single goal, pre-commit passed, functionality tested, new functions documented, placeholder/TODO flagged, project docs updated.

## Dependency and label configuration
`dependabot.yml:121-142`:
```yaml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    open-pull-requests-limit: 2
    schedule:
      interval: monthly
```
with `labels: [dependencies, area/ci]`, `commit-message: {prefix: ci, include: scope}`, `reviewers: ["apache/burr-committers"]`, grouped `github-dependencies: {patterns: ['*']}` and `cooldown: {default-days: 7}`.

`labeler.yml` maps paths to labels (`.github/labeler.yml:151-224`):

| Label | Path patterns |
|---|---|
| `area/core` | `burr/core/**`, `burr/lifecycle/**`, `burr/system.py` |
| `area/ui` | `telemetry/ui/**` |
| `area/storage` | `burr/core/persistence.py`, `burr/integrations/persisters/**`, `burr/tracking/server/s3/**` |
| `area/streaming` | `burr/core/parallelism.py` |
| `area/hooks` | `burr/lifecycle/**` |
| `area/tracking` | `burr/tracking/**`, `burr/telemetry.py`, `burr/visibility/**` |
| `area/integrations` | `burr/integrations/**` |
| `area/visualization` | `burr/visibility/**` |
| `area/website` | `website/**`, `docs/**` |
| `area/ci` | `.github/**`, `scripts/**`, `.pre-commit-config.yaml`, `.rat-excludes`, `pyproject.toml`, `setup.cfg` |
| `area/examples` | `examples/**`, `burr/examples/**` |
| `area/typing` | `burr/core/typing.py`, `burr/integrations/pydantic.py` |

## Auto-label workflow
`auto-label.yml:257-269` triggers on `issues: [opened]` and `pull_request_target: [opened, synchronize]` with `permissions: {contents: read, issues: write, pull-requests: write}`. Three jobs (`.github/workflows/auto-label.yml:271-339`):
- `triage-issues` adds `status/needs-triage` via `actions/github-script@v9`.
- `label-prs` runs `actions/labeler@v7` with `configuration-path: .github/labeler.yml` and `sync-labels: false`.
- `check-mergeable` polls `pulls.get`, then adds `pr/needs-rebase` when `mergeable === false` or removes it when `mergeable === true`.

## Build and test workflows
`python-package.yml:877-886` (`name: Build Burr`) runs on `push: [main]` and `pull_request: [opened, synchronize, reopened]`:

| Job | Matrix / services | Command |
|---|---|---|
| `pre-commit` (`.github/workflows/python-package.yml:888-903`) | Python 3.12, cache `~/.cache/pre-commit` | `pre-commit run --all-files` |
| `test` (`.github/workflows/python-package.yml:905-931`) | `['3.9','3.10','3.11','3.12']`, graphviz | `pytest tests --ignore=tests/integrations/persisters --ignore=tests/integrations/test_bip0042_bedrock.py` |
| `test-tracking-server-s3` (`.github/workflows/python-package.yml:933-954`) | `['3.9','3.10','3.11','3.12']` | `pytest tests/tracking/test_bip0042_s3_buffering.py -v` |
| `test-bedrock` (`.github/workflows/python-package.yml:956-977`) | `['3.9','3.10','3.11','3.12']` | `pytest tests/integrations/test_bip0042_bedrock.py -v` |
| `validate-examples` (`.github/workflows/python-package.yml:979-992`) | Python 3.12, `working-directory: ./examples` | `pytest validate_examples.py` |
| `test-persister-dbs` (`.github/workflows/python-package.yml:994-1028`) | `['3.9','3.10','3.11','3.12']`, `mongo:7.0`, `postgres:15`, `redis:7` | `BURR_CI_INTEGRATION_TESTS=true pytest tests/integrations/persisters/` |

`ui.yml:1857-1889` (`name: Node.js CI`) triggers on `push: [main]` and PRs filtered to `paths: ['telemetry/ui/**']`, with `working-directory: telemetry/ui`, `node-version: [22.x]`, and steps `npm ci --ignore-scripts`, `npm run build`, `npx vitest run`, `npm run lint`, `npm run format`.

## Docs and site publishing
`build-site.yml:363-377` (`name: Build and Deploy Site`) triggers on `push: [main]` with `paths: [docs/**, website/**, .github/workflows/build-site.yml]` plus `workflow_dispatch`, under `concurrency: {group: site-deploy, cancel-in-progress: true}`. Steps (`.github/workflows/build-site.yml:382-527`): checkout `fetch-depth: 0`; Node `22` with `cache-dependency-path: website/package-lock.json` then `npm ci` / `npm run build`; Python `3.12` + `graphviz` + `pip install -e ".[documentation]"`; Sphinx `python -m sphinx -T -W --keep-going -b dirhtml -d _build/doctrees -D language=en . _build/html`; merge landing page at root and docs at `/docs/`, copy `.htaccess`, generate static HTML redirect fallbacks to `https://burr.apache.org`; push to `asf-site` (main) or `asf-staging` via `content/` directory.

`docs.yml:551-564` (`name: documentation`) runs on `push: [main]` and PRs `[opened, synchronize, reopened]` with `permissions: {contents: write}` and `concurrency: ci-${{ github.ref }}`. It sets `PR_PATH: pull/${{github.event.number}}`, builds with `sphinx-build docs -b dirhtml _build`, posts `Starting deployment of preview` via `hasura/comment-progress@v2.3.0`, publishes PR previews and main to `gh-pages` via `peaceiris/actions-gh-pages@v4` with `keep_files: true` (`.github/workflows/docs.yml:567-617`).

`sphinx-docs.yml:1385-1399` (`name: Build Sphinx Documentation`) triggers on `push`/`pull_request` to `["main", "update_references"]` filtered to `paths: [docs/**, .github/workflows/sphinx-docs.yml]`. It builds the same Sphinx `dirhtml` command on Python `3.12` and uploads only `sphinx-docs-html` (`docs/_build/html/`) and `sphinx-docs-pdf` (`docs/_build/pdf/`) artifacts with `retention-days: 5`; deployment is left to `build-site.yml` (`.github/workflows/sphinx-docs.yml:1404-1456`).

## Release validation
`release-validation.yml:1063-1080` (`name: Release Validation`) runs on `push: [main]`, tags `v*.*.*-incubating-RC*`, PRs, weekly `cron: '0 9 * * 1'`, and `workflow_dispatch`. Jobs:
- `check-paths` skips the rest when a PR touches only `docs/`/`website/` (`.github/workflows/release-validation.yml:1086-1108`).
- `build-artifacts` (Python `3.12`, Node `22`, Java Temurin `17`, RAT `0.18`) runs `python scripts/apache_release.py all "$BURR_VERSION" 0 ci-runner --skip-signing --no-upload`, asserts three artifacts exist (`-incubating-src.tar.gz`, `-incubating-sdist.tar.gz`, `.whl`), runs `python scripts/generate_wheel_license.py --check` and `python scripts/verify_apache_artifacts.py licenses --rat-jar ... --artifacts-dir dist` (`.github/workflows/release-validation.yml:1110-1204`).
- `install-and-smoke` (Python `['3.10','3.11','3.12']`) runs `python scripts/ci_smoke_server.py --wheel "dist/..."` (`.github/workflows/release-validation.yml:1206-1246`).
- `bare-install` installs the wheel with no extras and checks `import burr; from burr.core import ApplicationBuilder, State; from burr.core.action import action` (`.github/workflows/release-validation.yml:1252-1284`).
- `sdist-wheel-equivalence` rebuilds a wheel from the extracted sdist (including the npm build) and runs `verify_apache_artifacts.py compare-wheels` (`.github/workflows/release-validation.yml:1290-1353`).
- `summary` job tail was truncated in the chunk (chunk notes `... (truncated, 1367 more characters)` at `.github/workflows/release-validation.yml:1360-1361`), so its required-check aggregation logic is not covered here instead of guessed.

## Stale and milestone governance
`stale-assignments.yml:1495-1500` (`name: Stale Assignments`, `cron: "0 9 * * 3"`) uses constants `WARN_DAYS = 14`, `UNASSIGN_DAYS = 21`, `SKIP_LABELS = ['lifecycle/frozen']` (`.github/workflows/stale-assignments.yml:1514-1516`). It paginates open issues, skips PRs/unassigned/protected ones, measures inactivity from last non-bot comment, assignment event, or creation (deliberately not `updated_at`), warns at 14 days, and at 21 days comments, removes assignees, and adds `help wanted` (`.github/workflows/stale-assignments.yml:1536-1661`).

`stale-prs.yml:1693-1698` (`name: Stale PR Lifecycle`, `cron: "0 9 * * 1"`) uses `STALE_DAYS = 14`, `CLOSE_DAYS = 90`, `SKIP_LABELS = ['lifecycle/frozen', 'pr/do-not-merge']`, `STALE_LABEL = 'pr/stale'` (`.github/workflows/stale-prs.yml:1713-1716`). It skips dependabot PRs, closes PRs idle 90+ days, and at 14+ days with an unaddressed non-author review adds `pr/stale`, converts to draft via GraphQL `convertPullRequestToDraft`, and comments (`.github/workflows/stale-prs.yml:1729-1833`).

`milestone-management.yml:646-660` (`name: Milestone Management`) triggers on `pull_request_target: [closed]` and `workflow_dispatch` with `inputs.versions` (X.Y.Z list). `assign-milestone` leaves PRs that already have a milestone alone, assigns `main` merges to the lowest open semver milestone, and maps release branches via `release-X.Y.Z`, `apache-burr-X.Y.Z-release`, `vX.Y.Z-test`, `release-X.Y`, `vX.Y-test` patterns (kept in sync with `scripts/milestone_management_preview.py`); `create-milestones` creates or re-opens requested `X.Y.Z` milestones (`.github/workflows/milestone-management.yml:663-850`).

**Covers:** `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/config.yml`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/dependabot.yml`, `.github/labeler.yml`, `.github/workflows/auto-label.yml`, `.github/workflows/build-site.yml`, `.github/workflows/docs.yml`, `.github/workflows/milestone-management.yml`, `.github/workflows/python-package.yml`, `.github/workflows/release-validation.yml` (tail truncated in chunk), `.github/workflows/sphinx-docs.yml`, `.github/workflows/stale-assignments.yml`, `.github/workflows/stale-prs.yml`, `.github/workflows/ui.yml`
