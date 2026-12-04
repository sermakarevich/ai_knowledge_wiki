> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# web
**In one sentence:** The `web` directory is the Next.js (plus vinext) frontend that renders the console operator UI and the published share-app UI and talks to the API backend over console/public REST prefixes.

## Key points
- `web` is a Next.js app (`dify-web`, version `1.17.1`) with `output: 'standalone'` and vinext (`vp dev` / `vp build`) as the default local dev/build path alongside `next dev` / `next build` (web/package.json:1-30, web/next.config.ts:30-40, web/README.md:1-40).
- All client env vars go through a typed `clientSchema` in `web/env.ts` (t3-oss `createEnv`, `NEXT_PUBLIC_` prefix, `coercedBoolean`/`coercedNumber` defaults) and are re-exported as runtime constants (`API_PREFIX`, `PUBLIC_API_PREFIX`, `MARKETPLACE_API_PREFIX`, timeouts, limits) in `web/config/index.ts` (web/env.ts:1-60, web/config/index.ts:30-60).
- The console UI lives under `web/app/(commonLayout)` (apps, agents, datasets, plugins, tools, marketplace, explore) while published/shareable apps live under `web/app/(shareLayout)` (`chat`, `chatbot/[token]`, `completion`, `workflow`, `agent`) plus auth/install/signin routes (web/app/(commonLayout)/apps/page.tsx:1-11, web/app/(shareLayout)/chat/page.tsx:1-15).
- The largest component subtree is `web/app/components/workflow` (1594 files: `nodes/`, `panel/`, `hooks/`, `store/`, `run/`, `block-selector/`) followed by `web/app/components/base` (829 files: `chat/`, `prompt-editor/`, `file-uploader/`, `markdown-blocks/`) (chunk file counts).
- The service layer centers on `web/service/base.ts` (`TIME_OUT = 100000`, CSRF/passport headers, token refresh, webapp passport recovery) with generated typed console access via `consoleQuery` / `consoleClient` from `@/service/console` built on oRPC `consoleRouterContract` (web/service/base.ts:55-60, web/service/console/browser.ts:1-31, web/service/console/index.ts:1-20, web/AGENTS.md:41).
- Edge behavior lives in `web/proxy.ts` (`EMBEDDABLE_PATH_SEGMENTS = ['/agent','/chat','/chatbot','/completion','/webapp-signin','/workflow']`, `X-Frame-Options: DENY` default, CSP `frame-ancestors` append) and local dev routing in `web/dev-proxy.config.ts` (`/console/api`+`/socket.io` → `DEV_PROXY_TARGET`, `/api` → `DEV_PROXY_PUBLIC_TARGET`, enterprise paths → `DEV_PROXY_ENTERPRISE_TARGET`, cookie rewrite for `access_token`/`csrf_token`/`refresh_token`/`webapp_access_token`/`passport-*`) (web/proxy.ts:10-60, web/dev-proxy.config.ts:1-59).
- Production ships as a multi-stage Docker image (`node:24.20.0-alpine`, `pnpm build && pnpm build:vinext`, standalone outputs copied to `targets/next` + `targets/vinext`, non-root `dify` user, `entrypoint.sh`) where the entrypoint maps `CONSOLE_API_URL`→`NEXT_PUBLIC_API_PREFIX` (`…/console/api`), `APP_API_URL`→`NEXT_PUBLIC_PUBLIC_API_PREFIX` (`…/api`), `MARKETPLACE_API_URL`→`NEXT_PUBLIC_MARKETPLACE_API_PREFIX` (`…/api/v1`) (web/Dockerfile:1-90, web/docker/entrypoint.sh:15-30).
- Cross-cutting contracts are enforced by `web/AGENTS.md` (i18n keys under `web/i18n/locales/en-US/`, Dify UI primitives, generated console APIs only, `docs/test.md` as test policy) with 1350 locale files, Storybook (`framework: '@storybook/nextjs-vite'`) and Vitest via `vp test --project unit` (web/AGENTS.md:1-45, web/.storybook/main.ts:1-26, web/package.json:30-45).

---
## App shell and routes
- Root layout wires providers: `next-themes` `ThemeProvider`, Jotai, TanStack Query (`HydrationBoundary`, `TanStackQueryProvider`), `NuqsAdapter`, `I18nServerProvider`, `SystemFeaturesBootstrapBoundary`, plus `CloudAnalytics`, `AgentationLoader`, `ReactScanLoader` (web/app/layout.tsx:1-40):
```
import { ThemeProvider } from 'next-themes'
import { NuqsAdapter } from 'nuqs/adapters/next/app'
import { SystemFeaturesBootstrapBoundary } from '@/features/system-features/bootstrap-boundary'
import { getLocaleOnServer } from '@/i18n/server'
import '@/service/console/server'
```
- `export const viewport: Viewport = { width: 'device-width', initialScale: 1, viewportFit: 'cover' }` and `generateMetadata()` reads optional system-features branding (web/app/layout.tsx:13-25).
- Console routes (`web/app/(commonLayout)/`): `apps/page.tsx`, `agents/[agentId]/`, `app/(appDetailLayout)/[appId]/` (overview/tracing, workflow, configuration, logs, annotations, access-config), `datasets/(datasetDetailLayout)/[datasetId]/` (documents, hitTesting, pipeline, api, settings), `plugins/`, `tools/`, `marketplace/`, `explore/`, `skills/`, `snippets/`, `integrations/` (chunk listing).
- Published routes (`web/app/(shareLayout)/`): `chat/page.tsx` renders `ChatWithHistoryWrap` inside `AuthenticatedLayout`; `chatbot/[token]/page.tsx` renders `EmbeddedChatbot` (web/app/(shareLayout)/chat/page.tsx:1-15, web/app/(shareLayout)/chatbot/[token]/page.tsx:1-15):
```
const Chat = () => {
  return (
    <AuthenticatedLayout>
      <ChatWithHistoryWrap />
    </AuthenticatedLayout>
  )
}
```
- Auth/device/human-input routes: `web/app/signin/`, `web/app/signup/`, `web/app/auth/refresh/`, `web/app/activate/`, `web/app/install/`, `web/app/device/`, `web/app/(humanInputLayout)/form/[token]/`, `web/app/(education)/education/` (chunk listing).
- `web/instrumentation.ts` registers the console server link on boot: `await import('./service/console/server')` (web/instrumentation.ts:1-3).

## Workflow canvas (`app/components/workflow`, 1594 files)
- Submodules by file count: `nodes/` (854), `hooks/` (123), `panel/` (100), `block-selector/` (81), `run/` (64), `header/` (45), `note-node/` (41), `utils/` (36), `__tests__/` (30), `variable-inspect/` + `store/` (28 each), `workflow-preview/` (26), `collaboration/` (22) (chunk listing).
- Type hub `web/app/components/workflow/types.ts` imports `ReactFlowEdge/ReactFlowNode/Viewport/XYPosition` from `reactflow`, plugin/tool types (`@/app/components/plugins/types`, `@/app/components/tools/types`), block defaults, `VarKindType`, LLM `StructuredOutput`, and `Resolution/TransferMethod` from `@/types/app` (web/app/components/workflow/types.ts:1-20).
- Variable template constants live in config, not in the canvas: `VAR_ITEM_TEMPLATE = { key: '', name: '', type: 'string', required: true }`, `VAR_ITEM_TEMPLATE_IN_WORKFLOW = { variable: '', label: '', type: InputVarType.textInput, required: true, options: [] }`, `VAR_REGEX = /\{\{(#[\w-]{1,50}(\.\d+)?(\.[a-z_]\w{0,29}){1,10}#)\}\}/gi`, `VALUE_SELECTOR_DELIMITER = '@@@'` (web/config/index.ts:120-175).

## Base UI kit (`app/components/base`, 829 files)
- `chat/` (162 files: `chat-with-history`, `embedded-chatbot`, SSE/chat types), `prompt-editor/` (143 files: lexical editor, `constants.ts` with `UPDATE_DATASETS_EVENT_EMITTER` / `UPDATE_HISTORY_EVENT_EMITTER`, `plugins/update-block` with `PROMPT_EDITOR_UPDATE_VALUE_BY_EVENT_EMITTER`), `features/` (64), `form/` (60), `file-uploader/` (46), `markdown-blocks/` (42), `notion-page-selector/` (19) (chunk listing).
- Chat-with-history shell behavior is pinned by `web/__tests__/base/chat-flow.test.tsx`: document title from site title, collapsed desktop sidebar hover (`-left-62` ↔ `left-0`), theme from `chat_color_theme`/`chat_color_theme_inverted`, mobile loading shell (`progressbar` `common.loading`) (web/__tests__/base/chat-flow.test.tsx:1-60).
- File upload flow: `FileUploaderInAttachmentWrapper` posts remote URLs via `uploadRemoteFileInfo(url, false)` from `@/service/common` and pushes `{ name, uploadedId, url, progress: 100 }` to `onChange`; chat-input trigger is disabled in `readonly` mode (web/__tests__/base/file-uploader-flow.test.tsx:20-60).
- Other component subtrees: `datasets/` (650), `plugins/` (507), `app/` (469), `header/` (270: account-setting, model-provider, data-source), `rag-pipeline/` (154), `tools/` (90), `billing/` (59), `goto-anything/` (45), `share/` (36) (chunk listing).

## Features (`features/`, 367 files)
- `agent-v2/` (211: `agent-detail/` 156, `roster/` 23, `agent-composer/` 23, `template-preview/`), `new-rag/` (56: website-crawl preview), `skills/` (50: detail, list, tag-management modal, `query-params.ts`, `permissions.ts`, `client.ts`), `home/` (21: banner, home-content, continue-work), `tag-management/` (19), `system-features/` (7: `server.ts`, `client.ts`, `state.ts`, `bootstrap-boundary.tsx`, `README.md`) (chunk listing).
- Feature flags (exact names): `NEXT_PUBLIC_ENABLE_AGENT_V2` (default `false`), `NEXT_PUBLIC_ENABLE_AGENT_V2_IN_CHATFLOW` (default `false`, requires V2), `NEXT_PUBLIC_ENABLE_FEATURE_PREVIEW` (default `true`, gates `/create` and `/refine` in Cmd/Ctrl+K palette), `NEXT_PUBLIC_ENABLE_SINGLE_DOLLAR_LATEX` (default `false`), `NEXT_PUBLIC_ENABLE_WEBSITE_JINAREADER/FIRECRAWL` (default `true`), `NEXT_PUBLIC_ENABLE_WEBSITE_WATERCRAWL` (default `false`) (web/env.ts:60-110, web/.env.example:103-120).

## Service layer (`service/`, 100 files)
- `web/service/base.ts` (1230 lines): imports `FetchOptionType/ResponseError` from `./fetch`, chat/workflow response types, `API_PREFIX/CSRF_COOKIE_NAME/CSRF_HEADER_NAME/PASSPORT_HEADER_NAME/PUBLIC_API_PREFIX/WEB_APP_SHARE_CODE_HEADER_NAME` from `@/config`, `request/base/getBaseOptions` from `./fetch`, `refreshAccessTokenOrReLogin`, `getWebAppPublicApiPath/resolveWebAppAddress`, webapp passport helpers; `const TIME_OUT = 100000` (web/service/base.ts:1-60).
- Generated console client: `ConsoleClientContext = TanstackQueryOperationContext & { keepalive?: boolean; silent?: boolean }`, `ConsoleClient = JsonifiedClient<ContractRouterClient<typeof consoleRouterContract, ConsoleClientContext>>` via `createORPCClient` + `DynamicLink`; browser link is `OpenAPILink` over `API_PREFIX` delegating to `request()` with `fetchCompat` and URL normalization (web/service/console/index.ts:1-25, web/service/console/browser.ts:1-31).
- `web/service/console/` also holds `client.spec.ts` (2176 lines), `contract-loader.ts`, `endpoint-policies.spec.ts`, `openapi-url`, `query-policies`, `server`; `web/service/access-control/` holds `normalizers.ts`, `use-app-access-config.ts`, `use-app-access-control.ts`, `use-dataset-access-config.ts`, `use-member-roles.ts`, `use-workspace-roles.ts` (chunk listing).
- Webapp address helpers (`web/service/webapp-address`): `parseWebAppAddress('/environment/workflow/workflow-app') → { kind: 'environment', code: 'workflow-app' }`, `/environment/workflow` → `null`, ordinary `/workflow/legacy-app` stays on the Dify public API (web/service/__tests__/fetch spec, web/service/webapp-address spec).
- `AGENTS.md` rule for new backend calls: "use generated `consoleQuery` / `consoleClient` APIs from `@/service/console`. Do not add handwritten REST helpers or DTO mirrors" (web/AGENTS.md:41).

## Config and environment flags
| Variable | Default / meaning | Source |
|---|---|---|
| `NEXT_PUBLIC_DEPLOY_ENV` | `DEVELOPMENT` (`DEVELOPMENT`\|`PRODUCTION`\|`TESTING`) | web/.env.example:1-2, web/env.ts |
| `NEXT_PUBLIC_BASE_PATH` | `''`, must match `/^\/.*[^/]$/` or empty | web/env.ts |
| `CONSOLE_API_URL` (server-only) | `http://localhost:5001` | web/.env.example:15 |
| `NEXT_PUBLIC_API_PREFIX` | `http://localhost:5001/console/api` | web/.env.example:19, web/config/index.ts:34 |
| `NEXT_PUBLIC_PUBLIC_API_PREFIX` | `http://localhost:5001/api` | web/.env.example:23, web/config/index.ts:38 |
| `NEXT_PUBLIC_COOKIE_DOMAIN` | empty; set `1`/domain when frontend+backend share TLD for auth cookies | web/.env.example:25, web/README.md |
| `NEXT_PUBLIC_SOCKET_URL` | `ws://localhost:5001` | web/.env.example:27 |
| `DEV_PROXY_TARGET` / `DEV_PROXY_ENTERPRISE_TARGET` / `DEV_PROXY_PUBLIC_TARGET` / `DEV_PROXY_HOST` / `DEV_PROXY_PORT` | `https://cloud.dify.ai` / default-target / `https://udify.app` / `127.0.0.1` / `5001`; `pnpm -C web run dev:proxy` loads `web/.env.local` | web/.env.example:29-37 |
| `NEXT_PUBLIC_MARKETPLACE_API_PREFIX` / `NEXT_PUBLIC_MARKETPLACE_URL_PREFIX` | `https://marketplace.dify.ai/api/v1` / `https://marketplace.dify.ai` | web/.env.example:40-42 |
| `NEXT_PUBLIC_TEXT_GENERATION_TIMEOUT_MS` (+ `TEXT_GENERATION_TIMEOUT_MS` for entrypoint) | `60000` | web/.env.example:57-59 |
| `NEXT_PUBLIC_WORKFLOW_GENERATION_TIMEOUT_MS` (+ `WORKFLOW_GENERATION_TIMEOUT_MS`) | `180000` | web/.env.example:62-63 |
| `NEXT_PUBLIC_CSP_WHITELIST` / `NEXT_PUBLIC_ALLOW_EMBED` | CSP extra whitelist / iframe-embed opt-in (default deny) | web/.env.example:67-69 |
| `NEXT_PUBLIC_ALLOW_INLINE_STYLES` / `NEXT_PUBLIC_ALLOW_UNSAFE_DATA_SCHEME` | `false` / `false` (Markdown rendering) | web/.env.example:72-81 |
| `NEXT_PUBLIC_TOP_K_MAX_VALUE` | `10` | web/.env.example:84 |
| `NEXT_PUBLIC_INDEXING_MAX_SEGMENTATION_TOKENS_LENGTH` | `4000` | web/.env.example:88-89 |
| `NEXT_PUBLIC_LOOP_NODE_MAX_COUNT` / `NEXT_PUBLIC_MAX_TOOLS_NUM` / `NEXT_PUBLIC_MAX_PARALLEL_LIMIT` / `NEXT_PUBLIC_MAX_ITERATIONS_NUM` / `NEXT_PUBLIC_MAX_TREE_DEPTH` | `100` / `10` / `10` / `99` / `50` | web/.env.example:92-123 |
| `NEXT_PUBLIC_BATCH_CONCURRENCY` | `5` | web/.env.example:138, web/config/index.ts |
| `NEXT_PUBLIC_SENTRY_DSN` / `NEXT_TELEMETRY_DISABLED` | empty / `1` | web/.env.example:45-48 |
| `NEXT_PUBLIC_AMPLITUDE_API_KEY` / `NEXT_PUBLIC_COOKIEYES_SITE_KEY` / `NEXT_PUBLIC_TURNSTILE_SITE_KEY` / `NEXT_PUBLIC_WEB_PREFIX` | all empty by default | web/.env.example:126-135 |
- App-level constants: `LOCALE_COOKIE_NAME = 'locale'`, `CSRF_HEADER_NAME = 'X-CSRF-Token'`, `CSRF_COOKIE_NAME()` returns `'csrf_token'` (or `'__Host-csrf_token'` on secure same-domain), `PASSPORT_HEADER_NAME = 'X-App-Passport'`, `PASSPORT_LOCAL_STORAGE_NAME = (appCode) => 'passport-' + appCode`, `WEB_APP_SHARE_CODE_HEADER_NAME = 'X-App-Code'`, `DATASET_DEFAULT = { top_k: 4, score_threshold: 0.8 }`, `ANNOTATION_DEFAULT = { score_threshold: 0.9 }`, `APP_PAGE_LIMIT = 10`, `TONE_LIST = [Creative(0.8/0.9/0.1/0.1), Balanced(0.5/0.85/0.2/0.3), Precise(0.2/0.75/0.5/0.5), Custom]` (web/config/index.ts:60-140).

## Edge proxy, dev proxy, deployment
- `web/next.config.ts`: `basePath: env.NEXT_PUBLIC_BASE_PATH`, `transpilePackages: ['@t3-oss/env-core','@t3-oss/env-nextjs','echarts','zrender']`, `serverExternalPackages: ['loro-crdt']`, `output: 'standalone'`, `typescript.ignoreBuildErrors: true`, redirects `/explore/apps → /` and `/education-apply → /education/apply` (permanent), `compiler.removeConsole` except warn/error in prod (web/next.config.ts:1-47).
- `web/proxy.ts`: `NECESSARY_DOMAIN` allowlist (`*.sentry.io`, localhost, google-analytics/tagmanager, cookieyes, ungh.cc, amplitude); embeddable only for `/agent /chat /chatbot /completion /webapp-signin /workflow` segments and never `/device`; otherwise `X-Frame-Options: DENY` + `frame-ancestors` CSP append; forwards `x-dify-pathname` / `x-dify-search` headers (web/proxy.ts:1-60).
- `web/dev-proxy.config.ts` verbatim shape: three `routes` entries (`['/console/api/enterprise','/api/enterprise','/admin-api','/inner/api','/mfa','/scim','/v1/audit','/v1/dashboard','/v1/healthz','/v1/plugin-manager']`, `['/console/api','/socket.io']`, `['/api']`) sharing `difyCookieRewrite` (`hostPrefixCookies`, `localCookieScope: 'target-origin'`, `csrfHeader: { cookieName: 'csrf_token', headerName: 'X-CSRF-Token' }`) (web/dev-proxy.config.ts:1-59).
- `web/Dockerfile` stages: `base` (`node:24.20.0-alpine`, `corepack`, pnpm), `packages` (`pnpm install --frozen-lockfile --ignore-scripts`), `builder` (`pnpm build && pnpm build:vinext`), `production` (`NODE_ENV=production`, `CONSOLE_API_URL/APP_API_URL=http://127.0.0.1:5001`, `PORT=3000`, non-root `dify` uid 1001, `ENTRYPOINT ["./entrypoint.sh"]`) (web/Dockerfile:1-90).

## i18n, state, and shared primitives
- `web/i18n/locales/` holds 1350 files (per-locale `app.json`/`common.json`/…); `web/__tests__/app-star-i18n.test.ts` requires `studio.allApps/studio.starApp/studio.starFailed/studio.starred` in every locale's `app.json`; `web/i18n/locale-resources/` (25) and `web/i18n/__tests__/` (11) back it; client `useTranslation(ns?)` wraps `react-i18next`, server variant resolves locale via `getLocaleOnServer()` (chunk listing, web/i18n/lib.client.ts:1-15, web/i18n/lib.server.ts:1-17).
- Shared client state: `web/context/event-emitter.ts` (`EventEmitterMessage = { type: string; payload?: unknown; instanceId?: string }`, `use-context-selector` context) + `event-emitter-provider.tsx` (`useEventEmitter` from `ahooks`); zustand stores reset between tests via `web/__mocks__/zustand.ts` (`storeResetFns` + `afterEach`) (web/context/event-emitter.ts:1-25, web/__mocks__/zustand.ts:1-47).
- Breakpoints: `useBreakpoints` returns `MediaType.mobile` (≤640px) / `tablet` (≤768px) / `pc` (>768px), listening to window resize (web/hooks/use-breakpoints spec header).
- `AGENTS.md` verbatim contracts: user strings must use `web/i18n/locales/en-US/` keys and update every locale; prefer `@langgenius/dify-ui/*` primitives/tokens; reuse `SearchInput`; Dify UI owns Button/IconButton/Form/overlay/keyboard-command contracts; custom SVGs follow `packages/iconify-collections/README.md`, never generated React icons under `app/components/base/icons/src/` (web/AGENTS.md:34-50).

## Tooling and tests (representative, not exhaustive)
- Scripts (`web/package.json`): `dev` (`next dev`), `dev:vinext` (`vp dev`), `dev:proxy` (`dev-proxy --config ./dev-proxy.config.ts --env-file ./.env.local`), `build` / `build:vinext` (`next build` / `vp build`), `start` (`node ./scripts/copy-and-start.mjs`), `start:vinext` (`vinext start`), `storybook` (`-p 6006`), `test` (`vp test --project unit`), `test:browser`, `i18n:check/generate-types`, `lint:a11y`, `lint:tss`, `type-check` (`tsc`), `uglify-embed`, `gen-doc-paths`, `gen-icons` (web/package.json:10-35).
- Storybook: `stories: ['../app/components/**/*.stories.*', '../features/**/*.stories.*', '../app/notifications/**/*.stories.*']`, `framework: '@storybook/nextjs-vite'`, `staticDirs: ['../public']`, preview decorates with theme toggle + `QueryClientProvider` (refetchOnWindowFocus false) + `I18nClientProvider` + `AppToastHost` (web/.storybook/main.ts:1-26, web/.storybook/preview.tsx:1-40).
- Test dirs in-chunk: `web/__tests__/` (billing, base chat/file-uploader/notion-selector/prompt-editor, env, embed, proxy-frame-options), `web/app/__tests__/`, `web/service/__tests__/`, per-route `__tests__/` specs; README runs unit tests with `vp test run --project unit` in `happy-dom` and notes bare `vp test` also runs Browser Mode (web/README.md:50-60).
- Truncated in the chunk (contents not fully visible; not guessed): many large spec/component files are cut mid-body, e.g. `web/__tests__/billing/billing-integration.test.tsx`, `web/__tests__/billing/cloud-plan-payment-flow.test.tsx`, `web/__tests__/billing/pricing-modal-flow.test.tsx`, `app/.../layout-main.spec.tsx` (app + dataset variants), `overview/tracing/provider-config-modal.tsx` (+ its spec), `tracing/config-popup.tsx`, `tracing/panel.tsx`, `app/components/access-rules-editor/*`, `app/components/app/app-publisher/__tests__/*`, and dozens more marked `... (truncated, N more characters)` in the chunk.

**Covers:** `web/.env.example`, `web/AGENTS.md`, `web/Dockerfile`, `web/docker/entrypoint.sh`, `web/dev-proxy.config.ts`, `web/next.config.ts`, `web/proxy.ts`, `web/env.ts`, `web/instrumentation.ts`, `web/package.json`, `web/README.md`, `web/config/index.ts`, `web/app/layout.tsx`, `web/app/(commonLayout)/`, `web/app/(shareLayout)/`, `web/app/components/workflow/`, `web/app/components/base/`, `web/app/components/datasets/`, `web/app/components/plugins/`, `web/app/components/header/`, `web/features/agent-v2/`, `web/features/skills/`, `web/features/new-rag/`, `web/service/base.ts`, `web/service/console/`, `web/service/access-control/`, `web/service/webapp-address`, `web/i18n/locales/`, `web/context/event-emitter*`, `web/hooks/use-breakpoints`, `web/.storybook/`, `web/__tests__/`, `web/utils/var.ts`
