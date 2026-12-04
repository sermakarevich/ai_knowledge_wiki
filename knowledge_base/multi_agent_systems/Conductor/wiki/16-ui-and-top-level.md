[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# UI + UI-Next + Workflow-Event-Listener + Top-Level Files
**In one sentence:** This macro-component provides the two web frontends (legacy CRA `ui/` and Vite `ui-next/` that talk to the Conductor Server API), the server-side workflow-status listener fan-out (archive / queue / Kafka / webhook / composite), and the repo top-level build, launch, and agent-governance files.
## Key points
- Legacy `ui/` is a `create-react-app` SPA (`client@3.8.0`, React 18, `react-scripts start/build`, served on port 5000) that operates directly against the Server API with no Express backend (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:67-83, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:3557-3623).
- Legacy `ui/src/App.jsx` routes executions, definitions, scheduler, task queues, workbench, and kitchensink demos, with `REACT_APP_ENABLE_ERRORS_INSPECTOR=true` swapping `/` to `ErrorsInspector` and `REACT_APP_MONACO_EDITOR_USING_CDN=false` rebasing Monaco to `getBasename()+"monaco-editor/min/vs"` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:3849-3856, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:3921-3983, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:3990-3993).
- Legacy API access is centralized in `plugins/fetch.js` (`useFetchContext`/`fetchWithContext(path,context,fetchParams,isJsonResponse)`) prefixing `basename+"api/"+path`, plus `setupProxy.js` proxying `/api` to `WF_SERVER||http://localhost:8080` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:18326-18380, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:18901-18917).
- `ui-next/` is the Vite + pnpm 10 + Node 18 successor shipping as both standalone app (`pnpm dev` on `:1234`, `VITE_WF_SERVER`) and npm library (`build:lib`, deep imports), with runtime flags in `public/context.js` (`window.conductor`/`window.authConfig`) and route constants in `utils/constants/route.ts` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:20536-20579, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:175178-175361).
- `workflow-event-listener` publishes lifecycle events via four selectable types (`archive`, `queue_publisher`, `kafka`, `composite`) plus webhook `workflow_publisher`, created/validated by `WorkflowStatusListenerFactory` (requires `bootstrap.servers`, a success/failure queue, a webhook URL) (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:181944-181949, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:182231-182303, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:183305-183353).
- Top-level files pin the build (`dependencies.gradle` versions, `settings.gradle` modules), ship servers (`build_ui.sh` yarn → `server/.../static`, `build_ui_next.sh` pnpm → `server/.../static`, `conductor_server.sh/.bat/.ps1` JDK 21 + S3 JAR download), and govern agents (`AGENTS.md`/`CLAUDE.md`: source-derived docs, verify routes in `rest/.../controllers/`) (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:185554-185589, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:185849-185932, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:185591-185651).
- Truncated in chunk (contents not fully visible, not guessed): `ui/e2e/fixtures/dynamicFork.json`, `ui/src/components/diagram/WorkflowGraph.jsx`, `ui/src/pages/errors/ErrorsInspector.jsx`, `ui/src/pages/kitchensink/sampleMovieData.js`, many `ui-next/src/...` flow/agent/definition/execution pages, `ui-next/src/testData/diagramTests.js`, `ui-next/src/types/Schemas.ts`, `ui-next/src/utils/query.ts` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:2542, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:6858, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:11283, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:17477, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:166788, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:170896, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:180015).
---
## UI (legacy CRA frontend)
192 source files; `create-react-app` SPA (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:3-5).
```
PORT=5000
```
(16-ui-and-ui-next-and-workflow-event-listener-and-t.md:6-10)

Dev proxy and API prefix (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:18901-18917, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:18339-18350):
```
const target = process.env.WF_SERVER || "http://localhost:8080";
module.exports = function (app) {
  app.use("/api", createProxyMiddleware({ target: target, changeOrigin: true }));
};
```
```
export function fetchWithContext(path, context, fetchParams, isJsonResponse = true) {
  const basename = getBasename();
  const newPath = basename + `api/${path}`;
  const cleanPath = cleanDuplicateSlash(newPath);
  return fetch(cleanPath, newParams) ...
}
export function cleanDuplicateSlash(path) {
  return path.replace(/(:\/\/)\/*|(\/)+/g, "$1$2");
}
```
Customization hooks live in `/plugins`: `AppBarModules.jsx`, `AppLogo.jsx`, `env.js`, `fetch.js` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:116-124). `env.js` is a stub (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:18315-18324):
```
export function useEnv() {
  return { stack: "default", defaultStack: "default" };
}
```

Routes in `App.jsx` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:3921-3983):
```
<Route exact path="/" />            // ErrorsInspector if flag else WorkflowSearch
<Route exact path="/executions" />  // WorkflowSearch
<Route exact path="/search/tasks" />
<Route path="/execution/:id/:taskId?" />
<Route exact path="/workflowDefs" /> <Route exact path="/workflowDef/:name?/:version?" />
<Route exact path="/taskDefs" />     <Route exact path="/taskDef/:name?" />
<Route exact path="/eventHandlerDefs" /> <Route exact path="/eventHandlerDef/:event?/:name?" />
<Route exact path="/schedulerDefs" /> <Route exact path="/schedulerDef/:name?" />
<Route exact path="/schedulerExecs" /> <Route exact path="/taskQueue/:name?" />
<Route exact path="/workbench" /> <Route exact path="/kitchen..." />
<CustomRoutes />
```

Data hooks wrap `useAction(path, method)` / `fetchWithContext` via `react-query` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:7947-8005, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:8017-8041):
```
useRestartAction -> post /workflow/{id}/restart
useRestartLatestAction -> post /workflow/{id}/restart?useLatestDefinitions=true
useRetryAction -> post /workflow/{id}/retry?resumeSubworkflowTasks=false
useResumeAction -> put /workflow/{id}/resume
usePauseAction -> put /workflow/{id}/pause
useBulkPauseAction -> put /workflow/bulk/pause
useBulkTerminateAction -> post /workflow/bulk/terminate
useBulkDeleteAction -> delete /workflow/bulk/remove + ?archiveWorkflow=
```
New-entity templates in `src/schema/` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:18388-18446, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:18453-18482):
```
NEW_EVENT_HANDLER_TEMPLATE = { name, event: "event_type:event_location", condition, actions }
NEW_SCHEDULER_TEMPLATE = { name:"", cronExpression:"0 */5 * * * *", zoneId:"UTC", paused:false, startWorkflowRequest:{name,version:1,input:{}} }
NEW_TASK_TEMPLATE = { retryCount:3, timeoutSeconds:3600, timeoutPolicy:"TIME_OUT_WF", retryLogic:"FIXED", retryDelaySeconds:60, responseTimeoutSeconds:600, ... }
NEW_WORKFLOW_TEMPLATE = { version:1, schemaVersion:2, restartable:true, workflowStatusListenerEnabled:false, timeoutPolicy:"ALERT_ONLY", timeoutSeconds:0, tasks:[{type:"HTTP", ...}] }
```

## UI-Next (Vite successor + library)
Defaults and scripts (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:20435-20450, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:20581-20604):

| Setting | Value |
|---|---|
| `VITE_WF_SERVER` | `http://localhost:8080` |
| dev URL | `http://localhost:1234` (`pnpm dev`) |
| runtime config | `public/context.js` → `window.conductor`, `window.authConfig` |
| `pnpm build` / `build:lib` / `build:all` | standalone app / npm library / both → `dist/` |
| tests | Vitest `*.test.{ts,tsx}` (`pnpm test`); Playwright mocked-backend e2e; `e2e/integration/` live-backend suite |

Library mode preserves `src/` structure for deep imports (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:17712-17725):
```
if (mode === "lib") { ... /\.tsx?$/ ... !file.includes(".test.") ... // deep imports e.g. "conductor-ui/pages/definition/..."
```
CSP/build plugins: `vite-plugin-csp-nonce.ts` adds `nonce="tpsHAxwU5x0csoIuLNs2vg=="` to script tags; `contextJsHashPlugin` rewrites `/context.js?v=<8-hex>` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:181646-181705).

Route constants (`utils/constants/route.ts`) (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:175178-175361):
```
GET_STARTED_URL="/get-started"  HUB_URL="/hub"
WORKFLOW_DEFINITION_URL={BASE:"/workflowDef",NAME_VERSION:"/workflowDef/:name/:version?",NEW:"/newWorkflowDef"}
AGENT_DEFINITION_URL={BASE:"/agents",NEW:"/agents/new",NAME_VERSION:"/agents/:name/:version?"}
WORKFLOW_EXECUTION_URL={BASE:"/execution",WF_ID_TASK_ID:"/execution/:id/:taskId?"}
HUMAN_TASK_URL={LIST:"/human/tasks",TASK_ID:"/human/task/:taskId?",TASK_INBOX:"/human/task-inbox"}
EVENT_HANDLERS_URL={BASE:"/eventHandlerDef",NEW:"/newEventHandlerDef"}
SCHEDULER_EXECUTION_URL="/schedulerExecs"  RUN_WORKFLOW_URL="/runWorkflow"  RUN_AGENT_URL="/runAgent"
```

## Workflow-event-listener
Purposes: archive terminal workflows off primary DAO to index store; publish `WorkflowSummary` to a Conductor queue; publish lifecycle events to Kafka (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:181944-181949).

| `conductor.workflow-status-listener.type` | Properties |
|---|---|
| `archive` | `...archival.ttlDuration=0` (non-zero → delayed removal), `...archival.delayQueueWorkerThreadCount=5` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:181965-181976) |
| `queue_publisher` | `...queue-publisher.successQueue=_callbackSuccessQueue`, `...failureQueue=_callbackFailureQueue`, `...finalizeQueue=_callbackFinalizeQueue` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:181982-181993) |
| `kafka` | `...kafka.producer[bootstrap.servers]=kafka:29092`, `...kafka.default-topic=workflow-status-events`, per-event `...kafka.event-topics.<completed\|terminated\|started>=...` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:182011-182056) |
| `composite` | `...composite.types=kafka,workflow_publisher,queue_publisher` + each listener's own namespace; supported: `kafka, queue_publisher, workflow_publisher, archive` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:182064-182093) |

Kafka publisher adds `STARTED, RERAN, RETRIED, PAUSED, RESUMED, RESTARTED` beyond `COMPLETED/TERMINATED/FINALIZED` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:181995-182008). Factory dispatch with validation (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:182231-182303):
```
createKafkaListener(properties)            // throws if producer/bootstrap.servers missing
createQueuePublisherListener(properties)   // throws if successQueue and failureQueue both blank
createWorkflowPublisherListener(properties, subscribedWorkflowStatuses) // throws if notification url blank
createArchiveListener(properties)          // ttl>0 -> ArchivingWithTTLWorkflowStatusListener; S3 type -> ArchivingWorkflowToS3; else ArchivingWorkflowStatusListener
```

## Top-level files
UI packaging (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:185554-185589):
```
# build_ui.sh:      cd ui; REACT_APP_ENABLE_ERRORS_INSPECTOR=true; REACT_APP_MONACO_EDITOR_USING_CDN=true; yarn install; yarn build; cp -r ui/build/ server/src/main/resources/static
# build_ui_next.sh: cd ui-next; pnpm install; pnpm build; cp -r ui-next/dist/. server/src/main/resources/static/
```
Server launchers require JDK 21, default port `8080`, `CONDUCTOR_VERSION=latest`, JAR from `https://conductor-server.s3.us-east-2.amazonaws.com/conductor-server-<VERSION>.jar`, honoring `CONDUCTOR_PORT`/`CONDUCTOR_HOME` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:185654-185932):
```
conductor_server.sh [PORT] [VERSION]  -> java -jar $JAR_PATH --server.port=$SERVER_PORT
conductor_server.bat [PORT] [VERSION] -> java -jar "%JAR_PATH%" --server.port=%SERVER_PORT%
conductor_server.ps1 -Port ... -Version ...
```
Agent governance: `CLAUDE.md` mandates source-derived docs (open `rest/.../controllers/`, copy `@PostMapping` path literally, e.g. `WorkflowResource.executeWorkflow()` at `@PostMapping("execute/{name}/{version}")`; CLI flags from `conductor-cli/cmd/*.go`; mark unverified with `<!-- TODO: verify against live server -->`); `AGENTS.md` holds code style/testing/pinning/PR rules (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:185591-185651, 16-ui-and-ui-next-and-workflow-event-listener-and-t.md:185400-185554). `dependencies.gradle` pins `revProtoBuf=3.25.5` (GraalVM polyglot conflict #964), `revGraalVM=25.0.2` (all artifacts same version), `revAmqpClient=5.35.0`, `revMicrometer=1.15.12` (16-ui-and-ui-next-and-workflow-event-listener-and-t.md:185972-186034).

**Covers:** `ui/` (CRA app, e2e fixtures/specs, components, data hooks, pages, plugins, schemas, theme, utils), `ui-next/` (Vite app+lib, e2e, routes, flags, utils, types, plugins, theme), `workflow-event-listener/` (factory, archive/S3/TTL, composite, conductor-queue, kafka, statuschange/webhook publishers), top-level `build_ui.sh`, `build_ui_next.sh`, `conductor_server.sh/.bat/.ps1`, `dependencies.gradle`, `AGENTS.md`, `CLAUDE.md`, `settings.gradle`, `mkdocs.yml` and sibling root files
