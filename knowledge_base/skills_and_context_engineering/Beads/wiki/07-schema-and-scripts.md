> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Schema and Scripts

**In one sentence:** `schema/` is a small public Go wrapper that lets outside tools create or upgrade a beads database, and `scripts/` is the repository's toolbox of release, CI, migration-guard, install and reproduction scripts plus the Go tests that police them.

## Key points

- The public `schema` package re-exports only five things from the internal migration engine (`DBConn`, `SchemaSkewError`, `IsSchemaSkewError`, `LatestVersion`, `CurrentVersion`, `MigrateUpWithLock`), all as thin pass-throughs to `internal/storage/schema` (`schema/schema.go:21-48`).
- The package is marked EXPERIMENTAL and outside the compatibility promise; consumers are told to pin an exact beads version (`schema/schema.go:7-9`).
- `MigrateUpWithLock` serialises migrations across processes with a per-database Dolt/MySQL named lock, so it needs a pinned `*sql.Conn` (named locks are session-scoped) and returns how many migrations it applied (`schema/schema.go:42-48`).
- `scripts/ci/` holds the CI command wrappers that are "the source of truth for the target CI tiers"; the Make targets are only aliases (`scripts/README.md:5-14`). Broad Go test wrappers run in an isolated temp HOME/XDG/Dolt environment with `BEADS_TEST_SKIP=dolt` and cap parallelism at 4 (`scripts/README.md:27-38`).
- `scripts/check-migration-hygiene.sh` guards schema migrations against five failure classes (A–E): duplicate version numbers, nondeterministic SQL, edits to shipped migrations, missing ignored-series twins, and prepared DML (`scripts/check-migration-hygiene.sh:17-33`).
- Version checking moved to Go: `check-versions.sh` builds `./scripts/check-versions` and runs the binary so exit statuses 2 (usage), 1 (validation) and 3 (`--expect` mismatch) survive (`scripts/check-versions.sh:23-29`).
- `bump-version.sh` is deprecated and just prints a pointer to `bd mol wisp beads-release --var version=X.Y.Z` (or `update-versions.sh`) and exits 1 (`scripts/bump-version.sh:3-38`), while `release.sh` is documented as the one-command release (`scripts/README.md:96-121`).
- `scripts/conformance.sh` is the single storage-conformance entrypoint, with two tiers and a guard that fails if the top-level `TestConformance` was skipped (`scripts/conformance.sh:5-9`, `scripts/conformance.sh:16-27`).

---

## schema/ — public migration wrapper

Files: `schema/BUILD.bazel`, `schema/schema.go`, `schema/schema_test.go`. The Bazel library depends on `//internal/storage/schema` (`schema/BUILD.bazel:3-8`).

Exported surface (`schema/schema.go`):

| Symbol | What it is | Line |
|---|---|---|
| `DBConn` | alias; minimal query interface satisfied by `*sql.DB`, `*sql.Tx`, `*sql.Conn` | 21 |
| `SchemaSkewError` | alias; returned when the DB schema is ahead of the module (forward drift) | 25 |
| `IsSchemaSkewError(err error) bool` | true if err or any wrapped error is a `*SchemaSkewError` | 29-31 |
| `LatestVersion() int` | schema version this module was built against | 34-36 |
| `CurrentVersion(ctx, db DBConn) (int, error)` | DB's version; no `schema_migrations` table means 0 | 38-42 |
| `MigrateUpWithLock(ctx, conn *sql.Conn, databaseName string) (applied int, err error)` | applies all pending migrations under a named lock | 44-50 |

```go
// LatestVersion returns the schema version this module was built against.
func LatestVersion() int {
	return ischema.LatestVersion()
}
```

Tests (`schema/schema_test.go`): `TestLatestVersionIsPositive` (line 11), `TestIsSchemaSkewErrorDetectsWrappedError` builds `&schema.SchemaSkewError{DBVersion: 9, BinaryVersion: 3}` and checks wrapping with `%w` (lines 17-26), and `TestDBConnSatisfiedByStdlibTypes` is a compile-time check for the three stdlib types (lines 28-34).

## scripts/ — CI wrappers (`scripts/ci/`)

Make targets documented in `scripts/README.md:7-12`:

```bash
make ci-pr-core
make ci-pr-policy
make ci-pr-lint
make ci-package-mcp
make ci-package-npm
```

| Behaviour | Detail | Cite |
|---|---|---|
| Auto-detect repo root, source `.buildflags`, record timing | via `scripts/ci/lib/timing.sh` | `scripts/README.md:18-20` |
| `ci-pr-lint` | delegates to the `scripts/pr-lint` Go driver, same authority as `bd preflight` | `scripts/README.md:22-25` |
| Test isolation | `scripts/ci/lib/test-env.sh` makes temp HOME/XDG/Dolt, isolates git config, sets `BEADS_TEST_SKIP=dolt` | `scripts/README.md:27-31` |
| `BEADS_TEST_ENV_RUN_DOLT=1` | opt in to Dolt tests in broad wrappers | `scripts/README.md:32-33` |
| `BEADS_TEST_ENV_DISABLE=1` | debug against real local config | `scripts/README.md:33-34` |
| `GO_TEST_PKG_PARALLEL`, `GO_TEST_PARALLEL` | default cap of 4 | `scripts/README.md:36-38` |
| `BEADS_TEST_BD_BINARY=/path/to/bd` | reuse a prebuilt binary for MCP/npm gates | `scripts/README.md:54-55` |
| `check-testing-short.sh` | enforces `testing.Short()` only for runtime, stress or large-fixture skips | `scripts/README.md:40-43` |

Package gates: `ci-package-mcp` runs locked `uv sync`, Ruff, mypy, pytest and build checks; `ci-package-npm` runs the npm test suite and `npm pack --dry-run` (`scripts/README.md:47-52`). `scripts/ci/detect-package-gates.sh` decides which package gates apply to a CI event and reads `GITHUB_EVENT_NAME`, `PR_BASE_SHA`, `PR_HEAD_SHA`, `PUSH_BEFORE_SHA`, `PUSH_AFTER_SHA` (`scripts/ci/detect-package-gates.sh:1-12`). Other files in `scripts/ci/` (shard-manifest generators, duration JSON files, install/packaging scripts) are listed in the chunk, but only their names are used here.

## Release and version scripts

`release.sh` steps, per the README (`scripts/README.md:112-121`): stop Dolt servers; run tests and lint; bump versions; commit and push; tag and push; verify or open the Homebrew core formula PR; upgrade local Homebrew; verify. Usage: `./scripts/release.sh 0.9.3` and `./scripts/release.sh 0.9.3 --dry-run` (`scripts/README.md:104-110`). Prerequisites: clean git tree, golangci-lint, Homebrew, push access to `gastownhall/beads` (`scripts/README.md:135-141`).

Files the README says the version bump touches (`scripts/README.md:181-188`): `cmd/bd/version.go`, `plugins/beads/.claude-plugin/plugin.json`, `plugins/beads/.codex-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `integrations/beads-mcp/pyproject.toml`, `README.md`, `PLUGIN.md`. Note the README still documents `bump-version.sh`, but the script itself is deprecated:

```bash
echo "Use the release molecule instead:"
echo "  bd mol wisp beads-release --var version=X.Y.Z"
echo "  ./scripts/update-versions.sh X.Y.Z"
exit 1
```
(`scripts/bump-version.sh:27-38`, abridged)

`check-versions/main.go` "validates every released Beads version surface through the same Go authority used by bd preflight" and calls `versioncheck.CheckUVLockFreshness` from `main` (`scripts/check-versions/main.go:1-2`, `:14-15`); it accepts `--expect VERSION` once only (`:42-45`, via the `Set` method). `sign-windows.sh` signs `.exe` files with osslsigncode using `WINDOWS_SIGNING_CERT_PFX_BASE64` and `WINDOWS_SIGNING_CERT_PASSWORD`; without them it warns and exits 0 so releases continue unsigned (`scripts/README.md:224-264`).

## Source-time policy guards

| Script | Guards against | Cite |
|---|---|---|
| `check-build-tags.sh` | `go build/test/run/generate/install` without `gms_pure_go` tags or `.buildflags`; also requires `.bazelrc` to set the rules_go tags when Bazel is invoked | `scripts/check-build-tags.sh:2-14` |
| `check-migration-hygiene.sh` | five migration failure classes (below) | `scripts/check-migration-hygiene.sh:17-33` |
| `check-testing-short.sh` | misuse of `testing.Short()` | `scripts/README.md:40-43` |
| `check-versions.sh` | version drift across surfaces | `scripts/check-versions.sh:1-3` |
| `pr-preflight.sh` | read-only PR safety report (fork status, risky diff signals, warn-only broken-PR-gate sample of last 60 runs) | `scripts/README.md:57-82` |
| `gh-body-lint` | literal `\n` and `GH#123` refs in `gh --body-file` Markdown; `--fix` option | `scripts/README.md:84-94`, `scripts/gh-body-lint:3-12` |

`check-migration-hygiene.sh` checks, in its own words:

```
#   A. No duplicate migration version numbers (per directory).
#   B. No UUID()/UUID_SHORT()/NOW()/RAND() ... in migration SQL unless ... nondeterminism-allowlist.txt
#   C. No modification/deletion/rename of a migration file that already exists on the base branch.
#   D. A new main-plane migration whose DDL touches a clone-local (dolt_ignored) table must ship an ignored-series twin
#   E. A new main-plane migration must not PREPARE/EXECUTE a DML statement
```
(`scripts/check-migration-hygiene.sh:17-33`, abridged.) The motivating failures are PR 4027's duplicate 0046, PR 4039's `DEFAULT (UUID())` behind the #4259 merge corruption, and in-place edits to 0021..0035 (`:4-15`). This file is truncated in the chunk after the start of check E, so the remaining checks' code is not covered.

## Conformance, migration and upgrade testing

- `scripts/conformance.sh`: Tier 1 runs `BEADS_TEST_EMBEDDED_DOLT=1 CGO_ENABLED=1 go test -tags "$TAGS" -v -timeout 30m ./internal/storage/embeddeddolt/ -run TestConformance`; Tier 2 runs `go test -tags "$TAGS e2e" -timeout 10m ./test/conformance/` (`scripts/conformance.sh:30-47`). `assert_conformance_passed` fails if column-0 `--- SKIP: TestConformance` appears or no `--- PASS: TestConformance` (`:16-22`).
- `scripts/cross-version-smoke-test.sh` inits a workspace with an old `bd`, creates an epic, two issues and a dependency, then reads them with the candidate binary; modes: last 30 tags, `--local`, `--from v0.30.0`, explicit versions, `CANDIDATE_BIN=./bd` (`scripts/cross-version-smoke-test.sh:5-25`).
- `scripts/migrate-jsonl-to-dolt.sh` imports `bd export` JSONL into Dolt over the MySQL protocol; defaults `HOST=127.0.0.1`, `PORT=3307`, `DB=beads`, `USER=root`; options `--port`, `--db`, `--dry-run`; requires `jq` and a mysql CLI or `dolt sql-client` (`scripts/migrate-jsonl-to-dolt.sh:3-18`).
- `scripts/migration-test/release-catalog.json` pins 122 stable module versions verified via Go proxy and SumDB. `go run ./scripts/migration-test/catalog validate|generate scripts/migration-test/release-catalog.json`; validate is offline and checks a pinned SHA-256 digest, generate hits live Go proxy and GitHub APIs (`scripts/migration-test/catalog/README.md:3-19`). As of this chunk the harness (`run.sh`, `historical-dolt-upgrade-test.sh`, `legacy-bridge-test.sh`) does not consume it; only `TestCheckedCatalogIsCanonicalAndComplete` enforces it (`:23-30`).
- `scripts/test.sh` is a test runner that sources `.buildflags` and `ci/lib/test-env.sh`, then builds a skip pattern from `.test-skip` (non-comment, non-empty lines joined with `|`) (`scripts/test.sh:7-26`).

## Benchmarks, reproductions and tooling

- `scripts/bench-ready-indexes/main.go` benchmarks candidate indexes (`candidateIndex{Name, Table, SQL, Drop}`) against query cases using the MySQL driver (`main.go:15-30`).
- `repro-dolt-hang/INCIDENT-REPORT.md` records a 2026-02-23 hang of a shared Dolt server (v1.82.2) under about 20 concurrent agents, which needed a force-kill (`INCIDENT-REPORT.md:3-13`). Other repro directories: `repro-be-1he-slow-path/` and `repro-dolt-prod-timeouts/` (headers only reviewed).
- `scripts/generate-newsletter.py` plus `generate-newsletter_README.md` (setup, usage, cron, supported models) and `scripts/internal/testbash` (a bash resolver for tests, with Windows variant) exist but were not read in detail.
- Many `scripts/*_test.go` files (Bazel, CI policy, pr-preflight, release, workflow tags) parse workflows and run the shell scripts against fixtures, tagged `host-tools`, `no-remote-exec`, `no-remote-cache` (`scripts/BUILD.bazel:3-17`).

## Truncated or unread material

The chunk marks these files as cut ("... (truncated, N more characters)"): `bazel-autofix-push.sh`, `bazel_autofix_push_test.go`, `bazel_cache_mode_test.go`, `bazel_farm_workflow_test.go`, `bazel_fork_mode_test.go`, `bazel_policy_test.go`, `bazel_rbe_prewarm_test.go`, `bazel_skip_allowlist_test.go`, `check-migration-hygiene.sh`, `check_doc_freshness_test.go`, and possibly others after them. This page makes no claims about the cut portions.

**Covers:** `schema/` (BUILD.bazel, schema.go, schema_test.go) and `scripts/` (README.md, BUILD.bazel, check-*.sh, ci/, conformance.sh, release.sh, bump-version.sh, migration-test/, bench-ready-indexes/, repro-* directories, test.sh, and the `*_test.go` policy tests).
