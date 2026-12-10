> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Telemetry
**In one sentence:** The telemetry component is Burr's React + Vite tracking UI under `telemetry/ui/` that visualizes tracked application runs (projects, apps, steps, state machine, annotations, token costs) against the Burr tracking-server REST API.
## Key points
- The UI is a React 18 + Vite single-page app mounted on `BrowserRouter` with `basename={window.__BURR_BASE_PATH__ || ''}`, so it works standalone or served as a sub-app asset by the backend (`telemetry/ui/src/App.tsx:667`).
- Top-level routes expose the project → app-list → app-view hierarchy plus annotations, admin, and live demos: `/projects`, `/project/:projectId`, `/project/:projectId/:partitionKey`, `/project/:projectId/:partitionKey/:appId`, `/annotations/:projectId/`, `/admin`, `/demos/*` (`telemetry/ui/src/App.tsx:670-682`).
- All server access goes through the generated `DefaultService` client (`telemetry/ui/src/api/services/DefaultService.ts:2828`), which calls `request(OpenAPI, ...)` (`telemetry/ui/src/api/core/request.ts:1362-1365`) against endpoints such as `/api/v0/projects`, `/api/v0/{project_id}/{partition_key}/apps`, `/api/v0/{project_id}/{app_id}/{partition_key}/{sequence_id}/annotations`, `/api/v0/ready`, `/api/v0/version`, and `/api/v0/indexing_jobs` (`telemetry/ui/src/api/services/DefaultService.ts:2890-3252`).
- Request plumbing prefixes every call with the injected sub-app base path (`const basePath = ... window.__BURR_BASE_PATH__ || ''`, `BASE: basePath`, `VERSION: '0.1.0'`) (`telemetry/ui/src/api/core/OpenAPI.ts:1017-1021`) and maps status codes 400/401/403/404/500/502/503 to `ApiError` (`telemetry/ui/src/api/core/request.ts:1319-1333`).
- The `AppView` page polls `getApplicationLogs...` and `getAnnotations...` via `react-query` with `REFRESH_INTERVAL = 500` ms and renders graph/data/state-machine/steps/annotations tabs (`telemetry/ui/src/components/routes/app/AppView.tsx:7155-7498`).
- Execution tracing is rendered as a dagre-laid-out `reactflow` graph with smart edges (`new dagre.graphlib.Graph()`, `dagre.layout(dagreGraph)`, `getSmartEdge(...)`, `ReactFlow`) (`telemetry/ui/src/components/routes/app/GraphView.tsx:7844-8236`), alongside a step table (`ApplicationTable` in `StepList.tsx:8814`), a state view (`AppStateView` + `ActionView`) (`telemetry/ui/src/components/routes/app/StateMachine.tsx:8665`, `telemetry/ui/src/components/routes/app/ActionView.tsx:6710`), and an annotations editor keyed by `span_id`/`step_sequence_id` with `STATE_FIELD` vs `ATTRIBUTE` data pointers (`telemetry/ui/src/components/routes/app/AnnotationsView.tsx:6791`, `telemetry/ui/src/api/models/AnnotationDataPointer.ts:1572-1582`).
- Cost/insight views aggregate `gen_ai.usage.prompt_tokens` / `gen_ai.usage.completion_tokens` attributes against a per-model price table (`input_cost_per_token`, `output_cost_per_token`) generated from LiteLLM data (`telemetry/ui/src/components/routes/app/InsightsView.tsx:8236-8565`, `telemetry/ui/scripts/token_costs.py:492-513`, `telemetry/ui/src/components/common/modelCost.tsx:4302`).
---
## App shell and routing
Routes and dual-mode comment, verbatim (`telemetry/ui/src/App.tsx:608-691`):
```tsx
<Router basename={window.__BURR_BASE_PATH__ || ''}>
  <AppContainer>
    <Routes>
      <Route path="/" element={<Navigate to="/projects" />} />
      <Route path="/projects" element={<ProjectList />} />
      <Route path="/project/:projectId" element={<AppList />} />
      <Route path="/project/:projectId/:partitionKey" element={<AppList />} />
      <Route path="/project/:projectId/:partitionKey/:appId" element={<AppViewContainer />} />
      <Route path="/annotations/:projectId/" element={<AnnotationsViewContainer />} />
      <Route path="/demos/counter" element={<Counter />} />
      <Route path="/demos/chatbot" element={<ChatbotWithTelemetry />} />
      <Route path="/demos/streaming-chatbot" element={<StreamingChatbotWithTelemetry />} />
      <Route path="/demos/email-assistant" element={<EmailAssistantWithTelemetry />} />
      <Route path="/demos/deep-researcher" element={<DeepResearcherWithTelemetry />} />
      <Route path="/admin" element={<AdminView />} />
      <Route path="*" element={<Navigate to="/projects" />} />
    </Routes>
  </AppContainer>
</Router>
```
Shell pieces: `AppContainer` fetches `getAppSpecApiV0MetadataAppSpecGet()` and renders nav + breadcrumb (`telemetry/ui/src/components/nav/appcontainer.tsx:5695`, `telemetry/ui/src/components/nav/breadcrumb.tsx:6008`); entry point mounts `<App />` under `StrictMode` (`telemetry/ui/src/index.tsx:10723-10758`); `index.html` boots `/src/index.tsx` into `#root` (`telemetry/ui/index.html:229-268`); theme is initialized at the root via `useTheme()` (`telemetry/ui/src/App.tsx:661-664`, `telemetry/ui/src/hooks/useTheme.ts:10552`).

## Generated API client (`src/api/`)
Regeneration command, verbatim (`telemetry/ui/scripts/client-gen.sh:466-469`):
```sh
npx openapi-typescript-codegen --input http://localhost:7241/openapi.json --output ./src/api
```
`src/api/index.ts:1397` re-exports `ApiError`, `CancelablePromise`/`CancelError`, `OpenAPI`, all `*Model` types, and `DefaultService`. Key endpoint → method mapping (all in `telemetry/ui/src/api/services/DefaultService.ts:2828-3252`):

| Method | Path |
|---|---|
| `isReadyReadyGet` | `GET /ready` |
| `getAppSpecApiV0MetadataAppSpecGet` | `GET /api/v0/metadata/app_spec` |
| `getProjectsApiV0ProjectsGet` | `GET /api/v0/projects` |
| `getAppsApiV0ProjectIdPartitionKeyAppsGet(projectId, partitionKey, limit=100, offset?)` | `GET /api/v0/{project_id}/{partition_key}/apps` |
| `getApplicationLogsApiV0ProjectIdAppIdPartitionKeyAppsGet(projectId, appId, partitionKey)` | `GET /api/v0/{project_id}/{app_id}/{partition_key}/apps` |
| `createAnnotation...(projectId, appId, partitionKey, sequenceId, requestBody: AnnotationCreate)` | `POST /api/v0/{project_id}/{app_id}/{partition_key}/{sequence_id}/annotations` |
| `updateAnnotationApiV0ProjectIdAnnotationIdUpdateAnnotationsPut` | `PUT /api/v0/{project_id}/{annotation_id}/update_annotations` |
| `getAnnotationsApiV0ProjectIdAnnotationsGet` | `GET /api/v0/{project_id}/annotations` |
| `getIndexingJobsApiV0IndexingJobsGet` | `GET /api/v0/indexing_jobs` |
| `readyApiV0ReadyGet` / `versionApiV0VersionGet` | `GET /api/v0/ready`, `GET /api/v0/version` |
| chatbot/email-assistant demo calls | `POST/GET /api/v0/chatbot/...`, `POST /api/v0/email_assistant/...` |

Core request types, verbatim excerpts:
```ts
// telemetry/ui/src/api/core/ApiRequestOptions.ts:742-781
export type ApiRequestOptions = {
  readonly method: 'GET' | 'PUT' | 'POST' | 'DELETE' | 'OPTIONS' | 'HEAD' | 'PATCH';
  readonly url: string;
  readonly path?: Record<string, any>;
  ...
  readonly query?: Record<string, any>;
  readonly body?: any;
  ...
};
// telemetry/ui/src/api/core/OpenAPI.ts:1017-1021
const basePath = typeof window !== 'undefined' ? window.__BURR_BASE_PATH__ || '' : '';
export const OpenAPI: OpenAPIConfig = { BASE: basePath, VERSION: '0.1.0', ... };
```
Data shapes (generated Pydantic mirrors): `ActionModel { type?, name, reads: string[], writes: string[], code, inputs?, optional_inputs? }` (`telemetry/ui/src/api/models/ActionModel.ts:1497-1505`); `AnnotationCreate { span_id: string | null, step_name, tags: string[], observations: AnnotationObservation[] }` (`telemetry/ui/src/api/models/AnnotationCreate.ts:1538-1543`); `AnnotationDataPointer { type: STATE_FIELD | ATTRIBUTE, field_name, span_id }` (`telemetry/ui/src/api/models/AnnotationDataPointer.ts:1572-1582`); plus `Step` (`telemetry/ui/src/api/models/Step.ts:2713`), `Span` (`telemetry/ui/src/api/models/Span.ts:2675`), `ApplicationLogs` (`telemetry/ui/src/api/models/ApplicationLogs.ts:1702`), `ApplicationModel` (`telemetry/ui/src/api/models/ApplicationModel.ts:1745`), `ApplicationPage` (`telemetry/ui/src/api/models/ApplicationPage.ts:1784`).

## Run views (routes)
- `ProjectList` (`telemetry/ui/src/components/routes/ProjectList.tsx:6575`) lists projects from `GET /api/v0/projects`; `AppList` (`telemetry/ui/src/components/routes/AppList.tsx:6221`) pages apps via `getApps...(projectId, partitionKey, limit, offset)`; `AdminView` (`telemetry/ui/src/components/routes/AdminView.tsx:6103-6221`) lists `getIndexingJobs...`.
- `AppViewContainer`/`AppView` (`telemetry/ui/src/components/routes/app/AppView.tsx:7155-7498`): two-column application page with `export const REFRESH_INTERVAL = 500;`, `AppContext` highlight state (`setTab: (tab: string) => void`), `useQuery` polling of application logs + annotations, and `createAnnotation`/`updateAnnotation` mutations; supports `orientation`, `defaultAutoRefresh`, `enableFullScreenStepView`, `enableMinimizedStepView`, `allowAnnotations`, `restrictTabs` props.
- `GraphView` (`telemetry/ui/src/components/routes/app/GraphView.tsx:7844-8236`): `_Graph({ currentAction: Step, previousActions: Step[], hoverAction, ... })` laid out with `dagre` and rendered with `reactflow` + `getSmartEdge`; `ActionActionEdge` computes `getSmartEdgeResponse.svgPathString`.
- `StateMachine` (`telemetry/ui/src/components/routes/app/StateMachine.tsx:8665-8814`): `AppStateView({ stateMachine: ApplicationModel, highlightedActions, hoverAction, currentActionLocation: SequenceLocation })` matches `step.step_start_log.sequence_id` to locate current/previous actions and shows `ActionView({ currentAction })` (`telemetry/ui/src/components/routes/app/ActionView.tsx:6710-6791`).
- `StepList` (`telemetry/ui/src/components/routes/app/StepList.tsx:8814-9170`): `ApplicationTable` step ledger; `DataView` (`telemetry/ui/src/components/routes/app/DataView.tsx:7498-7844`) shows state/attributes; `ReproduceView` (`telemetry/ui/src/components/routes/app/ReproduceView.tsx:8565-8665`) shows reproduction info.
- `AnnotationsView` (`telemetry/ui/src/components/routes/app/AnnotationsView.tsx:6791-7155`, 1258 lines): `AnnotationsView({ allSteps: Step[], allAnnotations: AnnotationOut[], ... createAnnotation, updateAnnotation, refreshAnnotationData })` with tag collection (`annotation.tags`), target picker via `getAnnotationsTarget(steps)`, and `AnnotationEditCreateForm`; `InlineAppView` variant disables annotations.

## Insights / cost view
`InsightsView` (`telemetry/ui/src/components/routes/app/InsightsView.tsx:8236-8565`) reduces `AttributeModel[]` by `span_id` on keys `gen_ai.usage.completion_tokens`, `gen_ai.usage.prompt_tokens`, and model name, then multiplies by `getCostPerTokenModelDollars(model)` (`input_cost_per_token` / `output_cost_per_token`) and renders a `Cost` component with `totalCost` + `costDetails { costPerPromptToken, costPerCompletionToken, promptTokens, completionTokens }`. Price data comes from `modelCost.tsx` (`telemetry/ui/src/components/common/modelCost.tsx:4302`, 4650 lines), itself produced by `token_costs.py`, which keeps only `keys_wanted = ["input_cost_per_token", "output_cost_per_token", "max_tokens", "max_input_tokens", "max_output_tokens"]` from the LiteLLM `model_prices_and_context_window.json` into `model_costs.json` (`telemetry/ui/scripts/token_costs.py:492-513`).

## Embeddable demos and shared UI
- `MiniTelemetry({ projectId, partitionKey: string | null, appId: string | undefined })` returns `<AppView orientation="stacked_vertical" defaultAutoRefresh enableFullScreenStepView={false} enableMinimizedStepView={false} allowAnnotations={false} partitionKey={partitionKey === 'null' ? null : partitionKey} />`, rendering nothing when `appId === undefined` (`telemetry/ui/src/examples/MiniTelemetry.tsx:10173-10222`); full demos with telemetry wiring live in `Chatbot.tsx:9170`, `StreamingChatbot.tsx:10222`, `EmailAssistant.tsx:9822`, `DeepResearcher.tsx:9676`, `Counter.tsx:9560`, plus shared helpers in `Common.tsx:9424`.
- Shared primitives in `src/components/common/`: `button.tsx:3305`, `table.tsx:5222`, `tabs.tsx:5396`, `pagination.tsx:4764`, `drawer.tsx:3740`, `chip.tsx:3506`, `dates.tsx:3616`, `modelCost.tsx:4302`, `ThemeToggle.tsx:3252`, `switch.tsx:4973`, `tooltip.tsx:5632`, and more; `tailwind.ts:10783` and `utils.tsx:10810` hold UI helpers.

## Build / test / lint config
| File | Setting |
|---|---|
| `telemetry/ui/vite.config.ts:10978-11017` | `server.port: 3000`, `proxy: { '/api': 'http://localhost:7241' }`, `build.outDir: 'build'` |
| `telemetry/ui/vitest.config.ts:11017-11050` | `environment: 'jsdom'`, `globals: true`, `setupFiles: ['./src/test/setup.ts']` (`setup.ts:10758` imports `@testing-library/jest-dom`) |
| `telemetry/ui/package.json:270-359` | `react`/`react-dom ^18.2.0`, `reactflow ^11.10.4`, `react-router-dom ^7.18.1`, `react-query ^3.39.3`, `vite ^6.3.5`, `vitest ^3.2.6`; scripts `start: vite`, `build: tsc && vite build`, `test: vitest`, `preview: vite preview`, `lint: eslint . --max-warnings=0` |
| `telemetry/ui/README.md:172-227` | Documents `npm start` (HMR on `:3000`), `npm test` (Vitest watch), `npm run build` (→ `build/`), `npm run preview`, `npm run lint`, `npm run lint:fix` |
| `telemetry/ui/.eslintrc.js:35-88` | `rules-of-hooks: error`, `exhaustive-deps: off`, `react-in-jsx-scope/prop-types: off`, `eqeqeq: error`, `no-console: warn` |
| `telemetry/ui/.eslintignore:6-33` | Ignores `build/*`, configs, `src/api` (generated) |
| `telemetry/ui/tailwind.config.js:10893`, `postcss.config.js:361-389`, `.prettierrc.json:160-170` | Tailwind + autoprefixer; prettier `semi: true, tabWidth: 2, printWidth: 100, singleQuote: true, trailingComma: none` |

**Covers:** `telemetry/ui/` (all 112 chunk files sit under this directory: app shell, generated `src/api/`, `src/components/`, `src/examples/`, `src/hooks/`, `src/utils*`, configs, and scripts). No backend tracking-server sources appear in this chunk; server endpoints are described only as mirrored by the generated client. No chunk files were marked truncated.
