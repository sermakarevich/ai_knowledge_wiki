> [[index|Wiki]] | [[summary|Summary]]
# triggerdotdev/trigger.dev — Digest

## 1. [[wiki/01-overview|Overview]]
**In one sentence:** Trigger.dev is the open-source platform for building AI workflows and agents in TypeScript with durable, long-running tasks with retries, queues, observability, and elastic scaling (chunks/01-overview.md:27).
## Key points
- Trigger.dev is the open-source platform for building AI workflows in TypeScript, described as long-running tasks with retries, queues, observability, and elastic scaling (chunks/01-overview.md:27).
- It is positioned as the platform for building AI agents using existing frameworks, services, and LLMs, deployed to Trigger.dev to get durable long-running tasks with retries, queues, observability, and elastic scaling out of the box (chunks/01-overview.md:33).
- Tasks execute with no timeouts, unlike AWS Lambda, Vercel, and other serverless platforms, and handle resource-heavy tasks without timeouts (chunks/01-overview.md:35, chunks/01-overview.md:52).
- Durability is provided by durable tasks, retries, queues and idempotency, plus automatic retry on uncaught error, checkpoint-based resume, and atomic versioning that does not affect running tasks (chunks/01-overview.md:37, chunks/01-overview.md:65, chunks/01-overview.md:66, chunks/01-overview.md:67).
- Tasks allow runtime freedom via system packages and build extensions to run browsers, Python scripts, FFmpeg, and more (chunks/01-overview.md:39, chunks/01-overview.md:55).
- Human-in-the-loop is supported by programmatically pausing tasks until a human can approve, reject, or give feedback, including Waitpoints at decision points and `wait` pauses for a specified duration (chunks/01-overview.md:41, chunks/01-overview.md:59, chunks/01-overview.md:61).
- Realtime and frontend integration are provided by subscribing to runs or streaming AI responses, Trigger-Realtime run updates with LLM streaming support, React hooks, run metadata, tags, and bulk actions on runs (chunks/01-overview.md:43, chunks/01-overview.md:54, chunks/01-overview.md:56, chunks/01-overview.md:71, chunks/01-overview.md:72, chunks/01-overview.md:73).
- Every run has full tracing and logs with a full trace view of every task run, plus error alerts / real-time failure and deployment notifications (chunks/01-overview.md:45, chunks/01-overview.md:69, chunks/01-overview.md:70, chunks/01-overview.md:74, chunks/01-overview.md:111, chunks/01-overview.md:113).

## 2. [[wiki/02-packages|packages]]
**In one sentence:** Public `packages/` holds the customer-facing SDKs, CLI, and shared core runtime for defining, triggering, and executing durable TypeScript tasks.
## Key points
- `@trigger.dev/core` is the shared foundation (types, Zod schemas, protocol/message types, utilities) consumed by the SDK, CLI, and webapp, with a strict subpath-import rule (`@trigger.dev/core/v3`, never the root) (`packages/core/CLAUDE.md:5-7`).
- `@trigger.dev/sdk` is the customer-facing task API exposing `task`, `schedules.task`, `batch`, `runs`, `wait`, `retry`, `queue`, `metadata`, and `logger` from `@trigger.dev/sdk` (not `@trigger.dev/sdk/v3`) (`packages/trigger-sdk/CLAUDE.md:3-10`).
- `trigger.dev` CLI (executable `trigger`) runs tasks locally in dev mode (`src/dev/`, no containers) and bundles/builds/pushes Docker images in deploy mode (`src/build/`, `src/deploy/archiveContext.ts`, `src/deploy/buildImage.ts`) (`packages/cli-v3/CLAUDE.md:3-11`).
- `trigger.config.ts` resolution (`loadConfig`/`watchConfig` with `cwd`, `overrides`, `configFile`, `warn`) drives project ref, task dirs, ignore patterns, runtime, telemetry, and build settings (`packages/cli-v3/src/config.ts:33-47`).
- `@trigger.dev/redis-worker` is the Redis-backed background job system for the webapp and run engine, built around `src/worker.ts`, `src/queue.ts`, and `src/fair-queue/` (`packages/redis-worker/CLAUDE.md:3-9`).
- `@trigger.dev/react-hooks` exposes realtime/frontend React bindings (`useRun`, `useRealtime`, `useTaskTrigger`, `useWaitToken`, `useInputStreamSend`, `useSessionStream`, `useSessionStreamChannel`) (`packages/react-hooks/src/index.ts:1-10`).
- `@trigger.dev/schema-to-json` converts Zod/Yup/ArkType/TypeBox/Effect schemas to JSON Schema Draft 7 via `schemaToJsonSchema(schema, options?)` with `ConversionOptions.useReferences` (`packages/schema-to-json/src/index.ts:12-41`).
- Supporting packages are `plugins` (RBAC/SSO/API-key policy plugin types), `python` (`python.run(scriptArgs, options)` subprocess bridge), and `rsc` (`rscExtension(options?)` build extension) (`packages/plugins/src/index.ts:1-31`, `packages/python/src/index.ts:16-20`, `packages/rsc/src/build.ts:5-11`).

## 3. [[wiki/03-internal-packages|internal-packages]]
**In one sentence:** `internal-packages/` is the set of private shared libraries — run lifecycle, persistence, analytics, auth, and platform services — that back the public `packages/` SDKs and the deployed `apps/`.
## Key points
- `billing` (`@trigger.dev/billing`) and `sso` (`@trigger.dev/sso`) are lazy plugin loaders with an OSS fallback: `LazyController` imports `@triggerdotdev/plugins/billing` (internal-packages/billing/src/index.ts:95) and `@triggerdotdev/plugins/sso` (internal-packages/sso/src/index.ts:671), and `forceFallback` skips the importer entirely (internal-packages/billing/src/loader.test.ts:325).
- `run-engine` (`@internal/run-engine`) owns ALL new run-lifecycle logic via the `RunEngine` class (`src/engine/index.ts`) orchestrating Batch, Checkpoint, Debounce, DelayedRun, Dequeue, Enqueue, ExecutionSnapshot, PendingVersion, RunAttempt, TTL, and Waitpoint systems (internal-packages/run-engine/CLAUDE.md:27).
- `run-store` (`@internal/run-store`) persists run snapshots across Postgres (`PostgresRunStore`), Redis (`redisSnapshotStore`), and the run-ops DB (`runOpsStore`), re-exported from a single index (internal-packages/run-store/src/index.ts:1).
- `clickhouse` (`@internal/clickhouse`) stores time-series analytics (task runs, events, metrics, LLM usage, queue metrics, sessions, webhooks, errors) behind goose SQL migrations in `schema/` and a typed client (`ClickhouseClient` / `NoopClient`) (internal-packages/clickhouse/src/index.ts:3).
- `database` (`@trigger.dev/database`) re-exports generated Prisma plus `boundedIn`, `infraError`, `infraRetry`, and `transaction` helpers (internal-packages/database/src/index.ts:1), while `run-ops-database` exposes only `PrismaClient as RunOpsPrismaClient` to avoid a class-name clash (internal-packages/run-ops-database/src/index.ts:3).
- `cache` (`@internal/cache`) wraps `@unkey/cache` with Redis (`RedisCacheStore`), `MemoryStore`, and an O(1) `LRUMemoryStore` keyed as `${namespace}::${key}` with lazy `staleUntil` expiry (internal-packages/cache/src/stores/lruMemory.ts:53).
- `webhook-engine` / `schedule-engine` encapsulate delivery (`WebhookEngine`, `parseFilter`, `signWithVerifierConfig`, `verify`) (internal-packages/webhook-engine/src/index.ts:1) and scheduling (`ScheduleEngine`, `calculateNextNominalTimestamp`, schedule-window helpers) (internal-packages/schedule-engine/src/index.ts:1); `tsql` (TriggerSQL, derived from HogQL) compiles a tenant-safe DSL to ClickHouse SQL (internal-packages/tsql/README.md:3).

## 4. [[wiki/04-apps|apps]]
**In one sentence:** `apps/` holds the two deployed runtime apps — `supervisor` (the Node.js agent that dequeues work and runs task containers on Docker/Kubernetes/compute) and `webapp` (the Remix + Express API, dashboard, and run-orchestration engine).
## Key points
- `apps/supervisor` is a Node.js app that manages task execution containers: it receives work from the platform, starts Docker/Kubernetes containers, monitors execution, and reports results (`chunks/10-apps.md:61`).
- `SupervisorSession` manages the dequeue loop with EWMA-based dynamic scaling, `WorkloadManager` abstracts Docker vs Kubernetes execution, and `ResourceMonitor` tracks CPU/memory during execution (`chunks/10-apps.md:73-76`).
- The supervisor talks to the platform via Socket.io and HTTP and receives task assignments through the dequeue protocol from the webapp (`chunks/10-apps.md:78`).
- Dequeue backpressure is a fail-open gate: a `BackpressureMonitor` reads a verdict (`{ engaged, ts? }`) from a signal source on a refresh tick and skips dequeues / freezes scale-up while engaged, releasing past `maxVerdictAgeMs` or on explicit `null` (`chunks/10-apps.md:730-744`, `chunks/10-apps.md:825-859`).
- `apps/webapp` is a Remix 2.17.4 app serving as the main API, dashboard, and orchestration engine, fronted by an Express server (`server.ts`) (`chunks/10-apps.md:12094-12096`).
- The webapp integrates `@internal/run-engine` via a `RunEngine` singleton (`app/v3/runEngine.server.ts`) whose services in `app/v3/services/` and `app/runEngine/` perform all run-lifecycle operations, with new code targeting engine V2 (`chunks/10-apps.md:12150-12154`, `chunks/10-apps.md:282785-283010`).
- Triggering is the highest-throughput path (`triggerTask.server.ts` / `batchTriggerV3.server.ts`) and follows a two-stage resolution pattern: TTL only at trigger time, full task defaults (retry, machine, maxDuration) at dequeue time (`chunks/10-apps.md:12166-12173`).
- Background execution uses `@trigger.dev/redis-worker` (`commonWorker`, `alertsWorker`, `batchTriggerWorker`) and realtime uses Socket.io plus Electric SQL dashboard sync (`chunks/10-apps.md:12156-12162`).

## 5. [[wiki/05-ai|ai]]
**In one sentence:** The `ai/` component in this chunk contains only contributor reference notes describing Prisma migration cleanup, monorepo layout, and vitest/testcontainer usage, not model adapters or agent helpers.
## Key points
- `ai/` grounds exactly three reference files under `ai/references/`: `migrations.md`, `repo.md`, and `tests.md` (ai/references/migrations.md:6, ai/references/repo.md:132, ai/references/tests.md:173).
- `migrations.md` directs contributors to edit `internal-packages/database/prisma/schema.prisma` and then create an unapplied migration with `pnpm run db:migrate:dev:create --name "add_new_column_to_table"` from `internal-packages/database` (ai/references/migrations.md:11-20).
- `migrations.md` requires stripping auto-generated join-table primary-key, index-drop, and `SecretStore`/`TaskRun` index statements from the new migration, leaving only the intended `AlterEnum`/`AlterTable` changes such as `ADD VALUE 'DELAYED'` and `ADD COLUMN "debounce" JSONB` (ai/references/migrations.md:71-122).
- `migrations.md` applies the edited migration with `pnpm run db:migrate:local && pnpm run generate` from `internal-packages/database` (ai/references/migrations.md:124-129).
- `repo.md` defines the repo as a `pnpm 10.33.2` monorepo using turborepo `@turbo.json`, with `apps/webapp` as the Remix API/dashboard and `apps/supervisor` as the Node.js task-execution/engine-API/Docker-or-Kubernetes interface (ai/references/repo.md:137-142).
- `repo.md` enumerates public `packages/` (`trigger-sdk`, `cli-v3`, `core`, `build`, `react-hooks`, `redis-worker`) and internal `internal-packages/*` (`database` Prisma client/schema, `run-engine` Run Engine 2.0 lifecycle, `redis` `createRedisClient`, `testcontainers` vitest helpers), plus `references/*` test workspaces, `docs/` Mintlify site, `docker/Dockerfile`, `docker/docker-compose.yml`, and `CONTRIBUTING.md` (ai/references/repo.md:144-170).
- `tests.md` mandates vitest exclusively, running per-workspace with `pnpm run test --filter webapp` and per-file after `cd apps/webapp` via `pnpm run test ./src/components/Button.test.ts`, building dependencies first when needed with `pnpm run build --filter webapp` (ai/references/tests.md:176-197).
- `tests.md` forbids mocks/spies/stubs/fakes/sinon, requires colocated `*.test.ts` files, setup/action/assertion structure with long names, `seedrandom` for randomness via caller-provided seed, and `redisTest`/`postgresTest`/`containerTest` helpers exposing `redisOptions` and/or `prisma` (ai/references/tests.md:199-261).

## 6. [[wiki/06-docs|docs]]
**In one sentence:** The `docs/` collection is the Mintlify-based MDX source for the published Trigger.dev documentation site, covering authoring conventions, navigation config, and conceptual/how-to/reference pages for tasks, agents, realtime, and operations.
## Key points
- `docs/` is a Mintlify documentation site whose main config is `docs.json`, with navigation defined via `navigation.dropdowns` → groups → pages (`docs/CLAUDE.md`, chunk 13-docs.md:15-22).
- New pages are added by creating an MDX file and registering its path in `docs.json` navigation under the correct group (`docs/CLAUDE.md`, chunk 13-docs.md:36-39).
- Pages are MDX with `title`, `description`, and optional `sidebarTitle` frontmatter, and use Mintlify components `<Note>`, `<Warning>`, `<Info>`, `<Tip>`, `<CodeGroup>`, `<Expandable>`, `<Steps>`/`<Step>`, `<Card>`/`<CardGroup>` (`docs/CLAUDE.md`, chunk 13-docs.md:26-52).
- Code examples must import from `@trigger.dev/sdk` (never `@trigger.dev/sdk/v3`) and use language tags `typescript`, `bash`, `json` (`docs/CLAUDE.md`, chunk 13-docs.md:54-58).
- Local development runs `pnpm install` then `pnpm run dev --filter docs` and serves the site at `http://localhost:3050` (`docs/README.md`, chunk 13-docs.md:75-88).
- The `docs.json` site definition sets `"theme": "maple"`, `"name": "Trigger.dev"`, `favicon`, `colors.primary "#A8FF53"`, and a `navigation.dropdowns` tree starting with a `Documentation` dropdown (`docs/docs.json`, chunk 13-docs.md:16471-16490).
- The collection spans 397 source files across `ai/`, `ai-chat/`, `guides/`, `config/`, `deployment/`, `tasks/`, `realtime/`, `runs/`, `management/`, `snippets/`, and `images/` (`docs/CLAUDE.md` directory list, chunk 13-docs.md:60-70; file inventory, chunk 13-docs.md:5).

## 7. [[wiki/07-hosting|Hosting]]
**In one sentence:** The `hosting/` component packages the self-hosting topology for Trigger.dev — a Docker Compose stack and a Kubernetes Helm chart that wire the webapp, supervisor/worker plane, and bundled datastores together through environment files, generated secrets, and operational config.
## Key points
- The Docker stack is driven by `hosting/docker/.env.example`, which declares required secrets (`SESSION_SECRET`, `MAGIC_LINK_SECRET`, `ENCRYPTION_KEY`, `PROVIDER_SECRET`, `COORDINATOR_SECRET`, `MANAGED_WORKER_SECRET`) with no defaults so the stack will not boot until each is set (hosting/docker/.env.example:8, hosting/docker/.env.example:13).
- `hosting/docker/generate-secrets.sh` fills only missing or empty secret values with `openssl rand -hex 16` and never overwrites existing ones unless `--force` is passed, which it warns will break encrypted data, sessions, and initialised datastore volumes (hosting/docker/generate-secrets.sh:1, hosting/docker/generate-secrets.sh:32).
- The webapp compose stack runs `ghcr.io/triggerdotdev/trigger.dev:${TRIGGER_IMAGE_TAG:-latest}` alongside postgres, redis, clickhouse, and s2 services, and enables bootstrap mode (`TRIGGER_BOOTSTRAP_ENABLED: 1`, group `bootstrap`, token path `/home/node/shared/worker_token`) that does not work for split deployments (hosting/docker/webapp/docker-compose.yml:12, hosting/docker/webapp/docker-compose.yml:81).
- The worker compose stack runs a `supervisor` image plus a `docker-proxy` (tecnativa/docker-socket-proxy) sidecar, reads the worker token from the shared bootstrap token file (`file:///home/node/shared/worker_token`), and points the Docker runner at `tcp://docker-proxy:2375` on networks `webapp,supervisor` (hosting/docker/worker/docker-compose.yml:12, hosting/docker/worker/docker-compose.yml:31).
- The Helm chart (`hosting/k8s/helm/Chart.yaml`, version `4.7.3` / app `v4.7.3`) deploys webapp, supervisor, ClickHouse, registry, and s2-lite templates plus Bitnami subchart dependencies for postgresql, redis, and minio gated on `*.deploy` conditions (hosting/k8s/helm/Chart.yaml:5, hosting/k8s/helm/Chart.yaml:20).
- Helm application/control-plane secrets are auto-generated once on first install and retained across upgrades via `lookup`, with explicit values always winning; the bundled-datastore passwords live in a separate retained datastore Secret, while the registry password is generated inside `secrets.yaml` because it is consumed at render time (htpasswd + dockerconfigjson) (hosting/k8s/helm/README.md:65, hosting/k8s/helm/templates/datastore-secret.yaml:1).
- Realtime streams default to v2 backed by the bundled s2-lite service (basin `trigger-realtime`, endpoint `http://s2/v1`), with fallback to Redis-backed v1 via `REALTIME_STREAMS_DEFAULT_VERSION=v1` and an option to point at hosted S2 at `https://s2.dev` (hosting/docker/.env.example:121, hosting/docker/webapp/docker-compose.yml:49).
- `hosting/k8s/setup-kind.sh` provisions a local kind cluster with a `kind-registry` container, containerd registry aliasing for `localhost:5001`, and a `local-registry-hosting` ConfigMap (hosting/k8s/setup-kind.sh:1, hosting/k8s/setup-kind.sh:62).

## 8. [[wiki/08-docker|Docker]]
**In one sentence:** The `docker/` directory defines the webapp container image, local-dev compose stacks, boot/migration scripts, and observability/proxy configs for building, running, and monitoring Trigger.dev locally.
## Key points
- The multi-stage `docker/Dockerfile` builds the `webapp` image (pruner, base, dev-deps, production-deps, builder, runner stages) and boots via `./scripts/entrypoint.sh` (`docker/Dockerfile:1`, `docker/Dockerfile:144`).
- `docker/docker-compose.yml` is the core local-dev stack (postgres, redis, minio, electric, clickhouse, s2) with overridable host ports and `runops`/`replica` compose profiles (`docker/docker-compose.yml:1`, `docker/docker-compose.yml:56`, `docker/docker-compose.yml:93`).
- `docker/docker-compose.extras.yml` adds opt-in services (second Electric shard, ch-ui, toxiproxy, nginx-h2, otel-collector/prometheus/grafana, six-node redis-cluster) sharing project `triggerdotdev-docker` (`docker/docker-compose.extras.yml:1`, `docker/docker-compose.extras.yml:46`).
- `docker/scripts/entrypoint.sh` gates boot on `DATABASE_HOST` and runs Prisma, run-ops (incl. shard loop via `runOpsShardDsns.mjs`), dashboard-agent, and goose ClickHouse migrations unless `SKIP_*=1` (`docker/scripts/entrypoint.sh:4`, `docker/scripts/entrypoint.sh:7`, `docker/scripts/entrypoint.sh:56`, `docker/scripts/entrypoint.sh:119`).
- Prometheus scrapes `otel-collector:8889` and `host.docker.internal:3030/metrics`, and Grafana auto-provisions the `prometheus` datasource plus dashboard JSONs (`docker/config/prometheus.yml:9`, `docker/config/grafana/provisioning/datasources/datasources.yml:6`, `docker/config/grafana/provisioning/dashboards/dashboards.yml:7`).
- `docker/README.md` states these are internal Docker files and points self-hosters to `hosting/` instead (`docker/README.md:1`).
- Truncated in the source chunk (contents not fully visible, not described beyond visible excerpts): `batch-queue.json`, `nodejs-runtime.json`, `realtime-native.json`, `runs-replication.json` (chunk truncation notes at the end of each section).

## 9. [[wiki/09-base-images|base-images]]
**In one sentence:** base-images builds and publishes the pinned Debian `triggerdotdev/node` and `triggerdotdev/bun` container images that deployed task containers run on.
## Key points
- Defines base images for deployed task containers published as `triggerdotdev/node:<major>-bookworm`, `triggerdotdev/bun:<line>-bookworm`, and `triggerdotdev/bun:<line>-node<major>-bookworm`, each with a `-build` variant (base-images/README.md:3-7).
- Selects the runtime stage via `RUNTIME_KIND` (`node` default, `bun` for bun entries) plus `BUN_SOURCE_IMAGE` (default `scratch`), so node builds never pull or copy the `bun-source` stage (base-images/Dockerfile:12-21).
- Composes bun images by copying `/usr/local/bin/bun` from a pinned `oven/bun` image onto either a `node:slim` base (legacy node+bun) or a `debian:bookworm-slim` base (node-less), exposing `BUN_INSTALL_BIN=/usr/local/bin` and a `bun` user/group at uid/gid 1001 (base-images/Dockerfile:23-36).
- Installs runtime `PACKAGES` from a pinned Debian snapshot archive and then restores apt to the live archive, requiring `DEBIAN_SNAPSHOT` and `PACKAGES` build args (base-images/Dockerfile:50-67).
- Provides a `build` stage that additionally installs `BUILD_PACKAGES` (`python3 make g++`) from the same snapshot for the `-build` native-module toolchain variants (base-images/Dockerfile:71-91).
- Pins every input in `images.json`: shared `packages`, `buildPackages`, `suite`, and per-image `repo`/`tag`/`base` digests plus `runtimeKind`/`bunSource` for bun entries (base-images/images.json:1-48).
- Keeps tags mutable (rebuilt in place to pick up security updates) alongside immutable per-publish tags, and consumers pin digests via CLI-generated Containerfiles (base-images/README.md:38-48).

## 10. [[wiki/10-scripts|Scripts]]
**In one sentence:** The `scripts/` directory holds standalone maintenance, build, release, and recovery utilities that operate the repo's Redis queues, Docker/Helm artifacts, SDK docs bundle, and changeset release pipeline.
## Key points
- `batch-concurrency-cleaner.sh` loops forever to atomically detect and `SREM`-clean stale batch-concurrency entries that block batch processing after visibility-timeout reclaims (scripts/batch-concurrency-cleaner.sh:13-16, scripts/batch-concurrency-cleaner.sh:168-172).
- `recover-stuck-runs.ts` recovers runs dequeued into `currentConcurrency` but still `QUEUED` in Postgres by `ZADD`-ing them back to queue sorted sets and `SREM`-ing both concurrency sets, with dry-run when no write Redis URL is given (scripts/recover-stuck-runs.ts:1200-1205, scripts/recover-stuck-runs.ts:1282).
- `docker.mjs` loads local config via `varlock` and execs `docker compose`, with `--app-env` mode that injects app environment via stdin JSON (scripts/docker.mjs:421-422, scripts/docker.mjs:453-470).
- `enhance-release-pr.mjs` parses the raw changeset PR body, deduplicates multi-package entries, categorizes fix/feature/improvement/breaking, and merges `.server-changes/*.md` entries before emitting an enhanced PR body with raw output in `<details>` (scripts/enhance-release-pr.mjs:484-496, scripts/enhance-release-pr.mjs:586-600).
- `generate-github-release.mjs` turns the already-enhanced release PR body into a GitHub release with Upgrade commands, Docker image link, What's changed, package list, contributors, and compare link, refusing empty changelogs on stable releases (scripts/generate-github-release.mjs:848-860, scripts/generate-github-release.mjs:1091-1099).
- `bundleSdkDocs.ts` snapshots every page under the `Documentation` dropdown of `docs/docs.json` into `packages/trigger-sdk/docs/` so agents read version-pinned docs from `node_modules`, rebuilding from scratch and skipping pruned builds (scripts/bundleSdkDocs.ts:255-267, scripts/bundleSdkDocs.ts:304-314).
- `stamp-preview-version.mjs` rewrites every public `packages/*/package.json` to `0.0.0-preview-<sha>` and relaxes sibling `workspace:` specifiers to `workspace:*` so preview tarballs cannot collide with real semver ranges (scripts/stamp-preview-version.mjs:1568-1591, scripts/stamp-preview-version.mjs:1622-1654).
- Truncated in this chunk: `scripts/enhance-release-pr.mjs` (453 lines, cut after formatter) and `scripts/recover-stuck-runs.ts` (375 lines, cut mid-execute loop); no claims are made about their cut portions (20-scripts.md:839, 20-scripts.md:1504).

## 11. [[wiki/11-tests|Tests]]
**In one sentence:** The `tests/` component provides Playwright end-to-end coverage for signup/onboarding and job registration plus Prisma-backed global setup/teardown helpers that seed and clean the test database.
## Key points
- E2E spec at `tests/e2e/e2e.spec.ts:11` automates account creation via `/login`, `Continue with Email`, magic-link flow, and org/project onboarding (`tests/e2e/e2e.spec.ts:11-29`).
- Second E2E test at `tests/e2e/e2e.spec.ts:31` verifies jobs from the test Next.js project by navigating Projects, `Test Project`, `Environments & API Keys`, and `Jobs` (`tests/e2e/e2e.spec.ts:31-51`).
- Global setup at `tests/global.setup.ts:59` seeds a fixed `test-user@test.com` user, `test-org` organization, and `test-project` project via Prisma (`tests/global.setup.ts:60-107`).
- Setup creates fixed `dev` and `prod` runtime environments with fixed API keys `tr_dev_test-api-key` and `tr_prod_test-api-key` (`tests/global.setup.ts:110-154`).
- Global teardown at `tests/global.teardown.ts:166` deletes the `test-org` organization and `test-user@test.com` user (`tests/global.teardown.ts:168-176`).
- Shared `setDB(cb)` helper in `tests/utils.ts:190` constructs a `PrismaClient` from `process.env.DATABASE_URL`, connects, runs the callback, then disconnects (`tests/utils.ts:190-205`).
- The component consists of exactly 4 source files: `tests/e2e/e2e.spec.ts` (44 lines), `tests/global.setup.ts` (103 lines), `tests/global.teardown.ts` (18 lines), `tests/utils.ts` (21 lines).

## 12. [[wiki/12-patches|Patches]]
**In one sentence:** The `patches/` directory holds pnpm patches applied on install via `pnpm.patchedDependencies` in the root `package.json`, each a diff against a published package (`patches/README.md:675`).
## Key points
- `patches/` holds 13 source files applied via `pnpm.patchedDependencies` in the root `package.json`, each a diff against the published package (`patches/README.md:675`).
- The `@remix-run/router` patch memoizes static route-manifest work (`flattenRoutes` + `rankRouteBranches` per route-tree `WeakMap`, `decodePath` hoisting, `compilePath` regex cache, first-static-segment buckets) to cut per-request matching cost (`patches/README.md:688`).
- The `@ai-sdk/anthropic@3.0.125` patch changes the `"none"` tool-choice branch to `return { tools: anthropicTools2, toolChoice: { type: "none" }, toolWarnings, betas };` instead of dropping tools, preserving thinking blocks bound to the tool list (`patches/@ai-sdk__anthropic@3.0.125.patch:18`).
- The `@kubernetes/client-node@1.0.0` patch adds a `fieldSelector` parameter through `ListWatch` and `makeInformer`, serializes it into `queryParams.fieldSelector`, fixes `resourceVersion` tracking, and adds a `Watch.HEADERS_TIMEOUT_MS = 30000` headers abort timer (`patches/@kubernetes__client-node@1.0.0.patch:140`).
- The `@sentry/remix@9.46.0` patch replaces `params.request.clone()` with `params.request` and deletes the `clonedRequest.formData()` span-attribute block in `patchCallRouteAction` (`patches/@sentry__remix@9.46.0.patch:401`).
- The `@upstash/ratelimit` patch changes the token-bucket Lua guard from `if tokens == 0 then` to `if tokens < incrementBy then` in `dist/index.js` and `dist/index.mjs` (`patches/@upstash__ratelimit.patch:444`).
- The `@changesets/assemble-release-plan@5.2.4`, `@clickhouse/client-common@1.12.1`, `engine.io-parser@5.2.2`, `redlock@5.0.0-beta.2`, `antlr4ts@0.5.0-alpha.4`, `@window-splitter/state@1.1.3`, and `streamdown@2.5.0` patches are present but three are truncated in this chunk, so their full contents are not verifiable here (`patches/antlr4ts@0.5.0-alpha.4.patch:1058`).

## 13. [[wiki/13-oxlint-plugins|oxlint-plugins]]
**In one sentence:** Custom oxlint/ESLint plugins that lint Remix async-redirect throws, Prisma `in`/`notIn` prepared-statement churn, run-ops DB residency leaks, and unversioned Zod imports.
## Key points
- Enforces `throw await helper()` or `return helper()` for five async redirect helpers so a pending `Promise` is never thrown instead of a `Response` (oxlint-plugins/no-thrown-unawaited-redirect.mjs:20).
- Auto-fixes `throw helper(...)` to `throw await helper(...)` only inside an async function, detected by walking ancestors for the nearest `ArrowFunctionExpression`/`FunctionDeclaration`/`FunctionExpression` (oxlint-plugins/no-thrown-unawaited-redirect.mjs:34).
- Flags unbounded Prisma `in:`/`notIn:` list filters under `where:`/`having:`/`cursor:` because each distinct list length mints a separate prepared statement and evicts the pooler cache (oxlint-plugins/prisma-in-filter.mjs:20).
- Accepts a list filter only when its arity is fixed — an inline array literal with no `SpreadElement`, or a `boundedIn()` call, unwrapping `TSAsExpression`/`TSSatisfiesExpression`/`TSNonNullExpression` (oxlint-plugins/prisma-in-filter.mjs:84).
- Adds a second rule for bare filter objects passed to where-building helpers (`targetFindManyArgs` plus `/(?:FindMany|FindFirst|FindUnique|Count|DeleteMany|UpdateMany)Args$/`) that the `where:`-keyed rule cannot see (oxlint-plugins/prisma-in-filter.mjs:53).
- Ports the `runOpsLegacyGuard.ts --check` DB-split fences to fast name-based lint: blocks the 16 run-graph delegates via `prisma`/`$replica`, and blocks assigning a control-plane client into five run-ops read-through slots (oxlint-plugins/runops-residency.mjs:11).
- Requires an explicit `zod/v4` import source and auto-fixes `"zod"` to `"zod/v4"` on `ImportDeclaration`, `ExportAllDeclaration`, and `ExportNamedDeclaration` (oxlint-plugins/zod-imports.mjs:18).

## 14. [[wiki/14-rules|rules]]
**In one sentence:** Versioned coding-agent rule files that prescribe how to define, trigger, configure, schedule, and realtime-monitor Trigger.dev v4 tasks.
## Key points
- Basic tasks MUST use `task`, `schemaTask`, or `schedules.task` from `@trigger.dev/sdk` and NEVER `client.defineJob` (rules/4.0.0/basic-tasks.md:3).
- `triggerAndWait()` returns a `Result` object with `ok`/`output`/`error`, not the direct output, and must be checked via `if (result.ok)` or `.unwrap()` (rules/4.0.0/basic-tasks.md:169).
- `triggerAndWait`, `batchTriggerAndWait`, and `wait.*` calls must never be wrapped in `Promise.all`/`Promise.allSettled` (rules/4.0.0/basic-tasks.md:132).
- Advanced rules add tags (max 10 per run), shared/per-trigger `queue({ concurrencyLimit })`, `machine: { preset }`, `idempotencyKeys.create()`, `metadata` progress, `logger.trace`, and `usage.measure` (rules/4.0.0/advanced-tasks.md:24).
- `trigger.config.ts` uses `defineConfig({ project, dirs, runtime, logLevel, retries, build, onStart/onSuccess/onFailure })` plus build extensions for Prisma, Python, Playwright/Puppeteer/Lightpanda, FFmpeg, apt-get, and env sync (rules/4.0.0/config.md:7).
- Scheduled tasks use `schedules.task({ id, cron, run })` with no-seconds cron, declarative `cron`/`cron: { pattern, timezone, environments }` or imperative `schedules.create()`, and only fire when the dev CLI runs or from the latest Staging/Production deployment (rules/4.0.0/scheduled-tasks.md:25).
- Realtime uses `auth.createPublicToken`/`createTriggerPublicToken`, backend `runs.subscribeToRun/subscribeToRunsWithTag/subscribeToBatch`, and React hooks `useTaskTrigger/useRealtimeRun/useRealtimeStream/useWaitToken/useRun`, with v2 typed streams (`streams.define().pipe().read()`) from 4.1.0 (rules/4.1.0/realtime.md:18).
- `rules/manifest.json` pins `currentVersion: "4.3.0"` with versions `4.0.0`/`4.1.0`/`4.3.0` each exposing `basic`, `advanced-tasks`, `config`, `scheduled-tasks`, `realtime`, `claude-code-agent` options with token budgets 780–3500 (rules/manifest.json:3).

## 15. [[wiki/15-server-changes|.server-changes]]
**In one sentence:** The `.server-changes/` directory tracks user-facing changes to server-only components as one-line release-note entries that changesets would otherwise miss.
## Key points
- Tracks changes to server-only components (`webapp`, `supervisor`, etc.) not captured by changesets, which only track published npm packages (`.server-changes/README.md:11`).
- Entries are user-facing release notes gated by "would a user or customer care about this change?", not a catalog of every server change (`.server-changes/README.md:15`).
- Server-only PRs touching `apps/webapp/`, `apps/supervisor/` or other server components (and nothing in `packages/`) add a `.server-changes/` file only when user-facing (`.server-changes/README.md:17`).
- Mixed PRs are covered by the changeset alone; a `.server-changes/` file is added only when the package change needs no changeset but the server change is user-facing (`.server-changes/README.md:19`).
- Package-only PRs use a changeset as usual when user-facing, with no `.server-changes/` file (`.server-changes/README.md:21`).
- Each entry is a markdown file with `area` + `type` frontmatter and a one-line body that ships verbatim in release notes (`.server-changes/README.md:35-49`).
- Files accumulate on `main`, are summarized in the changeset release PR, and are cleaned up by CI after the release merges (`.server-changes/README.md:67-70`).
- The current tree holds five `area: webapp` entries covering log search, login/magic-link behavior, token revocation, and run-page status (`.server-changes/incremental-log-search.md:1-7`, `.server-changes/run-page-trace-status.md:1-7`).

## 16. [[wiki/16-github-automation|.github]]
**In one sentence:** `.github/` is the repository automation layer — issue/PR scaffolding, a reusable image-tag action, and the full GitHub Actions CI/CD graph for checks, tests, image publishes, npm/Helm releases, and bot audits.
## Key points
- `get-image-tag` resolves the Docker/image tag from an explicit `tag` input or the git ref (`infra-*-*`, `re2-*-*`, `v.docker.*`, `build-*`, `main`), then validates it and reports `tag` plus `is_semver` (`.github/actions/get-image-tag/action.yml:1-14`).
- `pr_checks.yml` is the single PR gate: a `changes` job with `dorny/paths-filter` fans out to reusable `code-quality`, `typecheck`, `runops-guard`, `fk-cascade-guard`, `migration-guard`, `webapp`, `e2e-webapp`, `packages`, `internal`, `obsmap`, `e2e`, `sdk-compat`, collapsed into a required `all-checks: All PR Checks` job (`.github/workflows/pr_checks.yml:1-30`).
- Publishing is split into callable workflows: `publish.yml` orchestrates `typecheck` + `unit-tests` then `publish-webapp.yml` and `publish-worker-v4.yml`, followed by report-only `trivy-image.yml` scans (`.github/workflows/publish.yml:1-40`).
- Releases flow through `changesets-pr.yml` (opens `chore: release` PRs), `release.yml` (publishes npm via `changesets/action`, tags `v.docker.*` and `helm-v*`, calls `publish.yml` and `release-helm.yml`, dispatches changelog), plus `helm-prerelease.yml` / `release-helm.yml` for GHCR OCI chart pushes (`.github/workflows/release.yml:1-30`).
- Issue intake is structured forms: `bug_report.yml` (envinfo, describe, repro repo, steps, suggested fix), `feature_request.yml` (`feat: `), `instrumentation_request.yml` (`auto-instrumentation: `), with `config.yml` pointing first-time contributors to discussion #5010 vouch and Discord (`.github/ISSUE_TEMPLATE/bug_report.yml:1-10`).
- External contributions are gated by `VOUCHED.td` + `vouch-check-pr.yml` (`mitchellh/vouch`, `auto-close: true`, `require-vouch: true`), which also closes non-draft external PRs with instructions to reopen as draft (`.github/workflows/vouch-check-pr.yml:1-20`).
- Agent/bot audits run as workflows: `claude.yml` (`@claude` mentions), `claude-md-audit.yml` (AGENTS.md/CLAUDE.md drift), `check-review-md.yml` (`.claude/REVIEW.md` drift), and `observability-map.yml` (route observability + mutation corpus) (`.github/workflows/claude.yml:1-15`).
- Workflow self-hygiene is enforced by `workflow-checks.yml` (`rhysd/actionlint`, `zizmorcore/zizmor-action` with `hash-pin` policy in `.github/zizmor.yml`) and `actionlint.yaml` allow-listing `warp-ubuntu-*` / `warp-macos-*` / `warp-windows-*` self-hosted labels (`.github/workflows/workflow-checks.yml:1-20`).

## 17. [[wiki/17-changeset|.changeset]]
**In one sentence:** The `.changeset/` directory holds the `@changesets/cli` release configuration that versions packages and generates GitHub changelogs for the trigger.dev monorepo.
## Key points
- The folder is auto-generated by `@changesets/cli`, a tool for versioning and publishing single- or multi-package repos (`.changeset/README.md:1-3`).
- Changelog entries are rendered with `@remix-run/changelog-github` pointed at `triggerdotdev/trigger.dev` (`.changeset/config.json:3-8`).
- Automatic commits by the changeset bot are disabled via `"commit": false` (`.changeset/config.json:9`).
- All `@trigger.dev/*` packages plus `trigger.dev` are versioned together as one fixed group (`.changeset/config.json:10`).
- No package pairs are linked for joint versioning because `"linked"` is empty (`.changeset/config.json:11`).
- Published packages use public npm access via `"access": "public"` (`.changeset/config.json:12`).
- Releases are cut against `baseBranch: main` with internal dependencies bumped at `patch` level (`.changeset/config.json:13-14`).
- `webapp`, `supervisor`, and `@trigger.dev/plugins` are excluded from versioning via `"ignore"` (`.changeset/config.json:15-19`).

## 18. [[wiki/18-claude|.claude]]
**In one sentence:** The `.claude/` directory is the repo's agent-operating system — review severity rules, path-scoped coding rules, read-only/writer agent definitions, per-PR review guides, and task-oriented skills for Drizzle, errors API, span timelines, and Trigger.dev tasks.
## Key points
- `.claude/REVIEW.md` reserves 🔴 for paging/rollback faults including rolling-deploy breakage, Prisma backward-incompatible migrations, ClickHouse ordering/idempotency faults, and queue/concurrency changes (`.claude/REVIEW.md:14-30`).
- The same review policy treats `TaskRun`-family Postgres tables and `task_events_v1/v2` ClickHouse tables as billion-row scale, banning scans, `COUNT`/`GROUP BY`, and unbounded fetches (`.claude/REVIEW.md:36-39`).
- Three agent definitions split duties: `code-reviewer` is read-only adversarial verification (`.claude/agents/code-reviewer.md:7-8`), `code-writer` implements exactly one packet with minimal diff and own-paths-only commits (`.claude/agents/code-writer.md:6-9`), and `software-architect` resolves contested design questions without writing code (`.claude/agents/software-architect.md:6-8`).
- The `chat-agent-sessions-row-agnostic` review guide makes `chatId` the universal address and stream/append/wait routes row-optional via `canonicalSessionAddressingKey(row, paramSession)` as `row.externalId ?? row.friendlyId` (`.claude/review-guides/chat-agent-sessions-row-agnostic.md:42-46`).
- Path-scoped rules in `.claude/rules/` enforce `CREATE INDEX CONCURRENTLY IF NOT EXISTS` in its own migration file, Mintlify MDX docs format, V1-engine removal boundaries, direct `package.json` editing plus root `pnpm i`, and changesets vs `.server-changes/` routing (`.claude/rules/database-safety.md:9-14`, `.claude/rules/docs-writing.md:7-11`, `.claude/rules/legacy-v3-code.md:8-14`, `.claude/rules/package-installation.md:7-14`, `.claude/rules/sdk-packages.md:6-9`, `.claude/rules/server-apps.md:7-14`).
- The `drizzle` skill restricts Drizzle ORM to `internal-packages/dashboard-agent-db` with `pgSchema("trigger_dashboard_agent")`, FK-free id-only references, and `prepare: false` for transaction-mode poolers (`.claude/skills/drizzle/SKILL.md:8-14`).
- The `trigger-dev-tasks` skill family mandates `import { task } from "@trigger.dev/sdk"`, forbids `node-fetch` and `client.defineJob`, forbids wrapping `triggerAndWait`/`batchTriggerAndWait`/`wait.*` in `Promise.all`, and requires exporting tasks (`.claude/skills/trigger-dev-tasks/SKILL.md:11-16`).

## 19. [[wiki/19-cursor|.cursor]]
**In one sentence:** The `.cursor` directory configures the Cursor editor/assistant with a slop-removal command, a Linear MCP server, and always-applied or scoped rules for monorepo commands, migrations, OTEL metrics, repo layout, webapp conventions, task authoring, and tests.
## Key points
- Provides a `deslop` command that diffs against `main` and strips AI-generated slop (extra comments, abnormal defensive checks/`try/catch`, `any` casts, inconsistent style) with a 1–3 sentence report (`.cursor/commands/deslop.md:11-19`).
- Configures one MCP server, `linear`, at `https://mcp.linear.app/mcp` (`.cursor/mcp.json:3-5`).
- Defines monorepo command execution via root `pnpm run ...` with `pnpm run dev --filter webapp`, plus `cd`-into-package test runs including single-file runs (`.cursor/rules/executing-commands.mdc:8-22`).
- Encodes OTEL low-cardinality metric rules (allowed enums/booleans/bounded codes/shard IDs; forbidden UUIDs/IDs, unbounded integers, timestamps, free-form strings) with BAD/GOOD `counter.add` examples and a Prometheus name-mapping table (`.cursor/rules/otel-metrics.mdc:9-30`).
- Documents the Remix 2.17.4 + Express webapp stack, Prisma 6.14.0 database client, `@trigger.dev/core` subpath-import rule, `@internal/run-engine`, `@trigger.dev/redis-worker`, `env.server.ts` env access, service/configuration test separation, and legacy vs 2.0 run-engine direction (`.cursor/rules/webapp.mdc:7-27`).
- Mandates `task`-only authoring from `@trigger.dev/sdk` (never `@trigger.dev/sdk/v3` or `client.defineJob`), exported tasks with unique `id` and `run`, plus `retry`, `queue.concurrencyLimit`, `machine.preset`, `maxDuration`, lifecycle hooks, `schedules.task`, `schemaTask`, and `tasks`/`batch` trigger patterns (`.cursor/rules/writing-tasks.mdc:11-70`).
- Delegates migrations, repo structure, and test authoring to `ai/references` guides via thin pointer rules (`migrations.md`, `repo.md`, `tests.md`) with `alwaysApply` flags (`.cursor/rules/migrations.mdc:3-6`, `.cursor/rules/repo.mdc:1-5`, `.cursor/rules/writing-tests.mdc:1-5`).

## 20. [[wiki/20-zed|.zed]]
**In one sentence:** The `.zed` component configures one Zed editor task that builds the monorepo packages via pnpm.
## Key points
- Defines a single Zed task entry in a one-element JSON array (`.zed/tasks.json:10`).
- Labels the task `"Build packages"` (`.zed/tasks.json:11`).
- Runs the command `pnpm run build --filter "@trigger.dev/*" --filter trigger.dev` (`.zed/tasks.json:12`).
- Sets one env override `"foo": "bar"` appended to the terminal environment (`.zed/tasks.json:15`).
- Reuses the existing terminal tab and serializes runs with `"use_new_terminal": false` (`.zed/tasks.json:19`) and `"allow_concurrent_runs": false` (`.zed/tasks.json:21`).
- Shows the task pane on start (`"reveal": "always"`) and never auto-hides it on finish (`"hide": "never"`) (`.zed/tasks.json:26`, `.zed/tasks.json:31`).
- Uses the system shell with task and command echo enabled via `"shell": "system"`, `"show_summary": true`, and `"show_output": true` (`.zed/tasks.json:47`, `.zed/tasks.json:49`, `.zed/tasks.json:50`).

## 21. [[wiki/21-configs|.configs]]
**In one sentence:** `.configs` provides the shared base TypeScript compiler preset (`tsconfig.base.json`) for the trigger.dev monorepo.
## Key points
- The component consists of a single file, `.configs/tsconfig.base.json` (36 lines), containing only a top-level `compilerOptions` object (`.configs/tsconfig.base.json:1-2`).
- It targets modern Node with `"target": "es2022"` and `"lib": ["ES2022", "DOM", "DOM.Iterable", "DOM.AsyncIterable"]` (`.configs/tsconfig.base.json:3-4`).
- It enforces NodeNext module semantics via `"module": "NodeNext"`, `"moduleResolution": "NodeNext"`, and `"moduleDetection": "force"` (`.configs/tsconfig.base.json:5-7`).
- It sets JSX and import syntax behavior with `"jsx": "react"`, `"verbatimModuleSyntax": false`, `"esModuleInterop": true`, and `"isolatedModules": true` (`.configs/tsconfig.base.json:9`, `.configs/tsconfig.base.json:26`, `.configs/tsconfig.base.json:29`).
- It enables strict type-checking with `"strict": true`, `"alwaysStrict": true`, `"strictPropertyInitialization": true`, `"noImplicitAny": true`, `"noImplicitReturns": true`, `"noImplicitThis": true`, and `"noUncheckedIndexedAccess": true` (`.configs/tsconfig.base.json:11-13`, `.configs/tsconfig.base.json:18-20`, `.configs/tsconfig.base.json:30`).
- It relaxes or tunes selected checks with `"skipLibCheck": true`, `"noUnusedLocals": false`, `"noUnusedParameters": false`, plus `"noFallthroughCasesInSwitch": true` and `"resolveJsonModule": true` (`.configs/tsconfig.base.json:14-17`, `.configs/tsconfig.base.json:22-23`).
- It disables decorator support and comment stripping via `"emitDecoratorMetadata": false`, `"experimentalDecorators": false`, and `"removeComments": false`, while enabling `"pretty": true` and `"customConditions": ["@triggerdotdev/source"]` (`.configs/tsconfig.base.json:25-28`, `.configs/tsconfig.base.json:32-33`).

## 22. [[wiki/22-top-level-files|Top-level-files]]
**In one sentence:** Root-level metadata, environment defaults, ignore rules, formatter/linter/hook configs, and monorepo orchestration files define how the Trigger.dev repo is checked out, configured, built, tested, and released.
## Key points
- Local dev defaults live in `.env.schema` (201 lines) with `SESSION_SECRET`, `DATABASE_URL`, `REDIS_HOST/PORT`, `CLICKHOUSE_URL`, and `APP_ORIGIN` presets, while `.env.example` only documents optional local overrides (22-top-level-files.md:72, 22-top-level-files.md:98).
- Build ignores are split across `.dockerignore`, `.gitignore`, and `.gitattributes`, excluding `node_modules`, `dist`, `.turbo`, generated Prisma/tailwind output, and marking `pnpm-lock.yaml` and drizzle meta JSON as generated (22-top-level-files.md:17, 22-top-level-files.md:313, 22-top-level-files.md:303).
- Code quality is enforced by `.oxfmtrc.json` (printWidth 100, 2-space, no tabs), `.oxlintrc.json` (correctness plus custom `trigger/*` and `trigger-prisma/*` rules with per-path overrides), `lefthook.yml` (pre-push `oxfmt --check`, `oxlint`, `knip`), and `knip.ts` per-workspace entries (22-top-level-files.md:434, 22-top-level-files.md:472, 22-top-level-files.md:1347, 22-top-level-files.md:1240).
- Workspace membership and toolchain are pinned by `pnpm-workspace.yaml` (`packages/*`, `internal-packages/*`, `apps/**`, `docs`), `pnpm-lock.yaml` (lockfileVersion 9.0), `.nvmrc` (`v24.18.0`), and `turbo.json` pipeline (`build`, `dev`, `test`, `typecheck`) (22-top-level-files.md:2026, 22-top-level-files.md:1653, 22-top-level-files.md:428, 22-top-level-files.md:2388).
- Test orchestration spans `playwright.config.ts` (e2e dir `tests/e2e`, baseURL `http://localhost:3030`), `vitest.internal.config.ts` / `vitest.internal-reports.config.mjs`, `internal-test-projects.mts` (discovers `@internal/*` packages with `vitest` test scripts), and `test-timings.json` duration data (22-top-level-files.md:1588, 22-top-level-files.md:2517, 22-top-level-files.md:1198, 22-top-level-files.md:2202).
- Contributor and release rules live in `AGENTS.md` (pnpm 10.33.2 + Turborepo commands, vitest/testcontainers, changesets policy), `CHANGESETS.md` / `RELEASE.md` (changesets vs `.server-changes/` routing and CI release flow), `CLAUDE.md` (`@AGENTS.md`), `SECURITY.md`, and `DOCKER_INSTALLATION.md` (22-top-level-files.md:696, 22-top-level-files.md:965, 22-top-level-files.md:2058, 22-top-level-files.md:1044, 22-top-level-files.md:2099, 22-top-level-files.md:1058).
- Truncated in this chunk, contents not fully verified here: `AGENTS.md`, `ONBOARDING.md`, `pnpm-lock.yaml`, and `test-timings.json` (22-top-level-files.md:962, 22-top-level-files.md:1584, 22-top-level-files.md:2023, 22-top-level-files.md:2385).

## The system in five moves
1. Define durable TypeScript work as exported tasks with retries, queues, machines, schedules, and realtime hooks via the public SDKs, CLI, and shared core runtime.
2. Execute every run through the private run lifecycle — run-engine orchestration, run-store snapshots, Redis queues, Postgres/ClickHouse persistence, and schedule/webhook engines.
3. Serve and observe runs from the two deployed apps — supervisor dequeuing into Docker/Kubernetes/compute containers and the Remix webapp API/dashboard with tracing, logs, and realtime streams.
4. Ship the platform reproducibly — pinned Debian base images, webapp container builds, Docker Compose and Helm self-hosting stacks, local-dev compose, and queue-recovery/release scripts.
5. Guard contributions and releases end to end — versioned task rules and agent skills, oxlint/Remix/Prisma/Zod fences, pnpm patches, changesets plus server-changes notes, and GitHub CI/CD gates with Playwright/testcontainers coverage.
