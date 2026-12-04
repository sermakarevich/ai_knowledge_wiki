> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# issueops and journalops

**In one sentence:** `issueops` declares the public, role-per-capability interfaces and request/result values for guarded, atomic issue mutations and reads, and `journalops` declares the read-only role for the durable, seq-ordered mutation journal that external consumers replay.

## Key points

- Every `issueops` capability is its own role interface with its own accessor, and the rule is stated in the code: "a new capability gets a new role interface and its own accessor, so never append a method here" (`issueops/claimer.go:42-46`, `issueops/readyclaimer.go:63-65`). Roles seen in the chunk include `BatchCloser`, `BatchCreator`, `BlockingAnnotator`, `Bootstrapper`, `Claimer`, `Commenter`, `CycleDetector`, `DependencyEditor`, `EdgeReader`, `Importer`, `InitVerifier`, `MetadataCAS`, `Querier`, `ReadyClaimer`, `ReadyCounter`, `Relations`, `StatsReporter`, `VersionReconciler`, `WorkspaceConfig` (interface lines listed below).
- Updates distinguish "omitted" from "set to zero" with a generic `Field[T]{Set bool; Value T}`, and patch types apply edits in a fixed order: labels as Replace, Add, Remove; metadata as Merge, Set, Unset, with Replace exclusive of the other three (`issueops/issueops.go:54-57`, `:79-82`, `:92-96`).
- A claim is one atomic compare-and-set that sets Assignee to Actor and Status to `StatusInProgress`. A re-claim by the same actor is an idempotent success with `Changed` false, and a foreign holder or ineligible status is refused with `ErrAlreadyClaimed` or `ErrNotClaimable` (`issueops/claimer.go:42-66`, `issueops/errors.go:14-20`).
- `ReadyClaimer.ClaimNext` selects, compare-and-sets and hydrates inside one transaction. An empty ready front returns a nil `Claimed` rather than an error, and a durable win grants exactly one lease while an ephemeral win has none (`issueops/readyclaimer.go:33-47`, `:63-97`).
- Batches are all-or-nothing and ordered. `ApplyItem` is a tagged union of four verbs (`create`, `update`, `close`, `dep_add`), and a `Ref` names an issue by `Key` or `ID` (exactly one). Keys reach backward only, except `CreateItem.MetadataRefs` (`issueops/batchapplier.go:26-52`, `:56`, `:102`, `:230`).
- Failure vocabulary is typed and wraps sentinels so `errors.Is` still matches. `ClaimConflictError` and `BlockedError` carry the observed state, and `ErrNotFound`, `ErrValidation` and `ErrNotInitialized` are aliases of `beadserrors` values (`issueops/errors.go:30-46`, `:116-125`, `:174-181`).
- `journalops` has one role with one method, `Journal.ReadEventsJournalPage(ctx, since, limit)`. `since` is exclusive, rows are seq-ascending, and the page carries the journal's `Head` read in the same transaction after the rows (`journalops/journal.go:78`, `:82-96`, `:120`).
- A checkpoint below the retained window is a typed `*TruncatedError{Since, Floor, Head}` with wire code `"events_journal_truncated"`, never an empty result. The caller decides between resuming at `Floor-1` and a rebuild (`journalops/errors.go:13`, `:34-59`).
- `journalops` imports only `context` and `fmt`, is reached by type assertion rather than an accessor, and has no prune or activation switch, because those are operator surface (`journalops/doc.go:38-59`, `journalops/journal.go:1-3`).

---

## issueops: stability and shared types (`issueops/issueops.go`)

The package is marked experimental: "not yet covered by the project's compatibility promise and may change in a minor release. Pin an exact beads version." (`issueops/issueops.go:3-6`). It re-exports `types` values as aliases (`Issue`, `Status`, `IssueType`, `PersistenceMode`, `issueops/issueops.go:17-28`) and constants for the seven statuses (`StatusOpen`, `StatusInProgress`, `StatusBlocked`, `StatusDeferred`, `StatusClosed`, `StatusPinned`, `StatusHooked`, `:30-38`), three persistence modes and two waits-for gates (`:40-51`).

```go
// Field distinguishes an omitted value from an explicitly supplied zero value.
type Field[T any] struct {
	// Set reports whether Value was supplied.
	Set bool
	// Value is the supplied value, including a zero or nil value.
	Value T
}
```
(`issueops/issueops.go:54-60`)

| Patch type | Members | Ordering rule | Cite |
|---|---|---|---|
| `LabelPatch` | `Add []string`, `Remove []string`, `Replace Field[[]string]` | Replace, then Add, then Remove; removal wins; an empty-string entry is dropped, not refused | `issueops/issueops.go:79-86` |
| `MetadataPatch` | `Replace`, `Merge` (`Field[json.RawMessage]`), `Set map[string]json.RawMessage`, `Unset []string` | `Replace` excludes the rest; otherwise Merge, then Set in key order, then Unset; clearing stores the empty JSON document, never SQL NULL | `issueops/issueops.go:92-115` |
| `IssuePatch` | `Title`, `Description`, `Design`, `AcceptanceCriteria`, `Notes`, `AppendNotes`, `SpecID`, `AwaitID`, `Status`, `Priority`, `IssueType`, `Assignee`, `Owner`, `ClosedBySession`, `EstimatedMinutes`, `ExternalRef`, `DueAt`, `DeferUntil`, `Persistence`, `ParentID`, `Labels`, `Metadata` | `Notes` and `AppendNotes` are mutually exclusive; a `Status` crossing into the done category answers to close policy unless `ForceClosePolicy` | `issueops/issueops.go:118-161` |

`CreateRequest` (`issueops/issueops.go:188-227`) carries `Actor`, `Issue`, `ParentID`, `InheritLabelsFromParent`, `Dependencies []CreateDependency`, `WaitsFor *WaitsFor`, `ForceIDPrefix` and `IDPrefix`. `IDPrefix` overrides the substrate's prefix because config.yaml `issue-prefix` wins over the database (GH#4957) and no implementation can see config.yaml (`:216-227`). `CreateDependency` has `TargetID`, `Type`, `Reverse`, `Metadata`, `ThreadID` (`:164-173`). `WaitsFor` has `SpawnerID` and `Gate` (empty defaults to `WaitsForAllChildren`, `:175-186`).

`UpdateRequest` (`issueops/issueops.go:230-`) holds `Actor, IssueID`, `Patch IssuePatch`, `Claim bool`, `ForceAssigneeTransfer bool` and `ForceNotesOverwrite bool`. Its doc comment says the three force switches are independent, and that a command adapter with a single `--force` flag maps it to both `ForceClosePolicy` and the assignee field (`:230-263`).

## issueops: claim roles

```go
type Claimer interface {
	Claim(context.Context, ClaimRequest) (ClaimResult, error)
}
```
(`issueops/claimer.go:42`, `:66`)

- `ClaimRequest{Actor, IssueID}`; `ClaimResult{Issue *Issue, Changed bool}` (`issueops/claimer.go:6-35`). The snapshot is the bare issue row without labels, dependencies or comments, to match the published v0 claim response and `bd update --claim --json` (`:14-24`).
- Eligibility: built-in `StatusOpen` or a configured active status, and unassigned, assigned to Actor, or assigned to a configured claim pool (`:43-47`). A wisp id is `ErrNotFound` (`:64-65`).
- Implementations own transaction retry: a claim that loses a commit-time merge is retried (`:58-62`).

`ReadyClaimer` is the `bd ready --claim` operation (`issueops/readyclaimer.go:63-97`):

```go
ClaimNext(ctx context.Context, req ClaimNextRequest) (ClaimNextResult, error)
```

| Field | Rule | Cite |
|---|---|---|
| `ClaimNextRequest.Actor` | must not be empty | `issueops/readyclaimer.go:6-9` |
| `ClaimNextRequest.Filter` | a `ReadyRequest`, the same type `Reader.Ready` uses; `Limit`, `Offset` and `Brief` must be unset (`ErrValidation`) | `issueops/readyclaimer.go:9-30` |
| `ClaimNextResult.Claimed` | `*IssueWithCounts`, hydrated in the committing transaction; nil when nothing was eligible | `issueops/readyclaimer.go:33-45` |

At most one durable history entry is recorded, and an ephemeral win records none and carries no lease, so a caller handing ephemeral work to unsupervised agents owns the recovery (`issueops/readyclaimer.go:78-96`).

## issueops: batch applier (`issueops/batchapplier.go`)

```go
const (
	ItemCreate ItemKind = "create"
	ItemUpdate ItemKind = "update"
	ItemClose ItemKind = "close"
	ItemDepAdd ItemKind = "dep_add"
)
```
(`issueops/batchapplier.go:43-52`; `ItemKind` is a closed set, `:36-38`)

| Type | Notable members | Rules | Cite |
|---|---|---|---|
| `Ref` | `Key`, `ID` | exactly one set; both or neither is `ErrValidation`; a key declared later is `*RefError` with `DeclaredLater` true | `batchapplier.go:8-32` |
| `CreateItem` | `Key`, `Issue *Issue`, `MetadataRefs map[string]Ref` | explicit ID is create-only; `MetadataRefs` is a typed map, not templating, and is a second write that records an update event | `batchapplier.go:54-103` |
| `UpdateItem` | `Target`, `Patch`, `ExpectedVersion *int64`, `ExpectedStatus *Status`, `ExpectedAssignee *string`, `ForceClosePolicy`, `ForceAssigneeTransfer`, `ForceNotesOverwrite` | guards evaluate as-modified; a miss refuses the whole request; `ExpectedVersion` on an already-touched row is `ErrValidation` | `batchapplier.go:106-159` |
| `CloseItem` | `Target`, `Reason`, `Session`, `Force`, `ExpectedVersion` | close policy evaluates at this item; no `ExpectedStatus`, because close is idempotent | `batchapplier.go:162-187` |
| `DepAddItem` | `Source`, `Target`, `Type DependencyType`, `Metadata string` | both ends resolve backward; self-edge is `ErrSelfDependency`; blank waits-for metadata is written as `{"gate":"all-children"}` | `batchapplier.go:190-222` |
| `ApplyItem` | `Kind` plus exactly one payload | a tagged union because order matters and the wire must publish it | `batchapplier.go:224-238` |

Other roles in this area: `BatchCloser.CloseBatch(ctx, CloseBatchRequest) (CloseBatchResult, error)` (`issueops/batchcloser.go:147-152`) and `BatchCreator.CreateBatch(ctx, CreateBatchRequest) (CreateBatchResult, error)` (`issueops/batchcreator.go:150-168`).

## issueops: errors (`issueops/errors.go`)

| Error | Meaning | Cite |
|---|---|---|
| `ErrAlreadyClaimed` | claim on an issue held by another user | `errors.go:14` |
| `ErrNotClaimable` | claim on an issue in a non-claimable state | `errors.go:19` |
| `ClaimConflictError{IssueID, Assignee, Status, Err}` | the state seen by the losing transaction; `Unwrap` returns `Err`, so the sentinel still matches | `errors.go:30-46` |
| `ErrAssigneeMismatch` | `ExpectedAssignee` did not match | `errors.go:64` |
| `ErrNotesOverwrite` | `Patch.Notes` would replace non-empty notes with different non-empty content; bypass with `ForceNotesOverwrite` (`bd update --force`) or use `--append-notes` | `errors.go:75` |
| `ErrNotOwner` | releasing a claim held by a different actor; needs `ReleaseRequest.Force` or `ExpectedAssignee` | `errors.go:106` |
| `ErrPrefixMismatch` | id does not match the configured prefix | `errors.go:127` |
| `ErrCloseBlocked` | closing a still-blocked issue; bypass with `CloseIssueOptions.Force` | `errors.go:132` |
| `ErrNotFound`, `ErrValidation`, `ErrNotInitialized` | aliases of `beadserrors` values | `errors.go:116-125` |
| `ErrUnsupported` | alias of `beadserrors.ErrUnsupported` | `errors.go:57` |

```go
func NotesReplacement(existing, proposed string) bool {
	return existing != "" && proposed != "" && proposed != existing
}
```
(`issueops/errors.go:88-90`). An explicit clear is not a replacement; the CLI guards an accidental empty `--notes ""` separately and offers `bd update --clear-notes` (GH#6021) (`:77-87`).

`Blocker{ID, Type}` names a live blocker. `External()` is true for ids with the `external:` prefix, `String()` writes the bare id for `blocks` edges and `id (type)` otherwise, and `ParseBlocker` is its inverse and tests `external:` first (`issueops/errors.go:134-182`). `BlockedError` wraps its refusal like `ClaimConflictError` (`:184-195`).

## issueops: role interfaces by file

The chunk shows these interface declarations. Their bodies were not read for this page beyond the signatures.

| File | Interface | Method signature (line) |
|---|---|---|
| `blockingannotator.go` | `BlockingAnnotator` (`:146`) | `AnnotateBlocking(ctx, BlockingRequest) (BlockingResult, error)` (`:159`) |
| `bootstrapper.go` | `Bootstrapper` (`:90`) | `Bootstrap(ctx, BootstrapRequest) (BootstrapResult, error)` (`:140`) |
| `commenter.go` | `Commenter` (`:67`) | `AddComment(ctx, AddCommentRequest) (AddCommentResult, error)` (`:83`) |
| `cycledetector.go` | `CycleDetector` (`:183`) | `DetectCycles(ctx, DetectCyclesRequest) (CycleReport, error)` (`:196`) |
| `dependencyeditor.go` | `DependencyEditor` (`:147`) | `AddDependencies` (`:186`), `RemoveDependency` (`:189`) |
| `edgereader.go` | `EdgeReader` (`:179`) | `ReadEdges(ctx, EdgeReadRequest) (EdgeReadResult, error)` (`:192`) |
| `importer.go` | `Importer` (`:80`) | `ImportBatch(ctx, ImportBatchRequest) (ImportBatchResult, error)` (`:81`) |
| `initverifier.go` | `InitVerifier` (`:69`) | `VerifyIdentity(ctx, VerifyIdentityRequest) (VerifyIdentityResult, error)` (`:74`) |
| `metadatacas.go` | `MetadataCAS` (`:148`) | not read |
| `querier.go` | `Querier` (`:123`) | `Query(ctx, QueryRequest) (IssuePage, error)` (`:158`) |
| `readycounter.go` | `ReadyCounter` (`:57`) | `CountReady(ctx, ReadyRequest) (ReadyCountResult, error)` (`:94`) |
| `relations.go` | `Relations` (`:88`) | `Related(ctx, RelatedRequest) ([]*RelatedIssue, error)` (`:98`) |
| `statsreporter.go` | `StatsReporter` (`:145`) | `Stats(ctx, StatsRequest) (StatsResult, error)` (`:171`) |
| `versionreconciler.go` | `VersionReconciler` (`:153`) | `RecordedVersion` (`:157`), `ReconcileVersion` (`:183`) |
| `workspaceconfig.go` | `WorkspaceConfig` (`:191`) | `GetSetting` (`:209`), `ListSettings` (`:224`) |

Files in the chunk whose roles or helpers were not read for this page: `blockedstate.go`, `counter.go`, `deleter.go`, `graphcounter.go`, `reader.go`, `reader_ready_scope.go`, `releaser.go`, `sweeper.go`, `treewalker.go`, and the two external tests (`claimer_external_test.go`, `issueops_external_test.go`). The package's Bazel target lists 31 sources and two external test files, and depends only on `//beadserrors` and `//internal/types` (`issueops/BUILD.bazel:3-43`).

## journalops: package doc (`journalops/doc.go`)

- It describes the "DURABLE MUTATION JOURNAL", the seq-ordered record that `bd events tail`, `bd events export` and `GET /v0/beads/events` read (`doc.go:1-4`).
- It is a sibling of `issueops` and `memoryops`, because a journal record is engine state: rows in the clone-local, dolt_ignored `bd_events_journal` table, written in the same transaction as the mutation (migration 0064) (`doc.go:6-14`).
- It is a replay feed. A checkpoint below the retained window is an error, because "nothing new" and "your prefix was deleted" would otherwise be the same empty result, and both outcomes are silent data loss (`doc.go:16-24`).
- `Row.Op` vocabulary is deliberately not declared here. The engine journals seven ops and the public event vocabulary is six; the comment write is journaled but mints no wire event. The reconciliation lives in `internal/storage/issueops` (`WireEventOps`, `EngineOnlyEventOps`, `IsWireEventOp`) (`doc.go:26-36`).
- There is no prune and no activation switch on this role. They belong to `storage.EventsJournalAccessor` and `storage.EventsJournalConfigurer`, so a publish-only surface such as `bd serve` cannot delete (`doc.go:38-47`).
- There is no accessor. The role is reached by type assertion, like `issueops.Importer`, and the conformance census finds it by parsing source (`backend/conformance/role_coverage_scan_test.go`) (`doc.go:49-57`).
- It imports `context` and `fmt` only, and any future validation refusal would alias `beadserrors.ErrValidation` (`doc.go:59-66`).
- Stability: "EXPERIMENTAL ... A consumer replaying the feed should pin an exact beads version." (`doc.go:68-72`)

## journalops: types and the one method

```go
type Row struct {
	Seq         int64
	TS          string
	Op          string
	IssueID     string
	Actor       string
	IssueJSON   string
	DepJSON     string
	CommentJSON string
}

type Page struct {
	Rows []Row
	Head int64
}

type Journal interface {
	ReadEventsJournalPage(ctx context.Context, since int64, limit int) (Page, error)
}
```
(`journalops/journal.go:23-31`, `:49-52`, `:78`, `:120`)

| Rule | Detail | Cite |
|---|---|---|
| `TS` is not monotone in seq | it is client-stamped, so sort by `Seq` | `journal.go:12-16` |
| Empty JSON fields | `IssueJSON` empty on delete, `DepJSON` empty for non-dependency ops, `CommentJSON` empty for non-comment ops | `journal.go:7-9` |
| `Actor` | the identity that requested a delete, including the `dep_remove` rows a cascade produces; empty only when no actor exists | `journal.go:18-22` |
| `since` | exclusive; `0` means from the beginning because seq starts at 1 | `journal.go:82-86` |
| Ordering | seq-ascending and gapless within one answer; seq is drawn from a counter inside the mutation's transaction, so order is commit order | `journal.go:88-92` |
| `limit` | caps rows, not `Head`; `0` means uncapped; the HTTP handler may impose its own cap | `journal.go:94-100` |
| `Head` | read after the rows, in the same transaction; never decreases, even under prune | `journal.go:102-107` |
| Caught up | `since` at or above head returns no rows, the head and a nil error, including on a fully pruned journal | `journal.go:109-113` |
| Truncated | `since` below the retained window returns an error matching `errors.As` against `*TruncatedError` | `journal.go:115-119` |
| Entitlement | the read/write test says yes, so `bd serve` (which "never retains") is handed no delete | `journal.go:66-71` |

## journalops: truncation error (`journalops/errors.go`)

```go
const TruncatedCode = "events_journal_truncated"

type TruncatedError struct {
	Since int64
	Floor int64
	Head  int64
}

func (e *TruncatedError) Error() string {
	return fmt.Sprintf(
		"events journal truncated: checkpoint %d is below the retained window [%d..%d]; records %d..%d were pruned",
		e.Since, e.Floor, e.Head, e.Since+1, e.Floor-1)
}
```
(`journalops/errors.go:13`, `:34-59`)

- `TruncatedCode` is the wire spelling carried by the HTTP problem document, so a JSON client dispatches on the string exactly as an in-process caller dispatches on `errors.As` (`errors.go:5-13`).
- `Floor` is the lowest retained seq, or `Head+1` when no rows are held. `Floor > Head` means fully pruned and caught up to `Head` (`errors.go:24-29`).
- `Since` is the caller's own checkpoint, except when the retained window has an interior hole. Then it is the last seq servable contiguously, and the next intact island starts at `Floor`. Both shapes in one batch report the prefix first (`errors.go:35-48`).
- It is returned as a pointer, and callers read the fields rather than the string (`errors.go:31-33`).

**Covers:** `issueops/BUILD.bazel`, `issueops/batchapplier.go` (cut off after about line 238 of 569, so remaining `ApplyItem` members, `BatchApplier` and its result types are not seen), `issueops/claimer.go`, `issueops/errors.go` (read to line 200 of 418), `issueops/issueops.go` (cut off in the chunk after about line 264 of 502, so the rest of `UpdateRequest` and the later request types are not seen), `issueops/readyclaimer.go`, interface declarations in the other `issueops` files as listed above, `journalops/BUILD.bazel`, `journalops/doc.go`, `journalops/errors.go`, `journalops/journal.go`. The chunk marks truncation in `batchapplier.go`, `counter.go`, `deleter.go`, `errors.go`, `graphcounter.go`, `issueops.go`, `issueops_external_test.go`, `metadatacas.go`, `reader.go`, `releaser.go`, `statsreporter.go` and `sweeper.go`.
