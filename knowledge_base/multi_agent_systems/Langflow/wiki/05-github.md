[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** `.github` holds all repo automation — issue forms, path filters, reusable CI/test workflows, release/nightly/docker pipelines, and docs/i18n/security bots.
## Key points
- Issue intake is three YAML forms: `bug-report.yaml` requires Bug Description, Reproduction, Expected behavior, OS and Langflow Version (`3.10`–`3.12` dropdown) (`.github/ISSUE_TEMPLATE/bug-report.yaml:9-116`); `feature-request.yaml` requires Feature Request plus Motivation (`.github/ISSUE_TEMPLATE/feature-request.yaml:136-155`); `work-in-progress.yaml` requires Title, Type (`New Feature`/`Improvement`) and Description (`.github/ISSUE_TEMPLATE/work-in-progress.yaml:168-207`).
- CI path filtering in `changes-filter.yaml` maps repo paths to named gates (`python`, `frontend`, `docs`, `docker`, `components`, `api`, `database`, `design-md`, …) (`.github/changes-filter.yaml:321-439`), and `ci.yml` consumes them via `dorny/paths-filter@v4` with `filters: ./.github/changes-filter.yaml` (`.github/workflows/ci.yml:1885-1889`) plus a `docs-only` short-circuit output (`.github/workflows/ci.yml:1865-1878`).
- The backend suite is sharded and timed: `python_test.yml` delegates to `backend-unit-tests.yml` (`.github/workflows/backend-tests.md:1292-1295`), whose `plan`/`baseline`/`test`/`report` jobs split work with `inputs.shards` (default `10`), `inputs.workers` (default `2`), `distribution` (`load`|`worksteal`) (`.github/workflows/backend-unit-tests.yml:1405-1413`), coverage only on Python `3.10` (`.github/workflows/backend-unit-tests.yml:1527-1530`), and no whole-shard retry / zero retries for ordinary tests (`.github/workflows/backend-tests.md:1343-1346`).
- Release automation is manual-dispatch driven: `release.yml` takes `release_tag`, `release_package_base/main`, `release_lfx/sdk/bundles` flags (`.github/workflows/release.yml:7309-7340`); `release_bundles.yml` publishes stable `lfx-<name>` wheels from `src/bundles/*` (`.github/workflows/release_bundles.yml:7624-7640`); `release-lfx.yml` takes `version`, `publish_pypi`, `build_docker`, `pre_release`, `create_github_release` (`.github/workflows/release-lfx.yml:6925-6945`).
- Docker builds are split by contract: `workflows/README.md` says `docker-build.yml` was removed and callers must use `docker-build-v2.yml` for `release`, `base`, `main`, `main-all`, `ep`, `nightly-bundle` and `docker-nightly-build.yml` for nightly base/main images (`.github/workflows/README.md:814-823`); `docker-build-v2.yml` validates `release_type` against `main | main-backend | main-frontend | main-ep | base | main-all` (`.github/workflows/docker-build-v2.yml:3706-3712`).
- Database safety has two layers: `migration-validation.yml` runs Model/Migration Consistency against a `postgres:16` service on alembic/model PR paths (`.github/workflows/migration-validation.yml:5526-5558`), and `db-migration-validation.yml` boots stable → nightly and checks a witness flow plus a witness `Credential` variable survive migration (`.github/workflows/db-migration-validation.yml:2969-3098`).
- Docs, i18n, a11y, and security each have dedicated automation: docs drafts deploy per-branch to S3/CloudFront (`deploy-docs-draft.yml:3238-3299,3438-3491`), GP upload/download sync `locales/en.json` (`gp-upload.yml:4948-4970`, `gp-download.yml:4703-4713`), `a11y-scan.yml` shards IBM Equal Access Playwright scans 8 ways (`.github/workflows/a11y-scan.yml:917-921`), and `mend.yml` scans pushes/PRs to `release-*` and `main` (`.github/workflows/mend.yml:5545-5561`).
- Repo hygiene is enforced by small bots: `semantic.yml` sets `titleOnly: true` with a conventional-commits `targetUrl` (`.github/semantic.yml:806-808`), `conventional-labels.yml` maps `feat→enhancement, fix→bug, docs→documentation, …` via regex `/^([a-zA-Z]+)(?:\([^)]+\))?(!)?:\s*/` (`.github/workflows/conventional-labels.yml:2128-2170`), `add-labels.yml` adds/removes `lgtm` on approval/changes-requested (`.github/workflows/add-labels.yml:1258-1284`), and `community-label.yml` tags non-member PRs `community` (`.github/workflows/community-label.yml:2073-2087`).
---
## Issue templates and repo configuration
Three issue forms plus release/changelog, lint, and dependency config.

| File | Purpose / key fields |
|---|---|
| `.github/ISSUE_TEMPLATE/bug-report.yaml` | `name: "🐛 Bug Report"`, `labels: [ "bug" ]`; required `description`, `reproduction`, `expected-behavior`, `os`, `langflow-version`; `python-version` dropdown `3.12/3.11/3.10`; code-owner hints (`Frontend: @Cristhianzl…`, `Backend: @italojohnny`, …) (`.github/ISSUE_TEMPLATE/bug-report.yaml:9-116`) |
| `.github/ISSUE_TEMPLATE/feature-request.yaml` | `name: "🚀 Feature Request"`, `labels: [ "enhancement" ]`; required `feature-request`, `motivation`; optional `contribution` (`.github/ISSUE_TEMPLATE/feature-request.yaml:136-162`) |
| `.github/ISSUE_TEMPLATE/work-in-progress.yaml` | `labels: [enhancement]`; required `title`, `type` dropdown (`New Feature`, `Improvement`), `description`; optional `use-case`, `implementation` (`.github/ISSUE_TEMPLATE/work-in-progress.yaml:168-226`) |
| `.github/release.yml` | Changelog categories mapping labels → titles: `breaking→🚨 Breaking Changes`, `enhancement→✨ New Features`, `fix/bug→🐛 Bug Fixes`, `documentation→📝 Documentation Updates`, `chore/refactor/style/performance/build→🛠 Maintenance Tasks`, `test→✅ Tests`, `*→Others` (`.github/release.yml:767-802`) |
| `.github/semantic.yml` | `titleOnly: true`, `targetUrl: https://www.conventionalcommits.org/en/v1.0.0/#summary` (`.github/semantic.yml:806-808`) |
| `.github/dependabot.yml` | `package-ecosystem: "github-actions"`, `directory: "/"`, monthly, `commit-message: prefix: "build(deps):", include: scope` (`.github/dependabot.yml:446-455`) |
| `.github/actionlint.yaml` | Self-hosted runner labels `langflow-ai-arm64-40gb-ephemeral`, `Langflow-runner` (`.github/actionlint.yaml:230-235`) |
| `.github/actions/install-playwright/action.yml` | Composite action, inputs `working-directory` (default `./`), `browsers` (default `chromium webkit firefox`), outputs `version`, `cache-hit`; caches `~/.cache/ms-playwright` keyed `playwright-${{ env.PLAYWRIGHT_VERSION }}` (`.github/actions/install-playwright/action.yml:240-309`) |

Verbatim (bug-report code-owner block):
```
          Frontend:
            - @Cristhianzl
            - @lucaseduoli
            - @igorrCarvalho
          Backend:
            - @italojohnny
```
(`.github/ISSUE_TEMPLATE/bug-report.yaml:67-73`)

## Path filtering and the CI orchestrator
`changes-filter.yaml` defines the named change classes; `ci.yml` fans out to reusable workflows.

Excerpt — Python filter (note the bundle comment):
```yaml
python:
  - "src/backend/**"
  - "src/backend/**.py"
  - "src/lfx/**"
  # Provider bundles are first-class Python sources since the metapackage
  # split; without this a bundle-only PR reports python=false and skips the
  # backend suite entirely, including the bundle's own tests.
  - "src/bundles/**"
```
(`.github/changes-filter.yaml:322-329`)

Other filter groups (verbatim keys): `components-changes`, `starter-projects-changes`, `frontend-tests`, `frontend`, `docs`, `docker`, `starter-projects`, `components`, `workspace`, `api`, `database`, `design-md` (`.github/changes-filter.yaml:337-439`).

`ci.yml` (`name: CI`, 581 lines) triggers on `workflow_call`, `workflow_dispatch`, `pull_request: [opened, synchronize, labeled, ready_for_review]`, and `merge_group` (`.github/workflows/ci.yml:1668-1724`). Key jobs and their gates:

| Job | Gate / call |
|---|---|
| `validate-pr-title` | Rejects titles ending in `...` or `…` (`.github/workflows/ci.yml:1747-1761`) |
| `check-nightly-status` | Queries `https://pypi.org/pypi/langflow/json` for the latest `.devN` release dated today (`.github/workflows/ci.yml:1763-1829`) |
| `set-ci-condition` | Skips CI on drafts; `fast-track` label skips tests (`.github/workflows/ci.yml:1831-1844`) |
| `path-filter` | `dorny/paths-filter@v4` with `filters: ./.github/changes-filter.yaml`, plus a `check_changes_filter.py` coverage check (`.github/workflows/ci.yml:1880-1907`) |
| `test-backend` | `uses: ./.github/workflows/python_test.yml` when `python == 'true'` (`.github/workflows/ci.yml:1909-1930`) |
| `lint-frontend` | `uses: ./.github/workflows/lint-js.yml` when `frontend == 'true'` (`.github/workflows/ci.yml:1932-1946`) |
| `test-frontend-unit` | `uses: ./.github/workflows/jest_test.yml` (`.github/workflows/ci.yml:1948-1971`) |

## Backend test workflows
`backend-tests.md` documents the policy; `backend-unit-tests.yml` and `python_test.yml` implement it.

- `python_test.yml` (`name: Python tests`) accepts `python-versions` (default `"['3.10', '3.11', '3.12', '3.13', '3.14']"`), `ref`, `nightly`, `runs-on` (`.github/workflows/python_test.yml:6232-6255`) and delegates the unit suite to `backend-unit-tests.yml` (`.github/workflows/backend-tests.md:1292-1295`).
- `backend-unit-tests.yml` inputs: `python-versions` default `'["3.10", "3.14"]'`, `ref`, `runs-on`, `shards` default `10`, `workers` default `2`, `distribution` default `load`, `publish-coverage` default `true` (`.github/workflows/backend-unit-tests.yml:1393-1416`).
- Timing baseline: one `durations.json` restored per branch/runner/Python/coverage/worker/distribution key, frozen and distributed to every shard; cold cache falls back to `src/backend/tests/.test_durations` (`.github/workflows/backend-tests.md:1308-1311`, `.github/workflows/backend-unit-tests.yml:1471-1482`).
- Pytest invocation (verbatim flags):
```
uv run --no-sync python -m pytest src/backend/tests/unit \
  --ignore=src/backend/tests/unit/template -m 'not api_key_required' \
  -n "$WORKERS" --dist "$DISTRIBUTION" --max-worker-restart=1 \
  --splits "$SHARDS" --group "$GROUP" --splitting-algorithm least_duration \
```
(`.github/workflows/backend-unit-tests.yml:1534-1539`)
- Retry policy: no whole-shard retry; ordinary tests zero retries; a known flake gets one retry with a tracked issue, e.g. `@pytest.mark.flaky(reruns=1, reason="https://github.com/langflow-ai/langflow/issues/12345")`; CI rejects flaky markers without that limit and issue reference (`.github/workflows/backend-tests.md:1343-1358`).
- Related: `store_pytest_durations.yml` refreshes default/newest-release-branch timings weekly with `target-ref`, `python-versions`, `shards`, `workers` inputs (`.github/workflows/store_pytest_durations.yml:8460-8480`); `ci-scripts-test.yml` runs `python -m pytest scripts/ci/ -v` on CI-script PRs (`.github/workflows/ci-scripts-test.yml:1605-1661`); `integration_tests.yml` takes `python-versions` default `"['3.10', '3.11', '3.12', '3.13', '3.14']"` (`.github/workflows/integration_tests.yml:5064-5085`); `stress-tests.yml` runs a Telemetry Writes (Postgres) job (`.github/workflows/stress-tests.yml:8572-8590`).

## Frontend, lint, and autofix workflows
- `typescript_test.yml` (`name: Run Frontend Tests`) is a 679-line `workflow_call` with `suites`, `release`, `tests_folder` inputs and a `test_status` output (`clean`/`failed`/`skipped`) (`.github/workflows/typescript_test.yml:8903-8930`); its tail was truncated in the chunk (truncated, 14500 chars).
- `jest_test.yml` (`name: Run Frontend Jest Unit Tests`) accepts optional `CODECOV_TOKEN` secret and `ref` input (`.github/workflows/jest_test.yml:5126-5145`).
- `lint-js.yml` (`name: Lint Frontend`) accepts `allow-failure` (Biome errors reported but exit 0) (`.github/workflows/lint-js.yml:5260-5280`); `lint-py.yml` (`name: Lint Python`) runs Mypy with `POETRY_VERSION: "1.8.2"` (`.github/workflows/lint-py.yml:5371-5390`); `style-check-py.yml` (`name: Ruff Style Check`) runs on `**/*.py` PRs with matrix Python `3.13` (`.github/workflows/style-check-py.yml:8634-8650`); `matchers/ruff.json` defines a `ruff` problemMatcher on `^(Would reformat): (.+)$` (`.github/workflows/matchers/ruff.json:5423-5439`).
- `js_autofix.yml` (`name: autofix.ci`) runs on `src/frontend/**` PRs unless actor is `github-actions[bot]` (`.github/workflows/js_autofix.yml:5209-5230`); `py_autofix.yml` (`name: autofix.ci`) runs on `**/*.py` PRs with `contents: read`-only permissions (`.github/workflows/py_autofix.yml:6111-6130`).
- `a11y-unit-tests.yml` (`name: A11y / Component Unit Tests`) runs `make test_frontend_a11y_unit_ci` (jest-axe) on frontend PRs (`.github/workflows/a11y-unit-tests.yml:1167-1215`).
- `template-tests.yml` (`name: Template Tests`) triggers on `starter_projects/**`, `test_starter_projects.py`, `template_validation.py` paths (`.github/workflows/template-tests.yml:8670-8690`).

## Cross-platform, cross-bundle, and smoke tests
- `cross-platform-test.md` documents manual (PyPI vs source via `gh workflow run cross-platform-test.yml -f test-from-pypi=true`) and programmatic (`workflow_call` with `base-artifact-name`/`main-artifact-name`) usage; tested platforms are Linux AMD64, macOS Intel/ARM64, Windows AMD64, Python 3.10/3.12/3.13 blocking plus 3.14 preview; health check endpoint is `/health_check` (`.github/workflows/cross-platform-test.md:2405-2477`).
- `cross-platform-test.yml` (`name: Cross-Platform Installation Test`, 1132 lines) builds base/LFX/SDK/main/bundle wheels (`build-if-needed`) then runs a stable matrix (Linux/Windows/macOS × Python 3.10/3.12/3.13, macOS Intel 3.12 only) with `uv venv test-env --seed` and `if-necessary-or-explicit` pre-release policy for nightly `.dev` wheels (`.github/workflows/cross-platform-test.yml:2618-2938`); remainder truncated in chunk (33905 chars).
- `cross-bundle-test.yml` (`name: Cross-Bundle Test`) discovers `src/bundles/*/pyproject.toml`, installs in-repo `lfx` + bundle into a clean venv, runs contract smoke (import + `load_lfx_bundles_extensions` discovery, `module-import-failed` tolerated) plus each bundle's own `pytest -m "not api_key_required"`; PRs test Python `3.10`+`3.13`, weekly schedule tests `3.10`–`3.14` (`.github/workflows/cross-bundle-test.yml:2217-2396`).
- `smoke-tests.yml` (`name: Smoke Tests`) runs backend smoke tests when the `smoke-test` label is present, on release publish, or on dispatch with a `ref` input (`.github/workflows/smoke-tests.yml:8269-8300`).
- `test-coverage-advisor.yml` is advisory-only: flags source (`.py`/`.ts`/`.tsx`) changes without test files via a sticky PR comment, never fails, skips drafts (`.github/workflows/test-coverage-advisor.yml:8715-8740`).

## Accessibility scans
`a11y-scan.yml` (`name: A11y / IBM Equal Access Scans`, 357 lines) triggers on frontend PR paths, nightly at `0 2 * * *`, and dispatch with `ref`/`assert` inputs (`.github/workflows/a11y-scan.yml:834-852`). It resolves the scan ref (nightly scans the latest `release-*` branch), then runs 8 Playwright shards (`shardIndex: [1, 2, 3, 4, 5, 6, 7, 8]`) with `RUN_A11Y=true`, one retry, shard artifacts `ibm-a11y-reports-shard-<i>-attempt-<n>` merged into `ibm-a11y-reports-<n>` (retention 30 days) (`.github/workflows/a11y-scan.yml:869-1066`); a `python-route-scan` job renders static routes against a real backend via `scripts/a11y/a11y_scan.py --route-group static` for non-PR events (`.github/workflows/a11y-scan.yml:1073-1156`).

## Release, nightly, and Docker pipelines
| Workflow | Trigger / inputs | Job shape |
|---|---|---|
| `release.yml` (1746 lines) | Dispatch: `release_tag`, `release_package_base/main`, `release_lfx/sdk/bundles`, `dry_run` etc. (`.github/workflows/release.yml:7309-7340`); body largely truncated (59773 chars) | Full Langflow release incl. `release-inventory-gate`, Docker, PyPI |
| `release-lfx.yml` (410 lines) | Dispatch: `version`, `publish_pypi`, `build_docker`, `pre_release`, `create_github_release` (`.github/workflows/release-lfx.yml:6925-6945`); tail truncated (1193 chars) | LFX package release |
| `release_bundles.yml` (269 lines) | Dispatch: `release_tag`, `dry_run` (`.github/workflows/release_bundles.yml:7626-7640`) | Builds/tests/publishes stable `lfx-<name>` wheels; rerun w/o bump is no-op only on content match |
| `release_nightly.yml` (828 lines) | `workflow_call`: `build_docker_base/main/ep`, `build_lfx`, `nightly_tag_release/base/lfx` (`.github/workflows/release_nightly.yml:7899-7930`); body truncated (19844 chars) | Nightly package build |
| `nightly_build.yml` (478 lines) | Dispatch: `runs_on`, `skip_frontend/backend_tests`, `skip_slack`, `push_to_registry`; `schedule: 00:00 UTC` (`.github/workflows/nightly_build.yml:5805-5840`); calls `typescript_test`, `python_test`, `stress-tests` (`.github/workflows/nightly_build.yml:6032-6086`); tail truncated (8307 chars) | Nightly orchestration |
| `docker-build-v2.yml` (878 lines) | `workflow_call` + dispatch: `release_type`, `pre_release`, `ref`, `version_override`, `release_artifacts`, `push_to_registry` (`.github/workflows/docker-build-v2.yml:3623-3690`); version from `uv tree` + Docker Hub tag history, skips when already released (`.github/workflows/docker-build-v2.yml:3744-3781`); tail truncated (23391 chars) | Multi-arch image build/push |
| `docker-nightly-build.yml` / `-arch.yml` | `workflow_call`: `release_type` (`nightly-main/base/main-all`), `ref`, `version`, `push_to_registry` (`.github/workflows/docker-nightly-build.yml:4146-4160`, `.github/workflows/docker-nightly-build-arch.yml:3932-3945`) | Nightly image fan-out per arch |
| `docker_test.yml` (42 lines) | `workflow_call` + dispatch; first-attempt job on self-hosted ARM64 runner with `continue-on-error: true`, then retry gate (`.github/workflows/docker_test.yml:4342-4360`) | Docker image test |
| `release-inventory-gate.yml` (422 lines) | `workflow_call`: `ref`, `main-version`, `base-version`, `sdk/lfx/base-artifact-name` (`.github/workflows/release-inventory-gate.yml:6552-6580`); tail truncated (2402 chars) | Release contract/inventory check |
| `create-release.yml` (37 lines) | Dispatch: `version`, `ref`, `pre_release`; uses `ncipollo/release-action@v1` with `artifacts: "dist/*"`, `tag: v${{ inputs.version }}` (`.github/workflows/create-release.yml:2176-2212`) | GitHub release creation |

## Database migration validation
- `migration-validation.yml` (`name: Database Migration Validation`, 275 lines) triggers on alembic paths, DB models, `service.py`, job-queue/background-execution services and their tests; the consistency job runs on `postgres:16` with `pg_isready` health checks (`.github/workflows/migration-validation.yml:5526-5558`).
- `db-migration-validation.yml` (`name: DB Migration Validation`, 515 lines) takes `nightly_tag` (call required; dispatch default `langflowai/langflow:latest`); the `migration-pip-venv` job installs stable `langflow[postgresql]`, boots to init the DB, creates a witness flow (`POST /api/v1/flows/`, `"name": "Migration Witness Flow"`) plus a witness credential (`POST /api/v1/variables/`, `"name": "migration_witness_secret"`, `"type": "Credential"`), uninstalls stable, installs the nightly `.devN` pre-release with per-package pins (global `--prerelease=allow` explicitly avoided because `pydantic 2.14.0a1` broke `langchain-core`), reboots, and asserts both witnesses persist (`.github/workflows/db-migration-validation.yml:2944-3232`); tail truncated (9345 chars).

## Docs, Globalization Pipeline, and security/migration notes
- `deploy-docs-draft.yml` (`name: Pull Request Docs Draft`, 271 lines) triggers on `docs/**` PRs (non-forks), validates branch names (`^[a-zA-Z0-9/_\.-]+$`), builds with `BASE_URL: /langflow-drafts/<branch>`, syncs to S3 `langflow-drafts/<branch>/`, invalidates CloudFront, and posts/updates the draft-URL comment (`.github/workflows/deploy-docs-draft.yml:3238-3508`).
- `deploy_gh-pages.yml` (46 lines) dispatches on `branch` (default `main`), builds `docs`, deploys `./docs/build` via `peaceiris/actions-gh-pages@v4` (`.github/workflows/deploy_gh-pages.yml:3569-3614`); `deploy-storybook.yml` (52 lines) deploys `src/frontend/storybook-static` to GitHub Pages on `main` pushes touching stories/config (`.github/workflows/deploy-storybook.yml:3513-3564`); `docs_test.yml` (`name: Test Docs Build`) tests the docs build on call/dispatch with optional `branch` (`.github/workflows/docs_test.yml:4388-4410`); `request-docs-review.yml` requests `vars.DOCS_TEAM_MEMBERS` review when the `needs-docs` label is applied (`.github/workflows/request-docs-review.yml:8227-8245`).
- GP i18n: `gp-upload.yml` (`name: GP Upload Strings`) uploads `src/frontend/src/locales/en.json` and `src/backend/base/langflow/locales/en.json` on `release-*` pushes (`.github/workflows/gp-upload.yml:4948-4970`); `gp-download.yml` (`name: GP Download Translations`) runs nightly `0 23 * * *` and opens a PR from the latest release branch (`.github/workflows/gp-download.yml:4703-4713`); `gp-backend-check.yml` auto-updates strings when component/starter-project paths change (`.github/workflows/gp-backend-check.yml:4643-4660`); `gp-test.yml` (`name: GP Scripts Tests`) tests `scripts/gp/**` (`.github/workflows/gp-test.yml:4916-4930`).
- `codeql.yml` (`name: CodeQL`) scans `python` + `javascript` on `dev`/`main` pushes, `dev` PRs, and Mondays `17 2 * * 1` via `github/codeql-action` init/autobuild/analyze (`.github/workflows/codeql.yml:1990-2056`).
- `mend.yml` (`name: Mend`) scans `release-*`/`main` pushes and PRs: exports the full workspace (`uv export … --all-packages --all-extras --all-groups`) compiled for Python 3.12/Linux x86_64 + PyTorch CPU index, then scans it plus GP requirements and frontend deps (`.github/workflows/mend.yml:5545-5625` per chunk excerpt; see also `mend-scan-notes.md`).
- `extension-migration-checks.yml` (`name: Extension Migration Checks`, 163 lines) runs on PRs touching `BUNDLE_API.md`, `scripts/migrate/**`, `src/lfx/src/lfx/extension/**`, bundle/component/API paths, starting with a bundle-release-plan version/metadata consistency job (`.github/workflows/extension-migration-checks.yml:4476-4500`).
- `mend-scan-notes.md` (219 lines, tail truncated 1459 chars) triages PR #15019: Transformers/PyTorch addressed with floors (`transformers==5.17.0`, `torch==2.14.0`), DiskCache removed from the managed graph, while Accelerate, LangChain Community, and Chroma remain open for 1.12.3/1.13.0 (`.github/mend-scan-notes.md:564-586`).
- `langchain-community-migration.md` (168 lines in repo listing; chunk body truncated after ~28k chars) inventories 50 direct-import files (46 active + 4 deactivated) with per-file replacement batches and records that the first batch ships 8 of 9 candidates with Couchbase deferred (`.github/langchain-community-migration.md:460-520`).

**Covers:** `.github/ISSUE_TEMPLATE/bug-report.yaml`, `.github/ISSUE_TEMPLATE/feature-request.yaml`, `.github/ISSUE_TEMPLATE/work-in-progress.yaml`, `.github/actionlint.yaml`, `.github/actions/install-playwright/action.yml`, `.github/changes-filter.yaml`, `.github/dependabot.yml`, `.github/langchain-community-migration.md` (truncated in chunk), `.github/mend-scan-notes.md` (truncated in chunk), `.github/release.yml`, `.github/semantic.yml`, `.github/workflows/README.md`, `.github/workflows/a11y-scan.yml` (partly truncated), `.github/workflows/a11y-unit-tests.yml`, `.github/workflows/add-labels.yml`, `.github/workflows/backend-tests.md`, `.github/workflows/backend-unit-tests.yml`, `.github/workflows/ci-scripts-test.yml`, `.github/workflows/ci.yml` (truncated), `.github/workflows/codeql.yml`, `.github/workflows/community-label.yml`, `.github/workflows/conventional-labels.yml`, `.github/workflows/create-release.yml`, `.github/workflows/cross-bundle-test.yml`, `.github/workflows/cross-platform-test.md`, `.github/workflows/cross-platform-test.yml` (truncated), `.github/workflows/db-migration-validation.yml` (truncated), `.github/workflows/deploy-docs-draft.yml`, `.github/workflows/deploy-storybook.yml`, `.github/workflows/deploy_gh-pages.yml`, `.github/workflows/docker-build-v2.yml` (truncated), `.github/workflows/docker-nightly-build-arch.yml`, `.github/workflows/docker-nightly-build.yml`, `.github/workflows/docker_test.yml`, `.github/workflows/docs_test.yml`, `.github/workflows/extension-migration-checks.yml`, `.github/workflows/gp-backend-check.yml`, `.github/workflows/gp-download.yml`, `.github/workflows/gp-test.yml`, `.github/workflows/gp-upload.yml`, `.github/workflows/integration_tests.yml`, `.github/workflows/jest_test.yml`, `.github/workflows/js_autofix.yml`, `.github/workflows/lint-js.yml`, `.github/workflows/lint-py.yml`, `.github/workflows/matchers/ruff.json`, `.github/workflows/mend.yml`, `.github/workflows/migration-validation.yml`, `.github/workflows/nightly_build.yml` (truncated), `.github/workflows/py_autofix.yml`, `.github/workflows/python_test.yml`, `.github/workflows/regression-stub.yml`, `.github/workflows/release-inventory-gate.yml` (truncated), `.github/workflows/release-lfx.yml` (truncated), `.github/workflows/release.yml` (truncated), `.github/workflows/release_bundles.yml`, `.github/workflows/release_nightly.yml` (truncated), `.github/workflows/request-docs-review.yml`, `.github/workflows/smoke-tests.yml`, `.github/workflows/store_pytest_durations.yml`, `.github/workflows/stress-tests.yml`, `.github/workflows/style-check-py.yml`, `.github/workflows/template-tests.yml`, `.github/workflows/test-coverage-advisor.yml`, `.github/workflows/typescript_test.yml` (truncated). Truncated chunk files were summarized only from their visible portion, not reconstructed.
