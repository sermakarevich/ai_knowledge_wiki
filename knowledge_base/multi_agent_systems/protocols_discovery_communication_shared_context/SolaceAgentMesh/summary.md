# Technical Analysis: SolaceLabs/solace-agent-mesh

**Repository:** https://github.com/SolaceLabs/solace-agent-mesh
**Version analyzed:** 1.28.8
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: multi-agent LLM applications require task decomposition across specialized agents, shared artifacts and session state, and decoupled transport that scales beyond in-process orchestration. Point-to-point HTTP chaining couples agents and complicates discovery, streaming, and artifact handoff.

What the repo does: Solace Agent Mesh provides a "Universal A2A Agent Host" runtime integrating Google's Agent Development Kit (ADK) for agent logic with the Solace AI Connector (SAC) for broker connectivity, configuration, and lifecycle (`README.md:62,169-170`). Agents are defined primarily through SAC YAML configuration (`README.md:174`), discover peers via the Solace Event Mesh, and delegate via the standard Agent-to-Agent (A2A) protocol transport (`README.md:175-177`). Built-ins cover file-artifact management with metadata injection, SQL/JQ/visualization data tools, and dynamic embeds (`README.md:178-180,189-190`).

Primary user: a Python developer/enterprise integrator building event-driven assistant teams (e.g. Orchestrator plus Database, MultiModal, Web, file-conversion agents) deployed against a Solace broker with external interfaces (WebUI, REST, Slack, Teams, MCP, Event Mesh).

Status: the Python implementation is deprecated, archived read-only, receiving no features, fixes, or security updates (`README.md:7-15`).

## 2. High-Level Architecture

```
User / Client (WebUI React, sam-rest-client, sam task)
  │ POST /api/v2/tasks, /api/v1/message:stream, SSE subscribe
  ▼
Gateway layer (WebUI http_sse, REST, Slack, MCP, Event Mesh, Webhook)
  │ A2A JSON-RPC message/stream ► Solace Event Mesh topics
  ▼
Solace Event Broker (namespace/a2a/v1/ discovery, request, status, response)
  │ subscribe {namespace}/a2a/v1/>
  ▼
Agent Host layer (SAC SamAgentComponent hosting ADK AppLlmAgent)
  │ peer delegation via agent/request, agent/status, agent/response
  ▼
Peer Agents + Workflows + Proxies (specialists, DAG workflows, A2A-over-HTTPS proxies)
  │ artifacts, session writes, LLM calls
  ▼
State / Storage (SQL session DBs, filesystem/S3/Azure artifact stores, platform DB)
```

Data flow:

1. Ingress: client submits prompt plus files to a gateway (`client/sam-rest-client/src/sam_rest_client/client.py:204-253` for `POST /api/v2/tasks` then poll `GET /api/v2/tasks/{task_id}`; `cli/commands/task_cmd/common.py:170-322` for `POST {url}/api/v1/message:stream` plus SSE at `/api/v1/sse/subscribe/{task_id}`). WebUI uses SSE plus REST (`client/webui/frontend/README.md:57-83`).
2. Mesh routing: gateway translates the external request into A2A messages on topic patterns `{namespace}/a2a/v1/discovery/agentcards`, `{namespace}/a2a/v1/agent/request/{target}`, `{namespace}/a2a/v1/gateway/status/{gw}/{task}`, `{namespace}/a2a/v1/gateway/response/{gw}/{task}` (`docs/docs/documentation/getting-started/architecture.md:721-728`).
3. Orchestration: `OrchestratorAgent` analyzes the task and selects single-agent delegation, multi-agent sequenced plan, or direct execution (`preset/agents/basic/main_orchestrator.yaml:35`). It discovers peers via broadcast agent cards and delegates over A2A (`README.md:175-177`).
4. Execution: each SAC-hosted ADK agent runs LLM interaction, tool execution, and state management (ADK role per `README.md:186-190`), resolving `{{...}}`/`«...»` embeds early (agent host) or late (gateway) (`docs/docs/documentation/components/builtin-tools/embeds.md:988-996`), reading/writing artifacts via `FilesystemArtifactService`/`S3ArtifactService`/`AzureArtifactService` with key `{app_name}/{user_id}/{session_id}/{filename}/{version}` (`src/solace_agent_mesh/agent/adk/artifacts/filesystem_artifact_service.py:31-105`, `src/solace_agent_mesh/agent/adk/artifacts/s3_artifact_service.py:64-159`, `src/solace_agent_mesh/agent/adk/artifacts/azure_artifact_service.py:37-117`).
5. Egress: status and final responses return on gateway topics; gateways format output per `system_purpose`/`response_format`, enforce `gateway_artifact_content_limit_bytes` (default 32KB gateway, 10MB in REST/eval templates), and stream to SSE/WebSocket/file outputs (`templates/webui.yaml:1669-1849`, `cli/commands/task_cmd/message_assembler.py:28-88`, `cli/commands/task_cmd/event_recorder.py:20-72`).

Persistent state lives in SQL databases (per-agent `sqlite:///orchestrator-agent.db`, `sqlite:///webui-gateway.db`, shared `sqlite:///session.db`; ADK session tables `StorageSession/StorageEvent/StorageAppState/StorageUserState` migrated via Alembic with `version_table="alembic_version_adk"` in `src/solace_agent_mesh/agent/adk/alembic/env.py:22-47`), artifact stores (`/tmp/samv2` filesystem default with `.meta` sidecars, S3 buckets, Azure containers), platform service DB (`sqlite:///platform.db` in `examples/services/platform_service_example.yaml:5084`), and gateway document-conversion caches (SQLite-backed).

## 3. The SAC-Hosted A2A Agent

Representation: a YAML app entry (`app_module: solace_agent_mesh.agent.sac.app`, `broker: {<<: *broker_connection}`, `app_config`) hosted by SAC and executed by ADK. The code bridge is `AppLlmAgent(LlmAgent)` holding `host_component: Any = Field(None, exclude=True)` (`src/solace_agent_mesh/agent/adk/app_llm_agent.py:13-22`), set post-init so callbacks and tools reach host services; `_llm_flow` (`src/solace_agent_mesh/agent/adk/app_llm_agent.py:31-53`) swaps in the enterprise auth `request_processor` only when the flow is `SingleFlow`, else returns the parent flow.

Named kinds/types with file:line:

- Orchestrator agent: `agent_name: "OrchestratorAgent"`, `model: *planning_model`, `session_service: {type: sql, database_url: "${ORCHESTRATOR_DATABASE_URL, sqlite:///orchestrator-agent.db}"}`, `inter_agent_communication: {allow_list: ["*"]}` (`preset/agents/basic/main_orchestrator.yaml:26`, `preset/agents/basic/main_orchestrator.yaml:50`, `preset/agents/basic/main_orchestrator.yaml:83`).
- Specialist agents: `MarkitdownAgent` (`preset/agents/markitdown_agents.yaml:234`), `MermaidAgent` (`preset/agents/mermaid_agents.yaml:295`), `WebAgent` (`preset/agents/web_agents.yaml:362`), each `artifact_handling_mode: "reference"` (`preset/agents/web_agents.yaml:384`) with `agent_discovery: {enabled: false}` and `allow_list: []` (`preset/agents/markitdown_agents.yaml:269`).
- Gateway apps: `solace_agent_mesh.gateway.http_sse.app` for WebUI (`preset/agents/basic/webui.yaml:154`), `sam_rest_gateway.app` for eval/REST (`templates/eval_backend_template.yaml:73-91`), `solace_agent_mesh.gateway.generic.app` with adapters `McpAdapter`/`SlackAdapter` (`examples/gateways/mcp_gateway_example.yaml:3879`, `examples/gateways/slack_gateway_example.yaml:4129`).
- Proxy apps: `solace_agent_mesh.agent.proxies.a2a.app` with `proxied_agents[]: {name, url, authentication, request_timeout_seconds, ssl_verify}` and `discovery_interval_seconds: 5` (`examples/a2a_proxy_example.yaml:25`, `templates/proxy_template.yaml:1483-1534`).
- Workflow apps: `app_module: solace_agent_mesh.workflow.app` with `nodes[]: {id, type: agent|switch|map|loop|workflow}` (`templates/plugin_workflow_config_template.yaml:1366-1395`, `examples/workflows/all_node_types_workflow.yaml:5294`).
- Platform service: `app_module: solace_agent_mesh.services.platform.app` (`preset/agents/basic/platform.yaml:110`).

Key queries: agent discovery and delegation are topic queries, not SQL. Verbatim shapes:

```yaml
apps:
  - name: "__AGENT_NAME____app"
    app_module: solace_agent_mesh.agent.sac.app
    broker:
      <<: *broker_connection
    app_config:
      namespace: "__NAMESPACE__"
      agent_name: "__AGENT_NAME__"
      model: __MODEL_ALIAS__
      tools: __TOOLS_CONFIG__
      session_service: __SESSION_SERVICE__
      artifact_service: __ARTIFACT_SERVICE__
```

(`templates/agent_template.yaml:18-40`). Card/discovery flags (`templates/agent_template.yaml:51-67`) control `agent_card.{description,defaultInputModes,defaultOutputModes,skills}`, `agent_card_publishing.interval_seconds`, `agent_discovery.enabled`, and `inter_agent_communication.{allow_list,deny_list,request_timeout_seconds}`.

## 4. LLM / External Service Integration

Providers: model-agnostic via LiteLLM-style `model` plus `api_base`/`api_key`; portal lists `openai, anthropic, google, azure, aws_bedrock, openai_compatible` with `PROVIDER_PREFIX_MAP` and per-provider model lists (`config_portal/frontend/app/common/providerModels.ts:1401-1537`). Shared config anchors `planning`, `general`, `image_gen`, `report_gen`, `multimodal`, plus `oauth_planning`/`oauth_general` with `oauth_token_url/client_id/client_secret/scope/refresh_buffer` (`preset/shared_config.yaml:496`, `examples/shared_config.yaml:5122`). Image/audio paths add `GEMINI_API_KEY` for TTS (`docs/docs/documentation/components/builtin-tools/audio-tools.md:379-402`) and `gemini_api_key` for `edit_image_with_gemini` defaulting to `gemini-2.0-flash-preview-image-generation` (`docs/docs/documentation/components/builtin-tools/image-tools.md:1095-1202`).

Required vs optional calls: every agent task requires one LLM endpoint (planning or general model); research, web, image, audio, and transcription tools each require their own keys/endpoints only when those tool groups are enabled. `LLMEvaluator` requires `LLM_SERVICE_PLANNING_MODEL_NAME`, `LLM_SERVICE_ENDPOINT`, `LLM_SERVICE_API_KEY` via `litellm.completion(model, messages=[{"role":"user","content":prompt}], api_key, base_url)` (`evaluation/evaluator.py:369-377`, `evaluation/evaluator.py:379-415`). Web search supports `tavily_api_key`/`exa_api_key`/`brave_api_key`/`google_search_api_key`/`google_cse_id` (`examples/agents/research_agent.yaml:3057`). Non-Google search providers come from plugins (`docs/docs/documentation/components/builtin-tools/research-tools.md:1321-1494`).

Env vars (selected):

| Var | Required | Purpose |
|---|---|---|
| `LLM_SERVICE_ENDPOINT` | yes | LLM base URL (`preset/env-template:404`) |
| `LLM_SERVICE_API_KEY` | yes | LLM key (`preset/env-template:404`) |
| `LLM_SERVICE_PLANNING_MODEL_NAME` | yes | Planning model (`preset/env-template:404`) |
| `LLM_SERVICE_GENERAL_MODEL_NAME` | yes | General model (`preset/env-template:404`) |
| `SOLACE_BROKER_URL` | defaulted | e.g. `ws://localhost:8008` (`preset/env-template:410`) |
| `SOLACE_BROKER_VPN/USERNAME/PASSWORD` | defaulted | `default`/`default`/`default` (`preset/env-template:410`) |
| `NAMESPACE` | defaulted | e.g. `sam/` (`preset/env-template:410`) |
| `SESSION_SECRET_KEY` | defaulted | WebUI session secret (`templates/eval_backend_template.yaml:93-112`) |
| `SAM_AUTH_TOKEN` / `EVAL_AUTH_TOKEN` | optional | Bearer for `sam-rest-cli --token` / remote eval (`client/sam-rest-client/src/sam_rest_client/cli.py:40-73`, `evaluation/run.py:3443-3473`) |
| `GEMINI_API_KEY` | conditional | TTS/audio tools (`docs/docs/documentation/components/builtin-tools/audio-tools.md:379-402`) |
| `S3_BUCKET_NAME` / `S3_REGION` | conditional | S3 artifacts (`examples/agents/s3_artifact_storage_example.yaml:3204`) |

## 5. The Orchestrated Task Execution Pipeline

Primary workflow: gateway ingress → mesh publish → orchestrator planning → peer delegation or workflow DAG → artifact/session writes → gateway response. Step by step (every function with file.py:line from wiki evidence):

1. `SAMRestClient.invoke(agent_name, prompt, files, mode, timeout_seconds, polling_interval_seconds)` (`client/sam-rest-client/src/sam_rest_client/client.py:146-174`) dispatches to `_invoke_sync` (`client/sam-rest-client/src/sam_rest_client/client.py:176-202`, posts multipart to `/api/v1/invoke`) or `_invoke_async` (`client/sam-rest-client/src/sam_rest_client/client.py:204-253`, posts to `/api/v2/tasks` expecting `202` with `taskId`, polls `GET /api/v2/tasks/{task_id}` until `200`, raises `SAMTaskTimeoutError` on `asyncio.TimeoutError` and `SAMTaskFailedError` on error payload). `_download_artifact(relative_url, params)` (`client/sam-rest-client/src/sam_rest_client/client.py:256-266`) fetches `/api/v2/artifacts/{name}[/versions/{version}]`.
2. `execute_task(message, url, agent, session_id, token, files, timeout, output_dir, ...)` (`cli/commands/task_cmd/common.py:112-322`) builds `{"jsonrpc":"2.0","method":"message/stream","params":{"message":{...,"metadata":{"agent_name":agent}}}}`, POSTs to `{url}/api/v1/message:stream`, streams via `SSEClient` (`cli/commands/task_cmd/sse_client.py:36-61`, `GET {base}/api/v1/sse/subscribe/{task_id}`), assembles text with `MessageAssembler` (`cli/commands/task_cmd/message_assembler.py:28-88`), records with `EventRecorder.record_event/save` (`cli/commands/task_cmd/event_recorder.py:20-72`), and downloads via `ArtifactHandler.download_all_artifacts/list_artifacts` (`cli/commands/task_cmd/artifact_handler.py:16-124`).
3. `SAMRunner` start and `wait_for_agents` (`cli/commands/task_cmd/sam_runner.py:7-90`, `cli/commands/task_cmd/run.py:33-91,148-278`) load/merge YAMLs, run `SolaceAiConnector`, poll at `1.0s` with `stabilization_wait=2.0s` until the target agent card appears; `discover_config_files(paths, skip_files)` (`cli/utils.py:231-292`) selects `configs/**/*.yaml|yml` minus `_`-prefixed and `shared_config*` with `-s/--skip` filtering.
4. Agent-side streaming callbacks `process_thinking_content_callback(callback_context, llm_response, host_component)` (`src/solace_agent_mesh/agent/adk/callbacks.py:204-287`) and `process_artifact_blocks_callback(callback_context, llm_response, host_component)` (`src/solace_agent_mesh/agent/adk/callbacks.py:320-334`) strip thinking parts and parse fenced artifact blocks keyed by `METADATA_RESPONSE_KEY = "appended_artifact_metadata"` (`src/solace_agent_mesh/agent/adk/callbacks.py:66-88`); `_resolve_early_embeds_in_chunk(...)` (`src/solace_agent_mesh/agent/adk/callbacks.py:126-179`) resolves `EARLY_EMBED_TYPES` in streaming mode, while `EmbedResolvingMCPTool` with `_resolve_embeds_recursively(..., max_depth=10)` (`src/solace_agent_mesh/agent/adk/embed_resolving_mcp_toolset.py:179-249`) resolves `{{...}}` in MCP tool params.
5. Peer delegation and workflows: orchestrator instruction branches to single/multi/direct execution (`preset/agents/basic/main_orchestrator.yaml:35`); workflow nodes (`agent|switch|map|loop|workflow`) wire `depends_on`, `cases/default`, `{{workflow.input...}}` templating, and `output_mapping` (`examples/agents/new_node_types_test.yaml:1668`, `docs/docs/documentation/components/workflows.md:3191-3316`).
6. Evaluation capture (offline mirror of the same pipeline): `TestRun` dataclass and `TaskService.submit_task(agent_name, message, artifact_paths)` (`evaluation/run.py:3329-3342`, `evaluation/run.py:3439-3441`) post to `/api/v2/tasks`; `Subscriber` on `{namespace}/a2a/v1/>` (`evaluation/subscriber.py:4323-4325`) filters `llm_invocation/llm_response/agent_progress_update` (`evaluation/subscriber.py:4483-4503`); `TaskIdExtractor.extract_task_id` (`evaluation/message_organizer.py:536-565`) tries subtask-delegation, top-level id, result object, then topic suffix; `summary_builder` builds `RunSummary{tool_calls,input_artifacts,output_artifacts,duration_seconds}` (`evaluation/summary_builder.py:4702-4762`); evaluators `ToolMatchEvaluator`/`ResponseMatchEvaluator`/`LLMEvaluator` each implement `EvaluationStrategy.evaluate(test_case, summary_data)` (`evaluation/evaluator.py:295-303`, `evaluation/evaluator.py:306-330`, `evaluation/evaluator.py:333-363`, `evaluation/evaluator.py:366-415`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `cli/main.py` | 1-86 | Root Click group; registers 8 subcommands; version and warning flags |
| `cli/commands/init_cmd/__init__.py` | 133-175 | Seven-step `run_init_flow` (broker, dirs, files, orchestrator, webui, platform, env) |
| `cli/commands/run_cmd.py` | 40-147 | `sam run`: dotenv load, config discovery, exec `solace_ai_connector.main` |
| `cli/commands/task_cmd/common.py` | 112-322 | Shared `execute_task` JSON-RPC stream, SSE, recorder, artifact download |
| `src/solace_agent_mesh/agent/adk/app_llm_agent.py` | 13-53 | `AppLlmAgent` host binding and enterprise `_llm_flow` override |
| `src/solace_agent_mesh/agent/adk/callbacks.py` | 66-334 | Thinking/artifact streaming callbacks and early-embed resolution |
| `src/solace_agent_mesh/agent/adk/artifacts/filesystem_artifact_service.py` | 19-187 | Filesystem artifact backend with `.meta` sidecars |
| `src/solace_agent_mesh/agent/adk/artifacts/s3_artifact_service.py` | 24-159 | S3 artifact backend with 200-connection pool default |
| `src/solace_agent_mesh/agent/adk/artifacts/azure_artifact_service.py` | 19-145 | Azure Blob artifact backend with NFKC/metadata sanitization |
| `client/sam-rest-client/src/sam_rest_client/client.py` | 9-266 | Async/sync invoke, polling, errors, artifact download, Pydantic shapes |
| `evaluation/run.py` | 3256-3473 | Suite runner, subprocess backend, task submit, health polling |
| `evaluation/evaluator.py` | 108-439 | Tool-match, ROUGE response-match, LLM-judge scoring |
| `templates/shared_config.yaml` | 1541-1637 | Broker, model, session/artifact, data-tools, summarization anchors |
| `preset/shared_config.yaml` | 484-574 | Runnable preset anchors for broker, models, artifact/data services |
| `config_portal/backend/server.py` | 970-1288 | Init/agent/gateway form-schema, tools, save, shutdown Flask APIs |
| `docs/docs/documentation/getting-started/architecture.md` | 78-81, 721-728 | Three-technology architecture and A2A topic pattern table |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `httpx[http2]` | `==0.28.1` | REST client transport (sam-rest-client) |
| `pydantic` | `==2.11.9` | Task/artifact/error schemas (sam-rest-client, eval validation) |
| `rich` | `==14.1.0` | CLI spinner, panels, artifact lists |
| `@docusaurus/core` | `^3.9.2` | Docs site framework |
| `@docusaurus/preset-classic` | `^3.9.2` | Docs preset |
| `@docusaurus/theme-mermaid` | `^3.9.2` | Diagram rendering in docs |
| `react` / `react-dom` | `^19.2.3` | Docs site and WebUI frontend |
| `solace-agent-mesh` (scaffolded) | `~=<cli_version>` | Pinned runtime in generated `requirements.txt` (`cli/commands/init_cmd/project_files_step.py:6-22`) |
| Python | `3.10.16 – 3.13.x` | Runtime (`README.md:100-103`); CI matrix `3.10, 3.11, 3.13` |
| Node | `>=25.5.0 <26` | Frontend, docs, config-portal builds |
| Solace AI Connector (SAC) | exact string not in wiki excerpts | Broker connections, config loading, component lifecycle |
| Google ADK | exact string not in wiki excerpts | Agent runtime, LLM interaction, tool execution, session models |
| `a2a-sdk` | version read via `importlib.metadata.version("a2a-sdk")` | A2A types; schema synced to `common/a2a_spec/a2a.json` (`scripts/sync_a2a_schema.py:17-34`) |
| `litellm` | exact string not in wiki excerpts | Model calls including `LLMEvaluator` judge (`evaluation/evaluator.py:379-415`) |

## 8. CLI / Usage Surface

Entry points: `sam` / `solace-agent-mesh` (root group in `cli/main.py:65`), `sam-rest-cli = "sam_rest_client.cli:main"` (`client/sam-rest-client/pyproject.toml:30`), Flask portals on `127.0.0.1:5002` (init/add) and `127.0.0.1:5003` (plugin catalog), docs server default `8585`, WebUI default `8000`, platform default `8001`.

| Command | Purpose |
|---|---|
| `sam init [--gui] [--skip]` | Seven-step project scaffold; `--gui` serves portal at `http://127.0.0.1:5002` |
| `sam run [FILES] [-s/--skip] [-u/--system-env]` | Load `.env`, discover YAMLs, exec connector main |
| `sam add agent [--gui]` | Render `configs/agents/*_agent.yaml` from `agent_template.yaml` |
| `sam add gateway [--gui]` | Render gateway YAML plus `src/<snake>/app.py`, `component.py` |
| `sam add proxy` | Render `configs/agents/*_proxy.yaml` (only `__PROXY_NAME__` replaced) |
| `sam plugin create --type agent\|gateway\|tool\|workflow\|custom` | Scaffold plugin (config, pyproject, src, README) |
| `sam plugin install <pypi\|dir\|wheel\|git+>` | Install plugin; resolves official URLs |
| `sam plugin add <component> --plugin <module\|path\|url>` | Instantiate plugin config into `configs/` |
| `sam plugin build [PATH]` | `python -m build`; list `dist/` |
| `sam plugin catalog [-p 5003]` | Browse/install via catalog portal |
| `sam eval <PATH> [-v]` | Run evaluation suite via `evaluation.run:main` |
| `sam docs [-p 8585]` | Serve static docs |
| `sam tools list [--category] [--detailed] [--json]` | List registry tools by category |
| `sam task send MESSAGE --url --agent` | One-shot stream task; saves `response.txt`, `sse_events.yaml`, artifacts, STIM |
| `sam task run MESSAGE --config` | Start mesh via `SAMRunner`, wait for agents, then `execute_task` |
| `sam-rest-cli --url --agent --prompt [--file] [--mode async\|sync]` | Standalone SDK CLI with Rich output and artifact download prompt |

Env-var table: see Section 4. Config table (YAML anchors/files):

| Config | Source | Controls |
|---|---|---|
| `shared_config.yaml` | `preset/shared_config.yaml:484`, `templates/shared_config.yaml:1541-1637` | `broker_connection`, `planning/general/image/multimodal/oauth` models, `default_artifact_service` (filesystem `/tmp/samv2`), `data_tools_config`, `auto_summarization` |
| `configs/agents/*.yaml` | `templates/agent_template.yaml:18-67` | `agent_name`, `model`, `instruction`, `tools`, `session/artifact_service`, `agent_card`, discovery, allow/deny lists |
| `configs/gateways/*.yaml` | `templates/gateway_config_template.yaml:479-507` | `gateway_id`, `artifact_service`, `system_purpose`, `response_format` |
| `configs/services/platform.yaml` | `templates/platform.yaml:642-689` | DB URL, FastAPI host/port, auth, deployment/heartbeat timeouts |
| `.env` | `cli/commands/init_cmd/env_step.py:150-244` | LLM, broker, namespace, FastAPI, platform, `SAM_AUTHORIZATION_CONFIG` |
| `configs/logging_config.yaml` | `preset/logging_config.yaml:441` | Formatters, stream/rotating-file handlers, `WARNING` root |

## 9. Extensibility Points

- New agent: `sam add agent` then edit `configs/agents/<snake>_agent.yaml`; no new Python needed for prompt/tool/session/artifact variants (`cli/commands/add_cmd/agent_cmd.py:41-55`, `templates/agent_template.yaml:18-40`).
- New gateway: `sam add gateway`; extend `src/<snake>/app.py` via `SPECIFIC_APP_SCHEMA_PARAMS` on `BaseGatewayApp` (`templates/gateway_app_template.py:153-208`) and `src/<snake>/component.py` via `BaseGatewayComponent` hooks `_start_listener`/`_stop_listener`/`_translate_external_input` (`templates/gateway_component_template.py:249-457`).
- External agent: add `templates/proxy_template.yaml:1483-1534` entry under `proxied_agents` with `authentication`, `request_timeout_seconds`, `ssl_verify`; class `solace_agent_mesh.agent.proxies.a2a.app.A2AProxyApp` handles translation (`docs/docs/documentation/components/proxies.md:2700-2722`).
- Custom tool: implement `calculate_square`-style function or artifact-backed `create_file(..., tool_context)` in the pattern of `examples/sample_tools.py:4954`, or copy `templates/plugin_tools_template.py:1119-1158` (`example_text_processor_tool`, `example_text_file_creator_tool` via `save_artifact_with_metadata`); register as `tool_type: builtin|builtin-group|python|mcp` in agent YAML (`docs/docs/documentation/components/builtin-tools/builtin-tools.md:561-607`).
- Workflow: add `solace_agent_mesh.workflow.app` YAML with `nodes: [agent|switch|map|loop|workflow]`, `output_mapping`, retry/exit policies (`docs/docs/documentation/components/workflows.md:3148-3452`, `templates/plugin_workflow_config_template.yaml:1366-1455`).
- Plugin: `sam plugin create --type agent|gateway|tool|workflow|custom`, package with `templates/plugin_pyproject_template.toml:935-966`, distribute via `sam plugin build/install/catalog` (`cli/commands/plugin_cmd/create_cmd.py:150-170`, `cli/commands/plugin_cmd/install_cmd.py:112-162`, `cli/commands/plugin_cmd/catalog_cmd.py:76-147`).
- Frontend capability: add per-resource `src/lib/api/<resource>/{service,keys,hooks,index}.ts` (`client/webui/frontend/.claude/docs/api-endpoints.md:3-44`) and feature-flag wrapper in `src/lib/hooks/feature-flags/` fed by `features.yaml → GET /api/v1/config/features` (`client/webui/frontend/.claude/docs/feature-flags.md:4-12`).

## 10. Limitations and Gotchas

- **Deprecated and frozen:** the Python tree receives no features, fixes, or security updates and will stay read-only; new work targets the separate Agent Mesh docs/desktop app (`README.md:7-15`), and the 1.x docs site is `noIndex` with a legacy banner (`docs/docusaurus.config.ts:62-65`, `docs/src/theme/DocItem/Content/index.tsx:29-39`).
- **Broker is mandatory:** local runs assume a reachable Solace broker (`ws://localhost:8008` default, `dev_mode`, container or external); `broker_setup_step` branches existing/container/dev (`cli/commands/init_cmd/broker_step.py:1-202`), and deployment requires queue templates `{NAMESPACE}/>` with Respect-TTL and `USE_TEMPORARY_QUEUES=false` on Kubernetes (`docs/docs/documentation/deploying/deployment-options.md:3724-3907`).
- **Upgrade path is reinstall, not in-place:** `pip3 install --upgrade solace-agent-mesh` is not supported; fresh `pip3 install` plus `pip3 uninstall` is prescribed (`README.md:131`).
- **Persistence prerequisites are strict:** projects, prompt library, and persistent sessions require `session_service.type: sql` (memory mode insufficient), and gateway DBs are Alembic-managed while per-agent DBs are created without migrations, with isolation checks in the integration harness (`docs/docs/documentation/components/projects.md:2266-2368`, `tests/integration/apis/README.md:1-120`).
- **Artifact and embed limits truncate silently-shaped output:** gateway `gateway_artifact_content_limit_bytes` (32KB default; 10MB in REST/eval/WebUI presets), `gateway_recursive_embed_depth` default 3, SQLite `max_result_preview_rows: 50` / `max_result_preview_bytes: 4096`, and STT 25MB cap each bound what an agent can return inline; failures render `[Error: ...]` rather than retrying (`docs/docs/documentation/components/builtin-tools/embeds.md:988-996`, `preset/shared_config.yaml:566`, `docs/docs/documentation/components/speech.md:2941-3028`).
- **Chunk-truncated internals:** several large `src/`, `cli/add|init`, `server.py`, workflow/proxy, and test bodies were cut mid-file in the wiki chunks and headers only were used; behavior past those cut points was not inferred.

## 11. How It Compares to Alternatives

- Microsoft AutoGen: in-process conversable-agent framework with code-execution and group chat; Solace instead puts A2A over an external event mesh with SAC lifecycle, broker queueing, and gateway adapters, trading local simplicity for decoupled deployment.
- CrewAI: role-based crews with sequential/hierarchical processes defined in code; Solace defines agents, tools, sessions, and artifacts declaratively in YAML plus explicit DAG workflows (`agent|switch|map|loop|workflow` nodes) alongside an AI-decided orchestrator.
- LangGraph / LangChain: graph-state-machine orchestration with checkpointers; Solace persists via ADK SQL session services plus Alembic migrations and file/S3/Azure artifact backends, with discovery and delegation as mesh topics rather than graph edges.
- Google ADK + A2A protocol ecosystem (including `a2a-sdk` tooling): ADK alone supplies single-agent LLM/tool/state runtime; Solace is the hosting and transport layer that binds ADK to SAC, publishes agent cards, and bridges external A2A-over-HTTPS agents through proxies.

Positioning: Solace Agent Mesh is the event-mesh-hosted, YAML-configured, gateway-fronted way to run ADK agents as discoverable A2A services, distinct from library-centric orchestration frameworks that assume direct calls and code-level wiring.

## Appendix: Selected Code Snippets

1. Root CLI group and subcommand registration (`cli/main.py:18-37`):

```python
@click.group(context_settings=dict(help_option_names=['-h', '--help']))
@click.option('-v', '--version', is_flag=True, callback=_version_callback, expose_value=False, is_eager=True, help="Show the CLI version and exit.")
@click.option('--suppress-warnings', is_flag=True, expose_value=False, is_eager=True, help="Suppress warnings emitted by Python's warnings module.")
def cli():
    """Solace CLI Application"""
    feature_flags.initialize()
```

```python
cli.add_command(init)
cli.add_command(run)
cli.add_command(add)
cli.add_command(plugin)
cli.add_command(eval_cmd)
cli.add_command(docs)
cli.add_command(tools)
cli.add_command(task)
```

2. Async task submit and poll (`client/sam-rest-client/src/sam_rest_client/client.py:204-253`, excerpt):

```python
async def _download_artifact(self, relative_url: str, params: Dict[str, Any]) -> bytes:
    if not relative_url.startswith('/'):
        raise ValueError("Artifact URL must be a relative path starting with '/'")
    download_url = f"{self.base_url}{relative_url}"
```

Async path posts to `/api/v2/tasks`, requires `202` with `TaskIdResponse.taskId`, polls `GET /api/v2/tasks/{task_id}` to `200`, raising `SAMTaskTimeoutError(f"Task {task_id} did not complete within {timeout} seconds.")` on timeout.

3. Host agent subclass header (`src/solace_agent_mesh/agent/adk/app_llm_agent.py:13-22`):

```python
class AppLlmAgent(LlmAgent):
    host_component: Any = Field(None, exclude=True)
```

4. Declarative migration detection (`scripts/migrate_declarative_tests.py:14-32`):

```python
def is_migrated(data: dict) -> bool:
    """Checks if the YAML data appears to be in the new format."""
    if "expected_gateway_output" not in data:
        return True  # No section to migrate, so it's "done"

    events = data.get("expected_gateway_output")
    if not events:  # Handles empty list case: expected_gateway_output: []
        return True  # Nothing to migrate, so consider it done.

    for event in events:
        if isinstance(event, dict) and event.get("kind") == "task":
            return True
    return False
```
