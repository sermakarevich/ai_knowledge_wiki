---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: hatchet-dev/hatchet

### Q1. What is Hatchet in one sentence, and why does its Postgres durability layer matter for self-hosting?

> [!tip]- Answer
> Hatchet is a self-hostable orchestration engine for background tasks, AI agents, and durable workflows with queuing, retries, durability, monitoring, alerting, and logging. It uses Postgres as the durability layer for both the task runtime and observability, which eases self-hosting for systems needing correctness, reliability, and horizontal scalability. Local startup uses the Hatchet CLI with Docker via `hatchet server start`. See [[wiki/01-overview|Overview]].

### Q2. What does `pkg/` hold, and how do tenant API tokens get validated?

> [!tip]- Answer
> `pkg/` holds shared Go libraries for analytics batching, auth (sessions, JWT, OAuth, RBAC), config, repository/SQLC access, scheduling, and worker/client runtimes. Tenant API tokens are Tink JWTs carrying `token_id`/`server_url`/`grpc_broadcast_address` claims, and validation checks signature, issuer/audience, server-URL match, DB existence, revocation, and expiry (default 90 days). Cookie sessions persist in Postgres with revocation on `MaxAge < 0`. See [[wiki/02-pkg|pkg]].

### Q3. What lives in `internal/`, and how does CEL evaluation plus the message-queue layer work?

> [!tip]- Answer
> `internal/` holds the server-side engine: CEL evaluation, message queues, background services (dispatcher, scheduler, controllers, ticker, ingestor, admin, streams), and shared utilities. CEL provides five pre-declared environments plus a `checksum()` extension with cost limits and timeouts, while the msgqueue layer uses one `Message` envelope capped at 16 MiB with pub/sub topics and per-(tenant, msgId) batching. Alerting fans failures to Slack and email, capped at 5 items per alert. See [[wiki/03-internal|internal]].

### Q4. How does the `api/` REST control plane authenticate and authorize requests?

> [!tip]- Answer
> The Echo-based `api/` plane tries authN in fixed order bearer, custom, then cookie, recording the winner in `auth_strategy`, with an `authdisabled` short-circuit. AuthZ dispatches on that strategy, enforces verified email plus tenant membership and RBAC (`OWNER` to `VIEWER`), and blocks bearer tokens from API-token management endpoints. A populator loads tenant and resource getters into context before strict OpenAPI handlers run. See [[wiki/04-api|Api]].

### Q5. What is `api-contracts`, and which gRPC services define the worker and ingest paths?

> [!tip]- Answer
> `api-contracts` is the single source of truth for API shapes: gRPC worker/operator/workflow/stream services plus OpenAPI REST schemas and paths. The legacy `Dispatcher` service defines the worker lifecycle (Register, Listen/ListenV2, Heartbeat, step-action events), while `EventsService` handles ingest (Push, BulkPush, PutLog, PutStreamEvent). V1 durable execution runs over a bidirectional `DurableTask` stream keyed by `invocation_count`. See [[wiki/05-api-contracts|api-contracts]].

### Q6. Which runnable binaries live in `cmd/`, and what do the admin, engine, and CLI binaries each do?

> [!tip]- Answer
> `cmd/` holds `hatchet-admin`, `hatchet-api`, `hatchet-cli`, `hatchet-engine`, `hatchet-lite`, `hatchet-loadtest`, `hatchet-migrate`, and `hatchet-staticfileserver`. `hatchet-admin` bootstraps instances (quickstart, keyset, seed, tokens), `hatchet-engine` runs scheduler/dispatcher/ingestor service sets, and the `hatchet` CLI offers trigger, worker dev, cron, and runs commands with JSON or Bubble Tea TUI output. `hatchet-migrate` applies embedded goose migrations. See [[wiki/06-cmd|cmd]].

### Q7. What does the `sql/` Postgres layer contain, and how are Atlas migrations converted to Goose?

> [!tip]- Answer
> `sql/` holds the durability layer: the Atlas-to-Goose converter, sqlc stub views, and v0/v1-core/v1-OLAP schemas. The converter walks `./sql/atlas`, renames dots to underscores, emits `-- +goose Up` headers, maps `atlas:txmode none` to `NO TRANSACTION`, and wraps functions in StatementBegin/End blocks. v0 is the legacy baseline, v1-core adds partitioned queues, and v1-olap is the append-only analytics tier. See [[wiki/07-sql|SQL]].

### Q8. What do the four SDKs in `sdks/` provide, and how is durable execution handled across languages?

> [!tip]- Answer
> `sdks/` ships Go, Python, TypeScript, and Ruby worker/client SDKs that declare workflows/tasks, run workers, push events, and manage runs via gRPC plus REST feature clients. The Go `Client` uses option bridges and per-client workers defaulting to 100 slots, while every language exposes the same feature-client surface (metrics, crons, rate limits, runs, webhooks). Durable execution is first-class, with eviction caches, durable listeners, and version-gated engine compatibility. See [[wiki/08-sdks|SDKS]].

### Q9. What makes up `frontend/`, and how does the dashboard talk to the backend?

> [!tip]- Answer
> `frontend/` is the React 18 + Vite dashboard app plus the Next.js docs site, the SDK-snippet generator, and the VS Code DAG-visualizer extension. The dashboard mounts a TanStack Router inside React Query, accesses backends through three generated Axios clients with an exchange-token interceptor, and centralizes polling via a `RefetchIntervalProvider` plus Jotai atoms. Quality gates are Cypress specs, and the VS Code extension renders workflow DAGs. See [[wiki/09-frontend|Frontend]].

### Q10. What does `examples/` demonstrate, and where must new doc snippets actually be contributed?

> [!tip]- Answer
> `examples/` is a 588-file, four-SDK demo tree for declaring workflows/tasks, triggering them, and operating workers across every major feature. Contributions must go to SDK sources (`sdks/typescript/src/v1/examples`, `sdks/python/examples`, `sdks/go/examples`, `sdks/ruby/examples`), not the generated mirrors, using `// >` / `// !!` block markup. Demos cover concurrency, affinity labels, crons, priorities, durable sleep/event/eviction, and multi-agent plus MCP tool patterns. See [[wiki/10-examples|Examples]].

### Q11. What is `hack/` for, and which CI guardrails diagnose load failures?

> [!tip]- Answer
> `hack/` is the dev/CI toolbox: one-off Postgres maintenance binaries, CI guardrails, load-observability samplers, local-dev bootstrapping, DB-model visualization, and OpenAPI/proto codegen plus installers. CI guards include `assert-auth-enabled.sh` for auth checks and `load-online-migrate.sh` for migrate-under-load, while cpu/pgstat/pprof samplers plus a loadreport renderer diagnose failures. Local runs boot via `start-api/engine/frontend/lite` scripts. See [[wiki/11-hack|Hack]].

### Q12. What automation lives in `.github/`, and how do builds, tests, and releases split?

> [!tip]- Answer
> `.github/` defines issue/PR templates with AI-disclosure checklists, Dependabot schedules, path-based labeler rules, stale and close-unaccepted-PR bots, and about 30 CI/release workflows. `build.yml` builds engine/API/dashboard images on amd64 and arm64, `test.yml` runs generate-diff, unit, integration, and e2e suites, and release chains pre-release manifests, CHANGELOG-gated `latest` promotion, and GoReleaser CLI publishing. See [[wiki/12-github|.github]].

### Q13. What do the two `.claude/` agent skills codify?

> [!tip]- Answer
> `.claude/` holds two self-updating skills: `build-tui-view` for building CLI terminal views with bubbletea/lipgloss from `frontend/app/src/pages/main/v1/` references using shared header/footer components, and `sdk-reference-docs` declaring generated `.mdx` must never be hand-edited with regeneration via `task generate-sdk-docs*`. Both require verifying paths and updating the SKILL.md when drift is found. See [[wiki/13-claude|.claude]].

### Q14. What conventions do the six `.cursor/` rule files enforce?

> [!tip]- Answer
> `.cursor/rules/` holds six `.mdc` files enforcing comment, logging, docs, Taskfile, and e2e-test conventions. Always-applied rules ban section-separator and what-narrating comments and require `task <name>` over raw shell; snippet rules name SDK trees the source of truth with `task generate-docs` regeneration; e2e rules require a running engine and shared-worker registration; docs rules ban em dashes and hand-edited generated `.mdx`. See [[wiki/14-cursor|.cursor]].

### Q15. What is the end-to-end flow for adding a new Hatchet server configuration option?

> [!tip]- Answer
> Add the field to the appropriate `pkg/config` struct with a `mapstructure` tag, wire it in the loader, and bind the env var in `BindAllEnv()` with `v.BindEnv`. Every new variable must then be documented in the self-hosting configuration reference plus any other relevant docs. The guide uses `request_timeout` and `HATCHET_REQUEST_TIMEOUT` as the canonical example. See [[wiki/15-server-config|Server config]].

### Q16. How do the repository root files jointly govern style, lint, and dev orchestration?

> [!tip]- Answer
> The root pins editor style (`.editorconfig`), VCS/linguist hygiene (`.gitattributes`), nine Go linters plus gofmt/goimports (`.golangci.yml`), and pre-commit changelog/lint gates. `AGENTS.md` and `AI_POLICY.md` set CI boot flags and AI-disclosure rules, while `Taskfile.yaml` orchestrates setup, codegen, lint, test, and release, and `docker-compose.release.yml` pins release images with shared Postgres config. See [[wiki/16-top-level-files|Top-Level Files]].

### Q17. Evaluation: A team needing durable background tasks and AI-agent orchestration with self-hosting asks whether to adopt Hatchet — what do you recommend and what should they verify first?

> [!tip]- Answer
> Recommend a scoped pilot over a blind rollout: Hatchet fits durable tasks, agent loops, and multi-agent patterns with Postgres durability, version-gated SDKs, and full dashboard observability. First verify the Postgres cost at their throughput versus Redis-backed queues, the engine/API plus `hatchet-lite` topology against their ops capacity, and SDK plus examples coverage for their language. Also trial migrations, alerting, and CI release gates on staging before committing. See [[wiki/01-overview|Overview]].
