> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Config Portal
**In one sentence:** The config portal is a Flask + Remix wizard that scaffolds projects, agents, and gateways and browses/installs plugins, passing results back to the CLI via shared config and shutdown handshake.
## Key points
- Provides shared scaffolding defaults in `backend/common.py`, including `INIT_DEFAULT`, `AGENT_DEFAULTS`, `GATEWAY_DEFAULTS`, and `PROXY_DEFAULTS` plus `CONTAINER_RUN_COMMAND` for a local Solace broker (config_portal/backend/common.py:11-97).
- Implements a plugin catalog backend that models registries/plugins with Pydantic (`Registry`, `PluginScrapedInfo`, `PyProjectDetails`, `AgentCard`) and scrapes git/local registries via `PluginScraper` helpers `_parse_pyproject`, `_parse_config_yaml`, `_read_readme`, `_scrape_git_registry` (config_portal/backend/plugin_catalog/models.py:10-50, config_portal/backend/plugin_catalog/scraper.py:480-649).
- Manages registries in `RegistryManager` with md5 `path_or_url` IDs, a built-in official git registry, JSON persistence at `plugin_catalog_registries.json`, and `add_registry(path_or_url, name)` returning `(success, is_update)` (config_portal/backend/plugin_catalog/registry_manager.py:220-284).
- Exposes two Flask apps: `create_plugin_catalog_app` serving plugin/registry REST APIs and static client, and `create_app` serving init/agent/gateway form-schema, tools, save, and shutdown APIs with CORS on `/api/*` (config_portal/backend/plugin_catalog_server.py:717-915, config_portal/backend/server.py:1162-1165).
- Drives four Remix flows selected by `?config_mode=` (`initialize` | `addAgent` | `pluginCatalog` | `addGateway`) that fetch `/api/default_options`, `/api/form_schema?type=agent|gateway`, and `/api/available_tools`, then POST save payloads and POST `/api/shutdown` (config_portal/frontend/app/routes/_index.tsx:22-38, config_portal/frontend/app/components/AddAgentFlow.tsx:1699-1719, config_portal/frontend/app/components/AddGatewayFlow.tsx:2030-2052).
- Supplies provider/model UX via `PROVIDER_ENDPOINTS`, `LLM_PROVIDER_OPTIONS`, `PROVIDER_PREFIX_MAP`, `PROVIDER_MODELS`, plus `fetchModelsFromCustomEndpoint(endpointUrl, apiKey)` against `{baseUrl}v1/models` and `formatModelName(modelName, provider)` (config_portal/frontend/app/common/providerModels.ts:1401-1537).
- Truncated in chunk (contents not fully visible, not guessed): `backend/scraper.py`, `backend/server.py` tail after `save_gateway_config`, `AddAgentFlow.tsx` tail, `PluginCatalogFlow.tsx` tail, `SuccessScreen.tsx`, `AgentCardStep.tsx`, `AgentToolsStep.tsx`, `AIProviderSetup.tsx`, `BrokerSetup.tsx`, `OrchestratorSetup.tsx`, `WebUIGatewaySetup.tsx` (chunk truncation notes).
---
## Backend defaults (`backend/common.py`)
`INIT_DEFAULT` verbatim (config_portal/backend/common.py:11-32):
```
"namespace": "default_namespace",
"broker_type": "solace",
"broker_url": "ws://localhost:8008",
"broker_vpn": "default",
"broker_username": "default",
"broker_password": "default",
"container_engine": "docker",
"llm_model_name": "",
"llm_endpoint_url": "",
"llm_api_key": "",
"dev_mode": False,
"add_webui_gateway": True,
"webui_frontend_welcome_message": "",
"webui_frontend_bot_name": "Solace Agent Mesh",
"webui_frontend_collect_feedback": False,
"webui_fastapi_host": "127.0.0.1",
"webui_fastapi_port": 8000,
"webui_enable_embed_resolution": True,
"platform_api_host": "127.0.0.1",
"platform_api_port": 8001,
```

| Table | Exact keys / values |
|---|---|
| `AGENT_DEFAULTS` (config_portal/backend/common.py:39-62) | `supports_streaming: True`, `model_provider: "general"`, `instruction: "You are a helpful AI assistant named __AGENT_NAME__."`, `artifact_handling_mode: "reference"`, `enable_embed_resolution: True`, `enable_artifact_content_instruction: True`, `tools: "[]"`, `session_service_type: "sql"`, `session_service_behavior: "PERSISTENT"`, `artifact_service_type: USE_DEFAULT_SHARED_ARTIFACT`, `artifact_service_base_path: "/tmp/samv2"`, `artifact_service_scope: "namespace"`, `agent_card_default_input_modes: ["text"]`, `agent_card_default_output_modes: ["text","file"]`, `agent_card_skills_str: "[]"`, `agent_card_publishing_interval: 10`, `agent_discovery_enabled: True`, `inter_agent_communication_allow_list: []`, `inter_agent_communication_deny_list: []`, `inter_agent_communication_timeout: 600`, `namespace: "${NAMESPACE}"` |
| `GATEWAY_DEFAULTS` (config_portal/backend/common.py:64-82) | `namespace: "${NAMESPACE}"`, `gateway_id_suffix: "-gw-01"`, `artifact_service_type: USE_DEFAULT_SHARED_ARTIFACT`, `artifact_service_scope: "namespace"`, `artifact_service_base_path: "/tmp/samv2"`, `system_purpose` + `response_format` long Markdown strings |
| `PROXY_DEFAULTS` (config_portal/backend/common.py:84-92) | `namespace: "${NAMESPACE}"`, `artifact_service_type: "filesystem"`, `artifact_service_base_path: "/tmp/samv2"`, `artifact_service_scope: "namespace"`, `artifact_handling_mode: "reference"`, `discovery_interval_seconds: 5`, `proxied_agents: []` |
| Sentinels / misc (config_portal/backend/common.py:34-95) | `USE_DEFAULT_SHARED_SESSION = "use_default_shared_session"`, `USE_DEFAULT_SHARED_ARTIFACT = "use_default_shared_artifact"`, `DEFAULT_COMMUNICATION_TIMEOUT = 600`, `port_55555 = "-p 55554:55555" if sys.platform == "darwin" else "-p 55555:55555"`, `CONTAINER_RUN_COMMAND = f" run -d --rm -p 8080:8080 {port_55555} -p 8008:8008 -u 1004 --shm-size=2g --env username_admin_globalaccesslevel=admin --env username_admin_password=admin --name=solace-broker solace/solace-pubsub-standard"` |

## Plugin catalog backend (`backend/plugin_catalog/`)
Constants verbatim (config_portal/backend/plugin_catalog/constants.py:119-141):
```
DEFAULT_OFFICIAL_REGISTRY_URL = "https://github.com/SolaceLabs/solace-agent-mesh-core-plugins"
OFFICIAL_REGISTRY_GIT_BRANCH = "main"
USER_REGISTRIES_PATH = SAM_HOME / "plugin_catalog_registries.json"
PLUGIN_CATALOG_TEMP_DIR = SAM_HOME / "plugin_catalog_tmp"
```
`SAM_HOME` comes from `cli.utils.get_sam_cli_home_dir()` with fallback to `~/.sam` (config_portal/backend/plugin_catalog/constants.py:106-117); `PUBLISHED_OFFICIAL_PLUGINS_TO_PYPI` lists 12 `sam-*` packages e.g. `sam-bedrock-agent`, `sam-rag`, `sam-slack-gateway-adapter` (config_portal/backend/plugin_catalog/constants.py:125-137).

Models (config_portal/backend/plugin_catalog/models.py:150-195): `PyProjectDetails{name, version, description, authors, plugin_type="custom", custom_metadata}`, `AgentCard{displayName, shortDescription, Skill}`, `PluginScrapedInfo{id, pyproject, readme_content, agent_card, source_registry_name, source_registry_location, source_type, plugin_subpath, is_official}`, `Registry{id, path_or_url, name, type, is_default=False, is_official_source=False, git_branch}`.

`RegistryManager` (config_portal/backend/plugin_catalog/registry_manager.py:215-390): `_generate_registry_id` is `hashlib.md5(path_or_url.encode("utf-8")).hexdigest()`; `get_all_registries()` always synthesizes default `official_sam_plugins` with `type "git"|"local"` and `git_branch "main"`, then merges user JSON list; `add_registry(path_or_url, name=None)` classifies `git` when prefix is `http://|https://|git@`, validates local dirs, sanitizes `final_name` via alnum-else-`_`, and upserts by `id` returning `(True, is_update)`.

`PluginScraper` (config_portal/backend/plugin_catalog/scraper.py:424-649): `__init__` creates `PLUGIN_CATALOG_TEMP_DIR` and empty `plugin_cache` / `is_cache_populated=False`; `_parse_pyproject` reads `pyproject.toml`, resolves `version.from` via `__version__` regex, and reads `[tool.<name>.metadata]` for `plugin_type`; `_parse_config_yaml` accepts `agent_card` at top level or `apps[0].app_config.agent_card`, normalizes `skills|Skill`; `_read_readme` reads `README.md`; `_scrape_git_registry(registry, force_fresh_clone=False)` clones/pulls into `temp_base_dir / repo_identifier`, `clear_git_cache(registry_id=None)` wipes cached clones.

## Plugin catalog server (`backend/plugin_catalog_server.py`)
Factory `create_plugin_catalog_app(shared_config=None)` serves static client from `backend/../frontend/static/client`, runs an initial `get_all_plugins(..., force_refresh=True)`, and defines (config_portal/backend/plugin_catalog_server.py:717-915):

| Method + route | Behavior |
|---|---|
| `GET /` | `send_from_directory(app.static_folder, "index.html")` |
| `GET /assets/<path:filename>` | serves `static/client/assets` |
| `GET /api/plugin_catalog/plugins?search=` | refreshes cache if `not is_cache_populated`; filters on `pyproject.name` / `description` lowercased |
| `GET /api/plugin_catalog/plugins/<plugin_id>/details` | `get_plugin_details(plugin_id)` else 404 `Plugin not found` |
| `POST /api/plugin_catalog/plugins/install` | requires JSON `{pluginId, componentName}`; calls `install_plugin_cli(plugin_info, component_name)` |
| `GET /api/plugin_catalog/registries` | `registry_manager.get_all_registries()` |
| `POST /api/plugin_catalog/registries` | requires `{path_or_url, name?}`; on `is_update` clears git cache and re-scrapes with `force_fresh_clone=is_update` |
| `POST /api/plugin_catalog/registries/refresh` | `get_all_plugins(all_regs, force_refresh=True)` |
| `POST /api/shutdown` | sets `shared_config["status"]="shutdown_requested"`, `shutil.rmtree(PLUGIN_CATALOG_TEMP_DIR)`, calls `werkzeug.server.shutdown` else `os._exit(0)` |

Direct-run default is `http://127.0.0.1:5003` with `debug=True` (config_portal/backend/plugin_catalog_server.py:918-923).

## Config server (`backend/server.py`)
`create_app(shared_config=None)` with `CORS(app, resources={r"/api/*": {"origins": "*"}})` and silenced werkzeug/litellm banners (config_portal/backend/server.py:1162-1165). `get_agent_field_definitions()` returns form fields whose `default` values are drawn from `AGENT_DEFAULTS`, e.g. `agent_name` (text, required, `MyNewAgent`), `namespace`, `supports_streaming` (boolean), `model_provider`, `instruction` (textarea), `session_service_type` select `["memory","vertex_rag"]`, `session_service_behavior` select `["PERSISTENT","RUN_BASED"]`, `artifact_service_type` select `["memory","filesystem","gcs"]`, `artifact_handling_mode` select `["ignore","embed","reference"]`, allow/deny lists as comma-sep text, timeouts/intervals as number (config_portal/backend/server.py:970-1159).

| Method + route (visible part) | Behavior |
|---|---|
| `GET /api/default_options?path=advanced\|quick` | copies `INIT_DEFAULT`, drops `EXCLUDE_OPTIONS=["container_engine"]`; `quick` also drops `broker_url,broker_vpn,broker_username,broker_password,container_engine` and forces `dev_mode=True`, `broker_type="3"` (config_portal/backend/server.py:1169-1195) |
| `GET /api/form_schema?type=agent\|gateway` | `agent` returns `AGENT_DEFAULTS` + field definitions; `gateway` returns `GATEWAY_DEFAULTS` + `meta.artifact_service_types=[use_default_shared_artifact,memory,filesystem,gcs]`; else 400 (config_portal/backend/server.py:1197-1234) |
| `GET /api/available_tools` | groups `tool_registry.get_all_tools()` by `category` with hardcoded `group_descriptions` for `artifact_management,data_analysis,general,web,audio,image,test` (config_portal/backend/server.py:1236-1274) |
| `POST /api/save_gateway_config` | reads `{gateway_name_input, ...}` then (file truncated in chunk at `config_options = data.`) hands config back via `shared_config` (config_portal/backend/server.py:1276-1288) |

Remainder of `server.py` (638 lines total) is truncated in the chunk after line ~1288 and is not summarized beyond what is visible.

## Frontend providers and flows
`app/common/providerModels.ts` (config_portal/frontend/app/common/providerModels.ts:1401-1537): `PROVIDER_ENDPOINTS{openai,anthropic,google,aws,cohere}`, `LLM_PROVIDER_OPTIONS["",openai,anthropic,google,azure,aws_bedrock,openai_compatible]`, `PROVIDER_PREFIX_MAP{openai:openai,anthropic:anthropic,google:openai,openai_compatible:openai,azure:azure,aws_bedrock:bedrock}`, `PROVIDER_MODELS{openai:[gpt-5,...],anthropic:[claude-...],google:[gemini-...],bedrock:[...],custom:[]}`, `PROVIDER_NAMES`, `fetchModelsFromCustomEndpoint(endpointUrl, apiKey)` doing `GET {baseUrl}v1/models` with `Authorization: Bearer`, `formatModelName` prefixing `provider/model` unless `/` present.

`InitializationFlow.tsx` (config_portal/frontend/app/components/InitializationFlow.tsx:2152-2259): `pathSelectionStep` + `advancedInitSteps[project-setup,broker-setup,ai-provider-setup,orchestrator-setup,webui-gateway-setup,completion]` + `quickInitSteps[ai-provider-setup,completion]`; fetches `/api/default_options?path=${setupPath}` on `setupPath` change; `updateData` watches `setupPath` and `showSuccess`.

`AddAgentFlow.tsx` (config_portal/frontend/app/components/AddAgentFlow.tsx:1558-1809): `AgentFormData` fields (`agent_name,namespace,supports_streaming,model_provider,instruction,session/artifact services,tools,agent_card_*,inter_agent_communication_*`); `addAgentSteps[agent-basic,agent-services,agent-features,agent-tools,agent-card,agent-review]`; review step POSTs `{agent_name_input, config: processedConfig}` to `${serverUrl}/api/save_agent_config` with `tool_type`-first tool cleaning and `agent_card_skills_str` JSON parsing, then POSTs `/api/shutdown`; loader fetches `/api/form_schema?type=agent` + `/api/available_tools`.

`AddGatewayFlow.tsx` (config_portal/frontend/app/components/AddGatewayFlow.tsx:1931-2068): `GatewayFormData{gateway_name_input,namespace,gateway_id,artifact_service_type,artifact_service_base_path,artifact_service_scope,system_purpose,response_format}`; `gatewaySteps[basicInfo,artifactConfig,responseCustomization,review]`; loads `${serverUrl}/api/form_schema?type=gateway` with hardcoded `serverUrl="http://localhost:5002"`, submits `{gateway_name_input, config: formData}` to `/api/save_gateway_config`, then `/api/shutdown`.

`PluginCatalogFlow.tsx` + `types.ts` (config_portal/frontend/app/components/PluginCatalogFlow/PluginCatalogFlow.tsx:2489-2679, config_portal/frontend/app/components/PluginCatalogFlow/types.ts:3536-3586): state `plugins,filteredPlugins,searchTerm,typeFilter(all|agents|gateways|tools|custom),selectedPluginForModal,pluginToInstall`; `fetchPlugins` hits `/api/plugin_catalog/plugins`, `fetchRegistries` hits `/api/plugin_catalog/registries`; install POSTs `{pluginId, componentName}` to `/api/plugin_catalog/plugins/install`; add-registry POSTs `{path_or_url, name?}`; refresh POSTs `/api/plugin_catalog/registries/refresh`; `PluginViewData.source_type: "git"|"local"` mirrors backend models.

## Steps, UI kit, shell and build
Init steps visible in chunk: `AIProviderSetup` (fields `llm_provider,llm_endpoint_url,llm_api_key,llm_model_name,aws_model_id,aws_access_key,aws_secret_access_key,aws_session_token`, tests config, uses `PROVIDER_*` helpers), `BrokerSetup`, `CompletionStep`, `DatabaseSetup` (59 lines), `OrchestratorSetup`, `PathSelectionStep`, `ProjectSetup{namespace}`, `WebUIGatewaySetup`, plus `steps/init/types.ts{PathSelectionData,ProjectSetupData,DatabaseSetupData,...}`; agent steps `AgentBasicInfoStep,AgentServicesStep,AgentFeaturesStep,AgentToolsStep,AgentCardStep`; gateway steps `GatewayBasicInfoStep,GatewayArtifactServiceStep,GatewayResponseCustomizationStep,GatewayReviewStep`; shared `StepIndicator`, `SuccessScreen/DocResourceCard/TutorialCard`, and `ui/{AutocompleteInput,Button,Checkbox,ChipInput,ConfirmationModal,FormField,InfoBoxes,Input,KeyValueInput,ListInput,Modal,Select,Toggle}` (chunk section headers).

Shell: `routes/_index.tsx` switches the four flows on `searchParams.get("config_mode")` with default `initialize` and title `Solace Agent Mesh - Config Portal` (config_portal/frontend/app/routes/_index.tsx:9085-9145); `root.tsx` (50 lines), `entry.client.tsx` (13 lines). Build: Remix+Vite app `solace-agent-mesh-config-portal-frontend` (`build: remix vite:build`, `dev: remix vite:dev`, `typecheck: tsc`, engines `node >=25.5.0 <26`), Tailwind theme adds `solace-blue #20344a, solace-green #00af83, solace-dark-green #068f6c, solace-light-blue #032034`, Vite dev proxy `/api -> http://localhost:5002`, `tsconfig` path `~/* -> ./app/*`, `ignore-scripts=true`, eslint/react/a11y/typescript configs (config_portal/frontend/package.json:9159-9220, config_portal/frontend/tailwind.config.ts:9231-9265, config_portal/frontend/vite.config.ts:9295-9319, config_portal/frontend/tsconfig.json:9265-9295, config_portal/frontend/.npmrc:1392-1396, config_portal/frontend/.eslintrc.cjs:1291-1378).

**Covers:** `config_portal/backend/common.py`, `config_portal/backend/plugin_catalog/constants.py`, `config_portal/backend/plugin_catalog/models.py`, `config_portal/backend/plugin_catalog/registry_manager.py`, `config_portal/backend/plugin_catalog/scraper.py`, `config_portal/backend/plugin_catalog_server.py`, `config_portal/backend/server.py`, `config_portal/frontend/app/common/providerModels.ts`, `config_portal/frontend/app/components/AddAgentFlow.tsx`, `config_portal/frontend/app/components/AddGatewayFlow.tsx`, `config_portal/frontend/app/components/InitializationFlow.tsx`, `config_portal/frontend/app/components/PluginCatalogFlow/`, `config_portal/frontend/app/components/steps/`, `config_portal/frontend/app/components/ui/`, `config_portal/frontend/app/routes/_index.tsx`, `config_portal/frontend/app/root.tsx`, `config_portal/frontend/app/entry.client.tsx`, `config_portal/frontend/package.json`, `config_portal/frontend/vite.config.ts`, `config_portal/frontend/tailwind.config.ts`, `config_portal/frontend/tsconfig.json`, `config_portal/frontend/postcss.config.js`, `config_portal/frontend/.eslintrc.cjs`, `config_portal/frontend/.gitignore`, `config_portal/frontend/.npmrc`
