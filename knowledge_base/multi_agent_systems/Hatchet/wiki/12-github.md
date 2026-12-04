[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** `.github/` defines all GitHub-side automation for hatchet-dev/hatchet — issue/PR templates, Dependabot/labeler/stale bots, Copilot-style contributor instructions, and ~30 CI/release workflows that build, test, and publish the engine, SDKs, frontend, and docs.
## Key points
- Issue templates standardize bug reports (`title: "[BUG]"`, `labels: bug`) and feature requests (`title: "[FEAT] "`, `labels: enhancement`), both requiring an AI-disclosure checklist referencing `AI_POLICY.md` (`.github/ISSUE_TEMPLATE/bug_report.md:10-14`, `.github/ISSUE_TEMPLATE/feature_request.md:53-58`).
- `pull_request_template.md` requires `Fixes # (issue)`, a 10-option type-of-change checklist, a Documented/CHANGELOG checklist, and the same AI-disclosure block (`.github/pull_request_template.md:376-391`).
- `dependabot.yml` schedules weekly Monday updates with cooldowns and PR caps for `github-actions` (limit 1), `gomod` (limit 2), and `npm` in `/frontend/app` + `/frontend/docs` (limit 3, skips semver-major) (`.github/dependabot.yml:95-146`).
- `labeler.yml` maps changed paths to labels (`sdk-go`, `sdk-py`, `sdk-ts`, `sdk-ruby`, `vscode-ext`, `github_actions`, `engine`, `dashboard`, `documentation`), and `workflows/labeler.yml` applies it on `pull_request_target` with `sync-labels: true` (`.github/labeler.yml:308-365`, `.github/workflows/labeler.yml:1988-2004`).
- `close-unaccepted-prs.yml` auto-closes non-maintainer, non-draft, non-bot PRs opened after `2026-08-01T00:00:00Z` unless linked via closing keywords to an `accepted`-labeled, assignee-matched issue, posting a `<!-- close-unaccepted-prs -->` comment first (`.github/workflows/close-unaccepted-prs.yml:1269-1397`).
- `build.yml` builds `frontend`, `api`/`engine`/`admin`/`migrate`/`loadtest` plus `authdisabled`, `lite-*`, and `dashboard-*` Docker images on both `ubuntu-latest` and `hatchet-arm64-2`, ignoring `sdks/**`, `frontend/docs/**`, `frontend/**/generated/**`, `examples/**` (`.github/workflows/build.yml:651-924`).
- `test.yml` runs `generate` (`task generate-all` + `git diff --exit-code`), `unit` (`go test`), `integration` (`-tags integration`), and `e2e`/`e2e-pgmq` (engine+API boot, `go test -tags e2e`) while ignoring SDK/frontend/examples paths (`.github/workflows/test.yml:4322-4596`).
- Release is a three-stage chain: `pre-release.yaml` builds per-arch images and combines multi-arch manifests on `v*` tags, `release.yaml` gates `latest` promotion on a CHANGELOG check via `hack/ci/release-notes-cli.sh`, and `cli-release.yaml` publishes the CLI via GoReleaser only for annotated tags (`.github/workflows/pre-release.yaml:2298-2302`, `.github/workflows/release.yaml:2604-2612`, `.github/workflows/cli-release.yaml:1166-1198`).
---
## Issue and PR templates
Files: `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/pull_request_template.md`.

Bug-report front matter (verbatim):

```
---
name: Bug report
about: Create a report to help us improve
title: "[BUG]"
labels: bug
assignees: ''
---
```

Feature-request front matter (verbatim):

```
---
name: Feature request
about: Suggest an idea for Hatchet
title: "[FEAT] "
labels: enhancement
assignees: ''
---
```

Bug body sections: `**Describe the issue**`, `**Environment**` (`SDK: [e.g. TypeScript v1.2.3]`, `Engine: [Cloud or Self-hosted v1.5.0]`), `**Expected behavior**`, `**Code to Reproduce, Logs, or Screenshots**`, `**Additional context**` (`.github/ISSUE_TEMPLATE/bug_report.md:18-32`). Feature body sections: problem statement, desired solution, alternatives, additional context (`.github/ISSUE_TEMPLATE/feature_request.md:62-72`).

Both templates append the same AI-disclosure block (verbatim):

```
<details id="ai-disclosure">
<summary><b>🤖 AI Disclosure</b></summary>
<!-- In accordance with Hatchet's AI_POLICY.md, LLM usage must be explicitly disclosed. -->
- [ ] _I acknowledge that an LLM was used in the creation of this Issue, in accordance with Hatchet's [AI_POLICY.md](./AI_POLICY.md)._
<!-- Please specify the tooling/model and the extent to which it was used. -->
- **Details**: [e.g. re-creation steps, initial diagnosis]
</details>
```

PR template header links `CONTRIBUTING.md`, requires `Fixes # (issue)`, and offers this type-of-change table:

| Option | Meaning |
|---|---|
| Bug fix | non-breaking fix |
| Documentation change | pure docs |
| New feature | non-breaking functionality |
| Breaking change | breaks existing functionality |
| Refactor | no behaviour change |
| Performance improvement | non-breaking speedup |
| CI | automation pipeline change |
| Chore | non-business-logic change |
| Test changes | add/refactor/improve test |
| This change requires a documentation update | docs follow-up needed |

Checklist items are `Documented (where applicable)` and `Added to CHANGELOG (where applicable)` (`.github/pull_request_template.md:397-400`), plus the PR-scoped AI-disclosure variant (`of this Pull Request`, `Details: [e.g. generating tests, writing docs]`).

## Repo automation: dependabot, labeler, stale, close-unaccepted-prs, auto-merge, commitlint, osv-scanner
Files: `.github/dependabot.yml`, `.github/labeler.yml`, `.github/workflows/labeler.yml`, `.github/workflows/stale.yml`, `.github/workflows/close-unaccepted-prs.yml`, `.github/workflows/auto-merge.yml`, `.github/workflows/commitlint.yml`, `.github/workflows/osv-scanner.yml`.

Dependabot config (verbatim excerpt):

```yaml
updates:
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
      day: "monday"
    cooldown:
      default-days: 30
    open-pull-requests-limit: 1
```

| Ecosystem | Directories | Cooldown | PR limit | Grouping |
|---|---|---|---|---|
| `github-actions` | `/` | `default-days: 30` | 1 | `github-actions: ["*"]` |
| `gomod` | `/` | major 30 / minor 7 / patch 3 days | 2 | `go-modules`, patch+minor only |
| `npm` | `/frontend/app`, `/frontend/docs` | major 30 / minor 7 / patch 3 days | 3 | `npm-deps` (production) + `npm-dev-deps`; ignores `version-update:semver-major` |

The npm-major ignore carries `TODO(gregfurman)` referencing PR #3748 (`.github/dependabot.yml:135-136`).

Labeler mapping (verbatim excerpt):

```yaml
sdk-go:
  - changed-files:
      - any-glob-to-any-file: "sdks/go/**"
engine:
- all:
  - changed-files:
      - any-glob-to-any-file:
          - "cmd/**"
          - "pkg/**"
          - "internal/**"
          - "api/**"
          - "sql/**"
      - all-globs-to-all-files:
        - "!cmd/hatchet-cli/.goreleaser.yml"
```

Full path→label table:

| Label | Paths |
|---|---|
| `sdk-go` / `sdk-py` / `sdk-ts` / `sdk-ruby` | `sdks/<lang>/**` |
| `vscode-ext` | `frontend/vscode-extension/**` |
| `github_actions` | `.github/workflows/**`, `.github/dependabot.yml`, `.github/labeler.yml` |
| `engine` | `cmd/**`, `pkg/**`, `internal/**`, `api/**`, `sql/**` minus `cmd/hatchet-cli/.goreleaser.yml` |
| `dashboard` | `frontend/app/src/**` |
| `documentation` | `README.md`, `AI_POLICY.md`, `CONTRIBUTING.md`, `SECURITY.md`, `frontend/docs/**`, `examples/**` |

`workflows/labeler.yml` runs on `pull_request_target`, skips `dependabot[bot]`, with `sync-labels: true` (`.github/workflows/labeler.yml:1991-2004`).

`stale.yml` runs daily at `0 8 * * *`, marks issues stale after 90 days with label `stale`, closes 5 days later, exempting `accepted` (`.github/workflows/stale.yml:4297-4317`).

`close-unaccepted-prs.yml` triggers on `pull_request_target` (`opened, reopened, edited, synchronize`), daily `0 9 * * *`, and `workflow_dispatch` (`.github/workflows/close-unaccepted-prs.yml:1247-1251`). Key constants (verbatim):

```js
const ACCEPTED_LABEL = 'accepted';
const MARKER = '<!-- close-unaccepted-prs -->';
const CUTOFF = Date.parse('2026-08-01T00:00:00Z');
```

Skip rules in order: created-before-cutoff, draft, bot author, maintainer (`admin`/`maintain`/`write`), PR already labeled `accepted`, or GraphQL `closingIssuesReferences` match on accepted+assignee (`.github/workflows/close-unaccepted-prs.yml:1349-1381`).

`auto-merge.yml` is currently disabled (`if: false` with `TODO(gregfurman)`); when enabled it auto-squash-merges and approves only `semver-minor`/`semver-patch` Dependabot updates (`.github/workflows/auto-merge.yml:618-646`).

`commitlint.yml` validates the PR title (used as squash message) against `@commitlint/config-conventional` via `echo "$PR_TITLE" | npx commitlint` (`.github/workflows/commitlint.yml:1450-1458`).

`osv-scanner.yml` runs `google/osv-scanner-action` reusable workflows (`osv-scanner-reusable.yml` on push, `osv-scanner-reusable-pr.yml` on PR) with `scan-args: -r --skip-git ./` (`.github/workflows/osv-scanner.yml:2276-2293`).

## Contributor instructions
Files: `.github/instructions/analytics.instructions.md` (`applyTo: "**/*.go"`), `.github/instructions/comments.instructions.md` (`applyTo: "**"`).

Analytics: all new features MUST emit analytics; user-initiated low-throughput actions use `Enqueue()`, system/SDK high-throughput paths use `Count()` (`.github/instructions/analytics.instructions.md:157-159`).

Exact signatures (verbatim):

```go
analytics.Enqueue(ctx, resource, action, resourceID, properties)
analytics.Count(ctx, resource, action, props...)
```

| Method | When | Identity | Properties rule |
|---|---|---|---|
| `Enqueue()` | human-triggered, few/min/tenant (tenant CRUD, login, workflow CRUD, tokens, invites, manual cancel/replay) | `TenantIDKey`, `UserIDKey`, `APITokenIDKey` from `ctx` | meaningful UUID `resourceID`; segment fields (`name`, `slug`, `source`); no extra PII; prefer `has_*` booleans |
| `Count()` | hundreds-thousands/sec (event/log/stream ingestion, heartbeats, step-run transitions, cron runs, bulk replays) | tenant from `ctx` | low-cardinality booleans/categories via `analytics.Props()`; `has_` prefix; nils omitted; aggregated 30s with `count` field |

New `Resource` constants are lowercase hyphenated nouns (`task-run`, `webhook-worker`), `Action` constants lowercase verbs (`create`, `cancel`, `replay`); event name is `{resource}:{action}` (`.github/instructions/analytics.instructions.md:249-254`). Implementation lives at `pkg/analytics/analytics.go`, `pkg/analytics/aggregating.go`, `pkg/analytics/posthog/posthog.go`; services access via `s.config.Analytics` (`.github/instructions/analytics.instructions.md:258-264`).

Comments: must explain why/how, never what; remove section banners, name-paraphrasing doc comments, and next-line narration; keep non-obvious rationale, constraint causes, absence reasons, and non-self-evident algorithms (`.github/instructions/comments.instructions.md:288-302`).

## Build, test, and quality workflows
Files: `.github/workflows/build.yml`, `.github/workflows/test.yml`, `.github/workflows/lint.yml`, `.github/workflows/app.yml`, `.github/workflows/docs.yml`, `.github/workflows/load-online-migrate.yml`, `.github/workflows/cli-e2e-tests.yml`.

`build.yml` triggers on PRs ignoring `sdks/**`, `frontend/docs/**`, `frontend/**/generated/**`, `examples/**` (`.github/workflows/build.yml:653-659`). Jobs: `frontend` (pnpm test+build, `frontend.dockerfile`), `api`/`engine`/`admin`/`migrate`+arm variants (`servers.dockerfile --build-arg SERVER_TARGET=<name>`), `authdisabled` (all four targets plus `lite` with `GO_BUILD_TAGS=authdisabled` and dashboard image), `lite-amd`/`lite-arm` and `dashboard-amd`/`dashboard-arm` (multi-image fan-in), `loadtest`+arm (`.github/workflows/build.yml:661-924`).

`test.yml` triggers on `main` pushes and PRs ignoring SDKs/frontend/examples (`.github/workflows/test.yml:4323-4332`). Jobs:

| Job | Runner | Command |
|---|---|---|
| `generate` | `ubicloud-standard-4` | `go run ./cmd/hatchet-migrate`, `task install-dependencies pre-commit-install`, `task generate-all`, then `git diff --exit-code` must be empty |
| `unit` | `ubicloud-standard-8` | `go generate ./...`, `go test $(go list ./... \| grep -v "quickstart") -failfast` |
| `integration` | `ubicloud-standard-8` | `go test -tags integration ... -failfast` after migrate + `task generate-certs` |
| `e2e` / `e2e-pgmq` | `ubicloud-standard-8`, 30 min | boot engine+API, `go test -tags e2e ./... -p 1 -failfast` |

`lint.yml` (`lint all`, on PR) runs Go 1.26 setup plus `pre-commit/action` with `extra_args: '--all-files'` (`.github/workflows/lint.yml:2009-2027`).

`app.yml` (`frontend / app`, on PR touching `frontend/app/**` or `frontend/docs/**`) runs `lint` (`npm run lint:check`), `test` (`pnpm run test:unit`), `build` (`npm run build` after `frontend/snippets/generate.py`), and `cypress` e2e (postgres+rabbitmq via compose, `seed-cypress`, `start-api.sh`/`start-engine.sh`, `wait-for-http.sh`, Vite on `app.localtest.me:5173`) with Node 24 / pnpm 10.16.1 / Python 3.14 (`.github/workflows/app.yml:431-608`).

`docs.yml` (`frontend / docs`, on PR touching `frontend/docs/**`) runs `lint`, `search-quality` (`pnpm run generate-llms`, `pnpm run test-search`), and `build` plus a `linkinator-action` broken-link crawl of `http://localhost:3000` (`.github/workflows/docs.yml:1464-1572`).

`load-online-migrate.yml` models deploy order (base engine on base schema → branch migrations online → branch engine). It checks out with `fetch-depth: 2`, resolves `BASE_SHA` from PR base or `HEAD^1`, builds base + branch binaries, and runs `hack/ci/load-online-migrate.sh` with `SERVER_MSGQUEUE_KIND: postgres`; failure posts a non-blocking PR comment (`.github/workflows/load-online-migrate.yml:2049-2182`).

`cli-e2e-tests.yml` triggers on CLI paths (`cmd/hatchet-cli/cli/**`) and `v*` tags/`main`; it builds the CLI with `-ldflags .../cli.Version=${CLI_VERSION}`, starts `hatchet server start --profile local`, and runs `go test -tags e2e_cli -run TestQuickstartTemplates` plus `Test(Runs|Workflows|Worker|RateLimits|Scheduled|Cron|Webhooks)` (`.github/workflows/cli-e2e-tests.yml:928-1060`).

## SDK and engine-compatibility workflows
Files: `.github/workflows/sdk-go.yml`, `.github/workflows/sdk-python.yml`, `.github/workflows/sdk-ruby.yml`, `.github/workflows/sdk-typescript.yml`, `.github/workflows/sdk-typescript-manual-publish.yml`, `.github/workflows/sdk-*-old-engine-new-sdk.yml`, `.github/workflows/e2e-image.yml`.

Path triggers: each `sdk-<lang>.yml` runs on PRs touching `.github/**`, `api/**`, `api-contracts/**`, `internal/**`, `pkg/**`, `sdks/<lang>/**`, plus `main` pushes on its SDK path (e.g. `.github/workflows/sdk-python.yml:2959-2971`).

| Workflow | Lint | Test matrix | Freshness gate |
|---|---|---|---|
| `sdk-go.yml` | — (compile only) | compiles every `examples/**/go.mod` and bare `main.go` dirs | none |
| `sdk-python.yml` | Black, MyPy, Ruff, Pydoclint on Py 3.10–3.14 | pytest sharded `-n 12`, `concurrency-in-memory-index` × `dag-operator` matrix, wheel install check | `generate.sh` bindings must be clean under `hatchet_sdk/contracts`, `hatchet_sdk/clients/rest` |
| `sdk-ruby.yml` | RuboCop, `rbs -I sig validate`, `gem build` | rspec unit (`~integration`) + `spec/integration/` + examples `worker.rb` e2e on Ruby 3.2 (PR) / 3.2–3.3 (main) | `generate.sh` bindings under `lib/hatchet/contracts`, `lib/hatchet/clients/rest` |
| `sdk-typescript.yml` | pnpm+bun matrix (`lint:check`, `tsc`, `check:edge`, `check:core`, `check:exports`) | `test:unit` + `test:e2e` on both package managers; e2e seeds `tenant_entitlement.durable_streams=TRUE` | `generate-api` + `generate-protoc.sh` + `generate-protoc-es.sh` under `src/protoc`, `src/protoc-es`, `src/clients/rest/generated`; protoc must be exactly `libprotoc 29.6` |

`*-old-engine-new-sdk.yml` (python, ruby, typescript, all `workflow_dispatch`-only) check out release tags, pick the latest `vX.Y.Z` tag, boot release `hatchet-migrate/admin/engine/api` images via `docker-compose.release.yml`, and run the current SDK tests with `HATCHET_CLIENT_TLS_STRATEGY: none` under a `HATCHET_CLIENT_NAMESPACE=old-engine-new-sdk-*` (`.github/workflows/sdk-python-old-engine-new-sdk.yml:2854-2922`).

Each SDK `publish` job runs only on `refs/heads/main` after lint+test and mints a per-SDK GitHub release (`py/`, `rb/`, `ts/` tags) only when the registry version changed (PyPI check, `Hatchet::VERSION` vs `gem info`, npm alpha-tag branch) (`.github/workflows/sdk-python.yml:3165-3219`, `.github/workflows/sdk-ruby.yml:3659-3723`, `.github/workflows/sdk-typescript-manual-publish.yml:3737-3801`).

`e2e-image.yml` pushes `ghcr.io/hatchet-dev/hatchet/hatchet-e2e-{go,python,typescript,ruby}:{sha,main}` from `build/package/e2e-*.dockerfile` on every `main` push touching any SDK (`.github/workflows/e2e-image.yml:1578-1660`).

## Release, docs-regeneration, and extension workflows
Files: `.github/workflows/pre-release.yaml`, `.github/workflows/release.yaml`, `.github/workflows/cli-release.yaml`, `.github/workflows/gen-examples.yml`, `.github/workflows/gen-sdk-docs.yml`, `.github/workflows/openvsx-release.yml`, `.github/workflows/vscode-extension-ci.yml`, `.github/workflows/vscode-release.yml`.

`pre-release.yaml` (`Create prerelease w/ binaries and static assets`, on `v*` tags) builds per-service (`api`, `admin`, plus engine/migrate/lite/dashboard/loadtest in the full file) `*-amd64` (ubuntu-latest) and `*-arm64` (`hatchet-arm64-2`) images from `servers.dockerfile --build-arg SERVER_TARGET=<svc> --build-arg VERSION=<tag>` (plus `authdisabled` `-dev` variants), pushes each, then combines them with `docker manifest create/push` (`.github/workflows/pre-release.yaml:2304-2381`).

`release.yaml` (on `released` + `workflow_dispatch{tag}`) first `verify`s the tag: `should_publish=true` only for strict `vX.Y.Z` tags with non-empty `hack/ci/release-notes-cli.sh` output (CLI-only tags skip); then `load` runs `go test -tags load` over a `migrate-strategy × rabbitmq-enabled × pg-version × optimistic-scheduling` matrix, and `push-hatchet-server` re-tags every per-arch image as `:latest` (`.github/workflows/release.yaml:2586-2762`).

`cli-release.yaml` (`Release Hatchet CLI`, on `v*` minus `v*-alpha*` + dispatch) has `verify` (annotated-tag check via `git cat-file -t`, previous tag via `gh release view`), `generate-changelog` (git-cliff `PREV_TAG..GITHUB_TAG` + `release-notes-cli.sh`), and `release-cli` (GoReleaser v2 in `cmd/hatchet-cli`, macOS sign via quill, SBOM via syft, Homebrew token) producing a `--draft` release (`.github/workflows/cli-release.yaml:1064-1239`).

`gen-examples.yml` (on `main` pushes) runs `task install-dependencies pre-commit-install` + `task generate-docs -v`, fails if any change falls outside `examples/` (or changelog), then opens a `regenerate-examples-<sha>` PR labeled `autogenerated-docs`, closing older ones and requesting review from the triggering author (`.github/workflows/gen-examples.yml:1697-1778`).

`gen-sdk-docs.yml` (on `main` pushes touching `sdks/**`/`pkg/worker/**` + dispatch) detects changed SDKs by diff (`python/typescript/go/ruby` outputs, with `pkg/worker/` also triggering Go), runs `task generate-sdk-docs-<lang>`, fails on changes outside `frontend/docs/content/docs/reference/`, `sdks/*/docs/`, SDK READMEs, or `sdks/go/hatchet.go`, then opens an auto-merge-attempted `regenerate-sdk-docs-<sha>` PR labeled `autogenerated-sdk-docs` (`.github/workflows/gen-sdk-docs.yml:1847-1983`).

Extension jobs: `vscode-extension-ci.yml` (PR on `frontend/vscode-extension/**`) runs `typecheck`, `test`, `build:prod`, `package`; `vscode-release.yml` and `openvsx-release.yml` (both on `main` pushes touching `frontend/vscode-extension/package.json`) package `hatchet-<VERSION>.vsix` and publish to the VS Code Marketplace (`VSCE_PAT`) and Open VSX (`OPEN_VSX_REGISTRY_TOKEN`, publisher rewritten to `hatchet-dev`) respectively (`.github/workflows/vscode-extension-ci.yml:4689-4742`, `.github/workflows/vscode-release.yml:4759-4813`, `.github/workflows/openvsx-release.yml:2187-2258`).

Truncated in source chunk: `.github/workflows/pre-release.yaml` (cut at ~line 2568, `43456 more characters`), `.github/workflows/sdk-typescript.yml` publish job (cut at line 4290, `1782 more characters`), and `.github/workflows/test.yml` `e2e-pgmq` tail (cut at line 4667, `11308 more characters`); contents beyond the cut are not described here.

**Covers:** `.github/ISSUE_TEMPLATE/`, `.github/dependabot.yml`, `.github/labeler.yml`, `.github/pull_request_template.md`, `.github/instructions/`, `.github/workflows/app.yml`, `auto-merge.yml`, `build.yml`, `cli-e2e-tests.yml`, `cli-release.yaml`, `close-unaccepted-prs.yml`, `commitlint.yml`, `docs.yml`, `e2e-image.yml`, `gen-examples.yml`, `gen-sdk-docs.yml`, `labeler.yml`, `lint.yml`, `load-online-migrate.yml`, `openvsx-release.yml`, `osv-scanner.yml`, `pre-release.yaml` (truncated), `release.yaml`, `sdk-go.yml`, `sdk-python-old-engine-new-sdk.yml`, `sdk-python.yml`, `sdk-ruby-old-engine-new-sdk.yml`, `sdk-ruby.yml`, `sdk-typescript-manual-publish.yml`, `sdk-typescript-old-engine-new-sdk.yml`, `sdk-typescript.yml` (publish tail truncated), `stale.yml`, `test.yml` (tail truncated), `vscode-extension-ci.yml`, `vscode-release.yml`
