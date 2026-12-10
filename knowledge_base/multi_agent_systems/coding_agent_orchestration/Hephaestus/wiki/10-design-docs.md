> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# design_docs
**In one sentence:** The `design_docs` component specifies a Jira-like Ticket Tracking System for Hephaestus enabling agents to create, update, and manage tickets with Kanban, semantic search, and audit history.
## Key points
- Introduces Jira-like task management enabling agents to create, update, and manage tickets throughout workflow execution (`design_docs/06_ticket_tracking_system.md:36`).
- Provides agent-driven ticket management with full CRUD, configurable Kanban board, rich metadata, Qdrant semantic search, interactive UI, and optional SDK activation (`design_docs/06_ticket_tracking_system.md:38-43`).
- Serves as collaborative workspace where agents self-organize, work becomes visible, context is preserved via comments/history/commits, discovery is enhanced, and humans can observe via Kanban UI (`design_docs/06_ticket_tracking_system.md:53-59`).
- Follows design principles of optional-by-default, agent-first, flexible configuration, RAG-powered discovery via Qdrant, and full audit trail (`design_docs/06_ticket_tracking_system.md:63-67`).
- Defines layered architecture of Agent Layer → MCP Interface → Business Logic (`Ticket Service`, `History`, `Embedding`, `Notification`) → Data Layer (SQLite + Qdrant) → Frontend (Kanban, Detail Modal, Search) (`design_docs/06_ticket_tracking_system.md:71-133`).
- Specifies three core services: `TicketService` for CRUD/lifecycle, `TicketHistoryService` for state changes/commits/audit, and `TicketSearchService` for Qdrant semantic/keyword search and indexing (`design_docs/06_ticket_tracking_system.md:141-196`).
- Requires fully configurable statuses with no hardcoded values, where board_config defines columns and transitions (e.g. cyber `found → triaging → reproduced → fixing`, dev `backlog → doing → review → done`) (`design_docs/06_ticket_tracking_system.md:230-254`).
- Defines SQL tables `tickets`, `ticket_comments`, and `ticket_history` with FKs to `workflows`/`agents`/`tickets` and indexes on workflow, status, agent, type, and priority (`design_docs/06_ticket_tracking_system.md:263-355`).
---
## Executive Summary
Optional ticket tracking complementing existing task management for granular tracking in complex multi-agent workflows where agents coordinate through ticket-based communication (`design_docs/06_ticket_tracking_system.md:45`).

Verbatim capability list (`design_docs/06_ticket_tracking_system.md:38-43`):
- **Agent-driven ticket management** with full CRUD operations
- **Configurable Kanban board** with customizable columns
- **Rich ticket metadata** including type, priority, history, and comments
- **Semantic search** using existing Qdrant infrastructure for intelligent ticket discovery
- **Human-friendly UI** with interactive Kanban board visualization
- **Optional activation** via HephaestusSDK configuration

## System Overview
Purpose as collaborative workspace (`design_docs/06_ticket_tracking_system.md:53-59`):
1. **Agents can self-organize** by creating tickets for work items they discover
2. **Work becomes visible** through a centralized tracking interface
3. **Context is preserved** via comments, history, and commit tracking
4. **Discovery is enhanced** through semantic search across all ticket content
5. **Humans can observe and intervene** through the interactive Kanban UI

Key design principles (`design_docs/06_ticket_tracking_system.md:63-67`):
1. **Optional by Default**: Should not impact existing workflows unless explicitly enabled
2. **Agent-First**: Designed primarily for agent interaction, with human UI as secondary
3. **Flexible Configuration**: Board columns and ticket types should be customizable per workflow
4. **RAG-Powered Discovery**: Leverage existing Qdrant infrastructure for intelligent search
5. **Audit Trail**: Complete history of all ticket changes and related commits

## Architecture and Components
High-level layers (`design_docs/06_ticket_tracking_system.md:73-104`):

| Layer | Components |
|---|---|
| Agent Layer | `Phase Agent 1`, `Phase Agent 2`, `Validator Agent` |
| MCP Interface | `MCP Server`, `Create Ticket`, `Update Ticket`, `Search Tickets`, `Add Comment`, `Change Status` |
| Business Logic | `TS[Ticket Service]`, `TH[Ticket History Service]`, `ES[Embedding Service]`, `NS[Notification Service]` |
| Data Layer | `DB[(SQLite)]`, `QD[(Qdrant Vector Store)]` |
| Frontend | `KB[Kanban Board]`, `TD[Ticket Detail Modal]`, `TS_UI[Ticket Search]` |

Core service APIs — verbatim signatures (`design_docs/06_ticket_tracking_system.md:150-160`, `172-178`, `190-196`):
```python
class TicketService:
    async def create_ticket(workflow_id, agent_id, title, description, ticket_type, priority, initial_status)
    async def update_ticket(ticket_id, agent_id, updates)
    async def change_status(ticket_id, agent_id, new_status, comment)
    async def add_comment(ticket_id, agent_id, comment_text)
    async def get_ticket(ticket_id)
    async def get_tickets_by_workflow(workflow_id, filters)
    async def get_tickets_by_status(workflow_id, status)
    async def assign_ticket(ticket_id, agent_id)
```
```python
class TicketHistoryService:
    async def record_change(ticket_id, agent_id, change_type, old_value, new_value, metadata)
    async def record_status_transition(ticket_id, agent_id, from_status, to_status)
    async def link_commit(ticket_id, commit_sha, message)
    async def get_ticket_history(ticket_id)
    async def get_ticket_timeline(ticket_id)
```
```python
class TicketSearchService:
    async def semantic_search(query_text, workflow_id, limit, filters)
    async def search_by_keywords(keywords, workflow_id, filters)
    async def find_related_tickets(ticket_id, limit)
    async def index_ticket(ticket_id, title, description, comments)
    async def reindex_ticket(ticket_id)
```

Ticket creation flow (`design_docs/06_ticket_tracking_system.md:210-226`): `Agent->>MCP: create_ticket(title, description, type)` → `TicketService` inserts ticket record → `HistoryService: record_change(created)` → `EmbeddingService: generate_embedding(title + description)` → `Qdrant: store_ticket_embedding()` → return `ticket_id, status`.

Status transitions are fully configurable via `board_config` with no hardcoded values (`design_docs/06_ticket_tracking_system.md:230`).

## Database Schema
`tickets` table core fields — verbatim excerpt (`design_docs/06_ticket_tracking_system.md:268-306`):
```sql
CREATE TABLE tickets (
    id VARCHAR PRIMARY KEY,                    -- Format: ticket-{uuid}
    workflow_id VARCHAR NOT NULL,              -- FK to workflows
    created_by_agent_id VARCHAR NOT NULL,      -- FK to agents
    assigned_agent_id VARCHAR,                 -- FK to agents (nullable)
    title VARCHAR(500) NOT NULL,
    description TEXT NOT NULL,
    ticket_type VARCHAR(50) NOT NULL,          -- bug, feature, improvement, task, spike, etc.
    priority VARCHAR(20) NOT NULL,             -- low, medium, high, critical
    status VARCHAR(50) NOT NULL,               -- Based on board_config columns (fully configurable)
    parent_ticket_id VARCHAR,                  -- FK to tickets (for sub-tickets)
    related_task_ids JSON,                     -- List of related task IDs
    related_ticket_ids JSON,                   -- List of related ticket IDs for context
    tags JSON,                                 -- List of tags
    embedding JSON,                            -- Cached embedding for quick access
    embedding_id VARCHAR,                      -- Reference to Qdrant
    blocked_by_ticket_ids JSON,                -- List of ticket IDs blocking this ticket
    is_resolved BOOLEAN DEFAULT FALSE,         -- Whether this ticket is resolved
    resolved_at DATETIME,                      -- When ticket was resolved
```

`ticket_comments` table (`design_docs/06_ticket_tracking_system.md:323-343`): `id` format `comment-{uuid}`, `ticket_id` FK with `ON DELETE CASCADE`, `comment_text TEXT NOT NULL`, `comment_type` default `'general'` (`general, status_change, assignment, blocker, resolution`), plus `mentions JSON` and `attachments JSON`.

`ticket_history` table header (`design_docs/06_ticket_tracking_system.md:354-366`): tracks `change_type` (`created, status_changed, assigned, commented, field_updated, commit_linked, reopened, blocked, unblocked`) with `field_name`, `old_value`, `new_value`, and `change_description`.

## Truncated content — not guessed
The chunk source is `design_docs/06_ticket_tracking_system.md` (2409 lines) but the chunk excerpt ends mid-table at `ticket_history.change_description` (`design_docs/06_ticket_tracking_system.md:354-369`) with marker `... (truncated, 62723 more characters)`. The planned Table of Contents lists sections not present in the excerpt — MCP Endpoints Specification, SDK Integration, Frontend Design, Semantic Search Integration, Workflow Integration, Implementation Considerations, Implementation Notes (`design_docs/06_ticket_tracking_system.md:20-30`) — so their contents are not covered here instead of guessed.

**Covers:** `design_docs/06_ticket_tracking_system.md`
