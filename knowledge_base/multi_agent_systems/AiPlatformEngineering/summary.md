# Technical Analysis: caipe-io/ai-platform-engineering

**Repository:** https://github.com/caipe-io/ai-platform-engineering
**Version analyzed:** 1.3.0-rc.6 (charts/ai-platform-engineering/Chart.yaml:19)
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: platform engineering teams operate fragmented tooling (Kubernetes, ArgoCD, Jira, GitHub, Splunk, PagerDuty, Confluence, Slack/Webex) and need governed AI agents that can act on those systems with identity, authorization, audit, and knowledge retrieval rather than unscoped chatbots. Primary user is the platform engineer (plus incident engineer and product owner per docs/docs/usecases/platform-engineer.md:1-52), operating through UI, Slack, Webex, or CLI.

The repo addresses it as CAIPE, defined verbatim as "an open-source AI platform for building, deploying, governing, and operating AI agents and agentic workflows for platform engineering and beyond" (README.md:17). It combines agent creation, runtime execution, workflow automation, skills and MCP integrations, enterprise knowledge, identity and authorization, observability, and multi-channel experiences (README.md:17). The macro layout is 14 components: `.claude/`, `.cursor/`, `.github/`, `.opencode/`, `.specify/`, `ai_platform_engineering/`, `charts/`, `config/`, `deploy/`, `docs/`, `scripts/`, `tests/`, `ui/`, plus top-level files (README.md:36-49).

## 2. High-Level Architecture

```
User (UI / Slack / Webex / CLI)
  │
  ▼
ui BFF (Next.js, /api/v1/chat/stream/*) ──► MongoDB (chat, agents, config-driven seed)
  │ validates auth/RBAC, forwards stream
  ▼
dynamic-agents (FastAPI :8001) ──► skills_middleware catalog ──► llm_wrapper providers
  │ streams AG-UI/SSE                      default > agent_skills > hub
  ▼
AgentGateway (:4000) ──► extAuthz openfga-authz-bridge (:9100) ──► OpenFGA Check
  │ jwtAuth strict + per-route policy
  ▼
mcp-<server> (:8000) / rag-server (:9446/mcp) ──► External API
  │
  ▼
audit-service (:8010) + Keycloak (:7080) + scheduler/cron-runner + autonomous-agents (:8002)
```

Data-flow narrative:

1. User opens a conversation in the UI picker (All, Web, API, Autonomous, Scheduled, Webhook runs) (ui/README.md:363); browser traffic goes only through BFF routes under `/api/v1/chat/stream/*`, never directly to Dynamic Agents (ui/README.md:329).
2. BFF validates NextAuth/OIDC session and RBAC (`withAuth`, `requireRbacPermission` on `admin_ui`), forwards stream requests to Dynamic Agents, and persists messages and stream events in MongoDB-backed state (ui/README.md:369; docs/docs/api/admin-user-management.md:1-1658).
3. Dynamic Agents resolves agent record (visibility `private`/`team`/`global`), model binding, allowed tools, and subagent delegation via injected `task` tool, then streams AG-UI/SSE events back through the BFF (ai_platform_engineering/dynamic_agents/README.md:1289-1310; ui/README.md:369).
4. Tool calls route through AgentGateway, which validates JWT (`jwtAuth mode: strict`) against Keycloak JWKS and calls the OpenFGA bridge (`extAuthz` host `openfga-authz-bridge:9100`, `failureMode denyWithStatus: 403`) before proxying to the upstream MCP server or RAG server (deploy/agentgateway/config.yaml:9-25; deploy/agentgateway/config.yaml:32-53).
5. MCP servers execute against external APIs; provider-token routes rewrite `X-CAIPE-Provider-Token` into `authorization` via request transform (deploy/agentgateway/config.yaml:123-126). Scheduled, webhook, and autonomous fires enter through the same chat path via scheduler, cron-runner, or autonomous-agents (ai_platform_engineering/scheduler/README.md:186860-186955).
6. Decisions and agent actions emit audit events (`POST /v1/audit/events`) that are batch-written and queryable with exact `total` and `truncated` semantics (ai_platform_engineering/audit_service/README.md:9-22; ai_platform_engineering/audit_service/storage.py:902-930).

Persistent state lives in MongoDB (`caipe` database: `dynamic_agents`, `mcp_servers`, `autonomous_tasks`, `autonomous_runs`, `schedules`, `agent_skills`, `hub_skills`, chat collections), Milvus (dense HNSW cosine + sparse BM25 hybrid vectors) + Neo4j (graph RAG, gated by `ENABLE_GRAPH_RAG`) + Redis (metadata/job queue) for RAG, local NDJSON (`YYYY/MM/DD/audit-<ts>-<id>.ndjson[.gz]`) or S3 Parquet (minute-partitioned prefixes) for audit, OpenFGA store `caipe-openfga` for tuples, and Keycloak realm `caipe` for identity.

## 3. Dynamic Agents, MCP Servers, and Skills

Representation: a Dynamic Agent is a MongoDB-backed record configured in the UI (Agent Builder) with model binding, system prompt, tool allowlist, subagents, visibility, and optional `fetch_url` with domain ACLs (ai_platform_engineering/dynamic_agents/README.md:1289-1310). MCP servers are rows (`id`, `transport`, `endpoint`, `enabled`) reconciled from `config/app-config.yaml` (`config_driven=true`) or UI-created (`config_driven=false`) into the `mcp_servers` collection (config/app-config.yaml:19-22; config/app-config.yaml:74-95). Skills are a merged catalog from filesystem/`SKILLS_DIR` + Mongo `agent_skills` + `hub_skills` with precedence `default > agent_skills > hub` and TTL cache (ai_platform_engineering/skills_middleware/catalog.py:189997-190100).

Named kinds and types:

- Agent visibility: `private` (owner only), `team` (team members), `global` (all users); modify rights owner/admin or admin-only for global (ai_platform_engineering/dynamic_agents/README.md:1330-1336).
- MCP transports: `"http"` (streamable HTTP), `"sse"`, `"stdio"` (config/app-config.yaml:74).
- Packaged MCP aliases: `mcp-argocd`, `mcp-backstage`, `mcp-confluence`, `mcp-github`, `mcp-gitlab`, `mcp-jira`, `mcp-komodor`, `mcp-pagerduty`, `mcp-sharepoint`, `mcp-slack`, `mcp-splunk`, `mcp-victorops`, `mcp-webex`, `mcp-netutils` (docs/docs/agents/README.md:1-49).
- Skill entitlement: union-of-visible — all `global`, `team` on `team_ids` intersection, `personal` on `owner_user_id == sub` (ai_platform_engineering/skills_middleware/entitlement.py:190400-190530).
- Schedule triggers: `cron` (`schedule` + IANA `timezone`), `interval` (`seconds`/`minutes`/`hours`), `webhook` (`POST /api/v1/hooks/{task_id}`, providers `github`/`jira`/`slack`/`pagerduty`) (ai_platform_engineering/autonomous_agents/README.md:1889-1950).
- Audit verbosity presets: `minimal`, `standard`, `verbose`, `il2`, `il5`, `soc2`; empty set means allow-all (ai_platform_engineering/audit_service/verbosity.py:1746-1755).
- RBAC personas in tests: `alice_admin`, `bob_chat_user`, `carol_kb_ingestor`, `dave_no_role`, `eve_dynamic_agent_user`, `frank_service_account` (tests/rbac/conftest.py:91-96).

Key queries: history scan counts every match (`total`) while a heap retains only newest `limit` records, newest-first with `truncated = total > limit` (ai_platform_engineering/audit_service/storage.py:902-930); RBAC matrix entries key `(resource, scope)` to allowed personas with per-persona `status` + `reason` (tests/rbac/rbac-matrix.yaml:22-40); BFF admin list `GET /api/admin/users` with `search`, `role`, `team`, `idp`, `slackStatus`, `enabled`, `page` (default `1`), `pageSize` (default `20`, 1–100) (docs/docs/api/admin-user-management.md:1-1658). Verbatim query shape:

```json
{ "success": true, "data": { "items": [], "total": 150, "page": 1, "page_size": 20, "has_more": true } }
```

## 4. LLM / External Service Integration

Providers are constructed through the shared dependency-free `llm_wrapper` (`providers.py`, `bedrock_family.py`, `build.py`), consumed via uv path dependency (ai_platform_engineering/llm_wrapper/README.md:97049-97188). Persisted provider strings must not change: `aws-bedrock`, `azure-openai`, `anthropic-claude`, `google-gemini`, `gcp-vertexai`, `openai`, `groq`; `openai-compatible` reaches LiteLLM/proxy gateways (ai_platform_engineering/llm_wrapper/README.md:97100-97188).

| Provider key | `model_id` format | Required calls / vars |
|---|---|---|
| `aws-bedrock` | raw Bedrock modelId, e.g. `global.anthropic.claude-sonnet-4-6`, no `bedrock/` prefix (passed straight to boto3) | Required: `AWS_REGION` + AWS credentials on `dynamic-agents` container (config/app-config.yaml:43-44); optional proxy row uses `provider: openai` with `bedrock/<id>` |
| `openai` | OpenAI model name, e.g. `gpt-4o` | Required: OpenAI-compatible endpoint + API key via `llm-secret` / `global.llmSecrets` |
| `azure-openai` | Azure deployment name matching `AZURE_OPENAI_DEPLOYMENT` | Required: Azure endpoint + deployment + key (commented examples at config/app-config.yaml:62-63) |
| `anthropic-claude`, `google-gemini`, `gcp-vertexai`, `groq` | provider-native model id | Required: corresponding API key; embeddings matrix adds Cohere, Voyage AI, HuggingFace, Ollama, LiteLLM Proxy (tests/integration/test_setup_caipe_embeddings_providers.sh) |
| RAG embeddings | `azure-openai` / `text-embedding-3-small` default | Required for RAG server; `ENABLE_GRAPH_RAG` gates Neo4j path (charts/rag-stack/values.yaml:24740-25174) |

Seed requires at least one `models` entry for AI Assist (Skill description / `SKILL.md` generation, Dynamic Agents builder) (config/app-config.yaml:29-35); shipped default is four models (three Bedrock Claude, one Bedrock-via-proxy) (config/app-config.yaml:45-60). External services beyond LLMs: Keycloak 26.3 (OIDC, token exchange/OBO), OpenFGA (ReBAC Check), AgentGateway proxy, Milvus/Neo4j/Redis/MinIO, MongoDB 7.0, Slack/Webex APIs via Bolt apps over AG-UI SSE (ai_platform_engineering/integrations/slack_bot/README.md:32073-32110).

## 5. Governed Chat-to-Tool Execution Pipeline

Primary workflow: user request → BFF → Dynamic Agents → AgentGateway → MCP server → external API, with audit and authorization at each gate (docs/docs/agents/README.md:1-49).

1. Select or open conversation in UI picker (`ui/src/app/(app)/chat/page.tsx:24902`, `ui/src/app/(app)/chat/[uuid]/page.tsx:24595`); BFF conversation routes persist state (`ui/src/app/api/chat/conversations/route.ts:85755`, `ui/src/app/api/chat/conversations/[id]/messages/route.ts:84330`).
2. BFF validates session/RBAC and forwards stream request to Dynamic Agents (`POST /api/v1/chat/stream/start` from autonomous path; interactive path via `/api/v1/chat/stream/*`) (ui/README.md:369; ai_platform_engineering/autonomous_agents/README.md:1844-1857).
3. Dynamic Agents loads agent record, model binding (`ai_platform_engineering/dynamic_agents/src/dynamic_agents/config.py:14071-14200`), merged skills catalog (`ai_platform_engineering/skills_middleware/catalog.py:189997-190100`), and entitlement filter (`ai_platform_engineering/skills_middleware/entitlement.py:190400-190530`).
4. Agent emits tool calls through AgentGateway static listener (`deploy/agentgateway/config.yaml:9-25`); bridge reconciler keeps `/mcp/<server_id>` routes in sync with BFF targets, selecting only `enabled` `http`/`sse` rows with `SAFE_TARGET_ID=^[A-Za-z0-9._-]+$` (`deploy/agentgateway/config_bridge.py:608-617`; `deploy/agentgateway/config_bridge.py:815-860`).
5. Per-route `extAuthz` to `openfga-authz-bridge:9100` with `includeRequestBody maxRequestBytes: 65536` and `caipe.auth` gRPC metadata, then `authorization allow: true` (`deploy/agentgateway/config.yaml:32-53`); bridge translates Envoy `Authorization/Check` to OpenFGA `Check` (`deploy/openfga/bridge/main.py:3388-3393`).
6. MCP server executes and returns; Dynamic Agents streams AG-UI/SSE events back through BFF; UI stores messages and events in MongoDB (ui/README.md:369). Autonomous variant: scheduler CronJob registry reconciles (`ai_platform_engineering/scheduler/caipe_scheduler/app.py:186979-187354`), cron-runner fires one-shot POST with `X-Scheduler-Token` + `X-Client-Source: caipe-cron-runner` and no bearer (`ai_platform_engineering/cron-runner/caipe_cron_runner/runner.py:11876-12050`); BFF resolves owner from MongoDB and mints bearer via Keycloak exchange (ai_platform_engineering/scheduler/README.md:186860-186955).
7. Audit sink batches ingest via bounded queue (`queue_max_size`, `flush_batch_size`, `flush_interval_seconds`) (`ai_platform_engineering/audit_service/queue_service.py:548-695`); verbosity filter applies `allowed_types` / `is_event_allowed` / `filter_records` before queueing (`ai_platform_engineering/audit_service/verbosity.py:1746-1794`; `ai_platform_engineering/audit_service/main.py:420-430`); reads bounded by `AUDIT_SERVICE_READ_MAX_CONCURRENT=2` (HTTP 503) and `AUDIT_SERVICE_READ_TIMEOUT_SECONDS=30` (HTTP 504) (`ai_platform_engineering/audit_service/main.py:200-232`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `ai_platform_engineering/dynamic_agents/src/dynamic_agents/config.py` | 14071-14200 cited | Runtime defaults: host/port, Mongo collections, checkpoint/GridFS, TTL/cache, attachment and guardrail limits |
| `ai_platform_engineering/audit_service/config.py` | 86-140 | Frozen `Settings` dataclass: backend, retention, queue, read limits, verbosity |
| `ai_platform_engineering/audit_service/models.py` | 463-504 | `AuditEvent.to_record()` ingest model and `QueryResponse` with `total`/`truncated` |
| `ai_platform_engineering/audit_service/storage.py` | 902-930 | Scan semantics: count-all heap, newest-first, NDJSON vs S3-Parquet backends |
| `ai_platform_engineering/audit_service/queue_service.py` | 548-695 | Bounded ingest queue + async batch flusher, readiness fail-fast |
| `ai_platform_engineering/skills_middleware/catalog.py` | 189997-190400 | Merged filesystem + `agent_skills` + `hub_skills` catalog, TTL cache |
| `ai_platform_engineering/scheduler/caipe_scheduler/app.py` | 186979-187354 | Schedule CRUD, one-off runs, internal fetch, reconcile, settings endpoints |
| `ai_platform_engineering/cron-runner/caipe_cron_runner/runner.py` | 11876-12050 | One-shot fire pod: scheduler-token POST, no bearer, retry metadata |
| `deploy/agentgateway/config.yaml` | 9-256 | Static proxy: JWT listener, per-`/mcp/*` extAuthz routes, provider-token transforms |
| `deploy/agentgateway/config_bridge.py` | 608-893 | Reconciler: BFF targets → hot-reloaded static file, selection and prune rules |
| `deploy/openfga/bridge/main.py` | 3432-3483 | gRPC authz bridge: JWT validation, OpenFGA Check, bypass/HMAC/caller gates |
| `deploy/openfga/model.fga` | 4670-4698 | ReBAC model: gateway, team, agent, tool, knowledge-base, channel grants |
| `ui/src/app/api/chat/conversations/route.ts` | 85755 | BFF conversation list/create backed by MongoDB |
| `config/app-config.yaml` | 4-201 | Versioned seed: models, MCP servers, agents, workflow, RAG sources; config-driven reconcile rule |
| `charts/ai-platform-engineering/values.yaml` | 20421-20691 | Umbrella defaults: feature tags, image tag, S3, scheduler, agentgateway, VPA |
| `charts/ai-platform-engineering/Chart.yaml` | 21-260 | Parent chart: 16× aliased `mcp-server`, mandatory vs conditional services |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `python` (dynamic-agents, audit, bridge, ingestors) | `>=3.14,<3.15` (deploy/openfga/bridge/pyproject.toml:3676-3692) | Runtime for FastAPI services, RAG, MCP servers |
| `quay.io/keycloak/keycloak` | `26.3` (charts/.../keycloak/values.yaml:9141-9457; deploy/keycloak/docker-compose.yml:5-23) | OIDC IdP, token exchange/OBO, realm import |
| `openfga/openfga` | `v1.15.1` (charts/.../openfga/values.yaml:11765-11890) | ReBAC store and Check API |
| `cr.agentgateway.dev/agentgateway` | `v1.1.0` (charts/.../agentgateway/values.yaml:1010-1137) | MCP data-plane proxy |
| `mongo` / `mongodb` (server + node driver) | `mongo:7.0` StatefulSet; `mongodb 7.6.0` npm (ui/package.json:21828; root package-lock.json:2579) | Chat, agents, tasks, schedules persistence |
| `pyyaml` (config-bridge) | `==6.0.3` (deploy/agentgateway/Dockerfile.config-bridge:9-35) | Static config render/parse |
| `grpcio` / `protobuf` / `pyjwt` / `cryptography` / `httpx` (bridge) | `==1.83.0` / `==6.33.5` / `==2.15.1` / `==50.0.1` / `==0.28.1` (deploy/openfga/bridge/pyproject.toml:3676-3692) | gRPC authz + JWT + OpenFGA HTTP |
| `next` / `react` / `react-dom` (ui, docs) | `16.3.8` / `19.2.8` / `19.2.8` (ui/package.json:21828; docs/package.json:1-70) | BFF + web UI; docs site |
| `node` engines | `>=24.11.0 <25` (ui/package.json:21828; docs/package.json:1-70) | Required toolchain for UI and docs builds |
| `@docusaurus/core` / `preset-classic` / `plugin-client-redirects` | `3.10.2` (docs/package.json:1-70) | Documentation static site |
| `@opencode-ai/plugin` (opencode) | `1.3.17` (.opencode/package-lock.json:7-8) | OpenCode agent plugin; pulls `@opencode-ai/sdk 1.3.17`, `zod 4.1.8` |
| `cross-spawn` (via sdk) | `7.0.6` (.opencode/package-lock.json:42-113) | Process spawning; with `path-key 3.1.1`, `which 2.0.2`, `isexe 2.0.0` |
| `pnpm` (root tooling) | `11.11.0` (package-lock.json:2579) | Root JS tooling alongside `typescript 6.0.3`, `ts-node 10.9.2` |
| `cisco-ai-defense/skill-scanner` | chart-gated, off by default (charts/.../skill-scanner) | UI skill safety scans (`SKILL_SCANNER_GATE`/`SKILL_SCANNER_FAIL_ON`) |

## 8. CLI / Usage Surface

Entry points: `setup-caipe.sh` (quick install), Helm (`oci://ghcr.io/caipe-io/charts/ai-platform-engineering`), Docker Compose (`docker-compose.yaml` prod vs `docker-compose.dev.yaml` dev), `deploy.sh`, `ui` BFF/API, `scripts/` migrations, `.specify` slash-commands.

| Command | Scope |
|---|---|
| `bash <(curl -fsSL https://raw.githubusercontent.com/caipe-io/ai-platform-engineering/main/setup-caipe.sh)` (docs/docs/installation/index.md:1-66) | Quickest install |
| `helm upgrade --install ai-platform-engineering oci://ghcr.io/cnoe-io/charts/ai-platform-engineering --version 1.0.0 -f your-values.yaml` (docs/docs/installation/index.md:1-66) | Helm install |
| `make caipe-ui-dev`; `cd ui; npm install; npm run dev` (ui/README.md:300) | UI dev |
| `COMPOSE_PROFILES=caipe-ui,dynamic-agents,caipe-mongodb docker compose -f ../docker-compose.dev.yaml up --build` (ui/README.md:333) | Compose dev subset |
| `PYTHONPATH=. uv run python tests/simulate_slack_stream.py --suite` (tests/STREAMING_CONFORMANCE.md:4) | Mandatory streaming benchmark, exit 0 required |
| `make test-rbac` / `make test-rbac-jest` / `make test-rbac-pytest` / `make test-rbac-e2e` (tests/rbac/README.md:20-27) | RBAC suites |
| `npm install; npm run start; npm run build; npm run serve` (docs/README.md:1-38) | Docs site |
| `caipe config set server.url https://your-caipe-server.example.com`; `curl .../cli/install.sh \| sh`; `npm install -g caipe` (docs/docs/integrations/cli.md:1-133) | CLI install and server pin |
| `locust -f scripts/locustfile.py --host http://localhost:3000 --users 300 --spawn-rate 20 --run-time 10m --headless` (.claude/skills/README.md:102-113) | UI/BFF load benchmark |
| `./skills/persistence/validate_agent_checkpoints.sh`; `./skills/streaming-testing/run_comparison.sh "what can you do?"` (.claude/skills/README.md:44-100) | Checkpoint and streaming skills |

Env-var table (selected):

| Variable | Default | Purpose |
|---|---|---|
| `DYNAMIC_AGENTS_URL` | `None`, required (ai_platform_engineering/autonomous_agents/README.md:1985-2023) | Autonomous/scheduler target base, e.g. `http://dynamic-agents:8001` |
| `DYNAMIC_AGENTS_URL` (UI server) | `http://localhost:8100` dev, `http://dynamic-agents:8100` prod (ui/README.md:320) | BFF server-side runtime URL |
| `MONGODB_URI` / `MONGODB_DATABASE` | `None`, required | Tasks, runs, agents, chat; collections `autonomous_runs`, `autonomous_tasks`, `trigger_instances` |
| `AUDIT_SERVICE_READ_MAX_CONCURRENT` / `AUDIT_SERVICE_READ_TIMEOUT_SECONDS` | `2` / `30` (ai_platform_engineering/audit_service/README.md:15-18) | Read scan concurrency and deadline |
| `MINIMUM_SCHEDULE_INTERVAL_SECONDS` | `1800` | Cron/interval floor; webhooks exempt |
| `WEBHOOK_MAX_PAYLOAD_BYTES` | `1048576` | HTTP 413 above this |
| `NEXT_PUBLIC_SSO_ENABLED`, `NEXT_PUBLIC_ENABLE_SUBAGENT_CARDS`, `ENABLE_USER_INFO_TOOL`, `ENABLE_AUTONOMOUS_AGENTS` | per ui/.env.example:30 | UI feature flags |
| `CAIPE_APP_CONFIG_FILE` / `APP_CONFIG_PATH` | `./config/app-config.local.yaml` / `../config/app-config.local.yaml` (config/app-config.yaml:8-11) | Seed file override for compose vs host Next.js |
| `COMPOSE_PROFILES` | `mcp-servers,caipe-ui-prod,rbac,dynamic-agents,rag,caipe-mongodb,web_ingestor` (.env.example:806) | First-install profile set |

Config table:

| File | Role |
|---|---|
| `config/app-config.yaml` (config/app-config.yaml:4-5) | Committed seed template; upserted with `config_driven=true`, UI-immutable, stale rows cleaned |
| `config/app-config.local.yaml.example` (config/app-config.local.yaml.example:3-10) | Gitignored local override; mounted via `CAIPE_APP_CONFIG_FILE` |
| `config/slack-bot-config.yaml` (config/slack-bot-config.yaml:3-8) | Channel-ID → allowed agents allowlist at `/etc/caipe/bot-config.yaml`; unlisted channels ignored |
| `charts/ai-platform-engineering/values.yaml` (charts/ai-platform-engineering/values.yaml:20421-20691) | Helm source of truth in Kubernetes; all feature tags default `false` |
| `deploy/agentgateway/config.yaml` + `config_bridge.py` | Static proxy config + reconciler; bridge owns only `/mcp/` paths |

## 9. Extensibility Points

- New MCP integration: add directory under `ai_platform_engineering/mcp/<provider>/` reusing `ai_platform_engineering/mcp/common/`; add one aliased `mcp-server` dependency in `charts/ai-platform-engineering/Chart.yaml:21-260` importing `agentExports.data` into `global.enabledSubAgents.<agent>`; add static route in `deploy/agentgateway/config.yaml:30-248` or BFF-published target for bridge sync (AGENTS.md:1517).
- New agent behavior: extend Dynamic Agents runtime under `ai_platform_engineering/dynamic_agents/src/dynamic_agents/` (models, `routes/chat.py`, `services/agent_runtime.py`, `services/builtin_tools.py`); seed defaults via `config/app-config.yaml:98-111` with `visibility` and `allowed_tools`.
- New skill: add `SKILL.md` + `metadata.json` folder under `charts/ai-platform-engineering/data/skills/` (mounted via `skill-templates-configmap.yaml`); catalog precedence and entitlement in `ai_platform_engineering/skills_middleware/catalog.py:189997-190100` and `entitlement.py:190400-190530`.
- New scheduled/autonomous trigger: extend `ai_platform_engineering/autonomous_agents/src/autonomous_agents/` (`routes/webhooks.py`, `services/webhook_adapters.py`, `services/task_runner.py`) and scheduler registry in `ai_platform_engineering/scheduler/caipe_scheduler/app.py:186979-187354`; agent-facing tools in `ai_platform_engineering/mcp/scheduler/`.
- New UI surface: add App Router page under `ui/src/app/` reusing `ui/src/components/`, `ui/src/lib/` BFF helpers, `ui/src/store/` Zustand stores, `ui/src/types/` (ui/README.md:350); admin APIs under `ui/src/app/api/admin/`.
- New RBAC gate: add `requireRbacPermission` (UI route) or `require_rbac_permission` (Python service) call site, then regenerate `tests/rbac/rbac-matrix.yaml` via `scripts/generate-rbac-matrix-us1.py:3454` and validate with `scripts/validate-rbac-matrix.py:5346`; lint fails if any call site is missing from the matrix.
- New audit event type: extend `PRESET_TYPES` in `ai_platform_engineering/audit_service/verbosity.py:1746-1755` and Helm `verbosity` (`minimal|standard|verbose|il2|il5|soc2`).
- New spec-driven command: author once in `.specify/templates/commands/*.md`; propagate to `.cursor/commands/` and `.claude/skills/` via `make generate-agent-files` (never edit generated copies).

## 10. Limitations and Gotchas

- **Single-replica autonomous execution is load-bearing:** one active execution per webhook task (process-local FIFO) and `replicaCount: 1` with `strategy: Recreate` because two replicas double-fire; `MINIMUM_SCHEDULE_INTERVAL_SECONDS=1800` floors cron/interval while webhooks are exempt (ai_platform_engineering/autonomous_agents/README.md:1844-1857; charts/.../autonomous-agents values).
- **Audit reads are intentionally narrow:** `read.maxConcurrent: 2` returns HTTP 503 when exhausted and `read.timeoutSeconds: 30` returns HTTP 504 on expiry; client disconnects cancel the scan while in-flight calls hold the slot (ai_platform_engineering/audit_service/README.md:15-22; ai_platform_engineering/audit_service/main.py:200-232).
- **Config-driven rows are UI-immutable:** entities from `app-config.yaml` are upserted with `config_driven=true` on every restart and cannot be edited or deleted in the UI; removing them from the file cleans them up, and MCP endpoint repair never mutates config-driven rows (config/app-config.yaml:19-22; scripts/fix-mcp-endpoint-routing.ts:2902).
- **Scheduler cannot run arbitrary containers:** `caipe-scheduler` creates only CronJobs and delayed one-off Jobs from a hard-coded podTemplate, `dynamic-agents` can only POST to scheduler-svc, and `caipe-cron-runner` cannot touch Mongo or the Kubernetes API (ai_platform_engineering/scheduler/README.md:186880-186895).
- **First-install profile set is fixed:** plain OSS launch requires `COMPOSE_PROFILES="mcp-servers,caipe-ui-prod,rbac,caipe-supervisor,dynamic-agents,rag,caipe-mongodb,web_ingestor"` validated by `docker compose config --quiet`; do not add `slack-bot`/`webex-bot` to the default path, and in-container UI healthchecks must use `127.0.0.1` not `localhost` (02-claude.md:195-217).
- **Chunk truncation bounds deep claims:** long bodies under `ai_platform_engineering/`, `mcp/` (~1600 files), `ui/` (500+ files), `docs/docs/specs/`, and OpenFGA model blobs are truncated in the source chunks; only the scheduler MCP README, audit settings/models/verbosity excerpts, and visible route tables are fully grounded.

## 11. How It Compares to Alternatives

- **Backstage (CNCF platform portal):** Backstage provides a service catalog, software templates, and TechDocs over a React plugin model with no built-in LLM agent runtime; CAIPE keeps the portal concept (UI admin, catalog-driven skills) but replaces static plugins with Dynamic Agents plus MCP tool calls behind AgentGateway and OpenFGA.
- **Humanitec Platform Orchestrator:** Humanitec standardizes workload specs, drivers, and scorecards for environment management with a commercial control plane; CAIPE is Apache-2.0 and agent-centric, generating Helm/Compose wiring (parent chart + `rag-stack`) and executing operations through agents rather than score-based resource orchestration.
- **Dify / Flowise (Low-code agent builders):** Dify and Flowise offer visual agent/workflow builders with model and tool nodes but externalize identity and audit; CAIPE embeds Keycloak OIDC, OpenFGA ReBAC, agent-context HMAC, and a dedicated audit service with verbosity presets (`il2`/`il5`/`soc2`) as first-class gates.
- **LangGraph Platform / LangChain hosting:** LangGraph Platform hosts stateful LangGraph agents with checkpoint/store backends (Redis, Postgres, MongoDB) but leaves gateway authorization and Kubernetes delivery to the operator; CAIPE reuses LangGraph execution while adding AgentGateway extAuthz, scheduler/cron-runner isolation, Helm/Compose delivery, and spec-driven (`speckit.*`) development gates.

Positioning: CAIPE is a self-hosted, governance-first agent platform for platform engineering operations, distinct from generic portal, orchestrator, low-code builder, or agent-hosting alternatives by coupling UI-configurable agents, MCP tool federation, and Kubernetes delivery with mandatory identity, ReBAC, and audit.

## Appendix: Selected Code Snippets

Audit settings dataclass (ai_platform_engineering/audit_service/config.py:86-140):

```python
@dataclass(frozen=True)
class Settings:
    backend: str = "local"
    local_path: str = "/var/lib/caipe-audit-service"
    local_gzip: bool = True
    local_retention_days: int = 1
    local_disk_warning_percent: float = 85.0
    local_disk_critical_percent: float = 95.0
    s3_bucket: str = ""
    s3_prefix: str = "audit"
    s3_region: str = "us-east-1"
    s3_endpoint_url: str | None = None
    s3_retention_days: int = 0
    queue_max_size: int = 10_000
    flush_batch_size: int = 500
    flush_interval_seconds: float = 1.0
    read_default_limit: int = 1_000
    read_max_limit: int = 10_000
    read_max_days: int = 31
    read_max_concurrent: int = 2
    read_timeout_seconds: float = 30.0
    verbosity: str = "minimal"
```

Audit ingest/query models (ai_platform_engineering/audit_service/models.py:463-504):

```python
class AuditEvent(BaseModel):
    model_config = ConfigDict(extra="allow")
    audit_event_id: str | None = None
    ts: datetime | str | None = None
    type: str | None = None
    # ... tenant_id, subject_hash, subject_ref, actor_ref, action, outcome,
    # reason_code, correlation_id, component, resource_ref, pdp, source ...
    def to_record(self) -> dict[str, Any]:
        record = self.model_dump(mode="json", exclude_none=True)
        record.setdefault("audit_event_id", str(uuid4()))
        record.setdefault("ts", utc_now_iso())
        return record

class QueryResponse(BaseModel):
    records: list[dict[str, Any]]
    total: int
    limit: int
    truncated: bool = Field(description="True when matching rows exceeded limit.")
```

AgentGateway per-route authorization block (deploy/agentgateway/config.yaml:32-53):

```yaml
policies: &mcpAuthzPolicy
  extAuthz:
    host: openfga-authz-bridge:9100
    failureMode: { denyWithStatus: 403 }
    includeRequestBody:
      maxRequestBytes: 65536
      allowPartialMessage: false
      packAsBytes: true
    protocol:
      grpc:
        metadata:
          caipe.auth: '{"sub": jwt.sub, "preferred_username": jwt.preferred_username}'
  authorization:
    rules:
    - allow: 'true'
```

Skills catalog TTL cache header (ai_platform_engineering/skills_middleware/catalog.py:189997-190100):

```python
_skills_cache: list[dict[str, Any]] | None = None
_skills_cache_time: float = 0.0
SKILLS_CACHE_TTL = int(os.getenv("SKILLS_CACHE_TTL", "3600"))  # seconds (default 1 hour)
```
