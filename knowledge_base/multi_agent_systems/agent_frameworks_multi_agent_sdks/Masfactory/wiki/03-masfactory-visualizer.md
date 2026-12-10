[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# masfactory-visualizer
**In one sentence:** masfactory-visualizer is a VS Code extension that previews MASFactory Python/AML workflows as realtime graphs and tracks run/debug sessions plus human-in-the-loop interactions.
## Key points
- It is a VS Code extension for visualizing, editing, and debugging MASFactory workflows with a realtime graph view for Python code (`README.md:3`, `package.json:4`).
- It registers two commands `masfactory-visualizer.start` and `masfactory-visualizer.openInEditor` and an Activity Bar container `masfactoryVisualizer` with a `Graph Preview` webview (`package.json:28`, `package.json:74`, `package.json:83`).
- Extension activation initializes Tree-sitter WASM in the background, starts a `RuntimeHub` WebSocket server, and injects `MASFACTORY_VISUALIZER_PORT`/`MASFACTORY_VISUALIZER_MODE` into terminals and Python debug configs (`src/extension.ts:17`, `src/extension.ts:20`, `src/extension.ts:27`, `src/extension.ts:33`).
- Document routing sends Python documents to `updateGraph` and JSON/JSONC/AML documents to `updateVibeDocument`, tracking last-active documents for each kind (`src/documents/documentTracker.ts:3`, `src/documents/documentTracker.ts:14`, `src/webview/webviewProvider.ts:53`).
- Static parsing uses web-tree-sitter Python AST plus a `GraphParser` with feature flags `builderFunctions`, `declarativeGraphs`, `nodeTemplates`, `composedGraphInstances` (`src/parser/treeSitter.ts:22`, `src/parser/parser.ts:113`, `src/parser/features.ts:20`).
- Runtime tracing runs over a localhost WebSocket hub that keeps session snapshots, bounded node/flow/log histories, and debug-PID promotion (`src/runtime/runtimeHub.ts:51`, `src/runtime/wsServer.ts:206`, `src/shared/runtimeProtocol.ts:1`).
- The webview host multiplexes panel/sidebar/editor surfaces, posts `vibeDocument`/`update` messages with `protocolVersion`, and handles `vibeSave` with `extraWrites` for imported AML refs (`src/webview/webviewProvider.ts:37`, `src/shared/webviewProtocol.ts:6`, `src/webview/vibeDocumentService.ts:33`).
---
## 1. Packaging, commands and activation
VS Code contribution points are declared in `package.json` (`package.json:18`):

```json
"activationEvents": [
  "onStartupFinished",
  "onLanguage:aml",
  "onWebviewPanel:masfactoryVisualizerEditor",
  "onView:masfactoryVisualizerView",
  "onCommand:masfactory-visualizer.start",
  "onCommand:masfactory-visualizer.openInEditor"
]
```

| Contributes | Value |
|---|---|
| Commands | `masfactory-visualizer.start` → `MASFactory Visualizer: Start Graph Preview` (`package.json:28`); `masfactory-visualizer.openInEditor` → `MASFactory Visualizer: Open Graph in Editor Tab` (`package.json:35`) |
| Languages | `id: aml`, `aliases: [AML, Agent Mark Language]`, `extensions: [.aml]`, `configuration: ./language-configuration-aml.json` (`package.json:46`) |
| Grammars | `language: aml`, `scopeName: text.xml.aml`, `path: ./syntaxes/aml.tmLanguage.json` (`package.json:60`) |
| Editor title menu | `command: masfactory-visualizer.openInEditor`, `when: resourceLangId == python \|\| resourceLangId == json \|\| resourceLangId == jsonc \|\| resourceLangId == aml`, `group: navigation` (`package.json:66`) |
| Activity Bar container | `id: masfactoryVisualizer`, `title: MASFactory Visualizer`, `icon: media/icon.svg` (`package.json:74`) |
| View | `id: masfactoryVisualizerView`, `name: Graph Preview`, `type: webview` (`package.json:83`) |
| Main | `./out/extension.js`, `engines.vscode: ^1.75.0`, `version: 1.0.4` (`package.json:14`) |

Custom colors (`package.json:96`):

| Setting | Type | Default |
|---|---|---|
| `masfactory-visualizer.nodeBackgroundColor` | `string` | `""` — use theme default |
| `masfactory-visualizer.nodeTextColor` | `string` | `""` — use theme default |
| `masfactory-visualizer.nodeBorderColor` | `string` | `""` — use theme default |
| `masfactory-visualizer.edgeColor` | `string` | `""` — use theme default |
| `masfactory-visualizer.useCustomColors` | `boolean` | `false` |

Scripts (`package.json:124`):

```json
"compile": "tsc -p ./",
"build:webview-ui": "npm --prefix webview-ui run build",
"lint": "eslint src",
"test:unit": "mocha \"out/test/**/*.test.js\""
```

## 2. Extension host wiring
`src/extension.ts:13` exports `activate`:

```ts
export async function activate(context: vscode.ExtensionContext) {
```

Verbatim wiring (`src/extension.ts:17`):

```ts
const treeSitterInitPromise = initTreeSitter(context.extensionPath);
const runtimeHub = new RuntimeHub();
context.subscriptions.push(runtimeHub);
void runtimeHub.start().then(() => {
    const port = runtimeHub.getPort();
    if (port) {
        context.environmentVariableCollection.replace('MASFACTORY_VISUALIZER_PORT', String(port));
    }
});
```

Debug injection covers both Python adapter types (`src/extension.ts:33`):

```ts
const pythonDebugTypes = ['python', 'debugpy'];
vscode.debug.registerDebugConfigurationProvider(debugType, {
    resolveDebugConfiguration(_folder, config) {
        const port = runtimeHub.getPort();
        const env = { ...(config.env || {}) } as Record<string, string>;
        if (port) {env.MASFACTORY_VISUALIZER_PORT = String(port);}
        env.MASFACTORY_VISUALIZER_MODE = 'debug';
        return { ...config, env };
    }
});
```

It then wires `registerPythonDebugAdapterTracking({ context, runtimeHub, debugTypes: pythonDebugTypes })` (`src/extension.ts:49`), constructs `new GraphParser()` and `new WebviewProvider(context, parser, runtimeHub, { ensureParserReady: () => treeSitterInitPromise })` (`src/extension.ts:52`), forwards `visualizerUiCommand` to `webviewProvider.handleVisualizerUiCommand(cmd)` (`src/extension.ts:58`), registers `masfactory-visualizer.start` → `createOrShowPanel()` (`src/extension.ts:69`), `masfactory-visualizer.openInEditor` → `openGraphInEditorTab()` (`src/extension.ts:74`), `registerWebviewViewProvider('masfactoryVisualizerView', webviewProvider)` (`src/extension.ts:79`), `registerWebviewPanelSerializer('masfactoryVisualizerEditor', ... restoreEditorPanel ...)` (`src/extension.ts:85`), and `registerDocumentListeners({ context, webviewProvider })` (`src/extension.ts:96`).

## 3. Document routing (Python vs Vibe/AML)
`src/documents/documentTracker.ts:3` classifies Vibe documents:

```ts
function isVibeDocument(document: vscode.TextDocument): boolean {
  const languageId = document.languageId;
  if (languageId === 'json' || languageId === 'jsonc' || languageId === 'aml') {
    return true;
  }
  return document.uri.fsPath.toLowerCase().endsWith('.aml');
}
```

Active-editor, open-document, and edit handlers route Python to `setLastActivePythonDocument`/`updateGraph` and Vibe docs to `setLastActiveVibeDocument`/`updateVibeDocument`, only re-parsing when `isLastActivePythonDocument(doc)` or `isLastActiveVibeDocument(doc)` matches (`src/documents/documentTracker.ts:14`, `src/documents/documentTracker.ts:28`, `src/documents/documentTracker.ts:47`). The same predicate is duplicated in `WebviewProvider` (`src/webview/webviewProvider.ts:21`, `src/webview/webviewProvider.ts:32`).

`WebviewProvider` persists last URIs under `masfactory-visualizer.lastActivePythonDocumentUri` and `masfactory-visualizer.lastActiveVibeDocumentUri` (`src/webview/webviewProvider.ts:45`).

## 4. Python debug tracking
`registerPythonDebugAdapterTracking(args: { context: vscode.ExtensionContext; runtimeHub: RuntimeHub; debugTypes: readonly string[] })` (`src/debug/pythonDebugTracker.ts:5`) keeps `pidByDebugSessionId = new Map<string, number>()` (`src/debug/pythonDebugTracker.ts:7`) and resolves pilot sessions via `runtimeHub.getSessionsSnapshot()` (`src/debug/pythonDebugTracker.ts:19`).

`publishStopped` issues `stackTrace { threadId, startFrame: 0, levels: 1 }`, falls back to `evaluate { expression: '__import__("os").getpid()', context: 'repl', frameId }`, and on `reason == 'exception'` issues `exceptionInfo { threadId }`, then publishes `runtimeDebugStopped { pid, sessionId, reason, description, threadId, allThreadsStopped, location, exception, ts }` (`src/debug/pythonDebugTracker.ts:29`).

Adapter events handled (`src/debug/pythonDebugTracker.ts:146`):

```ts
if (ev === 'process') {
  const pid = asNumber(body?.systemProcessId) ?? asNumber(body?.processId);
  if (pid !== undefined) {
    pidByDebugSessionId.set(debugSession.id, pid);
    runtimeHub.markDebugPid(pid);
```

`stopped` → `publishStopped`, `continued`/`terminated`/`exited` → `publishContinued { type: 'runtimeDebugContinued', pid, sessionId, threadId, allThreadsContinued, ts }`, plus `onWillStopSession` deletes the map entry and `onError` publishes `runtimeLog { level: 'warn', channel: 'system' }` (`src/debug/pythonDebugTracker.ts:162`).

## 5. Static Python graph parser
Tree-sitter bootstrap (`src/parser/treeSitter.ts:22`):

```ts
export async function initTreeSitter(extensionPath: string): Promise<void> {
  const wasmDir = getWasmDir(extensionPath);
  const engineWasmPath = path.join(wasmDir, 'tree-sitter.wasm');
  const pythonWasmPath = path.join(wasmDir, 'tree-sitter-python.wasm');
  await Parser.init({ locateFile: (fileName: string) => path.join(wasmDir, fileName) });
  pythonLanguage = await Language.load(pythonWasmPath);
}
export function createPythonParser(): Parser | null {
```

Parser feature flags (`src/parser/features.ts:20`):

| Flag | Default |
|---|---|
| `builderFunctions` — expand external `def build_xxx(loop/graph, ...)` | `true` |
| `declarativeGraphs` — parse `NodeTemplate(Graph/Loop, nodes=[...], edges=[...])` | `true` |
| `nodeTemplates` — NodeTemplate-based discovery/expansion | `true` |
| `composedGraphInstances` — expand `AdjacencyList/Matrix`, `Horizontal/Vertical` literals | `true` |

Core types (`src/parser/types.ts:8`):

```ts
export interface GraphEdge {
    from: string;
    to: string;
    label?: string;
    keys?: string[];
    keysDetails?: { [key: string]: string };
    lineNumber?: number;
    filePath?: string;
    variableName?: string;
}
export type GraphType =
    | 'HorizontalGraph' | 'VerticalGraph' | 'AdjacencyMatrixGraph'
    | 'AdjacencyListGraph' | 'HubGraph' | 'MeshGraph'
    | 'BrainstormingGraph' | 'RootGraph' | 'Graph' | 'Loop' | 'unknown';
export interface GraphData {
    nodes: string[];
    nodeTypes: { [key: string]: string };
    edges: GraphEdge[];
    subgraphs: { [parent: string]: string[] };
```

Sub-parsers present in the chunk: `astUtils.ts` (`BASE_TYPES = { NONE: 'none', ROOT_GRAPH: 'RootGraph', GRAPH: 'Graph', LOOP: 'Loop' }`, `GRAPH_BASE_TYPES = ['Graph','RootGraph','Loop']`, `extractMethodCall`, `parseDictArgument`, `parseKeysArgument`) (`src/parser/astUtils.ts:119`); `buildMethodParser.ts` (`findBuildMethodAndBaseType(node: TSNode): BuildMethodInfo`, `parseBuildMethod(..., ControlFlowContext)`, default `iterations = 3`, `conditionValue = true`) (`src/parser/buildMethodParser.ts:29`); `builderFunctionParser.ts` (`detectBuilderFunction`, `parseBuilderFunction`, first-param types `['Loop','Graph','RootGraph','HubGraph','MeshGraph']`) (`src/parser/builderFunctionParser.ts:30`); `chainedCallParser.ts` (`EDGE_CREATION_METHODS = ['create_edge','edge_from_entry','edge_to_exit','edge_from_controller','edge_to_controller','edge_to_terminate_node']`, `findEdgeCreationCall`, `findCallInAttributeChain`) (`src/parser/chainedCallParser.ts:8`); `declarativeParser.ts` (`isDeclarativeGraphCall`, only simple literals `list/tuple/dict/None/string/int`) (`src/parser/declarativeParser.ts:1`); `edgeParser.ts` (`EdgeParseContext { edges, variableToNodeName, nodes, subgraphParents, literalValues, lineOffset, features }`, `parseCreateEdge`, `parseEdgeFromEntry/ToExit/FromController`) (`src/parser/edgeParser.ts:5`); `nodeParser.ts` (`LOOP_TYPES`, `GRAPH_TYPES`, `NodeParseContext`, `isLoopType`/`isGraphType`) (`src/parser/nodeParser.ts:8`); `moduleLevelParser.ts` (`parseModuleLevel`, `parseFunctionBody`, `parseStatementsWithRootGraph`) (`src/parser/moduleLevelParser.ts:99`); `rootGraphFinder.ts` (`isRootGraphCallee` accepts `RootGraph/Graph/Loop` plus `masfactory.*`, rank RootGraph 3 > Loop 2 > Graph 1, `findRootGraphVariable`, `findFunctionWithRootGraph`) (`src/parser/rootGraphFinder.ts:9`); `templateParser.ts` (`tryParseNodeTemplateAssignment(leftVarText, callNode, code)`, `ParsedNodeTemplate { templateName, nodeClass, baseKind: 'Graph'|'Loop'|'Node', nodesArg, edgesArg, pullKeys, pushKeys, attributes, buildFunc }`) (`src/parser/templateParser.ts:117`); `componentParser.ts` (`parseComponentStructure(componentCode, componentClassName)`, `parseTemplateStructure`, `parsedMethodName: 'build'|'__init__'`) (`src/parser/componentParser.ts:7`); `graphInstanceExpander.ts` (`expandComposedGraphInstances`, static-literal only, synthesizes `${node}_entry`/`_exit`/`_aggregator_*`) (`src/parser/graphInstanceExpander.ts:157`).

`GraphParser` entry (`src/parser/parser.ts:113`):

```ts
export class GraphParser {
    private componentCache: Map<string, ComponentStructure | null> = new Map();
    setFeatures(features?: ParserFeatures | null): void {
    setFileReader(reader: FileReaderCallback, workspaceRoot: string): void {
    async getComponentStructure(nodeType: string, ctx?: ResolutionContext): Promise<ComponentStructure | null> {
    async getComponentStructureByPythonPath(pythonPath: string, ctx?: ResolutionContext): Promise<ComponentStructure | null> {
```

Cache key is `` `${absoluteFilePath}::${exportedSymbolName}` `` (`src/parser/parser.ts:120`); `FileReaderCallback = (filePath: string) => Promise<string | null>` (`src/parser/parser.ts:107`).

## 6. Cross-file imports and component expansion
`parseImports(rootNode, code): Map<string, ImportInfo>` handles `import xxx as yyy`, `from xxx import YYY`, and `from xxx import (YYY, ZZZ as AAA)` with `ImportInfo { modulePath, className, alias?, isModule? }` (`src/parser/importResolver.ts:17`). `modulePathToFilePaths(modulePath, workspaceRoot)` tries `a/b.py`, `a/b/__init__.py`, `src/a/b.py`, `src/a/b/__init__.py` (`src/parser/importResolver.ts:99`).

Classification lists (`src/parser/importResolver.ts:122`):

```ts
const BASE_FRAMEWORK_TYPES = ['Loop','Graph','RootGraph','Node','Agent','SingleAgent','CustomNode','LogicSwitch','AgentSwitch'];
```

`isBaseFrameworkType`, `isCompositeComponent` (true for `GRAPH_STRUCTURE_TYPES` or `*Graph/*Loop/*Workflow` suffix unless base primitive), and `hasInternalStructure` govern whether a node type is expanded via cross-file `parseComponentStructure` (`src/parser/importResolver.ts:159`).

## 7. Runtime bridge and WebSocket server
`RuntimeHub extends EventEmitter` (`src/runtime/runtimeHub.ts:51`) owns `new SimpleWebSocketServer({ host: '127.0.0.1', port: 0 })` (`src/runtime/runtimeHub.ts:74`), `start(): Promise<void>` then `emitState()` plus `runtimeLog { message: '[runtime] WebSocket server listening on ${port}' }` (`src/runtime/runtimeHub.ts:87`), `getPort(): number | null` (`src/runtime/runtimeHub.ts:110`), `markDebugPid(pid)` promoting matching sessions to `mode: 'debug'` with `runtimeAutoTab { tab: 'debug' }` (`src/runtime/runtimeHub.ts:122`), `subscribe(sessionId, subscriberId)` sending `{ type: 'SUBSCRIBE' }` (`src/runtime/runtimeHub.ts:159`), and `sendHumanResponse(sessionId, requestId, content)` sending `{ type: 'INTERACT_RESPONSE', requestId, content }` (`src/runtime/runtimeHub.ts:183`). Bounded histories: `nodeEventHistoryMax = 1500`, `flowHistoryMax = 2000`, `programLogHistoryMax = 800` (`src/runtime/runtimeHub.ts:56`).

`SimpleWebSocketServer` is a minimal `http`-upgrade implementation: `makeAcceptValue` (SHA1 + `258EAFA5-E914-47DA-95CA-C5AB0DC85B11`), `encodeFrame`/`tryDecodeFrame`, `WsConnection { sendText, sendJson, close }`, `listen(): Promise<number>`, non-WebSocket upgrade returns `426 Upgrade Required` (`src/runtime/wsServer.ts:1`, `src/runtime/wsServer.ts:91`, `src/runtime/wsServer.ts:206`).

## 8. Shared protocols
`PROTOCOL_VERSION = 1`; missing or `<=1` accepted, newer throws `Unsupported protocolVersion ${v} (supported <= 1). Please update masfactory-visualizer.` (`src/shared/protocolVersion.ts:1`).

`VisualizerMode = 'debug' | 'run' | 'unknown'`; `VisualizerSession { id, pid: number | null, graphName: string | null, mode, connectedAt, lastSeenAt, subscribed: boolean }` (`src/shared/runtimeProtocol.ts:1`).

| `RuntimeUiMessage.type` | Key fields |
|---|---|
| `runtimeState` | `port: number \| null`, `sessions: VisualizerSession[]` |
| `runtimeHumanRequest` | `sessionId, requestId, prompt, ts, node?, field?, description?` |
| `runtimeHistory` | `sessionId, nodeEvents[{node, event: start\|end\|error}]` |
| `runtimeDebugStopped` | `pid, reason, location{path,line,column,name}, exception{id,description,details}` |
| `runtimeDebugContinued` | `pid, threadId?, allThreadsContinued?` |
| `runtimeAutoTab` | `tab: debug\|run, sessionId` |
| `runtimeDebugGraph` | `sessionId, graph: unknown` |
| `runtimeNodeEvent` | `sessionId, node, event, runId?, inputs?, outputs?, metrics?, error?` |
| `runtimeLog` | `level: info\|warn\|error, message, channel?: program\|system` |
| `runtimeFlow` | `sessionId, kind, from?, to?, node?, keys?, keysDetails?` |
| `runtimeTrace` | `sessionId, dir: in\|out, messageType, payload?` |

Webview protocol (`src/shared/webviewProtocol.ts:6`): inbound `VibeDocumentMessage { type:'vibeDocument', documentUri, fileName, text, languageId?, amlGraphId?, implementationGraphs?, implementationTargets?, importedDocuments? }`, `PreviewUpdateMessage { type:'update', protocolVersion?, data, settings?, documentUri, conditionVariables?, loopControls?, loopIterations?, adjacencyGraphControls? }`, `PreviewClearMessage { type:'clear' }`, `UiSetActiveTabMessage { tab: preview\|debug\|run\|drag\|vibe }`; outbound `navigateToLine{uri,lineNumber}`, `conditionChanged{conditions}`, `loopIterationsChanged{loopIterations}`, `adjacencyGraphChanged{graphVariable, edges[{from:number,to:number}]}`, `templateSelectionChanged`, `refreshGraph`, `resetViewState`, `webviewReady`, `runtimeWebviewReady`, `runtimeSubscribe/Unsubscribe/OpenSession{sessionId}`, `runtimeHumanResponse{sessionId,requestId,content}`, `runtimeExportSession{format: json\|markdown}`, `openFileLocation{filePath,line?,column?,targetTab?,amlGraphId?}`, `vibeSave{documentUri,text,extraWrites?: [{documentUri?,filePath?,text}]}`, `vibeReload{documentUri}`. Parsers: `parseRuntimeMessage`, `parseWebviewOutboundMessage`, `parseAppInboundMessage` (which calls `assertSupportedInboundProtocol`).

## 9. Webview host services
`WebviewProvider implements vscode.WebviewViewProvider` (`src/webview/webviewProvider.ts:37`) composes `ControlFlowStateStore`, `VibeDocumentService`, `PreviewGraphService`, and optional `RuntimeSessionPanelManager`, fanning out `runtimeHub.on('uiMessage', ... postToAllWebviews ...)` (`src/webview/webviewProvider.ts:52`). `updateVibeDocument` posts `{ type:'vibeDocument', documentUri, fileName: path.basename(...), text, languageId, amlGraphId }` then, for AML docs, awaits `previewGraph.resolveAmlPreviewData(document)` and reposts with `implementationGraphs/Targets/importedDocuments` when non-empty (`src/webview/webviewProvider.ts:97`).

`VibeDocumentService.save(webview, {documentUri, text, extraWrites})` replaces the full range via `WorkspaceEdit` then saves, iterates `extraWrites`, and replies `{ type:'vibeSaveResult', documentUri, ok, error? }`; `reload({documentUri})` reopens via `vscode.workspace.openTextDocument(vscode.Uri.parse(uriStr))` (`src/webview/vibeDocumentService.ts:33`).

`ControlFlowStateStore` keys `masfactory-visualizer.loopIterationsByUri`, `.conditionValuesByUri`, `.templateSelectionByUri`, with per-view `panel/sidebar` maps; `setViewLoopIterations(uri, kind, loopIterations, maxIterations)` clamps `Math.max(1, Math.min(maxIterations, Math.floor(numeric)))` and mirrors to global config (`src/webview/controlFlowStateStore.ts:12`).

`buildWebviewHtml({webview, extensionPath, extensionUri, bootstrap})` loads `media/webview-ui/index.html` (fallback build hint `cd masfactory-visualizer/webview-ui; npm install; npm run build`), injects CSP `default-src 'none'; img-src ...; style-src ... 'unsafe-inline'; script-src 'nonce-...'`, `window.__MASFACTORY_VISUALIZER_BOOTSTRAP`, `window.__MASFACTORY_VISUALIZER_META={version}`, rewrites `src/href` via `webview.asWebviewUri`, and nonces all scripts (`src/webview/webviewHtml.ts:53`). `registerWebviewMessageHandling({context, webview, subscriberId, handlers})` dispatches all outbound types to `WebviewMessageHandlers` (`src/webview/webviewMessageRouter.ts:51`); `parseWebviewMessage` is `parseWebviewOutboundMessage` (`src/webview/webviewMessages.ts:5`). `graphMerge.ts` merges component-like structures with `MergePrefixedStructureMode = 'replace'|'add'` (`src/webview/graphMerge.ts:3`); `openFileLocation.ts` opens file/line targets (`src/webview/openFileLocation.ts:1`); `runtimeSessionPanelManager.ts` owns per-session panels (`src/webview/runtimeSessionPanelManager.ts:1`).

## 10. Webview UI (Vue + Cytoscape + stores)
`webview-ui/src/App.vue:2` composes five tabs plus session/chat surfaces:

```ts
import PreviewTab from './components/PreviewTab.vue';
import DebugTab from './components/DebugTab.vue';
import RunTab from './components/RunTab.vue';
import DragTab from './components/DragTab.vue';
import VibeTab from './components/VibeTab.vue';
import SessionDetail from './components/SessionDetail.vue';
import HumanChatPopup from './components/HumanChatPopup.vue';
```

It uses `useUiStore/useRuntimeStore/useVibeStore/usePreviewStore`, bridges via `onVsCodeMessage/postMessage` and `dispatchVsCodeMessage`, and derives `chatSessionIds/chatCandidateIds/chatBadgeCount` from `runtime.sessions/humanRequests/humanChats` (`webview-ui/src/App.vue:10`).

Component files present (line counts from chunk): `PreviewTab.vue` (1791 lines), `VibeTab.vue` (1810), `VibeGraphEditor.vue` (1833), `SessionDetail.vue` (1057), `RuntimeGraphView.vue` (639), `RunTab.vue` (492), `HumanChatPopup.vue` (496), `NodeDetail.vue` (629), `DebugTab.vue` (361), `HumanChatThread.vue` (326), `ChatSessionPicker.vue` (300), `KeyValueEditor.vue` (404), `JsonTree.vue` (174), `SessionBottomPane.vue` (806), `HumanChatPanel.vue` (57), `DragTab.vue` (8). Stores: `preview.ts` (402), `runtimeStore.ts` (674), `runtimeNormalizeGraph.ts` (294), `runtimeTypes.ts` (193), `vibeStore.ts` (1077), `vibeModel.ts` (315), `vibeTypes.ts` (113), `ui.ts` (87), `runtime.ts` (16), `vibe.ts` (14). Rendering/graph utils: `cyGraphRenderer.ts` (258), `cyLayoutPipeline.ts` (78), `cyDagre.ts` (20), `cyViewport.js` (94), `cyLayoutFallback.js` (121), `cyVisibilityObserver.ts` (100), `graphAttrsOverlay.ts` (269), `previewElements.js` (13), `previewStyles.ts` (297), `smartLayout.ts` (441), `vibeElements.js` (317), `vibeAutoLayout.js` (80), `vibeEditorHelpers.ts` (77), `vibeValidation.js` (613), `vibeGraphDesignV4.js` (505), `amlGraphDesign.ts` (1383), `runtimeSessionExport.js` (402). Bridge: `bridge/dispatch.ts` (176), `bridge/vscode.ts` (56), `bridge/protocol.ts` (11). Full bodies for these large UI files were truncated in the chunk (see note), so only file presence and `App.vue` wiring above are claimed.

AML editor config (`language-configuration-aml.json:2`):

```json
"comments": { "blockComment": ["<!--", "-->"] },
"brackets": [["<", ">"]]
```

`src/test/amlSupport.test.ts:1` asserts AML language/grammar contribution, `vibeDocument` metadata round-trip (`languageId`, `amlGraphId`, `implementationGraphs/Targets`, `importedDocuments`), `openFileLocation{targetTab: drag, amlGraphId}`, `vibeSave{extraWrites}`, and that `PreviewGraphService.resolveAmlPreviewData` waits for `ensureParserReady` before `getComponentStructureByPythonPath`.

## Truncation note
The chunk truncates bodies for long files; do not infer beyond visible excerpts. Cut or partially visible: `package-lock.json`, `webview-ui/package-lock.json`, `src/parser/buildMethodParser.ts`, `src/parser/builderFunctionParser.ts`, `src/parser/componentParser.ts`, `src/parser/declarativeParser.ts`, `src/parser/edgeParser.ts`, `src/parser/graphInstanceExpander.ts`, `src/parser/moduleLevelParser.ts`, `src/parser/nodeParser.ts`, `src/parser/parser.ts`, `src/runtime/runtimeHub.ts`, `src/shared/webviewProtocol.ts`, `src/webview/previewGraphService.ts`, `src/webview/webviewProvider.ts`, `webview-ui/src/App.vue`, `webview-ui/src/components/PreviewTab.vue`, `VibeTab.vue`, `VibeGraphEditor.vue`, `SessionDetail.vue`, `RuntimeGraphView.vue`, `RunTab.vue`, `HumanChatPopup.vue`, `NodeDetail.vue`, `webview-ui/src/stores/vibeStore.ts`, `preview.ts`, `runtimeStore.ts`, `webview-ui/src/utils/amlGraphDesign.ts`, `vibeValidation.js`, `vibeGraphDesignV4.js`.

**Covers:** `masfactory-visualizer/README.md`, `package.json`, `language-configuration-aml.json`, `syntaxes/aml.tmLanguage.json`, `src/extension.ts`, `src/documents/documentTracker.ts`, `src/debug/pythonDebugTracker.ts`, `src/parser/astUtils.ts`, `src/parser/buildMethodParser.ts`, `src/parser/builderFunctionParser.ts`, `src/parser/chainedCallParser.ts`, `src/parser/componentParser.ts`, `src/parser/declarativeParser.ts`, `src/parser/edgeParser.ts`, `src/parser/features.ts`, `src/parser/graphInstanceExpander.ts`, `src/parser/importResolver.ts`, `src/parser/moduleLevelParser.ts`, `src/parser/nodeParser.ts`, `src/parser/parser.ts`, `src/parser/rootGraphFinder.ts`, `src/parser/templateParser.ts`, `src/parser/treeSitter.ts`, `src/parser/types.ts`, `src/runtime/runtimeHub.ts`, `src/runtime/wsServer.ts`, `src/shared/protocolVersion.ts`, `src/shared/runtimeProtocol.ts`, `src/shared/webviewProtocol.ts`, `src/webview/controlFlowStateStore.ts`, `src/webview/graphMerge.ts`, `src/webview/openFileLocation.ts`, `src/webview/previewGraphService.ts`, `src/webview/runtimeSessionPanelManager.ts`, `src/webview/vibeDocumentService.ts`, `src/webview/webviewHtml.ts`, `src/webview/webviewMessageRouter.ts`, `src/webview/webviewMessages.ts`, `src/webview/webviewProvider.ts`, `src/test/amlSupport.test.ts`, `webview-ui/src/App.vue`, `webview-ui/src/components/`, `webview-ui/src/stores/`, `webview-ui/src/utils/`, `webview-ui/src/bridge/`
