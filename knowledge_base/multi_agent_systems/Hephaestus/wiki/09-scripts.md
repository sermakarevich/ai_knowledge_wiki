> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` directory holds standalone setup, migration, and operations helpers that initialize the SQLite database and Qdrant collections, bootstrap a fresh project workflow, and support testing, reindexing, and repair tasks.
## Key points
- `scripts/init_db.py` creates the SQLite database via `DatabaseManager("hephaestus.db")` and `db_manager.create_tables()`, listing tables from `agents` through `ticket_fts` (scripts/init_db.py:50-53).
- `scripts/add_analysis_tables.py` defines four new ORM tables — `guardian_analyses`, `conductor_analyses`, `detected_duplicates`, `steering_interventions` — and creates them with `Base.metadata.create_all(engine)` against `config.database_path` (scripts/add_analysis_tables.py:25-27, scripts/add_analysis_tables.py:113-119).
- Column-level migrations use SQLite `ALTER TABLE ... ADD COLUMN`, with duplicate-column guards: `last_claude_message_marker VARCHAR(100)` on `guardian_analyses` and `cli_tool`/`cli_model`/`glm_api_token_env VARCHAR` on `phases` (scripts/add_last_message_marker_column.py:15-18, scripts/add_phase_cli_columns.py:50-58).
- Qdrant helpers initialize, inspect, and wipe `hephaestus`-prefixed collections via `VectorStoreManager(qdrant_url="http://localhost:6333", collection_prefix="hephaestus")`, with `clean_qdrant()` deleting only prefix-matched collections (scripts/init_qdrant.py:11-14, scripts/clean_qdrant.py:42-53).
- `scripts/bootstrap_project.py` requires `--working-dir`, `--worktrees`, and `--prd`, checks Qdrant health, optionally cleans Qdrant and drops the DB, spawns `run_prd_workflow.py --resume`, polls `/health`, and posts a Phase 1 task to `/create_task` (scripts/bootstrap_project.py:425-431, scripts/bootstrap_project.py:444-475).
- `scripts/dev/start_all.sh` starts the full local stack — Qdrant via `docker compose`, `scripts/init_db.py` + `scripts/init_qdrant.py`, `run_server.py` and `run_monitor.py` via `nohup`, and Vite frontend on `:5173` — with health polling on `:6333/health` and `:8000/health` (scripts/dev/start_all.sh:5-8, scripts/dev/start_all.sh:43-60).
- Test-data and maintenance scripts seed an `workflow-e2e-test` workflow/board/tickets (ORM and raw-SQL variants), reindex all tickets via `TicketSearchService.reindex_ticket(ticket_id)`, and backfill `TicketCommit` stats from git via `TicketService._get_commit_stats` (scripts/create_test_tickets.py:9-12, scripts/reindex_all_tickets.py:9-12, scripts/fix_commit_stats.py:1192-1198).
---
## DB schema setup and migrations
Covers `scripts/init_db.py`, `scripts/add_analysis_tables.py`, `scripts/add_diagnostic_agent_support.py`, `scripts/add_last_message_marker_column.py`, `scripts/add_phase_cli_columns.py`, `scripts/migrate_add_worktrees.py`.

`scripts/init_db.py` is the canonical initializer:
```python
db_manager = DatabaseManager("hephaestus.db")
# Create all tables
db_manager.create_tables()
```
It prints the created tables (scripts/init_db.py:50-53):
`agents`, `tasks (with ticket_id field)`, `memories`, `agent_logs`, `project_context`, `workflows`, `phases`, `phase_executions`, `agent_worktrees`, `worktree_commits`, `validation_reviews`, `merge_conflict_resolutions`, `agent_results`, `workflow_results`, `guardian_analyses`, `conductor_analyses`, `detected_duplicates`, `steering_interventions`, `diagnostic_runs`, `tickets`, `ticket_comments`, `ticket_history`, `ticket_commits`, `board_configs`, `ticket_fts (FTS5 virtual table for search)`.

`scripts/add_analysis_tables.py` adds Guardian/Conductor analytics storage (scripts/add_analysis_tables.py:9-10):
```python
class GuardianAnalysis(Base):
    """Dedicated table for Guardian trajectory analyses."""
    __tablename__ = "guardian_analyses"
```
Key columns per table:

| Table (`__tablename__`) | Key columns |
|---|---|
| `guardian_analyses` (scripts/add_analysis_tables.py:27-49) | `agent_id`, `current_phase`, `trajectory_aligned`, `alignment_score`, `needs_steering`, `steering_type`, `steering_recommendation`, `trajectory_summary`, `accumulated_goal`, `current_focus`, `session_duration`, `conversation_length`, `details` (JSON) |
| `conductor_analyses` (scripts/add_analysis_tables.py:57-75) | `coherence_score`, `num_agents`, `system_status`, `duplicate_count`, `termination_count`, `coordination_count`, `details` (JSON) |
| `detected_duplicates` (scripts/add_analysis_tables.py:80-88) | `conductor_analysis_id`, `agent1_id`, `agent2_id`, `similarity_score`, `work_description` |
| `steering_interventions` (scripts/add_analysis_tables.py:98-106) | `agent_id`, `guardian_analysis_id`, `steering_type`, `message`, `was_successful` |

Creation entrypoint (scripts/add_analysis_tables.py:113-121):
```python
def add_tables():
    """Add the new analysis tables to the existing database."""
    config = get_config()
    engine = create_engine(f'sqlite:///{config.database_path}')
    # Create all tables
    Base.metadata.create_all(engine)
```

`scripts/add_diagnostic_agent_support.py` migrates diagnostic-agent support (scripts/add_diagnostic_agent_support.py:4-8): it creates the `DiagnosticRun` table with `DiagnosticRun.__table__.create(engine, checkfirst=True)` and notes SQLite cannot easily `ALTER` CHECK constraints, relying on SQLite leniency for `agent_type='diagnostic'` (scripts/add_diagnostic_agent_support.py:66-75). Next steps it prints: restart `run_monitor.py`, watch logs for diagnostic triggers, check `diagnostic_runs` (scripts/add_diagnostic_agent_support.py:78-81).

`scripts/add_last_message_marker_column.py` adds one column (scripts/add_last_message_marker_column.py:15-18):
```sql
ALTER TABLE guardian_analyses
ADD COLUMN last_claude_message_marker VARCHAR(100);
```
It treats `"duplicate column name"` as already-migrated and re-raises anything else (scripts/add_last_message_marker_column.py:22-27).

`scripts/add_phase_cli_columns.py` adds per-phase CLI configuration (scripts/add_phase_cli_columns.py:50-58):
```python
columns_to_add = [
    ("cli_tool", "VARCHAR"),
    ("cli_model", "VARCHAR"),
    ("glm_api_token_env", "VARCHAR"),
]
```
executed as `ALTER TABLE phases ADD COLUMN {column_name} {column_type}` with the same duplicate-column guard (scripts/add_phase_cli_columns.py:63-73).

`scripts/migrate_add_worktrees.py` adds agent-isolation tables via `Base.metadata.create_all(bind=db_manager.engine)` for `AgentWorktree`, `WorktreeCommit`, `MergeConflictResolution`, then verifies each with `session.query(...).count()` (scripts/migrate_add_worktrees.py:19-21, scripts/migrate_add_worktrees.py:30-38).

## Qdrant vector-store operations
Covers `scripts/init_qdrant.py`, `scripts/inspect_qdrant.py`, `scripts/clean_qdrant.py`.

`scripts/init_qdrant.py` constructs the store and prints stats (scripts/init_qdrant.py:11-14, scripts/init_qdrant.py:20-25):
```python
vector_store = VectorStoreManager(
    qdrant_url="http://localhost:6333",
    collection_prefix="hephaestus"
)
stats = vector_store.get_all_stats()
```
On failure it prints the `docker run -p 6333:6333 qdrant/qdrant` hint and exits 1 (scripts/init_qdrant.py:27-31).

`scripts/inspect_qdrant.py` prints a `Collection Name / Records / Status` table prefixed as `hephaestus_{collection_name}` with a `TOTAL`, plus each `VectorStoreManager.COLLECTIONS` description (scripts/inspect_qdrant.py:16-24, scripts/inspect_qdrant.py:35-38).

`scripts/clean_qdrant.py` deletes all memories for a fresh project (scripts/clean_qdrant.py:4-8). Signature (scripts/clean_qdrant.py:42):
```python
def clean_qdrant(qdrant_url: str = "http://localhost:6333", collection_prefix: str = "hephaestus"):
```
It lists collections, filters by `coll.name.startswith(collection_prefix)`, prints per-collection vector counts, and calls `client.delete_collection(collection_name=coll.name)` (scripts/clean_qdrant.py:50-71). Flags:

| Flag | Default | Meaning |
|---|---|---|
| `--url` (scripts/clean_qdrant.py:28-32) | `http://localhost:6333` | Qdrant server URL |
| `--prefix` (scripts/clean_qdrant.py:34-38) | `hephaestus` | Only collections with this prefix are deleted |
| `--force` (scripts/clean_qdrant.py:40-44) | off (interactive `DELETE` prompt) | Skip the `Type 'DELETE' to confirm` prompt |

## Project bootstrap and dev stack
Covers `scripts/bootstrap_project.py`, `scripts/dev/start_all.sh`, `scripts/dev/update_from_upstream.sh`.

`scripts/bootstrap_project.py` bootstraps a fresh project and seeds Phase 1 (scripts/bootstrap_project.py:4-13). Helpers (scripts/bootstrap_project.py:29-38):
```python
def run(cmd: list[str], env: Dict[str, str] | None = None) -> int:
def spawn(cmd: list[str], env: Dict[str, str] | None = None) -> subprocess.Popen:
def ensure_qdrant() -> None:
def poll_backend(timeout: int = 60, base_url: str = "http://127.0.0.1:8000") -> None:
def create_phase1_task(prd_path: str, project_name: str, base_url: str = "http://127.0.0.1:8000", agent_id: str = "main-session-agent") -> None:
```
`ensure_qdrant()` GETs `http://127.0.0.1:6333/` and raises the `docker run -d -p 6333:6333 qdrant/qdrant` hint when unreachable (scripts/bootstrap_project.py:41-54). `poll_backend()` waits for `/health` with `status == "healthy"` (scripts/bootstrap_project.py:57-69). `create_phase1_task()` POSTs `task_description`, `done_definition`, `ai_agent_id`, `phase_id="1"`, `priority="high"` with `X-Agent-ID` header to `{base_url}/create_task` (scripts/bootstrap_project.py:403-412).

CLI flags:

| Flag | Required / default | Meaning |
|---|---|---|
| `--working-dir` (scripts/bootstrap_project.py:425) | required | Absolute project directory; exported as `WORKING_DIRECTORY` |
| `--worktrees` (scripts/bootstrap_project.py:426) | required | Git worktree base; exported as `WORKTREE_BASE` |
| `--prd` (scripts/bootstrap_project.py:427) | required | Absolute PRD file path |
| `--clean-qdrant` (scripts/bootstrap_project.py:428) | off | Run `scripts/clean_qdrant.py --force --prefix hephaestus` before `init_qdrant.py` |
| `--drop-db` (scripts/bootstrap_project.py:429) | off | Append `--drop-db` to `run_prd_workflow.py --resume` |
| `--mcp-port` (scripts/bootstrap_project.py:430) | `8000` | Backend port; exported as `MCP_PORT` |

`scripts/dev/start_all.sh` starts Qdrant (via `docker compose up -d qdrant` if `:6333/health` is not 200), runs `scripts/init_db.py` and `scripts/init_qdrant.py` with `.venv/bin/python`, launches `run_server.py` and `run_monitor.py` under `nohup` into `logs/`, waits for `:8000/health`, then starts Vite on `:5173 --strictPort` (installing with `npm ci` only when `frontend/node_modules` is absent) (scripts/dev/start_all.sh:15-37, scripts/dev/start_all.sh:43-74).

`scripts/dev/update_from_upstream.sh` snapshots with `pre-upstream-setup-${ts}` tag plus a `hephaestus-backup-${ts}.bundle`, ensures the `upstream` remote points at `https://github.com/Ido-Levi/Hephaestus.git`, fetches, hard-resets `main` to `upstream/main`, and rebases (or creates) `local/customizations`, aborting on conflict (scripts/dev/update_from_upstream.sh:3-7, scripts/dev/update_from_upstream.sh:104-147).

## Test data, search maintenance, and verification
Covers `scripts/create_test_tickets.py`, `scripts/create_test_tickets_sql.py`, `scripts/reindex_all_tickets.py`, `scripts/fix_commit_stats.py`, `scripts/verify_setup.py`.

`scripts/create_test_tickets.py` (ORM) and `scripts/create_test_tickets_sql.py` (raw `sqlite3`) both seed `workflow-e2e-test` / `E2E Test Board` against `./hephaestus.db` with the same 5-column board (`backlog`, `todo`, `in_progress`, `review`, `done`), the same three ticket types (`bug`/`feature`/`task`), and the same three tickets — `Fix authentication timeout issue` (`bug`/`high`/`in_progress`), `Add dark mode support` (`feature`/`medium`/`todo`), `Update documentation` (`task`/`low`/`backlog`) — viewable at `http://localhost:8000/tickets` (scripts/create_test_tickets.py:9-12, scripts/create_test_tickets.py:46-68, scripts/create_test_tickets_sql.py:8-12, scripts/create_test_tickets_sql.py:22-45). The ORM variant creates `ui-task`/`ui-user` via models; the SQL variant inserts `ui-user` with `system_prompt='UI user'`, `status='idle'`, `cli_type='claude-code'`, `agent_type='phase'` (scripts/create_test_tickets.py:78-106, scripts/create_test_tickets_sql.py:28-33).

`scripts/reindex_all_tickets.py` regenerates Qdrant embeddings with correct UUID point IDs (scripts/reindex_all_tickets.py:4-9):
```python
tickets = db.query(Ticket.id, Ticket.title).all()
await TicketSearchService.reindex_ticket(ticket_id)
```
It logs per-ticket progress, prints total/success/fail counts, and returns nonzero when any ticket fails (scripts/reindex_all_tickets.py:5-33).

`scripts/fix_commit_stats.py` backfills zero-`files_changed` `TicketCommit` rows (scripts/fix_commit_stats.py:1-3):
```python
stats = TicketService._get_commit_stats(commit.commit_sha, main_repo_path)
commit.files_changed = stats["files_changed"]
commit.insertions = stats["insertions"]
commit.deletions = stats["deletions"]
commit.files_list = stats["files_list"]
```
using `config.main_repo_path` and committing only when at least one row updated (scripts/fix_commit_stats.py:22-33).

`scripts/verify_setup.py` checks Python 3.10+, six pinned packages, and six critical imports (scripts/verify_setup.py:1-8, scripts/verify_setup.py:29-48):
`fastapi==0.115.5`, `pydantic==2.11.0`, `anyio==4.7.0`, `httpx==0.27.2`, `mcp==1.18.0`, `sqlalchemy==2.0.23`; imports `fastapi`, `pydantic`, `sqlalchemy`, `qdrant_client`, `mcp.server.fastmcp`, `anyio`. On success it prints the Qdrant/DB/Qdrant-init/server startup sequence; on failure the `pip uninstall ... && pip install --no-cache-dir -r requirements.txt` remediation (scripts/verify_setup.py:29-48).

**Covers:** `scripts/add_analysis_tables.py`, `scripts/add_diagnostic_agent_support.py`, `scripts/add_last_message_marker_column.py`, `scripts/add_phase_cli_columns.py`, `scripts/bootstrap_project.py`, `scripts/clean_qdrant.py`, `scripts/create_test_tickets.py`, `scripts/create_test_tickets_sql.py`, `scripts/dev/start_all.sh`, `scripts/dev/update_from_upstream.sh`, `scripts/fix_commit_stats.py`, `scripts/init_db.py`, `scripts/init_qdrant.py`, `scripts/inspect_qdrant.py`, `scripts/migrate_add_worktrees.py`, `scripts/reindex_all_tickets.py`, `scripts/verify_setup.py`
