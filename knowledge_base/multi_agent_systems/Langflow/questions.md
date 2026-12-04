---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: langflow-ai/langflow
### Q1. What is Langflow and how does a built flow become usable in other applications?
> [!tip]- Answer
> Langflow is a visual platform for building and deploying AI-powered agents and workflows, with an interactive playground, Python component customization, and multi-agent orchestration. Every flow becomes an integrable tool via the built-in API server (deploy as API or export as JSON) and via the MCP server for MCP clients. See [[wiki/01-overview|Overview]].
### Q2. What is the `.agents` directory and how do its review skills decide when to fire?
> [!tip]- Answer
> The `.agents` directory is Langflow's agent-skill scaffolding of `skills/<skill>/SKILL.md` playbooks plus `references/` rule catalogs for review, refactor, test, query, and audit tasks. The `backend-code-review` skill fires only for `.py` files under `src/backend/` and the `frontend-code-review` skill only for frontend files under `src/frontend/`, each dispatching to scoped rule files such as code-quality, performance, or business-logic checklists. See [[wiki/02-agents|.agents]].
### Q3. What does the `.cursor` component configure for the Cursor editor?
> [!tip]- Answer
> It configures Cursor behavior for Langflow docs work through a `docs_development` rule scoped to `docs/**/*` paths with `alwaysApply: false`, declaring the Node.js v22.12, npm, and Docusaurus v3 stack. It also prescribes the `docs/` layout, MDX writing conventions, Component/API page templates, and build verification, and points Biome at `src/frontend/biome.json`. See [[wiki/03-cursor|.cursor]].
### Q4. What does the `.devcontainer` component provide for Langflow development?
> [!tip]- Answer
> It defines a reproducible UV-Python container built from `ghcr.io/astral-sh/uv:python3.14-bookworm-slim` with a `langflow` user, VS Code settings, forwarded ports 7860 and 3000, and named volumes for dependencies and caches. Its `postCreateCommand` installs frontend and backend dependencies, and the demo README describes the Codespaces flow ending in `uv run langflow run` on port 7860. See [[wiki/04-devcontainer|.devcontainer]].
### Q5. How does `.github` organize issue intake and CI gating?
> [!tip]- Answer
> Issue intake uses three YAML forms: bug-report, feature-request, and work-in-progress, with the bug form requiring reproduction details plus OS and Langflow version. CI gating uses `changes-filter.yaml` path filters consumed by `ci.yml` for python, frontend, docs, docker, and other gates, with a docs-only short-circuit. See [[wiki/05-github|.github]].
### Q6. What is the purpose of the `.release-artifacts` directory?
> [!tip]- Answer
> It is a staging directory where release workflows download PyPI-built wheels before Docker image builds. Keeping it in the repo is deliberate so ordinary nightly and local builds can reuse the same Dockerfiles without supplying release artifacts themselves. See [[wiki/06-release-artifacts|.release-artifacts]].
### Q7. What production stack does the `deploy/` component define?
> [!tip]- Answer
> It defines a 10-service Docker Compose production stack with Traefik routing, Langflow backend and frontend, Postgres, RabbitMQ broker, Redis result backend, Celery worker, Flower, Prometheus, and Grafana, plus an optional Loki log stack. All secrets, hosts, and routing labels are templated from `.env` with `DOMAIN` and `STACK_NAME` variables. See [[wiki/07-deploy|Deploy]].
### Q8. Which container image targets does the `docker/` directory define?
> [!tip]- Answer
> The main production Dockerfile builds `base`, `full-bundles`, and default targets from one shared runtime stage with pinned UV, Python, and Node versions. It also provides a backend-only image without frontend assets, an enterprise image with extra dependencies, a standalone nginx-served frontend image, plus dev, CDK, and Render targets. See [[wiki/08-docker|docker]].
### Q9. What does the `docker_example` sample deployment contain?
> [!tip]- Answer
> It is a minimal two-service Compose setup with `langflow` depending on `postgres` and exposing port 7860 for local use. The `langflow` service reads `LANGFLOW_DATABASE_URL` and `LANGFLOW_SUPERUSER_PASSWORD` from `.env`, while Postgres pins `postgres:16-trixie` with named volumes for both services. See [[wiki/09-docker-example|docker_example]].
### Q10. How is the `docs/` documentation site built and versioned?
> [!tip]- Answer
> The `docs/` component is a Docusaurus 3 static site built with `npm install`, `npm run start`, `npm run build`, and `npm run serve`, embedding live repo source via `raw-loader` and `CodeBlock`. Versioning is configured in `docusaurus.config.js` with per-version labels and paths, and API references combine handwritten MDX with generated Redoc specs and trilingual examples. See [[wiki/10-docs|Docs]].
### Q11. How does the `regressions/` directory track known breaks?
> [!tip]- Answer
> It keeps a per-release YAML log where each entry records behavior that worked in a previous version and broke in a subsequent one, serving as the single source of truth before and after release. Entries use statuses `triage`, `ship_with_note`, `resolved`, and `blocking`, with support, docs, and release-captain duties assigned at release time. See [[wiki/11-regressions|regressions]].
### Q12. What belongs in `scripts/` and what does its CI-contract tooling enforce?
> [!tip]- Answer
> The `scripts/` directory is the dev, build, release, and maintenance automation layer, not runtime product code, covering accessibility scans, component-index builds, bundle planners, lint and migration checkers, and deployment harnesses. Its CI tooling enforces release and authorization contracts through checked-in JSON matrices such as the authz endpoint matrix and release inventory contract plus their validator scripts. See [[wiki/12-scripts|scripts]].
### Q13. What are the main parts of the `src/` product tree?
> [!tip]- Answer
> The `src/` tree holds the FastAPI backend under `src/backend/base/langflow/`, the extractable core engine `src/lfx/`, the React 19 plus Vite frontend, per-provider packs in `src/bundles/`, the Python SDK, and the Stepflow bridge. Legacy `langflow.components.*` imports are bridged to `lfx.components.*` by an alias finder in the backend `__init__.py`. See [[wiki/13-src|src]].
### Q14. What do the repository root files control?
> [!tip]- Answer
> The root files define configuration, review, build, test, release, and deployment rather than runtime behavior. Key files include `.env.example` for all `LANGFLOW_*` settings, `AGENTS.md` for the agent guide and dependency direction, `BUNDLE_API.md` for the frozen bundle contract, and `RELEASE.md` for the release-when-ready cadence. See [[wiki/14-top-level-files|top-level-files]].
### Q15. For a small team deploying Langflow to production with Postgres, should you start from `docker_example` or `deploy/`, and why?
> [!tip]- Answer
> Recommend starting from `deploy/` for production because it already wires Postgres together with Traefik HTTPS routing, the RabbitMQ plus Redis task layer, and Prometheus/Grafana observability behind environment-driven configuration. Use `docker_example` only as a minimal local reference since it lacks that routing, task-queue, and monitoring coverage. See [[wiki/07-deploy|Deploy]].
