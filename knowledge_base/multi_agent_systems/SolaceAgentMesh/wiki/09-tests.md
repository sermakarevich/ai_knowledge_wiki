[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tests
**In one sentence:** The `tests/` tree is the repo's verification layer — LLM evaluation configs and test cases, FastAPI/DB integration harnesses, declarative and programmatic scenario suites, load/stress drivers, and unit tests for agents, gateways, workflows, CLI and shared utilities.
## Key points
- Evaluation runs are driven by JSON configs (`agents`, `broker`, `llm_models`, `results_dir_name`, `runs`, `workers`, `test_cases`, `evaluation_settings`) with `tool_match`, `response_match` and `llm_evaluator` toggles (`tests/evaluation/local_example.json:1-78`, `tests/evaluation/workflow_eval.json:1-60`).
- Every LLM test case uses the same schema (`test_case_id`, `category`, `description`, `target_agent`, `query`, `artifacts[{type, path}]`, `wait_time`, `evaluation{expected_tools, expected_response, criterion}`), targeting `OrchestratorAgent` with 30–300 s waits (`tests/evaluation/test_cases/hello_world.test.json:1-14`, `tests/evaluation/test_cases/workflows/level5_loop_polling.test.json:1-14`).
- Workflow evaluation covers sequential, parallel, conditional (small/medium/large), map, loop, composition and error-handling success/failure paths, each asserting a `workflow_*` tool (`tests/evaluation/test_cases/workflows/level1_simple_sequential.test.json:1-14`, `tests/evaluation/test_cases/workflows/level7_failure_path.test.json:1-14`).
- Gateway unit tests pin the `GenericGatewayComponent.add_timer(delay_ms, timer_id, interval_ms, callback)` dual calling convention (adapter pattern vs Trust Manager pattern) and verify the registered callback is callable and receives `timer_data` (`tests/gateway/generic/test_add_timer.py:1-221`).
- The HTTP API integration framework tests real FastAPI `TestClient` endpoints (`/api/v1/sessions`, `/api/v1/tasks`, `/api/v1/feedback`) against both SQLite and PostgreSQL providers, with gateway DBs under Alembic migrations and per-agent DBs created without migrations (`tests/integration/apis/README.md:1-100`, `tests/integration/apis/infrastructure/database_manager.py:1-120`).
- The framework's core helpers are `DatabaseProviderFactory`, `DatabaseManager`, `DatabaseInspector` (`verify_gateway_migration_state`, `verify_agent_schema_state`, `verify_database_isolation`, `get_gateway_sessions`, `get_session_messages`) and `GatewayAdapter` (`create_session`, `send_message`), wired by `conftest.py` fixtures (`api_client`, `secondary_api_client`, `db_provider`, `database_inspector`) (`tests/integration/apis/conftest.py:1-150`, `tests/integration/apis/infrastructure/database_inspector.py:1-120`).
- Declarative scenarios are YAML-driven (`test_data/**.yaml`) plus `test_declarative_runner.py` and `test_lifecycle_hooks.py`; programmatic scenarios are Python suites for agents, gateways, flows, cancellation, compaction and workflows (`tests/integration/scenarios_declarative/test_data/test_simple_tool_call.yaml:1-91`, `tests/integration/scenarios_programmatic/test_basic_flows.py:1-50`).
- `sam-test-infrastructure` ships reusable fakes (A2A agent server, dev broker, event-mesh test server, FastAPI factories, LLM/MCP/static-file servers, memory monitor) while `tests/stress/`, `tests/system/test_stress.py` and `tests/unit/**` cover load, end-to-end stress and per-module unit tests (`tests/sam-test-infrastructure/sam-test-infrastructure.md:1-60`, `tests/stress/README.md:1-60`, `tests/unit/workflow/test_dag_logic.py:1-50`).
---
## Evaluation configs and test cases
Top-level eval configs select agents, broker env-var mapping, LLM models, run counts and the enabled evaluators:
```json
{
    "agents": ["examples/agents/a2a_agents_example.yaml"],
    "results_dir_name": "sam-local-eval-test",
    "runs": 3,
    "workers": 4,
    "evaluation_settings": {
        "tool_match": {"enabled": true},
        "response_match": {"enabled": true},
        "llm_evaluator": {"enabled": true}
    }
}
```
(`tests/evaluation/local_example.json:1-78`)
Remote eval replaces `agents`/`llm_models` with a `remote` block (`EVAL_REMOTE_URL_VAR`, `EVAL_AUTH_TOKEN_VAR`, `EVAL_NAMESPACE_VAR`), `runs: 1`, and two test cases (`tests/evaluation/remote_example.json:1-36`). Workflow eval pins seven agent/workflow YAMLs, `runs: 1`, `workers: 2`, and ten `workflows/*.test.json` cases (`tests/evaluation/workflow_eval.json:1-60`).

| Config key | Example value | Meaning |
|---|---|---|
| `agents` | `examples/agents/orchestrator_example.yaml` | Agent under test (`tests/evaluation/local_example.json:10-14`) |
| `broker.SOLACE_BROKER_URL_VAR` | `SOLACE_BROKER_URL` | Env-var indirection for broker creds (`tests/evaluation/local_example.json:15-20`) |
| `llm_models[].name` | `azure-gpt-4o`, `gemini-3-pro-preview` | Model matrix entries (`tests/evaluation/local_example.json:21-47`) |
| `results_dir_name` | `sam-local-eval-test` / `workflow-eval` | Output dir name (`tests/evaluation/local_example.json:48`, `tests/evaluation/workflow_eval.json:34`) |
| `runs` / `workers` | `3` / `4` (local), `1` / `2` (workflow) | Repetitions and parallelism (`tests/evaluation/local_example.json:49-50`, `tests/evaluation/workflow_eval.json:35-36`) |
| `evaluation_settings.tool_match.enabled` | `true` | Check `expected_tools` (`tests/evaluation/local_example.json:62-65`) |
| `evaluation_settings.llm_evaluator.env` | `LLM_SERVICE_PLANNING_MODEL_NAME`, `LLM_SERVICE_ENDPOINT_VAR`, `LLM_SERVICE_API_KEY_VAR` | Judge-model wiring (`tests/evaluation/local_example.json:69-76`) |

Test-case schema (all cases target `target_agent: OrchestratorAgent`):
```json
{
  "test_case_id": "convert_html_to_md",
  "category": "Orchestration",
  "query": "Please convert the attached HTML file to markdown.",
  "artifacts": [{"type": "file", "path": "artifacts/sample.html"}],
  "wait_time": 120,
  "evaluation": {
    "expected_tools": ["peer_MarkitdownAgent"],
    "expected_response": "I have converted the HTML file to markdown and attached it.",
    "criterion": "Evaluate if the agent successfully uses the MarkitdownAgent ..."
  }
}
```
(`tests/evaluation/test_cases/convert_html_to_md.test.json:1-20`)
Fixtures under `test_cases/artifacts/` are `sample.csv` (10 employee rows), `sample.html` (table + contact form), `sample.txt` (two-line summary source) (`tests/evaluation/test_cases/artifacts/sample.csv:1-12`, `tests/evaluation/test_cases/artifacts/sample.html:1-90`, `tests/evaluation/test_cases/artifacts/sample.txt:1-3`). Non-artifact cases include `create_diagram` (`peer_MermaidAgent`, 60 s), `generate_employee_csv` (`signal_artifact_for_return`, 60 s), `generate_sales_report` (`create_artifact`, `extract_content_from_artifact`, `signal_artifact_for_return`, 240 s), `hello_world` (`expected_tools: []`, 30 s) and `web_search_solace_summary` (`peer_WebAgent`, 60 s) (`tests/evaluation/test_cases/create_diagram.test.json:1-14`, `tests/evaluation/test_cases/generate_sales_report.test.json:1-14`, `tests/evaluation/test_cases/hello_world.test.json:1-14`, `tests/evaluation/test_cases/web_search_solace_summary.test.json:1-14`). Workflow cases assert `workflow_SimpleSequentialWorkflow`, `workflow_ParallelExecutionWorkflow`, `workflow_ConditionalBranchingWorkflow`, `workflow_MapIterationWorkflow`, `workflow_LoopPollingWorkflow`, `workflow_WorkflowCompositionParent` and `workflow_ErrorHandlingWorkflow` (`tests/evaluation/test_cases/workflows/level1_simple_sequential.test.json:1-14`, `tests/evaluation/test_cases/workflows/level6_workflow_composition.test.json:1-14`, `tests/evaluation/test_cases/workflows/level7_success_path.test.json:1-14`).

## Gateway unit tests
`tests/gateway/generic/test_add_timer.py` verifies both calling conventions — adapter (`add_timer(delay_ms, callback=fn, interval_ms=ms)`) and Trust Manager (`add_timer(delay_ms, timer_id=id, interval_ms=ms, callback=fn)`) — by inspecting the signature for `delay_ms`, `timer_id` (default `None`), `interval_ms`, `callback`, binding Trust Manager-style kwargs, and checking the wrapper forwards `timer_data` to sync callbacks (`tests/gateway/generic/test_add_timer.py:1-100`, `tests/gateway/generic/test_add_timer.py:101-221`). `tests/gateway/http_sse/test_document_conversion_cache.py` exercises `DocumentConversionCacheModel` and `DocumentConversionCacheRepository` (`cache_pdf`, `get_cached_pdf`, `delete_cached_pdf`, `cleanup_old_entries`, `get_stats`) against in-memory SQLite, including SHA-256 `compute_content_hash(content, file_extension)`, access-count/last-access updates, per-extension separation and duplicate-insert handling (`tests/gateway/http_sse/test_document_conversion_cache.py:1-120`, `tests/gateway/http_sse/test_document_conversion_cache.py:121-407` — chunk-truncated past line ~235).

## Integration API framework
`tests/integration/apis/README.md` describes black-box FastAPI testing with a provider factory (SQLite + PostgreSQL/testcontainers), Alembic-managed gateway DB, migration-free per-agent DBs, per-agent database isolation, and `WebUIBackendFactory` TestClients with auth overrides and primary/secondary users (`tests/integration/apis/README.md:1-120` — chunk-truncated past the usage section). Key classes: `DatabaseProviderFactory` (creates SQLite/PostgreSQL providers), `DatabaseManager` (sync/async gateway + agent connections), `DatabaseInspector` (`verify_gateway_migration_state`, `verify_agent_schema_state`, `verify_database_isolation`, `get_gateway_sessions`, `get_session_messages`, `get_database_stats`), `GatewayAdapter` (`create_session`, `send_message`) (`tests/integration/apis/infrastructure/database_manager.py:1-120`, `tests/integration/apis/infrastructure/database_inspector.py:1-120`, `tests/integration/apis/conftest.py:1-120`).

| Fixture | Scope / shape | Purpose |
|---|---|---|
| `api_client` / `secondary_api_client` | session `HeaderBasedTestClient` injecting `X-Test-User-Id` | primary (`sam_dev_user`) vs `secondary_user` HTTP clients (`tests/integration/apis/conftest.py:192-1973`) |
| `db_provider` / `multi_db_provider` | session, params `["sqlite", "postgresql"]` | provider + `WebUIBackendFactory` per DB (`tests/integration/apis/conftest.py:2040-2080`) |
| `clean_database_between_tests` | autouse | deletes all tables except `alembic_version`, toggling `PRAGMA foreign_keys` for SQLite (`tests/integration/apis/conftest.py:1987-2019`) |
| `test_agents_list` | `["TestAgent", "TestPeerAgentA", "TestPeerAgentB", "TestPeerAgentC"]` | parametrized agent names (`tests/integration/apis/conftest.py:2021-2025`) |

```bash
python -m pytest tests/integration/apis/ -v
python -m pytest tests/integration/apis/ -v --db-provider=sqlite
python -m pytest tests/integration/apis/persistence/test_session_lifecycle.py -v
python -m pytest tests/integration/apis/test_simple_framework.py -v
```
(`tests/integration/apis/README.md:1530-1553`)
Persistence suites cover sessions, chat tasks, task history, feedback, shares, projects, prompts, auth/security, data integrity/retention/validation, edge cases, multi-agent isolation and workflow cancellation (`tests/integration/apis/persistence/test_session_lifecycle.py:1-60`, `tests/integration/apis/persistence/test_tasks_api.py:1-60`, `tests/integration/apis/test_feedback_api.py:1-60`, `tests/integration/apis/persistence/test_workflow_cancellation.py:1-60` — several chunk-truncated). Platform/speech/version suites cover health, model-config, STT/TTS, agent-card sorting, feature flags and router registration (`tests/integration/apis/platform/test_model_config_api.py:1-60`, `tests/integration/apis/speech/test_stt_api.py:1-60`, `tests/integration/apis/test_version_router.py:1-60`).

## Declarative scenarios
`DECLARATIVE_TEST_GUIDE.md` plus hundreds of YAML cases under `test_data/` (api, artifacts, artifact embeds/return, artifact tools, data-analysis, core fenced artifacts, embeds late/early, file conversion, mermaid, image/audio tools, MCP, multi-agent delegation, notifications, proxy auth/passthrough/streaming, security, web tools/SSRF, workflows) executed by `test_declarative_runner.py` with `placeholder_utils.py` and `test_lifecycle_hooks.py` (`tests/integration/scenarios_declarative/DECLARATIVE_TEST_GUIDE.md:1-100`, `tests/integration/scenarios_declarative/test_data/test_simple_tool_call.yaml:1-91`, `tests/integration/scenarios_declarative/test_data/workflows/test_simple_two_node_workflow.yaml:1-75` — runner and guide chunk-truncated). Representative YAML shapes assert tool calls, artifact embeds, truncation/save behavior and error paths rather than live LLM output.

## Programmatic scenarios and support
Python suites under `scenarios_programmatic/agent/` (`test_adk_setup`, `test_artifact_services`, `test_tool_system`, `test_web_search_tools`, `test_deep_research_tool`, `test_protocol_handlers`), `gateway/` (`test_gateway_discovery`, `test_http_sse_gateway`, `test_gateway_card_publishing`), and top level (`test_basic_flows`, `test_cancellation_flows`, `test_session_compaction`, `test_workflow_errors`, `test_workflow_invoke_workflow`, `test_parallel_peer_tool_sync_returns`, `test_middleware`, `test_services`) run against `tests/integration/conftest.py` (2685 lines, chunk-truncated) with helpers in `test_helpers.py`, `test_support/tools.py`, `test_support/dynamic_tools/` and `test_support/a2a_agent/executor.py` (`tests/integration/scenarios_programmatic/test_basic_flows.py:1-60`, `tests/integration/scenarios_programmatic/test_workflow_errors.py:1-60`, `tests/integration/test_support/dynamic_tools/single_tool.py:1-44`).

## Test infrastructure package
`tests/sam-test-infrastructure/` is a helper package (`pyproject.toml`, `sam-test-infrastructure.md`) with `a2a_agent_server/server.py`, `a2a_validator/validator.py`, `artifact_service/service.py`, `dev_broker/` (`broker.py`, `config.py`, `message_handler.py`, `topic_manager.py`), `event_mesh_test_server/server.py`, `fastapi_service/` (`webui_backend_factory.py`, `platform_service_factory.py`), `gateway_interface/` (`app.py`, `component.py`), `llm_server/server.py`, `mcp_server/server.py`, `memory_monitor/`, `static_file_server/server.py` and `test_data/web_content/` samples (`tests/sam-test-infrastructure/sam-test-infrastructure.md:1-60`, `tests/sam-test-infrastructure/src/sam_test_infrastructure/fastapi_service/webui_backend_factory.py:1-60`, `tests/sam-test-infrastructure/src/sam_test_infrastructure/dev_broker/broker.py:1-60` — several files chunk-truncated).

## Stress, system and migrations
`tests/stress/` (`README.md`, `conftest.py`, `harness/http_client.py`, `harness/sse_client.py`, `harness/artifact_generator.py`, `metrics/collector.py`, `metrics/reporter.py`, `scenarios/test_large_artifacts.py`, `test_session_scalability.py`, `test_soak.py`, `test_sse_concurrent.py`, `test_webui_a2a_isolation.py`) drives load/soak/SSE-concurrency and large-artifact runs; `tests/system/test_stress.py` is the system-level entry (`tests/stress/README.md:1-60`, `tests/stress/scenarios/test_soak.py:1-60`, `tests/system/test_stress.py:1-60` — chunk-truncated). `tests/integration/migrations/` checks Alembic sequences for gateway/platform/ADK via `test_migration_sequence.py` files plus `common/db_utils.py` and `migration_helpers.py` (`tests/integration/migrations/README.md:1-60`, `tests/integration/migrations/gateway/test_migration_sequence.py:1-60`).

## Unit suites
`tests/unit/` mirrors the runtime: `agent/adk` (artifact services, LiteLLM variants, callbacks, MCP filtering, tool-name sanitizing, summarization), `agent/proxies/a2a`, `agent/sac`, `agent/tools` (artifact/audio/deep-research/search/time tools), `cli` (add/init/plugin/docs/eval/run/tools commands), `common` (a2a, sac base, registries, auth, features, embeds/templates utils), `gateway` (adapter/base/generic/http_sse routers-services-repositories), `services/platform`, `shared` (auth/database/storage/outbox), `tools/web_search` and `workflow` (dag, conditional, map/loop targets, safe-eval, template resolution, agent caller) (`tests/unit/workflow/test_dag_logic.py:1-60`, `tests/unit/workflow/test_safe_eval_expression.py:1-60`, `tests/unit/agent/tools/test_tool_result.py:1-60`, `tests/unit/cli/commands/test_run_cmd.py:1-60`, `tests/unit/gateway/http_sse/routers/test_artifacts.py:1-60`, `tests/shared/outbox/test_outbox_repository.py:1-60` — large files chunk-truncated).

## Chunk truncation note
The chunk holds 849 `tests/` files but truncates long bodies with `... (truncated, N more characters)` markers (182 markers total); only the visible prefixes above were used. Cut files include (headers retained, bodies cut): `tests/gateway/http_sse/test_document_conversion_cache.py`, `tests/integration/apis/README.md`, `tests/integration/apis/conftest.py` (tail), `tests/integration/apis/infrastructure/database_manager.py` (tail), `tests/integration/apis/persistence/projects/test_projects_feature_flags.py`, `test_projects_pin.py`, `test_projects_repository_queries.py`, `test_projects_user_access.py`, `prompts/test_prompts_feature_flags.py`, `test_prompts_permissions.py`, `test_prompts_validation_and_auth.py`, `test_api_contract_validation.py`, `test_data_retention.py`, `test_tasks_api.py`, `test_task_history_api.py`, `test_workflow_cancellation.py`, `platform/test_model_config_api.py`, `test_feedback_api.py`, `test_version_router.py`, `tests/integration/conftest.py`, `scenarios_declarative/DECLARATIVE_TEST_GUIDE.md`, `test_declarative_runner.py`, `test_lifecycle_hooks.py`, `scenarios_programmatic/*/test_*.py` (adk_setup, artifact_services, deep_research_tool, http_sse_gateway, cancellation_flows, session_compaction, workflow_errors, parallel_peer_tool_sync_returns), `sam-test-infrastructure` servers/factories, `stress/conftest.py`, `stress/scenarios/*`, `system/test_stress.py`, and most `tests/unit/**` files over ~300 lines (artifact services, LiteLLM observability/serialization/thinking, summarization runner, proxies/a2a config/cards, builtin/deep-research/index-search tools, artifact_helpers, CLI add/run/tools, common registries, gateway routers/services such as `test_artifacts.py`/`test_scheduler_service.py`/`test_sse_manager.py`, workflow dag/safe-eval). Contents beyond the visible prefixes are not described here.

**Covers:** `tests/evaluation/`, `tests/gateway/`, `tests/integration/apis/`, `tests/integration/conftest.py`, `tests/integration/gateway/`, `tests/integration/migrations/`, `tests/integration/scenarios_declarative/`, `tests/integration/scenarios_programmatic/`, `tests/integration/test_support/`, `tests/sam-test-infrastructure/`, `tests/shared/outbox/`, `tests/stress/`, `tests/system/`, `tests/unit/`
