---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Ido-Levi/Hephaestus

### Q1. What is Hephaestus in one sentence, and how does its self-branching phase model work?

> [!tip]- Answer
> Hephaestus is a semi-structured agentic framework where agents dynamically create Kanban-ticketed tasks in any phase so workflows branch from discoveries instead of predefined instructions. The canonical model is Phase 1 Analysis, Phase 2 Implementation, and Phase 3 Validation, with agents spawning tasks in any phase while Guardian monitoring checks alignment. The PRD-to-build example fans out from 1 analysis task into 5 parallel builds, then spawns optimization and fix-retest branches from Phase 3 findings. See [[wiki/01-overview|Overview]].

### Q2. How does `src/` implement agent lifecycle, persistence, auth, monitoring, and validation?

> [!tip]- Answer
> `AgentManager.create_agent_for_task` gives each agent a git worktree plus a tmux session with a generated system prompt, while validators reuse worktrees read-only or from a commit SHA and CLI tools resolve per phase via `get_cli_agent`. Persistence is SQLAlchemy over SQLite with agent, task, memory, workflow, phase, and worktree tables plus a separate JWT/bcrypt RBAC user model set. Monitoring splits into Guardian trajectory steering and Conductor system-coherence analysis, and validation runs typed checks plus read-only validator agents through `ValidationPromptBuilder`. See [[wiki/02-src|src]].

### Q3. What five workflows ship in `example_workflows`, and how do their phases and boards differ?

> [!tip]- Answer
> The package ships bug_fix (3-phase reproduce-fix-verify loop), documentation_generation (2-phase discovery plus parallel generation with 1:1 ticket-to-task mapping), feature_development (3-phase brownfield analysis-implementation-validation with blocking links), index_repo (2-phase scan plus deep-dive whose only output is Qdrant memories), and prd_to_software (3-phase greenfield builder with infrastructure-first rules). Bug-fix and PRD boards use 6 columns with `has_result=True`, while doc-gen, feature-dev, and index-repo use 3/5/3-column boards that resolve tickets instead of submitting a result. Each workflow bundles `PHASES`, a `WorkflowConfig` board, and a `LaunchTemplate` form. See [[wiki/03-example-workflows|example_workflows]].

### Q4. What starter artifacts does `examples/` provide for configs, ignore files, and sub-agents?

> [!tip]- Answer
> It provides a minimal React local-storage PRD with Cypress tests as the canonical tiny demo, plus full Azure OpenAI and Google AI Studio YAML configs that route per-stage models via `llm.model_assignments` with matching embedding dimensions (3072 versus 768). Two identical 403-line gitignore templates exclude Hephaestus artifacts like `hephaestus.db`, `qdrant_storage/`, and `worktrees/`. Nine `model: inherit` sub-agent prompts cover API, database, debug, devops, review, FastAPI, frontend, docs, and test automation, each requiring phased work plus test evidence and an `agent_docs/` report. See [[wiki/04-examples|Examples]].

### Q5. How does the `tests/` tree validate Hephaestus, and what do the dedup and validation flows assert?

> [!tip]- Answer
> The tree mixes live integration tests with real OpenAI embeddings, GPT chat calls, Qdrant, and MCP endpoints against 3072-dimensional vectors, plus pytest unit suites and shell/Python runners that orchestrate destructive full-system runs with `MockLLMProvider`. Shared `conftest.py` fixtures provide in-memory and file DBs, phase managers, mock providers, and sample task and ticket data. Dedup tests assert duplicate rejection with `409`/`duplicate_task` versus acceptance of related tasks, while validation tests assert phase criteria route tasks through `under_review`/`validation_in_progress` instead of directly to `done`. See [[wiki/05-tests|tests]].

### Q6. How is the React frontend structured for routing, data, phases, tickets, and agent monitoring?

> [!tip]- Answer
> The React 18 + Vite + Tailwind dashboard wires 11 nested routes under `Layout` inside React Query plus workflow and WebSocket providers, with `apiService` on axios `baseURL: '/api'` and live updates over `ws://localhost:8000/ws`. Phases are first-class via `PhaseBadge` opacity scaling and a polling plus socket-driven Phases page, while tickets use a Kanban board with socket invalidation alongside a blocked-tasks view. Agent monitoring combines filter bars, status badges, detail modals, and real-time tmux output streaming, built by Vite on port 5173 with `/api` and `/ws` proxies. See [[wiki/06-frontend|Frontend]].

### Q7. Which top-level entrypoints, setup checks, MCP shims, and config templates run Hephaestus?

> [!tip]- Answer
> `run_server.py` serves the MCP API via uvicorn, `run_monitor.py` starts the self-healing monitoring loop, and `run_hephaestus_dev.py` scaffolds the 5-workflow demo project, while `check_setup_macos.py` validates CLI tools, API keys, MCP servers, config, directories, and services. `claude_mcp_client.py` proxies task, memory, and validation tools to port 8000 and `qdrant_mcp_openai.py` bridges semantic search with OpenAI embeddings while deferring writes to `save_memory`. Secrets live in `.env` and structure in `hephaestus_config.yaml`, with `generate_instances.py` plus `instances.yaml` driving SWE-bench-Verified batch runs. See [[wiki/07-top-level-files|top-level-files]].

### Q8. What runtime tuning does `config/agent_config.yaml` centralize?

> [!tip]- Answer
> It defines two CLI profiles (`claude` via `claudex -c` with `Assistant:` health pattern, `codex` interactive with `>`), each with stuck patterns, plus defaults of `default_cli_tool: claude`, 3 retries, 300s health checks, and 30s startup timeout. Task complexity scales timeouts and memory limits across simple, medium, and complex bands, while memory retrieval uses top-20 context, 0.7 similarity and 0.95 dedup thresholds with recency/relevance/similarity weights. Monitoring polls every 60s with stuck thresholds and a nudge-restart-recreate intervention ladder. See [[wiki/08-config|Config]].

### Q9. What do the `scripts/` helpers do for database, Qdrant, bootstrap, and maintenance?

> [!tip]- Answer
> `init_db.py` creates the full SQLite schema while migration scripts add Guardian/Conductor tables, diagnostic support, and per-phase CLI columns via guarded `ALTER TABLE` statements. Qdrant helpers initialize, inspect, and prefix-scoped wipe `hephaestus` collections, and `bootstrap_project.py` plus `dev/start_all.sh` bring up Qdrant, the database, the server, the monitor, and the Vite frontend. Maintenance scripts seed e2e ticket fixtures, reindex ticket embeddings, and backfill commit stats from git. See [[wiki/09-scripts|Scripts]].

### Q10. What ticket-tracking system does `design_docs` specify?

> [!tip]- Answer
> It specifies an optional, agent-first Jira-like layer where agents self-organize through ticket CRUD while humans observe via a Kanban UI, with RAG-powered discovery and a full audit trail. The architecture layers agents and MCP tools over ticket, history, embedding, and notification services on SQLite plus Qdrant, exposing `TicketService`, `TicketHistoryService`, and `TicketSearchService` APIs. Boards and statuses are fully configurable with no hardcoded values, backed by `tickets`, `ticket_comments`, and `ticket_history` tables with workflow, agent, status, type, and priority indexes. See [[wiki/10-design-docs|design_docs]].

### Q11. How is the `website/` documentation site built, organized, and deployed?

> [!tip]- Answer
> It is a Docusaurus v3 classic site titled Hephaestus with the trajectory-analysis tagline, served from GitHub Pages under `/Hephaestus/` with local search, Mermaid, dark mode, and SEO support. Navigation in `sidebars.ts` groups intro, getting-started, troubleshooting, workflow guides, core systems, and Python SDK pages behind a hero landing page with Get Started and Quick Start entries. Local work uses `npm install`, `npm start`, `npm run build`, and `npm run serve`, while deployment pushes `website/build` to the `gh-pages` branch via npm deploy or a build-then-deploy Actions workflow. See [[wiki/11-website|Website]].

### Q12. Which three specialist agents does `.claude/` define and how are they invoked?

> [!tip]- Answer
> It defines `backend-completion-specialist` (orange, 6-step Python backend delivery with 8 completion criteria), `docs-accuracy-auditor` (blue, 5-phase docs audit with a 4-part deliverable), and `senior-react-developer` (React research-implementation-Playwright workflow), all routed via frontmatter `name`, `model: sonnet`, and `description` with Task-tool examples. Each prescribes a fixed workflow: backend excellence plus testing and integration, code-traced accuracy assessment plus readability fixes, and pattern research plus accessible responsive implementation. Invocation follows the `description` routing cases rather than manual imports. See [[wiki/12-claude|.claude]].

### Q13. How does `.github/` standardize contributor intake and docs publishing?

> [!tip]- Answer
> It declares `github: [Ido-Levi]` sponsorship funding and six structured issue forms for agent behavior, bug reports, documentation, feature requests, performance, and setup help, each with name, description, labels, and body fields. Agent-behavior reports capture trajectory and Guardian context, bug reports require reproduction plus component selection, and feature requests require problem, solution, component, and four-level priority. The Docusaurus site publishes through a two-job build-then-deploy Pages pipeline triggered on `main` pushes to `website/**` plus manual dispatch. See [[wiki/13-github|.github]].

### Q14. What is the checked-in `.venv-mcp` environment and what does its `bin/` contain?

> [!tip]- Answer
> It is a Python 3.10.13 pyenv-based virtual environment with `include-system-site-packages = false`, hard-coding the original `/Users/idol/projects/Hephaestus/.venv-mcp` path in POSIX activation scripts with PowerShell, csh, and fish equivalents. Most `bin/*` entries are 9-line console-script shims that rewrite `sys.argv[0]` and dispatch to package entrypoints such as `mcp`, `fastmcp`, `uvicorn`, and `pip`. Larger vendored CLIs `jsondiff`, `jsonpatch`, and `jsonpointer` diff, patch, and resolve JSON pointers via argparse. See [[wiki/14-venv-mcp|.venv-mcp]].

### Q15. Evaluation: should a team adopt Hephaestus for autonomous multi-agent software work, and what must they verify first?

> [!tip]- Answer
> Recommend a scoped pilot for discovery-heavy greenfield or multi-component work where self-branching phases, ticket coordination, and Guardian steering add value, rather than a default choice for simple scripted pipelines. First verify the heavyweight prerequisites and Alpha maturity: Python 3.10 plus tmux, Docker-backed Qdrant, Node frontend, supported CLI runners, API keys, and tolerance for checked-in venv paths and live-service testing. If the team cannot staff that operational surface or needs rigid deterministic workflows, prefer a lighter fixed-pipeline framework. See [[wiki/01-overview|Overview]].
