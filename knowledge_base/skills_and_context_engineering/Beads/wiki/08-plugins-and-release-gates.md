> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Plugins and release gates

**In one sentence:** This component ships Beads to AI coding tools as one shared Claude/Codex/Copilot plugin (manifests, hooks that run `bd prime`, a skill with slash commands and deep-dive resources) and keeps a written archive of per-change "release gate" verdicts that record why each change was or was not allowed to merge or ship.

## Key points

- The plugin is one package with separate manifests per tool but one skill tree: "Claude and Codex use separate manifest files, but they share the same skill tree" (`plugins/beads/README.md:3`); manifests exist for Claude, Codex and Copilot (`.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.copilot-plugin/plugin.json`, `plugins/beads/BUILD.bazel:26-31`).
- The Claude and Copilot manifests both register `SessionStart` and `PreCompact` hooks that run `bd prime`, so Beads context is reloaded at session start and before compaction (`plugins/beads/.claude-plugin/plugin.json:21-42`, `plugins/beads/.copilot-plugin/plugin.json:10-31`).
- The Codex plugin uses four native hooks (`SessionStart`, `PreCompact`, `PostCompact`, `UserPromptSubmit`), each calling `bd codex-hook <Event>`; `PostCompact` leaves a one-shot refresh marker and the next `UserPromptSubmit` injects full `bd prime` output once (`plugins/beads/.codex-plugin/hooks/hooks.json:3-47`, `plugins/beads/README.md:18-21`).
- The skill avoids duplicating CLI docs: ADR-0001 makes `bd prime` the single source of truth, cutting `SKILL.md` from 3,306 to ~500 words (`plugins/beads/skills/beads/adr/0001-bd-prime-as-source-of-truth.md:22-26,44-46`; `plugins/beads/skills/beads/CLAUDE.md:11-14`).
- The skill is a thin entry point (`SKILL.md`, 111 lines) plus 29 slash-command docs under `commands/` and 15 on-demand `resources/` guides; this is "progressive disclosure" (`plugins/beads/skills/beads/SKILL.md:1-111`, `plugins/beads/skills/beads/README.md:33-58`; counted from the chunk's file list).
- The Copilot manifest is embedded into Go via `//go:embed` and exposed as `CopilotPluginManifest()`; Bazel exports the three manifests so `//internal/versioncheck`'s `releaseSources` table can gate their versions (`plugins/beads/copilot_manifest.go:7-11`, `plugins/beads/BUILD.bazel:24-31`).
- `release-gates/` holds 31 gate documents. Each runs a fixed numbered criteria list (reviewer PASS, acceptance criteria, tests, policy/lint, no HIGH findings, clean branch, clean divergence from base, single theme) and ends in a verdict (`release-gates/be-053u-check-testing-short-round2-gate.md:12-140`, `release-gates/be-km2kg-blocked-recompute-guard-gate.md:21-33`).
- Gates refuse to count a SKIP as a PASS: `be-km2kg` leaves criterion 3 "PENDING" because the Dolt container test skipped on the gate host, citing the ruling "a SKIP is not a PASS" (`release-gates/be-km2kg-blocked-recompute-guard-gate.md:27,73,95`).

---

## Plugin manifests

Three manifests, one per host tool. All share name `beads`, version `1.3.0`, MIT license, and the repository `https://github.com/gastownhall/beads`.

| Manifest | Skills / commands | Hooks | Source |
|---|---|---|---|
| `.claude-plugin/plugin.json` | `"skills": "./skills/"`, `"commands": "./skills/beads/commands/"` | `SessionStart`, `PreCompact` → `bd prime` | `plugins/beads/.claude-plugin/plugin.json:18-42` |
| `.codex-plugin/plugin.json` | `"skills": "./skills/"` | `"hooks": "./.codex-plugin/hooks/hooks.json"` | `plugins/beads/.codex-plugin/plugin.json:18-19` |
| `.copilot-plugin/plugin.json` | none declared | `SessionStart`, `PreCompact` → `bd prime` | `plugins/beads/.copilot-plugin/plugin.json:18-41` |

Claude hook block (Copilot is identical):

```json
"hooks": {
  "SessionStart": [
    { "matcher": "", "hooks": [ { "type": "command", "command": "bd prime" } ] }
  ],
  "PreCompact": [
    { "matcher": "", "hooks": [ { "type": "command", "command": "bd prime" } ] }
  ]
}
```
(`plugins/beads/.claude-plugin/plugin.json:20-42`)

The Codex manifest adds an `interface` block: `displayName` "Beads", `category` "Developer Tools", `capabilities` `["Skills", "Task tracking"]`, `brandColor` `#4F7CAC`, and three `defaultPrompt` strings (`plugins/beads/.codex-plugin/plugin.json:20-37`):

- "Use $beads to show ready work in this repo."
- "Use $beads to claim the top ready task and summarize it."
- "Use $beads to create a discovered-from follow-up."

`skills/beads/agents/openai.yaml` gives an OpenAI-style interface with `display_name: "Beads"`, `short_description: "Project task tracking with bd"` and `default_prompt: "Use $beads to inspect ready work and manage durable project tasks."` (`plugins/beads/skills/beads/agents/openai.yaml:1-4`).

## Codex lifecycle hooks

| Event | Matcher | Command | `statusMessage` |
|---|---|---|---|
| `SessionStart` | `startup\|resume\|clear` | `bd codex-hook SessionStart` | Loading Beads context |
| `PreCompact` | `manual\|auto` | `bd codex-hook PreCompact` | Checking Beads context |
| `PostCompact` | `manual\|auto` | `bd codex-hook PostCompact` | Scheduling Beads context refresh |
| `UserPromptSubmit` | (none) | `bd codex-hook UserPromptSubmit` | Refreshing Beads context |

(`plugins/beads/.codex-plugin/hooks/hooks.json:3-47`)

What each does, per the README (`plugins/beads/README.md:18-21`):

- `SessionStart` injects full `bd prime` output.
- `PreCompact` warns if `bd prime --memories-only` cannot run.
- `PostCompact` records a one-shot refresh marker in the user cache/temp directory.
- `UserPromptSubmit` injects full `bd prime` output once if a marker exists, then clears it.

If the plugin is not installed, `bd setup codex` writes an equivalent `.codex/hooks.json` and enables `[features].hooks = true` (`plugins/beads/README.md:23`). The README lists these hooks as visible via `/hooks` with Codex 0.129.0+ (`plugins/beads/README.md:16`).

## Build wiring (Go embed and Bazel)

```go
// all: is required because the manifest lives under a dot-directory.
//
//go:embed all:.copilot-plugin/plugin.json
var copilotPluginManifest string

// CopilotPluginManifest returns the checked-in Copilot plugin manifest content.
func CopilotPluginManifest() string {
	return copilotPluginManifest
}
```
(`plugins/beads/copilot_manifest.go:5-13`; package `beadsplugin`, line 1)

`BUILD.bazel` defines a `go_library` named `beads` with `embedsrcs = [".copilot-plugin/plugin.json"]` and `importpath = "github.com/steveyegge/beads/plugins/beads"` (`plugins/beads/BUILD.bazel:4-10`). A `plugin_files` filegroup (everything except `BUILD.bazel` and `*.go`) is visible to `//cmd/bd/setup` for layout tests (`plugins/beads/BUILD.bazel:12-22`). The three manifests are exported to `//:` and are "gated by `//internal/versioncheck`'s `releaseSources` table, aggregated into `//:release_metadata_files`" (`plugins/beads/BUILD.bazel:24-35`).

## Task agent

`agents/task-agent.md` ("Autonomous agent that finds and completes ready tasks") defines a six-step loop: find ready work, claim, execute, track discoveries, complete, continue (`plugins/beads/agents/task-agent.md:1-37`). Rules include "Always claim before working (MCP: `claim`; CLI: `--claim`) and close when done" and link discovered work with `discovered-from` (`plugins/beads/agents/task-agent.md:43-44`). It lists nine MCP tools: `ready`, `show`, `claim`, `update`, `create`, `dep`, `close`, `blocked`, `stats` (`plugins/beads/agents/task-agent.md:51-60`).

## The Beads skill

### SKILL.md

Frontmatter (`plugins/beads/skills/beads/SKILL.md:1-15`):

| Key | Value |
|---|---|
| `name` | `beads` |
| `allowed-tools` | `"Read,Bash(bd:*)"` |
| `version` | `"0.60.0"` |
| `compatible-with` | `[claude-code, codex]` |
| `tags` | `[issue-tracking, task-management, multi-session, dependencies]` |

Body content:

- Decision test: "Will I need this context in 2 weeks?" YES = bd, NO = TodoWrite (`SKILL.md:23`).
- Prerequisites: `bd --version` must be v0.60.0+; `bd init` is run by humans, not agents (`SKILL.md:34-40`).
- Session protocol: `bd ready` → `bd show <id>` → `bd update <id> --claim` → add notes → `bd close <id> --reason "..."` → `bd dolt push` (`SKILL.md:51-58`).
- Error table: `database not found` → `bd init <prefix>`; `disk I/O error (522)` → move `.beads/` off a cloud-synced filesystem; status lag → `bd dolt start` (`SKILL.md:64-71`).
- Status icons: `○` open, `◐` in_progress, `●` blocked, `✓` closed, `❄` deferred (`SKILL.md:60`).
- If `bd --version` is newer than `0.60.0`, the skill may be stale; run `bd prime` (`SKILL.md:110`).

(All citations in this subsection are in `plugins/beads/skills/beads/SKILL.md`; line numbers are within that file.)

### Maintenance rules (skill `CLAUDE.md`) and ADR-0001

"**NEVER duplicate CLI documentation in SKILL.md or resources**" (`plugins/beads/skills/beads/CLAUDE.md:11`). `SKILL.md` should only contain decision frameworks, prerequisites, a resource index and pointers to `bd prime` and `--help` (`CLAUDE.md:17-21`). Resource placement:

| Content type | In resources? |
|---|---|
| Conceptual frameworks | Yes |
| Decision trees | Yes |
| Advanced patterns | Yes |
| CLI command syntax | No (`bd <cmd> --help`) |
| Workflow checklists | No (`bd prime` covers them) |

(`plugins/beads/skills/beads/CLAUDE.md:34-39`)

The size check: `wc -w plugins/beads/skills/beads/SKILL.md  # Target: 400-600 words` (`CLAUDE.md:69`). ADR-0001 (Status: Accepted, dated 2025-01-02) records the problem (CLI docs in three places, drift risk, "~3,000+ tokens loaded even for simple operations") and the decision to use `bd prime` as the single source (`plugins/beads/skills/beads/adr/0001-bd-prime-as-source-of-truth.md:3-5,9-26,52-60`). Negative consequences it lists: dependency on `bd prime` output format and an external tool requirement (`...0001-bd-prime-as-source-of-truth.md:38-40`).

### Skill README

The README lists the 15 resource files and when Claude activates the skill ("multi-session", "resume after weeks", "persistent context", etc.) (`plugins/beads/skills/beads/README.md:27-58`). It warns about the dependency-direction trap: `bd dep add A B` means "A depends on B" (`README.md:71`), and gives a version-compatibility table from v0.15.0 (core) to v0.60.0+ (CLI credential pass-through for Dolt server push/pull) (`README.md:100-111`). Notes written for post-compaction recovery use `bd update issue-123 --append-notes "COMPLETED: ... KEY DECISION: ... IN PROGRESS: ... NEXT: ..."` (`README.md:86-90`).

### Slash commands (`skills/beads/commands/`, 29 files)

`audit`, `blocked`, `close`, `comments`, `compact`, `create`, `decision`, `delete`, `dep`, `epic`, `export`, `import`, `init`, `label`, `list`, `prime`, `quickstart`, `ready`, `rename-prefix`, `reopen`, `restore`, `search`, `show`, `stats`, `sync`, `template`, `update`, `version`, `workflow` (file list in the chunk). Example frontmatter, from `audit.md`: `description: Log and label agent interactions (append-only JSONL)`, `argument-hint: "record|label"`; it writes `.beads/interactions.jsonl` and labels by appending a new `"label"` event (`plugins/beads/skills/beads/commands/audit.md:1-9`). The largest is `template.md` (338 lines).

### Resources (`skills/beads/resources/`, 15 files)

`AGENTS`, `ASYNC_GATES`, `BOUNDARIES`, `CHEMISTRY_PATTERNS`, `CLI_REFERENCE`, `DEPENDENCIES`, `INTEGRATION_PATTERNS`, `ISSUE_CREATION`, `MOLECULES`, `PATTERNS`, `RESUMABILITY`, `STATIC_DATA`, `TROUBLESHOOTING`, `WORKFLOWS`, `WORKTREES` (file list in the chunk; grouping in `SKILL.md:75-83`).

`ASYNC_GATES.md` is the plugin's description of `bd gate`: gates are "**wisps** (ephemeral issues) that block until a condition is met" (`resources/ASYNC_GATES.md:5`). Gate types:

| Type | `--type` value | `--await-id` | Use case |
|---|---|---|---|
| Human | `human` (default) | none | Cross-session human approval |
| CI | `gh:run` | GitHub Actions run ID | Wait for Actions completion |
| PR | `gh:pr` | PR number | Wait for PR merge |
| Timer | `timer` | none | Deployment propagation delay |
| Bead | `bead` | `<bead-id>` (local) | Wait for another local bead to close |

(`plugins/beads/skills/beads/resources/ASYNC_GATES.md:8-15`)

Note: these `bd gate` async gates are a different thing from the "release gates" below, which are review documents.

## Release gates (`release-gates/`, 31 files)

Each file is a deployer's written verdict for one change (a "bead"). Titles in the chunk cover test-flake fixes (`be-3vzut`, `be-u8o4`), Dolt storage fixes (`be-a8g61`, `be-al8j`, `be-1gd16`), a `BEADS_MAX_ROWS` row cap (`be-x42v`), incremental auto-export via `dolt_diff` (`be-y1jo`), a federation cross-tenant isolation fix (`be-42tlj`), and a recovery release (`v1.2.2`).

### Criteria structure

`be-053u` shows the layout (`release-gates/be-053u-check-testing-short-round2-gate.md`):

| Section | Content | Lines |
|---|---|---|
| Header fields | Feature, deploy bead, review bead (verdict), build beads, deploy commit, source branch ("provenance only — never a push target"), deploy mode, base ref | 3-10 |
| Pre-flight: already merged? | `gh api repos/gastownhall/beads/commits/<sha>/pulls` → `[]` | 12-16 |
| Criterion 6 (evaluated first) | Branch diverges cleanly: `git merge-base --is-ancestor origin/main <sha>` → rc=0 | 17-31 |
| Criterion 1 | Reviewer PASS verdict present | 32-36 |
| Criterion 2 | Acceptance criteria met (here as bead `exit_contract` items) | 37-51 |
| Criterion 3 | Tests pass via `make ci-pr-core`: `go test -race -short -skip '^TestEmbedded' ./...` | 52-76 |
| Criterion 3b | Policy/lint lane: `make ci-pr-policy`, `make ci-pr-lint` | 77-125 |
| Criterion 4 | No high-severity review findings open | 126-133 |
| Criterion 5 | Feature branch clean | 134-139 |
| Overall verdict | "All 6 criteria pass. Proceeding to push-and-pr." | 140-142 |

Line numbers are derived from the source file's own offsets in the chunk.

The 3b section also shows the gate investigating a failure before accepting it: `make ci-pr-policy` failed on a `.githooks/commit-msg` marker, traced to a machine-local exclude rule, the shim was relocated, the lane re-run to exit 0, and the shim restored byte-identical (`be-053u...gate.md:77-125`).

`be-km2kg` uses a numbered table 0–7 ("Criteria (0–7, in mandated order)") that adds criterion 0 (pre-flight already merged), 3a (pre-existing-failure attribution) and 7 (single feature theme) (`release-gates/be-km2kg-blocked-recompute-guard-gate.md:21-33`).

### Rule: a SKIP is not a PASS

In `be-km2kg`, the diff-owned test `TestMergeRecomputesIsBlocked` skipped on the gate host because the Docker image `dolthub/dolt-sql-server:2.2.0` could not be pulled (corrupted containerd store). The gate quotes the ruling: "hold the gate, a SKIP is not a PASS, nobody is to fix this by loosening the gate, no waiver is available" (`be-km2kg...gate.md:73-75`). It records criterion 3 as "PENDING, not FAIL, not PASS" and opens a PR to obtain real CI (`be-km2kg...gate.md:95-99`). The gate describes the CI path: `test-server-storage-full` in `.github/workflows/pr-risk.yml`, which shards every top-level `Test*` in `internal/storage/dolt/*_test.go` across 16 Docker jobs (`be-km2kg...gate.md:81-93`). The related `be-vc1m` gate later reads "PASS 7/7 — criterion 3 now has a real, positive CI result" while the bead stays on `hold:mayor` (`release-gates/be-vc1m-purge-dropped-database-gate.md:13`).

Merge authority: `gastownhall/beads` is contributor-only; the deployer's job "ends at a verified PR" (`be-km2kg...gate.md:101-108`).

### The v1.2.2 recovery release gate

`v1.2.2-recovery-release-gate.md` covers a release rather than a single bead. Context: v1.2.0/v1.2.1 were published accidentally on 2026-08-11 without release testing, and v1.2.1 auto-migrated local DBs to schema v65; v1.2.2 is the v1.1.2 tree plus changes (the source line is cut off in the chunk) (`release-gates/v1.2.2-recovery-release-gate.md:3-8`). Verdict: PASS (`...:10`).

| Section | What it records | Lines |
|---|---|---|
| Pre-tag gates | `scripts/test.sh` (63 pkgs ok), `npm run test:all`, `upgrade-smoke-test.sh`, `make test-regression` (183 tests), `scripts/release-verification-1.2.2.sh` (21/21), `check-versions.sh` | 12-23 |
| Pipeline evidence | rc.1 and final tag workflows succeeded; cross-version smoke "30 green / 1 red" (the red is the deliberately refused `v1.2.1 → candidate` leg) | 25-30 |
| Post-publish channel state | GitHub latest, npm `@beads/bd` dist-tag, PyPI `beads-mcp`, Go proxy, homebrew-core | 32-38 |
| Notes | local logs lost; incident-aware skew message not ported to main | 40-43 |

(`release-gates/v1.2.2-recovery-release-gate.md`)

---

**Covers:** `plugins/beads/` (manifests `.claude-plugin`, `.codex-plugin`, `.copilot-plugin`, `BUILD.bazel`, `README.md`, `agents/task-agent.md`, `copilot_manifest.go`, `skills/beads/` incl. `CLAUDE.md`, `README.md`, `SKILL.md`, `adr/`, `agents/openai.yaml`, 29 `commands/*.md`, 15 `resources/*.md`) and `release-gates/` (31 gate documents).

**Truncated in the source chunk (contents beyond the cut not covered):** resources `BOUNDARIES.md` (4,953 chars cut), `DEPENDENCIES.md` (7,766), `INTEGRATION_PATTERNS.md` (1,742), `TROUBLESHOOTING.md` (1,060), `WORKFLOWS.md` (7,385); gates `be-3b4e` (356), `be-dy66n` (480), `be-tqwx` (9,915), `be-vc1m` (402), `be-y1jo` (1,511). The `v1.2.2` gate's "Context" line is also cut in the chunk. Of the 29 command files and the remaining gates, only the files named above were read in detail; the others are listed by name only.
