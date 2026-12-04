[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .specify
**In one sentence:** The `.specify` directory is the Spec-Driven Development source of truth for CAIPE, holding the constitution, architecture, skills, specs conventions, testing gates, document templates, and bash automation that turn ideas into `docs/docs/specs/<date-slug>/` artifacts and then into code.
## Key points
- `.specify` implements GitHub spec-kit's Spec-Driven Development where specifications are the source of truth and code is the output (`06-specify.md:254`, `06-specify.md:333-337`).
- The governing constitution at `.specify/memory/constitution.md` sets 7 design principles (Worse is Better, YAGNI, Rule of Three, composition, specs-first, CI gates, security-by-default) plus coding, docs, and git conventions (`06-specify.md:919-1011`).
- Feature specs live under `docs/docs/specs/<YYYY-MM-DD-feature-name>/` with `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, `tasks.md`, reached via the `.specify/specs -> ../docs/docs/specs` symlink (`06-specify.md:258-293`, `06-specify.md:671-694`).
- The workflow runs `/speckit.specify` → `/speckit.plan` → `/speckit.tasks` → `/speckit.implement`, with optional clarify/analyze/checklist steps (`06-specify.md:371-403`, `06-specify.md:507-522`).
- Skills are authored once in `.specify/templates/commands/*.md` and copied to `.cursor/commands/` / `.claude/commands/`; generated agent directories must never be edited directly (`06-specify.md:323`, `06-specify.md:588-597`).
- Quality is enforced by 7 gates (spec completeness, unit ≥80%, integration, contract, lint, security, quickstart) exposed through `make` targets (`06-specify.md:771-846`).
- Four bash scripts (`check-prerequisites.sh`, `common.sh`, `create-new-feature.sh`, `setup-plan.sh`, plus truncated `update-agent-context.sh`) resolve feature paths, scaffold branches/specs, and sync agent context files (`06-specify.md:1013-1831`, `06-specify.md:1833-2196`).
---
## .cursorrules — agent working rules
**Covers:** `.specify/.cursorrules` (`06-specify.md:6-243`)

Defines the CAIPE project context (multi-agentic system: Clients → Supervisor → Sub-Agents via A2A → MCP Servers → External APIs) (`06-specify.md:11-25`) and the technology table:

| Component | Stack |
|-----------|-------|
| Agents | Python 3.14, LangGraph, LangChain |
| MCP Servers | FastMCP, httpx |
| Multi-Agent | A2A Protocol (Google), SSE streaming |
| UI | Next.js 16, React 19, Tailwind CSS |
| Deployment | Docker, Kubernetes, Helm |
| Tracing | Langfuse |
| Vector DB | Milvus |

Verbatim conventions (`06-specify.md:89-110`):
```
<type>(<scope>): <description>

Signed-off-by: Name <email@example.com>
```
- Types: `feat`, `fix`, `docs`, `refactor`, `test`, `perf`, `build`, `ci`, `chore` (`06-specify.md:98`).
- DCO sign-off required via `git commit -s -m "feat(agent): add new capability"` (`06-specify.md:100-104`).
- A2A artifact names: `execution_plan_update`, `execution_plan_status_update`, `execution_plan_streaming`, `tool_notification_start`, `tool_notification_end`, `streaming_result`, `partial_result`, `complete_result` (`06-specify.md:65-78`).
- TODO status values: `pending`, `in_progress`, `completed`, `cancelled` (`06-specify.md:168`).
- New-agent layout is `agent.py`, `prompts.py`, `tools.py`, plus `mcp/server.py` + `Dockerfile`, inheriting from `multi_agents/supervisor/` (`06-specify.md:113-130`).
- MCP rules: FastMCP, pagination default 20 / max 100, memory limits, structured responses (`06-specify.md:132-136`).

## Constitution — memory/constitution.md
**Covers:** `.specify/memory/constitution.md` (`06-specify.md:919-1011`)

Seven principles (`06-specify.md:926-961`): I. Worse is Better, II. YAGNI, III. Rule of Three, IV. Composition over Inheritance, V. Specs as Source of Truth (`docs/docs/specs/<YYYY-MM-DD-feature-name>/`), VI. CI Gates Are Non-Negotiable, VII. Security by Default (no secrets in source, validate inputs, defense in depth, treat prompt-injected externals as untrusted).

Verbatim coding practices (`06-specify.md:963-970`):
- **Type hints** — all Python functions must have type hints for parameters and return values
- **Imports at top** — organized by stdlib / third-party / local
- **Error handling** — use specific exceptions, log with context, never swallow silently
- **Docstrings** — required on public functions and classes
- **Logging** — no `print()` in production code; use structured logging (`loguru`)
- **Constants** — named constants over magic numbers and strings

Git conventions: `<type>(<scope>): <description>`, DCO `Signed-off-by: <Name> <email>`, branch prefix `prebuild/<type>/<description>` (`06-specify.md:992-998`). **Version**: 1.0.0 | **Last Amended**: 2026-04-14 (`06-specify.md:1010`).

## ARCHITECTURE.md, SKILLS.md, SPECS.md, TESTING.md, README.md, CHANGELOG.md
**Covers:** `.specify/ARCHITECTURE.md`, `.specify/SKILLS.md`, `.specify/SPECS.md`, `.specify/TESTING.md`, `.specify/README.md`, `.specify/CHANGELOG.md` (`06-specify.md:245-917`)

Seven key architectural decisions (`06-specify.md:325-367`): domain-specialized agents, specification-first, A2A for agent communication (every agent exposes an A2A HTTP endpoint + Agent Card), MCP-only tool access (direct API calls prohibited), LangGraph execution (serializable/checkpoint-compatible state), `.specify/` as institutional memory, progressive autonomy Levels 1–7.

Spec-to-code data flow (`06-specify.md:371-403`):
```text
Engineer/PM idea
      ▼
/speckit.specify <description> → docs/docs/specs/<###>/spec.md
      ▼
/speckit.plan <tech choices> → plan.md, research.md, data-model.md, contracts/
      ▼
/speckit.tasks → tasks.md (parallelizable groups marked [P])
      ▼
/speckit.implement → Source code + tests → CI gates → PR review vs acceptance criteria
```

Skills vs. specs (`06-specify.md:557-565`):

| | Skills | Specs |
|---|--------|-------|
| **Scope** | Reusable across projects | Project/feature specific |
| **Content** | Procedures, best practices, tool usage | Architecture, requirements, design decisions |
| **Location** | `.cursor/commands/`, `.claude/commands/`, etc. | `specs/<###>/` |
| **Audience** | All agents across all projects | Agents working on this project/feature |
| **Overridable** | Yes, by specs | Authoritative for the feature |

Built-in skills table (`06-specify.md:580-586`): Specify `/speckit.specify`, Plan `/speckit.plan`, Tasks `/speckit.tasks`, Implement `/speckit.implement`, Constitution `/speckit.constitution`. Full command table including `/speckit.clarify`, `/speckit.analyze`, `/speckit.checklist`, `/speckit.taskstoissues` (`06-specify.md:523-535`). agentskills.io standard: Markdown + optional YAML frontmatter (`description`, `handoffs`, `scripts`), auditable version-pinned scripts, idempotent where possible (`06-specify.md:567-574`).

Spec lifecycle (`06-specify.md:663-669): `idea → spec.md → plan.md → tasks.md → implementation → production` via `/speckit.specify` / `.plan` / `.tasks`. `spec.md` requires Overview, User Stories (`As a <role>, I want <goal> so that <benefit>`), Acceptance Criteria, NFRs, Out of Scope — and must NOT include implementation details or `[NEEDS CLARIFICATION]` markers (`06-specify.md:697-709`). `plan.md` requires Technical Context, Constitution Check, Project Structure, DB migrations when storage is involved, Implementation Phases, Rationale (`06-specify.md:711-720`). `tasks.md` uses `[ID] [P?] [Story] Description` with `[P]` for parallel and `[Story]` (US1/US2/…) traceability (`06-specify.md:722-729`, `06-specify.md:2595-2599`).

Agent rules (`06-specify.md:743-757`): agents must read constitution + `ARCHITECTURE.md` first, create/update specs before code, verify acceptance criteria, update `ARCHITECTURE.md` on new patterns; must never skip specs, mark tasks done unmet, or contradict a ratified spec without amendment.

Quality gates (`06-specify.md:771-830`): Gate 1 spec completeness (no `[NEEDS CLARIFICATION]`, plan + tasks exist); Gate 2 unit ≥80% (`pytest`/`pytest-cov`, `jest --coverage`); Gate 3 integration for new agents/A2A/MCP/schema/`contracts/` changes; Gate 4 contract tests against real implementation; Gate 5 `ruff` + `eslint`/`prettier`, zero warnings on new code; Gate 6 no secrets, `pip-audit`/`npm audit`, OWASP Top 10, MCP input validation; Gate 7 quickstart + performance goals. `make` targets (`06-specify.md:832-846`): `make lint`, `make lint-fix`, `make test`, `make test-supervisor`, `make test-multi-agents`, `make test-agents`, `make caipe-ui-tests`, `make quick-sanity`. Minimal integration env: `caipe-supervisor` :8080, `agent-github` :8001 (`github` profile), `agent-netutils` :8015 (`netutils-agent` profile) via `docker compose -f docker-compose.dev.yaml --profile github --profile netutils-agent up -d --build` (`06-specify.md:847-863`).

Changelog (`06-specify.md:424-456`): `[0.0.2] — 2026-03-16` consolidated specs/ADRs into `docs/docs/specs/<###-feature-name>/`, made `.specify/specs` a symlink, removed `docs/docs/changes/`; `[0.0.1] — 2026-03-16` added living docs, 10-principle constitution, templates, 5 canonical commands, `memory/constitution.md` symlink, `.cursor/commands/speckit.*.md`.

## Templates
**Covers:** `.specify/templates/agent-file-template.md`, `checklist-template.md`, `constitution-template.md`, `plan-template.md`, `spec-template.md`, `tasks-template.md` (`06-specify.md:2199-2832`)

- `agent-file-template.md` (29 lines): placeholders `[PROJECT NAME]`, `[DATE]`, `[EXTRACTED FROM ALL PLAN.MD FILES]`, `[ACTUAL STRUCTURE FROM PLANS]`, `[ONLY COMMANDS FOR ACTIVE TECHNOLOGIES]`, `[LANGUAGE-SPECIFIC, ONLY FOR LANGUAGES IN USE]`, `[LAST 3 FEATURES AND WHAT THEY ADDED]`, with `<!-- MANUAL ADDITIONS START -->` / `<!-- MANUAL ADDITIONS END -->` preserved section (`06-specify.md:2199-2230`).
- `checklist-template.md` (41 lines): header `[CHECKLIST TYPE] Checklist: [FEATURE NAME]` with Purpose/Created/Feature fields; sample items `CHK001`–`CHK006` that `/speckit.checklist` MUST replace from spec/plan/tasks context (`06-specify.md:2232-2275`).
- `constitution-template.md` (51 lines): placeholders `[PRINCIPLE_1_NAME]`…`[PRINCIPLE_4_NAME]`, `[SECTION_2_NAME]`, `[SECTION_3_NAME]`, `[GOVERNANCE_RULES]`, footer `**Version**: [CONSTITUTION_VERSION] | **Ratified**: [RATIFICATION_DATE] | **Last Amended**: [LAST_AMENDED_DATE]` (`06-specify.md:2277-2330`).
- `plan-template.md` (122 lines): header `# Implementation Plan: [FEATURE]` with `**Branch**: \`[###-feature-name]\` | **Date**: [DATE] | **Spec**: [link]`; Technical Context fields `Language/Version`, `Primary Dependencies`, `Storage`, `Testing`, `Target Platform`, `Project Type`, `Performance Goals`, `Constraints`, `Scale/Scope`; Constitution Check gate before Phase 0; three source layouts (single `src/`, web `backend/`+`frontend/`, mobile `api/`+`ios/`/`android/`); Database-migrations section emitting `db-migration.md` (or `mongodb-migration.md`, `sql-migrations/`) covering required-vs-no-op, schema/indexes, backfills, rollback, environments, else `N/A — no db-migration.md` (`06-specify.md:2332-2456`).
- `spec-template.md` (116 lines): header `# Feature Specification: [FEATURE NAME]` with `**Feature Branch**: \`[###-feature-name]\``, `**Created**: [DATE]`, `**Status**: Draft`, `**Input**: User description: "$ARGUMENTS"`; prioritized independently-testable stories P1/P2/P3 with `**Given**/[initial state], **When**/[action], **Then**/[expected outcome]` scenarios, Edge Cases, `FR-001…FR-007` (incl. `[NEEDS CLARIFICATION]` marking example), Key Entities, `SC-001…SC-004` (`06-specify.md:2458-2576`).
- `tasks-template.md` (252 lines): frontmatter `description: "Task list template for feature implementation"`; prerequisites `plan.md` + `spec.md` (required), `research.md`, `data-model.md`, `contracts/`; phases Setup (T001–T003) → Foundational (T004–T009, blocks all stories) → User Stories P1/P2/P3 (tests-first, models→services→endpoints) → Polish; MVP-first, incremental, and parallel-team strategies (`06-specify.md:2578-2832`).

## Scripts (bash)
**Covers:** `.specify/scripts/bash/check-prerequisites.sh`, `common.sh`, `create-new-feature.sh`, `setup-plan.sh`, `update-agent-context.sh` (`06-specify.md:1013-2196`)

Flag tables (verbatim option names from chunk):

| Script | Flags |
|--------|-------|
| `check-prerequisites.sh` | `--json`, `--require-tasks`, `--include-tasks`, `--paths-only`, `--help`/`-h` (`06-specify.md:1025-1030`) |
| `create-new-feature.sh` | `--json`, `--no-branch`, `--short-name <name>`, `--help`/`-h` (`06-specify.md:1503-1537`) |
| `setup-plan.sh` | `--json`, `--force`, `--help`/`-h` (`06-specify.md:1755-1779`) |
| `update-agent-context.sh` | positional `[agent_type]`: `claude\|gemini\|copilot\|cursor-agent\|qwen\|opencode\|codex\|windsurf\|kilocode\|auggie\|roo\|codebuddy\|amp\|shai\|tabnine\|kiro-cli\|agy\|bob\|vibe\|qodercli\|kimi\|generic`, empty = update all existing (`06-specify.md:1872-1874`) |

Exact behaviors: `check-prerequisites.sh` outputs JSON `{"FEATURE_DIR":"...", "AVAILABLE_DOCS":["..."]}` or text `FEATURE_DIR:...` + `AVAILABLE_DOCS:` with `✓`/`✗` per file, and paths-only `REPO_ROOT/BRANCH/FEATURE_DIR/FEATURE_SPEC/IMPL_PLAN/TASKS`; errors `Feature directory not found… Run /speckit.specify first`, `plan.md not found… Run /speckit.plan first`, `tasks.md not found… Run /speckit.tasks first` (`06-specify.md:1032-1034`, `06-specify.md:1130-1148`, `06-specify.md:1176-1212`). `common.sh` provides `get_repo_root()`, `get_current_branch()` (prefers `$SPECIFY_FEATURE`, then git, then newest `docs/docs/specs/<date>-*` dir, fallback `main`), `has_git()`, `check_feature_branch()` (requires `^[0-9]{4}-[0-9]{2}-[0-9]{2}-` unless `SPECKIT_SKIP_BRANCH_CHECK=1`), `get_feature_dir()` → `$1/docs/docs/specs/$2`, `find_feature_dir_by_prefix()`, `get_feature_paths()` emitting `REPO_ROOT/CURRENT_BRANCH/HAS_GIT/FEATURE_DIR/FEATURE_SPEC/IMPL_PLAN/TASKS/RESEARCH/DATA_MODEL/QUICKSTART/CONTRACTS_DIR`, `resolve_template()` priority `overrides/` → `presets/<id>/` (by `.registry` priority) → `extensions/*/` → core (`06-specify.md:1218-1481`). `create-new-feature.sh` finds repo root via `.git`/`.specify` markers, filters stop words + `<3`-char words for branch suffix (max 3–4 words), prefixes `YYYY-MM-DD`, enforces GitHub 244-byte branch limit with word-boundary truncation, supports `--no-branch` (stays on current branch, exports `SPECIFY_FEATURE`), copies `spec-template` to `$FEATURE_DIR/spec.md` (`06-specify.md:1559-1745`). `setup-plan.sh` copies `plan-template` to `$IMPL_PLAN` unless it exists (overwrite only with `--force`), outputs `FEATURE_SPEC/IMPL_PLAN/SPECS_DIR/BRANCH/HAS_GIT` (`06-specify.md:1793-1830`). `update-agent-context.sh` parses `**Language/Version**`, `**Primary Dependencies**`, `**Storage**`, `**Project Type**` from `plan.md` (ignoring `NEEDS CLARIFICATION`/`N/A`), maps Python→`cd src && pytest && ruff check .`, Rust→`cargo test && cargo clippy`, JS/TS→`npm test && npm run lint`, and writes `CLAUDE.md/GEMINI.md/.github/agents/copilot-instructions.md/.cursor/rules/specify-rules.md/QWEN.md/AGENTS.md` (+ Windsurf/Kilo/Auggie/Roo/CodeBuddy/Qoder/SHAI/Tabnine/Kiro/Agy/Bob/Vibe/Kimi or generic) from `agent-file-template.md` preserving manual additions (`06-specify.md:1895-2129`).

Truncation note: the chunk truncates `.specify/scripts/bash/update-agent-context.sh` (809 lines) at `Convert \n sequences to actual newlines` with `... (truncated, 15746 more characters)` (`06-specify.md:2195-2196`); content beyond that point is not described here instead of guessed.

**Covers:** `.specify/.cursorrules`, `.specify/ARCHITECTURE.md`, `.specify/CHANGELOG.md`, `.specify/README.md`, `.specify/SKILLS.md`, `.specify/SPECS.md`, `.specify/TESTING.md`, `.specify/memory/constitution.md`, `.specify/scripts/bash/check-prerequisites.sh`, `.specify/scripts/bash/common.sh`, `.specify/scripts/bash/create-new-feature.sh`, `.specify/scripts/bash/setup-plan.sh`, `.specify/scripts/bash/update-agent-context.sh` (truncated in chunk), `.specify/templates/agent-file-template.md`, `.specify/templates/checklist-template.md`, `.specify/templates/constitution-template.md`, `.specify/templates/plan-template.md`, `.specify/templates/spec-template.md`, `.specify/templates/tasks-template.md`
