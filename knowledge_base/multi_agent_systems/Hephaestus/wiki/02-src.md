[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# src
**In one sentence:** The `src/` tree implements Hephaestus orchestration — agent lifecycle on tmux plus git-worktree isolation, phase/workflow execution, ticket and validation services, auth, RAG memory, Guardian/Conductor monitoring, MCP/API server, and SDK/TUI.
## Key points
- `AgentManager` owns agent lifecycle: `create_agent_for_task(task, enriched_data, memories, project_context, cli_type, working_directory, agent_type, use_existing_worktree, commit_sha, phase_cli_tool, phase_cli_model, phase_glm_token_env)` creates a per-agent git worktree, generates the system prompt via `llm_provider`, launches the CLI in a tmux session, and registers the `Agent` row (src/agents/manager.py:60, src/agents/manager.py:43).
- Validators reuse isolation differently: `use_existing_worktree` reuses `working_directory` read-only, while `commit_sha` plus `agent_type in ["validator", "result_validator"]` creates a worktree from that commit via `WorktreeManager.create_agent_worktree` (src/agents/manager.py:102, src/agents/manager.py:106).
- CLI selection is pluggable and per-phase overridable: `cli_type = phase_cli_tool or cli_type or self.config.default_cli_tool`, `model = phase_cli_model or getattr(self.config, 'cli_model', 'sonnet')`, resolved through `get_cli_agent(cli_type)` and `cli_agent.get_launch_command(system_prompt, task_id, model)` (src/agents/manager.py:96, src/agents/manager.py:163, src/agents/manager.py:232); valid tools are checked against `CLI_AGENTS` in `validate_cli_tool` (src/phases/models.py:7529).
- Persistence is SQLAlchemy over SQLite with `Agent`, `Task`, `Memory`, `AgentLog`, `Workflow`/`WorkflowDefinition`, `Phase`/`PhaseExecution`, `AgentWorktree`, plus a separate RBAC/team/audit model set (`User`, `Role`, `Permission`, `Team`, `AuthToken`, `UserSession`, `AuditLog`) (src/core/database.py:1614, src/core/database.py:1654, src/core/database.py:1795, src/core/user_models.py:2513, src/core/user_models.py:2563).
- Auth is JWT access plus refresh with bcrypt, lockout, and role/permission dependencies: `router = APIRouter(prefix="/api/auth", tags=["authentication"])`, `hash_password`/`verify_password`, `create_token_pair(user_id, email, roles)`, `RequireRole`/`RequirePermission`, and prebuilt `require_agent_create`/`require_task_create` style dependencies (src/auth/auth_api.py:335, src/auth/auth_utils.py:1118, src/auth/auth_utils.py:1274, src/auth/auth_middleware.py:984, src/auth/auth_middleware.py:1077).
- Configuration is layered YAML plus env: `SimpleConfig(config_path="./hephaestus_config.yaml")` with `get(key, default)` dot-notation, `HEPHAESTUS_CONFIG` override, per-section `_apply_yaml_config` (server, paths, git, llm, agents, vector_store, monitoring, mcp, task_deduplication, diagnostic_agent, ticket_tracking), and `AuthConfig` with `env_prefix = "AUTH_"` (src/core/simple_config.py:1974, src/core/simple_config.py:2273, src/core/simple_config.py:2263, src/auth/auth_config.py:722).
- Monitoring splits into Guardian trajectory steering (`GuardianTrajectoryAnalysis` with `alignment_score`, `needs_steering`, `steering_type`) and Conductor system coherence (`ConductorSystemAnalysis` with `coherence_score`, `duplicates`, `termination_recommendations`), executed by `IntelligentMonitor`/`Guardian`/`Conductor` (src/monitoring/models.py:6485, src/monitoring/models.py:6519, src/monitoring/conductor.py:5878, src/monitoring/guardian.py:6208, src/monitoring/monitor.py:6578).
- Validation is a first-class loop with typed checks and read-only validator agents: `ValidationCheckType` (`file_exists`, `file_contains`, `command_success`, `manual_verification`, `code_review`, `test_pass`, `performance_metric`), `execute_validation_check(check_type, criterion, working_directory)`, `ValidationPromptBuilder.build_prompt(...)` rendering `VALIDATOR_PROMPT_TEMPLATE` and requiring `mcp__hephaestus__give_validation_review` (src/validation/check_executors.py:17667, src/validation/prompt_builder.py:17967).
---
## src/agents — tmux agent lifecycle
Manages `phase`, `validator`, `result_validator`, and `monitor` agents (`agent_type` default `"phase"`, src/core/database.py:1635).

```python
def __init__(self, db_manager: DatabaseManager, llm_provider: LLMProviderInterface, phase_manager=None):
    self.db_manager = db_manager
    self.llm_provider = llm_provider
    self.phase_manager = phase_manager
    self.config = get_config()
    self.tmux_server = libtmux.Server()
    self.worktree_manager = WorktreeManager(db_manager)
```
(src/agents/manager.py:43)

```python
session_name = f"{self.config.tmux_session_prefix}_{agent_id[:8]}"
tmux_session = self._create_tmux_session(session_name, working_directory=worktree_path, env_vars=env_vars)
```
(src/agents/manager.py:228)

GLM handling exports Anthropic-compatible env vars when `'GLM' in model.upper()` (src/agents/manager.py:164):
```python
env_vars = {
    'ANTHROPIC_BASE_URL': 'https://api.z.ai/api/anthropic',
    'ANTHROPIC_AUTH_TOKEN': token,
    'ANTHROPIC_DEFAULT_SONNET_MODEL': 'GLM-4.6',
    'ANTHROPIC_DEFAULT_OPUS_MODEL': 'GLM-4.6',
    'ANTHROPIC_DEFAULT_HAIKU_MODEL': 'GLM-4.6',
}
```
Human-approval workflows set `MCP_TOOL_TIMEOUT` from `BoardConfig.ticket_human_review` and `approval_timeout_seconds or 1800` for `cli_type == 'claude'` (src/agents/manager.py:184).

## src/auth — JWT auth, RBAC middleware
`src/auth/__init__.py:273` re-exports `hash_password`, `verify_password`, `create_access_token`, `create_refresh_token`, `decode_token`, `verify_access_token`, `verify_refresh_token`, `hash_token`, `generate_secure_token`, `create_token_pair` plus `AuthConfig, get_auth_config`.

Endpoints in `src/auth/auth_api.py:308` (`prefix="/api/auth"`): `POST /register` (`UserRegisterRequest`: `email`, `username`, `password`, `first_name`, `last_name`, src/auth/auth_api.py:341), `POST /login` via `OAuth2PasswordRequestForm` with lockout `429` after `max_login_attempts`, `POST /refresh` verifying stored `AuthToken` hash/revocation/expiry (src/auth/auth_api.py:499, src/auth/auth_api.py:564, src/auth/auth_api.py:667). Helpers: `validate_password`, `record_login_attempt`, `check_login_attempts`, `create_audit_log` (src/auth/auth_api.py:392, src/auth/auth_api.py:430, src/auth/auth_api.py:451, src/auth/auth_api.py:471).

| `AuthConfig` field (src/auth/auth_config.py:722) | Default |
|---|---|
| `jwt_algorithm` / `access_token_expire_minutes` / `refresh_token_expire_days` | `HS256` / `30` / `7` |
| `min_password_length`, `require_uppercase`, `require_lowercase`, `require_digit`, `require_special` | `8`, all `True` |
| `max_login_attempts` / `lockout_duration_minutes` | `5` / `30` |
| `session_timeout_minutes` / `allow_multiple_sessions` / `max_sessions_per_user` | `1440` / `True` / `5` |
| `login_rate_limit` / `register_rate_limit` | `5/minute` / `3/minute` |
| `Config.env_prefix` | `AUTH_` |

Middleware (src/auth/auth_middleware.py:832): `CurrentUser(id, email, username, roles, permissions)` with `has_role`, `has_permission(resource, action)`, `has_any_role`, `has_all_roles` (src/auth/auth_middleware.py:854); `get_current_user` verifies JWT, rejects non-`active` users, loads roles/permissions skipping expired `UserRole` (src/auth/auth_middleware.py:889); `RequireRole(*roles)`, `RequirePermission(resource, action)`, `optional_current_user`, plus `require_admin`, `require_user`, `require_agent_create/read/update/delete`, `require_task_create/read/update/delete`, `require_memory_create/read/update/delete` (src/auth/auth_middleware.py:984, src/auth/auth_middleware.py:1018, src/auth/auth_middleware.py:1054, src/auth/auth_middleware.py:1072).

Token utils (src/auth/auth_utils.py:1095): bcrypt via `CryptContext(schemes=["bcrypt"])` (src/auth/auth_utils.py:1112); `create_access_token` stamps `exp/type="access"/iat`, `create_refresh_token` stamps `exp/type="refresh"/iat/jti` (src/auth/auth_utils.py:1143, src/auth/auth_utils.py:1169); `verify_access_token`/`verify_refresh_token` enforce `type`, `hash_token` is SHA256, `create_token_pair` returns `access_token/refresh_token/token_type="bearer"` (src/auth/auth_utils.py:1212, src/auth/auth_utils.py:1231, src/auth/auth_utils.py:1250, src/auth/auth_utils.py:1274).

## src/core — settings, schema, worktrees
`src/core/config.py:1304` defines `LLMConfig`, `DatabaseConfig`, `MCPConfig`, `MonitoringConfig`, `AgentConfig`, `MemoryConfig`, combined in `Settings` with `Settings.load()` / `get_settings()` / `reload_settings()` (src/core/config.py:1524, src/core/config.py:1569). Notable defaults: `AgentConfig.default_cli_tool="claude"`, `tmux_session_prefix="hep_agent"` (src/core/config.py:1445); `MonitoringConfig.interval_seconds=60`, `max_concurrent_agents=10` (src/core/config.py:1407); `DatabaseConfig.database_path=Path("./hephaestus.db")`, `qdrant_url="http://localhost:6333"` (src/core/config.py:1357).

`src/core/llm_config.py:1913` adds multi-provider YAML: `ProviderConfig(api_key_env, base_url, models, api_version, project_id, location)`, `ModelAssignment(provider, model, openrouter_provider, temperature=0.7, max_tokens=4000)`, `MultiProviderLLMConfig(embedding_model, embedding_provider, providers, model_assignments)`, loaded by `SimpleConfig.load_config()` with `OPENROUTER_BASE_URL` override (src/core/llm_config.py:1933, src/core/llm_config.py:1945, src/core/llm_config.py:1954, src/core/llm_config.py:1988).

`src/core/simple_config.py:2236` `Config` maps YAML sections to attributes (`mcp_host/mcp_port`, `database_path/phases_folder/worktree_base_path/project_root`, `main_repo_path/base_branch='main'/worktree_branch_prefix='agent-'`, `llm_provider/default_model/openrouter` defaults, `default_cli_tool/cli_model/tmux_session_prefix`, `qdrant_url`, `guardian_min_agent_age_seconds`, `max_concurrent_agents`, dedup/diagnostic/ticket defaults) with env overrides (`LLM_PROVIDER`, `OPENAI_API_KEY`, `DATABASE_PATH`, `MCP_HOST/MCP_PORT`, `DEFAULT_CLI_TOOL/CLI_MODEL`, `WORKTREE_BASE_PATH`, etc.) (src/core/simple_config.py:2273, src/core/simple_config.py:2403).

DB enums/keys (src/core/database.py:1584): `Agent.status IN ('idle','working','stuck','terminated')`, `agent_type IN ('phase','validator','result_validator','monitor','diagnostic')` (src/core/database.py:1614); `Task.status IN ('pending','queued','blocked','assigned','in_progress','under_review','validation_in_progress','needs_work','done','failed','duplicated')` (src/core/database.py:1664); `Memory.memory_type IN ('error_fix','discovery','decision','learning','warning','codebase_knowledge')` (src/core/database.py:1732); `Workflow.status IN ('active','completed','paused','failed')`, `Phase` carries `cli_tool/cli_model/glm_api_token_env` plus `validation` JSON (src/core/database.py:1811, src/core/database.py:1849); `Task` links `phase_id/workflow_id/ticket_id/duplicate_of_task_id/embedding/related_task_ids` and queue fields `queued_at/queue_position/priority_boosted` (src/core/database.py:1680, src/core/database.py:1698, src/core/database.py:1703, src/core/database.py:1709).

`WorktreeManager(db_manager)` (src/core/worktree_manager.py:2907) isolates agents on `config.worktree_base_path` with `Repo(config.main_repo_path)`, file-lock merges via `.merge_lock` (`_acquire_merge_lock(agent_id, timeout=300)`, `_release_merge_lock`, `_complete_stuck_merge` checking `MERGE_HEAD`), and dataclasses `WorktreeInfo`, `ConflictResolution`, `MergeResult(status, merged_to, commit_sha, conflicts_resolved, resolution_strategy, total_conflicts, resolution_time_ms)` plus `MergeStatus(ACTIVE/MERGED/ABANDONED/CLEANED)` and `CommitType(PARENT_CHECKPOINT/VALIDATION_READY/FINAL/AUTO_SAVE/CONFLICT_RESOLUTION)` (src/core/worktree_manager.py:2910, src/core/worktree_manager.py:2935, src/core/worktree_manager.py:2975, src/core/worktree_manager.py:2990, src/core/worktree_manager.py:2851, src/core/worktree_manager.py:2859, src/core/worktree_manager.py:2869, src/core/worktree_manager.py:2896).

## src/interfaces — LLM and CLI abstractions
`src/interfaces/__init__.py:3132` exports `LLMProviderInterface, OpenAIProvider, AnthropicProvider, LLM_PROVIDERS, get_llm_provider` and `CLIAgentInterface, ClaudeCodeAgent, OpenCodeAgent, DroidAgent, CodexAgent, CLI_AGENTS, get_cli_agent`.

`CLIAgentInterface` (src/interfaces/cli_interface.py:3169) requires `get_launch_command(system_prompt, **kwargs)`, `get_health_check_pattern()`, `format_message(message)`, `get_stuck_patterns()`, `parse_output(output)`, with concrete `is_healthy`/`is_stuck` regex helpers; implementations: `ClaudeCodeAgent`, `OpenCodeAgent`, `DroidAgent`, `CodexAgent` (src/interfaces/cli_interface.py:3254, src/interfaces/cli_interface.py:3344, src/interfaces/cli_interface.py:3439, src/interfaces/cli_interface.py:3510). LLM side: `LLMProviderInterface` with `OpenAIProvider`/`AnthropicProvider` (src/interfaces/llm_interface.py:3837), `MultiProviderLLM` (src/interfaces/multi_provider_llm.py:4199), `OpenRouterClient` (src/interfaces/openrouter_client.py:4415), `LangChainLLMClient` with `ComponentType`/`ProviderConfig`/`LLMConfig`/`ModelAssignment` (src/interfaces/langchain_llm_client.py:3578).

## src/mcp + src/memory — server, dashboard API, RAG
`FrontendAPI` (src/mcp/api.py:4558) exposes dashboard/task/memory/result/validation/ticket models: `CreateTaskRequest/Response`, `UpdateTaskStatusRequest/Response`, `SaveMemoryRequest/Response`, `ReportResultsRequest/Response`, `GiveValidationReviewRequest/Response`, `SubmitResultRequest/Response`, `SubmitResultValidationRequest/Response`, `BroadcastMessageRequest`, `CreateTicketRequest/Response`, `UpdateTicketRequest/Response`, `ChangeTicketStatusRequest/Response`, `AddCommentRequest` (src/mcp/api.py:4895). `src/mcp/server.py:4836` is the MCP/tool server (largest file in chunk).

`RAGSystem` (src/memory/rag.py:5147), `MemoryIngestion` (src/memory/rag.py:5427), `VectorStoreManager` (src/memory/vector_store.py:5544).

## src/monitoring — Guardian, Conductor, IntelligentMonitor
`Conductor` orchestrates multi-agent goals with `SystemDecision` (src/monitoring/conductor.py:5869, src/monitoring/conductor.py:5878); `Guardian` steers single agents with `SteeringType`/`TrajectoryPhase` (src/monitoring/guardian.py:6187, src/monitoring/guardian.py:6197); `IntelligentMonitor` loops with `AgentState`/`MonitoringDecision` (src/monitoring/monitor.py:6560, src/monitoring/monitor.py:6578); `PromptLoader` and `TrajectoryContext` supply prompts/context (src/monitoring/prompt_loader.py:6907, src/monitoring/trajectory_context.py:7207).

## src/phases — YAML phase/workflow model
`PhaseDefinition(filename, order, name, description, done_definitions, additional_notes, outputs, next_steps, working_directory, validation, cli_tool, cli_model, glm_api_token_env)` requires filename `^\d{2}_[\w_]+\.yaml$`, derives `order/name` from it, accepts both `snake_case` and `Title Case` YAML keys, and validates `cli_tool` via `CLI_AGENTS` (src/phases/models.py:7557). `WorkflowDefinition(name, phases_folder, phases)`, `PhaseContext`, `PhasesConfig` follow (src/phases/models.py:7691, src/phases/models.py:7723, src/phases/models.py:7801); `PhaseLoader` reads the folder and `PhaseManager` runs execution (src/phases/phase_loader.py:7856, src/phases/phase_manager.py:8199); `substitute_params(text, params)` templates prompts (src/phases/phase_manager.py:8163).

## src/prompts — validator and Guardian templates
Markdown templates: `conductor_system_analysis.md`, `diagnostic_agent_analysis.md`, `guardian_trajectory_analysis.md`, `result_validation_prompt.md`, `task_validation_prompt.md`, `ticket_clarification_prompt.md` (plus `.bak` copies). `ValidationPromptBuilder.VALIDATOR_PROMPT_TEMPLATE` iterates every criterion with evidence and calls `mcp__hephaestus__give_validation_review(task_id, validator_agent_id, validation_passed, feedback, evidence, recommendations)` read-only (src/validation/prompt_builder.py:17967).

## src/sdk + TUI — programmatic control and screens
`HephaestusSDK` client, `HephaestusConfig`, dataclasses `Phase(id, name, description, done_definitions, working_directory, additional_notes, outputs, next_steps, validation, cli_tool, cli_model, glm_api_token_env)` with `to_yaml_dict()` emitting `Done_Definitions/Outputs/Next_Steps/Additional_Notes/validation/cli_tool/cli_model/glm_api_token_env`, plus `ValidationCriteria/TaskStatus/TaskUpdate/AgentStatus/WorkflowResult/WorkflowConfig/Workflow/LaunchParameter/LaunchTemplate/WorkflowDefinition/WorkflowExecution`, `ProcessManager/ProcessInfo`, and typed errors (`HephaestusError`, `SDKNotRunningError`, `TaskCreationError`, etc.) (src/sdk/__init__.py:10332, src/sdk/models.py:11042, src/sdk/client.py:10426, src/sdk/config.py:10743, src/sdk/models.py:11205, src/sdk/process_manager.py:11361, src/sdk/exceptions.py:11042). TUI: `HephaestusTUI(App)`, popups (`Broadcast/Confirm/CreateTask/Info/LogViewer/SendMessage`), screens (`Agents/Dashboard/ForgeMain/Memories/Metrics/Splash/Tasks`), widgets (`ActionMenu/ForgeArt/AnimationFrames`) (src/sdk/tui/app.py:11603, src/sdk/tui/popups/broadcast.py:11663, src/sdk/tui/screens/dashboard.py:12724).

## src/services + src/validation + src/workflow — tickets, queue, results, termination
Services: `queue_service.py` (task queue), `task_similarity_service.py` / `task_blocking_service.py` (dedup/blocking), `ticket_service.py` (Kanban tickets, largest service), `ticket_search/history_service.py`, `result_service.py` / `workflow_result_service.py` / `result_validator_service.py` + `result_validation_helpers.py` / `validation_helpers.py`, `embedding_service.py` (src/services/embedding_service.py:14442, src/services/queue_service.py:14645, src/services/ticket_service.py:16948). Validation agents: `spawn_validator_agent/build_validator_prompt` (`validator_agent.py`), `spawn_result_validator` (`result_validator_agent.py`), `ValidationPromptBuilder`, `ValidationCheckType/execute_validation_check`, `ResultPromptBuilder` (src/validation/__init__.py:17649, src/validation/validator_agent.py:18483, src/validation/result_validator_agent.py:18283, src/validation/result_prompt_builder.py:18165). `WorkflowTerminationHandler(db_manager, agent_manager).terminate_workflow(workflow_id)` stops all agents when a result validates (src/workflow/termination_handler.py:18832).

## Truncation notice (chunk limits, not source limits)
The chunk embeds 95 files but truncates long ones — claims above use only visible excerpts. Truncated in this chunk: `src/agents/manager.py`, `src/auth/auth_api.py`, `src/core/database.py`, `src/core/simple_config.py`, `src/core/worktree_manager.py`, `src/interfaces/cli_interface.py`, `src/interfaces/langchain_llm_client.py`, `src/interfaces/llm_interface.py`, `src/mcp/api.py`, `src/mcp/server.py`, `src/monitoring/conductor.py`, `src/monitoring/guardian.py`, `src/monitoring/monitor.py`, `src/monitoring/prompt_loader.py`, `src/monitoring/trajectory_context.py`, `src/phases/models.py`, `src/phases/phase_manager.py`, `src/prompts/guardian_trajectory_analysis.md.bak`, `src/sdk/client.py`, `src/services/queue_service.py`, `src/services/ticket_search_service.py`, `src/services/ticket_service.py`, `src/validation/validator_agent.py`, `src/workflow/termination_handler.py`. Do not treat absence of their cut bodies as absence of features.

**Covers:** `src/__init__.py`, `src/agents/`, `src/auth/`, `src/core/`, `src/interfaces/`, `src/mcp/`, `src/memory/`, `src/monitoring/`, `src/phases/`, `src/prompts/`, `src/sdk/`, `src/services/`, `src/validation/`, `src/workflow/`
