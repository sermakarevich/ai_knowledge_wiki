> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Brain
**In one sentence:** The `brain/` knowledge base is the durable, Craftspace-mirrored operator manual for Activepieces — one glossary-spine page per Area plus hard-to-reverse Decisions, playbook authoring guides, and dated memory notes.
## Key points
- `brain/knowledge/` is organized as one Area folder per page, where `<area>/index.md` is the page and sibling files are its children, mirrored read-only into Craftspace (brain/knowledge/index.md:27-31).
- The AI layer documents four doors (`CHAT`, `AGENT`, `AGENT_BUILDER`, `FLOW_STEP`) that all create an `agent_conversation` row and run the same `EXECUTE_AGENT_RUN` worker job (brain/knowledge/ai-intelligence/ai-agents.md:21).
- Connection isolation is multi-tenant throughout: queries filter by `ArrayContains([projectId])` on `projectIds[]` or by `scope = PLATFORM` for shared ones (brain/knowledge/connections-auth/index.md:4).
- Storage and observability are unified under one Area covering Tables, KV Store Entry, Variables, File Storage, Secret Managers, Audit Logs, Analytics, evlog and telemetry (brain/knowledge/data-storage-observability/index.md:1-40).
- Each Decision record holds one hard-to-reverse call with context, winning option, rejected alternatives and consequences, numbered once and never reused (brain/knowledge/decisions/index.md:7-10).
- Engineering defines Area pages as the skim-map (`what a thing is now`), Decisions as the `why`, and the rule that a gotcha is never its own page (brain/knowledge/engineering/index.md:22-24).
- `brain/playbooks/` holds team Playbooks for Cubie where `AGENTS.md` and `CLAUDE.md` are only authoring guides, and every other direct child must be a Playbook package with `playbook.json` plus `skills/<name>/SKILL.md` (brain/playbooks/AGENTS.md:5-17).
---
## AI & Intelligence
Grounded in `brain/knowledge/ai-intelligence/ai-agents.md`, `ai-mcp.md`, `ai-providers.md`, `index.md`, `mcp-server.md`, `testing-model-tiers-locally.md`.

> A flow step type (the `run_agent` action of `@activepieces/piece-ai`) that runs an LLM-driven autonomous loop. Given a prompt, tools, an AI provider/model, and optional structured-output fields, it runs a ReAct-style loop (up to `maxSteps`) where the model can call any configured tool before producing a final answer. (brain/knowledge/ai-intelligence/ai-agents.md:9-15)

- **Step config:** `settings.input` holds `agentTools`, `structuredOutput`, `prompt`, `maxSteps` and `aiProviderModel` (`{ provider, model, configId }`), or the step stores a saved Agent `externalId` under `agentId` — the two are exclusive (brain/knowledge/ai-intelligence/ai-agents.md:19).
- **Four doors, one engine:** each door creates an `agent_conversation` row and runs `EXECUTE_AGENT_RUN`, calling back over `getAgentConfig` (`ee/agent/rpc/agent-config-rpc.ts`); `namesItsOwnModel` decides whether FLOW_STEP/AGENT read flow tiers or CHAT/AGENT_BUILDER read chat tiers (brain/knowledge/ai-intelligence/ai-agents.md:21).

| Door (`AgentRunSource`) | Model comes from | Stored as |
|---|---|---|
| `CHAT` | `conversation.modelName`, picked in the UI | tier id |
| `AGENT` | `agent.draft.modelName` | tier id on managed provider; concrete id on own key |
| `AGENT_BUILDER` | `conversation.modelName` | tier id |
| `FLOW_STEP` | `agent.published.modelName`, or step `input.aiProviderModel.model` | same as `AGENT` |

verbatim table from (brain/knowledge/ai-intelligence/ai-agents.md:23-28).

- **Tool union (`AgentTool`):** `PIECE` (`pieceName`/`pieceVersion`/`actionName` + `predefinedInput`), `FLOW` (`externalFlowId`), `MCP` (SSE/StreamableHTTP/SimpleHTTP; None/Bearer/ApiKey/Headers), `KNOWLEDGE_BASE` (cosine, 768-dim) (brain/knowledge/ai-intelligence/ai-agents.md:34-38).
- **AI Providers:** `AIProvider` is platform-scoped with `displayName`, `platformId`, `provider`, `auth` (AES-256), `config`, `enabledForChat`, `modelScope` (`all|selected`) + `modelIds[]`, `projectScope` (`all|selected|except`) + `projectIds[]`; 10 providers: `openai`, `anthropic`, `google`, `azure`, `openrouter`, `bedrock`, `mistral`, `cloudflare-gateway`, `custom`, `activepieces` (brain/knowledge/ai-intelligence/ai-providers.md:11-14).
- **Credits:** `1000 credits = $1 USD`, metered via OpenRouter per API key, usage cached 180s; new managed keys carry `$500/month` guardrail (`MANAGED_OPENROUTER_KEY_MONTHLY_LIMIT_USD`, `limit_reset: 'monthly'`) (brain/knowledge/ai-intelligence/ai-providers.md:22-24).
- **Model tiers:** published file `https://cdn.activepieces.com/ai/pricing.json` carries `tiers`/`defaultTierId`/`fastTierId` (flow) and `chatTiers`/`chatDefaultTierId`/`chatFastTierId` (chat); accessor `modelTierCatalog.current(surface)` refreshes every 15 min; override via `AP_MODEL_TIERS_URL` (brain/knowledge/ai-intelligence/ai-providers.md:51-58).
- **MCP server:** one `McpServer` per project (UNIQUE `projectId`, 72-char bearer token, `disabledTools[]` JSONB); locked + controllable + dynamic flow-tools named `{toolName}_{flowId[0..4]}`; main endpoint StreamableHTTP `/v1/mcp/:projectId/http` (brain/knowledge/ai-intelligence/ai-mcp.md:12-16).
- **Chat execution:** LLM loop runs in the worker, not the API: controller enqueues `WorkerJobType.EXECUTE_AGENT_RUN` → `execute-agent-run.ts` → `run-agent-turn.ts` runs `streamText()` → chunks stream back via RPC → `CHAT_MESSAGE_CHUNK` websocket filtered by `runId` (brain/knowledge/ai-intelligence/ai-mcp.md:30).
- **Knowledge Base:** `knowledge_base_file` + `knowledge_base_chunk` (`vector(768)`, cosine `<=>`); needs pgvector via self-healing `knowledgeBaseSchema.ensure()` on boot, frontend gated by `PGVECTOR_AVAILABLE`; chunking 2000 chars / 200 overlap, CSV repeats header (brain/knowledge/ai-intelligence/ai-mcp.md:34-38).

## Connections & Auth
Grounded in `brain/knowledge/connections-auth/index.md`, `api-keys.md`, `app-connections.md`, `managed-auth.md`.

- **Multi-tenant rule:** connection queries filter by project via `ArrayContains([projectId])` on `projectIds[]`, or by `scope = PLATFORM` (brain/knowledge/connections-auth/index.md:4).
- **App Connections:** encrypted (AES-256) records; 8 types `OAUTH2`, `CLOUD_OAUTH2`, `PLATFORM_OAUTH2`, `SECRET_TEXT`, `BASIC_AUTH`, `CUSTOM_AUTH`, `NO_AUTH`, `OIDC`; referenced by stable `externalId`; OAuth auto-refresh on retrieval under Redis lock `${platformId}_${externalId}` (brain/knowledge/connections-auth/index.md:7-12).
- **API Keys:** long-lived `sk-` credentials, 64 chars (`secureApId(61)` + prefix), stored only as SHA-256 hash, plaintext returned once; endpoints under `/v1/api-keys`, `platformAdminOnly`; gated by `platform.plan.apiKeysEnabled` (brain/knowledge/connections-auth/api-keys.md:5-13).
- **Managed Auth:** vendor signs short-lived RS256 JWT (`kid` = Signing Key ID); `POST /v1/managed-authn/external-token` verifies, auto-provisions TEAM project + user (deterministic email `sha256("managed_<platformId>_<externalUserId>")`), returns 7-day token; payload versions `v2/v3/v4` union ordered v4→v3→v2 (brain/knowledge/connections-auth/managed-auth.md:6-22).
- **CE vs EE auth:** `UserIdentity` (canonical email, one per email) vs `User` (platform membership); JWT 7-day; `tokenVersion` rotation invalidates sessions; SSO (SAML 2.0 at `/v1/authn/saml/login` → ACS `/acs`, Google/GitHub federated OAuth) funnels into `authenticationService.federatedAuthn()`, gated by `ssoEnabled` (brain/knowledge/connections-auth/index.md:25-29).

## Data, Storage & Observability
Grounded in `brain/knowledge/data-storage-observability/index.md`, `key-value-store.md`, `knowledge-base.md`.

- **Tables:** built-in store with `Table`, `Field` (TEXT/NUMBER/DATE/DATETIME/STATIC_DROPDOWN), `Record`, `Cell`, `TableWebhook`; record filtering is in-memory, missing cell = `''`; DATE/DATETIME store identical ISO instant (brain/knowledge/data-storage-observability/index.md:11).
- **Store Entry:** backend-only KV, project-scoped, `jsonb` value, upsert on `(projectId, key)`; key ≤128 chars, value ≤512KB; all routes `securityAccess.engine()` only, `projectId` from engine principal (brain/knowledge/data-storage-observability/index.md:15).
- **File Storage:** backends DB (`bytea`) or S3-compatible; `FileType` decides location + retention; hourly cleanup past `EXECUTION_DATA_RETENTION_DAYS`; shapes `ApFile` (buffered) vs `ApStreamingFile` (`{ filename, extension?, size?, body: Readable }`) (brain/knowledge/data-storage-observability/index.md:23).
- **Audit Logs (EE):** persisted to `audit_event` via listeners on `applicationEvents` bus; 27 `ApplicationEventName` values; gated by `platform.plan.auditLogEnabled` (brain/knowledge/data-storage-observability/index.md:31).
- **evlog:** one wide event per unit of work, one remote drain (Axiom/HyperDX/Loki/Better Stack/OTLP, first match wins); 60s `system.snapshot` events; BullMQ depth as native OTLP gauge `bullmq.job.count` (brain/knowledge/data-storage-observability/index.md:39).

## Decisions
Grounded in `brain/knowledge/decisions/index.md`, `providers-redesign-before-routing.md`.

> One hard-to-reverse call per record, with the reasoning that produced it. (brain/knowledge/decisions/index.md:5)

- Numbering is assigned once and never reused so links stay good (brain/knowledge/decisions/index.md:7-9).
- Example: 2026-08 replan ships providers redesign (multi-key, per-key model/project scope) as milestone 2 before model routing (milestone 5); routing must address key rows not provider names; tie-break most-specific scope (`selected > except > all`), newest `created` (brain/knowledge/decisions/providers-redesign-before-routing.md:7-18).
- Chunk lists ~60 decision files (000001–000048 plus topical files); only `index.md` and `providers-redesign-before-routing.md` bodies were fully visible — remainder were headings only in this chunk slice.

## Engineering
Grounded in `brain/knowledge/engineering/index.md`, `design-system/index.md`.

- **Spine:** start at Architecture Spine for cross-cutting rules (multi-tenancy, editions, entity registration, SSRF, package layout) (brain/knowledge/engineering/index.md:11-13).
- **Organization rule:** Area pages hold *what a thing is now*; Decisions hold *why*; a gotcha is never its own page — it belongs in the `Gotchas` section of the feature page (brain/knowledge/engineering/index.md:22-24).
- **Skill vs page:** a procedure that is a numbered list true every time belongs on a wiki page; only evidence-dependent investigations (live system, per-finding reachability) become skills (brain/knowledge/engineering/index.md:25).
- **Design System:** `Step` (1–12, number is meaning), `Scale` (`gray`/`accent`/`success`/`warning`/`danger`), `Exception` (`--panel`, `--on-accent`, `--on-success`, `--on-warning`, `--on-danger`, `--scrim`), `Seed colour` (`primaryColor` + `themeColors.status`), `Ramp` via `brandColors.ramp`, `Mark` (dot step 10, fill step 9), `Swatch` (`swatch-1..12`), `Plate` (`<LogoPlate>`) (brain/knowledge/design-system/index.md:7-28).

## Flows & Execution, Execution Runtime, Eventing
Grounded in `brain/knowledge/flows-execution/index.md`, `execution-runtime/index.md`, `eventing-webhooks/index.md`, `pieces-engine/index.md`.

- **Flows:** versioned trigger + actions graph as JSONB; all 26 mutations via `POST /v1/flows/:id` with `FlowOperationRequest`; `flow` + `flow_version` (DRAFT editable, LOCKED immutable), `schemaVersion '22'` (brain/knowledge/flows-execution/index.md:8-10).
- **Flow Runs:** 12 statuses (QUEUED/RUNNING/PAUSED non-terminal); logs as zstd `FLOW_RUN_LOG` + >32KB slices `FLOW_RUN_LOG_SLICE`; state backup every 15s (brain/knowledge/flows-execution/index.md:14-16).
- **Subflow vocabulary:** `Callable Flow` trigger vs `Call Flow` action vs fan-out vs `Batch` (`{ batchIndex, headers, rows, extraData }`); every call is webhook `POST /v1/webhooks/:flowId` (brain/knowledge/flows-execution/index.md:46-50).
- **Waitpoint verbs:** `Release` (barrier) vs `Resume` (run) vs `Consume` vs `Signal`; key is path-qualified `stepName` e.g. `loop_1:3/approval` (brain/knowledge/flows-execution/index.md:53-60).
- **Worker-is-Sandbox:** worker polls job, resolves, forks engine in-process; destination `concurrency 1 + horizontal replicas` (0.5 CPU / 1 GB); transitional `AP_WORKER_CONCURRENCY=N` (default 5) (brain/knowledge/execution-runtime/index.md:6-11).
- **Glossary:** `Sandbox` (one box, no app connection), `Resolver` (job → compiled Flow Bundle, always worker), `execute` (`{ operationType, operation, timeoutInSeconds, settings, provision }`), Warm/Cold (`AP_REUSE_SANDBOX`), run-time callbacks posted directly by engine over HTTP (brain/knowledge/execution-runtime/index.md:12-26).
- **Eventing:** `Webhook` (sync blocks, async returns `200` + `x-webhook-id`), `Handshake`, `Application Event` (27 names), `Event Destination` (PLATFORM/PROJECT, BullMQ, gated `eventStreamingEnabled`), `Format` (`RAW`/`OTLP_JSON`/`OTLP_PROTOBUF`), `Handler Flow` (brain/knowledge/eventing-webhooks/index.md:9-25).
- **Pieces & Engine:** `piece_metadata` (unique name+version+platformId) served from in-memory `pieceCache`; visibility derived at read time via `resolveVisibility`; formulas are 81+ functions saved as `ap-formula-v1::{<expr>}::ap-formula-v1`, evaluated synchronously in engine (brain/knowledge/pieces-engine/index.md:9-20).

## Platform & Editions (EE)
Grounded in `brain/knowledge/platform-editions-ee/index.md`.

- **Tenancy rule:** CE never imports `src/app/ee/`; CE declares hooks via `hooksFactory.create<T>(ceDefault)`, EE injects via `.set(eeImpl)` in `app.ts`; flags on `PlatformPlan` gate via `platformMustHaveFeatureEnabled()` (402) (brain/knowledge/platform-editions-ee/index.md:6).
- **Platform/Project:** platform owns branding/auth/pinned pieces; project is workspace (`PERSONAL`/`TEAM`, soft-delete `deleted`); EE adds members/roles (`ADMIN`/`EDITOR`/`VIEWER` + custom over 26 permissions), `ProjectRelease`, `workerGroupId` (brain/knowledge/platform-editions-ee/index.md:8-20).
- **Billing language:** `Seat` (active User or reserved invite), `effectiveUsersLimit = min(usersLimit, scheduledUsersLimit)`, seat floor, scheduled cap, consumable vs unconsumable top-up (brain/knowledge/platform-editions-ee/index.md:30-34).
- **Embed:** RSA-4096 signing keys (`/v1/signing-keys`, private key once); `POST /v1/managed-authn/external-token`; CSP `frame-ancestors` from `platform.allowedEmbedOrigins` + `AP_ALLOWED_EMBED_ORIGINS`; gated `plan.embeddingEnabled` (brain/knowledge/platform-editions-ee/index.md:23).

## Playbooks, Spine, Memory
Grounded in `brain/knowledge/index.md`, `brain/knowledge/memory.md`, `brain/playbooks/AGENTS.md`, `brain/playbooks/CLAUDE.md`, `brain/knowledge/ask-tool-check.md`.

> Durable context for this repo. Every folder here is a page in Craftspace, and every page here is a file in the repo, so the team reads the same thing whether they open GitHub or the app. (brain/knowledge/index.md:5-7)

- **Shape:** one Area owns exactly one page, a glossary spine with one line per term; a term that outgrows its line graduates to its own file beside the page (brain/knowledge/index.md:21-24).
- **Mirror:** Craftspace mirrors the folder read-only — edit files and merge, pages follow (brain/knowledge/index.md:27).
- **Playbook package shape:** `customer-research/playbook.json` + `skills/interview-customers/SKILL.md` + `attachments/`; `playbook.json` has `name`/`displayName`/`description`; package folder and manifest name must match; Skill folder and frontmatter `name` must match (brain/playbooks/AGENTS.md:10-17).
- **Repo-managed flow:** change `brain/playbooks/<name>/` in a checkout and open a PR; Craftspace reads after merge, never writes back; do not call `upsert_playbook` (brain/playbooks/AGENTS.md:19-21).
- **Memory:** dated ops log (e.g. 2026-09-26 tier-resolution ENG-767, 2026-09-24 unit-test pipeline, 2026-09-20 AI under-billing window #14942→#15494) (brain/knowledge/memory.md:1-6).
- **Ask-tool check:** file contains only `verified by an automated check` (brain/knowledge/ask-tool-check.md:1-4).

## Truncation notice
The chunk marks the following source bodies as truncated, so contents beyond the visible excerpt are not claimed here: `ai-agents.md` (+37477 chars), `ai-providers.md` (+96342 chars), `mcp-server.md` (+41644 chars), plus truncated tails on `app-connections.md`, `building-pieces.md` and worker/execution sections. Only the lines actually present in the chunk were used above.

**Covers:** `brain/knowledge/ai-intelligence/`, `brain/knowledge/connections-auth/`, `brain/knowledge/data-storage-observability/`, `brain/knowledge/decisions/`, `brain/knowledge/design-system/`, `brain/knowledge/engineering/`, `brain/knowledge/eventing-webhooks/`, `brain/knowledge/execution-runtime/`, `brain/knowledge/flows-execution/`, `brain/knowledge/pieces-engine/`, `brain/knowledge/platform-editions-ee/`, `brain/knowledge/index.md`, `brain/knowledge/memory.md`, `brain/knowledge/ask-tool-check.md`, `brain/playbooks/AGENTS.md`, `brain/playbooks/CLAUDE.md`
