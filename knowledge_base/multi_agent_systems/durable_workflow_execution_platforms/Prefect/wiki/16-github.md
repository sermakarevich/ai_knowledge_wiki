[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` directory defines Prefect's contribution governance, issue/PR automation, and CI/CD workflows for testing, benchmarking, releasing, and publishing.
## Key points
- Global code ownership defaults to `@desertaxle @zzstoatzz @chrisguidry`, with `/ui` additionally owned by `@znicholasbrown` (`.github/CODEOWNERS:9-13`).
- New issues must use structured templates: the bug report requires `Bug summary` plus `prefect version` output and defaults to the `bug` label, while the enhancement requires current/proposed behavior and defaults to `needs:triage, enhancement` (`.github/ISSUE_TEMPLATE/1_bug_report.yaml:29-31`, `.github/ISSUE_TEMPLATE/1_bug_report.yaml:55-57`, `.github/ISSUE_TEMPLATE/2_feature_enhancement.yaml:119-121`).
- Blank issues are disabled (`blank_issues_enabled: false`) and reporters are redirected to docs and Slack before filing (`.github/ISSUE_TEMPLATE/config.yml:178-186`).
- Pull requests use a checklist template requiring a linked issue, maintainer-confirmed approach for complex changes, tests, docs updates, `mint.json` redirects for removed docs, and docstrings (`.github/pull_request_template.md:368-377`).
- Auto-labeling derives `plan`, `docs`, `migration`, `upstream dependency`, `2.x`, and `ui` labels from changed paths/base branch, while a companion workflow copies labels from linked issues but explicitly excludes `migration`, `docs`, `plan`, `upstream dependency`, `ui`, and `2.x` (`.github/labeler.yml:322-353`, `.github/workflows/copy-linked-issue-labels.yml:1224-1244`).
- Release notes are generated from labeled PRs via `release.yml` categories (Breaking Changes, New Features, Enhancements, Bug Fixes, Experimental, Integrations & Dependencies, Development & Tidiness, Documentation, Uncategorized), excluding `plan`, `ui-dependency`, and `agents-md` labels (`.github/release.yml:385-421`).
- The largest workflow, `python-tests.yaml` (817 lines), shards unit tests into 8 `test-type` groups across Python 3.11–3.14 and `postgres:14`/`sqlite`, plus an 18-group duration-balanced canonical lane; its tail is truncated in this source (`.github/workflows/python-tests.yaml:3942-3944`, `.github/workflows/python-tests.yaml:4036-4115`, `.github/workflows/python-tests.yaml:4294-4295`).
- Publishing is release-driven: `docker-images.yaml` builds `prefecthq/prefect` and `prefecthq/prefect-client` across Python 3.11–3.14 and `""`/`-conda`/`-kubernetes` flavors on `release: [published]`, while `python-package.yaml`, `prefect-client-publish.yaml`, and `integration-package-release.yaml` build and push PyPI distributions (`.github/workflows/docker-images.yaml:1440-1483`, `.github/workflows/python-package.yaml:3843-3847`, `.github/workflows/prefect-client-publish.yaml:3399-3403`, `.github/workflows/integration-package-release.yaml:1941-1944`).
---
## Ownership and contribution entry points
Contribution governance is three small files:

```text
# global
*                                    @desertaxle @zzstoatzz @chrisguidry

# ui
/ui                                  @znicholasbrown @desertaxle @zzstoatzz
```
`.github/CODEOWNERS:9-13`

```text
# Contributing

Thanks for considering contributing to Prefect!

To navigate our codebase with confidence, see our [contribution guidelines](https://docs.prefect.io/contribute/).
```
`.github/CONTRIBUTING.md:18-23`

The PR template (`pull_request_template.md:359-377`) contains HTML comments plus this checklist:

- [ ] `This pull request references any related issue by including "closes <link to issue>"` — create an issue first for non-small fixes
- [ ] Complex change has maintainer-confirmed approach on the linked issue
- [ ] Adds/changes functionality → includes tests or explains why not
- [ ] Changes user-facing behavior → updates documentation or explains why not
- [ ] Removes docs files → includes redirect settings in `mint.json`
- [ ] Adds functions or classes → includes helpful docstrings

It also warns contributors are responsible for understanding, scoping, and locally validating AI-drafted PRs (`.github/pull_request_template.md:364-366`).

## Issue templates and repo automation
### Bug report (`1_bug_report.yaml:29-114`)
Front matter: `name: 🐛 Bug Report`, `description: Report a bug or unexpected behavior in Prefect`, `labels: ["bug"]`. Body fields:

| Field | Type | Required | Content |
|---|---|---|---|
| intro markdown | `markdown` | — | Demands succinct description, minimal reproducible example, full stack traces (no screenshots), self-verification; warns low-effort/unverified/AI-generated reports may be closed |
| Bug summary | `textarea` | true | Observed behavior + reproducer, e.g. `@flow def my_flow(): raise ValueError(...)` |
| Version info | `textarea` | true | Output of `prefect version` (Version, API version, Python version, Git commit, Built, OS/Arch, Profile, Server type, Pydantic version, Integrations) |
| Additional context | `textarea` | false | Extra context incl. UI screenshots |

### Enhancement (`2_feature_enhancement.yaml:119-173`)
Front matter: `name: 🚀 Enhancement`, `labels: ["needs:triage", "enhancement"]`, with the note `Enhancements are only considered for Prefect 3.x. Prefect 2.x only receives bug fixes`. Body fields:

| Field | Required |
|---|---|
| Describe the current behavior | true |
| Describe the proposed behavior | true |
| Example Use (concrete real-workflow example) | false |
| Additional context | false |

### Issue config (`config.yml:178-186`)
```yaml
blank_issues_enabled: false
contact_links:
  - name: 📖 Read the documentation
    url: https://docs.prefect.io/
    about: Please consult the documentation before opening any issues!
  - name: 🙋 Ask a question
    url: https://www.prefect.io/slack
    about: Join thousands of Prefect experts, engineers, and users in our Slack community
```

### Labeler (`labeler.yml:322-353`)
| Label | Rule |
|---|---|
| `plan` | `all-globs-to-all-files: plans/**` |
| `docs` | all of: `any-glob-to-any-file: docs/**`, `all-globs-to-all-files: '!docs/v3/api-ref/rest-api/server/schema.json'` |
| `migration` | `any-glob-to-any-file: src/**/_migrations/**/*.py` |
| `upstream dependency` | `any-glob-to-any-file: requirements.txt, requirements-client.txt, requirements-dev.txt` |
| `2.x` | `base-branch: '2.x'` |
| `ui` | all of: `any-glob-to-any-file: ui/**, ui-v2/**`, `all-globs-to-all-files: '!ui-v2/src/api/prefect.ts'` |

The `Labeler` workflow runs `actions/labeler@v7` on `pull_request_target` (`.github/workflows/labeler.yml:2664-2685`). The `Copy labels from linked issues` workflow (`copy-linked-issue-labels.yml:1211-1244`) uses `michalvankodev/copy-issue-labels@v2.0.0` on `pull_request_target` types `[opened, edited, reopened, ready_for_review, review_requested]` with `custom-keywords: in, references, reference, to` and excludes `great writeup, good first issue, migration, docs, plan, upstream dependency, ui, 2.x`.

### Release notes (`release.yml:385-421`)
```yaml
changelog:
  exclude:
    labels: [plan, ui-dependency, agents-md]
  categories:
    - { title: "Breaking Changes ⚠️", labels: [breaking, deprecation] }
    - { title: "New Features 🎉", labels: [feature] }
    - { title: "Enhancements ➕➕", labels: [enhancement] }
    - { title: "Bug Fixes 🐞", labels: [fix, bug] }
    - { title: "Experimental 🔬", labels: [experimental] }
    - { title: "Integrations & Dependencies 🤝", labels: [integrations, upstream dependency] }
    - { title: "Development & Tidiness 🧹", labels: [development] }
    - { title: "Documentation 📓", labels: [docs] }
    - { title: "Uncategorized", labels: ["*"] }
```

### Stale handling (`stale.yml:4413-4476`)
Runs hourly (`cron: "0 * * * *"`) plus on `issues: [labeled]`. Manually `status:stale`-labeled issues get a 7-day warning comment; `actions/stale@v11` uses `stale-pr-label: "status:stale"`, `days-before-pr-stale: 14`, `days-before-pr-close: 14`, `exempt-issue-labels: "status:exempt,needs:attention,needs:triage,blocked"`, `days-before-issue-close: 7`, `operations-per-run: 500`, with `days-before-stale: -1` and `days-before-close: -1` requiring overrides.

### Collection-view validation (`validate_worker_metadata.yaml:5247-5275`)
On PRs touching `src/prefect/server/api/collections_data/views/*.json`, installs `fastjsonschema==2.19.1` on Python 3.14 and runs `python scripts/validate_collection_view_content.py`.

## Static analysis, security, and docs checks
- `codeql-config.yml:191-198` excludes query `py/catch-base-exception` and ignores `tests/**/test_*.py`. `codeql-analysis.yml:1026-1102` runs on `main` push, PRs touching `**/*.py|js|ts`, and weekly Sundays (`30 20 * * 0`), matrixing `language: [javascript, python]` with `queries: security-extended` and `config-file: ./.github/codeql-config.yml`.
- `static-analysis.yaml:4482-4576` has two jobs: `pre-commit-checks` (`uv sync --compile-bytecode --no-editable --locked`, then `uv run pre-commit run --show-diff-on-failure --color=always --all-files`) and `Type Checks` (`uv run pyright --ignoreexternal --verifytypes prefect`, plus `pyright -p pyrightconfig-ci.json` piped through `scripts/check_pyright_report.py`).
- `tla-plus.yaml:4715-4839` model-checks `formal/tla/deployment-concurrency` with `TLA_TOOLS_VERSION: "1.7.4"`, Temurin Java 21, and `tla2tools.jar` SHA-pinned download; it checks the target protocol config plus seven expected-counterexample configs (`CounterexampleStaleReap`, `CounterexampleFallbackRelease`, `CounterexampleReadPresentRelease`, `CounterexampleFlowRunDeletion`, `CounterexampleDuplicateReap`, `CounterexampleAcquireAbort`, `CounterexampleReacquireNullification`), each required to exit 12 with a named invariant violation.
- `markdown-tests.yaml:2690-2781` runs `uv run pytest docs/ --markdown-docs -m markdown-docs` on Python 3.11/sqlite after starting a local server. `docs-broken-links.yaml:1702-1757` runs `just links` in `docs/` via `extractions/setup-just@v4`.
- `proxy-test.yaml:3762-3838` verifies websocket-through-proxy behavior by building `scripts/proxy-test` into an `api-server` image, running `ubuntu/squid` with `scripts/proxy-test/squid.conf` across `internal_net`/`external_net` Docker networks, and running `uv run python scripts/proxy-test/client.py` with `HTTP_PROXY/HTTPS_PROXY=http://localhost:3128`.
- `windows-tests.yaml:5280-5413` runs on `windows-latest` for a fixed path list (`futures.py`, `filesystems.py`, locking, runner, workers, CLI prompts/work-pool, UNC script): `uv run pytest tests -vv -m windows`, filter-files/filesystem contract tests, full `tests/test_futures.py`, plus a manual-only (`workflow_dispatch`) UNC share job using `New-SmbShare -Name "PrefectTest"`.

## Test and benchmark workflows
- `python-tests.yaml:3945-3994` (`name: Unit tests`, 817 lines): triggers on PR/push paths for `src/prefect/**/*.py`, `tests/**/*.py`, `pyproject.toml`, `uv.lock`, `Dockerfile`. Matrix (`.github/workflows/python-tests.yaml:4036-4115`): 8 `test-type` ids (`server`, `database`, `orchestration-core`, `orchestration-api`, `client-modules`, `client-top-level`, `client-execution`, `runner-worker-settings-input-cli`) × `database: ["postgres:14", "sqlite"]` × Python `3.11–3.14`, with sqlite exclusions for the four client lanes and the `3.12/postgres` lane delegated to the canonical job. Test command: `uv run pytest <modules> -m "not windows" --numprocesses auto --maxprocesses 6 --dist worksteal --disable-docker-image-builds --exclude-service kubernetes --exclude-service docker --durations 26`. A canonical lane (`run-canonical-tests`) splits by cached durations into 18 groups on Python 3.12/postgres:14. **Truncated in source:** the chunk notes `... (truncated, 15463 more characters)` at lines 4294-4295, so the remainder of the canonical-job definition and any later jobs are not covered here.
- `integration-tests.yaml:2276-2507`: three jobs — server-versioned `integration-tests/` runs with postgres:16, a `prefect-client` compatibility lane that stages `client/build_client.sh` into `$TMPDIR`, asserts `prefect --help` fails (CLI absent), and skips `test_task_worker.py`/`test_concurrency_leases.py`/`test_deploy.py`, plus SQLite 3.25.0 (`SQLITE_VERSION=3250000`) and 3.31.1 (`SQLITE_VERSION=3310100`) downgrade/upgrade checks built from `.github/docker/old-sqlite.Dockerfile`.
- `integration-package-tests.yaml:2087-2268`: `prepare-matrix` generates per-package matrix via `scripts/generate_integration_package_tests_matrix.py` (with a `test-all-integrations` label override); pytest runs `-m "not integration"` with `PREFECT_API_DATABASE_CONNECTION_URL: "sqlite+aiosqlite:///./orion-tests.db"`, special-casing `prefect-docker` image builds, `prefect-redis` service, and sequential `prefect-ray` reruns; a separate postgres:16 job runs `prefect-dbt` `-m integration` on Python 3.11–3.13.
- `k8s-integration-tests.yaml:2513-2595`: on changes to the kubernetes `worker.py`/`observer.py`, provisions Kind (`helm/kind-action@v1.14.0`), kubectl, and krew `evict-pod`, starts a server, and runs pytest in `src/integrations/prefect-kubernetes/integration_tests`.
- UI: `ui-tests.yml:4844-4892` builds `ui/` (`npm ci install`, `npm run build`); `ui-v2-checks.yml:4897-5056` runs cached setup + `npx biome ci`, `npm run lint`, `npm run build` with generated-file freshness check, and 4-shard `npm run test`; `ui-v2-e2e-tests.yml:5061-5242` runs 3-shard Playwright (`npx playwright test --shard=N/3`) against postgres-backed server plus an auth-enabled lane (`PREFECT_SERVER_API_AUTH_STRING: admin:secret`, `npx playwright test e2e/auth/`).
- Benchmarks: `benchmarks.yaml:669-957` runs `uv run python -m benches --benchmark-save=<branch>` with cache-restored comparison plus 4-shard hyperfine CLI startup benchmarks (`cli-bench ... --threshold 15 --fail-on-regression`); `codspeed-benchmarks.yaml:1107-1206` runs import/task/flow benches via `CodSpeedHQ/action@v5` in simulation mode; `dbt-benchmarks.yaml:1250-1361` benchmarks `src/integrations/prefect-dbt` against postgres:16 with baseline cache and main-push baseline promotion. `api-compatibility-tests.yaml:589-664` is currently disabled (`if: false`).

## Release, publishing, and image workflows
- `docker-images.yaml:1440-1697`: on `release: [published]` and `workflow_dispatch(publish_3_latest, tag)`; matrix `image: [prefecthq/prefect, prefecthq/prefect-client]` × Python `3.11–3.14` × flavor `["", "-conda", "-kubernetes"]` (client excludes conda/kubernetes); prerelease tags validated against `^[0-9]+\.[0-9]+\.[0-9]+([a-zA-Z0-9]+|\.dev[0-9]+)$`; pep440 `{{version}}`/`{{major}}.{{minor}}`/`{{major}}` and `3-latest` tags; `docker/build-push-action@v7` with `platforms: linux/amd64,linux/arm64`, `BASE_IMAGE=prefect-conda` / `PREFECT_EXTRAS=[redis,kubernetes]` flavor args; follow-on jobs dispatch `update-integration-test-image.yaml` to `PrefectHQ/cluster-deployment` and fan out to per-cloud image workflows.
- `python-package.yaml:3843-3940`: on `release: [published]`; builds UI bundles (`uv run prefect dev build-ui --include-v2`, `PREFECT_REQUIRE_PACKAGED_UI_BUNDLES=1`), `git diff --exit-code` cleanliness gate, `uv build --wheel` for `.devN` tags else `--sdist --wheel`, then trusted publishing (`id-token: write`, `pypa/gh-action-pypi-publish@release/v1`).
- `prefect-client.yaml:3445-3569` stages `sh client/build_client.sh` into `$TMPDIR`, builds/installs the client wheel, asserts the CLI is absent, runs `client/client_flow.py` and `client/client_deploy.py` smoke tests, and asserts source-built `prefect` and `prefect-client` versions match. `prefect-client-publish.yaml:3399-3440` reuses it (`upload-artifacts: true`) on `release: [released, prereleased]`.
- `integration-package-release.yaml:1939-2082`: on tags `prefect-\w+-[0-9]+.*`; parses `PACKAGE_NAME`/`PACKAGE_VERSION` from the tag with `sed`, builds with `python -m build --wheel/--sdist`, publishes to PyPI, and for `prefect-aws` also regenerates/verifies CloudFormation (`just generate-cfn`) and chains the AWS Docker build.
- Cloud images: `prefect-aws-docker-images.yaml:3023-3119`, `prefect-azure-docker-images.yaml:3211-3307`, `prefect-gcp-docker-images.yaml:3574-3670` each accept `prefect_version` + integration version via `workflow_dispatch`/`workflow_call`, matrix Python 3.11–3.14, tag `<integration>-python<py>[-prefect<prefect>]` with `latest` only on 3.12 stable. PR-gated `*-docker-test.yaml` companions (e.g. `prefect-aws-docker-test.yaml:3124-3206`) resolve latest versions from the releases API and `prefect-aws-*` tags, test-build `linux/amd64` without push, and fail on `__version__` mismatch.
- Scheduling: `nightly-release.yaml:2786-2885` runs daily (`0 8 * * *`), mints a `prefect-ci-bot-public` app token so downstream release workflows fire, and creates `X.Y.(Z+1).devN` prereleases only when `*.py`/packaging/UI paths changed. `kickoff-release.yaml:2600-2659` runs Thursdays (`0 19 * * 4`) triggering a Devin patch-release playbook (`snapshot-0542554d5aed43f8801e3464286c89cf`, `playbook-1ff3099b139a4a548aba2a104b18e22d`). `helm-chart-release.yaml:1903-1934` triggers `PrefectHQ/prefect-helm` `helm-release.yaml` for `refs/tags/3.*` releases.
- Cost/perf guards: `time-docker-build.yaml:4581-4710` compares base-vs-PR `docker buildx build --no-cache` times and fails on >5% regression; `sqlite-builder.yaml:4301-4408` builds `prefecthq/prefect-sqlite:<SQLITE_VERSION>` (skipping when the manifest exists) after asserting `SQLITE_VERSION` consistency across `Dockerfile`, `client/Dockerfile`, and `Dockerfile.sqlite-builder`; `notify-on-failure.yaml:2890-2936` posts Slack (`8398a7/action-slack@v3`) on Docker/nightly/helm failures; `npm_update_latest_prefect.yaml:2942-3018` is a manual (`workflow_dispatch(package_name, package_version)`) UI dependency-bump PR bot.
- Build helper `docker/old-sqlite.Dockerfile:202-317` is a 4-stage build: Node 20.20.2 builds V1 UI, Node 22.23.2 builds V2 UI (with `VITE_AMPLITUDE_API_KEY`), Python 3.11 stages both bundles into `src/prefect/server/ui[-v2]` and runs `PREFECT_REQUIRE_PACKAGED_UI_BUNDLES=1 uv build`; final stage accepts `SQLITE_VERSION="3310100"`/`SQLITE_YEAR="2020"`, compiles with `CFLAGS="-DSQLITE_ENABLE_DESERIALIZE"`, and installs the tarball via `uv export | uv pip install -r -`.

## Agent-driven maintenance workflows
- `agents-md-update.yml:427-583`: on `main` pushes (ignoring `**/AGENTS.md`, workflows, `uv.lock`, `*.md`), diffs `$BASE..HEAD` excluding AGENTS.md, then POSTs to `https://api.devin.ai/v3/organizations/$DEVIN_ORG_ID/sessions` with a prompt enforcing the `.claude/skills/agents-md-sync/SKILL.md` workflow, ≤2 AGENTS.md files, ≤10 net lines, and a draft PR labeled `agents-md` titled `docs: ...` (≤80 chars, imperative).
- `docs-update.yml:1762-1898`: on `main` pushes to `src/prefect/**` or `src/integrations/**` (excluding tests/md), diffs to `/tmp/diff.patch` and triggers Devin with `.claude/skills/document-changes/SKILL.md` + `write-docs/SKILL.md` in EDIT MODE, opening a `docs: ...` PR or reporting missing-coverage recommendations.
- `devin-fix-flaky-tests.yaml:1366-1435`: on failed `workflow_run` completions of Unit/Integration/UI-v2-Checks/UI-v2-E2E on `main`, triggers Devin with `playbook-8967ef2920e24b53e170e`.
- `claude.yml:962-1021`: runs `anthropics/claude-code-action@v1` when `@claude` appears in issue/PR comments, reviews, or issues, with `claude_args: '--allowed-tools Bash(uv:*) Bash(gh:*)'` and `actions: read` permission for CI results.

**Covers:** `.github/CODEOWNERS`, `.github/CONTRIBUTING.md`, `.github/ISSUE_TEMPLATE/1_bug_report.yaml`, `.github/ISSUE_TEMPLATE/2_feature_enhancement.yaml`, `.github/ISSUE_TEMPLATE/config.yml`, `.github/codeql-config.yml`, `.github/docker/old-sqlite.Dockerfile`, `.github/labeler.yml`, `.github/pull_request_template.md`, `.github/release.yml`, `.github/workflows/agents-md-update.yml`, `.github/workflows/api-compatibility-tests.yaml`, `.github/workflows/benchmarks.yaml`, `.github/workflows/claude.yml`, `.github/workflows/codeql-analysis.yml`, `.github/workflows/codspeed-benchmarks.yaml`, `.github/workflows/copy-linked-issue-labels.yml`, `.github/workflows/dbt-benchmarks.yaml`, `.github/workflows/devin-fix-flaky-tests.yaml`, `.github/workflows/docker-images.yaml`, `.github/workflows/docs-broken-links.yaml`, `.github/workflows/docs-update.yml`, `.github/workflows/helm-chart-release.yaml`, `.github/workflows/integration-package-release.yaml`, `.github/workflows/integration-package-tests.yaml`, `.github/workflows/integration-tests.yaml`, `.github/workflows/k8s-integration-tests.yaml`, `.github/workflows/kickoff-release.yaml`, `.github/workflows/labeler.yml`, `.github/workflows/markdown-tests.yaml`, `.github/workflows/nightly-release.yaml`, `.github/workflows/notify-on-failure.yaml`, `.github/workflows/npm_update_latest_prefect.yaml`, `.github/workflows/prefect-aws-docker-images.yaml`, `.github/workflows/prefect-aws-docker-test.yaml`, `.github/workflows/prefect-azure-docker-images.yaml`, `.github/workflows/prefect-azure-docker-test.yaml`, `.github/workflows/prefect-client-publish.yaml`, `.github/workflows/prefect-client.yaml`, `.github/workflows/prefect-gcp-docker-images.yaml`, `.github/workflows/prefect-gcp-docker-test.yaml`, `.github/workflows/proxy-test.yaml`, `.github/workflows/python-package.yaml`, `.github/workflows/python-tests.yaml` (tail truncated in source), `.github/workflows/sqlite-builder.yaml`, `.github/workflows/stale.yml`, `.github/workflows/static-analysis.yaml`, `.github/workflows/time-docker-build.yaml`, `.github/workflows/tla-plus.yaml`, `.github/workflows/ui-tests.yml`, `.github/workflows/ui-v2-checks.yml`, `.github/workflows/ui-v2-e2e-tests.yml`, `.github/workflows/validate_worker_metadata.yaml`, `.github/workflows/windows-tests.yaml`
