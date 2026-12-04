> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .agent and .beads working directories

**In one sentence:** These two directories hold agent-facing runbooks for the beads repo itself: a short workflow for resolving Dolt merge conflicts (`.agent`) and a long, gate-aware release formula (`.beads`).

## Key points
- `.agent` contains one file, a workflow whose front-matter says it explains "How to resolve merge conflicts in the beads Dolt database" (`.agent/workflows/resolve-beads-conflict.md:1-3`).
- Conflict handling relies on Dolt's built-in three-way merge, "similar to git" (`.agent/workflows/resolve-beads-conflict.md:5`); conflicts are detected with `bd doctor` and `bd dolt pull` (`:9-14`).
- Conflicts are resolved in SQL: inspect `dolt_conflicts`, then call `dolt_conflicts_resolve('--ours')` or `('--theirs')` through `bd sql` (`.agent/workflows/resolve-beads-conflict.md:22-30`), verified with `bd list --json` and published with `bd dolt push` (`:32-39`).
- A legacy path covers `.beads/issues.jsonl` conflicts: resolve by hand, then `bd import -i .beads/issues.jsonl` (`.agent/workflows/resolve-beads-conflict.md:42-51`).
- `.beads` contains one file, `formulas/beads-release.formula.toml` (901 lines), "Beads Release Formula v2 (Gate-Aware)" (`.beads/formulas/beads-release.formula.toml:1`). It uses gates for async CI waits instead of polling (`:3-5`).
- The release has four phases: Prep & Push, Gate (`await-ci`), parallel Verify (GitHub, npm, PyPI, Homebrew core), and Install (`local-install -> cleanup-stale-dolt-orphans -> release-complete`) (`.beads/formulas/beads-release.formula.toml:7-10`).
- The formula is declared `type = "workflow"`, `phase = "vapor"` (runs as a wisp), `pour = true`, `version = 1`, with one required variable `version` (`.beads/formulas/beads-release.formula.toml:49-56`).
- Steps are chained with `needs`, and the version bump is delegated to the single script `./scripts/update-versions.sh {{version}}` (`.beads/formulas/beads-release.formula.toml:341-343`, `:348`).

---

## .agent/workflows/resolve-beads-conflict.md (52 lines)

Front-matter (`:1-3`):

```
---
description: How to resolve merge conflicts in the beads Dolt database
---
```

| Step | Heading (line) | Commands |
|---|---|---|
| 1 | Check for Conflicts (`:9`) | `bd doctor`, `bd dolt pull` |
| 2 | Resolve Conflicts (`:18`) | `bd sql "SELECT * FROM dolt_conflicts"`, `bd sql "CALL dolt_conflicts_resolve('--ours')"` or `'--theirs'` |
| 3 | Verify and Complete (`:32`) | `bd list --json \| head`, `bd dolt push` |
| Legacy | JSONL Merge Conflicts (`:42`) | `bd import -i .beads/issues.jsonl`, `git add .beads/issues.jsonl`, `git merge --continue` |

If `bd dolt pull` reports conflicts, "Dolt will list the conflicting tables and rows" (`:16`). Verbatim resolution block (`:22-30`):

```bash
# View conflicts
bd sql "SELECT * FROM dolt_conflicts"

# Resolve by accepting ours or theirs
bd sql "CALL dolt_conflicts_resolve('--ours')"
# OR
bd sql "CALL dolt_conflicts_resolve('--theirs')"
```

## .beads/formulas/beads-release.formula.toml (901 lines)

### Header and metadata (`:1-56`)

```toml
formula = "beads-release"
...
type = "workflow"
phase = "vapor"  # Ensures this runs as a wisp - bd pour will warn, gt sling --formula creates wisp
pour = true      # Materialize release steps for checkpoint/resume visibility
version = 1

[vars.version]
description = "The semantic version to release (e.g., 0.44.0)"
required = true
```

Usage given in the description (`:27-37`): `bd mol wisp create beads-release --var version=0.44.0`, or `gt sling beads/polecats/p1 --formula beads-release --var version=0.44.0`. The polecat completes Phase 1 and signals phase-complete; the gate blocks until `release.yml` finishes; a new or the same polecat resumes for Phases 2-3 (`:46-48`).

### Steps present in the chunk (Phase 1: Prep & Push)

| Step id | Needs | What it does | Lines |
|---|---|---|---|
| `preflight-worktree` | none | Checks `git rev-parse --show-toplevel`, `git remote get-url origin`, `git worktree list`; release from the main worktree | `:62-91` |
| `preflight-git` | `preflight-worktree` | `git status --short`; auto-stashes `.beads/ .claude/ *.local* .env*` via `git stash push`, later `git stash pop` | `:93-128` |
| `preflight-pull` | `preflight-git` | Pins `REL_BRANCH`, `git fetch origin`, `git pull --rebase`; all `origin/...` means the release branch `release/x.y.z`, never `main` | `:130-187` |
| `detect-half-done-release` | `preflight-pull` | Compares last tag, `cmd/bd/version.go`, CHANGELOG, `npm-package/package.json` | `:189-237` |
| `review-changes` | `detect-half-done-release` | `git log $(git describe --tags --abbrev=0)..HEAD --oneline` | `:239-255` |
| `verify-changelog-complete` | `review-changes` | Counts commits since last tag and cross-checks `[Unreleased]` | `:257-299` |
| `update-changelog` | `verify-changelog-complete` | Writes `[Unreleased]` in Keep a Changelog format (Added/Changed/Fixed/Documentation) | `:301-317` |
| `update-info-go` | `update-changelog` | Adds a `versionChanges` entry in `cmd/bd/info.go`, powering `bd info --whats-new` | `:319-339` |
| `bump-versions` | `update-info-go` | Runs `./scripts/update-versions.sh {{version}}` | `:341-398` |
| `update-vendorhash` | `bump-versions` | "Update Nix vendorHash if needed"; cut off (see below) | `:400-404` |

Release-branch pin (`:146-149`):

```bash
REL_BRANCH="release/1.3.0"

git rev-parse --abbrev-ref HEAD    # must equal $REL_BRANCH
```

Rationale in the file: resetting a release branch onto main's tip "destroys the reviewed release-prep commit" (`:136-139`). Divergence recovery offers a backup branch, `git reset --hard "origin/$REL_BRANCH"`, or `git rebase "origin/$REL_BRANCH"` (`:169-180`).

### `bump-versions`: files rewritten by `scripts/update-versions.sh` (`:359-380`)

- `cmd/bd/version.go` (canonical version)
- `plugins/beads/.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.copilot-plugin/plugin.json`
- `.claude-plugin/marketplace.json`
- `integrations/beads-mcp/pyproject.toml`, `src/beads_mcp/__init__.py`, `uv.lock` (via `uv lock`)
- `npm-package/package.json`
- `.githooks/*` (`BEGIN`/`END BEADS INTEGRATION v<version>` markers)
- `default.nix`
- `cmd/bd/winres/winres.json`, `cmd/bd/winres/manifest.xml`
- `README.md` static Alpha badge, if present (not today)

Two warnings (`:376-389`): `uv` must be installed, otherwise the script warns and leaves `uv.lock` stale, which fails `uv sync --locked` in the tag-triggered MCP gate, after the tag exists (the file says this burned v1.1.1 and cost v1.1.0 and v1.1.2 their first runs); and the `.githooks/*` markers are rewritten wholesale because they can already be drifted. Fix command: `uv lock --directory integrations/beads-mcp`.

### Truncated content

The chunk cuts `beads-release.formula.toml` mid-way through `update-vendorhash` (source line ~404 of 901; "truncated, 13899 more characters"). The steps for the rest of Phase 1 (commit, tag, push, `push-tag`), the `await-ci` gate, the `verify-github`/`verify-npm`/`verify-pypi`/`verify-homebrew-core` steps, `local-install`, `cleanup-stale-dolt-orphans` and `release-complete` are named only in the header comments and description (`:7-10`, `:14-45`); their bodies are not in the chunk and are not described here.

**Covers:** `.agent/workflows/resolve-beads-conflict.md` (complete); `.beads/formulas/beads-release.formula.toml` (first ~404 of 901 lines; rest truncated). Line numbers are file-relative, derived from the chunk's offsets.
