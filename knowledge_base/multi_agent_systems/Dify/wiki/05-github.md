> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component is Dify's GitHub-side governance and automation layer — code ownership, conduct, issue/discussion/PR templates, shared composite actions, Dependabot/labeler/linter config, helper scripts, and all CI, build, deploy, E2E, and i18n workflows.

## Key points
- `CODEOWNERS` sets a repo-wide default of `* @crazywoola @laipz8200` and then assigns path-scoped owners such as `/api/ @QuantumGhost`, `/web/ @iamjoel`, and `/docker/* @laipz8200` (`.github/CODEOWNERS:15`, `.github/CODEOWNERS:45`, `.github/CODEOWNERS:153`, `.github/CODEOWNERS:306`).
- The code of conduct pledges a harassment-free community and adds a Language Policy requiring English in all discussions, comments, documentation, and pull requests (`.github/CODE_OF_CONDUCT.md:12`, `.github/CODE_OF_CONDUCT.md:40`, `.github/CODE_OF_CONDUCT.md:52`).
- Issue forms (`bug_report.yml`, `feature_request.yml`, `refactor.yml`) and `config.yml` enforce self-checks, required fields, and routing: blank issues off, security/model-provider/docs/discussion links on (`.github/ISSUE_TEMPLATE/bug_report.yml:9`, `.github/ISSUE_TEMPLATE/feature_request.yml:3`, `.github/ISSUE_TEMPLATE/refactor.yml:3`, `.github/ISSUE_TEMPLATE/config.yml:1`).
- Two shared composite actions factor out reuse: `setup-web` (Node.js + Vite+ + pnpm with `run-install`/`cache-save` inputs) and `wait-e2e-web-build` (polls for the `core-e2e-web-build-<attempt>` artifact with a 30-minute timeout) (`.github/actions/setup-web/action.yml:5`, `.github/actions/wait-e2e-web-build/action.yml:1`, `.github/actions/wait-e2e-web-build/wait.cjs:36`).
- `main-ci.yml` is the path-filtered orchestrator: `pre_job` dedupes runs, `check-changes` classifies `api/cli/web/e2e/vdb/migration/sandbox-runtime/dify-agent/*-style/superlinter`, and per-area `-run` + finalizer jobs report stable required checks (`.github/workflows/main-ci.yml:26`, `.github/workflows/main-ci.yml:39`, `.github/workflows/main-ci.yml:207`).
- `build-push.yml` builds `api`, `web`, `agent`, and `local-sandbox` images for `linux/amd64` + `linux/arm64` via Depot, merges per-arch digests into manifests, and (on tags) syncs the E2B template; forks only validate with `push: false` (`.github/workflows/build-push.yml:8`, `.github/workflows/build-push.yml:35`, `.github/workflows/build-push.yml:142`, `.github/workflows/build-push.yml:233`).
- Every `deploy-*.yml` workflow fires on `workflow_run: ['Build and Push API & Web']` completion for its own branch (`deploy/agent`, `deploy/dev`, `deploy/enterprise`, `deploy/konwledge`, `deploy/saas`, `build/feat/hitl-im-dev`) and deploys over SSH or signed webhook calls (`.github/workflows/deploy-agent.yml:7`, `.github/workflows/deploy-dev.yml:4`, `.github/workflows/deploy-enterprise.yml:9`, `.github/workflows/deploy-knowledge.yml:9`, `.github/workflows/deploy-saas.yml:9`, `.github/workflows/deploy-hitl-im-dev.yml:4`).
- i18n is a three-stage pipeline: `trigger-i18n-sync.yml` fires on `push` to `web/i18n/locales/en-US/*.json` and emits a `repository_dispatch[i18n-sync]` event, `generate-i18n-changes.mjs` diffs `added/updated/deleted` keys into `/tmp/i18n-changes.json`, and `translate-i18n-claude.yml` runs the Claude Code translation agent with scoped `FILE_ARGS`/`LANG_ARGS` (`.github/workflows/trigger-i18n-sync.yml:4`, `.github/workflows/translate-i18n-claude.yml:8`, `.github/scripts/generate-i18n-changes.mjs:6`).

---
## Ownership and community files
Covers `.github/CODEOWNERS`, `.github/CODE_OF_CONDUCT.md`.

Default ownership plus named scopes (verbatim, `.github/CODEOWNERS:15`, `.github/CODEOWNERS:153`, `.github/CODEOWNERS:306`):

```
* @crazywoola @laipz8200
/web/ @iamjoel
/docker/* @laipz8200
```

Domain highlights:

| Path scope | Owners |
|---|---|
| `/api/` (backend default) | `@QuantumGhost` (`.github/CODEOWNERS:45`) |
| `/api/core/rag/`, RAG services/tasks | `@JohnJyong` (`.github/CODEOWNERS:67`) |
| `/api/core/plugin/`, plugin services/controllers | `@WH-2099` (`.github/CODEOWNERS:102`) |
| `/api/*/trigger/`, scheduler, schedule tasks | `@CourTeous33` (`.github/CODEOWNERS:109`) |
| `/api/services/billing_service.py`, billing controllers | `@zyssyz123` (`.github/CODEOWNERS:136`) |
| `/api/configs/enterprise/`, enterprise services | `@GareArc` (`.github/CODEOWNERS:140`) |
| `/api/migrations/` | `@snakevash @laipz8200 @MRZHUH` (`.github/CODEOWNERS:147`) |
| `/web/app/components/workflow/`, chat, billing | `@iamjoel` + area co-owners (`.github/CODEOWNERS:172`, `.github/CODEOWNERS:178`, `.github/CODEOWNERS:278`) |
| `/cli/`, `cli-tests.yml` | `@GareArc` (`.github/CODEOWNERS:34`) |
| `/e2e/`, `web-e2e.yml` | `@lyzno1` (`.github/CODEOWNERS:41`) |
| `/packages/`, `/packages/contracts/` | `@lyzno1`, `@crazywoola @laipz8200` (`.github/CODEOWNERS:27`) |

Conduct: pledge of a harassment-free experience regardless of personal characteristics (`.github/CODE_OF_CONDUCT.md:16`), positive-vs-unacceptable behavior lists (`.github/CODE_OF_CONDUCT.md:28`, `.github/CODE_OF_CONDUCT.md:39`), and the English-only Language Policy (`.github/CODE_OF_CONDUCT.md:52`).

## Issue, discussion, and PR templates
Covers `.github/DISCUSSION_TEMPLATE/`, `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md`.

Discussion forms (`general.yml`, `help.yml`, `suggestion.yml`) all require the same Self Checks block before content (`.github/DISCUSSION_TEMPLATE/general.yml:4`, `.github/DISCUSSION_TEMPLATE/help.yml:4`, `.github/DISCUSSION_TEMPLATE/suggestion.yml:5`):

```yaml
- label: I have searched for existing issues [search for existing issues](https://github.com/langgenius/dify/issues), including closed ones.
    required: true
- label: I confirm that I am using English to submit this report ...
    required: true
- label: '[FOR CHINESE USERS] 请务必使用英文提交 Issue，否则会被关闭。谢谢！:)'
    required: true
```

| Template | Required fields / behavior |
|---|---|
| `bug_report.yml` (`🕷️ Bug report` → `🐞 bug`) | Self checks + `Dify version` (required), `Cloud or Self Hosted` dropdown (`Cloud`, `Self Hosted (Docker)`, `Self Hosted (Source)`, `multiple: true`), `Steps to reproduce` (required), `✔️ Expected Behavior` (required), `❌ Actual Behavior` (optional) (`.github/ISSUE_TEMPLATE/bug_report.yml:1`, `.github/ISSUE_TEMPLATE/bug_report.yml:25`, `.github/ISSUE_TEMPLATE/bug_report.yml:34`) |
| `feature_request.yml` (`⭐ Feature or enhancement request` → `💪 enhancement`) | Story textarea (required), additional context (optional), opt-in `I am interested in contributing to this feature` checkbox (`.github/ISSUE_TEMPLATE/feature_request.yml:1`, `.github/ISSUE_TEMPLATE/feature_request.yml:12`) |
| `refactor.yml` (`✨ Refactor or Chore`, title prefix `[Refactor/Chore] `) | `Description` (required, `id: description`), `Motivation` (optional), `Additional Context` (optional) (`.github/ISSUE_TEMPLATE/refactor.yml:1`, `.github/ISSUE_TEMPLATE/refactor.yml:18`) |
| `config.yml` | `blank_issues_enabled: false`; contact links route Security → security advisories, Model Providers & Plugins → `dify-official-plugins`, Documentation → `dify-docs`, general help → Discussions (`.github/ISSUE_TEMPLATE/config.yml:1`) |

PR template: IMPORTANT box (read contributing guide, link issue with `Fixes #<issue number>`), `Summary`, `Before|After` screenshots, and a checklist including docs update, tests for regression risk, `make lint && make type-check` (backend) and `vp staged` (frontend) (`.github/pull_request_template.md:1`, `.github/pull_request_template.md:7`, `.github/pull_request_template.md:11`, `.github/pull_request_template.md:19`).

## Shared composite actions
Covers `.github/actions/setup-web/`, `.github/actions/wait-e2e-web-build/`.

`setup-web/action.yml` — inputs and steps (`.github/actions/setup-web/action.yml:5`):

```yaml
inputs:
  run-install:
    description: Install web dependencies after setting up the toolchain
    default: 'true'
  cache-save:
    description: Save the dependency cache after the job completes
    default: 'true'
```

Steps: `pnpm/setup` (install: false) then `voidzero-dev/setup-vp` with `node-manager: false`, `cache: true`, `cache-save: ${{ inputs.cache-save || 'true' }}`, `run-install: ${{ inputs.run-install }}` (`.github/actions/setup-web/action.yml:14`).

`wait-e2e-web-build/action.yml` exposes one output, `artifact-id: ${{ steps.wait.outputs.result }}`, and runs `wait.cjs` via `actions/github-script` with `result-encoding: string` (`.github/actions/wait-e2e-web-build/action.yml:4`, `.github/actions/wait-e2e-web-build/action.yml:11`).

`wait.cjs` (`module.exports = async function waitForBuild({ github, context, core, runAttempt, now, sleep, timeoutMs = 30 * 60 * 1000 })`): finds the producer job named `Prepare Core E2E Web Build` (suffix match), throws `Web build finished with <conclusion> before publishing an artifact` on non-success completion, matches non-expired artifacts against `/^core-e2e-web-build-[1-9]\d*$/` — strict `core-e2e-web-build-${runAttempt}` while `in_progress`, upload-step timestamp window on consumer-only reruns — writes an `E2E Web build wait` summary and returns `String(artifact.id)`, else throws `Timed out waiting for core-e2e-web-build` (`.github/actions/wait-e2e-web-build/wait.cjs:1`, `.github/actions/wait-e2e-web-build/wait.cjs:19`, `.github/actions/wait-e2e-web-build/wait.cjs:35`, `.github/actions/wait-e2e-web-build/wait.cjs:63`).

`download.cjs` (`downloadWebBuild({ env, execute, webDir })`) requires `GITHUB_REPOSITORY`, `GITHUB_RUN_ID`, `GITHUB_RUN_ATTEMPT`, `GH_TOKEN`, reuses the `wait.cjs`-selected artifact name via `gh run download`, extracts `e2e-web-build.tar` into `web/` with `tar -xf`, and always removes its temp dir (`.github/actions/wait-e2e-web-build/download.cjs:14`, `.github/actions/wait-e2e-web-build/download.cjs:40`, `.github/actions/wait-e2e-web-build/download.cjs:85`). Unit-tested by `download.test.cjs` (producer-selected artifact, no extract on failed download, no download on producer failure, env validation) and `wait.test.cjs` (current-attempt selection, consumer-only rerun reuse, expired/unrelated filtering, API-error propagation) (`.github/actions/wait-e2e-web-build/download.test.cjs:38`, `.github/actions/wait-e2e-web-build/wait.test.cjs:40`).

## Dependency, label, and lint configuration
Covers `.github/dependabot.yml`, `.github/labeler.yml`, `.github/linters/`.

Dependabot (`version: 2`): three active update blocks plus an `lts/1.13.x` pair — `uv / /api` (limit 10) and `github-actions / /` (limit 5), all `interval: 'weekly'`, with groups `flask`, `google`, `opentelemetry`, `pydantic`, `llm`, `database`, `storage`, `vdb`, `dev`, `python-packages`, and a catch-all `github-actions-dependencies: '*'` (`.github/dependabot.yml:3`, `.github/dependabot.yml:8`, `.github/dependabot.yml:98`, `.github/dependabot.yml:107`). Example group (`.github/dependabot.yml:13`):

```yaml
flask:
  patterns: ['flask', 'flask-*', 'werkzeug', 'gunicorn']
```

`labeler.yml` maps exactly two labels via `changed-files / any-glob-to-any-file`: `web` (`web/**`, `packages/**`, `package.json`, `pnpm-lock.yaml`, `pnpm-workspace.yaml`) and `e2e` (`e2e/**`, `.github/workflows/web-e2e.yml`) (`.github/labeler.yml:1`, `.github/labeler.yml:10`).

Linters: hadolint `failure-threshold: 'error'` (`.github/linters/.hadolint.yaml:1`); isort `line_length=120` (`.github/linters/.isort.cfg:1`); yaml-lint extends default with `comments-indentation/document-start/line-length/truthy` disabled (`.github/linters/.yaml-lint.yml:1`); editorconfig-checker excludes vendored web assets (`^web/public/vs/`, `pdf.worker.min.mjs`, `base/icons/src/vender/`) and disables `IndentSize/InsertFinalNewline/TrimTrailingWhitespace/MaxLineLength` (`.github/linters/editorconfig-checker.json:6`, `.github/linters/editorconfig-checker.json:13`).

## Helper scripts
Covers `.github/scripts/`.

- `check-hotfix-cherry-picks.sh`: requires `BASE_SHA`/`HEAD_SHA` (exit 2 otherwise), verifies both SHAs and `MAIN_REF` (`origin/main`) exist locally, then for each commit in `git rev-list --reverse "$BASE_SHA..$HEAD_SHA"` extracts `(cherry picked from commit <sha>)` from the body, failing when provenance is missing, the source is unavailable locally, or the source is not an ancestor of main (`git merge-base --is-ancestor`) (`.github/scripts/check-hotfix-cherry-picks.sh:4`, `.github/scripts/check-hotfix-cherry-picks.sh:11`, `.github/scripts/check-hotfix-cherry-picks.sh:36`).
- `generate-i18n-changes.mjs`: reads `BASE_SHA`/`HEAD_SHA`/`CHANGED_FILES`/`I18N_CHANGES_OUTPUT_PATH` env, compares `web/i18n/locales/en-US/<stem>.json` at HEAD vs `git show <baseSha>:<path>` with `JSON.stringify` equality, and writes `{ baseSha, headSha, files, changes: { <stem>: { fileDeleted, added, updated: { <key>: { before, after } }, deleted } } }` (`.github/scripts/generate-i18n-changes.mjs:5`, `.github/scripts/generate-i18n-changes.mjs:22`, `.github/scripts/generate-i18n-changes.mjs:35`).
- `size-labeler.test.cjs`: extracts the inline `script: |` from `../workflows/size-labeler.yml` and unit-tests thresholds (`0–9→XS`, `10→S`, `30→M`, `100→L`, `500→XL`, `1000→XXL`), deletion counting, nested-lockfile exclusion, stale-label replacement, idempotency, and the 3001-file incomplete-list warning (`.github/scripts/size-labeler.test.cjs:4`, `.github/scripts/size-labeler.test.cjs:38`).

## CI orchestration and test workflows
Covers `main-ci.yml`, `api-tests.yml`, `web-tests.yml`, `style.yml`, `web-bundle-size.yml`, `cli-tests.yml`, `dify-agent-tests.yml`, `sandbox-runtime-tests.yml`, `db-migration-test.yml`, `vdb-tests.yml`, `vdb-tests-full.yml`, `tool-test-sdks.yaml`, `web-e2e.yml`, `accessibility-e2e.yml`, `post-merge.yml`.

`main-ci.yml` (`name: Main CI Pipeline`, `on: pull_request[main] + merge_group[main]`, broad `actions/contents/pull-requests/checks/statuses: write`) dedupes with `fkirc/skip-duplicate-actions` (`concurrent_skipping: same_content_newer`) and classifies changes with `dorny/paths-filter` into `api/cli/web/e2e/vdb/sandbox-runtime/dify-agent/migration/python-style/dify-agent-style/web-style/ts-common-style/superlinter` (`.github/workflows/main-ci.yml:1`, `.github/workflows/main-ci.yml:10`, `.github/workflows/main-ci.yml:22`, `.github/workflows/main-ci.yml:39`). Each area follows a `-run` (conditional `uses:`) + always-on finalizer that exits 0 on duplicate-run skip or no relevant changes and fails closed otherwise (`.github/workflows/main-ci.yml:119`, `.github/workflows/main-ci.yml:127`).

| Test workflow | Trigger/shape | What it runs |
|---|---|---|
| `api-tests.yml` (`Run Pytest`, `workflow_call`) | `api-unit-plan` (downloads timing baseline, freezes shard plan via `api/dev/pytest_sharding.py --shard-total 2 --split-threshold 60`) → `api-unit` (2 shards, `-n auto`, coverage), `api-controllers` (no xdist — Flask routes register at import), `api-integration` (`--start-middleware`, `STORAGE_TYPE: opendal`), `api-coverage` (merges 2 unit + 1 controller + 1 integration files, Codecov) | Unit, controller, workflow/tools integration tests (`.github/workflows/api-tests.yml:1`, `.github/workflows/api-tests.yml:17`, `.github/workflows/api-tests.yml:43`, `.github/workflows/api-tests.yml:115`, `.github/workflows/api-tests.yml:156`) |
| `web-tests.yml` (`workflow_call`) | `test` (4 shards, `vp test run --project unit --shard=i/4 --coverage`), `browser-test`, `merge-reports` (Codecov `web`), `dify-ui-test`, `dify-ui-storybook-test` | Web unit/browser + `dify-ui` package tests (`.github/workflows/web-tests.yml:1`, `.github/workflows/web-tests.yml:13`, `.github/workflows/web-tests.yml:77`) |
| `style.yml` (`workflow_call`) | Inputs `base-rev`, `classification-succeeded`, `run-python-style`, `run-dify-agent-style`, `run-web-style`, `run-ts-common-style`, `run-superlinter`, `skip-checks`; jobs `python-style` (import/response-contract/getattr/SQLAlchemy/session-mock/spec-mock guards, pyrefly, dotenv-linter), `web-build` (bundle analysis), `web-style-checks` (`i18n:check-types`, `lint:tss`, knip ×3), `ts-common-style` (`vp run -w check`), `superlinter` (bash/hadolint/editorconfig/xml/yaml) | All style gates; every skippable job refuses to skip when classification failed (`.github/workflows/style.yml:1`, `.github/workflows/style.yml:7`, `.github/workflows/style.yml:28`, `.github/workflows/style.yml:137`) |
| `web-bundle-size.yml` (`workflow_call`, input `base-rev`) | `measure` matrix (`base` vs `merge`): instrument via `bundle-analysis.ts`, `pnpm run build:vinext`, upload size snapshot + Rolldown analysis; `report`: `bundle-analysis.ts compare`, PR comment keyed by `<!-- dify-vinext-bundle-size -->` | Base-vs-merge bundle regression report (`.github/workflows/web-bundle-size.yml:1`, `.github/workflows/web-bundle-size.yml:16`, `.github/workflows/web-bundle-size.yml:70`) |
| `cli-tests.yml` / `dify-agent-tests.yml` / `sandbox-runtime-tests.yml` (`workflow_call`) | CLI: `depot-ubuntu-24.04 + windows + macos`, `pnpm run ci`, Codecov `cli`; agent: `uv sync --extra server --dev`, `pytest`; runtime: Go `go test -race ./...`, `golangci-lint`, `make integration-{up,test,logs,down}` | CLI, agent, Go sandbox-runtime suites (`.github/workflows/cli-tests.yml:1`, `.github/workflows/dify-agent-tests.yml:1`, `.github/workflows/sandbox-runtime-tests.yml:1`) |
| `db-migration-test.yml` (`workflow_call`) | Postgres + MySQL jobs: offline `flask db upgrade 'base:head' --sql` / `downgrade 'head:base' --sql`, middleware compose (`db_postgres`/`db_mysql` + redis), `flask upgrade-db`; MySQL polls `SELECT 1` up to 60 s | Migration upgrade/downgrade on both DBs (`.github/workflows/db-migration-test.yml:1`, `.github/workflows/db-migration-test.yml:24`, `.github/workflows/db-migration-test.yml:98`) |
| `vdb-tests.yml` (`workflow_call`) / `vdb-tests-full.yml` (weekly Mon 03:00 + dispatch) | Smoke: chroma + pgvector + qdrant + weaviate; full: `--vdb-services "weaviate,qdrant,couchbase-server,etcd,minio,milvus-standalone,pgvecto-rs,pgvector,chroma,elasticsearch,oceanbase"` | Vector-DB integration suites (`.github/workflows/vdb-tests.yml:1`, `.github/workflows/vdb-tests-full.yml:1`, `.github/workflows/vdb-tests-full.yml:34`) |
| `web-e2e.yml` (`workflow_call`, input `run-external-runtime`) | `core-build` (unit-tests `wait.cjs`, hashed Next.js cache, `core-e2e-web-build-${run_attempt}` tarball) → `chromium-full` (3 shards) + `webkit-smoke`, or `external-runtime` (`vp run e2e:post-merge`, requires `E2E_MODEL_PROVIDER_CREDENTIALS_JSON`) | Full-stack web E2E (`.github/workflows/web-e2e.yml:1`, `.github/workflows/web-e2e.yml:15`, `.github/workflows/web-e2e.yml:63`) |
| `accessibility-e2e.yml` (manual `workflow_dispatch`) | Inputs `page` (`home/sign-in/studio/agents/knowledge/integrations/all`, default `home`), `level` (`aa`/`a`, default `aa`); overlaps API + web installs; `all` runs `e2e:accessibility:<level>`, else `--tags "@axe and @wcag-<level> and @wcag-page-<page>"` | WCAG A/AA audit (`.github/workflows/accessibility-e2e.yml:1`, `.github/workflows/accessibility-e2e.yml:6`) |
| `post-merge.yml` (`push[main]`) | `check-changes` (agent-v2/e2e/api-plugin-tool/contract/web filters) → reuses `web-e2e.yml` with `run-external-runtime: true` | External-runtime E2E after merge (`.github/workflows/post-merge.yml:1`, `.github/workflows/post-merge.yml:14`, `.github/workflows/post-merge.yml:37`) |
| `tool-test-sdks.yaml` (`pull_request[main]`, paths `sdks/**`) | `pnpm test`, `pnpm build`, entry-point check `import 'dify-client'` + `dist/index.d.ts` | Node.js SDK tests (`.github/workflows/tool-test-sdks.yaml:1`, `.github/workflows/tool-test-sdks.yaml:35`) |

## Build, push, deploy, and release workflows
Covers `build-push.yml`, `docker-build.yml`, `deploy-*.yml`, `cli-edge.yml`, `cli-release.yml`, `cli-smoke.yml`, `cli-e2e.yml`, `autofix.yml`.

- `autofix.yml` (`autofix.ci`, PR + merge_group on `main`, repo-scoped to `langgenius/dify`): detects changed `docker/generate_docker_compose` inputs, `api/**`, frontend-contract inputs, `dify-agent/**`, then regenerates compose, runs ruff format/fix, ast-grep rewrites (`query().filter→where`, `db.Column→mapped_column`, `Optional[T]→T | None`), regenerates Swagger markdown + `gen-api-contract`, and hands off to `autofix-ci/action` (`.github/workflows/autofix.yml:1`, `.github/workflows/autofix.yml:18`, `.github/workflows/autofix.yml:62`).
- `docker-build.yml` (PR → `main`, path-filtered on Dockerfiles/locks/`dify-agent-runtime/**`): same-repo PRs build api/web/local-sandbox for amd64+arm64 via Depot without pushing; forks validate amd64 only via Buildx (`.github/workflows/docker-build.yml:1`, `.github/workflows/docker-build.yml:27`, `.github/workflows/docker-build.yml:50`).
- CLI delivery: `cli-edge.yml` (push to `main` touching `cli/**`/`skills/**`/contracts → versioned `edge` binaries → smoke `difyctl version` → R2 publish); `cli-release.yml` (dispatch/call/`release[released]` → validate manifest + resolve `dify_tag` → compile all targets → `gh release upload` + stale-asset prune, skippable via `dry_run`); `cli-smoke.yml` (dispatch: boot tagged Dify compose, poll `/health`, `bun scripts/run-smoke.ts`); `cli-e2e.yml` (dispatch: `provision` mints token + DSL apps once, then `framework+output+error / discovery / run(×5 matrix) / auth` suites with `smoke=[P0]` or `full` scope) (`.github/workflows/cli-edge.yml:1`, `.github/workflows/cli-release.yml:1`, `.github/workflows/cli-smoke.yml:1`, `.github/workflows/cli-e2e.yml:1`).
- Deploy variants share the `workflow_run` gate; differences: `deploy-knowledge.yml` polls `knowledge-fs-ci.yml` up to 30 min before SSH (`SSH_NEW_RAG_HOST`, `command_timeout: 300m`) — note the branch literal is `deploy/konwledge` (`.github/workflows/deploy-knowledge.yml:11`); `deploy-enterprise.yml` fans out HMAC-signed (`sha256=`) POSTs (`{"project":"dify-api","tag":"deploy-enterprise"}`) to comma-separated `DEV_ENV_ADDRS` (`.github/workflows/deploy-enterprise.yml:26`).

## Quality gates and housekeeping
Covers `size-labeler.yml`, `labeler.yml`, `semantic-pull-request.yml`, `stale.yml`, `hotfix-cherry-pick.yml`, `image-resources.yml`, `pyrefly-*.yml`.

- `size-labeler.yml` (`pull_request_target`, job `label`): never checks out PR code; warns and skips when `files.length !== pr.changed_files` (3,000-file cap); ignores `uv.lock/pnpm-lock.yaml/package-lock.json/yarn.lock`; buckets `[[10,'size:XS'],[30,'size:S'],[100,'size:M'],[500,'size:L'],[1000,'size:XL'],[Infinity,'size:XXL']]`; adds first, then removes stale size labels (`.github/workflows/size-labeler.yml:1`, `.github/workflows/size-labeler.yml:17`, `.github/workflows/size-labeler.yml:33`).
- `semantic-pull-request.yml`: validates PR titles with `amannn/action-semantic-pull-request` on opened/edited/reopened/synchronize; merge-group runs only echo (`.github/workflows/semantic-pull-request.yml:1`, `.github/workflows/semantic-pull-request.yml:18`).
- `stale.yml` (daily `0 3 * * *`): `days-before-issue-stale: 15`, `days-before-issue-close: 3`, labels `no-issue-activity`/`no-pr-activity`, gated by `any-of-labels` including `🌚 invalid`, `🙋‍♂️ question`, `wont-fix`, `💪 enhancement`, `🤔 cant-reproduce`, `🙏 help wanted` (`.github/workflows/stale.yml:7`, `.github/workflows/stale.yml:20`).
- `hotfix-cherry-pick.yml` (PR → `hotfix/**`/`lts/**`): fetches base/head/main, loads the checker from `origin/main`, and runs it with `BASE_SHA/HEAD_SHA/MAIN_REF` (`.github/workflows/hotfix-cherry-pick.yml:1`, `.github/workflows/hotfix-cherry-pick.yml:22`).
- `image-resources.yml` (PR): installs/type-checks/tests `@dify/image-resources`, then `check:images --base "$BASE_SHA"` (`.github/workflows/image-resources.yml:1`, `.github/workflows/image-resources.yml:24`).
- Pyrefly trio (all `contents: read`): `pyrefly-diff.yml` (PR touching `api/**/*.py`; `pyrefly check` on PR vs base via `pyrefly_diagnostics.py`, `diff -u`, artifact `pyrefly_diff`, same-repo inline comment); `pyrefly-diff-comment.yml` (`workflow_run` repost for forks, 65k-char truncation, marker `### Pyrefly Diff`); `pyrefly-type-coverage.yml` + `pyrefly-type-coverage-comment.yml` (same split for `pyrefly report` + `pyrefly_type_coverage.py`, artifact `pyrefly_type_coverage`, marker `### Pyrefly Type Coverage`) (`.github/workflows/pyrefly-diff.yml:1`, `.github/workflows/pyrefly-diff-comment.yml:1`, `.github/workflows/pyrefly-type-coverage.yml:1`, `.github/workflows/pyrefly-type-coverage-comment.yml:1`).

## i18n automation
Covers `trigger-i18n-sync.yml`, `translate-i18n-claude.yml`, `generate-i18n-changes.mjs` (workflow detail; script detail in Helper scripts).

`trigger-i18n-sync.yml` (`push[main]`, paths `web/i18n/locales/en-US/*.json`, `contents: write`): diffs `BASE_SHA` (`github.event.before` or `HEAD~1`) → `HEAD_SHA` for `en-US/<stem>.json` stems, regenerates `/tmp/i18n-changes.json`, and fires `createDispatchEvent(i18n-sync, { changed_files, changes_base64 (≤48000 chars) / regenerate downstream, sync_mode: incremental, base_sha, head_sha })` (`.github/workflows/trigger-i18n-sync.yml:1`, `.github/workflows/trigger-i18n-sync.yml:20`, `.github/workflows/trigger-i18n-sync.yml:43`).

`translate-i18n-claude.yml` (`repository_dispatch[i18n-sync]` + dispatch with `files/languages/mode[incremental|full]`): resolves default targets from `web/i18n/languages.ts` (`supported: true`, minus `en-US`); incremental uses changed en-US files since `HEAD~1`, full requires explicit `files`; invokes `anthropics/claude-code-action` (`--max-turns 120`, tools `Read,Write,Edit,Bash(vp *),Glob,Grep`, no `git`/`gh`/branch work) with a 7-step scoped plan (resolve languages → stay in scope → read change set → `i18n:check` pre-check → add/update/delete keys preserving `{{variable}}`/`${variable}`/HTML tags → `vp fmt` + `i18n:check` verify → stop without committing), then opens/updates a sync PR (`.github/workflows/translate-i18n-claude.yml:1`, `.github/workflows/translate-i18n-claude.yml:22`, `.github/workflows/translate-i18n-claude.yml:91`, `.github/workflows/translate-i18n-claude.yml:125`).

Truncated in source chunk (contents summarized from visible portion, not guessed): `.github/workflows/api-tests.yml` (cut after coverage-merge preamble), `.github/workflows/cli-e2e.yml` (cut mid auth-suite env), `.github/workflows/main-ci.yml` (cut mid CLI finalizer), `.github/workflows/translate-i18n-claude.yml` (cut mid branch-metadata step), `.github/workflows/web-e2e.yml` (cut at file tail).

**Covers:** `.github/CODEOWNERS`, `.github/CODE_OF_CONDUCT.md`, `.github/DISCUSSION_TEMPLATE/general.yml`, `.github/DISCUSSION_TEMPLATE/help.yml`, `.github/DISCUSSION_TEMPLATE/suggestion.yml`, `.github/ISSUE_TEMPLATE/bug_report.yml`, `.github/ISSUE_TEMPLATE/config.yml`, `.github/ISSUE_TEMPLATE/feature_request.yml`, `.github/ISSUE_TEMPLATE/refactor.yml`, `.github/actions/setup-web/action.yml`, `.github/actions/wait-e2e-web-build/action.yml`, `.github/actions/wait-e2e-web-build/download.cjs`, `.github/actions/wait-e2e-web-build/download.test.cjs`, `.github/actions/wait-e2e-web-build/wait.cjs`, `.github/actions/wait-e2e-web-build/wait.test.cjs`, `.github/dependabot.yml`, `.github/labeler.yml`, `.github/linters/.hadolint.yaml`, `.github/linters/.isort.cfg`, `.github/linters/.yaml-lint.yml`, `.github/linters/editorconfig-checker.json`, `.github/pull_request_template.md`, `.github/scripts/check-hotfix-cherry-picks.sh`, `.github/scripts/generate-i18n-changes.mjs`, `.github/scripts/size-labeler.test.cjs`, `.github/workflows/accessibility-e2e.yml`, `.github/workflows/api-tests.yml`, `.github/workflows/autofix.yml`, `.github/workflows/build-push.yml`, `.github/workflows/cli-e2e.yml`, `.github/workflows/cli-edge.yml`, `.github/workflows/cli-release.yml`, `.github/workflows/cli-smoke.yml`, `.github/workflows/cli-tests.yml`, `.github/workflows/db-migration-test.yml`, `.github/workflows/deploy-agent.yml`, `.github/workflows/deploy-dev.yml`, `.github/workflows/deploy-enterprise.yml`, `.github/workflows/deploy-hitl-im-dev.yml`, `.github/workflows/deploy-knowledge.yml`, `.github/workflows/deploy-saas.yml`, `.github/workflows/dify-agent-tests.yml`, `.github/workflows/docker-build.yml`, `.github/workflows/hotfix-cherry-pick.yml`, `.github/workflows/image-resources.yml`, `.github/workflows/labeler.yml`, `.github/workflows/main-ci.yml`, `.github/workflows/post-merge.yml`, `.github/workflows/pyrefly-diff-comment.yml`, `.github/workflows/pyrefly-diff.yml`, `.github/workflows/pyrefly-type-coverage-comment.yml`, `.github/workflows/pyrefly-type-coverage.yml`, `.github/workflows/sandbox-runtime-tests.yml`, `.github/workflows/semantic-pull-request.yml`, `.github/workflows/size-labeler.yml`, `.github/workflows/stale.yml`, `.github/workflows/style.yml`, `.github/workflows/tool-test-sdks.yaml`, `.github/workflows/translate-i18n-claude.yml`, `.github/workflows/trigger-i18n-sync.yml`, `.github/workflows/vdb-tests-full.yml`, `.github/workflows/vdb-tests.yml`, `.github/workflows/web-bundle-size.yml`, `.github/workflows/web-e2e.yml`, `.github/workflows/web-tests.yml`
