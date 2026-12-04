> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# rill-flow-ui
**In one sentence:** rill-flow-ui is the Vue3/Vite/Ant-Design-Vue management console (built on Vue vben admin) that lists flow definitions and executions, edits node/task templates, and embeds the flow-graph editor as a qiankun micro-app fed by a `FlowParams` pinia store (17-rill-flow-ui.md:419, 17-rill-flow-ui.md:52310-52336, 17-rill-flow-ui.md:46967-46989).
## Key points
- rill-flow-ui is a `vben-admin`-based Vue3 + Vite + TypeScript + Ant-Design-Vue + QianKun SPA developed/installed with Node v18.19.0, `pnpm install`, `pnpm serve`, `pnpm build:prod` (17-rill-flow-ui.md:419, 17-rill-flow-ui.md:440-471).
- All backend calls go through `src/api/table.ts`, whose `Api` enum maps UI actions to `/flow/bg/...`, `/flow/template/...`, and `/flow/submit.json` endpoints and whose `getFlowSubmitApi` posts YAML as `text/plain` with `joinParamsToUrl: true` (17-rill-flow-ui.md:4271-4288, 17-rill-flow-ui.md:4425-4449).
- Navigation is split into four route modules: `/flow-definition` (list + `node-templetes`), `/flow-instance/list`, hidden `/micro/graph/` (SubContainer), and `/flow-trigger/index` which renders a `DEVELOPING` exception placeholder instead of a real page (17-rill-flow-ui.md:46138-46170, 17-rill-flow-ui.md:46178-46199, 17-rill-flow-ui.md:46208-46231, 17-rill-flow-ui.md:46243-46268).
- Cross-app handoff uses `FlowParams(id, opt, flowApiHost, queryDagUrl, submitDagUrl, queryExecutionUrl, queryMetaNodesUrl, submitExecuteUrl, queryTemplateNodesUrls)` held in the `flow-graph-params` pinia store and read by the micro container, which passes `flowParams` plus `language` into the `flow-graph` qiankun app mounted at `#sub-container` on rule `/micro/graph` (17-rill-flow-ui.md:45095-45128, 17-rill-flow-ui.md:46967-46989, 17-rill-flow-ui.md:52310-52352).
- Definition list rows offer Edit (opens graph with `OptEnum.EDIT`), Versions (modal listing `descriptor_id`/`create_time`, each re-openable in the graph), and ShowYaml (read-only `MODE.YAML` CodeEditor of `data.descriptor`), plus a Create button that opens the graph with `OptEnum.CREATE` and empty id (17-rill-flow-ui.md:51312-51332, 17-rill-flow-ui.md:51383-51419, 17-rill-flow-ui.md:51180-51196, 17-rill-flow-ui.md:51274-51299).
- Instance list rows use `rowKey: 'execution_id'` and a single Detail action that stores `OptEnum.DISPLAY` params and routes to `/micro/graph/`; the table columns are `submit_time`, `execution_id`, `business_id`, `feature_id`, `status`, with business/feature `ApiSelect` search filters (17-rill-flow-ui.md:52142-52177, 17-rill-flow-ui.md:52191-52300).
- Node-template management lists `id/name/type_str/node_type/category/enable` via `templateListApi` (filtered by `templateEnable.value`), hides Edit for `node_type === 'meta'`, toggles `enableTemplateApi`/`disableTemplateApi` by `id`, and edits via `TaskTemplateEditDrawer` calling `createTemplateApi`/`updateTemplateApi` with JSON-schema preview through `@lljj/vue3-form-ant` (17-rill-flow-ui.md:51573-51704, 17-rill-flow-ui.md:51755-51909, 17-rill-flow-ui.md:51938-51962).
- Runtime wiring is env-driven: `VITE_FLOW_API_HOST`, `VITE_QUERY_DAG_URL`, `VITE_SUBMIT_DAG_URL`, `VITE_SUBMIT_EXECUTE_URL`, `VITE_QUERY_EXECUTION_URL`, `VITE_QUERY_META_NODES_URL`, `VITE_QUERY_TEMPLATE_NODES_URLS`, `VITE_FLOW_GRAPH_ENTRY`; dev proxies `/flow/` to `http://localhost:8080` and production nginx proxies `/flow/` to `${BACKEND_SERVER}` (17-rill-flow-ui.md:159-171, 17-rill-flow-ui.md:192-200, 17-rill-flow-ui.md:222-229, 17-rill-flow-ui.md:54725-54737, 17-rill-flow-ui.md:922-924).
---
## Env / build / deploy config
Env keys are verbatim (17-rill-flow-ui.md:159-171):

```
VITE_GLOB_APP_TITLE=RillFlow
VITE_PORT=5174
VITE_QUERY_DAG_URL =
VITE_SUBMIT_DAG_URL =
VITE_SUBMIT_EXECUTE_URL =
VITE_QUERY_EXECUTION_URL =
VITE_QUERY_META_NODES_URL =
VITE_QUERY_TEMPLATE_NODES_URLS =
```

Dev-only additions (17-rill-flow-ui.md:192-200):

| Variable | Value |
|---|---|
| `VITE_FLOW_API_HOST` | `http://localhost:8080` (17-rill-flow-ui.md:192) |
| `VITE_FLOW_GRAPH_ENTRY` | `http://localhost:7001/flow-graph/` (17-rill-flow-ui.md:200) |

Prod difference: `VITE_FLOW_GRAPH_ENTRY="__main_flow_graph_entry"` (17-rill-flow-ui.md:229). Host resolution is code-exact (17-rill-flow-ui.md:51563-51570):

```ts
export function getFlowApiHost() {
  if (import.meta.env.MODE === 'development') {
    return import.meta.env.VITE_FLOW_API_HOST;
  } else {
    return window.location.origin;
  }
}
```

Dev proxy (17-rill-flow-ui.md:54730-54737):

```ts
'/flow/': {
  target: 'http://localhost:8080',
  changeOrigin: true,
  ws: true,
  rewrite: (path) => path.replace(new RegExp(`^/basic-api`), ''),
},
```

Nginx deploy: two-stage node build (`rill-flow-ui` via `pnpm install && pnpm build:prod`, `flow-graph` via `pnpm install && pnpm build:prod`) into `nginx:1.23.3-alpine`, copying UI dist to `/usr/share/nginx/html/dist` and graph dist to `/usr/share/nginx/html/dist/flow-graph`, with `location /flow/ { proxy_pass ${BACKEND_SERVER}; }` (17-rill-flow-ui.md:384-411, 17-rill-flow-ui.md:922-924). Scripts of note: `"serve": "npm run dev"`, `"build:prod": "pnpm vite build --mode prod"`, plus `flow-graph:bootstrap`, `flow-graph:build:prod`, `flow-graph:dev` (17-rill-flow-ui.md:2354-2376). Key deps include `qiankun: ^2.10.16`, `vue: ^3.3.4`, `ant-design-vue: ^3.2.20`, `@lljj/vue3-form-ant: ^1.19.0` (17-rill-flow-ui.md:2445, 17-rill-flow-ui.md:2460-2462, 17-rill-flow-ui.md:2413).

## App bootstrap
`src/main.ts` bootstrap order is verbatim (17-rill-flow-ui.md:45045-45089):

```ts
const app = createApp(App);
setupStore(app);
initAppConfigStore();
registerGlobComp(app);
await setupI18n(app);
setupRouter(app);
setupRouterGuard(router);
setupGlobDirectives(app);
setupErrorHandle(app);
app.mount('#app');
```

`index.html` mounts `<div id="app">` with loading title `<%= VITE_GLOB_APP_TITLE %>` and module script `/src/main.ts` (17-rill-flow-ui.md:1092-1104).

## Backend API layer (`src/api/table.ts`)
Endpoint enum verbatim (17-rill-flow-ui.md:4271-4288):

```ts
enum Api {
  INSTANCE_LIST = '/flow/bg/get_execution_ids.json?current=1',
  DEFINITION_LIST = '/flow/bg/get_descriptor_ids.json?current=1',
  TEMPLATE_LIST = '/flow/template/get_task_templates.json',
  UPDATE_TEMPLATE = '/flow/template/update_task_template.json',
  CREATE_TEMPLATE = '/flow/template/create_task_template.json',
  DISABLE_TEMPLATE = '/flow/template/disable_task_template.json',
  ENABLE_TEMPLATE = '/flow/template/enable_task_template.json',
  BUSINESS_LIST = '/flow/bg/get_business_options.json',
  FEATURE_LIST = '/flow/bg/manage/descriptor/get_feature.json',
  INSTANCE_DETAIL = '/flow/bg/get_execution.json',
  DEFINITION_DETAIL = '/flow/bg/get_descriptor.json',
  FLOW_GROUP = '/flow/template/get_task_templates.json',
  FLOW_VERSIONS = '/flow/bg/manage/descriptor/get_version.json',
  FLOW_DETAIL = '/flow/bg/manage/descriptor/get_descriptor.json',
  FLOW_SUBMIT = '/flow/bg/manage/descriptor/add_descriptor.json',
  FLOW_EXECUTE = '/flow/submit.json',
}
```

| Export | Method + URL | Notes |
|---|---|---|
| `definitionListApi` | `GET DEFINITION_LIST` | `ignoreCancelToken: true` (17-rill-flow-ui.md:4304-4312) |
| `instanceListApi` | `GET INSTANCE_LIST` | `ignoreCancelToken: true` (17-rill-flow-ui.md:4294-4302) |
| `templateListApi` | `GET TEMPLATE_LIST` | sets `params.enable = templateEnable.value` first (17-rill-flow-ui.md:4314-4324) |
| `updateTemplateApi` / `createTemplateApi` | `POST UPDATE_TEMPLATE` / `POST CREATE_TEMPLATE` | (17-rill-flow-ui.md:4326-4344) |
| `enableTemplateApi(id)` / `disableTemplateApi(id)` | `POST ENABLE_TEMPLATE + "?id=" + id` / `POST DISABLE_TEMPLATE + "?id=" + id` | (17-rill-flow-ui.md:4346-4362) |
| `getBusinessIdsApi()` / `getFeatureIdsApi(params)` | `GET BUSINESS_LIST` / `GET FEATURE_LIST` | (17-rill-flow-ui.md:4390-4403) |
| `getFlowVersionsApi` / `getFlowDetailApi` | `GET FLOW_VERSIONS` / `GET FLOW_DETAIL` | called with `{business_id, feature_name, alias}` and `{descriptor_id}` respectively (17-rill-flow-ui.md:4405-4423, 17-rill-flow-ui.md:51423-51446) |
| `getFlowSubmitApi(params, yamlData)` | `POST FLOW_SUBMIT`, `data: yamlData`, `joinParamsToUrl: true`, `Content-Type: text/plain` | (17-rill-flow-ui.md:4425-4436) |
| `getFlowExecuteApi(params, data)` | `POST FLOW_EXECUTE`, `Content-Type: application/json` | (17-rill-flow-ui.md:4438-4449) |

## Routes
Definitions route (17-rill-flow-ui.md:46138-46170): `path: '/flow-definition'`, `redirect: '/flow-definition/list'`, children `list` (`FlowDefinitionPage` -> `/@/views/flow-definition/index.vue`) and `node-templetes` (`FlowNodeTempletes` -> `@/views/flow-definition/node-templetes/index.vue`). Instances route (17-rill-flow-ui.md:46208-46231): `path: '/flow-instance'`, `redirect: '/flow-instance/list'`, single child `list` (`FlowInstanceList`). Micro graph route (17-rill-flow-ui.md:46178-46199): `path: '/micro'`, hidden menu, child `graph/` (`FlowGraphPage` -> `@/views/micro/SubContainer.vue`). Trigger route (17-rill-flow-ui.md:46243-46268): `path: '/flow-trigger'`, child `index` renders `ExceptionPage` with `props: { status: ExceptionEnum.DEVELOPING }`, i.e. a placeholder page.

## FlowParams + store + micro embedding
`FlowParams` fields and constructor params are exact (17-rill-flow-ui.md:45095-45128):

```ts
export class FlowParams {
  id?: string;
  opt: string;
  flowApiHost: string;
  queryDagUrl: string;
  submitDagUrl: string;
  queryExecutionUrl: string;
  queryMetaNodesUrl: string;
  submitExecuteUrl: string;
  queryTemplateNodesUrls: string[];
}
```

`OptEnum` is verbatim (17-rill-flow-ui.md:34515-34519): `CREATE = 'create'`, `EDIT = 'edit'`, `DISPLAY = 'display'`. Store id is `'flow-graph-params'` with `params: null` initial state, getter `getFlowGraphParams`, actions `setFlowGraphParams(params)` / `resetFlowGraphParams()` (17-rill-flow-ui.md:46967-46989). Container passes both values verbatim (17-rill-flow-ui.md:52321-52334):

```ts
flowGraphApp.props['flowParams'] = toRaw(flowGraphStore.getFlowGraphParams);
flowGraphApp.props['language'] = useLocale().getLocale.value;
```

Micro app registration is verbatim (17-rill-flow-ui.md:52344-52352):

```ts
flowGraphApp: {
  name: 'flow-graph',
  entry: import.meta.env.MODE === 'development' ? import.meta.env.VITE_FLOW_GRAPH_ENTRY : "/flow-graph",
  container: '#sub-container',
  activeRule: '/micro/graph',
  props: {},
},
```

with `registerMicroApps(subApps, {beforeLoad, beforeMount, afterUnmount})` log hooks and `start({ sandbox: { experimentalStyleIsolation: false } })` guarded by `window.qiankunStarted` (17-rill-flow-ui.md:52360-52383, 17-rill-flow-ui.md:52326-52333).

## Flow definition views
`index.vue` table wiring (17-rill-flow-ui.md:51365-51381): `api: definitionListApi`, `rowKey: 'descriptor_id'`, `useSearchForm: true`, `showIndexColumn: false`. Columns are exactly `business_id`, `feature_id`, `alias`, `create_time`, `update_time` (width 80 each, dates via `new Date(timestamp.value).toLocaleString()`) (17-rill-flow-ui.md:51460-51494). Search form has `business` (`ApiSelect`, `api: getBusinessIdsApi`, `resultField: 'business_ids'`, `labelField: 'name'`, `valueField: 'id'`) cascading into `feature` options via `getFeatureIdsApi({"business_id": e})` (17-rill-flow-ui.md:51496-51561). `handleDetail`/`handleCreate` both call `flowGraphStore.setFlowGraphParams(new FlowParams(record.descriptor_id | '', OptEnum.EDIT | OptEnum.CREATE, getFlowApiHost(), ...VITE_*))` then `go({ path: '/micro/graph/' })` (17-rill-flow-ui.md:51383-51419). `Versions.vue` modal columns are `create_time` (width 200, `customRender: formatDate`) and `descriptor_id`, action column width 250; its row action re-opens the graph with `OptEnum.EDIT` (17-rill-flow-ui.md:51254-51299). `FlowDetail.vue` shows `flowDetail = data.data.descriptor` in `<CodeEditor v-model:value="flowDetail" :mode="modeValue" readonly="true" />` with `modeValue = MODE.YAML` (17-rill-flow-ui.md:51180-51196).

## Flow instance views
Table wiring: `api: instanceListApi`, `rowKey: 'execution_id'` (17-rill-flow-ui.md:52142-52158). Columns verbatim (17-rill-flow-ui.md:52191-52224): `submit_time` (width 60), `execution_id` (width 300), `business_id` (80), `feature_id` (80), `status` (50). Search adds a third `execution_id` Input field besides the business/feature cascade (17-rill-flow-ui.md:52226-52300). Detail handler stores `new FlowParams(record.execution_id, OptEnum.DISPLAY, ...)` and goes to `/micro/graph/` (17-rill-flow-ui.md:52160-52177). Status rendering is via `FlowStatus`, mapping upper-cased status: `SUCCEED/SUCCEEDED->success`, `FAILED->error`, `READY->warning`, `NOT_STARTED->#545454`, `SKIPPED->#A67D3D`, else `processing` color and `RUNNING` text (17-rill-flow-ui.md:25990-26026).

## Node template views
List wiring: `api: templateListApi`, `fetchSetting: { listField: 'data' }`, `pagination: { pageSize: 20 }`, `rowKey: 'name'` (17-rill-flow-ui.md:51642-51661). Columns: `id` (50), `name` (150), `type_str` (100), `node_type` (100, slot `node_type`), `category` (100), `enable` (100, slot `enable`) (17-rill-flow-ui.md:51755-51791). Filter options verbatim: type `0` function / `1` plugin / `2` logic templates; category `function/suspense/pass/return/foreach`; `node_type` `meta/template`; `enable` `1/0` driving `templateEnable` ref (17-rill-flow-ui.md:51818-51909, 17-rill-flow-ui.md:51793-51794). Row actions: Edit hidden when `record.node_type === 'meta'`; Enable shown when `enable === 1`, Disable when `enable === 0`; create/update open `TaskTemplateEditDrawer` with `{action: 'create'|'update', ...record}` and reload on `@response` (17-rill-flow-ui.md:51583-51607, 17-rill-flow-ui.md:51665-51701). The drawer (`width="400"`, `showFooter`) calls `createTemplateApi`/`updateTemplateApi` and previews input/output schemas via `SchemaPreviewModal` (`VueForm` from `@lljj/vue3-form-ant`, `hideSave: true, hideCancel: true`) (17-rill-flow-ui.md:51915-51962, 17-rill-flow-ui.md:51710-51742).

## i18n labels
Flow locale keys live in `src/locales/lang/en/routes/flow.ts` and `zh-CN/routes/flow.ts` (17-rill-flow-ui.md:43333, 17-rill-flow-ui.md:44144): definitions `record/list/detail/node_templetes`, options `versions/showYaml/edit/create`, instances `record/detail`, statuses `SUCCEEDED/FAILED/READY/NOT_STARTED/RUNNING/SKIPPED`, trigger `index/list` (17-rill-flow-ui.md:43336-43492).

## Truncated files in this chunk
Only these files' contents were cut in the chunk, so no claims use their bodies: `public/resource/tinymce/langs/en.js`, `public/resource/tinymce/langs/zh_CN.js`, all `public/resource/tinymce/skins/ui/oxide(-dark)/*.min.css`, `src/components/Form/src/components/FormItem.vue`, `src/components/Icon/data/icons.data.ts`, `src/components/Preview/src/Functional.vue`, `src/components/Table/src/BasicTable.vue`, `src/components/Table/src/components/editable/EditableCell.vue`, `src/components/Table/src/components/settings/ColumnSetting.vue`, `src/components/Table/src/types/table.ts`, `src/components/Tree/src/BasicTree.vue`, `src/layouts/default/setting/SettingDrawer.tsx`, `src/layouts/default/sider/MixSider.vue` (chunk lines 3297, 3569, 3582, 3595, 3620, 3633, 3658, 3671, 3696, 3709, 12260, 14584, 18069, 21284, 22368, 22838, 25921, 27424, 39832, 41525).

**Covers:** rill-flow-ui management console frontend and operator UI: env/build/deploy config, app bootstrap, `src/api/table.ts` backend API layer, flow routes, `FlowParams`/pinia store/qiankun micro embedding, flow-definition views, flow-instance views, node-template views, i18n labels and status display
