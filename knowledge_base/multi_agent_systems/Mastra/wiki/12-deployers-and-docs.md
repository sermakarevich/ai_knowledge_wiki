[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Deployers and Docs
**In one sentence:** This component packages Mastra apps for five deployment targets (Mastra Cloud, Cloudflare Workers, Netlify, Vercel, and workspace sandboxes) and hosts the versioned Docusaurus documentation site under `docs/`.
## Key points
- `CloudDeployer` (`deployers/cloud/src/index.ts:753`) builds a Node server entry with `externals: true` forced on, installs deps with npm into the output dir, and optionally copies Studio assets (`deployers/cloud/src/index.ts:761`).
- The cloud server entry combines the app logger with a `PinoLogger`/`MultiLogger`, ships logs via `HttpTransport` unless `CI=true`, and selects LibSQL Cloud storage only when `MASTRA_STORAGE_URL` + `MASTRA_STORAGE_AUTH_TOKEN` are set (`deployers/cloud/src/index.ts:839`).
- `CloudDeployer.writePackageJson` pins versions from `versions.json`, which `scripts/sync-versions.mjs` regenerates from `@mastra/auth-cloud`, `@mastra/loggers`, `@mastra/libsql`, `@mastra/cloud` (`deployers/cloud/src/index.ts:794`, `deployers/cloud/scripts/sync-versions.mjs:370`).
- `CloudflareDeployer` sets Rollup `platform = 'browser'`, emits `wrangler.json` + `wrangler.jsonc` with `nodejs_compat` flags, writes typescript/execa/readable-stream/module stubs, and keeps `.env` secrets out of `vars` (`deployers/cloudflare/src/index.ts:3074`).
- Two Babel/Rollup plugins guard Workers builds: `mastraInstanceWrapper` rewrites `export const mastra = new Mastra()` into a factory arrow function, and `postgresStoreInstanceChecker` throws when more than one `new PostgresStore()` exists (`deployers/cloudflare/src/babel/mastra-instance-wrapper.ts:2736`, `deployers/cloudflare/src/babel/postgres-store-instance-checker.ts:2789`).
- `NetlifyDeployer` defaults to `target: 'serverless'` (output `.netlify/v1/functions/api`) with an `'edge'` option (output `.netlify/v1/edge-functions`), and its `lint` step fatally rejects `@mastra/libsql` native bindings (`deployers/netlify/src/index.ts:4310`).
- `VercelDeployer` forces `externals: true`, writes Build Output API v3 `config.json` via `getVercelRoutes()`, emits `.vc-config.json` (`handler: index.mjs`, `launcherType: Nodejs`), and rejects `@mastra/libsql` in `lint` (`deployers/vercel/src/index.ts:7978`, `deployers/vercel/src/routes.ts:8304`).
- `SandboxDeployer` (`deployOnBuild = true`) deploys into any `WorkspaceSandbox` with `executeCommand` + networking, defaults to port 4111 and `$HOME/mastra-app`, writes `sandbox-deployment.json`, and ships a server-only `client` resolver plus non-HTTP `deployWorkerToSandbox()` (`deployers/sandbox/src/deployer.ts:5690`, `deployers/sandbox/src/shared.ts:6570`, `deployers/sandbox/src/client/index.ts:5036`).
---
## Cloud deployer (`deployers/cloud`)
`CloudDeployer extends Deployer` with `super({ name: 'cloud' })` (`deployers/cloud/src/index.ts:753`):

```ts
constructor({ studio }: { studio?: boolean } = {}) {
  super({ name: 'cloud' });
  this.studio = studio ?? false;
}
```

Behavior, all in `deployers/cloud/src/index.ts:761`:

| Method | What it does |
|---|---|
| `getUserBundlerOptions()` | Forces `externals: true`; comment cites circular-evaluation deadlocks via `MemoryLibSQL.init()` dynamic imports |
| `deploy()` | No-op (`async deploy(_outputDirectory: string): Promise<void> {}`) |
| `prepare()` | Runs `super.prepare()`, then copies `dist/studio` to `<output>/studio` only when `studio: true` |
| `writePackageJson()` | Reads `versions.json`, `dependencies.set(pkgName, version)` per entry, then delegates to super |
| `lint()` | No-op |
| `installDependencies()` | `installDeps({ path: join(outputDirectory, 'output'), pm: 'npm' })` |
| `bundle(mastraDir, outputDirectory)` | `process.chdir(mastraDir)`, `getMastraEntryFile()`, `getAllToolPaths()`, `prepare()`, `_bundle(getEntry(), ...)`, restore cwd |
| `getAuthEntrypoint()` | Returns `getAuthEntrypoint()` from `utils/auth.ts` |

Generated server entry (`getEntry()`, `deployers/cloud/src/index.ts:839`): imports `createNodeServer, getToolExports` from `#server`, `tools` from `#tools`, `mastra` from `#mastra`, `MultiLogger`, `PinoLogger`, `HttpTransport`, `LibSQLStore/LibSQLVector`, `scoreTracesWorkflow`; emits three `READINESS` JSON logs (`Server starting`, `Server started`, `Runner Initialized`) tagged with `TEAM_ID`/`PROJECT_ID`/`BUILD_ID`; ends with `createNodeServer(mastra, { studio, swaggerUI: false, tools })` plus `successEntrypoint()`.

Runtime env contract (`deployers/cloud/README.md:39`, `deployers/cloud/src/index.ts:850`):

| Variable | Effect |
|---|---|
| `MASTRA_STORAGE_URL` + `MASTRA_STORAGE_AUTH_TOKEN` | `new LibSQLStore`/`LibSQLVector` + `mastra.setStorage(storage)`; else init user storage unless `disableInit` |
| `BUSINESS_API_RUNNER_LOGS_ENDPOINT` + `BUSINESS_JWT_TOKEN` | `HttpTransport` log shipping; skipped when `CI=true` |
| `RUNNER_START_TIME`, `TEAM_ID`, `PROJECT_ID`, `BUILD_ID` | Readiness timing/metadata |
| `REPORTER_API_URL` + `REPORTER_API_URL_AUTH_TOKEN` | `successEntrypoint()` POSTs `{projectId, buildId, status:'success', url, userIpAddress}`, skipped when `CI=true` (`deployers/cloud/src/utils/report.ts:2406`) |

Auth entrypoint (`deployers/cloud/src/utils/auth.ts:1456`): builds `tokensObject` from `PLAYGROUND_JWT_TOKEN`/`BUSINESS_JWT_TOKEN`, emits `MastraCloudServiceAuth extends SimpleAuth` (allows `/api` path and `business-api` users), optional `MastraCloudAuthProvider` when `MASTRA_CLOUD_API_URL` is set, merged via `CompositeAuth` with default `MastraRBACCloud` role mapping (`owner: ['*']`, `admin/api`, `member`, `viewer`, `_default: []`).

Support utils: `constants.ts` reads `TEAM_ID/PROJECT_ID/BUILD_ID/BUILD_URL/LOG_REDIS_URL/BUSINESS_JWT_TOKEN/PLAYGROUND_JWT_TOKEN/USER_IP_ADDRESS/MASTRA_DIRECTORY` (default `src/mastra`), `PROJECT_ENV_VARS` via `safelyParseJson`, `PROJECT_ROOT` (`deployers/cloud/src/utils/constants.ts:1538`); `deps.ts` detects pm from lockfiles (`pnpm-lock.yaml`/`package-lock.json`/`yarn.lock`/`bun.lock`, parent-dir walk, memoized), `installNodeVersion` via `n .nvmrc/.node-version` → `n auto`, `installDeps` args `['install', '--legacy-peer-deps=false', '--force']`, `runScript` adds `run` only for npm, `runBuildCommand`/`runInstallCommand` via `sh -c` (`deployers/cloud/src/utils/deps.ts:1890`); `execa.ts` pipes stdout/stderr through a Pino writable stream with `PROJECT_ENV_VARS` merged into env (`deployers/cloud/src/utils/execa.ts:2053`); `file.ts` resolves `index.ts` then `index.js` under `MASTRA_DIRECTORY`, throwing `MASTRA_ENTRY_FILE_NOT_FOUND` (`deployers/cloud/src/utils/file.ts:2240`); `logger.ts` adds a `RedisTransport` pushing to `builder:logs:<team>:<project>:<build>` with 2-day TTL (`deployers/cloud/src/utils/logger.ts:2269`).

Package: `@mastra/deployer-cloud`, `engines node >=22.13.0`, deps `@mastra/deployer`, `@mastra/loggers`, `execa`, `fs-extra`, `pino`, `redis` (`deployers/cloud/package.json:281`); `tsdown` build copies `@internal/playground/dist` to `dist/studio` (`deployers/cloud/tsdown.config.ts:2456`); 67 tests across 5 files per `TEST_DOCUMENTATION.md` (`deployers/cloud/TEST_DOCUMENTATION.md:61`).

## Cloudflare deployer (`deployers/cloudflare`)
`CloudflareDeployer extends Deployer`, `super({ name: 'CLOUDFLARE' })`, `this.platform = 'browser'` so conditional exports resolve to worker-safe code instead of Node `https` paths (`deployers/cloudflare/src/index.ts:3074`). Constructor maps deprecated `projectName→name`, `d1Databases→d1_databases`, `kvNamespaces→kv_namespaces` with `console.warn`, and warns `workerNamespace` is unused (`deployers/cloudflare/src/index.ts:3101`).

`writeFiles()` (`deployers/cloudflare/src/index.ts:3118`): warns that `.env` keys are excluded from `wrangler.jsonc` vars (upload via `wrangler secret bulk .env`); writes four stubs into the output dir — `typescript-stub.mjs` (empty default + null-returning `createSourceFile/createProgram`, `ScriptTarget.Latest = 99`), `execa-stub.mjs` (throwing `execa`), `readable-stream-stub.mjs` (re-export of `node:stream`), `module-stub.mjs` (`createRequire` throwing, `resolve` echoing); default wrangler config:

```json
{ "name": "mastra", "compatibility_date": "2025-04-01",
  "compatibility_flags": ["nodejs_compat", "nodejs_compat_populate_process_env"],
  "observability": { "logs": { "enabled": true } },
  "main": "./index.mjs" }
```

plus user config and stub `alias` (user alias wins); writes both `wrangler.json` (output dir) and auto-generated `wrangler.jsonc` (project root, placeholder header comment). Worker entry defers all imports into `fetch(request, env, context)`, calls `mastra()` factory, registers `scoreTracesWorkflow`, serves via `createHonoServer(..., { tools, browserStream: false })` (`deployers/cloudflare/src/index.ts:3264`). `getBundlerOptions` disables `enableEsmShim`, adds `nodeBuiltinsExternal()` (bare Node builtins stay external for `nodejs_compat`) and a `#polyfills` virtual module, and conditionally adds the two Babel plugins when `@mastra/pg` is present (`deployers/cloudflare/src/index.ts:3291`; tail of this function truncated in chunk).

`CloudflareSecretsManager` (`deployers/cloudflare/src/secrets-manager/index.ts:3941`): `baseUrl https://api.cloudflare.com/client/v4`; `createSecret({workerId, secretName, secretValue})` PUTs `{name, text}`; `createProjectSecrets` names the secret `PROJECT_<CUSTOMERID>` with JSON-stringified env; `deleteSecret`/`listSecrets` use Bearer `apiToken`.

## Netlify deployer (`deployers/netlify`)
```ts
export interface NetlifyDeployerOptions { target?: 'serverless' | 'edge'; } // default 'serverless'
```
`outputDir` is `.netlify/v1/functions/api` (serverless) or `.netlify/v1/edge-functions` (edge); edge installs without arch constraints while serverless pins `linux/x64/gnu`; edge unshifts `nodeBuiltinPrefix()` (adds `node:` prefix) and `stubEdgeIncompatibleModules()` (`bufferutil`, `utf-8-validate`, `typescript` → `export default undefined;`) and strips those from Rollup externals; `enableEsmShim` is on except for edge (`deployers/netlify/src/index.ts:4254`). `bundle()` writes Frameworks API `config.json` (edge: `edge_functions: [{function:'index', path:'/*'}]`; serverless: `node_bundler:'none'`, redirect `/* → /.netlify/functions/api/:splat`) then moves `.netlify/v1` to cwd; entry is `hono/netlify` `handle(app)` with `scoreTracesWorkflow` registration (`deployers/netlify/src/index.ts:4396`). `deploy()` only logs that dashboard deploys are required; `lint()` exits 1 on `@mastra/libsql`.

## Vercel deployer (`deployers/vercel`)
`super({ name: 'VERCEL' })`, `outputDir = .vercel/output/functions/index.func`, `studio` defaults false, remaining options become `.vc-config.json` overrides (`deployers/vercel/src/index.ts:7962`). Forces `externals: true` (cites issue #14860, Node exit 13 TLA deadlocks). `prepare()` writes Build Output v3 `config.json` and, when `studio`, copies `dist/studio` to `.vercel/output/static` and injects same-origin Studio config (`window.location.*`, `apiPrefix '/api'`) via `injectStudioHtmlConfig`. Entry exports all HTTP verbs via `hono/vercel` `handle(app)` (`deployers/vercel/src/index.ts:8035`). `bundle()` writes `.vc-config.json` `{handler:'index.mjs', launcherType:'Nodejs', runtime:'nodejs<major>.x', shouldAddHelpers:true}` plus optional `maxDuration/memory/regions`, then moves `.vercel/output` to cwd. `getVercelRoutes({studio, studioRouteRoots})`: non-studio → `[{src:'/(.*)', dest:'/'}]`; studio → SPA roots serve `/index.html`, `{handle:'filesystem'}`, catch-all to `/` (`deployers/vercel/src/routes.ts:8294`). `VercelDeployerOptions extends VcConfigOverrides { studio?: boolean }` (`deployers/vercel/src/types.ts:8325`). `deploy()` logs deprecation; `lint()` exits 1 on `@mastra/libsql`.

## Sandbox deployer (`deployers/sandbox`)
Positioning: ephemeral previews/CI smoke/agent-verification, not production hosting (`deployers/sandbox/README.md:4595`). `SandboxDeployer` has `deployOnBuild = true`, `port` default `DEFAULT_PORT = 4111`, `studio` default true, `remoteDir` default `$HOME/mastra-app` (`REMOTE_DIR_NAME = 'mastra-app'`), env merge order `.env < .env.production < .env.local` overridden by explicit `env`, `externals: true` bundling, `sandbox-deployment.json` manifest + optional Edge Config alias on `deploy()` (`deployers/sandbox/src/deployer.ts:5653`, `deployers/sandbox/src/shared.ts:6561`, `deployers/sandbox/src/manifest.ts:6530`).

`shared.ts` helpers: `resolveRemoteDir`, `shellQuote`, `runInSandbox` (via `sh -c`, secrets-safe error labels), `killPreviousServer` (pidfile + 5s wait + SIGKILL), `launchServer` (detached `nohup`, pidfile-managed, not `processes.spawn()`), `tailServerLog`, `waitForHealthy` (polls `/api`, `<500` counts, ignores 410/`x-vercel-error` provider-edge responses) (`deployers/sandbox/src/shared.ts:6561`).

Public surface (`deployers/sandbox/src/index.ts:6501`): `SandboxDeployer`, `deployToSandbox`/`buildLaunchScript` (engine), `deployWorkerToSandbox`/`attachWorkerDeployment` (worker), `SandboxWorkerCapabilityError`, `updateEdgeConfigAlias`, manifest read/write. Worker model (`deployers/sandbox/src/types.ts:6726`): `DeployWorkerToSandboxOptions` requires `executionId`, trusted `command`+`args` (never shell expressions), `mode: 'worker'|'job'`, staged `SandboxWorkerInput` (`stdin`|`file`, default 16 MiB cap), `resourceLimits` with `SandboxWorkerCapabilityError` (`SANDBOX_WORKER_CAPABILITY_UNAVAILABLE`) on unenforceable limits; statuses `starting|running|exited|resource_exhausted|cancelled|timed_out|failed|provider_unavailable|unknown`; handles expose `status/readOutput/cancel/stop/destroy/relaunch`. Client (`deployers/sandbox/src/client/index.ts:5036`) is server-only (throws when `window` exists): `getDeployment({sandbox, port, wake=false, remoteDir, healthCheckPath='/api', healthCheckTimeoutMs})` resolves URL without waking by default.

## Docs site (`docs/`)
Docusaurus site (`docs/docusaurus.config.ts:9508`, `docs/package.json:9800`, `docs/turbo.json:256520`) with content families per `docs/AGENTS.md:8611`: `src/content/en/docs` (product), `src/content/en/integrations` (external + deploy platforms), `src/content/en/reference` (API/config), `src/content/en/models` (generated, do not edit). Deployer-relevant pages present: `reference/deployer/{index,cloudflare,netlify,vercel}.mdx` and `docs/deployment/{cloud-providers,mastra-server,monorepo,overview,sandbox,web-framework,workers,workflow-runners}.mdx` (chunk headers at 160010–160413, 22161–22967). Authoring guardrails: Vale config lints `docs/guides/reference` MDX with `write-good` + `ai-tells` (+ project `ai-tells-overrides`) and project vocabulary `Mastra` (`docs/.vale.ini:8530`); remark preset via `@mastra/lint-docs` (`docs/.remarkrc.mjs:8518`); style rules live in `docs/styles/{ai-tells,ai-tells-overrides,signs-of-ai-writing,write-good}` with vocabularies `accept.txt`/`reject.txt`; Playwright specs cover navigation, og-images, smoke (`docs/tests/navigation.spec.ts:255907`, `og-image.spec.ts:256221`, `smoke.spec.ts:256289`).

## Truncation note
The chunk cut file bodies at the listed points, so claims above use only the visible portions: `deployers/cloud/src/index.test.ts` (cut at chunk:735), `deployers/cloudflare/src/index.ts` (cut mid-`getBundlerOptions` at chunk:3326), `deployers/sandbox/CHANGELOG.md` (cut at chunk:4592), `deployers/sandbox/src/worker.test.ts` (cut at chunk:7371), `deployers/sandbox/src/worker.ts` (cut at chunk:7707), plus many long `docs/` files (e.g. `docs/custom.css` at chunk:9505, `docs/scripts/*` at 10308–11655, and long `.mdx` content pages from chunk:17467 onward). `docs/` coverage here is therefore structural (file list, config, key pages) rather than page-by-page content.

**Covers:** `deployers/cloud`, `deployers/cloudflare`, `deployers/netlify`, `deployers/vercel`, `deployers/sandbox`, `docs/`
