> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# js_modules
**In one sentence:** `js_modules/` is the TypeScript/React frontend for Dagster — a Yarn-workspaces monorepo (`app-oss`, `ui-core`, `ui-components`, `dg-docs-components`, `eslint-config`) that builds a Next.js static export and ships it inside `dagster-webserver`.
## Key points
- `js_modules/` holds the Dagster frontend application built with TypeScript and React, split into `app-oss`, `ui-core`, `ui-components`, and `eslint-config` packages (`js_modules/README.md:5-10`).
- The Yarn workspaces root declares `packages: ["app-oss", "dg-docs-components", "eslint-config", "ui-core", "ui-components"]` with `packageManager: yarn@4.12.0` and `engines: {node: ">=20.x"}` (`js_modules/package.json:17-30`).
- `app-oss` is a thin Next.js wrapper serving as the app root; `ui-core` holds main components/routes, `ui-components` is the design-system library, and `dg-docs-components` holds `dg docs` site components (`js_modules/README.md:7-10`, `js_modules/dg-docs-components/README.md:1-3`, `js_modules/ui-components/README.md:1-5`).
- `app-oss/build.sh` runs `npx next build`, then `node replace-asset-prefix.js`, then copies `build/` into `python_modules/dagster-webserver/dagster_webserver/webapp` plus `graphiql` vendor assets and `csp-header.txt` (`js_modules/app-oss/build.sh:6-20`).
- `App.tsx` bootstraps via `extractInitializationData()` (`pathPrefix`, `telemetryEnabled`, `liveDataPollRate`, `instanceId`), builds `apolloLinks = [logLink, createErrorLink(true), timeStartLink]` optionally prepending `telemetryLink(pathPrefix)`, and mounts `RecoilRoot > LiveDataPollRateContext > AppProvider > AppLayout > ContentRoot + CommunityNux` (`js_modules/app-oss/src/App.tsx:19-55`).
- `ui-core/codegen.ts` generates GraphQL artifacts from `schema: './src/graphql/schema.graphql'` and `documents: ['src/**/*.tsx']` into `src/graphql/types.ts`, `src/graphql/builders.ts`, per-operation `*.types.ts` (`near-operation-file`), and `client.json` persisted-query ids (`js_modules/ui-core/codegen.ts:5-34`).
- The shared ESLint flat config exports 5 `dagster-rules/*: error` rules (`missing-graphql-variables-type`, `no-oss-imports`, `no-apollo-client`, `no-react-router-route`, `missing-shared-import`) plus import-order, `no-default-export`, restricted-import, React-hooks, and Prettier rules (`js_modules/eslint-config/index.js:44-49`, `js_modules/eslint-config/index.js:56-114`).
---
## Workspace root and toolchain
Yarn workspaces root (`js_modules/package.json:1-39`):

```json
"workspaces": {"packages": ["app-oss", "dg-docs-components", "eslint-config", "ui-core", "ui-components"]},
"packageManager": "yarn@4.12.0",
"engines": {"node": ">=20.x"}
```

| File | Job in this component |
|---|---|
| `js_modules/Makefile:1-15` | `dev_webapp`, `ts`, `tsgo`, `lint`, `test`/`jest` fan-out to `app-oss`/`ui-core`/`ui-components` workspaces |
| `js_modules/.yarnrc.yml:1-10` | `nodeLinker: node-modules`, `nmHoistingLimits: none`, `compressionLevel: mixed`, `plugin-engines` plugin |
| `js_modules/.yarn/patches/dagre-npm-0.8.5-f3eb4059c5.patch:1-39` | Patches `dagre` layout: adds `clusterpaddingtop`/`clusterpaddingbottom` graph attrs/defaults and guards `if (!node) {return}` / `try {g.node(v).order = i} catch(e){}` |
| `js_modules/tox.ini:1-14` | `yarn install` + `python ../scripts/generate_graphql.py` + `tsgo` + `lint:ci` + `jest-all-silent` + `git diff --exit-code` |
| `js_modules/pyproject.toml:1-17` | Tox-only wrapper pulling editable `dagster`, `dagster-pipes`, `dagster-shared`, `dagster-graphql`, `dagster-slack`, `dagster-webserver` because `generateGraphQLTypes.ts` shells out to `dagster-graphql` |
| `js_modules/claude.md:1-10` | `.oss.tsx` vs `.cloud.tsx` shared-component convention; run tests via `cd $DAGSTER_GIT_REPO_DIR/js_modules/ui-core` then `yarn jest` |

Verbatim `Makefile` targets (`js_modules/Makefile:1-15`):

```
dev_webapp:
	NEXT_PUBLIC_BACKEND_ORIGIN="http://127.0.0.1:3333" yarn workspace @dagster-io/app-oss start
ts:
	yarn workspace @dagster-io/app-oss ts && yarn workspace @dagster-io/ui-core ts && yarn workspace @dagster-io/ui-components ts
lint:
	yarn workspace @dagster-io/app-oss lint && yarn workspace @dagster-io/ui-core lint && yarn workspace @dagster-io/ui-components lint
test:
	yarn workspace @dagster-io/ui-core jest-all-silent && yarn workspace @dagster-io/ui-components jest-all-silent
```

OSS/Copybara note: sub-packages are registered in root `package.json`; OSS stand-ins `package.oss.json`, `.yarnrc.oss.yml`, `yarn.oss.lock` are renamed back by Copybara when syncing to public `dagster-io/dagster` (`js_modules/README.md:14-22`).

## app-oss — Next.js OSS shell
`app-oss/package.json:1-25` declares `name: @dagster-io/app-oss`, deps `next ^15.5.15`, `react ^18.3.1`, `react-router ^5.3.4`, `recoil ^0.7.7`, `@dagster-io/ui-core/workspace:*`, `@dagster-io/ui-components/workspace:*`, `@dagster-io/dg-docs-components/workspace:*`, scripts `start: next dev`, `build: ./build.sh`, `ts: tsc -p .`, `lint: eslint src/ --fix`.

`next.config.js` essentials (`js_modules/app-oss/next.config.js:8-63`):

```js
output: 'export',
transpilePackages: ['@dagster-io/ui-components', '@dagster-io/ui-core', '@dagster-io/dg-docs-components'],
assetPrefix: 'BUILDTIME_ASSETPREFIX_REPLACE_ME',
// webpack: config.resolve.fallback = {fs: false, module: false}
// dev rewrites fallback: [{source: '/graphql', destination: `${process.env.NEXT_PUBLIC_BACKEND_ORIGIN}/graphql`}, {source: '/:path*', destination: '/'}]
// prod: {distDir: 'build'}
```

`replace-asset-prefix.js` walks `build/` and in every `*.js` replaces `"BUILDTIME_ASSETPREFIX_REPLACE_ME` with `(() => {if (typeof window === "undefined") {return self.location.pathname.split("/_next/")[0]} return self.__webpack_public_path__ || "";})() + "` (`js_modules/app-oss/replace-asset-prefix.js:21-35`).

Init data (`js_modules/app-oss/src/extractInitializationData.ts:1-30`):

```ts
export const ELEMENT_ID = 'initialization-data';
export const PREFIX_PLACEHOLDER = '__PATH_PREFIX__';
export const TELEMETRY_PLACEHOLDER = '__TELEMETRY_ENABLED__';
export const LIVE_DATA_POLL_RATE_PLACEHOLDER = '__LIVE_DATA_POLL_RATE__';
export const INSTANCE_ID_PLACEHOLDER = '__INSTANCE_ID__';
export const extractInitializationData = (): {pathPrefix: string; telemetryEnabled: boolean; liveDataPollRate?: number; instanceId: string}
```

When `telemetryEnabled` it appends `<script src="https://dagster.io/oss-telemetry.js" defer async>` to `document.head` (`js_modules/app-oss/src/extractInitializationData.ts:32-36`).

`_document.tsx` injects `window.__webpack_public_path__ = "__PATH_PREFIX__"`, `__webpack_nonce__`, a `type="application/json"` node `id={ELEMENT_ID}` with `{pathPrefix, telemetryEnabled, liveDataPollRate, instanceId}`, manifest/favicon links with `prefix`, and dev-only CSP meta from `csp-header-dev.txt` (`js_modules/app-oss/src/pages/_document.tsx:15-50`).

| `App.tsx` config field | Value |
|---|---|
| `apolloLinks` | `[logLink, createErrorLink(true), timeStartLink]` + `telemetryLink(pathPrefix)` unshifted when enabled (`js_modules/app-oss/src/App.tsx:21-25`) |
| `basePath` | `pathPrefix` |
| `origin` | `process.env.NEXT_PUBLIC_BACKEND_ORIGIN \|\| document.location.origin` |
| `statusPolling` | `new Set(['code-locations', 'daemons'])` |
| `idempotentMutations` | `false` |
| `LiveDataPollRateContext` | `liveDataPollRate ?? 2000` |

`index.tsx` uses `dynamic(() => import('../App'), {ssr: false})` and `router.beforePopState(() => false)` to disable Next.js client routing (`js_modules/app-oss/src/pages/index.tsx:7-18`).

Telemetry gate (`js_modules/app-oss/src/telemetryLink.tsx:4-28`):

```ts
const TELEMETRY_WHITELIST = new Set(['PipelineExplorerRootQuery','PipelineRunsFeedRootQuery','RunRootQuery','RunsRootQuery','ScheduleRootQuery','SensorRootQuery','PaginatedAssetKeysQuery','AssetEventsQuery']);
export const telemetryLink = (pathPrefix: string) => new ApolloLink((operation, forward) => forward(operation).map((data) => {...logTelemetry(pathPrefix, TelemetryAction.GRAPHQL_QUERY_COMPLETED, {operationName, elapsedTime})...}));
```

`CommunityNux.tsx` shows a `Dialog{width: '680px'}` only on `http://127.0.0.1`/`http://localhost`, after `TIMEOUT = 1000`ms, when `useStateWithStorage('communityNux')` not dismissed and `shouldShowNux` query true; form validates via `isEmail(email)`, then swaps to `RecaptchaIFrame` at `//dagster.io/dagit_iframes/community_nux?email=&newsletter=`; dismiss calls `dissmissInBrowser('1')` + `setNuxSeen` mutation (`js_modules/app-oss/src/NUX/CommunityNux.tsx:20-55`, `js_modules/app-oss/src/NUX/CommunityNux.tsx:52-62`).

## dg-docs-components — `dg docs` rendering library
`package.json: name @dagster-io/dg-docs-components`, deps `clsx`, `highlight.js`, `react-markdown`, `remark-gfm`, `strip-markdown`, peer `react ^18.3.1` (`js_modules/dg-docs-components/package.json:1-20`).

Core types (`js_modules/dg-docs-components/src/types.ts:5-31`):

| Type | Fields |
|---|---|
| `Contents = Package[]` | — |
| `Package` | `name: string; componentTypes: ComponentType[]` |
| `ComponentType` | `name, example: string, schema: string, description: string\|null, owners: string[], tags: string[], isAppManaged?: boolean` |
| `DocsLinkProps` | `key: string; href: string; className?: string; children: ReactNode` |

- `ComponentDetails({config}: {config: ComponentType})` renders `ComponentHeader(descriptionStyle="full")` + `#scaffolding`/`#schema`/`#example` sections with `ComponentScaffolding(componentName)`, `ComponentSchema(schema)`, `ComponentExample(yaml)` (`js_modules/dg-docs-components/src/ComponentDetails.tsx:8-22`).
- `ComponentScaffolding({componentName}: {componentName: string})` builds verbatim `const command = \`dg scaffold defs ${componentName} {component_name}\`` with `CopyButton(content={command})` (`js_modules/dg-docs-components/src/ComponentScaffolding.tsx:4-10`).
- `ComponentExample({yaml}: {yaml: string})` calls `hljs.highlight(yaml, {language: 'yaml'})` after `hljs.registerLanguage('yaml', hljsYaml)` (`js_modules/dg-docs-components/src/ComponentExample.tsx:10-18`).
- `ComponentSchema({schema}: {schema: string})` does `JSON.parse(schema)`, returns `<div>Invalid schema</div>` on failure, else `<SchemaRoot schema defs={jsonSchema.$defs}>` with expandable `Property` rows showing `description`, `default` (unless `__DAGSTER_UNSET_DEFAULT__`), first `examples`, `required` tag, `$ref`/`type`/`anyOf` resolution via `TypeTag`/`ArrayTag` (`js_modules/dg-docs-components/src/ComponentSchema.tsx:12-45`).
- `ComponentHeader({config, descriptionStyle}: {config: ComponentType; descriptionStyle: 'truncated'|'full'})` truncates via `markdownToPlaintext(description).split('\n\n').find(...)`, strips links via `componentsMinusLinks`, renders badge via `useComponentBadge()` and `ComponentTags({owners, tags})` (`js_modules/dg-docs-components/src/ComponentHeader.tsx:12-35`).
- `PackageTree({contents, loading, pathname, renderLink})` parses `pathname.split('/').slice(2)` into `{selectedPkg, selectedComponent}`, tracks `expandedPkgs: Set<string>`, search `Jump to…` input, links `/packages/${pkg.name}` and `/packages/${pkg.name}/${componentType.name}` (`js_modules/dg-docs-components/src/PackageTree.tsx:16-45`).
- `CopyButton({content}: {content: string})` uses `navigator.clipboard.writeText(content)`, `copied` reset after `2000`ms (`js_modules/dg-docs-components/src/CopyButton.tsx:6-20`).

## eslint-config — shared flat config + custom rules
`index.js` composes `tseslint.configs.recommended`, `reactPlugin.configs.flat.recommended`, `jsx-runtime`, `jestPlugin.configs['flat/recommended']`, then a main block with 7 plugins and Prettier-last override (`js_modules/eslint-config/index.js:1-25`).

Enforced Dagster rules (`js_modules/eslint-config/index.js:44-49`, `js_modules/eslint-config/rules/index.js:4-14`):

| Rule | Source file | Behavior |
|---|---|---|
| `dagster-rules/missing-graphql-variables-type` | `rules/missing-graphql-variables-type.js:12-30` | On `useQuery/useMutation/useSubscription/useLazyQuery<T>` appends `Variables` (`SomeQuery` → `SomeQueryVariables`), autofixes import + type arg |
| `dagster-rules/no-oss-imports` | `rules/no-oss-imports.js:15-35` | Forbids relative `*.oss` imports (`startsWith('.') && endsWith('.oss')`), autofixes to `shared/` absolute path |
| `dagster-rules/no-apollo-client` | `rules/no-apollo-client.js:8-25` | Forbids `from '@apollo/client'`, autofixes to relative `src/apollo-client/index.tsx` or `@dagster-io/ui-core/apollo-client` |
| `dagster-rules/no-react-router-route` | `rules/no-react-router-route.js:8-30` | Forbids `Route` from `react-router-dom`, autofixes to `@dagster-io/ui-core/app/Route` |
| `dagster-rules/missing-shared-import` | `rules/missing-shared-import.js:20-45` | `shared/` imports must match `/\.oss$/`; also rewrites `js_modules/ui-core/src` → `shared` |

Other highlights (`js_modules/eslint-config/index.js:50-114`): `import/no-cycle: [error, {ignoreExternal: true}]`, `import/no-default-export: error`, `import/order` grouped `builtin/external/internal/sibling+parent/index/unknown` alphabetized, `no-unused-vars: off` + `unused-imports/no-unused-imports|vars: error`, `no-restricted-imports` banning `@blueprintjs/*`, `graphql-tag`, bare `lodash`, `moment`/`moment-timezone`, `no-restricted-properties/globals` banning `window.open`/`open` (“use `useOpenInNewTab`”), `@typescript-eslint/no-non-null-assertion: error`, `react-hooks/rules-of-hooks|exhaustive-deps: error`, `prettier/prettier: error`.

## ui-components — design-system library
Published (not for external use) component library; usage is global CSS + named imports (`js_modules/ui-components/README.md:8-25`):

```jsx
import '@dagster-io/ui-components/src/blueprint.css';
import '@dagster-io/ui-components/src/components/index.css';
import {Box, Button, Color, Icon} from '@dagster-io/ui-components';
```

- Rollup splits heavy components into separate bundles (`input` list in `rollup.config.mjs`) to avoid blowing up consumer builds (`js_modules/ui-components/README.md:20-24`).
- Storybook (`stories: ['../src/**/*.stories.tsx']`, `@storybook/react-vite`, `assetsInlineLimit: 0` so `Icon` CSS masks keep file paths) with `MemoryRouter + Toaster` decorator and `light/dark/system(+NoRedGreen)` themes (`js_modules/ui-components/.storybook/main.mjs:12-30`, `js_modules/ui-components/.storybook/preview.tsx:10-28`).
- Jest maps CSS to `identity-obj-proxy` and assets to basename stub via `jest/fileTransformer.js: process(_src, filename)` (`js_modules/ui-components/jest.config.js`, `js_modules/ui-components/jest/fileTransformer.js:3-6`).
- Recent `CHANGES.md:1.5.0` themes: replace Blueprint `Select/Suggest/Radio/TagInput/Popover/Spinner` with custom/Radix, remove `styled-components`, finish CSS-Modules migration, add `Text/Heading/Code/RadioTags` + virtualized `Select` list (`js_modules/ui-components/CHANGES.md:1-18`).

Representative components in chunk: `Box`, `Button`, `Dialog`, `Select(276 lines)`, `TokenizingField(537 lines)`, `TagSelector`, `VirtualizedTable`, `MiddleTruncate({text, showTitle})`, `ConfigEditor`/`NewConfigEditor`, `Toaster(sonner)`, `Icon(932 lines)`, `Tooltip`, `Menu`, `Table`, `Tabs`, `Countdown`, `Spinner`, `SplitPanelContainer` (`js_modules/ui-components/src/components/*.tsx` headers).

## ui-core — main Dagster UI application
`ui-core` is ~1864 of 2222 chunk files; top subdirs by file count: `assets(349)`, `runs(259)`, `app(120)`, `instance(91)`, `ui(80)`, `workspace(74)`, `shared(68)`, `asset-graph(65)`, `partitions(57)`, `code-location(57)`, `launchpad(49)`, `pipelines(48)` (chunk header census).

App shell (`src/app/`): `AppCache`, `AppContext`, `AppError({createErrorLink, setupErrorToasts})`, `AppLayout`, `AppProvider({appCache, config, localCacheIdPrefix})`, `ContentRoot`, `apolloLinks({logLink, timeStartLink})`, `Route` (custom replacement for `react-router-dom`), `Flags`, `Permissions`, `Telemetry({TelemetryAction, logTelemetry})`, `ExecutionSessionStorage`, `GraphQueryImpl`, `QueryRefresh` (`js_modules/ui-core/src/app/*.tsx` headers).

Data layer:
- `src/apollo-client/index.tsx(51 lines)` is the wrapped client all imports must use (see `no-apollo-client` rule) (`js_modules/ui-core/src/apollo-client/index.tsx`).
- `codegen.ts` scalars map `ID→string`, `GenericScalar|JsonSchema|RunConfigData→any`, with `afterAllFileWrite: ['prettier --write']` (`js_modules/ui-core/codegen.ts:7-16`).
- `src/graphql/schema.graphql(4507 lines)` + `src/graphql/types.ts(555 lines)` + per-type `src/**/types/*.types.ts` are eslint-ignored generated files (`js_modules/ui-core/eslint.config.mjs:28-34`).
- Workers: `src/workers/dagre_layout.worker.ts(32 lines)`, `fuseSearch.worker.ts(46 lines)`, `workerSpawner.ts(36 lines)`; Jest maps `worker-loader*/workers/*` to `jest/mocks/` and `@koale/useworker` to a passthrough mock (`js_modules/ui-core/jest.config.js:28-35`).

Domain highlights (representative, not exhaustive):
- `asset-graph/`: `AssetGraphExplorer(969 lines)`, `AssetNode(753 lines)`, `layout.ts(467 lines)` + `Utils.tsx` powering the asset lineage graph patched via `dagre` above.
- `assets/`: `AssetView(598 lines)`, `AssetPartitions(511 lines)`, `useAllAssets(551 lines)`, `usePartitionHealthData(720 lines)`, `asset-checks/`, `catalog/AssetCatalogTableV2`, `overview/AssetNodeOverview`, `AutoMaterializePolicyPage/`.
- `runs/`: `RunsFilterInput(684 lines)`, `RunTimeline(851 lines)`, `LogsProvider(435 lines)`, `RunMetadataProvider(478 lines)`, `redesign/parseRunsSearch.ts(612 lines)`.
- `workspace/`: `WorkspaceContext/{WorkspaceManager, WorkspaceLocationDataFetcher, WorkspaceStatusPoller, WorkspaceQueries}`, `Virtualized*Row/Table`, `buildRepoAddress.ts(22 lines)`, `repoAddressFromPath.ts(26 lines)`.
- `launchpad/`: `LaunchpadSession(967 lines)`, `ConfigEditorConfigPicker(438 lines)`, `RunPreview(637 lines)`.
- `partitions/`, `schedules/`, `sensors/`, `instigation/`, `ticks/`, `automation/`, `ops/`, `pipelines/GraphExplorer(387 lines)`, `gantt/GanttChart(762 lines)`, `graph/layout.ts(458 lines)`, `typeexplorer/`, `search/useGlobalSearch(433 lines)`, `selection/` + `asset-selection/` ANTLR parsers, `shared/`, `hooks/`, `util/{dayjsExtensions, generateObjectHash, idb-lru-cache, weakMapMemoize}`, `ui/{GraphQueryInput(557 lines), BaseFilters/, Markdown, autolinking}`.

Jest (`js_modules/ui-core/jest.config.js`): `clearMocks: true`, `coverageProvider: v8`, `globalSetup: <rootDir>/jest/globalSetup.js` (silences `DEP0040` punycode), `setupFiles: [fake-indexeddb/auto]`, `setupFilesAfterEach: <rootDir>/src/setupTests.ts`, `testEnvironment: jest-environment-jsdom`, `testMatch: [**/__tests__/**/*.test.[jt]s?(x)]`, `moduleNameMapper` for `css→identity-obj-proxy`, `@dagster-io/ui-components→../ui-components/src/index`, `@shared/*→src/shared/*`.

## Truncated files (not fully covered)
The chunk truncates long lines/files with `... (truncated, N more characters)` markers (158 markers total). Contents beyond each cut are not covered here. Affected files include:

`ui-components/src/components/Box.tsx`, `DagsterLogo.tsx`, `Icon.tsx`, `TokenizingField.tsx`, `configeditor/codemirror-yaml/mode.tsx`, `fonts/GlobalGeist.css`, `fonts/GlobalGeistMono.css`, `fonts/GlobalInter.css`, `theme/GlobalThemeStyle.css`, `ui-core/client.json`, `ui-core/src/app/ExecutionSessionStorage.tsx`, `ui-core/src/asset-data/__tests__/AssetHealthDataProvider.test.tsx`, `AssetLiveDataProvider.test.tsx`, `asset-data/types/AssetBaseDataProvider.types.ts`, `asset-graph/AssetGraphExplorer.tsx`, `AssetNode.tsx`, `AssetNodeStatusContent.tsx`, `CollapsedGroupNode.tsx`, `GraphSettings.tsx`, `SidebarAssetInfo.tsx`, `Utils.tsx`, `asset-graph/__fixtures__/AssetNode.fixtures.ts`, `asset-graph/__tests__/useAssetGraphSupplementaryData.test.tsx`, `asset-graph/layout.ts`, `asset-graph/sidebar/Sidebar.tsx`, `asset-graph/types/AssetGraphJobSidebar.types.ts`, `asset-selection/__tests__/AntlrAssetSelection.test.ts`, `asset-selection/generated/AssetSelectionLexer.ts`, `AssetSelectionListener.ts`, `AssetSelectionParser.ts`, `assets/AllIndividualEventsButton.tsx`, `AssetEventMetadataEntriesTable.tsx`, `AssetHealthSummary.tsx`, `AssetPartitionDetail.tsx`, `AssetPartitions.tsx`, `AssetView.tsx`, `assets/AutoMaterializePolicyPage/EvaluationDetailDialog.tsx`, `PolicyEvaluationTable.tsx`, `__tests__/PolicyEvaluationTable.test.tsx`, `flattenEvaluations.tsx`, `types/GetEvaluationsQuery.types.ts`, `assets/LaunchAssetChoosePartitionsDialog.tsx`, `LaunchAssetExecutionButton.tsx`, `RecentUpdatesTimeline.tsx`, `assets/__fixtures__/LaunchAssetExecutionButton.fixtures.ts`, `PartitionHealthSummary.fixtures.ts`, `assets/__tests__/AssetHealthSummary.test.tsx`, `AssetPartitions.test.tsx`, `LaunchAssetExecutionButton.test.tsx`, `useAllAssetsNodes.test.tsx`, `usePartitionHealthData.test.tsx`, `useSelectionHealthData.test.tsx`, `assets/asset-checks/AssetCheckPartitions.tsx`, `AssetCheckStatusTag.tsx`, `AssetChecks.tsx`, `types/AssetCheckAutomationList.types.ts`, `AssetCheckDetailDialog.types.ts`, `AssetChecksQuery.types.ts`, `useAssetCheckPartitionData.tsx`, `assets/catalog/AssetCatalogTableV2.tsx`, `AssetCatalogV2VirtualizedTable.tsx`, `useAssetCatalogGroupAndSortBy.tsx`, `assets/overview/AssetNodeOverview.tsx`, `assets/types/AssetConfig.types.ts`, `AssetPartitionDetail.types.ts`, `LaunchAssetExecutionButton.types.ts`, `useLatestEvents.types.ts`, `useRecentAssetEvents.types.ts`, `assets/useAllAssets.tsx`, `usePartitionHealthData.tsx`, `automation/__tests__/AutomationStateChangeDialog.test.tsx`, `automation-selection/generated/AutomationSelectionParser.ts`, `code-location/AppManagedComponentTypePickerDialog.tsx`, `CodeLocationComponentInstancesSubtab.tsx`, `code-location/component-form/widgets.tsx`, `gantt/GanttChart.tsx`, `GanttChartLayout.ts`, `gantt/__fixtures__/dynamic.ts`, `graph/OpTags.tsx`, `SVGViewport.tsx`, `graph/layout.ts`, `graphql/possibleTypes.generated.json`, `graphql/schema.graphql`, `graphql/types.ts`, `hooks/__tests__/useQueryPersistedState.test.tsx`, `instance/InstanceConcurrency.tsx`, `InstanceConcurrencyKeyInfo.tsx`, `instigation/LiveTickTimeline.tsx`, `TickHistory.tsx`, `job-selection/generated/JobSelectionParser.ts`, `launchpad/ConfigEditorConfigPicker.tsx`, `LaunchpadSession.tsx`, `RunPreview.tsx`, `launchpad/__tests__/scaffoldTypes.test.ts`, `metadata/MetadataEntry.tsx`, `nav/useRepositoryLocationReload.tsx`, `op-selection/generated/OpSelectionParser.ts`, `ops/types/OpDetailsRoot.types.ts`, `overview/OverviewAssetsRoot.tsx`, `partitions/BackfillSelector.tsx`, `DimensionRangeWizard.tsx`, `OpJobPartitionsView.tsx`, `PartitionStatus.tsx`, `PartitionStepStatus.tsx`, `partitions/__tests__/SpanRepresentation.test.tsx`, `partitions/generated/PartitionSelectionParser.ts`, `pipelines/GraphExplorer.tsx`, `pipelines/types/JobAutomationRoot.types.ts`, `SidebarOpDefinition.types.ts`, `SidebarResourcesSection.types.ts`, `resources/ResourceRoot.tsx`, `run-selection/generated/RunSelectionParser.ts`, `runs/AssetTagCollections.tsx`, `LogsProvider.tsx`, `LogsRowStructuredContent.tsx`, `ReexecutionDialog.tsx`, `RunActionsMenu.tsx`, `RunMetadataProvider.tsx`, `RunTimeline.tsx`, `RunUtils.tsx`, `RunsFilterInput.tsx`, `TerminationDialog.tsx`, `runs/__tests__/useRunsForTimeline.test.tsx`, `runs/redesign/RunActionsCell.tsx`, `redesign/__tests__/RunActionsCell.test.tsx`, `RunsFeedList.test.tsx`, `RunsPage.test.tsx`, `redesign/parseRunsSearch.ts`, `runs/types/LogsRow.types.ts`, `LogsScrollingTableMessageFragment.types.ts`, `RunFragments.types.ts`, `RunMetadataProvider.types.ts`, `runs/useRunsForTimeline.tsx`, `schedules/SchedulesNextTicks.tsx`, `search/useGlobalSearch.tsx`, `selection/SelectionAutoCompleteProvider.tsx`, `SelectionAutoCompleteVisitor.ts`, `SelectionInput.tsx`, `selection/__tests__/SelectionAutoComplete.test.ts`, `selection/generated/SelectionAutoCompleteListener.ts`, `SelectionAutoCompleteParser.ts`, `SelectionAutoCompleteVisitor.ts`, `shared/asset-graph/useAssetGraphSupplementaryData.tsx`, `shared/asset-selection/AntlrAssetSelectionVisitor.ts`, `shared/pipelines/types/PipelineExplorerRoot.types.ts`, `ticks/EvaluateScheduleDialog.tsx`, `SensorDryRunDialog.tsx`, `ticks/__fixtures__/EvaluateScheduleDialog.fixtures.tsx`, `SensorDryRunDialog.fixtures.tsx`, `typeexplorer/types/TypeExplorer.types.ts`, `TypeExplorerContainer.types.ts`, `ui/BaseFilters/FilterDropdown.tsx`, `ui/GraphQueryInput.tsx`, `ui/__stories__/Markdown.stories.tsx`, `util/__tests__/weakMapMemoize.test.ts`, `workspace/WorkspaceContext/__tests__/WorkspaceContext.test.tsx`, `WorkspaceContext/types/WorkspaceQueries.types.ts`, `workspace/types/GraphRoot.types.ts`.

**Covers:** `js_modules/` root (`README.md`, `Makefile`, `package.json`, `.yarnrc.yml`, `.yarn/patches/dagre*`, `tox.ini`, `pyproject.toml`, `claude.md`), `app-oss/` (Next.js shell: `next.config.js`, `build.sh`, `replace-asset-prefix.js`, `src/App.tsx`, `src/extractInitializationData.ts`, `src/telemetryLink.tsx`, `src/NUX/CommunityNux.tsx`, `src/pages/_app.tsx`, `_document.tsx`, `index.tsx`, `package.json`, `tsconfig.json`), `dg-docs-components/src/` (`types.ts`, `ComponentDetails/Header/Schema/Example/Scaffolding/Tags`, `CopyButton`, `ListView`, `PackageDetails`, `PackageTree`, `ArrayTag`/`TypeTag`), `eslint-config/` (`index.js`, `rules/*`, `util/findRelativeImportPath.js`), `ui-components/` (design system, Storybook, Rollup, Jest, `CHANGES.md`), `ui-core/` (`codegen.ts`, `eslint/jest config`, `src/app/`, `src/apollo-client/`, `src/asset-graph/`, `src/assets/`, `src/runs/`, `src/workspace/`, `src/launchpad/`, `src/partitions/`, `src/pipelines/`, `src/gantt/`, `src/graph/`, `src/instance/`, `src/ui/`, `src/util/`, `src/workers/`, `src/schedules|sensors|ticks|automation|overview|search|selection|shared|hooks|`)
