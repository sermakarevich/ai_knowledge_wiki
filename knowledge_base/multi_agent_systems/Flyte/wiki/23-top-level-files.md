> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** The repo-root files define what is ignored, generated, mocked, linted, owned, and how the polyglot (Go/Python/Rust/TS) build environment is constructed.
## Key points
- `.dockerignore` excludes VCS metadata (`.git`), CI config (`.github`), generated code (`gen/python/`, `gen/rust/`, `gen/ts/`), and dependency/build outputs (`node_modules/`, `target/`) from Docker build context (`.dockerignore:1-14`).
- `.gitignore` excludes local/build artifacts (`_build/`, `build/`, `dist/`, `vendor/`, `**/bin/`) plus derived docs and chart locks (`/charts/flyte/Chart.lock`, `docs/api/flytectl`) while explicitly un-ignoring `!flyteidl/protos/docs` (`.gitignore:4-16,22-25`).
- `.gitattributes` marks `gen/**` and `**/mocks/mocks.go` as `linguist-generated=true` so GitHub hides them in diffs (`.gitattributes:2-5`).
- `.mockery.yaml` pins mock generation to `structname: '{{.InterfaceName}}'`, `pkgname: mocks`, `filename: "mocks.go"`, `template: testify` with `unroll-variadic: true`, then maps ~19 Go packages to output dirs (`.mockery.yaml:1-7,127-145`).
- `buf.yaml` declares module `buf.build/flyteorg/flyte`, deps on `googleapis` and `protovalidate:v0.14.1`, and lint exceptions plus per-file RPC/service-name ignores (e.g. `tracked_run_service.proto`) (`buf.yaml:1-10,12-22`).
- Per-language `buf.gen.*.yaml` files route the same protos to `gen/go`, `gen/python`, `gen/rust/src`, and `gen/ts` via remote plugins (Go + gateway/OpenAPIv2, Python + pyi + gRPC, Rust prost/tonic, TS es `target=ts`) (`buf.gen.go.yaml:12-26`, `buf.gen.python.yaml:10-19`, `buf.gen.rust.yaml:8-15`, `buf.gen.ts.yaml:8-13`).
- `CODEOWNERS` sets default owner `* @flyteorg/flyte2-contributors` and requires `@flyteorg/flyteidl2-contributors` for `/flyteidl2/` (`CODEOWNERS:6-9`).
- `gen.Dockerfile` (multi-stage, `TARGETARCH`/`TARGETOS`) pins `GO_VERSION=1.26.5`, `PYTHON_VERSION=3.12.9`, `NODE_VERSION=20.18.3`, `RUST_VERSION=1.85.0`, `BUF_VERSION=1.58.0`, `MOCKERY_VERSION=3.7.0` and verifies them at build end (`gen.Dockerfile:9-16,113-123`); `go.Makefile` provides shared `SERVICE_NAME`/`CMD_PATH`/`BIN_DIR` service targets (`build`, `test -race -cover`, `lint`, `clean`) (`go.Makefile:1-6,74-77,96-103`).
---
## Ignore and diff-visibility files
`.dockerignore` (40 lines) keeps images lean and hermetic:

```
# Git
.git
.gitignore
.gitattributes

# CI/CD
.github

# Generated files
gen/python/
gen/rust/
gen/ts/
```

Dependency, IDE, OS, log, and coverage exclusions (`.dockerignore:22-40`):

```
node_modules/
target/
**/Cargo.lock
*.pyc
__pycache__/
.kube/
.vscode/
.idea/
.DS_Store
*.log
coverage/
```

`.gitignore` (51 lines) covers local tooling and derived outputs (`.gitignore:1-16`):

```
.kube/
.idea
_build/
_bin/
build/
.tmp_build/
.vscode/
*.swp
*.swo
.DS_Store
_repos/
```

plus docs/charts/python/rust carve-outs and re-inclusion (`.gitignore:17-25,30-51`):

```
!flyteidl/protos/docs
/charts/flyte/Chart.lock
docs/api/flytectl
empty-config.yaml
**/rust/target
node_modules
.claude/
.flyte/
```

`.gitattributes` (5 lines), verbatim:

```
gen/** linguist-generated=true
**/mocks/mocks.go linguist-generated=true
```

## Mock generation (`.mockery.yaml`)
Global header pins naming and template (`.mockery.yaml:1-7`):

```yaml
log-level: warn
structname: '{{.InterfaceName}}'
pkgname: mocks
filename: "mocks.go"
template: testify
template-data:
  unroll-variadic: true
```

| Package | `all` | `dir` | Selected `interfaces` |
|---|---|---|---|
| `.../pluginmachinery/catalog` | true | `flyteplugins/.../catalog/mocks` | — (all) |
| `.../pluginmachinery/core` | true | `flyteplugins/.../core/mocks` | — |
| `.../flytestdlib/storage` | false | `flytestdlib/storage/mocks` | `ComposedProtobufStore`, `Metadata`, `RawStore`, `ReferenceConstructor` |
| `.../gen/go/flyteidl2/service` | true | `gen/go/flyteidl2/service/mocks` | — (`include-auto-generated: true`) |
| `.../pluginmachinery/secret` | false | `.../secret/mocks` | `GlobalSecretProvider`, `SecretsInjector`, `AWSSecretManagerClient`, `GCPSecretManagerClient`, `AzureKeyVaultClient`, `MockableControllerRuntimeClient` |
| `.../actions/service` | false | `actions/service/mocks` | `ActionsClientInterface` |
| `github.com/eko/gocache/lib/v4/cache` | false | `flytestdlib/cache/gocachemocks` | `CacheInterface` |

Full per-package `dir` list is enumerated in `.mockery.yaml:8-112`; the table above samples the `all: true` vs. selective-`interfaces` pattern.

## Protobuf workspace and codegen (`buf.yaml`, `buf.gen.*.yaml`)
`buf.yaml` (36 lines), module and deps (`.buf.yaml:1-10` in chunk as `buf.yaml:1-10`):

```yaml
version: v2
modules:
  - path: .
    name: buf.build/flyteorg/flyte
    excludes:
      - .claude
      - .venv
deps:
  - buf.build/googleapis/googleapis:62f35d8aed1149c291d606d958a7ce32
  - buf.build/bufbuild/protovalidate:v0.14.1
```

Lint policy (`buf.yaml:11-22`):

```yaml
lint:
  except:
    - PACKAGE_VERSION_SUFFIX
    - FIELD_LOWER_SNAKE_CASE
    - ENUM_VALUE_PREFIX
    - ENUM_ZERO_VALUE_SUFFIX
```

RPC/service-name ignores are per-file (`buf.yaml:23-36`): `RPC_REQUEST_RESPONSE_UNIQUE` ignores both cacheservice protos plus `project_service.proto`, `tracked_run_service.proto` (with comment that TrackedRunService deliberately reuses RunService messages), and `run_service.proto`; `SERVICE_SUFFIX` ignores only `flyteidl2/datacatalog/datacatalog.proto`.

| Gen file | `out` | Plugins (`remote`) |
|---|---|---|
| `buf.gen.go.yaml` (41 lines) | `gen/go`, gateway to `gen/go/gateway` | `protocolbuffers/go:v1.30.0`, `grpc/go:v1.3.0`, `connectrpc/go:v1.16.2`, `validate-go:v1.2.1`, `gateway:v2.15.2`, `openapiv2:v2.27.4` |
| `buf.gen.python.yaml` (20 lines) | `gen/python` | `protocolbuffers/python:v24.1`, `protocolbuffers/pyi:v24.1`, `grpc/python:v1.58.1`, `connectrpc/python:v0.9.0` |
| `buf.gen.rust.yaml` (18 lines) | `gen/rust/src` | `community/neoeinstein-prost:v0.4.0`, `community/neoeinstein-tonic:v0.4.1` |
| `buf.gen.ts.yaml` (17 lines) | `gen/ts` | `bufbuild/es:v2.2.5` (`target=ts`, `import_extension=.ts`) |

Notable exact options: Go gateway uses `paths=import`, `module=github.com/flyteorg/flyte/v2/gen/go`, `standalone=true`, `allow_delete_body=true` (`buf.gen.go.yaml:29-34`); Go gRPC sets `require_unimplemented_servers=false` (`buf.gen.go.yaml:18-20`); managed mode sets `optimize_for: CODE_SIZE` for Go/Python/TS (`buf.gen.go.yaml:2-6`); Rust passes `file_descriptor_set`, `type_attribute=.=#[pyo3::pyclass(dict\, get_all\, set_all)]`, `compile_well_known_types` (`buf.gen.rust.yaml:11-16`).

## Ownership (`CODEOWNERS`)
10 lines, verbatim body (`CODEOWNERS:6-9`):

```
* @flyteorg/flyte2-contributors
/flyteidl2/ @flyteorg/flyteidl2-contributors
```

Later patterns take precedence; the `/flyteidl2/` rule requires that team for IDL v2 changes.

## Build environment (`gen.Dockerfile`, `go.Makefile`, `go.sum`)
`gen.Dockerfile` (131 lines) is a 5-stage Ubuntu 24.04 image (`gen.Dockerfile:1-16`):

```dockerfile
ARG GO_VERSION=1.26.5
ARG PYTHON_VERSION=3.12.9
ARG NODE_VERSION=20.18.3
ARG RUST_VERSION=1.85.0
ARG UV_VERSION=0.8.4
ARG BUF_VERSION=1.58.0
ARG MOCKERY_VERSION=3.7.0
```

Stages: `go-source` (official golang alpine copy), `node-source` (`node:bookworm-slim` + `npm install -g pnpm`), `python-installer` (uv-installed Python), `buf-downloader` (arch-mapped `buf-Linux-${BUFARCH}.tar.gz`), final Ubuntu with `curl/wget/git/make/build-essential` (`gen.Dockerfile:18-48`). Final assembly copies Go, uv/Python (symlinked to `/usr/local/bin/python3`), `/usr/local` from node stage, rustup minimal profile, buf binaries, then `go install "github.com/vektra/mockery/v3@v${MOCKERY_VERSION}"` (`gen.Dockerfile:49-79`). `WORKDIR /workspace`, `CMD ["/bin/bash"]`, with version verification block (`gen.Dockerfile:113-123`).

`go.Makefile` (197 lines) is the shared service template. Required/default variables (`go.Makefile:1-8`):

```make
CMD_PATH ?= cmd/main.go
BIN_DIR ?= bin
BIN_NAME ?= $(SERVICE_NAME)
GOLANGCI_LINT_VERSION ?= v2.12.2
LOCALBIN ?= $(shell pwd)/bin
```

| Target | Command |
|---|---|
| `fmt` / `vet` / `tidy` / `deps` | `go fmt ./...`, `go vet ./...`, `go mod tidy`, `go mod download` |
| `lint` (`--tests=false`) / `lint-all` / `lint-fix` | `$(GOLANGCI_LINT) run [--fix] [--tests=false]` |
| `build` (= `verify` + `go build`) / `build-fast` | `go build -o $(BIN_DIR)/$(BIN_NAME) $(CMD_PATH)` |
| `test` / `test-short` / `test-coverage` / `bench` | `go test -v -race -cover ./...`, `-short`, `-coverprofile=coverage.out`, `-bench=. -benchmem` |
| `run` / `run-dev` | `./$(BIN_DIR)/$(BIN_NAME) $(RUN_ARGS)` / `go run $(CMD_PATH) $(RUN_ARGS)` |
| `clean` / `clean-all` | `rm -rf $(BIN_DIR)` (+ coverage files; `clean-all` also `$(LOCALBIN)`) |
| `info` / default | prints service/binary/CMD/Go version; `.DEFAULT_GOAL := help` |

`go.sum` (602 lines in chunk header) was truncated in the chunk after ~120 entries at `github.com/aws/smithy-go v1.28.2 h` — the chunk notes `... (truncated, 44785 more characters)`, so checksum contents beyond AWS smithy-go are not covered here and no claims are made about them.

**Covers:** `.dockerignore`, `.gitattributes`, `.gitignore`, `.mockery.yaml`, `buf.gen.go.yaml`, `buf.gen.python.yaml`, `buf.gen.rust.yaml`, `buf.gen.ts.yaml`, `buf.yaml`, `CODEOWNERS`, `gen.Dockerfile`, `go.Makefile`, `go.sum` (truncated in source chunk)
