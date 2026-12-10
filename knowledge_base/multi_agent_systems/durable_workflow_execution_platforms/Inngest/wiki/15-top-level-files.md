[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-level-files
**In one sentence:** The repository root defines the build, lint, release, codegen, and contribution contracts that govern the Inngest Go+UI monorepo.
## Key points
- The dev shell is Nix-flake based: `.envrc:9` contains only `use flake`, and `flake.nix:675` declares `description = "Inngest Dev Server"`.
- GoReleaser builds a static `inngest` binary from `./cmd/` for `linux/windows/darwin` on `amd64/arm64` with version ldflags (`.goreleaser.yml:178-192`).
- Release artifacts are Docker multi-arch images plus archives, checksums, macOS notarize/sign, and a Homebrew cask (`.goreleaser.yml:194-301`).
- Lint is golangci-lint v2 with `modernize` enabled, `vendor` excluded, and `staticcheck` set to `all` minus six checks (`.golangci.json:86-154`).
- Changelog generation requires Conventional Commits (`conventional_commits = true`, `filter_unconventional = true`) and skips `cloud`/`internal`/`noop` plus release-prep and dep chores (`cliff.toml:569-612`).
- Codegen is pinned per subsystem: `buf.gen.yaml:410-417` emits `go` + `connect-go` to `proto/gen`, `sqlc.yaml:1538-1858` generates postgres+sqlite `sqlc` packages, and `tygo.yaml:1999-2034` maps Go span-metadata types to UI TypeScript.
- Duplicate agent guides `AGENTS.md:324` and `CLAUDE.md:434` (both 81 lines, identical in chunk) mandate conventional titles, release-note/migration-note PR contracts, and `go run . dev` / `make test` / `make lint` workflows.
- The root `schema.json:1261-1266` defines the Inngest function config (`required: ["id", "name", "triggers"]`, `title: "Inngest Config"`), and `install.sh:931-1241` installs the latest CLI tarball after SHA-256 verification.
---
## Environment and ignore rules
`.envrc` enables the Nix dev shell in one line (`.envrc:6-10`):

```
use flake
```

`.gitattributes:15-25` marks generated files as linguist-generated:

```
**/src/gql/ linguist-generated=true
pnpm-lock.yaml linguist-generated=true
```

`.gitignore:29-70` ignores build and local outputs (`cmd/cmd`, `target/`, `dist/`, `build/*`, `main`, `/bin/`, `/.vercel/`, `.inngest`, `/tmp/`, `__debug_bin*`, `.claude/`, `.idea`, `.DS_Store`), generated OpenAPI (`docs/openapi/v2/`, `docs/openapi/v3/api/v2/`), Go workspace files (`go.work`, `go.work.sum`), `pkg/devserver/static/`, `pkg/execution/state/redis_state/testdata`, and spec dirs (`.specify/`, `specs/**`, `.retrospeced/**`).

`.ignore:303-313` configures ripgrep to skip `/vendor/*` except `github.com/inngest`:

```
# ignore all vendors except inngest related ones
/vendor/*
!/vendor/github.com
/vendor/github.com/*
!/vendor/github.com/inngest
```

## Git submodules and ownership
`.gitmodules:72-79` registers one submodule:

```
[submodule "internal/embeddocs/website"]
	path = internal/embeddocs/website
	url = git@github.com:inngest/website.git
	branch = main
```

`CODEOWNERS:649-660` assigns:

| Path | Owners |
|---|---|
| `/ui` | `@amh4r @jacobheric` |
| `/pkg/execution` | `@tonyhb @BrunoScheufler @KiKoS0 @lkasinathan` |
| `/pkg/constraintapi` | `@BrunoScheufler @lkasinathan` |
| `/pkg/execution/state` | `@tonyhb @BrunoScheufler @KiKoS0 @lkasinathan` |
| `/pkg/telemetry` | `@BrunoScheufler` |

`SECURITY.md:1517-1533` directs vulnerability reports to `security@inngest.com` with steps to reproduce, tool versions, and tool output.

## Go dependencies and tools
`go.sum:792-926` is the Go checksum ledger (1744 lines in source; chunk body truncated after `github.com/DATA-DOG/go-sqlmock`, so remaining entries were cut instead of guessed).

`tools.go:1981-1994` pins tool dependencies under the `tools` build tag:

```go
//go:build tools
// +build tools

package tools

import (
	_ "github.com/99designs/gqlgen"
	_ "github.com/99designs/gqlgen/graphql/introspection"
	_ "github.com/dmarkham/enumer"
)
```

`.tool-versions:315-320` pins `nodejs 22.16.0` and `pnpm 10.18.2`.

`pnpm-lock.yaml:1244-1256` is a near-empty v9 lockfile (`lockfileVersion: '9.0'`, `autoInstallPeers: true`, empty root importer `.[{}]`).

## Lint and formatting
`.golangci.json:82-164` sets `"version": "2"`, `run.timeout: "10m"`, enables only the `modernize` linter, excludes `vendor` paths and `comments`/`std-error-handling` presets, exempts `ST1012` in `pkg/deploy/deploy.go`, disables 22 named `modernize` sub-checks (`any`, `atomictypes`, `embedlit`, `errorsastype`, `forvar`, `importcomment`, `mapsloop`, `minmax`, `omitzero`, `plusbuild`, `rangeint`, `reflecttypeassert`, `reflecttypefor`, `slicesbackward`, `slicesclip`, `slicescontains`, `slicessort`, `stditerators`, `stringsbuilder`, `stringscut`, `stringscutprefix`, `stringsseq`, `testingcontext`, `unsafefuncs`, `waitgroupgo`), and configures `staticcheck` checks `all` minus `-ST1003 -ST1005 -SA1019 -QF1003 -QF1007 -QF1008`.

## Build, release, and install
`.goreleaser.yml:166-193` runs `go mod tidy`, `go generate ./...`, `make build-ui` before builds; builds set `CGO_ENABLED=0`, `main: ./cmd/`, `binary: inngest`, strip flags `-s -w`, and inject `pkg/inngest/version.Version={{.Version}}` and `Hash={{.ShortCommit}}` for `linux/windows/darwin` × `amd64/arm64`.

Docker (`Dockerfile.goreleaser:662-669`, `.goreleaser.yml:194-235`) uses `FROM --platform=$TARGETPLATFORM debian:stable-slim`, installs `ca-certificates tzdata`, copies `inngest` to `/bin/inngest`, runs `CMD ["inngest"]`, and publishes `inngest/inngest:{{ .Tag }}-amd64` / `-arm64v8` plus non-prerelease `latest` manifests via `Dockerfile.goreleaser` with buildx.

Release extras (`.goreleaser.yml:237-301`): windows archives use `zip` and include `LICENSE.md`; checksum file `checksums.txt`; macOS sign+notarize gated on `MACOS_SIGN_P12` with `MACOS_NOTARY_ISSUER_ID/KEY_ID/KEY`; snapshot `{{ incpatch .Tag }}-next`; changelog `sort: asc` excluding `^docs:` and `^test:`; Homebrew cask `inngest` published to `inngest/homebrew-tap` (`skip_upload: auto`, `homepage: "https://www.inngest.com/"`, `description: "Inngest CLI and development server"`); GitHub release `owner: inngest, name: inngest`, `prerelease: auto`, `make_latest: "{{ not .Prerelease }}"`.

`install.sh:931-1241` is a POSIX `shlib`-based installer: `binname="inngest"`, `base="https://github.com/inngest"`, resolves `VERSION` via `github_last_release "inngest/$reponame"` (GitHub API `releases/latest`, optional `GITHUB_TOKEN`), strips leading `v`, downloads `${reponame}_${VERSION}_${os}_${arch}.tar.gz` (`.zip` on windows) plus `checksums.txt` with curl-or-wget, verifies with `hash_sha256_verify`, untars, installs `./inngest`, and prints `sudo mv ./inngest /usr/local/bin/inngest`. OS/arch mapping includes `cygwin_nt/mingw/msys_nt → windows` and `x86_64 → amd64`, `aarch64 → arm64`, `x86/i686/i386 → 386`.

`flake.nix:671-790` provides the `Inngest Dev Server` devShell: inputs `nixpkgs/master`, `flake-utils`, and a `golangci-lint-override` pin; builds `grpc-gateway v2.28.0-strict-query-parameters-0bd4dcb0` from `inngest/grpc-gateway@0bd4dcb02324be2078eed320514ec8eccc9087c6` (`protoc-gen-grpc-gateway`, `protoc-gen-openapiv2`); shell packages include `go, golangci-lint, gotests, gomodifytags, gore, gotools, goreleaser, delve, lua, typescript, nodejs_22, gopls, typescript-language-server, vscode-json-languageserver, yaml-language-server, lua-language-server, sqlite-interactive, sqlc, buf, protobuf, protoc-gen-go, protoc-gen-go-grpc, protoc-gen-connect-go, swagger-codegen3, git-cliff`, with `shellHook` exporting `GOBIN=$PWD/bin`.

## Protobuf, SQL, and TypeScript codegen
`buf.yaml:420-432` is v2 with `modules: [{path: proto}]`, breaking check `FILE`, and dep `buf.build/googleapis/googleapis@61b203b9a9164be9a834f58c37be6f62`.

`buf.gen.yaml:407-418`:

```yaml
version: v1
plugins:
  - plugin: go
    out: proto/gen
    opt: paths=source_relative
  - plugin: connect-go
    out: proto/gen
    opt: paths=source_relative
```

`sqlc.yaml:1535-1858` declares `version: 2` with two targets sharing UUID/ULID overrides (`apps.id`, `functions.id`, `functions.app_id` → `uuid.UUID`; `events.internal_id`, `history.*`, `function_runs.run_id/batch_id/event_id/original_run_id`, `function_finishes.run_id`, `traces.run_id`, `trace_runs.run_id/batch_id`, `worker_connections.id/gateway_id` → `ulid.ULID`; `event_batches.id/run_id` → postgres `sqltypes.TextULID` vs sqlite `ulid.ULID`): postgres target (`engine: "postgresql"`, schema `pkg/db/postgres/schema.sql`, queries `pkg/db/postgres/sqlc/queries.sql`, out `pkg/db/postgres/sqlc`, `emit_result_struct_pointers: true`) and sqlite target (`engine: "sqlite"`, schema `pkg/db/sqlite/schema.sql`, queries `pkg/db/sqlite/sqlc/queries.sql`, out `pkg/db/sqlite/sqlc`, plus `emit_interface: true`) with sqlite-only nullability workarounds (`function_finishes.status/output/completed_step_count/created_at` → `sql.NullString/NullString/NullInt64/NullTime`; `spans.debug_run_id/debug_session_id` → `sql.NullString`).

`tygo.yaml:1996-2034` maps `github.com/inngest/inngest/pkg/tracing/metadata/types` to `ui/packages/components/src/generated/index.ts` (run via `go generate ./pkg/tracing/metadata/types && tygo generate`), with frontmatter defining `type error = string` and `SpanMetadataKind*` unions, and `type_mappings: {error: "string"}`.

## Agent guides and changelog policy
`AGENTS.md:322-405` and `CLAUDE.md:434-517` are identical 81-line guides in the chunk: prefer `pkg/execution/realtime/docs/`, `docs/durable-endpoints/`, `docs/defer.md`; track plans in `docs/plans/` with `scripts/check-plan-status.sh` and `docs/plans/004-automated-release-cycle.org`; require Conventional Commit titles matching `cliff.toml` + `.github/workflows/commits.yml` with types `feat, fix, doc, perf, refactor, style, test, chore, ci, revert, security, cloud, internal, noop` (e.g. `fix(promapi): handle empty query`); reserve `cloud/internal/noop` for non-release-note changes; require PR `Description` / `Release note` / `Migration note` (`None` when absent); dev commands `go run . dev` (= `make dev`), `go run .`, `make test` or `go test -test.v ./...`, `make lint` or `golangci-lint run --verbose`; minimal targeted changes with tests and succinct intent/lifecycle comments.

`cliff.toml:519-647` configures git-cliff changelog header `# Changelog`, per-release `## [v<version>] - YYYY-MM-DD` / `## [unreleased]` Tera body, `conventional_commits = true`, `filter_unconventional = true`, `sort_commits = "oldest"`, `topo_order_commits = true`, grouped parsers (`^feat → 🚀 Features`, `^fix → 🐛 Bug Fixes`, `^refactor → 🚜 Refactor`, `^doc → 📚 Documentation`, `^perf → ⚡ Performance`, `^style → 🎨 Styling`, `^test → 🧪 Testing`, `^chore|^ci → ⚙️ Miscellaneous Tasks`, `body .*security → 🛡️ Security`, `^revert → ◀️ Revert`, `.* → 💼 Other`, skips for `^chore(release): prepare for`, `^cloud:`, `^internal:`, `^noop:`, `^chore(deps*)`, `^chore(pr)`, `^chore(pull)`), and `exclude_paths` for cloud/dashboard-only code (`ui/apps/dashboard/`, `ui/apps/support/`, `pkg/execution/queue/shard_lease`, `pkg/debugapi/`, `cmd/debug/`, `proto/debug/`, `proto/gen/debug/`, `tests/execution/queue/queue_shard_lease`, `ui/packages/components/src/SQLEditor/`).

## Function config schema
`schema.json:1258-1515` (`$schema: draft-07`, `$ref: Function`, `title: "Inngest Config"`): `Function` requires `id/name/triggers` with optional `steps` (map of `Step`), `idempotency` string, and `throttle{key, count≥1 default 1, period}` (requires `count, period`); `Step` requires `id/runtime/after` with `path` (`file://./steps/step-1`), `runtime` (docker `{type: docker, image, memory 64–8096, entrypoint[], dockerfile default ./Dockerfile}` or http `{type: http, url}`), `after[]` entries (`step` incl. `$trigger`, `if` e.g. `event.data.status == 200`, `wait` e.g. `10m`, `async{event, ttl, match, onTimeout}`), version `{major≥1, minor≥1}`, retries `attempts 0–20 default 3`; triggers are `EventTrigger{event required, expression, definition}` or `CronTrigger{cron required}`; `EventDefinition` requires `format(cue|json-schema), def(file://…|object), synced`.

## Testing entry points
`TESTING.md:1860-1881` runs E2E via `go run ./cmd dev --no-discovery`, `cd tests/js && yarn dev`, then `INNGEST_SIGNING_KEY=test API_URL=http://127.0.0.1:8288 SDK_URL=http://127.0.0.1:3000/api/inngest go test ./tests -v -count=1` (filter with `-test.run TestSDKCancelNotReceived`); connect-gateway verbose logs via `CONNECT_GATEWAY_FULL_LOGS=true go run ./cmd dev --no-discovery --log-level trace`.

`tests.sh:1883-1979` automates that: kills port 8288, `pnpm install --frozen-lockfile` + `pnpm dev` in `tests/js`, `TEST_MODE=true go run ./cmd dev --no-discovery` with 10-attempt `http://127.0.0.1:8288/health` gate, runs JS (`./tests`) then Golang (`./tests/golang`) suites with optional `$1` pattern passthrough, and traps `SIGINT/SIGTERM` to kill tracked PIDs/children.

**Covers:** `.envrc`, `.gitattributes`, `.gitignore`, `.gitmodules`, `.golangci.json`, `.goreleaser.yml`, `.ignore`, `.tool-versions`, `AGENTS.md`, `buf.gen.yaml`, `buf.yaml`, `CLAUDE.md`, `cliff.toml`, `CODEOWNERS`, `Dockerfile.goreleaser`, `flake.nix`, `go.sum` (truncated in chunk), `install.sh`, `pnpm-lock.yaml`, `schema.json`, `SECURITY.md`, `sqlc.yaml`, `TESTING.md`, `tests.sh`, `tools.go`, `tygo.yaml`
