[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` tree provides copy-paste YAML configurations and one Python helper that show how to wire agents, gateways, workflows, services, logging, and shared broker/model defaults on the Solace event mesh.
## Key points
- Provides 40 sample files spanning `a2a_proxy_example.yaml`, `agents/`, `gateways/`, `logging/`, `services/`, `shared_config.yaml`, `sample_tools.py`, and `workflows/` (09-examples.md:5).
- The A2A proxy example exposes external A2A-over-HTTPS agents on the mesh via `proxied_agents` with per-agent `name`, `url`, `authentication`, `request_timeout_seconds`, and `ssl_verify` (examples/a2a_proxy_example.yaml:55).
- Agent examples share one pattern: `app_module: solace_agent_mesh.agent.sac.app` plus `namespace`, `agent_name`, `model`, `instruction`, `tools`, `session_service`, `artifact_service`, `agent_card`, and `inter_agent_communication` (examples/agents/a2a_agents_example.yaml:151).
- Gateway examples cover event-mesh, MCP, REST, Slack, webhook, WebUI, and test gateway+workflow pairs, each setting `namespace`, `gateway_id`/`gateway_adapter`, and an `artifact_service` (examples/gateways/event_mesh_gateway_example.yaml:10).
- Workflow examples demonstrate `agent`, `map`, `loop`, `switch`, and nested `workflow` nodes with `depends_on`, `cases`/`default`, `input` templating (`{{workflow.input...}}`), and `output_mapping` (examples/agents/new_node_types_test.yaml:1668).
- `shared_config.yaml` centralizes `broker_connection`, named models (`planning`, `general`, `image_gen`, `image_describe`, `audio_transcription`, `report_gen`, `multimodal`, OAuth variants), and default `session_service` / `artifact_service` / `data_tools_config` / `auto_summarization` anchors (examples/shared_config.yaml:122).
- `sample_tools.py` shows the custom-tool contract with `calculate_square(number: float)` and artifact-backed `create_file(filename, mimeType, content, return_immediately, tool_context)` (examples/sample_tools.py:7).
---
## A2A proxy (`a2a_proxy_example.yaml`)
Single app `a2a_proxy_app` using `app_module: src.solace_agent_mesh.agent.proxies.a2a.app` (examples/a2a_proxy_example.yaml:25). Key config:

```yaml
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

| Parameter | Meaning (from comments) |
|---|---|
| `artifact_service.type` / `base_path` / `artifact_scope` | Where the proxy stores artifacts received from downstream agents before forwarding (examples/a2a_proxy_example.yaml:36) |
| `artifact_handling_mode` | `"reference"` sends `artifact://` URI; `"embed"` sends full content base64-encoded (examples/a2a_proxy_example.yaml:44) |
| `discovery_interval_seconds` | Seconds between re-fetching downstream agent cards; `0` disables (examples/a2a_proxy_example.yaml:48) |
| `proxied_agents[].authentication` | Optional e.g. `type: "static_bearer"`, `token: "${SECURE_AGENT_TOKEN}"` (examples/a2a_proxy_example.yaml:65) |
| `proxied_agents[].request_timeout_seconds` | Per-agent timeout, e.g. `180` (examples/a2a_proxy_example.yaml:68) |
| `proxied_agents[].ssl_verify` | `false` allows self-signed certs; development/testing only (examples/a2a_proxy_example.yaml:75) |

## Agents (`agents/`)
### General shape
Every agent app sets `app_base_path: .`, `broker: {<<: *broker_connection}`, and `app_config.namespace: ${NAMESPACE}` (examples/agents/a2a_agents_example.yaml:151). Common keys: `supports_streaming`, `agent_name`, `display_name`, `model` (`*planning_model` / `*general_model`), `model_provider`, `instruction`, `tools`, `session_service`, `artifact_service`, `artifact_handling_mode`, `enable_embed_resolution`, `enable_artifact_content_instruction`, `agent_card`, `agent_card_publishing`, `agent_discovery`, `inter_agent_communication` (examples/agents/a2a_agents_example.yaml:158).

### Builtin-tool agents
- `MarkitdownAgent` uses `convert_file_to_markdown` + `artifact_management` group; input `["text", "file"]`, output `["text", "file"]` (examples/agents/a2a_agents_example.yaml:161).
- `MermaidAgent` uses `mermaid_diagram_generator` tool with `mermaid_syntax` and optional `output_filename` params (examples/agents/a2a_agents_example.yaml:226).
- `WebAgent` uses `web_request` tool and adds `auto_summarization: *default_auto_summarization` with `request_timeout_seconds: 120` (examples/agents/a2a_agents_example.yaml:282).
- `MultiModalAgent` bundles `text_to_speech`, `multi_speaker_text_to_speech`, `create_image_from_description`, `describe_image`, `select_voice`, `concatenate_audio`, `transcribe_audio`, `time_delay` plus `artifact_management`; TTS defaults include `model: "gemini-2.5-flash-preview-tts"`, `voice_name: "Kore"`, `language: "en-US"`, `output_format: "mp3"` and a `voice_tone_mapping` table (e.g. `firm: ["Kore", "Orus", "Alnilam"]`) (examples/agents/a2a_multimodal_example.yaml:854).
- `ResearchAgent` combines `web_search` group (`tavily_api_key`, `exa_api_key`, `brave_api_key`, `google_search_api_key`, `google_cse_id`) with `deep_research` (`max_iterations: 5`, `max_runtime_seconds: 300`, `sources: ["web"]`, `max_response_size_bytes: 5242880`) and returns reports via `«artifact_return:{{response_artifact.filename}}:{{response_artifact.version}}»` (examples/agents/research_agent.yaml:3057).
- `DeepResearchAgent` sets `max_llm_calls_per_task: 30`, `enable_auto_continuation: true`, and instructs callers to pass the query AS-IS without pre-expansion (examples/agents/deep_research_agent.yaml:1266).
- `OrchestratorAgent` uses `sql` session service (`database_url: "${ORCHESTRATOR_DATABASE_URL, sqlite:///orchestrator-agent.db}"`), `local_file` identity service, `max_llm_calls_per_task: 25`, `request_timeout_seconds: 2000`, and `agent_discovery: {enabled: true}` with `allow_list: ["*"]` (examples/agents/orchestrator_example.yaml:1766).
- `S3BasicAgent` switches `artifact_service` to `type: "s3"` with `bucket_name: ${S3_BUCKET_NAME}`, `region: ${S3_REGION}`, `artifact_scope: namespace` (examples/agents/s3_artifact_storage_example.yaml:3204).

### MCP-backed agents
- Filesystem MCP: `connection_params: {type: stdio, command: "./node_modules/.bin/mcp-server-filesystem", args: ["/tmp/samv2"], timeout: 300}` plus `tool_output_save_threshold_bytes: 4000`, `tool_output_llm_return_max_bytes: 30000` (examples/agents/a2a_mcp_example.yaml:611).
- Playwright MCP: `command: "./node_modules/.bin/mcp-server-playwright"`, `args: ["--headless"]` (examples/agents/a2a_mcp_example.yaml:678).
- Atlassian SSE: `connection_params: {type: sse, url: "https://mcp.atlassian.com/v1/sse"}` with `Authorization: "Bearer ${ATLASSIAN_API_TOKEN}"` header variant, or OAuth2 `auth: {type: oauth2}` variant (examples/agents/a2a_atlassian_sse_example.yaml:423).
- Atlassian Docker stdio: `command: "podman"`, `args: ["run", "-i", "--rm", "-e", "CONFLUENCE_URL", ..., "ghcr.io/sooperset/mcp-atlassian:latest"]` with `environment_variables` mapping `CONFLUENCE_URL: ${CONFLUENCE_URL_ACTUAL}` etc., and `max_llm_calls_per_task: 15` (examples/agents/a2a_mcp_atlassian_docker_example.yaml:506).
- Remote MCP (`remote-mcp/`): Canva via `type: streamable-http`, `url: "https://mcp.canva.com/mcp"` with `auth: {type: oauth2}` and an inline `manifest` of tool schemas; Cloudflare via `type: sse`, `url: "https://graphql.mcp.cloudflare.com/sse"`; Stripe via `type: streamable-http`, `url: "https://mcp.stripe.com/"` (examples/agents/remote-mcp/mcp_canva.yaml:1856, examples/agents/remote-mcp/mcp_cloudflare.yaml:2076, examples/agents/remote-mcp/mcp_stripe.yaml:2656).

### Workflow test agents (`new_node_types_test.yaml`)
`EchoAgent`, `Classifier` (value `<10`→`A`, `<50`→`B`, `<100`→`C`, else `unknown`), `HandlerA/B/C/Default`, each ending with `«result:artifact=<artifact_name> status=success»` and `agent_card_publishing: {interval_seconds: 10}` (examples/agents/new_node_types_test.yaml:1369). The collocated `SwitchTestWorkflow` (`app_module: solace_agent_mesh.workflow.app`) shows:

```yaml
nodes:
  - id: classify
    type: agent
    agent_name: "Classifier"
    input:
      value: "{{workflow.input.value}}"
  - id: route_by_category
    type: switch
    depends_on: [classify]
    cases:
      - condition: "'{{classify.output.category}}' == 'A'"
        node: handle_a
    default: handle_default
```

## Gateways (`gateways/`)
| File | Adapter / module | Notable params |
|---|---|---|
| `event_mesh_gateway_example.yaml` | `sam_event_mesh_gateway.app`, `gateway_id: "event-mesh-gw-01"` | `event_mesh_broker_config` (`broker_url`, `broker_vpn`, `broker_username`, `broker_password`); `event_handlers[]` with `subscriptions[].topic` (`acme/events/>`), `qos: 1`, `input_expression`, `payload_encoding`, `payload_format`, `target_agent_name` / `target_workflow_name`, `structured_invocation.input_schema/output_schema`, `forward_context.correlation_id`; `output_handlers[]` with `topic_expression`, `payload_expression`, `max_file_size_for_base64_bytes: 5242880` (examples/gateways/event_mesh_gateway_example.yaml:3710) |
| `mcp_gateway_example.yaml` | `solace_agent_mesh.gateway.generic.app`, `gateway_adapter: sam_mcp_server_gateway_adapter.McpAdapter` | `adapter_config.transport: http`, `host: "localhost"`, `port: 8090`, `stream_responses: true`, `task_timeout_seconds: 300`, inline limits (`inline_image_max_bytes: 5242880`, `inline_audio_max_bytes: 10485760`, `inline_text_max_bytes: 1048576`, `inline_binary_max_bytes: 524288`), `enable_artifact_resources: true`, `include_tools: []` / `exclude_tools: []` (examples/gateways/mcp_gateway_example.yaml:3879) |
| `rest_gateway_example.yaml` | `sam_rest_gateway.app` | `rest_api_server_host: ${REST_API_HOST, 0.0.0.0}`, `rest_api_server_port: ${REST_API_PORT, 8080}`, `rest_api_https_port: ${REST_API_HTTPS_PORT, 1943}`, `ssl_keyfile` / `ssl_certfile` / `ssl_keyfile_password`, `sync_mode_timeout_seconds: 300`, `enforce_authentication: false` (examples/gateways/rest_gateway_example.yaml:4066) |
| `slack_gateway_example.yaml` | `solace_agent_mesh.gateway.generic.app`, `gateway_adapter: sam_slack_gateway_adapter.adapter.SlackAdapter` | `adapter_config.slack_bot_token`, `slack_app_token`, `slack_initial_status_message: ":thinking_face: Thinking..."`, `correct_markdown_formatting: true`, `feedback_enabled: true`; `default_agent_name: "OrchestratorAgent"`, `gateway_artifact_content_limit_bytes: 10000000`, `gateway_recursive_embed_depth: 3` (examples/gateways/slack_gateway_example.yaml:4129) |
| `test_gateway_workflow.yaml` | `SimpleEchoAgent` + `SimpleTestWorkflow` + `ErrorTestAgent` + `ErrorTestWorkflow` | Echo pattern `<<result:artifact=<artifact_name> status=success>>`; error agent must return `«result:artifact=none status=error message="..."»`; workflow node `type: agent` with `input: {data: "{{workflow.input}}"}` and `output_mapping: {result: "{{echo_step.output}}"}` (examples/gateways/test_gateway_workflow.yaml:4196) |
| `webhook_gateway_example.yaml`, `webui_gateway_example.yaml` | Gateway apps (see truncated note) | Chunk lists both files (211→270 lines); full contents truncated (09-examples.md:4393) |

## Services, logging, shared config, sample tools
- `services/platform_service_example.yaml`: `app_module: solace_agent_mesh.services.platform.app` with `database_url: "${PLATFORM_DATABASE_URL, sqlite:///platform.db}"`, `model: <<: *general_model`, `fastapi_host` / `fastapi_port` (defaults `localhost` / `8001`), `cors_allowed_origins`, `max_message_size_bytes` (default `10000000`), OAuth2 (`external_auth_service_url`, `external_auth_provider: generic`), `deployment_timeout_minutes` (5), `deployment_check_interval_seconds` (60), `heartbeat_timeout_seconds` (90) (examples/services/platform_service_example.yaml:5084).
- `logging/colored-logging-config.yaml`: `formatters` (`simpleFormatter`, `coloredFormatter` via `solace_ai_connector.logging.ColoredFormatter`, `jsonFormatter` via `pythonjsonlogger.json.JsonFormatter`), `handlers` (`coloredConsoleHandler`, `simpleConsoleHandler`, `jsonConsoleHandler`), `root.level: INFO`, `loggers.solace_agent_mesh.level: DEBUG`, `httpx`/`urllib3` at `WARNING` (examples/logging/colored-logging-config.yaml:4882).
- `shared_config.yaml`: `broker_connection` anchor (`dev_mode`, `broker_url: ${SOLACE_BROKER_URL, ws://localhost:8008}`, `broker_username`, `broker_password`, `broker_vpn`, `temporary_queue: ${USE_TEMPORARY_QUEUES, true}`); models `planning` (`parallel_tool_calls: true`, `max_tokens: ${MAX_TOKENS, 16000}`, `temperature: 0.1`, `cache_strategy: "5m"`), `general`, `image_gen`, `image_describe`, `audio_transcription`, `report_gen`, `multimodal`, `oauth_planning`/`oauth_general` (token URL, client id/secret, scope, refresh buffer 300); services `default_session_service` (`type: "sql"`, `database_url: ${SESSION_DATABASE_URL, sqlite:///session.db}`), `default_artifact_service` (`type: "filesystem"`, `base_path: "/tmp/samv2"`, `artifact_scope: namespace`), `data_tools_config`, `auto_summarization.compaction_percentage: ${SAM_COMPACTION_PERCENTAGE, 0.25}` (examples/shared_config.yaml:5122).
- `sample_tools.py`: `calculate_square(number: float) -> float: return number * number`; `create_file(filename: str, mimeType: str, content: str, return_immediately: bool, tool_context: ToolContext = None) -> dict` base64-decodes binary, calls `tool_context.save_artifact(filename=filename, artifact=artifact_part)`, returns `{status, filename, version, mimeType, message}` (examples/sample_tools.py:4954).

## Workflows (`workflows/`)
Graded tutorial plus realistic demos. Node fields seen across files: `id`, `type` (`agent` / `map` / `loop` / `switch` / `workflow`), `agent_name`, `depends_on`, `input`, `cases` / `default`, `output_mapping`, `coalesce` (examples/agents/new_node_types_test.yaml:1666, examples/workflows/all_node_types_workflow.yaml:5284).

| File | What it demonstrates |
|---|---|
| `level1_simple_sequential.yaml` – `level7_error_handling.yaml` | Numbered progression: sequential → parallel → conditional branching → map iteration → loop/polling → workflow composition → error handling (09-examples.md:6279) |
| `all_node_types_workflow.yaml` | Order pipeline with `OrderValidator`, `CustomerEnricher`, `DiscountCalculator`, `InventoryChecker`, `ItemProcessor`, `PriceCalculator` supporting agents (examples/workflows/all_node_types_workflow.yaml:5294) |
| `complex_branching_workflow.yaml` | `AgentAlpha`/`AgentBeta`-style minimal agents for visualization testing (examples/workflows/complex_branching_workflow.yaml:5640) |
| `jira_bug_triage_workflow.yaml`, `workflow_to_workflow_example.yaml`, `simple_nested_test.yaml` | Jira triage scenario, nested workflow-to-workflow calls, and a minimal nesting test (09-examples.md:5963) |

Truncated in chunk — contents not fully visible, do not infer beyond headings: `a2a_agents_example.yaml` (+3258 chars), `a2a_multimodal_example.yaml` (+5109), `deep_research_agent.yaml` (+743), `new_node_types_test.yaml` (+275), `mcp_canva.yaml` (+30001), `mcp_cloudflare.yaml` (+4620), `mcp_jira_sse_example.yaml` (+41022), `mcp_stripe.yaml` (+30878), `webui_gateway_example.yaml` (+28), `all_node_types_workflow.yaml` (+35385), `complex_branching_workflow.yaml` (+6986), `jira_bug_triage_workflow.yaml` (+10067), `workflow_to_workflow_example.yaml` (+17563) (09-examples.md:378).

**Covers:** `examples/a2a_proxy_example.yaml`, `examples/agents/`, `examples/gateways/`, `examples/logging/colored-logging-config.yaml`, `examples/sample_tools.py`, `examples/services/platform_service_example.yaml`, `examples/shared_config.yaml`, `examples/workflows/`
