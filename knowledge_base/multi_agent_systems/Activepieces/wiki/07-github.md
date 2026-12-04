[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** `.github` is the repo's automation and governance layer — code ownership, conduct, issue/PR templates, reusable composite actions, and ~40 workflows for CI, continuous delivery, E2E/security scans, releases, and housekeeping.
## Key points
- Assigns review ownership by path, with `@activepieces/core` owning everything by default and `@activepieces/platform` owning the execution path (`/packages/server/engine/`, `/packages/server/worker/`, `/packages/core/execution/`), plus an intentional unowned carve-out for `/bun.lock`, `/docs/`, `/tsconfig.base.json`, `/brain/` (`.github/CODEOWNERS:13-28`).
- Defines community conduct (purpose, expected vs. unacceptable behavior, sanctions, reporting to `info@activepieces.com`) and release-notes automation via `release-drafter.yml` categories and labels (`.github/CODE_OF_CONDUCT.md:36-136`, `.github/release-drafter.yml:473-512`).
- Standardizes intake with four issue templates (`bug_report.md`, `feature_request.md`, `mcp_bounty.md`, `piece-request.md`) and a PR template that requires exactly one Breaking-change checkbox and one Security-impact checkbox, enforced by CI (`.github/ISSUE_TEMPLATE/bug_report.md:142-169`, `.github/ISSUE_TEMPLATE/mcp_bounty.md:199-259`, `.github/pull_request_template.md:439-468`).
- Shares two composite actions: `sbom` (syft CycloneDX+SPDX generation, Grype+Trivy SARIF scans, conditional release/Security-tab upload) and `setup` (Node 24, bun, bun/redis caches, `bun install --frozen-lockfile`, S3 turbo cache) (`.github/actions/sbom/action.yml:283-373`, `.github/actions/setup/action.yml:378-434`).
- Gates PRs with affected-package CI (`changes` → `lint` → `build-test` → `api-tests`), deterministic agent-eval replay, breaking-change declaration, PR-size-by-area, semantic title, and publishability/heap checks for pieces (`.github/workflows/ci.yml:1208-1422`, `.github/workflows/agent-evals.yml:539-614`, `.github/workflows/breaking-change-check.yml:966-995`, `.github/workflows/pr-size.yml:3286-3308`).
- Ships via a staged pipeline — `continuous-delivery-stg.yml` (push→staging, Thursday tag of `release-candidate`), `continuous-delivery-canary.yml` (daily canary + migration gate), `continuous-delivery-cloud.yml` (canary→production promotion), `continuous-delivery-release.yml` (weekly Docker Hub/GHCR release) plus explicit `rollback` / `rollback-canary`, `emergency-cloud-deploy`, `tag-release-candidate`, and `release-self-hosted` flows (`.github/workflows/continuous-delivery-stg.yml:2168-2387`, `.github/workflows/continuous-delivery-canary.yml:1510-1678`, `.github/workflows/continuous-delivery-release.yml:1858-1983`).
- Verifies with E2E (`e2e.yml` gated by `ready-for-e2e` label → `tests-e2e-ce/ee.yml`), Checkly (`e2e-tests-checkly.yml`), `smoke-test.yml` matrix (amd64/arm64 × `SANDBOX_CODE_ONLY`/`SANDBOX_PROCESS`), nightly ZAP DAST against staging, scheduled `benchmark.yml`, and Helm install/lint (`.github/workflows/e2e.yml:2886-3009`, `.github/workflows/smoke-test.yml:4156-4352`, `.github/workflows/dast.yml:2590-2765`, `.github/workflows/benchmark.yml:682-961`).
---
## Ownership and conduct
Code owners use last-match-wins with round-robin review (`.github/CODEOWNERS:9-13`):

```text
*                            @activepieces/core
/packages/pieces/            @activepieces/pieces
/packages/server/engine/     @activepieces/platform
/packages/server/worker/     @activepieces/platform
/packages/core/execution/    @activepieces/platform
```

Unowned paths require no code-owner approval (still one approving review from any write-access collaborator) (`.github/CODEOWNERS:21-28`):

```text
/bun.lock
/docs/
/tsconfig.base.json
/brain/
```

`CODE_OF_CONDUCT.md` (104 lines) covers purpose, open-source citizenship, welcoming statement, expected behavior, unacceptable behavior (violence, harassment, personal attacks, derogatory language, unwelcome sexual attention, disruption, corporate promotions, contact scraping), consequences, reporting (`info@activepieces.com`), grievance appeals, scope, and CC-BY-SA attribution (`.github/CODE_OF_CONDUCT.md:36-136`).

Stale handling (`.github/stale.yml:517-534`):

| Key | Value |
|---|---|
| `daysUntilStale` | `10` |
| `daysUntilClose` | `5` |
| `exemptLabels` | `pinned`, `security` |
| `staleLabel` | `Automatically Closed` |
| `markComment` | auto-stale warning text |
| `closeComment` | `true` |

## Issue templates and PR template
Four templates (`.github/ISSUE_TEMPLATE/bug_report.md:142-169`, `.github/ISSUE_TEMPLATE/feature_request.md:174-194`, `.github/ISSUE_TEMPLATE/mcp_bounty.md:199-259`, `.github/ISSUE_TEMPLATE/piece-request.md:264-278`):

| File | `name` / `labels` | Required sections |
|---|---|---|
| `bug_report.md` | Bug report / `bug` | Describe the bug, To Reproduce, Expected behavior, Screenshots, Additional context |
| `feature_request.md` | Feature request / `enhancement` | Problem, solution, alternatives, additional context |
| `mcp_bounty.md` | MCP Bounty / `['pieces']` | Product Overview, Actions, Triggers, API Reference, Test Account Access, Extra Notes, Alternatives, Contact |
| `piece-request.md` | Piece Request / `pieces` | Describe your usecase, alternatives considered |

Verbatim front-matter example (`.github/ISSUE_TEMPLATE/mcp_bounty.md:199-205`):

```yaml
name: MCP Bounty
about: Request a new Piece for Activepieces
title: '[Piece Request] <Your Product Name>'
labels: ['pieces']
assignees: ''
```

PR template requires marketing-usable description, test notes, `Fixes # (issue)`, and two mandatory checkbox groups (`.github/pull_request_template.md:439-468`):

```markdown
### Breaking change?  (required — CI fails if this is left unedited)
- [ ] no — reviewed, not breaking
- [ ] yes — technical (removed/renamed API field or endpoint, dropped column, new required field, removed/required env var)
- [ ] yes — functional (default/limit/behaviour change, new self-hosted setup step)

### Security impact?  (required — CI fails if this is left unedited)
- [ ] no — reviewed, no security impact
- [ ] yes — security-sensitive (call out the risk and mitigation in the description above)
```

`breaking-change-check.yml` enforces the declaration via `bun tools/scripts/breaking-change-check.ts` with `GITHUB_BASE_REF`, `PR_BODY`, `PR_LABELS` (`.github/workflows/breaking-change-check.yml:989-995`). `pr-size.yml` enforces size-by-area via `bun tools/scripts/pr-size-check.ts` plus its unit test (`.github/workflows/pr-size.yml:3299-3307`). `validate-pr-title.yml` enforces semantic titles via `amannn/action-semantic-pull-request@v6.1.1` (`.github/workflows/validate-pr-title.yml:4773-4780`).

Release notes (`release-drafter.yml`) exclude `skip-changelog`/`release`/`pre-release` and group by (`.github/release-drafter.yml:473-503`):

| Category title | Labels |
|---|---|
| 🔌 Pieces | `🧩 area/third-party-pieces`, `🧩 area/core-pieces` |
| ⛓️‍💥 Breaking Changes | `⛓️‍💥 breaking-change` |
| ✨ Exciting New Features | `🌟 feature`, `feature` |
| 🐞 Bug Fixes | `🐛 bug`, `bug` |
| 🎨 Enhancements & Polish | `✨ polishing` |
| 📚 Documentation | `📚 documentation` |
| 🧹 Maintenance | `🧹 clean up` |

## Shared composite actions
### `actions/sbom`
Generates CycloneDX + SPDX SBOMs for a Docker image, scans with Grype and Trivy, conditionally uploads (`.github/actions/sbom/action.yml:283-304`):

| Input | Required | Default | Meaning |
|---|---|---|---|
| `image` | true | — | Full image ref with tag, e.g. `ghcr.io/activepieces/activepieces:0.83.0` |
| `version` | true | — | Version string for SBOM filenames and SARIF category |
| `upload-release` | false | `'false'` | If `'true'`, `gh release upload` both SBOMs to release named `version` |
| `upload-sarif` | false | `'false'` | If `'true'`, upload Grype+Trivy SARIF to Security tab |
| `github-token` | false | `''` | Token for `gh release upload`; required when `upload-release` is true |

Verbatim core steps (`.github/actions/sbom/action.yml:311-343`):

```bash
syft "${{ inputs.image }}" \
  -o "cyclonedx-json=activepieces-${{ inputs.version }}.cdx.json" \
  -o "spdx-json=activepieces-${{ inputs.version }}.spdx.json"
```

Grype uses `severity-cutoff: critical`, `fail-build: false`; Trivy uses `severity: CRITICAL,HIGH`, `exit-code: '0'`; artifacts retained 30 days (`.github/actions/sbom/action.yml:318-372`).

### `actions/setup`
Shared by every CI job: Node, bun, workspace deps, turbo remote cache (`.github/actions/setup/action.yml:378-393`):

| Input | Required | Meaning |
|---|---|---|
| `turbo-s3-bucket` | true | S3 bucket for turbo remote cache |
| `turbo-s3-endpoint` | true | S3 endpoint |
| `turbo-s3-access-key-id` | true | S3 access key id |
| `turbo-s3-secret-access-key` | true | S3 secret access key |

Verbatim setup (`.github/actions/setup/action.yml:398-434`):

```yaml
- uses: actions/setup-node@v6
  with:
    node-version: 24
- uses: oven-sh/setup-bun@v2
  with:
    bun-version-file: package.json
- run: bun install --frozen-lockfile
```

Caches `~/.bun/install/cache` keyed on `bun.lock` and `node_modules/.cache/redis-memory-server` (avoids ~3 min Redis recompile); turbo cache via `rharkor/caching-for-turbo@v2.4.2` with `max-age: 3w`, `max-size: 20gb` (`.github/actions/setup/action.yml:406-434`).

## CI gate (`ci.yml`, `agent-evals.yml`, `build-isolate.yml`)
`ci.yml` runs on `pull_request` with `TURBO_SCM_BASE: origin/${{ github.base_ref }}` and per-PR concurrency `ci-${{ github.event.pull_request.number }}` (`.github/workflows/ci.yml:1190-1205`).

- `changes`: diffs `$TURBO_SCM_BASE...HEAD`; outside `packages/` (workflows, root config, tools) forces full run; docs/markdown never do; pieces-framework/common change forces all pieces; core-package change does not pull in 700+ pieces (`.github/workflows/ci.yml:1219-1247`).
- `lint`: `npm run lint-core` on full runs plus `npx turbo run lint $FILTERS` for affected packages (`.github/workflows/ci.yml:1264-1278`).
- `build-test`: redis `7-alpine` service, `AP_REDIS_HOST: localhost`; builds union of affected + core filters via `npx turbo run typecheck build test $FILTERS`; checks migrations rollback-safe (`.github/workflows/ci.yml:1280-1326`).
- `api-tests`: matrix `ce → test-ce`, `cloud → test-cloud`, `ee, unit, migrations → test-ee test-unit check-migrations`; runs when `api` or `worker` affected (`.github/workflows/ci.yml:1330-1370`).
- `tool-search-postgres`: real `pgvector/pgvector:pg16` + `CREATE EXTENSION IF NOT EXISTS vector;`, serial vitest on `test/integration/ce/tool-search` (`.github/workflows/ci.yml:1374-1421`).

`agent-evals.yml` ("Chat Evals"): PR `gate` (deterministic replay, hermetic, blocks PR) on agent/prompt/eval paths; nightly `0 6 * * *` regression + Sunday `0 7 * * 0` full suite via `workflow_dispatch` `scope: [regression, all]`; publishes to `cdn.activepieces.com/ai/evals/runs/` (`.github/workflows/agent-evals.yml:539-677`).

`build-isolate.yml` (manual): builds `isolate`/`isolate-arm` v1.10.1 from pinned `ISOLATE_COMMIT: 2efddd8b135121a80d612d7570aecde65369f041` inside `node:24.14.0-bullseye-slim`, verifies arch/version/`--open-files`/glibc ≤ 2.31/sha256, functionally checks default `ulimit -Sn == 64` vs `1024` with flag (`.github/workflows/build-isolate.yml:1047-1185`).

## Continuous delivery
All image builds use Depot `project: du7O4b0e8P` and `sbom` action; deploys use SSH + `kamal deploy --version <tag> --config-file <file> --skip-push`.

| Workflow | Trigger | What it does |
|---|---|---|
| `continuous-delivery-stg.yml` | push `main`, Thu `0 17 * * 4`, manual `deploy-staging`/`deploy-staging-skip-freeze` | Builds `<version>.<sha>.beta`, deploys app+workers to staging (`mrsk/stg`), tags `release-candidate` image + git tag; freeze window 17:00–09:00 UTC (`.github/workflows/continuous-delivery-stg.yml:2168-2387`) |
| `continuous-delivery-canary.yml` | daily `0 9 * * *`, `workflow_call`, manual | Builds `<version>.<sha>.canary`, checks breaking migrations via live canary manifest, deploys `app-canary.yml` + `worker-canary.yml` (`.github/workflows/continuous-delivery-canary.yml:1510-1678`) |
| `continuous-delivery-cloud.yml` | `workflow_call`, manual `cloud-hotfix` | Hotfix guard vs. Sunday promotion, build `.beta`, reuse canary workflow, promote `release-candidate` to production, notify Discord, scheduled smoke test (`.github/workflows/continuous-delivery-cloud.yml:1683-1853`) |
| `continuous-delivery-release.yml` | Tue `0 14 * * 2`, manual | From `release-candidate`: refuse tag overwrite unless digest-identical, `check-release-migrations.ts`, release-drafter publish, `imagetools create` to Docker Hub + GHCR (`:version` + `:latest`), breaking-migration note (`.github/workflows/continuous-delivery-release.yml:1858-1983`) |
| `continuous-delivery-rollback.yml` / `rollback-canary.yml` | manual (`rollback_to_image_tag`, `force`) | Pulls target image manifest, runs `rollback.js --manifest`, redeploys app+workers (canary defaults to current production tag when blank) (`.github/workflows/continuous-delivery-rollback.yml:2086-2163`, `.github/workflows/continuous-delivery-rollback-canary.yml:1988-2081`) |
| `release-self-hosted.yml` | manual (`tag`, `skip_smoke_test`, `publish_rc_release`) | Smoke-test preflight, tag-vs-`package.json`/Helm `appVersion` verification, Depot multi-arch push, git tag, release-drafter, version-sync PR to `main` (`.github/workflows/release-self-hosted.yml:3613-3814`) |
| `build-cloud-image.yml`, `emergency-cloud-deploy.yml`, `tag-release-candidate.yml` | manual | Single-arch `.beta` builds and promotion of a `.beta` tag to `release-candidate` (`.github/workflows/build-cloud-image.yml:1002-1042`, `.github/workflows/emergency-cloud-deploy.yml:3014-3102`, `.github/workflows/tag-release-candidate.yml:4464-4522`) |

Verbatim tag convention (`.github/workflows/continuous-delivery-stg.yml:2241-2245`):

```bash
RELEASE=$(node --print "require('./package.json').version")
echo "image_tag=${RELEASE}.${{ github.sha }}.beta" >> $GITHUB_OUTPUT
```

## Testing, security, perf
- `e2e.yml`: `pull_request_target` on `main`; only runs when `ready-for-e2e` label present (or manual dispatch); fans out to `tests-e2e-ce/ee.yml`, consolidates artifacts, comments results on PR (`.github/workflows/e2e.yml:2886-3009`).
- `tests-e2e-ce/ee.yml`: postgres:17 + redis services, `bun install`, `playwright install --with-deps chromium`, `npm/bun run test:e2e`; CE uses `AP_EXECUTION_MODE: UNSANDBOXED`, EE uses `SANDBOX_CODE_ONLY` + `AP_EDITION: ee` (`.github/workflows/tests-e2e-ce.yml:4533-4636`, `.github/workflows/tests-e2e-ee.yml:4641-4755`).
- `e2e-tests-checkly.yml` (`workflow_call`) + `sync-betterstack-playwright.yml` (push `main` syncs `webhook-should-return-response.flat.spec.js` to monitor `4211060`): Checkly/ BetterStack synthetics (`.github/workflows/e2e-tests-checkly.yml:2801-2860`, `.github/workflows/sync-betterstack-playwright.yml:4357-4381`).
- `smoke-test.yml` (`workflow_call`/manual): 4-way matrix (amd64/arm64 × `SANDBOX_CODE_ONLY`/`SANDBOX_PROCESS`), Docker build + compose stack, `benchmark/setup.ts`, `verify.sh`, memory/delay/OOM/S3 (unsigned+signed) probes (`.github/workflows/smoke-test.yml:4156-4352`).
- `dast.yml`: nightly `0 3 * * *` OWASP ZAP full+API scan against `https://stg.activepieces.com` (never prod), JWT via throwaway account, token passed via mounted `zap-auth.prop` (not CLI), SARIF uploaded to Security tab, non-blocking (`.github/workflows/dast.yml:2590-2765`).
- `benchmark.yml`: manual + daily `0 3 * * *` on `depot-ubuntu-24.04-32`; two cells (`shared` `AP_REUSE_SANDBOX=false` vs `dedicated` `true`), ClickHouse regression gate + artifact compare table (`.github/workflows/benchmark.yml:682-961`).
- `helm-chart.yml`: on `deploy/activepieces-helm/**`; lint, template assertions (`Rollout`, probes `/api/v1/health`, `StatefulSet`), kind install + `helm test` (`.github/workflows/helm-chart.yml:3199-3271`).

## Publishing and translations
- `release-pieces.yml` (push `main` on `packages/pieces/**`): finds changed pieces, `turbo run build`, `publish-pieces-to-npm.ts`, `update-pieces-metadata.ts` (`.github/workflows/release-pieces.yml:3504-3608`).
- `release-cli.yml`: publishes `@activepieces/cli` when local version absent from npm; `validate-publishable-packages.yml` + heap check (`check-pieces-heap.ts`, opt-out `skip-heap-check`) guard piece PRs (`.github/workflows/release-cli.yml:3426-3499`, `.github/workflows/validate-publishable-packages.yml:4785-4857`).
- `publish-embed-sdk.yml`: publishes `sdk/embed/$VERSION.js` to CDN when missing (cache `max-age=604800`); `sync-model-catalog.yml` (Mon `0 6 * * 1`): regenerates `model-catalog.json` → `s3://$BUCKET/ai/model-catalog.json` (`.github/workflows/publish-embed-sdk.yml:3313-3421`, `.github/workflows/sync-model-catalog.yml:4386-4459`).
- Translations: `generate-translations.yml` fans out 6 sequential shards (`reusable-generate-translations-shard.yml` with `shard_index`/`shard_total`/`branch_name`) then `reusable-finalize-translations-pr.yml` (`i18n:extract`, squash-merge `feat: New translation files`); `crowdin-pr-merger.yml` auto-labels (`auto-merge`, `translations`, `skip-changelog`), bumps translated pieces, updates branch, squash-merges `l10n_main` (`.github/workflows/generate-translations.yml:3107-3194`, `.github/workflows/reusable-generate-translations-shard.yml:3982-4061`, `.github/workflows/crowdin-pr-merger.yml:2392-2585`).

## Housekeeping and preview envs
- `close-external-prs.yml`: auto-closes PRs from non-OWNER/MEMBER/COLLABORATOR/CONTRIBUTOR non-bots without `keep-open` label (both on open and nightly stale sweep, 60-day PR inactivity) (`.github/workflows/close-external-prs.yml:1427-1479`).
- `closed-issue-reply.yaml`: on issue close, warns comments on closed issues are hard to see and asks for a new issue (`.github/workflows/closed-issue-reply.yaml:1484-1505`).
- `delete-workflow-runs.yml`: daily purge, retain 365 days / min 6 runs (`.github/workflows/delete-workflow-runs.yml:2770-2796`).
- `setup-environment.yml` / `remove-environment.yml`: creates per-branch preview env (`https://<branch>.preview.activepieces.dev`) when PR has `preview` label; removes it on PR close via SSH to preview host (`.github/workflows/setup-environment.yml:4066-4144`, `.github/workflows/remove-environment.yml:3819-3852`).
- `warm-ci-cache.yml`: on push `main`, seeds base-branch bun/redis/turbo caches that PR runs restore (`.github/workflows/warm-ci-cache.yml:4862-4884`).

**Covers:** `.github/CODEOWNERS`, `.github/CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE/`, `.github/actions/sbom/action.yml`, `.github/actions/setup/action.yml`, `.github/pull_request_template.md`, `.github/release-drafter.yml`, `.github/stale.yml`, `.github/workflows/`
