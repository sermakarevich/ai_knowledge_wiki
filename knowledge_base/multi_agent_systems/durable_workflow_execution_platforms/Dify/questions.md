---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: langgenius/dify

### Q1. What is Dify in one sentence, and what are its minimum requirements, quick-start steps, and editions?

> [!tip]- Answer
> Dify is an open-source LLM app development platform combining AI workflow, RAG pipeline, agent capabilities, model management, and observability to go from prototype to production. It requires CPU >= 2 Core and RAM >= 4 GiB, starts via `cd docker`, `cp .env.example .env`, `docker compose up -d`, then opening `http://localhost/install`. Three editions are offered: hosted Dify Cloud, self-hosted Community Edition, and Dify Enterprise with SSO/RBAC/SLAs. See [[wiki/01-overview|Overview]].

### Q2. What five skills live in `.agents/`, and how does `backend-code-review` route its reviews?

> [!tip]- Answer
> `.agents/` holds `backend-code-review`, `e2e-cucumber-playwright`, `frontend-code-review`, `frontend-testing`, and `how-to-write-component` across 25 source files. `backend-code-review` applies only to code under `api/` and routes diffs to four packs: schema, architecture, repositories, and SQLAlchemy rules. It falls back to direct correctness/security review when no pack matches. See [[wiki/02-agents|.agents]].

### Q3. What does the single `.claude/settings.json` hook do?

> [!tip]- Answer
> The 16-line file registers one Claude Code `PreToolUse` hook that fires before tool use. Its matcher is `"Bash"`, so it applies only to Bash tool invocations. The hook action runs `npx -y block-no-verify@1.1.1` to block the matched invocation. See [[wiki/03-claude|.claude]].

### Q4. What does the `.devcontainer` provide, and what do its create and start hooks do?

> [!tip]- Answer
> It provides a Python 3.12 containerized dev environment with Node.js 24.20.0, TypeScript, Docker-in-Docker, and VS Code Python/Copilot extensions. The create hook installs `web/` JS dependencies via corepack/pnpm, installs `uv` via pipx, and defines `start-api`, `start-worker`, and `start-web` aliases. The start hook re-syncs backend dependencies with `cd api && uv sync` on every container start. See [[wiki/04-devcontainer|.devcontainer]].

### Q5. How does `.github/` govern ownership, contributions, and CI orchestration?

> [!tip]- Answer
> `CODEOWNERS` sets a repo-wide default of `@crazywoola @laipz8200` with path-scoped owners such as `/api/` and `/web/`, while issue forms enforce self-checks and blank issues are disabled. `main-ci.yml` is the path-filtered orchestrator that classifies api/cli/web/e2e/vdb/migration changes and reports stable required checks. Builds, multi-arch image pushes, branch-gated deploys, and a three-stage i18n sync/translate pipeline complete the automation. See [[wiki/05-github|.github]].

### Q6. What does the `.vite-hooks/pre-commit` script do during and outside Git operations?

> [!tip]- Answer
> The 19-line POSIX script with `set -eu` detects in-progress merges, cherry-picks, reverts, squashes, or rebases via `MERGE_HEAD`, `CHERRY_PICK_HEAD`, `REVERT_HEAD`, `SQUASH_MSG`, and rebase directories. While any such operation is in progress it prints a skip message and exits 0, leaving validation to CI. On the normal path it runs `vp staged` as the staged-checks entrypoint. See [[wiki/06-vite-hooks|.vite-hooks]].

### Q7. What is the `api/` backend, and what layering rules constrain its code?

> [!tip]- Answer
> It is the Flask + Celery Python service on port 5001 owning app/workflow execution, RAG/knowledge, model management, transport controllers, Pydantic-Settings configuration, and async tasks. Enterprise license gating covers `/console/api/`, `/api/`, `/v1`, `/mcp`, and `/triggers` while `/files`, `/inner/api`, and `/health` stay ungated. `api/AGENTS.md` declares `api/core/` migration-only with controllers for transport, services for orchestration, and Pydantic v2 models, enforced by importlinter layering and ruff style rules. See [[wiki/07-api|Api]].

### Q8. What is `difyctl`, and how do login and the server catalog work?

> [!tip]- Answer
> `difyctl` is the ESM TypeScript CLI (`@langgenius/difyctl`) that keeps runtime state in 12 lazily built kernel plugins and exposes every server-published catalog operation as a command with JSON results. Login uses the OAuth device-code flow with keyring or `tokens.yml` storage and `DIFY_SERVER`/`DIFY_TOKEN` script bypass. The server catalog is cached locally as JSON with a sha256 fingerprint, and its operations merge into the same command tree as local commands. See [[wiki/08-cli|Cli]].

### Q9. What do the `dev/` scripts bootstrap, start, and check?

> [!tip]- Answer
> `dev/setup` copies three `.env.example` files into place and installs API plus web dependencies, while `dev/start-api`, `dev/start-web`, and middleware/Celery launchers run the local Flask API, web server, beat, and workers. `dev/reformat` runs a fixed pipeline of `lint-imports`, `ruff check --fix`, `ruff format`, `dotenv-linter`, then Pyrefly type checking. `dev/start-worker` selects CLOUD versus COMMUNITY Celery queue sets from `DEPLOYMENT_EDITION` when `--queues` is omitted. See [[wiki/09-dev|dev]].

### Q10. What is dify-agent, and how are runs composed and executed?

> [!tip]- Answer
> It is the standalone FastAPI agent-run server (`uvicorn dify_agent.server.app:app` on port 5050) executing Agenton-composed Pydantic AI runs against Redis-backed storage and one deployment-selected backend (`local|enterprise|e2b|openshell`). The wire contract is `CreateRunRequest` over `RunComposition{layers[]}` of `RunLayerSpec{name, type, deps, config}` with reserved `llm`, `history`, and `output` layers. Runs execute as background asyncio tasks outside request handlers so disconnects never cancel them. See [[wiki/10-dify-agent|dify-agent]].

### Q11. What is dify-agent-runtime, and how does it isolate and persist shell jobs?

> [!tip]- Answer
> It is the Go sandbox runtime executing agent shell jobs in tmux sessions behind the `shellctl` HTTP API with `pty` (default, interactive) versus `stdio` capture modes. Landlock grants RW to `$HOME` plus the job cwd and RO+exec to system paths while denying everything else. Job state persists in SQLite WAL mode with CAS exit transitions, and Home snapshots stream tar+zstd archives gated to one operation at a time. See [[wiki/11-dify-agent-runtime|dify-agent-runtime]].

### Q12. Would you recommend the Docker Compose self-hosting path for a small team piloting Dify, and what trade-offs justify that call?

> [!tip]- Answer
> Yes for a pilot: `cp .env.example .env` then `docker compose up -d` with `VECTOR_STORE` selection is the fastest documented route to a working stack of API, workers, middleware, nginx, and SSRF proxy. The trade-off is operational weight, since env precedence (`.env` over `envs/*.env`), one-way env-sync drift tooling, and multi-service upkeep matter more once the pilot moves toward production. Revisit managed hosting or hardened deployment before promising SLAs. See [[wiki/12-docker|docker]].

### Q13. What does `docs/` cover, and what is the recommended cross-environment migration path?

> [!tip]- Answer
> `docs/` holds 46 files covering self-hosted setup, Grafana-over-Postgres monitoring, Kubernetes/Terraform/AWS/Alibaba/Sealos deployment options, localized overviews, contribution rules, and app migration. The recommended migration path is wizard export in the source environment plus package import in the target for workflow/advanced-chat apps and custom providers. Scripted export is reserved for repeatable automation, and secrets default to excluded (`include_secrets: false`). See [[wiki/13-docs|Docs]].

### Q14. How is the `e2e` suite orchestrated, and what conventions keep its scenarios deterministic?

> [!tip]- Answer
> The Cucumber + Playwright suite boots middleware/backend/frontend and seeds fixtures through `run-cucumber.ts`, `setup.ts`, and `seed-runner.ts`, with per-scenario browser contexts in `DifyWorld`. The default tag filter excludes axe/prepared/external/cloud runs, and console calls must use the generated oRPC client rather than handwritten URLs. Disposable resources use `E2E`-prefixed names and checked-in test materials for repeatability. See [[wiki/14-e2e|e2e]].

### Q15. What shared pieces live in `packages/`, and what are the contracts and UI library?

> [!tip]- Answer
> `packages/` holds generated API contracts (`@dify/contracts` with oRPC+Zod triples per domain), the generic Hono dev proxy, the barrel-less `dify-ui` primitive library of Base UI wrappers, and nuqs-jotai/jotai-tanstack-form state bridges plus tsconfig/icon/image/codemod tooling. The console entrypoint only merges generated output with manual overlays instead of defining routes. `dify-ui` exposes one primitive per subpath styled with `cva`/`cn`/design tokens. See [[wiki/15-packages|packages]].

### Q16. What guards and harnesses does `scripts/` provide?

> [!tip]- Answer
> It provides baseline-aware ast-grep CI guards that report only net-new matches for controller SQLAlchemy calls, `getattr()`, session mocks, and spec mocks, with reasoned `# guard-ignore` suppressions. A Node check enforces no unused web production code after knip, restoring the worktree afterward. A Locust SSE harness benchmarks `POST /v1/workflows/run` for TTFE, stream duration, and inter-event latency against a mock-OpenAI fixture app. See [[wiki/16-scripts|scripts]].

### Q17. Which SDKs ship in `sdks/`, and how do the Node.js client's auth, retry, and streaming work?

> [!tip]- Answer
> Only Node.js (`dify-client` 3.1.0, ESM, Node >= 18) and PHP (single `dify-client.php` on Guzzle) live in-repo, while Java, Go, and Ruby live in separate repositories. App endpoints use an app API token and knowledge-base/workspace endpoints a dataset token, with a stable `user` identifier on chat/completion payloads. The HTTP layer defaults to `https://api.dify.ai/v1` with `Bearer` auth, typed 401/429/422/upload errors, retry on timeout/network/rate-limit, and SSE `AsyncIterable` streams with a `toText()` collector. See [[wiki/17-sdks|Sdks]].

### Q18. How do the Agent Skills in `skills/` teach an agent to use `difyctl`?

> [!tip]- Answer
> One folder per skill with a `SKILL.md` and no index teaches discovery-first usage: the server publishes the operation catalog, so dotted op ids are looked up via `difyctl help` rather than assumed. Operations run as `difyctl run <words>` with per-field flags or `--input` bodies, `--json` for machine-readable output, and `--stream`/`--only`/`--output` for streaming and files. A single device-flow login with `DIFY_SERVER`/`DIFY_TOKEN` bypass and workspace pinning authenticates every call. See [[wiki/18-skills|skills]].

### Q19. What is the `web/` frontend, and how is it structured, served, and configured?

> [!tip]- Answer
> It is the Next.js 1.17.1 app with `output: 'standalone'` and vinext as the default dev/build path, rendering the console UI under `(commonLayout)` and shareable apps under `(shareLayout)`. The workflow canvas subtree is the largest component area, backed by generated oRPC console clients and typed env/config constants. Production ships as a multi-stage Docker image with an entrypoint mapping server URLs to `NEXT_PUBLIC_*` prefixes, while proxy rules control embeddable paths and framing. See [[wiki/19-web|web]].

### Q20. What monorepo-wide conventions do the top-level files enforce?

> [!tip]- Answer
> Root files define coverage omits, docker ignores, editorconfig formatting, pnpm strict workspace membership, and Codecov flags for web/dify-ui/api. ESLint is restricted to non-code files with Oxlint handling code via an explicit baseline, and staged hooks wire lint/format/type checks per file class. `AGENTS.md`, `SECURITY.md`, and `AUTHORS` fix the backend-command, private-vulnerability-report, and contributor conventions. See [[wiki/20-top-level-files|Top-level-files]].
