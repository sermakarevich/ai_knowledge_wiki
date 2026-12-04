> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Cli
**In one sentence:** The `cli/` component is the `solace-agent-mesh` / `sam` Click command-line application that scaffolds projects (`init`, `add`), manages plugins, runs mesh configs, serves docs, lists built-in tools, runs evaluations, and sends/stream-tasks to a live gateway.
## Key points
- The package version is pinned in one place as `__version__ = "1.28.8"` in `cli/__init__.py:2`.
- The root Click group `cli()` in `cli/main.py:65` registers exactly eight subcommands — `init`, `run`, `add`, `plugin`, `eval`, `docs`, `tools`, `task` — plus eager `-v/--version` and `--suppress-warnings` flags (`cli/main.py:50`, `cli/main.py:71-78`).
- `sam init` is orchestrated by `run_init_flow()` through seven ordered steps (Broker Setup → Project Directory Setup → Project Files Creation → Main Orchestrator Configuration → Web UI Gateway Configuration → Platform Service Configuration → `.env` File Creation) (`cli/commands/init_cmd/__init__.py:133-145`).
- `sam add` is a group with `agent`, `gateway`, `proxy` subcommands that render `configs/agents/*_agent.yaml`, `configs/gateways/*_config.yaml` + `src/<snake>/app.py|component.py`, and `configs/agents/*_proxy.yaml` from templates via placeholder replacement (`cli/commands/add_cmd/__init__.py:7-18`, `cli/commands/add_cmd/agent_cmd.py:41-55`, `cli/commands/add_cmd/gateway_cmd.py:96-104`, `cli/commands/add_cmd/proxy_cmd.py:12-38`).
- `sam plugin` manages out-of-tree components with five subcommands — `create`, `install`, `add`, `build`, `catalog` — supporting `agent|gateway|tool|workflow|custom` types and install sources (PyPI name, local dir, wheel, `git+`/`.git` URL) (`cli/commands/plugin_cmd/__init__.py:11-18`, `cli/commands/plugin_cmd/create_cmd.py:11`, `cli/commands/plugin_cmd/install_cmd.py:112-138`).
- `sam run` / `sam task run` share `discover_config_files()` which defaults to recursive `configs/**/*.yaml|yml`, skips `_`-prefixed and `shared_config*` files, and applies `-s/--skip` basename filtering (`cli/utils.py:232-292`, `cli/commands/run_cmd.py:41-50`, `cli/commands/task_cmd/sam_runner.py:1`).
- `sam task send` vs `sam task run` share `execute_task()` (`cli/commands/task_cmd/common.py:112-322`): POST JSON-RPC `message/stream` to `/api/v1/message:stream`, subscribe SSE at `/api/v1/sse/subscribe/{task_id}`, assemble text via `MessageAssembler`, record to `sse_events.yaml`, save `response.txt`, download artifacts and `{task_id}.stim` (`cli/commands/task_cmd/sse_client.py:58-61`, `cli/commands/task_cmd/message_assembler.py:43-73`, `cli/commands/task_cmd/event_recorder.py:42-61`, `cli/commands/task_cmd/artifact_handler.py:24-75`).
- Shared helpers in `cli/utils.py:1-345` centralize prompting (`ask_if_not_provided`, `ask_yes_no_question`, `ask_question`), name normalization (`get_formatted_names`), template loading from `templates/`, `.env`/logging bootstrap, `wait_for_server(url, timeout=30)`, and SQLite/PostgreSQL validation (`create_and_validate_database`).
---
## Entry point and top-level group
Root CLI definition (`cli/main.py:1-86`):

```python
@click.group(context_settings=dict(help_option_names=['-h', '--help']))
@click.option('-v', '--version', is_flag=True, callback=_version_callback, expose_value=False, is_eager=True, help="Show the CLI version and exit.")
@click.option('--suppress-warnings', is_flag=True, expose_value=False, is_eager=True, help="Suppress warnings emitted by Python's warnings module.")
def cli():
    """Solace CLI Application"""
    feature_flags.initialize()
```

Registration (verbatim, `cli/main.py:71-78`):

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

Version helper reports both packages when present (`cli/main.py:27-39`):

```python
version_lines = [f"solace-agent-mesh: {__version__}"]
enterprise_version = version('solace-agent-mesh-enterprise')
```

| Command | Entry | Purpose |
|---|---|---|
| `init` | `cli/commands/init_cmd/__init__.py:176` | Scaffold new project (broker, dirs, orchestrator, webui, platform, `.env`) |
| `run` | `cli/commands/run_cmd.py:40` | Load `.env`, discover YAMLs, exec `solace_ai_connector.main` |
| `add` | `cli/commands/add_cmd/__init__.py:7` | `add agent|gateway|proxy` skeletons |
| `plugin` | `cli/commands/plugin_cmd/__init__.py:11` | `plugin create|install|add|build|catalog` |
| `eval` | `cli/commands/eval_cmd.py:9` | `eval <PATH> [-v]` via `evaluation.run:main` |
| `docs` | `cli/commands/docs_cmd.py:26` | Serve static docs on `-p/--port` (default `8585`) |
| `tools` | `cli/commands/tools_cmd.py:234` | `tools list [--category/-c] [--detailed/-d] [--json]` |
| `task` | `cli/commands/task_cmd/__init__.py:11` | `task send|run` against webui gateway |

## `add` — agent / gateway / proxy scaffolding
Group (verbatim, `cli/commands/add_cmd/__init__.py:7-18`):

```python
@click.group(name="add")
def add():
    """
    Creates templates for agents, gateways, or proxies.
    """
```

### `add agent` (`cli/commands/add_cmd/agent_cmd.py:1-726`)
- Helpers: `_append_to_env_file(project_root, key, value)` appends `KEY="value"` to `.env` (`cli/commands/add_cmd/agent_cmd.py:27-38`); `_write_agent_yaml_from_data(agent_name_input, config_options, project_root)` writes `configs/agents/<snake>_agent.yaml` from `agent_template.yaml` (`cli/commands/add_cmd/agent_cmd.py:41-55`).
- Session-service block: `*default_session_service` unless `session_service_type != USE_DEFAULT_SHARED_SESSION`, else emits `type: "<type>"` + `default_behavior: "<behavior>"` and for `sql` adds `database_url: "${<SNAKE_UPPER>_DATABASE_URL, sqlite:///<snake>.db}"` (`cli/commands/add_cmd/agent_cmd.py:60-84`).
- Artifact-service block: `*default_artifact_service` unless `artifact_service_type != USE_DEFAULT_SHARED_ARTIFACT`, else emits `type`, `base_path` (filesystem), `bucket_name|endpoint_url|region` (s3), `artifact_scope` (`cli/commands/add_cmd/agent_cmd.py:85-110`).
- Tools default: MCP tools without `connection_params.timeout` get `timeout = 30` (`cli/commands/add_cmd/agent_cmd.py:138-144`); placeholders replaced include `__AGENT_NAME__`, `__NAMESPACE__`, `__SUPPORTS_STREAMING__`, `__MODEL_PROVIDER__`, `__MODEL_ALIAS__`, `__INSTRUCTION__`, `__TOOLS_CONFIG__`, `__SESSION_SERVICE__`, `__ARTIFACT_SERVICE__`, `__AGENT_CARD_*`, `__INTER_AGENT_COMMUNICATION_*` (`cli/commands/add_cmd/agent_cmd.py:202-301`).
- `--gui` path calls `launch_add_agent_web_portal(cli_options)` which runs Flask at `http://127.0.0.1:5002/?config_mode=addAgent`, waits via `wait_for_server()`, opens browser, and returns `(agent_name_input, config, project_root)` on `status == "success_from_gui_save"` (`cli/commands/add_cmd/web_add_agent_step.py:1-103`).

### `add gateway` (`cli/commands/add_cmd/gateway_cmd.py:1-323`)
- `create_gateway_files(gateway_name_input, cli_options, project_root, skip_interactive)` prompts `namespace`, `gateway_id` (default `<kebab>-gateway`), `artifact_service_type` in `[USE_DEFAULT_SHARED_ARTIFACT, memory, filesystem, gcs]`, `artifact_service_scope` in `[namespace, app, custom]`, and `system_purpose`/`response_format` via `click.edit()` (`cli/commands/add_cmd/gateway_cmd.py:18-109`).
- Emits three templated files plus `__init__.py`: `gateway_config_template.yaml → configs/gateways/<snake>_config.yaml`, `gateway_app_template.py → src/<snake>/app.py`, `gateway_component_template.py → src/<snake>/component.py` (`cli/commands/add_cmd/gateway_cmd.py:191-217`); placeholders `__GATEWAY_NAME_SNAKE_CASE__`, `__GATEWAY_NAME_PASCAL_CASE__`, `__GATEWAY_NAME_UPPER_CASE__`, `__GATEWAY_NAME_KEBAB_CASE__`, `__APP_CONFIG_NAMESPACE__`, `__GATEWAY_ID__`, `__ARTIFACT_SERVICE__`, `__SYSTEM_PURPOSE__`, `__RESPONSE_FORMAT__` (`cli/commands/add_cmd/gateway_cmd.py:179-189`).
- Flags (verbatim option names, `cli/commands/add_cmd/gateway_cmd.py:236-265`):

| Flag | Type |
|---|---|
| `--namespace` | `str` |
| `--gateway-id` | `str` |
| `--artifact-service-type` | `Choice([USE_DEFAULT_SHARED_ARTIFACT, memory, filesystem, gcs])` |
| `--artifact-service-base-path` | `str` |
| `--artifact-service-scope` | `Choice([namespace, app, custom])` |
| `--system-purpose` | `str` |
| `--response-format` | `str` |
| `--skip` | `is_flag` |
| `--gui` | `is_flag` → `launch_add_gateway_web_portal()` at `http://127.0.0.1:5002/?config_mode=addGateway` |

### `add proxy` (`cli/commands/add_cmd/proxy_cmd.py:1-101`)
- `_write_proxy_yaml(proxy_name_input, project_root)` loads `proxy_template.yaml`, replaces only `__PROXY_NAME__` with `PASCAL_CASE_NAME`, writes `configs/agents/<snake>_proxy.yaml` (`cli/commands/add_cmd/proxy_cmd.py:12-38`).
- `add_proxy(name, skip)`: `NAME` required, `--skip` skips prompts; missing name errors and non-zero exit on write failure (`cli/commands/add_cmd/proxy_cmd.py:68-101`).

## `init` — project scaffolding flow
Orchestrator (`cli/commands/init_cmd/__init__.py:133-175`):

```python
steps = [
    ("Broker Setup", broker_setup_step),
    ("Project Directory Setup", lambda opts, defs, skip: create_project_directories(project_root)),
    ("Project Files Creation", lambda opts, defs, skip: create_project_files(project_root)),
    ("Main Orchestrator Configuration", lambda opts, defs, skip: create_orchestrator_config(project_root, opts, skip)),
    ("Web UI Gateway Configuration", lambda opts, defs, skip: create_webui_gateway_config(project_root, opts, skip, defs)),
    ("Platform Service Configuration", lambda opts, defs, skip: create_platform_service_config(project_root, opts, skip, defs)),
    (".env File Creation", lambda opts, defs, skip: create_env_file(project_root, opts, skip)),
]
```

- `--gui` launches `perform_web_init()` (Flask `run_flask("127.0.0.1", 5002, shared_config)`, `portal_url = "http://127.0.0.1:5002"`) and is incompatible with `--skip` (`cli/commands/init_cmd/__init__.py:153-163`, `cli/commands/init_cmd/web_init_step.py:25-38`); key remap `llm_api_key → llm_service_api_key`, `llm_endpoint_url → llm_service_endpoint`, `llm_model_name → llm_service_model_name` plus planning/general fallbacks (`cli/commands/init_cmd/web_init_step.py:68-98`).
- `DEFAULT_INIT_VALUES` flattens `ORCHESTRATOR_DEFAULTS` and sets `broker_type="1"`, `broker_url="ws://localhost:8008"`, `namespace="solace_app/"`, `container_engine="docker"` (`cli/commands/init_cmd/__init__.py:35-130`).

| `init` flag (selection) | Choices / default |
|---|---|
| `--skip`, `--gui` | `is_flag` |
| `--broker-type` | `1|2|3|solace|container|dev_mode|dev_broker|dev` |
| `--broker-url/--broker-vpn/--broker-username/--broker-password` | `str` |
| `--container-engine` | `podman|docker` |
| `--dev-mode` (`dev_mode_flag`) | `is_flag` |
| `--session-service-type` | `memory|vertex_rag|sql` |
| `--session-service-behavior` | `PERSISTENT|RUN_BASED` |
| `--artifact-service-type` | `memory|filesystem|gcs|s3` |
| `--artifact-service-scope` | `namespace|app|custom` |
| `--artifact-handling-mode` | `ignore|embed|reference` |
| `--llm-service-endpoint/--llm-service-api-key/--llm-service-planning-model-name/--llm-service-general-model-name`, `--namespace`, `--agent-name` | `str` |

Sub-steps:
- `broker_step.py:1-202` — `broker_setup_step(options, default_values, skip_interactive)` handles `1/existing` (prompt url/vpn/user/pass), `2/container` (check `podman|docker`, run `{engine}{CONTAINER_RUN_COMMAND}` via `os.system`), `3/dev` (set `dev_mode="true"`, minimal internal broker).
- `directory_step.py:1-29` — `create_project_directories()` makes `configs/`, `configs/gateways`, `configs/agents`, `configs/services`, `src/` (`cli/commands/init_cmd/directory_step.py:6-18`).
- `project_files_step.py:1-39` — writes `src/__init__.py` (`# Source directory`) and `requirements.txt` with `solace-agent-mesh~=<cli_version>` (`cli/commands/init_cmd/project_files_step.py:6-22`).
- `orchestrator_step.py:1-546` — `ORCHESTRATOR_DEFAULTS` (`agent_name="OrchestratorAgent"`, `supports_streaming=True`, `artifact_service={type: filesystem, base_path: /tmp/samv2, artifact_scope: namespace}`, `agent_card.description="The Orchestrator component..."`, `inter_agent_communication={allow_list: [*]}`) and `create_orchestrator_config()` validates `^[a-zA-Z0-9_]+$`, then renders `shared_config.yaml` + orchestrator YAML with Bedrock vs LiteLLM (`model/api_base/api_key`) branches (`cli/commands/init_cmd/orchestrator_step.py:11-40`, `cli/commands/init_cmd/orchestrator_step.py:43-145`).
- `webui_gateway_step.py:1-231` — `WEBUI_GATEWAY_DEFAULTS` (`webui_fastapi_host="127.0.0.1"`, `webui_fastapi_port=8000`, `webui_fastapi_https_port=8443`, `webui_frontend_bot_name="Solace Agent Mesh"`) and `create_webui_gateway_config()` writes `configs/gateways/webui.yaml` with SQL session block `database_url: "${WEB_UI_GATEWAY_DATABASE_URL, sqlite:///webui_gateway.db}"` (`cli/commands/init_cmd/webui_gateway_step.py:9-29`, `cli/commands/init_cmd/webui_gateway_step.py:132-165`).
- `platform_service_step.py:1-86` — `PLATFORM_SERVICE_DEFAULTS={platform_api_host: 127.0.0.1, platform_api_port: 8001}`; skipped when `add_webui_gateway` is false; copies `platform.yaml` template verbatim to `configs/services/platform.yaml` (`cli/commands/init_cmd/platform_service_step.py:8-32`).
- `env_step.py:1-329` — `ENV_DEFAULTS` (`LLM_SERVICE_ENDPOINT`, `SOLACE_BROKER_URL="ws://localhost:8008"`, `NAMESPACE="my_project_namespace/"`, `FASTAPI_HOST/PORT`, `PLATFORM_API_HOST/PORT`, `SAM_AUTHORIZATION_CONFIG='{"authorization_service": {"type": "none"}}'`) and `create_env_file()` branches Bedrock (`BEDROCK_MODEL_NAME/ID`, `AWS_*`) vs generic LLM (`LLM_SERVICE_ENDPOINT/API_KEY/PLANNING/GENERAL`), appends trailing `/` to `NAMESPACE`, synthesizes `PLATFORM_SERVICE_URL` from SSL/host/port (`cli/commands/init_cmd/env_step.py:7-49`, `cli/commands/init_cmd/env_step.py:150-244`).
- `database_step.py:1-92` — `database_setup_step()` supports `gateway/web_ui_gateway_database_url → data/webui_gateway.db` and `orchestrator/orchestrator_database_url → data/<kebab>.db`, defaulting to `sqlite:///<resolved>` or prompting `sqlite|postgresql`, then `create_and_validate_database()` (`cli/commands/init_cmd/database_step.py:34-78`).

## `plugin` — create / install / add / build / catalog
Group (verbatim, `cli/commands/plugin_cmd/__init__.py:11-18`):

```python
@click.group("plugin")
def plugin():
    """Manage SAM plugins: create, add components, and build."""
```

- `create` (`cli/commands/plugin_cmd/create_cmd.py:150-170`): `PLUGIN_TYPES=["agent","gateway","tool","workflow","custom"]`, `DEFAULT_PLUGIN_TYPE="agent"`; flags `--type/--author-name/--author-email/--description/--version/--skip`; rejects names colliding with `is_official_plugin()`; scaffolds `<kebab>/config.yaml` (`plugin_<type>_config_template.yaml`), `pyproject.toml` (`plugin_pyproject_template.toml`), `src/<snake>/__init__.py` (+ `tools.py` for agent/tool, `app.py`+`component.py` for gateway, YAML-only + comment `__init__.py` for workflow, `app.py` for custom) and `README.md` (`cli/commands/plugin_cmd/create_cmd.py:42-148`).
- `install` (`cli/commands/plugin_cmd/install_cmd.py:112-162`): `install_plugin(plugin_source, installer_command)` defaults to `SAM_PLUGIN_INSTALL_COMMAND` or `pip3 install {package}` (must contain `{package}`); resolves official names via `get_official_plugin_url()`; classifies `pypi|repository(.git)|git(git+)|local(dir)|wheel(.whl/.tar.gz)|module`; clones git to temp dir, reads `project.name` from `pyproject.toml` (dash→underscore), runs installer, resolves path via `get_module_path()` (`cli/commands/plugin_cmd/install_cmd.py:18-111`).
- `add` (`cli/commands/plugin_cmd/add_cmd.py:60-140`): `add <component_name> --plugin <module|path|git-url> [--install-command]`; requires plugin `pyproject.toml` + `config.yaml`; substitutes `__COMPONENT_SNAKE_CASE_NAME__`, `__COMPONENT_UPPER_SNAKE_CASE_NAME__`, `__COMPONENT_KEBAB_CASE_NAME__`, `__COMPONENT_PASCAL_CASE_NAME__`, `__COMPONENT_SPACED_NAME__`, `__COMPONENT_SPACED_CAPITALIZED_NAME__`; routes by plugin `type`: `agent|tool → configs/agents`, `gateway → configs/gateways`, `workflow → configs/workflows`, else `configs/plugins`; filename `<kebab>.yaml` (`cli/commands/plugin_cmd/add_cmd.py:28-59`).
- `build` (`cli/commands/plugin_cmd/build_cmd.py:8-87`): `build [PLUGIN_PATH=. ]` requires `pyproject.toml`, runs `python -m build`, lists `dist/` artifacts (`cli/commands/plugin_cmd/build_cmd.py:31-56`).
- `catalog` (`cli/commands/plugin_cmd/catalog_cmd.py:76-147`): `catalog [-p/--port=5003] [--install-command]`; validates `{package}` placeholder into `SAM_PLUGIN_INSTALL_COMMAND`; serves `create_plugin_catalog_app(shared_config)` at `http://{CONFIG_PORTAL_HOST|127.0.0.1}:{port}/?config_mode=pluginCatalog` via multiprocessing, `wait_for_server()`, `webbrowser.open()` (`cli/commands/plugin_cmd/catalog_cmd.py:1-47`).
- `official_registry.py:1-183` — `get_official_plugins()` (cached) fetches GitHub-contents API (`https://api.github.com/repos/{owner}/{repo}/contents?ref={branch}`) or local dir, ignoring `[.git, __pycache__, .venv, node_modules, .vscode, .github]`; `is_official_plugin(name)` and `get_official_plugin_url(name)` prefer `PUBLISHED_OFFICIAL_PLUGINS_TO_PYPI` then registry map (`cli/commands/plugin_cmd/official_registry.py:30-77`, `cli/commands/plugin_cmd/official_registry.py:140-148`).

## `run`, `eval`, `docs`, `tools`
- `run` (`cli/commands/run_cmd.py:40-147`): signature `run(files, skip_files, system_env)`; `files: nargs=-1` (file|dir), `-s/--skip` multiple, `-u/--system-env` skips `.env`; loads `.env` via `find_dotenv/load_dotenv`, absolutizes `LOGGING_CONFIG_PATH`, configures `solace_ai_connector.common.logging_config:configure_from_file` with stdout fallback, calls `initialize()`, then `discover_config_files(files, skip_files)` and rewrites `sys.argv` to `solace-ai-connector` before `solace_ai_connector.main:main()` (`cli/commands/run_cmd.py:12-39`, `cli/commands/run_cmd.py:58-147`).
- `eval` (`cli/commands/eval_cmd.py:9-46`): `eval <PATH> [-v/--verbose]`; `test_suite_config_path` must exist; sets `LOGGING_CONFIG_PATH=configs/logging_config.yaml` when present, then `evaluation.run:main(test_suite_config_path, verbose=verbose)` (`cli/commands/eval_cmd.py:4-31`).
- `docs` (`cli/commands/docs_cmd.py:26-62`): `docs [-p/--port=8585]`; prefers `<cli_root>/assets/docs`, falls back to `docs/build` (`Serving development documentation`), else `error_exit`; strips `/solace-agent-mesh` prefix and 404-redirects to `/solace-agent-mesh/docs/documentation/getting-started/introduction/` (`cli/commands/docs_cmd.py:9-25`).
- `tools list` (`cli/commands/tools_cmd.py:234-242`): flags `--category/-c`, `--detailed/-d`, `--json`; reads `solace_agent_mesh.agent.tools.registry:tool_registry` (`get_tools_by_category` / `get_all_tools`); brief groups by `category` sorted, detailed adds `parameters` (`format_parameter_schema`: `name (type, required|optional): desc`) and `required_scopes`, JSON via `tools_to_json(tools, detailed)` (`cli/commands/tools_cmd.py:3-233`).

## `task` — send / run against live gateway
Group (verbatim, `cli/commands/task_cmd/__init__.py:11-18`):

```python
@click.group("task")
def task():
    """Send tasks to the webui gateway and receive streaming responses."""
```

Shared core `execute_task(message, url, agent, session_id, token, files, timeout, output_dir, quiet, no_stim, debug, session_hint="")` (`cli/commands/task_cmd/common.py:112-322`):
```python
payload = {"jsonrpc": "2.0", "id": f"req-{uuid.uuid4()}", "method": "message/stream",
  "params": {"message": {"role": "user", "parts": parts, "messageId": f"msg-{uuid.uuid4()}",
  "kind": "message", "contextId": effective_session_id, "metadata": {"agent_name": agent}}}}
```
POSTs to `{url}/api/v1/message:stream`, defaults `output_dir=/tmp/sam-task-{taskId}`, streams via `SSEClient`, saves `response.txt` + `sse_events.yaml`, downloads session artifacts + STIM (`/api/v1/tasks/{task_id}`), prints `Session ID / Task ID / Output directory / Events recorded` (`cli/commands/task_cmd/common.py:170-322`).

| Flag | `task send` default | `task run` default |
|---|---|---|
| `MESSAGE` (arg) | required | required |
| `--url/-u` (`SAM_WEBUI_URL`) | `http://localhost:8000` (`cli/commands/task_cmd/send.py:22-28`) | same (`cli/commands/task_cmd/run.py:109-116`) |
| `--agent/-a` (`SAM_AGENT`) | `orchestrator` | `orchestrator` |
| `--session-id/-s` | new `uuid4` | new `uuid4` |
| `--token/-t` (`SAM_AUTH_TOKEN`) | `None` | `None` |
| `--file/-f` | multiple attach as `{"kind":"file","file":{"bytes":base64,"name":..,"mimeType":..}}` (`cli/commands/task_cmd/common.py:72-95`) | same + `--config/-c` YAMLs + `--skip/-s` + `--startup-timeout=60` + `--system-env` |
| `--timeout` | `120` | `300` |
| `--output-dir/-o` | `/tmp/sam-task-{taskId}` | `/tmp/sam-task-run-{uuid4}` + `sam.log` |
| `--quiet/-q`, `--no-stim`, `--debug` | flags | flags |

- `send` resolves `--agent` via `GET {url}/api/v1/agentCards` + `get_agent_name_from_cards()` (exact → case-insensitive → partial) and aborts `Agent '<x>' not found` (`cli/commands/task_cmd/send.py:140-162`, `cli/commands/task_cmd/common.py:30-58`).
- `run` (`cli/commands/task_cmd/run.py:148-278`) starts `SAMRunner(config_files, log_file, load_env)` (loads/merges configs via `load_config/merge_config`, `SolaceAiConnector.run()`, file-log `stdout_log_level=WARNING`, `log_file_level=INFO`), polls `wait_for_agents()` (poll `1.0s`, `stabilization_wait=2.0s`) until target agent appears, then `execute_task()` and always `sam_runner.stop()` (`cli/commands/task_cmd/sam_runner.py:7-90`, `cli/commands/task_cmd/run.py:33-91`).
- `SSEClient(base_url, timeout=300, token, debug)` (`cli/commands/task_cmd/sse_client.py:36-61`): `GET {base}/api/v1/sse/subscribe/{task_id}` with `httpx.Timeout(connect=30, read=60, write=30, pool=30)`; parses `event:`/`data:` frames split on `\n\n`, JSON-decodes, enforces overall `timeout` (`cli/commands/task_cmd/sse_client.py:88-157`).
- `MessageAssembler` (`cli/commands/task_cmd/message_assembler.py:28-88`): handles `status-update` (append `parts[kind=text]`), `artifact-update`, final `task` (`state==failed → is_error`), RPC `error`; mirrors frontend `ChatProvider`.
- `EventRecorder(output_dir)` (`cli/commands/task_cmd/event_recorder.py:20-72`): `record_event(event_type, data)` with `sequence` + UTC `timestamp`; `save("sse_events.yaml")` writes `{recorded_at, total_events, events}`.
- `ArtifactHandler(base_url, session_id, output_dir, token)` (`cli/commands/task_cmd/artifact_handler.py:16-124`): `GET /api/v1/artifacts/{session}/{filename}[/versions/{v}]` (60s) into `<out>/artifacts/<basename>`, `list_artifacts()` (30s), `download_all_artifacts()` ignores 404.

## `utils` — shared helpers
- Prompting: `ask_yes_no_question(question, default=False)` wraps `click.confirm` with non-TTY EOF→default fallback (`cli/utils.py:12-22`); `ask_question(...)` wraps `click.prompt` similarly (`cli/utils.py:25-44`); `ask_if_not_provided(options, key, question, default, none_interactive=False, choices, hide_input, is_bool, type)` fills `options[key]` only when missing/`None` (`cli/utils.py:47-78`).
- Templates/names: `get_cli_root_dir()` = `../` of `cli/` (`cli/utils.py:81-86`); `load_template(name, parser, *args)` reads `<root>/templates/<name>`, raises `FileNotFoundError` (`cli/utils.py:89-111`); `get_formatted_names(name)` normalizes `[\s\-_]+→_`, splits camel/acronyms, returns `{KEBAB_CASE_NAME, PASCAL_CASE_NAME, SNAKE_CASE_NAME, SNAKE_UPPER_CASE_NAME, SPACED_NAME, SPACED_CAPITALIZED_NAME}` (`cli/utils.py:114-141`); `indent_multiline_string(text, indent=4, initial_indent=False)` (`cli/utils.py:193-214`).
- Runtime: `get_module_path(name)` via `importlib` (`cli/utils.py:144-155`); `error_exit(message, exit_code=1)` → `raise click.Abort` (`cli/utils.py:158-162`); `get_sam_cli_home_dir()` honors `SAM_CLI_HOME` else `cwd/.sam` (`cli/utils.py:165-190`); `wait_for_server(url, timeout=30)` polls `requests.get` every `0.5s` for `200` (`cli/utils.py:217-228`); `discover_config_files(paths, skip_files=())` as tabulated above (`cli/utils.py:231-292`); `create_and_validate_database(database_url, db_name)` creates SQLite dirs, sets `PRAGMA foreign_keys=ON`, requires `psycopg2` for `postgresql`, then connect/dispose (`cli/utils.py:294-343`).

> Truncated in source chunk `04-cli.md` (contents beyond the excerpt not claimed): `cli/commands/add_cmd/agent_cmd.py` after ~line 344 (15166 chars cut — remainder of `_write_agent_yaml_from_data` / `add_agent` CLI options); `cli/commands/add_cmd/gateway_cmd.py` tail (840 chars cut — end of `add_gateway` gui/cli branch); `cli/commands/init_cmd/__init__.py` after `--enable-builtin-artifact-tools` (~3597 chars cut — rest of `init` flags and `run_init_flow` head); `cli/commands/init_cmd/orchestrator_step.py` after shared-config model section (~9920 chars cut — rest of template substitution and file writes); `cli/commands/plugin_cmd/create_cmd.py` tail (705 chars cut — end of README generation).

**Covers:** `cli/__init__.py`, `cli/main.py`, `cli/utils.py`, `cli/commands/add_cmd/__init__.py`, `cli/commands/add_cmd/agent_cmd.py`, `cli/commands/add_cmd/gateway_cmd.py`, `cli/commands/add_cmd/proxy_cmd.py`, `cli/commands/add_cmd/web_add_agent_step.py`, `cli/commands/add_cmd/web_add_gateway_step.py`, `cli/commands/docs_cmd.py`, `cli/commands/eval_cmd.py`, `cli/commands/init_cmd/__init__.py`, `cli/commands/init_cmd/broker_step.py`, `cli/commands/init_cmd/database_step.py`, `cli/commands/init_cmd/directory_step.py`, `cli/commands/init_cmd/env_step.py`, `cli/commands/init_cmd/orchestrator_step.py`, `cli/commands/init_cmd/platform_service_step.py`, `cli/commands/init_cmd/project_files_step.py`, `cli/commands/init_cmd/web_init_step.py`, `cli/commands/init_cmd/webui_gateway_step.py`, `cli/commands/plugin_cmd/__init__.py`, `cli/commands/plugin_cmd/add_cmd.py`, `cli/commands/plugin_cmd/build_cmd.py`, `cli/commands/plugin_cmd/catalog_cmd.py`, `cli/commands/plugin_cmd/create_cmd.py`, `cli/commands/plugin_cmd/install_cmd.py`, `cli/commands/plugin_cmd/official_registry.py`, `cli/commands/run_cmd.py`, `cli/commands/task_cmd/__init__.py`, `cli/commands/task_cmd/artifact_handler.py`, `cli/commands/task_cmd/common.py`, `cli/commands/task_cmd/event_recorder.py`, `cli/commands/task_cmd/message_assembler.py`, `cli/commands/task_cmd/run.py`, `cli/commands/task_cmd/sam_runner.py`, `cli/commands/task_cmd/send.py`, `cli/commands/task_cmd/sse_client.py`, `cli/commands/tools_cmd.py`
