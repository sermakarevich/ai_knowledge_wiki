[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .claude
**In one sentence:** The `.claude` directory configures Claude Code agent behavior for the Prefect repo via a slash command, a session-start hook, settings, and four skills plus two doc templates.
## Key points
- Provides a `/repro` slash command (`.claude/commands/repro.md:1-29`) that builds a minimal reproduction script named by issue number in a gitignored `repros/` directory (`.claude/commands/repro.md:23`).
- Registers a `SessionStart` hook in `.claude/settings.json:4-9` that runs `$CLAUDE_PROJECT_DIR/.claude/hooks/symlink-agents-to-claude.sh` on every session start (`.claude/settings.json:6-10`).
- The hook script symlinks every `AGENTS.md` to a sibling `CLAUDE.md` (`.claude/hooks/symlink-agents-to-claude.sh:7-9`), skipping regular files and preserving existing correct symlinks (`.claude/hooks/symlink-agents-to-claude.sh:12-21`).
- The `agents-md-sync` skill audits branch diffs against the `AGENTS.md` hierarchy for accuracy, signal-density, missing-invariant, structural, command, convention, description, and hierarchy drift (`.claude/skills/agents-md-sync/SKILL.md:191-244`).
- The `backlog-management` skill drives batch (25–100 issues) read-only-first GitHub backlog triage restricted to open-source repos with one primary action per issue (`.claude/skills/backlog-management/SKILL.md:23-33`, `.claude/skills/backlog-management/SKILL.md:385-394`).
- The `document-changes` skill maps source diffs to stale/missing/broken-example doc findings with report (local) versus edit (CI) modes, excluding auto-generated paths (`.claude/skills/document-changes/SKILL.md:479-481`, `.claude/skills/document-changes/SKILL.md:544-548`).
- The `write-docs` skill is the prerequisite authority for all doc edits, covering Mintlify components, frontmatter keywords, `docs/docs.json` registration, snippets, and `pmd-metadata` test directives (`.claude/skills/write-docs/SKILL.md:484-486`, `.claude/skills/write-docs/SKILL.md:739-768`).
---
## Commands: repro
Reproduces a reported bug from a GitHub issue (`.claude/commands/repro.md:10-14`):

```md
description: Reproduce a bug in the Prefect codebase.
argument-hint: "[the gh issue link or issue number]"
```

Workflow (`.claude/commands/repro.md:14-36`):
1. `use gh to read and understand the following github issue: $1` — read body plus all comments.
2. `rg` `docs/` for relevant documentation before reproducing.
3. If `repros/` exists, `rg` it for relevant SDK usage.
4. Create `repros/<issue-number>.py` (e.g. `1234.py`); `repros/` is in `.git/info/exclude`, so never reference it in a PR body — instead embed the full script in a `<details>` Python snippet.
5. For external dependencies, inline them with `uv` script metadata and run with the editable Prefect install:
```python
# ///script
# dependencies = ["pandas", "numpy"]
# ///
# rest of script
```
```bash
uv run --with-editable . repros/1234.py
```
6. Read `src/prefect` (or `src/integrations`) to ground the repro in implementation details.

## Hooks and settings
`settings.json` declares only one hook table (`.claude/settings.json:1-16`):

| Key | Value |
|---|---|
| `$schema` | `https://json.schemastore.org/claude-code-settings.json` |
| `hooks.SessionStart[0].hooks[0].type` | `command` |
| `hooks.SessionStart[0].hooks[0].command` | `$CLAUDE_PROJECT_DIR/.claude/hooks/symlink-agents-to-claude.sh` |

The hook script (`.claude/hooks/symlink-agents-to-claude.sh:1-26`):
```bash
#!/usr/bin/env bash
set -euo pipefail
cd "${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel)}"
find . \( -name .venv -o -name node_modules -o -name .git -o -name __pycache__ \) -prune \
    -o -name AGENTS.md -print | while read -r agents_file; do
    dir=$(dirname "$agents_file")
    claude_link="$dir/CLAUDE.md"
    ...
    ln -s AGENTS.md "$claude_link"
    echo "Created symlink: $claude_link -> AGENTS.md"
done
```
Behaviors (`.claude/hooks/symlink-agents-to-claude.sh:12-21`): if `$claude_link` is already a symlink to `AGENTS.md`, print `Already linked` and continue; if it is a regular file, print `Skipped (regular file exists)` and continue; otherwise remove a wrong symlink and create `CLAUDE.md -> AGENTS.md`. Pruned directories: `.venv`, `node_modules`, `.git`, `__pycache__`.

## Skills: agents-md-sync
Frontmatter (`.claude/skills/agents-md-sync/SKILL.md:92-94`):

| Field | Value |
|---|---|
| `name` | `agents-md-sync` |
| `description` | Analyze code changes on the current branch and recommend updates to AGENTS.md files … Trigger whenever the user mentions syncing, updating, or checking AGENTS.md files, or when they're about to create a PR … |

Core rules (`.claude/skills/agents-md-sync/SKILL.md:99-130`):
- Treat `AGENTS.md` files as operating manuals for future agents, not changelogs.
- Use before creating a PR, after a merge to main, or on explicit request.
- Diff selection: `git diff main...HEAD --name-status` on a feature branch; `gh pr diff <number>` after a merge; diff against main on explicit check.
- Territory rule: each `AGENTS.md` owns its directory and subdirectories unless a child has its own (e.g. `src/prefect/server/api/flows.py` owned by `src/prefect/server/AGENTS.md`).

New-file gate (`.claude/skills/agents-md-sync/SKILL.md:134-147`): recommend a new `AGENTS.md` only with a real ownership boundary plus hidden conventions/contracts/pitfalls plus durability; size (5+ files) or sibling `AGENTS.md` files alone are never sufficient.

Hierarchy rules (`.claude/skills/agents-md-sync/SKILL.md:185-189`): least-common-ancestor placement (shared sibling knowledge moves to parent; parent-only detail for one child moves down) and upward propagation (child changes may require parent cross-reference or re-summary).

Finding categories checked per file (`.claude/skills/agents-md-sync/SKILL.md:193-244`): Accuracy, Signal density, Missing invariants, Structural drift, Command drift, Convention drift, Description drift, Hierarchy drift. Report format groups by file with What's stale / Why / Suggested fix, and offers Apply fixes versus follow-up PR (`.claude/skills/agents-md-sync/SKILL.md:264-308`).

## Skills: backlog-management
Frontmatter (`.claude/skills/backlog-management/SKILL.md:314-316`): `name: backlog-management`, batch backlog cleanup/stale review/duplicate pruning/missing-info follow-up, especially `PrefectHQ/prefect`. Scope is open-source repos only with public contributor language (`.claude/skills/backlog-management/SKILL.md:323-327`).

| Parameter | Value |
|---|---|
| Default batch | 25–100 issues (`.claude/skills/backlog-management/SKILL.md:331`) |
| Default mode | read-only, propose actions first; edit only after approval (`.claude/skills/backlog-management/SKILL.md:332-333`) |
| Review depth | Two passes: Pass 1 sweep-classify, Pass 2 dig-in on `close-not-planned`/`close-duplicate` only (`.claude/skills/backlog-management/SKILL.md:346-350`) |

Primary action set — exactly one per issue (`.claude/skills/backlog-management/SKILL.md:387-394`): `keep-open`, `needs:details`, `needs:mre`, `status:stale`, `close-duplicate`, `close-not-planned`. Pass-2 close evidence requires architecture/status check, concrete links, counterevidence, and `low`/`medium`/`high` confidence; otherwise downgrade to `needs:details` / `needs:mre` / `status:stale` / `keep-open` (`.claude/skills/backlog-management/SKILL.md:353-365`).

Candidate queries (`.claude/skills/backlog-management/SKILL.md:378-383`):
```bash
gh issue list --repo PrefectHQ/prefect --search "is:open is:issue no:assignee sort:updated-asc" --limit 100
gh issue list --repo PrefectHQ/prefect --search "is:open is:issue label:status:stale sort:updated-asc" --limit 100
gh issue list --repo PrefectHQ/prefect --search "is:open is:issue label:bug -label:needs:mre sort:updated-asc" --limit 100
gh issue list --repo PrefectHQ/prefect --search "is:open is:issue label:needs:details sort:updated-asc" --limit 100
```
UI replatform exception (`.claude/skills/backlog-management/SKILL.md:367-372`): legacy `ui/` vs React `ui-v2/` — do not close legacy-UI issues on age/drift alone until `ui-v2` GA; default `keep-open`. Real labels include `needs:details`, `needs:mre`, `status:stale`, `needs:triage`, `question`, `bug`, `enhancement`, `good first issue`, `blocked`, `status:exempt` (`.claude/skills/backlog-management/SKILL.md:412-421`); verify with `gh label list --repo PrefectHQ/prefect --limit 30`.

## Skills: document-changes
Frontmatter (`.claude/skills/document-changes/SKILL.md:468-470`): `name: document-changes`, trigger on "doc changes" / "docs update" / "check docs" / "document changes". Modes (`.claude/skills/document-changes/SKILL.md:479-481`):

| Mode | Behavior |
|---|---|
| Report (default, local) | Structured report with suggested fixes; offer to apply |
| Edit (CI) | Directly fix existing pages; do not create new pages, flag as PR-body recommendations |

Prerequisite (`.claude/skills/document-changes/SKILL.md:486`): read `.claude/skills/write-docs/SKILL.md` before any edit. Diff scope (`.claude/skills/document-changes/SKILL.md:494-507`): `git diff main...HEAD --name-status`, `git diff main...HEAD -- 'src/prefect/' 'src/integrations/'`, or `/tmp/diff.patch` in CI; skip `**/tests/**`, `.github/`, `docs/`/`*.md`/`*.mdx`, lockfiles, `ui-v2/`. API-surface extraction covers signatures, CLI (`@app.command()`/click/typer), settings (`Setting`/`Field`), behavioral changes; skips `_`-private/`_internal`, type-only, import-only, pure refactors (`.claude/skills/document-changes/SKILL.md:511-538`).

Never search, flag, or edit auto-generated paths (`.claude/skills/document-changes/SKILL.md:544-548`): `docs/v3/api-ref/` (via `scripts/generate_api_ref.py`, `scripts/generate_settings_ref.py`), `docs/v3/examples/` (via `scripts/generate_example_pages.py`), any file with `This page is generated by` / `automatically generated`. Finding kinds: Stale, Missing, Broken examples (`.claude/skills/document-changes/SKILL.md:558-574`); CI quality gate requires write-docs tone, Mintlify (not Markdown admonitions), preserved frontmatter, no `docs/docs.json` membership change, valid code blocks, minimal diff (`.claude/skills/document-changes/SKILL.md:626-631`).

## Skills: write-docs and templates
Frontmatter (`.claude/skills/write-docs/SKILL.md:656-657`): `name: write-docs`, covers Mintlify components and code-example testing; structural context (layout, navigation, links, dev commands) lives in `docs/AGENTS.md` (`.claude/skills/write-docs/SKILL.md:662`).

Page-type map (`.claude/skills/write-docs/SKILL.md:668-714`):

| Path | Purpose |
|---|---|
| `v3/get-started/` | Linear onboarding; `<Steps>`, `<Tabs>` Cloud vs self-hosted |
| `v3/concepts/` | What/why mental model; short example first, link to how-tos |
| `v3/how-to-guides/` | Single-goal how-tos; subcategories `workflows/`, `deployments/`, `deployment_infra/`, `automations/`, `cloud/`, `configuration/`, `ai/`, `migrate/`, `self-hosted/` |
| `v3/advanced/` | Long in-depth pages for experienced users |
| `v3/examples/` | Auto-generated, do not edit; source is top-level `examples/*.py` + `just generate-examples` |
| `integrations/` | Per-integration `index.mdx` install/blocks/capabilities pattern |
| `v3/api-ref/` | Auto-generated Python/CLI/REST reference, do not edit |
| `v3/release-notes/` | `oss/` + `cloud/` + `integrations/` changelogs |
| `contribute/` | Dev-environment, docs, integration, style guides |

New-page rules (`.claude/skills/write-docs/SKILL.md:720-728`): update existing page for variations; new page only for distinct goals; new subdirectory only for multi-page themes, registered in `navigation.tabs` of `docs/docs.json` with an `index.mdx` (`.claude/skills/write-docs/SKILL.md:753-773`). Every page needs 3–5 lowercase `keywords` frontmatter terms not repeating title/description (`.claude/skills/write-docs/SKILL.md:741-749`). Templates live in the skill dir: `template-howto.mdx` and `template-concept.mdx` (`.claude/skills/write-docs/SKILL.md:732-736`); their verbatim frontmatter is `title: How to [verb] [thing]` / `sidebarTitle: [Verb] [thing]` (`.claude/skills/write-docs/template-howto.mdx:951-954`) and `title: [Concept name]` (`.claude/skills/write-docs/template-concept.mdx:908-911`).

Mintlify components required instead of Markdown admonitions (`.claude/skills/write-docs/SKILL.md:777-781`): `<Note>`, `<Warning>`, `<Tip>`, `<Info>`, `<Accordion title>`, `<Tabs>`/`<Tab title>`, `<Steps>`/`<Step title>`, `<CardGroup cols>`/`<Card title icon href>`, `<CodeGroup>`, plus `snippets/installation.mdx` and `snippets/resource-management/` imports. Untestable blocks get `{/* pmd-metadata: notest */}` on the preceding line (`.claude/skills/write-docs/SKILL.md:850`); `continuation` shares namespace across blocks (`.claude/skills/write-docs/SKILL.md:888`). Local test commands (`.claude/skills/write-docs/SKILL.md:866-871`):
```bash
PREFECT_HOME=$(pwd) uv run prefect server start &
PREFECT_API_URL="http://127.0.0.1:4200/api" uv run --group markdown-docs pytest docs/ -m markdown-docs
```
Note: the chunk truncates `.claude/skills/agents-md-sync/SKILL.md` after its step-6 offer (~254-line file, remainder not provided) and `.claude/skills/write-docs/SKILL.md` after the `continuation` example (~350-line file, remainder not provided); claims above use only the visible portion.

**Covers:** `.claude/commands/repro.md`, `.claude/hooks/symlink-agents-to-claude.sh`, `.claude/settings.json`, `.claude/skills/agents-md-sync/SKILL.md`, `.claude/skills/backlog-management/SKILL.md`, `.claude/skills/document-changes/SKILL.md`, `.claude/skills/write-docs/SKILL.md`, `.claude/skills/write-docs/template-concept.mdx`, `.claude/skills/write-docs/template-howto.mdx`
