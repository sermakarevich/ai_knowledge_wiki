[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Core
**In one sentence:** `core/` is the backend monorepo of Astron Agent — FastAPI agent/workflow/knowledge/memory/plugin services plus a Go tenant service — sharing `core/common` for health, observability, caching, DB, Kafka and settings.
## Key points
- The Agent service exposes `POST /agent/v1/custom/chat/completions` as an SSE stream (`text/event-stream`, frames `data: ...` / `data: [DONE]`) built by `CustomChatCompletion` via `WorkflowAgentRunnerBuilder` (`core/agent/api/v1/workflow_agent.py:236-249`, `core/agent/api/v1/workflow_agent.py:307-311`, `core/agent/api/v1/base_api.py:241-261`).
- Every agent turn is validated by `BaseInputs` (`uid`, `messages`, `stream`, `meta_data` with `caller/caller_sid/workflow_id/run_id/node_id`), enforcing alternating user/assistant roles ending in a user message (`core/agent/api/schemas/base_inputs.py:10-24`).
- The reasoning loop is a ReAct cycle (`Thought → Action → Action Input → Observation → Final Answer`) driven by `COT_SYSTEM_TEMPLATE` with `{now}`, `{instruct}`, `{knowledge}`, `{tool_names}` slots and executed by `CotRunner` under `WorkflowAgentRunner` (`core/agent/engine/nodes/cot/cot_prompt.py:1-40`, `core/agent/service/runner/workflow_agent_runner.py:24-50`).
- Tools reach the agent as `BasePlugin` (`name`, `description`, `schema_template`, `typ`, `run`) instances built from request plugin inputs (`tools`, `mcp_server_ids/urls`, `workflow_ids`, `knowledge`, `skills`), including E2B-sandboxed skills verified by HMAC (`core/agent/service/plugin/base.py:15-22`, `core/agent/api/v1/skill_sandbox_api.py:16-18`, `core/agent/api/v1/skill_sandbox_api.py:91-93`).
- The Workflow engine (`core/workflow`) executes versioned DSL graphs through `dsl_engine.py`/`node.py` node types (LLM, agent, code, decision, if/else, loop, iteration, knowledge, params-extractor, pgsql, plugin-tool, RPA, flow) behind `/workflow/v1` (plus `/sparkflow/v1`, `/v1` legacy routers) (`core/workflow/engine/dsl_engine.py:1-8`, `core/workflow/api/v1/router.py:20-42`).
- Knowledge (`core/knowledge`) is a RAG service fronted by `rag_router` with `query/split/chunks_save/chunks_update` behind the `RAGStrategy` ABC and `RAGStrategyFactory` mapping (`AIUI-RAG2`, `SparkDesk-RAG`, `CBG-RAG`, `Ragflow-RAG`) (`core/knowledge/service/rag_strategy.py:18-40`, `core/knowledge/service/rag_strategy_factory.py:30-36`).
- Memory/database (`core/memory/database`) is a SQL gateway under `/xingchen-db/v1` (`create_db`, `exec_ddl`, `exec_dml`, `drop_db`, `modify_db_description` routers) with MySQL/PostgreSQL adapters and sqlglot/sqlparse validation (`core/memory/database/api/router.py:14-25`, `core/memory/database/api/v1/exec_dml.py:1-25`).
- Cross-cutting concerns live in `core/common` (`BaseExc(c,m,oc,om,on)`, `create_health_router` with `/health/live` + `/health/ready`, `ServiceManager`, OTLP trace/meter/sid) and each Python service boots via `initialize_extensions()` + `CONFIG_ENV_PATH` while tenant (`core/tenant`, Go/Gin) serves `/v2/app` behind `X-Tenant-Internal-Key` (`core/common/exceptions/base.py:25-50`, `core/common/health/router.py:15-30`, `core/agent/main.py:38-50`, `core/tenant/internal/handler/router.go:30-55`).
---
## Agent API (`core/agent/api`)
FastAPI layer. Root router mounts both v1 sub-routers under one prefix (verbatim, `core/agent/api/router.py:13-17`):
```python
router_v1 = APIRouter(
    prefix="/agent/v1",
)
router_v1.include_router(workflow_agent_router)
router_v1.include_router(skill_sandbox_router)
```
- `api/v1/workflow_agent.py:236-249` — `POST /custom/chat/completions` (`description="Agent execution - user mode"`), headers `x_consumer_username`, `traceparent/tracestate/baggage`, `x-astron-langfuse-trace-timestamp/signature`; returns `ClosingStreamingResponse(generate(), media_type="text/event-stream")` (`core/agent/api/v1/workflow_agent.py:307-311`).
- `api/v1/base_api.py:59-61` — `CompletionBase.build_runner(span)` is abstract; `run_runner()` drives the runner stream, stamps `chunk.id = span.sid`, appends a stop chunk plus `[DONE]` via `create_chunk()` (`data: {chunk.model_dump_json()}\n\n`) and `create_done()` (`data: [DONE]\n\n`) (`core/agent/api/v1/base_api.py:241-261`).
- Request schemas: `BaseInputs.uid/messages/stream/meta_data` and `MetaDataInputs.caller/caller_sid/workflow_id/run_id/node_id` (`core/agent/api/schemas/base_inputs.py:10-24`); `LLMMessage.role/content` with `role: Literal["user","assistant","system"]` (`core/agent/api/schemas/llm_message.py:6-10`); `AgentResponse.typ: Literal["reasoning_content","content","cot_step","log","knowledge_metadata"]` with `CotStep.thought/action/action_input/action_output/finished_cot/tool_type` (`core/agent/api/schemas/agent_response.py:14-29`); streaming deltas `ReasonChoiceDelta.reasoning_content/tool_calls`, `ReasonChatCompletionChunk.code/message/object/logs/knowledge_metadata` (`core/agent/api/schemas/completion_chunk.py:35-46`); `CustomCompletionInputs.model_config_inputs/instruction/plugin/max_loop_count`, plugin inputs `tools/mcp_server_ids/mcp_server_urls/workflow_ids/knowledge/skills` (`core/agent/api/schemas/workflow_agent_inputs.py:65-73`).
- Skill sandbox (`core/agent/api/v1/skill_sandbox_api.py:16-18`, `:91-93`): `POST /skill/sandbox-exec` with `SandboxExecBody.skill_id/command/stdin/resources/sandbox`; HMAC headers `X-Skill-Sandbox-Execution-Timestamp` / `X-Skill-Sandbox-Execution-Signature`, max age `EXECUTION_SIGNATURE_MAX_AGE_SECONDS = 300`; unconfigured sandbox returns `SCRIPT_SANDBOX_UNCONFIGURED_MESSAGE`.

## Agent engine and services (`core/agent/engine`, `service`, `domain`, `infra`, `exceptions`)
- `engine/nodes/cot/cot_prompt.py:1-40` — `COT_SYSTEM_TEMPLATE` slots `{now}`, `{instruct}`, `{knowledge}`, `{tool_names}`, `{r1_more}`; loop `Thought → Action → Action Input → Observation → … → Final Answer`, `Action` must be one of `({tool_names})`, `Action Input` a one-line JSON object.
- `service/builder/workflow_agent_builder.py:24-50` — `WorkflowAgentRunnerBuilder.build()` creates the model from `inputs.model_config_inputs.domain/api/provider/api_key`, injects skill runtime context, builds plugins from `tool_ids/mcp_server_ids/mcp_server_urls/workflow_ids/skills`, then `query_knowledge_by_workflow`.
- `service/runner/workflow_agent_runner.py:24-50` — `WorkflowAgentRunner(chat_runner, cot_runner, plugins, knowledge_metadata_list)` yields a `knowledge_metadata` chunk first when present, then converts runner messages via `convert_message`.
- `service/plugin/base.py:15-22` — `BasePlugin(name, description, schema_template, typ, run, run_result)`; `PluginResponse(code, sid, start_time, end_time, result, log)`.
- `service/plugin/skill.py:20-45` — `SkillResource(path, name, download_url, file_ext, file_size)`; `SkillPlugin(skill_id, download_url, resources)`; factory accepts `skill_id/skillId`, `download_url/downloadUrl`, validates URLs and emits `read_skill_{skill_id}` tools.
- `domain/models/base.py:1-30` — `BaseLLMModel(name, llm)` with `create_completion(messages, stream)`; adds `stream_options={"include_usage": True}` when streaming with Langfuse enabled, with provider-rejection fallback detection (`_stream_usage_is_unsupported`, status 400/422).
- `infra/workflow_internal_auth.py:10-30` — endpoint guard via `X-Workflow-Internal-Key`, env `WORKFLOW_INTERNAL_API_KEY` / file env `WORKFLOW_INTERNAL_API_KEY_FILE`, placeholder rejected, min length 32 (`WORKFLOW_INTERNAL_API_KEY_MIN_LENGTH = 32`).
- `infra/credentials.py:8-40` — `read_credential_file` caps at `MAX_CREDENTIAL_FILE_BYTES = 4096`, refuses symlinks/non-regular files, reads through `O_NOFOLLOW`.
- `exceptions/codes.py:1-20` — `c_0 = (0, "success")`, `c_10000…c_10017` WebSocket/user/engine classes; `main.py:38-50` boots `settings_service, log_service, kafka_producer_service, otlp_sid_service, otlp_span_service, otlp_metric_service` with `CONFIG_ENV_PATH=./agent/config.env`.

## Agent deployment config (`core/agent/config.env`)
| Key | Value in chunk | Meaning |
|---|---|---|
| `SERVICE_SUB` / `SERVICE_NAME` / `SERVICE_PORT` | `sag` / `Agent` / `8700` | Service identity and port (`core/agent/config.env:7-10`) |
| `LOG_LEVEL` / `LOG_PATH` / `LOG_STDOUT_ENABLE` | `INFO` / `./agent/logs` / `0` | Logging (`core/agent/config.env:14-17`) |
| `MYSQL_HOST/PORT/USER/PASSWORD/DB` | `127.0.0.1:3306`, placeholders | Persistent store (`core/agent/config.env:25-29`) |
| `REDIS_CLUSTER_ADDR` / `REDIS_EXPIRE` | cluster addrs / `3600` | Cache/sessions (`core/agent/config.env:35-40`) |
| `OTLP_ENDPOINT` / `OTLP_ENABLE` | `127.0.0.1:1234` / `1` | Telemetry submission (`core/agent/config.env:49-51`) |
| `LANGFUSE_ENABLED` / `LANGFUSE_CAPTURE_INPUT_OUTPUT` | `false` / `false` | Trace export off by default (`core/agent/config.env:55-62`) |
| `GET_LINK_URL` / `RUN_LINK_URL` | `http://127.0.0.1:18888/api/v1/tools…` | Tool service (`core/agent/config.env:103-106`) |
| `GET_WORKFLOWS_URL` / `WORKFLOW_SSE_BASE_URL` | `http://127.0.0.1:7880/sparkflow…` / `…/workflow/v1` | Workflow service (`core/agent/config.env:109-111`) |
| `CHUNK_QUERY_URL` | `http://127.0.0.1:30007/knowledge/v1/chunk/query` | Knowledge query (`core/agent/config.env:114-115`) |
| `LIST_MCP_PLUGIN_URL` / `RUN_MCP_PLUGIN_URL` | `…/mcp/tool_list`, `…/mcp/call_tool` | MCP tools (`core/agent/config.env:118-120`) |
| `UPLOAD_NODE_TRACE` / `UPLOAD_METRICS` | `true` / `true` | Trace/metric upload gates checked in `base_api.py:618-654` (`core/agent/config.env:142-143`) |
| `DEFAULT_LLM_TIMEOUT` / `DEFAULT_LLM_MAX_TOKEN` | `90` / `8000` | LLM call defaults (`core/agent/config.env:150-151`) |
| `Dockerfile:1-20` | `FROM python:3.11-slim`, `WORKDIR /opt/core`, `uv sync`, `CMD ["uv","run","agent/main.py"]` | Agent image build |

## Shared library (`core/common`)
- `exceptions/base.py:25-50` — `BaseExc(c, m, oc=0, om="", on="")`: `c/m` current error, `oc/om/on` origin error passthrough.
- `health/router.py:15-30` — `create_health_router(service_name, service_manager)` serves `GET /health/live` (always `UP`) and `GET /health` + `/health/ready` (aggregate `UP`/`DOWN`, 200/503).
- `service/__init__.py:20-60` — `ServiceManager` with typed service accessors (`BaseCacheService`, `DatabaseService`, `KafkaProducerService`, `MASDKService`, OSS, OTLP metric/node-log/sid/span, `SettingsService`).
- OTLP: `otlp/log_trace/node_log.py`, `node_trace_log.py` (`NodeTraceLog`, `Status`, `record_start/record_end/upload` used by `base_api.py:528-545`); `otlp/metrics/meter.py` (`Meter(app_id, func)`, `in_error_count`); `otlp/trace/span.py`, `trace.py`, `langfuse.py` (`langfuse_enabled()`, `LangfuseConfig.from_env()`, trace/observation attributes, signed `AGENT_TRACE_AUDIENCE` context propagation).
- `audit_system/` — `orchestrator.py` + `strategy/text_strategy.py` + `audit_api/iflytek/ifly_audit_api.py` content-moderation pipeline; `utils/snowfake.py` (`get_id`), `utils/hmac_auth.py`, `utils/json_schema/` validators; `settings/settings.py`, `settings/polaris.py`; `initialize/initialize.py:1-19` (`initialize_services(services=[...])`); `service/cache|db|kafka|log|ma|oss|otlp|settings` factories + managers. (Truncated in chunk: `metrology_auth/__init__.py`, `otlp/trace/langfuse.py`, `utils/json_schema/json_schema_cn.py` — contents not summarized.)

## Knowledge service (`core/knowledge`)
- `main.py:30-50` — `CONFIG_ENV_PATH=./knowledge/config.env`, inits `settings_service, log_service, otlp_sid/span/metric_service`; mounts `create_health_router("core-knowledge", …)` + `rag_router`; unified `RequestValidationError` handler.
- `api/v1/api.py:1-25` — `rag_router`: document split, chunk save/update/delete/query (RAG CRUD + query).
- `service/rag_strategy.py:18-40` — ABC `query(query, doc_ids, repo_ids, top_k, threshold, **kwargs)`, `split(fileUrl, lengthRange, overlap=16, resourceType=0, separator, titleSplit=False, cutOff, **kwargs)`, `chunks_save(docId, group, uid, chunks)`, `chunks_update(…)`.
- `service/rag_strategy_factory.py:30-36` (verbatim map):
```python
_strategies: Dict[str, Type[RAGStrategy]] = {
    "AIUI-RAG2": AIUIRAGStrategy,
    "SparkDesk-RAG": SparkDeskRAGStrategy,
    "CBG-RAG": CBGRAGStrategy,
    "Ragflow-RAG": RagflowRAGStrategy,
}
```
- `domain/entity/chunk_dto.py:30-60` — `RAGType` enum (`AIUI_RAG2="AIUI-RAG2"`, `CBG_RAG`, `SparkDesk_RAG`, `RagFlow_RAG="Ragflow-RAG"`); `FileSplitReq(file, resourceType, ragType, lengthRange, overlap, separator, cutOff, titleSplit, documentId, group, datasetId)`; group required for non-Ragflow, `datasetId` routes Ragflow.
- `infra/` backends: `aiui/aiui.py`, `desk/sparkdesk.py`, `ragflow/ragflow_client.py` + `ragflow_utils.py`, `xinghuo/xinghuo.py`; `llm/base.py`, `llm/openai_llm.py`; `utils/spark_signature.py`, `utils/verification.py`, `utils/file_utils.py`; `consts/error_code.py`, `domain/response.py`, `exceptions/exception.py`. (Truncated in chunk: `api/v1/api.py`, `infra/ragflow/*`, `infra/xinghuo/xinghuo.py`, `service/impl/ragflow_strategy.py` — only interfaces and DTOs summarized.)

## Memory database (`core/memory/database`)
- `api/router.py:14-25` (verbatim shape):
```python
router = APIRouter(prefix="/xingchen-db/v1")
router.include_router(create_db_router)
router.include_router(exec_ddl_router)
router.include_router(exec_dml_router)
router.include_router(drop_db_router)
router.include_router(modify_db_description_router)
```
- `api/v1/exec_dml.py:1-25` — DML execution via `sqlglot` + `sqlparse`, `ExecDMLInput`, guards `check_database_exists_by_did`, `check_space_id_and_get_uid`, `validate_reserved_functions/keywords`, Snowflake ids via `common.utils.snowflake.get_id`.
- `main.py:18-45` — `CONFIG_ENV_PATH=./memory/database/config.env`, inits `settings/log/cache/otlp_sid/otlp_span/otlp_metric` services; `DB_TYPE` loaded before model imports; runs `run_database_migration` on lifespan.
- `repository/middleware/adapters/` — `mysql_adapter.py`, `postgresql_adapter.py`, `registry.py`; `domain/entity/` (`database_meta.py`, `schema_meta.py`, `general.py` with `exec_sql_statement/parse_and_exec_sql`); `utils/retry.py`. (Truncated in chunk: `api/v1/db_operator.py`, `exec_ddl.py`, `exec_dml.py` bodies — only routing/validation surface summarized.)

## Plugin services (`core/plugin/aitools`, `link`, `rpa`)
- `aitools/main.py:1-20` — service entry wires `PYTHONPATH` (root/parent/grandparent) and starts the server; `app/start_server.py:1-40` + `api/routes/register.py`, `endpoint_factory.py`, `service_scanner.py` auto-register service endpoints; `common/clients/` (`aiohttp_client.py`, `websockets_client.py`, `safe_download.py`, `adapters.py`, `hooks.py`); domain services `ise/ocr_llm/image_understanding/smart_tts/translation/dial_test/ase_image_generator`; `utils/config_utils.py`, `env_utils.py`, `aiokafka_*`, `otlp_utils.py`. (Truncated: `service/ise/ise_client.py`, `service/ocr_llm/*`, `common/clients/safe_download.py`.)
- `link/api/router.py:24-36` (verbatim shape): root `APIRouter(prefix="/api/v1")` including `management_router`, `execution_router` (HTTP tools), `mcp_router`, `deprecated_router`, `extension_router` (enterprise).
- `link/app/start_server.py:20-60` — `SparkLinkServer.start()` → `load_polaris()` (`USE_POLARIS`, `POLARIS_URL`, `PROJECT_NAME`, `SERVICE_NAME=spark-link`, `VERSION`, `CONFIG_FILE`) → `setup_server()` → `start_uvicorn()`; loads JSON schemas (`load_create_tool_schema`, `load_http_run_schema`, `load_mcp_register_schema`, `load_tool_debug_schema`, `load_update_tool_schema`).
- `link` structure: `service/community/tools/http/{management_server,execution_server}.py`, `service/community/tools/mcp/{mcp_server,mcp_transport}.py`, `service/enterprise/extension.py`; `infra/tool_exector/{process,http_auth,ssrf_guard}.py`; `utils/open_api_schema/{schema_parser,response_filter,schema_validate}.py`; `utils/sid/sid_generator2.py`, `utils/snowflake/`, `utils/uid/`; alembic migrations. (Truncated: domain `models/utils.py`, `infra/tool_exector/process.py` + `ssrf_guard.py`, HTTP/mcp `execution/management/mcp_server.py`, `open_api_schema/response_filter.py` + `schema_parser.py`.)
- `rpa/api/router.py:12-18` (verbatim shape):
```python
router = APIRouter(prefix="/rpa/v1")
router.include_router(execution_router)
router.include_router(health_router)
```
`rpa/api/app.py:20-60` — `RPAServer.start()` → `load_polaris/setup_server/check_env/set_config/start_uvicorn`, inits `settings/log/otlp_sid/otlp_span/otlp_metric/kafka_producer` services; `service/xiaowu/process.py` + `infra/xiaowu/tasks.py` execute tasks; `api/schemas/execution_schema.py` DTOs; `consts/`, `errors/error_code.py`, `exceptions/config_exceptions.py` (`EnvNotFoundException`).

## Tenant service (`core/tenant`, Go)
- `app/server.go:20-60` — `Run()` parses `--config ./config/config.toml`, `LoadConfig` + `LoadTenantBootstrapCredentials`, Gin release mode, `GET /ping → {"message":"pong"}`, `handler.InitRouter`, `http.Server{Addr: IP:Port}` with graceful signal handling.
- `config/config.go:1-30` — `Config{Server{Port, Location}, DataBase{DBType, UserName, Password, Url, MaxOpenConns, MaxIdleConns}, Log{LogFile}}`; bootstrap secret only from env/credential files, omitted from `String()`.
- `internal/handler/router.go:30-55` (verbatim routes):
```go
appGroup := e.Group("/v2/app")   // SaveApp, ModifyApp, ListApp, DetailApp, DisableApp, DeleteApp
authGroup := e.Group("/v2/app/key") // SaveAuth, DeleteAuth, VerifyAppAuth, ListAuth, GetAppByAPIKey
```
both guarded by `tenantInternalAuth` comparing `X-Tenant-Internal-Key` (`sha256` + `subtle.ConstantTimeCompare`).
- `internal/{dao,service}/` — `app_dao.go` / `auth_dao.go`, `app_service.go` / `auth_service.go`; `tools/database/` migrations + `tenant_schema.go`; `tools/generator/{app,ip,sid}.go`; `config.toml`, `go.mod/go.sum`, `Dockerfile`.

## Workflow service (`core/workflow`)
- `main.py:40-80` — `create_app()` with `lifespan`: `initialize_services([...])`, `load_tenant_bootstrap_credentials`, `synchronize_deployment_bootstrap_app`, `run_database_migration`, `HttpClient`, `AuthMiddleware`, `OtlpMiddleware`, `GracefulShutdown`, `worker_count()`; routers `workflow_router/sparkflow_router/old_auth_router`; `validation_exception_handler`.
- `api/v1/router.py:20-42` (verbatim shape):
```python
workflow_router = APIRouter(prefix="/workflow/v1")   # layout, auth, node_debug, file, sse_debug_chat, sse_openapi
sparkflow_router = APIRouter(prefix="/sparkflow/v1") # node_debug, layout
old_auth_router = APIRouter(prefix="/v1")             # auth
```
- `engine/dsl_engine.py:1-8` — distributed async DSL execution engine with error handling, retries, per-node-type strategies (`Chains`/`SimplePath`, `VariablePool`, `NodeType`, `RetryConfig`).
- `engine/node.py:1-25` — node dispatch over `Chains`, `MsgOrEndDepInfo`, `NodeRunningStatus`, `NodeRunResult/WorkflowNodeExecutionStatus`, `VariablePool`, workflow `Node/InputItem/OutputItem`.
- Node types (`engine/nodes/`): `agent/agent_node.py`, `llm/spark_llm_node.py`, `code/code_node.py` (+ `executor/e2b|ifly|langchain|local`), `decision/`, `if_else/`, `loop/` + `iteration/`, `knowledge/` + `knowledge_pro/`, `params_extractor/pe_node.py`, `pgsql/`, `plugin_tool/{plugin_node,link_client}.py`, `mcp/mcp_node.py`, `rpa/rpa_node.py`, `flow/flow_node.py`, `message/`, `text_joiner/`, `variable_aggregation/`, `global_variables/`, `memory/{add,search}/`, `question_answer/`, `start/`, `end/`, `cache_node.py`, `util/{prompt,frame_processor,dict_util}.py`.
- Providers (`infra/providers/llm/`): `openai/`, `anthropic/`, `google/`, `iflytek_spark/` (`spark_chat_llm.py`, `spark_fc_llm.py`, `spark_chat_auth.py`) via `chat_ai_factory.py`; audit (`infra/audit_system/` orchestrator + iflytek/mock APIs); `service/chat_service.py` (SSE run path), `flow_service.py`, `publish_service.py`, `audit_service.py`, `auth_service.py`, `history_service.py`; `extensions/middleware/` (cache/database/kafka/log/masdk/oss/otlp managers), `extensions/otlp/` (node/workflow logs, sid, span, meter); `repository/flow_dao.py`, `license_dao.py`; `cache/event_registry.py`; `configs/app_config.py`; `utils/protocol_sanitization.py`, `trace_sanitization.py`, `credentials.py`. (Truncated: `dsl_engine.py`, `node.py`, `base_node.py`, most node implementations, `chat_service.py`, `flow_service.py`, `publish_service.py`, `callback_handler.py`, `variable_pool.py`, `auth.py`, `cache/manager.py`, `oss/manager.py`, `span.py`, provider LLMs, audit text strategy — architecture summarized from headers/docstrings, not bodies.)

## Internal auth, tracing and streaming headers
| Header / param | Used by | Meaning |
|---|---|---|
| `x-consumer-username` | `POST /agent/v1/custom/chat/completions` | App id → `Span(app_id=…)` (`core/agent/api/v1/workflow_agent.py:240-250`) |
| `X-Workflow-Internal-Key` | agent workflow endpoint | Deployment-internal API key, min 32 chars (`core/agent/infra/workflow_internal_auth.py:10-30`) |
| `X-Skill-Sandbox-Execution-Timestamp/Signature` | `POST /agent/v1/skill/sandbox-exec` | HMAC-SHA256 over `timestamp\nbody`, 300 s window (`core/agent/api/v1/skill_sandbox_api.py:16-18`, `:789-819`) |
| `traceparent/tracestate/baggage` + `x-astron-langfuse-trace-*` | agent + workflow | OTel/Langfuse trace propagation; workflow children join the parent trace (`core/agent/api/v1/workflow_agent.py:270-300`) |
| `X-Tenant-Internal-Key` | `/v2/app…` (tenant) | `sha256` + constant-time compare (`core/tenant/internal/handler/router.go:56-75`) |
| SSE framing | all agent/workflow streams | `data: <ReasonChatCompletionChunk>` … `data: [DONE]`, `Cache-Control: no-cache`, `X-Accel-Buffering: no` (`core/agent/api/v1/base_api.py:241-261`, `core/agent/api/v1/workflow_agent.py:34-38`) |

## Truncation note (chunk-cut files, contents not summarized beyond headers)
Fully shown files are cited above. The chunker cut bodies (marked `... (truncated, N more characters)`) for: `agent/domain/models/base.py`, `agent/engine/nodes/cot/cot_runner.py`, `agent/service/plugin/link.py`, `agent/service/plugin/skill_sandbox.py`, most `agent/tests/test_*.py`, `common/audit_system/strategy/text_strategy.py`, `common/metrology_auth/__init__.py`, `common/otlp/trace/langfuse.py`, `common/tests/test_*.py` (audit, json_schema, metrology_auth, otlp, service_utils, utils), `common/utils/json_schema/json_schema_cn.py`, `knowledge/api/v1/api.py`, `knowledge/infra/ragflow/*`, `knowledge/infra/xinghuo/xinghuo.py`, `knowledge/service/impl/ragflow_strategy.py`, `knowledge/tests/**` (chunk_dto, response, exception, sparkdesk, ragflow_utils, xinghuo, ragflow_strategy*), `memory/database/api/v1/{db_operator,exec_ddl,exec_dml}.py` bodies, `memory/database/tests/test_*.py`, `plugin/aitools/common/clients/safe_download.py`, `plugin/aitools/service/ise/ise_client.py`, `plugin/aitools/service/ocr_llm/*`, `plugin/aitools/tests/**` (http_client, safe_download, const), `plugin/link/domain/models/utils.py`, `plugin/link/infra/tool_exector/{process,ssrf_guard}.py`, `plugin/link/service/community/**` (deprecated/management, http execution/management, mcp server), `plugin/link/tests/unit/test_*.py`, `plugin/link/utils/open_api_schema/{response_filter,schema_parser}.py`, `plugin/rpa/doc/*.md`, `plugin/rpa/tests/**` (api_integration, const, config_exceptions, tasks, process), `tenant/**/…_test.go` (dao, service, database, generator app/sid), `workflow/api/v1/flow/layout.py`, `workflow/configs/app_config.py`, `workflow/engine/{dsl_engine,node}.py`, `workflow/engine/callbacks/*`, `workflow/engine/entities/{chains,variable_pool}.py`, `workflow/engine/nodes/**` (agent, base_node, code_node, e2b_executor, decision, flow, if_else, iteration, knowledge, knowledge_pro, spark_llm, loop, pe_node, pgsql_node, link_client, question_answer, frame_processor, prompt), `workflow/exception/errors/err_code.py`, `workflow/extensions/fastapi/middleware/auth.py`, `workflow/extensions/middleware/{cache,oss}/manager.py`, `workflow/extensions/otlp/trace/span.py`, `workflow/infra/audit_system/**` (ifly_audit_api, text_strategy), `workflow/infra/providers/llm/{anthropic,google,openai}/*.py`, `workflow/service/{audit,chat,flow,publish}_service.py`, `workflow/tests/**` (callback_handler, engine, code_node_sandbox, langfuse, auth). Claims about these files are limited to their headers, names, and router/config wiring visible outside the cut.
**Covers:** `core/agent/api`, `core/agent/config.env`, `core/agent/Dockerfile`, `core/agent/domain/models`, `core/agent/engine/nodes`, `core/agent/exceptions`, `core/agent/infra`, `core/agent/main.py`, `core/agent/service/builder`, `core/agent/service/plugin`, `core/agent/service/runner`, `core/common/audit_system`, `core/common/exceptions`, `core/common/health`, `core/common/initialize`, `core/common/otlp`, `core/common/service`, `core/common/settings`, `core/common/utils`, `core/knowledge/api`, `core/knowledge/domain`, `core/knowledge/infra`, `core/knowledge/llm`, `core/knowledge/main.py`, `core/knowledge/service`, `core/knowledge/utils`, `core/memory/database/api`, `core/memory/database/domain`, `core/memory/database/main.py`, `core/memory/database/repository`, `core/plugin/aitools/api`, `core/plugin/aitools/app`, `core/plugin/aitools/common`, `core/plugin/aitools/main.py`, `core/plugin/aitools/service`, `core/plugin/aitools/utils`, `core/plugin/link/api`, `core/plugin/link/app`, `core/plugin/link/consts`, `core/plugin/link/domain`, `core/plugin/link/extensions`, `core/plugin/link/infra`, `core/plugin/link/service`, `core/plugin/link/utils`, `core/plugin/rpa/api`, `core/plugin/rpa/service`, `core/plugin/rpa/infra`, `core/tenant/app`, `core/tenant/config`, `core/tenant/internal`, `core/tenant/tools`, `core/workflow/api`, `core/workflow/cache`, `core/workflow/config.env`, `core/workflow/configs`, `core/workflow/consts`, `core/workflow/domain`, `core/workflow/engine`, `core/workflow/exception`, `core/workflow/extensions`, `core/workflow/infra`, `core/workflow/main.py`, `core/workflow/repository`, `core/workflow/service`, `core/workflow/utils`
