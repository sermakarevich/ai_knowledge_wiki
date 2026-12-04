[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Templates
**In one sentence:** The `templates/` directory provides copy-and-substitute YAML/Python/TOML/Markdown scaffolds with `__PLACEHOLDER__` and `${ENV_VAR, default}` parameters for agents, gateways, proxies, plugins, workflows, and shared platform/logging configuration.
## Key points
- Agent scaffolding centers on `templates/agent_template.yaml:18-40`, which defines a `solace_agent_mesh.agent.sac.app` app with `namespace`, `agent_name`, `model`, `model_provider`, `instruction`, `tools`, `session_service`, and `artifact_service` placeholders.
- Orchestrator scaffolding in `templates/main_orchestrator.yaml:577-608` pins the agent to the `planning` model provider (`model: *planning_model`) and pre-wires `artifact_management` plus `data_analysis` builtin tool groups with fixed `strategic_planning`, `agent_coordination`, and `artifact_management` agent-card skills.
- Custom gateway scaffolding splits into `templates/gateway_app_template.py:164-196` (`SPECIFIC_APP_SCHEMA_PARAMS` merged into `BaseGatewayApp`), `templates/gateway_component_template.py:249-274` (a `BaseGatewayComponent` subclass with `_start_listener`/`_stop_listener` hooks), and `templates/gateway_config_template.yaml:480-491` (broker `<<: *broker_connection` plus `namespace`, `gateway_id`, `artifact_service`).
- Proxy scaffolding in `templates/proxy_template.yaml:1484-1517` defines a `solace_agent_mesh.agent.proxies.a2a.app` app with filesystem `artifact_service`, `artifact_handling_mode: "reference"`, `discovery_interval_seconds: 5`, and a multi-entry `proxied_agents` list (`name`, `url`, optional `authentication`, `request_timeout_seconds`).
- Plugin scaffolding covers six component kinds via `templates/plugin_agent_config_template.yaml:746-760`, `templates/plugin_gateway_config_template.yaml:907-917`, `templates/plugin_tool_config_template.yaml:1041-1055`, `templates/plugin_workflow_config_template.yaml:1382-1384`, `templates/plugin_custom_template.py:857-864`, and `templates/plugin_tools_template.py:1119-1157`, all keyed by `__PLUGIN_*__` / `__COMPONENT_*__` placeholders plus `pyproject`, `README`, and custom-config companions.
- Shared defaults live in `templates/shared_config.yaml:1541-1637`, anchoring `broker_connection` (`broker_url`, `broker_username`, `broker_password`, `broker_vpn`, `temporary_queue`), five model anchors (`planning`, `general`, `image_gen`, `report_gen`, `multimodal`, plus `oauth_*` variants), and service anchors (`session_service`, `artifact_service`, `data_tools_config`, `auto_summarization`).
- Runtime-facing templates `templates/webui.yaml:1652-1691`, `templates/eval_backend_template.yaml:81-112`, and `templates/platform.yaml:651-689` fix the app modules (`gateway.http_sse.app`, `sam_rest_gateway.app`, `services.platform.app`), broker wiring, auth flags (`frontend_use_authorization`, `enforce_authentication`), ports/hosts, and artifact/session services.
- Truncated source: `templates/gateway_component_template.py:464` ends mid-file in the chunk (`... (truncated, 11946 more characters)` after the `_translate_external_input` stub), so response-translation, artifact-update, and shutdown internals beyond that line are not documented here.
---
## Agent templates
Agent instances are built from `templates/agent_template.yaml` (59 lines) and the orchestrator variant `templates/main_orchestrator.yaml` (69 lines).

`templates/agent_template.yaml:18-40`:
```yaml
apps:
  - name: "__AGENT_NAME____app"
    app_base_path: .
    app_module: solace_agent_mesh.agent.sac.app
    broker:
      <<: *broker_connection
    app_config:
      namespace: "__NAMESPACE__"
      supports_streaming: __SUPPORTS_STREAMING__
      agent_name: "__AGENT_NAME__"
      display_name: "__AGENT_SPACED_NAME__ Agent"
      model: __MODEL_ALIAS__
      model_provider:
        - __MODEL_PROVIDER__
      instruction: |
        __INSTRUCTION__
      tools: __TOOLS_CONFIG__
      session_service: __SESSION_SERVICE__
      artifact_service: __ARTIFACT_SERVICE__
```

Agent-card, discovery, and communication flags in `templates/agent_template.yaml:51-67`:
```yaml
      agent_card:
        description: |
          __AGENT_CARD_DESCRIPTION__
        defaultInputModes: __DEFAULT_INPUT_MODES__
        defaultOutputModes: __DEFAULT_OUTPUT_MODES__
        skills: __AGENT_CARD_SKILLS__
      agent_card_publishing:
        interval_seconds: __AGENT_CARD_PUBLISHING_INTERVAL__
      agent_discovery:
        enabled: __AGENT_DISCOVERY_ENABLED__
      inter_agent_communication:
        allow_list: __INTER_AGENT_COMMUNICATION_ALLOW_LIST__
        deny_list: __INTER_AGENT_COMMUNICATION_DENY_LIST__
        request_timeout_seconds: __INTER_AGENT_COMMUNICATION_TIMEOUT__
```

| Parameter | File:line | Notes |
|---|---|---|
| `artifact_handling_mode` | `templates/agent_template.yaml:45` | Quoted placeholder `"__ARTIFACT_HANDLING_MODE__"` |
| `enable_embed_resolution` | `templates/agent_template.yaml:46` | Bare placeholder `__ENABLE_EMBED_RESOLUTION__` |
| `enable_artifact_content_instruction` | `templates/agent_template.yaml:47` | Bare placeholder |
| `data_tools_config` / `auto_summarization` | `templates/agent_template.yaml:48-49` | Anchors `*default_data_tools_config`, `*default_auto_summarization` from shared config |
| `!include ../shared_config.yaml` | `templates/agent_template.yaml:16` | Shared broker/model include; orchestrator repeats it at `templates/main_orchestrator.yaml:574` |

Orchestrator differences (`templates/main_orchestrator.yaml:583-633`): fixed `model: *planning_model` with `model_provider: ["planning"]` (`templates/main_orchestrator.yaml:588-590`), `inject_system_purpose/inject_response_format/inject_user_profile: true` (`templates/main_orchestrator.yaml:594-596`), two builtin tool groups `artifact_management` and `data_analysis` (`templates/main_orchestrator.yaml:603-607`), and three hard-coded skills `strategic_planning`, `agent_coordination`, `artifact_management` (`templates/main_orchestrator.yaml:613-624`).

## Gateway scaffolding
Three files scaffold a new gateway keyed by `__GATEWAY_NAME_PASCAL_CASE__` / `__GATEWAY_NAME_SNAKE_CASE__` / `__GATEWAY_NAME_UPPER_CASE__`.

App class (`templates/gateway_app_template.py:153-208`):
```python
class __GATEWAY_NAME_PASCAL_CASE__GatewayApp(BaseGatewayApp):
    SPECIFIC_APP_SCHEMA_PARAMS: List[Dict[str, Any]] = [
        # {"name": "api_endpoint_url", "required": True, "type": "string", ...},
        # {"name": "connection_timeout_seconds", "required": False, "type": "integer", "default": 30, ...},
        # {"name": "processing_rules", "required": False, "type": "list", "default": [], ...}
    ]
    def _get_gateway_component_class(self) -> Type[BaseGatewayComponent]:
        return __GATEWAY_NAME_PASCAL_CASE__GatewayComponent
```
It extends `BaseGatewayApp` (`templates/gateway_app_template.py:141`), imports the component from `.component` (`templates/gateway_app_template.py:144`), and merges `SPECIFIC_APP_SCHEMA_PARAMS` with the base schema for the yaml `app_config` section (`templates/gateway_app_template.py:160-163`).

Component class (`templates/gateway_component_template.py:249-376`): subclasses `BaseGatewayComponent` (`templates/gateway_component_template.py:221,249`), declares empty `config_parameters`/`input_schema`/`output_schema` in `info` (`templates/gateway_component_template.py:242-246`), and stubs GDK hooks `_start_listener` (`templates/gateway_component_template.py:275-302`), `_stop_listener` (`templates/gateway_component_template.py:345-375`), `_extract_initial_claims` returning `{"id": "placeholder_user_identity", "source": "placeholder"}` (`templates/gateway_component_template.py:377-419`), and `_translate_external_input` returning `(target_agent_name, a2a_parts, external_request_context)` (`templates/gateway_component_template.py:421-457`). File truncated at chunk line 464; contents past `_translate_external_input` setup are not in evidence.

Gateway config (`templates/gateway_config_template.yaml:479-507`):
```yaml
apps:
  - name: __GATEWAY_NAME_SNAKE_CASE___gateway_app
    app_base_path: .
    app_module: src.__GATEWAY_NAME_SNAKE_CASE__.app
    broker:
      <<: *broker_connection
    app_config:
      namespace: __APP_CONFIG_NAMESPACE__
      gateway_id: __GATEWAY_ID__
      artifact_service: __ARTIFACT_SERVICE__
      system_purpose: >
        __SYSTEM_PURPOSE__
      response_format: >
        __RESPONSE_FORMAT__
```

## Proxy template
`templates/proxy_template.yaml:1483-1534` proxies external A2A agents without custom code:

```yaml
apps:
  - name: "__PROXY_NAME____app"
    app_base_path: .
    app_module: solace_agent_mesh.agent.proxies.a2a.app
    broker:
      <<: *broker_connection
    app_config:
      namespace: ${NAMESPACE}
      artifact_service:
        type: "filesystem"
        base_path: "/tmp/samv2"
        artifact_scope: namespace
      artifact_handling_mode: "reference"
      discovery_interval_seconds: 5
      proxied_agents:
        - name: "HelloWorld"
          url: "http://localhost:9999"
        - name: "AnalysisAgent"
          url: "http://127.0.0.1:10001"
```

| Flag | File:line | Value / meaning |
|---|---|---|
| `artifact_handling_mode` | `templates/proxy_template.yaml:1505` | `"reference"` sends `artifact://` URI; `"embed"` sends base64 content (`templates/proxy_template.yaml:1502-1504`) |
| `discovery_interval_seconds` | `templates/proxy_template.yaml:1509` | `5`; `0` disables periodic agent-card re-fetch (`templates/proxy_template.yaml:1507-1508`) |
| `proxied_agents[].authentication` | `templates/proxy_template.yaml:1529-1531` | Optional `type: static_bearer` + `token: ${SECURE_AGENT_TOKEN}` (commented example) |
| `proxied_agents[].request_timeout_seconds` | `templates/proxy_template.yaml:1532` | Optional per-agent timeout, e.g. `180` (commented) |
| `use_agent_card_url` | `templates/proxy_template.yaml:1533-1534` | Default true uses card URL; false forces configured URL (commented) |

## Plugin scaffolding
Seven plugin templates share a metadata header (`Name`, `Version`, `Description`, `Author` at e.g. `templates/plugin_agent_config_template.yaml:694-698`) and `__PLUGIN_*__` / `__COMPONENT_*__` placeholders (`templates/plugin_agent_config_template.yaml:701-705`).

| Template file | App / artifact | Key evidence |
|---|---|---|
| `plugin_agent_config_template.yaml` (124 lines) | `solace_agent_mesh.agent.sac.app`, inline `shared_config` with `broker_connection`, `general_model` (LiteLLM `model`/`api_base`/`api_key`), memory `session_service`, filesystem `artifact_service` | `templates/plugin_agent_config_template.yaml:714-760` |
| `plugin_tool_config_template.yaml` (111 lines) | Same agent module; adds commented `tool_type: python` examples (`component_module: __PLUGIN_SNAKE_CASE_NAME__.tools`, `function_name: example_text_processor_tool` / `example_file_creator_tool`) | `templates/plugin_tool_config_template.yaml:1066-1077` |
| `plugin_gateway_config_template.yaml` (61 lines) | `app_module: __PLUGIN_SNAKE_CASE_NAME__.app`, `gateway_id: __COMPONENT_KEBAB_CASE_NAME__-gw-01`, shared `system_purpose`/`response_format` chatbot text | `templates/plugin_gateway_config_template.yaml:907-929` |
| `plugin_workflow_config_template.yaml` (135 lines) | `app_module: solace_agent_mesh.workflow.app`, no `models` section (nodes delegate to agents), `max_workflow_execution_time_seconds: 600`, `default_node_timeout_seconds: 120` | `templates/plugin_workflow_config_template.yaml:1366-1395` |
| `plugin_custom_config_template.yaml` (27 lines) | Bare `__PLUGIN_SNAKE_CASE_NAME__: {}` plus inline `broker_connection` | `templates/plugin_custom_config_template.yaml:839-849` |
| `plugin_custom_template.py` (10 lines) | `class __COMPONENT_PASCAL_CASE_NAME__` with `template_function(self)` placeholder | `templates/plugin_custom_template.py:857-864` |
| `plugin_tools_template.py` (225 lines) | `example_text_processor_tool(text_input, uppercase=False, tool_context, tool_config)` and `example_text_file_creator_tool(filename, content, ...)` via `save_artifact_with_metadata` | `templates/plugin_tools_template.py:1119-1158` |

Workflow DAG shape (`templates/plugin_workflow_config_template.yaml:1397-1467`): `workflow.version: "1.0.0"`, `inputSchema` requiring `input_text`, `outputSchema` requiring `result`, node types `agent`/`switch`/`loop`/`map`/`workflow` (`templates/plugin_workflow_config_template.yaml:1424-1429`), template expressions `{{workflow.input.<field>}}` and `{{<node_id>.output.<field>}}` (`templates/plugin_workflow_config_template.yaml:1431-1433`), example node `process_input` of `type: agent` (`templates/plugin_workflow_config_template.yaml:1436-1441`), and `outputMapping: {result: "{{process_input.output.result}}"}` (`templates/plugin_workflow_config_template.yaml:1454-1455`).

Tool-template behavior: `example_text_processor_tool` reads `prefix` from `tool_config` (default `"Processed: "`) and optionally uppercases (`templates/plugin_tools_template.py:1133-1140`); `example_text_file_creator_tool` forces a `.txt` suffix, builds `metadata_dict` (`description`, `source_tool`, `original_requested_filename`, `creation_timestamp_iso`, `content_character_count`), and calls `save_artifact_with_metadata` with `DEFAULT_SCHEMA_MAX_KEYS` (`templates/plugin_tools_template.py:1202-1234`).

Packaging companions: `templates/plugin_pyproject_template.toml:935-966` (hatchling build, `type = "__PLUGIN_META_DATA_TYPE__"`, `name/version/authors/description`, wheel `packages = ["src/__PLUGIN_SNAKE_CASE_NAME__"]`, force-includes `config.yaml`, `README.md`, `pyproject.toml`); `templates/plugin_readme_template.md:972-983` (`# __PLUGIN_PASCAL_CASE_NAME__ SAM Plugin` plus `sam plugin add <your-new-component-name> --plugin __PLUGIN_KEBAB_CASE_NAME__`).

## Shared, runtime, and observability templates
`templates/shared_config.yaml` (99 lines) is `!include`d by agent, orchestrator, gateway, proxy, and webui configs (e.g. `templates/agent_template.yaml:16`, `templates/webui.yaml:1649`):

```yaml
shared_config:
  - broker_connection: &broker_connection
      dev_mode: ${SOLACE_DEV_MODE, false}
      broker_url: ${SOLACE_BROKER_URL, ws://localhost:8008}
      broker_username: ${SOLACE_BROKER_USERNAME, default}
      broker_password: ${SOLACE_BROKER_PASSWORD, default}
      broker_vpn: ${SOLACE_BROKER_VPN, default}
      temporary_queue: ${USE_TEMPORARY_QUEUES, true}
```
Model anchors: `planning: &planning_model` (`__PLANNING_MODEL_CONFIG__`, `templates/shared_config.yaml:1551-1552`), `general: &general_model` (`__GENERAL_MODEL_CONFIG__`, `templates/shared_config.yaml:1554-1555`), `image_gen` (`IMAGE_MODEL_NAME`/`IMAGE_SERVICE_ENDPOINT`/`IMAGE_SERVICE_API_KEY`, `templates/shared_config.yaml:1557-1564`), `report_gen` (`LLM_REPORT_MODEL_NAME`, `templates/shared_config.yaml:1566-1573`), `multimodal: &multimodal_model`, plus OAuth client-credentials variants `oauth_planning`/`oauth_general` with `oauth_token_url`, `oauth_client_id`, `oauth_client_secret`, `oauth_scope`, `oauth_token_refresh_buffer_seconds` (`templates/shared_config.yaml:1578-1611`). Service anchors: memory `session_service` (`PERSISTENT`), parameterized filesystem `artifact_service` (`type: "__DEFAULT_ARTIFACT_SERVICE_TYPE__"`, `artifact_scope: __DEFAULT_ARTIFACT_SERVICE_SCOPE__`), `data_tools_config` (`sqlite_memory_threshold_mb: 100`, `max_result_preview_rows: 50`, `max_result_preview_bytes: 4096`), and `auto_summarization` (`compaction_percentage: ${SAM_COMPACTION_PERCENTAGE, 0.25}`) (`templates/shared_config.yaml:1613-1637`).

| Runtime template | Module / log | Distinctive config |
|---|---|---|
| `templates/webui.yaml` (212 lines) | `solace_agent_mesh.gateway.http_sse.app`, `webui_app.log` (`templates/webui.yaml:1643-1654`) | `model: *general_model` + `model_provider: ["general"]` (`templates/webui.yaml:1663-1665`), `gateway_id: ${WEBUI_GATEWAY_ID}`, `fastapi_host/port`, `cors_allowed_origins`, `platform_service.url`, OAuth flags, `sse_max_queue_size: ${SSE_MAX_QUEUE_SIZE, 200}`, `visualization/task_logger_queue_size: 600`, `task_logging` hybrid buffer, `frontend_feature_enablement`, `background_tasks.default_timeout_ms: 3600000`, `speech` STT azure + TTS `${TTS_PROVIDER, gemini}` with Azure/Gemini voice lists (`templates/webui.yaml:1669-1849`) |
| `templates/eval_backend_template.yaml` (57 lines) | `sam_rest_gateway.app`, `eval_backend.log`, no shared include (inline broker block) (`templates/eval_backend_template.yaml:73-91`) | `session_secret_key: ${SESSION_SECRET_KEY, please_change_me_in_production}`, filesystem `artifact_service` (`/tmp/samv2`, `artifact_scope: namespace`), `enforce_authentication: false`, `default_user_identity: "eval-user"`, `sync_mode_timeout_seconds: 300`, REST host/port + CORS, `enable_embed_resolution`, `gateway_artifact_content_limit_bytes: 10000000` (`templates/eval_backend_template.yaml:93-112`) |
| `templates/platform.yaml` (51 lines) | `solace_agent_mesh.services.platform.app`, `platform_service.log` (`templates/platform.yaml:642-653`) | `database_url: "${PLATFORM_DATABASE_URL, sqlite:///platform.db}"`, `model_provider: [general]`, `fastapi_host/port` (`localhost:8001`), `max_message_size_bytes: 10000000`, OAuth/external-auth flags, `deployment_timeout_minutes: 5`, `deployment_check_interval_seconds: 60`, `heartbeat_timeout_seconds: 90` (`templates/platform.yaml:658-689`) |
| `templates/logging_config_template.yaml` (49 lines) | dictConfig `version: 1` | `simpleFormatter` / `coloredFormatter` (`solace_ai_connector.logging.ColoredFormatter`) / `jsonFormatter` (pythonjsonlogger, `timestamp` field), `streamHandler` (stdout) + `rotatingFileHandler` (`${LOGGING_FILE_NAME, sam.log}`, `maxBytes: 52428800`, `backupCount: 10`), loggers `solace_ai_connector`/`solace_agent_mesh`/`sam_trace`, root `${LOGGING_ROOT_LEVEL, WARNING}` (`templates/logging_config_template.yaml:513-560`) |

**Covers:** `templates/agent_template.yaml`, `templates/eval_backend_template.yaml`, `templates/gateway_app_template.py`, `templates/gateway_component_template.py` (truncated in chunk at the `_translate_external_input` stub), `templates/gateway_config_template.yaml`, `templates/logging_config_template.yaml`, `templates/main_orchestrator.yaml`, `templates/platform.yaml`, `templates/plugin_agent_config_template.yaml`, `templates/plugin_custom_config_template.yaml`, `templates/plugin_custom_template.py`, `templates/plugin_gateway_config_template.yaml`, `templates/plugin_pyproject_template.toml`, `templates/plugin_readme_template.md`, `templates/plugin_tool_config_template.yaml`, `templates/plugin_tools_template.py`, `templates/plugin_workflow_config_template.yaml`, `templates/proxy_template.yaml`, `templates/shared_config.yaml`, `templates/webui.yaml`
