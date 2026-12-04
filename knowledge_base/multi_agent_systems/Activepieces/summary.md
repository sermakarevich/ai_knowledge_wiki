# Technical Analysis: activepieces/activepieces

**Repository:** https://github.com/activepieces/activepieces
**Version analyzed:** 0.92.0 (deploy/activepieces-helm/Chart.yaml:26)
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Problem space: teams wire SaaS APIs, webhooks, human approvals, file/table state, and LLM calls into operational workflows. Closed iPaaS products (hosted logic, per-task pricing, opaque execution, data leaving the network) make custom connectors, versioning, audit, and self-hosting difficult.

How the repo addresses it: a self-hostable automation platform structured as a TypeScript monorepo (`packages/`) with a Fastify API, BullMQ/Redis-backed workers that fork the engine in-process, a React flow builder (`packages/web`), and a type-safe pieces framework where each integration is a versioned npm package published to npmjs.com (01-overview.md:58, 01-overview.md:116, 02-packages.md:9-10). Contributed pieces are exposed as MCP servers for Claude Desktop, Cursor, and Windsurf, with 280+ pieces available as MCP (01-overview.md:59, 01-overview.md:74). Builder primitives include Loops, Branches, Auto Retries, HTTP, Code with NPM, ASK AI in Code, versioned flows, Human-in-the-Loop delay/approval, and Chat/Form triggers (01-overview.md:96-105, 01-overview.md:86-88). Primary user: developers who define tools, connections, and guardrails, and non-technical operators who assemble and run flows in the no-code builder (01-overview.md:82).

## 2. High-Level Architecture

```
              ┌────────────── packages/web (React 19 + Vite + @xyflow) ──────────────┐
              │  flow builder canvas ──► forms / flags / FlagGuard / EmbeddingState    │
              └─────────────────────────────── │ ─────────────────────────────────────┘
                                               ▼
  CLI / SDK ──► packages/server/api (Fastify 5 + TypeORM + BullMQ + socket.io) ──► Postgres / Redis
  (pieces-cli, │  flows, flow-runs, connections, agent_conversation, McpServer,      │
   embed SDK)  │  piece_metadata, audit_event, knowledge_base_chunk vector(768)      │
               └─────────────────────────────── │ ─────────────────────────────────────┘
                                               ▼
               packages/server/worker ──► packages/server/engine (in-process fork)
               (poll job, resolve bundle, │  isolated-vm / isolate + SANDBOX_* modes
                EXECUTE_AGENT_RUN,        ▼
                flowPublished prewarm)  pieces (npm: framework/common/community/core)
                                               │
                                               ▼
                        external SaaS APIs + AI providers + S3/DB storage + OTLP drains
```

Data-flow narrative:

1. Author/publish: `npm run cli pieces create` scaffolds `packages/pieces/community/<name>/`; `createPiece`/`createAction`/triggers define auth, props, and `run`; turbo builds and `publish-pieces-to-npm.ts` publishes versioned tarballs while `update-pieces-metadata.ts` POSTs metadata to cloud (02-packages.md:52, 02-packages.md:111, 06-tools.md:78).
2. Compose: `packages/web` edits a flow graph; the API persists `flow` + `flow_version` JSONB with `schemaVersion '22'`; all 26 mutations go through `POST /v1/flows/:id` with `FlowOperationRequest` (03-brain.md:76).
3. Trigger: webhook `POST /v1/webhooks/:flowId` (sync blocks, async returns `200` + `x-webhook-id`), schedule/poll, Chat/Form input, or agent door (`CHAT`, `AGENT`, `AGENT_BUILDER`, `FLOW_STEP`) creating an `agent_conversation` row (03-brain.md:19, 03-brain.md:82).
4. Enqueue/execute: API enqueues BullMQ jobs (e.g. `WorkerJobType.EXECUTE_AGENT_RUN`); worker resolves the compiled Flow Bundle, forks the engine in-process (`SANDBOX_CODE_ONLY` Node child + isolated-vm, or `SANDBOX_PROCESS`), and streams chunks/events back over RPC/websocket filtered by `runId` (03-brain.md:35, 03-brain.md:80).
5. Observe/recover: run logs persist as zstd `FLOW_RUN_LOG` with >32KB `FLOW_RUN_LOG_SLICE`, state backup every 15s, waitpoints (`Release`/`Resume`/`Consume`/`Signal`) surviving restarts, and `evlog` wide events to Axiom/HyperDX/Loki/Better Stack/OTLP (03-brain.md:77, 03-brain.md:54).
6. Operate: Helm (`StatefulSet` or Argo `Rollout`) or Pulumi AWS (VPC/ALB/Fargate + RDS Postgres 14.9 + ElastiCache Redis 7.0) fronts the same `AP_*` env surface; health is `GET /api/v1/flags` and `/api/v1/health` (05-deploy.md:60-70, 05-deploy.md:185, 09-smoke-test.md:30-40).

Persistent state lives in PostgreSQL (flows, runs, connections AES-256, `piece_metadata`, `audit_event`, `knowledge_base_file`/`knowledge_base_chunk`, tables/records/cells), Redis/BullMQ (queues, OAuth refresh locks `${platformId}_${externalId}`, rate limits), and file storage (DB `bytea` or S3-compatible, hourly cleanup past `EXECUTION_DATA_RETENTION_DAYS`); ephemeral bundle/provision state lives on worker local disk (`<cache>/v15/...`) and in-memory `pieceCache` (03-brain.md:42, 03-brain.md:51-54, 03-brain.md:83).

## 3. The Piece: Type-Safe Integration Unit

Representation: a `Piece` object built by `createPiece({ displayName, logoUrl, authors, description, auth, events, minimumSupportedRelease, maximumSupportedRelease, actions, triggers, categories, deprecated })` (packages/pieces/framework/src/lib/piece.ts:115-135), holding `_actions`/`_triggers` records accessed via `getAction(actionName)` / `getTrigger(triggerName)` (packages/pieces/framework/src/lib/piece.ts:20-75). Actions are built by `createAction({ name, auth, displayName, description, props, propertyGroups, run, test, requireAuth, errorHandlingOptions, outputSchema, audience, aiMetadata, classification })` (packages/pieces/framework/src/lib/action/action.ts:25-42). The framework barrel re-exports foundation symbols so pieces depend only on framework/common, never on `core-*`/shared directly (packages/pieces/framework/src/index.ts:1-10).

Named kinds/types with file:line:

- `PieceAuth` variants: `SecretText`, `OAuth2`, `BasicAuth`, `CustomAuth`, `None`, plus `CLOUD_OAUTH2`, `PLATFORM_OAUTH2`, `OIDC`, `NO_AUTH` at the connection layer (docs/build-pieces/building-pieces/piece-authentication.mdx:1-39, brain/knowledge/connections-auth/index.md:7-12).
- Trigger kinds: polling vs webhook `PIECE_TRIGGER` (e.g. `catch_webhook`), `Callable Flow` trigger vs `Call Flow` action, `Batch` fan-out (brain/knowledge/flows-execution/index.md:46-50).
- Property/output kinds: `Property` inputs, `outputSchema` curated trees (`output-schemas.ts`, `dynamicKey: true`, `value: ''` + `itemLabel` wrappers), `Piece` `categories`, `audience`/`aiMetadata`/`classification` (READ/SEARCH/WRITE/DESTRUCTIVE) (02-packages.md:144, 11-agents.md:96-98).
- Agent tool union `AgentTool`: `PIECE` (`pieceName`/`pieceVersion`/`actionName` + `predefinedInput`), `FLOW` (`externalFlowId`), `MCP` (SSE/StreamableHTTP/SimpleHTTP), `KNOWLEDGE_BASE` (cosine, 768-dim) (brain/knowledge/ai-intelligence/ai-agents.md:34-38).
- Formula wrapper: `ap-formula-v1::{<expr>}::ap-formula-v1`, `CURRENT_FORMULA_VERSION = 1` (packages/core/formula/src/lib/formula-evaluator.ts:3-12).

Key queries: resolve a piece by name+version+platformId from `piece_metadata` via in-memory `pieceCache` with read-time `resolveVisibility`; formulas evaluate synchronously in-engine across 81+ functions (brain/knowledge/pieces-engine/index.md:9-20). Verbatim scaffold:

```ts
export const gelato = createPiece({
  displayName: 'Gelato',
  description: '',
  logoUrl: 'https://cdn.activepieces.com/pieces/gelato.png',
  auth: PieceAuth.None(),
  minimumSupportedRelease: '0.36.1',
  authors: [],
  actions: [],
  triggers: [],
});
```
(docs/build-pieces/building-pieces/piece-definition.mdx:39-52)

## 4. LLM / External Service Integration

AI providers: `AIProvider` is platform-scoped (`displayName`, `platformId`, `provider`, AES-256 `auth`, `config`, `enabledForChat`, `modelScope` + `modelIds[]`, `projectScope` + `projectIds[]`) with 10 providers: `openai`, `anthropic`, `google`, `azure`, `openrouter`, `bedrock`, `mistral`, `cloudflare-gateway`, `custom`, `activepieces` (brain/knowledge/ai-intelligence/ai-providers.md:11-14). The `run_agent` action of `@activepieces/piece-ai` runs a ReAct loop up to `maxSteps` with `settings.input = { agentTools, structuredOutput, prompt, maxSteps, aiProviderModel: { provider, model, configId } }` or a saved `agentId`/`externalId` (brain/knowledge/ai-intelligence/ai-agents.md:19).

Required vs optional calls: no LLM call is required for core flow execution; LLM paths trigger only via AI pieces, `run_agent` steps, chat/agent doors, or tool-search semantic mode. When used, model selection resolves tier ids (`modelTierCatalog.current(surface)`, 15-min refresh, override `AP_MODEL_TIERS_URL`) against `https://cdn.activepieces.com/ai/pricing.json` (`tiers`/`defaultTierId`/`fastTierId`, chat `chatTiers`/`chatDefaultTierId`/`chatFastTierId`) (brain/knowledge/ai-intelligence/ai-providers.md:51-58). Metering is `1000 credits = $1 USD` via OpenRouter per key (180s usage cache); new managed keys carry `$500/month` guardrail (`MANAGED_OPENROUTER_KEY_MONTHLY_LIMIT_USD`) (brain/knowledge/ai-intelligence/ai-providers.md:22-24). MCP exposure is one `McpServer` per project (UNIQUE `projectId`, 72-char bearer, `disabledTools[]` JSONB) on StreamableHTTP `/v1/mcp/:projectId/http` with dynamic `{toolName}_{flowId[0..4]}` flow tools; discovery is `ap_search_actions`/`ap_search_triggers` → `ap_get_piece_props` → `ap_run_action` (1 credit)/`ap_build_flow` (brain/knowledge/ai-intelligence/ai-mcp.md:12-16, 04-docs.md:152).

Env vars: `AP_TOOL_SEARCH_ENABLED` (default `false`; gates semantic search), `AP_OPENAI_API_KEY` (funds catalog backfill/reindex/queries, else platform key then keyword-only fallback), `AP_MODEL_TIERS_URL` (pricing override), `AP_CLOUDFLARE_API_BASE`/`AP_CLOUDFLARE_ZONE_ID`/`AP_CLOUDFLARE_API_TOKEN`, `AP_OPENROUTER_PROVISION_KEY` (docs/install/reference/environment-variables.mdx:1-371, 17-top-level-files.md:95-108). Non-LLM externals: Postgres, Redis, S3-compatible storage, SMTP, secret managers (AWS `secretsmanager:GetSecretValue`, CyberArk Conjur, HashiCorp Vault KV v2 + AppRole), OpenTelemetry/OTLP, PostHog ingest, Stripe billing webhooks (04-docs.md:100, 04-docs.md:145).

## 5. The Flow Execution Pipeline

Step by step (every function/site with file:line):

1. Scaffold piece with `create-piece.ts:237` path `packages/pieces/<pieceType>/<pieceName>` (`src/lib`, `src/i18n`, `package.json`, `tsconfig.json`, `tsconfig.lib.json`, `.eslintrc.json`, `src/index.ts`) validated by `/^(?![._])[a-z0-9-]{1,214}$/` (packages/cli/src/lib/commands/create-piece.ts:7-13, packages/cli/src/lib/commands/create-piece.ts:47-75); add actions via `create-action.ts:75` and triggers via `create-trigger.ts:140` (packages/cli/src/index.ts:1-13).
2. Build/bundle with `build-piece.ts:33` and `bundle-piece.ts:17`; publish gate in `publish-piece.ts:82` runs `packagePrePublishChecks` then `npm publish --access public --tag latest` in `dist` (tools/scripts/utils/publish-npm-package.ts:3768); batch path `prepare-pieces-for-publish.ts:2097` and `publish-pieces-to-npm.ts:2176` chunk by 30 (06-tools.md:78-80).
3. Provision benchmark/smoke flow: `setup.ts:2073-2079` waits on `/flags`, signs up (`bench@activepieces.com`/`BenchmarkPass1`), resolves versions from `/pieces`, then `IMPORT_FLOW` (schemaVersion `17`), `LOCK_AND_PUBLISH`, `CHANGE_STATUS ENABLED` (benchmark/setup.ts:2107-2246); delay variant uses `IMPORT_FLOW` + `LOCK_AND_PUBLISH` + `CHANGE_STATUS` in `verify-delay.sh:129` (smoke-test/verify-delay.sh:129).
4. Trigger: sync `POST /api/v1/webhooks/<flowId>/sync` with body `{"test":true}` exercised by `benchmark.ts:64-70` and `verify.sh:32` (packages/cli/src/lib/commands/benchmark.ts:64-70, smoke-test/verify.sh:19); async `POST /api/v1/webhooks/$FLOW_ID` must return 200 before polling `GET /flow-runs?flowId&projectId&limit=1` to `SUCCEEDED` in `verify-delay.sh:137` (smoke-test/verify-delay.sh:137).
5. Dispatch: API enqueues BullMQ jobs; worker `bootstrap.ts:7` → `index.ts:2` → `lib/main` polls, with `createApiToWorkerHandlers({ getRuntime, apiClient, getPublicApiUrl, log })` and `flowPublished({ flowId, flowVersionId, projectId })` prewarm in `api-notify-service.ts:5-15` (packages/server/worker/src/lib/api-notify-service.ts:5-15).
6. Execute: engine resolves inputs (USER vs ENGINE `ExecutionError` subclasses, trigger-step `input = {}` with payload in `output`) per `engine/CLAUDE.md:1-19`; formulas evaluate via `formula-evaluator.ts:3-12`; agent turns run `streamText()` in `run-agent-turn.ts` via `execute-agent-run.ts` after `EXECUTE_AGENT_RUN` enqueue (packages/core/formula/src/lib/formula-evaluator.ts:3-12, 03-brain.md:35).
7. Verify/gate: `verify.sh:44` requires HTTP 200 + `{"hello":"world"}`; `verify-s3.sh:45` requires `SUCCEEDED` with hydrated non-empty `.steps`; `verify-memory-limit.sh:51` requires `MEMORY_LIMIT_EXCEEDED`; `verify-memory.sh:93` fails on ≥100 MB RSS growth; `verify-perf.sh:76` fails on non-200/throughput/CPU/mem breach (smoke-test/verify.sh:44, smoke-test/verify-s3.sh:45, smoke-test/verify-memory-limit.sh:51, smoke-test/verify-memory.sh:93, smoke-test/verify-perf.sh:76).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `packages/pieces/framework/src/lib/piece.ts` | 85-135 | `createPiece` contract, `_actions`/`_triggers` records |
| `packages/pieces/framework/src/lib/action/action.ts` | 25-42 | `createAction` params incl. `aiMetadata`/`classification` |
| `packages/core/execution/src/index.ts` | 1-38 | Execution layer barrel (flows, runs, engine, workers, agents) |
| `packages/core/shared/src/index.ts` | 1-82 | Backward-compat re-export hub |
| `packages/core/formula/src/lib/formula-evaluator.ts` | 3-12 | `ap-formula-v1` tokenize/evaluate |
| `packages/server/api/package.json` | 43-104 | Fastify backend deps and `test-ce/ee/cloud` scripts |
| `packages/server/worker/src/lib/api-notify-service.ts` | 5-15 | `flowPublished` prewarm handler |
| `packages/cli/src/index.ts` | 14-56 | `pieces/actions/triggers/workers/project/benchmark` groups |
| `packages/cli/src/lib/commands/benchmark.ts` | 10-70 | Sync-webhook autocannon load flags/defaults |
| `packages/web/package.json` | 100-145 | React 19 + Vite builder deps and `typecheck` |
| `brain/knowledge/ai-intelligence/ai-agents.md` | 9-38 | Four agent doors, step config, `AgentTool` union |
| `brain/knowledge/flows-execution/index.md` | 8-60 | Flow versions, runs, subflows, waitpoint verbs |
| `brain/knowledge/execution-runtime/index.md` | 6-26 | Worker-is-sandbox, resolver, warm/cold sandboxes |
| `deploy/activepieces-helm/templates/deployment.yaml` | 1-149 | StatefulSet/ Rollout workload, probes, env wiring |
| `deploy/pulumi/index.ts` | 43-284 | AWS VPC/ALB/Fargate + RDS/Redis provisioning |
| `docs/install/reference/environment-variables.mdx` | 1-371 | Exhaustive `AP_*` reference |
| `tools/scripts/pr-size-check.ts` | 2510-2704 | Area budgets, diff range, bypass rules |
| `tools/scripts/utils/publish-npm-package.ts` | 3742-3789 | Piece pre-publish checks and npm publish |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `fastify` | `5.12.5` | API HTTP server |
| `bullmq` | `5.61.0` | Job queue between API and workers |
| `typeorm` | `0.3.31` | Postgres entity/migration ORM |
| `socket.io` | `4.8.1` | Run/chat streaming to builder |
| `ioredis` | `5.4.1` | Redis client for queues/locks |
| `@xyflow/react` | `12.3.5` | Flow-builder canvas |
| `react-hook-form` | `7.71.2` | Builder forms |
| `zustand` | `4.5.4` | Builder client state |
| `tailwindcss` | `4.1.17` | Builder styling |
| `commander` | *(via `@activepieces/cli` 1.3.0)* | `pieces-cli` command groups |
| `autocannon` | *(external in `build-publish.mjs:10-25`)* | Benchmark HTTP load generator |
| `esbuild` | `0.25.0` (devcontainer/Dockerfile:34) | Piece/worker bundling, heap/bundle analysis |
| `isolated-vm` | `6.2.0` (devcontainer/Dockerfile:38) | `SANDBOX_CODE_ONLY` code isolation |
| `postgres` | `14.4` (devcontainer/docker-compose.yml:33-52) | Primary store in dev/compose |
| `redis` | `7.0.7` (devcontainer/docker-compose.yml:46-52) | Queue/lock backend in dev/compose |
| `postgresql` (Helm subchart) | `11.7.2` (deploy/activepieces-helm/Chart.yaml:28) | Optional bundled Postgres |
| `redis` (Helm subchart) | `17.4.2` (deploy/activepieces-helm/Chart.yaml:28) | Optional bundled Redis |
| `@pulumi/aws` | `^6.0.0` (deploy/pulumi/package.json:8) | AWS provisioning |
| `zod` | *(full vs mini distinguished in `aggregate-offenders.mjs:131`)* | Piece/prop and MCP schema validation |

## 8. CLI / Usage Surface

Entry points: `pieces-cli` bin at `../../dist/packages/cli/src/index.js` (`@activepieces/cli` 1.3.0) (packages/cli/package.json:1-15); standalone `activepieces-benchmark` via `benchmark-only.ts:1-13` avoiding full-CLI imports (packages/cli/src/benchmark-only.ts:1-13); dev scripts `chat-logs.mjs <conversationId> [runId]` (scripts/chat-logs.mjs:23-28) and `run-sandbox-e2e.sh` (privileged Docker, `E2E_LOG_LEVEL`) (scripts/run-sandbox-e2e.sh:13-27); quick install `curl -fsSL https://get.activepieces.com | sh` (docs/install/overview.mdx:1-16).

Commands:

| Command | Args/flags | Effect |
|---|---|---|
| `pieces create/build/bundle/publish/sync/migrate` | `pieceName`, `packageName`, `pieceType`; `npm run pieces -- build --name=<piece>` | Scaffold, compile, bundle, version-check, publish piece |
| `actions create` | `create-action.ts:75` | Scaffold action in piece |
| `triggers create` | `create-trigger.ts:140` | Scaffold trigger in piece |
| `workers generate-token` | `generate-worker-token.ts:50` | Mint worker JWT |
| `project replace` | `replace-project.ts:348`; design-only `ap project replace --source-url --source-token --source-project --dest-url --dest-token --dest-project` | Cross-instance project mirror (exits 0-4) |
| `benchmark` | `--url` (default `http://localhost:3000`), `--requests` (default `40 × concurrency`), `--concurrency` (auto), `--api-key` (`AP_API_KEY`), `--project-id`, `--flow-id`, `--body` (`{"test":true}`), `--json` | Sync-webhook load test via autocannon |

Env-var and config tables:

| Variable | Default | Meaning |
|---|---|---|
| `AP_FRONTEND_URL` | `http://localhost:8080` (prod) / `http://localhost:4200` (dev) | Public base URL; required |
| `AP_ENCRYPTION_KEY` | blank (prod) / auto hex-32 (Helm/Pulumi) | AES-256 for connections; required |
| `AP_JWT_SECRET` | blank (prod) / auto length-64 (Helm) | Token signing; required |
| `AP_DB_TYPE` | `PGLITE` (dev) / `SQLITE3` (Pulumi w/o Postgres) | `PGLITE`/`SQLITE3`/Postgres selector |
| `AP_QUEUE_MODE` | `MEMORY` (dev/Pulumi w/o Redis) | `MEMORY` vs Redis/BullMQ |
| `AP_EXECUTION_MODE` | `UNSANDBOXED` (example) / `SANDBOX_CODE_ONLY` | `SANDBOX_CODE_ONLY`/`UNSANDBOXED`/`SANDBOX_PROCESS`/`SANDBOX_CODE_AND_PROCESS` |
| `AP_WORKER_CONCURRENCY` | `5` (transitional) / `1` (workerpool/bench) | Jobs per worker |
| `AP_REUSE_SANDBOX` | `true` warm / `false` cold | Sandbox reuse toggle |
| `AP_DEV_PIECES` | `google-sheets,store` | Local hot-reload piece set |
| `AP_TOOL_SEARCH_ENABLED` | `false` | Semantic MCP tool search gate |
| `AP_SSRF_ALLOW_LIST` | unset | SSRF bypass allow-list for `safeHttp` |
| `AP_NETWORK_MODE` | `STRICT` (opt-in) | Egress lockdown |
| `AP_PORT` / `AP_CONTAINER_TYPE` | `80` / `WORKER_AND_APP` | Entrypoint port and `APP`/`WORKER`/`WORKER_AND_APP` mode |

## 9. Extensibility Points

- New integration: scaffold with `packages/cli/src/lib/commands/create-piece.ts` then implement `src/index.ts` + `lib/auth.ts` + `lib/actions/` + `lib/triggers/` + `lib/common/`; wire `createPiece`/`createCustomApiCallAction` and register alias `"@activepieces/piece-<name>": ["packages/pieces/community/<name>/src/index.ts"]` alphabetically in `tsconfig.base.json:18`.
- New action/trigger: extend via `createAction` in `packages/pieces/framework/src/lib/action/action.ts:25-42` and `createPiece.getAction/getTrigger` in `packages/pieces/framework/src/lib/piece.ts:20-75`; add `outputSchema` trees in `src/lib/output-schemas.ts` per `piece-output-schema/SKILL.md`.
- Shared helper: extend `packages/pieces/common/src/index.ts:1-7` (auth, http, polling, stream, validation); never import `@activepieces/shared` from pieces (enforced by `tools/add-piece-import-lint.mjs:76`).
- Core primitive: extend `packages/core/utils/src/index.ts:1-10` or `packages/core/execution/src/index.ts:4-38`; thin members must not import `@activepieces/shared`/`server-*`/web (`.claude/rules/core-packages.md:5-6`).
- Backend endpoint: add Fastify `FastifyPluginAsyncZod` controller under `packages/server/api` with `securityAccess` config, `projectId`/`platformId` filter, entity in `getEntities()` in `database-connection.ts`, migration in `getMigrations()` in `postgres-connection.ts` (`.claude/agents/server.md:18-24`).
- EE feature: declare hook via `hooksFactory.create<T>(ceDefault)` in CE, inject via `.set(eeImpl)` in `app.ts`; never import `src/app/ee/` from CE (brain/knowledge/platform-editions-ee/index.md:6).
- Outbound HTTP: use `safeHttp.axios` / `safeHttp.createAxios({ ... })` from `@activepieces/server-utils`, never raw `fetch`/`axios.create` for user/admin/OAuth URLs (`.claude/rules/safe-http.md:1-2`).
- Docs/site: add Mintlify `.mdx` under `docs/` with `title`+`description` frontmatter, register in `docs/docs.json:33-120`, preview with `mint dev` on `:3000` (docs/README.md:35-67).
- CI/tooling: add checks under `tools/scripts/` (e.g. `pr-size-check.ts`, `breaking-change-check.ts`, `check-migration-rollback.ts`) and wire via `.github/workflows/ci.yml:1208-1422`.

## 10. Limitations and Gotchas

- **Cold start dominates sync webhooks:** fresh fork + Node start + 694 KB bundle parse + socket.io connect costs ~1167 ms sandbox boot and ~1984 ms end-to-end cold vs ~505 ms warm; new-node scale-up takes ~87 s, exceeding the 30 s sync budget, so min replicas must cover the sync peak (benchmark/EXPERIMENTS.md:91-95, benchmark/EXPERIMENTS.md:209-215).
- **Sandbox mode trades isolation for capability:** `SANDBOX_PROCESS`/`SANDBOX_CODE_AND_PROCESS` need privileged Docker (`CAP_SYS_ADMIN`) and are slow/CPU-intensive without reusable workers; `UNSANDBOXED` allows NPM in Code but is not multi-tenant safe; OpenShift must use `SANDBOX_CODE_ONLY`/`UNSANDBOXED` (docs/_snippets/execution-mode.mdx:1-7, deploy/activepieces-helm/values-openshift.yaml:19).
- **Piece imports are boundary-linted:** community pieces must not import `@activepieces/shared`, `@activepieces/core-*`, `@activepieces/server*`, `@activepieces/engine`, or `lodash`; violations fail lint via `no-restricted-imports` and codemods (`sever-pieces-shared.mjs`, `repoint-pieces-to-framework.mjs`) rewrite them to framework re-exports (tools/add-piece-import-lint.mjs:76, packages/pieces/common/.eslintrc.json:10-20).
- **Migrations are rollback-gated:** CI scans only `up()` SQL for `DROP TABLE/COLUMN/CONSTRAINT`, `ALTER COLUMN ... TYPE`, and `ADD ... NOT NULL` without `DEFAULT`, and requires `breaking` + semver `release` + `down()` unless breaking; destructive changes block canary/release promotion (tools/scripts/breaking-change-scanners/migration-ddl.ts:705, tools/scripts/check-migration-rollback.ts:890).
- **Logs and limits truncate silently-shaped data:** run inputs truncate to `(truncated)`, outputs never truncate but overflow fails `LOG_SIZE_EXCEEDED` past 25 MB; memory-gate defaults fail new pieces over 10 MB heap or 2 MB growth unless labeled `skip-heap-check` (04-docs.md:145, tools/scripts/pieces/check-pieces-heap.ts:1862).
- **Auth scoping is strict:** every DB query must filter by `projectId`/`platformId` (`ArrayContains([projectId])` for shared connections); CE importing `src/app/ee/` and raw `fetch` for user-controlled URLs both fail review/CI (`.claude/rules/data-isolation.md:1-2`, `.claude/rules/edition-safety.md:1-2`, `.claude/rules/safe-http.md:1-2`).

## 11. How It Compares to Alternatives

- **n8n (open-source workflow automation):** self-hostable node canvas with code steps and community nodes; Activepieces differs in versioned npm-distributed TypeScript pieces, worker-is-sandbox execution with explicit `AP_EXECUTION_MODE` matrix, and first-class MCP/agent doors with tool-search.
- **Zapier (hosted iPaaS):** closed catalog with per-task pricing and managed auth; Activepieces positions as an open-source replacement with self-hosting/network-gap support, platform/project multi-tenancy, and embed paths (signing keys, managed JWT, iframe SDK) rather than seat-only SaaS.
- **Windmill (developer-centric jobs/flows):** script-first with explicit runtimes and resource controls; Activepieces trades raw script control for a no-code builder, curated `outputSchema` variable UX, and operator features (approvals, tables, forms/chat, audit/event streaming).
- **Temporal / Inngest (durable execution backends):** code-first durable workflows with replay and queues; Activepieces embeds comparable durability at the product layer (flow versions, waitpoints surviving restarts, BullMQ retries, `drainInFlightJobs` lossless scale-down) without requiring developers to write orchestration code.

Positioning sentence: Activepieces occupies the self-hostable, piece-ecosystem slot between hosted iPaaS ease and developer durable-execution control, competing on open TypeScript connectors, MCP/AI readiness, and enterprise operability (audit, SSO, secret managers, Helm/Pulumi, ZAP/SBOM gates) rather than on being the cheapest hosted Zapier clone.

## Appendix: Selected Code Snippets

1. CLI command groups (`packages/cli/src/index.ts:14-56`):

```ts
const pieceCommand = new Command('pieces')
  .description('Manage pieces');
pieceCommand.addCommand(createPieceCommand);
pieceCommand.addCommand(syncPieceCommand);
pieceCommand.addCommand(publishPieceCommand);
pieceCommand.addCommand(buildPieceCommand);
pieceCommand.addCommand(bundlePieceCommand);
pieceCommand.addCommand(migratePieceCommand);
```
(02-packages.md:17-26)

2. Publish-bundle alias map (`packages/cli/scripts/build-publish.mjs:10-25`):

```js
const alias = {
    '@activepieces/shared': resolve(repoRoot, 'packages/core/shared/src'),
    '@activepieces/pieces-framework': resolve(repoRoot, 'packages/pieces/framework/src'),
    '@activepieces/pieces-common': resolve(repoRoot, 'packages/pieces/common/src'),
    '@activepieces/core-utils': resolve(repoRoot, 'packages/core/utils/src'),
    '@activepieces/core-piece-types': resolve(repoRoot, 'packages/core/piece-types/src'),
    '@activepieces/core-formula': resolve(repoRoot, 'packages/core/formula/src'),
}
const external = ['esbuild', 'autocannon']
```
(02-packages.md:88-99)

3. Workload selector (`deploy/activepieces-helm/templates/_helpers.tpl:64`, `deploy/activepieces-helm/templates/deployment.yaml:1`):

```yaml
{{- if eq (include "activepieces.workloadType" .) "statefulset" }}
apiVersion: apps/v1
kind: StatefulSet
{{- else }}
apiVersion: argoproj.io/v1alpha1
kind: Rollout
{{- end }}
```
(05-deploy.md:60-69)

4. Chat log reconstruction filter/timeline (`scripts/chat-logs.mjs:23-28`, `scripts/chat-logs.mjs:59-73`):

```js
const [, , conversationId, runId] = process.argv
if (!conversationId) {
    console.error('Usage: node scripts/chat-logs.mjs <conversationId> [runId]')
    process.exit(1)
}
```
```js
events.sort((a, b) => String(a.timestamp).localeCompare(String(b.timestamp)))
const RESERVED = new Set(['timestamp', 'level', 'service', 'source', 'msg', 'conversation', 'run'])
const service = (event.source === 'client' ? 'web' : (event.service ?? 'unknown')).replace('activepieces-', '')
console.log(`${ts} [${service.padEnd(7)}] ${level} ${event.msg ?? ''}${extra}`)
```
(10-scripts.md:28-55)
