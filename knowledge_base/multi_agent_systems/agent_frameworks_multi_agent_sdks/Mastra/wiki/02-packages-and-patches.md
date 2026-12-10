> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Packages and Patches

**In one sentence:** `packages/*` holds the Mastra monorepo's runtime packages plus private build/release/type tooling, and `patches/` holds pinned `pnpm` patches applied on top of third-party dependencies.

## Key points

- The chunk inventories **9225 source files** under `packages/*` across 29 top-level package directories plus 14 files under `patches/` (9239 `##` file headers counted in the chunk) (`packages-and-patches` chunk header `packages-and-patches.md:5`; header census via `grep "^## "`).
- `packages/_changeset-cli` is a private interactive release CLI (`@internal/changeset-cli`, `private: true`) that detects changed public packages against `origin/main` (falling back to `main`), prompts for major/minor/patch bumps, and writes a Changesets file (`packages/_changeset-cli/README.md:55`, `packages/_changeset-cli/src/git/getChangedPackages.ts:18`, `packages/_changeset-cli/package.json:5`).
- The CLI entry parses `message/-m`, `skipPrompt/-s`, `major`, `minor`, `patch` via `mri`, merges git-detected changes into the `patch` set, requires at least one bump flag under `--skipPrompt`, and exits early when nothing changed (`packages/_changeset-cli/src/index.ts:23`, `packages/_changeset-cli/src/index.ts:72`, `packages/_changeset-cli/src/index.ts:115`).
- Peer-dependency rewriting only runs when `@mastra/core` receives a **major** bump: direct dependents get `>=<nextCore>-0 <<nextMajor>-0` with a `major` changeset, all other core peer-dependents get an upper-bound-only rewrite with a `patch` changeset (`packages/_changeset-cli/src/versions/updatePeerDependencies.ts:83`, `packages/_changeset-cli/src/versions/updatePeerDependencies.ts:112`, `packages/_changeset-cli/src/versions/updatePeerDependencies.ts:190`).
- `packages/_config` (`@internal/lint`) ships the shared ESLint factory `createConfig({ e18e })`, the `e18e` oxlint rule set, and the Prettier baseline (`printWidth: 120`, `singleQuote`, `trailingComma: all`) (`packages/_config/src/eslint.js:31`, `packages/_config/src/e18e.js:10`, `packages/_config/src/prettier.js:1`).
- `packages/_external-types` (`@internal/external-types`, private) bundles third-party AI/OTel/JSON-schema types via `tsdown` + `api-extractor` and exposes the structural `ProviderDefinedTool` union (Tool-v4 / ToolV5 shapes with index signatures) so provider SDKs with duplicated `node_modules` copies still type-check (`packages/_external-types/src/index.ts:21`, `packages/_external-types/tsdown.config.ts:1`, `packages/_external-types/api-extractor.json:3`).
- `packages/_internal-core` (`@internal/core`, private) is the shared foundation re-exported per subpath (`./storage`, `./base`, `./error`, `./logger`, `./types`, `./request-context`, `./routes`, `./durable`, `./knowledge-compat`): `MastraBase` (logger + raw-config round-trip), `ErrorDomain`/`ErrorCategory`/`MastraError`/`MastraNonRetryableError`, logger `TraceFields` (`trace_id`/`span_id`) + adapter sink, durable-step content builders, and the knowledge-v2 storage contract/table schemas (`packages/_internal-core/package.json:10`, `packages/_internal-core/src/base/MastraBase.ts:12`, `packages/_internal-core/src/error/index.ts:7`, `packages/_internal-core/src/error/index.ts:145`, `packages/_internal-core/src/logger/adapter.ts:11`, `packages/_internal-core/src/knowledge-compat/index.ts:1`).
- `patches/` contains 14 pinned patches (AI-SDK provider-utils v3+v4, changesets helper, pi-tui, vite/react-docgen plugins, manypkg tools, body-parser/co-body/fetch-to-node, gray-matter, read-yaml-file, vite-plugin-dts, zod-to-ts), all as `diff --git` files applied by the package manager (`patches/@ai-sdk__provider-utils@3.0.31.patch:1`, `patches/zod-to-ts@2.1.0.patch:1`).

---

## Internal release tooling (`packages/_changeset-cli`)

Private package `@internal/changeset-cli` (`packages/_changeset-cli/package.json:5`, `"private": true`). Public CLI surface from its README:

| Option | Alias | Description |
|---|---|---|
| `--message` | `-m` | Changeset message (opens editor if not provided) |
| `--skipPrompt` | `-s` | Skip interactive prompts and use defaults |
| `--major` | | Package(s) to bump major version |
| `--minor` | | Package(s) to bump minor version |
| `--patch` | | Package(s) to bump patch version |

Argument parsing (verbatim, exact names):

```ts
const parsedArgs = mri<{ message: string; skipPrompt: boolean; major: string | string[]; minor: string | string[]; patch: string | string[] }>(args, {
  alias: { message: 'm', skipPrompt: 's' },
  ...
  boolean: ['skipPrompt'],
  string: ['message', 'major', 'minor', 'patch'],
});
```

(`packages/_changeset-cli/src/index.ts:23`)

Key functions and exact parameter names:

- `parseArguments(args: string[]): CliArgs` (`packages/_changeset-cli/src/index.ts:23`)
- `prepareVersionBumpInputs(changedPackages: ChangedPackage[], parsedArgs: CliArgs)` — merges git-detected packages into `patch`, minus `--major`/`--minor` overlaps (`packages/_changeset-cli/src/index.ts:72`)
- `getVersionBumps({ major, minor, patch }, onCancel, skipPrompt): Promise<VersionBumps>` with `BumpType = 'major' | 'minor' | 'patch'`; interactive path uses `autocompleteMultiselect` (changed packages pre-selected, hint `'changed'`) then major → minor → patch remainder (`packages/_changeset-cli/src/changeset/getVersionBumps.ts:107`, `packages/_changeset-cli/src/types.ts:4`)
- `createCustomChangeset(versionBumps: VersionBumps, message: string): Promise<string>` — throws `'Changeset message cannot be empty'` and `'No version bumps provided'`; writes via `@changesets/write` with `{ prettier: true }` (`packages/_changeset-cli/src/changeset/createCustomChangeset.ts:17`)
- `getChangesetMessage(versionBumps, onCancel)` — confirms, opens `@inquirer/editor` with a `#`-comment template listing `pkg: bump` lines, strips `#` lines (`packages/_changeset-cli/src/changeset/getChangesetMessage.ts:47`)
- `getChangedPackages(): Promise<ChangedPackage[]>` — `getChangedPackagesSinceRef({ cwd: rootDir, ref: 'origin/main', ... })`, fallback `ref: 'main'`; matches `pkg.dir === dir`; only public packages via `getPublicPackages()` (`packages/_changeset-cli/src/git/getChangedPackages.ts:18`)
- `getPublicPackages(): Promise<Package[]>` — `packages.filter(pkg => !pkg.packageJson.private)` (`packages/_changeset-cli/src/pkg/getPublicPackages.ts:7`)
- `rootDir = path.resolve(__dirname, '../../../')`, `corePackage = '@mastra/core'` (`packages/_changeset-cli/src/config.ts:5`)
- `updatePeerDependencies(versionBumps: VersionBumps): Promise<UpdatedPeerDependencies>` returning `{ directUpdatedPackages, indirectUpdatedPackages }` (`packages/_changeset-cli/src/versions/updatePeerDependencies.ts:172`); no-op unless core bump is major (`packages/_changeset-cli/src/versions/updatePeerDependencies.ts:83`); summary renders direct as `major`, indirect as `patch` (`packages/_changeset-cli/src/ui/getSummary.ts:9`)
- `getReleasePlan(changesets?)` / `getNewVersionForPackage(packageName, changesets?)` / `getAllNewVersions()` wrap `@changesets/assemble-release-plan` + `@changesets/read` + `@changesets/config` (`packages/_changeset-cli/src/versions/getNewVersionForPackage.ts:18`)
- `backport` citty command (`meta.name: 'backport'`): positional `pr`, boolean `continue` (default `false`); targets `owner 'mastra-ai'`, `repo 'mastra'`, `baseBranch '0.x'`; fetches, cherry-picks `-x <merge_commit_sha>`, force-pushes `backport/<branch>-<pr>`, opens a PR and comments the link, removes the `cherry` label (`packages/_changeset-cli/src/git/backport.ts:14`, `packages/_changeset-cli/src/git/backport.ts:137`)
- `runGit(args: string[]): void` — `execFileSync('git', args, { stdio: 'inherit' })` (`packages/_changeset-cli/src/git/runGit.ts:3`)

**Covers:** `packages/_changeset-cli/README.md`, `package.json`, `src/index.ts`, `src/config.ts`, `src/types.ts`, `src/changeset/{createCustomChangeset,getChangesetMessage,getVersionBumps}.ts`, `src/git/{backport,getChangedPackages,runGit}.ts`, `src/pkg/{getPackageJson,getPublicPackages,updatePackageJson}.ts`, `src/ui/getSummary.ts`, `src/versions/{getNewVersionForPackage,updatePeerDependencies}.ts` (+ `updatePeerDependencies.test.ts`), `eslint.config.js`, `lint-staged.config.js`, `tsconfig{,.build}.json`, `vitest.config.ts`, `.gitignore`

## Shared lint/build config (`packages/_config`)

`@internal/lint` (`private: true`) exports `./eslint`, `./prettier`, `./e18e` (`packages/_config/package.json:7`). Contents:

- `createConfig({ e18e = false })` returns an ESLint flat-config array: global ignores (`dist`, `node_modules`, `coverage`, `.mastra`, `.vercel`, `.cache`, `tsup.config.bundled_*`), `import/order` + `unicorn/prefer-node-protocol`, `no-console` (allow warn/error/info/table/time/timeEnd/dir) on non-test files, conditional react/hooks/testing-library/vitest blocks, and `oxlint.buildFromOxlintConfig(rootOxlintConfig)` last (`packages/_config/src/eslint.js:31`, `packages/_config/src/eslint.js:114`)
- `e18ePlugin` + `e18eRules` (all `'error'`): `prefer-array-from-map`, `prefer-timer-args`, `prefer-date-now`, `prefer-regex-test`, `prefer-array-some`, `prefer-static-regex`, `prefer-string-fromcharcode`, `ban-dependencies` (`packages/_config/src/e18e.js:10`)
- Prettier baseline verbatim: `{ endOfLine: 'lf', semi: true, singleQuote: true, tabWidth: 2, useTabs: false, trailingComma: 'all', bracketSpacing: true, printWidth: 120, arrowParens: 'avoid' }` (`packages/_config/src/prettier.js:1`)

**Covers:** `packages/_config/package.json`, `src/{eslint,e18e,prettier}.js`, `lint-staged.config.js`, `.gitignore`

## External type bundling (`packages/_external-types`)

Private `@internal/external-types`. Build chain: `tsdown` (`entry: ['src/index.ts']`, `format: ['esm','cjs']`, `dts: false`) then `generateTypes(cwd, Set{ai, @ai-sdk/provider-utils, @ai-sdk/ui-utils, @standard-schema/spec, eventsource-parser, json-schema, @opentelemetry/api})`, then `api-extractor run --local` with `bundledPackages` of the same set (`packages/_external-types/tsdown.config.ts:1`, `packages/_external-types/package.json:41`, `packages/_external-types/api-extractor.json:3`).

Exported surface (`packages/_external-types/src/index.ts:1`):

```ts
export type { Tool, ToolExecutionOptions, Schema } from 'ai';
export type { Tool as ToolV5, ToolCallOptions, FlexibleSchema } from '@ai-sdk/provider-utils';
export type ProviderDefinedTool = { parameters: unknown; ... } | { inputSchema?: unknown; ... };
```

`ProviderDefinedTool` is a structural union (Tool-v4 shape vs ToolV5 shape, each with `[key: string]: any`) so provider tools resolve regardless of which `node_modules` copy of `@ai-sdk/provider-utils` they came from (`packages/_external-types/src/index.ts:21`).

**Covers:** `packages/_external-types/package.json`, `src/index.ts`, `tsdown.config.ts`, `api-extractor.json`, `turbo.json`, `tsconfig{,.build}.json`, `vitest.config.ts`, `eslint.config.js`, `lint-staged.config.js`, `.gitignore`, `README.md`

## Shared runtime foundation (`packages/_internal-core`)

Private `@internal/core` (`engines.node >= 22.13.0`, `sideEffects: false`) with per-concern subpath exports:

| Subpath | Maps to |
|---|---|
| `./storage` | `dist/storage/index` |
| `./base` | `dist/base/index` |
| `./error` | `dist/error/index` |
| `./logger` | `dist/logger/index` |
| `./types` | `dist/types/index` |
| `./request-context` | `dist/request-context/index` |
| `./routes` | `dist/routes/index` |
| `./durable` | `dist/durable/index` |
| `./knowledge-compat` | `dist/knowledge-compat/index` |

(`packages/_internal-core/package.json:10`)

- `MastraBase`: `constructor({ component, name, rawConfig }: { component?: RegisteredLogger; name?: string; rawConfig?: Record<string, unknown> })`, default `component = RegisteredLogger.LLM`; `toRawConfig()`, `__setRawConfig(rawConfig)`, `__setLogger(logger)` (child-scoped when available) (`packages/_internal-core/src/base/MastraBase.ts:12`)
- Errors: `ErrorDomain` (TOOL, AGENT, MCP, AGENT_NETWORK, MASTRA_SERVER, MASTRA_OBSERVABILITY, MASTRA_WORKFLOW, MASTRA_VOICE, MASTRA_VECTOR, MASTRA_MEMORY, LLM, EVAL, SCORER, A2A, MASTRA_INSTANCE, MASTRA, DEPLOYER, STORAGE, MODEL_ROUTER), `ErrorCategory` (UNKNOWN, USER, SYSTEM, THIRD_PARTY), `MastraBaseError` with `{ id, domain, category, details }` + `toJSON()/toJSONDetails()`, `MastraError`, and `MastraNonRetryableError` (`isNonRetryable = true`, "bypasses workflow retryConfig") (`packages/_internal-core/src/error/index.ts:7`, `packages/_internal-core/src/error/index.ts:145`); `getErrorFromUnknown(unknown, { fallbackMessage, maxDepth: 5, supportSerialization, serializeStack })` and non-enumerable `toJSON` injection (`packages/_internal-core/src/error/utils.ts:44`)
- Logger adapter: `TraceFields { trace_id: string; span_id?: string }` (snake_case W3C contract, `span_id` omitted when no exportable span), `AdapterLogSink { debug, info, warn, error }`, `LoggerAdapterOptions { correlation, export }`, `LoggerAdapterContext { resolveTraceFields, getLogSink, options }` (`packages/_internal-core/src/logger/adapter.ts:11`)
- Durable steps: `DurableStepFinishState { accumulatedSteps, deferredStepFinishChunk?, lastStepResult? }`, `buildDurableStepContent(state)` (text + tool-call + settled tool-result entries, skipping pending client calls), `buildDeferredStepFinishChunk(state, isContinued)` (`packages/_internal-core/src/durable/index.ts:1`)
- Knowledge compat: `KNOWLEDGE_V2_CORE_FEATURE = 'knowledge-v2'`, contract/schema version `2`, `MAX_KNOWLEDGE_SCOPE_NODES = 1000`, `MAX_KNOWLEDGE_SCOPE_MEMBERS_LIMIT = 500`, cursor helpers (`createKnowledgeScopeNodeCursor`, `parseListKnowledgeScopeNodesInput`, `pageKnowledgeScopeNodes`, member equivalents), table-name constants (`mastra_knowledge_nodes/records/mentions/activity/semantic_outbox/...`), `KNOWLEDGE_V2_{NODES,RECORDS,MENTIONS}_SCHEMA`, `RETIRED_KNOWLEDGE_TABLE_NAMES = ['mastra_knowledge_cursors']` (`packages/_internal-core/src/knowledge-compat/index.ts:1`, `packages/_internal-core/src/knowledge-compat/index.ts:200`)
- Request-context, routes, storage observability domains (`observability/{discovery,feedback,logs,metrics,scores}`), and shared storage helpers are present in the chunk but their bodies were truncated (see note below); only their file identities are claimed here.

**Covers:** `packages/_internal-core/package.json`, `CHANGELOG.md`, `src/base/{MastraBase,index}.ts`, `src/error/{index,utils}.ts`, `src/logger/adapter.ts`, `src/durable/index.ts`, `src/knowledge-compat/index.ts` (all read in full); `src/logger/index.ts`, `src/request-context/index.ts`, `src/routes/index.ts`, `src/storage/**`, `src/types/index.ts` (headers only — truncated, see note)

## Rest of `packages/*` (inventory only)

The chunk contains file-level content for these further top-level packages, but this page does not restate their internals (each is covered by its own wiki page per `source/plan.md`): `packages/_internals`, `packages/_llm-recorder`, `packages/_test-utils`, `packages/_types-builder`, `packages/_vendored`, `packages/agent-builder`, `packages/auth`, `packages/cli`, `packages/codemod`, `packages/connect`, `packages/core`, `packages/create-mastra`, `packages/deployer`, `packages/editor`, `packages/evals`, `packages/fastembed`, `packages/loggers`, `packages/mcp`, `packages/mcp-docs-server`, `packages/mcp-registry-registry`, `packages/memory`, `packages/playground`, `packages/playground-ui`, `packages/rag`, `packages/schema-compat`, `packages/server`. Directory census verified via `grep "^## packages/"` grouped by second path segment (29 directories).

## Dependency patches (`patches/`)

| Patch file | Target indicated by filename |
|---|---|
| `patches/@ai-sdk__provider-utils@3.0.31.patch` | `@ai-sdk/provider-utils` 3.0.31 |
| `patches/@ai-sdk__provider-utils@4.0.41.patch` | `@ai-sdk/provider-utils` 4.0.41 |
| `patches/@changesets__get-dependents-graph@2.1.4.patch` | `@changesets/get-dependents-graph` 2.1.4 |
| `patches/@earendil-works__pi-tui@0.80.6.patch` | `@earendil-works/pi-tui` 0.80.6 |
| `patches/@joshwooding__vite-plugin-react-docgen-typescript@0.7.0.patch` | `@joshwooding/vite-plugin-react-docgen-typescript` 0.7.0 |
| `patches/@manypkg__tools@2.1.1.patch` | `@manypkg/tools` 2.1.1 |
| `patches/body-parser@2.3.0.patch` | `body-parser` 2.3.0 |
| `patches/co-body@6.2.0.patch` | `co-body` 6.2.0 |
| `patches/fetch-to-node@2.1.0.patch` | `fetch-to-node` 2.1.0 |
| `patches/gray-matter@4.0.3.patch` | `gray-matter` 4.0.3 |
| `patches/react-docgen-typescript@2.4.0.patch` | `react-docgen-typescript` 2.4.0 |
| `patches/read-yaml-file@1.1.0.patch` | `read-yaml-file` 1.1.0 |
| `patches/vite-plugin-dts@4.5.4.patch` | `vite-plugin-dts` 4.5.4 |
| `patches/zod-to-ts@2.1.0.patch` | `zod-to-ts` 2.1.0 |

Both AI-SDK provider-utils patches touch `dist/index.js` around `getDefaultDownloadFetch`/`safeNodeFetchPromise` (`patches/@ai-sdk__provider-utils@3.0.31.patch:1`, `patches/@ai-sdk__provider-utils@4.0.41.patch:1`); the remaining patch bodies were inventoried by filename only and are not paraphrased here.

## Truncation note

The chunk marks **1344** embedded files with `... (truncated, N more characters)` (counted via `grep -c "(truncated,"`); their bodies after the cut are not described on this page. Examples include `packages/_internal-core/src/knowledge-compat/index.ts`, `packages/_internal-core/src/request-context/index.ts`, `packages/_internal-core/src/storage/domains/observability/feedback.ts`, `packages/_internal-core/src/storage/domains/observability/metrics.ts`, `packages/_internal-core/src/storage/domains/observability/scores.ts`, `packages/_internal-core/src/storage/domains/shared.ts`, `packages/agent-builder/src/defaults.ts`, `packages/cli/src/commands/api/route-metadata.generated.ts`, plus many generated files, `pnpm-lock.yaml` snapshots, and `__recordings__/*.json` fixtures throughout the later package sections.

**Covers:** `packages/*` (29 directories: `_changeset-cli`, `_config`, `_external-types`, `_internal-core`, `_internals`, `_llm-recorder`, `_test-utils`, `_types-builder`, `_vendored`, `agent-builder`, `auth`, `cli`, `codemod`, `connect`, `core`, `create-mastra`, `deployer`, `editor`, `evals`, `fastembed`, `loggers`, `mcp`, `mcp-docs-server`, `mcp-registry-registry`, `memory`, `playground`, `playground-ui`, `rag`, `schema-compat`, `server`) and `patches/` (14 `.patch` files listed above)
