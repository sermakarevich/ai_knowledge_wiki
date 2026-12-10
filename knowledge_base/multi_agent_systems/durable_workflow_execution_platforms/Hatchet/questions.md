---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: hatchet-dev/hatchet

### Q1. What is Hatchet in one sentence, and which task, workflow, scale, and observability primitives define it?

> [!tip]- Answer
> Hatchet is a Postgres-backed orchestration engine for background tasks, AI agents, and durable workflows with queuing, retries, durability, monitoring, alerting, and logging. Task primitives include fire-and-forget/wait functions, retries with exponential backoff, cron and scheduled runs, worker-label routing, event listeners, and webhooks. Workflows add durable tasks, DAGs, and pause/resume via durable sleep or event waits, scaled by priority, static/dynamic rate limits, concurrency-based fair scheduling, and worker slots. See [[wiki/01-overview|Overview]].

### Q2. What two agent skills live in `.claude/`, and what is the single most important rule of each?

> [!tip]- Answer
> `.claude/` holds the `build-tui-view` skill for building Hatchet CLI TUI views with `bubbletea` and `lipgloss` using reusable `view.go` components, and the `sdk-reference-docs` skill for regenerating SDK reference docs. The TUI skill mandates a frontend-first workflow mapping `frontend/app/src/pages/main/v1/` columns, hooks, and API queries to Go client calls. The docs skill forbids hand-editing generated `.mdx` under `frontend/docs/content/docs/reference/`, requiring regeneration via `task generate-sdk-docs`. See [[wiki/02-claude|.claude]].

### Q3. What do the six `.cursor/` rules enforce about comments, logging, docs snippets, and Taskfile usage?

> [!tip]- Answer
> The six `.mdc` rules ban section-separator banners and what-only narration, require why-explanations, set Python Google-style docstrings with specific type-ignore codes, and set Go godoc plus a `l` (not `logger`) `*zerolog.Logger` field. SDK examples under `sdks/` are the source of truth with `# >` / `# !!` snippet markers, regenerated via `task generate-docs`, while docs prose bans em dashes and mandates `task <task-name>` over raw shell commands. See [[wiki/03-cursor|.cursor]].

### Q4. How does `.github/` standardize issue intake, dependency updates, PR labeling, and releases?

> [!tip]- Answer
> Intake uses `[BUG]` and `[FEAT]` issue templates with environment, repro, and AI-disclosure sections, plus a PR template requiring a `Fixes #` link and docs/CHANGELOG checks. Dependabot updates weekly on Mondays for github-actions, gomod, and npm, while `labeler.yml` maps changed paths to `sdk-*`, `engine`, `dashboard`, and `documentation` labels. CI splits by area (app, docs, build, test, per-language SDK workflows) and releases fan out through pre-release GHCR images, CLI GoReleaser, SDK-doc regenerators, and VS Code publishers. See [[wiki/04-github|.github]].

### Q5. How does the `api` v1 server authenticate, authorize, and populate each REST request?

> [!tip]- Answer
> The Echo-based server authenticates in `AuthN.authenticate` by trying bearer, then custom, then cookie strategies, with bearer supporting `X-Exchange-Token` exchange tokens and tenant JWT validation. Authorization dispatches on the `auth_strategy` context value, blocks bearer tokens from API-token management operations, requires verified email except for current-user/logout, and enforces tenant membership with OWNER > ADMIN > MEMBER > VIEWER RBAC inheritance. The `Populator` hydrates `x-resources` path params with registered getters and rejects mismatched child resources with 403. See [[wiki/05-api|api]].

### Q6. Which gRPC services and REST surfaces do `api-contracts` define for workers, operators, and event ingestion?

> [!tip]- Answer
> The legacy `Dispatcher` service exposes worker lifecycle RPCs (`Register`, `Listen`/`ListenV2`, `Heartbeat`, `Unsubscribe`) plus task-reporting RPCs, while `EventsService` handles `Push`, `BulkPush`, replay, and log/stream events. V1 adds `V1Dispatcher.DurableTask` bidirectional streaming and `OperatorService` (`Register`, `Listen`, `SendStepActionEvent`, `DurableTask`) for out-of-process operators. The REST surface is declared in `openapi.yaml` (3.1.0, bearer plus cookie auth) with per-resource schemas and path files. See [[wiki/06-api-contracts|api-contracts]].

### Q7. Which binaries live in `cmd/`, and what does each of `hatchet-admin`, `hatchet-api`/`hatchet-engine`, and the `hatchet` CLI do?

> [!tip]- Answer
> `cmd/` holds `hatchet-admin`, `hatchet-api`, `hatchet-cli`, `hatchet-engine`, `hatchet-lite`, `hatchet-loadtest`, `hatchet-migrate`, and `hatchet-staticfileserver`, each a cobra entrypoint. `hatchet-admin` provisions instances via `quickstart` (certs, keys, seed), identity seeding, and token minting. `hatchet-api` and `hatchet-engine` are the split server processes (REST API versus scheduler/dispatcher/ingestor/controllers), while the `hatchet` CLI offers profile-driven `runs`, `cron`, `worker`, and `trigger` commands with TUI and `--output json` modes. See [[wiki/07-cmd|cmd]].

### Q8. What is the three-step workflow for adding a new Hatchet server configuration value?

> [!tip]- Answer
> First add the typed struct field with a `mapstructure` tag in the appropriate `pkg/config` package. Then bind the key to its env var with a `BindEnv` call in `BindAllEnv()` in `pkg/config/loader/loader.go`. Finally document the variable in a `Variable | Description | Default Value` table in the self-hosting configuration docs. See [[wiki/08-contributing|Contributing]].

### Q9. How are the 582 `examples/` files organized, and what is the rule for contributing to them?

> [!tip]- Answer
> `examples/` is a four-SDK (Go, Python, Ruby, TypeScript) runnable cookbook pairing each worker/task definition with a trigger or run script, following a `NewClient` to declare to `NewWorker` to `StartBlocking` lifecycle. It demonstrates DAGs with `WithParents`, concurrency and batch controls, event/cron/schedule/webhook triggers, durable `SleepFor`/`WaitForEvent` primitives, and agent patterns like reasoning loops, fan-out, RAG, and human-in-the-loop approval. Contributions must be made in the SDK sources since `examples/` mirrors are generated and docs snippets use `// >` block markup. See [[wiki/09-examples|Examples]].

### Q10. What are the four parts of `frontend/`, and how does the dashboard talk to the backend?

> [!tip]- Answer
> The frontend is a Vite plus React dashboard SPA in `frontend/app`, a Next.js/Fumadocs docs site in `frontend/docs`, a snippet generator in `frontend/snippets`, and a VS Code extension visualizing workflow DAGs inline. The SPA boots via `src/main.tsx` with `QueryClientProvider` around the router and accesses backends only through three generated OpenAPI clients (`api`, `cloudApi`, `controlPlaneApi`) with repeat-array param serialization. Tenant onboarding uses `generateTenantSlug` plus saver forms, and quality gates are Cypress E2E specs. See [[wiki/10-frontend|Frontend]].

### Q11. What lives in `hack/`, and how does it guard images, load-test, and regenerate code?

> [!tip]- Answer
> `hack/` holds one-off operational Go tools, CI/E2E/load-test harnesses, and local-dev, codegen, install, and observability scripts with no production service code. `assert-auth-enabled.sh` boots images and asserts `authDisabled=false` plus 401/403 on unauthenticated calls, while the sampler-plus-`loadreport` pipeline collects CPU/pgstat/pprof data into sanitized GitHub markdown with Mermaid charts. Codegen tooling bundles OpenAPI, regenerates protobuf stubs, and renders the HTML DB explorer, with local dev driven by `hack/dev` starters. See [[wiki/11-hack|hack]].

### Q12. What engine internals does `internal/` provide for expression evaluation, messaging, and runtime services?

> [!tip]- Answer
> `internal/cel` evaluates tenant CEL with hard guardrails (`MaxEvalCost`, 5s max duration) across five typed environments plus a 50000-entry LRU of compiled boolean programs. `internal/msgqueue` defines the 16MiB `Message` contract with per-tenant pub/sub buffers and three backends: NATS (at-most-once), Postgres (LISTEN/NOTIFY with durable fallback), and RabbitMQ channel-pooled queues. `internal/services/*` implements the runtime with admin, dispatcher, ingestor services plus task, OLAP, retention, and metrics background controllers. See [[wiki/12-internal|internal]].

### Q13. What shared libraries does `pkg/` provide, and how do analytics, auth, and persistence fit in?

> [!tip]- Answer
> `pkg/` is the shared Go library tree imported by every Hatchet service. `pkg/analytics` batches high-throughput counts keyed by resource, action, tenant, and token into PostHog, while `pkg/auth` provides DB-backed sessions, Tink-JWT tenant and exchange tokens, OAuth configs, and RBAC validated against the OpenAPI spec. `pkg/repository` plus generated `sqlcv1` is the persistence interface layer consumed by `pkg/scheduling/v1` and `pkg/operator`, with `pkg/client` and `pkg/v1` as thin SDK-facing shims. See [[wiki/13-pkg|pkg]].

### Q14. How are the four SDKs structured, and what do Go workers, batch tasks, and eviction policies look like?

> [!tip]- Answer
> `sdks/` ships parallel Go, TypeScript, Python, and Ruby client libraries (1915 source files) that declare workflows, run workers, push events, and manage runs, crons, and schedules. The Go `Client` lazy-loads feature clients while workers use unified `slot_config` with fallback to a legacy dual-worker on engines older than `v0.78.23`. Batch tasks use `BatchConfig` with forced zero retries, and durable-task eviction (`TTL 15m`, capacity eviction allowed, priority 0) is mirrored across all four SDKs. See [[wiki/14-sdks|sdks]].

### Q15. How does `sql/` convert migrations, stub Postgres features, and layer the v0, v1-core, and v1-OLAP schemas?

> [!tip]- Answer
> The Atlas-to-Goose converter rewrites `./sql/atlas` migrations into Goose format with `-- +goose Up`, `NO TRANSACTION` mapping, and `StatementBegin/End` wrapping for functions and `DO` blocks. Six `WHERE false` stub views satisfy the sqlc generator for Postgres system catalogs. The legacy v0 baseline defines ~25 enums plus core tables, v1-core adds range/hourly/weekly/monthly partition helpers with duration utilities, and v1-OLAP adds status-priority functions with range-partitioned task, DAG, and run fact tables. See [[wiki/15-sql|sql]].

### Q16. Which root-level files control formatting, linting, commits, local runtime, and repo policy?

> [!tip]- Answer
> `.editorconfig` forces LF endings with tab indent for Go and 2-space for TS/JS/YAML, while `.golangci.yml` enables nine linters with `gofmt` plus `goimports`. Commits follow conventional types with a 120-char header limit via commitlint and pre-commit changelog-sync hooks. `Caddyfile` plus compose files wire the local proxy and release runtimes, `Taskfile.yaml` is the dev entrypoint, and `AGENTS.md`, `AI_POLICY.md`, and `SECURITY.md` mandate CI security-check disabling, AI disclosure, and vulnerability reporting. See [[wiki/16-top-level-files|top-level-files]].

### Q17. Evaluation: A team needing durable AI-agent workflows with self-hosting asks whether to adopt Hatchet — what should you recommend and what must they verify first?

> [!tip]- Answer
> Recommend a pilot, not a blind rollout: Hatchet fits durable agent loops, fan-out, RAG, and human-in-the-loop approval with Postgres-backed durability, fair scheduling, and Cloud or self-hosted deployment. First verify their throughput against the ~10k tasks/second durable-queue profile versus higher-throughput Redis/RabbitMQ needs, confirm their trigger mix (events, cron, webhooks, durable sleeps/waits) and scale controls match, and trial local setup via the CLI plus the relevant SDK cookbook before committing. See [[wiki/01-overview|Overview]].
