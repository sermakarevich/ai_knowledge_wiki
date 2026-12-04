[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Packages
**In one sentence:** `packages/` is the Activepieces monorepo payload — CLI tooling, `core/*` shared/execution contracts, `server/*` backend, `pieces/*` framework plus community pieces, and the `web` builder UI.
## Key points
- `packages/cli` ships a `commander` CLI whose root groups are `pieces`, `actions`, `triggers`, `workers`, `project`, plus top-level `benchmark` (`packages/cli/src/index.ts:14-56`).
- The `benchmark` command load-tests the sync-webhook path (`POST /api/v1/webhooks/<flowId>/sync`) with `autocannon`, defaulting `--url` to `http://localhost:3000` and `--body` to `{"test":true}` (`packages/cli/README.md:10-25`, `packages/cli/src/lib/commands/benchmark.ts:64-70`).
- The publishable CLI is a self-contained `esbuild` bundle that inlines `@activepieces/*` workspace sources via `alias` and keeps only `esbuild` and `autocannon` external (`packages/cli/scripts/build-publish.mjs:10-25`).
- `packages/core/*` is the layered foundation: `core-utils` (tree-shakeable primitives), `core-piece-types` (piece/agent/table contracts), `core-execution` (flows, flow-run, engine, workers, agents), `core-shared` (re-export hub), `core-formula`, `core-ai-providers` (`packages/core/utils/AGENTS.md:1-8`, `packages/core/execution/src/index.ts:1-38`, `packages/core/shared/src/index.ts:1-82`).
- `packages/server/api` is the Fastify backend (`fastify@5.12.5`, `bullmq`, `typeorm`, `socket.io`) with `test-ce`/`test-ee`/`test-cloud` suites gated by `AP_EDITION` (`packages/server/api/package.json:43-104`).
- `packages/pieces/framework` defines the type-safe authoring API (`createPiece`, `createAction`, triggers, `Property`, auth variants); `pieces/common` holds shared helpers; `pieces/community/*` holds one directory per integration (e.g. `0codekit`) (`packages/pieces/framework/src/lib/piece.ts:85-110`, `packages/pieces/common/src/index.ts:1-7`, `packages/pieces/community/0codekit/src/index.ts:1-30`).
- `packages/web` is the React 19 + Vite flow-builder frontend (`@xyflow/react`, `react-hook-form`, `zustand`, `tailwindcss@4.1.17`) with `build`/`serve`/`preview`/`typecheck` scripts (`packages/web/package.json:1-20`).
- `packages/tests-e2e` (Playwright) and `packages/ee/embed-sdk` sit alongside the main runtime, and many large chunk files were truncated so their full bodies are not covered here (see Truncation note).
---
## CLI (`packages/cli`)
Entry groups are declared verbatim in `packages/cli/src/index.ts:14-56`:

```ts
const pieceCommand = new Command('pieces')
  .description('Manage pieces');
pieceCommand.addCommand(createPieceCommand);
pieceCommand.addCommand(syncPieceCommand);
pieceCommand.addCommand(publishPieceCommand);
pieceCommand.addCommand(buildPieceCommand);
pieceCommand.addCommand(bundlePieceCommand);
pieceCommand.addCommand(migratePieceCommand);
```

```ts
const actionCommand = new Command('actions')
  .description('Manage actions');
actionCommand.addCommand(createActionCommand);
```

```ts
const triggerCommand = new Command('triggers')
  .description('Manage triggers')
triggerCommand.addCommand(createTriggerCommand)
```

```ts
const workerCommand = new Command('workers')
  .description('Manage workers')
workerCommand.addCommand(generateWorkerTokenCommand)
```

```ts
const projectCommand = new Command('project')
  .description('Manage projects')
projectCommand.addCommand(replaceProjectCommand)
```

Per-piece commands present in the chunk are `build-piece.ts:33`, `bundle-piece.ts:17`, `create-action.ts:75`, `create-piece.ts:237`, `create-trigger.ts:140`, `generate-translation-file-for-piece.ts:114`, `generate-worker-token.ts:50`, `migrate-piece.ts:65`, `publish-piece.ts:82`, `replace-project.ts:348`, `sync-pieces.ts:44`, plus `benchmark.ts:1172` and its spec `benchmark.spec.ts:148` (`packages/cli/src/index.ts:1-13` lists the imports).

Benchmark flags (exact parameter names from `packages/cli/src/lib/commands/benchmark.ts:10-18`):

```ts
.option('--url <url>', 'Activepieces base URL (dev env API port)', 'http://localhost:3000')
.option('--requests <n>', 'Total requests to fire (default: 40 x concurrency)')
.option('--concurrency <c>', 'Concurrent connections (default: auto = sum of worker execution slots)')
.option('--api-key <key>', 'Platform API key (Bearer). Or set AP_API_KEY.')
.option('--project-id <id>', 'Reuse an existing project ID (skip throwaway provision + teardown). Useful in CI where the platform plan does not allow team-project creation.')
.option('--flow-id <id>', 'Reuse an existing sync-webhook flow ID (skip flow creation). Requires --project-id.')
.option('--body <json>', 'JSON request body sent to the webhook', '{"test":true}')
.option('--json', 'Emit machine-readable JSON output')
```

Documented defaults (`packages/cli/README.md:20-30`):

| Option | Default | Description |
|---|---|---|
| `--url` | `http://localhost:3000` | Activepieces base URL (dev env API port) |
| `--requests` | `40 × concurrency` | Total requests to fire |
| `--concurrency` | auto = execution slots | Concurrent connections |
| `--api-key` | `AP_API_KEY` env | Platform-admin API key (Bearer) |
| `--body` | `{"test":true}` | JSON body sent to the webhook |
| `--json` | | Machine-readable output |

The standalone benchmark entry avoids full-CLI imports (`packages/cli/src/benchmark-only.ts:1-13`):

```ts
const program = new Command()
    .name('activepieces-benchmark')
    .description('Standalone entry that only loads the benchmark command, avoiding the transitive imports of the full CLI.');
```

Publish bundling (`packages/cli/scripts/build-publish.mjs:10-25`):

```js
const alias = {
    '@activepieces/shared': resolve(repoRoot, 'packages/core/shared/src'),
    '@activepieces/pieces-framework': resolve(repoRoot, 'packages/pieces/framework/src'),
    '@activepieces/pieces-common': resolve(repoRoot, 'packages/pieces/common/src'),
    '@activepieces/core-utils': resolve(repoRoot, 'packages/core/utils/src'),
    '@activepieces/core-piece-types': resolve(repoRoot, 'packages/core/piece-types/src'),
    '@activepieces/core-formula': resolve(repoRoot, 'packages/core/formula/src'),
    '@activepieces/core-execution': resolve(repoRoot, 'packages/core/execution/src'),
}
const external = ['esbuild', 'autocannon']
```

Package identity and scripts (`packages/cli/package.json:1-15`):

```json
{
  "name": "@activepieces/cli",
  "version": "1.3.0",
  "bin": { "pieces-cli": "../../dist/packages/cli/src/index.js" }
}
```

Scaffolding helpers use exact names `pieceName`, `packageName`, `pieceType` (`packages/cli/src/lib/commands/create-piece.ts:190-200`), validate `pieceName` with `/^(?![._])[a-z0-9-]{1,214}$/` (`packages/cli/src/lib/commands/create-piece.ts:7-13`), write new pieces under `packages/pieces/<pieceType>/<pieceName>` with `src/lib`, `src/i18n`, `package.json`, `tsconfig.json`, `tsconfig.lib.json`, `.eslintrc.json`, `src/index.ts` (`packages/cli/src/lib/commands/create-piece.ts:47-75`).

## Core foundation (`packages/core/*`)
`packages/core/utils` is declared Tier-1 foundation: "framework-agnostic utilities, primitives, errors, and ID helpers that the rest of the codebase builds on", tree-shakeable and side-effect-free, importing only other `@activepieces/core-*` packages (`packages/core/utils/AGENTS.md:1-8`). Its barrel is (`packages/core/utils/src/index.ts:1-10`):

```ts
export * from './lib/utils'
export * from './lib/object-utils'
export * from './lib/assertions'
export * from './lib/connection-template'
export * from './lib/try-catch'
export * from './lib/id-generator'
export * from './lib/base-model'
```

`packages/core/execution` is "the execution layer extracted from `@activepieces/shared` (flows, flow-run, engine operations, agents, workers). See SRE-163." (`packages/core/execution/src/index.ts:1-3`). Its barrel re-exports flows, flow-run, engine, workers, and agents (`packages/core/execution/src/index.ts:4-38`), including `lib/engine/engine-operation.ts:330`, `lib/engine/rpc.ts:135`, `lib/workers/job-data.ts:494`, `lib/workers/worker-contract.ts:564`, `lib/agents/tools.ts:98`, `lib/flows/actions/action.ts:461`.

`packages/core/shared` is the backward-compat hub: "shared re-exports them for backward compat" after the `core-execution (SRE-163)` extraction (`packages/core/shared/src/index.ts:42-46`). It re-exports `@activepieces/core-utils`, `@activepieces/core-execution`, management (`platform`, `project`, `invitations`, `analytics`, `ai-providers`, `templates`), automation (`app-connection`, `variable`, `pieces`, `webhook`, `trigger`, `forms`, `mcp`, `knowledge-base`, `tables`, `project-release`, `websocket`), and `ee/*` (`packages/core/shared/src/index.ts:1-82`).

`packages/core/formula` wraps expressions as `ap-formula-v1::{...}::ap-formula-v1` with `CURRENT_FORMULA_VERSION = 1` and tokenizes with `/ap-formula-v(\d+)::\{([\s\S]*?)\}::ap-formula-v\1/g` (`packages/core/formula/src/lib/formula-evaluator.ts:3-12`). `packages/core/piece-types` (`526`-line `ai-providers.ts`) and `packages/core/ai-providers` (`create-language-model.ts:232`, `create-cloudflare-gateway-model.ts:103`) carry provider/model contracts.

## Server (`packages/server/api`, `engine`, `worker`, `sandbox`, `utils`)
`packages/server/api` (`package.json:160` lines) depends on `fastify@5.12.5`, `bullmq@5.61.0`, `typeorm@0.3.31`, `socket.io@4.8.1`, `ioredis@5.4.1`, plus `@activepieces/core-execution`, `@activepieces/core-formula`, `@activepieces/core-piece-types`, `@activepieces/core-utils`, `@activepieces/engine`, `@activepieces/pieces-common`, `@activepieces/pieces-framework`, `@activepieces/server-utils`, `@activepieces/shared` (`packages/server/api/package.json:5-20`). Test scripts are edition-gated (`packages/server/api/package.json:140-160`):

```json
"test-ce": "export $(cat .env.tests | xargs) && AP_EDITION=ce npm run test-ce-command",
"test-ee": "export $(cat .env.tests | xargs) && AP_EDITION=ee npm run test-ee-command",
"test-cloud": "export $(cat .env.tests | xargs) && AP_EDITION=cloud npm run test-cloud-command"
```

`packages/server/engine` documents that executors must throw `ExecutionError` subclasses (never plain `Error`), distinguishes USER vs ENGINE errors for input resolution, and hardcodes trigger-step `input` to `{}` with payload in `output` (`packages/server/engine/CLAUDE.md:1-19`). `packages/server/worker` (`package.json:54` lines) runs `bootstrap.ts:7` → `index.ts:2` → `lib/main`, exposes `createApiToWorkerHandlers({ getRuntime, apiClient, getPublicApiUrl, log })` with `flowPublished({ flowId, flowVersionId, projectId })` prewarming (`packages/server/worker/src/lib/api-notify-service.ts:5-15`), and reads `WorkerSystemProp` keys `AP_FRONTEND_URL`, `AP_CONTAINER_TYPE`, `AP_ENVIRONMENT`, `AP_WORKER_TOKEN`, `PORT` (`packages/server/worker/src/lib/config/configs.ts:20-30`).

## Pieces (`packages/pieces/framework`, `common`, `community`, `core`)
Framework entry (`packages/pieces/framework/src/index.ts:1-10`) re-exports `./lib` and then re-exports foundation symbols "so pieces depend only on framework/common — never on core-*/shared directly (enforced by the community-piece import boundary lint)". `createAction` takes exact params `name`, `auth`, `displayName`, `description`, `props`, `propertyGroups`, `run`, `test`, `requireAuth`, `errorHandlingOptions`, `outputSchema`, `audience`, `aiMetadata`, `classification` (`packages/pieces/framework/src/lib/action/action.ts:25-42`). `createPiece` takes `displayName`, `logoUrl`, `authors`, `description`, `auth`, `events`, `minimumSupportedRelease`, `maximumSupportedRelease`, `actions`, `triggers`, `categories`, `deprecated` (`packages/pieces/framework/src/lib/piece.ts:115-135`), stores actions/triggers in `_actions`/`_triggers` records with `getAction(actionName)` / `getTrigger(triggerName)` accessors (`packages/pieces/framework/src/lib/piece.ts:20-75`).

`pieces-common` "must not import `@activepieces/shared` (it bundles into every piece). Use `@activepieces/core-utils` or `@activepieces/core-piece-types`." (`packages/pieces/common/.eslintrc.json:10-20`), and its barrel is authentication, helpers, http, polling, stream, validation (`packages/pieces/common/src/index.ts:1-7`). Community pieces are per-integration directories (23,794 chunk entries); the sampled `0codekit` piece wires ~50 imported actions plus `createCustomApiCallAction` into `createPiece({ displayName, categories })` (`packages/pieces/community/0codekit/src/index.ts:1-30`), with `src/i18n/fr.json:1003` and `translation.json:1003`.

## Web, e2e, embed SDK (`packages/web`, `packages/tests-e2e`, `packages/ee`)
`packages/web` (`package.json:145` lines) is React 19 + Vite (`vite build` / `vite` / `vite preview`), with `@xyflow/react@12.3.5` canvas, `@tanstack/react-query`, `react-hook-form@7.71.2`, `zustand@4.5.4`, `tailwindcss@4.1.17`, `socket.io-client`, and `typecheck: tsc --noEmit -p tsconfig.app.json && tsc --noEmit -p tsconfig.spec.json` (`packages/web/package.json:100-145`). `packages/tests-e2e` holds `playwright.config.ts`, `global-setup.ts`, `checkly.config.ts`, `pages/*` (5 files), `scenarios/*` (6 files), `fixtures/*` (2 files). `packages/ee/embed-sdk` holds `src/index.ts:839`.

## Truncation note
The chunk truncates large bodies; do not infer beyond the visible excerpts for: `packages/cli/assets/db.json`, `packages/cli/src/lib/commands/benchmark.ts`, `packages/cli/src/lib/commands/replace-project.ts`, `packages/cli/src/lib/utils/bundle-piece-utils.ts`, `packages/core/execution/src/lib/flows/actions/action.ts`, `packages/core/execution/src/lib/flows/operations/index.ts`, `packages/core/execution/src/lib/workers/job-data.ts`, `packages/core/execution/src/lib/workers/worker-contract.ts`, `packages/core/formula/src/lib/formula-evaluator.ts`, `packages/core/formula/src/lib/function-registry.ts`, `packages/core/piece-types/src/lib/ai-providers.ts`, `packages/pieces/common/src/lib/helpers/index.ts`, and the bulk of `packages/pieces/community/*` (23,794 entries) plus `packages/server/api/*` (1,703 entries) and `packages/web/src/*` (1,199 entries).

**Covers:** `packages/cli`, `packages/core/ai-providers`, `packages/core/execution`, `packages/core/formula`, `packages/core/piece-types`, `packages/core/shared`, `packages/core/utils`, `packages/server/api`, `packages/server/engine`, `packages/server/worker`, `packages/server/sandbox`, `packages/server/utils`, `packages/pieces/framework`, `packages/pieces/common`, `packages/pieces/community`, `packages/pieces/core`, `packages/web`, `packages/tests-e2e`, `packages/ee/embed-sdk`
