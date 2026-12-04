> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples and Format

**In one sentence:** This component ships runnable integration examples (agent loops in Bash and Python, Go library use, formula templates, workflow guides) plus the public `format` Go package that renders beads issues as text for tools that do not use the `bd` CLI.

Line numbers below (`:N`) refer to lines of the chunk file `chunks/08-examples-and-format.md`, which concatenates the source files.

## Key points

- The examples index lists three groups (agent integration, tools and utilities, workflow patterns) and teaches a six-step agent loop: `bd ready --json --limit 1`, `bd update <id> --claim --json`, do the work, `bd create "Found bug" --json`, `bd dep add <new-id> <parent-id> --type discovered-from`, `bd close <id> --reason "Done" --json`; "All commands support `--json`" (examples/README.md, chunk:13-63).
- `examples/bash-agent/agent.sh` implements that loop with `set -euo pipefail`, `jq`, a default of 10 iterations (`run_agent "${1:-10}"`), a 50% random chance (`RANDOM % 2`) of discovering a follow-up issue, and a Ctrl-C trap that exits 130 (chunk:209, 288, 333-342, 385-388).
- `examples/python-agent/agent.py` wraps the CLI in a `BeadsAgent` class whose `run_bd` appends `--json` and parses stdout, then runs `find_ready_work` → `claim_task` → `simulate_work` → `complete_task` per `run_once` (chunk:5735-5834).
- The Go library example opens storage with `beads.FindBeadsDir()` and `beads.OpenBestAvailable(ctx, beadsDir)` and then calls `GetReadyWork`, `CreateIssue`, `AddDependency`, `AddLabel`, `AddIssueComment`, `UpdateIssue`, `GetStatistics` and `CloseIssue` instead of spawning CLI processes (examples/library-usage/main.go, chunk:3557-3693).
- The SQLite extension example (`bd-example-extension-go`) is marked a legacy pattern: it adds `example_executions` and `example_checkpoints` tables with `ON DELETE CASCADE` foreign keys to `issues(id)`, and the README says current Dolt-backed workflows should call `bd --json` or `bd query` instead (chunk:402-404, 1066-1088).
- The starter formulas are TOML workflow templates (`feature-workflow`, `gh-issue-to-pr`, `gh-pr-review`, `release`, `quick-check`), each used either as a persistent molecule or an ephemeral wisp (examples/formulas/README.md, chunk:2036-2044).
- Six "primitives" fixtures each exercise one formula feature (`LoopSpec.count`, `LoopSpec.range`, `Step.children`, `ComposeRules.branch`, `Step.condition`, `Step.gate`), and a smoke test in `cmd/bd/formula_primitives_test.go` fails when a fixture has no registered assertion (chunk:2669-2699).
- The `format` package exposes `PrettyIssue`, `CompactIssue`, `LongIssue`, `DependencyInfo`, `StatusIcon` and `ListSummary`, so `gt` and other consumers can render issues "without depending on the bd CLI" (format/format.go, chunk:6544-6731).

---

## Examples index and agent loop

| Group | Entries (examples/README.md, chunk:15-32) |
|---|---|
| Agent Integration | `python-agent/`, `bash-agent/`, `startup-hooks/`, `claude-desktop-mcp/` |
| Tools & Utilities | `monitor-webui/`, `git-hooks/` |
| Workflow Patterns | `contributor-workflow/`, `team-workflow/`, `multi-phase-development/`, `multiple-personas/`, `protected-branch/` |

Removed examples are left as HTML comments: the branch-merge example (bd-4c74) and the markdown-to-jsonl, github-import and jira-import converters (bd-9ni.5, "use native bd jira/linear/gitlab sync") (chunk:24-25).

```bash
# Try the Python agent example
cd python-agent
python agent.py
```
(chunk:36-39)

## Bash agent

Key functions in `agent.sh` (chunk:195-389):

| Function | What it runs |
|---|---|
| `find_ready_work` | `bd ready --json --limit 1 2>/dev/null \| jq -r '.[0] // empty'` |
| `claim_task` | `bd update "$issue_id" --claim --json` |
| `do_work` | on discovery: `bd create "Follow-up: $title" -d ... -p 2 -t task --json`, then `bd dep add "$new_id" "$issue_id" --type discovered-from` |
| `complete_task` | `bd close "$issue_id" --reason "$reason" --json` |
| `show_stats` | `bd stats` |

The agent name comes from `AGENT_NAME="${BEADS_AGENT_NAME:-bash-agent-$$}"` (chunk:234). It exits if `bd` is not on PATH or `bd list` fails (chunk:237-248). The README lists prerequisites bash 4.0+, `bd`, `jq` and `bd init` (chunk:82-87) and suggests CI, cron (`0 * * * * ... agent.sh 3`) and one-off (`./agent.sh 1`) uses (chunk:142-158).

## Python agent

`run_bd` builds `["bd"] + args + ["--json"]` and calls `subprocess.run(..., check=True)` (chunk:5741-5748). `claim_task` uses `bd update <id> --status in_progress`, whereas the Bash agent and README use `--claim` (chunk:5761 vs chunk:267, 57). `simulate_work` only "discovers" an issue when the title contains "implement" or "add" (chunk:5800). `run(max_iterations: int = 10)` stops when `run_once` returns False (chunk:5836-5846). A `CalledProcessError` prints an install hint and exits 1 (chunk:5856-5859).

## Go library usage

```go
beadsDir := beads.FindBeadsDir()
store, err := beads.OpenBestAvailable(ctx, beadsDir)
ready, err := store.GetReadyWork(ctx, beads.WorkFilter{Status: beads.StatusOpen, Limit: 5})
```
(chunk:3576-3595)

An empty `ID` means auto-generate (chunk:3607). Dependencies use `beads.DepDiscoveredFrom` (chunk:3628). `CloseIssue` takes four string arguments after the context and ID: `"Completed demo", "library-example", ""` (chunk:3687). The statistics fields `BlockedIssues` and `ReadyIssues` are pointers and are nil-checked (chunk:3672-3679). The directory also has `go.mod` (183 lines, `replace github.com/steveyegge/beads => ../..`, chunk:826 in the extension copy), `go.sum` and `main_test.go` (chunk:3696).

## SQLite extension example (legacy)

`main.go` (94 lines) embeds `schema.sql` with `//go:embed`, sets `PRAGMA journal_mode=WAL` and `PRAGMA busy_timeout=5000`, claims one ready issue, writes `assess`, `implement` and `test` checkpoints, then closes it (chunk:983, 1003-1035). Schema:

```sql
CREATE TABLE IF NOT EXISTS example_executions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    issue_id TEXT NOT NULL,
    status TEXT NOT NULL,
    agent_id TEXT,
    started_at DATETIME,
    completed_at DATETIME,
    error TEXT,
    FOREIGN KEY (issue_id) REFERENCES issues(id) ON DELETE CASCADE
);
```
(chunk:1066-1075)

The README names five patterns: namespace your tables, foreign keys, index common queries, layer separation, join queries (chunk:416-457). Its `go.mod` declares `go 1.26.5` while the README prerequisites say "Go 1.24 or later" (chunk:647 vs chunk:463). The `go.sum` file was cut off by the chunk ("147213 more characters", chunk:962).

## Claude Desktop MCP

The README now points to `integrations/beads-mcp` as the production implementation and recommends CLI plus hooks where a shell exists: "~1-2k tokens vs 10-50k for MCP schemas"; use MCP "only for MCP-only environments" like Claude Desktop (chunk:1096-1098). Install is `uv tool install beads-mcp` or `pip install beads-mcp`, with config `{"mcpServers": {"beads": {"command": "beads-mcp"}}}` (chunk:1113-1130). Everything after "Original Design Documentation (Historical)" is the old design sketch (chunk:1144).

## Compaction scripts

| Script | Role (chunk:1349-1426) |
|---|---|
| `workflow.sh` | Interactive, prompts per tier, for manual runs |
| `cron-compact.sh` | Unattended; uses `BD_REPO_PATH`, `BD_LOG_FILE`; pulls, compacts, commits, pushes |
| `auto-compact.sh` | Runs only above a threshold (`--threshold 50`, default 10+); supports `--dry-run` |

All need `ANTHROPIC_API_KEY` (chunk:1430-1434). Only `--tier 1` works; Tier 2 is "planned but not yet implemented" (chunk:1414-1415). The script bodies (chunk:1531-1771) were not read for this page.

## Startup hooks

`bd-version-check.sh` detects a bd version change against `.beads/metadata.json`, shows `bd info --whats-new`, and auto-updates outdated git hooks; it needs `bd`, `jq` and a `.beads` directory (chunk:5878-5938). Use it with `source examples/startup-hooks/bd-version-check.sh`.

## Formulas

Usage (examples/formulas/README.md, chunk:2015-2030):

```bash
cp *.formula.toml /path/to/project/.beads/formulas/   # project-level
cp *.formula.toml ~/.beads/formulas/                  # user-level
bd formula list
bd mol pour release --var version=1.2.0
```

| Formula | Description | Use as |
|---|---|---|
| `feature-workflow` | Design, implement, review, merge | Molecule (persistent) |
| `gh-issue-to-pr` | Triage a GitHub issue through implementation and PR creation | Wisp (ephemeral) |
| `gh-pr-review` | Triage and review a GitHub PR using maintainer guidelines | Wisp (ephemeral) |
| `release` | Bump version, test, tag, publish | Molecule (persistent) |
| `quick-check` | Lint, test, build sanity check | Wisp (ephemeral) |

Common formula fields seen in the files: `formula`, `description`, `version`, `type = "workflow"`, `[vars.<name>]` (with `description`, `required`, `default`, `pattern`), and `[[steps]]` (with `id`, `title`, `needs`, `type`, `description`) (chunk:2054-2093, 2937-2982). `{{var}}` is substituted into titles. `release` validates `version` with `pattern = "^\\d+\\.\\d+\\.\\d+$"` (chunk:2945). `human` steps (design, review, publish) mark manual gates (chunk:2066, 2085, 2980).

`gh-issue-to-pr` (725 lines) is `version = 2`, `phase = "vapor"`. Its header lists the design: wisp so there is no git pollution, a worktree outside the repo, abort-early, contributor protection, two-pass review, cleanup, fork-awareness, and a trivial-change fast path. It states `GH_PAGER=cat gh ...` and `git --no-pager ...` are mandatory in non-interactive runs, and that issue content is never interpolated into shell commands (chunk:2104-2145). Variables: `issue_number` (`^[0-9]+$`, required) and `repo` (default `your-org/your-repo`) (chunk:2155-2163). Only the first ~70 lines of it were read. `gh-pr-review` (650 lines) was not read beyond its section headers (Triage Groups, Path A: Easy-win; chunk:2353-2616).

### Primitives fixtures

| Fixture | Primitive | Behaviour (chunk:2669-2676) |
|---|---|---|
| `loop-count` | `LoopSpec.count` | Body expanded N times into `.iterN.<id>` step IDs |
| `loop-range` | `LoopSpec.range` | Numeric range; `loop.var` substituted into title/description |
| `children-epic` | `Step.children` | Nested steps become an epic; sibling `needs` honored |
| `branch-fanin` | `ComposeRules.branch` | Fork-join fan-in to a join step |
| `condition` | `Step.condition` | Variable-driven inclusion at cook time |
| `gate-timer` | `Step.gate` | Sibling `gate` issue with `await_type` blocks the target step |

```toml
[[compose.branch]]
from = "prepare"
steps = ["test", "lint", "build"]
join = "deploy"
```
(chunk:2751-2754)

```toml
[steps.loop]
range = "1..3"
var = "n"

[[steps.loop.body]]
id = "move"
title = "Move {n}"
```
(chunk:2895-2901)

With `{{deploy}}` defaulting to `"false"`, the `condition = "{{deploy}} == true"` step is dropped (2 issues); `--var deploy=true` gives 3 (chunk:2791-2795, 2818). The gate fixture uses `[steps.gate]` with `type = "timer"`, `await_id = "soak-30m"`, `timeout = "30m"` (chunk:2845-2848). `bd formula schema [name]`, `bd formula primitives gate` and `bd formula schema --json` show the struct reference (chunk:2683-2686). The smoke test runs with `go test -tags gms_pure_go -run TestFormulaPrimitiveExamples ./cmd/bd/` (chunk:2704). `on_complete` has no fixture because it is "a runtime no-op for every valid configuration as of v1.0.3 (tracked in `beads-i02`)" (chunk:2709-2711).

## Workflow guides (READMEs)

These sections were identified from headings only; their bodies were not read for this page (chunk line of each README): `contributor-workflow` (1773), `linear-workflow` (3876; sections Authentication, Sync Modes, Data Mapping, Conflict Resolution), `multi-phase-development` (4383; Phase 1 Research & Planning to Phase 4 Production Hardening), `multiple-personas` (4804; Architect, Implementer, Reviewer, Product Owner), `protected-branch` (5337), `team-workflow` (6115). `examples/README.md` summarizes them (chunk:28-32).

## The `format` package

`format/BUILD.bazel` defines `go_library` `format` (importpath `github.com/steveyegge/beads/format`, deps `//internal/types` and `//internal/ui`) and a `go_test` (chunk:6522-6538).

| Function | Output |
|---|---|
| `PrettyIssue(issue)` | One line: `STATUS_ICON ID PRIORITY [Type] Title`; only `epic` and `bug` get type badges; closed issues are fully muted (chunk:6557-6581) |
| `CompactIssue(issue, labels, blockedBy, blocks, parent)` | `STATUS_ICON ID [Priority] [Type] @assignee [labels] - Title (deps)`, with a `📌 ` prefix for pinned issues and `ui.RenderClosedLine` for closed (chunk:6583-6628) |
| `LongIssue(issue, labels)` | Multi-line detail: header, title, `Assignee:`, `Labels:`, then description (chunk:6630-6669) |
| `DependencyInfo(blockedBy, blocks, parent)` | `(parent: X, blocked by: Y, blocks: Z)` or `""` (chunk:6671-6689) |
| `StatusIcon(status)` | Unstyled icon; unknown or empty falls back to `○` (chunk:6691-6711) |
| `ListSummary(total, byCounts)` | `No issues found.` or `Total: N issues (count status, ...)` (chunk:6713-6731) |

Status icons:

| Status | Icon |
|---|---|
| open | ○ |
| in_progress | ◐ |
| blocked | ● |
| closed | ✓ |
| deferred | ❄ |
| hooked | ◇ |
| pinned | 📌 |

(chunk:6694-6707)

`ListSummary` ranges over a Go map, so the order of the per-status parts is not fixed (chunk:6720-6724). `format_test.go` covers `StatusIcon` (including `"unknown"` and `""`), `DependencyInfo` (five cases), `PrettyIssue` (open, epic badge, closed), `ListSummary` and `LongIssue`; the tests use substring checks, not exact equality, for the styled output (chunk:6746-6873).

**Covers:** `examples/` (README.md, bash-agent, bd-example-extension-go, claude-desktop-mcp, compaction, contributor-workflow, formulas, formulas/primitives, library-usage, linear-workflow, multi-phase-development, multiple-personas, protected-branch, python-agent, startup-hooks, team-workflow) and `format/` (BUILD.bazel, format.go, format_test.go). The chunk's tool view was partial; unread bodies are called out above, and `go.sum` is truncated in the chunk.
