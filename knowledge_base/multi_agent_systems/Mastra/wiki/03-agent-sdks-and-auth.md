[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agent SDKs and Auth
**In one sentence:** This component wraps external coding-agent runtimes (ACP subprocesses, Claude/Cursor/OpenAI SDKs) as Mastra-compatible `Agent`/`Tool` objects with `generate()`/`stream()`/`resume*` methods, and pairs them with the `auth/*` provider family (`MastraAuthProvider` subclasses) that verify tokens, manage SSO/sessions, and map groups/roles to Mastra RBAC permissions.
## Key points
- `createACPTool({ id, description, command, args })` exposes one ACP-compatible coding-agent process as a Mastra tool with `{ task }` input and `{ output }` output schemas, delegating execution to `ACPToolSession.getConnection()` → `connection.prompt(task, abortSignal)` (agent-sdks/acp/src/tool.ts:1, agent-sdks/acp/src/session.ts:5, agent-sdks/acp/AGENTS.md:5).
- `ACPConnection` owns the subprocess lifecycle: lazy `spawn(command, args)` with `stdio: ['pipe','pipe','pipe']`, `ndJsonStream` over stdio, `initialize()` → optional `authenticate({ methodId })` → `newSession()`, plus `prompt()`/`promptStream()`, `cancel({ sessionId })`, `disconnect()` killing the process, and `persistSession` (default `true`) controlling reuse (agent-sdks/acp/src/connection.ts:110, agent-sdks/acp/src/connection.ts:249, agent-sdks/acp/src/types.ts:30).
- `AcpAgent` implements the `SubAgent` contract (`generate`/`stream`, no memory, `resumeGenerate`/`resumeStream` throw) by joining streamed `agent_message_chunk` text events and translating `tool_call`/`tool_call_update` session updates into Mastra `tool-call`/`tool-call-delta`/`tool-result` chunks (agent-sdks/acp/src/agent.ts:52, agent-sdks/acp/src/agent.ts:128, agent-sdks/acp/src/agent.ts:247).
- `ClaudeSDKAgent`, `CursorSDKAgent`, `OpenAISDKAgent` all `extend Agent`, return `supportsMemory() === false`, build on a no-op v3 model plus shared `createSDKAgentTelemetry` spans (`AGENT_RUN` → `MODEL_GENERATION` → `TOOL_CALL`/`MCP_TOOL_CALL`), and expose `generate`/`stream`/`resumeGenerate`/`resumeStream` with provider-specific resume shapes (agent-sdks/claude/src/index.ts:80, agent-sdks/cursor/src/index.ts:135, agent-sdks/openai/src/index.ts:100).
- Every auth provider extends `MastraAuthProvider` with `authenticateToken(token)` → user-or-`null` and `authorizeUser(user)` → boolean, reading credentials from options-first/env-fallback (e.g. `AUTH0_DOMAIN`/`AUTH0_AUDIENCE`, `SUPABASE_URL`/`SUPABASE_ANON_KEY`, `CURSOR_API_KEY`/`ANTHROPIC_API_KEY`/`OPENAI_API_KEY` for SDK agents) (auth/auth0/src/index.ts:60, auth/supabase/src/index.ts:10, auth/firebase/src/index.ts:12).
- SSO-capable providers add `ISSOProvider` (`getLoginUrl`/`handleCallback`/`getLoginButtonConfig`), `ISessionProvider` (AES-GCM/PBKDF2 encrypted cookie sessions, e.g. `auth0_session`, `clerk_session`, `wos-session` with 14-day default in studio), and `IUserProvider`/`ICredentialsProvider`/`IOrganizationsProvider` mixes; RBAC companions (`MastraRBACGoogle/Okta/Neon/Cloud/Workos`) map groups/roles via `roleMapping` with `_default` fallback and LRU-cached group fetches (auth/clerk/src/index.ts:20, auth/studio/src/index.ts:25, auth/google/src/rbac-provider.ts:15, auth/workos/src/rbac-provider.ts:30).
- All `agent-sdks/*` and `auth/*` packages share one scaffold: `tsdown` ESM+CJS build (`entry: ['src/index.ts']`, `neverBundle`/`alwaysBundle` vendor SDK or `@internal/auth`), `vitest` `src/**/*.test.ts` suites, `oxlint`+`eslint` with a ban on `@mastra/core` imports inside auth packages, and `engines: node >= 22.13.0` (agent-sdks/acp/package.json:30, auth/auth0/eslint.config.js:10, auth/firebase/tsdown.config.ts:8).
---
## ACP bridge (`agent-sdks/acp`)
`agent-sdks/acp/AGENTS.md:5` states the split: "`ACPConnection` owns process lifecycle, lazy ACP initialization, prompt execution, cancellation, and cleanup" while "`createACPTool` should stay small and only adapt Mastra tool input/output to `ACPConnection.prompt()`". Minimal usage (agent-sdks/acp/AGENTS.md:12):
```ts
import { createACPTool } from '@mastra/acp';
const claudeTool = createACPTool({
  id: 'claude-code',
  description: 'Build anything with Claude Code',
  command: 'claude',
  args: ['--acp'],
});
```
Tool definition (agent-sdks/acp/src/tool.ts:8):
```ts
export function createACPTool(options: CreateACPToolOptions) {
  const session = new ACPToolSession(options);
  return createTool({
    id: options.id,
    description: options.description,
    inputSchema: compileSchema(z.object({ task: z.string().describe('The task to send to the ACP agent') })),
    outputSchema: compileSchema(z.object({ output: z.string().describe('The output of the ACP agent') })),
    execute: async ({ task }, context) => {
      const workspace = await context?.mastra?.getWorkspace();
      const connection = session.getConnection(workspace);
      const output = await connection.prompt(task, context?.abortSignal);
      return { output };
    },
  });
}
```
Session reuse (agent-sdks/acp/src/session.ts:8): `persistSession === false` returns a fresh `ACPConnection` per call; otherwise the first connection is cached (`this.connection ??=`). Connection handshake order (agent-sdks/acp/src/connection.ts:195): `initialize()` → `authenticate({ methodId: authMethodId })` when set → `newSession()` → optional `unstable_setSessionModel({ sessionId, modelId })`. Client capabilities announced at init (agent-sdks/acp/src/connection.ts:218): `clientCapabilities: { fs: { readTextFile: true, writeTextFile: true } }`, `clientInfo: { name: '@mastra/acp', version: '0.1.0' }`; new sessions default to `cwd ?? process.cwd()` with `mcpServers: []` (agent-sdks/acp/src/connection.ts:232). Permission default auto-selects `request.options[0]` or returns `cancelled` when empty (agent-sdks/acp/src/connection.ts:60); file access delegates to `workspace.filesystem.readFile/writeFile` with `line`/`limit` slicing (agent-sdks/acp/src/connection.ts:73).

| `CreateACPToolOptions` field | Meaning (agent-sdks/acp/src/types.ts:11) |
|---|---|
| `id` / `description` | Mastra tool identity and model-facing description |
| `command` / `args?` / `env?` / `cwd?` | ACP executable, argv, merged env (`{...process.env, ...env}`), working dir |
| `session?` / `initialize?` | `Partial<NewSessionRequest>` / `Partial<InitializeRequest>` overrides |
| `authMethodId?` | Auth method invoked after `initialize` |
| `persistSession?` (default `true`) | Keep process/session alive across executions |
| `onPermissionRequest?` | Custom permission handler; default auto-selects first option |
| `createClient?` | `(defaultClient: Client) => Client` wrapper for `extMethod`/`extNotification` agents |
| `workspace?` / `model?` | `Workspace` for file I/O; model id applied via `session/set_model` |

## Vendor SDK agents (`agent-sdks/claude`, `cursor`, `openai`)
Common wrapper shape — constructor takes `{ id, name?, description, sdkOptions?/agent? }`, registers via `__registerMastra`, stubs the LLM with `createNoopModel({ modelId, provider })`, and funnels `generate`/`stream` through `promptToText(messages)` + `createSDKAgentTelemetry({...})` with `telemetry.execute/endGenerate/fail/wrapStream` (agent-sdks/claude/src/index.ts:80, agent-sdks/cursor/src/index.ts:135, agent-sdks/openai/src/index.ts:100).
```ts
new ClaudeSDKAgent({ id: 'claude-sdk-agent', description: 'Use Claude Agent SDK through Mastra.', sdkOptions: { cwd: process.cwd() } }); // agent-sdks/claude/README.md:17, requires ANTHROPIC_API_KEY
new CursorSDKAgent({ id: 'cursor-sdk-agent', description: 'Use Cursor Agent SDK through Mastra.', sdkOptions: { apiKey: process.env.CURSOR_API_KEY, model: { id: process.env.CURSOR_MODEL_ID! }, local: { cwd: process.cwd() } } }); // agent-sdks/cursor/README.md:18, requires CURSOR_API_KEY
new OpenAISDKAgent({ id: 'openai-sdk-agent', description: 'Use OpenAI Agents SDK through Mastra.', sdkOptions: { name: 'Repository assistant', instructions: 'Answer clearly and cite the relevant files.', model: 'openai/gpt-5.6-sol' } }); // agent-sdks/openai/README.md:17, requires OPENAI_API_KEY
```
| Agent | Native call | Resume shape |
|---|---|---|
| `ClaudeSDKAgent` (`PROVIDER='@anthropic-ai/claude-agent-sdk'`, agent-sdks/claude/src/index.ts:32) | `query({ prompt, options })` streaming `SDKMessage`s; native JSON-schema structured output via `outputFormat: { type: 'json_schema', schema }` | `{ message, sessionId, forkSession?, resumeSessionAt? }` → `sdkOptions.resume/forkSession/resumeSessionAt`, or `{ message, continue: true }`; mixed shapes rejected (agent-sdks/claude/src/index.ts:170, agent-sdks/claude/src/index.ts:225) |
| `CursorSDKAgent` (`PROVIDER='@cursor/sdk'`, agent-sdks/cursor/src/index.ts:40) | `sdkAgent.send(prompt, sendOptions)` → `run.wait()` / `run.stream()`; `structuredOutput` explicitly rejected ("Cursor TypeScript SDK does not expose a schema-constrained output API") | `{ message, agentId?, sdkOptions? }`; with `agentId` resumes via `CursorAgent.resume(agentId, ...)`, else reuses wrapped agent (agent-sdks/cursor/src/index.ts:160, agent-sdks/cursor/src/index.ts:195) |
| `OpenAISDKAgent` (`PROVIDER='@openai/agents'`, agent-sdks/openai/src/index.ts:30) | `run(agent, prompt, { stream, maxTurns, signal, conversationId, previousResponseId, session })`; `maxSteps` → `maxTurns`; native `outputType` structured output | `{ message, previousResponseId?, conversationId?, session? }`, at least one continuation key required (agent-sdks/openai/src/index.ts:165, agent-sdks/openai/src/index.ts:220) |

Usage/cost handling is per-vendor: Claude sums `input_tokens/output_tokens/cache_read/cache_creation` plus `total_cost_usd` into `providerMetadata.claude` and `CostContext{ provider:'anthropic', estimatedCost }`; Cursor sums `turn-ended` `inputTokens/outputTokens/cacheReadTokens/cacheWriteTokens`; OpenAI folds `state.usage`/`requestUsageEntries` including `reasoningTokens` (agent-sdks/claude/src/index.test.ts:155, agent-sdks/cursor/src/index.test.ts:130, agent-sdks/openai/src/index.test.ts:75).
## Auth providers (`auth/*`)
Base pattern (auth/firebase/src/index.ts:12, auth/supabase/src/index.ts:10):
```ts
export class MastraAuthFirebase extends MastraAuthProvider<FirebaseUser> {
  async authenticateToken(token: string): Promise<FirebaseUser | null> {
    const decoded = await getAuth().verifyIdToken(token);
    return decoded;
  }
  async authorizeUser(user: FirebaseUser) { /* Firestore user_access lookup */ }
}
export class MastraAuthSupabase extends MastraAuthProvider<User> {
  async authenticateToken(token: string): Promise<User | null> {
    const { data, error } = await this.supabase.auth.getUser(token);
    if (error) return null;
    return data.user;
  }
  async authorizeUser(user: User) { /* users.isAdmin lookup */ }
}
```
Provider matrix (one class per package, all under `server.auth`):

| Package | Verifies via | Env fallback | Extra surface |
|---|---|---|---|
| `@mastra/auth-auth0` (`MastraAuthAuth0`, auth/auth0/src/index.ts:60) | `jose` JWKS `https://{domain}/.well-known/jwks.json` + `jwtVerify(token, jwks, { issuer, audience })`; `authenticateToken` returns `null` on failure/empty | `AUTH0_DOMAIN`, `AUTH0_AUDIENCE` | Optional Studio SSO (`clientId/clientSecret/session.cookiePassword>=32 chars` → `getLoginUrl/handleCallback/getLoginButtonConfig`), `getCurrentUser/getUser/getUserProfileUrl`, encrypted session cookies, RP-initiated logout |
| `@mastra/auth-clerk` (`MastraAuthClerk`, auth/clerk/src/index.ts:1) | `@clerk/backend` + `verifyJwks` from `@mastra/auth` | Clerk keys | SSO + session + user providers; same PBKDF2/AES-GCM cookie envelope as Auth0 (`SALT_LENGTH=16`, `IV_LENGTH=12`, 10-min state tokens) |
| `@mastra/auth-better-auth` (`MastraAuthBetterAuth`, auth/better-auth/src/index.ts:60) | Owned or injected `betterAuth()` instance, LibSQL/Kysely migrations, `organization` plugin; org resolution cached `ORG_CACHE_TTL_MS=60_000` | `secret` for deferred instance mode | `init()`/`IAuthInit`, HTTP handler, credentials + organizations providers |
| `@mastra/auth-neon` (`MastraAuthNeon` + `MastraRBACNeon`, auth/neon/src/index.ts:30) | JWKS JWT verify for API clients + Neon Auth REST session-cookie check for Studio; `baseUrl` / `NEON_AUTH_BASE_URL`, `sessionCookieName` default `neonauth.session_token` | `NEON_AUTH_BASE_URL`, `NEON_AUTH_JWKS_URL` | Email/password sign-in/up, validate/refresh/destroy session |
| `@mastra/auth-okta` (`MastraAuthOkta` + `MastraRBACOkta`, auth/okta/src/index.ts:1) | Okta JWT + Directory groups API (page size 200, `Link rel=next` paging) | Okta domain/keys | RBAC usable standalone with other auth providers via `getUserId` |
| `@mastra/auth-google` (`MastraAuthGoogle` + `MastraRBACGoogle`, auth/google/src/index.ts:1) | Google OIDC + hosted-domain check; Groups via Admin SDK Directory API with LRU cache (60 s, 1000 entries) | Workspace service-account fields | `roleMapping: { '<group>@example.com': [...] , _default: [] }` |
| `@mastra/auth-workos` (`MastraAuthWorkos` + `MastraRBACWorkos` + `MastraFGAWorkos`, auth/workos/src/index.ts:20) | AuthKit SSO (SAML/OIDC), session cookies, JWT claims | `WORKOS_API_KEY`, `WORKOS_CLIENT_ID` | Directory Sync (SCIM), Admin Portal, audit-log export, `WebSessionStorage` |
| `@mastra/auth-cloud` (`MastraCloudAuth`/`MastraCloudAuthProvider` + `MastraRBACCloud`, auth/cloud/src/index.ts:10) | PKCE OAuth (`code_verifier`/`code_challenge`, state encode/validate, `fetchWithRetry` one retry on network failure only) | `projectId`, `cloudBaseUrl`, `callbackUrl` | `/verify` role enrichment, `AuthError` codes |
| `@mastra/auth-studio` (`MastraAuthStudio`, auth/studio/src/index.ts:25) | Shared-API verification fetch (15 s timeout, cached) + `wos-session` cookie (default 14 days, `MASTRA_SESSION_MAX_AGE`) | `sharedApiUrl`, `MASTRA_ORGANIZATION_ID` or `.mastra-project.json:organizationId`, `MASTRA_COOKIE_DOMAIN` | `memberOrgIds` cross-org checks, org-scoped RBAC |
| `@mastra/auth-firebase` / `@mastra/auth-supabase` | `verifyIdToken` / `supabase.auth.getUser` as above | `FIREBASE_SERVICE_ACCOUNT`/`FIRESTORE_DATABASE_ID`, `SUPABASE_URL`/`SUPABASE_ANON_KEY` | Firestore `user_access/{uid}` / Supabase `users.isAdmin` authorization |

RBAC companions share `IRBACProvider { getRoles/hasRole/getPermissions }` with `resolvePermissionsFromMapping(roleMapping)` and `matchesPermission`, `_default` role, and `PermissionCacheOptions { maxSize, ttlMs }` (auth/google/src/rbac-provider.ts:15, auth/okta/src/rbac-provider.ts:1, auth/workos/src/rbac-provider.ts:30).
## Scaffold and tests
Each SDK/auth package ships `package.json` (`build: pnpm build:lib` → `tsdown --silent --config tsdown.config.ts`, `test: vitest run`, `lint: oxlint . && eslint .`), `tsconfig.json` + `tsconfig.build.json` (`outDir dist`, `rootDir src`, excludes `*.test.ts`), `vitest.config.ts` (`name: 'unit:<scope>/<pkg>'`, `include: ['src/**/*.test.ts']`), and `AGENTS.md` scoping vendor helpers to the package (agent-sdks/acp/AGENTS.md:1, agent-sdks/claude/AGENTS.md:1, agent-sdks/cursor/AGENTS.md:1, agent-sdks/openai/AGENTS.md:1). Auth packages additionally forbid `@mastra/core` imports via `eslint`/`oxlint` `no-restricted-imports` ("Use @internal/auth instead", auth/auth0/eslint.config.js:10, auth/auth0/oxlint.config.ts:8) and bundle `@internal/auth` (`deps.alwaysBundle`, auth/firebase/tsdown.config.ts:8). Tests mock the vendor boundary (`node:child_process spawn` + `ClientSideConnection` for ACP; `query`/`Agent.create|resume`/`run` for SDKs; `jose`/`fetch` for auth) and assert session reuse, abort→`cancel`, permission auto-select, resume-option mapping, usage sums, and span trees (agent-sdks/acp/src/__tests__/tool.test.ts:100, agent-sdks/claude/src/index.test.ts:60, agent-sdks/cursor/src/index.test.ts:100, agent-sdks/openai/src/index.test.ts:75, auth/auth0/src/index.test.ts:40).

**Covers:** `agent-sdks/acp/` (AGENTS, tool/session/connection/agent/types/index, package/build/test config), `agent-sdks/claude/` + `agent-sdks/cursor/` + `agent-sdks/openai/` (README/AGENTS, `src/index.ts` wrappers, `src/utils.ts` telemetry/stream helpers, tests), `auth/auth0|better-auth|clerk|cloud|firebase|google|neon|okta|studio|supabase|workos/` (README, provider `src/index.ts`/`auth-provider.ts`, `rbac-provider.ts`/`fga-provider.ts`/`directory-sync.ts`/`admin-portal.ts`/`session-storage.ts`/`oauth/*`/`pkce/*`/`session/*`/`rbac/*` where present, `package.json`/tsdown/tsconfig/vitest/turbo/eslint/oxlint config)
**Truncated in the source chunk (contents not fully visible; claims above use only the visible heads):** `agent-sdks/acp/CHANGELOG.md`, `agent-sdks/acp/src/__tests__/tool.test.ts` (tail), `agent-sdks/claude/CHANGELOG.md`, `agent-sdks/claude/src/index.ts` (tail), `agent-sdks/claude/src/utils.ts` (tail), `agent-sdks/cursor/CHANGELOG.md`, `agent-sdks/cursor/src/index.test.ts` (tail), `agent-sdks/cursor/src/index.ts` (tail), `agent-sdks/cursor/src/utils.ts` (tail), `agent-sdks/openai/CHANGELOG.md`, `agent-sdks/openai/src/index.test.ts` (tail), `agent-sdks/openai/src/index.ts` (tail), `agent-sdks/openai/src/utils.ts` (tail), all `auth/*/CHANGELOG.md` tails, `auth/auth0/src/index.test.ts` (tail), `auth/auth0/src/index.ts` (tail), `auth/better-auth/src/index.test.ts`, `auth/better-auth/src/index.ts` (tail), `auth/clerk/src/index.test.ts` (tail), `auth/clerk/src/index.ts` (tail), `auth/cloud/*` tails beyond the OAuth heads, `auth/google/*`, `auth/neon/*`, `auth/okta/*`, `auth/studio/*`, `auth/workos/*` tails.
