---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: steveyegge/beads

### Q1. What problem does Beads solve for coding agents, and what is the core workflow loop?

> [!tip]- Answer
> Beads gives agents persistent, structured memory as a dependency-aware graph instead of messy markdown plans. The loop is `bd create` → dependency graph → `bd ready` → `bd update --claim` → `bd close`, and closing releases blockers back to `ready`. See [[wiki/01-overview|Overview]].

### Q2. What are the two Dolt storage modes, and which file is only an export rather than the source of truth?

> [!tip]- Answer
> Embedded mode (default, `.beads/embeddeddolt/`, single writer) and server mode (`bd init --server`, `.beads/dolt/`, multiple writers). `.beads/issues.jsonl` is only an export, not a backup. Sync happens through `bd dolt push` / `pull`. See [[wiki/01-overview|Overview]].

### Q3. How does an out-of-tree Go module add a storage backend, and why is the `backend` package marked EXPERIMENTAL?

> [!tip]- Answer
> It calls `backend.Register("name", backend.Backend{Open, OpenReadOnly})`; the name `"dolt"` is reserved and bad registrations panic. The package is only aliases over internal types, so adding a required method to the engine interface breaks external backends. Users should pin an exact beads version and re-run conformance on each bump. See [[wiki/02-backend|Backend and .github CI]].

### Q4. Why does `beadserrors` exist, and what does "four doorplates on one value" mean?

> [!tip]- Answer
> It lets leaf packages such as `memoryops` classify errors without importing `issueops`; it is stdlib-only. Packages re-export the same error value as aliases (`issueops.ErrValidation`, `storage.ErrValidation`, `backend.ErrValidation`, `memoryops.ErrValidation`), so one `errors.Is` check matches all of them. See [[wiki/03-cmd-cli|beadserrors and cmd]].

### Q5. Why does the beads-mcp server use lazy tool discovery, and when is it recommended over the CLI?

> [!tip]- Answer
> MCP tool schemas cost about 10-50k tokens versus 1-2k for the CLI + hooks route, so beads-mcp is recommended only for MCP-only environments like Claude Desktop. It cuts context with `discover_tools()` / `get_tool_info()`, a smaller `IssueMinimal` model and compaction above 20 issues. See [[wiki/04-internal-and-integrations|Integrations and Internal Packages]].

### Q6. How does a `Claimer` claim work, and what happens on a re-claim or a conflicting claim?

> [!tip]- Answer
> A claim is one atomic compare-and-set that sets Assignee to Actor and Status to `StatusInProgress`. A re-claim by the same actor is an idempotent success with `Changed` false. A foreign holder or ineligible status is refused with `ErrAlreadyClaimed` or `ErrNotClaimable`. See [[wiki/05-issueops-and-journalops|issueops and journalops]].

### Q7. Why does `memoryops` have no `ErrNotFound`, and how are memories merged on pull?

> [!tip]- Answer
> The storage seam cannot tell an absent row from an empty-string row, so misses are result-carried (`RecallResult.Found`, `ForgetResult.Found`). Memories live in the config table under the `kv.memory.` prefix, and the merge resolver auto-resolves with `--theirs` only when every conflicted key has that prefix. See [[wiki/06-memoryops-and-npm-package|memoryops and npm-package]].

### Q8. What does the `@beads/bd` npm package do at install time, and when does it skip the download?

> [!tip]- Answer
> `postinstall.js` maps Node platform/arch to a release name, downloads the matching archive from GitHub releases, extracts it and verifies with `bd version`. It skips the download when `CI` is set. `bin/bd.js` then just spawns the native binary with inherited stdio. See [[wiki/06-memoryops-and-npm-package|memoryops and npm-package]].

### Q9. Which failure classes does `check-migration-hygiene.sh` guard against, and what does the public `schema` package's `MigrateUpWithLock` need?

> [!tip]- Answer
> It guards five classes (A–E): duplicate version numbers, nondeterministic SQL, edits to shipped migrations, missing ignored-series twins, and prepared DML. `MigrateUpWithLock` uses a per-database named lock, so it needs a pinned `*sql.Conn` because named locks are session-scoped. See [[wiki/07-schema-and-scripts|Schema and Scripts]].

### Q10. How do the Codex plugin hooks differ from the Claude/Copilot hooks, and why is the skill so small?

> [!tip]- Answer
> Claude and Copilot register `SessionStart` and `PreCompact` hooks that run `bd prime`. Codex uses four hooks (adding `PostCompact` and `UserPromptSubmit`), where `PostCompact` leaves a marker so the next prompt injects full `bd prime` once. ADR-0001 made `bd prime` the single source of truth, cutting `SKILL.md` from 3,306 to ~500 words. See [[wiki/08-plugins-and-release-gates|Plugins and release gates]].

### Q11. How are Dolt merge conflicts resolved per the `.agent` workflow, and what are the four phases of the release formula in `.beads`?

> [!tip]- Answer
> Detect with `bd doctor` / `bd dolt pull`, inspect `dolt_conflicts`, resolve with `dolt_conflicts_resolve('--ours'|'--theirs')` via `bd sql`, verify, then `bd dolt push`. The release formula runs Prep & Push, Gate (`await-ci`), parallel Verify (GitHub, npm, PyPI, Homebrew) and Install. See [[wiki/09-agent-and-beads-dirs|.agent and .beads working directories]].

### Q12. Why do the `.claude` hooks block `gh run watch` and `cp`/`mv`/`rm` without `-f`?

> [!tip]- Answer
> `gh run watch` polls every 3 seconds (1200 requests/hour) against a 5000/hour API limit. macOS shells often alias `cp`, `mv` and `rm` to `-i`, so agents hang on the y/n prompt. Both hooks answer with `permissionDecision: "deny"` plus a reason saying what to run instead. See [[wiki/10-claude-plugin|.claude and .claude-plugin]].

### Q13. Which docs are generated and must not be hand-edited, and what limits does the project charter put on Beads?

> [!tip]- Answer
> The CLI reference (108 top-level commands) is generated with `./scripts/generate-cli-docs.sh`. The charter says core owns issue-tracking primitives, orchestration layers are not encoded in core, and beads must not become a storage engine. See [[wiki/11-docs-and-engdocs|Docs and Engdocs]].

### Q14. What six steps does the examples' agent loop teach, and why is the SQLite extension example called legacy?

> [!tip]- Answer
> `bd ready --json --limit 1`, `bd update <id> --claim`, do the work, `bd create` for found bugs, `bd dep add ... --type discovered-from`, `bd close --reason`. The SQLite extension adds its own tables, but current Dolt-backed workflows should call `bd --json` or `bd query` instead. See [[wiki/12-examples-and-format|Examples and Format]].

### Q15. What happens when a timeout or exit code 3 occurs in the beads git-hook block, and what does the `pre-push` hook check?

> [!tip]- Answer
> The block treats a timeout (exit 124 coreutils, 142 perl; default 300 s) and exit 3 ("database not initialized") as non-fatal; other non-zero codes pass through. `pre-push` refuses a `v*` tag when `scripts/check-versions.sh --expect <version>` fails. See [[wiki/13-devcontainer-and-githooks|.devcontainer and .githooks]].

### Q16. Why did the `testmainconvention` test get written, and how does Oracle A decide pass or fail?

> [!tip]- Answer
> A `TestMain` that defers `TerminateDoltContainer` and calls `os.Exit` skips the deferred cleanup, which leaked 101 containers over six days. Oracle A builds a REFERENCE `bd` from the merge-base and a CANDIDATE from the working tree, replays scenarios on both, and diffs exit code, stderr and stdout, tolerating zero in-scope divergences. See [[wiki/14-test-and-tests|Test suites and test helpers]].

### Q17. What do `equivalence.py` and `gozstd_nocgo.patch` each protect against?

> [!tip]- Answer
> `equivalence.py` fails when `bazel test --config=ci` runs a different set of Go tests than `go test`. `gozstd_nocgo.patch` adds `!cgo` stubs whose `init` panics, so a pure binary linking gozstd fails at startup instead of silently misbehaving. See [[wiki/15-third-party-and-tools|Third-party patches and build tools]].

### Q18. Why must winget installer manifests set `PortableCommandAlias: bd`, and what does the `gms_pure_go` tag do?

> [!tip]- Answer
> `PortableCommandAlias` under `NestedInstallerFiles` creates the `bd.exe` link in WinGet's Links folder; `Commands: [bd]` is only search metadata. The `gms_pure_go` tag makes go-mysql-server use stdlib regex instead of ICU, and every build path applies it. See [[wiki/16-winget-and-top-level-files|winget and top-level files]].

### Q19. Evaluation: Beads splits every capability into its own small role interface and keeps several packages stdlib-only and EXPERIMENTAL. Would you recommend building a third-party storage backend against it today? Justify.

> [!tip]- Answer
> Only with caution. The role-per-capability design and the conformance suite make a backend testable and avoid breaking changes from appended methods. But the surface is EXPERIMENTAL and the conformance suite covers only part of the core Storage surface; the rest relies on `ErrUnsupported`. Pin an exact beads version, re-run conformance on every bump, and expect upstream churn. See [[wiki/02-backend|Backend and .github CI]] and [[wiki/05-issueops-and-journalops|issueops and journalops]].
