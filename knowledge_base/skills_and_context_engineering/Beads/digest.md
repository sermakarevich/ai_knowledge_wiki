> [[index|Wiki]] | [[summary|Summary]]

# steveyegge/beads — Digest

## 1. [[wiki/01-overview|Overview]]

**In one sentence:** Beads (`bd`) is a distributed, Dolt-backed, dependency-aware graph issue tracker that gives coding agents persistent, structured memory in place of markdown plans.

### Key points

- Beads is a "Distributed graph issue tracker for AI agents, powered by Dolt", available on macOS, Linux, Windows and FreeBSD (README.md:3-5).
- Its purpose is persistent, structured memory for coding agents: it replaces messy markdown plans with a dependency-aware graph so agents can handle long-horizon tasks without losing context (README.md:15).
- The core workflow loop is `bd create` → dependency graph → `bd ready` → `bd update --claim` → `bd close`; closing releases blockers back to `ready`, and the graph syncs via `bd dolt push / pull` (README.md:17-25).
- Storage is Dolt in two modes: embedded (default, `bd init`, `.beads/embeddeddolt/`, single writer) and server (`bd init --server`, external `dolt sql-server`, `.beads/dolt/`, multiple writers) (README.md:147-163).
- Cross-machine sync uses `bd dolt push` / `bd dolt pull` against `refs/dolt/data` on the git remote; `.beads/issues.jsonl` is only an export, not the source of truth or a backup (README.md:156-160).
- Hash-based IDs such as `bd-a1b2` prevent merge collisions, and hierarchical IDs (`bd-a3f8`, `bd-a3f8.1`, `bd-a3f8.1.1`) model epic/task/sub-task (README.md:74, 97-102).
- A schema version guard makes `bd` exit with an actionable error when the database is ahead of the binary; `BD_IGNORE_SCHEMA_SKEW=1` or `--ignore-schema-skew` bypasses it (README.md:167-198).
- Beads works without git: `BEADS_DIR` plus `--stealth` (`no-git-ops: true`) disables all git hooks and operations (README.md:210-240).

## 2. [[wiki/02-backend|Backend and .github CI]]

**In one sentence:** The `backend` package is the public, alias-only door through which out-of-tree Go modules implement a Beads storage backend and prove it against the `backend/conformance` suite, while `.github` holds the CI, release, triage and Bazel-farm automation that guards the repository.

### Key points

- `backend` adds no behavior: every name is a type alias or thin wrapper over `internal/storage`, `internal/storage/backends` or `internal/types`, so external and in-tree code see identical types (`backend.go:7311-7316`, chunk lines 7311-7316).
- An external backend registers by name with `backend.Register("mybackend", backend.Backend{Open: open, OpenReadOnly: openReadOnly})`; invalid or duplicate registrations panic and the name `"dolt"` is reserved (chunk 7326-7331, 7477-7483).
- The surface is marked EXPERIMENTAL: adding a required method to the engine interface breaks out-of-tree implementations, and users are told to pin an exact beads version and re-run conformance on each bump (chunk 7358-7365).
- Conformance has two halves. `RunAll` covers the portable raw surface (51 of core Storage's 98 methods plus 32 across five sub-interfaces, measured 2026-08-09); the seven version-control-style families are proved only by `RunUnsupportedContract` over an allowlist of typed `ErrUnsupported` (chunk 11712-11736, 11809-11818).
- A drift guard, `TestPublicSurfaceComplete`, requires every internal type reachable from the engine interface to have a public alias in `backend` (chunk 7560-7570).
- Sentinel errors are re-exported as the same values (e.g. `ErrAlreadyClaimed = storage.ErrAlreadyClaimed`) so `errors.Is` matches across the module boundary; a test checks the identity of `ErrCommitIndeterminate` (chunk 21817-21841, 21868-21877).
- `.github/CODEOWNERS` puts init-safety files and the schema-migration critical path under maintainer review, with `scripts/check-migration-hygiene.sh` enforcing mechanical invariants in CI (chunk 11-32; the migration check also runs in `main.yml`, chunk 4868-4884).
- Bazel CI is built around remote execution on an "rbe-west" farm. Fork PRs get no secrets, so they use a read-only cache or a short-lived certificate; the trusted-author path is gated by a numeric-id allowlist read only from the base branch (chunk 3457-3466, 689-736, 1005-1031).
- Releases run on `v*` tags and are gated by a version-consistency check before any publish job (chunk 6455-6458, 6481-6497).

## 3. [[wiki/03-cmd-cli|beadserrors and cmd (the `bd` CLI)]]

**In one sentence:** `beadserrors` is a stdlib-only package holding the error vocabulary every storage "role" shares, and `cmd/bd` is the cobra-based `bd` command-line program (about 1,371 source files) that turns user commands into store operations and renders failures as text or JSON with stable exit codes.

### Key points

- `beadserrors` exists so leaves like `memoryops` do not import `issueops` just to classify a validation error; it holds only domain-neutral errors (invalid request, not found, not initialized, unsupported) (beadserrors/errors.go:1-20).
- Leaves re-export these values as Go aliases, so `issueops.ErrValidation`, `storage.ErrValidation`, `backend.ErrValidation` and `memoryops.ErrValidation` are "four doorplates on the one value" and a single `errors.Is` arm matches all of them (beadserrors/errors.go:22-29).
- The package must import only the stdlib, and is marked EXPERIMENTAL, outside the compatibility promise (beadserrors/errors.go:31-39).
- `ErrUnsupported` is a type, not a sentinel, carrying `Op` and `Backend`; a backend must return it rather than quietly doing something narrower (the `Reader` `Offset` bug rendered LIMIT without OFFSET) (beadserrors/errors.go:52-74).
- In `cmd/bd`, every failure helper returns `*exitError{Code}`; `isReportedExit` lets callers avoid printing a second error line after the message or JSON envelope was already written (cmd/bd/errors.go:17-40).
- JSON errors are built by `buildJSONError`, wrapped in `{schema_version, data}` when the envelope is enabled, otherwise flat with `schema_version` added; capability refusals use the frozen `{code, error, mutates}` contract plus optional `reason` (cmd/bd/errors.go:71-103).
- `CheckReadonly` is the chokepoint for every write command: it refuses in read-only mode (exit 1) and when a migration freeze marker is active (exit `ExitMigrationFrozen` = 14), and fails closed if the marker cannot be read (cmd/bd/errors.go:187-220, 273-290).
- The root command in `main.go` classifies commands: `readOnlyCommands` open the store read-only, `skipStoreAnnotation` (`bd:skip_store`) opts a command tree out of store init, and `bd serve` skips post-command maintenance (cmd/bd/main.go:155-249).

## 4. [[wiki/04-internal-and-integrations|Integrations and Internal Packages]]

**In one sentence:** This component holds everything around the `bd` CLI core: thin agent integrations (an MCP server for Claude Desktop, a Claude Code slash command, a Junie setup) and the large `internal/` Go tree (tracker adapters, HTTP API, storage, config, Dolt server management, hooks, locking, and small utilities) that the CLI is built from.

### Key points

- `beads-mcp` is a Python FastMCP server that wraps the `bd` CLI; it is recommended only for MCP-only environments like Claude Desktop, because the CLI + hooks route costs about 1-2k tokens against 10-50k for MCP schemas (`integrations/beads-mcp/README.md:7`, `integrations/beads-mcp/pyproject.toml:10`).
- beads-mcp cuts context use with lazy tool discovery (`discover_tools()` then `get_tool_info()`), a smaller `IssueMinimal` model for lists, and result compaction when a query returns more than 20 issues (`integrations/beads-mcp/CONTEXT_ENGINEERING.md:21`, `:42`, `:85`).
- One beads-mcp instance serves many projects: a `current_workspace` ContextVar and a per-project client pool route each request to that project's own Dolt server (`integrations/beads-mcp/src/beads_mcp/tools.py:46`, `:49`; `integrations/beads-mcp/README.md:88`).
- The Claude Code and Junie integrations are small: a `/plan-to-beads` slash command that turns a plan file into an epic with sequential tasks, and a `bd setup junie` command that writes `.junie/guidelines.md` and `.junie/mcp/mcp.json` (`integrations/claude-code/commands/plan-to-beads.md:30`, `integrations/junie/README.md:19`, `:45`).
- External trackers (Linear, GitLab, GitHub, Jira, Notion, Azure DevOps) plug in through one `IssueTracker` interface, a `FieldMapper`, and a global registry, so the sync engine never imports a provider package (`internal/tracker/tracker.go:13`, `:81`; `internal/tracker/registry.go:20`, `:47`).
- `internal/httpapi` implements the `/v0` HTTP surface of `bd serve`; its spec is the source of truth, its handlers hold no query logic, and its Host allowlist is a DNS-rebinding defense with no off switch (`internal/httpapi/doc.go:137`, `:119`, `:35`).
- `internal/workapi` holds the work-query contract shared by every frontend, and must import neither cobra nor net/http (`internal/workapi/doc.go:19`).
- Process safety is handled by small dedicated packages: `doltserver` auto-starts the local Dolt server, `workspacegate` fences maintenance against normal commands with OS file locks, `atomicfile` writes via temp file plus rename, and `hooks` runs `.beads/hooks/` scripts after events (`internal/doltserver/doltserver.go:2`, `internal/workspacegate/gate.go:38`, `internal/atomicfile/atomicfile.go:2`, `internal/hooks/hooks.go:61`).

## 5. [[wiki/05-issueops-and-journalops|issueops and journalops]]

**In one sentence:** `issueops` declares the public, role-per-capability interfaces and request/result values for guarded, atomic issue mutations and reads, and `journalops` declares the read-only role for the durable, seq-ordered mutation journal that external consumers replay.

### Key points

- Every `issueops` capability is its own role interface with its own accessor, and the rule is stated in the code: "a new capability gets a new role interface and its own accessor, so never append a method here" (`issueops/claimer.go:42-46`, `issueops/readyclaimer.go:63-65`). Roles seen in the chunk include `BatchCloser`, `BatchCreator`, `BlockingAnnotator`, `Bootstrapper`, `Claimer`, `Commenter`, `CycleDetector`, `DependencyEditor`, `EdgeReader`, `Importer`, `InitVerifier`, `MetadataCAS`, `Querier`, `ReadyClaimer`, `ReadyCounter`, `Relations`, `StatsReporter`, `VersionReconciler`, `WorkspaceConfig` (interface lines listed below).
- Updates distinguish "omitted" from "set to zero" with a generic `Field[T]{Set bool; Value T}`, and patch types apply edits in a fixed order: labels as Replace, Add, Remove; metadata as Merge, Set, Unset, with Replace exclusive of the other three (`issueops/issueops.go:54-57`, `:79-82`, `:92-96`).
- A claim is one atomic compare-and-set that sets Assignee to Actor and Status to `StatusInProgress`. A re-claim by the same actor is an idempotent success with `Changed` false, and a foreign holder or ineligible status is refused with `ErrAlreadyClaimed` or `ErrNotClaimable` (`issueops/claimer.go:42-66`, `issueops/errors.go:14-20`).
- `ReadyClaimer.ClaimNext` selects, compare-and-sets and hydrates inside one transaction. An empty ready front returns a nil `Claimed` rather than an error, and a durable win grants exactly one lease while an ephemeral win has none (`issueops/readyclaimer.go:33-47`, `:63-97`).
- Batches are all-or-nothing and ordered. `ApplyItem` is a tagged union of four verbs (`create`, `update`, `close`, `dep_add`), and a `Ref` names an issue by `Key` or `ID` (exactly one). Keys reach backward only, except `CreateItem.MetadataRefs` (`issueops/batchapplier.go:26-52`, `:56`, `:102`, `:230`).
- Failure vocabulary is typed and wraps sentinels so `errors.Is` still matches. `ClaimConflictError` and `BlockedError` carry the observed state, and `ErrNotFound`, `ErrValidation` and `ErrNotInitialized` are aliases of `beadserrors` values (`issueops/errors.go:30-46`, `:116-125`, `:174-181`).
- `journalops` has one role with one method, `Journal.ReadEventsJournalPage(ctx, since, limit)`. `since` is exclusive, rows are seq-ascending, and the page carries the journal's `Head` read in the same transaction after the rows (`journalops/journal.go:78`, `:82-96`, `:120`).
- A checkpoint below the retained window is a typed `*TruncatedError{Since, Floor, Head}` with wire code `"events_journal_truncated"`, never an empty result. The caller decides between resuming at `Floor-1` and a rebuild (`journalops/errors.go:13`, `:34-59`).
- `journalops` imports only `context` and `fmt`, is reached by type assertion rather than an accessor, and has no prune or activation switch, because those are operator surface (`journalops/doc.go:38-59`, `journalops/journal.go:1-3`).

## 6. [[wiki/06-memoryops-and-npm-package|memoryops and npm-package]]

**In one sentence:** `memoryops` defines the contract (request/result types and a four-method `Memories` interface) for the workspace's persistent keyed-note plane behind `bd remember/recall/forget/memories`, while `npm-package` ships the `@beads/bd` wrapper that downloads and runs the native `bd` binary from Node.js environments such as Claude Code for Web.

### Key points

- `memoryops` is the "persistent memory plane": the keyed notes that `bd remember`, `bd recall`, `bd forget` and `bd memories` store and read, and that `bd prime` injects into a session (`memoryops/doc.go:1-4`).
- Memories are user data, not settings: they share the config table but live under a reserved namespace, and the merge resolver auto-resolves a config conflict with `--theirs` only when every conflicted key carries the `kv.memory.` prefix, so memories converge on pull (`memoryops/doc.go:7-15`).
- The package carries only the user key; the storage encoding (`"dolt-phantoms"` → `kv.memory.dolt-phantoms`) is spelled only by implementations, with `kvkeys` as the single source of truth for the prefix (`memoryops/doc.go:17-25`).
- `Memories` is one role with four methods (`Remember`, `Recall`, `Forget`, `List`); probe and act share one transaction, so `Remember`'s `Replaced` and `Forget`'s `Value` are observed in the same transaction as the write or delete (`memoryops/memories.go:126-155`, `memoryops/memories.go:156-198`).
- There is deliberately no `ErrNotFound`: misses are result-carried (`RecallResult.Found`, `ForgetResult.Found`) because the storage seam cannot tell an absent row from an empty-string row; only `ErrValidation` exists, as an alias of `beadserrors.ErrValidation` (`memoryops/errors.go:22`, `memoryops/errors.go:24-36`).
- The npm package `@beads/bd` (version `1.3.0` in `package.json`) exposes `bd` through `bin/bd.js`, and runs `scripts/postinstall.js` after install to fetch the native binary (`npm-package/package.json:2-3`, `npm-package/package.json:6-10`).
- `postinstall.js` maps Node platform/arch to release names, downloads `beads_{VERSION}_{platform}_{arch}.{tar.gz|zip}` from GitHub releases, extracts, deletes the archive and verifies with `bd version`; it skips download when `CI` is set (`npm-package/scripts/postinstall.js:14-54`, `:265-268`, `:289-296`, `:310-314`).
- `bin/bd.js` is a thin passthrough: it spawns the native binary with `stdio: 'inherit'` and propagates the exit code (`npm-package/bin/bd.js:36-39`, `:46-51`). Docs say wrapping the native binary was chosen over WASM (`npm-package/README.md:108-115`).

## 7. [[wiki/07-schema-and-scripts|Schema and Scripts]]

**In one sentence:** `schema/` is a small public Go wrapper that lets outside tools create or upgrade a beads database, and `scripts/` is the repository's toolbox of release, CI, migration-guard, install and reproduction scripts plus the Go tests that police them.

### Key points

- The public `schema` package re-exports only five things from the internal migration engine (`DBConn`, `SchemaSkewError`, `IsSchemaSkewError`, `LatestVersion`, `CurrentVersion`, `MigrateUpWithLock`), all as thin pass-throughs to `internal/storage/schema` (`schema/schema.go:21-48`).
- The package is marked EXPERIMENTAL and outside the compatibility promise; consumers are told to pin an exact beads version (`schema/schema.go:7-9`).
- `MigrateUpWithLock` serialises migrations across processes with a per-database Dolt/MySQL named lock, so it needs a pinned `*sql.Conn` (named locks are session-scoped) and returns how many migrations it applied (`schema/schema.go:42-48`).
- `scripts/ci/` holds the CI command wrappers that are "the source of truth for the target CI tiers"; the Make targets are only aliases (`scripts/README.md:5-14`). Broad Go test wrappers run in an isolated temp HOME/XDG/Dolt environment with `BEADS_TEST_SKIP=dolt` and cap parallelism at 4 (`scripts/README.md:27-38`).
- `scripts/check-migration-hygiene.sh` guards schema migrations against five failure classes (A–E): duplicate version numbers, nondeterministic SQL, edits to shipped migrations, missing ignored-series twins, and prepared DML (`scripts/check-migration-hygiene.sh:17-33`).
- Version checking moved to Go: `check-versions.sh` builds `./scripts/check-versions` and runs the binary so exit statuses 2 (usage), 1 (validation) and 3 (`--expect` mismatch) survive (`scripts/check-versions.sh:23-29`).
- `bump-version.sh` is deprecated and just prints a pointer to `bd mol wisp beads-release --var version=X.Y.Z` (or `update-versions.sh`) and exits 1 (`scripts/bump-version.sh:3-38`), while `release.sh` is documented as the one-command release (`scripts/README.md:96-121`).
- `scripts/conformance.sh` is the single storage-conformance entrypoint, with two tiers and a guard that fails if the top-level `TestConformance` was skipped (`scripts/conformance.sh:5-9`, `scripts/conformance.sh:16-27`).

## 8. [[wiki/08-plugins-and-release-gates|Plugins and release gates]]

**In one sentence:** This component ships Beads to AI coding tools as one shared Claude/Codex/Copilot plugin (manifests, hooks that run `bd prime`, a skill with slash commands and deep-dive resources) and keeps a written archive of per-change "release gate" verdicts that record why each change was or was not allowed to merge or ship.

### Key points

- The plugin is one package with separate manifests per tool but one skill tree: "Claude and Codex use separate manifest files, but they share the same skill tree" (`plugins/beads/README.md:3`); manifests exist for Claude, Codex and Copilot (`.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.copilot-plugin/plugin.json`, `plugins/beads/BUILD.bazel:26-31`).
- The Claude and Copilot manifests both register `SessionStart` and `PreCompact` hooks that run `bd prime`, so Beads context is reloaded at session start and before compaction (`plugins/beads/.claude-plugin/plugin.json:21-42`, `plugins/beads/.copilot-plugin/plugin.json:10-31`).
- The Codex plugin uses four native hooks (`SessionStart`, `PreCompact`, `PostCompact`, `UserPromptSubmit`), each calling `bd codex-hook <Event>`; `PostCompact` leaves a one-shot refresh marker and the next `UserPromptSubmit` injects full `bd prime` output once (`plugins/beads/.codex-plugin/hooks/hooks.json:3-47`, `plugins/beads/README.md:18-21`).
- The skill avoids duplicating CLI docs: ADR-0001 makes `bd prime` the single source of truth, cutting `SKILL.md` from 3,306 to ~500 words (`plugins/beads/skills/beads/adr/0001-bd-prime-as-source-of-truth.md:22-26,44-46`; `plugins/beads/skills/beads/CLAUDE.md:11-14`).
- The skill is a thin entry point (`SKILL.md`, 111 lines) plus 29 slash-command docs under `commands/` and 15 on-demand `resources/` guides; this is "progressive disclosure" (`plugins/beads/skills/beads/SKILL.md:1-111`, `plugins/beads/skills/beads/README.md:33-58`; counted from the chunk's file list).
- The Copilot manifest is embedded into Go via `//go:embed` and exposed as `CopilotPluginManifest()`; Bazel exports the three manifests so `//internal/versioncheck`'s `releaseSources` table can gate their versions (`plugins/beads/copilot_manifest.go:7-11`, `plugins/beads/BUILD.bazel:24-31`).
- `release-gates/` holds 31 gate documents. Each runs a fixed numbered criteria list (reviewer PASS, acceptance criteria, tests, policy/lint, no HIGH findings, clean branch, clean divergence from base, single theme) and ends in a verdict (`release-gates/be-053u-check-testing-short-round2-gate.md:12-140`, `release-gates/be-km2kg-blocked-recompute-guard-gate.md:21-33`).
- Gates refuse to count a SKIP as a PASS: `be-km2kg` leaves criterion 3 "PENDING" because the Dolt container test skipped on the gate host, citing the ruling "a SKIP is not a PASS" (`release-gates/be-km2kg-blocked-recompute-guard-gate.md:27,73,95`).

## 9. [[wiki/09-agent-and-beads-dirs|.agent and .beads working directories]]

**In one sentence:** These two directories hold agent-facing runbooks for the beads repo itself: a short workflow for resolving Dolt merge conflicts (`.agent`) and a long, gate-aware release formula (`.beads`).

### Key points

- `.agent` contains one file, a workflow whose front-matter says it explains "How to resolve merge conflicts in the beads Dolt database" (`.agent/workflows/resolve-beads-conflict.md:1-3`).
- Conflict handling relies on Dolt's built-in three-way merge, "similar to git" (`.agent/workflows/resolve-beads-conflict.md:5`); conflicts are detected with `bd doctor` and `bd dolt pull` (`:9-14`).
- Conflicts are resolved in SQL: inspect `dolt_conflicts`, then call `dolt_conflicts_resolve('--ours')` or `('--theirs')` through `bd sql` (`.agent/workflows/resolve-beads-conflict.md:22-30`), verified with `bd list --json` and published with `bd dolt push` (`:32-39`).
- A legacy path covers `.beads/issues.jsonl` conflicts: resolve by hand, then `bd import -i .beads/issues.jsonl` (`.agent/workflows/resolve-beads-conflict.md:42-51`).
- `.beads` contains one file, `formulas/beads-release.formula.toml` (901 lines), "Beads Release Formula v2 (Gate-Aware)" (`.beads/formulas/beads-release.formula.toml:1`). It uses gates for async CI waits instead of polling (`:3-5`).
- The release has four phases: Prep & Push, Gate (`await-ci`), parallel Verify (GitHub, npm, PyPI, Homebrew core), and Install (`local-install -> cleanup-stale-dolt-orphans -> release-complete`) (`.beads/formulas/beads-release.formula.toml:7-10`).
- The formula is declared `type = "workflow"`, `phase = "vapor"` (runs as a wisp), `pour = true`, `version = 1`, with one required variable `version` (`.beads/formulas/beads-release.formula.toml:49-56`).
- Steps are chained with `needs`, and the version bump is delegated to the single script `./scripts/update-versions.sh {{version}}` (`.beads/formulas/beads-release.formula.toml:341-343`, `:348`).

## 10. [[wiki/10-claude-plugin|.claude and .claude-plugin]]

**In one sentence:** The `.claude` directory configures Claude Code for working inside the beads repo (two safety hooks, a docs-writing skill, a test-running guide), and `.claude-plugin` declares a local marketplace that publishes the `beads` plugin.

### Key points

- Two `PreToolUse` hooks run on every `Bash` call: `block-gh-watch.sh` then `block-interactive-cmds.sh` (`.claude/settings.json:3-14`).
- `block-gh-watch.sh` denies `gh run watch` and `gh run list ... --watch`, because `gh run watch` polls every 3 seconds (1200 requests/hour) against a 5000/hour GitHub API limit (`.claude/hooks/block-gh-watch.sh:2-5`, `:9`).
- `block-interactive-cmds.sh` denies `cp`, `mv`, `rm` without `-f`, because macOS shells often alias them to `-i` and agents hang on the y/n prompt (`.claude/hooks/block-interactive-cmds.sh:2-9`, `:13-19`).
- Both hooks read the tool command from stdin with `jq -r '.tool_input.command'` and answer with `permissionDecision: "deny"` plus a reason telling the agent what to run instead (`block-gh-watch.sh:7`, `:10-17`; `block-interactive-cmds.sh:11`, `:20-26`).
- The `beads-docs` skill sets house rules for the Mintlify user docs under `docs/`: one canonical concept model, required terminology, prose and diagram conventions, and generated files edited only at their source (`.claude/skills/beads-docs/SKILL.md:2-16`, `:31`, `:69`, `:174`).
- Three reference files extend the skill: how to run a simplification pass, how to rename a concept, and the verification gates to run before docs work is done (`references/simplification.md:1-10`, `references/terminology.md:1-5`, `references/verification.md:1-4`).
- `.claude/test-strategy.md` tells Claude to always use `./scripts/test.sh` instead of `go test`, because compilation (180s) dominates execution (3.8s) (`.claude/test-strategy.md:6-8`, `:11-14`).
- `.claude-plugin/marketplace.json` defines `beads-marketplace` owned by Steve Yegge, with one plugin `beads` at source `./plugins/beads`, version `1.3.0` (`.claude-plugin/marketplace.json:2-14`).

## 11. [[wiki/11-docs-and-engdocs|Docs and Engdocs]]

**In one sentence:** `docs/` is the user-facing Mintlify site for the `bd` issue tracker (concepts, a generated CLI reference, integrations, recovery runbooks), and `engdocs/` holds the maintainer-facing architecture, testing, error-handling and charter documents that govern how the code is built.

### Key points

- The docs site introduces Beads as "a Dolt-powered issue tracker designed for AI-supervised coding workflows" and documents release 1.3.0 (`docs/index.md:12332-12334`).
- Dolt is the sole storage backend and source of truth. Embedded mode (`.beads/embeddeddolt/`) is the default, server mode (`.beads/dolt/`) serves multiple writers, and sync is `bd dolt push/pull` to remotes such as DoltHub, S3 or GCS (`docs/architecture/index.md:326-342`, `docs/architecture/index.md:351-355`).
- The CLI reference is auto-generated and covers "all 108 live top-level `bd` commands". It is regenerated with `./scripts/generate-cli-docs.sh` and must not be edited by hand (`docs/cli-reference/index.md:4226-4234`).
- The issue data model has five record kinds: issues, dependencies, labels, comments and events. Issue IDs are content-derived hashes such as `bd-a1b2` so concurrent writers do not collide (`docs/architecture/index.md:369-371`).
- Recovery docs are runbooks with a fixed format (Symptoms, Diagnosis, Solution of at most 5 steps, Prevention). `docs/RECOVERY.md` is kept only as a stub because released binaries print links to it (`docs/recovery/index.md:16722`, `docs/RECOVERY.md:6-22`).
- `engdocs/PROJECT_CHARTER.md` sets the product boundary. Core owns issue-tracking primitives, orchestration layers are not encoded in core, and beads must not become a storage engine (`engdocs/PROJECT_CHARTER.md:25069-25110`).
- `engdocs/TESTING.md` is "the single authority" for test commands. It prescribes the smallest useful test, the runner `./scripts/test.sh` and a 25m per-package timeout (`engdocs/TESTING.md:26207-26240`).
- `engdocs/DOC_INVENTORY.md` classifies documentation into canonical seams and requires reference docs to be either generated or carry a `Last reviewed:` marker (`engdocs/DOC_INVENTORY.md:23243-23256`).

## 12. [[wiki/12-examples-and-format|Examples and Format]]

**In one sentence:** This component ships runnable integration examples (agent loops in Bash and Python, Go library use, formula templates, workflow guides) plus the public `format` Go package that renders beads issues as text for tools that do not use the `bd` CLI.

### Key points

- The examples index lists three groups (agent integration, tools and utilities, workflow patterns) and teaches a six-step agent loop: `bd ready --json --limit 1`, `bd update <id> --claim --json`, do the work, `bd create "Found bug" --json`, `bd dep add <new-id> <parent-id> --type discovered-from`, `bd close <id> --reason "Done" --json`; "All commands support `--json`" (examples/README.md, chunk:13-63).
- `examples/bash-agent/agent.sh` implements that loop with `set -euo pipefail`, `jq`, a default of 10 iterations (`run_agent "${1:-10}"`), a 50% random chance (`RANDOM % 2`) of discovering a follow-up issue, and a Ctrl-C trap that exits 130 (chunk:209, 288, 333-342, 385-388).
- `examples/python-agent/agent.py` wraps the CLI in a `BeadsAgent` class whose `run_bd` appends `--json` and parses stdout, then runs `find_ready_work` → `claim_task` → `simulate_work` → `complete_task` per `run_once` (chunk:5735-5834).
- The Go library example opens storage with `beads.FindBeadsDir()` and `beads.OpenBestAvailable(ctx, beadsDir)` and then calls `GetReadyWork`, `CreateIssue`, `AddDependency`, `AddLabel`, `AddIssueComment`, `UpdateIssue`, `GetStatistics` and `CloseIssue` instead of spawning CLI processes (examples/library-usage/main.go, chunk:3557-3693).
- The SQLite extension example (`bd-example-extension-go`) is marked a legacy pattern: it adds `example_executions` and `example_checkpoints` tables with `ON DELETE CASCADE` foreign keys to `issues(id)`, and the README says current Dolt-backed workflows should call `bd --json` or `bd query` instead (chunk:402-404, 1066-1088).
- The starter formulas are TOML workflow templates (`feature-workflow`, `gh-issue-to-pr`, `gh-pr-review`, `release`, `quick-check`), each used either as a persistent molecule or an ephemeral wisp (examples/formulas/README.md, chunk:2036-2044).
- Six "primitives" fixtures each exercise one formula feature (`LoopSpec.count`, `LoopSpec.range`, `Step.children`, `ComposeRules.branch`, `Step.condition`, `Step.gate`), and a smoke test in `cmd/bd/formula_primitives_test.go` fails when a fixture has no registered assertion (chunk:2669-2699).
- The `format` package exposes `PrettyIssue`, `CompactIssue`, `LongIssue`, `DependencyInfo`, `StatusIcon` and `ListSummary`, so `gt` and other consumers can render issues "without depending on the bd CLI" (format/format.go, chunk:6544-6731).

## 13. [[wiki/13-devcontainer-and-githooks|.devcontainer and .githooks]]

**In one sentence:** `.devcontainer` builds a ready-to-code Go environment with `bd` built from source and hooks installed, while `.githooks` holds the repo's own git hooks: Go format/lint on commit, a release-tag version check on push, and a timeout-guarded call into `bd hooks run` for every hook.

### Key points

- The devcontainer uses the image `mcr.microsoft.com/devcontainers/go:2-1.24-bookworm`, the git feature, and the `golang.go` VS Code extension (`.devcontainer/devcontainer.json:3-15`).
- After the container is created, `postCreateCommand` runs `bash .devcontainer/setup.sh`, and the container runs as `vscode` (`.devcontainer/devcontainer.json:24,26`).
- The host `.gitconfig` is bind-mounted into `/home/vscode/.gitconfig`, so the git identity carries over (`.devcontainer/devcontainer.json:28-30`, `.devcontainer/README.md:53`).
- `setup.sh` persists `gms_pure_go` in `GOFLAGS`, sources `.buildflags`, builds `bd`, installs it to `/usr/local/bin/bd`, runs `bd init --quiet` only if `.beads/beads.db` is missing, installs git hooks, and downloads Go modules (`.devcontainer/setup.sh:4-54`).
- `.githooks/pre-commit` formats staged Go files with a `go.mod`-pinned gofmt, re-stages them, and runs golangci-lint v2.10.1 with `--fix` and `--new-from-rev=HEAD`, blocking on remaining issues (`.githooks/pre-commit:10-44`).
- `.githooks/pre-push` refuses to push a `refs/tags/v[0-9]*` tag when `scripts/check-versions.sh --expect <version>` fails; `--no-verify` bypasses it (`.githooks/pre-push:2-10,25-56`).
- All five hooks (`post-checkout`, `post-merge`, `pre-commit`, `pre-push`, `prepare-commit-msg`) end with the same "BEADS INTEGRATION v1.3.0" block. It runs `bd hooks run <hook>` with `BD_GIT_HOOK=1` and a default 300 s timeout (`BEADS_HOOK_TIMEOUT`) (`.githooks/post-checkout:2-59`, `.githooks/pre-commit:47-104`, `.githooks/pre-push:60-117`).
- The beads block treats a timeout as non-fatal (exit 124 for coreutils, 142 for perl) and also treats exit code 3 ("database not initialized") as non-fatal. Any other non-zero exit is passed through (`.githooks/post-checkout:49-57`).

## 14. [[wiki/14-test-and-tests|Test suites and test helpers (`test/` and `tests/`)]]

**In one sentence:** The `test/` and `tests/` directories hold the repo-wide guard tests and differential harnesses that check the `bd` CLI against a Dolt reference (`test/conformance`), against its own previous build (`tests/oracle-a`), and against a pinned v0.49.6 release (`tests/regression`), plus structural tests that keep docs, Dolt version pins and `TestMain` cleanup honest.

### Key points

- `test/conformance` is an end-to-end harness that runs the real `bd` binary through a declarative backend registry (`Profiles`), and every candidate backend is compared with the single `Reference` profile, `dolt-embedded` (`test/conformance/profiles.go:1-17`, `:48-55`, `:58-65`).
- The e2e corpus is a list of named `scenario` values (`name`, `steps [][]string`, `unordered`). IDs are pinned with `--id` so they match across backends, and `unordered` scenarios are sorted by id before comparison (`test/conformance/e2e_test.go:22-32`, `:37`).
- `TestExportImportRoundTripE2E` seeds a rich fixture, runs `bd export`, restores into a fresh workspace with `bd import`, and re-exports. It asserts both completeness (every token in `roundTripTokens` is present) and losslessness (canonicalised records are equal) (`test/conformance/roundtrip_test.go:64-68`, `:74-94`, `:166-192`).
- `test/docsync` keeps `docs/docs.json` navigation, published pages, links and redirects in exact correspondence. It also pins that the Dolt version is the same in the docs prose, the install snippet and the test container tag (`test/docsync/docsync_test.go:1-10`, `:208`, `:234`, `:278`, `:345`, `:400`; `test/docsync/doltpin_test.go:28-53`).
- `test/testmainconvention` parses every `_test.go` file with `go/ast`. It fails any `TestMain` that both defers `TerminateDoltContainer` and calls `os.Exit` in its own body, because `os.Exit` skips deferred calls and this leaked 101 containers over six days (`test/testmainconvention/testmain_convention_test.go:1-8`, `:111-163`).
- Oracle A (`tests/oracle-a`) builds a REFERENCE `bd` from the merge-base with `origin/main` and a CANDIDATE `bd` from the working tree. It replays curated scenarios against both and diffs exit code, stderr and JSON-aware stdout, with zero tolerated in-scope divergences (`tests/oracle-a/README.md:1-20`, `:9-11`).
- Oracle A's green result is deliberately scoped: only the `IN_SCOPE_CMDS` and `IN_SCOPE_FLAGS` surface is a gate. Tiebreak ordering, minted IDs and `BEADS_TEST_MODE=1` construction paths are explicitly ungated (`tests/oracle-a/README.md:89-123`; `tests/oracle-a/harness/src/bin/scoreboard.rs:15-40`).
- `tests/regression` runs differential tests between a pinned baseline `bd` (`v0.49.6`, from `BASELINE_VERSION`) and a candidate built from the current worktree, each in isolated workspaces, against an isolated Dolt test container (`tests/regression/BASELINE_VERSION:1`; `tests/regression/regression_test.go:1-11`, `:52-110`).

## 15. [[wiki/15-third-party-and-tools|Third-party patches and build tools]]

**In one sentence:** `third_party/` patches four Dolt-related Go modules so they build under Bazel bzlmod and CGO-off, while `tools/` holds the Bazel test-harness helpers (hermetic Dolt, test environment, shard and equivalence checks, critical-path budget) and the `docsmint` CLI-docs post-processor.

### Key points

- Four patches replace WORKSPACE-era BUILD files of dolt dependencies that do not resolve under bzlmod + gazelle; three are adapted from the gascity project, and `gozstd_nocgo.patch` is beads' own (`third_party/patches/BUILD.bazel:9-21`, chunk lines 9-21).
- `gozstd_nocgo.patch` adds `!cgo` stubs whose package `init` panics, so a pure binary that links gozstd fails at startup instead of silently working (`third_party/patches/gozstd_nocgo.patch:237-252`, chunk lines 237-252).
- `tools/bazel/dolt.bzl` pins `DOLT_VERSION = "2.2.0"` with per-platform sha256 digests, and must equal `scripts/ci/install-dolt.sh` and the dolt-sql-server image in `internal/testutil/testdoltcommon.go` (`tools/bazel/dolt.bzl:852-878`, chunk lines 852-878).
- `tools/bazel/test_env.sh` wraps every `bazel test` action in a private HOME/XDG/Dolt/gitconfig under a fresh `mktemp` dir, puts the pinned dolt first on PATH, and reaps leftover processes on exit (`tools/bazel/test_env.sh:1791-1935`, chunk lines 1791-1935).
- `equivalence.py` fails when `bazel test --config=ci` runs a different set of Go tests than `go test`; `equivalence_allowlist.txt` lists the accepted divergences and `run_allowlisted_go_tests.py` runs those under `go test` (`tools/bazel/equivalence.py:970-1028`, `tools/bazel/equivalence_allowlist.txt:1233-1245`, `tools/bazel/run_allowlisted_go_tests.py:1594-1613`, chunk lines as given).
- `check_testcases.py` and `check_shard_coverage.py` read the Bazel build-event JSON (BEP) to fail when a test or shard ran no Go tests, or ran a different set than its shard script lists (`tools/bazel/check_testcases.py:575-598`, `tools/bazel/check_shard_coverage.py:401-426`).
- `critpath.py` reports the critical path of a `bazel --profile` JSON and can enforce a CI time budget; `DECISION_GAP_PCT = 15.0` decides between "attack the chain" and "scheduling gap" (`tools/bazel/critpath.py:673-701,710`, chunk lines as given).
- `tools/docsmint` turns bd's vendor-neutral CLI Markdown from `build/cli-docs/` into Mintlify pages in `docs/cli-reference` and splices the "CLI Reference" pages array in `docs/docs.json` (`tools/docsmint/main.go:3002-3011`, `tools/docsmint/docsmint.go:1995-2000`).

## 16. [[wiki/16-winget-and-top-level-files|winget and top-level files]]

**In one sentence:** This component is the packaging and repository-root layer of beads: winget manifests that install the `bd` CLI on Windows, build and release configuration (Go flags, GoReleaser, Bazel, Nix), agent and maintainer docs, and the root `beads` Go package that exposes a small public API (including claim-conflict parsing).

### Key points

- Beads ships to Windows through two winget package ids: `GasTownHall.Beads` (current, v1.x) and `SteveYegge.beads` (legacy 0.30.x era) (`winget/README.md:7-10`).
- Both installer manifests must set `PortableCommandAlias: bd` under `NestedInstallerFiles`, because that creates `%LOCALAPPDATA%\Microsoft\WinGet\Links\bd.exe`; `Commands: [bd]` is search metadata only (`winget/README.md:12-19`, `winget/GasTownHall.Beads.installer.yaml:6-9,15-17`).
- The repo carries only an installer manifest for `GasTownHall.Beads`, so it must be published with `wingetcreate update`, while `SteveYegge.beads` has a full three-file set that is hand-copied (`winget/README.md:27-39`).
- Every Go build uses the `gms_pure_go` tag so go-mysql-server uses stdlib regex instead of ICU. `.buildflags` exports it as `BEADS_BUILD_TAGS` and appends it to `GOFLAGS`. `.goreleaser.yml`, `default.nix` and `MODULE.bazel` apply it too (`.buildflags:5-8,18-23`, `.goreleaser.yml:15-27`, `default.nix:15`, `MODULE.bazel:29-35`).
- Releases are built by GoReleaser: Linux amd64/arm64 builds use `CGO_ENABLED=1` plus a post-build `verify-cgo.sh`; Android arm64 uses `CGO_ENABLED=0`; Windows and FreeBSD have their own build ids. macOS builds come from a dedicated CI job (`.goreleaser.yml:15-81,106-132`).
- Bazel is configured side-by-side with Go (Bzlmod only, version pinned to `9.2.0`). `.bazelrc` mirrors the CI test lanes (PR core, docker, embedded-Dolt, dolt-server) (`.bazelrc:1-4`, `.bazelversion:1`, `MODULE.bazel:1-12`).
- The root package `beads` is a "minimal public API" for Go extensions; it aliases internal types such as `Storage`, `OpenOptions` and `Transaction` (`beads.go:1-8,38-52,104`).
- `claim.go` recovers claim-conflict details (current assignee or status) from claim errors via `ParseClaimConflict`, using a string-coupled shim (`claim.go:5-22,52-62`).
- `CLAUDE.md` is deliberately a short pointer to `AGENTS.md`, `AGENT_INSTRUCTIONS.md` and others, telling agents to run `bd prime` and use `bd dolt push` / `bd dolt pull` (`CLAUDE.md:1-24`).

## The system in five moves

1. Beads gives coding agents persistent memory as a dependency-aware graph issue tracker on Dolt, replacing markdown plans with a create → ready → claim → close loop that syncs through Dolt push/pull ([[wiki/01-overview|1]]).
2. A public `backend` package with a conformance suite, role-based `issueops`, `journalops` and `memoryops` contracts, and a shared error vocabulary define what any storage backend must do ([[wiki/02-backend|2]], [[wiki/03-cmd-cli|3]], [[wiki/05-issueops-and-journalops|5]], [[wiki/06-memoryops-and-npm-package|6]]).
3. The cobra-based `bd` CLI and the large `internal/` tree turn user commands into store operations, with tracker adapters, an HTTP API, Dolt server management and agent integrations ([[wiki/03-cmd-cli|3]], [[wiki/04-internal-and-integrations|4]]).
4. A schema wrapper, npm package, winget manifests and build configuration (Go, GoReleaser, Bazel, Nix) ship the tool to every platform ([[wiki/07-schema-and-scripts|7]], [[wiki/15-third-party-and-tools|15]], [[wiki/16-winget-and-top-level-files|16]]).
5. A shared Claude/Codex/Copilot plugin, hooks that run `bd prime`, and agent runbooks bring Beads into AI coding tools ([[wiki/08-plugins-and-release-gates|8]], [[wiki/09-agent-and-beads-dirs|9]], [[wiki/10-claude-plugin|10]]).
6. Docs, examples and a devcontainer teach users and contributors how to work with it ([[wiki/11-docs-and-engdocs|11]], [[wiki/12-examples-and-format|12]], [[wiki/13-devcontainer-and-githooks|13]]).
7. Differential tests against a Dolt reference, the previous build and a pinned release, plus written release gates, keep all of it safe to change ([[wiki/14-test-and-tests|14]], [[wiki/08-plugins-and-release-gates|8]]).
