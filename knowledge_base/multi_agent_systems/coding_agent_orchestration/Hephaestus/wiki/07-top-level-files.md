> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** Top-level files provide repo entrypoints, environment/config templates, dependency and ignore manifests, setup-validation and benchmark helpers, and two MCP client/bridge shims that wire the server, Qdrant, and Claude together.
## Key points
- `run_server.py` is the MCP API entrypoint that loads config, validates it, and serves `src.mcp.server:app` via uvicorn on the configured host/port (`run_server.py:27`, `run_server.py:45`).
- `run_monitor.py` is the self-healing monitor entrypoint that wires `DatabaseManager`, `AgentManager`, `RAGSystem`, `PhaseManager`, and `MonitoringLoop` then starts the loop (`run_monitor.py:42`, `run_monitor.py:125`).
- `run_hephaestus_dev.py` is the 5-workflow dev runner that scaffolds an example project, updates `hephaestus_config.yaml` paths, kills stale services, and launches the SDK flow (`run_hephaestus_dev.py:46`, `run_hephaestus_dev.py:132`, `run_hephaestus_dev.py:217`, `run_hephaestus_dev.py:308`).
- `check_setup_macos.py` validates CLI tools, API keys, MCP servers, config, working directory, services, and dependencies via `SetupChecker.run_all_checks` (`check_setup_macos.py:36`, `check_setup_macos.py:82`, `check_setup_macos.py:115`, `check_setup_macos.py:261`).
- `claude_mcp_client.py` exposes FastMCP tools (`create_task`, `get_tasks`, `save_memory`, `update_task_status`, `give_validation_review`) that proxy to `http://localhost:8000` endpoints (`claude_mcp_client.py:14`, `claude_mcp_client.py:31`, `claude_mcp_client.py:98`, `claude_mcp_client.py:135`, `claude_mcp_client.py:174`, `claude_mcp_client.py:248`).
- `qdrant_mcp_openai.py` bridges Qdrant semantic search with OpenAI embeddings via `qdrant_find(query, limit)` and defers writes to Hephaestus `save_memory` (`qdrant_mcp_openai.py:29`, `qdrant_mcp_openai.py:42`, `qdrant_mcp_openai.py:93`).
- `hephaestus_config.yaml` plus `.env.example` split secrets (API keys, `DATABASE_PATH`, `QDRANT_URL`, `MCP_PORT`) from structured server/LLM/agent/monitor settings (`.env.example:6`, `.env.example:28`, `hephaestus_config.yaml:2`, `hephaestus_config.yaml:15`, `hephaestus_config.yaml:62`).
- `generate_instances.py` + `instances.yaml` drive SWE-bench-Verified batch runs by sampling uncompleted IDs from `princeton-nlp/SWE-bench_Verified` into `instances:` (`generate_instances.py:28`, `generate_instances.py:63`, `generate_instances.py:77`, `instances.yaml:2`).
---
## Environment template and ignores
`.env.example` keeps only API keys in env; provider/model selection moved to `hephaestus_config.yaml` (`.env.example:2`):

```ini
# NOTE: LLM provider and model are now configured in hephaestus_config.yaml
# Only API keys are needed in environment variables
OPENAI_API_KEY=sk-...
```

| Variable | Purpose | Source |
|---|---|---|
| `OPENAI_API_KEY` | Required, embeddings (`text-embedding-3-large`) | `.env.example:6` |
| `OPENROUTER_API_KEY` / `OPENROUTER_BASE_URL` | Optional OpenRouter key/URL | `.env.example:9` |
| `GROQ_API_KEY`, `ANTHROPIC_API_KEY`, `AZURE_OPENAI_API_KEY`, `GOOGLE_API_KEY` | Optional provider keys | `.env.example:12` |
| `DATABASE_PATH` | SQLite path (`./hephaestus.db`) | `.env.example:28` |
| `QDRANT_URL` / `QDRANT_COLLECTION_PREFIX` | Vector store endpoint/prefix | `.env.example:28` |
| `MCP_PORT` / `MCP_HOST` | Server bind (`8000` / `0.0.0.0`) | `.env.example:33` |
| `MONITORING_INTERVAL_SECONDS`, `MAX_HEALTH_CHECK_FAILURES`, `AGENT_TIMEOUT_MINUTES`, `MAX_CONCURRENT_AGENTS` | Monitor tuning | `.env.example:36` |
| `DEFAULT_CLI_TOOL` | `claude` or `codex` | `.env.example:42` |

`.gitignore` (70 lines) excludes Python artifacts, virtualenvs, IDE files, secrets, databases, logs, coverage, and local service data (` .gitignore:1`, `.gitignore:39`, `.gitignore:62`):

```gitignore
.venv
.venv-mcp/
.env
*.env
!.env.example
*.db
logs/
qdrant_data/
frontend/node_modules/
```

## Repo guidance
`AGENTS.md` (35 lines) defines structure, build/test commands, style, docs-first workflow, and secrets handling (`AGENTS.md:4`, `AGENTS.md:10`, `AGENTS.md:20`):

```markdown
- `src/` holds the orchestration stack: `agents/` (lifecycle), `memory/` (Qdrant RAG), `mcp/` (FastAPI MCP server), `monitoring/` (Guardian & Conductor loops), and shared utilities in `core/`.
```

| Command | Purpose | Source |
|---|---|---|
| `poetry install` / `pip install -r requirements.txt` | Install backend | `AGENTS.md:10` |
| `docker run -p 6333:6333 qdrant/qdrant` | Start Qdrant | `AGENTS.md:10` |
| `python scripts/init_db.py` / `python scripts/init_qdrant.py` | Init SQLite/collections | `AGENTS.md:11` |
| `python run_server.py` / `python run_monitor.py` | Serve MCP API / self-healing monitor | `AGENTS.md:12` |
| `cd frontend && npm install && npm run dev` | Serve UI | `AGENTS.md:13` |
| `python tests/run_all_tests.py` / `--quick` | Full / smoke test pass | `AGENTS.md:20` |

## Setup validation
`check_setup_macos.py` (355 lines; tail truncated in chunk after the summary printer) centralizes checks in `class SetupChecker` (`check_setup_macos.py:23`):

```python
def check_command(self, command: str, name: str = None) -> bool:
def check_python_version(self) -> Tuple[bool, str]:
def check_docker_running(self) -> bool:
def check_qdrant_running(self) -> bool:
```

| Method | What it checks | Source |
|---|---|---|
| `check_command` | `tmux`, `git`, `docker`, `node`, `npm`, `claude`, `opencode` in `PATH` | `check_setup_macos.py:36` |
| `check_python_version` | Python `3.10+` | `check_setup_macos.py:44` |
| `check_env_file` | `.env` exists; required `OPENAI_API_KEY`, optional `OPENROUTER_API_KEY`, `ANTHROPIC_API_KEY` | `check_setup_macos.py:82` |
| `check_mcp_servers` | `claude mcp list` shows `hephaestus` + `qdrant` | `check_setup_macos.py:115` |
| `check_config_file` | `hephaestus_config.yaml` exists, valid YAML, has `paths.project_root` and `git.main_repo_path` | `check_setup_macos.py:145` |
| `check_working_directory` | Project path exists, is git repo, has commit, optional `PRD.md` | `check_setup_macos.py:172` |
| `check_python_dependencies` | `fastapi`, `qdrant_client`, `sqlalchemy` importable | `check_setup_macos.py:210` |
| `check_frontend_dependencies` | `frontend/`, `package.json`, `node_modules` exist | `check_setup_macos.py:241` |
| `run_all_checks` | Runs CLI/API/MCP/config/directory/service/dependency groups in order | `check_setup_macos.py:261` |

Qdrant liveness is a `curl http://localhost:6333/` containing `qdrant` (`check_setup_macos.py:67`); Docker liveness is `docker info` (`check_setup_macos.py:52`).

## MCP client shim
`claude_mcp_client.py` (1624 lines; chunk truncated, only head shown) connects Claude to the Hephaestus server on port 8000 (`claude_mcp_client.py:14`):

```python
mcp = FastMCP("hephaestus-client")
HEPHAESTUS_URL = "http://localhost:8000"
DEFAULT_AGENT_ID = "main-session-agent"
```

| Tool | Signature | Proxies to | Source |
|---|---|---|---|
| `health_check` | `health_check() -> str` | `GET {HEPHAESTUS_URL}/health` | `claude_mcp_client.py:18` |
| `create_task` | `create_task(description: str, done_definition: str, agent_id: str, workflow_id: str, phase_id: int, priority: str = "medium", cwd: str = None, ticket_id: str = None)` | `POST /create_task` with `X-Agent-ID` | `claude_mcp_client.py:31` |
| `get_tasks` | `get_tasks(status: str = "all")` | `GET /task_progress` | `claude_mcp_client.py:98` |
| `save_memory` | `save_memory(content: str, agent_id: str, memory_type: str = "discovery")` | `POST /save_memory` | `claude_mcp_client.py:135` |
| `update_task_status` | `update_task_status(task_id: str, agent_id: str, status: str, summary: str = "", failure_reason: str = "", key_learnings: list = None)` | `POST /update_task_status` | `claude_mcp_client.py:174` |
| `give_validation_review` | `give_validation_review(task_id: str, validator_agent_id: str, validation_passed: bool, feedback: str, evidence: list = None, recommendations: list = None)` | `POST /give_validation_review` | `claude_mcp_client.py:248` |
| `validate_my_agent_id` | `validate_my_agent_id(agent_id: str) -> str` | local format check (head visible only) | `claude_mcp_client.py:301` |

`create_task` requires real UUID `agent_id`/`workflow_id` plus numeric `phase_id`; placeholders like `agent-mcp` cause authorization failures (`claude_mcp_client.py:31`).

## Benchmark instance tooling
`generate_instances.py` (210 lines) builds `instances.yaml` from SWE-bench-Verified minus already-run results (`generate_instances.py:28`, `generate_instances.py:63`):

```python
dataset = load_dataset("princeton-nlp/SWE-bench_Verified", split="test")
yaml_data = {"instances": selected_instances}
```

| Function / flag | Behavior | Source |
|---|---|---|
| `get_completed_instances(results_dir)` | Each subdir of `swebench_results/` counts as completed | `generate_instances.py:28` |
| `fetch_swebench_verified_instances()` | Returns all `instance_id` from HuggingFace `test` split | `generate_instances.py:52` |
| `generate_instances_yaml(count, output_file, results_dir)` | Filters completed, `random.sample`s N, writes `{"instances": [...]}` | `generate_instances.py:77` |
| `--count` (required int) | Number of instances to generate | `generate_instances.py:158` |
| `--output` (default `instances.yaml`) | Output YAML filename | `generate_instances.py:158` |
| `--results-dir` (default `./swebench_results`) | Completed-results directory | `generate_instances.py:175` |

`instances.yaml` (17 lines) checked in here lists 13 IDs under `instances:`, e.g. `psf__requests-1766`, `django__django-11603`, `pytest-dev__pytest-7490` (`instances.yaml:2`, `instances.yaml:3`).

## Runtime configuration
`hephaestus_config.yaml` (107 lines) is the structured counterpart to `.env` (`hephaestus_config.yaml:2`):

```yaml
server:
  host: 0.0.0.0
  port: 8000
  enable_cors: true
paths:
  database: ./hephaestus.db
```

| Section | Keys | Source |
|---|---|---|
| `server` | `host`, `port`, `enable_cors` | `hephaestus_config.yaml:2` |
| `paths` | `database`, `phases_folder`, `worktree_base`, `project_root` | `hephaestus_config.yaml:5` |
| `git` | `main_repo_path`, `worktree_branch_prefix: agent-`, `auto_commit: true`, `conflict_resolution: newest_file_wins` | `hephaestus_config.yaml:10` |
| `llm` | `embedding_model: text-embedding-3-large`, `default_provider: openrouter`, `default_model: openai/gpt-oss-120b`, per-provider `api_key_env`/`base_url` | `hephaestus_config.yaml:15` |
| `llm.model_assignments` | `task_enrichment`, `agent_monitoring`, `guardian_analysis`, `conductor_analysis`, `agent_prompts` each with `provider/model/temperature/max_tokens` | `hephaestus_config.yaml:31` |
| `agents` | `default_cli_tool: claude`, `cli_model: GLM-4.6`, `tmux_session_prefix`, `health_check_interval`, `max_health_failures`, `termination_delay` | `hephaestus_config.yaml:62` |
| `vector_store` | `qdrant_url`, `collection_prefix: hephaestus`, `embedding_dimension: 1536` | `hephaestus_config.yaml:70` |
| `monitoring` | `enabled`, `interval_seconds: 60`, `stuck_agent_threshold: 300`, `guardian_min_agent_age_seconds: 60` | `hephaestus_config.yaml:74` |
| `mcp` | `auth_required: false`, `session_timeout: 3600`, `max_concurrent_agents: 6` | `hephaestus_config.yaml:81` |
| `task_deduplication` | `enabled`, `similarity_threshold: 0.999`, `embedding_dimension: 3072` | `hephaestus_config.yaml:85` |
| `ticket_tracking` / `diagnostic_agent` | ticket `enabled: true` + embedding config; diagnostic `enabled: false` with cooldown/limits | `hephaestus_config.yaml:92` |

## Dependency manifest
`requirements.txt` (35 lines) pins the backend stack (`requirements.txt:1`):

```
fastapi>=0.115.5
uvicorn[standard]>=0.32.1
sqlalchemy==2.0.23
qdrant-client>=1.12.0
```

Key pins include `openai>=1.12.0,<2.0.0`, `anthropic==0.42.0`, `libtmux==0.23.2`, `mcp>=1.18.0` + `fastmcp`, `python-dotenv==1.0.0`, `pyyaml==6.0.1`, `textual==0.47.1` (`requirements.txt:5`).

## Qdrant MCP bridge
`qdrant_mcp_openai.py` (122 lines) wraps Qdrant with matching `text-embedding-3-large` (3072-dim) embeddings (`qdrant_mcp_openai.py:19`):

```python
QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "hephaestus_agent_memories")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-large")
```

| Symbol | Behavior | Source |
|---|---|---|
| `generate_embedding(text)` | `openai_client.embeddings.create(model=EMBEDDING_MODEL, input=text[:8000])` | `qdrant_mcp_openai.py:29` |
| `qdrant_find(query, limit=5)` | Embeds query, `query_points(... with_payload=True)`, returns ranked text with `score/content/memory_type/agent_id/timestamp` | `qdrant_mcp_openai.py:42` |
| `qdrant_store(content, metadata=None)` | Returns `Please use the Hephaestus 'save_memory' tool instead` | `qdrant_mcp_openai.py:93` |
| `mcp.run()` | Starts server; exits 1 if `OPENAI_API_KEY` missing | `qdrant_mcp_openai.py:121` |

## Entrypoints
`run_server.py` (61 lines) validates config then serves the app (`run_server.py:27`):

```python
uvicorn.run(
    "src.mcp.server:app",
    host=config.mcp_host,
    port=config.mcp_port,
    reload=config.debug,
    log_level="info" if not config.debug else "debug",
)
```

`run_monitor.py` (179 lines) builds the monitor stack and resumes workflows (`run_monitor.py:42`):

```python
monitoring_loop = MonitoringLoop(
    db_manager=db_manager,
    agent_manager=agent_manager,
    llm_provider=llm_provider,
    rag_system=rag_system,
    phase_manager=phase_manager
)
```

It loads the active workflow via `phase_manager.load_active_workflow()`, logs health/intervention/timeout features, and shuts down via `SIGINT`/`SIGTERM` handlers (`run_monitor.py:83`, `run_monitor.py:115`, `run_monitor.py:125`).

`run_hephaestus_dev.py` (504 lines; chunk truncated in the launch tail) orchestrates the demo: kill port-8000/`run_monitor.py` processes, optionally drop DB, prompt/copy project path, copy `examples/PRD.md`, init git + initial commit, rewrite `paths.project_root` and `git.main_repo_path`, ensure 9 `~/.claude/agents/*.md` sub-agents, then init SDK from `QDRANT_URL`/`MCP_PORT`/`MONITORING_INTERVAL_SECONDS` (`run_hephaestus_dev.py:46`, `run_hephaestus_dev.py:91`, `run_hephaestus_dev.py:102`, `run_hephaestus_dev.py:132`, `run_hephaestus_dev.py:217`, `run_hephaestus_dev.py:240`, `run_hephaestus_dev.py:308`):

```python
parser.add_argument("--drop-db", action="store_true", help="Drop the database before starting")
parser.add_argument("--path", type=str, help="Path where to create the example project")
```

Truncated in chunk: `check_setup_macos.py` tail (summary/exit logic), most of `claude_mcp_client.py` beyond `validate_my_agent_id` head (1624-line file, ~52k chars cut), and `run_hephaestus_dev.py` launch tail (~5.5k chars cut) were not visible, so their contents are not claimed above.
**Covers:** `.env.example`, `.gitignore`, `AGENTS.md`, `check_setup_macos.py`, `claude_mcp_client.py`, `generate_instances.py`, `hephaestus_config.yaml`, `instances.yaml`, `qdrant_mcp_openai.py`, `requirements.txt`, `run_hephaestus_dev.py`, `run_monitor.py`, `run_server.py`
