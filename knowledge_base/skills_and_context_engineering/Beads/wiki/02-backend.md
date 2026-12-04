> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Backend and .github CI

**In one sentence:** The `backend` package is the public, alias-only door through which out-of-tree Go modules implement a Beads storage backend and prove it against the `backend/conformance` suite, while `.github` holds the CI, release, triage and Bazel-farm automation that guards the repository.

Citations are line numbers in the chunk file `chunks/05-github-and-backend.md`.

## Key points

- `backend` adds no behavior: every name is a type alias or thin wrapper over `internal/storage`, `internal/storage/backends` or `internal/types`, so external and in-tree code see identical types (`backend.go:7311-7316`, chunk lines 7311-7316).
- An external backend registers by name with `backend.Register("mybackend", backend.Backend{Open: open, OpenReadOnly: openReadOnly})`; invalid or duplicate registrations panic and the name `"dolt"` is reserved (chunk 7326-7331, 7477-7483).
- The surface is marked EXPERIMENTAL: adding a required method to the engine interface breaks out-of-tree implementations, and users are told to pin an exact beads version and re-run conformance on each bump (chunk 7358-7365).
- Conformance has two halves. `RunAll` covers the portable raw surface (51 of core Storage's 98 methods plus 32 across five sub-interfaces, measured 2026-08-09); the seven version-control-style families are proved only by `RunUnsupportedContract` over an allowlist of typed `ErrUnsupported` (chunk 11712-11736, 11809-11818).
- A drift guard, `TestPublicSurfaceComplete`, requires every internal type reachable from the engine interface to have a public alias in `backend` (chunk 7560-7570).
- Sentinel errors are re-exported as the same values (e.g. `ErrAlreadyClaimed = storage.ErrAlreadyClaimed`) so `errors.Is` matches across the module boundary; a test checks the identity of `ErrCommitIndeterminate` (chunk 21817-21841, 21868-21877).
- `.github/CODEOWNERS` puts init-safety files and the schema-migration critical path under maintainer review, with `scripts/check-migration-hygiene.sh` enforcing mechanical invariants in CI (chunk 11-32; the migration check also runs in `main.yml`, chunk 4868-4884).
- Bazel CI is built around remote execution on an "rbe-west" farm. Fork PRs get no secrets, so they use a read-only cache or a short-lived certificate; the trusted-author path is gated by a numeric-id allowlist read only from the base branch (chunk 3457-3466, 689-736, 1005-1031).
- Releases run on `v*` tags and are gated by a version-consistency check before any publish job (chunk 6455-6458, 6481-6497).

---

## backend package (public surface for out-of-tree backends)

Files: `BUILD.bazel`, `backend.go`, `errors.go`, `types.go`, plus tests. The Bazel library lists exactly `backend.go`, `errors.go`, `types.go` and depends on `//internal/storage`, `//internal/storage/backends`, `//internal/types` (chunk 7254-7269).

### Engine interface and capability aliases

```go
type DoltStorage = storage.DoltStorage
```
(chunk 7383). The name is "historical": Dolt stores were the first implementations, but the contract is backend-agnostic (chunk 7375-7378). It decomposes into core `Storage` plus capability sub-interfaces (chunk 7388-7404):

| Alias | Alias | Alias |
|---|---|---|
| `Storage` | `IssueLifecycleStore` | `VersionControl` |
| `HistoryViewer` | `RemoteStore` | `SyncStore` |
| `FederationStore` | `BulkIssueStore` | `DependencyQueryStore` |
| `EventQueryStore` | `AnnotationStore` | `ConfigMetadataStore` |
| `CompactionStore` | `AdvancedQueryStore` | `FastStatisticsStore` |

Transactions: `Transaction` and `IssueLifecycleTransaction` (chunk 7409-7412). `VCStatus = storage.Status` is renamed because `Status` is the issue-status enum (chunk 7437-7440).

### Registry

```go
func Register(name string, backend Backend)
func Deregister(name string) bool
func Lookup(name string) (Backend, bool)
func Registered(name string) bool
func WorkspaceIsBeadsDir(name string) bool
func IsRemote(name string) bool
```
(chunk 7481-7512). `Deregister` exists only for isolated single-threaded contract tests (chunk 7485-7486). Registration is init-time wiring; `bd init` / `bd bootstrap` do not provision registered backends, which are opened by name via `metadata.json` (chunk 7354-7356).

### Open options and fail-closed errors

`Backend = backends.Backend`, `OpenOptions` carries `Credential`, `HTTPClient`, `UserAgent` (chunk 7444-7449). Setting one without an `OpenWith` yields:

| Error | Trigger (chunk) |
|---|---|
| `ErrCredentialWithoutOpenWith` | Credential set (7456-7458) |
| `ErrHTTPClientWithoutOpenWith` | HTTPClient set (7460-7463) |
| `ErrUserAgentWithoutOpenWith` | UserAgent set (7465-7468) |
| `ErrUnsupportedCredential` | `OpenWith` got a non-nil Credential of the wrong type (7470-7475) |

### Iterator helpers

`Iter[T]`, `SliceIter[T]`, `NewSliceIter`, `ForEach`, `Collect` wrap `storage` equivalents; `SliceIter` lets a backend satisfy `Iter*` methods before it streams natively (chunk 7514-7534).

### errors.go

`ErrUnsupported = storage.ErrUnsupported` (chunk 21815). Re-exported sentinels (chunk 21823-21841):

```go
ErrAlreadyClaimed, ErrAlreadyExists, ErrAssigneeMismatch, ErrCloseBlocked,
ErrCloseOpenChildren, ErrCommitIndeterminate, ErrNotClaimable, ErrNotFound,
ErrNotInitialized, ErrNotOwner, ErrPrefixMismatch, ErrStatusMismatch,
ErrValidation, ErrVersionMismatch, ErrFieldTooLong (= types.ErrFieldTooLong)
```

`ClaimedByFragment` and `NotClaimableStatusFragment` are the exact message fragments appended on claim conflicts; a backend producing conflicts must use the same format (chunk 21843-21851).

### types.go

Aliases of `internal/types` domain types and their constants (chunk 21894-22068):

| Group | Values |
|---|---|
| Status | Open, InProgress, Blocked, Deferred, Closed, Hooked, Pinned (21938-21946) |
| IssueType | Bug, Chore, Decision, Epic, Event, Feature, Gate, Message, Milestone, Molecule, Spike, Story, Task (21949-21963) |
| DependencyType | 19 `Dep*` values, e.g. `DepBlocks`, `DepParentChild`, `DepWaitsFor` (21966-21986) |
| SortPolicy | Hybrid, Priority, Oldest (22006-22010) |
| StorageClass | Versioned, Unversioned, Ephemeral (22022-22026) |
| PersistenceMode | Persistent, Ephemeral, NoHistory (22040-22044) |
| WorkType | Mutex, OpenCompetition (22054-22057) |

`MaxFieldLen` limits assignee, owner and label length (chunk 22059-22061); `AllStatuses`, `AllIssueTypes`, `AllDependencyTypes` list built-ins in canonical order (22064-22068).

### Tests in backend/

`completeness_test.go` walks the reflected type closure from `backend.DoltStorage`, the registry `Backend` struct and the conformance fixture, and compares against alias declarations parsed from the package source (chunk 7560-7577). `errors_test.go` asserts sentinel identity and `errors.Is` through wrapping (chunk 21868-21877).

## backend/conformance (test suite for external backends)

Suggested usage (chunk 11768-11773):

```go
func TestConformance(t *testing.T) {
    conformance.RunUnsupportedContract(t, &Store{}, unsupported)
    conformance.RunAll(t, func(t *testing.T) storage.DoltStorage {
        return newTestStore(t)
    })
}
```

- `Factory func(t *testing.T) storage.DoltStorage` must return a fresh, initialized store with required config such as `issue_prefix` already set, as `bd init` would leave it (chunk 11872-11878).
- `RunAll` runs named subtests grouped by Issue CRUD (`CreateAndGet`, `CreateDuplicate`, `GetNotFound`, ...) and Search and filter (`SearchNoFilter`, `SearchTextQuery`, ...) and more (chunk 11884-11905).
- `RunUnsupportedContract(t, store, unsupported map[string]string)` calls each allowlisted method by reflection with zero-value arguments and asserts `errors.As(err, &*storage.ErrUnsupported)` with `Op == name`; no live database is needed (chunk 11809-11868).
- Seven families are never called by either tier: VersionControl, HistoryViewer, RemoteStore, SyncStore, FederationStore, CompactionStore, FastStatisticsStore. A backend that stubs all seven passes `RunAll` (chunk 11729-11736).
- The role tier (`*_contract.go`) has one contract per issueops role, driven by per-fixture hooks. `QueryScalar` is required; `CountHistory`, `CountHistoryMatching`, `Exec` and seed hooks are optional and degrade loudly when nil (chunk 11749-11757).
- `role_coverage_gate_test.go` censuses every method of the issueops and memoryops interfaces and fails on any method no contract calls; waivers must name a reason and can only shrink (chunk 11759-11764).

Contract files present (chunk 7733-21801): audit_*, batch_apply/closer/creator, blocked_state, blocking_annotator, bootstrapper, claim, claimer, commenter, counter, cross_record_invariant, cycle_detector, deleter, dependency_editor, dualwrite_history, edge_reader, expected_revision, graph_counter, importer, issue_operations, journal, lifecycle_close_reopen/create/update, memories, metadata_cas, querier, reader, ready_claimer, ready_counter, relations, releaser, retention_epoch, stats_reporter, sweeper, transaction_parity, tree_walker, version_reconciler, workspaceconfig, plus helpers (`portable.go`, `search_paging.go`, `role_bundle*.go`, `history_matching.go`, `reclaim_scope.go`).

**Truncated in the chunk (bodies not shown, so not described):** most conformance files cut mid-file, e.g. `batch_apply_contract.go` (2271 lines, 96895 chars cut, chunk 9697), `reader_contract.go` (3397 lines, chunk 17150), `dependency_editor_contract.go` (chunk 13253), `issue_operations_contract.go` (chunk 14745), and the tail of `conformance.go` (chunk 11966). Only file heads are grounded.

## .github: ownership and templates

- `CODEOWNERS` assigns `cmd/bd/init*.go`, `init_safety*.go` and ADR 0002 to `@gastownhall/beads-maintainers`; reviewers must confirm new flags extend the `CheckRemoteSafety` guard matrix in `cmd/bd/init_safety_test.go` (chunk 9-22). It notes GitHub enforces CODEOWNERS only if branch protection requires Code Owner review (chunk 31-32).
- `PULL_REQUEST_TEMPLATE.md` has sections What, Why, Verification (chunk 45-53).
- `copilot-instructions.md` (139 lines) gives Copilot project overview, tech stack, `bd` commands and rules (chunk 737-880).
- `dependabot.yml` groups minor/patch Go bumps into one PR because each gomod bump rewrites `go.sum` and invalidates the nix `vendorHash` (chunk 880-900); `allowed-actions.json` sets `github_owned_allowed: true`, `verified_allowed: false` with a pattern list (chunk 689-700).

## .github: Bazel setup action and farm

| File | Role (chunk) |
|---|---|
| `actions/setup-bazel/write-bazelrc.sh` | Writes the CI bazelrc; remote execution only if `BAZEL_REMOTE_EXECUTOR`, `RBE_TLS_CERT`, `RBE_TLS_KEY` are all set; masks endpoint and PEM lines; `--noremote_upload_local_results` (434-481) |
| `actions/setup-bazel/fork-credential.sh` | `key` makes an EC P-256 PKCS#8 key and CSR; `cert` asks `rbe-fork-mint` for a short-lived certificate (338-361) |
| `actions/setup-bazel/cache-zstd-probe.sh` | Probes the anonymous cache's gRPC GetCapabilities for ZSTD; any failure leaves the flag off (214-234) |
| `bazel-farm-allowlist.txt` | Numeric GitHub user ids, read only from the base branch (711-730) |
| `scripts/bazel-farm-authorize.sh` | Allows only `pull_request_target` `opened`/`synchronize`, own-fork PRs, 40-hex head SHA, author and sender both on the allowlist (1005-1031) |
| `scripts/bazel-gate.sh` | Reads bazel.yml's rbe-mode outputs to list gate ids skipped by design per mode (1135-1150) |
| `workflows/bazel.yml` | Side-by-side `bazel test //... --config=ci` lane, called from pr.yml's `bazel` job (3605-3620) |
| `workflows/bazel-farm.yml` | Advisory remote-farm run for trusted fork PRs via `pull_request_target` (3457-3475) |
| `workflows/bazel-autofix.yml` | Pushes `make bazel-sync` fixes to same-repo PR branches, comments for forks (3292-3305) |

`bazel.yml` (1961 lines, 92865 chars cut), `pr.yml` (2583 lines), `main.yml` (1819 lines), `pr-risk.yml`, `ci-measurements.yml`, `migration-test.yml`, `release.yml` tail and several shard manifests (`embedded-cmd-test-shards.txt`, `embedded-storage-test-shards.txt`, `proxied-cmd-test-shards.txt`) are truncated in the chunk (chunk 3806, 6071, 5093, 5822, 4144, 5334, 6751, 2061, 2461, 2923).

## .github: CI gating scripts

- `ci-gate.sh` evaluates an aggregate gate from `needs.*.result`, using `CI_GATE_NAME`, `CI_GATE_REQUIRED`, `CI_GATE_SKIPPED_OK` (chunk 1478-1495).
- `ci-capability-selector.sh` outputs `embedded_cli`, `proxied_cli`, `embedded_storage`, `embedded_conformance`, `server_conformance`, `full`, `reason`; `push`, `merge_group` and unsupported events set everything true (chunk 1202-1260).
- `ci-embedded-tier.sh` decides `full_embedded` and `reason` for the embedded Dolt matrix (chunk 1370-1395).
- Shard scripts (`embedded-test-shard.sh`, `embedded-storage-test-shard.sh`, `proxied-test-shard.sh`, `server-storage-test-shard.sh <shard_number> <total_shards>`) run test slices; the server one discovers top-level `Test*` functions in `internal/storage/dolt/*_test.go` excluding `TestConformance` (chunk 3084-3095).
- `docs-render-check.sh` runs `mint broken-links` and reports only net-new breakage against the base tree (chunk 1539-1550).

## .github: workflows

| Workflow | Trigger (chunk) |
|---|---|
| `pr.yml`, `pr-risk.yml` | `pull_request` to main, `release/**`, `hotfix/**`, and `merge_group` (5591-5600, 5825-5835) |
| `main.yml` | push to `main`; jobs include Detect CI tier, migration hygiene, Build Artifacts (4837-4886) |
| `release.yml` | push of `v*` tags or manual dispatch; `permissions: contents: write, id-token: write, attestations: write`; no cache restored into release builds (6455-6515) |
| `nightly.yml` | cron `0 2 * * *` (5337-5345) |
| `conformance.yml`, `cross-version-smoke.yml`, `regression.yml` | PRs to main/release/hotfix; smoke also on tags (4251, 4364, 6268) |
| `proxied-local-smoke.yml` | `workflow_dispatch`, `merge_group`, push to main (6074-6095) |
| `close-stale-needs.yml` | cron `37 9 * * *` (4147-4153) |
| `update-flake-lock.yml` | weekly cron `0 0 * * 0` (7062-7068) |
| `triage-label.yml`, `remove-needs-triage.yml`, `request-needs-info.yml`, `remove-needs-info.yml` | issue / `pull_request_target` label events (6754-7020) |
| `deploy-pages-redirect.yml`, `docs-mintlify.yml`, `docs-autofix.yml`, `nix-build.yml`, `test-pypi.yml` (manual), `update-vendor-hash.yml` | docs, nix and packaging chores (4541-7133) |

Workflow-level env in `main.yml` and `release.yml`: `BD_DISABLE_METRICS: "1"`, `BD_DISABLE_EVENT_FLUSH: "1"` (chunk 4845-4847, 6472-6474). Actions are pinned by commit SHA (e.g. `actions/checkout@3d3c42e5...  # v6`, chunk 4857).

The release gate runs `./scripts/check-versions.sh --expect "${GITHUB_REF_NAME#v}"` and guards on `github.repository == 'gastownhall/beads'` (chunk 6481-6497).

**Covers:** `.github/` (CODEOWNERS, PR template, actions/setup-bazel, scripts, workflows, dependabot, allowlists, pages-redirect, copilot instructions) and `backend/` (`backend.go`, `errors.go`, `types.go`, `BUILD.bazel`, `completeness_test.go`, `errors_test.go`, `conformance/*`), all from `chunks/05-github-and-backend.md`.
