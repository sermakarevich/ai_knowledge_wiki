---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: triggerdotdev/trigger.dev

### Q1. What is Trigger.dev in one sentence, and how do its durability and human-in-the-loop features differ from plain serverless platforms?

> [!tip]- Answer
> Trigger.dev is the open-source platform for building AI workflows and agents in TypeScript as durable, long-running tasks with retries, queues, observability, and elastic scaling. Unlike Lambda/Vercel-style serverless with timeouts, its tasks run with no timeouts, automatic retry on uncaught errors, checkpoint-based resume, and atomic versioning. Human-in-the-loop is built in via Waitpoints and `wait` pauses for approval, rejection, or feedback. See [[wiki/01-overview|Overview]].

### Q2. What are the roles of `@trigger.dev/core`, `@trigger.dev/sdk`, and the `trigger.dev` CLI, and what import rule distinguishes core from the SDK?

> [!tip]- Answer
> `@trigger.dev/core` is the shared foundation of types, Zod schemas, protocol/message types, and utilities consumed by the SDK, CLI, and webapp, and it must be imported via subpaths like `@trigger.dev/core/v3`, never the root. `@trigger.dev/sdk` is the customer-facing task API (`task`, `schedules.task`, `batch`, `runs`, `wait`, `retry`, `queue`, `metadata`, `logger`) imported from `@trigger.dev/sdk`, never `@trigger.dev/sdk/v3`. The `trigger.dev` CLI runs tasks locally in dev mode without containers and bundles, builds, and pushes Docker images in deploy mode, driven by `trigger.config.ts` resolution. See [[wiki/02-packages|packages]].

### Q3. Which internal package owns all new run-lifecycle logic, how is run state persisted, and how do billing and SSO handle the OSS case?

> [!tip]- Answer
> `@internal/run-engine` owns all new run-lifecycle logic through the `RunEngine` class orchestrating Batch, Checkpoint, Debounce, Dequeue, Enqueue, ExecutionSnapshot, RunAttempt, TTL, and Waitpoint systems. `@internal/run-store` persists run snapshots across Postgres, Redis, and the run-ops DB, while ClickHouse stores time-series analytics behind goose migrations. Billing and SSO are lazy plugin loaders with an OSS fallback via `LazyController`, skippable entirely with `forceFallback`. See [[wiki/03-internal-packages|internal-packages]].

### Q4. What are the two deployed apps in `apps/`, and how does the supervisor avoid overloading the platform?

> [!tip]- Answer
> `apps/supervisor` is the Node.js agent that dequeues work and runs task containers on Docker, Kubernetes, or compute, using a `SupervisorSession` dequeue loop with EWMA-based scaling, a `WorkloadManager`, and a `ResourceMonitor`. `apps/webapp` is the Remix 2.17.4 plus Express API, dashboard, and orchestration engine fronting a `RunEngine` singleton with two-stage trigger/dequeue resolution. The supervisor applies a fail-open dequeue backpressure gate that skips dequeues and freezes scale-up while an engaged verdict is fresh. See [[wiki/04-apps|apps]].

### Q5. What does the `ai/` component actually contain, and what do its three reference files prescribe?

> [!tip]- Answer
> Despite the name, `ai/` contains only contributor reference notes, not model adapters or agent helpers: `migrations.md`, `repo.md`, and `tests.md` under `ai/references/`. The migrations guide requires editing the database Prisma schema, creating an unapplied migration, stripping auto-generated join-table and index noise, then applying locally. The tests guide mandates vitest exclusively with colocated tests, no mocks or spies, and `redisTest`/`postgresTest`/`containerTest` helpers. See [[wiki/05-ai|ai]].

### Q6. How is the `docs/` site built, and what authoring conventions must new pages follow?

> [!tip]- Answer
> `docs/` is a Mintlify MDX documentation site configured by `docs.json` with navigation under `navigation.dropdowns` and local dev on port 3050. New pages need an MDX file with `title`, `description`, and optional `sidebarTitle` frontmatter, registered in `docs.json`, using Mintlify components like `<Note>` and `<Steps>`. Code examples must import from `@trigger.dev/sdk` and use `typescript`, `bash`, or `json` language tags. See [[wiki/06-docs|docs]].

### Q7. How does `hosting/` wire self-hosted Trigger.dev, and how are secrets and realtime streams configured?

> [!tip]- Answer
> `hosting/` packages self-hosting as a Docker Compose stack plus a Kubernetes Helm chart joining the webapp, supervisor/worker plane, and bundled datastores. The Docker stack requires secrets from `.env.example` with no defaults, filled by `generate-secrets.sh` without overwriting existing values unless forced. Realtime streams default to v2 on the bundled s2-lite service with fallback to Redis-backed v1 or hosted S2. See [[wiki/07-hosting|Hosting]].

### Q8. What does the top-level `docker/` directory provide for local development, and what runs at container boot?

> [!tip]- Answer
> The multi-stage `docker/Dockerfile` builds the webapp image and boots via `scripts/entrypoint.sh`, while `docker-compose.yml` defines the core local-dev stack of postgres, redis, minio, electric, clickhouse, and s2. `docker-compose.extras.yml` adds opt-in services such as a second Electric shard, toxiproxy, otel-collector with Prometheus and Grafana, and a Redis cluster. The entrypoint gates on `DATABASE_HOST` and runs Prisma, run-ops shard, dashboard-agent, and ClickHouse goose migrations unless skipped. See [[wiki/08-docker|Docker]].

### Q9. What container images does `base-images/` publish for deployed task containers, and how are they pinned?

> [!tip]- Answer
> It builds pinned Debian images published as `triggerdotdev/node:<major>-bookworm` and `triggerdotdev/bun` variants, each with a `-build` toolchain variant carrying `python3 make g++`. Bun images copy `/usr/local/bin/bun` from a pinned `oven/bun` image onto either node slim or plain bookworm-slim, selected via `RUNTIME_KIND`. Every input is pinned in `images.json` with digests, while tags stay mutable for security rebuilds alongside immutable per-publish tags. See [[wiki/09-base-images|base-images]].

### Q10. What maintenance and release jobs do `scripts/` utilities perform for queues and publishing?

> [!tip]- Answer
> `batch-concurrency-cleaner.sh` loops to atomically `SREM`-clean stale batch-concurrency entries, and `recover-stuck-runs.ts` re-queues runs stuck in `currentConcurrency` but still `QUEUED` in Postgres, with dry-run when no write Redis URL is given. Release tooling enhances changeset PR bodies, generates GitHub releases, stamps preview versions, and bundles version-pinned SDK docs from `docs.json` into `packages/trigger-sdk/docs/`. `docker.mjs` wraps `docker compose` with config loading and an `--app-env` injection mode. See [[wiki/10-scripts|Scripts]].

### Q11. What end-to-end and database coverage does `tests/` provide in exactly four files?

> [!tip]- Answer
> A Playwright spec automates signup via magic link plus org/project onboarding, then verifies jobs from a test Next.js project through the dashboard. Global setup seeds a fixed test user, org, project, and dev/prod environments with fixed API keys via Prisma, and teardown deletes the test org and user. A shared `setDB` helper builds a `PrismaClient` from `DATABASE_URL`, runs a callback, and disconnects. See [[wiki/11-tests|Tests]].

### Q12. What is `patches/`, and what do three representative patches change?

> [!tip]- Answer
> `patches/` holds 13 pnpm patches applied on install via `pnpm.patchedDependencies`, each a diff against a published package. The Remix router patch caches route-manifest matching work, the Anthropic SDK patch preserves tools when tool-choice is `"none"`, and the Kubernetes client patch threads `fieldSelector` through informers with a headers timeout. The Upstash ratelimit patch fixes the token-bucket guard to compare against `incrementBy`. See [[wiki/12-patches|Patches]].

### Q13. What four risks do the custom oxlint plugins guard against?

> [!tip]- Answer
> One rule forces `throw await helper()` or `return helper()` for async redirect helpers so a pending `Promise` is never thrown instead of a `Response`, with auto-fix inside async functions. A second flags unbounded Prisma `in`/`notIn` list filters that churn prepared statements, accepting only fixed-arity literals or `boundedIn()`. A third blocks run-graph delegates from the wrong database client to enforce run-ops residency. A fourth requires `zod/v4` import sources with auto-fix. See [[wiki/13-oxlint-plugins|oxlint-plugins]].

### Q14. What are the non-negotiable rules for defining, waiting on, scheduling, and streaming v4 tasks?

> [!tip]- Answer
> Basic tasks must use `task`, `schemaTask`, or `schedules.task` from `@trigger.dev/sdk`, never `client.defineJob`, and must export tasks with unique IDs. `triggerAndWait`, `batchTriggerAndWait`, and `wait.*` return `Result` objects checked via `ok`/`unwrap` and must never sit inside `Promise.all`. Schedules use no-seconds cron with declarative or imperative creation and fire only from a running dev CLI or the latest Staging/Production deploy. See [[wiki/14-rules|rules]].

### Q15. How do `.server-changes/` entries differ from `.changeset/` entries, and when is each required?

> [!tip]- Answer
> `.server-changes/` tracks user-facing changes to server-only components like webapp and supervisor as one-line markdown files with `area` plus `type` frontmatter, since changesets only version published npm packages. Package-only user-facing changes use a changeset alone, and mixed PRs rely on the changeset unless the server change is user-facing without needing one. `.changeset/config.json` pins all `@trigger.dev/*` packages as one fixed group with public npm access on `main`, ignoring webapp, supervisor, and plugins. See [[wiki/15-server-changes|.server-changes]] and [[wiki/17-changeset|.changeset]].

### Q16. What gates, publishes, and audits code in `.github/`?

> [!tip]- Answer
> `pr_checks.yml` is the single PR gate fanning out through path filters to code-quality, typecheck, runops, migration, webapp, e2e, packages, and SDK-compat checks. Publishing splits into callable webapp and worker workflows with Trivy scans, while releases flow through changeset PRs, npm publishing, Docker and Helm tagging, and changelog dispatch. External PRs are gated by vouch checks, and agent audits cover CLAUDE.md drift, review-guide drift, and observability maps. See [[wiki/16-github-automation|.github]].

### Q17. How do `.claude/` and `.cursor/` each steer coding agents?

> [!tip]- Answer
> `.claude/` is the repo agent-operating system with severity-graded review rules, path-scoped database and docs fences, read-only reviewer versus minimal-diff writer versus no-code architect agents, and task skills that mandate `task` from `@trigger.dev/sdk` without `Promise.all` around waits. `.cursor/` configures the Cursor assistant with a `deslop` cleanup command, a Linear MCP server, monorepo command rules, low-cardinality OTEL metric rules, and thin pointers to the `ai/references` migration, repo, and test guides. See [[wiki/18-claude|.claude]] and [[wiki/19-cursor|.cursor]].

### Q18. What do `.zed/tasks.json` and `.configs/tsconfig.base.json` each configure?

> [!tip]- Answer
> `.zed` defines a single Zed editor task labeled `Build packages` that runs a filtered pnpm build reusing the current terminal pane with echo enabled. `.configs` provides the shared base TypeScript preset targeting ES2022 with NodeNext modules, strict checks including `noUncheckedIndexedAccess`, and tuned relaxations like `skipLibCheck` with `resolveJsonModule`. Together they standardize one-click builds and compiler semantics across the monorepo. See [[wiki/20-zed|.zed]] and [[wiki/21-configs|.configs]].

### Q19. How do the root-level files jointly define checkout, build, test, and release behavior?

> [!tip]- Answer
> Environment defaults live in `.env.schema` while ignores, formatting via oxfmt, linting via oxlint with custom trigger rules, hooks via lefthook, and dead-code checks via knip enforce quality. Workspace membership and toolchain are pinned by pnpm workspaces, the lockfile, `.nvmrc`, and the Turbo pipeline, with Playwright and vitest configs plus timing data orchestrating tests. Contributor and release routing lives in AGENTS.md, CHANGESETS.md, RELEASE.md, and SECURITY.md. See [[wiki/22-top-level-files|Top-level-files]].

### Q20. Evaluation: A team needs durable long-running AI agent tasks with self-hosting — should they adopt Trigger.dev, and what should they verify first?

> [!tip]- Answer
> Recommend a pilot, not a blind rollout: the durable no-timeout tasks, queues, retries, realtime hooks, plus Docker Compose and Helm self-hosting with pinned base images, fit the need well. First verify the webapp plus supervisor topology, secret generation, and s2 versus Redis realtime against their ops capacity, and confirm the SDK v4 task, schedule, and realtime rules match their TypeScript codebase. Also trial queue-recovery scripts and CI release gates on a staging deploy before committing. See [[wiki/01-overview|Overview]] and [[wiki/07-hosting|Hosting]].
