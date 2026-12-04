[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .cursor
**In one sentence:** The `.cursor` component configures Cursor IDE with nine `speckit.*` slash-commands implementing a spec-driven workflow plus a git guard hook and three always/conditional rules.
## Key points
- Provides nine slash-commands under `.cursor/commands/` covering the full lifecycle `specify → clarify → plan → tasks → checklist → analyze → implement → taskstoissues` plus `constitution` (`.cursor/commands/speckit.specify.md:1`, `.cursor/commands/speckit.taskstoissues.md:2`).
- `speckit.analyze` is strictly read-only and runs only after `/speckit.tasks` produces `tasks.md`, treating `.specify/memory/constitution.md` as non-negotiable with constitution conflicts auto-CRITICAL (`.cursor/commands/speckit.analyze.md:19`, `.cursor/commands/speckit.analyze.md:15`, `.cursor/commands/speckit.analyze.md:21`).
- `speckit.checklist` generates "Unit Tests for English" that validate requirements quality (completeness/clarity/consistency/measurability/coverage), never implementation behavior, writing `FEATURE_DIR/checklists/[domain].md` with `CHK001`-style IDs (`.cursor/commands/speckit.checklist.md:7`, `.cursor/commands/speckit.checklist.md:99`, `.cursor/commands/speckit.checklist.md:91-97`).
- `speckit.clarify` asks at most 5 sequential questions (multiple-choice A–E or `<=5 words` short answer) and integrates each accepted answer into the spec under `## Clarifications` / `### Session YYYY-MM-DD` (`.cursor/commands/speckit.clarify.md:91`, `.cursor/commands/speckit.clarify.md:139-141`).
- `speckit.implement` gates on checklist status (`- [ ]` vs `- [X]` counts, PASS only at 0 incomplete) and on ignore-file verification per tech stack, then executes `tasks.md` phases Setup → Tests → Core → Integration → Polish with `[P]` parallel markers and `[X]` completion marking (`.cursor/commands/speckit.implement.md:52-62`, `.cursor/commands/speckit.implement.md:92`, `.cursor/commands/speckit.implement.md:135-161`).
- `speckit.specify` confirms branch creation before running `create-new-feature.sh --short-name --json` (date-prefixed branch, `--no-branch` opt-out) and caps `[NEEDS CLARIFICATION]` markers at 3 (`.cursor/commands/speckit.specify.md:39-45`, `.cursor/commands/speckit.specify.md:48-56`, `.cursor/commands/speckit.specify.md:75`).
- A `beforeShellExecution` hook (`.cursor/hooks.json:7`) runs `.cursor/hooks/guard-git-branch-ops.sh`, which fails open and prompts (`permission: ask`) on branch-pointer mutations, branch delete/rename/force, force-push, and pushes to `main`/`master` while allowing read-only git and `git worktree` (`.cursor/hooks/guard-git-branch-ops.sh:7-9`, `.cursor/hooks/guard-git-branch-ops.sh:40-57`).
- Three rules ship: `safe-git-worktree.mdc` (`alwaysApply: true`) mandates `git fetch origin <base>`, `git status` checks, and `prebuild/` branch prefix; `specify-rules.mdc` (`alwaysApply: true`, `globs: ["**/*"]`) carries auto-generated tech stacks and `npm test && npm run lint`; `docker-compose-first-install.mdc` (`alwaysApply: false`) pins the OSS first-launch Compose path (`.cursor/rules/safe-git-worktree.mdc:3`, `.cursor/rules/specify-rules.mdc:3-4`, `.cursor/rules/docker-compose-first-install.mdc:3`).
---
## Commands — `speckit.*` slash-commands
All commands take user input via `$ARGUMENTS` and require it be considered before proceeding (`.cursor/commands/speckit.analyze.md:8`, `.cursor/commands/speckit.checklist.md:29`, `.cursor/commands/speckit.clarify.md:6`, `.cursor/commands/speckit.constitution.md:7`, `.cursor/commands/speckit.implement.md:6`, `.cursor/commands/speckit.plan.md:13`, `.cursor/commands/speckit.specify.md:18`, `.cursor/commands/speckit.tasks.md:11`, `.cursor/commands/speckit.taskstoissues.md:7`).

| Command file | `description` frontmatter | `handoffs` / `tools` |
|---|---|---|
| `.cursor/commands/speckit.analyze.md:2` | `Perform a non-destructive cross-artifact consistency and quality analysis across spec.md, plan.md, and tasks.md after task generation.` | none declared |
| `.cursor/commands/speckit.checklist.md:2` | `Generate a custom checklist for the current feature based on user requirements.` | none declared |
| `.cursor/commands/speckit.clarify.md:2` | `Identify underspecified areas in the current feature spec by asking up to 5 highly targeted clarification questions and encoding answers back into the spec.` | `Build Technical Plan → agent: speckit.plan` (`.cursor/commands/speckit.clarify.md:3-6`) |
| `.cursor/commands/speckit.constitution.md:2` | `Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync.` | `Build Specification → agent: speckit.specify` (`.cursor/commands/speckit.constitution.md:3-6`) |
| `.cursor/commands/speckit.implement.md:2` | `Execute the implementation plan by processing and executing all tasks defined in tasks.md` | none declared |
| `.cursor/commands/speckit.plan.md:2` | `Execute the implementation planning workflow using the plan template to generate design artifacts.` | `Create Tasks → agent: speckit.tasks (send: true)`; `Create Checklist → agent: speckit.checklist` (`.cursor/commands/speckit.plan.md:3-10`) |
| `.cursor/commands/speckit.specify.md:2` | `Create or update the feature specification from a natural language feature description.` | `Build Technical Plan → agent: speckit.plan`; `Clarify Spec Requirements → agent: speckit.clarify (send: true)` (`.cursor/commands/speckit.specify.md:3-10`) |
| `.cursor/commands/speckit.tasks.md:2` | `Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts.` | `Analyze For Consistency → agent: speckit.analyze (send: true)`; `Implement Project → agent: speckit.implement (send: true)` (`.cursor/commands/speckit.tasks.md:3-9`) |
| `.cursor/commands/speckit.taskstoissues.md:2` | `Convert existing tasks into actionable, dependency-ordered GitHub issues for the feature based on available design artifacts.` | `tools: ['github/github-mcp-server/issue_write']` (`.cursor/commands/speckit.taskstoissues.md:3`) |

Quoting behavior rule repeated verbatim across commands (`.cursor/commands/speckit.analyze.md:34`, `.cursor/commands/speckit.checklist.md:37`, `.cursor/commands/speckit.implement.md:50`, `.cursor/commands/speckit.tasks.md:58`):
> `For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").`

### speckit.analyze — read-only cross-artifact analysis
Strictly read-only: `Do **not** modify any files. Output a structured analysis report.` (`.cursor/commands/speckit.analyze.md:19`). Initializes via (`.cursor/commands/speckit.analyze.md:27`):
```sh
.specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
```
Derives `SPEC = FEATURE_DIR/spec.md`, `PLAN = FEATURE_DIR/plan.md`, `TASKS = FEATURE_DIR/tasks.md` (`.cursor/commands/speckit.analyze.md:29-31`). Detection passes are Duplication, Ambiguity, Underspecification, Constitution Alignment, Coverage Gaps, Inconsistency (`.cursor/commands/speckit.analyze.md:80-112`), capped at `50 findings total` (`.cursor/commands/speckit.analyze.md:78`). Severity heuristic (`.cursor/commands/speckit.analyze.md:114-121):
| Severity | Meaning |
|---|---|
| CRITICAL | Violates constitution MUST, missing core spec artifact, or zero-coverage requirement blocking baseline |
| HIGH | Duplicate/conflicting requirement, ambiguous security/performance attribute, untestable acceptance criterion |
| MEDIUM | Terminology drift, missing non-functional task coverage, underspecified edge case |
| LOW | Style/wording, minor redundancy not affecting execution order |
Report header is `## Specification Analysis Report` with columns `ID | Category | Severity | Location(s) | Summary | Recommendation` plus Coverage Summary, Constitution Alignment Issues, Unmapped Tasks, and Metrics (Total Requirements, Total Tasks, Coverage %, Ambiguity/Duplication/Critical counts) (`.cursor/commands/speckit.analyze.md:123-152`).

### speckit.checklist — unit tests for requirements
Purpose statement verbatim (`.cursor/commands/speckit.checklist.md:7`):
> `Checklists are **UNIT TESTS FOR REQUIREMENTS WRITING** - they validate the quality, clarity, and completeness of requirements in a given domain.`
Prohibited (implementation-testing) vs required (requirements-quality) patterns (`.cursor/commands/speckit.checklist.md:191-199`):
- `🚫 ABSOLUTELY PROHIBITED`: items starting with `Verify/Test/Confirm/Check` + behavior; `Click/navigate/render/load/execute`; test cases/QA procedures; implementation details.
- `✅ REQUIRED PATTERNS`: `Are [requirement type] defined/specified/documented for [scenario]?`; `Is [vague term] ...?`
Traceability minimum: `≥80% of items MUST include at least one traceability reference` (`[Spec §X.Y]`, `[Gap]`, `[Ambiguity]`, `[Conflict]`, `[Assumption]`) (`.cursor/commands/speckit.checklist.md:173-175`). Content cap: `> 40` raw candidates prioritized by risk/impact with near-duplicate merging (`.cursor/commands/speckit.checklist.md:185-188`).

### speckit.clarify — 5-question disambiguation loop
Scans taxonomy: Functional Scope, Domain & Data Model, Interaction & UX, Non-Functional Quality Attributes, Integration & Dependencies, Edge Cases, Constraints & Tradeoffs, Terminology, Completion Signals, Misc/Placeholders (`.cursor/commands/speckit.clarify.md:56-104`). Queue max 5, each multiple-choice (2–5 options) or short answer `<=5 words` (`.cursor/commands/speckit.clarify.md:110-114`). Presents exactly one question at a time with `**Recommended:** Option [X] - <reasoning>` and table `Option | Description` (`.cursor/commands/speckit.clarify.md:121-140`). Persists per answer: `- Q: <question> → A: <final answer>` under `## Clarifications` / `### Session YYYY-MM-DD`, then patches the matching spec section (`.cursor/commands/speckit.clarify.md:157-173`).

### speckit.constitution — template fill + propagation
Operates on `.specify/memory/constitution.md` initialized from `.specify/templates/constitution-template.md`, replacing `[ALL_CAPS_IDENTIFIER]` tokens (`.cursor/commands/speckit.constitution.md:21-29`). Version bump rules (`.cursor/commands/speckit.constitution.md:35-39):
| Bump | Trigger |
|---|---|
| MAJOR | Backward-incompatible governance/principle removals or redefinitions |
| MINOR | New principle/section added or materially expanded guidance |
| PATCH | Clarifications, wording, typo fixes, non-semantic refinements |
Propagates to `plan-template.md`, `spec-template.md`, `tasks-template.md`, `commands/*.md`, and runtime docs (`README.md`, `docs/quickstart.md`) (`.cursor/commands/speckit.constitution.md:47-52`). Emits Sync Impact Report as HTML comment plus summary with `docs: amend constitution to vX.Y.Z` commit message (`.cursor/commands/speckit.constitution.md:54-73`).

### speckit.plan — two-phase design
Setup via `.specify/scripts/bash/setup-plan.sh --json` parsing `FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH` (`.cursor/commands/speckit.plan.md:23`). Phase 0 writes `research.md` with `Decision / Rationale / Alternatives considered` per `NEEDS CLARIFICATION` (`.cursor/commands/speckit.plan.md:41-62`); Phase 1 writes `data-model.md`, `contracts/`, `quickstart.md`, plus `db-migration.md` when Storage ≠ N/A, then runs `.specify/scripts/bash/update-agent-context.sh cursor-agent` (`.cursor/commands/speckit.plan.md:64-91`).

### speckit.specify — branch + spec creation
Branch-name confirmation phrasing verbatim (`.cursor/commands/speckit.specify.md:42`):
> `"I'll create a new branch named '<proposed-branch-name>' for this spec. Reply 'no branch' (or 'stay on current branch') if you'd rather keep spec edits on '<current-branch>'."`
Creation examples (`.cursor/commands/speckit.specify.md:48-50):
```sh
.specify/scripts/bash/create-new-feature.sh "$ARGUMENTS" --json --short-name "user-auth" "Add user authentication"
.specify/scripts/bash/create-new-feature.sh "$ARGUMENTS" --json --no-branch --short-name "user-auth" "Add user authentication"
```
Flags: `--json` always; `--short-name` always; `--no-branch` only on decline; `Do NOT pass --number` (`.cursor/commands/speckit.specify.md:52-56`). Quality gate writes `FEATURE_DIR/checklists/requirements.md` and allows max 3 validation iterations (`.cursor/commands/speckit.specify.md:93-144`).

### speckit.tasks / implement / taskstoissues — execution tail
`speckit.tasks` requires `plan.md` + `spec.md`, optional `data-model.md`, `contracts/`, `research.md`, `quickstart.md`, and emits phases Setup → Foundational → User Stories (P1, P2, P3…) → Polish with format `- [ ] [TaskID] [P?] [Story?] Description with file path` (`.cursor/commands/speckit.tasks.md:60-88`, `.cursor/commands/speckit.tasks.md:137-164`). `speckit.implement` checks `hooks.before_implement` / `hooks.after_implement` in `.specify/extensions.yml` (only `enabled: true`, conditions left to HookExecutor) (`.cursor/commands/speckit.implement.md:16-46`, `.cursor/commands/speckit.implement.md:172-199`); `speckit.tasks` checks `hooks.before_tasks` / `hooks.after_tasks` the same way (`.cursor/commands/speckit.tasks.md:37-67`, `.cursor/commands/speckit.tasks.md:114-141`). `taskstoissues` runs `check-prerequisites.sh --json --require-tasks --include-tasks`, reads `git config --get remote.origin.url`, proceeds only on GitHub URLs, and creates one issue per task via the GitHub MCP server (`.cursor/commands/speckit.taskstoissues.md:16-30`).

## Hooks — git guard
`.cursor/hooks.json:1-9` registers version 1 with a single `beforeShellExecution` entry:
```json
{ "command": ".cursor/hooks/guard-git-branch-ops.sh" }
```
Guard script behavior (`.cursor/hooks/guard-git-branch-ops.sh:1-9`): `beforeShellExecution` hook that fails open on parse/tooling errors. It extracts `.command` via `jq`, allows when no `git` invocation matches `(^|[^[:alnum:]])git([[:space:]]|$)` (`.cursor/hooks/guard-git-branch-ops.sh:25-29`). Ask-triggers (`.cursor/hooks/guard-git-branch-ops.sh:40-57`):
| Pattern | Ask message |
|---|---|
| `git checkout\|switch\|reset\|restore\|stash\|clean\|rebase\|merge` | move branch / overwrite edits; review or use worktree |
| `git branch (-dDmM\|--delete\|--move\|--force\|-f)` | deletes/renames/force-updates branch |
| `git push --force(\|-with-lease\|-f)` | force-push rewrites remote history |
| `git push … (main\|master)` | pushes to protected branch; use feature branch |
Everything else (status, log, diff, show, fetch, worktree, add, commit, normal feature-branch push) is allowed (`.cursor/hooks/guard-git-branch-ops.sh:59-61`).

## Rules — safe git, compose first-install, specify guidelines
`safe-git-worktree.mdc` (`alwaysApply: true`, `.cursor/rules/safe-git-worktree.mdc:3`) motivates with a stale-`main` (37 commits behind) rewriting ~3,800 `docs/` files (`.cursor/rules/safe-git-worktree.mdc:8-10`). Mandates `git fetch origin <base>`, branching from `origin/main`, `git status` before mutation, never pushing to shared branches or rewriting shared history, and `prebuild/` prefix for CI image builds (`.cursor/rules/safe-git-worktree.mdc:14-27`). Isolation recipe verbatim (`.cursor/rules/safe-git-worktree.mdc:36-42`): `git fetch origin main; git worktree add /tmp/caipe-<task> origin/main -b prebuild/<feat-branch>`; read-only via `git show <ref>:<path>` / `git diff` / `git log` (`.cursor/rules/safe-git-worktree.mdc:66-70`).
`docker-compose-first-install.mdc` (`alwaysApply: false`, `.cursor/rules/docker-compose-first-install.mdc:3`) delegates to `.claude/skills/docker-compose-first-install/SKILL.md` when Compose/env/release-image/Keycloak/OpenFGA/RAG/first-launch changes occur (`.cursor/rules/docker-compose-first-install.mdc:7-9`), with required OSS path (`.cursor/rules/docker-compose-first-install.mdc:13-19`):
```bash
cp .env.example .env
COMPOSE_PROFILES="mcp-servers,caipe-ui-prod,rbac,caipe-supervisor,dynamic-agents,rag,caipe-mongodb,web_ingestor" docker compose --env-file .env -f docker-compose.yaml up -d
```
`specify-rules.mdc` (`globs: ["**/*"]`, `alwaysApply: true`, `.cursor/rules/specify-rules.mdc:3-4`) is auto-generated (last updated 2026-05-20) listing Active Technologies per feature ID, `src/` + `tests/` structure, `npm test && npm run lint`, TypeScript/React 19 style, Recent Changes, and `<!-- MANUAL ADDITIONS START/END -->` markers (`.cursor/rules/specify-rules.mdc:5-63`).

Truncated in chunk: `speckit.checklist.md` body cuts mid-sentence at `Is [vague ter` (chunk `03-cursor.md:398`, file line ~201 of 296); `speckit.specify.md` body cuts at `Limit clarifications: Maximum 3 [NEEDS CLARIFIC` (chunk `03-cursor.md:1189`, file line ~206 of 247). Contents beyond those points are not claimed here.

**Covers:** `.cursor/commands/speckit.analyze.md`, `.cursor/commands/speckit.checklist.md`, `.cursor/commands/speckit.clarify.md`, `.cursor/commands/speckit.constitution.md`, `.cursor/commands/speckit.implement.md`, `.cursor/commands/speckit.plan.md`, `.cursor/commands/speckit.specify.md`, `.cursor/commands/speckit.tasks.md`, `.cursor/commands/speckit.taskstoissues.md`, `.cursor/hooks/guard-git-branch-ops.sh`, `.cursor/hooks.json`, `.cursor/rules/docker-compose-first-install.mdc`, `.cursor/rules/safe-git-worktree.mdc`, `.cursor/rules/specify-rules.mdc`
