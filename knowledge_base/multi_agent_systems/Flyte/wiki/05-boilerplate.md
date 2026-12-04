> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# boilerplate
**In one sentence:** The `boilerplate` component is a vendored copy of shared `flyteorg/boilerplate` scaffolding that distributes Make targets, shell scripts, CI workflows, lint/test configs, and git hooks into every Flyte repo.
## Key points
- `boilerplate` is a managed-code sync: almost every script carries `WARNING: THIS FILE IS MANAGED IN THE 'BOILERPLATE' REPO` and only `flyteorg/boilerplate` may be edited (`boilerplate/flyte/docker_build/Makefile:1-3`, `boilerplate/update.sh:1-4`).
- The root sync driver `boilerplate/update.sh` clones `https://github.com/flyteorg/boilerplate.git`, reads per-line directories from `boilerplate/update.cfg`, copies each into place, and executes that module's `update.sh` when present (`boilerplate/update.sh:15-18`, `boilerplate/update.sh:36-70`).
- `docker_build` provides `make docker_build` (local build) and `make dockerhub_push` (registry push) via `IMAGE_NAME=$$REPOSITORY ./boilerplate/flyte/docker_build/docker_build.sh` (`boilerplate/flyte/docker_build/Makefile:6-11`).
- `docker_build.sh` tags images `<IMAGE_NAME>:<GIT_SHA>[-<BUILD_PHASE>]`, adds a semver tag from `git describe --tags --exact-match` when present, refuses to push with unstaged changes, and logs in with `DOCKER_REGISTRY_USERNAME`/`DOCKER_REGISTRY_PASSWORD` (`boilerplate/flyte/docker_build/docker_build.sh:18-38`, `boilerplate/flyte/docker_build/docker_build.sh:43-66`).
- `end2end` runs flytesnacks functional tests: `end2end_execute` exports `FLYTESNACKS_PRIORITIES ?= P0` and resolves `FLYTESNACKS_VERSION` from the GitHub releases API, then invokes `pytest ./boilerplate/flyte/end2end/test_run.py` with `--flytesnacks_release_tag`, `--priorities`, `--config_file`, `--return_non_zero_on_failure` (`boilerplate/flyte/end2end/Makefile:2-10`).
- `golang_test_targets/Makefile` standardizes `download_tooling`, `generate`, `lint` (`golangci-lint run $(LINT_FLAGS) --timeout=5m -v`), `lint-fix`, `test_unit` (`go test -cover ./... -race`), `test_benchmark`, `test_unit_cover`, `test_unit_visual`, and `test_unit_codecov` (`boilerplate/flyte/golang_test_targets/Makefile:10-56`).
- `precommit` installs `prepare-commit-msg` (auto-appends `Signed-off-by:` DCO trailer) and `pre-push` (rejects pushed ranges lacking `Signed-off-by:` via `git rev-list --no-merges --grep`) symlinked into `${DOT_GIT_DIR}/hooks` (`boilerplate/flyte/precommit/hooks/prepare-commit-msg:6-15`, `boilerplate/flyte/precommit/hooks/pre-push:28-40`, `boilerplate/flyte/precommit/update.sh:39-52`).
- `github_workflows` ships `master.yml` (patch-bump tag + Docker push tagged `latest,<sha>,<tag>`), `pull_request.yml` (build/push tagged `<sha>`), `stale.yml` (PRs stale after 120 days, closed after 7, labelled `wontfix`), and `boilerplate_automation.yml` (`make update_boilerplate` + `create-pull-request`) (`boilerplate/flyte/github_workflows/master.yml:15-31`, `boilerplate/flyte/github_workflows/pull_request.yml:9-19`, `boilerplate/flyte/github_workflows/stale.yml:4-8`, `boilerplate/flyte/github_workflows/boilerplate_automation.yml:8-14`).
---
## code_of_conduct
Copies the LF AI Foundation conduct text into the repo root (`boilerplate/flyte/code_of_conduct/update.sh:11`):

```
cp ${DIR}/CODE_OF_CONDUCT.md ${DIR}/../../../CODE_OF_CONDUCT.md
```

| File | Content |
|---|---|
| `boilerplate/flyte/code_of_conduct/CODE_OF_CONDUCT.md:1` | `This project is governed by LF AI Foundation's [code of conduct](https://lfprojects.org/policies/code-of-conduct/).` |
| `boilerplate/flyte/code_of_conduct/README.rst:1-2` | `CODE OF CONDUCT / ~~~~~~~~~~~~~~~` |

**Covers:** `boilerplate/flyte/code_of_conduct/`

## docker_build
Enable by adding `flyteorg/docker_build` to `boilerplate/update.cfg` and including the Makefile after `REPOSITORY` is set (`boilerplate/flyte/docker_build/Readme.rst:13-19`):

```
REPOSITORY=<myreponame>
include boilerplate/flyte/docker_build/Makefile
```

Verbatim targets (`boilerplate/flyte/docker_build/Makefile:5-11`):

```
.PHONY: docker_build
docker_build:
	IMAGE_NAME=$$REPOSITORY ./boilerplate/flyte/docker_build/docker_build.sh

.PHONY: dockerhub_push
dockerhub_push:
	IMAGE_NAME=flyteorg/$$REPOSITORY REGISTRY=docker.io ./boilerplate/flyte/docker_build/docker_build.sh
```

Key script behavior (`boilerplate/flyte/docker_build/docker_build.sh:16-44`):

```
if [ -n "$REGISTRY" ]; then
  CHANGED=$(git status --porcelain)
  if [ -n "$CHANGED" ]; then
    echo "Please commit git changes before pushing to a registry"
    exit 1
  fi
fi
GIT_SHA=$(git rev-parse HEAD)
IMAGE_TAG_SUFFIX=""
if [ -n "$BUILD_PHASE" ]; then
  IMAGE_TAG_SUFFIX="-${BUILD_PHASE}"
fi
IMAGE_TAG_WITH_SHA="${IMAGE_NAME}:${GIT_SHA}${IMAGE_TAG_SUFFIX}"
RELEASE_SEMVER=$(git describe --tags --exact-match "$GIT_SHA" 2>/dev/null) || true
docker build -t "$IMAGE_TAG_WITH_SHA" --target=${BUILD_PHASE} .
```

Registry push path uses `DOCKER_REGISTRY_USERNAME`/`DOCKER_REGISTRY_PASSWORD` for `docker login`, then pushes the SHA tag and, when the commit has an exact tag, the semver tag (`boilerplate/flyte/docker_build/docker_build.sh:47-66`).

**Covers:** `boilerplate/flyte/docker_build/`

## end2end
Make entrypoint (`boilerplate/flyte/end2end/Makefile:2-14`):

```
end2end_execute: export FLYTESNACKS_PRIORITIES ?= P0
end2end_execute: export FLYTESNACKS_VERSION ?= $(shell curl --silent "https://api.github.com/repos/flyteorg/flytesnacks/releases/latest" | jq -r .tag_name)
end2end_execute:
	pytest ./boilerplate/flyte/end2end/test_run.py \
		--flytesnacks_release_tag=$(FLYTESNACKS_VERSION) \
		--priorities=$(FLYTESNACKS_PRIORITIES) \
		--config_file=./boilerplate/flyte/end2end/functional-test-config.yaml \
		--return_non_zero_on_failure
```

| CLI flag (`boilerplate/flyte/end2end/conftest.py:3-31`) | Required | Default |
|---|---|---|
| `--flytesnacks_release_tag` | yes | — |
| `--priorities` | yes | — |
| `--config_file` | yes | — |
| `--return_non_zero_on_failure` | no (`store_true`) | `False` |
| `--terminate_workflow_on_failure` | no (`store_true`) | `False` |
| `--test_project_name` | no | `flytesnacks` |
| `--test_project_domain` | no | `development` |
| `--cluster_pool_name` | no | `None` |

Default admin endpoint (`boilerplate/flyte/end2end/functional-test-config.yaml:1-5`):

```yaml
admin:
  endpoint: dns:///localhost:30080
  authType: Pkce
  insecure: true
```

Runner logic (`boilerplate/flyte/end2end/test_run.py:1-57`): `WAIT_TIME = 10`, `MAX_ATTEMPTS = 200`; `execute_workflow()` fetches `remote.fetch_workflow(name, version)` and calls `remote.execute(wf, inputs=inputs, wait=False, cluster_pool=cluster_pool_name)`; `schedule_workflow_groups()` polls `executions_finished()`/`sync_executions()` and marks a group passing iff every execution reaches `WorkflowExecutionPhase.SUCCEEDED`. Manifest source (`boilerplate/flyte/end2end/test_run.py:141-156`):

```
manifest_url = (
    "https://raw.githubusercontent.com/flyteorg/flytesnacks/"
    f"{flytesnacks_release_tag}/flyte_tests_manifest.json"
)
```

The test asserts `results == [{"label": "core", "status": "passing", "color": "green"}]` (`boilerplate/flyte/end2end/test_run.py:216`).

**Covers:** `boilerplate/flyte/end2end/`

## flyte_golang_compile
Enable pattern (`boilerplate/flyte/flyte_golang_compile/Readme.rst:13-16`):

```
.PHONY: compile_linux
compile_linux:
  PACKAGES={{ *your packages }} OUTPUT={{ /path/to/output }} ./boilerplate/flyte/flyte_golang_compile.sh
```

Template requires `PACKAGES` and `OUTPUT`, stamps version info, and cross-compiles (`boilerplate/flyte/flyte_golang_compile/flyte_golang_compile.Template:6-27`):

```
if [ -z "$PACKAGES" ]; then
  echo "PACKAGES environment VAR not set"
  exit 1
fi
if [ -z "$OUTPUT" ]; then
  echo "OUTPUT environment VAR not set"
  exit 1
fi
GIT_SHA=$(git rev-parse HEAD)
RELEASE_SEMVER=$(git describe --tags --exact-match $GIT_SHA 2>/dev/null)
CURRENT_PKG=github.com/flyteorg/{{ REPOSITORY }}
VERSION_PKG="${CURRENT_PKG}/vendor/github.com/flyteorg/flytestdlib"
LDFLAGS="-X ${VERSION_PKG}/version.Build=${GIT_SHA} -X ${VERSION_PKG}/version.Version=${RELEASE_SEMVER}"
GOOS=linux GOARCH=amd64 CGO_ENABLED=0 go build -ldflags "$LDFLAGS" -o "$OUTPUT" "$PACKAGES"
```

`update.sh` renders the template per repo (`boilerplate/flyte/flyte_golang_compile/update.sh:8`):

```
sed -e "s/{{REPOSITORY}}/${REPOSITORY}/g" ${DIR}/flyte_golang_compile.Template > ${DIR}/flyte_golang_compile.sh
```

**Covers:** `boilerplate/flyte/flyte_golang_compile/`

## github_workflows
Enable: add `flyteorg/github_workflows` to `boilerplate/update.cfg` and add a `package_name` GitHub secret; images push to `docker.pkg.github.com/flyteorg/<repo>/<package_name>` plus a `-stages` cache repo (`boilerplate/flyte/github_workflows/Readme.rst:5-14`). `update.sh` renders `master.yml`/`pull_request.yml` with `{{REPOSITORY}}` substitution and copies `stale.yml` (`boilerplate/flyte/github_workflows/update.sh:12-18`):

```
sed -e "s/{{REPOSITORY}}/${REPOSITORY}/g" ${DIR}/master.yml > ${DIR}/../../../.github/workflows/master.yml
sed -e "s/{{REPOSITORY}}/${REPOSITORY}/g" ${DIR}/pull_request.yml > ${DIR}/../../../.github/workflows/pull_request.yml
cp ${DIR}/stale.yml ${DIR}/../../../.github/stale.yml
```

| Workflow file | Trigger | Action |
|---|---|---|
| `boilerplate_automation.yml:2-3` | `workflow_dispatch` | `make update_boilerplate`, then `peter-evans/create-pull-request@v3` on branch `flyte-bot-update-boilerplate` |
| `master.yml:3-6` | push to `master` | `anothrNick/github-tag-action@1.17.2` with `WITH_V: true`, `DEFAULT_BUMP: patch`; Docker push tagged `latest,<sha>,<tag>` |
| `pull_request.yml:3-4` | `pull_request` | Docker build/push tagged `<github.sha>` |
| `stale.yml:4-8,28,48` | probot-stale schedule | `daysUntilStale: 120`, `daysUntilClose: 7`, `staleLabel: wontfix`, `only: pulls`, `limitPerRun: 30` |

**Covers:** `boilerplate/flyte/github_workflows/`

## golang_support_tools
Pins tool versions in a separate module (`boilerplate/flyte/golang_support_tools/go.mod:1-9`): `module github.com/flyteorg/boilerplate`, `go 1.26.5`, direct requires `github.com/alvaroloes/enumer v1.1.2`, `github.com/flyteorg/flyte/flytestdlib v1.11.0`, `github.com/golangci/golangci-lint/v2 v2.12.2`, `github.com/pseudomuto/protoc-gen-doc v1.4.1`, `github.com/vektra/mockery/v3 v3.7.0`. Tool imports (`boilerplate/flyte/golang_support_tools/tools.go:1-14`):

```go
//go:build tools
// +build tools
package tools
import (
	_ "github.com/alvaroloes/enumer"
	_ "github.com/golangci/golangci-lint/v2/cmd/golangci-lint"
	_ "github.com/pseudomuto/protoc-gen-doc/cmd/protoc-gen-doc"
	_ "github.com/vektra/mockery/v3"
	_ "github.com/flyteorg/flyte/flytestdlib/cli/pflags"
)
```

Installer pins (`boilerplate/flyte/golang_test_targets/download_tooling.sh:17-24` region of chunk): `github.com/vektra/mockery/v3@v3.7.0`, `github.com/golangci/golangci-lint/v2/cmd/golangci-lint@v2.12.2`, `github.com/daixiang0/gci`, `github.com/alvaroloes/enumer`, `github.com/pseudomuto/protoc-gen-doc/cmd/protoc-gen-doc`, plus `make -C "${REPO_ROOT}/flytestdlib" compile` and copying `flytestdlib/bin/pflags` into `$(go env GOPATH)/bin`.

Truncated in chunk: `boilerplate/flyte/golang_support_tools/go.mod` (341 lines shown, ~5733 further characters cut) and `boilerplate/flyte/golang_support_tools/go.sum` (904 lines shown, ~72409 further characters cut); only the head of each dependency list was available.

**Covers:** `boilerplate/flyte/golang_support_tools/`

## golang_test_targets
Verbatim Make targets (`boilerplate/flyte/golang_test_targets/Makefile:10-56`):

```
.PHONY: download_tooling
download_tooling:
	@../boilerplate/flyte/golang_test_targets/download_tooling.sh
.PHONY: generate
generate: download_tooling
	@../boilerplate/flyte/golang_test_targets/go-gen.sh
.PHONY: lint
lint: download_tooling
	GL_DEBUG=linters_output,env golangci-lint run $(LINT_FLAGS) --timeout=5m -v
.PHONY: lint-fix
lint-fix: LINT_FLAGS=--fix
lint-fix: lint
.PHONY: test_unit
test_unit:
	go test -cover ./... -race
.PHONY: test_benchmark
test_benchmark:
	go test -bench . ./...
.PHONY: test_unit_cover
test_unit_cover:
	go test ./... -coverprofile /tmp/cover.out -covermode=count
	go tool cover -func /tmp/cover.out
.PHONY: test_unit_visual
test_unit_visual:
	go test ./... -coverprofile /tmp/cover.out -covermode=count
	go tool cover -html=/tmp/cover.out
.PHONY: test_unit_codecov
test_unit_codecov:
	go test ./... -race -coverprofile=coverage.txt -covermode=atomic
```

`go-gen.sh` runs `go generate ./...` + `go mod tidy`, and with `DELTA_CHECK` set fails when `git status --porcelain` is dirty (`boilerplate/flyte/golang_test_targets/go-gen.sh:6-23`).

**Covers:** `boilerplate/flyte/golang_test_targets/`

## golangci_file
Ships a pinned lint config, version `"2"`, with formatters `gofmt`/`goimports` and `generated: lax` exclusions (`boilerplate/flyte/golangci_file/.golangci.yml:7-42`):

```yaml
version: "2"
run:
  allow-parallel-runners: true
linters:
  default: none
  enable:
    - copyloopvar
    - dupl
    - errcheck
    - ginkgolinter
    - goconst
    - gocyclo
    - govet
    - ineffassign
    - lll
    - misspell
    - nakedret
    - prealloc
    - revive
    - staticcheck
    - unconvert
    - unparam
    - unused
```

Install is a single copy (`boilerplate/flyte/golangci_file/update.sh:12-13`): `cp ${DIR}/.golangci.yml ${DIR}/../../../.golangci.yml`.

**Covers:** `boilerplate/flyte/golangci_file/`

## precommit
Setup target (`boilerplate/flyte/precommit/Makefile:7-8`): `setup-precommit:` runs `@boilerplate/flyte/precommit/update.sh`. DCO signoff append (`boilerplate/flyte/precommit/hooks/prepare-commit-msg:6-15`):

```
COMMIT_MESSAGE_FILE="$1"
AUTHOR=$(git var GIT_AUTHOR_IDENT)
SIGNOFF=$(echo $AUTHOR | sed -n 's/^\(.*>\).*$/Signed-off-by: \1/p')
if ! $(grep -qs "^$SIGNOFF" "$COMMIT_MESSAGE_FILE") ; then
  echo  "\n$SIGNOFF" >> "$COMMIT_MESSAGE_FILE"
fi
```

Pre-push DCO gate (`boilerplate/flyte/precommit/hooks/pre-push:4-8,28-40`): sentinel `DUMMY_SHA=0000000000000000000000000000000000000000`; new branches check `RANGE="$LOCAL_SHA~1..$LOCAL_SHA"`, updates check `RANGE="$REMOTE_SHA..$LOCAL_SHA"`; any commit in range without `^Signed-off-by:` causes `ERROR: The following commits do not have DCO signoff` and exit 1.

**Covers:** `boilerplate/flyte/precommit/`

## pull_request_template
Provides a checklist PR template requiring title bump tags (`#patch`/`#minor`/`#major`), `TL;DR`, Type (`Bug Fix`/`Feature`/`Plugin`), requirements checklist (`Code completed`, `Smoke tested`, `Unit tests added`, `Code documentation added`, pending-issue link), and `fixes https://github.com/flyteorg/flyte/issues/<number>` (`boilerplate/flyte/pull_request_template/pull_request_template.md:1-36`). Install (`boilerplate/flyte/pull_request_template/update.sh:13`): `cp ${DIR}/pull_request_template.md ${DIR}/../../../pull_request_template.md`.

**Covers:** `boilerplate/flyte/pull_request_template/`

## update driver
Root sync loop (`boilerplate/update.sh:15-21,36-61`):

```
OUT="$(mktemp -d)"
trap 'rm -fr $OUT' EXIT
git clone https://github.com/flyteorg/boilerplate.git "${OUT}"
CONFIG_FILE="${DIR}/update.cfg"
if [ ! -f "$CONFIG_FILE" ]; then
  echo "$CONFIG_FILE not found."
  exit 1
fi
if [ -z "$REPOSITORY" ]; then
  echo "$REPOSITORY is required to run this script"
  exit 1
fi
```

Per-line rules: skip `#`-comment and blank lines; reject lines with a second non-comment token; validate `${OUT}/boilerplate/${directory}` exists; `rm -rf` + `cp -r` the module; run its `update.sh` when present.

**Covers:** `boilerplate/update.sh`

**Covers:** `boilerplate/` (37 source files: `flyte/code_of_conduct`, `flyte/docker_build`, `flyte/end2end`, `flyte/flyte_golang_compile`, `flyte/github_workflows`, `flyte/golang_support_tools`, `flyte/golang_test_targets`, `flyte/golangci_file`, `flyte/precommit`, `flyte/pull_request_template`, root `boilerplate/update.sh`)
