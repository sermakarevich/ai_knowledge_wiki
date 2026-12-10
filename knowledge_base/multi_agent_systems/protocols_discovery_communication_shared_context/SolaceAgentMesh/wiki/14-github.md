> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** `.github/` automates CI, release-please versioning, security/compliance gates, Docker/PyPI publishing, and repo hygiene for `solace-agent-mesh`.
## Key points
- `.github/release.md` defines the end-to-end release flow as push-to-`main` → CI → release-please PR → readiness + RC gate → GitHub Release → post-process → `publish.yaml` to PyPI/DockerHub (02-github.md:255-282, 02-github.md:488-508).
- `ci.yaml` is the context router with a `detect-context` job distinguishing regular PRs, pushes to `main`, and `release-please` PRs, then fanning out to FOSSA, test-and-coverage, Docker build, release-readiness, RC gate, status propagation, and a unified `ci-status` gate (02-github.md:1144-1162, 02-github.md:1312-1331, 02-github.md:1418-1430).
- The reusable `build-push-image.yaml` builds `linux/amd64` + `linux/arm64` in parallel, pushes per-arch tags `<version>-<short_sha>-<suffix>` to ECR, and merges a multi-arch manifest with OCI annotations (02-github.md:776-780, 02-github.md:924-937, 02-github.md:1050-1080).
- `release-readiness-check.yaml` enforces three gates — FOSSA Scan, Prisma Scan, Guardian Gate — with `check_only` (fresh scans vs. gate-only) and admin-only `skip_security_checks` bypass (02-github.md:391-423, 02-github.md:2194-2224).
- `publish.yaml` (manual `workflow_dispatch` on `version`) resolves the GitHub Release to `commit_sha`/`image_tag`, re-checks readiness in `check_only` mode, publishes `.whl`/`.tar.gz` to PyPI, and promotes the ECR multi-arch manifest to DockerHub with `skopeo copy --all` (02-github.md:462-474, 02-github.md:1513-1540, 02-github.md:1614-1660, 02-github.md:1701-1732).
- `test-and-coverage.yml` validates dependencies, runs Python tests (non-integration + integration in parallel with coverage combine), UI Storybook/lint tests, package build + `twine check`, and a combined coverage report (02-github.md:2829-2861, 02-github.md:2932-2965, 02-github.md:3039-3045, 02-github.md:3099-3117).
- UI and docs have dedicated pipelines: `gh_pages.yaml` builds `docs/` to GitHub Pages, `ui-ci.yml` path-filters `client/webui/frontend/**` then builds/tests/auto-bumps `ui-v*`, and `ui-release.yml` validates the tag and publishes `@SolaceLabs/solace-agent-mesh-ui` to GitHub Packages (02-github.md:1452-1511, 02-github.md:3181-3201, 02-github.md:3289-3369, 02-github.md:3372-3483).
---
## Release orchestration
Release Please runs standalone on every push to `main` and either opens/updates a version-bump PR or, when such a PR just merged, creates the GitHub Release + tag (02-github.md:294-310, 02-github.md:1914-1956).

Version bumps follow Conventional Commits (02-github.md:322-330):

| Commit prefix | Version bump |
|---|---|
| `feat:` | Minor (`0.x.0`) |
| `fix:` | Patch (`0.0.x`) |
| `feat!:` or `BREAKING CHANGE` | Major (`x.0.0`) — while pre-1.0, bumps minor instead |

`release-please.yaml` chains three jobs after release creation (02-github.md:1932-2025):

```
create-release → post-process-release → trigger-publish
```

Verbatim dispatch to publish (02-github.md:2003-2016):

```
workflow: publish.yaml
repo: ${{ github.repository }}
ref: main
inputs: >-
  {"version":"${{ needs.create-release.outputs.version }}","skip_docker_push":false,"push_latest":true}
```

`release-post-process.yml` checks out the tag, validates `^[0-9]+\.[0-9]+\.[0-9]+$`, resolves `commit_sha`/`short_sha`, detects release-please commits via `^chore(\(.*\))?:\ release`, then `hatch build`, attaches `dist/*.whl` + `dist/*.tar.gz` via `softprops/action-gh-release`, and rewrites notes from the generated changelog (02-github.md:2071-2085, 02-github.md:2087-2109, 02-github.md:2128-2141, 02-github.md:2160-2177).

The legacy/manual `release.yml` (`Release (PyPI & Docker)`) takes these inputs (02-github.md:2537-2580):

| Input | Type | Default | Purpose |
|---|---|---|---|
| `ref` | string, required | `main` | Git ref to release from |
| `version_bump_type` | choice `patch/minor/major` | `patch` | Bump type when `version` empty |
| `version` | string | `""` | Exact version e.g. `1.13.2`; overrides bump type |
| `skip_docker_push` | boolean | `false` | Skip Docker push |
| `tag_as_latest` | boolean | `true` | Tag image as `latest` |
| `skip_security_checks` | boolean | `false` | Skip checks (admin only) |
| `skip_rc_check` | boolean | `false` | Skip RC verification (emergency only) |

It finds the last non-`[skip ci]` commit, verifies the `RC / Integration Tests (Community)` commit status with ECR fallback, and runs FOSSA + `hatch_release_security_checks` before the PyPI release (02-github.md:2627-2646, 02-github.md:2671-2787, 02-github.md:2789-2819).

## CI router and gates
`ci.yaml` triggers on `push` to `main` and `pull_request` (`opened, synchronize, reopened`) targeting `main` (02-github.md:1147-1156). `detect-context` exports `is_release_please_pr`, `is_regular_pr`, `is_push_to_main`, `is_fork_pr`, `is_release_please_merge`, `release_version`, `pr_base_sha` (02-github.md:1163-1202), detecting a release-please merge by regex on the head commit message (02-github.md:1191-1202):

```
if [[ "$IS_PUSH_TO_MAIN" == "true" && "$HEAD_COMMIT_MESSAGE" =~ ^chore(\(.*\))?:\ release\ ([0-9]+\.[0-9]+\.[0-9]+) ]]; then
```

Per-context flow from `release.md` (02-github.md:337-388):

```
# regular PRs
detect-context → fossa_pr_scan (diff) + test-and-coverage + build-and-push (build only) → ci-status
# push to main
detect-context → test-and-coverage + build-and-push (build + push to ECR + manifest) → ci-status
# release-please PRs
detect-context → test + build+push to ECR → release-readiness (FOSSA, Prisma, Guardian) → rc-gate → propagate-release-statuses → ci-status
```

Enforcement details in `ci.yaml` (02-github.md:1203-1331): `pr-size-check` caps PRs at `max-lines: 1500`; `validate-conventional-commit` allows `feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert` with `disallowScopes: release`; `fossa_scan` runs the shared `sca-scan-and-guard.yaml` with `config_file: ".github/workflow-config.json"`; `test-and-coverage` pins `min-python-version: "3.10"`, `max-python-version: "3.13"`, `node-version: "25.5.0"`, `ui-path: "client/webui/frontend"`; `build-and-push` sets `push_to_ecr` true on push-to-main or release-please PR and `run_container_scan` on regular PRs; `rc-gate` dispatches `rc-workflow.yaml` in `SolaceDev/rc-sam-community` and waits up to `2h`, then enforces `workflow-conclusion == 'success'`.

Statuses propagated to both PR head and base SHAs (02-github.md:1371-1416):

```
['FOSSA / Release Readiness', process.env.FOSSA_STATUS],
['Prisma / Release Readiness', process.env.PRISMA_STATUS],
['Guardian / Release Readiness', process.env.GUARDIAN_STATUS],
['RC / Integration Tests (Community)', process.env.RC_STATUS],
```

The terminal `ci-status` job (`if: always()`) evaluates all upstream results as the single branch-protection gate (02-github.md:1418-1448).

## Docker build and promotion
Reusable `build-push-image.yaml` inputs/outputs (02-github.md:782-820):

| Input | Type | Default | Meaning |
|---|---|---|---|
| `ref` | string | `""` | Git ref to checkout; empty = default |
| `push_to_ecr` | boolean | `true` | Push images to ECR + create multi-arch manifest |
| `run_container_scan` | boolean | `false` | Run Prisma Cloud scan |
| `is_release_merge` | boolean | `false` | True on release-please merge; controls bare version tag |

Outputs are `version`, `short_sha` (10-char), `commit_hash`, `image_tag` (`<version>-<short_sha>`), `release_tag` (sanitised ref) (02-github.md:805-820, 02-github.md:889-906).

`prepare-metadata` derives the version via `hatch version` after `uv lock`, and forces `docker_push=true` when `push_to_ecr` is true or the event is a push to the default branch (02-github.md:858-922). `build-platform` uses matrix `ubuntu-24.04` / `ubuntu-24.04-arm` for `linux/amd64` / `linux/arm64`, tags `${image}:${version}-${short_sha}-${tag_suffix}`, and wires ECR `buildcache-${suffix}` (or per-PR `buildcache-${branch}-${suffix}` when not pushing) plus optional `INSTALL_LIBREOFFICE` build-arg and Prisma scan (02-github.md:924-1030). `merge-manifest` creates `${IMG}:${VERSION}-${SHORT_SHA}` always, plus `${IMG}:${VERSION}` and `${IMG}:${RELEASE_TAG}` only when `is_release_merge == "true"`, plus `${IMG}:${RELEASE_TAG}-${SHORT_SHA}`, with OCI `revision/created/source` annotations (02-github.md:1031-1081).

`build-push-dockerhub.yml` (`Build and Push to DockerHub`, `workflow_call` + `workflow_dispatch`) takes `version`, `commit_hash`, `push_latest` (default `true`) and in phase 1 builds per-arch `${version}-${short_sha}-${suffix}` images with ECR build-cache, then merges manifests for `${version}` (+ `latest`) and verifies via `https://hub.docker.com/v2/repositories/solace/solace-agent-mesh/tags/${VERSION}` with 5 retries and exponential backoff (02-github.md:565-619, 02-github.md:623-675, 02-github.md:680-773).

Composite action `.github/actions/push-docker/action.yml` (`Docker Push`) inputs (02-github.md:8-32):

| Input | Required | Default | Purpose |
|---|---|---|---|
| `version_tag` | true | — | Primary version tag e.g. `1.0.0` |
| `push_latest` | false | `"true"` | Also tag/push `latest` |
| `docker_username` / `docker_password` | true | — | Docker Hub auth |
| `source_registry` | false | `""` | When set, pull + re-tag instead of building |
| `source_image_tag` | false | `""` | Source tag without platform suffix |

When `source_registry != ''` it pulls `${source_registry}/solace-agent-mesh:${source_image_tag}-amd64/-arm64`, re-tags per target in `TAGS_LIST`, pushes per-arch tags, and recreates the multi-platform manifest with `docker buildx imagetools create` (02-github.md:49-96).

Manual `push-docker.yml` (`Push Docker Image (Manual Dispatch)`) takes `ref-to-checkout` (default `main`), `version`, `destination` (`ECR`/`DockerHub`, default `ECR`), `push_latest` (default `false`), `update_manifest` (default `false`); DockerHub path reuses the composite action with the `hatch version`, ECR path builds `linux/amd64,linux/arm64` with `type=gha` cache and optionally updates the `solace-cloud-manifest` DynamoDB `dev` entry (`squad: ai`, `repository: solace-agent-mesh`) (02-github.md:1750-1783, 02-github.md:1813-1876, 02-github.md:1878-1911).

## Release readiness and SCA config
`release.md` workflow table (02-github.md:283-292):

| Workflow | Trigger | Purpose |
|---|---|---|
| `ci.yaml` | Push to `main`, PRs | Tests, FOSSA (PRs), Docker build; plus readiness + RC on release-please PRs |
| `release-please.yaml` | Push to `main` | Creates/updates PRs and GitHub Releases |
| `publish.yaml` | `workflow_dispatch` | PyPI + DockerHub promotion |
| `release-readiness-check.yaml` | Called by CI and publish | FOSSA, Prisma, Guardian gates |
| `build-push-image.yaml` | Called by CI | Reusable multi-platform ECR build |
| `fossa-scan.yaml` | Manual dispatch | Ad-hoc FOSSA scan |

`release-readiness-check.yaml` inputs (02-github.md:2200-2224):

| Input | Required | Default | Meaning |
|---|---|---|---|
| `commit_sha` | true | — | SHA under evaluation |
| `version` | true | — | Candidate semver |
| `image_tag` | false | `""` | Defaults to `<version>-<short_sha>` |
| `check_only` | false | `false` | `true` = gate-only, no fresh scans |
| `skip_security_checks` | false | `false` | Admin-only bypass |

Callers: `ci.yaml` (release-please PR) uses `check_only: false`; `publish.yaml` uses `check_only: true` (02-github.md:404-431, 02-github.md:1614-1624). `check-bypass` verifies `admin` via `repos.getCollaboratorPermissionLevel`; non-admins get warnings-denied and gates enforced (02-github.md:2301-2336, 02-github.md:414-423). FOSSA uses shared `sca-scan-and-guard.yaml` with `fossa.revision=<clean_version>`, `fossa.branch=main`; Prisma scans `${registry}/${repo}:${image_tag}` then enforces with bypass-aware exit; Guardian syncs `unifiers: "fossa,prisma"` then evaluates `fail-on-blocked: "true"`; the status job maps `check_only` scans to `skipped` (02-github.md:2337-2528).

`.github/workflow-config.json` SCA policy (02-github.md:539-563):

```json
{
  "sca_scanning": {
    "enabled": true,
    "fossa": {
      "policy": {"mode": "BLOCK", "block_on": ["policy_conflict", "unlicensed_dependency"]},
      "vulnerability": {"mode": "BLOCK", "block_on": ["critical", "high"]}
    }
  }
}
```

`project_id` is `SolaceLabs_solace-agent-mesh` with `guardian.pr_scan_upload: true` (02-github.md:544-561). FOSSA context matrix (02-github.md:446-460): regular PR = diff mode + PR comment + status check; release-readiness and manual = full scan without comment/check. Manual bypass example (02-github.md:476-486): `gh workflow run publish.yaml -f version=1.19.0 -f skip_security_checks=true` (admins only). `changelog.yaml` (`Generate Github Release Notes Changelog`, `workflow_dispatch` on `from_ref`/`to_ref`, default output `RELEASE_NOTES.md`) wraps `SolaceDev/solace-public-workflows/generate-github-release-notes@main` (02-github.md:1085-1142).

## Test matrix, docs, and UI pipelines
`test-and-coverage.yml` inputs default to `git_ref: main`, Python `3.10`–`3.13`, Node `25.5.0`, `ui-path: client/webui/frontend` (02-github.md:2834-2861). Jobs (02-github.md:2868-3155): `validate-dependencies` via `validate-dependency-conflicts` on `pyproject.toml`; `test-python-matrix` (matrix currently only `max-python-version`) runs non-integration and `tests/integration/` pytest suites in parallel (`COVERAGE_FILE=.coverage.1/.2`, `--maxfail=1`), then `coverage combine/xml/report` and merges `junit-*.xml`; `test-ui` (`npm ci`, Playwright chromium cache, `npm run lint`, `npm run ci:storybook:coverage` with `NODE_OPTIONS: "--no-webstorage"`); `build-and-verify` (`npm run build`, `hatch -v build`, `twine check` on `dist/*.tar.gz` + `dist/*.whl`, ruff JSON lint); `coverage-report` combines `python-coverage/coverage.xml` + `cobertura-coverage.xml` with thresholds `50 75`.

`gh_pages.yaml` builds on `push` to `main` touching `docs/**` (plus `pull_request` on `docs/**` and manual dispatch), runs `npm ci` + `npm run build` in `docs/`, writes `docs/build/_redirects` (`/ docs/documentation/getting-started/introduction 200`), uploads `docs/build`, and deploys on push/dispatch (02-github.md:1454-1511).

`ui-ci.yml` (`CI (UI)`) first filters `client/webui/frontend/**` via `dorny/paths-filter`; on match runs lint + Storybook coverage + `npm run build-package`, reports `ui-ci-status`, and on `main` auto-bumps with `phips28/gh-action-bump-version` (`tag-prefix: "ui-v"`, `commit-message: "ci(ui): bump version to {{version}} [skip ci]"`, `PACKAGEJSON_DIR: client/webui/frontend`, SSH push of `main` + new tag), then calls `ui-release.yml` (02-github.md:3180-3201, 02-github.md:3198-3287, 02-github.md:3289-3369).

`ui-release.yml` validates `^ui-v[0-9]+\.[0-9]+\.[0-9]+.*$`, checks out the tag, verifies `package.json` version equals the tag version, renames to `@SolaceLabs/solace-agent-mesh-ui` with `publishConfig: https://npm.pkg.github.com/SolaceLabs`, and runs `npm publish` (02-github.md:3374-3483).

Repo hygiene helpers: `helper_scripts/build_frontend.py` is a Hatch `BuildHookInterface.initialize` that honors `SAM_SKIP_UI_BUILD` (verifying `config_portal/frontend/static`, `client/webui/frontend/static`, `docs/build`), otherwise requires `npm` and sequentially runs `npm ci` + `npm run build` in `config_portal/frontend`, `client/webui/frontend`, and `docs`, logging to `build.log` (02-github.md:99-226). `pull_request_template.md` requires purpose, implementation, optional design decisions, test checklist (`Manual/Unit/Integration/Known limitations`), and reviewer focus areas (02-github.md:228-253).

**Covers:** `.github/` — `actions/push-docker/action.yml`, `helper_scripts/build_frontend.py`, `pull_request_template.md`, `release.md`, `workflow-config.json`, `workflows/build-push-dockerhub.yml`, `workflows/build-push-image.yaml`, `workflows/changelog.yaml`, `workflows/ci.yaml`, `workflows/gh_pages.yaml`, `workflows/publish.yaml`, `workflows/push-docker.yml`, `workflows/release-please.yaml`, `workflows/release-post-process.yml`, `workflows/release-readiness-check.yaml`, `workflows/release.yml`, `workflows/test-and-coverage.yml`, `workflows/ui-ci.yml`, `workflows/ui-release.yml` (02-github.md:5-6).

*Truncation note: the source chunk itself truncates five files, so claims above use only the visible portion — `build-push-image.yaml` (02-github.md:1082, +1021 chars cut), `ci.yaml` (02-github.md:1449, +1038 chars cut), `release-readiness-check.yaml` (02-github.md:2529, +1047 chars cut), `release.yml` (02-github.md:2826, +3946 chars cut), `test-and-coverage.yml` (02-github.md:3156, +143 chars cut).*
