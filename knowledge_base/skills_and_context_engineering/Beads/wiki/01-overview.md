> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview

**In one sentence:** Beads (`bd`) is a distributed, Dolt-backed, dependency-aware graph issue tracker that gives coding agents persistent, structured memory in place of markdown plans.

Citation note: the chunk contains only the repo README. Citations are `README.md:<line>` (line within README.md itself).

## Key points

- Beads is a "Distributed graph issue tracker for AI agents, powered by Dolt", available on macOS, Linux, Windows and FreeBSD (README.md:3-5).
- Its purpose is persistent, structured memory for coding agents: it replaces messy markdown plans with a dependency-aware graph so agents can handle long-horizon tasks without losing context (README.md:15).
- The core workflow loop is `bd create` → dependency graph → `bd ready` → `bd update --claim` → `bd close`; closing releases blockers back to `ready`, and the graph syncs via `bd dolt push / pull` (README.md:17-25).
- Storage is Dolt in two modes: embedded (default, `bd init`, `.beads/embeddeddolt/`, single writer) and server (`bd init --server`, external `dolt sql-server`, `.beads/dolt/`, multiple writers) (README.md:147-163).
- Cross-machine sync uses `bd dolt push` / `bd dolt pull` against `refs/dolt/data` on the git remote; `.beads/issues.jsonl` is only an export, not the source of truth or a backup (README.md:156-160).
- Hash-based IDs such as `bd-a1b2` prevent merge collisions, and hierarchical IDs (`bd-a3f8`, `bd-a3f8.1`, `bd-a3f8.1.1`) model epic/task/sub-task (README.md:74, 97-102).
- A schema version guard makes `bd` exit with an actionable error when the database is ahead of the binary; `BD_IGNORE_SCHEMA_SKEW=1` or `--ignore-schema-skew` bypasses it (README.md:167-198).
- Beads works without git: `BEADS_DIR` plus `--stealth` (`no-git-ops: true`) disables all git hooks and operations (README.md:210-240).

---

## What it is and the workflow

```mermaid
flowchart LR
    create["bd create<br/>new bead"] --> depgraph["dependency<br/>graph"]
    depgraph --> ready["bd ready<br/>claimable work"]
    ready --> claim["bd update --claim<br/>agent takes it"]
    claim --> close["bd close<br/>work done"]
    close -->|blockers released| ready
    depgraph <-->|"bd dolt push / pull"| remote[("other machines<br/>and agents")]
```
(README.md:17-25)

## Features (README.md:70-77)

- **Dolt-Powered:** version-controlled SQL database with cell-level merge, native branching, sync via Dolt remotes.
- **Agent-Optimized:** JSON output, dependency tracking, auto-ready task detection.
- **Zero Conflict:** hash-based IDs (`bd-a1b2`) for multi-agent/multi-branch workflows.
- **Compaction:** semantic "memory decay" summarizes old closed tasks to save context window.
- **Messaging:** Message issue type with threading (`--thread`), ephemeral lifecycle, mail delegation.
- **Graph Links:** `relates-to`, `duplicates`, `supersedes`, `replies-to`.

## Essential commands (README.md:81-91)

| Command | Action |
| --- | --- |
| `bd ready` | List tasks with no open blockers. |
| `bd create "Title" -p 0` | Create a P0 task. |
| `bd update <id> --claim` | Atomically claim a task (sets assignee + in_progress). |
| `bd dep add <child> <parent>` | Link tasks (blocks, related, parent-child). |
| `bd show <id>` | View task details and audit trail. |
| `bd prime` | Print agent workflow context and persistent memories. |
| `bd remember "insight"` | Store project memory that `bd prime` injects later. |

## Quick start and agent setup (README.md:29-66)

```bash
curl -fsSL https://raw.githubusercontent.com/gastownhall/beads/main/scripts/install.sh | bash
cd your-project
bd init
bd setup codex    # Codex CLI - installs skill, AGENTS.md guidance, and hooks
bd setup claude   # Claude Code - installs hooks/settings
bd setup factory  # Factory.ai Droid - creates/updates AGENTS.md
```

- Beads is installed once system-wide; do not clone the repo into your project (README.md:51).
- `bd init` creates or updates `AGENTS.md` and installs Claude/Codex integrations unless `--skip-agents` or `--stealth` is passed; `bd setup --list` shows integrations (`codex`, `factory`, `claude`, `mux`, `cursor`, ...) (README.md:53).
- For unsupported agents, run `bd onboard` and paste the printed snippet (README.md:55). Minimal `AGENTS.md` section (README.md:57-66):

```markdown
This project uses bd (beads) for issue tracking.

- Run `bd prime` for workflow context and command guidance.
- Use `bd ready`, `bd show <id>`, `bd update <id> --claim`, and `bd close <id>`.
- Use `bd remember "insight"` for durable project facts; keep per-operator preferences in your harness's own memory.
- Do not use markdown TODO lists for task tracking.
```

## Hierarchy, stealth, and roles (README.md:95-108)

- Hierarchical IDs: `bd-a3f8` (Epic), `bd-a3f8.1` (Task), `bd-a3f8.1.1` (Sub-task).
- Stealth mode: `bd init --stealth` uses Beads locally without committing files to the main repo.
- Contributors (forked repos): `bd init --contributor` routes planning issues to a separate repo (e.g. `~/.beads-planning`).
- Maintainers: role auto-detected via SSH URLs or HTTPS with credentials; otherwise `git config beads.role maintainer`.

## Installation and upgrading (README.md:112-131)

```bash
brew install beads           # macOS / Linux (recommended)
npm install -g @beads/bd     # Node.js users
```

- Other methods: install script, `go install`, from source, Windows, Arch AUR (README.md:119).
- Upgrade sequence: sync remote-backed databases with the current `bd`, back up with `bd export --all`, upgrade the binary, then run `bd info --whats-new`, `bd hooks install`, `bd version`. If a schema migration is crossed on a remote-backed database, exactly one designated clone runs `bd migrate` and `bd dolt push`; other clones install the new binary and run `bd bootstrap` (README.md:123-131).

## Security and verification (README.md:135-143)

- Verify downloaded binaries against the release `checksums.txt`; install scripts do so automatically.
- On macOS `scripts/install.sh` preserves the downloaded signature; ad-hoc re-signing is opt-in via `BEADS_INSTALL_RESIGN_MACOS=1`.
- Windows antivirus guidance: `docs/reference/antivirus.md`.

## Storage modes (README.md:147-163)

| Mode | Command | Where data lives | Writers |
| --- | --- | --- | --- |
| Embedded (default) | `bd init` | `.beads/embeddeddolt/` (Dolt in-process) | single |
| Server | `bd init --server` | `.beads/dolt/` (external `dolt sql-server`) | multiple concurrent |

Backup and mode migration use `bd backup`; reclaim space with `bd prune` / `bd purge` (README.md:160-161). Full detail is in `docs/architecture/dolt.md` (README.md:163).

## Schema version guard (README.md:167-198)

`bd` checks the schema version at open time. Error shown when the database is ahead of the binary:

````
schema version mismatch: database is at v45, binary knows up to v42 (3 migrations ahead)

  Your bd binary is stale. Queries for dropped or renamed columns will fail
  with cryptic SQL errors (e.g. "column X could not be found in any table in scope").

  Rebuild from main:
    CGO_ENABLED=0 go build -tags gms_pure_go ./cmd/bd

  Or install the latest release:
    CGO_ENABLED=0 go install -tags gms_pure_go github.com/steveyegge/beads/cmd/bd@latest

  To proceed despite the risk (some read commands may still work):
    BD_IGNORE_SCHEMA_SKEW=1 bd <command>
    bd --ignore-schema-skew <command>
````

It fires only when the schema is ahead of the binary; normal forward upgrades are unaffected. The bypass prints a warning on stderr and should be used only if forward migrations are additive and safe (README.md:191-198).

## Git-free usage (README.md:210-240)

```bash
export BEADS_DIR=/path/to/your/project/.beads
bd init --quiet --stealth
bd create "Fix auth bug" -p 1 -t bug
bd ready --json
bd update bd-a1b2 --claim
bd prime
bd close bd-a1b2 "Fixed"
```

`BEADS_DIR` bypasses git repo discovery; `--stealth` sets `no-git-ops: true`. Use cases: non-git VCS (Sapling, Jujutsu, Piper), monorepos, CI/CD, evaluation/testing with ephemeral databases in `/tmp` (README.md:232-240).

## Community, docs, and repo map

- Community UIs and adjacent projects: `docs/community-tools.md`, `docs/related-projects.md` (README.md:202-206).
- Docs links: documentation site, installation, sync concepts, `AGENT_INSTRUCTIONS.md`, Copilot setup, `ARTICLES.md`, protected branches, troubleshooting, FAQ (README.md:244-247).
- Macro components listed by the README (README.md:249-265): `.agent-and-.beads`, `.claude-and-.claude-plugin`, `.devcontainer-and-.githooks`, `.github-and-backend`, `beadserrors-and-cmd`, `docs-and-engdocs`, `examples-and-format`, `integrations-and-internal`, `issueops-and-journalops`, `memoryops-and-npm-package`, `plugins-and-release-gates`, `schema-and-scripts`, `test-and-tests`, `third_party-and-tools`, `winget-and-top-level-files`.

**Covers:** README.md (the only file in chunk 01-overview; no files were truncated).
