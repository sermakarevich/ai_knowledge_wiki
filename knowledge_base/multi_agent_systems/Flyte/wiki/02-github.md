[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component defines all repo automation for flyteorg/flyte — PR conventions, CI builds/checks, devbox functional tests, package publishing, releases, and bot workflows.
## Key points
- The PR template requires Tracking issue, Why/What/How-tested sections, six release-note labels (`added`, `changed`, `deprecated`, `removed`, `fixed`, `security`), and three checkboxes for docs, tests, and signed-off commits (02-github.md:9-64).
- The reusable `setup-python-env` composite action takes `python-version` (default `"3.12"`), `uv-version` (default `"0.8.4"`), and `working-directory` inputs and runs `setup-python`, `setup-uv`, then `uv sync --all-groups --frozen` on cache miss (02-github.md:85-126).
- Dependabot polls `cargo`, `gomod` (both `main` and `master`), `npm`, and `uv` daily with `exclude-paths: gen/**`, `cooldown.default-days: 5`, and `target-branch: main` (except one gomod entry on `master`) (02-github.md:147-199).
- `labeler.yml` maps branch `^main$` to label `flyte2` and `^master$` to label `flyte`, applied by the `labeler.yml` workflow via `actions/labeler@v5` with `sync-labels: false` (02-github.md:203-209, 02-github.md:1273-1281).
- `dco.yml` sets `require.members: false` with per-commit remediation allowed for both `individual` and `thirdParty` contributors (02-github.md:137-142).
- CI image flow uses `build-ci-image.yml` (Depot multi-arch `linux/amd64,linux/arm64` push, fork fallback to local amd64 `buildx` with no push) plus `check-generate.yml` (`make buf`, `make check-crate`, `make go-tidy`, `make mocks` with `git diff --exit-code` guards) and `check-helm-docs.yml` (`helm-docs v1.8.0` via `go install`) (02-github.md:306-497, 02-github.md:599-683, 02-github.md:685-746).
- `devbox.yml` pins `FLYTE_SDK_VERSION: "2.5.8"`, builds/starts a local devbox (`make devbox-build`, `make devbox-run`), waits for all `flyte` namespace deployments, then runs `.github/scripts/devbox_sdk_examples.py` against the version-matched `flyte-sdk` checkout (02-github.md:753-850, 02-github.md:211-304).
- Publishing and release workflows trigger on `v*` tags or `workflow_dispatch`: `publish-helm.yml` (`v2*`), `publish-npm.yml` (npm trusted publishing / OIDC, `gen/ts/`), `publish-python.yml` (twine to PyPI/TestPyPI from `gen/python`), `publish-rust.yml` (crates.io OIDC from `gen/rust`), `update_site.yml` (`v[0-9]+.[0-9]+.[0-9]+` dispatch to `flyteorg.github.io`), and manual v1 workflows for releases, `flyteidl`, and manifests (02-github.md:1325-1431, 02-github.md:1433-1513, 02-github.md:1515-1595, 02-github.md:1597-1669, 02-github.md:1782-1810, 02-github.md:1812-2003, 02-github.md:2005-2087, 02-github.md:2089-2143).
---
## PR conventions and repo config
PRs follow `.github/PULL_REQUEST_TEMPLATE.md` (02-github.md:6-80):

```
## Tracking issue
## Why are the changes needed?
## What changes were proposed in this pull request?
## How was this patch tested?
### Labels
### Setup process
### Screenshots
## Check all the applicable boxes
## Related PRs
## Stack
## Docs link
```

| Item | Exact value (02-github.md:44-64) |
|---|---|
| Labels | `added`, `changed`, `deprecated`, `removed`, `fixed`, `security` |
| Checkboxes | `I updated the documentation accordingly.` / `All new and existing tests passed.` / `All commits are signed-off.` |
| Stack | `git town` `<!-- branch-stack -->` placeholder |

Repo-level config:

```
# .github/dco.yml (02-github.md:137-142)
require:
  members: false
allowRemediationCommits:
  individual: true
  thirdParty: true
```

```
# .github/labeler.yml (02-github.md:203-209)
flyte2:
  - base-branch: ['^main$']
flyte:
  - base-branch: ['^master$']
```

Dependabot (`02-github.md:147-199`): five entries, all `schedule.interval: "daily"`, `exclude-paths: ["gen/**"]`, `cooldown.default-days: 5`; ecosystems `cargo:/`, `gomod:/` (×2, `main` + `master`), `npm:/`, `uv:/`.

## Reusable action
`.github/actions/setup-python-env/action.yml` (02-github.md:82-132):

| Input | `required` | `default` |
|---|---|---|
| `python-version` | `true` | `"3.12"` |
| `uv-version` | `true` | `"0.8.4"` |
| `working-directory` | `false` | `""` |

Steps (`using: "composite"`, 02-github.md:102-131):

```
- uses: actions/setup-python@v5
  with:
    python-version: ${{ inputs.python-version }}
- uses: astral-sh/setup-uv@v6  # id: setup-uv, enable-cache: 'true'
- run: uv sync --all-groups --frozen   # if cache-hit == 'false'
- run: uv pip list                      # if cache-hit == 'true'
```

## CI build and check workflows
`build-ci-image.yml` (02-github.md:306-497): triggers on `push`/`pull_request` to `main` touching `gen.Dockerfile` or itself, plus `workflow_dispatch(force_rebuild)`; env `REGISTRY: ghcr.io`, `IMAGE_NAME: ${{ github.repository }}/ci`; fork PRs (`IS_FORK`) skip Depot/OIDC and only `buildx` amd64 without push (02-github.md:331-338, 02-github.md:408-423); non-forks validate `DEPOT_PROJECT_ID`, build/push multi-arch `linux/amd64,linux/arm64` via `depot/build-push-action@v1`, and comment the `pr-N`/`latest`/`v2` tag back on same-repo PRs (02-github.md:395-406, 02-github.md:424-496).

`check-generate.yml` (02-github.md:499-683): `setup` job picks `ghcr.io/flyteorg/flyte/ci:pr-${PR_NUMBER}` only for internal PRs touching `gen.Dockerfile|Dockerfile.ci|build-ci-image.yml`, else `.../ci:v2`, waiting up to 60×20s for `build-ci-image.yml` (02-github.md:526-597); then `check-generate` runs `make buf` + `git diff --exit-code -- ':!gen/rust/Cargo.lock' ':!*/mocks/*' ':!*/gocachemocks/*' ':!go.mod' ':!go.sum'` + `make check-crate`, `check-go-tidy` runs `make go-tidy`, `check-mocks` runs `make mocks` (02-github.md:633-683).

`check-helm-docs.yml` (02-github.md:685-746): on PRs touching `charts/flyte-binary/**`; `HELM_DOCS_VERSION: v1.8.0` installed via `go install "github.com/norwoodj/helm-docs/cmd/helm-docs@${HELM_DOCS_VERSION}"` (deliberately no release-binary footer), regenerates `charts/flyte-binary` and `charts/flyte-core` READMEs and fails unless both diffs are empty (02-github.md:690-745).

`go-tests.yml` (02-github.md:1174-1255): matrix of 10 components — `flyteplugins`, `flytestdlib`, `runs` (`$(go list ./runs/... | grep -v /test)`), `runs-api-integration` (`./runs/test/api/...`), `executor` (`needs-envtest: true`), `flytecopilot`, `dataproxy`, `flyteidl2`, `actions`, `manager` — each `go test -race -coverprofile=coverage.out -covermode=atomic`, coverage uploaded with 7-day retention (02-github.md:1195-1254).

`flyte-binary-v2.yml` (02-github.md:852-1144, truncated): `test-bootstrap` lints/tests `docker/devbox-bundled/bootstrap`; `build-and-push-single-binary-image` exports per-arch tarballs to `docker/devbox-bundled/images/tar/{arm64,amd64}` and pushes `ghcr.io/.../flyte-binary-v2` (`nightly` on `main` push, `latest` on dispatch, long SHA) gated by `PUSH_IMAGES`; `build-and-push-devbox-bundled-image` publishes `flyte-demo`/`flyte-devbox`/`flyte-sandbox-v2` CPU multi-arch plus GPU tags. Truncated in chunk — remainder of GPU/devbox steps not visible (02-github.md:1142-1144).

## Devbox functional tests
`devbox.yml` (02-github.md:748-850) + driver `.github/scripts/devbox_sdk_examples.py` (02-github.md:211-304):

```
env:
  FLYTE_SDK_VERSION: "2.5.8"   # pinned so failures point at backend, not SDK drift
```

Flow: reclaim disk (`rm -rf /usr/share/dotnet /opt/ghc ...`), `setup-go 1.25`, `make devbox-build FLYTE_ARCHES=amd64`, `make devbox-run`, `rollout status` every deployment in namespace `flyte`, install `flyte==2.5.8`, checkout `flyteorg/flyte-sdk@v2.5.8` to `flyte-sdk`, `flyte create config --endpoint localhost:30080 --project flytesnacks --domain development --builder local --insecure`, then `python .github/scripts/devbox_sdk_examples.py flyte-sdk` (02-github.md:780-850).

Driver semantics (verbatim, 02-github.md:226-303): `RUN_TIMEOUT_SECS = 900`; `submit()` via `flyte.with_runcontext(...).run.aio`; `wait_for_result()` re-enters `run.wait.aio(quiet=True)` until `run.action.done()`, checks `run.action.phase != ActionPhase.SUCCEEDED`; manifest covers `basics/hello` (`x_list 1..10`), `basics/no_outputs`, `basics/file_local` (uploaded `File.from_local_sync`); runs submitted up front and awaited with `asyncio.gather(..., return_exceptions=True)`.

## Publishing, releases, and site
| Workflow | Trigger | What it does (chunk lines) |
|---|---|---|
| `publish-helm.yml` | `push` tags `v2*` | Depot multi-arch `flyte-binary-v2` + `make tag-helm` + `stefanprodan/helm-gh-pages@v1.4.1` (02-github.md:1328-1431) |
| `publish-npm.yml` | `push` tags `v*` + `workflow_dispatch{tag}` | `gen/ts/`: `node 24.x`, `npm@11`, `npm ci`, `VERSION=$VERSION make update_npmversion`, `npm publish --access=public` via OIDC trusted publishing, no `NODE_AUTH_TOKEN` (02-github.md:1436-1513) |
| `publish-python.yml` | `push` tags `v*`, PRs touching workflow/`gen/python/**` | container `ghcr.io/flyteorg/flyte/ci:v2`, `SETUPTOOLS_SCM_PRETEND_VERSION` from tag (`1.2.3-b1`→`1.2.3b1`, PRs `0.0.0.dev0`), `uv run python -m build`, twine to TestPyPI or PyPI via `PUBLISH_TO_TESTPYPI` var (02-github.md:1518-1595) |
| `publish-rust.yml` | `push` tags `v*` | container `ci:v2`, `gen/rust`: semver rewrite (`1.2.3b1`→`1.2.3-b1`), `cargo package --allow-dirty`, `rust-lang/crates-io-auth-action@v1` OIDC, `cargo publish --allow-dirty` (02-github.md:1597-1669) |
| `update_site.yml` | `push` tags `v[0-9]+.[0-9]+.[0-9]+` | `VERSION=$(echo $GITHUB_REF \| sed 's#.*/v##')` then `peter-evans/repository-dispatch@v2` to `flyteorg/flyteorg.github.io` event `release` (02-github.md:1785-1810) |
| `v1-create_release.yml` | `workflow_dispatch{version}` | creates `refs/tags/<version>` + per-component tags (`datacatalog,flyteadmin,flytecopilot,flyteplugins,flytepropeller,flytestdlib`), reuses `publish-images.yml`, retags `flyte-binary-release`/`*-release`, helm via `make prepare_artifacts`, manifests via GoReleaser (02-github.md:1815-2003) |
| `v1-flyteidl-release.yml` | `workflow_dispatch{version}` | creates `refs/tags/flyteidl/<version>`, then `flyteidl/` PyPI (`python -m build; twine upload`) and npm (`make update_npmversion; npm publish`) jobs (02-github.md:2008-2087) |
| `v1-generate_flyte_manifest.yml` | `workflow_dispatch{next-version}` | `make release_automation` + `make helm`, opens PR via `peter-evans/create-pull-request@v3` on `flyte-bot-update-releases` labeled `helm` for `flyte-maintainers` (02-github.md:2092-2143) |

## Repo automation (bots and guards)
- `git_town.yml` (02-github.md:1146-1172): on any PR, `git-town/action@v1` with `main-branch: 'main'`, `skip-single-stacks: true`, same-repo only; renders the branch stack.
- `labeler.yml` workflow (02-github.md:1257-1281): on `pull_request_target [opened, reopened, synchronize]` runs `actions/labeler@v5` with `configuration-path: .github/labeler.yml`, `sync-labels: false`; header comment states `pull_request_target` is safe because no untrusted code is checked out.
- `pr-quality.yml` (02-github.md:1283-1323): on `pull_request_target [opened, reopened]`, `peakoss/anti-slop@v0.3.0` with `max-failures: 4`, `close-pr: false`, `lock-pr: false`, label `Code agent slop`, and disabled `min-profile-completeness: 0`, `require-final-newline: false`, `max-added-comments: 0`.
- `regenerate-on-comment.yml` (02-github.md:1671-1751): on `issue_comment [created]` where body is `/regen` or `:repeat:` from `OWNER`/`MEMBER`, checks out PR head, picks `ci:pr-N` or `ci:v2` image, runs `make gen-local` in-container, commits `chore: regenerate files via workflow`.
- `selfassign.yml` (02-github.md:1753-1780): on `issue_comment [created]` with body `#take` or `#self-assign`, `curl` assigns the commenter via `/issues/{number}/assignees`.

**Covers:** `.github/PULL_REQUEST_TEMPLATE.md`, `.github/actions/setup-python-env/action.yml`, `.github/dco.yml`, `.github/dependabot.yml`, `.github/labeler.yml`, `.github/scripts/devbox_sdk_examples.py`, `.github/workflows/build-ci-image.yml`, `.github/workflows/check-generate.yml`, `.github/workflows/check-helm-docs.yml`, `.github/workflows/devbox.yml`, `.github/workflows/flyte-binary-v2.yml` (truncated in chunk at 02-github.md:1142-1144), `.github/workflows/git_town.yml`, `.github/workflows/go-tests.yml`, `.github/workflows/labeler.yml`, `.github/workflows/pr-quality.yml`, `.github/workflows/publish-helm.yml`, `.github/workflows/publish-npm.yml`, `.github/workflows/publish-python.yml`, `.github/workflows/publish-rust.yml`, `.github/workflows/regenerate-on-comment.yml`, `.github/workflows/selfassign.yml`, `.github/workflows/update_site.yml`, `.github/workflows/v1-create_release.yml`, `.github/workflows/v1-flyteidl-release.yml`, `.github/workflows/v1-generate_flyte_manifest.yml`
