# Technical Analysis: steveyegge/beads

**Repository:** https://github.com/steveyegge/beads
**Version analyzed:** 1.3.0 (`npm-package/package.json:3`, `plugins/beads/.claude-plugin/plugin.json`, `default.nix`; the repo now lives under `gastownhall/beads` in release URLs)
**Date:** 2026-10-05
**Wiki:** [[index]]

Citation note: the wiki pages cite either file lines in the repo or lines of their chunk dump. Where a page only had chunk offsets (for example `backend/` and `docs/`), this summary says so. Files cut off in the dump are not described.

## 1. Overview / What Problem It Solves

**Problem.** Coding agents plan in markdown files and chat history. That memory is flat, loses ordering between tasks, does not survive context compaction, and collides when several agents or branches edit it. Sequential ids (`#12`) also collide across branches.

**Approach.** Beads (`bd`) is a CLI issue tracker whose unit of work (a "bead") lives in a Dolt database, a SQL database with git-style versioning. The tracker stores typed dependency edges between beads and computes "ready" work: open beads with no open blockers (`README.md:15-25`, `.claude/skills/beads-docs/SKILL.md:37-48`). Specific mechanisms:

- Hash-based ids (`bd-a1b2`) avoid merge collisions; hierarchical ids (`bd-a3f8.1.1`) model epic, task, sub-task (`README.md:74, 97-102`).
- `bd update <id> --claim` is an atomic compare-and-set, so two agents cannot take the same bead (`cmd/bd/AGENTS.md:5-17`, `issueops/claimer.go:42-66`).
- Output is JSON on every command, and `bd prime` prints workflow context and stored memories for injection into an agent session (`README.md:81-91`).
- Dolt provides cell-level merge, branches, and push/pull to a git remote under `refs/dolt/data` (`README.md:156-160`).

**Primary user.** An AI coding agent (Claude Code, Codex, Copilot, Factory Droid, Cursor and others) working in a repository, plus the human who supervises it. The repo also ships a public Go API for people who build tools or alternative storage backends on top of it (`backend/`, `issueops/`, `memoryops/`, `journalops/`, `schema/`).

The repository is large: about 1,371 files in `cmd/bd`, 2,083 in `internal/`, a CI system built on both GitHub Actions and Bazel, and packaging for Homebrew, npm, PyPI, winget, Nix and GoReleaser.

## 2. High-Level Architecture

```
 agent / human
      │  bd create | ready | update --claim | close | prime | remember
      ▼
 ┌──────────────────────────────────────────────┐
 │ cmd/bd (cobra CLI)                           │   plugins/, integrations/beads-mcp
 │  main.go: classify cmd, open store,          │◄── hooks: `bd prime`, `bd codex-hook`
 │  CheckReadonly / freeze gate, JSON errors    │
 └───────────────┬──────────────────────────────┘
                 │ role interfaces (Go)
                 ▼
 ┌──────────────────────────────────────────────┐
 │ issueops  memoryops  journalops  (contracts) │──► beadserrors (shared errors)
 │ internal/storage: dolt, embeddeddolt, uow,   │
 │ schema (migrations), dbproxy                 │
 └───────────────┬──────────────────────────────┘
                 ▼
 ┌─────────────────────────┐      bd dolt push / pull      ┌──────────────────────┐
 │ Dolt database           │──────────────────────────────►│ git remote           │
 │ .beads/embeddeddolt/    │◄──────────────────────────────│ refs/dolt/data       │
 │ or .beads/dolt/ (server)│                               └──────────────────────┘
 └───────────┬─────────────┘
             ├─► .beads/hooks/on_create|on_update|on_close (async scripts)
             ├─► bd_events_journal ─► bd events tail / GET /v0/beads/events
             └─► tracker adapters (Linear, GitLab, GitHub, Jira, Notion, ADO)
```

**Data flow.**

1. The agent runs a `bd` command. `main.go` decides whether the command opens the store read-only (`readOnlyCommands`) or may write, and refuses writes in read-only mode or under a migration freeze marker (`cmd/bd/main.go:174-231`, `cmd/bd/errors.go:187-220`).
2. The command builds a typed request (`CreateRequest`, `UpdateRequest`, `ReadyRequest`, `ClaimRequest`) and calls a role interface from `issueops`. The Dolt-backed implementation runs it inside one transaction (`issueops/issueops.go:188-263`).
3. The write commits to Dolt. The same transaction writes a row to the clone-local `bd_events_journal` table, so the event order equals the commit order (`journalops/doc.go:6-14`).
4. After the command, `.beads/hooks/` scripts fire asynchronously, and a short wait lets them start before the CLI exits (`internal/hooks/hooks.go:61-126`). Post-command maintenance (auto-export, push) runs except for `bd serve` (`cmd/bd/main.go:233-251`).
5. The result is rendered as text or as a JSON envelope `{schema_version, data}`; failures use exit codes (1 generic, 14 migration frozen) (`cmd/bd/errors.go:71-103`).
6. Sync between machines is explicit: `bd dolt push` and `bd dolt pull` move Dolt commits through the git remote. `.beads/issues.jsonl` is only a passive export (`README.md:156-160`).

**Where persistent state lives.** In the Dolt database: `.beads/embeddeddolt/` (embedded, single writer, default) or `.beads/dolt/` (a `dolt sql-server` that beads auto-starts or the user runs, multiple writers) (`README.md:147-163`, `internal/doltserver/servermode.go:18-28`). Per-clone state such as the events journal is `dolt_ignored` and does not sync. Workspace config lives in `.beads/metadata.json` and `config.yaml`. Memories are rows in the config table under the `kv.memory.` prefix (`memoryops/doc.go:7-15`).

## 3. The Bead (Issue) and Its Dependency Graph

**Representation.** A bead is an `Issue` row with a hash id, type, status, priority (0-4, 0 critical), JSON `metadata`, labels, comments, events and dependency edges. Internal fields `content_hash`, `source_repo` and `id_prefix` never appear in exports (`docs/architecture/index.md:377-401`, chunk lines). Five record kinds exist: issues, dependencies, labels, comments, events (`docs/architecture/index.md:369-371`). Ids come from `idgen.GenerateHashID`: SHA-256 of `title|description|creator|unixnano|nonce`, base36, with length 3 using 2 bytes, 4 using 3, 5-6 using 4, 7-8 using 5 (`internal/idgen/hash.go:56-85`).

**Named kinds** (re-exported in `backend/types.go`, chunk lines 21938-22068; the `Status`, `IssueType` and `DependencyType` values below are from there, with `issueops/issueops.go:30-51` for the status constants):

| Group | Values | Source |
|---|---|---|
| `Status` | Open, InProgress, Blocked, Deferred, Closed, Hooked, Pinned | `backend/types.go:21938-21946`; `issueops/issueops.go:30-38` |
| `IssueType` | Bug, Chore, Decision, Epic, Event, Feature, Gate, Message, Milestone, Molecule, Spike, Story, Task | `backend/types.go:21949-21963` |
| `DependencyType` | 19 `Dep*` values, for example `DepBlocks`, `DepParentChild`, `DepWaitsFor`, `DepDiscoveredFrom` | `backend/types.go:21966-21986` |
| `SortPolicy` | Hybrid, Priority, Oldest | `backend/types.go:22006-22010` |
| `StorageClass` | Versioned, Unversioned, Ephemeral | `backend/types.go:22022-22026` |
| `PersistenceMode` | Persistent, Ephemeral, NoHistory | `backend/types.go:22040-22044` |
| `WorkType` | Mutex, OpenCompetition | `backend/types.go:22054-22057` |

Only `blocks`-style edges hide a bead until its blockers close; `parent-child`, `related` and `discovered-from` do not block (`.claude/skills/beads-docs/SKILL.md:37-48`). Custom statuses and types are added through `status.custom` and `types.custom` config (`docs/architecture/index.md:377-397`; `test/conformance/roundtrip_test.go:31-34`).

**Higher-level graph objects** (from the docs skill, `SKILL.md:37-53`): a formula (TOML/JSON DAG of steps) is cooked into a proto (template epic), which is poured into a molecule (real beads) or run as a wisp (ephemeral beads purged by `bd purge`). A gate is a wisp that blocks until a human, timer, GitHub run or PR, or another bead closes (`plugins/beads/skills/beads/resources/ASYNC_GATES.md:5-15`).

**Key queries.**

- Ready work: open beads with no open blockers, excluding in_progress, blocked, deferred and hooked beads (`SKILL.md:37-48`). Reads use a denormalized `is_blocked` projection (`test/conformance/e2e_test.go:197-208`). The SQL itself is not in the wiki chunk. A benchmark script compares candidate indexes for it (`scripts/bench-ready-indexes/main.go:15-30`).
- Claim: `Claimer.Claim` sets Assignee to Actor and Status to `StatusInProgress` in one compare-and-set (`issueops/claimer.go:42-66`).
- Claim next: `ReadyClaimer.ClaimNext` selects, claims and hydrates in one transaction (`issueops/readyclaimer.go:63-97`).
- Free-form: the query language accepts `status=open`, `priority>1`, `updated>7d`, `AND`/`OR`/`NOT` and parentheses (`internal/query/lexer.go:4-14`).

The contract for the ready-gating behavior is pinned by the end-to-end corpus (`test/conformance/e2e_test.go:47-54`):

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

Direction trap: `bd dep add A B` means "A depends on B" (`plugins/beads/skills/beads/README.md:71`).

## 4. LLM / External Service Integration

The core tracker calls no LLM. Optional integrations:

| Service | Where | Required? | Config |
|---|---|---|---|
| Anthropic API (Claude Haiku) | `internal/compact`: `Compactor` summarizes old closed issues ("memory decay") (`internal/compact/compactor.go:18-47`) | Optional. Without an API key it falls back to dry-run (`compactor.go:~64-70`) | `ANTHROPIC_API_KEY` (`examples/compaction`, chunk:1430-1434); `Config{APIKey, Concurrency (default 5), DryRun, AuditEnabled, Actor}`; 3 retries, 1 s initial backoff (`haiku.go:27-28`) |
| Issue trackers: Linear (GraphQL), GitHub, GitLab, Azure DevOps (REST), Jira, Notion | `internal/tracker` plus per-provider packages | Optional | Per-tracker config prefix via `IssueTracker.ConfigPrefix()` (`internal/tracker/tracker.go:13-48`) |
| Dolt remotes (DoltHub, S3, GCS, git remote) | `bd dolt push/pull` | Needed only for multi-machine sync | `docs/architecture/index.md:351-355` |
| OpenTelemetry | `internal/telemetry` | Optional, off by default | `BD_OTEL_ENABLED=true` (`telemetry.go:3-11`) |
| GitHub API | release, CI, `bd gate` types `gh:run` and `gh:pr` | Optional | `ASYNC_GATES.md:8-15` |
| MCP clients (Claude Desktop, Junie) | `integrations/beads-mcp` (FastMCP server wrapping the CLI) | Optional; recommended only where no shell exists | `BEADS_PATH`, `BEADS_DIR`, `BEADS_ACTOR` (`config.py:30-83`) |

Only the compaction path sends issue text to a third party. Compaction supports tier 1 only; tier 2 is "planned but not yet implemented" (`examples/compaction`, chunk:1414-1415). Agent integrations work the other way: hooks feed `bd prime` output into the agent's context (`plugins/beads/.claude-plugin/plugin.json:21-42`).

## 5. The Claim-and-Close Work Loop (Main Pipeline)

The workflow the tool exists for, with the code on each step. Function names are Go; line numbers are those cited by the component pages.

1. **Context load.** The plugin's `SessionStart` and `PreCompact` hooks run `bd prime`; Codex uses `bd codex-hook <Event>` (`plugins/beads/.claude-plugin/plugin.json:21-42`, `plugins/beads/.codex-plugin/hooks/hooks.json:3-47`).
2. **Command setup.** Root `PersistentPreRunE` in `cmd/bd/main.go` resolves `commandFreeze` and picks a store policy with `effectiveRootStorePolicy` (`main.go:216-231`). `resolveDoltServerConnection` fills host, port, socket, user and TLS once (`main.go:253-289`). `commandOptsOutOfStore` skips store init for `bd:skip_store` command trees (`main.go:155-170`).
3. **Find work.** `readyCmd.RunE` (`cmd/bd/ready.go:42-120`) dispatches to `runReadyProxiedServer`, `runMolReadyGatedCore` (`--gated`), `runMoleculeReady` (`--mol`), `runReadyExplain` (`--explain`), or `gatherReadyInput`. The store side is `Reader.Ready` taking a `ReadyRequest`.
4. **Claim.** `bd update <id> --claim` goes to `Claimer.Claim` (`issueops/claimer.go:42-66`). It succeeds if the status is Open (or an active status) and the assignee is empty, equals Actor, or is in a claim pool. A repeat by the same actor returns `Changed: false`. Otherwise it returns `ClaimConflictError` wrapping `ErrAlreadyClaimed` or `ErrNotClaimable` (`issueops/errors.go:14-46`). A commit-time merge loss is retried inside the implementation (`claimer.go:58-62`). `bd ready --claim` uses `ReadyClaimer.ClaimNext` (`readyclaimer.go:63-97`); an empty ready front returns nil `Claimed`, not an error.
5. **Work and discover.** Updates go through `UpdateRequest` and `IssuePatch` (`issueops/issueops.go:118-263`). `Field[T]` separates "omitted" from "set to zero". `ErrNotesOverwrite` blocks accidental note replacement via `NotesReplacement` (`issueops/errors.go:75-90`). New findings are created with `discovered-from` links (`examples/README.md`, chunk:13-63). Multi-step edits use `BatchApplier` with `ApplyItem` kinds create/update/close/dep_add (`issueops/batchapplier.go:36-52`).
6. **Close.** `bd close <id> --reason` hits the close policy; `ErrCloseBlocked` fires for a still-blocked bead unless forced (`issueops/errors.go:132`). Closing a blocker releases dependents back into `ready`.
7. **Side effects.** `hooks.Run` launches `on_create`, `on_update`, `on_close` executables with a 10 s timeout (`internal/hooks/hooks.go:21-31, 50, 61-80`), and `Wait` blocks briefly so they start before the process exits (`hooks.go:99-126`). The journal row is readable through `Journal.ReadEventsJournalPage` (`journalops/journal.go:78-120`).
8. **Publish.** `bd dolt push`. Agent guides require push before a session counts as done (`cmd/bd/AGENTS.md:36-59`).

Error handling follows one pattern: helpers such as `HandleError` and `HandleErrorWithHint` return `*exitError` so deferred metrics flush runs; `isReportedExit` prevents a second error line (`cmd/bd/errors.go:17-40, 146-177`; `engdocs/ERROR_HANDLING.md`, chunk:23378-23408). Write-gating lives in `CheckReadonly` (`errors.go:187-220`).

## 6. Key Files

Line counts are as stated on the wiki pages; "chunk" means the number comes from a dump offset.

| File | Lines | What It Does |
|---|---|---|
| `cmd/bd/main.go` | 2,918 | Root cobra command, global mode flags, store-open policy, Dolt server connection resolution |
| `cmd/bd/errors.go` | ~420 (tail cut) | Exit codes, JSON error envelope, `CheckReadonly`, migration freeze gate |
| `cmd/bd/ready.go` | 808 | `bd ready` dispatch across proxied, gated, molecule and explain modes |
| `cmd/bd/flags.go` | 339 | Shared create/update flags, description from stdin or file |
| `issueops/issueops.go` | 502 | `Field[T]`, `IssuePatch`, `LabelPatch`, `MetadataPatch`, `CreateRequest`, `UpdateRequest` |
| `issueops/claimer.go` | ~70 | `Claimer` role: atomic claim contract |
| `issueops/readyclaimer.go` | ~100 | `ClaimNext`: select, claim, hydrate in one transaction |
| `issueops/batchapplier.go` | 569 | Ordered all-or-nothing batch of four verbs |
| `issueops/errors.go` | 418 | Typed refusals: claim conflict, blocked close, notes overwrite, `Blocker` |
| `journalops/journal.go` | ~125 | Seq-ordered mutation journal read role |
| `memoryops/memories.go` | ~200 | `Remember`, `Recall`, `Forget`, `List` behind `bd remember` |
| `beadserrors/errors.go` | 74 | Stdlib-only shared sentinels and `ErrUnsupported` |
| `backend/backend.go` | n/a | Public registry for out-of-tree storage backends (`Register`, `Lookup`) |
| `backend/conformance/conformance.go` | n/a (tail cut) | `RunAll` and `RunUnsupportedContract` test suites for backends |
| `schema/schema.go` | ~50 | Public wrapper: `MigrateUpWithLock`, `LatestVersion`, `SchemaSkewError` |
| `internal/tracker/tracker.go` | n/a | `IssueTracker`, `FieldMapper`, optional batch interfaces |
| `internal/hooks/hooks.go` | n/a | Async `.beads/hooks/` runner |
| `internal/httpapi/routes.go` | n/a | `/v0` HTTP surface of `bd serve` |
| `integrations/beads-mcp/src/beads_mcp/server.py` | 1,440 | FastMCP server with lazy tool discovery |
| `plugins/beads/skills/beads/SKILL.md` | 111 | Agent skill; delegates CLI docs to `bd prime` |
| `scripts/check-migration-hygiene.sh` | n/a (tail cut) | Five guards on schema migrations |
| `.beads/formulas/beads-release.formula.toml` | 901 | Gate-aware release workflow expressed as a beads formula |

## 7. Dependencies

**Required** (as far as the wiki shows; `go.mod` and `go.sum` were cut from the dump, so Go module versions are not listed):

| Package | Version constraint | Purpose |
|---|---|---|
| Go toolchain | `go.mod` directive pinned by hooks via `awk` (`.githooks/pre-commit:24`); Bazel Go SDK `1.26.7` (`MODULE.bazel`) | Build language |
| Dolt (embedded Go library, `go-mysql-server`) | version in `go.mod`, not shown | Storage engine and SQL layer |
| Build tag `gms_pure_go` | tag, not versioned | go-mysql-server uses stdlib regex, avoiding ICU (`.buildflags:5-8`) |
| `github.com/spf13/cobra` | version in `go.mod`, not shown | CLI framework (`internal/workapi/doc.go:1-17` forbids it in the work API) |

**Build, test and release tooling:**

| Package | Version constraint | Purpose |
|---|---|---|
| Dolt CLI (tests) | `DOLT_VERSION = "2.2.0"` (`tools/bazel/dolt.bzl:852-878`) | Hermetic test server; image `dolthub/dolt-sql-server:2.2.0` |
| Bazel | `9.2.0` (`.bazelversion`) | Side-by-side build and test lane |
| rules_go / gazelle / platforms / rules_shell | `0.63.0` / `0.53.0` / `1.1.0` / `0.6.1` | Bazel Go rules |
| golangci-lint | `v2.10.1` (`.githooks/pre-commit:12-14`) | Lint, pinned to CI version |
| GoReleaser | config `.goreleaser.yml`, tool version not shown | Release archives, checksums |
| nixpkgs | `nixos-25.11` (`flake.nix`) | Nix build |
| pre-commit-hooks | `v6.0.0` | Whitespace, YAML, large-file checks |

**Python MCP server** (`integrations/beads-mcp/pyproject.toml:10-12`):

| Package | Version constraint | Purpose |
|---|---|---|
| `fastmcp` | `==4.0.5` | MCP server framework |
| `pydantic` | `==2.13.5` | Models |
| `pydantic-settings` | `==2.15.0` | Env-based `Config` |
| `hatchling` | build backend | Packaging |

**npm wrapper** (`npm-package/package.json`): Node `>=14.0.0` (`:36-38`); os `darwin`, `linux`, `win32`, `android`; cpu `x64`, `arm64`. No runtime npm dependencies are listed on the page.

Optional runtime tools: `jq` (examples, hooks), `uv` (needed by the version bump to refresh `uv.lock`), `timeout` or `perl` (hook timeout guard).

## 8. CLI / Usage Surface

**Entry points.** `bd` (cmd/bd, built from `./cmd/bd`); `beads-mcp` (`beads_mcp.server:main`, `pyproject.toml:41`); `@beads/bd` npm wrapper (`bin/bd.js` spawns the native binary, `bin/bd.js:36-39`); `bd serve` (HTTP `/v0`); `docsmint` and `scripts/check-versions` for maintainers. The CLI reference documents 108 top-level commands (`docs/cli-reference/index.md`, chunk:4226-4234).

**Commands named in the wiki:**

| Command | Purpose |
|---|---|
| `bd init [--server] [--stealth] [--contributor] [--quiet]` | Create workspace; embedded Dolt by default |
| `bd create "T" -p 0 -t bug [--id] [--parent] [--deps discovered-from:ID]` | New bead |
| `bd ready [--json] [--claim] [--gated] [--mol] [--explain]` | Unblocked work |
| `bd update <id> --claim` / `--append-notes` / `--status` | Mutate; atomic claim |
| `bd close <id> --reason` / `bd show` / `bd list` / `bd blocked` / `bd stats` | Read and finish |
| `bd dep add A B` | A depends on B |
| `bd prime` / `bd remember` / `bd recall` / `bd forget` / `bd memories` | Agent context and memory |
| `bd dolt push` / `bd dolt pull` / `bd dolt start` | Sync and server control |
| `bd export` / `bd import` / `bd backup` / `bd bootstrap` / `bd migrate` | Data movement and upgrade |
| `bd doctor` / `bd where` / `bd info --whats-new` / `bd hooks install` | Diagnostics |
| `bd setup codex\|claude\|factory\|cursor\|junie\|mux` | Install agent integrations |
| `bd formula list`, `bd cook`, `bd mol pour`, `bd mol wisp`, `bd gate` | Workflow templates |
| `bd events tail`, `bd events export` | Read the mutation journal |
| `bd sql "..."` | Raw SQL, used for `dolt_conflicts_resolve` |

**Global flags and mode switches:** `--json`, `--readonly` (worker sandboxes), `--ignore-schema-skew`, `--stealth`, `--proxied-server`, `--dry-run`, `--inspect`, `--brief` (`cmd/bd/main.go:91-108`, `ready.go:42-120`).

**Environment variables:**

| Variable | Effect | Source |
|---|---|---|
| `BEADS_DIR` | Bypass git discovery, point at a `.beads` directory | `README.md:210-240` |
| `BD_IGNORE_SCHEMA_SKEW=1` | Run despite database schema ahead of binary | `README.md:167-198` |
| `BEADS_DOLT_SERVER_PORT`, `BEADS_DOLT_SHARED_SERVER` | Select external server mode | `internal/doltserver/doltserver.go:2-16` |
| `BEADS_HOOK_TIMEOUT` | Git-hook timeout seconds, default 300 | `.githooks/post-checkout:6-15` |
| `BD_GIT_HOOK=1` | Set by hooks when calling `bd hooks run` | `.githooks/post-checkout:4-5` |
| `BD_OTEL_ENABLED` | Turn on OpenTelemetry export | `internal/telemetry/telemetry.go:3-11` |
| `BD_DISABLE_METRICS`, `BD_DISABLE_EVENT_FLUSH` | Disabled in CI workflows | `.github/workflows/main.yml` (chunk 4845-4847) |
| `BD_MIGRATION_FREEZE_FILE` | Path of freeze marker | `tools/bazel/test_env.sh:1888-1899` |
| `BEADS_MAX_ROWS` | Row cap (release gate be-x42v) | `release-gates/` |
| `ANTHROPIC_API_KEY` | Compaction only | `examples/compaction` |
| `BEADS_INSTALL_RESIGN_MACOS=1` | Re-sign binary on macOS install | `README.md:99` |
| `BEADS_PATH`, `BEADS_ACTOR`, `BEADS_DB` (deprecated), `BEADS_WORKING_DIR` | MCP server config | `config.py` |

**Config files:** `.beads/config.yaml` (for example `issue-prefix`, `no-git-ops: true`), `.beads/metadata.json` (backend name), `.beads/formulas/*.formula.toml`, `~/.beads/formulas/`, `.beads/hooks/`, `.test-skip`.

**Exit codes:** 0 success, 1 generic error, 3 database not initialized (treated as non-fatal by git hooks), 14 `ExitMigrationFrozen` (`cmd/bd/errors.go:187-220`).

## 9. Extensibility Points

| Extension | Where to extend |
|---|---|
| New storage backend | Implement `storage.DoltStorage` (aliased as `backend.DoltStorage`), call `backend.Register(name, Backend{Open, OpenReadOnly})`, and prove it with `conformance.RunAll` plus `RunUnsupportedContract` (`backend/backend.go`, chunk 7326-7331, 11768-11773). The name `"dolt"` is reserved. |
| New issue-store capability | Add a new role interface in `issueops` with its own accessor, never a method on an existing one (`issueops/claimer.go:42-46`); follow `engdocs/ADDING_AN_ISSUEOPS_ROLE.md` (not read) and add a contract under `backend/conformance` |
| New external tracker | Implement `tracker.IssueTracker` and `FieldMapper`, register from an `init()` via `tracker.Register` (`internal/tracker/registry.go:8-47`); optional `BatchPushTracker`, `PullHooks`, `PushHooks` (`engine.go:44-65`) |
| Event-driven automation | Executables in `.beads/hooks/` named `on_create`, `on_update`, `on_close` (`internal/hooks/hooks.go:21-31`) |
| Workflows | TOML formulas with `[vars.*]`, `[[steps]]`, `loop`, `branch`, `condition`, `gate` (`examples/formulas`) |
| Agent integrations | Plugin manifests in `plugins/beads/.{claude,codex,copilot}-plugin/`; skill content in `plugins/beads/skills/beads/` |
| Replay the change feed | `journalops.Journal.ReadEventsJournalPage`, `GET /v0/beads/events`, or `bd events tail` |
| Render issues without the CLI | `format` package: `PrettyIssue`, `CompactIssue`, `LongIssue` |
| Create or upgrade a database from another program | `schema.MigrateUpWithLock` (`schema/schema.go:44-50`) |
| Custom statuses and types | `status.custom`, `types.custom` config keys |
| Library use | Root `beads` package: `OpenBestAvailable`, `Storage`, `ParseClaimConflict` (`beads.go`, `claim.go`); the charter says most extensions should prefer direct SQL (`beads.go:1-14`) |
| New HTTP routes | Edit the spec first, then `make api-gen`; routes in `internal/httpapi/routes.go`; `TestSpecRouteParity` enforces agreement (`doc.go:137-139`) |

## 10. Limitations and Gotchas

- **Public Go APIs are experimental.** `backend`, `issueops`, `memoryops`, `journalops`, `beadserrors`, `schema` and `test/conformance` are all marked EXPERIMENTAL with "pin an exact beads version." Adding a required method to the engine interface breaks out-of-tree backends (`backend/backend.go`, chunk 7358-7365; `issueops/issueops.go:3-6`).
- **Conformance passes a store that stubs the version-control surface.** `RunAll` never calls VersionControl, HistoryViewer, RemoteStore, SyncStore, FederationStore, CompactionStore or FastStatisticsStore. A backend that returns `ErrUnsupported` for all seven passes (`backend/conformance`, chunk 11729-11736). Coverage counted as 51 of 98 core methods plus 32 sub-interface methods at one date.
- **Binary and database versions can drift.** The schema guard blocks a stale binary whose database is ahead; the failure otherwise shows as cryptic SQL errors. `BD_IGNORE_SCHEMA_SKEW=1` bypasses it (`README.md:167-198`). The v1.2.0/v1.2.1 releases were published by accident and v1.2.1 auto-migrated local databases to schema v65, which needed a recovery release (`release-gates/v1.2.2-recovery-release-gate.md:3-8`). On remote-backed databases only one designated clone should run `bd migrate` (`README.md:123-131`).
- **Embedded mode has one writer.** Concurrent agents need server mode. A shared Dolt server (v1.82.2) hung under about 20 concurrent agents and needed a force-kill (`scripts/repro-dolt-hang/INCIDENT-REPORT.md:3-13`).
- **JSONL is not a backup.** `.beads/issues.jsonl` is a passive export; `bd export --all` and `bd backup` are the recovery paths (`README.md:156-160`). Exports carry issue data only, not config, so a custom status is rejected on import unless `status.custom` is set first (`test/conformance/roundtrip_test.go:25-30`).
- **Memories cannot distinguish "absent" from "empty".** The storage seam cannot tell the two apart, so `RecallResult.Found` is `Value != ""` (`memoryops/memories.go:58-73`). Memories have no paging; the design assumes tens of entries (`memoryops/doc.go:43-47`).
- **Journal consumers can hit a truncated window.** A checkpoint below the retained range returns `*TruncatedError` with code `events_journal_truncated`; the consumer must resume at `Floor-1` or rebuild. `TS` is client-stamped and not monotone, so sort by `Seq` (`journalops/journal.go:12-16, 115-119`).
- **Dependency direction is easy to get backward.** `bd dep add A B` means A depends on B (`plugins/beads/skills/beads/README.md:71`).
- **The MCP server costs context.** The project itself recommends CLI plus hooks (about 1-2k tokens) over MCP schemas (10-50k), and uses lazy discovery to cut that (`integrations/beads-mcp/README.md:7`, `CONTEXT_ENGINEERING.md:21-35`).
- **Documentation drift in places.** The npm docs quote 0.21.5 while `package.json` says 1.3.0; the devcontainer README says Go 1.23 while the image is Go 1.24; the Python example claims with `--status in_progress` while other examples use `--claim`; the skill is versioned 0.60.0 against a 1.3.0 binary (`npm-package/LAUNCH.md:3-5`, `.devcontainer/README.md:5`, `examples/python-agent/agent.py` chunk:5761, `SKILL.md:110`).
- **Build constraints.** Every build needs the `gms_pure_go` tag; a plain `go build` from a shell that skipped `.buildflags` misses it (`.devcontainer/setup.sh:4-22`). `CGO_ENABLED=0` binaries cannot link gozstd paths; the stub panics at init (`third_party/patches/gozstd_nocgo.patch:237-252`).
- **Distribution identity is split.** The GitHub org is `gastownhall`, the Go module path is `github.com/steveyegge/beads`, and winget has two ids (`GasTownHall.Beads`, legacy `SteveYegge.beads`) (`winget/README.md:7-10`).
- **Not read here.** `go.mod`, large parts of `internal/storage`, the tail of `main.go`, and most of the 1,371 `cmd/bd` files were cut from the dump, so storage internals (SQL, migrations 0001-0064+) are not described.

## 11. How It Compares to Alternatives

The wiki does not contain a comparison section; the points below combine what the docs say with general knowledge of these projects.

| Project | Difference |
|---|---|
| **Claude Code `TodoWrite` / markdown plan files** | Named in the skill's decision test: "Will I need this context in 2 weeks?" YES uses bd, NO uses TodoWrite (`SKILL.md:23`). Beads adds persistence, dependencies and multi-agent claims; TodoWrite is session-local. |
| **GitHub Issues** | Human-first, hosted, REST API, no atomic claim or local-first graph. Beads imports and syncs with it through `internal/github` and `gh` gates. |
| **Linear / Jira** | Hosted trackers for people. Beads treats them as sync targets (`internal/linear`, `internal/jira`) rather than replacements. |
| **Gas Town / Gas City** | Same author's orchestration layer on top of beads. The charter says orchestration stays out of core and goes to issue metadata first (`engdocs/PROJECT_CHARTER.md:25087-25100`; `SKILL.md:31`). |

**Positioning.** Beads is a local-first, versioned, SQL-backed task graph designed to be read and written by agents through a JSON CLI, and synced like source code through a git remote. It is not a project-management UI and not a workflow orchestrator; those sit above it.

## Appendix: Selected Code Snippets

**A. Distinguishing "omitted" from "set to zero"** (`issueops/issueops.go:54-60`)

```go
// Field distinguishes an omitted value from an explicitly supplied zero value.
type Field[T any] struct {
	// Set reports whether Value was supplied.
	Set bool
	// Value is the supplied value, including a zero or nil value.
	Value T
}
```

**B. Write gate for every mutating command** (`cmd/bd/errors.go:187-220`, as shown on the wiki page)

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

**C. Hook events** (`internal/hooks/hooks.go:21-31`)

```go
const (
	EventCreate = "create"
	EventUpdate = "update"
	EventClose  = "close"
)
const (
	HookOnCreate = "on_create"
	HookOnUpdate = "on_update"
	HookOnClose  = "on_close"
)
```

**D. Journal page contract** (`journalops/journal.go:23-31, 49-52, 78, 120`)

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
