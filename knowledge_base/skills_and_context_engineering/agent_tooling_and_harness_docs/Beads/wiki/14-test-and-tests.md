> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Test suites and test helpers (`test/` and `tests/`)

**In one sentence:** The `test/` and `tests/` directories hold the repo-wide guard tests and differential harnesses that check the `bd` CLI against a Dolt reference (`test/conformance`), against its own previous build (`tests/oracle-a`), and against a pinned v0.49.6 release (`tests/regression`), plus structural tests that keep docs, Dolt version pins and `TestMain` cleanup honest.

## Key points

- `test/conformance` is an end-to-end harness that runs the real `bd` binary through a declarative backend registry (`Profiles`), and every candidate backend is compared with the single `Reference` profile, `dolt-embedded` (`test/conformance/profiles.go:1-17`, `:48-55`, `:58-65`).
- The e2e corpus is a list of named `scenario` values (`name`, `steps [][]string`, `unordered`). IDs are pinned with `--id` so they match across backends, and `unordered` scenarios are sorted by id before comparison (`test/conformance/e2e_test.go:22-32`, `:37`).
- `TestExportImportRoundTripE2E` seeds a rich fixture, runs `bd export`, restores into a fresh workspace with `bd import`, and re-exports. It asserts both completeness (every token in `roundTripTokens` is present) and losslessness (canonicalised records are equal) (`test/conformance/roundtrip_test.go:64-68`, `:74-94`, `:166-192`).
- `test/docsync` keeps `docs/docs.json` navigation, published pages, links and redirects in exact correspondence. It also pins that the Dolt version is the same in the docs prose, the install snippet and the test container tag (`test/docsync/docsync_test.go:1-10`, `:208`, `:234`, `:278`, `:345`, `:400`; `test/docsync/doltpin_test.go:28-53`).
- `test/testmainconvention` parses every `_test.go` file with `go/ast`. It fails any `TestMain` that both defers `TerminateDoltContainer` and calls `os.Exit` in its own body, because `os.Exit` skips deferred calls and this leaked 101 containers over six days (`test/testmainconvention/testmain_convention_test.go:1-8`, `:111-163`).
- Oracle A (`tests/oracle-a`) builds a REFERENCE `bd` from the merge-base with `origin/main` and a CANDIDATE `bd` from the working tree. It replays curated scenarios against both and diffs exit code, stderr and JSON-aware stdout, with zero tolerated in-scope divergences (`tests/oracle-a/README.md:1-20`, `:9-11`).
- Oracle A's green result is deliberately scoped: only the `IN_SCOPE_CMDS` and `IN_SCOPE_FLAGS` surface is a gate. Tiebreak ordering, minted IDs and `BEADS_TEST_MODE=1` construction paths are explicitly ungated (`tests/oracle-a/README.md:89-123`; `tests/oracle-a/harness/src/bin/scoreboard.rs:15-40`).
- `tests/regression` runs differential tests between a pinned baseline `bd` (`v0.49.6`, from `BASELINE_VERSION`) and a candidate built from the current worktree, each in isolated workspaces, against an isolated Dolt test container (`tests/regression/BASELINE_VERSION:1`; `tests/regression/regression_test.go:1-11`, `:52-110`).

---

## `test/conformance` — end-to-end differential harness

### Backend registry (`profiles.go`)

The package comment says the suite "complements the in-process store suite (backend/conformance)" and exercises the whole CLI path (`bd init`, the factory, `metadata.json`, output formatting) against the Dolt reference. It sits behind the `e2e` build tag because it shells out to a freshly built `bd`. It is marked EXPERIMENTAL: pin an exact beads version (`test/conformance/profiles.go:1-17`).

```go
type Workspace struct {
	Dir string
}

type BackendProfile struct {
	Name string
	Reference bool
	Available func() bool
	InitArgs func(ws *Workspace) []string
	Env func(ws *Workspace) []string
	XFail map[string]string
}
```
(`test/conformance/profiles.go:21-23`, `:28-45`, comments elided)

| Field | Meaning (from the source comments) |
|---|---|
| `Name` | identifies the backend in output and in XFail keys (`profiles.go:29-30`) |
| `Reference` | marks the differential baseline; exactly one profile must set it (`dolt-embedded`) (`profiles.go:31-33`) |
| `Available` | whether the backend can run here; unavailable profiles are skipped, not failed (`profiles.go:34-36`) |
| `InitArgs` | extra args appended to `bd init` for a fresh workspace (`profiles.go:37-38`) |
| `Env` | extra `KEY=VALUE` environment for every `bd` invocation in the workspace (`profiles.go:39-40`) |
| `XFail` | scenarios the backend is known not to match, each with a reason; reported as XFAIL, and an XFAIL that starts matching is flagged so the list can only shrink (`profiles.go:41-44`) |

The only registered profile is the reference, and two helpers select profiles:

```go
var Profiles = []BackendProfile{
	{
		Name:      "dolt-embedded",
		Reference: true,
		Available: func() bool { return true },
		InitArgs:  func(*Workspace) []string { return nil },
	},
}
```
(`test/conformance/profiles.go:48-55`)

`Reference()` returns the single reference profile and panics with `conformance: no reference profile registered` if none exists (`profiles.go:58-65`). `Candidates()` returns non-reference profiles whose `Available` is non-nil and returns true (`profiles.go:68-77`).

### Scenario corpus (`e2e_test.go`)

```go
type scenario struct {
	name      string
	steps     [][]string
	unordered bool
}
```
(`test/conformance/e2e_test.go:28-32`)

- `unordered` marks a scenario whose JSON-array output has no contractual order; array elements are sorted by id before comparison, matching "the bts-rs oracle's multiset semantics" (`e2e_test.go:22-27`).
- The corpus is described as "deliberately compact (the gc lifecycle + config)"; the bts-rs 523-scenario differential corpus is said to cover both maintained storage families (`e2e_test.go:34-36`).
- Scenarios visible in the chunk (the file is cut part-way, see Covers): `create-show`, `list`, `dep-ready-gating`, `close-reopen`, `update`, `label`, `config`, `stats`, `stale`, `promote`, `rename`, `mol-progress`, `update-no-history-demote`, `count-by-priority-label`, `audit-label-add-remove`, `config-case-variant-key`, `create-parent-autoid`, `search-metadata-json`, `list-ready-parent-recursive`, `blocked-projection`, `search-desc-contains-and-status`, `list-parent-flat-nonrecursive`, `reopen-already-open-and-defer-clear`, `wisp-list-gc-closed`, `update-status-in-progress-started-at` (`e2e_test.go:38-261`).

Example with the dependency-gating contract:

```go
{name: "dep-ready-gating", steps: [][]string{
	{"create", "root", "--id", "cf-r1", "-t", "task"},
	{"create", "blocked", "--id", "cf-r2", "-t", "task"},
	{"dep", "add", "cf-r2", "cf-r1"},
	{"ready", "--json"},
	{"close", "cf-r1"},
	{"ready", "--json"},
}},
```
(`e2e_test.go:47-54`)

Notable facts recorded in the comments:

| Scenario | What the comment says it pins | Lines |
|---|---|---|
| `stale` | a fresh issue is never stale; exercises `GetStaleIssues` plus dialect translation; the found path is covered at store level by `RunDeferredReads` | `e2e_test.go:83-90` |
| `promote` | `PromoteFromEphemeral`: promote a wisp to a durable issue | `e2e_test.go:91-97` |
| `rename` | `UpdateIssueID`: rekey an id; dependents follow | `e2e_test.go:98-105` |
| `mol-progress` | `GetMoleculeProgress` rollup over parent-child children | `e2e_test.go:106-113` |
| `config-case-variant-key` | the `key` column is case-sensitive on both maintained backends: `config get custom.teamname` does not see a value set under `custom.TeamName` | `e2e_test.go:143-154` |
| `create-parent-autoid` | children auto-mint ids (`cf-cp1.1` / `cf-cp1.2`) via `GetNextChildID` | `e2e_test.go:155-163` |
| `list-ready-parent-recursive` | `WITH RECURSIVE` descendant CTE returns child and grandchild (transitive, not one-hop) | `e2e_test.go:187-196` |
| `blocked-projection` | reads the denormalized `is_blocked` projection; blocked becomes `[]` after closing the blocker | `e2e_test.go:197-208` |
| `reopen-already-open-and-defer-clear` | `RowsAffected()==0` gives AlreadyOpen with exit 0; reopen clears `defer_until` and `close_reason` | `e2e_test.go:232-245` |
| `wisp-list-gc-closed` | wisps-table routing and closed-wisp cascade delete; `--closed --force` avoids the time-dependent age path | `e2e_test.go:246-256` |
| `update-status-in-progress-started-at` | `started_at` goes null to present on first `in_progress` transition | `e2e_test.go:257-266` |

One discovered constraint: `bd create` rejects `--id` together with `--parent` (`cannot specify both --id and --parent flags`), so parent-child scenarios pin the auto-generated dotted ids (`cf-pp.1`, `cf-pp.1.1`) instead (`e2e_test.go:167-173`). The init prefix is `cf`, so every pinned id is `cf-*` (`e2e_test.go:166-168`). The reference is the embedded Dolt build with `-tags gms_pure_go` (`e2e_test.go:164-166`).

### Export/import round-trip (`roundtrip_test.go`)

The portable JSONL path (`bd export` -> git -> `bd import`) is the backend-agnostic backup for stores without Dolt-native `CALL DOLT_BACKUP`. The test is a self-consistency (idempotence) check, so it lives outside `corpus` (`roundtrip_test.go:15-23`).

```go
var roundTripConfig = [][]string{
	{"config", "set", "types.custom", "spike"},
	{"config", "set", "status.custom", "triage"},
}
```
(`test/conformance/roundtrip_test.go:31-34`)

Config is replayed into the restore workspace because `bd export` carries issue data only and a custom status is rejected on import (`invalid status: triage`) unless `status.custom` is set first (`roundtrip_test.go:25-30`).

`roundTripSeed` covers built-in and custom types, a custom status, metadata JSON, labels, `parent-child` and `blocks` dependencies, comments, notes, a deferred issue, a `close_reason`, and the null-to-present `started_at` transition; wisps are intentionally absent (`roundtrip_test.go:36-44`). `roundTripTokens` must all appear in the first export, which closes the gap of a "symmetric drop" where a field lost on both sides still round-trips (`roundtrip_test.go:60-68`):

```go
var roundTripTokens = []string{
	`"issue_type":"spike"`, `"status":"triage"`, `"team":"core"`,
	`"close_reason":"fixed it"`, `design notes`, `"backend"`, `"urgent"`,
	`first comment`, `second comment`, `parent-child`, `blocks`,
	`"assignee":"alice"`, `defer_until`,
}
```
(`roundtrip_test.go:64-69`)

| Function | Job | Lines |
|---|---|---|
| `TestExportImportRoundTripE2E` | loops over `Reference()` plus `Candidates()`; checks tokens, then compares `canonicalRecords(exp)` with `canonicalRecords(reexp)` | `roundtrip_test.go:74-92` |
| `seedAndExport` | init, run config and seed, `bd export -o export.jsonl` | `roundtrip_test.go:96-106` |
| `restoreAndReexport` | init a second fresh workspace, restore config before data, `bd import`, re-export | `roundtrip_test.go:110-124` |
| `initRoundTripWorkspace` | temp dir plus `bd init -p rt --quiet` plus profile `InitArgs` | `roundtrip_test.go:128-140` |
| `canonicalRecords` | drops ephemeral lease keys from each record and sorts the lines | `roundtrip_test.go:166-190` |
| `firstRecordDiff` | reports the first differing record or a record-count difference | `roundtrip_test.go:194-209` |

```go
var ephemeralExportKeys = []string{"lease_expires_at", "heartbeat_at", "lease_granted_node", "row_lock"}
```
(`roundtrip_test.go:159`) These runtime claim/lease fields live in the ephemeral node-local leases table (`bd-lrgn1`); their exact restore semantics are pinned in `cmd/bd/protocol/lease_claim_test.go` (L1.2) (`roundtrip_test.go:151-158`).

### Bazel

`test/conformance/BUILD.bazel` defines `go_library(name = "conformance", srcs = ["profiles.go"], importpath = "github.com/steveyegge/beads/test/conformance")` with public visibility (`test/conformance/BUILD.bazel:1-9`).

---

## `test/docsync` — documentation guards

The package comment: it "keeps the Mintlify site under docs/ and its navigation in docs/docs.json in exact correspondence, and keeps local markdown links resolving across the documentation trees", modeled on the Gas City docsync guard. `docs/` links are root-relative and extensionless (Mintlify routes), while `engdocs/` and root markdown are GitHub-viewed and need exact file paths (`test/docsync/docsync_test.go:1-10`).

| Test | Rule it enforces | Lines |
|---|---|---|
| `TestMintNavigationPagesExist` | every `docs.json` nav entry points at a real `.md` or `.mdx` page under `docs/` | `docsync_test.go:208-229` |
| `TestEveryDocsPageIsPublished` | every markdown file under `docs/` must be in the nav, except `docsPublishExemptions` | `docsync_test.go:234-273` |
| `TestDocsSiteLinks` | published pages use root-relative extensionless links whose routes resolve; exempt stubs use exact relative paths | `docsync_test.go:278-341` |
| `TestEngdocsAndRootMarkdownLinks` | `engdocs/` plus `rootDocFiles` links must be exact existing file paths | `docsync_test.go:345-393` |
| `TestMintRedirectsResolve` | the `docs.json` `redirects` array must be non-empty, well-formed and point at existing pages; `:slug*` wildcards are checked for shape only | `docsync_test.go:400-` (rest cut) |

```go
var docsPublishExemptions = map[string]bool{
	"CLI_REFERENCE.md": true, // generated single-file reference (bd help --all)
	"RECOVERY.md": true,
}
```
(`docsync_test.go:40-47`, comments trimmed). `RECOVERY.md` is a deliberate exception because released binaries print `docs/RECOVERY.md#pk-fork-refused` and github.com blob URLs cannot be redirected (`docsync_test.go:43-46`). The list should stay tiny; moved pages get a `redirects` entry instead of a pointer stub (`docsync_test.go:36-39`).

```go
var rootDocFiles = []string{
	"README.md", "AGENTS.md", "AGENT_INSTRUCTIONS.md", "CONTRIBUTING.md",
	"CLAUDE.md", "RELEASING.md", "PR_MAINTAINER_GUIDELINES.md",
}
```
(`docsync_test.go:52-60`, reflowed). `CHANGELOG.md` is deliberately absent because its historical entries reference files that no longer exist (`docsync_test.go:49-51`).

Helpers: `repoRoot()` honours `bazeltest.OverrideRoot()` (`:26-31`), `markdownLinkRE` is `\[[^][]*\]\(([^)]+)\)` (`:34`), and `collectMintPages` recursively gathers every `pages` string array from the decoded JSON (`:62-82`). `extractMarkdownLinks` skips images and trims `<>` and titles (`:124-143`); `stripCodeFences` removes fenced blocks so example links are not checked (`:147-161`); `isExternalLink` treats `http://`, `https://`, `mailto:`, `tel:` and `#` as external (`:163-174`); `routeExists` tries `.md`, `.mdx`, `index.md`, `index.mdx` and a raw static asset path (`:187-204`). (Line numbers in this paragraph are relative to `docsync_test.go`.)

### Dolt version pin (`doltpin_test.go`)

The pinned Dolt version appears in three places that must agree: the prose pin and the install snippet in `docs/architecture/dolt.md`, and the test container tag in `internal/testutil/testdoltcommon.go`. The files are read as text so the docs guard does not pull in testcontainers (`test/docsync/doltpin_test.go:10-16`).

```go
doltPinProseRE   = regexp.MustCompile(`Beads pins Dolt to \*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*`)
doltPinSnippetRE = regexp.MustCompile(`DOLT_VERSION=([0-9]+\.[0-9]+\.[0-9]+)`)
doltPinImageRE   = regexp.MustCompile(`DoltDockerImage = "dolthub/dolt-sql-server:([0-9]+\.[0-9]+\.[0-9]+)"`)
```
(`doltpin_test.go:22-26`)

`TestDoltVersionPinsAgree` fails if prose != snippet, or prose != image, and its "no match" error tells maintainers to update the guard rather than delete it (`doltpin_test.go:28-53`). The comment records that the docs previously drifted onto a Dolt release with a broken `CALL DOLT_RESET('--hard')` (`doltpin_test.go:10-14`).

### Init-safety recovery doc (`init_safety_recovery_test.go`)

Two re-clone gotchas from incident `ga-vrq5pu` are guarded (`init_safety_recovery_test.go:7-20`):

1. A damaged or set-aside Dolt database directory left inside the sql-server's `data_dir` crash-loops the server (symptom `root hash doesn't exist: <hash>`), since every subdirectory is treated as a database.
2. A fresh clone lacks dolt-ignored clone-local tables (leases, wisps, events, `local_metadata`) until `bd migrate schema` has run once (symptom `table not found: leases`; success output `Schema already at v<N>`).

`TestInitSafetyRecoveryDocCoversReCloneGotchas` checks four substrings in `docs/recovery/init-safety.md`, then checks the phrase `move it outside data_dir` inside the `### Gotcha 1` section only (whole-file substring checks had stayed green through a rewrite that inverted the advice), then pins the `## re-clone-gotchas` heading (`init_safety_recovery_test.go:21-68`).

```go
const (
	reCloneGotchasAnchor  = "re-clone-gotchas"
	reCloneGotchasHeading = "## " + reCloneGotchasAnchor
	gotcha1Heading = "### Gotcha 1"
)
```
(`init_safety_recovery_test.go:70-78`, comments elided)

Helpers: `docSection` returns markdown up to the next heading while ignoring headings inside fences (`:83-104`); `hasHeadingLine` matches a whole heading line (`:107-117`); `flattenProse` lowercases and strips `*`, backticks and line wraps (underscores kept) (`:119-122`). `TestInitSafetyCLIHelpCoversReCloneGotchas` applies the same checks to `cmd/bd/init_safety_help.go` and requires the link `docs/recovery/init-safety.md#re-clone-gotchas` (`:139-166`). The generated `docs/cli-reference/init-safety.md` is intentionally not checked, because it is regenerated from a pinned released tag per `docs/cli-docs.pin` (`:129-137`).

### Bazel

`go_test(name = "docsync_test")` lists `docsync_test.go`, `doltpin_test.go`, `init_safety_recovery_test.go`, with data `//:docsync_files`, `//cmd/bd:init_safety_help.go`, `//internal/testutil:testdoltcommon.go` and dep `//internal/testutil/bazeltest` (`test/docsync/BUILD.bazel:1-16`).

---

## `test/testmainconvention` — TestMain cleanup rule

The rule from bug `be-5kkk6`: a `TestMain` that both defers `testutil.TerminateDoltContainer` and calls `os.Exit` never runs the cleanup. Three TestMain functions had this shape and leaked 101 containers over six days. The fix pattern is `testMainInner`: `TestMain` becomes `os.Exit(testMainInner(m))` and `testMainInner` holds the defer and returns an int on every path (`test/testmainconvention/testmain_convention_test.go:1-8`).

| Helper | Detects | Line |
|---|---|---|
| `isTestMain` | `func TestMain(m *testing.M)` (no receiver, one `*testing.M` parameter) | `:30` |
| `isOsExitCall` | a call to `os.Exit` | `:51` |
| `isTerminateDoltContainerCall` | any call whose selector is `TerminateDoltContainer`, independent of import alias | `:67` |
| `bodyHasDefer` | a defer matching the predicate in the function's own scope, not nested `FuncLit` | `:78` |
| `bodyHasCall` | a matching call anywhere in the function's own scope, including inside an if-block | `:95` |

`TestNoTestMainDefersTerminateDoltContainerBeforeOsExit` walks the repo (skipping `.git` and `testdata`), parses each `_test.go` file with `parser.ParseFile`, and records files whose TestMain has both a matching defer and an `os.Exit` call. The error message tells the author to convert to the `testMainInner` pattern and lists violations sorted (`testmain_convention_test.go:111-163`). The package declares `go_test(name = "testmainconvention_test")` in Bazel (`test/testmainconvention/BUILD.bazel:1-7`).

---

## `tests/integration` — Python integration tests

Only a README is in the chunk. Prerequisites: `bd` installed via `scripts/install.sh`, and Python 3.7+. Run with `python3 -m pytest tests/integration/` (`tests/integration/README.md:5-15`). New tests should use temp workspaces, test real `bd` CLI commands, use embedded mode (no Dolt server), verify via `bd show --json` or `bd list --json`, clean up in `finally` blocks, and print clear output (`tests/integration/README.md:17-26`).

---

## `tests/oracle-a` — refactor-safety differential

Oracle A "answers one question mechanically: did this change alter any user-visible `bd` behavior?" (`tests/oracle-a/README.md:3-4`).

| Role | Built from |
|---|---|
| REFERENCE | the merge-base with `origin/main` (overridable via `REF_REF`) |
| CANDIDATE | the current working tree (HEAD plus uncommitted) |

(`tests/oracle-a/README.md:9-11`.) Each step compares exit code, stderr and JSON-aware stdout (key order ignored, arrays as multisets by default or sequences for `ordered` scenarios). Timestamps, UUIDs and host identity are normalized to `<TS>`/`<UUID>`/`<ACTOR>`/`<EMAIL>`. "Tolerated in-scope divergences: zero." (`README.md:14-20`).

### Running it

```sh
tests/oracle-a/run-oracle-a.sh
```
Exit status: `0` = 100% in-scope pass, `1` = at least one in-scope divergence, `2` = setup/build error (`README.md:22-30`; `run-oracle-a.sh:27-28`).

| Override | Effect | Lines |
|---|---|---|
| `REF_REF=<gitref>` | compare against something other than the merge-base (e.g. a release tag) | `README.md:34` |
| `ORACLE_CATALOG=1` | deep tier: also run `harness/scenarios/enumerated.json` (~500 deterministic scenarios), ~10-15 min | `README.md:36-39` |
| `KEEP_ARTIFACTS=1` | keep the scratch build dir for inspection | `README.md:40-41` |

Two tiers: **curated** (`harness/src/scenarios.rs`, fast, always green) and **enumerated catalog**; non-deterministic entries (ID minting, non-reproducible init output) are excluded and entries already curated are de-duplicated (`README.md:43-52`). Prerequisites: `cargo`, a CGO toolchain and `go` (both binaries use `CGO_ENABLED=1 -tags gms_pure_go`, mandatory per `engdocs/ICU-POLICY.md`), `git` with `origin/main` fetched, and `jq` (`README.md:54-63`). Runtime is about 2-7 minutes; no Dolt server is involved because every scenario uses embedded Dolt in its own tempdir (`README.md:65-73`).

### What green proves and does not prove

Proves, for the curated scenarios: byte-identical (post-normalization) exit codes, stderr and JSON-structural stdout, covering close-to-ready `is_blocked` propagation, transitive and parent-child blocking, cycle rejection, claim lifecycle with idempotent self-reclaim, storage tiers, `delete` and real `purge`, `comment`, `config`, metadata, `list --label`, and error contracts (`README.md:75-87`).

Does not prove (`README.md:89-123`):

- Only the in-scope surface is gated; out-of-scope commands and flags are not.
- Ordering tiebreaks are ungated: `created_at DESC` with an `id ASC` final tiebreak is nondeterministic across runs, so arrays are multisets unless a scenario has all-distinct priorities and is marked `ordered`. The >48h hybrid-priority arm is unreachable without an injectable clock.
- Minted-ID paths are ungated: every create passes `--id`, because a minted id hashes the wall-clock time.
- Anything invisible to stdout, stderr or exit code (post-commit hooks, rollback-suppressed side effects, commit counts, timestamp values).
- `BEADS_TEST_MODE=1` changes store construction (auto-server off, port rewiring), so mode and topology construction paths are not covered.
- It is a same-backend (embedded Dolt) before-vs-after gate, not cross-backend conformance.

### Shell driver (`run-oracle-a.sh`)

Steps in order (`tests/oracle-a/run-oracle-a.sh`):

1. Preflight: `cargo`, `go`, a C compiler, and resolving `REF_REF` and HEAD via `git rev-parse` (`:117-123`). If candidate == reference with a clean tree, it logs that the run proves the rig is leak-free (`:125-129`).
2. Build REFERENCE from an isolated detached `git worktree add` with `CGO_ENABLED=1 go build -tags "$BUILD_TAGS" -o "$REF_BIN" ./cmd/bd` (`:132-139`).
3. Build CANDIDATE from the working tree, then restore `go.mod`/`go.sum` only if the build changed them, using pre-run snapshots (restore-to-pre-run, never to HEAD) (`:141-150`, comment at `:71-77`).
4. Build the harness with `cargo build --release --bins`, delete old goldens (`rm -rf "$HARNESS_DIR/testdata/golden"`), and run `capture_golden` with `ORACLE_REFERENCE_BD` (`:152-166`).
5. Floor assertion (`:168-202`): with `jq`, count `create` steps that exited 0 and emitted JSON with an `id`; if the total is zero, die with "golden floor FAILED" (setup error, exit 2). The comment explains that without a floor a totally broken reference would score 100% because both sides fail identically.
6. Run `ORACLE_CANDIDATE="$CAND_BIN" "$SCOREBOARD"`, parse the `PASS:`/`FAIL:` line from the IN-SCOPE section, and exit 0 on zero failures, otherwise print per-divergence detail from `/tmp/oracle-a-failures.txt` and exit 1 (`:204-232`).

### Rust harness (`tests/oracle-a/harness`)

`Cargo.toml`: package `bd-conformance` 0.0.0, edition 2021, `MIT OR Apache-2.0`, intentionally out-of-workspace with dependencies `serde` (derive), `serde_json`, `tempfile`, `regex`, and two bins (`tests/oracle-a/harness/Cargo.toml:1-26`):

```toml
[[bin]]
name = "capture_golden"
path = "src/bin/capture_golden.rs"

[[bin]]
name = "scoreboard"
path = "src/bin/scoreboard.rs"
```

`.gitignore` ignores `/target/` and `/testdata/` (goldens re-captured every run), while `Cargo.lock` is committed to keep the two bins reproducible (`harness/.gitignore:1-9`). `PROVENANCE.md` lists the sources: `differential.rs`, `scenarios.rs`, `scenarios/enumerated.json`, `bin/capture_golden.rs`, `bin/scoreboard.rs` (`PROVENANCE.md:3-21`). `lib.rs` exposes `pub mod differential; pub mod scenarios;` (`lib.rs:9-10`).

**`differential.rs`** (340 lines):

```rust
pub const ACTOR_NAME: &str = "CI Bot";
pub const ACTOR_EMAIL: &str = "ci@beads.test";

pub struct Scenario {
    pub name: String,
    pub prefix: String,
    pub steps: Vec<Vec<String>>,
    #[serde(default)]
    pub ordered: bool,
}
```
(`differential.rs:20-21`, `:26-35`)

- `StepResult { args, exit, stdout, stderr }` and `Trace { scenario, steps }` are the captured, normalized result (`:59-72`).
- `normalize()` collapses RFC3339 timestamps to `<TS>`, 8-4-4-4-12 hex UUIDs to `<UUID>`, then `ACTOR_EMAIL` to `<EMAIL>` and `ACTOR_NAME` to `<ACTOR>` (`:74-99`).
- `run_scenario` creates a `tempfile::tempdir()`, runs `init -p <prefix> --quiet` (output discarded), then each step. The command uses `.env_clear()` and `.env("BEADS_TEST_MODE", "1")`, copying only `PATH`, `HOME`, `TMPDIR` (`:104-137`).
- `stdout_equiv` parses both sides as JSON; if `ordered`, uses `values_equiv_ordered`, else `values_equiv` (arrays as multisets, objects key-order-insensitive); non-JSON falls back to string equality (`:194-203`, `:207-221`, `:223-250`).
- `diff` compares per step the exit code, stdout (`stdout_equiv`) and trimmed stderr, and finally adds a `step count` divergence if lengths differ (`:255-299`).
- A unit test, `ordered_comparison_bites_on_permutations_multiset_does_not`, asserts a permuted array equals as a multiset but not as a sequence (`:301-312`; the rest of the test is cut).

**`bin/capture_golden.rs`:** requires `ORACLE_REFERENCE_BD` (exit 2 otherwise), writes `testdata/golden/<scenario>.trace.json`, includes the catalog when `ORACLE_CATALOG` is set, supports `ORACLE_ONLY=name1,name2` to re-capture a subset, and exits 1 on any scenario failure (`capture_golden.rs:13-61`).

**`bin/scoreboard.rs`:** requires `ORACLE_CANDIDATE` (exit 2 otherwise). A scenario is in scope iff every command is in `IN_SCOPE_CMDS`, every flag is in `IN_SCOPE_FLAGS`, and every `JSON_OUTPUT_CMDS` command is run with `--json` (`scoreboard.rs:42-62`).

```rust
const IN_SCOPE_CMDS: &[&str] = &[
    "init", "create", "show", "list", "ready", "update", "close", "reopen", "delete", "purge",
    "dep", "count", "query", "config", "version", "sql", "comment", "comments", "add", "remove",
    "set", "get",
];
```
(`scoreboard.rs:15-18`)

| Constant | Contents | Lines |
|---|---|---|
| `IN_SCOPE_CMDS` | 22 command names above | `scoreboard.rs:15-18` |
| `IN_SCOPE_FLAGS` | `--id`, `--force`, `-p`/`--priority`, `-t`/`--type`, `-d`/`--description`, `--json`, `-a`/`--assignee`, `--deps`, `-l`/`--labels`/`--label`, `--metadata`, `--metadata-field`, `--parent`, `--ephemeral`, `--no-history`, `--defer`, `--graph`, `--title`, `--all`, `-n`/`--limit`, `-s`/`--status`, `--created-before`, `--include-infra`, `--include-gates`, `--include-templates`, `--skip-labels`, `--include-ephemeral`, `-u`/`--unassigned`, `--claim`, `--add-label`, `--remove-label`, `--set-metadata`, `-r`/`--reason`, `--dry-run`, `-q`/`--quiet` | `scoreboard.rs:22-30` |
| `JSON_OUTPUT_CMDS` | `create`, `show`, `list`, `ready`, `count`, `update`, `close`, `reopen`, `delete`, `purge`, `query`, `version`, `stats`, `comment`, `comments` | `scoreboard.rs:37-40` |

The scoreboard tallies in-scope pass and fail, out-of-scope pass and fail (informational), and `no-golden` counts, groups in-scope failures by first verb, prints `PASS: n   FAIL: m   (p%)`, and writes all in-scope failures to `/tmp/oracle-a-failures.txt` (`scoreboard.rs:65-134`).

**`scenarios.rs`:** `all()` is the curated set that always runs; `catalog()` loads `scenarios/enumerated.json` into `CatalogEntry { name, prefix, steps, deterministic }` (default `deterministic = true`) and keeps only deterministic, non-empty, non-curated entries (`scenarios.rs:14-52`). Curated scenarios visible in the chunk (the file is cut after the `labels` scenario, see Covers): `graph_close_ready`, `ordering`, `list_order_by_priority` (marked `.ordered()`, distinct priorities P3,P0,P2,P1 must come back P0..P3), `cycle_reject`, `dep_retype` (bd rejects retype), `tiers_ephemeral`, `claim_lifecycle`, `error_notfound`, `metadata_filter`, `labels` (`scenarios.rs:58-180`). Example:

```rust
Scenario::new(
    "graph_close_ready",
    "g",
    &[
        &["create", "Root issue", "--id", "g-root", "--force", "-p", "1", "-t", "feature", "-d", "root", "--json"],
        &["create", "Dep issue", "--id", "g-dep", "--force", "-p", "2", "-t", "task", "-d", "dep", "--json"],
        &["dep", "add", "g-root", "g-dep", "--type", "blocks", "--json"],
        &["ready", "--json"],
        &["close", "g-dep", "--force", "--json"],
        &["ready", "--json"],
        &["show", "g-root", "--json"],
    ],
),
```
(`scenarios.rs:58-70`)

---

## `tests/regression` — pinned-baseline differential

`BASELINE_VERSION` contains `v0.49.6` (`tests/regression/BASELINE_VERSION:1`).

### Harness (`regression_test.go`, build tag `regression`)

The package comment: differential testing between a pinned baseline `bd` (v0.49.6) and the current worktree build. Each scenario runs the same CLI commands against both binaries in isolated workspaces, snapshots state via `bd list` + `bd show`, normalizes volatile fields and IDs, and diffs. Run with `go test -tags=regression -timeout=10m ./tests/regression/...` or `make test-regression` (`regression_test.go:3-11`).

- `TestMain` is `os.Exit(testMainInner(m))`; `testMainInner` holds the body so its defer runs, with a comment citing `be-5kkk6` (`regression_test.go:45-52`). It returns 0 on Windows, SKIPs (return 0) when `dolt` is missing from `PATH`, and returns 1 under `GITHUB_ACTIONS=true` if dolt is missing (`:53-67`). It sets `BEADS_TEST_MODE=1` and `BEADS_TEST_SERVER=1`, calls `testutil.EnsureDoltContainerForTestMain()`, defers `testutil.TerminateDoltContainer()`, builds the candidate, resolves the baseline, and runs `m.Run()` (`:68-108`).
- `buildCandidate` runs `go build -tags gms_pure_go -o <out> ./cmd/bd` in the module root, and `buildEnv` adds `CGO_CFLAGS`/`CGO_CPPFLAGS`/`CGO_LDFLAGS` from `brew --prefix icu4c` when available (`:133-164`).
- `getBaseline` precedence: `BD_REGRESSION_BASELINE_BIN` env override, then the cache `<UserCacheDir>/beads-regression/bd-<version>`, then download of `https://github.com/steveyegge/beads/releases/download/<version>/beads_<ver>_<GOOS>_<GOARCH>.tar.gz`, extracting the `bd` binary (`:166-248`).
- `workspace{dir, bdPath, t, createdIDs}`: `newWorkspace` creates a temp dir, `git init`, sets git user, commits `.gitkeep`, and runs `bd init --prefix t<fnv64a-hash-of-dir> --quiet` so each workspace gets its own Dolt database (`:254-292`).
- `runEnv()` is an explicit environment: `PATH`, `HOME=<workspace dir>`, `BEADS_TEST_MODE=1`, `BD_NO_DAEMON=1`, `BEADS_NO_DAEMON=1`, `BD_DISABLE_METRICS=1`, `BD_DISABLE_EVENT_FLUSH=1`, `GIT_CONFIG_NOSYSTEM=1`, plus `BEADS_DOLT_PORT`/`BEADS_DOLT_SERVER_PORT` when the test Dolt server port is known (`:335-359`). The daemon variables exist because the v0.49.6 baseline still has daemon mode.
- `cleanupBaselineDaemon` stops any baseline daemon with `daemon stop` and `pkill -f` at cleanup (`:310-333`).
- `create` runs `bd create --silent` and records the returned id in `createdIDs`; `snapshot` runs `bd list --json -n 0 --all` then shows each issue, replacing the removed `bd export` command (`:388-414`).

### Scenarios (`scenarios_test.go`)

Foundational scenarios use `compareExports(t, func(w *workspace){...})`: `TestBasicLifecycle`, `TestLabelsRoundTrip`, `TestDependenciesRoundTrip`, `TestCommentsRoundTrip`, `TestFilteredExport` (with `full` and `status_open` subtests using `canonicalIDMap`), `TestReopenRoundTrip`, `TestUpdateFieldPreservation` ("Catches 'partial update clobbers fields'") (`tests/regression/scenarios_test.go:20-110`).

```go
func TestBasicLifecycle(t *testing.T) {
	compareExports(t, func(w *workspace) {
		id1 := w.create("--title", "First task", "--type", "task", "--priority", "2")
		id2 := w.create("--title", "Bug report", "--type", "bug", "--priority", "1")

		w.run("update", id1, "--title", "First task (updated)")
		w.run("close", id2, "--reason", "fixed")
	})
}
```
(`scenarios_test.go:20-28`)

### Discovery suite (`discovery_test.go`, `DISCOVERY.md`)

`discovery_test.go` has build tags `regression && discovery`. Its tests were found during manual regression testing on 2026-02-22 and exercise the candidate binary only (not differential), because `bd export` was removed from main (BUG-1). They "intentionally fail while known bugs are still open", so they are run with `-tags=regression,discovery` for bug discovery, not in CI gates (`discovery_test.go:1-9`). Helpers: `uniquePrefix(dir)` is `fmt.Sprintf("d%x", fnv64a(dir))` (`:25-29`), `newCandidateWorkspace` (`:32-47`), `parseJSON`, `parseIDs`, `containsID`, `diffIDSets` (`:50-107`). The chunk shows only the helpers and the start of `TestBug2_DepTreeShowsNoChildren` (GH#1954, root cause `buildDependencyTree()` never sets `TreeNode.ParentID`) (`:114-115`).

`DISCOVERY.md` (1753 lines) is an "exploratory log" of the SQLite-to-Dolt backend migration regression testing. Its Session Log records, for example, a first manual pass that "Found 14 bugs, confirmed 23 protocol invariants" with 34 tests in `discovery_test.go`, and a later snapshot-harness run with "95+ PASS, 15 FAIL (all known bugs), 10 SKIP" (`DISCOVERY.md:8-17`, table at `:10-27`). The Audit Summary table gives each `BUG-n` a verdict (WONTFIX, FIX PR, DOCS FIX, INVESTIGATE, DECISION PR, BUG, PROTOCOL) and status; the visible rows run BUG-1 to BUG-72 (`DISCOVERY.md:26-100`).

---

**Covers:** `test/conformance/{BUILD.bazel,profiles.go,e2e_test.go,roundtrip_test.go}`, `test/docsync/{BUILD.bazel,docsync_test.go,doltpin_test.go,init_safety_recovery_test.go}`, `test/testmainconvention/{BUILD.bazel,testmain_convention_test.go}`, `tests/integration/README.md`, `tests/oracle-a/{README.md,run-oracle-a.sh}`, `tests/oracle-a/harness/{.gitignore,Cargo.toml,PROVENANCE.md,src/lib.rs,src/scenarios.rs,src/differential.rs,src/bin/capture_golden.rs,src/bin/scoreboard.rs}`, `tests/regression/{BASELINE_VERSION,DISCOVERY.md,discovery_test.go,regression_test.go,scenarios_test.go}`.

**Truncated in the source chunk (not read past the cut):** `test/conformance/e2e_test.go` (cut after the `update-status-in-progress-started-at` scenario, 9,030 characters missing, so the `delete --force` scenario and the runner functions such as `buildBD`, `runBd` and the comparison loop are not visible); `test/docsync/docsync_test.go` (cut inside `TestMintRedirectsResolve`); `tests/oracle-a/harness/src/differential.rs` (cut inside the unit test); `tests/oracle-a/harness/src/scenarios.rs` (cut after the `labels` scenario, 20,435 characters missing); `tests/regression/DISCOVERY.md` (cut at the BUG-72 list item, 60,633 characters missing); `tests/regression/discovery_test.go` (99,494 characters missing); `tests/regression/regression_test.go` (cut inside `snapshot`, 15,580 characters missing, so `compareExports`, `diffNormalized` and `canonicalIDMap` are not shown); `tests/regression/scenarios_test.go` (cut after `TestUpdateFieldPreservation`, 84,579 characters missing).
