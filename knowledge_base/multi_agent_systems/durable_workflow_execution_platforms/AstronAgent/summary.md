# Technical Analysis: iflytek/astron-agent

**Repository:** https://github.com/iflytek/astron-agent
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

The problem space is enterprise deployment of agent applications: connecting LLM reasoning to models, tools/MCP, knowledge retrieval, RPA execution across internal systems, and team governance without assembling separate orchestration, auth, and operations layers. The primary user is the enterprise platform team / internal tool builder that must ship production agent apps with high-availability deployment, access control, and auditability.

The repo addresses it as a full-stack Agentic Workflow development platform that integrates AI workflow orchestration, model management, AI and MCP tool integration, RPA automation, and team collaboration in one deployable system (`README.md` surface per `01-overview.md:30-31`). Its stated rationale is stability from the iFLYTEK Astron Agent Platform core, native intelligent RPA for cross-system integration, compatibility with multiple models/tools plus custom extensions, and Apache 2.0 licensing with no commercial restriction (`01-overview.md:36-39`). Capabilities claimed are full-stack development/build/optimize/manage with one-click deployment, controllable RPA execution closing the loop "from decision to action", plug-and-play iFLYTEK Open Platform tools, and API-to-on-premises-MaaS model access (`01-overview.md:44-47`). Delivery is Docker Compose for quick start versus Helm for Kubernetes, plus a hosted alternative at `https://agent.xfyun.cn` (`01-overview.md:91-146`, `01-overview.md:157`).

## 2. High-Level Architecture

```
User / external app
  │  HTTP + SSE (console frontend :1881 / gateway :80)
  ▼
console/frontend (React 18 + Vite) ──► console/backend/hub :8080 (Spring Boot, OAuth2 resource server, MyBatis Plus, Flyway)
  │                                      │ console/backend/toolkit (models, knowledge, tools, workflows, databases)
  │                                      ▼
  │                              core/* microservices (FastAPI + Go/Gin)
  │                               ├─► core/workflow :7880 (DSL engine)
  │                               ├─► core/agent :8700/17870 (ReAct runner)
  │                               ├─► core/knowledge :20010 (RAG strategies)
  │                               ├─► core/memory/database :7990 (SQL gateway)
  │                               ├─► core/plugin/{link :18888, aitools :18668, rpa :17198}
  │                               └─► core/tenant :5052 (Go, /v2/app)
  ▼
Middleware: MySQL 8.4 / Postgres 14 / Redis 7 / MinIO(S3) / Kafka / Casdoor :8000
  │  OTLP/HTTP traces ► Langfuse v4 (gated) / Logstash ► Elasticsearch
```

Data flow:

1. Operator authors agents, workflows, models, plugins, knowledge, and spaces in `console/frontend` (lazy page tree under `Layout`, booted by `app.tsx` loading user info, last-visit space, and enterprise lists before `RouterProvider` in `console/frontend/src/router/index.tsx:30-60`, `console/frontend/src/app.tsx:12-30`); external consumers instead call the public gateway workflow API and never `core-workflow:7880` or internal auth paths directly (`docs/guide/integration.md:5-6,34-35,298-306`).
2. `console/backend/hub` enforces management-plane concerns: Casdoor/OAuth2 JWT via `JwtClaimsFilter` (`console/backend/commons/src/main/java/com/iflytek/astron/console/commons/config/JwtClaimsFilter.java:50-91`), `SpacePreAuth`/`EnterprisePreAuth` membership and role checks (`.../annotation/space/SpacePreAuth.java:18-30`), and Redisson annotation-driven rate limiting (`.../aspect/RateLimitAspect.java:76-120`); management writes land in `astron_console` while workflow runtime uses the separate `workflow` database (`faq/features.md:92`).
3. Execution fans out over HTTP/REST from console backend to core services, with event-driven communication between core services over Kafka (`AGENTS.md:607-609`); ingress only exposes `/`, `/workflow/v1/chat/completions`, `/workflow/v1/resume`, and `/console-api/...`, with internal auth redirects and deny-routed paths fail-closed (`docker/astronAgent/nginx/nginx.conf:80-130`, `helm/astron-agent/templates/ingress.yaml:3678-3887`).
4. The workflow engine parses and schedules versioned DSL graphs (`core/workflow/engine/dsl_engine.py:1-8`, `core/workflow/engine/node.py:1-25`); agent turns run a ReAct loop (`Thought → Action → Action Input → Observation → Final Answer`) via `CotRunner` under `WorkflowAgentRunner` (`core/agent/engine/nodes/cot/cot_prompt.py:1-40`, `core/agent/service/runner/workflow_agent_runner.py:24-50`), streaming SSE frames `data: ...` / `data: [DONE]` (`core/agent/api/v1/base_api.py:241-261`).
5. Retrieval, tools, and side effects resolve through the knowledge RAG strategies (`core/knowledge/service/rag_strategy_factory.py:30-36`), the SQL gateway (`core/memory/database/api/router.py:14-25`), HTTP/MCP tool services (`core/plugin/link/api/router.py:24-36`), AI capability services (`core/plugin/aitools`), and RPA task execution (`core/plugin/rpa`), with artifacts in MinIO/S3 and traces/metrics in OTLP/Langfuse/Elasticsearch when enabled.
6. Persistent state lives in MySQL (`astron_console`, `workflow`, `agent`, tenant `tb_app`/`tb_auth`, link `tools_schema`), Postgres (`sparkdb_manager.database_meta`/`schema_meta`), Redis (rate limits, sessions, `platform_account:*`, workflow event keys in `.../constant/RedisKeyConstant.java:1-13`), MinIO buckets (`workflow`, console artifacts), and Casdoor MySQL; secrets are generated into named volumes/Secrets (`workflow_internal_secrets`, `tenant_bootstrap_secrets`) rather than inline env (`docker/astronAgent/docker-compose.yaml:9-42`, `helm/astron-agent/templates/secrets.yaml:3896-3920`).

## 3. The Workflow DSL Graph

The central concept is the versioned agentic workflow: a DSL graph with `flowMeta` (name, description, category, `dslVersion: v1`) and `flowData` (`nodes`, `edges`), exported as `workflow.yml` and imported through the console or community gallery (`examples/README.md:29-33`, `examples/TEMPLATE/workflow.yml:1-20`).

Representation: single-document 2-space YAML, `advancedConfig` as JSON-encoded string, quoted `{{var}}` references, execution type derived from node `id` `::` prefix (e.g. `spark-llm::<UUID>`), `ref` vs `literal` bindings, `sourceHandle` as case/intent ID (`docs/skills/astron-workflow-dsl/SKILL.md:7-35,39-80`). Shipped examples confirm the shape: all `flowMeta` blocks set `dslVersion: v1` (`examples/ai-radio-podcast/workflow.yml:7`, `examples/english-essay-corrector/workflow.yml:8`, `examples/history-knowledge-qa/workflow.yml:8`); the essay corrector is a minimal 3-node `node-start → spark-llm → node-end` chain (`examples/english-essay-corrector/workflow.yml:10-45,184-203`).

Named kinds/types with file:line:

- Node types dispatched by the engine: `agent` (`core/workflow/engine/nodes/agent/agent_node.py`), `llm` (`core/workflow/engine/nodes/llm/spark_llm_node.py`), `code` (`core/workflow/engine/nodes/code/code_node.py` with `executor/e2b|ifly|langchain|local`), `decision`, `if_else`, `loop` + `iteration`, `knowledge` + `knowledge_pro`, `params_extractor` (`core/workflow/engine/nodes/params_extractor/pe_node.py`), `pgsql`, `plugin_tool` (`core/workflow/engine/nodes/plugin_tool/plugin_node.py`), `mcp` (`core/workflow/engine/nodes/mcp/mcp_node.py`), `rpa` (`core/workflow/engine/nodes/rpa/rpa_node.py`), `flow`, `message`, `text_joiner`, `variable_aggregation`, `global_variables`, `memory/{add,search}`, `question_answer`, `start`, `end` (engine node inventory per `05-core.md:127`).
- Gallery `category` union: `productivity | creative | learning | entertainment | health | finance | other` (`examples/README.md:42`, `examples/scripts/lint.mjs:21-32`).
- RAG backend union: `RAGType` enum `AIUI_RAG2="AIUI-RAG2"`, `CBG_RAG`, `SparkDesk_RAG`, `RagFlow_RAG="Ragflow-RAG"` (`core/knowledge/domain/entity/chunk_dto.py:30-60`) mapped in `RAGStrategyFactory._strategies` (`core/knowledge/service/rag_strategy_factory.py:30-36`).
- Agent plugin inputs: `tools`, `mcp_server_ids`/`mcp_server_urls`, `workflow_ids`, `knowledge`, `skills` (`core/agent/api/schemas/workflow_agent_inputs.py:65-73`); skill-derived tools emit `read_skill_{skill_id}` plus `run_skill_*` (`core/agent/service/plugin/skill.py:20-45`, `faq/features.md:354`).

Key queries: import validation is a lint over frontmatter and DSL text — `fm.id === directory name`, `category ∈ CATEGORIES`, `workflow.yml` matches `/flowData|flowMeta/`, no `SECRET_PATTERNS` hit (`examples/scripts/lint.mjs:74-119`); runtime flow APIs are `GET /workflow/list`, `POST /workflow/build`, `POST /workflow/publish`, `POST /workflow/node/debug/{nodeId}`, `POST /workflow/code/run` (`console/frontend/src/services/flow.ts:15-70`).

Verbatim snippet:

```python
_strategies: Dict[str, Type[RAGStrategy]] = {
    "AIUI-RAG2": AIUIRAGStrategy,
    "SparkDesk-RAG": SparkDeskRAGStrategy,
    "CBG-RAG": CBGRAGStrategy,
    "Ragflow-RAG": RagflowRAGStrategy,
}
```
(`core/knowledge/service/rag_strategy_factory.py:30-36`)

## 4. LLM / External Service Integration

Providers: flexible model access from rapid API-based access to on-premises MaaS clusters (`01-overview.md:44-47`); concrete integrations observed are iFLYTEK Spark/MaaS endpoints (e.g. essay corrector `url: https://maas-api.cn-huabei-1.xf-yun.com/v1/chat/completions`, `domain: xminimaxm2` in `examples/english-essay-corrector/workflow.yml:141-179`; history QA `url: wss://spark-api.xf-yun.com/v1/x1` in `examples/history-knowledge-qa/workflow.yml:144-175`), any OpenAI-compatible third-party model added via Model Management where `model` must be the real upstream name (`faq/models.md:74`, `faq/models.md:8`), local models subject to a `NETWORK_SEGMENT_BLACK_LIST` in `config_info` (`faq/models.md:14`), and provider adapters under `core/workflow/infra/providers/llm/` for `openai/`, `anthropic/`, `google/`, `iflytek_spark/` via `chat_ai_factory.py` (`05-core.md:128`).

Required vs optional calls: model calls are required at workflow/agent execution (LLM/agent nodes, `CotRunner` loop); optional calls include knowledge chunk query (`CHUNK_QUERY_URL=http://127.0.0.1:30007/knowledge/v1/chunk/query` in `core/agent/config.env:114-115`), tool/MCP listing and invocation (`LIST_MCP_PLUGIN_URL`/`RUN_MCP_PLUGIN_URL` in `core/agent/config.env:118-120`), link/tool fetch (`GET_LINK_URL`/`RUN_LINK_URL` in `core/agent/config.env:103-106`), workflow fetch/SSE (`GET_WORKFLOWS_URL`/`WORKFLOW_SSE_BASE_URL` in `core/agent/config.env:109-111`), iFLYTEK image/OCR/TTS gated by platform app permissions (`faq/models.md:37`), virtual-human service at `https://virtual-man.xfyun.cn/` (`faq/features.md:25`), and content audit via iFLYTEK audit service only when `AUDIT_ENABLE` is set (default `AUDIT_ENABLE=0`, media audit unimplemented per `docs/CONTENT_SAFETY.md:39-60`).

Env vars: `PLATFORM_APP_ID`, `PLATFORM_API_KEY`, `PLATFORM_API_SECRET` (image/OCR plugins, `faq/models.md:37`); `XINGHUO_DATASET_ID` (Spark RAG tool, `faq/models.md:42`); `DEFAULT_LLM_TIMEOUT=90`, `DEFAULT_LLM_MAX_TOKEN=8000` (`core/agent/config.env:150-151`); `CODE_EXEC_TYPE=langchain`, `CODE_EXEC_TIMEOUT_SEC=10` (`docker/astronAgent/config/workflow/config.env:6-10`); Langfuse/OTLP `LANGFUSE_ENABLED=false`, `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `LANGFUSE_HOST=https://cloud.langfuse.com`, `LANGFUSE_CAPTURE_INPUT_OUTPUT=false`, `LANGFUSE_MAX_ATTRIBUTE_LENGTH=8192`, `LANGFUSE_ENVIRONMENT=default`, `ASTRON_TRACE_CONTEXT_SECRET` (`docs/guide/observability.md:14-80`, `07-docs.md:91-100`); `UPLOAD_NODE_TRACE=true`, `UPLOAD_METRICS=true` (`core/agent/config.env:142-143`).

## 5. The Publish-as-API Execution Pipeline

Primary workflow is console authoring → publish → gateway execution as an API, consumed over REST/SSE by external apps.

1. Create and debug in console: frontend flow services wrap `listFlows GET /workflow/list` and `createFlowAPI POST /workflow` (`console/frontend/src/services/flow.ts:15-70` at `flow.ts:15-70`); node-level debugging uses `debugWorkflowNode POST /workflow/node/debug/{nodeId}` (`console/frontend/src/services/flow.ts:15-70`); chat debugging during authoring uses drawer `chat-debugger` and trace panel (`frontend/src/components/workflow` drawer inventory per `04-console.md:107`).
2. Validate publish eligibility: `checkWorkflowExecutionEligibility GET /workflow/execution-eligibility?flowId=` (`console/frontend/src/services/flow.ts:15-70`); `isCanPublish GET /workflow/can-publish?id=` (`console/frontend/src/services/flow.ts:15-70`); code nodes can be dry-run via `codeRun POST /workflow/code/run` (`console/frontend/src/services/flow.ts:15-70`).
3. Publish and expose as API: `publishFlowAPI POST /workflow/publish` (`console/frontend/src/services/flow.ts:15-70`); console flow is Create/debug → Publish → Publish as API → application → copy Service URL, Flow ID, API Key, API Secret with the secret kept server-side (`docs/guide/integration.md:36-48`).
4. Invoke over gateway: external apps call `POST <ASTRON_BASE_URL>/workflow/v1/chat/completions` with `Authorization: Bearer <application-key>:<application-secret>`, required `flow_id` and `parameters` (start-node keys), optional `uid` (≤40 chars), `stream` (default `true`), `chat_id` (≤128 chars), `history`, `ext`, `version` (`docs/guide/integration.md:50-77`); minimal body is `{ "flow_id": "<FLOW_ID>", "uid": "user-123", "stream": true, "parameters": { "query": "..." } }` (`docs/guide/integration.md:65-77`); a wrong `flow_id`/credential yields `Failed to get application` (`faq/troubleshooting.md:56`).
5. Stream and resume: SSE `text/event-stream` with `data:` JSON frames, `choices[0].delta.content` accumulation, `finish_reason` in `stop`/`interrupt`/`ping` (`docs/guide/integration.md:224-285`); agent streams use `ClosingStreamingResponse(generate(), media_type="text/event-stream")` for `POST /agent/v1/custom/chat/completions` (`core/agent/api/v1/workflow_agent.py:236-249`, `core/agent/api/v1/workflow_agent.py:307-311`); chunk framing is `data: {chunk.model_dump_json()}\n\n` plus terminal `data: [DONE]\n\n` (`core/agent/api/v1/base_api.py:241-261`); interrupted runs resume via `POST <ASTRON_BASE_URL>/workflow/v1/resume` with `event_data.event_id` and `{"event_id","event_type":"resume","content"}` (`docs/guide/integration.md:263-285`); nginx disables buffering and holds SSE for 1800s (`docker/astronAgent/nginx/nginx.conf:80-130`, `helm/astron-agent/templates/ingress.yaml:3693-3699`).
6. Observe and share: workflow Trace logs expose call chains when Kafka/Logstash/Elasticsearch path is enabled (`faq/features.md:99`); OTLP traces export to Langfuse v4 only when `LANGFUSE_ENABLED` with project keys and shared `ASTRON_TRACE_CONTEXT_SECRET` (`docs/guide/observability.md:93-142`); import/export moves DSLs as `workflow.yml` (`flowMeta`/`flowData`) via export menu and `导入工作流` on the creation page, limited to `yml`/`yaml` ≤ 20M (`faq/features.md:337`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `core/workflow/engine/dsl_engine.py` | 1-8 (header; body truncated) | Distributed async DSL execution engine with retries and per-node strategies |
| `core/workflow/engine/node.py` | 1-25 (header; body truncated) | Node dispatch over `Chains`, `VariablePool`, run-status/result types |
| `core/agent/api/v1/workflow_agent.py` | 236-249, 307-311 | `POST /agent/v1/custom/chat/completions` SSE entrypoint |
| `core/agent/api/v1/base_api.py` | 59-61, 241-261 | Abstract `CompletionBase.build_runner` + stream-to-`[DONE]` framing |
| `core/agent/engine/nodes/cot/cot_prompt.py` | 1-40 | `COT_SYSTEM_TEMPLATE` ReAct loop definition |
| `core/agent/service/runner/workflow_agent_runner.py` | 24-50 | `WorkflowAgentRunner` yielding knowledge metadata then runner messages |
| `core/knowledge/service/rag_strategy_factory.py` | 30-36 | Backend map `AIUI-RAG2`/`SparkDesk-RAG`/`CBG-RAG`/`Ragflow-RAG` |
| `core/memory/database/api/router.py` | 14-25 | `/xingchen-db/v1` router mounting create/DDL/DML/drop/describe |
| `core/plugin/link/api/router.py` | 24-36 | `/api/v1` router for management, execution, MCP, extension |
| `core/tenant/internal/handler/router.go` | 30-55 | Go `/v2/app` + `/v2/app/key` routes behind `X-Tenant-Internal-Key` |
| `console/backend/hub/src/main/resources/application.yml` | 1-120 | Hub port 8080, MySQL/Redis/OAuth2/Flyway, secret-file imports |
| `console/frontend/src/services/flow.ts` | 15-70 | Flow CRUD/build/publish/debug/code-run API client |
| `console/frontend/src/services/chat.ts` | 15-120 | Chat-list/history/stop/share/S3-presign API client |
| `docker/astronAgent/docker-compose.yaml` | 9-172 (partly truncated) | Infra services plus `internal-credentials-init` and credential-check bootstraps |
| `docker/astronAgent/nginx/nginx.conf` | 80-130 | Public gateway: internal auth, SSE timeouts, fail-closed deny paths |
| `helm/astron-agent/values.yaml` | 4385-4823 (partly truncated) | Global registry/version/host, infra sizes, service ports, Langfuse flag |
| `helm/astron-agent/templates/ingress.yaml` | 3678-3887 | Four ingress routes with auth-url SSE protection and deny service |
| `docs/guide/integration.md` | 5-306 (tail truncated) | Public gateway contract, publish flow, streaming/resume, boundaries |
| `examples/scripts/lint.mjs` | 1-125 | Dependency-free gallery lint: frontmatter, category, DSL, secret scan |
| `makefiles/core/workflows.mk` | 10-170 | `smart_*` dispatch for check/test/build/clean/setup/push/ci/status |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `react` | `18.2.0` | Console frontend UI framework |
| `typescript` | `5.9.2` | Frontend + type checking (`tsc --noEmit`) |
| `vite` | `5.4.0` | Frontend dev server and build |
| `antd` | `5.19.1` | Ant Design component library |
| `tailwindcss` | `3.3.5` | Utility CSS |
| `recoil` | `0.7.7` | Frontend state |
| `zustand` | `5.0.3` | Chat/store state (`chat-store`) |
| `react-router-dom` | `6.22.3` | `createBrowserRouter` page tree |
| `reactflow` | `^11.11.3` | Workflow canvas |
| `monaco-editor` | `0.52.0` | Code editing in workflow nodes |
| `vitepress` | `^1.6.4` | Docs site build (`docs:dev`/`docs:build`/`docs:preview`) |
| `black` | `==24.4.2` | Python format check |
| `isort` | `==5.13.2` | Python import sorting (`--profile black`) |
| `flake8` | `==7.0.0` | Python lint (`--max-complexity 10`) |
| `mypy` | `==1.18.2` | Python typing (`disallow-untyped-defs` et al.) |
| `pylint` | `==3.1.0` | Python lint (`--fail-under=8.0`, max-args/locals/returns/branches/statements) |
| `types-requests` | `>=2.32.4.20250913` | Typing stub for requests |
| `python` (image) | `python:3.11-slim` | Agent container base (`core/agent/Dockerfile:1-20`) |
| `golangci-lint` | `v2.5.0` | Go lint (install script) |
| `staticcheck` | `2025.1.1` | Go static analysis |
| `postgres` | `postgres:14` | Bundled relational store |
| `mysql` | `mysql:8.4.6` | Compose infra DB (chart uses `mysql:8.4`; ragflow base `mysql:8.0.39`) |
| `redis` | `redis:7` | Cache/sessions/rate limits (ragflow uses `valkey/valkey:8`) |
| `casbin/casdoor` | `v2.67.0` | Auth service image (Compose and chart) |
| `busybox` | `busybox:1.35` | One-shot `internal-credentials-init` image |
| `infiniflow/ragflow` | `v0.20.5-slim` | Vendored RAGFlow server image (`RAGFLOW_IMAGE`) |
| `arigaio/atlas` | `latest` | RPA MySQL schema apply |
| `pre-commit-hooks` | `v4.5.0` | `check-yaml`/`check-json`/large-file/merge-conflict hooks |
| `psf/black` | `24.4.2` | Pre-commit black hook |
| `node` / `python` (pre-commit) | `20.0.0` / `python3.11` | `default_language_version` for hooks |

## 8. CLI / Usage Surface

Entry points: Docker Compose (`docker/astronAgent/docker-compose-with-auth.yaml`, `-with-auth-rpa` variant), Helm chart (`helm/astron-agent`), docs site (`docs/package.json`), frontend (`console/frontend/package.json`), Make smart workflows (`makefiles/core/workflows.mk`), gallery lint (`examples/scripts/lint.mjs`), contract/tenant verification scripts.

| Command | Purpose |
|---|---|
| `cp .env.example .env` in `docker/astronAgent` | Create central env from template (`.env.example:1`) |
| `docker compose -f docker-compose-with-auth.yaml up -d` | Recommended quick-start deploy (`01-overview.md:121`) |
| `docker compose -f docker-compose-with-auth-rpa.yaml up -d` | Deploy with RPA sub-stack (`docker-compose-with-auth-rpa.yaml:6-29`) |
| `helm install astron-agent . -n astron-agent --create-namespace` | Kubernetes install (`helm/README.md:55-58`) |
| `helm template astron-agent <chart> --namespace astron-agent` | Render-only verification used by tenant bootstrap test |
| `npm run docs:dev` / `docs:build` / `docs:preview` in `docs/` | Docs dev/build/preview (`docs/package.json:3-9`) |
| `npm run dev` / `test:unit` / `build` / `lint` / `type-check` / `quality` in `console/frontend` | Vite dev, node tests, per-mode builds, prettier/eslint/tsc gates (`console/frontend/package.json:5-30`) |
| `make dev-setup` / `make format` / `make check` / `make test` / `make build` | LocalCI aggregates (`docs/CONTRIBUTING.md:148-160`, `makefiles/common.mk:25-52`) |
| `make new-feature` / `make safe-push` | Branch + checked push flow (`branch-commit-standards.md:1107-1121`) |
| `node examples/scripts/lint.mjs` | Gallery lint on PRs touching `examples/**` (`examples-lint.yml:3527-3549`) |
| `python docker/astronAgent/scripts/verify_security_contract.py` | Compose security-contract gate (`build-push.yml:2577-2612`) |
| `python helm/astron-agent/tests/verify_tenant_bootstrap.py` | Render-only tenant/secret/ingress assertions |
| `docker compose logs -f [<service>]` | First-line diagnostics (e.g. `astron-agent-console-hub`, `nginx`) (`faq/setup.md:14`) |

Env-var and config tables:

| Variable | Default | Purpose |
|---|---|---|
| `ASTRON_AGENT_VERSION` | `latest` | Image tag (pin e.g. `v1.0.0` for prod) (`faq/setup.md:52`) |
| `HOST_BASE_ADDRESS` | unset (required) | Public IP/domain; drives Casdoor origin/callback and frontend config |
| `CONSOLE_CASDOOR_URL` / `ID` / `APP` / `ORG` | manual (required) | Console↔Casdoor binding (`docs/CONFIGURATION.md:8-35`) |
| `EXPOSE_NGINX_PORT` | `80` | Public gateway port (`faq/setup.md:47`) |
| `CASDOOR_PORT` / `CORE_TENANT_PORT` / `CORE_DATABASE_PORT` / `CORE_RPA_PORT` / `CORE_LINK_PORT` / `CORE_AITOOLS_PORT` / `CORE_AGENT_PORT` / `CORE_KNOWLEDGE_PORT` / `CORE_WORKFLOW_PORT` | `8000` / `5052` / `7990` / `17198` / `18888` / `18668` / `17870` / `20010` / `7880` | Service ports (`.env.example:125-135`) |
| `MYSQL_URL` / `MYSQL_USER` / `MYSQL_PASSWORD` | `jdbc:mysql://db:3306/astron_console?...` / `astron` / `astron-dev-env-db` | Hub datasource |
| `REDIS_HOST` / `REDIS_PORT` / `REDIS_DATABASE_CONSOLE` | `redis` / `6379` / `0` | Hub Redis/Lettuce |
| `OAUTH2_ISSUER_URI` / `OAUTH2_AUDIENCE` | `http://auth-server:8000` / `your-oauth2-client-id` | JWT resource server |
| `WORKFLOW_INTERNAL_API_KEY` / `TENANT_KEY` / `TENANT_SECRET` | generated (32-128 / 32-50 chars) | Internal auth; never inline for agent/workflow/hub consumers |
| `OSS_TYPE` / `OSS_ENDPOINT` / `OSS_BUCKET_NAME` | `s3` / `http://minio:${EXPOSE_MINIO_PORT}` / `workflow` | Object storage |
| `DOC_ENGINE` / `COMPOSE_PROFILES` | `elasticsearch` | RAGFlow doc-engine profile selector (`.env:6-13`) |
| `global.hostBaseAddress` / `global.astronAgentVersion` / `ingress.hosts` | `http://astron-agent.example.com` / `latest` | Chart-level host, tag, ingress hosts |
| `minio.enabled` / `minio.auth.existingSecret` | `true` / `""` | Bundled vs external S3 switch |

## 9. Extensibility Points

- New workflow node type: add executor under `core/workflow/engine/nodes/` (e.g. beside `llm/spark_llm_node.py`, `code/code_node.py`, `mcp/mcp_node.py`, `rpa/rpa_node.py`) and wire dispatch in `core/workflow/engine/node.py:1-25` plus `dsl_engine.py:1-8` strategies; frontend needs matching node/drawer/store entries under `console/frontend/src/components/workflow` (agent, llm, if-else, loop, database, question-answer pattern per `04-console.md:107`). Custom atomic components currently also require manual DB atom-tree updates (`faq/features.md:58`).
- New agent tool/plugin: implement `BasePlugin(name, description, schema_template, typ, run)` in `core/agent/service/plugin/base.py:15-22`; HTTP tools via `core/plugin/link/service/community/tools/http/{management_server,execution_server}.py`, MCP via `core/plugin/link/service/community/tools/mcp/{mcp_server,mcp_transport}.py`, AI capabilities under `core/plugin/aitools/service/` (`ise`/`ocr_llm`/`image_understanding`/`smart_tts`/`translation`), enterprise extensions in `core/plugin/link/service/enterprise/extension.py`.
- New RAG backend: subclass `RAGStrategy` (`query`/`split`/`chunks_save`/`chunks_update` in `core/knowledge/service/rag_strategy.py:18-40`) and register in `_strategies` in `core/knowledge/service/rag_strategy_factory.py:30-36` with a matching `RAGType` in `core/knowledge/domain/entity/chunk_dto.py:30-60`; backends live in `core/knowledge/infra/{aiui,desk,ragflow,xinghuo}/`.
- New LLM provider: add adapter under `core/workflow/infra/providers/llm/{openai,anthropic,google,iflytek_spark}/` and route via `chat_ai_factory.py`; agent-side model construction is in `core/agent/service/builder/workflow_agent_builder.py:24-50` from `model_config_inputs.domain/api/provider/api_key`.
- New management API / permission: add controller/service in `console/backend/hub` or `toolkit`, annotate with `SpacePreAuth(key, requireSpaceId)` / `EnterprisePreAuth(key)` (`.../annotation/space/SpacePreAuth.java:18-30`); keys must exist in `agent_space_permission`/`agent_enterprise_permission` or `PermissionValidator` fails (`.../aspect/space/PermissionValidator.java:37-60`).
- New gallery example: copy `examples/TEMPLATE/`, replace `workflow.yml`, fill frontmatter (`id` matching directory, `category`, 3-5 `features`), scrub secrets to `YOUR_*`, pass `examples/scripts/lint.mjs:74-119`, open PR with `git commit -s -m "examples: add <id>"` (`examples/README.md:59-69`).
- New deployment target: extend Compose via additional `include` files and `env_file` layering (pattern in `docker-compose-with-auth-rpa.yaml:6-29`) or chart values/templates under `helm/astron-agent/{values.yaml,templates/,files/}`; keep object-storage credentials out of `config/workflow/config.env:106-115` pattern and preserve `*_FILE` mounts checked by `verify_security_contract.py:27-80`.

## 10. Limitations and Gotchas

- **Helm is not production-ready in the documented quick start.** The README path marks Helm as under development (`🚧 Note: Helm charts are currently under development` in `01-overview.md:141`) while Docker Compose is the recommended path; the chart exists with ingress/secret machinery but should be treated as evolving.
- **`localhost`/`127.0.0.1` do not reach host services from containers.** Agent-called local services must use LAN IP or `host.docker.internal`, and private-range blocks may require clearing `config_info` rows where `category = 'NETWORK_SEGMENT_BLACK_LIST'` (`faq/models.md:27`, `faq/models.md:14`).
- **Knowledge sync is one-way and RAGFlow does not support Spark models.** Agent upload → RAGFlow only; files added directly in RAGFlow must be linked on the Agent side (`faq/features.md:22`); RAGFlow rejects Spark embeddings/models, so skip RAGFlow or use other embeddings (`faq/models.md:67`).
- **Schema drift surfaces as `Unknown column` / Flyway validation failures.** Backend logs showing `Unknown column 'module_id'` require manual `ALTER` (e.g. `alter table c_param add column module_id ...` in `faq/features.md:10`); `Validate failed: Migrations have failed validation` needs `docker compose down -v` in test or manual `flyway_schema_history` repair in production (`faq/troubleshooting.md:15`); missing fields after update need `git pull` then `docker compose up -d atlas` (`faq/troubleshooting.md:53`).
- **Casdoor login is address-sensitive and destructive resets lose data.** `origin` and `redirect_uri` must match the browser address with the Application callback checked on port 8000 (`faq/config.md:5`); changing port 80 without updating the Casdoor callback breaks login (`faq/setup.md:47`); `docker compose down -v` resets all data (`faq/setup.md:21`), and `initDataNewOnly` in `casdoor/conf/app.conf` must stay `true` or Casdoor reinitializes and user IDs change (`faq/setup.md:64`).
- **Several documented behaviors are truncated in evidence, not verified.** The chunker cut bodies for `dsl_engine.py`, `node.py`, most node implementations, `BotServiceImpl`/`BotChatServiceImpl`, `ToolBoxService`, `WorkflowExportService`, large migrations, and frontend heavies; architecture claims above use only visible headers/interfaces (`04-console.md:120-121`, `05-core.md:140-141`).

## 11. How It Compares to Alternatives

- **RAGFlow (`infiniflow/ragflow:v0.20.5-slim`, vendored in `docker/ragflow/`)**: a document-centric RAG engine with Elasticsearch/Infinity/OpenSearch profiles (`docker/ragflow/.env:6-13`, `docker-compose-base.yml:3-40`); Astron treats it as a pluggable knowledge backend behind `RAGStrategyFactory`, not the orchestration layer.
- **Dify**: open-source LLMOps app builder with managed hosting emphasis; Astron overlaps on workflow/model/tool composition but differentiates with self-hosted Compose/Helm planes, Casdoor team/enterprise spaces, and native RPA execution rather than primarily prompt-app management.
- **Langflow**: flow-canvas builder tightly coupled to LangChain components; Astron covers a similar canvas (`reactflow ^11.11.3`) but ships the surrounding production surface (console hub/toolkit, tenant/RPA/link/aitools services, gateway auth, Flyway migrations, OTLP/Langfuse observability) instead of a single flow runtime.
- **Flowise**: node-based LLM-flow tool with chatflow deployment; Astron instead centers the publish-as-API gateway (`POST <BASE>/workflow/v1/chat/completions` + resume), versioned DSL gallery with lint, and enterprise governance (space/enterprise roles, reward/CI automation, Helm ingress deny-routing).

Positioning: Astron-agent is the self-hosted, enterprise-governed option — workflow DSL plus agent runtime plus RPA/MCP/tools plus team auth and deployment machinery — where RAGFlow is its replaceable retrieval backend and Dify/Langflow/Flowise are lighter, less operations-heavy flow builders.

## Appendix: Selected Code Snippets

1. Agent router mounting (`core/agent/api/router.py:13-17`):

```python
router_v1 = APIRouter(
    prefix="/agent/v1",
)
router_v1.include_router(workflow_agent_router)
router_v1.include_router(skill_sandbox_router)
```

2. Database gateway router (`core/memory/database/api/router.py:14-25`):

```python
router = APIRouter(prefix="/xingchen-db/v1")
router.include_router(create_db_router)
router.include_router(exec_ddl_router)
router.include_router(exec_dml_router)
router.include_router(drop_db_router)
router.include_router(modify_db_description_router)
```

3. RPA router (`core/plugin/rpa/api/router.py:12-18`):

```python
router = APIRouter(prefix="/rpa/v1")
router.include_router(execution_router)
router.include_router(health_router)
```

4. Gallery lint contract (`examples/scripts/lint.mjs:21-42`):

```js
const SKIP = new Set(["TEMPLATE", "scripts"]);
const REQUIRED = ["id", "title", "description", "category", "features", "author", "dslVersion"];
const CATEGORIES = new Set(["productivity","creative","learning","entertainment","health","finance","other"]);
```
Secret patterns rejecting live credentials but allowing `YOUR_*` placeholders (`examples/scripts/lint.mjs:34-42`):

```js
/^\s*apiKey:\s*(?!YOUR_)[A-Za-z0-9]{8,}/m,
/^\s*apiSecret:\s*(?!YOUR_)[A-Za-z0-9+/=]{8,}/m,
/^\s*appId:\s*(?!YOUR_)[A-Za-z0-9]{6,}/m,
/\bsk-[A-Za-z0-9]{16,}\b/,
/\bAKIA[0-9A-Z]{16}\b/,
/\bBearer\s+[A-Za-z0-9._-]{16,}\b/
```
