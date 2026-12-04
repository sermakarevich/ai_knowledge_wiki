> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component defines all GitHub-side automation for hatchet-dev/hatchet — issue/PR templates, Dependabot policy, path-based PR labeling, Copilot-style instruction files, and ~30 CI/release workflows that build, test, scan, and publish the engine, dashboard, SDKs, and extensions.
## Key points
- Issue intake is standardized by two templates: `bug_report.md` (title `"[BUG]"`, label `bug`) requiring SDK/engine environment, repro, and an AI-disclosure checkbox, and `feature_request.md` (title `"[FEAT] "`, label `enhancement`) with problem/solution/alternatives sections (04-github.md:6-88).
- Dependency updates are scheduled weekly on Mondays via `dependabot.yml` for three ecosystems — `github-actions` (`open-pull-requests-limit: 1`), `gomod` (limit 2, semver-major/minor/patch cooldowns 30/7/3 days), and `npm` under `/frontend/app` + `/frontend/docs` (limit 3, major updates ignored) (04-github.md:90-146).
- Repository automation maps changed paths to labels in `labeler.yml` (`sdk-go`, `sdk-py`, `sdk-ts`, `sdk-ruby`, `vscode-ext`, `github_actions`, `engine`, `dashboard`, `documentation`) and is enforced by `workflows/labeler.yml` with `sync-labels: true` except for `dependabot[bot]` (04-github.md:305-365, 04-github.md:1985-2004).
- Contributor guidance lives in `instructions/` (`applyTo: "**/*.go"` for analytics, `applyTo: "**"` for comments) plus `pull_request_template.md`, which enforces a `Fixes #` link, change-type checklist, docs/CHANGELOG checklist, and AI disclosure (04-github.md:148-303, 04-github.md:367-426).
- CI is split by area: `app.yml` (frontend lint/unit/build + Cypress e2e against a live API+engine+postgres/rabbitmq stack), `docs.yml` (docs lint/search-quality/build + linkinator), `build.yml` (per-service `servers.dockerfile` builds for api/engine/admin/migrate/lite/dashboard/loadtest on amd64+arm64, including `authdisabled` variants), and `test.yml` (Go generate-diff check, unit, integration, e2e, e2e-pgmq) (04-github.md:428-608, 04-github.md:649-924, 04-github.md:1461-1572, 04-github.md:4319-4668).
- SDK CI is per language with lint + generated-binding freshness checks + live-engine tests: `sdk-go.yml` compiles every Go example; `sdk-python.yml` runs Black/MyPy/Ruff/Pydoclint plus a `concurrency-in-memory-index × dag-operator × python-version` pytest matrix; `sdk-ruby.yml` runs RuboCop/`rbs validate` plus unit/integration/example-worker e2e; `sdk-typescript.yml` runs pnpm/bun lint/tsc/unit/e2e plus `libprotoc 29.6` and OpenAPI/protobuf freshness gates (04-github.md:2764-2818, 04-github.md:2954-3219, 04-github.md:3394-3723, 04-github.md:3938-4291).
- Releases fan out through `pre-release.yaml` (tag `v*` → per-arch GHCR images combined with `docker manifest`), `release.yaml` (on `released`: load-test matrix then re-tag per-arch images as `:latest`), `cli-release.yaml` (annotated-tag-gated GoReleaser CLI release with macOS signing/SBOM/Homebrew), `gen-examples.yml`/`gen-sdk-docs.yml` (main-branch regenerators that open labeled PRs), and VS Code extension publishers (`vscode-release.yml` → Marketplace, `openvsx-release.yml` → Open VSX) (04-github.md:1062-1239, 04-github.md:2295-2762, 04-github.md:2572-2762, 04-github.md:1662-1983, 04-github.md:4744-4813, 04-github.md:2184-2258).
- PR/issue hygiene is automated: `close-unaccepted-prs.yml` closes non-maintainer, non-bot, post-`2026-08-01` PRs lacking the `accepted` label or a linked accepted+assigned issue; `commitlint.yml` validates the PR title with `@commitlint/config-conventional`; `stale.yml` marks issues stale after 90 days and closes 5 days later (exempting `accepted`); `osv-scanner.yml` runs the reusable OSV scan on push and PRs; `auto-merge.yml` exists but is disabled via `if: false` (04-github.md:1241-1418, 04-github.md:1420-1459, 04-github.md:4294-4317, 04-github.md:2260-2293, 04-github.md:610-647).
---
## Issue and PR templates
Bug reports (`ISSUE_TEMPLATE/bug_report.md`) use front matter `name: Bug report`, `title: "[BUG]"`, `labels: bug` (04-github.md:9-15), then sections `**Describe the issue**`, `**Environment**` with `SDK: [e.g. TypeScript v1.2.3]` / `Engine: [Cloud or Self-hosted v1.5.0]` prompts (04-github.md:18-23), `**Expected behavior**`, `**Code to Reproduce, Logs, or Screenshots**`, `**Additional context**`, and an `ai-disclosure` block referencing `AI_POLICY.md` (04-github.md:25-47).

Feature requests (`ISSUE_TEMPLATE/feature_request.md`) use `name: Feature request`, `title: "[FEAT] "`, `labels: enhancement` (04-github.md:53-58) with prompts `**Is your feature request related to a problem? Please describe.**`, `**Describe the solution you'd like**`, `**Describe alternatives you've considered**`, `**Additional context**`, plus the same AI-disclosure checkbox (04-github.md:62-87).

The PR template (`pull_request_template.md`) requires `Fixes # (issue)` (04-github.md:376), a Type-of-change checklist (04-github.md:378-391):

| Checkbox | Meaning in template |
|---|---|
| Bug fix | non-breaking fix |
| Documentation change | pure docs |
| New feature | non-breaking functionality |
| Breaking change | breaks existing functionality |
| Refactor / Performance improvement | behavior-preserving / perf |
| CI / Chore / Test changes | pipeline, non-logic, test edits |
| This change requires a documentation update | follow-up docs flag |

plus a `Documented / Added to CHANGELOG` checklist (04-github.md:397-400) and the AI-disclosure `<details id="ai-disclosure">` block (04-github.md:414-425).

## Dependabot and labeler config
`dependabot.yml` declares `version: 2` (04-github.md:93) with three update groups:

| `package-ecosystem` | `directory`/`directories` | `schedule` | `open-pull-requests-limit` | Grouping / notes |
|---|---|---|---|---|
| `github-actions` | `/` | weekly Monday, `cooldown: default-days: 30` | 1 | single `github-actions` group, `patterns: ["*"]` (04-github.md:96-106) |
| `gomod` | `/` | weekly Monday, semver-major/minor/patch 30/7/3 days | 2 | `go-modules` group, `update-types: ["patch", "minor"]` (04-github.md:108-121) |
| `npm` | `/frontend/app`, `/frontend/docs` | weekly Monday, 30/7/3-day cooldowns | 3 | `npm-deps` (production) + `npm-dev-deps` groups; ignores `version-update:semver-major` per TODO referencing PR #3748 (04-github.md:123-146) |

`labeler.yml` maps globs to labels (04-github.md:308-365):

| Label | `any-glob-to-any-file` |
|---|---|
| `sdk-go` / `sdk-py` / `sdk-ts` / `sdk-ruby` | `sdks/go/**`, `sdks/python/**`, `sdks/typescript/**`, `sdks/ruby/**` |
| `vscode-ext` | `frontend/vscode-extension/**` |
| `github_actions` | `.github/workflows/**`, `.github/dependabot.yml`, `.github/labeler.yml` |
| `engine` | `cmd/**`, `pkg/**`, `internal/**`, `api/**`, `sql/**` minus `cmd/hatchet-cli/.goreleaser.yml` (requires `all` match) |
| `dashboard` | `frontend/app/src/**` |
| `documentation` | `README.md`, `AI_POLICY.md`, `CONTRIBUTING.md`, `SECURITY.md`, `frontend/docs/**`, `examples/**` |

`workflows/labeler.yml` runs on `pull_request_target` (04-github.md:1990-1991), skips `dependabot[bot]` (04-github.md:1995), grants `contents: read` + `pull-requests: write` (04-github.md:1996-1998), and calls `actions/labeler@v7.0.0` with `sync-labels: true` (04-github.md:2001-2003).

## Instruction files
`instructions/analytics.instructions.md` has `applyTo: "**/*.go"` (04-github.md:152) and mandates analytics on every create/mutate/delete: `Enqueue()` for low-throughput human actions vs `Count()` for high-throughput system operations (04-github.md:157-160). Verbatim signatures (04-github.md:175-177, 04-github.md:217-219):

```go
analytics.Enqueue(ctx, resource, action, resourceID, properties)
```

```go
analytics.Count(ctx, resource, action, props...)
```

Identity (`TenantIDKey`, `UserIDKey`, `APITokenIDKey`) is resolved from `ctx` (04-github.md:179-182, 04-github.md:221); resources are hyphenated nouns (`task-run`, `workflow-run`, `webhook-worker`, `stream-event`), actions are single verbs (`create`, `delete`, `cancel`, `replay`, `register`, `subscribe`, `listen`, `release`, `refresh`, `send`), event name `{resource}:{action}` (04-github.md:249-254); implementation lives at `pkg/analytics/analytics.go`, `pkg/analytics/aggregating.go` (30s flush with `count` field), `pkg/analytics/posthog/posthog.go` (04-github.md:212-213, 04-github.md:258-261).

`instructions/comments.instructions.md` has `applyTo: "**"` (04-github.md:283) and requires comments to explain why/how, deleting what-restating narration/section banners/paraphrase doc comments while keeping non-obvious decisions, constraint causes, absence reasons, and algorithmic details (04-github.md:288-303).

## Frontend workflows (app, docs, vscode)
`workflows/app.yml` (`frontend / app`) triggers on `pull_request` paths `frontend/app/**`, `frontend/docs/**` (04-github.md:432-436) with jobs `lint` (`npm run lint:check`), `test` (`pnpm run test:unit`), `build` (`python3 generate.py` then `npm run build`), and `cypress` on `ubicloud-standard-4` (30 min timeout) which starts postgres/rabbitmq via `docker compose up -d`, writes e2e env, migrates, seeds (`seed-cypress`), starts API+engine and Vite (`app.localtest.me:5173`), runs `pnpm run e2e:run`, and uploads `cypress/screenshots|videos` plus `api.log`/`engine.log`/`vite.log` (04-github.md:438-608).

`workflows/docs.yml` (`frontend / docs`) triggers on `frontend/docs/**` (04-github.md:1465-1468) with `lint` (`pnpm run lint:check`), `search-quality` (`pnpm run generate-llms` + `pnpm run test-search`), and `build` (build, serve on `:3000`, then `step-security/linkinator-action` with `paths: http://localhost:3000`, `recurse: true`) (04-github.md:1471-1572).

`workflows/vscode-extension-ci.yml` triggers on `frontend/vscode-extension/**` (04-github.md:4677-4680) and runs typecheck/build/package: `pnpm run typecheck`, `pnpm test`, `pnpm build:prod`, `pnpm package --out hatchet-ci.vsix` (04-github.md:4725-4741). Extension publishing is split: `vscode-release.yml` (on `package.json` change on main) extracts `VERSION=$(jq -r .version package.json)` and runs `pnpm run publish` with `VSCE_PAT` (04-github.md:4799-4812); `openvsx-release.yml` rewrites the publisher with `jq '.publisher = "hatchet-dev"'`, packages `hatchet-${VERSION}.vsix`, and runs `ovsx publish ... -p ${{ secrets.OPEN_VSX_REGISTRY_TOKEN }}` (04-github.md:2239-2257).

## Build and engine test workflows
`workflows/build.yml` (`name: build`) ignores `sdks/**`, `frontend/docs/**`, `frontend/**/generated/**`, `examples/**` on PRs (04-github.md:653-659) and builds via `hack/ci/retry.sh docker build`: per-service jobs `frontend`, `api[-arm]`, `engine[-arm]`, `admin[-arm]`, `migrate[-arm]`, `lite-amd|-arm`, `dashboard-amd|-arm`, `loadtest[-arm]` using `build/package/servers.dockerfile --build-arg SERVER_TARGET=<api|engine|admin|migrate|lite>` (plus `dashboard.dockerfile`, `lite.dockerfile`, `loadtest.dockerfile`, `frontend.dockerfile`); the `authdisabled` job adds `--build-arg GO_BUILD_TAGS=authdisabled` for api/engine/admin/lite plus a dashboard build (04-github.md:690-924).

`workflows/test.yml` (`name: test`) runs on `main` push and PRs ignoring `sdks/typescript/**`, `sdks/python/**`, `frontend/**`, `examples/**` (04-github.md:4322-4332) with jobs: `generate` (`task generate-all` then `git diff --exit-code`), `unit` (`go test $(go list ./... | grep -v "quickstart") -failfast`), `integration` (`go test -tags integration ...`), `e2e` (`go test -tags e2e ./... -p 1 -failfast` after booting engine+API on RabbitMQ and polling ports 7070/8080), and `e2e-pgmq` (same with `SERVER_TASKQUEUE_KIND=postgres`) — chunk truncated mid-`e2e-pgmq`, so remaining steps/files after `SERVE` (04-github.md:4667) are not covered here (04-github.md:4334-4668).

`workflows/load-online-migrate.yml` models deploy order (base engine → online migrations → branch engine) on `ubicloud-standard-8` (40 min), resolving `BASE_SHA` from PR base or `HEAD^1`, building base vs branch binaries (`hatchet-engine`, `hatchet-migrate`, `hatchet-admin`, `hatchet-loadtest`), and running `hack/ci/load-online-migrate.sh` with `continue-on-error: true`, uploading `/tmp/engine-base.log|engine-pr.log|loadtest-base.log|loadtest-pr.log` and commenting on PR failure as non-blocking (04-github.md:2049-2182). `workflows/e2e-image.yml` (push to main touching any `sdks/**`) builds and pushes four `:sha`+`:main` GHCR images from `build/package/e2e-{go,python,typescript,ruby}.dockerfile` (04-github.md:1577-1660).

## SDK workflows
`workflows/sdk-go.yml` (`name: go`) triggers on PR paths `.github/**`, `api/**`, `api-contracts/**`, `internal/**`, `pkg/**`, `sdks/go/**` (04-github.md:2768-2776) and compiles every Go SDK example by walking `find examples -name "go.mod"` (`go build ./...`) and parent-`go.mod` `main.go` dirs (`go build .`) under `working-directory: ./sdks/go` (04-github.md:2783-2817).

`workflows/sdk-python.yml` (`name: python`, `working-directory: ./sdks/python`) lints on Python 3.10–3.14 with Black (`black . --check --verbose --diff --color`), MyPy, Ruff (`ruff check .`), Pydoclint, plus a 3.14-only `generate.sh` protobuf/REST freshness gate on `hatchet_sdk/contracts` + `hatchet_sdk/clients/rest`; `test` runs a `python-version × concurrency-in-memory-index × dag-operator` matrix against a locally built engine/API (postgres + `quickstart`, `tenant_entitlement` seeding) with `pytest -s -vvv --maxfail=5 --capture=no --retries 3 --retry-delay 2 -n 12 --timeout 180`, then a wheel install smoke test; `publish` on main compares PyPI vs `pyproject.toml` versions and cuts `py/${VERSION_TAG}` releases (04-github.md:2957-3219).

`workflows/sdk-ruby.yml` (`working-directory: ./sdks/ruby/src`) lints with `bundle exec rubocop` and `rbs -I sig validate`, gates generated bindings under `sdks/ruby/src/lib/hatchet/contracts` + `clients/rest` plus `gem build`; `test` (Ruby 3.2, 3.3 on main) boots engine/API, runs `rspec --tag ~integration`, `rspec spec/integration/ --tag integration`, and example-worker e2e (`bundle exec ruby worker.rb` health-polled on `:8001`); `publish` on main compares `Hatchet::VERSION` to RubyGems and cuts `rb/${VERSION_TAG}` releases (04-github.md:3394-3723).

`workflows/sdk-typescript.yml` (`working-directory: ./sdks/typescript`) lints under both pnpm and bun (`lint:check`, `tsc`, `check:edge`, `check:core`, `check:exports`), pins `libprotoc 29.6` and gates `src/protoc`, `src/protoc-es`, `src/clients/rest/generated` freshness (`pnpm run generate-api`, `generate-protoc.sh`, `generate-protoc-es.sh`); `test-unit`/`test-e2e` run per package manager against a local engine/API (with `durable_streams` entitlement insert), uploading `engine.log`/`api.log`; `publish` on main — chunk truncated at `publish` step `- ` (04-github.md:4290), so the tail of this workflow is not covered here (04-github.md:3938-4291).

Manual/compat SDK workflows are all `workflow_dispatch`-only (except `sdk-typescript-manual-publish.yml` also manual): `sdk-typescript-manual-publish.yml` (alpha-aware `pnpm publish:ci[:alpha]` + `ts/${VERSION_TAG}` release), and three `old-engine-new-sdk` workflows (python, ruby, typescript) that resolve `LATEST_TAG=$(git tag --sort=-v:refname | grep -E '^v[0-9]+\.[0-9]+\.[0-9]+$' | head -1)`, run release-compose engine+API, and execute the current SDK's suite under a `HATCHET_CLIENT_NAMESPACE=old-engine-new-sdk[-ts|-rb]-${SHORT_SHA}` (04-github.md:3725-3802, 04-github.md:2820-2952, 04-github.md:3221-3392, 04-github.md:3804-3936).

## Docs/example generators and CLI workflows
`workflows/gen-examples.yml` (`generate examples`, push to main) runs `task install-dependencies pre-commit-install` + `task generate-docs -v`, fails if changes fall outside `examples/` (+ `frontend/docs/content/docs/reference/changelog/`), otherwise pushes branch `regenerate-examples-${{ github.sha }}`, closes prior `autogenerated-docs` PRs, and opens a labeled PR requesting review from `github.actor` (04-github.md:1664-1778).

`workflows/gen-sdk-docs.yml` (push to main on `sdks/**`/`pkg/worker/**` + dispatch) diffs `BEFORE..SHA` to set per-language `python|typescript|go|ruby` outputs (Go also on `pkg/worker/`), runs `task generate-sdk-docs-<lang>`, allows changes only under `frontend/docs/content/docs/reference/`, `sdks/*/docs/`, the three READMEs, and `sdks/go/hatchet.go`; then pushes `regenerate-sdk-docs-${SHA}`, manages the `autogenerated-sdk-docs` label/PRs, enables `--auto --squash` merge, and requests author review, using `SDK_DOCS_PR_TOKEN || GITHUB_TOKEN` so PRs trigger CI (04-github.md:1780-1983).

`workflows/cli-e2e-tests.yml` triggers on CLI paths (`quickstart.go`, `templater/**`, `*_e2e_test.go`, `tui/**`, `testharness/**`) and on `v*` tags/main pushes; its `test-templates` job installs Go 1.26/Python 3.13/Node 24/Poetry/uv/pnpm/yarn/Bun/tmux, builds the CLI with `-ldflags "-X .../cli.Version=${CLI_VERSION}"`, starts `hatchet server start --profile local`, and runs `go test -tags e2e_cli -run TestQuickstartTemplates` plus `Test(Runs|Workflows|Worker|RateLimits|Scheduled|Cron|Webhooks)` with container-log dump and compose-label cleanup (04-github.md:926-1060).

`workflows/cli-release.yaml` (`Release Hatchet CLI`, tags `v*` minus `v*-alpha*` + dispatch `tag` input) has `verify` (annotated-tag gate via `git cat-file -t`, `prev_tag` via `gh release view`), `generate-changelog` (`orhun/git-cliff-action` with `cliff.toml` `PREV_TAG..GITHUB_TAG` + `hack/ci/release-notes-cli.sh`), and `release-cli` running GoReleaser (`goreleaser/goreleaser-action`, `release --release-notes=... --clean --draft`, `workdir: cmd/hatchet-cli`) with `HOMEBREW_TAP_GITHUB_TOKEN`, macOS sign/notarization secrets, quill, and syft (04-github.md:1064-1239).

## Release, security, and hygiene workflows
`workflows/pre-release.yaml` (`Create prerelease w/ binaries and static assets`, tags `v*`) builds per-arch (`ubuntu-latest` amd64, `hatchet-arm64-2` arm64) GHCR images per service (`hatchet-api|admin|...` with `SERVER_TARGET`, `VERSION`, and `-dev` variants using `GO_BUILD_TAGS=authdisabled`), pushes `-amd64`/`-arm64` tags, then `docker manifest create|push` combines them — chunk truncated at line 2568 (`--passwo`), so ~43k further characters of this 1219-line workflow are not covered here (04-github.md:2295-2569).

`workflows/release.yaml` (`Release`, on `released` + dispatch `tag` input) first `verify`s the tag and sets `should_publish` via `hack/ci/release-notes-cli.sh` (CLI-only tags skip publishing), then `load` runs `go test -tags load ./... -p 5 -race -failfast -timeout 20m` over a `migrate-strategy × rabbitmq-enabled × pg-version (15|16|17-alpine) × optimistic-scheduling` matrix, and `push-hatchet-server` re-tags every per-arch image (`api|engine|admin|frontend|migrate|lite|loadtest` plus `-dev` set) as `:latest` via `docker manifest` (04-github.md:2575-2762).

Remaining hygiene: `workflows/commitlint.yml` installs `@commitlint/cli @commitlint/config-conventional` and pipes `github.event.pull_request.title` into `npx commitlint` (squash-message lint) (04-github.md:1420-1459); `workflows/stale.yml` (daily `0 8 * * *`) applies `days-before-stale: 90`, `days-before-close: 5`, `stale-issue-label: 'stale'`, `exempt-issue-labels: 'accepted'` (04-github.md:4297-4317); `workflows/osv-scanner.yml` delegates to `google/osv-scanner-action` reusable push/PR workflows with `scan-args: -r --skip-git ./` (04-github.md:2276-2293); `workflows/lint.yml` (`lint all`, every PR) runs Go 1.26 + `pre-commit/action --all-files` (04-github.md:2006-2027); `workflows/auto-merge.yml` (`pull_request_target`) is present but inert (`if: false`) with a TODO asking when auto-merge is actually wanted (04-github.md:613-647); `workflows/close-unaccepted-prs.yml` enforces the `accepted`-label + assignee + closing-issue-reference flow with cutoff `2026-08-01T00:00:00Z`, maintainer/bot/draft exemptions, `<!-- close-unaccepted-prs -->` marker dedup, and daily `0 9 * * *` sweep (04-github.md:1244-1418).

**Covers:** `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/dependabot.yml`, `.github/instructions/analytics.instructions.md`, `.github/instructions/comments.instructions.md`, `.github/labeler.yml`, `.github/pull_request_template.md`, `.github/workflows/app.yml`, `.github/workflows/auto-merge.yml`, `.github/workflows/build.yml`, `.github/workflows/cli-e2e-tests.yml`, `.github/workflows/cli-release.yaml`, `.github/workflows/close-unaccepted-prs.yml`, `.github/workflows/commitlint.yml`, `.github/workflows/docs.yml`, `.github/workflows/e2e-image.yml`, `.github/workflows/gen-examples.yml`, `.github/workflows/gen-sdk-docs.yml`, `.github/workflows/labeler.yml`, `.github/workflows/lint.yml`, `.github/workflows/load-online-migrate.yml`, `.github/workflows/openvsx-release.yml`, `.github/workflows/osv-scanner.yml`, `.github/workflows/pre-release.yaml` (truncated), `.github/workflows/release.yaml`, `.github/workflows/sdk-go.yml`, `.github/workflows/sdk-python-old-engine-new-sdk.yml`, `.github/workflows/sdk-python.yml`, `.github/workflows/sdk-ruby-old-engine-new-sdk.yml`, `.github/workflows/sdk-ruby.yml`, `.github/workflows/sdk-typescript-manual-publish.yml`, `.github/workflows/sdk-typescript-old-engine-new-sdk.yml`, `.github/workflows/sdk-typescript.yml` (truncated), `.github/workflows/stale.yml`, `.github/workflows/test.yml` (truncated), `.github/workflows/vscode-extension-ci.yml`, `.github/workflows/vscode-release.yml`
