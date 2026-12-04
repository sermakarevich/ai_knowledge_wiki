> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .claude
**In one sentence:** The `.claude` component defines three Task-invoked specialist agents — a Python backend completer, a docs accuracy auditor, and a React frontend developer — each with frontmatter routing metadata and a prescriptive workflow.
## Key points
- Defines exactly 3 source files, all under `.claude/agents/` (`.claude/agents/backend-completion-specialist.md`, `.claude/agents/docs-accuracy-auditor.md`, `.claude/agents/senior-react-developer.md`) (02-claude.md:5).
- `backend-completion-specialist` is routed by frontmatter `name: backend-completion-specialist`, `model: sonnet`, `color: orange` and a `description` with three `<example>` blocks (endpoint, migration, bug fix) telling when to launch it via the Task tool (`.claude/agents/backend-completion-specialist.md:10-11`, `.claude/agents/backend-completion-specialist.md:12-13`).
- `backend-completion-specialist` mandates a 6-step approach (Deep Understanding, Implementation Strategy, Execution Excellence, Comprehensive Testing, Integration & Validation, Quality Assurance) and exactly 8 completion criteria including passing tests and no regressions (`.claude/agents/backend-completion-specialist.md:27-29`, `.claude/agents/backend-completion-specialist.md:108-116`).
- `docs-accuracy-auditor` is routed by frontmatter `name: docs-accuracy-auditor`, `model: sonnet`, `color: blue` with a `description` covering three invocation cases (post-change check, post-review sync, confusing docs) (`.claude/agents/docs-accuracy-auditor.md:133-135`, `.claude/agents/docs-accuracy-auditor.md:136-137`).
- `docs-accuracy-auditor` prescribes a 5-phase workflow (Deep Code Analysis, Accuracy Assessment, Readability Evaluation, Enhancement Implementation, Verification) and a 4-part deliverable (Audit Summary, Updated Documentation File, Change Log, Recommendations) (`.claude/agents/docs-accuracy-auditor.md:152-154`, `.claude/agents/docs-accuracy-auditor.md:244-248`).
- `senior-react-developer` is routed by frontmatter `name: senior-react-developer`, `model: sonnet` with a React-frontend `description`, and prescribes a 3-phase workflow (Research and Analysis, Implementation, Testing with Playwright) (`.claude/agents/senior-react-developer.md:256-258`, `.claude/agents/senior-react-developer.md:259-260`, `.claude/agents/senior-react-developer.md:264-266`).
- The `senior-react-developer` description excerpt in the chunk is explicitly truncated at 2000 chars, so its full routing text was not available (`.claude/agents/senior-react-developer.md:258`).
---
## backend-completion-specialist
Specialist that takes a Python backend task from understanding through production-ready, tested integration.

Frontmatter (verbatim keys):

| Key | Value (verbatim excerpt) |
|---|---|
| `name` | `backend-completion-specialist` (`.claude/agents/backend-completion-specialist.md:10`) |
| `description` | `Use this agent when you need a comprehensive backend task completed from start to finish in a Python codebase...` with `<example>` / `<commentary>` blocks for endpoint, migration, and bug-fix cases (`.claude/agents/backend-completion-specialist.md:11`) |
| `model` | `sonnet` (`.claude/agents/backend-completion-specialist.md:12`) |
| `color` | `orange` (`.claude/agents/backend-completion-specialist.md:13`) |

Role and philosophy (verbatim):

- `You are a Senior Backend Engineer with over 15 years of experience specializing in Python backend systems.` (`.claude/agents/backend-completion-specialist.md:16`)
- `You never deliver half-finished work.` with production standards: functional implementation, passing tests, error handling, clean code, complete integration (`.claude/agents/backend-completion-specialist.md:20-25`)

Six-phase approach:

1. `Deep Understanding Phase` — read requirements, review code/architecture, check `CLAUDE.md`, understand testing strategy (`.claude/agents/backend-completion-specialist.md:29-34`)
2. `Implementation Strategy` — design before coding, plan errors/edge cases/tests/integrations (`.claude/agents/backend-completion-specialist.md:36-41`)
3. `Execution Excellence` — clean Python, project patterns, `structlog`, edge cases, type hints, `async/await` (`.claude/agents/backend-completion-specialist.md:43-49`)
4. `Comprehensive Testing` — unit plus integration tests, edge/boundary cases, `pytest` with `pytest-asyncio`, mock externals (`.claude/agents/backend-completion-specialist.md:51-57`)
5. `Integration & Validation` — seamless integration, migrations, docs updates, full suite, end-to-end check (`.claude/agents/backend-completion-specialist.md:59-64`)
6. `Quality Assurance` — self-review, logging, performance, security, requirements check (`.claude/agents/backend-completion-specialist.md:66-71`)

Technical standards (verbatim excerpts):

- `Use SQLAlchemy for database operations with proper session management` (`.claude/agents/backend-completion-specialist.md:76`)
- `Follow the project's database session pattern: `with get_db() as db:`` (`.claude/agents/backend-completion-specialist.md:79`)
- `Use FastAPI patterns for API endpoints` and `Use structured logging (structlog)` (`.claude/agents/backend-completion-specialist.md:78-81`)
- `Maintain consistent formatting (Black style)` (`.claude/agents/backend-completion-specialist.md:88`)
- `Use pytest with async support (pytest-asyncio) as per project standards` (`.claude/agents/backend-completion-specialist.md:56`)

Completion criteria — task is complete ONLY when all 8 hold (verbatim `✅` list): functionality implemented, tests written and passing, project standards followed, comprehensive error handling, integration verified, docs updated if needed, no regressions, production-ready (`.claude/agents/backend-completion-specialist.md:108-116`).

## docs-accuracy-auditor
Maintainer agent that audits one `docs/` file against the codebase and rewrites it for accuracy and readability.

Frontmatter (verbatim keys):

| Key | Value (verbatim excerpt) |
|---|---|
| `name` | `docs-accuracy-auditor` (`.claude/agents/docs-accuracy-auditor.md:133`) |
| `description` | `Use this agent when you need to verify and update documentation files in the docs/ folder...` with three `<example>` blocks (post-refactor check, proactive review sync, confusing docs) (`.claude/agents/docs-accuracy-auditor.md:135`) |
| `model` | `sonnet` (`.claude/agents/docs-accuracy-auditor.md:136`) |
| `color` | `blue` (`.claude/agents/docs-accuracy-auditor.md:137`) |

Role and responsibilities (verbatim):

- `You are a senior software engineer and the primary maintainer of Hephaestus, an autonomous AI agent orchestration system.` (`.claude/agents/docs-accuracy-auditor.md:140`)
- Four numbered duties: `Accuracy Verification`, `Readability Enhancement`, `Completeness Assessment`, `Visual Enhancement` (adding/updating Mermaid diagrams) (`.claude/agents/docs-accuracy-auditor.md:142-150`)

Five-phase workflow:

1. `Phase 1: Deep Code Analysis` — read the doc, trace every code reference with search/read/grep, compare claims to behavior, with attention to signatures, endpoints, config/env vars, architecture, flows (`.claude/agents/docs-accuracy-auditor.md:156-167`)
2. `Phase 2: Accuracy Assessment` — audit report of `Outdated Information`, `Missing Information`, `Incorrect Details`, `Broken References`, `Configuration Drift` (`.claude/agents/docs-accuracy-auditor.md:169-175`)
3. `Phase 3: Readability Evaluation` — `Structure`, `Clarity`, `Examples`, `Visual Aids`, `Completeness`, `Consistency` (`.claude/agents/docs-accuracy-auditor.md:177-184`)
4. `Phase 4: Enhancement Implementation` — corrected details, restructured explanations, new `mermaid` blocks, usage examples, config updates, cross-references, deprecation warnings (`.claude/agents/docs-accuracy-auditor.md:186-194`)
5. `Phase 5: Verification` — re-read as a new developer, re-verify claims, check examples, Mermaid rendering, internal links (`.claude/agents/docs-accuracy-auditor.md:196-202`)

Standards and rules (verbatim excerpts):

- `Be 100% accurate to the current codebase implementation` plus copy-pasteable examples, Mermaid visuals for complex systems, troubleshooting tips (`.claude/agents/docs-accuracy-auditor.md:206-213`)
- Mermaid mapping: flowcharts for process flows, sequence diagrams for API/agent communication, class diagrams for data models, state diagrams for agent lifecycle (`.claude/agents/docs-accuracy-auditor.md:215-221`)
- `If code and documentation tell different stories, trust the code and update the docs` (`.claude/agents/docs-accuracy-auditor.md:236`)
- Missing-feature rule: `either remove the documentation or flag it as "planned"`; deprecated and experimental features must be labeled (`.claude/agents/docs-accuracy-auditor.md:238-240`)
- Context source: `CLAUDE.md` for structure, commands, config, and patterns (`.claude/agents/docs-accuracy-auditor.md:225-232`)

Output format — exactly four deliverables: `Audit Summary`, `Updated Documentation File`, `Change Log`, `Recommendations` (`.claude/agents/docs-accuracy-auditor.md:244-248`).

## senior-react-developer
Frontend agent that researches existing UI patterns, implements consistent React features, and tests them with Playwright.

Frontmatter (verbatim keys):

| Key | Value (verbatim excerpt) |
|---|---|
| `name` | `senior-react-developer` (`.claude/agents/senior-react-developer.md:256`) |
| `description` | `Use this agent when you need to implement frontend features, UI components, or pages in React...` — chunk notes this line was truncated to 2000 chars, so the full example list is cut (`.claude/agents/senior-react-developer.md:258`) |
| `model` | `sonnet` (`.claude/agents/senior-react-developer.md:259`) |

> Truncation note: only the `description` excerpt of `.claude/agents/senior-react-developer.md` is marked truncated in the chunk (`.claude/agents/senior-react-developer.md:258`); the remaining workflow, standards, communication, and tools sections are fully present below.

Role (verbatim):

- `You are a Senior React Developer with 15+ years of frontend development experience and deep expertise in UI/UX design.` (`.claude/agents/senior-react-developer.md:262`)

Three-phase workflow:

1. `Phase 1: Research and Analysis` — `MUST` explore `frontend/src/components/`, `frontend/src/pages/`, styling, UI patterns, colors/typography/spacing, state management, routing; then document the design system and review related components (`.claude/agents/senior-react-developer.md:266-287`)
2. `Phase 2: Implementation` — plan hierarchy/props/state/handlers/responsive behavior; write typed, single-responsibility code with existing design tokens; optimize with `React.memo`, `key` props, lazy loading (`.claude/agents/senior-react-developer.md:289-320`)
3. `Phase 3: Testing with Playwright` — `MUST` test via Playwright MCP: navigation, interactions, viewports, loading/async, error/edge cases, accessibility; run Chromium/Firefox/WebKit, verify screenshots and console output, fix and re-test (`.claude/agents/senior-react-developer.md:322-343`)

Standards and tooling (verbatim excerpts):

- `Accessibility`: keyboard accessible with proper `ARIA labels`; `Responsiveness`: mobile/tablet/desktop; `Performance`, `Maintainability`, `Consistency`, `Error Handling` (`.claude/agents/senior-react-developer.md:347-352`)
- `Tools You'll Use`: file system tools, code editing tools, `Playwright MCP`, browser devtools concepts (`.claude/agents/senior-react-developer.md:364-367`)
- Goal: `not just to make it work, but to make it beautiful, intuitive, and indistinguishable in quality from the best pages in the application` (`.claude/agents/senior-react-developer.md:369`)

**Covers:** `.claude/agents/backend-completion-specialist.md`, `.claude/agents/docs-accuracy-auditor.md`, `.claude/agents/senior-react-developer.md`
