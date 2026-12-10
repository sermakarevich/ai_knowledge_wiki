> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Frontend
**In one sentence:** The frontend is a React 18 + Vite + Tailwind dashboard that visualizes workflows, phases, tasks, agents, tickets, results and live activity over a `/api` + WebSocket backend.
## Key points
- App shell wires `BrowserRouter` with 11 nested routes under `Layout` (`/`, `/workflows`, `/overview`, `/tasks`, `/tickets`, `/results`, `/agents`, `/phases`, `/memories`, `/graph`, `/observability`) inside `QueryClientProvider > WorkflowProvider > WebSocketProvider` (frontend/src/App.tsx:12, frontend/src/App.tsx:17).
- Data layer centers on `apiService` (axios `baseURL: '/api'`) plus React Query (`staleTime: 10000`, `refetchOnWindowFocus: false`) and two contexts: `WebSocketContext` (`ws://localhost:8000/ws`, pub/sub by `data.type`) and `WorkflowContext` (selected execution persisted as `selectedWorkflowExecutionId`) (frontend/src/services/api.ts:29, frontend/src/App.tsx:4, frontend/src/context/WebSocketContext.tsx:60, frontend/src/context/WorkflowContext.tsx:20).
- Shared types in `frontend/src/types/index.ts` define `Agent`, `Task` (with `phase_id`, `phase_name`, `phase_order`, `workflow_id`, `ticket_id`), `Memory`, `GraphData`, result/ticket/blocked-task shapes, and `WebSocketMessage.type` union (frontend/src/types/index.ts:1, frontend/src/types/index.ts:24, frontend/src/types/index.ts:150).
- Phase visualization is first-class: `PhaseBadge({ phaseOrder, phaseName, totalPhases })` renders `P{order}` with blue intensity `rgba(59, 130, 246, opacity)` where `opacity = 0.3 + 0.7*((phaseOrder-1)/max(totalPhases-1,1))`, and the `Phases` page polls `getWorkflowExecution` every 5s plus `phase_activity`/`phase_update` socket events (frontend/src/components/PhaseBadge.tsx:11, frontend/src/pages/Phases.tsx:100).
- Tickets use a Kanban board (`KanbanBoard({ workflowId, onNavigateToSearchTab })`) with `ticket_approved`/`ticket_rejected`/`ticket_deleted` socket invalidation, 10s ticket polling, and status mutations, alongside `BlockedTasksView` polling `getBlockedTasks` every 5s (frontend/src/components/tickets/KanbanBoard.tsx:16, frontend/src/components/BlockedTasksView.tsx:25).
- Agent/task monitoring combines `AdvancedFilterBar` (`FilterOptions{ status, activityThreshold, searchPattern, hideIdle }`), `StatusBadge` color mapping, `AgentDetailModal` (3s agent refetch, `sendMessage('main-session-agent', agent.id, messageText)`), and `RealTimeAgentOutput`/`useMultiAgentOutput` live output (frontend/src/components/AdvancedFilterBar.tsx:5, frontend/src/components/StatusBadge.tsx:9, frontend/src/components/AgentDetailModal.tsx:40).
- Build/dev config is Vite (`port: 5173`, `/api -> http://localhost:8000`, `/ws -> ws://localhost:8000`), Tailwind (`darkMode: 'class'`, custom `primary/success/warning/error` colors), TypeScript (`@/* -> src/*`, `strict: true`) (frontend/vite.config.ts:11, frontend/tailwind.config.js:4, frontend/tsconfig.json:18).
---
## App shell and routing
`frontend/src/App.tsx` (68 lines) is the composition root:

```tsx
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { WebSocketProvider } from '@/context/WebSocketContext';
import { WorkflowProvider } from '@/context/WorkflowContext';
import Layout from '@/components/Layout';
// pages: Dashboard, Overview, Tasks, Agents, Phases, Memories,
// Graph, Observability, Results, Tickets, WorkflowExecutions

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 10000,
      refetchOnWindowFocus: false,
    },
  },
});
```

Nested routes under `<Route path="/" element={<Layout />}>` (frontend/src/App.tsx:17):

| Route | Element |
|---|---|
| `index` (`/`) | `Dashboard` |
| `workflows` | `WorkflowExecutions` |
| `overview` | `Overview` |
| `tasks` | `Tasks` |
| `agents` | `Agents` |
| `phases` | `Phases` |
| `memories` | `Memories` |
| `graph` | `Graph` |
| `observability` | `Observability` |
| `results` | `Results` |
| `tickets` | `Tickets` |

`Layout.tsx` (147 lines) renders the sidebar nav items verbatim (frontend/src/components/Layout.tsx:20):

```tsx
{ to: '/', icon: Home, label: 'Dashboard' },
{ to: '/workflows', icon: Workflow, label: 'Workflows' },
{ to: '/overview', icon: Compass, label: 'Overview' },
{ to: '/tasks', icon: FileText, label: 'Tasks' },
{ to: '/tickets', icon: Ticket, label: 'Tickets' },
{ to: '/results', icon: ListChecks, label: 'Results' },
{ to: '/agents', icon: Bot, label: 'Agents' },
{ to: '/phases', icon: Layers, label: 'Phases' },
{ to: '/memories', icon: Database, label: 'Memories' },
{ to: '/graph', icon: GitBranch, label: 'Graph' },
{ to: '/observability', icon: Monitor, label: 'Observability' },
```

Entry files: `frontend/index.html` mounts `<div id="root">` + `/src/main.tsx` (frontend/index.html:9); `frontend/src/main.tsx` (10 lines) and `frontend/src/index.css` (215 lines) bootstrap styles (frontend/src/main.tsx:1, frontend/src/index.css:1).

## Data layer: API service, contexts, hooks, types
`frontend/src/services/api.ts` (542 lines) creates one axios instance (frontend/src/services/api.ts:29):

```ts
const api = axios.create({
  baseURL: '/api',
  headers: { 'Content-Type': 'application/json' },
});
```

Selected `apiService` methods and signatures (verbatim names):

| Method | Signature |
|---|---|
| `listWorkflowDefinitions` | `() => Promise<WorkflowDefinition[]>` via `GET /workflow-definitions` |
| `listWorkflowExecutions` | `(status = 'all')` via `GET /workflow-executions?status=` |
| `startWorkflowExecution` | `(definitionId, description, workingDirectory?, launchParams?: Record<string,any>)` via `POST /workflow-executions` with `{ definition_id, description, working_directory, launch_params }` |
| `getWorkflowExecution` | `(workflowId) => Promise<WorkflowExecution & { phases: any[] }>` |
| `getDashboardStats` | `(workflowId?)` via `GET /dashboard/stats` |
| `getTasks` | `(skip = 0, limit = 50, status?, workflowId?)` via `GET /tasks?skip&limit&status&workflow_id` |
| `getAgents` | `() => Promise<Agent[]>` via `GET /agents` |
| `getAgentOutput` | `(agentId, lines = 2000)` via `GET /agents/${agentId}/output?lines=` |
| `getMemories` | `(skip = 0, limit = 50, memoryType?, search?)` via `GET /memories` |
| `getGraphData` | `(workflowId?)` via `GET /graph` |
| `getTaskFullDetails` / `getTaskById` | `(taskId)` via `GET /tasks/${taskId}/full-details` and `GET /tasks/${taskId}` |
| `broadcastMessage` | `(message, senderAgentId = 'ui-user')` via `POST /broadcast_message` with `X-Agent-ID` header |
| `sendMessage` | `(message, recipientAgentId, senderAgentId = 'ui-user')` via `POST /send_message` with `{ recipient_agent_id }` |
| `getResults` | `(params: ResultQueryParams = {})` where `ResultQueryParams{ scope?, status?, workflow_id?, agent_id?, search?, date_from?, date_to?, limit?, offset? }`; 404 returns `[]` |
| `getResultContent` / `getResultValidation` / `getExtraFileContent` | `(resultId[, fileIndex])`; 404 returns `null` |

`WebSocketContext.tsx` (159 lines) connects to `ws://localhost:8000/ws`, keeps `isConnected`, `lastMessage: WebSocketMessage | null`, `lastUpdate`, and a `subscribersRef: Map<string, Set<(data:any)=>void>>` with `subscribe(event, callback)` returning an unsubscribe function; incoming `JSON.parse(event.data)` dispatches by `data.type` (frontend/src/context/WebSocketContext.tsx:60). `useSocket.ts` (7 lines) is a thin accessor used by the `Phases` page (frontend/src/hooks/useSocket.ts:1, frontend/src/pages/Phases.tsx:81).

`WorkflowContext.tsx` (127 lines) persists `selectedExecutionId` in `localStorage` key `selectedWorkflowExecutionId`, auto-selects the `active` execution, and exposes `selectedExecution`, `executions`, `definitions`, `selectExecution(id, disableAutoSelect?)` (frontend/src/context/WorkflowContext.tsx:20).

Other hooks: `useDebounce.ts` (18 lines), `useLayoutPersistence.ts` (206 lines), `useMultiAgentOutput.ts` (274 lines), `useRealTimeAgentOutput.ts` (149 lines), `useTaskRuntime.ts` (96 lines) (frontend/src/hooks/useDebounce.ts:1, frontend/src/hooks/useLayoutPersistence.ts:1, frontend/src/hooks/useMultiAgentOutput.ts:1, frontend/src/hooks/useTaskRuntime.ts:1).

Core types (verbatim, `frontend/src/types/index.ts`, 486 lines):

```ts
export interface Agent {
  id: string;
  status: 'idle' | 'working' | 'stuck' | 'terminated';
  cli_type: string;
  current_task_id: string | null;
  tmux_session_name: string | null;
  health_check_failures: number;
  created_at: string;
  last_activity: string | null;
}
export interface Task {
  id: string; description: string; done_definition: string;
  status: 'pending' | 'queued' | 'blocked' | 'assigned' | 'in_progress' | 'done' | 'failed' | 'duplicated';
  priority: 'low' | 'medium' | 'high';
  phase_id?: string | null; phase_name?: string | null;
  phase_order?: number | null; workflow_id?: string | null;
  ticket_id?: string | null;
}
export interface WebSocketMessage {
  type: 'task_created' | 'task_completed' | 'agent_created' | 'agent_status_changed'
    | 'memory_added' | 'stats_update' | 'guardian_analysis' | 'conductor_analysis'
    | 'steering_intervention' | 'duplicate_detected' | 'results_reported'
    | 'result_validation_completed' | 'ticket_created' | 'ticket_updated'
    | 'status_changed' | 'comment_added' | 'commit_linked' | 'ticket_resolved';
  [key: string]: any;
}
```

Also present: `Memory`, `DashboardStats`, `ActivityLog`, `GraphNode{ id, type: 'agent'|'task', label, data }`, `GraphEdge{ id, source, target, label, type: 'created'|'assigned'|'subtask' }`, `PhaseInfo`, `GraphData{ nodes, edges, phases: Record<string,PhaseInfo>, timestamp }`, result types (`ResultScope`, `ResultSummary`, `ResultValidationDetail`, `ResultContentResponse`, `ExtraFileContentResponse`), `TaskFullDetails` with nested `phase_info/agent_info/parent_task/child_tasks` (frontend/src/types/index.ts:60, frontend/src/types/index.ts:100, frontend/src/types/index.ts:170).

## Pages
Eleven pages under `frontend/src/pages/`; `Phases.tsx` (605 lines) is fully visible, others partially truncated (see truncation note):

- `Phases.tsx`: defines local `Phase{ id, order, name, description, active_agents, total_tasks, completed_tasks, active_tasks, pending_tasks, cli_config? }`, `WorkflowInfo{ id, name, status, total_phases, phases }`, `PhaseActivity{ type: 'cross_phase_task'|'task_completed'|'agent_started'|'agent_stopped', timestamp, from_phase?, to_phase?, agent_id?, task_id?, description }`; queries `['workflow-execution', selectedExecutionId]` with `refetchInterval: 5000`, listens for `phase_activity` (keep last 50) and `phase_update -> refetch()`, colors via `rgba(59,130,246,opacity)`, navigates with `navigate('/tasks?phase=${phaseId}')` (frontend/src/pages/Phases.tsx:20, frontend/src/pages/Phases.tsx:55, frontend/src/pages/Phases.tsx:100).
- `Dashboard.tsx` (342 lines), `Overview.tsx` (277 lines) with cards `ConductorSummaryCard` (271 lines), `PhaseDistributionCard` (192 lines), `SteeringEventsCard` (160 lines), `SystemHealthCard` (137 lines), `SystemMetricsGraphs` (270 lines), `TrajectoryTimeline` (190 lines) (frontend/src/pages/Dashboard.tsx:1, frontend/src/pages/Overview.tsx:1).
- `Tasks.tsx` (467 lines) with `TaskFilterBar` (566 lines), `TaskTreeStats` (194 lines), `QueueSection` (357 lines: `getQueueStatus`, `bumpTaskPriority(taskId)`, `cancelQueuedTask(taskId)`, `terminateAgent(agentId)`), `BlockedTasksView` (frontend/src/pages/Tasks.tsx:1, frontend/src/components/QueueSection.tsx:30).
- `Agents.tsx` (434 lines) with `AdvancedFilterBar`, `AgentDetailModal`, `ClickableAgentCard`, `RealTimeAgentOutput` (frontend/src/pages/Agents.tsx:1).
- `Graph.tsx` (567 lines) renders `reactflow@11`/`react-flow-renderer@10` graphs positioned by `dagre@0.8.5` (deps) (frontend/src/pages/Graph.tsx:1, frontend/package.json:8).
- `Tickets.tsx` (206 lines) hosts the tickets module (below) (frontend/src/pages/Tickets.tsx:1).
- `Memories.tsx` (391 lines), `Results.tsx` (1280 lines, result query/validation views), `WorkflowExecutions.tsx` (457 lines) with `ExecutionSelector` (147 lines) and `LaunchWorkflowModal` (496 lines: `listWorkflowDefinitions` + `startWorkflowExecution(definitionId, description, workingDirectory?, launchParams?)`), `Observability.tsx` (452 lines) with grid/sidebar/panel/controls components (frontend/src/pages/Memories.tsx:1, frontend/src/pages/Results.tsx:1, frontend/src/components/LaunchWorkflowModal.tsx:10).
- `PHASE_VISUALIZATION_PRD.md` (584 lines) is the design spec only: `/phases` overview page, `PhaseBadge`/`PhaseActivity` components, Tasks phase filter + group-by-phase, Graph swimlanes with dashed cross-phase edges, Dashboard phase-progress widget, and `GET /api/workflow`, `GET /api/phases` shapes — only the visible excerpt is citable (frontend/PHASE_VISUALIZATION_PRD.md:9).

## Reusable components
Task/agent display and interaction (`frontend/src/components/`):

```tsx
// PhaseBadge.tsx (37 lines) — verbatim logic
export function PhaseBadge({ phaseOrder, phaseName, totalPhases = 3, className }: PhaseBadgeProps) {
  const getPhaseIntensity = () => {
    const opacity = 0.3 + (0.7 * ((phaseOrder - 1) / Math.max(totalPhases - 1, 1)));
    return `rgba(59, 130, 246, ${opacity})`;
  };
// renders P{phaseOrder} + phaseName, title=`Phase ${phaseOrder}: ${phaseName}`
```

- `StatusBadge.tsx` (100 lines): `StatusBadge({ status, size = 'md' })` with `sizeClasses{ sm, md, lg }`; green for `done/completed/healthy/validated/verified`, blue for `in_progress/working/assigned/running`, yellow for `pending/idle/pending_validation/unverified`, red for `failed/error/terminated/rejected/disputed` plus `blocked` (red with border), `duplicated` purple, `queued` cyan, `stuck/warning/attention` orange; renders `status.replace(/_/g,' ')` (frontend/src/components/StatusBadge.tsx:9).
- `AdvancedFilterBar.tsx` (261 lines): `FilterOptions{ status: string[]; activityThreshold: number | null; searchPattern: string; hideIdle: boolean }`, props `{ onFilterChange, agentCount: { total, filtered } }`; status options `working/idle/stuck/terminated`, activity options `1/5/15/30/60` minutes, regex input with quick patterns `ERROR`, `WARN|WARNING`, `SUCCESS|COMPLETE` (frontend/src/components/AdvancedFilterBar.tsx:5).
- `AgentDetailModal.tsx` (323 lines): props `{ agentId: string | null; onClose; onNavigateToTask?; onViewOutput? }`; `useQuery(['agent', agentId], refetchInterval: 3000)`; sections `task/details/message`; `sendMessage('main-session-agent', agent.id, messageText)`; status colors working-green/stuck-red/idle-gray/terminated-gray (frontend/src/components/AgentDetailModal.tsx:10).
- `ClickableAgentCard` (172 lines) / `ClickableTaskCard` (158 lines) wrap `getAgents()` / `getTaskFullDetails(taskId)` lookups; `TaskBreadcrumb({ currentTaskId, onNavigateToTask })` walks parents via `getTaskFullDetails`; `TaskDetailModal` (1297 lines) shows full details + guardian/steering queries (frontend/src/components/ClickableTaskCard.tsx:1, frontend/src/components/TaskBreadcrumb.tsx:1).
- Messaging: `BroadcastMessageDialog({ open, onClose, activeAgentCount })` calls `broadcastMessage(message)`; `SendMessageDialog` calls `sendMessage(message, agent.id)`; `RealTimeAgentOutput` streams `getAgentOutput(agentId, lines)` (frontend/src/components/BroadcastMessageDialog.tsx:6, frontend/src/components/SendMessageDialog.tsx:1).
- Queue: `QueueSection` + `QueueStatusWidget` (`getQueueStatus(selectedExecutionId)`, 5s polling in `BlockedTasksView`) and `BlockedTasksView` collapsible red panel with `BlockedTaskCard` (120-char truncation + more/less) and `BlockerTicketRow` (frontend/src/components/BlockedTasksView.tsx:25, frontend/src/components/QueueStatusWidget.tsx:1).
- Observability: `ObservabilityControls` (175 lines), `ObservabilityGridLayout` (129 lines), `ObservabilityPanel` (359 lines), `ObservabilitySidebar` (290 lines), `PanelSearch` (183 lines), `LayoutManager` (341 lines), `CustomLayoutDialog` (248 lines), plus `frontend/src/styles/observability-grid.css` (98 lines) (frontend/src/components/ObservabilityPanel.tsx:1, frontend/src/styles/observability-grid.css:1).
- Trajectory: `trajectory/AlignmentGraph.tsx` (133 lines) (frontend/src/components/trajectory/AlignmentGraph.tsx:1).

## Tickets / Kanban module
`frontend/src/components/tickets/` (8 files):

- `KanbanBoard.tsx` (386 lines): `KanbanBoard({ workflowId: string; onNavigateToSearchTab? })`; queries `['ticketStats', workflowId]` (`getTicketStats`) and `['tickets', workflowId]` (`getTickets({ workflow_id })`, `refetchInterval: 10000`); `changeStatusMutation({ ticketId, newStatus })`; subscribes `ticket_approved/ticket_rejected/ticket_deleted` to invalidate `['tickets']`, `['ticketStats']`, `['pendingReviewCount']`; local filters `searchQuery`, `selectedType/Priority/Agent`, drag state `draggedTicketId`, `selectedTicketId` (frontend/src/components/tickets/KanbanBoard.tsx:16).
- `TicketCard.tsx` (193 lines), `TicketDetailModal.tsx` (931 lines), `TicketGraph.tsx` (306 lines) + `TicketGraphNode.tsx` (88 lines), `TicketSearch.tsx` (403 lines), `TicketStats.tsx` (310 lines), `GitDiffModal.tsx` (206 lines), `TicketApprovalUI.tsx` (170 lines), `PendingReviewIndicator.tsx` (65 lines) (frontend/src/components/tickets/TicketCard.tsx:1, frontend/src/components/tickets/TicketGraph.tsx:1).

## UI primitives, styling, build config
`frontend/src/components/ui/` (shadcn-style, `@radix-ui/react-dialog`, `@radix-ui/react-progress`): `alert.tsx` (58 lines), `badge.tsx` (35 lines), `button.tsx` (51 lines, `class-variance-authority`), `card.tsx` (78 lines), `dialog.tsx` (119 lines), `progress.tsx` (25 lines), `scroll-area.tsx` (34 lines), `tooltip.tsx` (89 lines); `lib/utils.ts` (7 lines) exports `cn()` (`clsx` + `tailwind-merge`) (frontend/src/components/ui/button.tsx:1, frontend/src/lib/utils.ts:1).

Dependencies of note (`frontend/package.json`, v `0.1.0`, private): `react@18`, `react-router-dom@6`, `@tanstack/react-query@5`, `axios`, `reactflow@11` + `react-flow-renderer@10` + `dagre`, `recharts@3`, `react-grid-layout`, `framer-motion@10`, `react-hot-toast`, `react-markdown@9` + `remark-gfm` + `rehype-highlight` + `highlight.js`, `lucide-react`, `date-fns@2`, `clsx`, `tailwind-merge`; dev: `vite@5`, `@vitejs/plugin-react@4`, `tailwindcss@3`, `typescript@5`; scripts `{ dev: vite, build: tsc && vite build, preview: vite preview, type-check: tsc --noEmit }` (frontend/package.json:5, frontend/package.json:30).

| Config file | Key settings |
|---|---|
| `frontend/vite.config.ts` (26 lines) | `resolve.alias.@ -> ./src`; `server.port: 5173`; proxy `/api -> http://localhost:8000`, `/ws -> ws://localhost:8000 (ws: true)` |
| `frontend/tailwind.config.js` (34 lines) | `darkMode: 'class'`; `content: ./index.html, ./src/**/*.{js,ts,jsx,tsx}`; `theme.extend.colors{ primary #3B82F6, success #10B981, warning #F59E0B, error #EF4444 }`; animations `pulse-slow/fade-in/slide-in` |
| `frontend/tsconfig.json` (25 lines) | `target ES2020`, `jsx: react-jsx`, `strict: true`, `baseUrl .`, `paths @/*: src/*` |
| `frontend/postcss.config.js` (7 lines) | `plugins: { tailwindcss: {}, autoprefixer: {} }` |

Truncation note: the chunk cuts bodies mid-file, so only the visible excerpts above are claimed — cut files include `PHASE_VISUALIZATION_PRD.md`, `AgentDetailModal.tsx`, `LaunchWorkflowModal.tsx`, `LayoutManager.tsx`, `ObservabilityPanel.tsx`, `QueueSection.tsx`, `RealTimeAgentOutput.tsx`, `TaskDetailModal.tsx`, `TaskFilterBar.tsx`, `TaskTreeStats.tsx`, `KanbanBoard.tsx` (tail), `TicketDetailModal.tsx`, `TicketSearch.tsx`, `Agents.tsx`, `Graph.tsx`, `Memories.tsx`, `Observability.tsx`, `Phases.tsx` (tail), `Results.tsx`, `Tasks.tsx`, `Tickets.tsx`, `WorkflowExecutions.tsx`, `services/api.ts` (tail), and `index.css`.

**Covers:** `frontend/PHASE_VISUALIZATION_PRD.md`, `frontend/index.html`, `frontend/package.json`, `frontend/postcss.config.js`, `frontend/tailwind.config.js`, `frontend/tsconfig.json`, `frontend/tsconfig.node.json`, `frontend/vite.config.ts`, `frontend/src/App.tsx`, `frontend/src/main.tsx`, `frontend/src/index.css`, `frontend/src/lib/utils.ts`, `frontend/src/types/index.ts`, `frontend/src/services/api.ts`, `frontend/src/context/WebSocketContext.tsx`, `frontend/src/context/WorkflowContext.tsx`, `frontend/src/hooks/`, `frontend/src/components/`, `frontend/src/components/overview/`, `frontend/src/components/tickets/`, `frontend/src/components/trajectory/`, `frontend/src/components/ui/`, `frontend/src/pages/`, `frontend/src/styles/observability-grid.css`
