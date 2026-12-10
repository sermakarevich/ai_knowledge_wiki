[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# E2E Tests and EE
**In one sentence:** The `e2e-tests/` tree validates published Mastra packages by snapshotting the monorepo, publishing to an isolated Verdaccio registry, and installing/running customer-like projects, while `ee/` holds only the Enterprise Edition license text.
## Key points
- Local-registry harness snapshots the monorepo (`prepareMonorepo`), publishes snapshot tags to Verdaccio, and tears everything down, with per-suite tags/filters resolved by `publish-roots.js` (`e2e-tests/_local-registry-setup/prepare.js:139`, `e2e-tests/_local-registry-setup/registry.js:185`, `e2e-tests/_local-registry-setup/publish-roots.js:7`).
- Installs go through `installWithRetry(command, args, { cwd, env, retries = 3 })` with transient-registry detection (`TRANSIENT_PATTERNS`, `isTransient`) and `runOrThrow(command, args, { cwd, env })`, both spawning without a shell (`e2e-tests/_local-registry-setup/install.js:23`, `e2e-tests/_local-registry-setup/install.js:54`, `e2e-tests/_local-registry-setup/install.js:104`).
- Verdaccio is pinned to `storage: ./storage`, `max_body_size: 100mb`, hardened npmjs uplink (`timeout: 60s`, `max_fails: 20`, `fail_timeout: 1s`, `maxage: 30m`), and `@mastra/*` / `mastra` / `create-mastra` are never proxied to npm so missing publishes fail fast (`e2e-tests/_local-registry-setup/verdaccio.yaml:1`, `e2e-tests/_local-registry-setup/verdaccio.yaml:6`, `e2e-tests/_local-registry-setup/verdaccio.yaml:29`).
- `client-js` e2e reuses one shared factory (`createTestServerSetup({ variant })`) that boots Hono + `MastraServer` on a random port, wires LibSQL/file stores plus `MastraStorageExporter({ strategy: 'realtime' })`, and exposes `POST /e2e/reset-storage`; zod-v3 and zod-v4 suites are thin wrappers calling `createAgentTests/createMemoryTests/createObservabilityTests/createToolTests/createVectorTests/createWorkflowTests` with `fileParallelism: false` (`e2e-tests/client-js/_test-utils/src/server-setup.ts:101`, `e2e-tests/client-js/_test-utils/src/server-setup.ts:190`, `e2e-tests/client-js/zod-v3/vitest.config.ts:8`, `e2e-tests/client-js/zod-v4/setup.ts:3`).
- Registry-consuming suites (`commonjs`, `deployers`, `monorepo`, `no-bundling`, `create-mastra`, `experiment-worker`, `softwarefactory`, `type-check`) share one setup shape: try `setupPublishedRegistryFromEnv`/`startPublishedRegistryFromEnv` first, else `prepareMonorepo` + `startRegistry` + `publishPackages(await getSuitePublishFilters(rootDir, '<suite>'), tag, ...)`, then `project.provide('tag'/'registry')` (`e2e-tests/commonjs/setup.ts:17`, `e2e-tests/deployers/setup.ts:17`, `e2e-tests/create-mastra/setup.ts:66`, `e2e-tests/experiment-worker/setup.ts:46`).
- `experiment-worker` is a scenario-driven harness (`scenarios/index.ts`, `helpers/run-protocol.ts`, `helpers/command.ts`, `helpers/materialize-project.ts`) with `pr`/`full`/`gated` tiers, isolated install roots, artifact relocation checks, and published-registry digest enforcement (`MASTRA_E2E_REGISTRY_ARTIFACT_DIGEST`, `MASTRA_EXPERIMENT_E2E_REQUIRE_PUBLISHED_REGISTRY`) (`e2e-tests/experiment-worker/scenarios/index.ts:1`, `e2e-tests/experiment-worker/helpers/run-protocol.ts:14`, `e2e-tests/experiment-worker/setup.ts:60`).
- Output/type/compat gates are standalone suites: `pkg-outputs/bundle.test.ts` (ESM `.js`/`.d.ts` vs CJS `.cjs`/`.d.cts`, no static native imports, devDep bundling), `type-check` (install-then-`vitest run` on `*.test-d.ts`, incl. `vitest.mcp.config.ts`), `workspace-compat` (`{{TAG}}` fixtures × matching/old-core/old-client), `workspace-tools` (`with-ast-grep` vs `without-ast-grep` gating `mastra_workspace_ast_edit`), `softwarefactory` (sync-template → scaffold → `npm run check/build/dev` probes `/` + `/api/tools`), `create-mastra` (`pnpm dlx <binary>@<tag> create`, version pin checks) (`e2e-tests/pkg-outputs/bundle.test.ts:21`, `e2e-tests/type-check/test.ts:38`, `e2e-tests/workspace-compat/workspace-compat.test.ts:61`, `e2e-tests/workspace-tools/workspace-tools.test.ts:53`, `e2e-tests/softwarefactory/softwarefactory.test.ts:29`, `e2e-tests/create-mastra/create-mastra.test.ts:30`).
- `ee/` contains a single 76-line source-available license (`MASTRA ENTERPRISE EDITION LICENSE Version 2.0`, effective September 22nd, 2026): Development-and-Testing allowed, Production Use requires a written agreement plus a valid `License Key`, with key issuance/expiry/non-transferability/verification rules (`ee/LICENSE:1`, `ee/LICENSE:24`, `ee/LICENSE:40`).
---
## Local registry setup (`e2e-tests/_local-registry-setup/`)
Reusable publish-to-Verdaccio harness. Entry re-exports all four modules:
```js
export * from './registry.js';
export * from './publish.js';
export * from './prepare.js';
export * from './install.js';
```
(`e2e-tests/_local-registry-setup/index.js:1`)

Install helpers (`e2e-tests/_local-registry-setup/install.js:23`):
```js
const TRANSIENT_PATTERNS = [
  /ERR_PNPM_FETCH_404/,
  /ERR_PNPM_FETCH_5\d\d/,
  /ERR_PNPM_REGISTRIES_MISMATCH/,
  /is not in the npm registry/,
  /ECONNRESET|ETIMEDOUT|ECONNREFUSED|EAI_AGAIN/,
  /socket hang up/,
  /request to .* failed/,
];
export function installWithRetry(command, args, { cwd, env, retries = 3 } = {}) { /* spawnSync + classify + retry with attempt*5s delay */ }
export function runOrThrow(command, args, { cwd, env } = {}) { /* spawnSync, throw on result.error or status !== 0 */ }
```

Monorepo snapshot (`e2e-tests/_local-registry-setup/prepare.js:24`):
- `execWithTimeout(command, options, timeout)` — `spawn(..., { shell: true, stdio: ['ignore','inherit','inherit'], detached })`, kills process group with `SIGKILL` on timeout.
- `retryWithTimeout(fn, timeout, name, retryCount = 0)` — `maxRetries = 2`, 10-minute `defaultTimeout`.
- `stripWorkspaceTrustPolicy(monorepoDir)` — removes `blockExoticSubdeps`, `trustPolicy`, `trustPolicyIgnoreAfter`, `minimumReleaseAge` lines from `pnpm-workspace.yaml`.
- `prepareMonorepo(monorepoDir, glob, tag)` — commits dirty state as `SAVEPOINT` (with `GIT_AUTHOR_NAME/EMAIL`), rewrites `workspace:*` deps to `workspace:*`, swaps changeset changelog to `@changesets/cli/changelog`, deletes existing `.changeset/*.md`, writes one `test-<iso>.md` patch changeset for all non-private packages, runs `pnpm changeset-cli pre exit` then `pnpm changeset-cli version --snapshot <tag>`; returns `() => cleanup(monorepoDir, shelvedChanges)` (`git checkout .`, `git clean -fd`, optional `git reset --soft HEAD~1`).

Publish routing (`e2e-tests/_local-registry-setup/publish-roots.js:7`):
```js
const SHARED_REGISTRY_SUITES = {
  commonjs:           { tag: 'commonjs-e2e-test',         manifestGlobs: ['e2e-tests/commonjs/template/package.json'] },
  monorepo:           { tag: 'monorepo-test',              manifestGlobs: ['e2e-tests/monorepo/template/**/package.json'] },
  'no-bundling':      { tag: 'no-bundling-test',          manifestGlobs: ['e2e-tests/no-bundling/template/package.json'], extraRoots: ['@mastra/deployer'] },
  deployers:          { tag: 'deployers-e2e-test',        manifestGlobs: ['e2e-tests/deployers/template/**/package.json'], extraRoots: ['@mastra/deployer-vercel', '@mastra/deployer-netlify'] },
  'type-check':       { tag: 'type-check-test',           manifestGlobs: ['e2e-tests/type-check/template/package.json'] },
  'create-mastra':    { tag: 'create-mastra-e2e-test',    manifestGlobs: [], extraRoots: ['create-mastra'], includeCreateMastraBuildRoots: true },
  'experiment-worker':{ tag: 'experiment-worker-e2e-test',manifestGlobs: ['e2e-tests/experiment-worker/fixtures/**/package.json'], extraRoots: ['@mastra/deployer'] },
  softwarefactory:    { tag: 'softwarefactory-e2e-test',  manifestGlobs: [], linkManifests: ['mastracode/web/package.json'] },
};
```
Exported API: `getSuitePublishRoots(rootDir, suiteName)`, `getSuitePublishFilters` (→ `--filter="<root>..."`), `getSharedRegistryPublishRoots/Filters/Groups`. `collectSnapshotDependencies` matches deps pinned exactly to the suite tag; `collectLinkDependencies` picks up `link:`/`workspace:` specs (skipping `@internal/*`); create-mastra roots come from `packages/create-mastra/turbo.json` `build.dependsOn` (`@mastra/*#build`).

Publish + registry lifecycle (`e2e-tests/_local-registry-setup/registry.js:65`, `:151`, `:185`; `e2e-tests/_local-registry-setup/publish.js:3`):
```js
publishPackages(args, tag, monorepoDir, registry) // pnpm [...filters] publish --registry=<url> --no-git-checks --tag=<tag>
runRegistry(verdaccioPath, args, childOptions)    // fork, resolve on msg.verdaccio_started
startRegistry(verdaccioPath, port, location, configPath) // writes MASTRA_E2E_REGISTRY_PID_FILE, sets npm/pnpm //localhost:<port>/:_authToken
startPublishedRegistry({ port=4873, storageDir, configPath, verdaccioPath }) // requires existing storageDir + configPath
startPublishedRegistryFromEnv()  // needs MASTRA_E2E_REGISTRY_STORAGE + MASTRA_E2E_REGISTRY_TAG together, else null
setupPublishedRegistryFromEnv(project) // project.provide('tag'/'registry'), returns () => stopRegistry(...)
createPublishedRegistry({ rootDir, tag, port=4873, configPath, storageDir, publishFilters, publishGroups, verdaccioPath })
  // validates storageDir == <configDir>/storage, copies verdaccio.yaml if absent,
  // loops groups: teardown = prepareMonorepo(...); publishPackages(...); writes metadata.json { tag, registryPort, registryUrl, storageDir, configPath }
```
`publish-ci-registry.js` (`e2e-tests/_local-registry-setup/publish-ci-registry.js:4`) reads `MASTRA_E2E_ROOT_DIR`, `MASTRA_E2E_REGISTRY_DIR`, `MASTRA_E2E_REGISTRY_TAG` (`e2e-ci-<runId>-<attempt>`), `MASTRA_E2E_REGISTRY_PORT` (4873) and publishes the shared group plus per-suite groups.

Verdaccio config (`e2e-tests/_local-registry-setup/verdaccio.yaml:1`):
| Key | Value |
|---|---|
| `storage` | `./storage` |
| `max_body_size` | `100mb` |
| `uplinks.npmjs.url` | `https://registry.npmjs.org/` |
| `uplinks.npmjs.timeout / max_fails / fail_timeout / maxage / cache` | `60s / 20 / 1s / 30m / true` (+ keepAlive agent, `maxSockets: 40`) |
| `@mastra/*`, `mastra`, `create-mastra` | `access/publish/unpublish: $all`, no `proxy` (404 unless locally published) |
| `**` | `proxy: npmjs` |
| `security.api.legacy` | `true`; audit middleware disabled; `log: [{ type: stdout, format: pretty, level: error }]` |
Dependencies: `get-port`, `tinyglobby`, `verdaccio`, `verdaccio-auth-memory` (`e2e-tests/_local-registry-setup/package.json:6`); one patch `body-parser@1.20.6` (`require('raw-body').default || require('raw-body')`) plus an overrides-heavy `pnpm-workspace.yaml` (Vanta-pinned `raw-body`, `http-cache-semantics`, `handlebars`).

## Client-JS e2e (`e2e-tests/client-js/`)
Shared utils package `@internal/client-js-test-utils` (`e2e-tests/client-js/_test-utils/package.json:2`) re-exports `agent/memory/observability/tool/vector/workflow-tests` + `server-setup` (`e2e-tests/client-js/_test-utils/src/index.ts:1`). Each factory takes `{ testNameSuffix?, agentName?/vectorName?/workflowId? }`, reads `baseUrl` via `inject('baseUrl')`, and constructs `new MastraClient({ baseUrl, retries: 0 })`.
- `agent-tests.ts` (`e2e-tests/client-js/_test-utils/src/agent-tests.ts:6`): `listAgents` record check, `getAgent(agentName).details()` name/instructions (`You are a helpful test assistant.`) and tools `calculator`+`greeter`, reject on `nonexistent-agent`.
- `memory-tests.ts` (`e2e-tests/client-js/_test-utils/src/memory-tests.ts:8`): `POST /e2e/reset-storage` in `beforeAll`; create/get/update/list/save-messages/delete thread flow with `agentId/resourceId/title/metadata`.
- `observability-tests.ts` (`e2e-tests/client-js/_test-utils/src/observability-tests.ts:24`): `beforeAll` resets storage, `agent.generate([{ role:'user', content:'Hello, just testing!' }])`, waits 5s for batch flush, seeds `createScore({ scorerId: 'e2e-test-scorer', score: 0.95 })` + `createFeedback({ source:'user', feedbackType:'thumbs' })`; covers `listTraces({ filters: { entityType/entityId/startedAt/endedAt }, pagination, orderBy })`, `getTrace(traceId)`, legacy `getTraces`.
- `tool-tests.ts` (`e2e-tests/client-js/_test-utils/src/tool-tests.ts:9`): `listTools` has `calculator`+`greeter`; `tool.execute({ data })` returns `{ result }`/`{ greeting }`; invalid Zod input resolves `{ error: true, message: string }` with HTTP 200.
- `vector-tests.ts` (`e2e-tests/client-js/_test-utils/src/vector-tests.ts:6`): `createIndex({ indexName, dimension: 3, metric: 'cosine' })`, upsert 3 axis vectors, `query({ queryVector, topK })` label assertions, cleanup in `afterAll`.
- `workflow-tests.ts` (`e2e-tests/client-js/_test-utils/src/workflow-tests.ts:7`): `listWorkflows`/`getWorkflow(workflowId).details()` (`add-workflow`), `createRun()` → `run.startAsync({ inputData: { a, b } })` → `{ status:'success', result: { result } }`, `runs()`/`runById(runId)` snapshot checks.
- `server-setup.ts` (`e2e-tests/client-js/_test-utils/src/server-setup.ts:78`): `createTestServerSetup({ variant }: TestServerSetupConfig)` → `storageId = client-js-e2e-storage-<variant>`, `serviceName = client-js-e2e-<variant>`; file-backed LibSQL (`file:<tmpdir>/mastra-libsql-<uuid>.db`) + `MastraCompositeStore` (libsql domains + in-memory observability), `LibSQLVector` temp file, `Memory({ storage })`, `calculator`/`greeter` tools, `add-workflow` (`add-numbers` step), `testAgent` with `MockLanguageModelV2`, `Observability({ configs: { default: { serviceName, exporters: [new MastraStorageExporter({ strategy: 'realtime' })] } } })`, `registerApiRoute('/e2e/reset-storage', { method: 'POST', ...dangerouslyClearAll... })`; `waitForServer(baseUrl)` polls `GET /api/agents`; provides `baseUrl`+`port`.
- Thin suites: `zod-v3` pins `zod: ^3.25.76`, `zod-v4` pins `zod: ^4.6.4`; each has `agents/memory/observability/tools/vectors/workflows.test.ts` calling the factory with `testNameSuffix: 'zod v3'/'zod v4'`, `setup.ts` = `createTestServerSetup({ variant: 'zod-v3'/'zod-v4' })`, `vitest.config.ts` with `environment: 'node'`, `testTimeout/hookTimeout: 60000`, `globalSetup: './setup.ts'`, `fileParallelism: false` (shared server + reset-storage).

## Per-template suites (commonjs / deployers / monorepo / no-bundling)
Same lifecycle shape; only tag, template, and assertions differ.
- `commonjs` (`tag: commonjs-e2e-test`): `commonjs.test.ts` builds fixture via `setupTestProject`, runs `tsc` (exit 0), executes `dist/index.js` and asserts `weatherAgent.name === 'Weather Agent'` + instructions snapshot (`e2e-tests/commonjs/commonjs.test.ts:9`).
- `deployers` (`tag: deployers-e2e-test`): `bundler-analysis.test.ts` + `cloudflare.test.ts`; template `template/cloudflare/` has `weather-agent.ts`, `api/route/test.ts`, `weather-tool.ts`, `weather-workflow.ts` (`e2e-tests/deployers/template/cloudflare/package.json:1`).
- `monorepo` (`tag: monorepo-test`): `monorepo.test.ts` (1757 lines, truncated in chunk) + `bun-workspace.test.ts`; template is a mini-pnpm workspace (`apps/custom` + `packages/alias-source|hello-world|inner-tools|lodash-test|native-binding-package|subpath-only|transitive-a/b/c`) exercising aliases, browser/node replacements, subpaths, transitive workspace deps (`e2e-tests/monorepo/template/pnpm-workspace.yaml:1`).
- `no-bundling` (`externals-true.test.ts`): `setupTemplate(fixturePath, 'pnpm')`, `pnpm build`, manages `activeProcesses` with `AbortController` + `SIGINT/SIGTERM` cleanup (`e2e-tests/no-bundling/externals-true.test.ts:18`); template adds `scorers/weather-scorer.ts` and `utils/build-flags.ts` (`e2e-tests/no-bundling/template/src/utils/build-flags.ts:1`).
Each `setup.ts` first tries published-registry mode, else temp-dir Verdaccio + `getSuitePublishFilters(rootDir, '<suite>')`; each `prepare.js` exposes `setupTestProject`/`setupTemplate(fixturePath, pkgManager)` doing registry-aware install.

## Create-mastra, softwarefactory, type-check
- `create-mastra` (`tag: create-mastra-e2e-test`): `setup.ts` also builds `./packages/cli` (`build:lib`) and `./packages/create-mastra` (`build`), provides `tag/registry/publishedVersions` for `mastra,@mastra/core,duckdb,libsql,memory,observability`; test runs `pnpm dlx --config.registry=<registry> <create-mastra|mastra>@<tag> [create] <project> --no-skills --no-git`, compares `normalizedManagedProject` (manifest with `<mastra-version>` placeholders, `src/mastra/agents/agent.ts`, `index.ts`, `.env.example`), `getInstalledVersions` via `pnpm list --depth 0 --json`, and `waitForServer`/`waitForServerStop` probes (`e2e-tests/create-mastra/create-mastra.test.ts:30`, `e2e-tests/create-mastra/setup.ts:30`).
- `softwarefactory`: `setup.ts` uses `getSuitePublishFilters(rootDir, 'softwarefactory')` (roots from `mastracode/web/package.json` link deps); test runs `mastracode/web prebuild`, builds `./packages/cli` + `mastracode/mastra-factory`, `sync-template.mjs --out <dir> --tag <tag>`, git-inits template, scaffolds via `dist/index.js factory --no-platform --template <dir>`, then asserts `.env` has only `# WORKOS_API_KEY=`-style commented placeholders, `npm run check`, `npm run build`, boots `npm run dev` (`MASTRACODE_AUTH_DISABLED=1`) and probes `/` + `/api/tools` + `/web/config/providers` across `localhost/127.0.0.1/::1` (`e2e-tests/softwarefactory/softwarefactory.test.ts:29`).
- `type-check` (`tag: type-check-test`): `setup.ts` + `prepare.js:setupTemplate(fixturePath, 'pnpm')`; `test.ts` mocks `TestProject.provide`, captures `tag/registry`, installs fixture, then `spawnSync('pnpm', ['vitest','run'])` plus `vitest.mcp.config.ts` run; template holds `client-js/*.test-d.ts`, `core/*.test-d.ts` (agent, tool, workflow, auth, request-context, subagent, server, agent-message-input), `mcp/transport.test-d.ts`, with `tsconfig.json / tsconfig.exact-optional.json / tsconfig.mcp.json` (`e2e-tests/type-check/test.ts:38`, `e2e-tests/type-check/template/vitest.config.ts:1`).

## Experiment-worker (`e2e-tests/experiment-worker/`)
Validates published+installed `mastra experiment build` from isolated customer projects (`README.md`). Local commands: `pnpm test:experiment` (credential-free PR gate), `test:full`, `test:full:strict`, `test:scenario -- <id>`, `test:workflow-routing`.
- Fixtures: `monorepo` (`@fixture/local-model: workspace:*`), `native` (native-dep layout), `npm`, `yarn` (`.yarnrc.yml`), `postgres` (Docker service), `resources` (563-line index, truncated), `runtime` (`e2e-tests/experiment-worker/fixtures/<name>/package.json:1`).
- `scenarios/index.ts` (`e2e-tests/experiment-worker/scenarios/index.ts:1`): `ScenarioDefinition { id, fixture, isolationKey, tier: 'pr'|'full'|'gated', services, credentials, timeoutMs, assertions }`; 27 exported scenarios (e.g. `minimal-agent`, `copied-artifact`, `mocked-tool-agent`, `resumable-workflow`, `process-cancellation`, `truncated-input`, `workspace-*`, `postgres`, `npm-minimal`, `yarn-minimal`, `pnpm-monorepo`, `portability-isolation`, `kitchen-sink`, `negative-*`, `native-duckdb`).
- Helpers: `command.ts` (`runCommand`, `killProcessGroup`), `run-protocol.ts` (`createRunRequest(manifest, { targetId, targetType, items, scorers, allowedToolIds, timeoutMs, concurrency })`, canonical digest, `protocolVersion: '1'`), `build-worker.ts`, `materialize-project.ts`, `install-project.ts`, `copy-artifact.ts`, `inspect-manifest.ts`, `process-cleanup.ts`, `report.ts`, `registry-digest.ts` (`computeRegistryArtifactDigest`), `assertion-evidence.ts`, `scenario-reporter.ts` (`e2e-tests/experiment-worker/helpers/run-protocol.ts:14`).
- `setup.ts` (`e2e-tests/experiment-worker/setup.ts:22`): creates `runRoot/artifacts/reports` (honors `MASTRA_EXPERIMENT_E2E_REPORT_DIR`), validates `MASTRA_E2E_REGISTRY_STORAGE/TAG (+ARTIFACT_PATH/DIGEST)` with `computeRegistryArtifactDigest` when in published mode (`registryMode: 'published'`, `assertPublishedPackages(mastra,@mastra/core)`), else `pnpm build:cli` + local Verdaccio + `getSuitePublishFilters(rootDir,'experiment-worker')` (`registryMode: 'local'`); provides `tag/registry/registryMode/registryArtifactDigest/runRoot/artifactRoot/reportRoot`.
- Env contract (`README`): published CI mode needs `MASTRA_E2E_REGISTRY_STORAGE/CONFIG/TAG/ARTIFACT_PATH/ARTIFACT_DIGEST/PORT` + `MASTRA_EXPERIMENT_E2E_REQUIRE_PUBLISHED_REGISTRY=1`; gated interfaces run in `experiment-worker-e2e-gated` env, missing creds → `status: skipped` (`GATED_CREDENTIALS_MISSING`).
- Tests assert install roots never share `node_modules`, copied artifacts have no source-workspace refs, and cleanup covers only harness-created temp paths/process groups/ports/registries/DBs/containers.

## Package outputs, workspace compat/tools (`e2e-tests/pkg-outputs/`, `e2e-tests/workspace-compat/`, `e2e-tests/workspace-tools/`)
- `pkg-outputs/bundle.test.ts` (`e2e-tests/pkg-outputs/bundle.test.ts:14`): iterates `@manypkg/get-packages` (minus `@mastra/longmemeval, dane, mcp-docs-server, mcp-registry-registry, mastra-docs`); asserts `type: 'module'`, `@internal/* → private: true`, per-`exports` entry `import.default → .js` + `import.types → .d.ts` and `require.default → .cjs` + `require.types → .d.(ts|cts)` with on-disk existence via `resolve.exports`; `@mastra/*` must not list `@mastra/core` in `dependencies`; `@mastra/core` dist must not statically import `execa`/`@ast-grep/napi` (only non-literal `import(variable)` + runtime-loader call allowed) and must contain no `*.node` files; devDeps imported by source must be bundled unless allowlisted (`@internal/ai-sdk-v5: [msw]`, `@internal/llm-recorder/test-utils + @mastra/core: [vitest]`). `mastracode-version.test.ts` asserts `mastracode/tui/dist/cli.js` embeds its `package.json` version and does not import `getCurrentVersion` from `@mastra/code-sdk/utils/update-check`.
- `workspace-compat` (`e2e-tests/workspace-compat/workspace-compat.test.ts:8`): `__fixtures__/playground-ui/{matching-versions,old-core,old-client}` with `{{TAG}}` substitution + `.npmrc registry=<url>` + `npm install --legacy-peer-deps`; `node test.mjs` last-line JSON `{ isSupported }`: `true` only for matching, `false` for old-core/old-client.
- `workspace-tools` (`e2e-tests/workspace-tools/workspace-tools.test.ts:11`): `__fixtures__/{with-ast-grep (deps @mastra/core@{{TAG}} + @ast-grep/napi), without-ast-grep}`; `pnpm i --ignore-workspace`, `node test.mjs` builds `Workspace({ filesystem: new LocalFilesystem({ basePath: tmp }) })` + `createWorkspaceTools(workspace)`; asserts `mastra_workspace_ast_edit` present iff `napiResolvable`, while `mastra_workspace_{read_file,write_file,edit_file,list_files}` always present.

## EE (`ee/`)
Only `ee/LICENSE` (76 lines, tail truncated in chunk after §7.3). Source-available, not open source: §3.1 grants Development-and-Testing use/build/modify; §3.2 allows Production Use only with (a) a written Kepler agreement covering that feature/purpose plus (b) a valid `License Key` within scope/purpose/expiry; §3.5 bans copying/distribution/hosted-service use, notice removal, and key-circumvention; §4 covers single-key issuance, purpose limitation, expiry, non-transferability/confidentiality, build/deploy-time (and possibly runtime) verification, entitlement-by-agreement, and paid continued use after de-provisioning; §5 lets Kepler recompose the Enterprise-Feature set prospectively; §7 auto-terminates on non-compliance (30-day cure if curable).

Truncated in chunk — contents not guessed: `e2e-tests/_local-registry-setup/pnpm-lock.yaml`, `e2e-tests/client-js/_test-utils/src/observability-tests.ts` (tail after `getTraces`), `e2e-tests/commonjs/pnpm-lock.yaml`, `e2e-tests/create-mastra/pnpm-lock.yaml`, `e2e-tests/deployers/pnpm-lock.yaml`, `e2e-tests/experiment-worker/fixtures/resources/src/mastra/index.ts`, `e2e-tests/experiment-worker/pnpm-lock.yaml`, `e2e-tests/monorepo/monorepo.test.ts`, `e2e-tests/monorepo/pnpm-lock.yaml`, `e2e-tests/no-bundling/pnpm-lock.yaml`, `e2e-tests/pkg-outputs/bundle.test.ts` (tail), `e2e-tests/pkg-outputs/pnpm-lock.yaml`, `e2e-tests/softwarefactory/pnpm-lock.yaml`, `e2e-tests/type-check/pnpm-lock.yaml`, `e2e-tests/type-check/template/core/agent.test-d.ts` (tail), `e2e-tests/type-check/template/core/workflow.test-d.ts` (tail), `e2e-tests/workspace-tools/pnpm-lock.yaml`, `ee/LICENSE` (tail after §7.3).

**Covers:** `e2e-tests/_local-registry-setup/`, `e2e-tests/client-js/_test-utils/`, `e2e-tests/client-js/zod-v3/`, `e2e-tests/client-js/zod-v4/`, `e2e-tests/commonjs/`, `e2e-tests/create-mastra/`, `e2e-tests/deployers/`, `e2e-tests/experiment-worker/`, `e2e-tests/monorepo/`, `e2e-tests/no-bundling/`, `e2e-tests/pkg-outputs/`, `e2e-tests/softwarefactory/`, `e2e-tests/type-check/`, `e2e-tests/workspace-compat/`, `e2e-tests/workspace-tools/`, `ee/LICENSE`
