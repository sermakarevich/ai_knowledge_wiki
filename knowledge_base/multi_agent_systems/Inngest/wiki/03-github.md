[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** `.github/` holds all repo automation — issue/PR templates, Copilot contributor instructions, and 21 GitHub Actions workflows for CI, E2E, docs, releases, and housekeeping.
## Key points
- `.github/` contains 25 source files: 2 issue templates, 1 PR template, 1 Copilot instructions file, and 21 Actions workflows (`.github:5`).
- The bug-report template applies `labels: bug` and asks for repro steps, `inngest ...` args, stack traces, and `inngest-cli version` / OS info (`.github/ISSUE_TEMPLATE/bug_report.md:6`).
- The feature-request template applies `labels: feature` and asks for problem, desired solution, and alternatives considered (`.github/ISSUE_TEMPLATE/feature_request.md:42`).
- `copilot-instructions.md` (241 lines) defines the Go 1.24+ / pnpm 10.18.2 toolchain, `make dev|test|lint|e2e|gen|protobuf` commands, Go + Tailwind/UI conventions, and team code owners (`.github/copilot-instructions.md:67`).
- The PR template requires Description, Release note (`None.` default), Migration note (`None.` default), and links the PR-guidelines doc (`.github/pull_request_template.md:312`).
- CI is split by path: `go.yaml` (lint, `make gen protobuf` cleanliness, `-race` unit tests on sqlite/postgres) ignores `ui/**`, while `ui.yml`, `dashboard_ui.yml`, `dev_server_ui.yml`, and `components_test.yml` trigger only on `ui/**` paths (`.github/workflows/go.yaml:1040`, `.github/workflows/ui.yml:2047`, `.github/workflows/dashboard_ui.yml:594`, `.github/workflows/dev_server_ui.yml:632`, `.github/workflows/components_test.yml:558`).
- `e2e.yml` (454 lines, truncated in chunk at `.github/workflows/e2e.yml:1015`) runs TS, Go, batch, and API suites against a locally built `inngest-bin dev --no-discovery --no-poll` with `EXPERIMENTAL_KEY_QUEUES_ENABLE`, `TEST_DATABASE`, and postgres-service matrices, uploading logs and Codecov reports (`.github/workflows/e2e.yml:690`).
- Releases form a pipeline: `release-pr.yml` auto-opens `release/next` via git-cliff, `release-tag.yml` tags the merged `chore(release): vX.Y.Z` commit, `release.yml` publishes via GoReleaser + npm + Vercel API docs on `v*` tags, and `prerelease.yml` tags `vX.Y.Z-(alpha|beta|rc).N` from PR comments (`.github/workflows/release-pr.yml:1459`, `.github/workflows/release-tag.yml:1712`, `.github/workflows/release.yml:1793`, `.github/workflows/prerelease.yml:1237`).
---
## Issue and PR templates
Verbatim front matter of the two issue templates:

```md
---
name: Bug report
about: Create a report to help us improve
title: ''
labels: bug
assignees: ''
---
```

```md
---
name: Feature request
about: Suggest an idea for this project
title: ''
labels: feature
assignees: ''
---
```

The bug template body prompts `With X files...`, `Run `inngest ...` with these args`, expected behavior, screenshots/stack dump, `inngest-cli version` / OS / version, and additional context (`.github/ISSUE_TEMPLATE/bug_report.md:18`).

The PR template body is fixed (`.github/pull_request_template.md:312`):

```md
## Description

<!-- What changed? Include screenshots if you modify the UI. -->

## Release note

<!-- User-facing release note. Use "None" if this does not need release notes. -->
None.

## Migration note

<!-- Upgrade, deployment, config, schema, or compatibility notes. Use "None" if none. -->
None.

*[Check our Pull Request Guidelines](https://github.com/inngest/inngest/blob/main/docs/PULL_REQUEST_GUIDELINES.md)*
```

## Contributor instructions (copilot-instructions.md)
241-line guide for Copilot/agents (`.github/copilot-instructions.md:67`). Key verbatim excerpts:

- Stack: `Go Backend`, `TypeScript/Next.js UI`, `Protocol Buffers` via `buf`, SDKs in separate repos; components `Event API`, `Event Stream`, `Runner`, `Queue`, `Executor`, `State Store`, `Database`, `API`, `Dashboard UI`.
- Prerequisites: `Go 1.24+`, `Node.js & pnpm (pnpm@10.18.2)`, `GoReleaser`, `GolangCI-Lint`, `Protocol Buffers & buf`.
- Build/test commands:
  ```bash
  make dev
  go run ./cmd dev --no-discovery
  make test
  go test $(shell go list ./... | grep -v tests) -race -count=1
  make e2e
  ./tests.sh TestNamePattern
  make e2e-golang
  make lint
  ```
- Go standards: module `github.com/inngest/inngest`, table-driven `*_test.go`, layout `cmd/` / `pkg/` / `tests/` / `proto/`; error handling via `fmt.Errorf` with `%w`, no panics except init; UI rules: `ID` not `Id`, `environment` not `workspace`, US English (except legacy `Cancelled`), sentence case, color tokens (`bg-canvasBase`, never `bg-white`).
- Code owners: UI `@anafilipadealmeida @amh4r @djfarrelly @jacobheric`; Execution `@tonyhb @darwin67 @BrunoScheufler @KiKoS0 @jpwilliams`; State `@tonyhb @darwin67 @BrunoScheufler @KiKoS0`; Telemetry `@darwin67 @BrunoScheufler`; Run `@darwin67 @jpwilliams`.

## CI workflows (Go, UI, E2E, npm)
| Workflow | Trigger paths | What it runs |
|---|---|---|
| `go.yaml` (98 lines) | `push main` + `pull_request`, `paths-ignore: ui/**` | golangci-lint v2.13.2; `make gen protobuf` dirty-state check; `gotestsum ... -race -count=1` on sqlite/postgres, Codecov `unit` flags (`.github/workflows/go.yaml:1040`) |
| `components_test.yml` (32 lines) | only `ui/packages/components/**` | `pnpm install --frozen-lockfile`, `pnpm lint`, `pnpm test` in `ui/packages/components`, pnpm 10.18.2 (`.github/workflows/components_test.yml:558`) |
| `dashboard_ui.yml` (35 lines) | only `ui/**` | install, `pnpm type-check`, `pnpm test` in `ui/apps/dashboard` (`.github/workflows/dashboard_ui.yml:594`) |
| `dev_server_ui.yml` (31 lines) | `ui/**` + `pkg/coreapi/**/*.graphql` | install + `pnpm build` in `ui/apps/dev-server-ui` (`.github/workflows/dev_server_ui.yml:632`) |
| `ui.yml` (34 lines) | only `ui/**` | `pnpm audit --audit-level=critical --prod --no-optional --ignore-registry-errors` in `ui` (`.github/workflows/ui.yml:2047`) |
| `e2e.yml` (454 lines) | `push main` + `pull_request`, `paths-ignore: ui/**` | TS / Go / batch / API jobs on `depot-ubuntu-22.04` (`.github/workflows/e2e.yml:690`) |
| `npm_test.yml` (55 lines) | only `npm/**` | install matrix node 18/20 × ubuntu/macos/windows, `npm ci`, `npm run build`, postinstall `bin/inngest version` (`.github/workflows/npm_test.yml:1178`) |
| `security.yaml` (33 lines) | `pull_request` (ignores `ui/**`) + weekly cron `0 0 * * 0` | `securego/gosec@v2.20.0` with `args: "-no-fail -fmt sarif -out results.sarif ./..."`, upload via `codeql-action/upload-sarif` category `gosec` (`.github/workflows/security.yaml:1983`) |

E2E detail (visible portion before truncation, `.github/workflows/e2e.yml:690`):
- `env: GOCOVERDIR: "coverage"`; TS job matrix `experimentalKeyQueues: [false, true]`, Go job adds `database: [sqlite, postgres]` × split index 0–4 (`parallelism: 5`), batch job adds `splitBatchPartition: [false, true]`.
- Each job builds `go build -cover -o ./inngest-bin ./cmd`, starts `nohup ./inngest-bin dev --no-discovery --no-poll [--postgres-uri ...]`, waits via `./scripts/wait-for-healthy.sh "dev server" http://127.0.0.1:8288/health`, then runs `gotestsum` / `gotesplit`.
- Exact env names: `INNGEST_SIGNING_KEY`, `API_URL: http://127.0.0.1:8288`, `SDK_URL: http://127.0.0.1:3000/api/inngest`, `TEST_MODE: true`, `EXPERIMENTAL_KEY_QUEUES_ENABLE`, `TEST_DATABASE`, `EXPERIMENTAL_SPLIT_BATCH_PARTITION_BY_FUNCTION`, `LOG_LEVEL: trace`, `INNGEST_DEV`, `INNGEST_EVENT_KEY`, `DEBUG: "1"`.
- On failure uploads `/tmp/dev-output.txt`; always merges coverage via `go tool covdata percent -i=$GOCOVERDIR` and uploads to Codecov with flags like `ts-e2e,kq-<bool>`, `go-e2e,split-<i>,kq-<bool>,db-<db>`.
- **Truncated in chunk:** `e2e.yml` content after chunk line 1015 (`... (truncated, 4945 more characters)`); the `api:` job matrix and any further jobs were cut, so their contents are not described here.

## Docs, sync, and guardrail workflows
| Workflow | Trigger | Action |
|---|---|---|
| `api_docs.yml` (46 lines) | `push main` + `pull_request` on `Makefile`, `docs/api-docs/**`, `docs/api_v2_examples.json`, `docs/openapi/v3/api/v1/spec.yaml`, `proto/api/v2/**`, `tools/convert-openapi/**` | nix + pnpm 10.18.2 + node from `.tool-versions`, then `make docs` and `pnpm build` in `docs/api-docs` (`.github/workflows/api_docs.yml:332`) |
| `api_docs_deploy.yml` (88 lines) | `workflow_call` (`inputs.environment`) / `workflow_dispatch` (preview/production) | same nix/pnpm gen, then `vercel pull/build/deploy [--prod]` with `secrets.VERCEL_TOKEN` in `docs/api-docs`; reused by `release.yml` with `environment: production` (`.github/workflows/api_docs_deploy.yml:382`) |
| `dispatch_upstream.yml` (18 lines) | `push` to `main` | `peter-evans/repository-dispatch@v3` with `secrets.AUTOMATED_UPSTREAM_TOKEN`, `repository: inngest/monorepo`, `event-type: upstream-inngest` (`.github/workflows/dispatch_upstream.yml:668`) |
| `examples.yml` (17 lines) | `push main` on `examples/**` | `curl -X POST "${{ env.WEBSITE_CLOUDFLARE_DEPLOY_HOOK }}"` with `secrets.WEBSITE_CLOUDFLARE_DEPLOY_HOOK` (`.github/workflows/examples.yml:1019`) |
| `next.yml` (32 lines) | `push` to `main` | force-pushes `main:next` (`git push --force-with-lease origin main:next`) as `gh-actions`, falling back `GH_TOKEN` to `GITHUB_TOKEN` (`.github/workflows/next.yml:1142`) |
| `commits.yml` (24 lines) | `pull_request_target` opened/synchronize/reopened/edited, never checks out PR code | `ytanikin/pr-conventional-commits@1.5.2` with `task_types: '["feat","fix","doc","docs","test","ci","refactor","perf","chore","revert","style","security","cloud","internal","noop"]'` (kept aligned with `cliff.toml`) (`.github/workflows/commits.yml:530`) |
| `client_feature_flags.yml` (52 lines) | `pull_request` on `ui/packages/components/src/SharedContext/clientFeatureFlags.ts` | `actions/github-script@v8` upserts a bot comment tagged `<!-- client-feature-flag-reminder -->` reminding that **SDKs using client-side ID** must be enabled in LaunchDarkly (`.github/workflows/client_feature_flags.yml:474`) |
| `stale-issues.yaml` (23 lines) | cron `30 1 * * 1,5` + manual dispatch | `actions/stale@v10` with `days-before-issue-stale: 60`, `days-before-issue-close: 90`, PR staleness disabled (`-1`) (`.github/workflows/stale-issues.yaml:2020`) |
| `vendor-inngestgo.yml` (132 lines) | hourly cron `23 * * * *` + manual dispatch | resolves `inngest/inngestgo@main` SHA, `go get ...@${UPSTREAM_SHA}` + `make vendor`, commits `go.mod go.sum vendor` to `automated/vendor-inngestgo` as `chore(deps): vendor inngestgo <short_sha>` and opens/updates a PR (`.github/workflows/vendor-inngestgo.yml:2083`) |

## Release workflows
- `release-pr.yml` (249 lines, `Auto-create Release PR`, `.github/workflows/release-pr.yml:1459`): on `main` pushes (ignoring `CHANGELOG.md`), daily cron `17 9 * * *`, dispatch, and `pull_request_target` edits. Uses `GH_TOKEN: secrets.RELEASE_TOKEN`, `orhun/git-cliff-action@v4` with `cliff.toml` to bump version, writes `CHANGELOG.md`, runs `scripts/release/collect-pr-notes`, `build-release-notes`, `render-release-pr-body`, pushes `release/next` (`chore(release): ${RELEASE_TAG}`), creates/updates the PR, and syncs Linear (`linear/linear-release-action@v0`, `continue-on-error: true`).
- `release-tag.yml` (77 lines, `.github/workflows/release-tag.yml:1712`): on merged `release/next` PRs; validates title `^chore\(release\): v[0-9]+\.[0-9]+\.[0-9]+$` and a matching `CHANGELOG.md` entry, then `git tag` + `git push origin "${TAG_NAME}"`.
- `release.yml` (186 lines, `.github/workflows/release.yml:1793`): on `v*` tags. `check-release-type` parses prerelease via `awk -F '-' '{print $2}'`; `goreleaser` job (GoReleaser v6, `release --clean --verbose --release-notes=/tmp/RELEASE_NOTES.md`, Docker Hub login, macOS signing/notary secrets) builds stable notes from `collect-pr-notes` + `build-release-notes` or a minimal `## Prerelease` note; `npm` job publishes (`--tag <prerelease>` for prereleases, `--provenance`); stable releases then call `api_docs_deploy.yml` (`environment: production`) and complete a Linear release.
- `prerelease.yml` (218 lines, `.github/workflows/prerelease.yml:1237`): on `issue_comment`; parses `/tmp/release-notes prerelease-command`, requires `admin|maintain|write` collaborator permission, rejects forks, computes the next `vX.Y.Z-(alpha|beta|rc).N` via `prerelease-version` against existing tags (or uses an explicit version), validates goreleaser snapshot on `dry_run`, otherwise `git tag` + push with `RELEASE_TOKEN` and comments the result.

**Covers:** `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/copilot-instructions.md`, `.github/pull_request_template.md`, `.github/workflows/api_docs.yml`, `.github/workflows/api_docs_deploy.yml`, `.github/workflows/client_feature_flags.yml`, `.github/workflows/commits.yml`, `.github/workflows/components_test.yml`, `.github/workflows/dashboard_ui.yml`, `.github/workflows/dev_server_ui.yml`, `.github/workflows/dispatch_upstream.yml`, `.github/workflows/e2e.yml` (partially — chunk truncated at inner `api:` job), `.github/workflows/examples.yml`, `.github/workflows/go.yaml`, `.github/workflows/next.yml`, `.github/workflows/npm_test.yml`, `.github/workflows/prerelease.yml`, `.github/workflows/release-pr.yml`, `.github/workflows/release-tag.yml`, `.github/workflows/release.yml`, `.github/workflows/security.yaml`, `.github/workflows/stale-issues.yaml`, `.github/workflows/ui.yml`, `.github/workflows/vendor-inngestgo.yml`
