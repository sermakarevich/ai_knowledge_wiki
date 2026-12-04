> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component owns all repo automation — code ownership, issue/PR templates, composite actions, PR-size labeling, prebuild/test/CI/release workflows, and registry maintenance.
## Key points
- `CODEOWNERS` assigns default review to `@caipe-io/caipe-maintainers` with per-path teams for agents, RAG, charts, and chat bots (`.github/CODEOWNERS:9-22`, chunk 04-github.md:6-22).
- Structured issue forms route bugs to `["bug", "triage"]` with required description/steps/checklist fields and feature requests to `["enhancement", "triage"]` with problem/solution fields (chunk 04-github.md:24-148).
- Nine composite actions in `.github/actions/` implement release-tag resolution, prebuild versioning, registry cleanup, version-file updates, and prebuild status reporting (chunk 04-github.md:150-1230).
- The `pr-size` bot (`label.js` + `config.json` + two test files) labels every PR `size/XS`–`size/XXL` from generated-file-excluded line counts, with a 3000-file API limit and stale-writer reconciliation (chunk 04-github.md:1365-1890).
- Per-service `ci-*` workflows build and push Docker images on tag pushes, `main` pushes, and PRs, while `prebuild-*` workflows build PR-scoped images/charts and report them through status artifacts (chunk 04-github.md:3374-7377, 9510-13179).
- The release chain (`auto-tag`, `pr-version-bump`, `release-prerelease`, `release-manual`, `release-finalize`, `sync-release-branches`) auto-tags `release/**` pushes with next `rc.N`/`hotfix.N`, validates monotonicity, and dispatches the manual release on `main` merges (chunk 04-github.md:2525-2810, 9153-9461, 13310-14092, 14427-14596).
- Registry hygiene runs on schedule and on PR close: `registry-cleanup` deletes untagged versions older than `min_age_hours` (default `48`), and `prebuild-image-cleanup` deletes branch-tagged prebuild manifests plus orphaned arch digests (chunk 04-github.md:150-506, 10801-11003, 13266-13309).
- Guardrail workflows enforce conventional commits, ruff/superlinter/zizmor checks, pinned-dependency and lockfile sync checks, RBAC/doc tests, coverage comments, and weekly `stale` marking (15-day stale / 30-day close defaults) (chunk 04-github.md:7378-7677, 8686-8735, 14323-14596, 2458-2523, 3113-3373).
---
## Ownership and templates
Assigns reviewers and structures contributions (chunk 04-github.md:6-22, 1892-1938):

```
# Default owners for the repository. More specific rules below take precedence.
* @caipe-io/caipe-maintainers

# Backend components
/ai_platform_engineering/dynamic_agents/ @caipe-io/caipe-agents-maintainers
/ai_platform_engineering/knowledge_bases/rag/ @caipe-io/caipe-kb-rag-maintainers

# Deployment
/charts/ @caipe-io/caipe-helm-maintainers

# Chat integrations
/ai_platform_engineering/integrations/slack_bot/ @caipe-io/caipe-slackbot-maintainers
/ai_platform_engineering/integrations/webex_bot/ @caipe-io/caipe-webexbot-maintainers
```

| File (chunk lines) | Purpose |
|---|---|
| `.github/CODEOWNERS` (04-github.md:6-22) | Default + per-path owners quoted above |
| `.github/ISSUE_TEMPLATE/bug_report.yml` (04-github.md:24-88) | Bug form: `title: "[Bug]: "`, `labels: ["bug", "triage"]`, required `description`/`expected`/`steps` ids, `version` dropdown (`v1.0.0`–`v1.0.3`), contributing-guideline checklist |
| `.github/ISSUE_TEMPLATE/feature_request.yml` (04-github.md:90-148) | Feature form: `title: "[Feature]: "`, `labels: ["enhancement", "triage"]`, required `description`/`solution` ids, optional `alternatives`/`context` |
| `.github/pull_request_template.md` (04-github.md:1892-1938) | PR template: description prompt, Type-of-Change checkboxes, `prebuild/` branch and `helm-prerelease` label instructions, checklist (DCO, ~500-line limit, AI-assistance disclosure, selection-control table) |
| `.github/active-release-branches` (04-github.md:1232-1238) | Lists `release/0.3.0`, `release/0.4.0`, `release/0.5.0` |
| `.github/agents.json` (04-github.md:1240-1279) | `mcp_agents` list (argocd, aws, backstage, confluence, jira, komodor, litellm, netutils, pagerduty, scheduler, sharepoint, splunk, victorops, webex, webex-meetings), `rag_components` (`agent-ontology`, `server`, `ingestors`), per-agent `mcp_build_args` (`INSTALL_AWS_CLI`, `INSTALL_KUBECTL`, `INSTALL_NETUTILS`) |
| `.github/dependabot.yml` (04-github.md:1281-1299) | Weekly `github-actions` updates grouped as `github-actions-minor-patch` (minor+patch) |
| `.github/linters/.markdownlint.yml` (04-github.md:1301-1347) | `MD013 line_length: 150`, `MD024 siblings_only: true`, `MD033 allowed_elements: ['a','img','alt','p']` |
| `.github/linters/.yamllint.yml` (04-github.md:1349-1363) | `line-length max: 120` (warning); `comments`/`indentation` disabled; `truthy check-keys: false` |
| `.github/zizmor.yml` (04-github.md:15472-15485) | Zizmor static-analysis config for Actions |

## Composite actions (`.github/actions/`)
Nine reusable actions; exact inputs/outputs (chunk 04-github.md:150-1230):

| Action | Inputs | Outputs / behavior |
|---|---|---|
| `cleanup-prebuild-images` (04-github.md:150-369) | `owner`, `package_name`, `head_ref`, `registry_username`, `registry_token` (all required) | Deletes branch-tagged manifests matching `^\d+\.\d+\.\d+-<branch>-\d+$` plus untagged children/orphans identified via `io.cnoe.prebuild.branch` label; refuses mixed (non-prebuild-tagged) versions; tolerates 404 |
| `cleanup-untagged-versions` (04-github.md:371-506) | `owner`, `registry_username`, `registry_token` (required); `min_age_hours` (default `'48'`) | Lists every org container package, protects per-arch child digests of tagged multi-arch images, deletes untagged versions older than cutoff; Helm charts treated as childless |
| `determine-release-tag` (04-github.md:508-590) | `manual_tag` (default `''`) | Priority tag-push > manual > `canary` (main push); rejects non-`canary` tags not matching `^[0-9]+\.[0-9]+\.[0-9]+(-dev\.[0-9]+\|-rc\.[0-9]+\|-hotfix\.[0-9]+)?$`; output `tag_version` |
| `prebuild-status` (04-github.md:592-762) | `pr_number`, `head_sha`, `head_ref`, `source`, `type`, `name`, `status` (`building`/`published`/`failed`), `artifact_suffix` (required); `repository`, `tag`, `ref`, `version`, `release_name` (default `""`) | Writes `status.json` via `jq`, uploads artifact `prebuild-status-pr-<n>-sha-<sha>-<source>-<name>-<suffix>` (7-day retention), dispatches `prebuild-artifact-status` only when `artifact_suffix == "final"` |
| `prebuild-version` (04-github.md:764-840) | `head_ref`, `base_ref` (required); `base_sha` (default `''`) | Outputs `prebuild_tag` (`<latest-stable>-<branch>-<commit-count>`, e.g. `1.1.0-fix-foo-4`), `branch` (lowercased, `/`_`→`-`), `commit_count`, `base_version`; requires `fetch-depth: 0` checkout |
| `prepare-release` (04-github.md:842-884) | `version` (required) | Installs commitizen (`uv tool install commitizen`), calls `update-version-files`, runs `cz changelog --unreleased-version "$VERSION"` |
| `publish-prebuild-manifest` (04-github.md:886-970) | `artifact_pattern`, `image_repository`, `image_ref`, `registry_username`, `registry_token` (all required) | Merges exactly 2 digest artifacts (`^[0-9a-f]{64}$` filenames) via `docker buildx imagetools create --tag`, validates platforms sort to `["amd64", "arm64"]` |
| `update-version-files` (04-github.md:972-1098) | `version` (required, e.g. `1.2.0`, `1.2.0-rc.3`, `1.1.0-my-branch-4`) | Lockstep `version`+`appVersion` in every `charts/**/Chart.yaml` plus local `dependencies[].version`; `x.y.z-hotfix.N` → `x.y.z+hotfix.N` in `pyproject.toml`; refreshes Docusaurus label/`index.tsx` refs; `uv lock`; outputs `final_version`, `skip_commit` |
| `validate-release-tag` (04-github.md:1100-1230) | `version` (required); `base_version` (default `''`), `suffix_type` (`rc`\|`hotfix`) | Stable mode: `x.y.z` or `x.y.z-rc.N` strictly greater than latest stable tag. Prerelease mode: `${base_version}-${suffix_type}.N` with `N` greater than series max. Both reject already-existing tags locally or on `origin` |

Verbatim guard from `cleanup-prebuild-images` (chunk 04-github.md:295-303):

```
const mixedParents = targetParents.filter(version =>
  tagsFor(version).some(tag => !isBranchTag(tag))
);
if (mixedParents.length > 0) {
  throw new Error(
    `Refusing to delete ${mixedParents.length} ${packageName} version(s) ` +
    'that also carry a non-prebuild-branch tag.'
  );
}
```

## PR-size labeling (`.github/pr-size/`)
Config plus implementation plus tests (chunk 04-github.md:1365-1890). Buckets from `config.json` (04-github.md:1368-1391):

| Bucket | `min` | Color | Meaning |
|---|---|---|---|
| `size/XS` | 0 | `009900` | 0–9 lines |
| `size/S` | 10 | `77bb00` | 10–29 lines |
| `size/M` | 30 | `eebb00` | 30–99 lines |
| `size/L` | 100 | `ee9900` | 100–499 lines |
| `size/XL` | 500 | `ee5500` | 500–999 lines |
| `size/XXL` | 1000 | `ee0000` | 1000+ lines |

- `label.js` (04-github.md:1606-1798): `const LIST_FILES_LIMIT = 3000;` bails with a warning when `pr.changed_files` exceeds it or the file list is incomplete; `countChangedLines` sums `additions + deletions` excluding `config.generated` globs (lockfiles, `Chart.lock`, chart READMEs, `docs/docs/installation/helm-charts/*/*.md`, snapshots) while still counting renames whose `previous_filename` was hand-written; `ensureLabel` creates/updates the bucket label; `labelPullRequest` retries up to 3 times on head/base changes and reconciles to exactly one `size/*` label; `run` supports `pull_request_target` single-PR mode and `workflow_dispatch` backfill via `PR_NUMBER` env (validated as positive safe integer); only HTTP 4xx–5xx / network-code / abort errors become warnings via `isOperationalError`.
- `pr-size-label.yml` (04-github.md:9063-9121): advisory labels on `pull_request_target` (`opened, synchronize, reopened, ready_for_review, edited, labeled, unlabeled`) plus manual `pr_number` backfill; permissions `pull-requests: write`, `issues: write`, `contents: read`.
- `label.test.js` (04-github.md:1800-1890) and `label-api.test.js` (04-github.md:1394-1604): boundary table (9→XS, 10→S, 30→M, 100→L, 500→XL, 1000→XXL), generated-path cases (`uv.lock`, `ui/package-lock.json`, `charts/example/Chart.lock`, snapshots), rename case; mocked-API cases for fork idempotency, 3001-file/incomplete lists, 502 backfill continuation, 3-retry bound, `already_exists` vs `invalid` 422 handling.
- Workflow README (04-github.md:2325-2456) documents triggers, permissions, `node --test .github/pr-size/*.test.js` local command, and the non-required-workflow policy.

## Prebuild status comment pipeline
- `prebuild-status` action uploads `status.json` artifacts (chunk 04-github.md:592-762); `reconcile-prebuild-artifacts.py` (04-github.md:1940-2322, truncated — 7377 further characters not in chunk) renders the managed PR comment: constants `API_ROOT = "https://api.github.com"`, `STATUS_LABELS = {"building": "Build in process", "published": "Published", "failed": "Failed"}`, `DOWNLOAD_ATTEMPTS = 5`, `LOAD_ATTEMPTS = 3`, `MARKER = f"<!-- prebuild-artifacts pr={PR_NUMBER} sha={HEAD_SHA} -->"`; helpers `newest_matching_artifacts` (prefix `prebuild-status-pr-{PR}-sha-{SHA}-`), `download_status`, `load_rows`, `normalize_type` (`docker`/`image`→`docker`, `helm`/`helm-chart`→`helm`), `normalize_status`, `render_comment` (`## Prebuild Artifacts for \`<short_sha>\``, `### Docker Images`); `prebuild-artifact-comment.yml` (04-github.md:9462-9509) runs on `repository_dispatch` type `prebuild-artifact-status` with `actions: read, contents: read` permissions.
- Per-service prebuild workflows (all `on: pull_request [opened, synchronize, reopened]` with path filters, chunk 04-github.md:9510-13179): `prebuild-audit-service`, `prebuild-autonomous-agents`, `prebuild-caipe-ui` (292 lines), `prebuild-dynamic-agents`, `prebuild-helm` (362 lines, truncated — 2912 further characters not in chunk), `prebuild-mcp-servers` (346 lines, truncated — 1621 further characters not in chunk), `prebuild-openfga-authz-bridge`, `prebuild-rag` (337 lines, truncated — 1107 further characters not in chunk), `prebuild-scheduler`, `prebuild-skill-scanner`, `prebuild-slack-bot`, `prebuild-webex-bot`; plus `prebuild-manual.yml` (380 lines, `workflow_dispatch` with `pr_number` input, truncated — 3453 further characters not in chunk) and `prebuild-image-cleanup.yml` (04-github.md:10801-11003, `on: pull_request [closed, unlabeled]`, calls the cleanup action).

## CI build-and-push workflows (`.github/workflows/ci-*`)
One workflow per service, all named `[CI] <Service> Build and Push` and triggered by tag pushes (`'**'`), `main` pushes, and PRs (chunk 04-github.md:3374-7377). Truncated files (contents beyond the chunk not described): `ci-helm.yml` (428 lines, 4826 further characters cut), `ci-keycloak-init.yml` (451 lines, 6288 cut), `ci-mcp-servers.yml` (346 lines, 2364 cut), `ci-rag.yml` (423 lines, 6662 cut), `ci-skill-scanner.yml` (342 lines, 1928 cut), `caipe-ui-tests.yml` (479 lines, 7096 cut), `ci-caipe-ui.yml` (316 lines, 254 cut), `helm-chart-test.yml` (330 lines, 948 cut), `helm.yml` (306 lines, 386 cut).

| Workflow (chunk) | `name:` | Scope |
|---|---|---|
| `ci-agentgateway-config-bridge.yml` (04-github.md:3374-3625) | `[CI] AgentGateway Config Bridge Build and Push` | Config-bridge image |
| `ci-audit-service.yml` (04-github.md:3626-3892) | `[CI] Audit Service Build and Push` | Audit service image |
| `ci-autonomous-agents.yml` (04-github.md:3893-4067) | `[CI] Autonomous Agents Build and Push` | Autonomous-agents image |
| `ci-caipe-ui.yml` (04-github.md:4068-4379) | `[CI] CAIPE UI Build and Push` | UI image (tail truncated) |
| `ci-dynamic-agents.yml` (04-github.md:4380-4669) | `[CI] Dynamic Agents Build and Push` | Dynamic-agents image |
| `ci-external-app-examples.yml` (04-github.md:4670-4743) | `[CI] External App Examples` | `ui/examples/external-apps/**` on PR + `main` push |
| `ci-helm.yml` (04-github.md:4744-5058) | `[CI][Helm] Publish Tagged Helm Charts` | Tagged chart publish (`push tags '**'`, `main`, `workflow_dispatch`) |
| `ci-keycloak-init.yml` (04-github.md:5059-5356) | `[CI] Keycloak Init Build and Push` | Keycloak-init image |
| `ci-mcp-servers.yml` (04-github.md:5357-5648) | `[CI][MCP] MCP Servers Docker Build and Push` | MCP server images |
| `ci-openfga-authz-bridge.yml` (04-github.md:5649-5897) | `[CI] OpenFGA Authz Bridge Build and Push` | OpenFGA bridge image |
| `ci-rag.yml` (04-github.md:5898-6176) | `[CI] CAIPE RAG Build and Push` | RAG images |
| `ci-scheduler.yml` (04-github.md:6177-6469) | `[CI] Scheduler Build and Push` | Scheduler image |
| `ci-skill-scanner.yml` (04-github.md:6470-6767) | `[CI] Skill Scanner Build and Push` | Skill-scanner image |
| `ci-slack-bot.yml` (04-github.md:6768-7076) | `[CI] Slack Bot Build and Push` | Slack bot image |
| `ci-webex-bot.yml` (04-github.md:7077-7377) | `[CI] Webex Bot Build and Push` | Webex bot image |
| `helm.yml` (04-github.md:8381-8685) | `[CI][Helm] Publish Helm Charts to GHCR` | `charts/**` on `main` push + dispatch |
| `helm-chart-test.yml` (04-github.md:8071-8380) | `[Tests][Helm] Helm Chart` | Chart tests on `main`/`develop`/`release/**` + PRs touching `charts/**` |

## Release train
`auto-tag.yml` (04-github.md:2525-2810, truncated — 2332 further characters not in chunk): `on: push branches [main, release/**]` with app/chart path filters; skips bot-authored bumps; on `main` detects release merges (merge-commit second parent, squash message `release/x.y.z`, or fast-forward HEAD on `origin/release/*`) and dispatches `release-manual.yml -f version=...`; on `release/*` computes next tag (`release/*-hotfix`→`hotfix`, else `rc`: `TAG="${BASE_VERSION}-${SUFFIX}.${NEXT_NUM}"`), validates via `validate-release-tag`, updates files via `update-version-files`, commits as `caipe-ci-release[bot]` and pushes the tag idempotently.

| Workflow (chunk) | Trigger | Role |
|---|---|---|
| `pr-version-bump.yml` (04-github.md:9153-9461, truncated — 8538 further characters not in chunk) | PRs to `main`/`release/**` (`opened, synchronize, reopened`) | `[CI] PR Version Bump` — version files on release PRs |
| `release-prerelease.yml` (04-github.md:13858-14092) | `workflow_dispatch` (`release_branch`, `version`-style inputs) | `[Release] Pre-release Build` from `release/x.y.z` branches |
| `release-manual.yml` (04-github.md:13625-13857) | `workflow_dispatch` (`version`, e.g. `1.0.0` or `1.0.0-rc.1`) | `[Release] Manual Version Release` via `prepare-release` |
| `release-finalize.yml` (04-github.md:13310-13624, truncated — 3539 further characters not in chunk) | `repository_dispatch [ci-completed]` | `[Release] Finalize Release` gate on CI completion |
| `sync-release-branches.yml` (04-github.md:14427-14596) | `schedule '0 3 * * *'` + dispatch | `[Release] Sync main → release branches` |
| `registry-cleanup.yml` (04-github.md:13266-13309) | `schedule '0 6 * * *'` + dispatch, `packages: write` | `[Registry] Clean up untagged versions` via `cleanup-untagged-versions` |

## Tests, lint, docs, security, maintenance
| Workflow (chunk) | Trigger | Role |
|---|---|---|
| `caipe-ui-tests.yml` (04-github.md:2812-3112, truncated — 7096 further characters not in chunk) | PRs/`main` pushes touching `ui/**`, plus dispatch | `[CI] CAIPE UI Tests`: `npm ci`, `test:external-app-examples`, Jest with coverage + PR comment with badges/thresholds |
| `tests-unit-tests.yml` (04-github.md:15135-15338) | `main` push + PRs to `main` | `[Tests] Unit Tests` |
| `coverage-comment.yml` (04-github.md:7421-7677) | `workflow_run ["[Tests] Unit Tests"] completed` | `[Tests] Coverage Comment` (`pull-requests: write`) |
| `pr-size-labels-test.yml` (04-github.md:9122-9152) | PRs/`main` pushes touching `pr-size/**` | `[Tests] PR Size Labels` (calculation + mocked API regression, no write token) |
| `test-rbac.yaml` (04-github.md:14597-14884) | PRs to `main`/`release/**` touching auth paths | `[CI] RBAC tests` |
| `playwright-rbac-live.yml` (04-github.md:8736-9062) | `workflow_dispatch` (`chart_version` input) | `[E2E] RBAC Playwright Live Stack` |
| `tests-quick-sanity-integration-on-latest-tag.yml` (04-github.md:14885-15080) | dispatch (`chart_version`) | `[Tests][Release Tag] Quick Sanity Integration` |
| `tests-setup-caipe.yml` (04-github.md:15081-15134) | PR/`main` push touching `setup-caipe.sh` | `[Tests] Setup script` |
| `validate-rbac-docs.yml` (04-github.md:15376-15426) | PRs to `main`/`release/**` | Validate RBAC Living Docs |
| `lint.yml` (04-github.md:8686-8735) | `main` push + PRs | `[Lint] Ruff Linter` |
| `conventional_commits.yml` (04-github.md:7378-7420) | `main` push + PRs | `[Lint] Conventional Commits` |
| `superlinter.yml` (04-github.md:14355-14426) | `main` push + PRs | `[Lint] Secret Scan` (read-only default permissions) |
| `check-pinned-deps.yml` (04-github.md:3113-3151) | PRs touching `pyproject.toml`/`uv.lock`/`package*.json` | Check pinned dependencies |
| `uv-lock-check.yml` (04-github.md:15339-15375) | PRs/`main` touching `pyproject.toml`/`uv.lock` | `uv lock` sync check |
| `validate-rbac-docs.yml` (04-github.md:15376-15426) | PRs to `main`/`release/**` | Validate RBAC Living Docs |
| `zizmor.yml` workflow (04-github.md:15427-15471) | PRs touching `.github/actions/**`, `.github/workflows/**`, dependabot/zizmor config | `[CI] GitHub Actions Static Analysis` |
| `check-proprietary-content.yml` (04-github.md:3152-3373) | PRs to `main`/`develop` (`opened, synchronize, reopened`) | Check for Proprietary Content |
| `security-scan.yml` (04-github.md:14093-14289) | PRs/`main` pushes + dispatch | Grype scan |
| `skills-packaged-scan.yml` (04-github.md:14290-14322) | dispatch + `release published` | Skills packaged scan |
| `docs-build-check.yml` (04-github.md:7678-7731) | PRs touching `docs/**` | `[Check] Docs Build` |
| `docs-release.yml` (04-github.md:7732-7928) | dispatch (`version`) | `[Docs] New Release Post (skeleton)` |
| `docs-snapshot.yml` (04-github.md:7929-8070) | tag push `[0-9]+.[0-9]+.[0-9]+` + dispatch | `[Docs] Publish Version (bump list)` |
| `publish-gh-pages.yml` (04-github.md:13180-13265) | `main` push + dispatch | `[Publish][Docs] GH Pages` |
| `stale.yml` + `_stale.yml` (04-github.md:14323-14354, 2458-2523) | `schedule "30 1 * * 6"` + dispatch → reusable `_stale` | `[Maintenance] Stale` via `actions/stale` v11: `days-until-stale` default `15`, `days-until-close` default `30`, `stale-label`/`exempt-label` (`stale`/`keep`) |
| `workflows/README.md` (04-github.md:2325-2456) | — | Documents PR-size-label behavior, monitoring, OIDC/minimal-permissions/caching security practices, and the `act`-tested workflow authoring checklist |

**Covers:** `.github/CODEOWNERS`, `.github/ISSUE_TEMPLATE/`, `.github/actions/`, `.github/pr-size/`, `.github/scripts/reconcile-prebuild-artifacts.py`, `.github/workflows/`, `.github/active-release-branches`, `.github/agents.json`, `.github/dependabot.yml`, `.github/linters/`, `.github/pull_request_template.md`, `.github/zizmor.yml`
