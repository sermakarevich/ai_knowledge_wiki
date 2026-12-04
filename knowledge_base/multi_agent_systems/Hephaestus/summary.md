# Technical Analysis: Ido-Levi/Hephaestus

**Repository:** https://github.com/Ido-Levi/Hephaestus
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: complex software tasks (e.g. "Build me an authentication system with OAuth, JWT, rate limiting, and comprehensive tests" — README.md:64) where predefined-workflow frameworks require every branch to be anticipated upfront ("every branch needs predefined instructions" — README.md:66). Such plans break when discoveries during implementation or testing demand unanticipated work.

How the repo addresses it: Hephaestus defines logical phase types — Phase 1 Analysis (understanding, planning, investigation), Phase 2 Implementation (building, fixing, optimizing), Phase 3 Validation (testing, verification, quality checks) (README.md:77, README.md:79) — and enforces one rule: "Agents can spawn tasks in any phase they want" (README.md:81). A validation agent that finds an optimization creates a Phase 1 investigation task while continuing its own work for another agent to pick up (README.md:83, README.md:89), producing "a **branching tree of tasks** that grows based on actual discoveries, not anticipated scenarios" (README.md:91). Coordination is via Kanban tickets with blocking relationships plus Guardian monitoring for phase-goal alignment and Conductor monitoring for system coherence (README.md:170, README.md:214). Structure is limited to phase definitions, done definitions, Guardian validation, and ticket dependencies; task content is written by agents at runtime (README.md:210, README.md:220).

Primary user: a developer operating a local multi-agent coding backend who launches PRD-to-software, bug-fix, feature, index, or docs workflows via `python run_hephaestus_dev.py --path /path/to/project` (README.md:52, README.md:54) and observes them in the React dashboard.

## 2. High-Level Architecture

```
User PRD / bug report / feature request
│
▼
example_workflows/ (Phase objects + WorkflowConfig + LaunchTemplate)
│  e.g. prd_to_software/phases.py:6785-6789, bug_fix/phases.py:1449-1453
▼
src/sdk/ + src/phases/ (PhaseDefinition, WorkflowDefinition, PhaseManager)
│  src/phases/models.py:7557, src/phases/phase_manager.py:8199
▼
src/mcp/server.py:4836 + src/mcp/api.py:4558 (FastAPI + MCP tools, port 8000)
│  proxies via claude_mcp_client.py:14 (HEPHAESTUS_URL=http://localhost:8000)
▼
src/agents/manager.py:60 (AgentManager.create_agent_for_task)
    ──► tmux session (hep_agent_<id>) + git worktree (agent-<id>) ──► CLI agent (claude/opencode/droid/codex)
    ──► src/memory/rag.py:5147 (RAGSystem) + Qdrant (http://localhost:6333)
    ──► src/services/ticket_service.py:16948 + queue/task-similarity/blocking services
▼
src/monitoring/ (Guardian src/monitoring/guardian.py:6208 + Conductor src/monitoring/conductor.py:5878
    + IntelligentMonitor src/monitoring/monitor.py:6578, 60s loop via run_monitor.py:42)
│
▼
frontend/src/ (React 18 + Vite :5173, /api + ws://localhost:8000/ws) + SQLite + Qdrant
```

Data-flow narrative:

1. Workflow registration: a `WorkflowDefinition(name, phases_folder, phases)` with `PhaseDefinition` objects and a `WorkflowConfig` board (e.g. `BUG_FIX_WORKFLOW_CONFIG` in `example_workflows/bug_fix/board_config.py:54-78`) is registered through the SDK (`src/sdk/client.py:10426`) or `run_hephaestus_dev.py:308`; launch parameters come from the per-workflow `LaunchTemplate` (e.g. `example_workflows/bug_fix/phases.py:1456-1518`).
2. Task creation: agents or the UI call MCP tools (`create_task`, `save_memory`, `update_task_status`, `give_validation_review` in `claude_mcp_client.py:31`, `claude_mcp_client.py:98`, `claude_mcp_client.py:135`, `claude_mcp_client.py:174`, `claude_mcp_client.py:248`) which proxy to `POST /create_task`, `GET /task_progress`, `POST /save_memory`, `POST /update_task_status`, `POST /give_validation_review` on `http://localhost:8000` and are validated against ticket linkage and deduplication (`tests/manual_validation_test.py:2523`, `tests/integration/test_task_deduplication_flow.py:1955`).
3. Agent spawn: `AgentManager.create_agent_for_task` (src/agents/manager.py:60) builds a per-agent git worktree via `WorktreeManager.create_agent_worktree` (src/core/worktree_manager.py:2907), generates the system prompt via `llm_provider`, resolves `cli_type`/`model` with per-phase override (`phase_cli_tool or cli_type or self.config.default_cli_tool` at src/agents/manager.py:96, `get_cli_agent(cli_type)` at src/agents/manager.py:163, `cli_agent.get_launch_command(system_prompt, task_id, model)` at src/agents/manager.py:232), and launches the CLI in a tmux session named `{tmux_session_prefix}_{agent_id[:8]}` (src/agents/manager.py:228).
4. Execution with memory and tickets: agents read pre-loaded top-20 memories and query Tier 2 via `qdrant-find`; writes go through `save_memory` into SQLite `memories` plus `hephaestus_agent_memories` (3072-dim `text-embedding-3-large`, Cosine) with six memory types (`website/docs/core/memory-system.md:1211-1648`); cross-phase coordination uses `TicketService.create_ticket/update_ticket/change_status/add_comment` (design_docs/06_ticket_tracking_system.md:150-160) with `blocked_by_ticket_ids` ordering and hybrid search (`TicketSearchService.semantic_search/search_by_keywords/find_related_tickets` at design_docs/06_ticket_tracking_system.md:190-196).
5. Validation and monitoring: phases carrying `validation.criteria` set `task.validation_enabled=True` and route completion through `under_review`/`validation_in_progress` with `validation_iteration`, otherwise directly to `done` (tests/integration/test_validation_flow.py:2233); read-only validator agents render `ValidationPromptBuilder.VALIDATOR_PROMPT_TEMPLATE` and must call `mcp__hephaestus__give_validation_review` (src/validation/prompt_builder.py:17967); concurrently Guardian scores trajectory alignment (`GuardianTrajectoryAnalysis` with `alignment_score`, `needs_steering`, `steering_type` at src/monitoring/models.py:6485) and Conductor scores coherence (`ConductorSystemAnalysis` with `coherence_score`, `duplicates`, `termination_recommendations` at src/monitoring/models.py:6519) on a 60s loop (`config/agent_config.yaml:65-84`).
6. Termination and surfacing: `WorkflowTerminationHandler(db_manager, agent_manager).terminate_workflow(workflow_id)` (src/workflow/termination_handler.py:18832) stops agents when a result validates per `on_result_found` (`stop_all` in `example_workflows/prd_to_software/board_config.py:5621-5653` vs `complete` in `example_workflows/bug_fix/board_config.py:54-78`); results are submitted as `SOLUTION.md`/`verification_report.md` and observed via the frontend Kanban, phase, graph, and observability pages over `GET /api/*` plus WebSocket events (frontend/src/services/api.ts:29, frontend/src/context/WebSocketContext.tsx:60).

Persistent state lives in three places: SQLite (`./hephaestus.db` by default per src/core/config.py:1357, tables from `agents` through `ticket_fts` per scripts/init_db.py:50-53, including `guardian_analyses`/`conductor_analyses`/`detected_duplicates`/`steering_interventions` per scripts/add_analysis_tables.py:113-119 and `agent_worktrees`/`worktree_commits`/`merge_conflict_resolutions` per scripts/migrate_add_worktrees.py:19-21); Qdrant (`http://localhost:6333`, `hephaestus`-prefixed collections per scripts/init_qdrant.py:11-14, `hephaestus_agent_memories` 3072-dim per qdrant_mcp_openai.py:19); and the filesystem (git worktrees under `config.worktree_base_path` with `agent-` branch prefix per hephaestus_config.yaml:10, plus `docs/`, `design/`, `run_instructions/`, `test_reports/` artifacts written by phases).

## 3. The Ticketed Phase System

Representation: work is a triple of `Phase` (job description with acceptance criteria), `Task` (executable unit in a phase), and `Ticket` (persistent Kanban work item with memory). Phases are `PhaseDefinition(filename, order, name, description, done_definitions, additional_notes, outputs, next_steps, working_directory, validation, cli_tool, cli_model, glm_api_token_env)` requiring filename `^\d{2}_[\w_]+\.yaml$` and accepting both `snake_case` and `Title Case` YAML keys (src/phases/models.py:7557); SDK form is `Phase(id, name, description, done_definitions, working_directory, additional_notes, outputs, next_steps, validation, cli_tool, cli_model, glm_api_token_env)` with `to_yaml_dict()` emitting `Done_Definitions/Outputs/Next_Steps/Additional_Notes` (src/sdk/models.py:11042). Tasks link `phase_id/workflow_id/ticket_id/duplicate_of_task_id/embedding/related_task_ids` plus queue fields `queued_at/queue_position/priority_boosted` (src/core/database.py:1680, src/core/database.py:1698, src/core/database.py:1703). Tickets carry `title/description/ticket_type/priority/status/parent_ticket_id/related_task_ids/related_ticket_ids/tags/embedding/blocked_by_ticket_ids/is_resolved/resolved_at` (design_docs/06_ticket_tracking_system.md:268-306).

Named kinds/types with file:line:

- Task statuses: `pending, queued, blocked, assigned, in_progress, under_review, validation_in_progress, needs_work, done, failed, duplicated` (src/core/database.py:1664).
- Agent statuses/types: `idle, working, stuck, terminated` and `phase, validator, result_validator, monitor, diagnostic` (src/core/database.py:1614).
- Memory types: `error_fix, discovery, decision, learning, warning, codebase_knowledge` (src/core/database.py:1732).
- Workflow/phase: `Workflow.status in active, completed, paused, failed`; `Phase` carries `cli_tool/cli_model/glm_api_token_env` plus `validation` JSON (src/core/database.py:1811, src/core/database.py:1849).
- Validation checks: `file_exists, file_contains, command_success, manual_verification, code_review, test_pass, performance_metric` with `execute_validation_check(check_type, criterion, working_directory)` (src/validation/check_executors.py:17667).
- Monitoring decisions: `GuardianTrajectoryAnalysis(alignment_score, needs_steering, steering_type)` (src/monitoring/models.py:6485) and `ConductorSystemAnalysis(coherence_score, duplicates, termination_recommendations)` (src/monitoring/models.py:6519); `SteeringType`/`TrajectoryPhase` (src/monitoring/guardian.py:6187, src/monitoring/guardian.py:6197).
- Ticket types/statuses are per-board, not hardcoded: bug-fix boards use `bug, regression, hotfix` over 6 columns `backlog → building → building-done → validating → validating-done → done` (example_workflows/bug_fix/board_config.py:54-78); PRD boards use `component, bug, design-revision, documentation` over the same 6 columns (example_workflows/prd_to_software/board_config.py:5621-5653); feature-dev uses `feature, enhancement, bug-fix` over 5 columns (example_workflows/feature_development/phases.py:4017-4036); doc-gen uses `documentation, update, new` over 3 columns (example_workflows/documentation_generation/phases.py:2723-2740); index uses `component, area` over `discovered → exploring → indexed` (example_workflows/index_repo/phases.py:5092-5109).
- CLI agents: `ClaudeCodeAgent, OpenCodeAgent, DroidAgent, CodexAgent` behind `CLIAgentInterface.get_launch_command/get_health_check_pattern/format_message/get_stuck_patterns/parse_output` (src/interfaces/cli_interface.py:3169, src/interfaces/cli_interface.py:3254); validated against `CLI_AGENTS` in `validate_cli_tool` (src/phases/models.py:7529).

Key queries (verbatim):

```python
tickets = db.query(Ticket.id, Ticket.title).all()
await TicketSearchService.reindex_ticket(ticket_id)
```

(reindex helper, scripts/reindex_all_tickets.py:4-9). Related service signatures: `TicketService.create_ticket(workflow_id, agent_id, title, description, ticket_type, priority, initial_status)` through `assign_ticket(ticket_id, agent_id)` (design_docs/06_ticket_tracking_system.md:150-160); `TicketSearchService.semantic_search(query_text, workflow_id, limit, filters)` / `search_by_keywords` / `find_related_tickets` / `index_ticket` / `reindex_ticket` (design_docs/06_ticket_tracking_system.md:190-196); queue `QueueService.should_queue_task/enqueue_task/get_next_queued_task/dequeue_task/boost_task_priority/get_queue_status` (website/docs/core/queue-and-task-management.md:2104-2564).

## 4. LLM / External Service Integration

Providers: OpenAI, OpenRouter, Anthropic, Azure OpenAI, Google AI Studio / Gemini, plus GLM via Anthropic-compatible shim. `MultiProviderLLMConfig(embedding_model, embedding_provider, providers, model_assignments)` with `ProviderConfig(api_key_env, base_url, models, api_version, project_id, location)` and `ModelAssignment(provider, model, openrouter_provider, temperature, max_tokens)` (src/core/llm_config.py:1913, src/core/llm_config.py:1933, src/core/llm_config.py:1945, src/core/llm_config.py:1954). LLM side implementations: `LLMProviderInterface` with `OpenAIProvider/AnthropicProvider` (src/interfaces/llm_interface.py:3837), `MultiProviderLLM` (src/interfaces/multi_provider_llm.py:4199), `OpenRouterClient` (src/interfaces/openrouter_client.py:4415), `LangChainLLMClient` with `ComponentType/ProviderConfig/LLMConfig/ModelAssignment` (src/interfaces/langchain_llm_client.py:3578). CLI runner side is separate: `ClaudeCodeAgent, OpenCodeAgent, DroidAgent, CodexAgent` (src/interfaces/cli_interface.py:3254).

Required vs optional calls: embeddings are required (`text-embedding-3-large`, 3072-dim asserted in tests/test_llm_interface.py:6694 and tests/test_vector_store.py:17417; `qdrant_mcp_openai.py:29` calls `openai_client.embeddings.create(model=EMBEDDING_MODEL, input=text[:8000])`). Per-stage chat completions are required once configured: `model_assignments` for `task_enrichment, agent_monitoring, guardian_analysis, conductor_analysis, agent_prompts` (examples/azure_config_example.yaml:477, hephaestus_config.yaml:31) — e.g. Azure maps enrichment to `gpt-4` temp 0.7/4000 tokens, monitoring to `gpt-35-turbo` temp 0.3/2000 tokens, guardian to `gpt-4` temp 0.5/8000 tokens (examples/azure_config_example.yaml:479-511); Google swaps in `gemini-2.5-flash/lite` and `gemini-1.5-pro` (examples/google_config_example.yaml:1034-1066). Guardian analysis defaults to `gpt-oss:120b` via OpenRouter/Cerebras in docs (website/docs/guides/guardian-monitoring.md:6589-6771); tests use GPT-5 (`tests/README.md:59`). GLM models inject `ANTHROPIC_BASE_URL=https://api.z.ai/api/anthropic` plus `GLM-4.6` defaults when `'GLM' in model.upper()` (src/agents/manager.py:164).

Env vars (secrets in `.env.example:6`, structured selection in `hephaestus_config.yaml:15`): required `OPENAI_API_KEY` (embeddings); optional `OPENROUTER_API_KEY`/`OPENROUTER_BASE_URL`, `GROQ_API_KEY`, `ANTHROPIC_API_KEY`, `AZURE_OPENAI_API_KEY` (with `base_url=https://YOUR-RESOURCE-NAME.openai.azure.com`, `api_version=2024-02-01` per examples/azure_config_example.yaml:467-469), `GOOGLE_API_KEY` (examples/google_config_example.yaml:1022-1023); infra `QDRANT_URL`, `DATABASE_PATH`, `MCP_PORT`/`MCP_HOST`, `COLLECTION_NAME`, `EMBEDDING_MODEL`; tuning `MONITORING_INTERVAL_SECONDS`, `MAX_HEALTH_CHECK_FAILURES`, `AGENT_TIMEOUT_MINUTES`, `MAX_CONCURRENT_AGENTS`, `DEFAULT_CLI_TOOL`, `DIAGNOSTIC_AGENT_ENABLED/DIAGNOSTIC_COOLDOWN_SECONDS/DIAGNOSTIC_MIN_STUCK_TIME`, `AUTH_*` (src/auth/auth_config.py:722). External services beyond LLMs: Qdrant (`http://localhost:6333`), Docker (Qdrant image), tmux, git, Node/npm (frontend), SQLite.

## 5. The PRD-to-Software Self-Branching Pipeline

Primary workflow: PRD analysis fans out to parallel builds, validation findings spawn new investigation or fix branches, results gate termination. Secondary instances (bug-fix reproduce→fix→verify loop, feature 2–5 item fan-out, index scan→deep-dive, doc discovery→generation) reuse the same mechanics with different boards.

1. `register_definition(definition_id, name, description, phases_config, workflow_config)` — `PhaseManager` loads YAML phases via `PhaseLoader.load_phases_from_folder` and registers the definition (tests/conftest.py:362, tests/integration/test_validation_flow.py:2233; src/phases/phase_loader.py:7856). PRD phases are `PHASE_1_REQUIREMENTS_ANALYSIS, PHASE_2_PLAN_AND_IMPLEMENTATION, PHASE_3_VALIDATE_AND_DOCUMENT` (example_workflows/prd_to_software/phases.py:6785-6789).
2. `startWorkflowExecution(definitionId, description, workingDirectory?, launchParams?)` — frontend `apiService` posts `POST /workflow-executions` with `{definition_id, description, working_directory, launch_params}` (frontend/src/services/api.ts:29); `LaunchTemplate(parameters=[LaunchParameter(...)], phase_1_task_prompt=...)` renders the Phase 1 prompt by substitution, unknown placeholders unchanged (website/docs/features/launch-templates.md:3921-4305). PRD launch requires `project_name, project_type, prd_content` plus optional `tech_preferences, additional_context` (example_workflows/prd_to_software/phases.py:6792-6830).
3. `create_phase1_task(prd_path, project_name, base_url, agent_id)` — bootstrap posts `task_description/done_definition/ai_agent_id/phase_id="1"/priority="high"` with `X-Agent-ID` to `{base_url}/create_task` (scripts/bootstrap_project.py:403-412). Phase 1 parses the PRD (respect exact stack), writes `requirements_analysis.md`, creates infra-first tickets with `blocked_by_ticket_ids` (port 8000 reserved, `frontend/` vs `backend/` split per example_workflows/prd_to_software/phase_1_requirements_analysis.py:6014-6110), and calls `create_task({phase_id: 2, ticket_id})` once per ticket (example_workflows/prd_to_software/phase_1_requirements_analysis.py:5770-5794).
4. `create_agent_for_task(task, enriched_data, memories, project_context, cli_type, working_directory, agent_type, use_existing_worktree, commit_sha, phase_cli_tool, phase_cli_model, phase_glm_token_env)` — `AgentManager` (src/agents/manager.py:60) enriches the task, pulls RAG memories (`RAGSystem` at src/memory/rag.py:5147, `MemoryIngestion` at src/memory/rag.py:5427, `VectorStoreManager` at src/memory/vector_store.py:5544), creates the worktree (`WorktreeManager.create_agent_worktree` at src/core/worktree_manager.py:2907), and launches the CLI in tmux (src/agents/manager.py:228). Validators instead reuse the worktree read-only or from `commit_sha` when `agent_type in ["validator", "result_validator"]` (src/agents/manager.py:102, src/agents/manager.py:106) via `spawn_validator_agent/build_validator_prompt` (src/validation/validator_agent.py:18483) and `spawn_result_validator` (src/validation/result_validator_agent.py:18283).
5. `substitute_params(text, params)` — `PhaseManager` templates prompts before spawn (src/phases/phase_manager.py:8163). Phase 2 writes per-ticket `design/[component]_design.md`, full implementation, test stubs, and `run_instructions/[component]_test_instructions.md`, moves ticket `backlog → building → building-done`, and creates one Phase 3 task with the same ticket ID (example_workflows/prd_to_software/phase_2_plan_and_implementation.py:6128-6154).
6. `execute_validation_check(check_type, criterion, working_directory)` — typed checks run against `ValidationCheckType` (src/validation/check_executors.py:17667); `ValidationPromptBuilder.build_prompt(...)` renders `VALIDATOR_PROMPT_TEMPLATE` (src/validation/prompt_builder.py:17967). Phase 3 runs suites, fixes single-line issues directly else delegates via `Task` tool, writes `test_report.md`; critical flaws spawn a Phase 2 task and return the ticket to `building`, otherwise docs are written and only Phase 3 may call `resolve_ticket()` to `done` (example_workflows/prd_to_software/phase_3_validate_and_document.py:6433-6457). Discovery branches follow the same call: tester spawning Phase 1 caching investigation → Phase 2 apply → re-validation, or auth failure spawning Phase 2 fix → Phase 3 retest (README.md:110, README.md:120, README.md:133).
7. `give_validation_review(task_id, validator_agent_id, validation_passed, feedback, evidence, recommendations)` — MCP tool proxied to `POST /give_validation_review` (claude_mcp_client.py:248); loop writes `ValidationReview(iteration_number, validation_passed, feedback, evidence)` rows driving `needs_work → done/review_done` (tests/integration/test_validation_flow.py:2427). Task results (`POST /report_results`) and workflow results (`POST /submit_result`, validated by `POST /submit_result_validation`) gate `terminate_workflow(workflow_id)` (src/workflow/termination_handler.py:18832) per `on_result_found: stop_all` (PRD) vs `complete` (bug-fix).
8. `MonitoringLoop` tick — `run_monitor.py:42` constructs `MonitoringLoop(db_manager, agent_manager, llm_provider, rag_system, phase_manager)` and starts the loop (run_monitor.py:125) with `Guardian` steering (`src/monitoring/guardian.py:6208`), `Conductor` coherence (`src/monitoring/conductor.py:5878`), and `IntelligentMonitor` (`src/monitoring/monitor.py:6578`) persisting to `guardian_analyses/conductor_analyses/detected_duplicates/steering_interventions` (scripts/add_analysis_tables.py:25-27).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `src/agents/manager.py` | ~300+ (truncated) | Agent lifecycle: worktree + tmux spawn, per-phase CLI override, GLM env, approval timeouts (src/agents/manager.py:43, src/agents/manager.py:60, src/agents/manager.py:228) |
| `src/core/worktree_manager.py` | ~large (truncated) | Git-worktree isolation, merge locks, `MergeResult/MergeStatus/CommitType` (src/core/worktree_manager.py:2907, src/core/worktree_manager.py:2975) |
| `src/core/database.py` | ~large (truncated) | SQLAlchemy schema: `Agent/Task/Memory/AgentLog/Workflow/Phase/AgentWorktree` + RBAC models (src/core/database.py:1614, src/core/database.py:1795) |
| `src/mcp/server.py` | largest in chunk | FastAPI/MCP tool server exposing task/memory/result/validation/ticket endpoints (src/mcp/server.py:4836) |
| `src/mcp/api.py` | ~large (truncated) | `FrontendAPI` request/response models for dashboard, tasks, tickets, validation (src/mcp/api.py:4558, src/mcp/api.py:4895) |
| `src/phases/models.py` | ~large (truncated) | `PhaseDefinition/WorkflowDefinition/PhaseContext/PhasesConfig` with YAML filename and `CLI_AGENTS` validation (src/phases/models.py:7557, src/phases/models.py:7529) |
| `src/phases/phase_manager.py` | ~large (truncated) | Phase execution, `substitute_params`, task routing (src/phases/phase_manager.py:8163, src/phases/phase_manager.py:8199) |
| `src/services/ticket_service.py` | largest service | Kanban CRUD/lifecycle, blocking, commits, stats (src/services/ticket_service.py:16948) |
| `src/monitoring/guardian.py` + `conductor.py` + `monitor.py` | each truncated | Trajectory steering, system coherence, loop orchestration (src/monitoring/guardian.py:6208, src/monitoring/conductor.py:5878, src/monitoring/monitor.py:6578) |
| `src/memory/rag.py` + `src/memory/vector_store.py` | — | `RAGSystem/MemoryIngestion` and `VectorStoreManager` Qdrant access (src/memory/rag.py:5147, src/memory/vector_store.py:5544) |
| `src/interfaces/cli_interface.py` + `llm_interface.py` | — | CLI-agent and LLM-provider abstractions plus OpenCode/Droid/Codex/Claude implementations (src/interfaces/cli_interface.py:3169, src/interfaces/llm_interface.py:3837) |
| `src/auth/auth_api.py` + `auth_middleware.py` + `auth_utils.py` | — | JWT register/login/refresh, bcrypt, lockout, `RequireRole/RequirePermission` (src/auth/auth_api.py:335, src/auth/auth_middleware.py:984, src/auth/auth_utils.py:1118) |
| `src/sdk/client.py` + `src/sdk/models.py` | — | `HephaestusSDK` programmatic control, `Phase/WorkflowConfig/LaunchParameter/WorkflowResult` types (src/sdk/client.py:10426, src/sdk/models.py:11042) |
| `example_workflows/prd_to_software/` | 3 phases + board | Greenfield builder: requirements → plan/implement → validate/document with `stop_all` (example_workflows/prd_to_software/phases.py:6785-6789) |
| `example_workflows/bug_fix/` | 3 phases + board | Reproduce → minimal fix → verify loop with `complete` (example_workflows/bug_fix/phases.py:1409-1419) |
| `hephaestus_config.yaml` | 107 | Structured runtime config: server/paths/git/llm/agents/vector/monitoring/mcp/dedup/tickets (hephaestus_config.yaml:2) |
| `run_server.py` / `run_monitor.py` / `run_hephaestus_dev.py` | 61 / 179 / 504 | API entrypoint, monitoring loop entrypoint, 5-workflow dev runner (run_server.py:27, run_monitor.py:42, run_hephaestus_dev.py:46) |
| `claude_mcp_client.py` / `qdrant_mcp_openai.py` | 1624 / 122 | MCP client shim (port-8000 proxy) and Qdrant+OpenAI search bridge (claude_mcp_client.py:14, qdrant_mcp_openai.py:29) |
| `frontend/src/services/api.ts` | 542 | Axios `/api` service: workflow/task/agent/memory/graph/result/message methods (frontend/src/services/api.ts:29) |
| `frontend/src/components/tickets/KanbanBoard.tsx` | 386 | Ticket Kanban with 10s polling and approve/reject/delete socket invalidation (frontend/src/components/tickets/KanbanBoard.tsx:16) |

## 7. Dependencies

Required backend (`requirements.txt:1`):

| Package | Version constraint | Purpose |
|---|---|---|
| `fastapi` | `>=0.115.5` | MCP/API server framework |
| `uvicorn[standard]` | `>=0.32.1` | ASGI server for `src.mcp.server:app` |
| `sqlalchemy` | `==2.0.23` | SQLite ORM for agents/tasks/tickets |
| `qdrant-client` | `>=1.12.0` | Vector store access |
| `openai` | `>=1.12.0,<2.0.0` | Embeddings (`text-embedding-3-large`) + chat |
| `anthropic` | `==0.42.0` | Anthropic provider + GLM shim target |
| `libtmux` | `==0.23.2` | Tmux session lifecycle |
| `mcp` | `>=1.18.0` | MCP server protocol |
| `fastmcp` | (unpinned, alongside `mcp`) | `hephaestus-client` tool exposure |
| `python-dotenv` | `==1.0.0` | `.env` secret loading |
| `pyyaml` | `==6.0.1` | YAML phase/config parsing |
| `textual` | `==0.47.1` | SDK TUI (`HephaestusTUI`) |

Pinned verification set (`scripts/verify_setup.py:29-48`): `fastapi==0.115.5`, `pydantic==2.11.0`, `anyio==4.7.0`, `httpx==0.27.2`, `mcp==1.18.0`, `sqlalchemy==2.0.23`.

Frontend (`frontend/package.json:5`, v `0.1.0` private): `react@18`, `react-router-dom@6`, `@tanstack/react-query@5`, `axios`, `reactflow@11` + `react-flow-renderer@10` + `dagre@0.8.5`, `recharts@3`, `react-grid-layout`, `framer-motion@10`, `react-hot-toast`, `react-markdown@9` + `remark-gfm` + `rehype-highlight` + `highlight.js`, `lucide-react`, `date-fns@2`, `clsx`, `tailwind-merge`; dev `vite@5`, `@vitejs/plugin-react@4`, `tailwindcss@3`, `typescript@5` with scripts `dev: vite`, `build: tsc && vite build`, `preview: vite preview`, `type-check: tsc --noEmit`.

Docs site (`website/package.json:9096-9144`): `@docusaurus/core 3.9.2`, `@docusaurus/preset-classic 3.9.2`, `@docusaurus/theme-mermaid ^3.9.2`, `@easyops-cn/docusaurus-search-local ^0.52.1`, `react ^19.0.0`, `typescript ~5.6.2`, `engines.node >=20.0`.

System/service prerequisites (README.md:230, README.md:238): Python 3.10+, tmux, git, Docker (Qdrant), Node.js/npm, one CLI runner (Claude Code / OpenCode / Droid / Codex).

## 8. CLI / Usage Surface

Entry points:

| Entrypoint | Command | Effect |
|---|---|---|
| `run_hephaestus_dev.py` | `python run_hephaestus_dev.py --path /path/to/project [--drop-db]` (README.md:52, run_hephaestus_dev.py:46) | Scaffolds example project, rewrites `hephaestus_config.yaml` paths, kills stale services, launches SDK flow |
| `run_server.py` | `python run_server.py` (AGENTS.md:12) | Validates config, serves `src.mcp.server:app` via uvicorn on `mcp_host/mcp_port` (run_server.py:27) |
| `run_monitor.py` | `python run_monitor.py` (AGENTS.md:12) | Builds `MonitoringLoop(db_manager, agent_manager, llm_provider, rag_system, phase_manager)` and starts loop (run_monitor.py:42, run_monitor.py:125) |
| `check_setup_macos.py` | `python check_setup_macos.py` (README.md:242) | 31 checks: CLI tools, API keys, MCP servers, config, directory, services, deps (check_setup_macos.py:261) |
| `scripts/bootstrap_project.py` | `python scripts/bootstrap_project.py --working-dir ... --worktrees /tmp/hephaestus_worktrees --prd .../PRD.md [--drop-db]` (website/docs/getting-started/bootstrap-new-project.md:5589-5634) | Inits DB/Qdrant/worktrees, starts backend+monitor, posts Phase 1 task |
| `scripts/dev/start_all.sh` | `scripts/dev/start_all.sh` | Qdrant compose + `init_db.py`/`init_qdrant.py` + `nohup` server/monitor + Vite `:5173` (scripts/dev/start_all.sh:43-60) |
| `tests/run_all_tests.py` | `python tests/run_all_tests.py [--quick] [--module test_vector_store.py]` (tests/README.md:56) | Prereq checks (Qdrant `:6333`, MCP `:8000`, OpenAI key) then 4 RAG modules (tests/run_all_tests.py:3085) |
| `generate_instances.py` | `--count N [--output instances.yaml] [--results-dir ./swebench_results]` (generate_instances.py:158) | Samples uncompleted SWE-bench-Verified IDs into `instances:` (generate_instances.py:77) |

MCP tools (via `claude_mcp_client.py:18`): `health_check() → GET /health`; `create_task(description, done_definition, agent_id, workflow_id, phase_id, priority="medium", cwd, ticket_id) → POST /create_task`; `get_tasks(status="all") → GET /task_progress`; `save_memory(content, agent_id, memory_type="discovery") → POST /save_memory`; `update_task_status(task_id, agent_id, status, summary, failure_reason, key_learnings) → POST /update_task_status`; `give_validation_review(task_id, validator_agent_id, validation_passed, feedback, evidence, recommendations) → POST /give_validation_review`; Qdrant `qdrant_find(query, limit=5)` read-only (qdrant_mcp_openai.py:42), writes deferred to `save_memory` (qdrant_mcp_openai.py:93).

Env-var table (from `.env.example:6`, `.env.example:28`, `.env.example:33`, `.env.example:36`, `.env.example:42`):

| Variable | Required | Purpose |
|---|---|---|
| `OPENAI_API_KEY` | yes | Embeddings + default chat |
| `OPENROUTER_API_KEY` / `OPENROUTER_BASE_URL` | no | OpenRouter routing |
| `GROQ_API_KEY`, `ANTHROPIC_API_KEY`, `AZURE_OPENAI_API_KEY`, `GOOGLE_API_KEY` | no | Alternate providers |
| `DATABASE_PATH` | no (`./hephaestus.db`) | SQLite path |
| `QDRANT_URL` / `QDRANT_COLLECTION_PREFIX` | no | Vector endpoint/prefix |
| `MCP_PORT` / `MCP_HOST` | no (`8000`/`0.0.0.0`) | Server bind |
| `MONITORING_INTERVAL_SECONDS`, `MAX_HEALTH_CHECK_FAILURES`, `AGENT_TIMEOUT_MINUTES`, `MAX_CONCURRENT_AGENTS` | no | Monitor tuning |
| `DEFAULT_CLI_TOOL` | no (`claude`) | `claude` or `codex` (also `opencode`/`droid` via SDK) |
| `AUTH_*` | no | JWT/session/password policy prefix (src/auth/auth_config.py:722) |

Config table (`hephaestus_config.yaml:2`, `config/agent_config.yaml:1-84`):

| File / section | Keys |
|---|---|
| `hephaestus_config.yaml: server/paths/git` | `host/port/enable_cors`; `database/phases_folder/worktree_base/project_root`; `main_repo_path/worktree_branch_prefix=agent-/auto_commit/conflict_resolution=newest_file_wins` |
| `hephaestus_config.yaml: llm` | `embedding_model=text-embedding-3-large/default_provider=openrouter/default_model=openai/gpt-oss-120b` + per-stage `model_assignments` |
| `hephaestus_config.yaml: agents/monitoring/mcp` | `default_cli_tool=claude/cli_model=GLM-4.6/tmux prefix/health/max failures`; `interval_seconds=60/stuck 300s/guardian min age 60s`; `auth_required=false/session 3600/max_concurrent 6` |
| `config/agent_config.yaml` | `cli_tools` (claude `claudex -c`/`Assistant:`, codex `--interactive`/`>` + stuck lists); `agent_defaults` (retries 3, health 300s, startup 30s); complexity scaling 1.0/2.0/3.0; memory (top 20, sim 0.7, dedup 0.95, weights 0.2/0.5/0.3); monitor (60s, no-output 5m, 3 errors, idle 3m; nudge 2×120s / restart 1×preserve / recreate enhanced) |

## 9. Extensibility Points

- New workflow: add a package under `example_workflows/` exporting `(PHASES, CONFIG, LAUNCH_TEMPLATE)` like `BUG_FIX_PHASES/BUG_FIX_WORKFLOW_CONFIG/BUG_FIX_LAUNCH_TEMPLATE` (example_workflows/bug_fix/__init__.py:34-40); define `Phase` objects with `done_definitions` that mandate ticket/task linkage (e.g. `PHASE_1_REPRODUCE` at example_workflows/bug_fix/phase_1_reproduce.py:176-197) and a `WorkflowConfig(board_config={columns, ticket_types}, has_result, on_result_found)` (example_workflows/bug_fix/board_config.py:54-78).
- New CLI runner: implement `CLIAgentInterface.get_launch_command/get_health_check_pattern/format_message/get_stuck_patterns/parse_output` (src/interfaces/cli_interface.py:3169) as `ClaudeCodeAgent/OpenCodeAgent/DroidAgent/CodexAgent` do (src/interfaces/cli_interface.py:3254), register in `CLI_AGENTS`, and pass `validate_cli_tool` (src/phases/models.py:7529); per-phase override via `Phase.cli_tool/cli_model/glm_api_token_env` (src/core/database.py:1849, scripts/add_phase_cli_columns.py:50-58).
- New LLM provider: implement `LLMProviderInterface` (src/interfaces/llm_interface.py:3837) or extend `MultiProviderLLM/OpenRouterClient/LangChainLLMClient` (src/interfaces/multi_provider_llm.py:4199, src/interfaces/openrouter_client.py:4415, src/interfaces/langchain_llm_client.py:3578); wire `ProviderConfig/ModelAssignment` in `src/core/llm_config.py:1913` and provider YAML examples (examples/azure_config_example.yaml:427-567).
- New monitor/steering behavior: extend `Guardian`/`Conductor`/`IntelligentMonitor` (src/monitoring/guardian.py:6208, src/monitoring/conductor.py:5878, src/monitoring/monitor.py:6578) and prompt templates `guardian_trajectory_analysis.md/conductor_system_analysis.md` via `PromptLoader/TrajectoryContext` (src/monitoring/prompt_loader.py:6907, src/monitoring/trajectory_context.py:7207); persist new scores in `guardian_analyses/conductor_analyses` (scripts/add_analysis_tables.py:27-49).
- New ticket behavior/search: extend `TicketService` (src/services/ticket_service.py:16948), `TicketHistoryService`, `TicketSearchService` (design_docs/06_ticket_tracking_system.md:141-196); add board columns/types in `board_config` (any `example_workflows/*/board_config.py` or `phases.py`); reindex via `TicketSearchService.reindex_ticket(ticket_id)` (scripts/reindex_all_tickets.py:9-12).
- New validation check: add a `ValidationCheckType` member and extend `execute_validation_check` (src/validation/check_executors.py:17667) plus `ValidationPromptBuilder` (src/validation/prompt_builder.py:17967) and phase YAML `validation.criteria` schema (website/docs/core/validation-system.md:2570-3038).
- New dashboard view: add a route under `Layout` in `frontend/src/App.tsx:17`, a method on `apiService` (`frontend/src/services/api.ts:29`), and types in `frontend/src/types/index.ts:1`; subscribe to `WebSocketMessage.type` events via `WebSocketContext` (frontend/src/context/WebSocketContext.tsx:60).
- New sub-agent prompt: add a `model: inherit` markdown file under `examples/sub_agents/` following the nine existing phased prompts with `agent_docs/` report rules (examples/sub_agents/api-integration-engineer.md:1131).

## 10. Limitations and Gotchas

- **Live services are mandatory, not mocked:** RAG/integration suites make real OpenAI/Qdrant/MCP calls (tests/README.md:11); `run_all_tests.py` requires Qdrant on `http://localhost:6333`, MCP on `http://localhost:8000`, and an OpenAI key (tests/run_all_tests.py:3085). Missing services fail setup checks (`check_qdrant_running` curls `:6333` for `qdrant` at check_setup_macos.py:67; `check_docker_running` runs `docker info` at check_setup_macos.py:52).
- **Embedding-dimension drift breaks collections:** code, tests, and Qdrant assume 3072-dim `text-embedding-3-large` (tests/test_llm_interface.py:6694, qdrant_mcp_openai.py:19), but `hephaestus_config.yaml:70` ships `embedding_dimension: 1536` while `task_deduplication` uses 3072 (hephaestus_config.yaml:85); troubleshooting documents `expected dim: 1536, got 3072` requiring `reset_qdrant_collections.py` (tests/README.md:122).
- **Venv and paths are machine-pinned:** `.venv-mcp/bin/activate` hard-codes `VIRTUAL_ENV="/Users/idol/projects/Hephaestus/.venv-mcp"` (`.venv-mcp/bin/activate:41`) and every shim shebangs `#!/Users/idol/projects/Hephaestus/.venv-mcp/bin/python3` (`.venv-mcp/bin/mcp:1`); the venv is checked in (46 files) and non-portable.
- **Test and bootstrap harnesses are destructive:** `tests/integration/run_integration_tests.sh:789` kills processes, deletes the test DB, cleans worktrees, and modifies branches; `bootstrap_project.py` optionally drops the DB and wipes prefix-matched Qdrant collections (`--clean-qdrant`, `--drop-db` at scripts/bootstrap_project.py:428-429, scripts/clean_qdrant.py:42-53).
- **Ticket linkage is enforced late and confusingly:** SDK agents may create tasks without `ticket_id`, but MCP agents (`X-Agent-ID: ui-user`) get 400 without one (tests/manual_validation_test.py:2523); `create_task` also rejects placeholder IDs like `agent-mcp`, requiring real UUID `agent_id`/`workflow_id` plus numeric `phase_id` (claude_mcp_client.py:31).
- **Project-alpha constraints:** status is Alpha, license AGPL-3.0 (README.md:310); many `src/` files are truncated in analysis but physically large (`src/mcp/server.py`, `src/services/ticket_service.py`, `src/phases/models.py` per 02-src.md truncation notice), so cold-start comprehension cost is high; `.claude` and `examples/sub_agents` prompts assume `sonnet`/`inherit` routing that only works with the matching Task-tool runner.

## 11. How It Compares to Alternatives

- **LangGraph (LangChain):** graph-defined agent workflows with explicit nodes/edges and checkpointing; Hephaestus instead leaves branching to runtime ticket creation with only phase types predefined, trading determinism for discovery-driven fan-out.
- **AutoGen (Microsoft):** conversational multi-agent framework with speaker-selection policies; Hephaestus replaces conversation topology with Kanban blocking graphs plus Guardian/Conductor scoring (`alignment_score`/`coherence_score`) and git-worktree isolation per agent.
- **CrewAI:** role-based crews with predefined tasks and delegation; Hephaestus roles are phase job descriptions (`Phase.id/name/description/done_definitions`) that permit any-phase spawning, and adds RAG memory (Qdrant 3072-dim) and validator-agent loops as first-class mechanics.
- **SWE-agent / OpenHands:** single-agent software-repair harnesses evaluated on SWE-bench (Hephaestus even ships `generate_instances.py` sampling `princeton-nlp/SWE-bench_Verified` per generate_instances.py:52); Hephaestus targets multi-agent greenfield/brownfield builds (PRD→software, feature, docs, index) with parallel worktrees and ticket-tracked verification rather than one agent patching one repo.

Positioning: Hephaestus occupies the semi-structured middle — more constrained than fully open agent swarms (phase types, done definitions, ticket dependencies, Guardian validation) but less prescriptive than fixed-pipeline orchestrators — suited to local tmux+worktree multi-agent development where the task tree cannot be enumerated upfront.

## Appendix: Selected Code Snippets

1. Agent tmux spawn (`src/agents/manager.py:228`):

```python
session_name = f"{self.config.tmux_session_prefix}_{agent_id[:8]}"
tmux_session = self._create_tmux_session(session_name, working_directory=worktree_path, env_vars=env_vars)
```

2. GLM Anthropic-compatible env injection (`src/agents/manager.py:164`):

```python
env_vars = {
    'ANTHROPIC_BASE_URL': 'https://api.z.ai/api/anthropic',
    'ANTHROPIC_AUTH_TOKEN': token,
    'ANTHROPIC_DEFAULT_SONNET_MODEL': 'GLM-4.6',
    'ANTHROPIC_DEFAULT_OPUS_MODEL': 'GLM-4.6',
    'ANTHROPIC_DEFAULT_HAIKU_MODEL': 'GLM-4.6',
}
```

3. Per-stage model routing (`examples/azure_config_example.yaml:477`):

```yaml
model_assignments:  # examples/azure_config_example.yaml:477
  task_enrichment: { provider: "azure_openai", model: "gpt-4", temperature: 0.7, max_tokens: 4000 }  # :479-483
  agent_monitoring: { provider: "azure_openai", model: "gpt-35-turbo", temperature: 0.3, max_tokens: 2000 }  # :486-490
  guardian_analysis: { provider: "azure_openai", model: "gpt-4", temperature: 0.5, max_tokens: 8000 }  # :493-497
  conductor_analysis: { provider: "azure_openai", model: "gpt-4", temperature: 0.4, max_tokens: 4000 }  # :500-504
  agent_prompts: { provider: "azure_openai", model: "gpt-4", temperature: 0.8, max_tokens: 4000 }  # :507-511
```

4. Qdrant bridge defaults and read path (`qdrant_mcp_openai.py:19`, `qdrant_mcp_openai.py:29`, `qdrant_mcp_openai.py:42`):

```python
QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "hephaestus_agent_memories")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-large")
```
