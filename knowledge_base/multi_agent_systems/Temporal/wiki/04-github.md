[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github/` component is the repo's CI/automation layer — lint configs, code ownership, issue/PR templates, reusable composite actions, a Go Docker-build helper, and the GitHub Actions workflows that build, test, lint, review, and release Temporal.
## Key points
- Coverage enforcement is configured in `.github/.codecov.yml`, which ignores generated/API/tooling paths (`**/*_gen.go`, `**/*_mock.go`, `**/*.pb.go`, `api`, `cmd`, `common/testing`, `tests`, `tools`) and disables PR comments, GitHub checks, and project/patch status (`.github/.codecov.yml:10-31`).
- Go linting is pinned by `.github/.golangci.yml` (`version: "2"`) with formatters `gci` + `goimports` and 11 enabled linters (`errcheck`, `importas`, `depguard`, `revive`, `staticcheck`, `govet`, `forbidigo`, `exhaustive`, `godox`, `iotamixing`, `testifylint`), plus scoped `forbidigo` bans on `time.Sleep`, `panic`, `time.Now`, Cassandra `Unix*` variants, `context.Background()`, testify `Eventually*`/`assert.*`, and `ActiveInCluster` (`.github/.golangci.yml:37-90`).
- Review routing defaults to `* @temporalio/server @temporalio/cgs @temporalio/nexus` in `.github/CODEOWNERS`, with path-scoped owners for CHASM (`/chasm/*` → `@temporalio/oss-foundations`), matching (`/service/matching/` → `@temporalio/oss-matching`), replication/NDC (`/service/history/ndc/`, `/service/history/replication/` → `@temporalio/cgs`), and Nexus areas (`.github/CODEOWNERS:322-416`).
- Contributor intake is templated: `bug_report.md` labels new bugs `potential-bug` with Expected/Actual/Repro/Specifications sections, `feature_request.md` labels requests `enhancement`, and `PULL_REQUEST_TEMPLATE.md` requires What changed / Why / How tested (built, run locally, existing/new unit/functional tests) / Potential risks (`.github/ISSUE_TEMPLATE/bug_report.md:435-460`, `.github/ISSUE_TEMPLATE/feature_request.md:463-485`, `.github/PULL_REQUEST_TEMPLATE.md:490-504`).
- Reusable composite actions factor out CI plumbing: `build-binaries` (GoReleaser build/release), `build-docker-images` (tagging, binary layout, CLI download, `docker buildx bake server admin-tools`), `docker-compose-start`/`healthy`/`stop`, `get-job-id` (GitHub Jobs API + `jq` with runner-name disambiguation and 6 retries), `post-test-reporting` (junit gate, summaries, Codecov, artifact uploads), `prepare-go` (setup-go + module/tool/build caches + `go mod download` retry), and `upload-artifact-with-retry` (3 upload attempts) (`.github/actions/build-binaries/action.yml:531-589`, `.github/actions/build-docker-images/action.yml:594-771`, `.github/actions/get-job-id/action.yml:1465-1539`, `.github/actions/post-test-reporting/action.yml:1543-1679`, `.github/actions/prepare-go/action.yml:1683-1765`, `.github/actions/upload-artifact-with-retry/action.yml:1769-1839`).
- The main test orchestrator `.github/workflows/run-tests.yml` (`name: All Tests`, on `pull_request` + pushes to `main`/`cloud/*`/`feature/*`/`release/*`) computes an abridged-vs-full matrix in `test-setup` (full on push, `test-all-dbs` label, or `common/persistence/`|`schema/` diffs; otherwise smoke tests on extended DBs), pre-builds caches, then runs `unit-test`, `leak-test`, `integration-test`, and sharded functional jobs (`SHARD_COUNT: 5`) (`.github/workflows/run-tests.yml:3841-4042`, `.github/workflows/run-tests.yml:3859-3868`).
- Release automation builds per-arch binaries and promotes images without rebuilding: `build-and-publish.yml` builds `amd64`/`arm64` binaries then pushes Docker images only for `main`/`cloud/`/`release/` (feature branches build only); `promote-docker-image.yml` validates `source-tag` (`sha-*`|`sha256:`) and `target-tags` (semver|`latest`) then `crane copy`s `temporaliotest/<image>:<source>` to `temporalio/<image>:<tag>`; `release.yml` runs GoReleaser on `released` events with `snapshot: false, release: true` (`.github/workflows/build-and-publish.yml:2144-2251`, `.github/workflows/promote-docker-image.yml:3480-3604`, `.github/workflows/release.yml:3638-3664`).
- Truncated in the source chunk and not fully verifiable here: `.github/actions/build-docker-images/scripts/main.go` (638 lines, body cut at chunk line 1183) and the tail of `.github/workflows/run-tests.yml` (587 lines, body cut at chunk line 4171 after the `integration-test` env block).

---
## Lint, format, and coverage config
`.github/.golangci.yml` (255 lines), `.github/.codecov.yml` (24 lines), `.github/.yamlfmt` (19 lines), `.github/actionlint-matcher.json` (18 lines), `.github/mise.toml` (3 lines).

Verbatim head of the lint config (`.github/.golangci.yml:37-57`):
```
version: "2"

formatters:
  enable:
    - gci
    - goimports

linters:
  default: none
  enable:
    - errcheck
    - importas
    - depguard
    - revive
    - staticcheck
    - govet
    - forbidigo
    - exhaustive
    - godox
    - iotamixing
    - testifylint
```

Key `forbidigo` bans with messages (`.github/.golangci.yml:69-90`):

| Pattern | Message (verbatim, abbreviated) |
|---|---|
| `time.Sleep` | "Please use await.Require / s.Await unless there's no better option" |
| `^panic$` | "Please avoid using panic in application code" |
| `time\.Now` | "Using time.Now is not allowed in chasm/lib package (non-test files), use ctx.Now(component) instead" |
| `^Unix$` / `^UnixMilli$` / `^UnixNano$` | "Do not use … for Cassandra timestamps … Use p.UnixMilliseconds() …" |
| `context\.Background\(\)` | "Avoid context.Background() in tests; use t.Context() …" |
| `(Eventually\|Eventuallyf\|EventuallyWithT\|EventuallyWithTf)` | "Use await.Require / s.Await … instead of testify Eventually helpers" |
| `assert\.\w+` | "Use require.X / protorequire.X instead of assert.X …" |
| `\bActiveInCluster\b` | "ActiveInCluster is not businessID-aware … use ns.ActiveClusterName(routingKey) instead …" |

Scoping is done via `exclusions.rules`, e.g. `time.Sleep` is only exempted outside `_test.go|tests/.+.go` paths, `time.Now` outside `chasm/lib/.*.go`, and `panic` is allowed in `_test.go|tests/.+.go|common/testing/` (`.github/.golangci.yml:208-238`). `revive` runs with `severity: error`, `confidence: 0.8`, `enable-all-rules: true` and 20+ disabled rules (`add-constant`, `line-length-limit`, `function-length`, …), with `cognitive-complexity`/`cyclomatic` capped at `25` and `function-result-limit` at `5` (`.github/.golangci.yml:120-202`). Linter `run.timeout` is `10m` with `modules-download-mode: readonly`, and `issues.max-issues-per-linter`/`max-same-issues` are both `0` (`.github/.golangci.yml:280-290`).

Coverage config verbatim (`.github/.codecov.yml:10-31`):
```
ignore:
  - "**/*_gen.go"
  - "**/*_mock.go"
  - "**/*.pb.go"
  - "**/pb.mock.go"
  - "api"
  - "cmd"
  - "common/testing"
  - "tests"
  - "tools"
comment: false
github_checks: false
coverage:
  status:
    project: off
    patch: off
```

`.github/.yamlfmt` sets `gitignore_excludes: true`, excludes Go-template YAML (`common/config/config_template_embedded.yaml`, `config/docker.yaml`, `docker/config_template.yaml`), and forces `retain_line_breaks: true`, `scan_folded_as_literal: true`, `force_quote_style: double` (`.github/.yamlfmt:296-314`). `.github/mise.toml` pins `protoc = "23.4"` (`.github/mise.toml:1985-1987`).

## Ownership, templates, and contributor guidance
`.github/CODEOWNERS` (112 lines), `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/copilot-instructions.md` (137 lines).

Default ownership (`.github/CODEOWNERS:322`):
```
*                @temporalio/server @temporalio/cgs @temporalio/nexus
```
Selected scoped rules (`.github/CODEOWNERS:326-419`): `/chasm/*` → `@temporalio/oss-foundations`; `/chasm/lib/activity/`, `/chasm/lib/scheduler/` → `@temporalio/act`; `/client/matching/`, `/common/taskqueue/`, `/common/worker_versioning/`, `/common/tqid/`, `/service/matching/` → `@temporalio/oss-matching`; `/service/history/ndc/`, `/service/history/replication/`, `/service/worker/migration/`, `/service/worker/replicator/`, `/proto/internal/temporal/server/api/replication/` → `@temporalio/cgs`; `/service/frontend/nexus_*`, `/common/nexus/` → `@temporalio/nexus`; generated files (`*.pb.go`, `*.pb.mock.go`, `*_mock.go`, `*_gen.go`, `*.gen.go`) → `@temporalio/server @temporalio/cgs @temporalio/nexus`; `/tests/testcore/shard_salt.txt` has no owner so CI can update it automatically.

PR template checklist verbatim (`.github/PULL_REQUEST_TEMPLATE.md:496-504`):
```
## How did you test it?
- [ ] built
- [ ] run locally and tested manually
- [ ] covered by existing tests
- [ ] added new unit test(s)
- [ ] added new functional test(s)
```

`.github/copilot-instructions.md` encodes 10 rule groups (structural simplicity first, then Go conventions, testing reliability, inline-code preference, error handling, codebase consistency, comments, API/proto design, concurrency safety, review style) (`.github/copilot-instructions.md:1843-1847`). Review findings must use the `<details><summary><strong>SEVERITY</strong> — …</summary>…</details>` + `**Suggestion:**` format with severities `nit`/`small`/`med`/`high` (`.github/copilot-instructions.md:1948-1976`).

## Reusable composite actions
### build-binaries
`.github/actions/build-binaries/action.yml` (58 lines): `name: Build Binaries`, GoReleaser `v2.13.1` via `goreleaser/goreleaser-action` (`.github/actions/build-binaries/action.yml:531-564`).

| Input | Default | Effect |
|---|---|---|
| `snapshot` | `"true"` | `release … --snapshot --skip=publish` vs plain release |
| `single-arch` | `""` | empty → all arches; else `build --snapshot --single-target` with `GOOS: linux`, `GOARCH: <single-arch>` |
| `release` | `"false"` | `true` → `release` command; `false` → `build` command |

### build-docker-images (+ Go helper)
`.github/actions/build-docker-images/action.yml` (178 lines): requires `build-binaries` output first; builds `docker-build-helper` from `scripts/`, then `set-image-tags` → `organize-binaries` → `download-cli` → version extraction → QEMU/Buildx → `docker buildx bake -f docker/docker-bake.hcl server admin-tools`, with a 3-attempt `timeout 1200` retry loop on push (`.github/actions/build-docker-images/action.yml:644-771`).

| Input | Default |
|---|---|
| `push` | `"false"` |
| `tag-latest` | `"false"` |
| `platform` | `""` (e.g. `linux/amd64`) |
| `load` | `"false"` (local daemon; amd64 runner only) |
| `cli-version` | `""` (helper default applies) |
| `alpine-tag` | `""` |
| `dockerhub-username` / `dockerhub-token` | `""` |

Outputs: `branch-tag` (`branch-main`, `branch-release-v1.30.0`), `sha-tag` (`sha-abc1234`), `sha-full-tag` (`.github/actions/build-docker-images/action.yml:633-642`).

The helper `.github/actions/build-docker-images/scripts/main.go` (638 lines) dispatches `set-image-tags | organize-binaries | download-cli | extract-binary-version <binary-name> <output-name>` with `defaultCliVersion = "1.9.1"` and `validArchs = ["amd64", "arm64"]`; `setImageTags` strips `refs/heads/`|`refs/tags/`, sanitizes to `[a-zA-Z0-9._-]` (dashes collapsed, lowercased, 128-char cap, `branch-` prefix) and emits `tag`, `sha` (7-char), `sha-full`, `git-sha`; `organizeBinaries` maps `amd64→amd64_v1`, `arm64→arm64_v8.0`, stages `temporal-server` + `temporal-cassandra-tool`/`temporal-sql-tool`/`temporal-elasticsearch-tool`/`tdbg` into `docker/build/<arch>/` plus `schema/` into `docker/build/temporal/schema` (`.github/actions/build-docker-images/scripts/main.go:795-808`, `870-937`, `940-1017`). **Note:** the chunk truncates this file at chunk line 1183 (mid-`downloadCLIForArch`), so download/extract/validate helpers past that point are not verifiable here. Its test file `main_test.go` covers `parseTemporalVersion` (`temporal version 1.29.0` → `1.29.0`, CLI `(Server …, UI …)` suffixes, `-DEV`/pre-release forms, empty/garbage → error) (`.github/actions/build-docker-images/scripts/main_test.go:1195-1267`).

### docker-compose-start / healthy / stop
`docker-compose-healthy` (28 lines) waits via `docker compose -f "$COMPOSE_FILE" up --wait` and no-ops on empty `SERVICES` (`.github/actions/docker-compose-healthy/action.yml:1286-1299`). `docker-compose-start` (132 lines) restores/loads an image cache, pulls with `nick-fields/retry` (`attempts: "5"`, `delay_seconds: "5"`, `timeout_minutes: "1"`), `up -d $FLAGS $SERVICES`, then saves `images.tar` keyed `docker-<OS><ARCH>-<compose-hash>-<services-hash>` (`.github/actions/docker-compose-start/action.yml:1307-1435`). `docker-compose-stop` (22 lines) runs `docker compose -f "$COMPOSE_FILE" down $FLAGS` (`.github/actions/docker-compose-stop/action.yml:1440-1461`).

### get-job-id, post-test-reporting, prepare-go, upload-artifact-with-retry
`get-job-id` (74 lines) resolves a numeric job ID from `job_name` + `run_id` via the Jobs API (`.../actions/runs/${RUN_ID}/jobs?per_page=100`), preferring `(name, runner_name)` then falling back to name-only, 6 attempts × 5s (`.github/actions/get-job-id/action.yml:1465-1539`). `post-test-reporting` (136 lines) takes required `artifact_name_suffix` + `job_name` (optional `codecov_flag`, `debug_log_path`); it prints the memory snapshot, generates a crash report on failure (`CRASH_REPORT_NAME="$GITHUB_JOB" make report-test-crash`), fails when no `junit.*.xml` exists, writes `test-summary.md` to `$GITHUB_STEP_SUMMARY`, uploads coverage + test results to Codecov, and uploads `junit-xml--…`, `test-summary-json--…`, `debug-logs--…` (14d), `test-cluster-events--…` (14d), `memory-diagnostics--…` artifacts (`.github/actions/post-test-reporting/action.yml:1544-1679`). `prepare-go` (82 lines) runs `setup-go` with `cache: false` (own caching), resolves `GOCACHE`/`GOMODCACHE`, restores dep/tool/build caches keyed on `go.mod`/`go.sum`/`Makefile`/`COMMIT`, and retries `go mod download` 3× (`.github/actions/prepare-go/action.yml:1683-1765`). `upload-artifact-with-retry` (70 lines) wraps `actions/upload-artifact` with `sleep 5` then `sleep 15` retries, `overwrite: true` on retries (`.github/actions/upload-artifact-with-retry/action.yml:1793-1839`).

## Build, test, and lint workflows
`build-and-publish.yml` (108 lines, on push to `main`, `cloud/*`, `feature/*`, `release/*`): matrix `arch: [amd64, arm64]` builds binaries via `build-binaries(single-arch)`, uploads `dist/*_linux_*` (1-day retention); `build-and-push-docker` pushes only for `main`/`cloud/`/`release/` with `tag-latest` iff `main`; `build-docker-feature` builds without pushing for `feature/` (`.github/workflows/build-and-publish.yml:2146-2251`). `docker-build-manual.yml` (124 lines, `workflow_dispatch` with `cli-version`, `alpine-tag`, `push`, `tag-latest`) mirrors the same two-stage shape and appends a `### Docker Images Built` step summary (`temporaliotest/server|admin-tools:<sha|sha-full|branch>`) (`.github/workflows/docker-build-manual.yml:2706-2826`).

`run-tests.yml` (587 lines, `name: All Tests`): env pins `COMMIT` to the PR head SHA (not the merge commit), `DOCKER_COMPOSE_FILE: ./develop/github/docker-compose.yml`, `TEMPORAL_AWAIT_ATTEMPT_TIMEOUT: 15s`, `MAX_TEST_ATTEMPTS: 3`, `SHARD_COUNT: 5` (`.github/workflows/run-tests.yml:3859-3868`). `test-setup` emits `job_matrix` + `full_test_reason` via `yq`/`jq` over 8 DB configs (`cass_es`, `cass_es8`, `cass_os2`, `cass_os3`, `sqlite`, `mysql8`, `postgres12`, `postgres12_pgx`, with `cass_es` + `postgres12` marked `required`) × 4 job types (`functest` sharded×5 at `35m`/`40`, `smoke` 5m/10 filtered to `TestActivityTestSuite|TestSignalWorkflowTestSuite|TestWorkflowTestSuite`, `ndc` 10m/15, `xdc` 30m/35) (`.github/workflows/run-tests.yml:3907-4042`). `pre-build` warms Go caches (`make pre-build-functional-test-coverage`); `misc-checks` cross-compiles (`GOOS=windows GOARCH=amd64`, `GOOS=darwin GOARCH=arm64`, `make clean-bins ci-build-misc`); `unit-test` runs `./develop/github/monitor_test.sh make unit-test-coverage`; `leak-test` runs `make leak-test` with `LEAK_GC_SETTLE_TIMEOUT: 30s` (`.github/workflows/run-tests.yml:4043-4164`). **Note:** the chunk truncates this workflow at chunk line 4171 inside `integration-test` (`CONTAINERS: cassandra mysql postgresql elasticsearch`), so remaining jobs are not verifiable here.

`run-single-test.yml` (168 lines, `workflow_dispatch`, `run-name: <test_name><test_dbs>`): inputs `commit!`, `run_functional_test` (bool, default `true`), `unit_test_directory` (`./temporal`), `n_runs` (default 1), `test_name!`, `timeout_minutes` (default 120), `test_runner` (16GB vs 64GB choice), `test_dbs` (default `'["sqlite"]'`); functional matrix spans `cass_es|cass_es8|cass_os2|cass_os3|sqlite|mysql8|postgres12|postgres12_pgx` with per-DB `persistence_type`/`persistence_driver`/`containers` (`.github/workflows/run-single-test.yml:3669-3795`).

`linters.yml` (206 lines, on `pull_request`): jobs `lint-actions` (`make lint-actions` with `actionlint` + `.github/actionlint-matcher.json`), `lint-protos`/`lint-api` (`make lint-protos|lint-api` with `protoc` via `mise`), `lint-workflows` (`make workflowcheck`), `nilaway` (`make lint-nilaway`), `fmt` (`make fmt` + dirty check), `parallelize-tests` (+ dirty check), `golangci` (`make GOLANGCI_LINT_FIX=false GOLANGCI_LINT_BASE_REV=HEAD~ lint-code` + dirty check), gated by `linters-succeed` (`.github/workflows/linters.yml:3098-3304`). `govulncheck.yml` (17 lines, on PR) delegates to `temporalio/public-actions/golang/govulncheck@main` (`.github/workflows/govulncheck.yml:3078-3094`). `features-integration.yml` (155 lines, on PR + `main` pushes) builds one `linux/amd64` image, saves `temporal-server.tar`/`temporal-admin-tools.tar` + `image_tag` + compose file as `temporal-server-docker` (7d), then fans out to `temporalio/features` reusable workflows (typescript/go/go-chasm-scheduler/python/java/dotnet/ruby) plus a `Tests Status` gate (`.github/workflows/features-integration.yml:2831-2985`).

## Review, PR hygiene, dependency, and release workflows
`claude-review-teams.yml` (268 lines, `pull_request_target` on opened/reopened/ready_for_review/labeled, `REVIEW_TEAMS: "nexus act oss-matching"`, opt-in `request-claude-review` / opt-out `skip-claude-review`): `check-review-eligibility` mints a least-privilege app token (`members:read`, `pull-requests:read`, `issues:read`), requires active `temporalio` org membership + repo write for the author/labeler, honors skip labels, then checks team membership; `review` checks out base + `pr-head/` and calls `anthropics/claude-code-action@v1` with `.claude/skills/review/SKILL.md` (`.github/workflows/claude-review-teams.yml:2431-2698`). `check-pr-placeholders.yml` (60 lines) fails PRs whose body still contains `_…_` placeholder lines or empty `## What changed?` / `## Why?` / `## How did you test it?` sections (`.github/workflows/check-pr-placeholders.yml:2256-2315`). `check-release-dependencies.yml` (30 lines, PRs to `main`/`release/**`/`cloud/**`) runs `go run ./cmd/tools/check-dependencies --base-branch "<base.ref>"` (`.github/workflows/check-release-dependencies.yml:2320-2349`).

Promotion/release: `promote-docker-image.yml` (124 lines, `workflow_call` with `image-name!`, `source-tag!`, `target-tags!` + Docker Hub secrets) validates `source-tag` against `/^sha-[a-f0-9]{7,}$|^sha256:[a-f0-9]{64}$/` and each target against `/^(\d+\.)*\d+$|^latest$/`, then `crane copy temporaliotest/<image>:<source> temporalio/<image>:<tag>`; thin wrappers `promote-server-image.yml` / `promote-admin-tools-image.yml` fix `image-name: server|admin-tools` (`.github/workflows/promote-docker-image.yml:3480-3604`, `.github/workflows/promote-server-image.yml:3608-3634`, `.github/workflows/promote-admin-tools-image.yml:3450-3476`). `trigger-api-release.yml` (158 lines, push to `cloud/**`, serialized per branch) plans via `check-dependencies --mode plan-api-release`, dispatches `create-release.yml` in `temporalio/api`, polls `api-go` for the tag up to 3600s, and notifies `SLACK_RELENG_WEBHOOK` on failure (`.github/workflows/trigger-api-release.yml:4203-4360`). `trigger-version-info-service.yml` (40 lines, on `release published`) dispatches `server-release.yml` with `version` + `release-time` (`.github/workflows/trigger-version-info-service.yml:4365-4404`). `release.yml` (26 lines, on `release released`) rebuilds with `snapshot: false, release: true` (`.github/workflows/release.yml:3638-3664`).

## Scheduled, notification, and housekeeping workflows
`ci-success-report.yml` (73 lines, Tue 17:00 UTC cron + dispatch with `days`/`workflow`/`branch` defaulting `7`/`All Tests`/`main`) runs `go run ./cmd/tools/ci-notify/main.go digest --branch … --workflow … --days … --slack-webhook …` (`.github/workflows/ci-success-report.yml:2354-2426`). `flaky-tests-report.yml` (84 lines, Wed 17:00 UTC cron + dispatch) runs `go run ./cmd/tools/flakereport generate --days … --max-links … --output-dir tools/flakes/out --slack-webhook … --run-id … --ref-name … --sha … --bisect --bisect-days 28` and uploads `tools/flakes/out/*` (30d) (`.github/workflows/flaky-tests-report.yml:2990-3073`). `optimize-test-sharding.yml` (95 lines, daily 07:00 UTC + dispatch) runs `go run ./cmd/tools/optimize-test-sharding -shards 5 -workflow run-tests.yml -artifact-pattern 'junit-xml--*shard*--functional-test' -file tests/testcore/shard_salt.txt -threshold 0.05` and auto-opens/approves/squash-merges the salt-update PR (`.github/workflows/optimize-test-sharding.yml:3352-3446`). `notify-new-go-mod.yml` (39 lines, push to `main`) diffs the push range via `.github/scripts/notify-new-go-mod.sh` (126 lines; skips branch-creation `NULL_SHA`, unreachable force-push bases, and `testdata/`/`vendor/` fixtures) and posts to `SLACK_RELENG_WEBHOOK` when `found == 'true'` (`.github/workflows/notify-new-go-mod.yml:3309-3347`, `.github/scripts/notify-new-go-mod.sh:1992-2117`). `stale.yml` (22 lines, daily cron) marks PRs stale after 120 days without closing (`days-before-close: -1`) via `actions/stale` (`.github/workflows/stale.yml:4177-4198`). `auto-approve-cicd-release-pr.yml` (18 lines, PRs to `cloud/**` by `temporal-cicd[bot]`) runs `gh pr review --approve` (`.github/workflows/auto-approve-cicd-release-pr.yml:2122-2139`).

**Covers:** `.github/.codecov.yml`, `.github/.golangci.yml`, `.github/.yamlfmt`, `.github/CODEOWNERS`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/actionlint-matcher.json`, `.github/actions/`, `.github/copilot-instructions.md`, `.github/mise.toml`, `.github/scripts/`, `.github/workflows/`
