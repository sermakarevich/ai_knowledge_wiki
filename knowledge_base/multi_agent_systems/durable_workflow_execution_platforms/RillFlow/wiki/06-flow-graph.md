[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# flow-graph
**In one sentence:** flow-graph is the Vue3 + AntV X6 visual DAG editor (QianKun micro-frontend) that lets operators draw nodes/edges, edit node input/output mappings, and save, preview, test-run, and inspect executions of a flow DAG.
## Key points
- flow-graph is a Vue3 + X6 graph-editing frontend (`Flow Graph Frontend is developed based on Vue3 and Graph Editing Engine x6`) run with `pnpm serve` and built with `pnpm build:prod` on Node v18.19.0 (flow-graph/README.md:3, flow-graph/README.md:26).
- The app boots as a QianKun micro-app named `flow-graph` mounting `#flow-graph`, reading host-supplied `FlowParams` plus `language` and falling back to standalone `render()` when not under QianKun (flow-graph/src/main.ts:42).
- All backend access goes through one axios instance (`timeout: 20000`, `baseURL: import.meta.env.VITE_REQUEST_DOMAIN`) exposing `queryDagInfo`, `queryTemplateNodes`, `submitDagInfo` (`text/plain` YAML), and `submitDagTask` (`application/json`) (flow-graph/src/api/axios.ts:39, flow-graph/src/api/flow.ts:5).
- The domain model centers on `X6FlowGraph implements FlowGraph`, holding `RillNode[]` + `nodeMap`, `dagBaseInfo`, `dagExecutionInfo`, and `taskNames`, with `toJSON()`/`toYaml()` serialization and `task.next` comma-list edge bookkeeping (flow-graph/src/models/X6FlowGraph.ts:1, flow-graph/src/models/flowGraph.ts:1).
- Node semantics come from `NodePrototypeRegistry` keyed by prototype `id`, split into `BASE_NODE = "0"` vs `TEMPLATE_NODE = "1"`, with task payloads built from `task_yaml` defaults overlaid with live `node.task` fields (flow-graph/src/models/nodeTemplate.ts:1, flow-graph/src/common/flowService.ts:141).
- Input editing is dispatched by `InputSchemaHandlerFactory.getHandler(type)` over `normal`/`reference`/`code`/`array-to-map` (default `reference`), wiring `TreeSelectWidget` reference trees and `CodeEditWidget` python editors into the schema form (flow-graph/src/common/inputSchemaStyleHandler.ts:211).
- Inter-component wiring uses a `window.CustomEvent` bus (`Channel.dispatchEvent`/`eventListener`) plus X6 graph listeners that translate `node:added`/`edge:connected`/`node:removed`/`edge:removed`/`node:click` into `NODE_ADD`/`EDGE_ADD`/`NODE_REMOVE`/`EDGE_REMOVE`/`NODE_CLICK` model updates (flow-graph/src/common/transmit.ts:1, flow-graph/src/listener/registerGraphListener.ts:1).
- The toolbar exposes mode-gated actions (`create`/`edit` show Edit/Save/TestRun/Flow-Detail; `display` shows Execution-Detail/Refresh) backed by `DagSubmitParams(business_id, feature_name, alias)` saves and `DagSubmitTaskParams(descriptor_id)` test runs (flow-graph/src/components/ToolBar/index.vue:1, flow-graph/src/models/enums/optEnum.ts:41).
---
## Build, deploy, and runtime config
Verbatim base config:

```ts
// flow-graph/vite.config.ts:8
qiankun('flow-graph', { useDevMode: true })
base: env.VITE_BASE_URL // flow-graph/vite.config.ts:13
server.port = env.VITE_SERVER_PORT // flow-graph/vite.config.ts:21
```

```ini
# flow-graph/.env.development:1
VITE_BASE_URL=http://localhost:7001/flow-graph/
VITE_SERVER_PORT=7001
# flow-graph/.env.prod:2
VITE_BASE_URL=/flow-graph/
# flow-graph/.env.docker:2
VITE_BASE_URL=__micro_flow_graph_base_url
```

| Item | Value (flow-graph/package.json:6, flow-graph/package.json:86, flow-graph/Dockerfile:1, flow-graph/deploy/nginx.conf:10) |
|---|---|
| scripts | `dev: vite`, `build: vite build`, `build:dev: vite build --mode development`, `build:prod: vite build --mode prod`, `build:docker: vite build --mode docker`, `preview: vite preview` |
| key deps | `@antv/x6 ^1.31.0`, `@antv/x6-vue-shape ^1.3.2`, `@antv/layout ^0.3.25`, `vue ^3.3.4`, `vue-router ^4.2.3`, `pinia 2.1.4`, `qiankun ^2.10.16`, `vite-plugin-qiankun ^1.0.15`, `ant-design-vue ^3.2.20`, `@formily/core ^2.3.1`, `@lljj/vue3-form-ant ^1.19.0`, `js-yaml ^4.1.0`, `axios ^1.4.0` |
| engines | `node >=16.15.1`, `pnpm >=8.1.0`, `packageManager pnpm@9.0.2` |
| docker build | `FROM node:18.12.1-alpine`, `pnpm install && pnpm build:docker`, serve `dist` via `nginx:1.23.3-alpine`, `sed s|/__micro_flow_graph_base_url|$FLOW_MICRO_GRAPH_BASE|g` on `index.html` and `assets/index*.js` |
| nginx | `listen 80`, `root /usr/share/nginx/html/dist` with `try_files $uri $uri/ /index.html`, `rewrite ^/flow-graph(.*)$ /$1 break` proxied to `127.0.0.1:80` |
| css scoping | `postcss-selector-namespace` returns `'#flow-graph'` except `antd.css`/`formily`/`codemirror` (flow-graph/postcss.config.cjs:5) |

## App bootstrap, router, store, i18n
`flow-graph/src/App.vue:2` renders only `<FlowGraph />`. `flow-graph/src/main.ts:14` `render(container)` does `createApp(App).use(router).use(Antd).use(initI18n(...)).mount(...'#flow-graph')`; `qiankunWindow.__POWERED_BY_QIANKUN__ ? initQianKun() : render()` (flow-graph/src/main.ts:64). QianKun `mount(props)` reads `props['flowParams']` (`id, opt, flowApiHost, queryDagUrl, submitDagUrl, queryExecutionUrl, queryMetaNodesUrl, submitExecuteUrl, queryTemplateNodesUrls`) and `props['language'] || 'zh_CN'` (flow-graph/src/main.ts:32).

Router: `createWebHistory(qiankunWindow.__POWERED_BY_QIANKUN__ ? '/micro/graph' : '/')` (flow-graph/src/router/index.js:3) with single route `path: '/flow-graph/'` → `FlowGraph.vue` (flow-graph/src/router/routes.js:2).

Pinia store `flow-params` holds `flowParams: FlowParams`, `flowGraph: new X6FlowGraph()`, `nodePrototypeRegistry: new NodePrototypeRegistry()` (flow-graph/src/store/modules/flowGraphStore.ts:2); `getFlowParams()` falls back to `localStorage 'flowParams'` then `new FlowParams('', 'create', ...)` (flow-graph/src/store/modules/flowGraphStore.ts:15), `setFlowParams` persists to localStorage, language likewise under `'language'`. `i18nStore` only holds `setI18n`/`getI18n` (flow-graph/src/store/modules/i18nStore.ts:8); `initI18n()` uses `locale: getLanguage()` with `messages { en, zh_CN }` (flow-graph/src/locales/i18n.ts:4).

Locale keys present in both `en.ts` and `zh-CN.ts`: `nodeBar.list/baseNodes/templateNodes`, `toolBar.dagExecutionDetail/testRun/editDagMeta/saveDag/showDag/nodeInfo/executionNodeInfo`, `context`, `inputSchema.attr/intput/reference` (flow-graph/src/locales/lang/en.ts:2, flow-graph/src/locales/lang/zh-CN.ts:2).

## API layer and params
```ts
// flow-graph/src/api/axios.ts:3
interface Response<T = any> { success: boolean; data: T; code: number; msg?: string; }
// flow-graph/src/api/axios.ts:39
axios.create({ timeout: 20000, baseURL: import.meta.env.VITE_REQUEST_DOMAIN })
new ResponseError('网络繁忙，请稍候再试') // flow-graph/src/api/axios.ts:65
```

```ts
// flow-graph/src/api/flow.ts:5
queryDagInfo<T>(url: string, params: GetFlowParams)
queryTemplateNodes(url: string) // -> NodePrototype[]
submitDagInfo(url, params: DagSubmitParams, yamlData: string) // headers {'Content-Type': 'text/plain'}
submitDagTask(url, params: DagSubmitTaskParams, data)          // headers {'Content-Type': 'application/json'}
```

```ts
// flow-graph/src/api/types.ts:1
class GetFlowParams { id: string; constructor(id: string) }
class FlowInfo { dagName; alias; type; version; workspace; tasks: Object; inputSchema: Object }
class DagSubmitParams { business_id; feature_name; alias; constructor(business_id, feature_name, alias) }
class DagSubmitTaskParams { descriptor_id: string; constructor(descriptor_id: string) }
```

| `FlowApiEnum` endpoint (flow-graph/src/models/enums/flowApiEnum.ts:1) | Path |
|---|---|
| `QUERY_DAG` | `/flow/bg/get_descriptor.json` |
| `SUBMIT_DAG` | `/flow/bg/manage/descriptor/add_descriptor.json` |
| `QUERY_EXECUTION` | `/flow/bg/get_execution.json` |
| `SUBMIT_EXECUTION` | `/flow/submit.json` |
| `QUERY_META_NODES` | `/flow/template/get_meta_data_list.json` |
| `QUERY_NODE_PROTOTYPES` | `/flow/template/get_template_prototypes.json?enable=1` |

`FlowParams` ctor exact signature (flow-graph/src/models/flowParams.ts:12): `constructor(id, opt, flowApiHost, queryDagUrl, submitDagUrl, queryExecutionUrl, queryMetaNodesUrl, submitExecuteUrl, queryTemplateNodesUrls)`. `opt` is normalized via `getOptEnumByOpt(opt)`; `flowApiHost` gets an `http://` prefix when missing; every empty URL falls back to `flowApiHost + FlowApiEnum.*`; empty `queryTemplateNodesUrls` defaults to `[host + QUERY_NODE_PROTOTYPES]`.

## Graph domain model (`src/models`)
`FlowGraph` interface methods (flow-graph/src/models/flowGraph.ts:1): `init(operation, container, dagInfo)`, `addNode`, `addNodeByPrototype(prototypeId, event)`, `removeNode`, `removeEdge`, `getNode`, `updateNodeData`, `getNodes`, `getNodeByTaskName`, `getDagBaseInfo`, `getDagExecutionInfo`, `updateDagBaseInfo`, `updateNodeTaskData`, `updateNodeTaskMappingInfos(nodeId, taskMappingInfos, oldTaskMappingInfo)`, `updateNodeTaskOutput`, `updateNodeTaskTitle`, `containNode`, `toJSON`, `toYaml`, `reset`, `addEdge`.

`X6FlowGraph` (flow-graph/src/models/X6FlowGraph.ts:1): `init(opt, container, dagInfo)` calls `reset()`, then for non-`CREATE` fills base/execution info and task nodes before `initX6Graph`. Task loading assigns `node.id = buildUUID()`, `node.nodePrototypeId = task.taskTemplateId ?? task.category`, and `generateTaskName()` camel-cases `task_yaml` `name ?? category` (or `meta_data.category`) on `-`/`_`. Serialization:

```ts
// flow-graph/src/models/X6FlowGraph.ts:96
toJSON() { workspace, dagName, version, alias, type: 'flow',
  inputSchema: JSON.stringify(this.dagBaseInfo.inputSchema), tasks: node.task[] }
toYaml() { return this.toJSON().dagName === undefined ? null : yaml.dump(this.toJSON()) }
```

Edges update `fromNode.task.next` as a comma-joined name list on `addEdge`/`removeEdge` (flow-graph/src/models/X6FlowGraph.ts:164). Canvas init uses `graphConfig`, `registerVueNode()`, `registerGraphListener(graph, opt)`, skips cell init for `CREATE`, then `graph.resize(document.body.offsetWidth, document.body.offsetHeight * 0.85)` (flow-graph/src/models/X6FlowGraph.ts:153). Existing DAGs are laid out with `DagreLayout({ type: 'dagre', rankdir: 'TB', ranksep: 15, nodesep: 50, controlPoints: true, nodeSize: 100 })` then `graph.fromJSON(model)` (flow-graph/src/models/X6FlowGraph.ts:202). Drag-create uses `new Addon.Dnd({ target: this.graph, validateNode() { return true } })` and `dnd.start(graphNode, event)` (flow-graph/src/models/X6FlowGraph.ts:257). Generated edge ports are `node.id + '-down'` → `linkNode.id + '-up'` (flow-graph/src/models/X6FlowGraph.ts:307).

Core records:

```ts
// flow-graph/src/models/node.ts:1
class RillNode { id; task: BaseTask; nodePrototypeId; incomingEdges: Edge[]; outgoingEdges: Edge[]; graphNode }
class Edge { sourceNodeId; sourcePortId; targetNodeId; targetPortId }
// helpers: addEdge(edge), addEdgeByNodeId(sourceNodeId, targetNodeId),
//          removeEdge(edge), removeEdgeByNodeId(...), getNodesByEdge(edge) throws `sourceNodeId ... is not exist`
```

```ts
// flow-graph/src/models/task/baseTask.ts:4
class BaseTask { name; title; category; taskTemplateId; next: string;
  inputMappings: Mapping[]; outputMappings: Mapping[]; status; containsSub; invokeMsg; outputSchema }
// flow-graph/src/models/task/mapping.ts:1
class Mapping { source; target; reference; transform; tolerance }
// others: ForeachTask{synchronization, iterationMapping}, FunctionTask{resourceName, resourceProtocol,
//   requestType, pattern, tolerance, successConditions, failConditions, retry},
// IterationMapping{collection, item, identity}, Retry{maxRetryTimes, intervalInSeconds, multiplier},
// ReturnTask{conditions}, SuspenseTask{inputMappings, outputMappings, conditions},
// Synchronization{conditions, maxConcurrency}
```

```ts
// flow-graph/src/models/dagInfo.ts:5
class DagInfo { dagName; workspace; type; alias; version; inputSchema: string;
  execution_id; dag_status; process: 100; trace_url; dag_invoke_msg; context; tasks: Map<string, DagTask> }
class DagTask { next: string[]; task: BaseTask }
// flow-graph/src/models/dag/dagBaseInfo.ts:1
class DagBaseInfo { version; workspace; dagName; alias; inputSchema: object }
// flow-graph/src/models/dag/dagExecutionInfo.ts:1
class DagExecutionInfo { executionId; dagStatus; process; traceUrl; dagInvokeMsg; context }
class DagExecutionShowInfo { constructor(executionId, dagStatus, process, traceUrl, startTime, endTime, msg, context) }
class DagInvokeMessage { dag_execution_routes; invoke_time_infos: InvokeTimeInfo[]; msg; input; output }
class InvokeTimeInfo { start_time: number; end_time: number }
class TreeData { title; value; children: TreeData[] }
class MappingParameters { key; type: MappingEditTypeEnum; input; reference }
class InputSchemaValueItem { name; type; value; desc; required }
```

```ts
// flow-graph/src/models/nodeTemplate.ts:1
class NodePrototypeRegistry { getNodePrototype(id); getNodePrototypes(); add(nodePrototype);
  addAll(list); remove(id); clear(); isEmpty() /* map.size === 0 */ }
class NodePrototype { id; icon; node_category: number; meta_data: Meta; template: Template }
class Meta { category; icon; fields: object }
class Template { name; type; type_str; node_type; category; icon; task_yaml; schema; output;
  enable; create_time; update_time }
```

| Enum (exact values) | Members |
|---|---|
| `DagStatusEnum` (flow-graph/src/models/enums/dagStatusEnum.ts:1) | `NOT_STARTED, RUNNING, KEY_SUCCEED, SUCCEED, SUCCEEDED, FAILED` |
| `InputSchemaTypeEnum` (flow-graph/src/models/enums/InputSchemaTypeEnum.ts:1) | `NORMAL='normal', REFERENCE='reference', CODE='code', ARRAY_TO_MAP='array-to-map'` |
| `MappingEditTypeEnum` (flow-graph/src/models/enums/mappingEditTypeEnum.ts:1) | `INPUT='input', REFERENCE='reference'` via `getMappingEditTypeEnumByType(type)` (`undefined` otherwise) |
| `NodeCategory` (flow-graph/src/models/enums/nodeCategory.ts:2) | `BASE_NODE="0", TEMPLATE_NODE="1"` via `getNodeCategoryByNumber(0/1)` |
| `OptEnum` + `optConfig` (flow-graph/src/models/enums/optEnum.ts:1) | `CREATE='create', EDIT='edit', DISPLAY='display'`; `OptConfig(showNodeGroups, showToolBar, showRightTool, readonly, showConfigPanel)`; CREATE/EDIT `(true,true,false,false,false)`, DISPLAY `(false,false,true,true,true)` |

Status colors (`dagStatusColor(status)`, flow-graph/src/common/dagStatusStyle.ts:3): `RUNNING→'processing'`, `SUCCEED/SUCCEEDED/KEY_SUCCEED→'#87d068'`, `FAILED→'error'`, `NOT_STARTED→'warning'`, default `→'default'`.

## Common services (`src/common`)
`saveNodeGroups(queryTemplateNodesUrls: string[])` fetches each URL, prefixes `node.id` with `?source=` when present, and `registry.add(node)` (flow-graph/src/common/flowService.ts:24). `initFlowGraph(flowParams: FlowParams, container)` inits empty for `CREATE` (and dispatches `TOOL_BAR_EDIT_INPUT_SCHEMA 'init'`), else `queryDagInfo<DagInfo>(getQueryUrlByOpt(flowParams), new GetFlowParams(id))` where `EDIT→queryDagUrl`, `DISPLAY→queryExecutionUrl` (flow-graph/src/common/flowService.ts:42, flow-graph/src/common/flowService.ts:94).

`getPredecessorNodeIds(nodeId)` recursively collects self + incoming sources, throwing `` `nodeId: ${nodeId} 不存在` `` when missing (flow-graph/src/common/flowService.ts:69). `getReferences(nodeId)` drops self, converts `dagBaseInfo.inputSchema` to a `$.context` tree, then appends each predecessor `TEMPLATE_NODE` output as `$.taskName` with `title ?? name` (flow-graph/src/common/flowService.ts:99). `convertInputSchemaToTreeData` emits `value '$.context.' + name` with `title desc【type】`; `convertSchemaToTreeData(schema, currentPath='$')` recurses objects and `array→object` items via `currentPath += '.*'` (flow-graph/src/common/flowService.ts:38, flow-graph/src/common/flowService.ts:68). `updateInputMappings(currentNode, parameters, oldSources, oldParameters, outputTasks)` rebuilds `task.inputMappings` from `MappingParameters` while preserving untouched template defaults; `getFieldsSchemaData(node, nodePrototype)` parses `template.task_yaml` then overlays `node.task` keys (flow-graph/src/common/flowService.ts:105, flow-graph/src/common/flowService.ts:139). Output-mapping helpers build `$.context.*` targets and `$.output.*` sources per `MappingParameters.reference` (truncated tail — see note).

`GraphCellRenderService.render(node: RillNode, icon: string, data: Model.FromJSONData)` pushes `renderNode` + `renderNodeEdge` results and also appends to `data.nodes`/`data.edges` (flow-graph/src/common/graphCellRenderService.ts:6). Node width is `label.length * 20 > 200 ? label.length * 20 : 200`, height `40`, label `task.title ?? task.name`, ports four hidden-magnet groups `top/right/bottom/left` with items `id+'-up/-right/-down/-left'` (flow-graph/src/common/graphCellRenderService.ts:17, flow-graph/src/common/graphCellRenderService.ts:50).

`NodeInputSchemaHandler` abstract methods: `getBizType(), updateUiWidget(schema, data), showSchemaValueHandle(key, schema, inputMappingMap, flowGraph), saveSchemaValueHandle(key, schemaValue)` (flow-graph/src/common/inputSchemaStyleHandler.ts:10). `Reference` handler builds `attr enum ['input','reference']` with `TreeSelectWidget` + `ui:treeData references`; `Code` sets `ui:widget CodeEditWidget, ui:codeOptions { mode: 'python' }`; `Normal` sets `ui:width '40%'`; `ArrayToMap` fans out `key.split('.')[0]` items; all saves key results as `'$.input.' + key` (or `'$.input.' + key + '.' + subkey`) (flow-graph/src/common/inputSchemaStyleHandler.ts:17, flow-graph/src/common/inputSchemaStyleHandler.ts:111, flow-graph/src/common/inputSchemaStyleHandler.ts:139, flow-graph/src/common/inputSchemaStyleHandler.ts:168).

`transform.ts`: `getVueNodeConfig(node)` returns `{ shape: 'vue-shape', component: 'vue-node', zIndex: 100, ... }` (flow-graph/src/common/transform.ts:4); `getEdgeConfig()` returns `shape 'edge'`, `stroke '#5F95FF'`, `targetMarker classic size 8`, `router manhattan`, `connector rounded` (flow-graph/src/common/transform.ts:106); `getJsonByJsonPaths(paths)` folds `key.split('.')` paths; `getJsonPathByJsonSchema(data)` lists leaf paths with `*.` for arrays and special `ARRAY_TO_MAP` handling (flow-graph/src/common/transform.ts:136, flow-graph/src/common/transform.ts:157). `replaceUIWidget(json, references)` recurses objects/arrays and calls `getHandler(json?.bizType).updateUiWidget(json, references)` for base types `string/boolean/number` (flow-graph/src/common/replaceJsonSchemaConfig.ts:1). `outputToTree.ts` duplicates the object/`.*`-array tree conversion with `title ?? key` labels (flow-graph/src/common/outputToTree.ts:1).

Event bus (flow-graph/src/common/transmit.ts:5): `Channel.dispatchEvent(TypeEnum, detail)` → `window.dispatchEvent(new CustomEvent(TypeEnum, { detail, bubbles: false, cancelable: true }))`; `Channel.eventListener(TypeEnum, callback)` → `window.addEventListener(TypeEnum, event => callback(event.detail))`. Event names (`CustomEventTypeEnum`, flow-graph/src/common/enums.ts:5): `CELL_CLICK '__antv_x6_custom_event_type_cell_click__'`, `NODE_CLICK '..._node_click__'`, `DOUBLE_NODE_CLICK '..._cell_double_click__'`, `EDGE_ADD '__edge_add__'`, `NODE_ADD '__node_add__'`, `NODE_REMOVE '__node_remove__'`, `EDGE_REMOVE '__edge_remove__'`, `TOOL_BAR_SHOW_DAG/SAVE_DAG/EDIT_INPUT_SCHEMA/SUBMIT_DAG_TEST_RUN/EXECUTION_DETAIL`, `SHOW_EXECUTION_RESULT`, `REFRESH_DAG_GRAPH`, plus `HELP/FREEZE_GRAPH/RUNTIME_ERR`.

## Canvas shell, nodes bar, toolbar, widgets, modals
`FlowGraph.vue` layout (flow-graph/src/components/FlowGraph.vue:1): sider `<NodesBar/>` gated by `config.showNodeGroups`, `.toolbar` `<ToolBar/>`, `ref="container"` canvas, plus `NodeDefinitionModal`/`NodeExecutionModal`. `onMounted` runs `saveNodeGroups(queryTemplateNodesUrls)` + `registerEventListener(container)` + `initFlowGraph` when registry non-empty, with a deep `watch` re-init when prototypes arrive and an `opt` watcher refreshing `optConfig[opt]` (flow-graph/src/components/FlowGraph.vue:18).

`NodesBar/index.vue` tabs `Object.values(NodeCategory)` labeled by `getNodeCategoryName`, `@mousedown="startDrag(nodeVO, $event)"` → `flowGraph.addNodeByPrototype(nodeVO.id, event)` (flow-graph/src/components/NodesBar/index.vue:3, flow-graph/src/components/NodesBar/index.vue:122). `NodeVO{id, nodeCategory, name, title, icon}` uses `meta_data.category` for base nodes else `template.name` (flow-graph/src/components/NodesBar/index.vue:106).

| Toolbar button `name` → dispatched event (flow-graph/src/components/ToolBar/index.vue:31) | Visible when |
|---|---|
| `edit` → `TOOL_BAR_EDIT_INPUT_SCHEMA` | `opt !== 'display'` |
| `save` → `TOOL_BAR_SAVE_DAG` | `opt !== 'display'` |
| `submitDagTestRun` → `TOOL_BAR_SUBMIT_DAG_TEST_RUN` | `opt !== 'display'` |
| `toJSON` → `TOOL_BAR_SHOW_DAG` | `opt !== 'display'` |
| `executionDetail` → `TOOL_BAR_EXECUTION_DETAIL` | `opt === 'display'` |
| `refresh` → `SHOW_EXECUTION_RESULT(id)` | `opt === 'display'` |

`ShowDag` shows read-only `mode application/json` + `mode yaml` Codemirror tabs from `JSON.stringify(toJSON(), null, 2)` / `toYaml()` (flow-graph/src/components/ToolBar/ShowDag.vue:24). `SaveDag`/`EditDagMeta` share `getSaveFormSchema()` (two-step `FormStep`: workspace disabled-required, dagName required, alias optional; inputSchema array of `name/type/required/desc` with types `String/Number/Boolean/JSON`) and on OK write back `workspace/dagName/alias/inputSchema`, then `submitDagInfo(submitDagUrl, new DagSubmitParams(workspace, dagName, alias), toYaml())` and dispatch `REFRESH_DAG_GRAPH(descriptor_id)` (flow-graph/src/components/ToolBar/SaveDag.vue:54, flow-graph/src/components/ToolBar/EditDagMeta.vue:64, flow-graph/src/components/ToolBar/data.ts:1). `EditDagMeta` also offers `quickCreate` YAML tab (only when `opt === CREATE`) that `yaml.load`s, requires `workspace/dagName`, defaults `alias 'release'`, and submits raw `yamlCode` (flow-graph/src/components/ToolBar/EditDagMeta.vue:92). `DagTestRun` builds `Number→InputNumber / Boolean→Switch / JSON→Input.TextArea / else Input` fields from `dagBaseInfo.inputSchema`, then `submitDagTask(submitExecuteUrl, new DagSubmitTaskParams(id), form.values)` and on success dispatches `SHOW_EXECUTION_RESULT(execution_id)` (flow-graph/src/components/ToolBar/DagTestRun.vue:48, flow-graph/src/components/ToolBar/DagTestRun.vue:60). `DagExecutionModal` on `TOOL_BAR_EXECUTION_DETAIL` formats `invoke_time_infos[0]` via `moment(...).format('YYYY-MM-DD HH:mm:ss')`, rewrites `jaeger` hosts to `window.location.hostname`, and lists `context` name/value rows with JSON pretty-print + Codemirror drill-down (flow-graph/src/components/ToolBar/DagExecutionModal.vue:42).

Widgets: `CodeEditWidget` props `value/modelValue/fieldProps/codeOptions`, emits `update:modelValue` on Codemirror `change` (flow-graph/src/components/Widget/CodeEditWidget.vue:8); `TreeSelectWidget` props `value/modelValue/fieldProps/treeData`, maps `field-names {children, value, label→title}` with `tree-node-filter-prop="title"` (flow-graph/src/components/Widget/TreeSelectWidget.vue:3).

`NodeDefinitionModal` opens on `NODE_CLICK` only for `CREATE/EDIT`, renders basic tab only for `TEMPLATE_NODE` (else jumps to advanced tab), fills input form from `template.schema` + `getReferences(node.id)` and advanced form from `meta_data.fields` minus `next`, and saves via `updateNodeTaskTitle / updateNodeTaskMappingInfos(formData, oldFormData) / updateNodeTaskOutput / updateNodeTaskData` (flow-graph/src/components/modals/NodeDefinitionModal.vue:170, flow-graph/src/components/modals/NodeDefinitionModal.vue:234). `NodeExecutionModal` opens on `NODE_CLICK` only for `DISPLAY`, showing `name/resourceProtocol/resourceName/status`, `pattern === 'task_sync'` switch, `invoke_time_infos` times, input/output tables, and `inputMappings/outputMappings` source→target tables (flow-graph/src/components/modals/NodeExecutionModal.vue:76). Canvas node view (`shape/NodeTemplate.vue`) reads `getNode().store.data.data.status/name/icon`, prefixes status art with `NodeStatus.prefix "data:image/jpeg;base64,"`, and registers via `Graph.registerVueComponent('vue-node', { template: '<NodeTemplate/>' }, true)` (flow-graph/src/components/shape/NodeTemplate.vue:15, flow-graph/src/components/shape/registerNode.ts:4).

## Listeners and canvas config
`registerEventListener(container)` (flow-graph/src/listener/eventListerer.ts:1): `REFRESH_DAG_GRAPH(id)` sets `opt EDIT + reset + initFlowGraph`; `SHOW_EXECUTION_RESULT(id)` sets `opt DISPLAY + reset + initFlowGraph`; `EDGE_ADD→addEdge`, `EDGE_REMOVE→removeEdge`, `NODE_REMOVE→removeNode(node.id)`; `NODE_ADD` synthesizes `RillNode{id, task: new BaseTask(name=node.getData().name, nodePrototypeId=node.getData().nodePrototype)}` with empty edge lists.

`registerGraphListener(graph, opt)` (flow-graph/src/listener/registerGraphListener.ts:7): hover (non-`DISPLAY`) toggles `.x6-port-body` visibility and a `button-remove` tool; `node:click→NODE_CLICK`, `node:added→NODE_ADD`, `edge:connected→EDGE_ADD` (from `edge.store.data.source/target cell/port`), `node:removed→NODE_REMOVE`, `edge:removed→EDGE_REMOVE`; edges get `vertices + button-remove(distance 20)` on hover; `cell:change:label` syncs `attrs.label.text/tooltip`.

```ts
// flow-graph/src/config/graphConfig.ts:1
grid: { size: 10, visible: false, type: 'doubleMesh', colors '#cccccc' / '#5F95FF factor 4' }
connecting: { anchor: 'center', connectionPoint: 'anchor', allowBlank: false,
  highlight: true, snap: true, createEdge stroke '#5F95FF' classic 8 / manhattan,
  validateConnection: sameView→false, !sourceMagnet→false }
scroller: { enabled: false, autoResize: false }
panning: { enabled: true, eventTypes: ['leftMouseDown','rightMouseDown','mouseWheel'] }
mousewheel: { enabled: true, modifiers: ['ctrl','meta'], minScale: 0.5, maxScale: 2 }
highlighting.magnetAvailable: stroke padding 4 'rgba(223,234,255)'
snapline: true, keyboard: { enabled: true }
```

UUIDs (`flow-graph/src/uitils/uuid.ts:6`): `buildUUID()` emits a dash-stripped v4-style hex string; `buildShortUUID(prefix='')` returns `prefix + '_' + random + unique + time`.

**Covers:** `flow-graph/.env.development`, `flow-graph/.env.docker`, `flow-graph/.env.prod`, `flow-graph/Dockerfile`, `flow-graph/deploy/nginx.conf`, `flow-graph/index.html`, `flow-graph/package.json`, `flow-graph/postcss.config.cjs`, `flow-graph/vite.config.ts`, `flow-graph/src/App.vue`, `flow-graph/src/main.ts`, `flow-graph/src/api/`, `flow-graph/src/common/`, `flow-graph/src/components/`, `flow-graph/src/config/graphConfig.ts`, `flow-graph/src/listener/`, `flow-graph/src/locales/`, `flow-graph/src/models/`, `flow-graph/src/router/`, `flow-graph/src/store/`, `flow-graph/src/uitils/uuid.ts`

Note (truncated in source chunk, not described beyond what is visible): `flow-graph/pnpm-lock.yaml` (lock body cut), `flow-graph/src/common/flowService.ts` tail (`updateOutputMappings` body onward), `flow-graph/src/components/modals/NodeDefinitionModal.vue` tail (`formValuesToJsonSchema` return), `flow-graph/src/components/shape/nodeConfig.ts` (base64 icon payloads), `flow-graph/src/models/X6FlowGraph.ts` tail (`fillDagExecutionInfo`/`fillDagBaseInfo`/`update*` methods).
