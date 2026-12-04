> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Server Adapters and Signals

**In one sentence:** Framework-specific `MastraServer` adapters mount the same Mastra route/handler surface on Elysia, Express, Fastify, Hono, Koa, NestJS, Next.js, and TanStack Start while threading per-request context plus an `AbortSignal`, and the `signals/github` package adds a `GithubSignals` provider that polls a subscribed PR and wakes the agent on new activity.

## Key points

- Each framework ships a `MastraServer extends MastraServerBase<...>` that mounts Mastra agent/workflow/tool/memory/streaming routes on a caller-owned app instance via `new MastraServer({ app, mastra })` + `init()` (`server-adapters/elysia/src/index.ts`, chunk 3525; `server-adapters/elysia/README.md`, chunk 92-100).
- Every adapter exposes a `createContextMiddleware()` that merges `requestContext` from JSON body (`POST`/`PUT`/`PATCH`) and from `GET` query params (JSON first, base64(JSON) fallback), then publishes `mastra`, `requestContext`, `registeredTools`, `taskStore`, `customRouteAuthConfig`, and `abortSignal` on the framework's context object (`server-adapters/elysia/src/index.ts`, chunk 3526-3586; `server-adapters/express/src/index.ts`, chunk 6494-6566; `server-adapters/fastify/src/index.ts`, chunk 10028-10106).
- Client-disconnect propagation is the "signals" half of this chunk: Elysia reuses `ctx.request.signal` (chunk 3583), Hono sets `abortSignal` from `c.req.raw.signal` (chunk 14922), Express/Fastify/Koa build an `AbortController` aborted on `res`/`reply` `close` without successful completion (chunk 6544-6558, 10086-10106; `server-adapters/koa/src/index.ts`, chunk 18393), and Fastify additionally aborts on `request.raw` close (`server-adapters/fastify/src/index.ts`, chunk 10086-10099).
- Auth is uniform: each adapter exports `createAuthMiddleware({ mastra, requiresAuth = true })` delegating to `coreAuthMiddleware` with Bearer-token (`Authorization` header, `?apiKey` fallback) and `customRouteAuthConfig` handling, with `requiresAuth: false` opting a route out (`server-adapters/elysia/src/auth-middleware.ts`, chunk 2830-2881; `server-adapters/hono/src/auth-middleware.ts`, chunk 14247-14252).
- Elysia has an extra session-refresh path: `pendingRefreshHeaders: WeakMap<Request, ...>` (chunk 2836) plus `applyAuthRefreshHeaders` registered as `onAfterHandle`/`onError` so refreshed `Set-Cookie` headers survive `ctx.cookie`, `set.headers`, thrown errors, and returned `Response` objects (`server-adapters/elysia/src/auth-middleware.ts`, chunk 2900-2940; fixed per `server-adapters/elysia/CHANGELOG.md`, chunk 71).
- Streaming is adapter-native but behavior-shared: `streamFormat` selects `text/event-stream` (SSE, with `: connected` handshake when `route.sseFlushOnConnect`, `data: ...` frames, `data: [DONE]`) vs `text/plain` (`json + \x1E` frames), with `redactStreamChunk`/`serializeStreamChunk` redaction and skip-on-unserializable-chunk (`server-adapters/elysia/src/index.ts`, chunk 3589-3663; `server-adapters/express/src/index.ts`, chunk 6567+).
- Next.js (`@mastra/next`) and TanStack Start (`@mastra/tanstack-start`) are thin Hono wrappers: `createNextRouteHandler({ mastra, tools = {}, prefix = '/api' })` returns `{ GET, POST, PUT, DELETE, PATCH, OPTIONS, HEAD }` with lazy Hono-app init, and the Start variant mirrors it (`server-adapters/next/src/index.ts`, chunk 25296-25360; `server-adapters/tanstack-start/src/index.ts`, chunk 28875-29021).
- `@mastra/github-signals` (`GithubSignals extends SignalProvider`) lets an agent `signals: [githubSignals]`-subscribe a thread to a PR (`github-subscribe-pr` / `github-unsubscribe-pr` tags) and receive commits, review comments, thread-resolution, merge/close events on a `pollIntervalMs` loop, gating comment notifications by `authorizedPermissions` (default `admin, maintain, write`) and `authorizedBots` (`signals/github/README.md`, chunk 29140-29164; `signals/github/src/index.ts`, chunk 30132-30141, 30276+).

---

## Elysia adapter (`server-adapters/elysia`)

Mounts Mastra APIs on an existing Elysia app in the same process (`server-adapters/elysia/README.md`, chunk 80-100):

```typescript
import { Elysia } from 'elysia';
import { MastraServer } from '@mastra/elysia';
import { mastra } from './mastra';

const app = new Elysia();
const server = new MastraServer({ app, mastra });
await server.init();
```

Notable implementation details (all chunk lines in `17-server-adapters-and-signals.md`):

- Route-param normalization avoids Elysia router conflicts: `normalizeRouteParams` rewrites `:agentId`-style params to positional `:p0, :p1, ...` and `remapParams` maps them back before the handler runs (chunk 3390-3420).
- Body forwarding rebuilds a `Request` from `ctx.body` (string/`FormData`/`Blob` passthrough, otherwise `JSON.stringify` + `content-type: application/json`), drops `content-length`, and propagates `signal: request.signal` with `duplex: 'half'` (chunk 3422-3458).
- `createSafeReadableStream` wraps upstream bodies so a mid-stream error preserves already-sent chunks instead of killing the response (chunk 3460-3480).
- Context shape published by `createContextMiddleware()` (chunk 3499-3506, 3577-3586):

```typescript
export interface ElysiaContext {
  mastra: Mastra;
  requestContext: RequestContext;
  registeredTools: ToolsInput;
  abortSignal: AbortSignal;
  taskStore: InMemoryTaskStore;
  customRouteAuthConfig?: Map<string, boolean>;
}
```

- OpenAPI helper with per-instance `WeakMap` cache (`server-adapters/elysia/src/helper.ts`, chunk 3211-3358):

```typescript
export function getMastraOpenAPIDoc(server: MastraServer, options?: {
  title?: string; version?: string; description?: string; clearCache?: boolean;
})
export function clearMastraOpenAPICache(server?: MastraServer): void
```

Defaults are `title: 'Mastra API'`, `version: '1.0.0'`, `description: 'Mastra Server API'` (chunk 3306-3311); configured `prefix` is prepended to all paths without double slashes (chunk 3322-3332).

| Elysia export | Signature | Purpose |
|---|---|---|
| `createAuthMiddleware` | `({ mastra, requiresAuth = true }: ElysiaAuthMiddlewareOptions) => (ctx) => Promise<Response \| void>` | Protect raw Elysia routes via `coreAuthMiddleware` (chunk 2838-2892) |
| `applyAuthRefreshHeaders` | `(ctx) => Response \| void` | `onAfterHandle`/`onError` hook re-emitting refreshed session cookies (chunk 2900-2940) |
| `getMastraOpenAPIDoc` / `clearMastraOpenAPICache` | see above | Elysia `openapi` plugin integration (chunk 3270-3358) |

## Express adapter (`server-adapters/express`)

`MastraServer extends MastraServerBase<Application, Request, Response>` (chunk 6493); `createContextMiddleware(): (req, res, next) => Promise<void>` (chunk 6494) stores context on `res.locals` (chunk 6519-6534):

```typescript
res.locals.requestContext = requestContext;
res.locals.mastra = this.mastra;
res.locals.registeredTools = this.tools || {};
res.locals.taskStore = this.taskStore;           // when set
res.locals.customRouteAuthConfig = this.customRouteAuthConfig;
res.locals.abortSignal = controller.signal;      // chunk 6558
```

Disconnect semantics are explicit: `res.on('close')` (not `req.on('close')`, which fires after `express.json()` consumes the body) aborts only when `!res.writableFinished` (chunk 6545-6556). `stream()` sets `text/event-stream` + `no-cache`/`keep-alive`/`X-Accel-Buffering: no` for SSE vs `text/plain`, always `Transfer-Encoding: chunked`, and honors `route.sseFlushOnConnect` with `: connected` (chunk 6567+).

## Fastify adapter (`server-adapters/fastify`)

`MastraServer extends MastraServerBase<FastifyInstance, FastifyRequest, FastifyReply>` (chunk 10028) with a `preHandler` context hook (`app.addHook('preHandler', adapter.createContextMiddleware())`, chunk 7704). Context lands on the request object (`request.requestContext/mastra/registeredTools/taskStore/customRouteAuthConfig/abortSignal`, chunk 10086-10106). Abort wiring covers both ends: `request.raw.on('close')` aborts when `isRequestAborted(request.raw)` (chunk 10089-10093), `reply.raw.on('close')` aborts when `!reply.raw.writableEnded` (chunk 10094-10099). `stream()` captures plugin headers (e.g. `@fastify/cors`) before `reply.hijack()` and strips conflicting `content-length`/`transfer-encoding` (chunk 10108+). Disconnect-vs-complete semantics are pinned by tests at chunk 9389-9425.

## Hono adapter (`server-adapters/hono`)

`MastraServer extends MastraServerBase<HonoApp, HonoRequest, Context>` (chunk 14839); `createContextMiddleware(): MiddlewareHandler` (chunk 14922 area) stores:

```typescript
c.set('requestContext', requestContext);   // chunk 14922 area: 14766+ context block
c.set('mastra', this.mastra);
c.set('registeredTools', this.tools || {});
c.set('taskStore', this.taskStore);
c.set('abortSignal', c.req.raw.signal);
c.set('customRouteAuthConfig', this.customRouteAuthConfig);
```

It also clones the pristine request (`c.set(MASTRA_PRISTINE_REQUEST_KEY, c.req.raw.clone())`) and caches parsed bodies (`c.set('cachedBody', body)`) so downstream handlers don't re-consume the stream. `createAuthMiddleware({ mastra, requiresAuth = true })` appends `Set-Cookie` result headers and returns `next()` vs `c.json(body, status)` (chunk 14247-14307). Two Hono-only modules:

- `src/mcp-disconnect.ts` — `propagateClientDisconnect(fetchResponse, res)` re-emits `close` on the faux Node `res` from `fetch-to-node` so the MCP transport aborts its `AbortController` and clears the SSE keep-alive timer instead of crashing with `ERR_INVALID_STATE` from a timer write into a closed controller (chunk 15017-15087, verbatim doc comment at 15019-15033).
- `src/browser-stream/index.ts` — `setupBrowserStream(app, config)` adds a `/browser/:agentId/stream` WebSocket route (viewer registry, screencast start on first viewer / stop on last), dynamically importing `@hono/node-ws` and returning `null` when `ws` is unavailable (chunk 14533-14600).

## Koa adapter (`server-adapters/koa`)

`MastraServer extends MastraServerBase<Koa, Context, Context>` (chunk 18206) with `createAuthMiddleware({ mastra, requiresAuth = true })` (chunk 18052) and per-request `ctx.state.abortSignal = controller.signal` (chunk 18393); context type carries `abortSignal: AbortSignal` (chunk 18197).

## NestJS module (`server-adapters/nestjs`)

Class-based integration instead of a bare function: `MastraModule.register({ mastra, ... })` / `registerAsync({ useFactory })` (chunk 18544-18578, 18895-18900), backed by `MastraService`, `RouteHandlerService`, `RequestContextService`, `AuthService`, `CustomRouteService`, `ShutdownService`, controllers (`MastraController` catch-all + `SystemController`), guards (`MastraAuthGuard`, `MastraRouteGuard`, `MastraThrottleGuard`), interceptors (request-tracking, streaming, tracing), `MastraExceptionFilter`, and middleware (`JsonBodyMiddleware`, `BodyLimitMiddleware`) (chunk 21625-25107 file list). Config notes grounded in the chunk:

| Option / behavior | Value |
|---|---|
| Default route prefix | `/api`; import `MastraModule` last (catch-all) or use a dedicated prefix like `/api/mastra` (chunk 18578) |
| Body parsing | Disable NestJS default parser; module installs its own JSON parser for limits/DELETE bodies/scalar JSON/schema validation (chunk 18580) |
| Platform | Express only — Fastify platform fails at bootstrap (chunk 18534) |
| `register()` options | Mastra instance + prefix, rate limits, graceful shutdown, body limits, stream heartbeat/redaction, tracing, request-context parsing, tools, MCP transport, auth, per-route auth overrides (chunk 18576) |
| Abort propagation | `params.abortSignal` reaches route handlers; covered by `abort-signal.test.ts` (`abortSignalRoute` asserting `signalAborted`, chunk 18714-18785) |

## Next.js and TanStack Start (`server-adapters/next`, `server-adapters/tanstack-start`)

Both wrap `@mastra/hono` (`server-adapters/next/src/index.ts`, chunk 25283+; tanstack parallel at 28875+):

```typescript
export interface NextRouteHandlerOptions {
  mastra: Mastra;
  tools?: ToolsInput;      // default {}
  prefix?: string;         // default '/api'; match catch-all mount, e.g. app/api/[...mastra]/route.ts
}
export function createNextRouteHandler(options: NextRouteHandlerOptions): NextRouteHandlers;
// NextRouteHandlers = { GET, POST, PUT, DELETE, PATCH, OPTIONS, HEAD } (chunk 25347+)
```

```typescript
export const { GET, POST, PUT, DELETE, PATCH, OPTIONS, HEAD } = createNextRouteHandler({ mastra });
```

The Hono app is lazily initialized so the module-level export stays synchronous (`getApp()`/`initApp(mastra, tools, prefix)` reading `mastra.getServer()`, chunk 25347+). The Start variant exposes `createStartRouteHandler` with `StartHandlerContext` (`{ req }`-style context) and the same `prefix = '/api'` default (chunk 28949+).

## Shared test suite (`server-adapters/server-adapters-test-suite`)

Each framework's `*-adapter.test.ts` drives the same factories: `createRouteAdapterTestSuite({ suiteName, setupAdapter, executeHttpRequest })` plus `createMultipartTestSuite`, `createBodyLimitTestSuite`, and MCP/stream/SSE helpers (`createDefaultTestContext`, `createStreamWithSensitiveData`, `consumeSSEStream`, ...), with per-adapter `executeHttpRequest` shims (`app.fetch(req)` for Elysia/Hono, live-server helpers such as `startElysiaServer`) (chunk 1133-1283, 27428+, 27896+, 28215+).

## GitHub signals (`signals/github`)

`@mastra/github-signals` (`signals/github/package.json`, chunk 29191-29258; peer deps `@mastra/core >=1.0.0-0 <2.0.0-0`, `zod`) registers one instance per agent (chunk 29150-29164):

```typescript
const githubSignals = new GithubSignals({ pollIntervalMs: 5 * 60 * 1000 });
export const reviewAgent = new Agent({
  id: 'review-agent',
  signals: [githubSignals],
});
```

Core mechanics (`signals/github/src/index.ts`, 2635 lines, chunk 30089+):

- `GithubSignals extends SignalProvider` (`@mastra/core/signals`, chunk 30122); subscribe/unsubscribe tool tags `github-subscribe-pr` / `github-unsubscribe-pr`, status tag `github-sync-status`, thread metadata key `githubSignals` (chunk 30132-30147).
- `GithubPRSubscription` tracks `owner/repo/number/mode ('working' | 'review')/subscribedAt/updatedAt/lastSubscribeSignalId` plus last-sync/observation/notification fields (`lastSyncAt/lastSyncStatus/lastSyncError`, `lastObservedHeadSha/State/CiState/...`, `lastNotificationAt/Kind/Priority/Summary/DedupeKey`) (chunk 30151+).
- `GithubSignalsOptions` (chunk 30276+): `owner?, repo?, cwd?, syncOnSubscribe?, pollIntervalMs?, agentId?, gitcrawlCommand?, syncClient?, repositoryResolver?, threadStore?, getNotificationStreamOptions?, authorizedPermissions?, authorizedBots?, ignoredBots?, permissionResolver?`.
- Authorization defaults (chunk 30139-30141): `DEFAULT_AUTHORIZED_PERMISSIONS = ['admin', 'maintain', 'write']`, `DEFAULT_AUTHORIZED_BOTS = ['coderabbitai[bot]', 'devin-ai-integration[bot]']`, `PERMISSION_CACHE_TTL_MS = 5 * 60 * 1000`; comment-content notifications are author-gated (`AUTHOR_GATED_NOTIFICATION_KINDS = {'pull-request-activity'}`).
- Sync reliability: each poll resolves a fresh credential via `gh auth token` (`resolveGithubAuthEnv`, chunk 29455-29523) so a stale exported `GITHUB_TOKEN`/`GH_TOKEN` is replaced (CHANGELOG, chunk 29129); token env vars are scrubbed case-insensitively before asking `gh` (chunk 29473-29482).
- App-owner resolution for bot comments: `GithubAppOwnerResolver.getOwner(botLogin)` strips the `[bot]` suffix, calls `gh api apps/<slug>`, accepts only `User`/`Organization` owners, caches hits for `OWNER_CACHE_TTL_MS = 24h`, and never caches failures (chunk 29369-29453, tests chunk 29261-29366).

## Truncated files in this chunk (contents not fully visible)

The chunk cuts these files mid-body (marked `... (truncated, N more characters)`); claims above use only the visible portions: `server-adapters/elysia/CHANGELOG.md`, `server-adapters/elysia/examples/index.ts`, `server-adapters/elysia/src/__tests__/elysia-adapter.test.ts`, `server-adapters/elysia/src/__tests__/rbac-permissions.test.ts`, `server-adapters/elysia/src/index.ts`, `server-adapters/express/examples/index.ts`, `server-adapters/express/src/__tests__/express-adapter.test.ts`, `server-adapters/express/src/__tests__/rbac-permissions.test.ts`, `server-adapters/express/src/index.ts`, `server-adapters/fastify/src/__tests__/fastify-adapter.test.ts`, `server-adapters/fastify/src/__tests__/rbac-permissions.test.ts`, `server-adapters/fastify/src/index.ts`, `server-adapters/hono/examples/index.ts`, `server-adapters/hono/src/__tests__/hono-adapter.test.ts`, `server-adapters/hono/src/__tests__/rbac-permissions.test.ts`, `server-adapters/hono/src/index.ts`, `server-adapters/koa/src/__tests__/koa-adapter.test.ts`, `server-adapters/koa/src/__tests__/on-error-hook.test.ts`, `server-adapters/koa/src/__tests__/rbac-permissions.test.ts`, `server-adapters/koa/src/index.ts`, `server-adapters/nestjs/src/__tests__/mastra-module.test.ts`, `server-adapters/server-adapters-test-suite/CHANGELOG.md`, `server-adapters/server-adapters-test-suite/src/mcp-transport-test-suite.ts`, `server-adapters/server-adapters-test-suite/src/route-adapter-test-suite.ts`, `server-adapters/server-adapters-test-suite/src/route-test-utils.ts`, `server-adapters/server-adapters-test-suite/src/test-helpers.ts`, `signals/github/CHANGELOG.md`, `signals/github/src/index.ts`.

**Covers:** `server-adapters/elysia`, `server-adapters/express`, `server-adapters/fastify`, `server-adapters/hono` (incl. `browser-stream`, `mcp-disconnect`), `server-adapters/koa`, `server-adapters/nestjs`, `server-adapters/next`, `server-adapters/tanstack-start`, `server-adapters/server-adapters-test-suite`, `signals/github`
