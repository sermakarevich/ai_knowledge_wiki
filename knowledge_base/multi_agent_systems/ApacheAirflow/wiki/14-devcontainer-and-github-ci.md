[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Devcontainer and GitHub CI
**In one sentence:** This component provides reproducible VS Code devcontainers plus the GitHub ownership, issue/PR, security, composite-action, and reusable-workflow machinery that gates contributions and CI.
## Key points
- Three devcontainer variants (default sqlite, `mysql/`, `postgres/`) all target `"service": "airflow"` with `"workspaceFolder": "/opt/airflow"` and the same VS Code extension set, differing only in `name` and `dockerComposeFile` backend overlays (`.devcontainer/devcontainer.json:2`, `.devcontainer/mysql/devcontainer.json:2`, `.devcontainer/postgres/devcontainer.json:2`).
- `CODEOWNERS` maps repo paths to reviewer teams, covering core (`/airflow-core/src/airflow/models/`), serialization, DAG processing, Helm chart, docs, API/FastAPI, `airflow-ctl/`, CLI, UI, providers, Task SDK/Go/Java SDKs, and agentic instructions (`.github/CODEOWNERS:1`).
- Issue intake is four structured forms plus a router: bug report with required category/version/repro, feature request, maintainers-only Task/Meta free form, and Airflow CTL report, with `blank_issues_enabled: false` forcing form use (`.github/ISSUE_TEMPLATE/config.yml:2`).
- The PR template requires a description, tests/docs, before/after screenshots for UI, a generative-AI co-authorship checkbox, and a `{pr_number}.significant.rst` newsfragment for user-facing changes; `SECURITY.md` forbids filing GitHub issues for vulnerabilities and routes reports to `security@airflow.apache.org` (`.github/PULL_REQUEST_TEMPLATE.md:14`, `.github/SECURITY.md:8`).
- Composite actions in `.github/actions/` standardize CI setup: `breeze` installs Python (default `"3.11"`) plus `uv` pinned from `uv.lock` and disables the cheatsheet, `build_ci_image_with_cache` reuses or rebuilds the CI image via stash commit/image/mount-cache keys, and `install-prek` derives a `cache-prek-v13-...` key and runs `prek install-hooks` with bounded retries (`.github/actions/breeze/action.yml:7`, `.github/actions/build_ci_image_with_cache/action.yml:2`, `.github/actions/install-prek/action.yml:22`).
- Auto-labeling and merge gates are declarative: `boring-cyborg.yml` maps `providers/**`, `area:*`, `translation:*`, and `backport-to-airflow-ctl/v0-1-test` paths to labels, `mergeable.yml` blocks `[WIP]`/`[DONT-MERGE]`/`wip`/`dont-merge` and requires `yarn.lock` when `package.json` changes, and `stale.yml` closes idle PRs (`45`/`5` days) and `pending-response` issues/PRs (`.github/boring-cyborg.yml:1`, `.github/mergeable.yml:2`, `.github/workflows/stale.yml:16`).
- Reusable workflows (all `on: workflow_call`) take `runners`/`platform`/`branch`/`default-python-version` string inputs and delegate to Breeze (`breeze shell`, `breeze ci-image load/build`, `breeze testing ...`); dependency automation uses grouped `dependabot.yml` ecosystems and `zizmor.yml` disables two audits with rationale (`.github/workflows/additional-ci-image-checks.yml:3`, `.github/dependabot.yml:7`, `.github/zizmor.yml:2`).
---
## 1. Devcontainers (`.devcontainer/`)
Three JSON configs share one shape; only `name` and `dockerComposeFile` change.

| File | `name` | `dockerComposeFile` |
|---|---|---|
| `.devcontainer/devcontainer.json` | `Apache Airflow - sqlite` | `../scripts/ci/docker-compose/devcontainer.yml`, `../scripts/ci/docker-compose/devcontainer-sqlite.yml` |
| `.devcontainer/mysql/devcontainer.json` | `Apache Airflow - mysql` | `../../scripts/ci/docker-compose/devcontainer.yml`, `.../backend-mysql.yml`, `.../devcontainer-mysql.yml` |
| `.devcontainer/postgres/devcontainer.json` | `Apache Airflow - postgres` | `../../scripts/ci/docker-compose/devcontainer.yml`, `.../backend-postgres.yml`, `.../devcontainer-postgres.yml` |

Common exact settings (verbatim):
```json
"service": "airflow",
"forwardPorts": [8080, 5555, 5432, 6379],
"workspaceFolder": "/opt/airflow",
"overrideCommand": true
```
```json
"features": {
    "ghcr.io/devcontainers/features/docker-outside-of-docker:1": {}
},
"settings": {
    "terminal.integrated.defaultProfile.linux": "bash"
},
```
```json
"initializeCommand": "cd \"${localWorkspaceFolder}\" && git config --local user.email \"$(git config user.email)\" && git config --local user.name \"$(git config user.name)\""
```
Shared `extensions` list (all three files):
`ms-python.python`, `ms-python.vscode-pylance`, `mtxr.sqltools`, `mtxr.sqltools-driver-pg`, `rogalmic.bash-debug` (listed twice), `ms-azuretools.vscode-docker`, `dbaeumer.vscode-eslint`, `ecmel.vscode-html-css`, `timonwong.shellcheck`, `redhat.vscode-yaml`.

## 2. Ownership, labeling, and merge gates
`CODEOWNERS` (192 lines) assigns path prefixes, e.g.:
```
# Core
/airflow-core/src/airflow/executors/ @XD-DENG @ashb @o-nikolas @pierrejeambrun @hussein-awala @dheerajturaga
/airflow-core/src/airflow/jobs/ @ashb @XD-DENG
/airflow-core/src/airflow/models/ @XD-DENG @ashb
# Dag Serialization
/airflow-core/src/airflow/serialization/ @ashb @bolkedebruin
# Helm Chart
/chart/ @jedcunningham @hussein-awala @jscheffl @bugraoz93 @Miretpl
# Dev tools
/.github/workflows/ @potiuk @ashb @gopidesupavan @amoghrajesh @jscheffl @bugraoz93 @jason810496
# Agentic instructions
/AGENTS.md @potiuk @jscheffl @amoghrajesh @ashb @jason810496 @shahar1 @choo121600
/.github/instructions/ @potiuk @jscheffl @amoghrajesh @ashb @jason810496 @shahar1 @choo121600
/.github/skills/ @potiuk @jscheffl @amoghrajesh @ashb @jason810496 @shahar1 @choo121600
```
`boring-cyborg.yml` (`labelPRBasedOnFilePath`) maps globs to labels, e.g. `provider:amazon: → providers/amazon/**`, `area:UI: → airflow-core/src/airflow/ui/**/*`, `translation:ja: → airflow-core/src/airflow/ui/public/i18n/locales/ja/*`, `area:dev-tools: → scripts/**/*, dev/**/*, .github/**/*, Dockerfile.ci`, plus a scoped `backport-to-airflow-ctl/v0-1-test` rule with `paths: [airflow-ctl/**/*]` and `targetBranchFilter: [^main$]`.
`mergeable.yml` (`version: 2`, `when: pull_request.*, pull_request_review.*`) validates:
```yaml
- do: title
  or:
    - must_exclude: { regex: \[WIP\]|\bWIP\b|🚧 }
    - must_exclude: { regex: ^\[DONT-MERGE\] }
- do: label
  must_exclude: { regex: 'wip' }
- do: label
  must_exclude: { regex: 'dont-merge' }
- do: dependent
  changed: { file: 'package.json', files: ['yarn.lock'] }
```
`stale.yml` (`name: 'Close stale PRs & Issues'`, `cron: '0 0 * * *'`) runs two `actions/stale` steps: general PRs `days-before-pr-stale: 45`, `days-before-pr-close: 5`, `exempt-pr-labels: 'pinned,security,pending-response'`, issues `only-issue-labels: 'pending-response'`, `days-before-issue-stale: 14`, `days-before-issue-close: 7`; plus a `pending-response`-only PR pass with `7`/`7` days.

## 3. Issue, PR, and security contracts
| File | `name` | `labels` |
|---|---|---|
| `ISSUE_TEMPLATE/1-airflow_bug_report.yml` | `Airflow Issue report` | `["kind:bug", "needs-triage"]` |
| `ISSUE_TEMPLATE/2-feature_request.yml` | `Airflow feature request` | `["kind:feature", "needs-triage"]` |
| `ISSUE_TEMPLATE/3-free_form.yml` | `Task and Meta` | `["kind:meta"]` |
| `ISSUE_TEMPLATE/airflow_ctl_issue_template.yml` | `Airflow CTL issue report` | `["kind:bug", "area:airflow-ctl", "needs-triage"]` |
| `ISSUE_TEMPLATE/config.yml` | router only | `blank_issues_enabled: false` |

Bug-report exact fields: category dropdown (`Providers`, `Airflow Core`, `Helm chart`, `Task SDK`, required), `Apache Airflow version` input (required, notes Airflow 2 EOL `April 22, 2026`), `What happened and how to reproduce it?` textarea (required), `What you think should happen instead?`, `Operating System`, `Deployment` dropdown (Official Helm Chart through `Other`), multi-select `Apache Airflow Provider(s)` (~90 provider options), provider versions textarea, `Official Helm Chart version` dropdown (default `0` = `Not Applicable`), `Kubernetes Version`, `Helm Chart configuration`, `Docker Image customizations`, `Anything else?`, `Are you willing to submit PR?`, mandatory Code of Conduct checkbox. Feature request fields: `Description`, `Use case/motivation`, `Related issues`, PR-willingness, Code of Conduct; preamble requires AIP/devlist/discussion for architectural changes. Free-form file has one `Body` textarea plus a required `I acknowledge that I am a maintainer/committer` checkbox. CTL template fields: `Airflow CTL Version` (required, `Latest stable version`/`main (development)`), `Airflow CTL Command` (`airflowctl ...`), `Keyring Backend / Version`, `Auth Type` (`username:password`/`Token`), current vs. expected behavior (both required). `config.yml` contact links point questions to `github.com/apache/airflow/discussions/` and Stack Overflow `airflow` tag.
`PULL_REQUEST_TEMPLATE.md` verbatim checkpoints:
```md
##### Was generative AI tooling used to co-author this PR?
- [ ] Yes (please specify the tool below)
```
plus `closes: #ISSUE` / `related: #ISSUE` conventions, AIP requirement for fundamental changes, ASF 3rd-party license check, and newsfragment rule: `{pr_number}.significant.rst` in `airflow-core/newsfragments`.
`SECURITY.md` verbatim policy: `**⚠️ Please do not file GitHub issues for security vulnerabilities as they are public! ⚠️**`; report by plain-text email to `security@airflow.apache.org`; severity follows the ASF Security `Severity Rating` blog post, not generic CVSS; core vs. provider CVEs are independent (providers install separately); announcements go to `users@airflow.apache.org` / `announce@apache.org`.

## 4. Reusable composite actions (`.github/actions/`)
| Action | Declared `inputs` | Key behavior |
|---|---|---|
| `breeze/action.yml` | `python-version` (default `"3.11"`); outputs `host-python-version` | `setup-python`, extract `uv` version from `uv.lock` via `sed -n '/^name = "uv"$/{n;...}'`, `pip install "uv==${UV_VERSION}"`, `./scripts/ci/install_breeze.sh`, `breeze ci free-space`, `breeze setup config --no-cheatsheet --no-asciiart` |
| `build_ci_image_with_cache/action.yml` | `python` (required), `platform` (default `linux/amd64`), `image-stash-ref` (required), `github-token` (required), `constraints-github-repository` (default `apache/airflow`) | Restore stashed commit marker `ci-image-commit-v3-<platform>-<python>-<ref>`; reuse image when SHAs match (`reusable=true`), else serve it as registry build cache (`localhost:5000/ci-image-cache`), restore/import mount cache, `docker login ghcr.io`, `breeze ci-image build` with fallback `DOCKER_CACHE="disabled"` retry, then re-stash image/commit/mount-cache with `retention-days: '6'` |
| `install-prek/action.yml` | `save-cache` (required), `platform` (required) | Extract `uv`+`prek` versions from `uv.lock`, compute key `cache-prek-v13-${PLATFORM}-python${PYTHON_VERSION}-uv${UV_VERSION}-prek${PREK_VERSION}-${PREK_CONFIG_HASH}`, `uv tool install prek==${PREK_VERSION} --with uv==${UV_VERSION}`, restore `/tmp/cache-prek.tar.gz` stash, `prek install-hooks --skip run-skill-eval --skip run-skill-eval-codex --skip view-skill-eval` with 4 attempts, conditional re-save (`retention-days: '2'`, `compression-level: '0'`) |
| `migration_tests/action.yml` | `python-version` (required) | Runs `airflow db migrate --to-revision heads`, `airflow db downgrade -n 2.7.0 -y`, `airflow db migrate`, plus 2→3 ORM/file migration paths via `breeze shell` with `AIRFLOW__DATABASE__EXTERNAL_DB_MANAGERS=airflow.providers.fab.auth_manager.models.db.FABDBManager`; skips sqlite-gated steps (`if: env.BACKEND != 'sqlite'`); `breeze down` between phases; `docker ps -q | xargs docker logs` on failure |
| `post_tests_failure/action.yml` | none | Uploads `airflow-logs-${{env.JOB_ID}}`, `container-logs-*`, `other_logs*` from `./files/` with `retention-days: 7`, `if-no-files-found: ignore` |
| `post_tests_success/action.yml` | `codecov-token`, `python-version` | Uploads `test-warnings-*`, moves `coverage*.xml` to `./files/coverage-reports/`, calls `codecov/codecov-action` when `ENABLE_COVERAGE == 'true'`, `TEST_TYPES != 'Helm'`, python not `3.12`/`3.13` |
| `prepare_all_ci_images/action.yml` | `python-versions-list-as-string` (required), `docker-volume-location` (default `/mnt/var-lib-docker`), `platform` (required) | Hardcoded fan-out to `prepare_single_ci_image` for `3.9`–`3.13` (covers backport branches; cites issue `#45268`) |
| `prepare_breeze_and_image/action.yml` | `python`, `image-type` (default `ci`), `platform`, `use-uv`, `make-mnt-writeable-and-cleanup`, `min-free-space-gb` (default `"60"`), `image-stash-ref` (default `""`); outputs `host-python-version` | `./scripts/ci/make_mnt_writeable.sh`, conditional `./scripts/tools/free_up_disk_space.sh`, install Breeze, stash-restore `${image-type}-image-save-v3-...` with `fail-on-download: 'true'`, `breeze ${IMAGE_TYPE}-image load --platform ... --python ... --image-file-dir "/mnt"` |
| `prepare_single_ci_image/action.yml` | `python`, `python-versions-list-as-string`, `platform` | Stash-restore `ci-image-save-v3-<platform>-<python>` and `breeze ci-image load`, both gated by `contains(inputs.python-versions-list-as-string, inputs.python)` |

Agent/review config: `.github/instructions/code-review.instructions.md` (`applyTo: "**"`, `excludeAgent: "coding-agent"`) lists review flags — scheduler must never run user code, task code must use Execution API not direct DB, N+1 (`joinedload`/`selectinload`), `run_id` without `dag_id`, `session.commit()` / non-keyword-only `session` in `airflow-core`, cross-DB SQL, `assert` in non-test code, `time.time()` for durations, function-level imports, `@lru_cache(maxsize=None)`, unspecced mocks, `time.sleep`/`datetime.now()` in tests, missing Cadwyn migration, hand-edited `openapi-gen/` files, and AI-generated-code signals.

## 5. Reusable workflows and automation (`.github/workflows/`, `.github/dependabot.yml`, `.github/zizmor.yml`)
All sampled workflows use `on: workflow_call` with string `inputs` (`runners` as JSON label array, `platform`, `branch`/`default-branch`, `default-python-version`, `upgrade-to-newer-dependencies`, `use-uv`, `canary-run`, `docker-cache`, plus feature flags). Example (`additional-ci-image-checks.yml`, 90 lines):
```yaml
name: Additional CI image checks
on:
  workflow_call:
    inputs:
      runners: { description: "The array of labels (in json form) determining runners.", required: true, type: string }
      platform: { description: "Platform for the build - 'linux/amd64' or 'linux/arm64'", required: true, type: string }
      branch: { description: "Branch used to run the CI jobs in (main/v*_*_test).", required: true, type: string }
```
Its single job `check-that-image-builds-quickly` (`timeout-minutes: 35`, `if: inputs.branch == 'main'`) runs `breeze shell --max-time 1980 --platform "${PLATFORM}"`. `additional-prod-image-tests.yml` fans out to `prod-image-extra-checks.yml`, PROD-image example/docker-compose/Task-SDK jobs, and `airflow-e2e-tests.yml` (regular + `remote_log` modes). `test-providers.yml` builds `wheel`+`sdist` matrices (`prepare-provider-distributions`, `twine check dist/*`, `verify-provider-distributions`) and a compat matrix (`breeze testing providers-tests`). `stale.yml`, `ts-sdk-release.yml` (`workflow_dispatch` with `release_type: staged|formal`, `tag: ts-sdk/<version>`, `npm_tag`; `concurrency: {group: ts-sdk-npm-release}`), and `zizmor.yml` (`rules: {secrets-outside-env: {disable: true}, self-repository: {disable: true}}` with symlink/allowlist rationale) were fully visible.
`dependabot.yml` (`version: 2`) groups updates per ecosystem: `github-actions` weekly (`cooldown.default-days: 4`, version + security groups), `pip` daily over `/airflow-core, /airflow-ctl, /clients/python, /dev/breeze, /docker-tests, /kubernetes-tests, /chart, /task-sdk, /`, `gradle` weekly for `/java-sdk*` (minor+patch only, majors ignored), `npm` weekly/daily for UI/auth-UI/plugin-template/edge/fab/registry/`ts-sdk` paths, `uv` weekly for `/dev/breeze`, each with paired `*-security-updates` (`applies-to: security-updates`); `v3-4-test` mirrors are paused (`open-pull-requests-limit: 0`) and `providers/*` are deliberately not mirrored.
Files present but truncated in the chunk (contents cut; only headers/partial bodies verified, do not infer beyond what is shown): `.github/boring-cyborg.yml`, `.github/dependabot.yml` (tail), `.github/workflows/additional-prod-image-tests.yml`, `.github/workflows/basic-tests.yml`, `.github/workflows/ci-amd.yml`, `.github/workflows/ci-arm.yml`, `.github/workflows/ci-image-build.yml`, `.github/workflows/ci-image-checks.yml`, `.github/workflows/publish-docs-to-s3.yml`, `.github/workflows/registry-build.yml`, `.github/workflows/release-constraints.yml`, `.github/workflows/special-tests.yml`, `.github/workflows/test-providers.yml` (tail 31 chars). All other listed workflow files (e.g. `agent-framework-tests`, `helm-tests`, `k8s-tests`, `prod-image-build`, `run-unit-tests`, `ui-e2e-tests`, `upgrade-check`) were enumerated by header only in this chunk.

**Covers:** `.devcontainer/devcontainer.json`, `.devcontainer/mysql/devcontainer.json`, `.devcontainer/postgres/devcontainer.json`, `.github/CODEOWNERS`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/SECURITY.md`, `.github/actions/`, `.github/boring-cyborg.yml`, `.github/dependabot.yml`, `.github/instructions/code-review.instructions.md`, `.github/mergeable.yml`, `.github/workflows/`, `.github/zizmor.yml`
