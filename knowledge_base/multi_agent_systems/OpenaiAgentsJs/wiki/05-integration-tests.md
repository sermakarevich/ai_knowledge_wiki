[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# integration-tests
**In one sentence:** The `integration-tests` component validates the published SDK packages from a local Verdaccio registry across Node, Bun, Deno, Cloudflare Workers, Vite React, and React Native runtimes plus real-model behavior and API-contract profiles.
## Key points
- It is intentionally not part of the `pnpm` workspace and instead installs packages from a local registry using verdaccio (09-integration-tests.md:13).
- The canonical entrypoint `pnpm test:integration:managed` validates credential provenance, starts its own registry, builds/resets/publishes, runs the full suite with storage-mount coverage, and writes `pipeline.log`/`verdaccio.log` under `.tmp/integration-tests-managed/` (09-integration-tests.md:29-37).
- Fixture subprocesses run with `NODE_ENV=development` via `createIntegrationSubprocessEnv()` so real-model examples keep server-runtime tracing while Vitest runs with `NODE_ENV=test` (09-integration-tests.md:23, 09-integration-tests.md:115-131).
- The Node published-SDK behavior fixture uses `OPENAI_AGENTS_INTEGRATION_MODEL` (default `gpt-5.6`); hosted multi-agent uses `OPENAI_AGENTS_INTEGRATION_HOSTED_MODEL` (default `gpt-5.6-sol`); hosted MCP uses `OPENAI_AGENTS_INTEGRATION_MCP_SERVER_URL` (default DeepWiki endpoint) (09-integration-tests.md:24-25, 09-integration-tests.md:4102-4110).
- Two semantic profiles can run independently as `pnpm test:integration:sdk-core` and `pnpm test:integration:sdk-capabilities`, mapped to `node-sdk-behavior/test/core/*.test.mjs` and `test/capabilities/*.test.mjs` (09-integration-tests.md:63-68, 09-integration-tests.md:2819-2829).
- The released API contract uses `scripts/released-api-contract.json` versions/integrity hashes as immutable baseline with `pnpm api-contract:source`, `pnpm build:ci`, `pnpm api-contract:dist` checks and `pnpm api-contract:promote -- --version <version>` promotion (09-integration-tests.md:70-78, 09-integration-tests.md:101-107).
- Gated coverage is skipped unless opted in: storage mounts require `OPENAI_AGENTS_RUN_STORAGE_MOUNT_INTEGRATION=1` with Docker+FUSE plus Azurite/MinIO containers, and React Native live Realtime requires `OPENAI_AGENTS_RUN_REACT_NATIVE_LIVE=1` with emulator+`adb` (09-integration-tests.md:26-27, 09-integration-tests.md:4674-4696, 09-integration-tests.md:4797-4803).
---
## Orchestration and local registry
Canonical managed workflow (09-integration-tests.md:29-37):
```bash
pnpm test:integration:managed
```
Manual workflow (09-integration-tests.md:43-61):
```bash
pnpm run local-npm:start
pnpm build
pnpm local-npm:publish
pnpm test:integration
```
Focused profiles (09-integration-tests.md:63-68):
```bash
pnpm test:integration:sdk-core
pnpm test:integration:sdk-capabilities
```
Requirements: Node.js, Bun, Deno globally; `OPENAI_API_KEY` from trusted service-account shell with `OPENAI_API_KEY_SOURCE=service-account`; `pnpm exec playwright install`; managed run creates temporary `integration-tests/cloudflare-workers/worker/.dev.vars` and `integration-tests/vite-react/.env` from `OPENAI_API_KEY` and restores them on cleanup (09-integration-tests.md:17-22).

| Env var / flag | Default / meaning (09-integration-tests.md:23-27, 09-integration-tests.md:4102-4110) |
|---|---|
| `NODE_ENV=development` in fixtures | keeps normal server-runtime tracing; Vitest parent is `NODE_ENV=test` |
| `OPENAI_AGENTS_INTEGRATION_MODEL` | `gpt-5.6` |
| `OPENAI_AGENTS_INTEGRATION_HOSTED_MODEL` | `gpt-5.6-sol` (requires beta access, fails otherwise) |
| `OPENAI_AGENTS_INTEGRATION_MCP_SERVER_URL` | `https://mcp.deepwiki.com/mcp` |
| `OPENAI_AGENTS_RUN_STORAGE_MOUNT_INTEGRATION=1` | enables Docker+FUSE Azurite/MinIO mount coverage, else skipped |
| `OPENAI_AGENTS_RUN_REACT_NATIVE_LIVE=1` | enables Android emulator + `adb` Realtime run, else bundle-only |
| `SANDBOX_INTEGRATION_DOCKER_IMAGE` | `node:22-bookworm-slim` (09-integration-tests.md:1695-1698) |

## Helpers (`_helpers/`)
`integration-tests/_helpers/env.ts` (09-integration-tests.md:112-132):
```ts
export function createIntegrationSubprocessEnv(
  overrides: Record<string, string | undefined> = {},
): Record<string, string | undefined> {
  const env = { ...process.env };
  delete env.CODEX_CI;
  delete env.CODEX_THREAD_ID;
  return {
    ...env,
    // The Vitest parent runs with NODE_ENV=test, where SDK tracing is disabled by default.
    NODE_ENV: 'development',
    NODE_OPTIONS: '',
    TS_NODE_PROJECT: '',
    TS_NODE_COMPILER_OPTIONS: '',
    ...overrides,
  };
}
```
`integration-tests/_helpers/prereqs.ts` exports `requireEnvVar(name, consumer)`, `withManagedFile(filePath, contents)` (write + restore/unlink closer), `assertPathExists(filePath, message)` (09-integration-tests.md:134-198). `integration-tests/_helpers/setup.ts` fetches `http://localhost:4873/` and throws `Local npm registry not running` when unreachable (09-integration-tests.md:200-219).

Per-runtime isolation: Bun uses isolated `BUN_INSTALL_CACHE_DIR` (09-integration-tests.md:496-504); Deno uses isolated `DENO_DIR` + `NPM_CONFIG_USERCONFIG` pointing at `deno/.npmrc` (09-integration-tests.md:1284-1294); React Native sets `EXPO_NO_TELEMETRY=1`, `NPM_CONFIG_USERCONFIG`, `OPENAI_API_KEY=undefined` for bundle steps (09-integration-tests.md:4726-4734).

## Runtime fixtures
All fixtures point `@openai` at `http://localhost:4873` via `.npmrc` (e.g. 09-integration-tests.md:260-265, 09-integration-tests.md:1374-1379). Standard assertion marker is `[RESPONSE]Hello there![/RESPONSE]` produced by a `Test Agent` instructed to respond only with `Hello there!` (09-integration-tests.md:304-323, 09-integration-tests.md:1136-1155, 09-integration-tests.md:1625-1644).
### Bun (`integration-tests/bun/`)
Scripts `start`, `start:aisdk`, `start:zod`, `start:sandbox:unix-local` (09-integration-tests.md:325-351). Fixtures: `index.ts` basic run, `zod.ts` (`get_weather` tool with `z.object({ city: z.string() })`), `aisdk.ts` (fake `doGenerate()` returning `hello` via `aisdk(fakeModel)` + `Runner({ tracingDisabled: true })`), `sandbox-unix-local.ts` (`Manifest` + `UnixLocalSandboxClient` + `SandboxAgent` with `capabilities: [shell()]`, `modelSettings: { toolChoice: 'required' }`, asserts `exec_command` in `[SANDBOX_TOOLS]` and `[SANDBOX_RESPONSE]unix-local-bun:unix-local-bun-command[/SANDBOX_RESPONSE]`) (09-integration-tests.md:267-302, 09-integration-tests.md:353-412, 09-integration-tests.md:447-478). Runner `bun.test.ts` reinstalls with `bun install --minimum-release-age=0` and cleans `bun.lock`/cache (09-integration-tests.md:480-552).
### Deno (`integration-tests/deno/`)
`main.ts`, `zod.ts`, `aisdk.ts`, `als-propagation.ts` (disables exporters via `setTraceProcessors([])`, reports `[ALS_REPORT]{...}[/ALS_REPORT]`), `sandbox-unix-local.ts` (marker `unix-local-deno`) (09-integration-tests.md:1031-1060, 09-integration-tests.md:1062-1134, 09-integration-tests.md:1174-1233, 09-integration-tests.md:1235-1266). Tests run `deno install --reload=npm:`, then `deno --allow-net --allow-env --reload=npm: main.ts` and `--allow-all` for aisdk/sandbox variants, asserting the 8-field ALS report (`sync`, `promiseThen`, `queueMicrotask`, `setTimeout`, `cryptoDigest`, `readablePull`, `transformStreamTransform`, `transformStreamFlush`) (09-integration-tests.md:1268-1372).
### Node (`integration-tests/node/`, `node-zod3`, `node-zod4`, `node-zod4-ts`, `node-ai-sdk-v2/v3/v4-ts`, `node-openai-client-types`)
`node/` covers CJS (`index.cjs`) + ESM (`index.mjs`), `aisdk.cjs`, `codex.mjs` (`codexTool({ sandboxMode: 'workspace-write', ... })`, asserts `codex thread started:` + `[CODEX_TOOL_RESPONSE]` containing `^0.147.0`), `sandbox-unix-local.mjs`, `sandbox-docker.mjs` (`DockerSandboxClient({ image })`), `sandbox-storage-mounts.mjs` (Azurite + MinIO via `rclone`, `azureBlobMount`/`s3Mount` with `inContainerMountStrategy({ pattern: mountPattern({ type: 'rclone', mode: 'fuse' }) })`, emits `[STORAGE_MOUNT_RESPONSE]azure:ok/s3:ok`) (09-integration-tests.md:1381-1418, 09-integration-tests.md:1427-1598, 09-integration-tests.md:1672-1730, 09-integration-tests.md:1742-2122, 09-integration-tests.md:2124-2179, 09-integration-tests.md:4589-4698). `node-zod3` uses `require('zod/v3')` vs `node-zod4` `require('zod')`, each testing CJS+ESM (09-integration-tests.md:4213-4248, 09-integration-tests.md:4346-4381). `node-zod4-ts`, `node-ai-sdk-v2-ts` (`[AISDK_V2_RESPONSE]`), `node-ai-sdk-v3-ts` (`[AISDK_V3_RESPONSE]`), `node-ai-sdk-v4-ts` (mocked OpenRouter `openai/gpt-6-astra` two-request tool loop asserting `[AISDK_V4_RESPONSE]Berlin is sunny.[/AISDK_V4_RESPONSE]`) each run `npm run build-check` + `build` + `start` (09-integration-tests.md:4441-4549, 09-integration-tests.md:2284-2312, 09-integration-tests.md:2417-2445, 09-integration-tests.md:2679-2713). `node-openai-client-types` type-checks `openai@7.2.0` interop (`new OpenAIResponsesModel(client, 'gpt-5.5')`, `setDefaultOpenAIClient(client)`) under TypeScript 5.2.2 and 6.0.3 (09-integration-tests.md:2722-2810).
### Cloudflare Workers (`integration-tests/cloudflare-workers/worker/`)
`src/index.ts` exports `fetch(request, env, ctx)` with `setDefaultOpenAIKey(env.OPENAI_API_KEY!)`, routes `/` (real run in `withTrace('Cloudflare Worker')`), `/aisdk` (fake model), `/als-propagation` (same 8-field ALS JSON report), flushes via `ctx.waitUntil(getGlobalTraceProvider().forceFlush())` and returns generic `500 Internal Server Error` on failure (09-integration-tests.md:587-744). `wrangler.jsonc` sets `compatibility_date: 2025-05-31`, `compatibility_flags: ["nodejs_compat"]` (09-integration-tests.md:794-845). `cloudflare.test.ts` writes `.dev.vars` with the API key, starts `npm run start`, waits for `Ready`, and hits all three routes (09-integration-tests.md:917-1021); `worker.test.ts` unit-mocks `@openai/agents` to check 500-vs-200 handling plus `forceFlush` scheduling (09-integration-tests.md:847-915).
### Vite React + React Native
`vite-react/src/App.tsx` warns `DO NOT DO THIS`, uses `new OpenAI({ apiKey: import.meta.env.VITE_OPENAI_API_KEY, dangerouslyAllowBrowser: true })` + `setDefaultOpenAIClient(openai)`, renders `[RESPONSE]...[/RESPONSE]` in `span[data-testid="response"]`; test builds, serves `preview -- --port 9999`, and asserts via Playwright Chromium (requires `pnpm exec playwright install`) (09-integration-tests.md:5038-5082, 09-integration-tests.md:5190-5282). React Native copies `examples/realtime-react-native` to `.cache/integration-tests/realtime-react-native`, pins `@openai/agents-realtime: latest`, type-checks and Android-bundles, asserting bundle contains `React Native assistant` and not `node:async_hooks`/`node:events`; live WebRTC path is opt-in (09-integration-tests.md:4700-4919).

## Published SDK behavior (`node-sdk-behavior/`)
Harness `test/helpers.mjs` exports `integrationModel`, `hostedModel`, `mcpServerUrl`, `assertInstalledPackageBoundary()` (resolves to `node_modules/@openai/agents/dist/index.mjs`, not `packages/agents/src`), `createRunner(config)` (`tracingDisabled: true`), `runAgent()` (stream/non-stream), `getToolCalls/getToolOutputs`, `hasRawModelEvent`, `normalizeText` (trim+uppercase) (09-integration-tests.md:4095-4165). Orchestrator `node-sdk-behavior.test.ts` runs `npm run test:core` and `test:capabilities` via `node --test --test-concurrency=1` and expects `fail 0` (09-integration-tests.md:4167-4204, 09-integration-tests.md:2819-2829). Core profile (09-integration-tests.md:109, 09-integration-tests.md:3622-4093): Responses tools/structured-output, handoff + `asTool` delegation (streaming and non-streaming), approval/resume via `RunState.fromString` + `approve`/`reject`, `MemorySession`/`previousResponseId`/`OpenAIConversationsSession`, tracing with `CollectingTraceProcessor` asserting `agent`/`response`/`function` spans and no `secret-token-42` leakage when `traceIncludeSensitiveData: false`. Capabilities profile (09-integration-tests.md:109, 09-integration-tests.md:2839-3620): retry/abort/`MaxTurnsExceededError` execution controls, input/output + tool guardrails, Responses/Chat Completions parity (`OpenAIResponsesModel` vs `OpenAIChatCompletionsModel`), hosted `webSearchTool`/`hostedMcpTool` (including MCP approval serialize-resume), deferred `toolSearchTool` + `toolNamespace` routing, `programmaticToolCallingTool` (asserts `caller.type === 'program'` + `program_output`), hosted multi-agent caller identity via `getHostedAgentMetadata` (asserts 2 callIds, no `/root` caller).

## Released API contract
Baseline is versions + integrity hashes in `scripts/released-api-contract.json`; validates source separately from build output (09-integration-tests.md:70-78). Reset/start/build/publish/verify sequence uses `pnpm local-npm:reset`, `local-npm:start`, `build`, `local-npm:publish`, `test:integration:api-contract` (09-integration-tests.md:80-93). Package check installs roots without optional peers (detects eager loading), then with all `@openai/agents-extensions` optionals, checks subpaths/declarations/ESM-CJS bindings, identity-checks convenience exports; no OpenAI API calls, no key required (09-integration-tests.md:95). Declaration check preserves binding spaces/kinds, enum/literal members, class constructibility, member names/optional/readonly/callable-kind, `platform()` on Runloop facade, generic/callable signatures of selected aliases, one inline object property per `selectedPublicObjectProperties` (currently `webSearchTool` image settings); unregistered/removed selections or missing policy fail before acquisition; promotion rejects incompatibility then records every subpath/export condition (09-integration-tests.md:97-107). Test `released-api-contract.test.ts` runs `scripts/released-api-contract.mjs package --registry http://localhost:4873` without `OPENAI_API_KEY` and expects `Released API package contract passed for no-extra and all-optionals profiles` (09-integration-tests.md:4921-4953).

**Covers:** `integration-tests/README.md`, `integration-tests/_helpers/`, `integration-tests/bun/` + `bun.test.ts`, `integration-tests/deno/` + `deno.test.ts`, `integration-tests/node/` + `node.test.ts`, `integration-tests/node-zod3/`, `integration-tests/node-zod4/`, `integration-tests/node-zod4-ts/`, `integration-tests/node-ai-sdk-v2-ts/`, `integration-tests/node-ai-sdk-v3-ts/`, `integration-tests/node-ai-sdk-v4-ts/`, `integration-tests/node-openai-client-types/`, `integration-tests/node-sdk-behavior/` + `node-sdk-behavior.test.ts`, `integration-tests/cloudflare-workers/` + `cloudflare.test.ts` + `worker.test.ts`, `integration-tests/vite-react/` + `vite-react.test.ts`, `integration-tests/react-native.test.ts`, `integration-tests/released-api-contract.test.ts`
