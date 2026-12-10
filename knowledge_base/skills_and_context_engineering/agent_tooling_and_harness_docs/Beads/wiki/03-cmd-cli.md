> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# beadserrors and cmd (the `bd` CLI)

**In one sentence:** `beadserrors` is a stdlib-only package holding the error vocabulary every storage "role" shares, and `cmd/bd` is the cobra-based `bd` command-line program (about 1,371 source files) that turns user commands into store operations and renders failures as text or JSON with stable exit codes.

## Key points
- `beadserrors` exists so leaves like `memoryops` do not import `issueops` just to classify a validation error; it holds only domain-neutral errors (invalid request, not found, not initialized, unsupported) (beadserrors/errors.go:1-20).
- Leaves re-export these values as Go aliases, so `issueops.ErrValidation`, `storage.ErrValidation`, `backend.ErrValidation` and `memoryops.ErrValidation` are "four doorplates on the one value" and a single `errors.Is` arm matches all of them (beadserrors/errors.go:22-29).
- The package must import only the stdlib, and is marked EXPERIMENTAL, outside the compatibility promise (beadserrors/errors.go:31-39).
- `ErrUnsupported` is a type, not a sentinel, carrying `Op` and `Backend`; a backend must return it rather than quietly doing something narrower (the `Reader` `Offset` bug rendered LIMIT without OFFSET) (beadserrors/errors.go:52-74).
- In `cmd/bd`, every failure helper returns `*exitError{Code}`; `isReportedExit` lets callers avoid printing a second error line after the message or JSON envelope was already written (cmd/bd/errors.go:17-40).
- JSON errors are built by `buildJSONError`, wrapped in `{schema_version, data}` when the envelope is enabled, otherwise flat with `schema_version` added; capability refusals use the frozen `{code, error, mutates}` contract plus optional `reason` (cmd/bd/errors.go:71-103).
- `CheckReadonly` is the chokepoint for every write command: it refuses in read-only mode (exit 1) and when a migration freeze marker is active (exit `ExitMigrationFrozen` = 14), and fails closed if the marker cannot be read (cmd/bd/errors.go:187-220, 273-290).
- The root command in `main.go` classifies commands: `readOnlyCommands` open the store read-only, `skipStoreAnnotation` (`bd:skip_store`) opts a command tree out of store init, and `bd serve` skips post-command maintenance (cmd/bd/main.go:155-249).

---

## beadserrors package

Files: `beadserrors/BUILD.bazel` (22 lines: a `go_library` named `beadserrors`, `srcs = ["errors.go"]`, importpath `github.com/steveyegge/beads/beadserrors`, plus a managed `go_srcs` filegroup) and `beadserrors/errors.go` (74 lines).

Scope rule (beadserrors/errors.go:9-16): shared vocabulary is "a request was invalid, a thing was not there, the substrate was not ready, this backend does not implement the capability". Refusals that name a domain concept (an issue cannot be claimed, a close is blocked, a dependency would cycle) stay in their leaf.

```go
import (
	"errors"
	"fmt"
)

// ErrValidation classifies deterministic request-validation failures.
var ErrValidation = errors.New("validation failed")

// ErrNotFound is returned when a requested entity does not exist in the database.
var ErrNotFound = errors.New("not found")

// ErrNotInitialized is returned when the database has not been initialized
// (e.g., issue_prefix config is missing).
var ErrNotInitialized = errors.New("database not initialized")
```
(beadserrors/errors.go:40-51)

| Name | Kind | Meaning | Line |
|---|---|---|---|
| `ErrValidation` | sentinel | deterministic request-validation failure, message `validation failed` | beadserrors/errors.go:44 |
| `ErrNotFound` | sentinel | entity does not exist, message `not found` | beadserrors/errors.go:47 |
| `ErrNotInitialized` | sentinel | database not initialized, message `database not initialized` | beadserrors/errors.go:51 |
| `ErrUnsupported` | struct type | operation or field this backend will not serve | beadserrors/errors.go:67-70 |

```go
type ErrUnsupported struct {
	Op      string // method name, e.g. "AddLabel" or "Transaction.CreateIssues"
	Backend string // e.g. "dolt-server"
}

func (e *ErrUnsupported) Error() string {
	return fmt.Sprintf("operation %q not supported by the %s backend", e.Op, e.Backend)
}
```
(beadserrors/errors.go:67-74)

It lives here so a caller holding only a role interface can use `errors.As` without importing `internal/storage` or `issueops` (beadserrors/errors.go:62-65).

## cmd/bd: error rendering (`errors.go`, `main_errors.go`)

Exit-code plumbing (cmd/bd/errors.go:17-40):

```go
type exitError struct {
	Code int
}

func exitCodeFromError(err error) (int, bool) {
	var ee *exitError
	if errors.As(err, &ee) {
		return ee.Code, true
	}
	return 0, false
}
```

| Helper | Behavior | Line |
|---|---|---|
| `HandleError(format, args...)` | prints `Error: ...` to stderr, returns exit code 1 | cmd/bd/errors.go:146-149 |
| `HandleErrorRespectJSON` | in `jsonOutput` mode writes a JSON error to stdout, else `HandleError` | cmd/bd/errors.go:151-157 |
| `HandleErrorWithHint(message, hint)` | JSON to stderr, or `Error:` plus `Hint:` lines on stderr | cmd/bd/errors.go:159-167 |
| `HandleErrorWithHintRespectJSON` | same, but JSON goes to stdout | cmd/bd/errors.go:169-177 |
| `SilentExit()` | returns exit code 1 without printing | cmd/bd/errors.go:179-181 |
| `WarnError` | prints `Warning: ...` to stderr | cmd/bd/errors.go:183-185 |
| `HandleProxyCapabilityError(err)` | nil passes through; non-capability errors go to `HandleErrorRespectJSON`; capability errors print JSON or `Error: <Message>` and exit with `ExitCode` (default 1) | cmd/bd/errors.go:112-132 |

JSON shape (cmd/bd/errors.go:71-86): `{"error": message}` plus `"hint"` only when non-empty; with `jsonEnvelopeEnabled()` it is `{"schema_version": JSONSchemaVersion, "data": inner}`, otherwise `schema_version` is added to the inner map.

Workspace hints (cmd/bd/errors.go:42-69): `diagHint()` and `whereDiagHint()` call `workspaceDiagHint(includeWhere)`, which suggests `bd where`, `bd doctor` (only when `usesSQLServer()`) and `bd init`.

Read-only and freeze gate (cmd/bd/errors.go:187-220):

```go
const ExitMigrationFrozen = 14

func CheckReadonly(operation string) {
	if readonlyMode {
		fmt.Fprintf(os.Stderr, "Error: operation '%s' is not allowed in read-only mode\n", operation)
		metrics.CloseAndFlush()
		os.Exit(1)
	}
	if err := migrationFreezeError(operation); err != nil {
		metrics.CloseAndFlush()
		os.Exit(ExitMigrationFrozen)
	}
}
```

Freeze details, from the source comments: `freezeSearchRoots` keys the lookup on `BEADS_DIR` (or `beads.FindBeadsDir()`), not the caller's cwd (cmd/bd/errors.go:222-243). `migrationFreezeError` has three callers: `CheckReadonly`, the root `PersistentPreRunE` in main.go, and `import.go` directly (cmd/bd/errors.go:245-266). `migrationFreezeRefusal` fails closed when the marker cannot be read and sanitizes operator and reason text with `ui.SanitizeForTerminal` (cmd/bd/errors.go:273-316). The chunk truncated the tail of `errors.go` after the "To resume writes, remove that file or unset" message (3,325 more characters cut), so the rest of that function is not described.

`main_errors.go` (83 lines):
- `isFreshCloneError` matches an error string containing both `post-migration validation failed` and `required config key missing: issue_prefix` (cmd/bd/main_errors.go:14-21).
- `handleFreshCloneError` prints "Error: Database not initialized" and points to `bd doctor`, `bd bootstrap`, and `bd init --prefix <your-prefix>` (cmd/bd/main_errors.go:27-38).
- `isWispOperation` is true for `mol wisp ...` subcommands, `mol burn`, `mol squash`, or any non-flag arg containing `-wisp-` or starting with `wisp-`, `-eph-`, `eph-` (cmd/bd/main_errors.go:48-82).

`errors_test.go` (56 lines) checks the JSON error shape: `schema_version` and `error` present, `hint` absent when empty (cmd/bd/errors_test.go:6-56).

## cmd/bd: root command and mode flags (`main.go`)

`main.go` is 2,918 lines; the chunk keeps only the first part (about 114,105 characters cut after `resolveDoltServerConnection`), so command wiring after that is not covered here.

Global state declared at the top (cmd/bd/main.go:51-148) includes `changeDir`, `dbPath`, `databaseFlag`, `actor`, `store storage.DoltStorage`, `uowProvider`, `jsonOutput`, `rootCtx`/`rootCancel`, `hookRunner`, and mode flags:

| Variable | Meaning | Line |
|---|---|---|
| `readonlyMode` | block write operations (worker sandboxes) | cmd/bd/main.go:91 |
| `storeIsReadOnly` | store was opened read-only | cmd/bd/main.go:92 |
| `ignoreSchemaSkew` | proceed despite forward schema drift | cmd/bd/main.go:93 |
| `lockTimeout` | Dolt open timeout, fixed `30 * time.Second` | cmd/bd/main.go:94 |
| `doltAutoCommit` | auto-commit policy, `off` or `on` | cmd/bd/main.go:102 |
| `commandDidWrite` | `atomic.Bool`, a write that should trigger auto-flush | cmd/bd/main.go:108 |
| `commandFreeze` | `migration.Result` resolved once in `PersistentPreRunE` | cmd/bd/main.go:143 |

Command classification:

```go
const skipStoreAnnotation = "bd:skip_store"
```
(cmd/bd/main.go:155) `commandOptsOutOfStore` walks the whole ancestor chain (cmd/bd/main.go:163-170).

`readOnlyCommands` (cmd/bd/main.go:174-191) lists: `list`, `ready`, `show`, `stats`, `blocked`, `count`, `search`, `query`, `graph`, `duplicates`, `comments`, `current`, `ping`, `backup`, `export`, `tail`. `isPreviewCommand` treats `--dry-run` or `--inspect` as preview (cmd/bd/main.go:200-214).

```go
type rootStorePolicy struct {
	readOnly         bool
	disableAutoStart bool
	runMaintenance   bool
}
```
`effectiveRootStorePolicy(cmdName, strictReadonly)` sets `readOnly = strictReadonly || isReadOnlyCommand(cmdName)`, `disableAutoStart = strictReadonly`, `runMaintenance = !strictReadonly` (cmd/bd/main.go:216-231). `runsPostCommandMaintenance` returns false for `serveCmdName`, so a long-running server does not push or export on shutdown (cmd/bd/main.go:233-251).

`resolveDoltServerConnection(ctx, beadsDir, fileCfg, doltCfg)` fills host, port, socket, user, password and TLS once, shared by the CLI store open and the `bd serve` provider; a configured gateway credential command fails closed (cmd/bd/main.go:253-289).

## cmd/bd: shared flags (`flags.go`)

`registerCommonIssueFlags(cmd)` registers flags common to `create` and `update` (cmd/bd/flags.go:13-37):

| Flag | Short | Notes |
|---|---|---|
| `--assignee` | `-a` | |
| `--description` | `-d` | Issue description |
| `--body` | | hidden alias for `--description` |
| `--message` | `-m` | hidden alias for `--description` |
| `--body-file` | | read from file, `-` for stdin |
| `--description-file` | | hidden alias for `--body-file` |
| `--stdin` | | mutually exclusive with `body-file`, `description-file`, `description`, `body`, `message` |
| `--design`, `--design-file` | | mutually exclusive |
| `--acceptance` | | |
| `--notes` | | |
| `--append-notes` | | "Append to existing notes (with newline separator)" |
| `--external-ref` | | e.g. `gh-9`, `jira-ABC`, Linear URL |

`getDescriptionFlag(cmd)` returns `(string, bool, error)` and checks `--stdin`, then `--body-file`/`--description-file`, then `--description`/`--body`/`--message`; `-` reads stdin, and conflicting values are errors (cmd/bd/flags.go:46-122). The chunk shows `flags.go` through line 130 only in part; the rest of its 339 lines was not reviewed.

## cmd/bd: example command, `ready`

`ready.go` (808 lines) defines `readyCmd` with `Use: "ready"`, `SilenceUsage: true`, `SilenceErrors: true` (cmd/bd/ready.go:20-41). Its `RunE` dispatches in order (cmd/bd/ready.go:42-120):
1. records a `metrics.NewCommandEvent("ready")`;
2. `briefModeConflictFromFlags` before any mode dispatch;
3. under `usesProxiedServer()`, `rejectReadyMaxRowsUnderProxiedServer` then `runReadyProxiedServer`;
4. `--offset > 0` is only supported under `--proxied-server`;
5. `--gated` (cannot combine with `--claim`) goes to `runMolReadyGatedCore`;
6. `--mol` goes to `runMoleculeReady`; `--explain` goes to `runReadyExplain`;
7. otherwise `gatherReadyInput(cmd, resolveMaxRows)`.
The chunk truncates the rest of `ready.go` after that call.

## cmd/bd: agent guide (`AGENTS.md`)

`cmd/bd/AGENTS.md` (59 lines) tells agents to run `bd prime`, and lists the quick reference (cmd/bd/AGENTS.md:5-17):

```bash
bd ready              # Find available work (open, no blockers)
bd blocked            # Show blocked issues and what blocks them
bd list               # List all issues (with blocker annotations)
bd show <id>          # View issue details
bd update <id> --claim  # Claim work (atomic compare-and-swap)
bd close <id>         # Complete work
bd dolt push          # Push to Dolt remote
```

It warns not to use `bd edit` (opens `$EDITOR`) and to use `bd update` with `--description`, `--title`, `--design`, `--append-notes`, `--acceptance` (cmd/bd/AGENTS.md:24-34). The "Landing the Plane" section requires `git pull --rebase`, `git push`, and `git status` showing "up to date with origin" before a session counts as done (cmd/bd/AGENTS.md:36-59).

## cmd/bd: layout of the directory

The chunk lists 1,371 files under `cmd/bd`. Main groups visible in the file headings:
- one `<verb>.go` per command, many with a `_proxied_server.go` sibling, for example `close.go` and `close_proxied_server.go`, `batch.go` and `batch_proxied_server.go`;
- `backup*.go`, `dolt*.go`, `init*.go`, `mol*.go`, `sync*.go`, `export*.go`, `import*.go`, `list*.go`, `show*.go`, `create*.go`, `config*.go`, `doctor*.go`;
- `doctor/` and `doctor/fix/` subpackages with per-check files (for example `doctor/dolt.go`, `doctor/fix/hooks.go`);
- `BUILD.bazel` (1,581 lines, chunk-truncated) and `docs.md` (a large doc file) alongside many `*_test.go` files (including `write_verbs_parity_test.go`, 2,037 lines).
Many large files were cut by the chunk with "... (truncated, N more characters)" markers, among them `cmd/bd/BUILD.bazel`, `ado.go`, `ado_roundtrip_test.go`, `ado_test.go`, `agent_hook.go`, `auto_import_upgrade_unit_test.go`, `backup_cap_test.go`, `batch.go`, `bootstrap.go` and `main.go`. Only the files cited above were read in detail.

**Covers:** `beadserrors/BUILD.bazel`, `beadserrors/errors.go`, `cmd/bd/AGENTS.md`, `cmd/bd/errors.go`, `cmd/bd/errors_test.go`, `cmd/bd/main.go` (first part), `cmd/bd/main_errors.go`, `cmd/bd/flags.go`, `cmd/bd/ready.go` (first part), and the file inventory of `cmd/bd/`.
