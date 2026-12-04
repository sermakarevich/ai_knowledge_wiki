---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: iflytek/astron-agent

### Q1. What is Astron Agent in one sentence, and what are its enterprise rationale, key capabilities, and quick-start paths?

> [!tip]- Answer
> Astron Agent is an enterprise-grade, commercial-friendly Agentic Workflow development platform combining workflow orchestration, model management, AI/MCP tools, RPA, and team collaboration with high-availability deployment. Its enterprise rationale is iFLYTEK-platform-core stability, native RPA cross-system integration, broad model/tool compatibility, and Apache 2.0 free commercial use. Quick start uses Docker Compose (`cd docker/astronAgent`, copy `.env.example`, `docker compose -f docker-compose-with-auth.yaml up -d`) with Casdoor at `http://localhost:8000` and frontend at `http://localhost/`, versus Helm for Kubernetes. See [[wiki/01-overview|Overview]].

### Q2. What does the single `.gemini/config.yaml` file configure, and what is the effect of each setting?

> [!tip]- Answer
> The 7-line `.gemini/config.yaml` configures Gemini Code Assist review behavior to be strict, quiet, and summary-free. It sets `have_fun: false` to disable banter, `code_review.comment_severity_threshold: HIGH` to post only high-severity findings, and `pull_request_opened.summary: false` to suppress the automatic PR summary comment. See [[wiki/02-gemini|.gemini]].

### Q3. How does `.github/` standardize issue intake, code ownership, PR content, CI, and reward accounting?

> [!tip]- Answer
> Six issue forms (bug, feature, general, HER challenge, reward task, workflow example) structure intake with `blank_issues_enabled: false`, while `code_owners` assigns catch-all reviewers plus per-path owners and the PR template requires Summary, Type, Related Issue, Changes, Testing, and Checklist. Ten workflows automate CI, multi-arch builds, semver releases, CodeQL, Pages docs, examples lint, Claude review, and reward claim/statistics. Deno reward scripts split each issue bounty evenly across non-bot PR author/assignees and persist it as annotated `reward-<issue>` and monthly `statistic-YYYY-MM` tags. See [[wiki/03-github|.github]].

### Q4. What is the `console/` macro-component, and how do its backend services, frontend shell, and auth fit together?

> [!tip]- Answer
> `console/` is the full-stack operator surface: a React 18 + Vite frontend plus Spring Boot `commons`/`hub`/`toolkit` backends with MinIO and Redis. `commons` supplies `RateLimit`/`SpacePreAuth`/`EnterprisePreAuth` annotations, `JwtClaimsFilter`, and shared DTOs; `hub` is the main REST API on port 8080 while `toolkit` hosts model, knowledge, tool, workflow, and database services. The frontend boots via `app.tsx`, routes lazy pages behind a `Layout`, streams chat over SSE, and authenticates end to end via Casdoor/OAuth2 with `space-id`/`enterprise-id` headers. See [[wiki/04-console|Console]].

### Q5. How does `core/` split agent reasoning, workflow execution, knowledge, memory, plugins, and tenancy?

> [!tip]- Answer
> `core/` is the backend monorepo: FastAPI agent, workflow, knowledge, memory/database, and plugin services plus a Go tenant service, sharing `core/common` for health, observability, caching, DB, and Kafka. The agent exposes `POST /agent/v1/custom/chat/completions` as SSE, validates turns via `BaseInputs`, reasons in a ReAct Thought→Action→Observation loop through `CotRunner`, and reaches tools as `BasePlugin` instances including E2B-sandboxed skills. Workflow executes versioned DSL graphs, knowledge is a RAG service behind a four-backend strategy factory, memory is a SQL gateway, and tenant serves `/v2/app` behind `X-Tenant-Internal-Key`. See [[wiki/05-core|Core]].

### Q6. How does `docker/` compose the deployment plane, bootstrap secrets, and enforce ingress boundaries?

> [!tip]- Answer
> `docker/` wires core services to middleware, auth, gateways, and bundled astronRPA and RAGFlow stacks via a central `.env.example`, Compose `include` files, and per-service `config.env` defaults. One-shot `internal-credentials-init` generates `WORKFLOW_INTERNAL_API_KEY` and tenant key/secret into named volumes, while nginx enforces public versus internal-only routes with a `verify_security_contract.py` gate. Casdoor runs as MySQL-backed `casbin/casdoor:v2.67.0` with a templated entrypoint, and the RPA plane exposes only port 32742 through its OpenResty gateway. See [[wiki/06-docker|docker]].

### Q7. What is the `docs/` VitePress site, and what are its public integration contract, deployment flow, and observability setup?

> [!tip]- Answer
> `docs/` is the VitePress site (`docs:dev`/`docs:build`/`docs:preview` on `vitepress ^1.6.4`) with centralized nav, locales, search, and edit links plus `AstronCasesPage` and `ExamplesGallery` theme components. The public contract is `POST <ASTRON_BASE_URL>/workflow/v1/chat/completions` with `Authorization: Bearer <key>:<secret>`, `flow_id`, and `parameters`, streaming SSE with `stop`/`interrupt`/`ping` finish reasons and resume via `/workflow/v1/resume`. Deployment is Docker Compose then Helm, and observability exports OTel traces to Langfuse v4 over OTLP/HTTP gated by `LANGFUSE_*` vars with content capture off by default. See [[wiki/07-docs|Docs]].

### Q8. What is the `examples/` gallery contract, and how do contributions, secrets handling, and lint enforcement work?

> [!tip]- Answer
> `examples/` is a community gallery of importable workflow DSL exports, one kebab-case directory each with required `README.md` plus `workflow.yml` and optional `preview.png`. Frontmatter requires `id` matching the directory, `title`, `description`, `category` from seven fixed values, 3–5 `features`, `author`, and `dslVersion`. Contributions copy `TEMPLATE`, scrub secrets to `YOUR_API_KEY`-style placeholders, and open a DCO-signed PR; dependency-free `lint.mjs` on Node 18+ rejects bad frontmatter, wrong ids, bad categories, missing `flowData`/`flowMeta`, and embedded live credentials. See [[wiki/08-examples|examples]].

### Q9. What are the five `faq/` files, and what is one load-bearing fix each documents?

> [!tip]- Answer
> `faq/` holds `config.md`, `features.md`, `models.md`, `setup.md`, and `troubleshooting.md` for deploying and operating Astron Agent. Load-bearing fixes include matching Casdoor `origin`/`redirect_uri` to the browser address for login loops, splitting Java management APIs from Python workflow execution on separate databases, adding any OpenAI-compatible model via Model Management, replacing `ghcr.io/` with a domestic mirror for slow pulls in China, and treating Flyway `Migrations have failed validation` with `down -v` in test or `flyway_schema_history` repair in production. See [[wiki/09-faq|faq]].

### Q10. How does the `helm/` chart install the platform, route ingress, and manage secrets on Kubernetes?

> [!tip]- Answer
> The v2 `astron-agent` chart (version 1.0.0) installs via editing `global.astronAgentVersion`, `global.hostBaseAddress`, and `ingress.hosts`, then `helm install astron-agent . -n astron-agent --create-namespace` with bundled Postgres, MySQL, Redis, MinIO, and Casdoor. Ingress creates four routes with a fail-closed boundary: `/` to the frontend, chat-completions and resume behind console-hub auth, and deny paths routed to a selectorless service returning 503. Secrets are generated and preserved via `lookup` plus `randAlphaNum` with checksum annotations that roll Deployments, and every Deployment waits on DNS and rejects weak object-storage credentials. See [[wiki/10-helm|Helm]].

### Q11. What automation does the `makefiles/` tree provide for multi-language builds, project detection, and comment enforcement?

> [!tip]- Answer
> `makefiles/` provides config-driven `check`, `test`, `build`, `clean`, `setup`, `push`, and `ci` workflows per detected project across Go, Java, Python, and TypeScript. `detection.mk` resolves projects from `localci.toml` (1 Java, 1 TypeScript, 1 Go, 8 Python apps) via `parse_localci.sh` modes, and `git.mk` installs check-only pre-commit, Conventional Commits, and branch-name hooks. English-comment enforcement spans `check-comments.sh` plus per-language targets, with per-language `install-tools`/`check`/`test`/`build`/`clean` modules and Java `spotless:apply` formatting. See [[wiki/11-makefiles|Makefiles]].

### Q12. What is `website/`, how does it differ from the live docs site, and what does its static page implement?

> [!tip]- Answer
> `website/` is explicitly retained historical static-site source, not the live site, which is built from `docs/` with VitePress and published via GitHub Pages and Vercel. Its `index.html` is a Chinese single-page marketing site with hero, features, architecture, quickstart, resources, community, and footer sections. `script.js` adds a one-shot scroll-reveal via `IntersectionObserver` at threshold 0.12, and `styles.css` implements a dark theme collapsing to single-column layouts at 1024px and 760px. See [[wiki/12-website|Website]].

### Q13. Which root-level files govern endings, ignores, quality gates, agent instructions, governance, and licensing?

> [!tip]- Answer
> `.gitattributes` forces LF for shell scripts and 253-line `.gitignore` excludes IDE state, build outputs, secrets, and caches with narrow negations for frontend env files. `.pre-commit-config.yaml` runs check-only gates (black, isort, flake8, mypy, pylint, Prettier/ESLint, gofmt/goimports/vet/golangci-lint, Java spotless). `AGENTS.md`/`CLAUDE.md` describe the console/core/docs/docker/helm layout and publish-merge/build/deploy/acceptance loop, `GOVERNANCE.md` assigns BDFLs and module maintainers, `NOTICE` records the 2025 iFlytek Apache-2.0 grant, and `vercel.json` deploys the VitePress docs build. See [[wiki/13-top-level-files|Top-level-files]].

### Q14. Evaluation: A team needing an enterprise self-hosted agent platform with workflow orchestration, RPA, and commercial-friendly licensing asks whether to adopt Astron Agent — what should you recommend and what must they verify first?

> [!tip]- Answer
> Recommend a scoped pilot rather than a blind rollout: Astron Agent fits teams wanting one platform for workflow orchestration, model/tool/MCP management, native RPA execution, and team spaces under Apache 2.0 with Compose and Helm paths. First verify their deployment target against the Compose quick-start versus in-development Helm story, confirm Casdoor auth, MinIO/Redis/MySQL, and model-access requirements match their environment, and trial an importable `examples/` workflow plus the gateway integration and Langfuse observability before committing. See [[wiki/01-overview|Overview]].
