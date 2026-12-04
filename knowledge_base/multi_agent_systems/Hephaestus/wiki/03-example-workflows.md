[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# example_workflows
**In one sentence:** `example_workflows` ships five ready-to-launch Hephaestus workflows (bug fix, documentation generation, feature development, index repo, PRD-to-software), each as a package of `Phase` objects plus a `WorkflowConfig` board and a `LaunchTemplate` form.
## Key points
- Package root `example_workflows/__init__.py:8-14` declares the directory a container of "example workflow configurations and phase definitions" demonstrating Hephaestus use cases.
- `bug_fix` is a 3-phase loop (`PHASE_1_REPRODUCE`, `PHASE_2_FIX`, `PHASE_3_VERIFY` exported as `BUG_FIX_PHASES` in `bug_fix/phases.py:1449-1453`) that reproduces, minimally fixes with a regression test, then verifies or routes back to a new Phase 2 task.
- `documentation_generation` is a 2-phase fan-out (`PHASE_1_DOCUMENTATION_DISCOVERY`, `PHASE_2_DOCUMENTATION_GENERATION` in `documentation_generation/phases.py:2716-2719`) enforcing a strict 1:1 ticket-to-Phase-2-task mapping, one docs file per ticket under `docs/`.
- `feature_development` is a 3-phase existing-codebase workflow (`PHASE_1_FEATURE_ANALYSIS`, `PHASE_2_DESIGN_AND_IMPLEMENTATION`, `PHASE_3_VALIDATE_AND_INTEGRATE` in `feature_development/phases.py:4009-4013`) that breaks a feature into 2–5 work items linked by `blocked_by_ticket_ids`.
- `index_repo` is a 2-phase knowledge-extraction workflow (`PHASE_1_INITIAL_SCAN`, `PHASE_2_COMPONENT_DEEP_DIVE` in `index_repo/phases.py:5085-5088`) whose only output is Qdrant memories, meant to run before bug-fix / feature-dev workflows.
- `prd_to_software` is a 3-phase self-building greenfield workflow (`PHASE_1_REQUIREMENTS_ANALYSIS`, `PHASE_2_PLAN_AND_IMPLEMENTATION`, `PHASE_3_VALIDATE_AND_DOCUMENT` in `prd_to_software/phases.py:6785-6789`) with infrastructure-first ordering, port-8000/separate-frontend-backend rules, and `on_result_found="stop_all"`.
- Board/result shapes differ per workflow: bug-fix and PRD use 6-column boards with `has_result=True`; doc-gen, feature-dev and index-repo use 3/5/3-column boards with `has_result=False` except feature-dev/doc-gen/index-repo resolve tickets instead of submitting a result.
---
## Package entry
Verbatim (`example_workflows/__init__.py:8-14`):
```
"""
Example workflows for Hephaestus.

This package contains example workflow configurations and phase definitions
that demonstrate different use cases of the Hephaestus system.
"""
```
Each sub-package re-exports a triple `(PHASES, CONFIG, LAUNCH_TEMPLATE)`, e.g. bug-fix (`example_workflows/bug_fix/__init__.py:34-40`):
```python
from example_workflows.bug_fix.phases import (
    BUG_FIX_PHASES,
    BUG_FIX_WORKFLOW_CONFIG,
    BUG_FIX_LAUNCH_TEMPLATE,
)
__all__ = ['BUG_FIX_PHASES', 'BUG_FIX_WORKFLOW_CONFIG', 'BUG_FIX_LAUNCH_TEMPLATE']
```
Same pattern for doc-gen (`example_workflows/documentation_generation/__init__.py:1828-1838`), feature-dev (`example_workflows/feature_development/__init__.py:3081-3091`), index-repo (`example_workflows/index_repo/__init__.py:4365-4375`), PRD (`example_workflows/prd_to_software/__init__.py:5605-5607`).

## bug_fix — 3-phase systematic fix
Definition (`example_workflows/bug_fix/phases.py:1409-1419`): "takes a bug report and systematically fixes it: 1. Phase 1: Reproduce & Analyze 2. Phase 2: Implement Fix 3. Phase 3: Verify & Document", looping Phase 3 → new Phase 2 on failure.

Board (`example_workflows/bug_fix/board_config.py:54-78`):
```python
BUG_FIX_WORKFLOW_CONFIG = WorkflowConfig(
    has_result=True,
    enable_tickets=True,
    board_config={
        "columns": [
            {"id": "backlog", "name": "📋 Backlog", "order": 1, "color": "#94a3b8"},
            {"id": "building", "name": "🔨 Fixing", "order": 2, "color": "#f59e0b"},
            {"id": "building-done", "name": "✅ Fix Ready", "order": 3, "color": "#fcd34d"},
            {"id": "validating", "name": "🧪 Verifying", "order": 4, "color": "#8b5cf6"},
            {"id": "validating-done", "name": "✅ Verified", "order": 5, "color": "#c4b5fd"},
            {"id": "done", "name": "✅ Done", "order": 6, "color": "#22c55e"}
        ],
        "ticket_types": ["bug", "regression", "hotfix"],
        "default_ticket_type": "bug",
        "initial_status": "backlog",
        "auto_assign": True,
        "require_comments_on_status_change": True,
        "allow_reopen": True,
        "track_time": True,
        "ticket_human_review": False,
        "approval_timeout_seconds": 1800,
    },
    on_result_found="complete",
)
```
Result gate is `result_criteria` headed "BUG FIX VERIFICATION CRITERIA" (`example_workflows/bug_fix/board_config.py:79-159`): bug no longer reproduces, regression test added (fails without fix), no regressions, fix minimal, docs exist; evidence submitted as `verification_report.md`; approve/reject checklist included.

| Phase object | `id` / `name` | Contract (`done_definitions`) |
|---|---|---|
| `PHASE_1_REPRODUCE` (`example_workflows/bug_fix/phase_1_reproduce.py:176-197`) | 1 / `reproduce_and_analyze` | read report, verify reproduction, write `reproduction.md`, create ticket + ONE Phase 2 task, save memory, mark done |
| `PHASE_2_FIX` (`example_workflows/bug_fix/phase_2_fix.py:561-584`) | 2 / `implement_fix` | ticket `building` → minimal fix + regression test + full suite pass + self-validation + `run_instructions/` file → ticket `building-done` + ONE Phase 3 task |
| `PHASE_3_VERIFY` (`example_workflows/bug_fix/phase_3_verify.py:979-1004`) | 3 / `verify_and_document` | ticket `validating`; run repro + regression + full suite + edge cases; PASS → docs + resolve + `done`; FAIL → ticket back to `building` + ONE Phase 2 task |

Phase 1 writes `reproduction.md`, creates ticket type `bug` with acceptance criteria, then `create_task({phase_id: 2, ticket_id})` (`example_workflows/bug_fix/phase_1_reproduce.py:460-473`). Phase 2 enforces "MINIMAL CHANGES ONLY" and writes `run_instructions/bug_[ticket_id]_test_instructions.md` (`example_workflows/bug_fix/phase_2_fix.py:807-858`). Phase 3 is the only phase calling `resolve_ticket()` (`example_workflows/bug_fix/phase_3_verify.py:1027-1033`), writes `test_reports/verification_[ticket_id].md` and on success `docs/bug_fixes/[ticket_id].md` (`example_workflows/bug_fix/phase_3_verify.py:1166-1214`, `1331-1361`).

Launch form (`example_workflows/bug_fix/phases.py:1456-1518`):

| `name` | `type` | `required` | `default` / options |
|---|---|---|---|
| `bug_title` | text | True | — |
| `bug_description` | textarea | True | — |
| `severity` | dropdown | True | `Critical, High, Medium, Low`, default `Medium` |
| `bug_type` | dropdown | True | `Crash/Error, Wrong Behavior, Performance, Security, UI/UX, Data Issue, Other`, default `Wrong Behavior` |
| `reproduction_steps` | textarea | False | — |
| `expected_behavior` | text | False | — |
| `affected_component` | text | False | — |
| `error_message` | textarea | False | — |

## documentation_generation — 2-phase parallel docs
README summary (`example_workflows/documentation_generation/README.md:1586-1601`): discovers what to document, checks existing docs, generates in parallel one agent per area into `docs/`, component-based, update-friendly, leverages `index_repo` memories, 1:1 ticket-to-task.

Board (`example_workflows/documentation_generation/phases.py:2723-2740`): `has_result=False`, `enable_tickets=True`, columns `to_document` → `documenting` → `done`; `ticket_types: ["documentation","update","new"]`, `initial_status: "to_document"`.

| Area | Target file (`example_workflows/documentation_generation/README.md:1620-1628`) |
|---|---|
| Overview | `docs/README.md` |
| Getting Started | `docs/getting-started.md` |
| Architecture | `docs/architecture.md` |
| API Reference | `docs/api-reference.md` |
| Configuration | `docs/configuration.md` |
| Contributing | `docs/contributing.md` |

Phase 1 (`PHASE_1_DOCUMENTATION_DISCOVERY`, `example_workflows/documentation_generation/phase_1_documentation_discovery.py:1853-1874`) checks `index_repo` memories then `docs/`, creates ONE ticket per area + ONE Phase 2 task per ticket and verifies counts match. Phase 2 (`PHASE_2_DOCUMENTATION_GENERATION`, `example_workflows/documentation_generation/phase_2_documentation_generation.py:2249-2275`) handles ONE ticket, updates (never blind-overwrites) `docs/[component].md`, updates `docs/README.md` index, and resolves its own ticket directly — "No Phase 3 validation" (`example_workflows/documentation_generation/phase_2_documentation_generation.py:2300-2303`).

Launch form (`example_workflows/documentation_generation/phases.py:2743-2761`):

| `name` | `type` | `required` | Notes |
|---|---|---|---|
| `documentation_scope` | textarea | True | e.g. "Everything", "API endpoints only" |
| `target_audience` | select | False | `developers, end-users, administrators, contributors, all`, default `developers` |

## feature_development — 3-phase brownfield features
README summary (`example_workflows/feature_development/README.md:2830-2845`): for existing codebases; breaks features into work items with blocking, runs in parallel, validates each, 1:1 ticket-to-task, respects existing patterns + regression testing.

Board (`example_workflows/feature_development/phases.py:4017-4036`): `has_result=False`; 5 columns `backlog` → `implementing` → `implemented` → `testing` → `done`; `ticket_types: ["feature","enhancement","bug-fix"]`, `initial_status: "backlog"`.

| Phase | Key rule |
|---|---|
| Phase 1 `feature_analysis` (`example_workflows/feature_development/phase_1_feature_analysis.py:3107-3131`) | 2–5 work items; `blocked_by_ticket_ids` (backend first, frontend blocked by backend, tests blocked by both); ONE Phase 2 task per ticket; never resolves |
| Phase 2 `design_and_implementation` (`example_workflows/feature_development/phase_2_design_and_implementation.py:3470-3492`) | ONE work item only, follow existing patterns, add tests, ticket → `implemented`, create ONE Phase 3 task with same ticket ID |
| Phase 3 `validate_and_integrate` (`example_workflows/feature_development/phase_3_validate_and_integrate.py:3737-3757`) | run work-item + related tests for regressions; fix via `Task` tool; critical bugs → ticket back to `implementing` + Phase 2 task; else move `done` + `resolve_ticket()` |

Launch form (`example_workflows/feature_development/phases.py:4039-4064`):

| `name` | `type` | `required` |
|---|---|---|
| `feature_description` | textarea | True |
| `target_area` | text | False |
| `additional_context` | textarea | False |

## index_repo — 2-phase memory indexer
README summary (`example_workflows/index_repo/README.md:4122-4135`): scans codebase and saves memories (purpose, stack, structure, components, patterns, run/test, integrations, gotchas) for other workflows; "memories ARE the output".

Board (`example_workflows/index_repo/phases.py:5092-5109`): `has_result=False`; columns `discovered` → `exploring` → `indexed`; `ticket_types: ["component","area"]`, `initial_status: "discovered"`, `allow_reopen: False`.

Component rule (`example_workflows/index_repo/README.md:4152-4164` and `example_workflows/index_repo/phase_1_initial_scan.py:4530-4558`): a component is a logical service/domain/layer (e.g. Authentication Service, API Layer), never a single file or single UI component; small repos 2–3, medium 4–6 components.

Phase 1 `initial_scan` (`example_workflows/index_repo/phase_1_initial_scan.py:4390-4403`) reads README/docs/config, saves purpose/stack/structure memories, creates one `component` ticket per component in `discovered` + one Phase 2 task per ticket. Phase 2 `component_deep_dive` (`example_workflows/index_repo/phase_2_component_deep_dive.py:4698-4713`) moves ticket `exploring` → `indexed` + resolve, saving 10–20+ memories across `codebase_knowledge` / `discovery` / `decision` / `warning` (types table at `example_workflows/index_repo/README.md:4306-4314`).

Launch form (`example_workflows/index_repo/phases.py:5112-5122`): single optional `repo_context` (textarea, `required=False`).

## prd_to_software — 3-phase greenfield builder
README summary (`example_workflows/prd_to_software/README.md:5159-5171`): generic self-building workflow PRD → working software; 5 logical stages consolidated into 3 `Phase` objects (analysis → plan+implement → validate+document); dynamic task tree with massive parallelism and self-healing.

Board (`example_workflows/prd_to_software/board_config.py:5621-5653`): `has_result=True`, 6 columns `backlog` → `building` → `building-done` → `validating` → `validating-done` → `done`; `ticket_types: ["component","bug","design-revision","documentation"]`; `approval_timeout_seconds: 1800`, `ticket_human_review: False`; `on_result_found: "stop_all"`. `result_criteria` demands requirements coverage + 100% tests passing + >80% coverage + docs + deployability, submitted as `SOLUTION.md` (`example_workflows/prd_to_software/board_config.py:5645-5752`); mirrored declaratively in `phases_config.yaml:6872-6984` (`has_result: true`, `on_result_found: "stop_all"`).

Infrastructure-first rules (`example_workflows/prd_to_software/phase_1_requirements_analysis.py:6014-6110`): infra tickets first with no blockers; skeleton/setup only (no features); port 8000 reserved (use 8002+); `frontend/` and `backend/` must be separate directories.

| Phase | Scope |
|---|---|
| Phase 1 `requirements_analysis` (`example_workflows/prd_to_software/phase_1_requirements_analysis.py:5770-5794`) | parse PRD (respect exact tech stack), extract functional/non-functional reqs, infra needs, components + `blocked_by_ticket_ids`, write `requirements_analysis.md`, ONE Phase 2 task per ticket |
| Phase 2 `plan_and_implementation` (`example_workflows/prd_to_software/phase_2_plan_and_implementation.py:6128-6154`) | per-ticket design doc `design/[component]_design.md` + full implementation + test stubs + `run_instructions/[component]_test_instructions.md`; ticket `backlog` → `building` → `building-done`; ONE Phase 3 task; bug-fix reopen skips design |
| Phase 3 `validate_and_document` (`example_workflows/prd_to_software/phase_3_validate_and_document.py:6433-6457`) | run suites, fix tiny (single-line) issues directly else delegate via `Task` tool, write `test_report.md`; critical/design flaws → Phase 2 task + ticket to `building`; pass → docs + only phase allowed `resolve_ticket()` to `done` |

Launch form (`example_workflows/prd_to_software/phases.py:6792-6830`):

| `name` | `type` | `required` |
|---|---|---|
| `project_name` | text | True |
| `project_type` | dropdown | True (`Web Application, CLI Tool, Library/SDK, API/Microservice, Mobile Backend, Other`) |
| `prd_content` | textarea | True |
| `tech_preferences` | text | False |
| `additional_context` | textarea | False |

Routing table (`example_workflows/prd_to_software/README.md:5537-5546`): P1→P2 per component; P2→P3 on design complete; P3→P4-equivalent fix/redesign/docs paths (in 3-phase code: P3→P2 fix, P3→docs/resolve).

## Truncation notice
The chunk truncates the bodies of `bug_fix/phase_1_reproduce.py` (621 chars), `bug_fix/phase_2_fix.py` (820 chars), `bug_fix/phase_3_verify.py` (1984 chars), `documentation_generation/phase_1_documentation_discovery.py` (1169 chars), `feature_development/phase_1_feature_analysis.py` (3896 chars), `index_repo/phase_1_initial_scan.py` (1625 chars), `index_repo/phase_2_component_deep_dive.py` (2043 chars), `prd_to_software/phase_1_requirements_analysis.py` (46327 chars), `prd_to_software/phase_2_plan_and_implementation.py` (31748 chars), `prd_to_software/phase_3_validate_and_document.py` (29276 chars); claims above use only the visible portions.

**Covers:** `example_workflows/__init__.py`, `example_workflows/bug_fix/`, `example_workflows/documentation_generation/`, `example_workflows/feature_development/`, `example_workflows/index_repo/`, `example_workflows/prd_to_software/`
