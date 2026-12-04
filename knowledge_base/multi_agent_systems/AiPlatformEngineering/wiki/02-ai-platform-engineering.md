[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# ai_platform_engineering
**In one sentence:** `ai_platform_engineering` is the core Python platform package that runs audit collection, dynamic-agent execution, autonomous scheduling, skills/MCP integration, RAG knowledge bases, chat integrations, and shared runtime utilities.

## Key points
- Audit service ingests at `POST /v1/audit/events`, batch-writes to local NDJSON or S3 Parquet, and serves filtered history at `GET /v1/audit/events` with exact `total`, newest-to-oldest ordering, and `truncated` when matches exceed the limit (ai_platform_engineering/audit_service/README.md:9-22; ai_platform_engineering/audit_service/models.py:500-504; ai_platform_engineering/audit_service/storage.py:902-930).
- Ingest is decoupled by a bounded in-memory queue with an async batch flusher (`queue_max_size`, `flush_batch_size`, `flush_interval_seconds`), readiness that fails fast on shutdown, and sanitized flush errors via `PUBLIC_FLUSH_ERROR` (ai_platform_engineering/audit_service/queue_service.py:548-695; ai_platform_engineering/audit_service/main.py:386-402).
- Read Palmares is bounded: `AUDIT_SERVICE_READ_MAX_CONCURRENT` (default `2`, HTTP 503 when exhausted) and `AUDIT_SERVICE_READ_TIMEOUT_SECONDS` (default `30`, HTTP 504 on expiry); client disconnects cancel the storage scan while in-flight calls finish before the slot is released (ai_platform_engineering/audit_service/README.md:15-22; ai_platform_engineering/audit_service/main.py:200-232).
- Verbosity presets filter ingest by event `type` before queueing (`minimal`, `standard`, `verbose`, `il2`, `il5`, `soc2`; empty set means allow-all) via `allowed_types` / `is_event_allowed` / `filter_records` (ai_platform_engineering/audit_service/verbosity.py:1746-1794; ai_platform_engineering/audit_service/main.py:420-430).
- Autonomous Agents is a FastAPI service for cron/interval/webhook triggers that persists task definitions to MongoDB and executes each fire through `dynamic_agent_id` via `POST /api/v1/chat/stream/start` on the dynamic-agents service with RFC 8693 `requested_subject` owner exchange (ai_platform_engineering/autonomous_agents/README.md:1800-1857; ai_platform_engineering/autonomous_agents/src/autonomous_agents/config.py:2153-2166).
- Dynamic Agents is the UI-configurable agent runtime (MongoDB-backed) with MCP `stdio`/`SSE`/`HTTP` tools, subagent delegation via injected `task` tool, `private`/`team`/`global` visibility, `fetch_url` with domain ACLs, Langfuse tracing and `/metrics` (ai_platform_engineering/dynamic_agents/README.md:1289-1360; ai_platform_engineering/dynamic_agents/src/dynamic_agents/config.py:14071-14200).
- Scheduling is split across `scheduler` (CronJob registry + reconciler), `cron-runner` (one-shot fire pod), and `mcp/scheduler` (agent-facing MCP tools); the runner never asserts owner identity and the BFF resolves the owner from MongoDB and mints a bearer via Keycloak exchange (ai_platform_engineering/scheduler/README.md:186860-186955; ai_platform_engineering/cron-runner/README.md:11791-11860; ai_platform_engineering/mcp/scheduler/README.md:169206-169247).
- Skills, models, and shared runtime are factored as `skills_middleware` (merged filesystem + `agent_skills` + `hub_skills` catalog with `default > agent_skills > hub` precedence and TTL cache), `llm_wrapper` (dependency-free shared LangChain construction), `utils` (auth/audit/AG-UI/tracing/MCP config), RAG server (Milvus + Neo4j + Redis with MCP tools), and Slack/Webex Bolt integrations over AG-UI SSE (ai_platform_engineering/skills_middleware/catalog.py:189997-190400; ai_platform_engineering/llm_wrapper/README.md:97049-97188; ai_platform_engineering/utils/README.md:192123-192160; ai_platform_engineering/knowledge_bases/rag/server/ARCHITECTURE.md:86971-87100; ai_platform_engineering/integrations/slack_bot/README.md:32073-32134).

---
## Audit service (`audit_service/`)
FastAPI collector described verbatim in its README (ai_platform_engineering/audit_service/README.md:9-22):

```
Receives audit events at `POST /v1/audit/events`, batches writes to local NDJSON or S3 Parquet, and serves filtered history at `GET /v1/audit/events`.

History scans count every matching event and retain only the newest requested records. S3 listings stream one page at a time, with at most 16 object fetches pending per scan. Parquet decoding uses 512-row batches without additional Arrow worker pools.
```

Read limits (ai_platform_engineering/audit_service/README.md:15-18):

| Setting | Default | Helm value | Behavior |
|---------|---------|------------|----------|
| `AUDIT_SERVICE_READ_MAX_CONCURRENT` | `2` | `read.maxConcurrent` | Maximum active scans per process; additional reads return HTTP 503. |
| `AUDIT_SERVICE_READ_TIMEOUT_SECONDS` | `30` | `read.timeoutSeconds` | Scan deadline; expired reads return HTTP 504. |

Settings dataclass (ai_platform_engineering/audit_service/config.py:86-140):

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

Ingest/query models (ai_platform_engineering/audit_service/models.py:463-504):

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

Verbosity presets (ai_platform_engineering/audit_service/verbosity.py:1746-1755):

```python
PRESET_TYPES: dict[str, frozenset[str]] = {
    "minimal": frozenset({"cas_grant", "cas_reconcile"}),
    "standard": frozenset(
        {"auth", "cas_grant", "cas_reconcile", "cas_decision", "credential_action", "openfga_rebac"}
    ),
    "verbose": frozenset(),
    "il2": frozenset({"auth", "cas_grant", "cas_decision", "credential_action"}),
    "il5": frozenset(),
    "soc2": frozenset({"auth", "cas_grant", "cas_decision", "credential_action", "agent_delegation"}),
}
```

Storage scan semantics (ai_platform_engineering/audit_service/storage.py:902-930): `_QueryMatches` counts every match (`total`) while a heap retains only the newest `limit` records; `result()` returns records sorted newest-first with `truncated = total > limit`. `LocalAuditStore` is date-partitioned NDJSON (`YYYY/MM/DD/audit-<ts>-<id>.ndjson[.gz]`); `S3AuditStore` writes Parquet under minute-partitioned prefixes.

## Autonomous agents (`autonomous_agents/`)
Standalone FastAPI service for scheduled and event-driven agent runs (ai_platform_engineering/autonomous_agents/README.md:1800-1819):

```
Tasks are managed through the CAIPE UI. Its authenticated server-side
`/api/autonomous` route forwards requests to this cluster-internal service,
which persists task definitions to MongoDB. MongoDB is required in the current
runtime.
```

Triggers: `cron` (`schedule` + optional IANA `timezone`), `interval` (`seconds`/`minutes`/`hours`), `webhook` (`POST /api/v1/hooks/{task_id}` with provider `github`/`jira`/`slack`/`pagerduty`, AND-of-conditions filters, JSON-only bodies) (ai_platform_engineering/autonomous_agents/README.md:1889-1950). Every task requires `dynamic_agent_id`; legacy `agent` and `llm_provider` fields are deprecated no-ops (ai_platform_engineering/autonomous_agents/README.md:1961-1981).

Execution identity (ai_platform_engineering/autonomous_agents/README.md:1844-1857): short-lived owner bearer via RFC 8693 `requested_subject` exchange plus `X-User-Context`; no user token stored on the task; one active execution per webhook task (process-local FIFO); single-replica deployment.

Key env flags (ai_platform_engineering/autonomous_agents/README.md:1985-2023; ai_platform_engineering/autonomous_agents/src/autonomous_agents/config.py:2140-2300):

| Variable | Default | Notes |
|---|---|---|
| `DYNAMIC_AGENTS_URL` | `None` | Required base URL, e.g. `http://dynamic-agents:8001` |
| `DYNAMIC_AGENTS_TIMEOUT_SECONDS` | `300` | Per streaming call timeout |
| `DYNAMIC_AGENTS_PREFLIGHT_TIMEOUT_SECONDS` | `10` | Preflight budget |
| `MINIMUM_SCHEDULE_INTERVAL_SECONDS` | `1800` | Cron/interval floor; webhooks exempt |
| `WEBHOOK_MAX_PAYLOAD_BYTES` | `1048576` | HTTP 413 above this |
| `WEBHOOK_MAX_PENDING_PER_TASK` / `_PER_OWNER` / `_GLOBAL` | `100` / `500` / `5000` | FIFO + byte-budget overload guards |
| `WEBHOOK_MAX_CONCURRENT_PER_OWNER` / `_GLOBAL` | `20` / `100` | Cross-task parallelism; same task serialized |
| `CREDENTIAL_KMS_CMK_ID` | `None` | Required for per-task HMAC secrets (envelope encryption) |
| `MONGODB_URI` / `MONGODB_DATABASE` | `None` | Required; collections `autonomous_runs`, `autonomous_tasks`, `trigger_instances` |
| `CHAT_HISTORY_PUBLISH_ENABLED` | `false` | Opt-in publish of cron/interval runs to UI chat collections |

## Dynamic agents (`dynamic_agents/`)
UI-configurable agent runtime (ai_platform_engineering/dynamic_agents/README.md:1289-1310): admin-managed agents with MCP tools, subagents, multi-LLM choice, `private`/`team`/`global` visibility, optional `fetch_url` with domain ACLs.

Visibility (ai_platform_engineering/dynamic_agents/README.md:1330-1336):

| Visibility | Who can see/use | Who can modify |
|------------|-----------------|----------------|
| `private` | Owner only | Owner, Admin |
| `team` | Team members | Owner, Admin |
| `global` | All users | Admin only |

Runtime config excerpt (ai_platform_engineering/dynamic_agents/src/dynamic_agents/config.py:14071-14200): `host="0.0.0.0"`, `port=8001`, `metrics_port=0` (same port unless overridden), Mongo `caipe` DB with `dynamic_agents` / `mcp_servers` collections, `checkpoint_collection="checkpoints_conversation"`, `gridfs_bucket_name="agent_files"`, `default_runtime_backend="store"`, `default_fs_ttl_seconds=21600`, `agent_runtime_ttl_seconds=60`, `agent_runtime_max_cache_size=20`, attachment backend `local` at `/var/lib/caipe-attachments` or `s3`, input guardrails `max_input_files=10`, `max_input_file_bytes=5MiB`, `max_input_turn_bytes=20MiB`, `invoke_persist_history=False` by default.

## Scheduler + cron-runner + MCP scheduler (`scheduler/`, `cron-runner/`, `mcp/scheduler/`)
`scheduler` is the CronJob registry + reconciler; `cron-runner` is the one-shot fire pod; `mcp/scheduler` is the agent-facing MCP wrapper (ai_platform_engineering/scheduler/README.md:186860-186880; ai_platform_engineering/cron-runner/README.md:11791-11800; ai_platform_engineering/mcp/scheduler/README.md:169206-169215).

Trust model (ai_platform_engineering/scheduler/README.md:186880-186895):

| Component | Can do | Cannot do |
|---|---|---|
| `dynamic-agents` | HTTP POST to scheduler-svc | Touch k8s API, mount secrets, choose image |
| `caipe-scheduler` | Create/delete `CronJob`s and delayed one-off `Job`s from hard-coded podTemplate | Run arbitrary containers (template baked) |
| `caipe-cron-runner` (per fire) | Read the scheduler service token; POST chat API | Talk to Mongo or k8s API |

Runner env (ai_platform_engineering/cron-runner/README.md:11820-11840): required `SCHEDULE_ID`, `SCHEDULER_INTERNAL_URL`, `SCHEDULER_SERVICE_TOKEN`, `CAIPE_API_URL`; optional `CAIPE_CHAT_PATH` (default `/api/v1/chat/invoke`), `ONE_OFF_RUN_ID`, `RETRY_NUM`/`RETRY_LIMIT`/`RETRY_REASON`, `ONE_OFF_METADATA_JSON`, `MESSAGE_TEMPLATE_OVERRIDE`, `HTTP_TIMEOUT` (default 300), `LOG_LEVEL`. The runner sends only `X-Scheduler-Token` + `X-Client-Source: caipe-cron-runner`, no `Authorization` bearer (ai_platform_engineering/cron-runner/caipe_cron_runner/runner.py:11876-12050).

Scheduler endpoints (ai_platform_engineering/scheduler/caipe_scheduler/app.py:186979-187354): `POST/GET /v1/schedules`, `GET/PATCH/DELETE /v1/schedules/{id}`, `POST/GET /v1/schedules/{id}/one-off-runs`, `POST /v1/schedules/{id}/runs`, `GET /v1/internal/schedules/{id}`, `POST /v1/admin/reconcile-cronjobs`, `GET /v1/settings`, `GET /healthz`; all but `/healthz` require `X-Scheduler-Token`, owner endpoints additionally require a caller bearer from which `owner_sub` is derived (ai_platform_engineering/scheduler/README.md:186895-186955; ai_platform_engineering/scheduler/caipe_scheduler/config.py:187424-187510).

MCP tools (ai_platform_engineering/mcp/scheduler/README.md:169206-169230): `create_schedule`, `list_schedules`, `get_schedule`, `update_schedule`, `pause_schedule`, `resume_schedule`, `restart_schedule`, `schedule_one_off`, `list_one_off_runs`, `delete_schedule`; env `SCHEDULER_URL`, `SCHEDULER_SERVICE_TOKEN`, `MCP_MODE=streamable-http`, `MCP_PORT=8000`.

## Skills middleware (`skills_middleware/`)
Merged catalog from filesystem/`SKILLS_DIR` + Mongo `agent_skills` + Mongo `hub_skills`, precedence `default > agent_skills > hub`, TTL in-memory cache (`SKILLS_CACHE_TTL=3600`, `HUB_CACHE_TTL=3600`) (ai_platform_engineering/skills_middleware/catalog.py:189997-190100).

```python
_skills_cache: list[dict[str, Any]] | None = None
_skills_cache_time: float = 0.0
SKILLS_CACHE_TTL = int(os.getenv("SKILLS_CACHE_TTL", "3600"))  # seconds (default 1 hour)
```

Hub skills are UI-crawled rows consumed transparently from Mongo (no GitHub/GitLab calls in the catalog), always `visibility="global"`, with per-skill `scan_status` gating (ai_platform_engineering/skills_middleware/catalog.py:190100-190400). Entitlement is union-of-visible: all `global`, `team` on `team_ids` intersection, `personal` on `owner_user_id == sub` (ai_platform_engineering/skills_middleware/entitlement.py:190400-190530).

## Shared runtime (`utils/`, `llm_wrapper/`)
`utils` holds `agui/` event types/emitters/encoders, `auth/` Keycloak/JWKS/audit/token-context helpers, prompt templates, tracing skill scrubber, MCP config, Mongo/OAuth/GitHub-App helpers (ai_platform_engineering/utils/README.md:192123-192160; ai_platform_engineering/utils/__init__.py:192160-192175).

`llm_wrapper` is the single shared source for building LangChain chat models (`providers.py`, `bedrock_family.py`, `build.py`), deliberately dependency-free and consumed via uv path dependency (ai_platform_engineering/llm_wrapper/README.md:97049-97188):

```toml
[tool.uv.sources]
llm-wrapper = { path = "../llm_wrapper", editable = true }
```

Provider strings (`aws-bedrock`, `azure-openai`, `anthropic-claude`, `google-gemini`, `gcp-vertexai`, `openai`, `groq`) are persisted in agent records and must not change; `openai-compatible` reaches LiteLLM/proxy gateways (ai_platform_engineering/llm_wrapper/README.md:97100-97188).

## Knowledge bases (`knowledge_bases/rag/`)
RAG server with FastAPI + Milvus (dense HNSW cosine + sparse BM25 hybrid) + Neo4j graph RAG (gated by `ENABLE_GRAPH_RAG`) + Redis metadata/job queue + LangChain chunking + FastMCP tools (`search`, `fetch`, graph exploration) (ai_platform_engineering/knowledge_bases/rag/server/ARCHITECTURE.md:86971-87100). Ingestion flow is `External Ingestor → POST /v1/ingest → DocumentProcessor → Vector DB + Graph DB` with 60,000-char chunk cap and per-chunk metadata (ai_platform_engineering/knowledge_bases/rag/server/ARCHITECTURE.md:87100-87200).

## Integrations (`integrations/slack_bot/`, `integrations/webex_bot/`)
Slack is a Bolt app routing mentions/DMs/commands and HITL/feedback/retry/escalation actions to dynamic agents over AG-UI SSE, with fail-closed authorization before every handler (ai_platform_engineering/integrations/slack_bot/README.md:32073-32110). Module split is explicit: `app.py` owns composition, `authorization.py` owns identity/RBAC, `channel_routing.py`/`personal_routing.py` own dispatch, `utils/ai.py` owns streaming orchestration (ai_platform_engineering/integrations/slack_bot/README.md:32110-32134). Webex follows the same agent-route pattern via `a2a_client.py`/`app.py`/`webex_responder.py` (ai_platform_engineering/integrations/webex_bot/app.py:54121-54490, truncated in chunk).

## MCP servers (`mcp/`, ~1600 files)
The chunk lists 1600 files under `mcp/` (including per-integration servers and `mcp/scheduler`, `mcp/netutils`); only the scheduler MCP README/server entrypoint above was read in full for this page. The remainder is out of scope for this page's citations.

## Truncation note
The chunk truncates long files instead of including them fully; claims above avoid those cut regions. Cut files encountered while drafting include: `audit_service/main.py`, `audit_service/storage.py`, `audit_service/test_audit_service.py`, `test_query_limits.py`, `autonomous_agents/README.md`, `autonomous_agents/config.py`, `main.py`, `models.py`, `routes/tasks.py`, `routes/webex.py`, `routes/webhooks.py`, `services/dynamic_agents_client.py`, `services/mongo.py`, `services/task_runner.py`, `services/webhook_adapters.py`, `services/webhook_runtime.py`, `dynamic_agents/ARCHITECTURE.md`, `dynamic_agents/README.md`, `dynamic_agents/models.py`, `routes/chat.py`, `services/agent_runtime.py`, `services/builtin_tools.py`, `services/mcp_client.py`, `services/middleware.py`, plus most `integrations/`, `knowledge_bases/`, and `mcp/` bodies.

**Covers:** `ai_platform_engineering/audit_service/` (config, models, queue_service, storage, verbosity, main); `ai_platform_engineering/autonomous_agents/` (README, config, main, routes, services); `ai_platform_engineering/dynamic_agents/` (README, config, log_config, main); `ai_platform_engineering/scheduler/` + `ai_platform_engineering/cron-runner/` + `ai_platform_engineering/mcp/scheduler/`; `ai_platform_engineering/skills_middleware/catalog.py` + `entitlement.py`; `ai_platform_engineering/utils/README.md`; `ai_platform_engineering/llm_wrapper/README.md`; `ai_platform_engineering/knowledge_bases/rag/server/ARCHITECTURE.md`; `ai_platform_engineering/integrations/slack_bot/README.md`
