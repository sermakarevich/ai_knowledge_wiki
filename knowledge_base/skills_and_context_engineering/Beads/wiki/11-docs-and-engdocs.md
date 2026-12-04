> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs and Engdocs

**In one sentence:** `docs/` is the user-facing Mintlify site for the `bd` issue tracker (concepts, a generated CLI reference, integrations, recovery runbooks), and `engdocs/` holds the maintainer-facing architecture, testing, error-handling and charter documents that govern how the code is built.

> Citation note: line numbers are lines of the chunk file `chunks/07-docs-and-engdocs.md` (the component's source dump), written `path:line`. The dump holds 183 `docs` files (`chunks/07-docs-and-engdocs.md:5`) plus the `engdocs` component starting at line 21151. Many files were cut by the dump; see "Truncated files".

## Key points

- The docs site introduces Beads as "a Dolt-powered issue tracker designed for AI-supervised coding workflows" and documents release 1.3.0 (`docs/index.md:12332-12334`).
- Dolt is the sole storage backend and source of truth. Embedded mode (`.beads/embeddeddolt/`) is the default, server mode (`.beads/dolt/`) serves multiple writers, and sync is `bd dolt push/pull` to remotes such as DoltHub, S3 or GCS (`docs/architecture/index.md:326-342`, `docs/architecture/index.md:351-355`).
- The CLI reference is auto-generated and covers "all 108 live top-level `bd` commands". It is regenerated with `./scripts/generate-cli-docs.sh` and must not be edited by hand (`docs/cli-reference/index.md:4226-4234`).
- The issue data model has five record kinds: issues, dependencies, labels, comments and events. Issue IDs are content-derived hashes such as `bd-a1b2` so concurrent writers do not collide (`docs/architecture/index.md:369-371`).
- Recovery docs are runbooks with a fixed format (Symptoms, Diagnosis, Solution of at most 5 steps, Prevention). `docs/RECOVERY.md` is kept only as a stub because released binaries print links to it (`docs/recovery/index.md:16722`, `docs/RECOVERY.md:6-22`).
- `engdocs/PROJECT_CHARTER.md` sets the product boundary. Core owns issue-tracking primitives, orchestration layers are not encoded in core, and beads must not become a storage engine (`engdocs/PROJECT_CHARTER.md:25069-25110`).
- `engdocs/TESTING.md` is "the single authority" for test commands. It prescribes the smallest useful test, the runner `./scripts/test.sh` and a 25m per-package timeout (`engdocs/TESTING.md:26207-26240`).
- `engdocs/DOC_INVENTORY.md` classifies documentation into canonical seams and requires reference docs to be either generated or carry a `Last reviewed:` marker (`engdocs/DOC_INVENTORY.md:23243-23256`).

---

## docs/ — user documentation site

### Site configuration
`docs/docs.json` is a Mintlify config: `"$schema": "https://mintlify.com/docs.json"`, `"theme": "linden"`, `"name": "Beads Documentation"`, with a navbar linking GitHub and `https://www.npmjs.com/package/@beads/bd`, and a `redirects` array (e.g. `/QUICKSTART` → `/getting-started/quickstart`) (`docs/docs.json:10299-10330`). The file is 458 lines; the dump cuts it after the early part (`:10737`).

`docs/cli-docs.pin` (13 lines) is also in the dump (`:575`); its content was truncated and is not described here.

### Introduction and quick start
The index page lists five reasons for Beads (hash IDs, Dolt storage, `bd ready`, formulas, multi-agent coordination) (`docs/index.md:12338-12344`) and the quick start (`docs/index.md:12348-12364`):

```bash
brew install beads
cd your-project
bd init --quiet
bd create "Set up database" -p 1 -t task
bd ready
```

Agent usage: always pass `--json`, and record discovered work with `--deps discovered-from:bd-100` (`docs/index.md:12383-12394`).

| Concept | Description (`docs/index.md:12370-12377`) |
|---|---|
| Beads (issues) | Work items with priorities, types, labels, dependencies |
| Dependencies | `blocks`, `parent-child`, `discovered-from`, `related` |
| Sync | Dolt push/pull over your git remote, no server to run |
| Formulas | Declarative workflow templates (TOML or JSON) |
| Molecules | Work graphs instantiated from formulas |
| Gates | Async coordination primitives (human, timer, GitHub) |

### Architecture pages (`docs/architecture/`)
`index.md` describes embedded vs server mode and the write path (`bd create` → Dolt updated → auto-committed) and read path (`bd list` → Dolt SQL query) (`docs/architecture/index.md:407-419`). Its issue schema table gives these fields (`:377-397`):

| Field | Type / note |
|---|---|
| `id` | hash ID, e.g. `bd-a1b2` |
| `status` | `open`, `in_progress`, `blocked`, `deferred`, `closed`, `pinned`, `hooked` (extendable via `status.custom`) |
| `priority` | int 0–4, 0 = critical, 4 = backlog |
| `issue_type` | `bug`, `feature`, `task`, `epic`, `chore`, `decision`, `message`, `molecule`, `gate`, `spike`, `story`, `milestone` (default `task`) |
| `metadata` | JSON extension data |

Internal fields `content_hash` (SHA-256), `source_repo` and `id_prefix` never appear in exports (`:401`). `dolt.md` (928 lines) covers why Dolt, installation for server mode, migration from SQLite, embedded vs server mode, and multi-machine sync (`docs/architecture/dolt.md:24-44`, `:144-194`, `:434-483`).

### CLI reference (`docs/cli-reference/`)
One generated page per command, from `admin.md` to `worktree.md` (`docs/cli-reference/admin.md:592` … `docs/cli-reference/worktree.md:8071`). `mol.md` (611 lines) and `config.md` (241 lines) are the largest (`:5580`, `:1615`). The index states "Generated from `bd help --docs-root`" (`docs/cli-reference/index.md:4228`).

### Core concepts, workflows, multi-agent
- `docs/core-concepts/`: `adaptive-ids.md`, `dependencies.md`, `graph-links.md` (`replies-to`, `relates-to`, `duplicates`, `supersedes`), `hash-ids.md`, `issues.md`, `labels.md`, `metadata.md`, `sync-concepts.md` (`:8260-10220`; sections at `docs/core-concepts/graph-links.md:8833-8940`).
- `docs/workflows/`: `formulas.md` (TOML example with `formula`, `version`, `type`, `[vars.feature_name]`, `[[steps]]`; `docs/workflows/formulas.md:20104-20120`), `gates.md`, `molecules.md`, `todo.md`, `wisps.md`.
- `docs/multi-agent/`: `bucket-federation.md`, `coordination.md`, `federation.md`, `multi-repo-migration.md`, `routing.md` (`:14677-16003`).

### Getting started, integrations, reference
- `docs/getting-started/`: `ide-setup.md`, `installation.md` (Homebrew, Mise, install script, comparison table at `:11045-11100`), `quickstart.md`, `sync-setup.md`, `upgrading.md` (includes "Upgrading to 1.3.0", `:12149`).
- `docs/integrations/`: aider, azure-devops, claude-code-plugin, claude-code, codex, cody, copilot-cli, cursor, factory, gemini, github-copilot, junie, kilocode, kiro, mcp-server, mux, opencode, windsurf (`:12420-14653`).
- `docs/reference/`: advanced, antivirus, configuration, events-journal, faq, git-integration, json-schema, observability, protected-branches, troubleshooting, worktrees (`:17402-19896`). The JSON schema page describes an envelope `{"schema_version": 1, "data": [...], "pagination": {"returned": 10, "total": 42, "truncated": true}}` (`docs/reference/json-schema.md:18917`).

### Recovery (`docs/recovery/`)
The overview table maps symptoms to runbooks: schema version mismatch, init safety refusals (pattern codes like `pk-fork-refused`), database corruption, merge conflicts, circular dependencies, sync failures, history bloat, uninstalling (`docs/recovery/index.md:16726-16735`). Quick diagnostics are `bd status`, `bd doctor`, `bd blocked` (`:16741-16750`).

---

## engdocs/ — maintainer documentation

### Orientation for agents
`engdocs/CLAUDE.md` describes a three-layer design: Storage (`internal/storage/`), Database Runtime (`internal/storage/embeddeddolt/`, `internal/doltserver/`, `internal/storage/db/`) and CLI (`cmd/bd/`, Cobra, one file per command, `--json` everywhere) (`engdocs/CLAUDE.md:22566-22582`). It forbids `go build -o bd` / `go install` and requires `make install` (`:22621-22622`).

### Charter and documentation policy
- Charter: core scope list (`PROJECT_CHARTER.md:25071-25079`), an orchestration boundary where orchestration needs go to issue metadata first (`:25087-25100`), and a storage boundary: avoid "beads-side flocks, engine introspection, storage-specific retry loops" (`:25102-25110`).
- `DOC_INVENTORY.md` canonical seams table: Architecture, Behaviour/reference, User-facing workflow, Maintainer/operator, Historical/staged (`:23250-23256`). Freshness table ties docs to code, e.g. `reference/configuration.md` to `cmd/bd/main.go`, `cmd/bd/config.go`, `internal/configfile/` (`:23264`).
- `ATTRIBUTION.md`: the 3-way merge engine `internal/merge/` was removed; merges are now Dolt's cell-level merge (`:21403-21404`).

### Error handling (`ERROR_HANDLING.md`)
Defines three patterns. Pattern A returns a fatal error through `RunE`:

```go
if err := store.CreateIssue(ctx, issue, actor); err != nil {
    return HandleError("%v", err)
}
```

Rationale: `os.Exit` skips deferred functions and the metrics flush, so a `HandleError*` value returns a sentinel `*exitError` that `main()` maps to exit code 1; commands must set `SilenceUsage: true` and `SilenceErrors: true` (`engdocs/ERROR_HANDLING.md:23378-23408`). Patterns B and C were cut (`:23720`).

### Internals and extension contracts
- `INTERNALS.md`: auto-flush race (issue bd-52) fixed by an event-driven `FlushManager` with a single-owner pattern; shared state was `isDirty`, `needsFullExport`, `flushTimer`, `storeActive` (`engdocs/INTERNALS.md:24391-24416`).
- `EXTENDING.md`: with `IssueFilter.Lite == true`, `store.SearchIssues` omits `description`, `design`, `acceptance_criteria`, `notes`, `waiters`, `payload`. Callers MUST NOT read them, MAY read other fields, and MUST use `issue.IsLitePartial` to detect lite records. `store.GetIssue(ctx, id)` always returns the full row (`engdocs/EXTENDING.md:23966-23994`).

### Testing (`TESTING.md`)

| Need | Run |
|---|---|
| Docs-only validation | `git diff --check`, `go test -tags=gms_pure_go ./test/docsync`, `./scripts/check-doc-freshness.sh` |
| Focused loop | `./scripts/test.sh -run '^TestExactName$' ./path/to/package/...` |
| Affected package | `./scripts/test.sh ./path/to/package/...` |
| Final Go baseline | `make test` |
| CI wrappers | `make ci-pr-core`, `make ci-pr-policy`, `make ci-pr-lint` |
| Hook shims | `nix flake check -L` |

(`engdocs/TESTING.md:26222-26229`). Env knobs: `TEST_TIMEOUT=30m`, `TEST_VERBOSE=1`, `TEST_RUN` (`:26243-26245`).

### Other engdocs present
Files in the dump, not read in detail: `ADDING_AN_ISSUEOPS_ROLE.md`, `AGENT_SIGNING.md`, `BDP_*` graph plan/architecture/spec, `CI_CLEANUP_PLAN.md`, `CI_REQUIRED_CHECK_TOPOLOGY.md`, `CI_TEST_SURFACE_AUDIT.md`, `COLLISION_MATH.md`, `COMPLEXITY_TRACKING.md`, `CONTRIBUTOR_NAMESPACE_ISOLATION.md`, `EXCLUSIVE_LOCK.md`, `ICU-POLICY.md`, `INTEGRATION_CHARTER.md`, `LINTING.md`, `PERFORMANCE_TESTING.md`, `RELEASE-STABILITY-GATE.md`, `REPO_CONTEXT.md`, `RULES_AUDIT_DESIGN.md`, `SERVE_RUNBOOK.md`, `UI_PHILOSOPHY.md`, `complexity-baseline.txt`, `design/` (dolt-concurrency, kv-store, otel, ownership-handoff-contract, external-capability-dependencies), `messaging.md`, and `staged-for-removal/` (resolved audits and stale docs, per `DOC_INVENTORY.md:23256`) (`engdocs/…:21154-31622`).

### Truncated files
The dump marks `... (truncated, N more characters)` for these files (marker line in parentheses): docs/architecture/dolt.md (311), architecture/index.md (572), cli-reference/mol.md (5937), community-tools.md (8257), core-concepts/labels.md (10122), docs.json (10737), getting-started/ide-setup.md (11001), installation.md (11317), upgrading.md (12321), multi-agent/federation.md (15446), multi-repo-migration.md (16000), recovery/init-safety.md (17080), reference/configuration.md (18050), events-journal.md (18278), faq.md (18505), troubleshooting.md (19893); engdocs ADDING_AN_ISSUEOPS_ROLE (21354), BDP_BEAD_GRAPH_PLAN (21562), BDP_GRAPH_ARCHITECTURE (21694), BDP_GRAPH_CLI_AND_STORAGE_SPEC (21869), CI_CLEANUP_PLAN (22127), CI_REQUIRED_CHECK_TOPOLOGY (22332), CI_TEST_SURFACE_AUDIT (22548), CONTRIBUTOR_NAMESPACE_ISOLATION (23227), DOC_INVENTORY (23357), ERROR_HANDLING (23720), INTERNALS (24657), RULES_AUDIT_DESIGN (25900), SERVE_RUNBOOK (26199), TESTING (26424), design/dolt-concurrency (28104), design/otel/otel-architecture (28640), otel-data-model (28968), staged-for-removal/DOLT-BACKEND (29608), GETTING_STARTED_ANALYSIS (29910), dev-notes/ERROR_HANDLING_AUDIT (30939). Markers at 27789 and 28104 also cut engdocs content near `complexity-baseline.txt` and `design/`. This page is based on a sample of the chunk (about 1.1 MB), not every file.

**Covers:** `docs/` (183 files: RECOVERY.md, architecture/, cli-reference/, core-concepts/, getting-started/, integrations/, multi-agent/, recovery/, reference/, workflows/, docs.json, index.md) and `engdocs/` (top-level docs, design/, staged-for-removal/).
