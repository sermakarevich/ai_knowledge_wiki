[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Preset
**In one sentence:** The `preset/` component provides ready-made YAML configurations, agent definitions, and environment defaults for running a Solace Agent Mesh deployment.
## Key points
- `preset/` contains 9 source files covering basic agents, specialist agents, shared config, env template, and logging config (`preset/agents/basic/main_orchestrator.yaml:6`, `preset/shared_config.yaml:484`).
- `preset/agents/basic/main_orchestrator.yaml` defines the `OrchestratorAgent` (`preset/agents/basic/main_orchestrator.yaml:29`) with `supports_streaming: true` (`preset/agents/basic/main_orchestrator.yaml:28`), planning-model reference `*planning_model` (`preset/agents/basic/main_orchestrator.yaml:31`), and `request_timeout_seconds: 600` with `allow_list: ["*"]` (`preset/agents/basic/main_orchestrator.yaml:88`).
- `preset/agents/basic/platform.yaml` defines the `platform_service_app` using `solace_agent_mesh.services.platform.app` (`preset/agents/basic/platform.yaml:110`) with `fastapi_host`/`fastapi_port` defaults (`preset/agents/basic/platform.yaml:120`), CORS origins for ports 3000/8000 (`preset/agents/basic/platform.yaml:122`), and deployment/heartbeat timeouts (`preset/agents/basic/platform.yaml:133`).
- `preset/agents/basic/webui.yaml` defines the `a2a_webui_app` gateway using `solace_agent_mesh.gateway.http_sse.app` (`preset/agents/basic/webui.yaml:154`) with persistent session service (`preset/agents/basic/webui.yaml:164`), platform-service URL default `http://localhost:8001` (`preset/agents/basic/webui.yaml:170`), and frontend passthrough keys (`preset/agents/basic/webui.yaml:205`).
- Specialist agents `MarkitdownAgent` (`preset/agents/markitdown_agents.yaml:234`), `MermaidAgent` (`preset/agents/mermaid_agents.yaml:295`), and `WebAgent` (`preset/agents/web_agents.yaml:362`) all use `solace_agent_mesh.agent.sac.app` (`preset/agents/mermaid_agents.yaml:289`), `artifact_handling_mode: "reference"` (`preset/agents/web_agents.yaml:384`), and `agent_discovery: { enabled: false }` with empty `allow_list: []` (`preset/agents/markitdown_agents.yaml:269`).
- `preset/shared_config.yaml` defines reusable YAML anchors `*broker_connection` (`preset/shared_config.yaml:488`), `*planning_model` / `*general_model` (`preset/shared_config.yaml:497`), `*default_artifact_service` (`preset/shared_config.yaml:568`), and `*default_data_tools_config` (`preset/shared_config.yaml:574`), all included via `!include ../../shared_config.yaml` (`preset/agents/basic/main_orchestrator.yaml:17`).
- `preset/env-template` declares required `LLM_SERVICE_*` variables (`preset/env-template:404`) and defaulted broker/namespace/FastAPI values (`preset/env-template:410`), while `preset/logging_config.yaml` configures `simpleFormatter`/`jsonFormatter` (`preset/logging_config.yaml:441`), stream plus rotating-file handlers (`preset/logging_config.yaml:450`), and `WARNING` root level (`preset/logging_config.yaml:477`).
---
## Basic agents
Orchestrator (`preset/agents/basic/main_orchestrator.yaml:6`), platform service (`preset/agents/basic/platform.yaml:93`), and WebUI gateway (`preset/agents/basic/webui.yaml:139`) form the default runnable mesh.

Orchestrator app block (`preset/agents/basic/main_orchestrator.yaml:19`):
```
  - name: orchestrator-agent_app
    app_base_path: .
    app_module: solace_agent_mesh.agent.sac.app
    broker:
      <<: *broker_connection
```

Orchestrator `app_config` exact keys (`preset/agents/basic/main_orchestrator.yaml:26`):
```
      namespace: ${NAMESPACE}
      supports_streaming: true
      agent_name: "OrchestratorAgent"
      display_name: "Orchestrator"
      model: *planning_model
      model_provider:
        - "planning"
```

Orchestrator instruction strategies (`preset/agents/basic/main_orchestrator.yaml:35`):
```
      instruction: |
        You are the Orchestrator Agent within an AI agentic system. Your primary responsibilities are to:
        1. Process tasks received from external sources via the system Gateway.
        2. Analyze each task to determine the optimal execution strategy:
           a. Single Agent Delegation: If the task can be fully addressed by a single peer agent (based on their declared capabilities/description), delegate the task to that agent.
           b. Multi-Agent Coordination: If task completion requires a coordinated effort from multiple peer agents: first, devise a logical execution plan (detailing the sequence of agent invocations and any necessary data handoffs). Then, manage the execution of this plan, invoking each agent in the defined order.
           c. Direct Execution: If the task is not suitable for delegation (neither to a single agent nor a multi-agent sequence) and falls within your own capabilities, execute the task yourself.
```

Orchestrator services and tools (`preset/agents/basic/main_orchestrator.yaml:50`):
```
      session_service:
        type: "${PERSISTENCE_TYPE, sql}"
        database_url: "${ORCHESTRATOR_DATABASE_URL, sqlite:///orchestrator-agent.db}"
        default_behavior: "PERSISTENT"
      artifact_service: *default_artifact_service
      artifact_handling_mode: "reference"
      enable_embed_resolution: true
      enable_artifact_content_instruction: true
      data_tools_config: *default_data_tools_config
      tools:
        - group_name: artifact_management
          tool_type: builtin-group
        - tool_type: builtin-group
          group_name: "data_analysis"
```

Orchestrator discovery and communication (`preset/agents/basic/main_orchestrator.yaml:83`):
```
      agent_card_publishing:
        interval_seconds: 10
      agent_discovery:
        enabled: true
      inter_agent_communication:
        allow_list: ["*"]
        request_timeout_seconds: 600
```

Platform app block (`preset/agents/basic/platform.yaml:107`):
```
  - name: platform_service_app
    app_base_path: .
    app_module: solace_agent_mesh.services.platform.app
    broker:
      <<: *broker_connection
```

| Platform `app_config` key (`preset/agents/basic/platform.yaml:115`) | Value / default |
|---|---|
| `namespace` | `${NAMESPACE}` |
| `database_url` | `"${PLATFORM_DATABASE_URL, sqlite:///platform.db}"` |
| `model_provider` | `- general` |
| `fastapi_host` | `${PLATFORM_API_HOST, localhost}` |
| `fastapi_port` | `${PLATFORM_API_PORT, 8001}` |
| `max_message_size_bytes` | `${MAX_MESSAGE_SIZE_BYTES, 10000000}` |
| `external_auth_provider` | `${EXTERNAL_AUTH_PROVIDER, generic}` |
| `frontend_use_authorization` | `${FRONTEND_USE_AUTHORIZATION, false}` |
| `deployment_timeout_minutes` | `${DEPLOYMENT_TIMEOUT_MINUTES, 5}` |
| `deployment_check_interval_seconds` | `${DEPLOYMENT_CHECK_INTERVAL, 60}` |
| `heartbeat_timeout_seconds` | `${HEARTBEAT_TIMEOUT_SECONDS, 90}` |

WebUI app block (`preset/agents/basic/webui.yaml:152`):
```
  - name: a2a_webui_app
    app_base_path: .
    app_module: solace_agent_mesh.gateway.http_sse.app
    broker:
      <<: *broker_connection
```

WebUI gateway keys (`preset/agents/basic/webui.yaml:160`):
```
      namespace: ${NAMESPACE}
      session_secret_key: "${SESSION_SECRET_KEY}"
      session_service:
        type: "${PERSISTENCE_TYPE, sql}"
        database_url: "${WEB_UI_GATEWAY_DATABASE_URL, sqlite:///webui-gateway.db}"
        default_behavior: "PERSISTENT"
      platform_service:
        url: "${PLATFORM_SERVICE_URL, http://localhost:8001}"
      artifact_service: *default_artifact_service
      model: *general_model
      model_provider:
        - "general"
      gateway_id: ${WEBUI_GATEWAY_ID}
      fastapi_host: ${FASTAPI_HOST}
      fastapi_port: ${FASTAPI_PORT}
```

WebUI embed/limits (`preset/agents/basic/webui.yaml:186`):
```
      enable_embed_resolution: ${ENABLE_EMBED_RESOLUTION}
      gateway_artifact_content_limit_bytes: ${GATEWAY_ARTIFACT_LIMIT_BYTES, 10000000}
      sse_max_queue_size: ${SSE_MAX_QUEUE_SIZE, 200}
```

WebUI frontend passthrough (`preset/agents/basic/webui.yaml:205`):
```
      frontend_welcome_message: ${FRONTEND_WELCOME_MESSAGE, "Hello, how can I assist you?"}
      frontend_disclaimer_text: ${FRONTEND_DISCLAIMER_TEXT, ""}
      frontend_bot_name: ${FRONTEND_BOT_NAME, Solace Agent Mesh}
      frontend_collect_feedback: ${FRONTEND_COLLECT_FEEDBACK, false}
      frontend_logo_url: "${WEBUI_FRONTEND_LOGO_URL}"
```

## Specialist agents
Markitdown (`preset/agents/markitdown_agents.yaml:213`), Mermaid (`preset/agents/mermaid_agents.yaml:274`), and Web (`preset/agents/web_agents.yaml:342`) agents share the SAC app module, filesystem artifact service, and isolated discovery settings.

Common pattern (`preset/agents/markitdown_agents.yaml:225`, `preset/agents/mermaid_agents.yaml:287`, `preset/agents/web_agents.yaml:355`):
```
  - name: markitdown_agent_app
    app_base_path: .
    app_module: solace_agent_mesh.agent.sac.app
    broker:
      <<: *broker_connection
```

| Agent (`preset/agents/markitdown_agents.yaml:234`, `preset/agents/mermaid_agents.yaml:295`, `preset/agents/web_agents.yaml:362`) | `agent_name` / `display_name` | Instruction excerpt | Tool |
|---|---|---|---|
| Markitdown | `MarkitdownAgent` / `Markdown Agent` | `convert various file types (like PDF, DOCX, XLSX, HTML, CSV, PPTX, ZIP) to Markdown` (`preset/agents/markitdown_agents.yaml:239`) | `convert_file_to_markdown` + `artifact_management` (`preset/agents/markitdown_agents.yaml:244`) |
| Mermaid | `MermaidAgent` / `Mermaid Diagram Agent` | `The MermaidAgent can generate PNG images from Mermaid diagram syntax` (`preset/agents/mermaid_agents.yaml:300`) | `mermaid_diagram_generator` + `artifact_management` (`preset/agents/mermaid_agents.yaml:313`) |
| Web | `WebAgent` / `Web Content Agent` | `You are an agent that can fetch content from web URLs using the 'web_request' tool` (`preset/agents/web_agents.yaml:368`) | `web_request` + `artifact_management` (`preset/agents/web_agents.yaml:374`) |

Mermaid tool contract (`preset/agents/mermaid_agents.yaml:309`):
```
        Use the 'mermaid_diagram_generator' tool to create the PNG image.
        The tool accepts 'mermaid_syntax' (the diagram code) and an optional 'output_filename'.
        The generated image will be saved as a PNG artifact.
```

All three use reference artifacts, embed resolution, and per-agent SQLite defaults (`preset/agents/markitdown_agents.yaml:249`, `preset/agents/mermaid_agents.yaml:318`, `preset/agents/web_agents.yaml:379`):
```
      session_service:
        type: "${PERSISTENCE_TYPE, sql}"
        database_url: "${AGENT_MARKITDOWN_DATABASE_URL, sqlite:///markitdown-agent.db}"
        default_behavior: "PERSISTENT"
      artifact_service: *default_artifact_service
      artifact_handling_mode: "reference"
      enable_embed_resolution: true
      enable_artifact_content_instruction: true
```
Mermaid uses `"${AGENT_MERMAID_DATABASE_URL, sqlite:///mermaid-agent.db}"` (`preset/agents/mermaid_agents.yaml:320`) and Web uses `"${AGENT_WEB_DATABASE_URL, sqlite:///web-agent.db}"` (`preset/agents/web_agents.yaml:381`).

Isolation settings (`preset/agents/mermaid_agents.yaml:336`, `preset/agents/web_agents.yaml:395`, `preset/agents/markitdown_agents.yaml:268`):
```
      agent_card_publishing: { interval_seconds: 10 }
      agent_discovery: { enabled: false }
      inter_agent_communication:
        allow_list: []
```

## Shared config anchors
`preset/shared_config.yaml` (`preset/shared_config.yaml:484`) is included by basic agents via `!include ../../shared_config.yaml` (`preset/agents/basic/main_orchestrator.yaml:17`) and by specialist agents via `!include ../shared_config.yaml` (`preset/agents/markitdown_agents.yaml:223`).

Broker anchor (`preset/shared_config.yaml:488`):
```
  - broker_connection: &broker_connection
      dev_mode: ${SOLACE_DEV_MODE, false}
      broker_url: ${SOLACE_BROKER_URL, ws://localhost:8008}
      broker_username: ${SOLACE_BROKER_USERNAME, default}
      broker_password: ${SOLACE_BROKER_PASSWORD, default}
      broker_vpn: ${SOLACE_BROKER_VPN, default}
      temporary_queue: ${USE_TEMPORARY_QUEUES, true}
```

| Model anchor (`preset/shared_config.yaml:496`) | Anchor name | `model` / `api_base` / `api_key` |
|---|---|---|
| `planning` | `&planning_model` | `${LLM_SERVICE_PLANNING_MODEL_NAME}` / `${LLM_SERVICE_ENDPOINT}` / `${LLM_SERVICE_API_KEY}` (`preset/shared_config.yaml:497`) |
| `general` | `&general_model` | `${LLM_SERVICE_GENERAL_MODEL_NAME}` / `${LLM_SERVICE_ENDPOINT}` / `${LLM_SERVICE_API_KEY}` (`preset/shared_config.yaml:509`) |
| `image_gen` | `&image_generation_model` | `${IMAGE_MODEL_NAME}` / `${IMAGE_SERVICE_ENDPOINT}` / `${IMAGE_SERVICE_API_KEY}` (`preset/shared_config.yaml:518`) |
| `report_gen` | `&report_generation_model` | `${LLM_REPORT_MODEL_NAME}` / `${LLM_SERVICE_ENDPOINT}` / `${LLM_SERVICE_API_KEY}` (`preset/shared_config.yaml:527`) |
| `multimodal` / `gemini_pro` | `&multimodal_model` / `&gemini_pro_model` | `"gemini-2.5-flash-preview-04-17"` / `"gemini-2.5-pro-exp-03-25"` (`preset/shared_config.yaml:536`) |
| `oauth_planning` / `oauth_general` | `&oauth_planning_model` / `&oauth_general_model` | `${LLM_SERVICE_OAUTH_PLANNING_MODEL_NAME}` / `${LLM_SERVICE_OAUTH_ENDPOINT}` plus `oauth_token_url`, `oauth_client_id`, `oauth_client_secret`, `oauth_scope`, `oauth_token_refresh_buffer_seconds` (`preset/shared_config.yaml:540`) |

Services anchors (`preset/shared_config.yaml:566`):
```
  - services:
    # Default artifact service configuration
    artifact_service: &default_artifact_service
      type: "filesystem"
      base_path: "/tmp/samv2"
      artifact_scope: namespace
    # Default data tools configuration
    data_tools_config: &default_data_tools_config
      sqlite_memory_threshold_mb: 100
      max_result_preview_rows: 50
      max_result_preview_bytes: 4096
```

## Env template and logging config
`preset/env-template` (`preset/env-template:401`) lists required versus defaulted variables; `preset/logging_config.yaml` (`preset/logging_config.yaml:435`) sets formatters, handlers, and logger levels.

Required LLM variables (`preset/env-template:404`):
```
LLM_SERVICE_ENDPOINT=
LLM_SERVICE_API_KEY=
LLM_SERVICE_PLANNING_MODEL_NAME=
LLM_SERVICE_GENERAL_MODEL_NAME=
```

| Defaulted variable (`preset/env-template:410`) | Default |
|---|---|
| `NAMESPACE` | `"sam/"` |
| `SOLACE_BROKER_URL` | `"ws://localhost:8008"` |
| `SOLACE_BROKER_VPN` | `"default"` |
| `SOLACE_BROKER_USERNAME` | `"default"` |
| `SOLACE_BROKER_PASSWORD` | `"default"` |
| `SOLACE_DEV_MODE` | `"True"` |
| `SESSION_SECRET_KEY` | `"replace_with_your_secret_key"` |
| `FASTAPI_HOST` | `"127.0.0.1"` |
| `FASTAPI_PORT` | `"8000"` |
| `FASTAPI_HTTPS_PORT` | `"8443"` |

OAuth defaults (`preset/env-template:423`):
```
LLM_SERVICE_OAUTH_TOKEN_URL=""
LLM_SERVICE_OAUTH_CLIENT_ID=""
LLM_SERVICE_OAUTH_CLIENT_SECRET=""
LLM_SERVICE_OAUTH_SCOPE=""
LLM_SERVICE_OAUTH_CA_CERT_PATH=""
LLM_SERVICE_OAUTH_TOKEN_REFRESH_BUFFER_SECONDS="300"
LLM_SERVICE_OAUTH_PLANNING_MODEL_NAME=""
LLM_SERVICE_OAUTH_GENERAL_MODEL_NAME=""
LLM_SERVICE_OAUTH_ENDPOINT=""
```

Logging formatters and handlers (`preset/logging_config.yaml:441`):
```
formatters:
  simpleFormatter:
    format: "%(asctime)s | %(levelname)-5s | %(threadName)s | %(name)s | %(message)s"
  jsonFormatter:
    "()": pythonjsonlogger.json.JsonFormatter
    format: "%(timestamp)s %(levelname)s %(threadName)s %(name)s %(message)s"
    timestamp: "timestamp"
handlers:
  streamHandler:
    class: logging.StreamHandler
    formatter: simpleFormatter
    stream: ext://sys.stdout
  rotatingFileHandler:
    class: logging.handlers.RotatingFileHandler
    formatter: simpleFormatter
    filename: ${LOGGING_FILE_NAME, sam.log}
    mode: a
    maxBytes: 52428800
    backupCount: 10
```

Logger levels (`preset/logging_config.yaml:464`):
```
loggers:
  solace_ai_connector:
    level: INFO
    handlers: []
  solace_agent_mesh:
    level: INFO
    handlers: []
  sam_trace:
    level: INFO
    handlers: []
root:
  level: WARNING
  handlers:
    - streamHandler
    - rotatingFileHandler
```

**Covers:** `preset/agents/basic/main_orchestrator.yaml`, `preset/agents/basic/platform.yaml`, `preset/agents/basic/webui.yaml`, `preset/agents/markitdown_agents.yaml`, `preset/agents/mermaid_agents.yaml`, `preset/agents/web_agents.yaml`, `preset/env-template`, `preset/logging_config.yaml`, `preset/shared_config.yaml`
