> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# winget and top-level files

**In one sentence:** This component is the packaging and repository-root layer of beads: winget manifests that install the `bd` CLI on Windows, build and release configuration (Go flags, GoReleaser, Bazel, Nix), agent and maintainer docs, and the root `beads` Go package that exposes a small public API (including claim-conflict parsing).

## Key points

- Beads ships to Windows through two winget package ids: `GasTownHall.Beads` (current, v1.x) and `SteveYegge.beads` (legacy 0.30.x era) (`winget/README.md:7-10`).
- Both installer manifests must set `PortableCommandAlias: bd` under `NestedInstallerFiles`, because that creates `%LOCALAPPDATA%\Microsoft\WinGet\Links\bd.exe`; `Commands: [bd]` is search metadata only (`winget/README.md:12-19`, `winget/GasTownHall.Beads.installer.yaml:6-9,15-17`).
- The repo carries only an installer manifest for `GasTownHall.Beads`, so it must be published with `wingetcreate update`, while `SteveYegge.beads` has a full three-file set that is hand-copied (`winget/README.md:27-39`).
- Every Go build uses the `gms_pure_go` tag so go-mysql-server uses stdlib regex instead of ICU. `.buildflags` exports it as `BEADS_BUILD_TAGS` and appends it to `GOFLAGS`. `.goreleaser.yml`, `default.nix` and `MODULE.bazel` apply it too (`.buildflags:5-8,18-23`, `.goreleaser.yml:15-27`, `default.nix:15`, `MODULE.bazel:29-35`).
- Releases are built by GoReleaser: Linux amd64/arm64 builds use `CGO_ENABLED=1` plus a post-build `verify-cgo.sh`; Android arm64 uses `CGO_ENABLED=0`; Windows and FreeBSD have their own build ids. macOS builds come from a dedicated CI job (`.goreleaser.yml:15-81,106-132`).
- Bazel is configured side-by-side with Go (Bzlmod only, version pinned to `9.2.0`). `.bazelrc` mirrors the CI test lanes (PR core, docker, embedded-Dolt, dolt-server) (`.bazelrc:1-4`, `.bazelversion:1`, `MODULE.bazel:1-12`).
- The root package `beads` is a "minimal public API" for Go extensions; it aliases internal types such as `Storage`, `OpenOptions` and `Transaction` (`beads.go:1-8,38-52,104`).
- `claim.go` recovers claim-conflict details (current assignee or status) from claim errors via `ParseClaimConflict`, using a string-coupled shim (`claim.go:5-22,52-62`).
- `CLAUDE.md` is deliberately a short pointer to `AGENTS.md`, `AGENT_INSTRUCTIONS.md` and others, telling agents to run `bd prime` and use `bd dolt push` / `bd dolt pull` (`CLAUDE.md:1-24`).

---

## winget manifests (`winget/`)

### Package identifiers (`winget/README.md:5-10`)

| Identifier | Install command | Notes |
|---|---|---|
| **GasTownHall.Beads** | `winget install GasTownHall.Beads` | Current community package (v1.x). Prefer this for new installs. |
| **SteveYegge.beads** | `winget install SteveYegge.beads` | Legacy identifier (0.30.x era). Kept for continuity. |

### `GasTownHall.Beads.installer.yaml` (current)

The manifest is a zip containing a portable `bd.exe` (version 1.1.0 in this snapshot, schema 1.12.0). Header comments say `PortableCommandAlias` is required, otherwise only the package folder is on PATH and already-running shells never see `bd` (GH#4908) (lines 1-9).

```yaml
PackageIdentifier: GasTownHall.Beads
PackageVersion: 1.1.0
InstallerType: zip
NestedInstallerType: portable
NestedInstallerFiles:
  - RelativeFilePath: bd.exe
    PortableCommandAlias: bd
Commands:
  - bd
ReleaseDate: 2026-07-04
Installers:
  - Architecture: x64
    InstallerUrl: https://github.com/gastownhall/beads/releases/download/v1.1.0/beads_1.1.0_windows_amd64.zip
  - Architecture: arm64
    InstallerUrl: https://github.com/gastownhall/beads/releases/download/v1.1.0/beads_1.1.0_windows_arm64.zip
ManifestType: installer
ManifestVersion: 1.12.0
```

(Each installer also has an `InstallerSha256`; omitted here for brevity.)

### `SteveYegge.beads.*` (legacy, three-file set)

| File | `ManifestType` | Schema | Role |
|---|---|---|---|
| `SteveYegge.beads.yaml` | `version` | 1.6.0 | `PackageIdentifier`, `PackageVersion: 0.30.7`, `DefaultLocale: en-US` (lines 1-6) |
| `SteveYegge.beads.installer.yaml` | `installer` | 1.6.0 | zip + portable, alias `bd`, x64 and arm64 URLs for v0.30.7 (lines 1-17) |
| `SteveYegge.beads.locale.en-US.yaml` | `defaultLocale` | 1.6.0 | Publisher "Steve Yegge", License MIT, `Moniker: bd`, tags, ShortDescription "Distributed, Dolt-powered graph issue tracker for AI agents" |

The legacy installer's arm64 `InstallerSha256` is a placeholder of all zeros (`SteveYegge.beads.installer.yaml:15`).

### Publishing and updating (`winget/README.md:41-74`)

```powershell
wingetcreate update GasTownHall.Beads --version <new-version> --urls <new-url> --submit
```

```bash
./scripts/update-winget.sh <version>
```

- `update-winget.sh` rewrites **both** ids to `<version>`, including the legacy one. It refreshes the SteveYegge.beads manifests and regenerates `GasTownHall.Beads.installer.yaml`.
- Then update `InstallerSha256` from the release `checksums.txt` and PR to microsoft/winget-pkgs.
- To get hashes: `curl -sL https://github.com/gastownhall/beads/releases/download/v<VERSION>/checksums.txt | grep windows_`. The `windows_amd64` line is the x64 hash and the `windows_arm64` line is the arm64 hash. A bare `grep windows` matches both and produced a two-hash `InstallerSha256`, which `scripts/check-winget-portable-alias.sh` now catches.

## Build flags and tooling

### `.buildflags`

Sourced by scripts that call `go`. It defaults `CGO_ENABLED` to 1 but respects an explicit `CGO_ENABLED=0`, and propagates the ICU-avoiding tag (rationale: beads never uses SQL `REGEXP`, see `engdocs/ICU-POLICY.md`).

```bash
: "${CGO_ENABLED:=1}"
export CGO_ENABLED
export BEADS_BUILD_TAGS="gms_pure_go"
if [[ "${GOFLAGS:-}" != *gms_pure_go* ]]; then
    export GOFLAGS="${GOFLAGS:+$GOFLAGS }-tags=${BEADS_BUILD_TAGS}"
fi
```

### Other small config files

| File | What it does |
|---|---|
| `.gitattributes` | `* text=auto eol=lf` keeps text deterministic (protects hook templates, embedded Markdown, migration hashes); `*.jpg binary` (lines 1-9) |
| `.pre-commit-config.yaml` | `golangci-lint` v2.10.1 (`--timeout=5m`), plus pre-commit-hooks v6.0.0: trailing-whitespace, end-of-file-fixer, check-yaml, check-added-large-files |
| `.test-skip` | Header comments only: one test name per line, regex supported; no entries |
| `.bazelversion` | `9.2.0` |
| `.bazelignore` | `examples/library-usage`, `examples/bd-example-extension-go`, `npm-package`, `website`, `node_modules`, `.claude`, `.worktrees`, `.beads`, `.dolt`, `dist`, `.runtime`, `tmp` |
| `codecov.yml` | Single upload, no flags, domain views via components; `project` status `target: auto`, `threshold: 5%`, informational; `patch` target 60%, threshold 10% (lines 1-24) |
| `renovate.json`, `.golangci.yml` | Present (`.golangci.yml` shown truncated: 24143 more characters cut) |

## GoReleaser (`.goreleaser.yml`)

Before hooks run `go mod tidy` and `./scripts/gen-winres.sh` (Windows PE version info, to reduce antivirus false positives) (lines 6-12).

| Build id | CGO | Notes |
|---|---|---|
| `bd-linux-amd64` | `CGO_ENABLED=1`, `CC=gcc`, `CXX=g++` | post hook `./scripts/verify-cgo.sh "{{ .Path }}"` (lines 15-37) |
| `bd-linux-arm64` | `CGO_ENABLED=1`, `CC=aarch64-linux-gnu-gcc` | same post hook (lines 38-59) |
| `bd-android-arm64` | `CGO_ENABLED=0` | (lines 60-79) |
| `bd-windows-amd64`, `bd-windows-arm64`, `bd-freebsd-amd64` | (see file) | lines 81-149 |

All shown builds use `main: ./cmd/bd`, `binary: bd`, tag `gms_pure_go`, and ldflags `-s -w -X main.Version={{.Version}} -X main.Build={{.ShortCommit}} -X main.Commit={{.Commit}} -X main.Branch={{.Branch}}`. darwin builds are done by the `goreleaser-macos` CI job in `release.yml` with CGO enabled for embedded Dolt (comment at lines 80-81).

Other sections:

- **archives** `bd-archive`: `tar.gz`, name `{{ .ProjectName }}_{{ .Version }}_{{ .Os }}_{{ .Arch }}`, zip on Windows, bundles `LICENSE`, `README.md`, `CHANGELOG.md` (lines 151-160).
- **checksum**: `checksums.txt`, `sha256` (lines 162-164).
- **snapshot**: `{{ incpatch .Version }}-next` (line 167).
- **changelog**: sorted ascending, excludes `^docs:`, `^test:`, `^chore:` and merge commits; groups Features (`feat`), Bug Fixes (`fix`), Others (lines 169-186).
- **release**: GitHub `gastownhall/beads`, `draft: false`, `prerelease: auto`, name `v{{.Version}}`. The header template has a prerelease branch that says stable channels (Homebrew, install scripts, npm, PyPI) will not install an RC, and a stable branch listing `brew install beads`, `install.sh`, `install.ps1` (lines 188-242). `announce.skip: false`.

## Bazel and Nix

- **`MODULE.bazel`**: module `beads`; deps `platforms 1.1.0`, `rules_go 0.63.0`, `gazelle 0.53.0`, `rules_shell 0.6.1`; Go SDK `1.26.7`; `go_deps.from_file(go_mod = "//:go.mod")`. A `gazelle_override` for go-mysql-server sets `gazelle:build_tags gms_pure_go` and excludes `internal/regex/regex_cgo.go`. Module overrides patch `eventsapi_schema`, `flatbuffers/v23`, `dolt/go` and `gozstd`. `dolt_release` repos are defined for linux/darwin amd64 and arm64 (hermetic Dolt CLI for tests).
- **`BUILD.bazel`**: gazelle prefix `github.com/steveyegge/beads`, build tags `gms_pure_go,integration`, `integrations` excluded; exports `.buildflags`, `go.mod`, `go.sum`, `.gitattributes` and others as data for policy tests (lines 1-45).
- **`.bazelrc`** (366 lines; the chunk shows the first part and cuts 9401 characters): Bzlmod only, ICU policy via pure-Go regex, per-test private `HOME`/`XDG_CONFIG_HOME`/`DOLT_ROOT_PATH`/`TMPDIR`, parity with `scripts/ci/pr-core.sh`, a docker lane, an embedded-Dolt tier, and a dolt-server lane. Variants always run uncached and use `-test.timeout=19m` so Go's timeout fires before Bazel's 1200s kill.
- **Nix**: `default.nix` uses `buildGoModule` (`pname = "beads"`, `version = "1.3.0"`, `subPackages = [ "cmd/bd" ]`, `tags = [ "gms_pure_go" ]`, `doCheck = false`, `proxyVendor = true`, `GOTOOLCHAIN = "local"`). `flake.nix` pins `nixpkgs` to `nixos-25.11`; `overlay.nix`, `packages.nix` and `checks.nix` are also present.

## Root Go package `beads`

### `beads.go`

Package doc: a minimal public API for extending bd; most extensions should use direct SQL. It is the consumer surface; out-of-tree backends should use `github.com/steveyegge/beads/backend` and `.../backend/conformance` (lines 1-14). The file is truncated in the chunk (18300 more characters cut). Visible exports are type aliases and re-exported sentinels:

| Symbol | Definition |
|---|---|
| `Storage` | `= beads.Storage` (line 39) |
| `OpenOptions` | `= backends.OpenOptions` (line 52) |
| `Credential` | `= backends.Credential` (line 59) |
| `ErrCredentialWithoutOpenWith`, `ErrHTTPClientWithoutOpenWith`, `ErrUserAgentWithoutOpenWith`, `ErrUnsupportedCredential` | re-exports of `backends` errors (lines 68-86) |
| `Transaction` | `= beads.Transaction` (line 104) |
| `DependencyAddOptions`, `DependencyRemoveOptions`, `CloseIssueOptions`, `CloseIssueResult`, `UpdateIssueOptions`, `CommentPageCursor`, `ErrUnsupported`, `RemoteStore`, `SyncStore`, `EventCursor` | aliases of `storage` types (lines 118-168) |
| `EventQuerier`, `DependentQuerier`, `BlockedQuerier` | interfaces (lines 176, 187, 210) |

`beads_cgo.go`, `beads_nocgo.go` and `open_nocgo_test.go` split behavior by CGO availability.

### `claim.go`

```go
type ClaimConflict struct {
	CurrentAssignee string
	CurrentStatus   string
}

var (
	alreadyClaimedMarker = storage.ErrAlreadyClaimed.Error() + storage.ClaimedByFragment
	notClaimableMarker   = storage.ErrNotClaimable.Error() + storage.NotClaimableStatusFragment
)

func ParseClaimConflict(err error) (ClaimConflict, bool)
func tailAfter(s, marker string) string
```

- `ClaimConflict` is a deliberately string-coupled shim. Callers on the library contract do not need it, because the claim path returns the typed `issueops.ClaimConflictError`, but it stays as public API (lines 5-22).
- The markers are derived at package init from the storage layer's sentinel plus its format fragment, so producer and parser cannot drift. `claim_roundtrip_test.go` is the tripwire (lines 24-38).
- `ParseClaimConflict` returns `(conflict, true)` when the error `errors.Is` `ErrAlreadyClaimed` (fills `CurrentAssignee`) or `ErrNotClaimable` (fills `CurrentStatus`); otherwise the zero value and `false` (lines 52-62).
- `tailAfter` uses `strings.LastIndex` so prepended wrapping does not defeat it, and returns `""` if the tail contains a space, tab, CR, LF or `(` (lines 78-88).

### Tests

`beads_test.go`, `beads_gated_test.go`, `claim_test.go`, `claim_roundtrip_test.go`, `errors_test.go`, `export_dependency_add_options_test.go`, `issue_lifecycle_external_test.go`, `issue_roles_external_test.go`, `open_backend_selection_test.go`, `open_nocgo_test.go`, `query_interfaces_test.go` and `query_interfaces_cgo_test.go` sit beside the package. Some were cut in the chunk (`issue_roles_external_test.go`: 18458 characters; `open_backend_selection_test.go`: 7966 characters).

## Docs and policy files

| File | Content |
|---|---|
| `CLAUDE.md` | Short entry point: read `AGENTS.md`, `AGENT_INSTRUCTIONS.md`, `engdocs/CLAUDE.md`, `PR_MAINTAINER_GUIDELINES.md`. Rules: run `bd prime` before tracked work; follow `go.mod` for toolchain; use `bd dolt push` / `bd dolt pull`, not export/import; if conflicting with a linked source, trust the source (lines 1-24) |
| `AGENTS.md`, `AGENT_INSTRUCTIONS.md` | Agent workflow and detailed operations (the latter truncated, 7588 characters cut) |
| `ARTICLES.md` | Curated articles: Steve Yegge's Medium series (e.g. "Introducing Beads", "Welcome to Gas Town") and community posts (Ian Bull, Paddo, Better Stack, nvim-beads) |
| `SECURITY.md` | Report to security@steveyegge.com or a private GitHub advisory; 48-hour response; warns that `*_fix.zip` style "fix" attachments from spam accounts are malware (lines 1-30) |
| `RELEASING.md`, `BENCHMARKS.md`, `build-docs.md`, `NEWSLETTER.md`, `CONTRIBUTING_PR_GUIDELINES.md`, `PR_MAINTAINER_GUIDELINES.md`, `FEDERATION-SETUP.md`, `VERSIONED-BEADS-WRITE-PATHS.md` | Release, benchmark, docs, newsletter and contribution/maintainer guidance (`RELEASING.md` and `VERSIONED-BEADS-WRITE-PATHS.md` truncated) |
| `PROPOSAL-cas-conditional-update.md`, `PROPOSAL-pluggable-storage-backends.md` (truncated, 45482 characters cut), `PROPOSAL-pull-config-wedge.md` | Design proposals |
| `THIRD_PARTY_LICENSES`, `go.sum` (truncated, 164054 characters cut), `install.ps1` (truncated, 5164 characters cut), `mint.sh`, `issues.jsonl` | License, dependency, installer and misc files |

**Covers:** `winget/` (5 files) and repo-root files: `.bazelignore`, `.bazelrc`, `.bazelversion`, `.buildflags`, `.gitattributes`, `.gitignore`, `.golangci.yml`, `.goreleaser.yml`, `.pre-commit-config.yaml`, `.test-skip`, `AGENT_INSTRUCTIONS.md`, `AGENTS.md`, `ARTICLES.md`, `beads*.go`, `claim*.go`, `BUILD.bazel`, `MODULE.bazel`, `*.nix`, `codecov.yml`, `CLAUDE.md`, `SECURITY.md`, `RELEASING.md`, and other root docs and tests listed above. Line numbers are within each source file.
