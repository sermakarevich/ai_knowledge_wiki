> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Third-party patches and build tools

**In one sentence:** `third_party/` patches four Dolt-related Go modules so they build under Bazel bzlmod and CGO-off, while `tools/` holds the Bazel test-harness helpers (hermetic Dolt, test environment, shard and equivalence checks, critical-path budget) and the `docsmint` CLI-docs post-processor.

Citation convention: `path:N` points to line N of this component's chunk file `15-third-party-and-tools.md` (the only source used); the file path names the repository file shown there.

## Key points

- Four patches replace WORKSPACE-era BUILD files of dolt dependencies that do not resolve under bzlmod + gazelle; three are adapted from the gascity project, and `gozstd_nocgo.patch` is beads' own (`third_party/patches/BUILD.bazel:9-21`, chunk lines 9-21).
- `gozstd_nocgo.patch` adds `!cgo` stubs whose package `init` panics, so a pure binary that links gozstd fails at startup instead of silently working (`third_party/patches/gozstd_nocgo.patch:237-252`, chunk lines 237-252).
- `tools/bazel/dolt.bzl` pins `DOLT_VERSION = "2.2.0"` with per-platform sha256 digests, and must equal `scripts/ci/install-dolt.sh` and the dolt-sql-server image in `internal/testutil/testdoltcommon.go` (`tools/bazel/dolt.bzl:852-878`, chunk lines 852-878).
- `tools/bazel/test_env.sh` wraps every `bazel test` action in a private HOME/XDG/Dolt/gitconfig under a fresh `mktemp` dir, puts the pinned dolt first on PATH, and reaps leftover processes on exit (`tools/bazel/test_env.sh:1791-1935`, chunk lines 1791-1935).
- `equivalence.py` fails when `bazel test --config=ci` runs a different set of Go tests than `go test`; `equivalence_allowlist.txt` lists the accepted divergences and `run_allowlisted_go_tests.py` runs those under `go test` (`tools/bazel/equivalence.py:970-1028`, `tools/bazel/equivalence_allowlist.txt:1233-1245`, `tools/bazel/run_allowlisted_go_tests.py:1594-1613`, chunk lines as given).
- `check_testcases.py` and `check_shard_coverage.py` read the Bazel build-event JSON (BEP) to fail when a test or shard ran no Go tests, or ran a different set than its shard script lists (`tools/bazel/check_testcases.py:575-598`, `tools/bazel/check_shard_coverage.py:401-426`).
- `critpath.py` reports the critical path of a `bazel --profile` JSON and can enforce a CI time budget; `DECISION_GAP_PCT = 15.0` decides between "attack the chain" and "scheduling gap" (`tools/bazel/critpath.py:673-701,710`, chunk lines as given).
- `tools/docsmint` turns bd's vendor-neutral CLI Markdown from `build/cli-docs/` into Mintlify pages in `docs/cli-reference` and splices the "CLI Reference" pages array in `docs/docs.json` (`tools/docsmint/main.go:3002-3011`, `tools/docsmint/docsmint.go:1995-2000`).

---

## third_party/patches

Header of `BUILD.bazel` (chunk lines 9-25): patches are applied via `go_deps.module_override` in `MODULE.bazel`; `eventsapi_schema_build.patch`, `flatbuffers_v23_importpath.patch` and `dolt_go_serial.patch` come from `github.com/gastownhall/gascity` (`third_party/patches`) and must be kept in sync when bumping pinned dolt versions in `go.mod`. The package exports them with:

```
package(default_visibility = ["//visibility:public"])

exports_files(glob(["*.patch"]))
```

| Patch | What it changes | Lines |
|---|---|---|
| `dolt_go_serial.patch` | Drops the `pkg_tar`/`go_srcs`/`flatc` codegen targets from `serial/BUILD.bazel`; they load `@rules_pkg`, not visible from go_deps extension repos under Bzlmod | 31-72 |
| `eventsapi_schema_build.patch` | Replaces proto/npm toolchain BUILD files with a plain `go_library` `eventsapi_go_proto` over the pre-generated `client_event.pb.go` and `event_constants.pb.go`, plus `alias(name = "v1alpha1", ...)`; stubs root and `tools/BUILD.bazel` to `package(default_visibility = ...)` | 78-197 |
| `flatbuffers_v23_importpath.patch` | Changes `importpath` from `github.com/google/flatbuffers/go` to `github.com/dolthub/flatbuffers/v23/go` | 203-213 |
| `gozstd_nocgo.patch` | Adds `nocgo.go` (`//go:build !cgo`) and `//go:build cgo` to `stream.go` | 219-287 |

`gozstd_nocgo.patch` rationale (chunk lines 237-245): gozstd wraps the zstd C library; rules_go compiles every declared dep, so `bazel build --config=pure` needs stubs to compile dolt's `store/nbs`. `go build` never compiles them because a `CGO_ENABLED=0` bd does not import nbs; bazel.yml's pure lane runs every pure artifact to catch startup panics. Core of the stub file:

```go
const errNoCgo = "gozstd: built without cgo"

func init() { panic(errNoCgo + " (linked into a pure binary)") }
...
func Compress(dst, src []byte) []byte { panic(errNoCgo) }
func Decompress(dst, src []byte) ([]byte, error) { panic(errNoCgo) }
```
(chunk lines 250-277). Stubbed API: `DefaultCompressionLevel = 3`, `CDict`, `DDict`, `NewCDict`, `NewCDictLevel`, `NewDDict`, `BuildDict`, `Compress`, `CompressLevel`, `CompressDict`, `Decompress`, `DecompressDict`.

## tools/bazel: Dolt pin and hermetic test environment

**`dolt.bzl`** (chunk lines 849-938). Contains `DOLT_VERSION = "2.2.0"`, `DOLT_SHA256` keyed by version then `darwin-amd64`, `darwin-arm64`, `linux-amd64`, `linux-arm64` (lines 864-878), and a repository rule:

```
dolt_release = repository_rule(
    implementation = _dolt_release_impl,
    attrs = {"platform": attr.string(mandatory = True, ...)},
```
`_dolt_release_impl` fails if there are no digests for the version or platform, downloads `https://github.com/dolthub/dolt/releases/download/v{v}/dolt-{p}.tar.gz` with `canonical_id = url` and `stripPrefix = "dolt-{}/bin"` (lines 886-904). `hermetic_bin` takes `tools` (label→command name) and exposes each as `<package>/<name>/<command>` in runfiles, failing unless each target provides exactly one file (lines 917-938).

**`BUILD.bazel`** (chunk lines 293-395):

| Target | Role |
|---|---|
| `_DOLT_PLATFORMS_ONLY` | `select` returning `[]` for darwin/linux × amd64/arm64, else `@platforms//:incompatible` (302-308) |
| `test_env` (`sh_binary`) | the `test --run_under` wrapper, data `:hermetic_bin` (336-342) |
| `dolt_version_test` (`sh_test`) | checks the dolt that tests run reports `DOLT_VERSION` (347-352) |
| `hermetic_bin` | `tools = {":dolt": "dolt"}` (356-360) |
| `dolt` (`alias`) | selects `@dolt_<os>_<arch>//:dolt`, default `:no_pinned_dolt` (363-375) |
| `config_setting` list | `{os}_{cpu}` for darwin/linux × amd64/arm64 (384-394) |

It also exports `go_test_variant.sh` and `go_test_manifest_shard.sh` publicly and `dolt.bzl` to `//scripts:__pkg__` (311-329).

**`dolt_version_test.sh`** (941-965) extracts `DOLT_VERSION` with `sed`, requires `BEADS_TEST_DOLT_BINARY`, and exits 1 if `dolt version` differs.

**`test_env.sh`** (1788-1936). Runs under `test --run_under=//tools/bazel:test_env` (line 1792). Key behaviour:

- `root="$(mktemp -d /tmp/bbt.XXXXXX)"`, short because unix socket `sun_path` is limited to 104 bytes (1798-1806).
- `EXIT` trap runs `reap_root_processes` (pkill, `/proc` fallback), then `chmod -R u+w` and `rm -rf` (1819-1844).
- Creates `home`, `xdg-config`, `dolt-root`, `tmp`, an empty `gitconfig`; `BEADS_TEST_GIT_IDENTITY=1` writes a "CI Bot" identity (1846-1855).
- Writes `{"user.email":"test@beads.local","user.name":"beads-test","metrics.disabled":"true","versioncheck.disabled":"true"}` to `config_global.json` and sets `DOLT_DISABLE_EVENT_FLUSH=1` (1866-1868).
- Exports `HOME`, `USERPROFILE`, `XDG_CONFIG_HOME`, `DOLT_ROOT_PATH`, `GIT_CONFIG_NOSYSTEM=1`, `GIT_CONFIG_GLOBAL`, `TMPDIR`, `BEADS_TEST_IGNORE_REPO_CONFIG=1` (1870-1877).
- Sets `BEADS_CEILING_DIRECTORIES` and `GIT_CEILING_DIRECTORIES` to `TEST_SRCDIR`, `TEST_TMPDIR` and `$root`; points `BD_MIGRATION_FREEZE_FILE` at a nonexistent path (1888-1899).
- Unsets `BEADS_DIR BEADS_DB BD_DB BD_JSON BD_NO_DB BD_NO_DAEMON BD_ACTOR BEADS_ACTOR GT_ROOT BEADS_DOLT_*` and `BEADS_TEST_REPO_ROOT BEADS_DOLT_BIN` (1903-1907).
- Finds the hermetic dolt in runfiles (or via `RUNFILES_MANIFEST_FILE`), prepends it to `PATH`, exports `BEADS_TEST_DOLT_BINARY`; missing wiring exits 1 (1914-1930).
- Runs `"$@" || status=$?` without `exec`, so the trap runs (1932-1935).

## tools/bazel: test wrappers and race transition

| File | What it does | Lines |
|---|---|---|
| `go_test_variant.sh` | Runs an existing go_test binary as another target; exports `GO_TEST_RUN_FROM_BAZEL=1`, then `exec "./$bin" "$@"`. The variant must repeat the go_test's `env` | 1507-1528 |
| `go_test_manifest_shard.sh` | Usage `<shard script> <binary env var> <binary> [binary args...]`; Bazel shard k of n becomes script shard `k+1` of n; unsets `TEST_TOTAL_SHARDS TEST_SHARD_INDEX TEST_SHARD_STATUS_FILE` after touching the status file; `exec bash "$script" "$((index + 1))" "$total" "$@"` | 1458-1505 |
| `race.bzl` | `go_test_race_off(name, test, **kwargs)`; a transition sets `@rules_go//go/config:race` to `False` and records `@rules_go//go/private/rules:original_race` so it matches `bd_for_tests`; used for the docker-lane Contract corpus job | 1530-1588 |

Shard scripts named in `go_test_manifest_shard.sh`: `.github/scripts/embedded-test-shard.sh`, `embedded-storage-test-shard.sh`, `proxied-test-shard.sh`, `server-storage-test-shard.sh`; binary env vars `BEADS_TEST_CMD_BINARY`, `BEADS_TEST_EMBEDDED_TEST_BINARY`, `BEADS_TEST_SERVER_TEST_BINARY` (1462-1479).

## tools/bazel: test-coverage and equivalence checks

| Script | Flags | Fails when | Lines |
|---|---|---|---|
| `check_testcases.py` | `--bep` (required), `--testlogs`, `--not-go LABEL` (repeatable) | a target's or shard's `test.xml` lists no top-level `Test*` testcase without `/`, the BEP has no results, or a `--not-go` label was not tested | 571-667 |
| `check_shard_coverage.py` | `--bep`, `--testlogs`, `--suite LABEL SCRIPT SHARDS` (repeatable), `--whole LABEL` (repeatable) | listed vs ran tests differ (runs `SCRIPT k SHARDS` with `BEADS_TEST_SHARD_LIST_ONLY=1`), shard count mismatch, missing `test.xml`, all tests skipped; ignores `NOT_TESTS = frozenset({"TestMain"})` | 397-569 |
| `equivalence.py` | see docstring, `--go-test-json`, `--job`, `--no-query`, allowlist | package set, test-name set, or (nightly) skip parity differs from `go test` | 967-1227 |
| `run_allowlisted_go_tests.py` | `--allowlist FILE`, `--go GO`, `--dry-run`, `--compile-only` | an allowlisted test matched nothing, skipped, or failed under `go test` | 1590-1786 |

`equivalence.py` constants (chunk lines 1038-1048):

```
GO_LIST_ARGS = ["list", "-e", "-race", "-tags", "gms_pure_go", "-json", "./..."]
SKIP_RE = re.compile(r"^TestEmbedded")
STATUS_RANK = {"skipped": 0, "passed": 1, "failed": 2}
BEST_RANK = {"failed": 0, "skipped": 1, "passed": 2}
ALLOW_KINDS = ("run", "skip")
```

Allowlist entry format (`equivalence_allowlist.txt:1233-1245`): `<package dir> <TestName or glob>  # why` or `... skip  # why`; `*` covers a whole package. Entries cover `cmd/bd` (`TestGOMODCACHENotUnderTestHome`, `TestGoBuildBDCommandIsCWDIndependent`, `TestZZStdioNotLeaked`) and many `scripts` policy tests that walk the source checkout (1249-1279).

`run_allowlisted_go_tests.py` flags (1633-1637): `GO_TEST_FLAGS = ["-short", "-count=1", "-timeout=30m", "-skip", "^TestEmbedded", *BUILD_FLAGS]` with `BUILD_FLAGS = ["-tags", "gms_pure_go"]`; `COMPANIONS = {("cmd/bd", "TestZZStdioNotLeaked"): ["TestAAAStdioBaseline"]}`.

`equivalence.py` is cut off in the chunk at line 1227 ("truncated, 10049 more characters"): the rest of `bazel_observed` and the remaining functions, including `load_allowlist` and `main`, are not visible here.

## tools/bazel: `critpath.py`

Source: chunk lines 669-847. `gap = elapsed - critical_path`; the critical path is the sum of chained `"critical path component"` events (`CP_CAT`, 709). Measurement tiers: T1 steady, T2 cold client, T3 cold farm (never gated), local (never gated) (690-694). Arguments:

```
critpath.py PROFILE [--tier T2] [--budget SECONDS] [--enforce]
                    [--log BAZEL_OUTPUT_LOG] [--top N] [--summary FILE]
```
Defaults: `--tier T2`, `--top 8`, `--summary` falls back to `$GITHUB_STEP_SUMMARY` (778-785, 832). Budget compares `max(elapsed, wall)`; without `--enforce`, over-budget prints a `::warning title=Bazel critical-path budget::` annotation and exits 0 (815-830). With gap under 15% it advises sharding the longest `Testing` member, slimming upload, or attacking the action; otherwise "scheduling gap" (758-774).

## tools/bazel: `go_srcs.py`

Source: chunk lines 1282-1456. Maintains a managed block in `BUILD.bazel` files:

```
filegroup(name = "go_srcs", srcs = glob(["**/*.go"], allow_empty = True), visibility = ["//:__subpackages__"])
```
Markers: `# --- begin go_srcs (managed by tools/bazel/go_srcs.py; run `make bazel-sync`) ---` / `# --- end go_srcs ---` (1338-1339). `PACKAGES` = `backend`, `backend/conformance`, `beadserrors`, `cmd/bd`, `cmd/bd/doctor`, `cmd/bd/doctor/fix`, `internal/types`, `issueops`, `journalops`, `memoryops` (1320-1331); `TREES = ("internal/storage",)` gets an aggregate `tree_go_srcs` (1334-1336, 1366-1379). `--check` prints a diff and exits 1 when stale (`make bazel-sync-check`); it must run from a root containing `MODULE.bazel` and `BUILD.bazel` (1418-1420). `SKIP_DIRS = {"testdata", "node_modules"}` (1341).

## tools/docsmint

`BUILD.bazel` (1938-1968) defines `docsmint_lib` (`docsmint.go`, `legacy.go`, `main.go`; importpath `github.com/steveyegge/beads/tools/docsmint`), `go_binary` `docsmint` and `go_test` `docsmint_test`.

**`main.go`** (2999-3033): usage `go run ./tools/docsmint [repo-root]` (default `"."`); more than two args prints `usage: docsmint [repo-root]` and exits 2; errors exit 1. `scripts/generate-cli-docs.sh` runs it right after `bd help --docs-root` (3010-3011).

**`docsmint.go`** (1970-2279), `run(root)`:

| Path | Role |
|---|---|
| `<root>/build/cli-docs` | generic staging tree |
| `<root>/website/docs/cli-reference` | legacy staging (bd <= v1.1.0), used if the generic tree is absent |
| `<root>/docs/cli-reference` | output pages |
| `<root>/docs/docs.json` | navigation file |

Steps: collect `*.md` pages and sort; `neutralizeSingleFileReference` on `docs/CLI_REFERENCE.md`; recreate target and delete old `.md`; convert legacy pages if needed; `transformPage`; write; `spliceCLINav(docsJSON, append([]string{"cli-reference/index"}, navPages...))` (2001-2071). `transformPage` skips fenced blocks and applies (1989-1992, 2089-2091):

```
htmlCommentRE = regexp.MustCompile(`<!--\s*(.*?)\s*-->`)         -> "{/* $1 */}"
relativePageLinkRE = regexp.MustCompile(`\]\(\./([A-Za-z0-9_-]+)\.md\)`) -> "](/cli-reference/$1)"
```
`neutralizeESMLine` wraps prose lines starting with `export ` or `import ` in an inline code span, using double backticks when the line already has one (2120-2131), because Mintlify parses them as MDX ESM and fails the page. `spliceCLINav` does a textual splice of the `"CLI Reference"` group's `"pages"` array, validates the result with `json.Unmarshal`, and refuses to write on invalid JSON; `verifySiblingGap` fails closed on structural `{ } [ ]` between the `group` and `pages` keys (2168-2278).

**`legacy.go`** (2687-2832): shim removable once `docs/cli-docs.pin` reaches a release with the native emitter (2697-2703). `convertLegacyPage` strips Docusaurus frontmatter (`id/title/slug/sidebar_position`), requires `autoGeneratedComment = "<!-- AUTO-GENERATED: do not edit manually -->"` and a `Generated from` line, drops the `## bd <command>` heading, uses the first body line as `description`, and promotes H3+ headings outside fences via `promoteHeadings` (2705-2758, 2806-2824). `convertLegacyIndex` expects `# CLI Reference` and a `Reference for bd` line (2762-2789).

**Tests** (`docsmint_test.go` 2281-2685, `legacy_test.go` 2834-2997): the `seedStaging` helper builds `build/cli-docs` pages; tests include `TestRunRemovesStaleTargetPages`, `TestRunFailsLoudlyWithoutStaging`, `TestRunFailsLoudlyWithoutCLIReferenceGroup`, `TestConvertLegacyPageProducesGenericForm`, `TestConvertLegacyIndexProducesGenericForm`, `TestConvertLegacyPageFailsOnUnexpectedShape`, `TestRunConsumesLegacyStagingTree`. Lines 2347-2639 of `docsmint_test.go` were not read in detail; only the visible portions are summarised.

**Covers:** `third_party/patches/` (BUILD.bazel, dolt_go_serial.patch, eventsapi_schema_build.patch, flatbuffers_v23_importpath.patch, gozstd_nocgo.patch); `tools/bazel/` (BUILD.bazel, check_shard_coverage.py, check_testcases.py, critpath.py, dolt.bzl, dolt_version_test.sh, equivalence.py [truncated], equivalence_allowlist.txt, go_srcs.py, go_test_manifest_shard.sh, go_test_variant.sh, race.bzl, run_allowlisted_go_tests.py, test_env.sh); `tools/docsmint/` (BUILD.bazel, docsmint.go, docsmint_test.go, legacy.go, legacy_test.go, main.go).
