> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Frontend

**In one sentence:** The `frontend/` macro component is the TypeScript/React monitoring and management UI (`frontend/app`), plus the Next.js documentation site (`frontend/docs`), the SDK-snippet generator (`frontend/snippets`), and the VS Code DAG-visualizer extension (`frontend/vscode-extension`).

## Key points

- The dashboard is a React 18 + TypeScript + Vite single-page app whose entry mounts a TanStack Router inside a React Query provider (`frontend/app/src/main.tsx:67-71`), with optional Sentry tracing/replay gated on `import.meta.env.VITE_SENTRY_DSN` (`frontend/app/src/main.tsx:33-51`).
- All backend access goes through three generated Axios clients (`api`, `cloudApi`, `controlPlaneApi`) plus an exchange-token request interceptor that reroutes tenant-scoped calls to the shard `apiUrl` with `Authorization: Bearer <token>` and `X-Exchange-Token: true` (`frontend/app/src/lib/api/api.ts:26711-26729`, `frontend/app/src/lib/api/api.ts:26867-26909`).
- Routing is a TanStack Router tree (`createRootRoute`/`createRoute`/`createRouter`) with `auth/login`, `auth/register`, `onboarding/verify-email`, `redeem`, `organizations/$organization`, and tenant-scoped routes, all served under a configurable `config.BASE_PATH` from `window.__CONFIG__` (`frontend/app/src/router.tsx:70990-71053`, `frontend/app/src/config.ts:22431-22435`).
- Polling/local UI state is centralized: a `RefetchIntervalProvider` (default `'10s'`, freeze flag, unfreeze on route change) backed by `useLocalStorageState`, and Jotai atoms (`lastTenantAtom`, `lastWorkerMetricsTimeRangeAtom` default `'1h'`, `preferredWorkflowRunViewAtom` default `'minimap'`) persisted to `localStorage` (`frontend/app/src/contexts/refetch-interval-context.tsx:22473-22497`, `frontend/app/src/lib/atoms.ts:31485-31531`).
- Quality gates are Cypress end-to-end specs (login, register, tenant create/switch, invite accept/decline, deep-link restore, error pages, sidebar resize, viewport matrix, rows-per-page) with `defaultCommandTimeout: 15000` and a required generated `cypress/support/seeded-users.generated.ts` seed file (`frontend/app/cypress.config.ts:1727-1744`, `frontend/app/cypress/e2e/auth/01-login.cy.ts:247-283`).
- The docs site is a separate Next.js + Fumadocs app (`hatchet-docs`) whose build regenerates SDK snippets and LLM indexes (`generate-examples`, `generate-llms`, `test-search` before `next build`), while `frontend/snippets/generate.py` parses the Python/TypeScript/Go/Ruby SDK example trees into `frontend/docs/lib/generated/snippets` (`frontend/docs/package.json:114259-114271`, `frontend/snippets/generate.py:116411-116453`).
- The VS Code extension (`hatchet.showDag`, `main: ./dist/extension.js`) registers a CodeLens provider for `typescript`, `typescriptreact`, `python`, `ruby`, and `go`, detects workflow declarations via per-language parsers, and renders the DAG in a `DagPanel` webview (`frontend/vscode-extension/package.json:117685-117716`, `frontend/vscode-extension/src/extension.ts:11933-11957`).

---

## App shell: React + Vite dashboard (`frontend/app`)

Build/dev tooling. `frontend/app/package.json` scripts (`frontend/app/package.json:1784-1801`):

| Script | Command |
|---|---|
| `dev` | `vite` |
| `build` | `tsc -p tsconfig.build.json && vite build` |
| `test:unit` | `node --import tsx --test "src/**/*.test.ts"` |
| `typecheck` | `tsc -p tsconfig.json` |
| `e2e:run` | `cypress install && cypress run` |
| `docs:gen` | `cd ../snippets && python3 -X utf8 generate.py` |

Key dependencies (`frontend/app/package.json:1802-1869`): `react ^18.3.1`, `@tanstack/react-router ^1.141.0`, `@tanstack/react-query ^5.99.0`, `@tanstack/react-table ^8.21.2`, `axios ^1.20.0`, `jotai ^2.19.1`, `react-hook-form ^7.72.1`, `zod ^3.24.2`, `reactflow ^11.11.4`, `recharts ^2.15.1`, `@sentry/react ^10.49.0`, `posthog-js ^1.369.2`.

Vite config (`frontend/app/vite.config.ts:71705-71798`):

```ts
const apiProxyTarget =
  process.env.VITE_API_PROXY_TARGET ?? 'http://127.0.0.1:8080';
const controlPlaneApiProxyTarget =
  process.env.VITE_CONTROL_PLANE_API_PROXY_TARGET ?? 'http://127.0.0.1:8081';
```

| Proxy prefix | Target env var | Default |
|---|---|---|
| `/api/v1/control-plane` | `VITE_CONTROL_PLANE_API_PROXY_TARGET` | `http://127.0.0.1:8081` (unreachable upstream returns synthetic 404 `control plane not available`) |
| `/api` | `VITE_API_PROXY_TARGET` | `http://127.0.0.1:8080` |

Dev server runs on port `5173` with `host: true`, `base: './'`, `@` aliased to `./src`, and a production-only `inject-go-template` plugin that injects `<base href="{{ .BasePath }}">` plus `window.__CONFIG__ = { BASE_PATH: "{{ .BasePath }}" }` for subpath deployment (`frontend/app/vite.config.ts:71710-71750`).

Runtime base path (`frontend/app/src/config.ts:22431-22435`):

```ts
export const config = {
  get BASE_PATH() {
    return (window.__CONFIG__?.BASE_PATH || '/').replace(/\/+$/, '') || '/';
  },
};
```

Entry (`frontend/app/src/main.tsx:34524-34571`): imports `./index.css`, stores a sanitized `REFERRAL_CODE_KEY` from the URL into `localStorage`, calls `captureUtmParams(window.location.search)`, then renders `<Router />` inside `<QueryClientProvider client={queryClient}>`. Sentry init uses `tracesSampleRate: 1.0`, `replaysSessionSampleRate: 0.1`, `replaysOnErrorSampleRate: 1.0`, `maskAllText: true, blockAllMedia: true`.

Router (`frontend/app/src/router.tsx:70990-71053`): `rootRoute` uses `Root` with `ErrorBoundary` as `errorComponent` and `NotFound` as `notFoundComponent`; `authRoute` (`path: 'auth'`) runs `pages/auth/no-auth` loader and renders `<Outlet />`; children `auth/login` and `auth/register` are `lazyRouteComponent` imports; `onboarding/verify-email`, `redeem`, `organizations/$organization` (+ `settings`, `settings/billing`) follow the same lazy pattern.

Query client (`frontend/app/src/query-client.tsx:70864-70870`): `new QueryClient({ defaultOptions: { queries: { retry: defaultQueryRetry } } })`, subscribes `forgetFetchDurationOnQueryRemoval`, and `setupExchangeTokenRefreshTriggers()` polls stale exchange tokens every `30_000` ms when visible plus `focus` / `visibilitychange` / `online` / connection-`change` refreshes (`frontend/app/src/query-client.tsx:70929-70956`).

Styling/lint: `components.json` selects shadcn `style: new-york`, `baseColor: slate`, `cssVariables: true`, aliases `@/components` and `@/lib/utils` (`frontend/app/components.json:226-238`); ESLint extends `airbnb-typescript`, `react/recommended`, `@typescript-eslint/recommended`, `react-hooks/recommended`, `prettier`, with `react-hooks/exhaustive-deps: error` and `curly: error` (`frontend/app/.eslintrc.json:15-67`).

## API access layer (`frontend/app/src/lib/api`)

Three clients share a `qs.stringify(params, { arrayFormat: 'repeat' })` serializer; only the control-plane client sets a timeout, `CONTROL_PLANE_REQUEST_TIMEOUT_MS = 15_000` (`frontend/app/src/lib/api/api.ts:26711-26732`):

```ts
const api = new Api({ paramsSerializer: (params) => qs.stringify(params, { arrayFormat: 'repeat' }) });
export const cloudApi = new CloudApi({ paramsSerializer: ... });
export const controlPlaneApi = new ControlPlaneApi({ paramsSerializer: ..., timeout: CONTROL_PLANE_REQUEST_TIMEOUT_MS });
```

Axios config is extended with `xResources?: string[]`, `xTenantId?: string`, `useExchangeToken?: boolean` on both `AxiosRequestConfig` and `InternalAxiosRequestConfig` (`frontend/app/src/lib/api/api.ts:26789-26709`). `exchangeTokenInterceptor` skips requests without `tenant` in `xResources` (unless `useExchangeToken`), resolves tenant id as `config.xTenantId ?? readTenantIdFromLocation() ?? readStoredTenantId()` (pathname `/tenants/:id` must `validateUuid`), fetches `controlPlaneApi.exchangeTokenCreate(tenantId)` through `exchangeTokenQueryOptions`, then sets `config.baseURL = exchangeToken.apiUrl`, `withCredentials = false`, `Authorization` and `X-Exchange-Token` headers (`frontend/app/src/lib/api/api.ts:26867-26909`).

Control-plane presence: `inferControlPlaneEnabled(meta)` returns `!!meta` (`frontend/app/src/lib/api/control-plane-status.ts:26918-26922`); `controlPlaneMetaQuery` (`queryKey: ['control-plane-metadata:get']`, `staleTime: 1000 * 60 * 5`) caches a definitive `null` only for non-retryable 4xx, rethrows transient errors so React Query retries, and reuses the last-known value on later failures (`frontend/app/src/lib/api/api.ts:26798-26840`).

Query keys: `queries = createQueryKeyStore({ controlPlane: { billing, tenantResourceLimits, ... }, ... })` with typed parameter aliases such as `ListEventQuery = Parameters<typeof api.eventList>[1]` and `V1LogLineListQuery = Parameters<typeof api.v1LogLineList>[1]` (`frontend/app/src/lib/api/queries.ts:30856-30886`). Tenant/organization/user wrappers (`tenant-wrapper.ts`, `organization-wrapper.ts`, `user-wrapper.ts`) branch on `useControlPlane().isControlPlaneEnabled`, e.g. `useTenantApi()` exposes `tenantMembershipsListQuery: () => ({ queryKey: ['tenant-memberships:list'] })` (`frontend/app/src/lib/api/tenant-wrapper.ts:31215-31223`).

Polling cadence options (`frontend/app/src/lib/api/refetch-interval.ts:31172-31199`):

| Option | `label` | `value` |
|---|---|---|
| `off` | `Off` | `false` |
| `5s` | `5s` | `5000` |
| `10s` | `10s` | `10000` |
| `30s` | `30s` | `30000` |
| `1m` | `1m` | `60000` |
| `5m` | `5m` | `300000` |

Generated clients (`Api.ts` / `data-contracts.ts` / `http-client.ts` under `generated/`, `generated/cloud/`, `generated/control-plane/`) are checked in and large (e.g. `generated/Api.ts` is 4004 lines); most were truncated in the chunk (see note below).

## State, hooks, and navigation helpers

- `RefetchIntervalProvider` stores key `app-default-refetch-interval` (default `'10s'`) and `app-refetch-interval-frozen` via `useLocalStorageState`; `refetchInterval` is `false` when frozen else `userRefetchIntervalPreference.value`; route change (`pathname`) unfreezes (`frontend/app/src/contexts/refetch-interval-context.tsx:22473-22497`).
- Jotai atoms in `frontend/app/src/lib/atoms.ts`: `lastTenantAtom` (key `lastTenant`, removes key on `undefined`), `lastWorkerMetricsTimeRangeAtom` (key `lastWorkerMetricsTimeRange`, default `'1h'`), `preferredWorkflowRunViewAtom` (key `wrView`, type `'graph' | 'minimap'`, default `'minimap'`) (`frontend/app/src/lib/atoms.ts:31485-31531`).
- `frontend/app/src/lib/breadcrumbs.ts` enumerates `TenantedPath` literals (`/tenants/:tenant/events`, `/runs`, `/runs/:run`, `/workers/:worker`, `/managed-workers/...`, `/settings/...`, `/workflows/:workflow`, ...) used to build breadcrumbs (`frontend/app/src/lib/breadcrumbs.ts:31537-31571`).
- Hooks under `frontend/app/src/hooks/` include `use-auth-disabled`, `use-breadcrumbs`, `use-can-write`, `use-control-plane`, `use-current-user`, `use-feature-flags`, `use-invite-actions`, `use-local-storage-state`, `use-organization-entitlements`, `use-organizations`, `use-pagination`, `use-pending-invites`, `use-retention-gate`, `use-side-panel`, `use-subscription-upgrade`, `use-tenant`, `use-tenant-home-route`, `use-zod-column-filters`, plus `hooks/notifications/` (`billing-usage`, `dismissed`, `invites`, `onboarding`, `resource-limits`) and `hooks/sso/SsoSetupHooks.tsx`.

## Pages and UI components (`frontend/app/src/pages`, `src/components`)

- Auth: `pages/auth/components/auth-layout.tsx` (hero panel + `config.BASE_PATH` noise URL), `auth-page.tsx`, `hero-panel.tsx`, `social-auth.tsx` (170 lines), `login/` + `register/` forms, `no-auth.tsx`; hooks `use-api-meta`, `use-error-param`, `use-inactivity-detection` (`frontend/app/src/pages/auth/components/auth-layout.tsx:34581-34584`).
- Shell: `pages/authenticated.tsx` (696 lines, truncated in chunk), `pages/root.tsx`, `pages/error/` (`generic-error`, `layout`, `new-version-available`, `not-found`, `resource-not-found`, `tenant-forbidden`), `pages/main/info/components/version-info.tsx`.
- `pages/main/v1/` covers `events/` (columns, `use-events.tsx` 377 lines, `index.tsx` 399 lines), `filters/`, `managed-workers/`, `overview/` (onboarding steps), `runs`/workflow-runs, `scheduled-runs/`, `tenant-settings/` (overview, organization, integrations, billing), `webhooks/`, `workers/`, `workflows/`.
- `src/components/`: `forms/` (tenant/organization input + saver forms, `region-select.tsx`, `generate-tenant-slug.ts`, `organization-onboarding-questions-form.tsx`), `layout/` (`app-layout.tsx`, `auth-disabled-banner.tsx`, `setup-card.tsx`, `three-column-layout.tsx`), `modals/` (`create-tenant-invite-modal.tsx` 603 lines, `invite-modal.tsx` 424 lines, `organization-invite-member-modal.tsx` 515 lines, `welcome-modal.tsx` + `welcome-modal-state.ts`, `domain-redirect-modal.tsx`), `sso/` (`SsoProviderForm.tsx` 130 lines, `sso-setup.tsx` 201 lines, picker/fields/error/loading components), `refetch-interval-dropdown.tsx`, `support-chat.tsx`, and `v1/` (`agent-prism` OTel-span-to-tree converter + tests, `cloud/billing` plan/subscription/invoice/usage components, `cloud/logging` viewer + log-search parser/autocomplete/`use-logs.tsx`, `cloud/observability` trace-search, `molecules/` charts/combobox/confirm-dialog/data-table/nav-bar/search-bar, `ui/` primitives).

## Cypress end-to-end suite (`frontend/app/cypress`)

Config (`frontend/app/cypress.config.ts:1727-1744`):

| Setting | Value |
|---|---|
| `baseUrl` | `process.env.CYPRESS_BASE_URL \|\| 'https://app.dev.hatchet-tools.com'` |
| `specPattern` | `cypress/e2e/**/*.cy.{ts,tsx,js,jsx}` |
| `supportFile` | `cypress/support/e2e.ts` |
| `video` / `screenshotOnRunFailure` | `true` / `true` |
| `defaultCommandTimeout` / `requestTimeout` / `responseTimeout` | `15000` / `15000` / `30000` |

Missing `cypress/support/seeded-users.generated.ts` throws with instructions to run `task seed-cypress` or `SEED_DEVELOPMENT=true bash ./hack/dev/run-go-with-env.sh run ./cmd/hatchet-admin seed-cypress` (`frontend/app/cypress.config.ts:1707-1725`). Support: `commands.ts` adds `cy.login(user: keyof typeof seededUsers)` delegating to `loginSession(user)` (`frontend/app/cypress/support/commands.ts:1561-1564`); `flows/auth.ts` caches login via `cy.session(['user-session', email])` doing `POST /api/v1/users/login` and validating against `/api/v1/users/current` (`frontend/app/cypress/support/flows/auth.ts:1614-1624`); `support/e2e.ts` ignores only `[object Response]` (TanStack Router loader throws) and `CancelledError` (React Query cancellations) uncaught exceptions (`frontend/app/cypress/support/e2e.ts:1577-1598`).

Specs: `auth/01-login` (sign-in → `/tenants/` or `/onboarding/create-tenant`, sidebar `[data-cy="v1-sidebar"]` visible); `auth/03-register` (`POST /api/v1/users/register` → 200 → `Create a new tenant`); `auth/04-tenant-create` (`POST /api/v1/tenants` → 200 → `/tenants/.../overview`); `auth/05-tenant-invite-accept` and `08-tenant-invite-decline` (`POST /api/v1/tenants/:id/invites` → 201, accept via `POST /api/v1/users/invites/accept`, decline-all loop via `POST /api/v1/users/invites/reject` + `GET /api/v1/users/invites*`); `auth/06-tenant-switching` (tenant switcher persists across reload/root); `auth/09-redirect-target` (deep link restored after login, `hatchet:redirect_target` in `sessionStorage` cleared after use); `errors/error-pages` (`Access denied` / `Workflow not found` / `Run not found` / `Worker not found` / `Page not found`); `layout/v1-sidebar-resize-collapse` (default width `200`, collapsed `56`, localStorage keys `v1SidebarCollapsed`/`v1SidebarWidthExpanded`/legacy `v1SidebarWidth`); `layout/viewports` (320×200 through 1280×800 matrix); `runs/rows-per-page` (`limit=50` → `limit=25`, persisted in `pagination-runs-table-workflow-runs-main` JSON `{i, s}`).

## Docs site (`frontend/docs`)

Next.js 16 + Fumadocs (`fumadocs-core/mdx/ui`), `minisearch`, `mermaid`, `shiki`, React 19 (`frontend/docs/package.json:11273-11306`). Content lives in `content/docs/` (per-area `.mdx`, e.g. `v1/retry-policies.mdx` 364 lines, `v1/streaming.mdx`, `v1/workers.mdx`, `v1/security/`, `v1/troubleshooting/`) with `meta.json` nav files; app code adds consent/language contexts (`context/ConsentContext.tsx`, `context/LanguageContext.tsx`), `lib/search-config.ts` (418 lines), `lib/seo.ts`, `lib/feeds/` (changelog/cookbooks/rss), `proxy.ts` (183 lines), `scripts/generate-llms.ts` (972 lines) and `scripts/test-search-quality.ts` (1084 lines). Build script: `generate-examples && generate-llms && test-search && next build` with `NODE_OPTIONS=--max-old-space-size=8192` (`frontend/docs/package.json:11259-11272`).

## Snippet generator (`frontend/snippets`)

`generate.py` (407 lines) walks SDK example trees per language and emits docs snippets (`frontend/snippets/generate.py:116403-116453`):

```python
ROOT = "../../"
BASE_SNIPPETS_DIR = os.path.join(ROOT, "frontend", "docs", "lib")
OUTPUT_DIR = os.path.join(BASE_SNIPPETS_DIR, "generated", "snippets")
```

| Enum | `example_path` | `extension` | `comment_prefix` |
|---|---|---|---|
| `PYTHON` | `sdks/python/examples` | `.py` | `#` |
| `TYPESCRIPT` | `sdks/typescript/src/v1/examples` | `.ts` | `//` |
| `GO` | `sdks/go/examples` | `.go` | `//` |
| `RUBY` | `sdks/ruby/examples` | `.rb` | `#` |

Ignored patterns include `__init__.py`, `test_*.py`, `*.test.ts`, `*_test.go`, `*.e2e.ts`, `spec_helper.rb`, `Gemfile`, `README.md` (`frontend/snippets/generate.py:116416-116429`).

## VS Code extension (`frontend/vscode-extension`)

`package.json`: `displayName: Hatchet`, `description: Visualize Hatchet workflow DAGs inline in your editor`, `publisher: hatchet`, `engines.vscode ^1.85.0`, `categories: [Visualization]`, `main: ./dist/extension.js`, contributes command `hatchet.showDag` (`Hatchet: Show Workflow DAG`), activation on `typescript`, `python`, `ruby`, `go` (`frontend/vscode-extension/package.json:117685-117716`). `activate()` creates `WorkflowAnnotationCache` + `WorkflowTypeAnalyzer` + `HatchetCodeLensProvider`, registers the CodeLens provider for `SUPPORTED_LANGUAGES = ['typescript', 'typescriptreact', 'python', 'ruby', 'go']`, initializes the annotation cache async, and wires `hatchet.showDag` → `DagPanel.createOrShow(...)` plus live refresh on document/edit/active-editor changes (`frontend/vscode-extension/src/extension.ts:11933-11936`). Supporting modules: `parser/` (`workflow-parser.ts` 451 lines + `go/jsdoc/python/ruby` parsers), `analysis/` (`annotation-cache.ts`, `lsp-analyzer.ts` 400 lines, `workflow-type-analyzer.ts`), `providers/codelens-provider.ts`, `dag-visualizer/` (`StepNode.tsx`, `WorkflowVisualizer.tsx` on `reactflow` + `dagre`), `panel/dag-panel.ts` (351 lines), `webview/App.tsx`.

## Truncation note

The chunk truncates long files with `... (truncated, N more characters)` instead of full content, so claims above avoid the cut bodies. Cut files include (among ~95): `components/modals/create-tenant-invite-modal.tsx`, `components/modals/invite-modal.tsx`, `components/modals/organization-invite-member-modal.tsx`, `components/v1/agent-prism/*`, `components/v1/cloud/billing/subscription.tsx`, `upgrade-gate-dialog.tsx`, `usage-features.ts`, `usage-this-period.tsx`, `cloud/logging/log-viewer.tsx`, `molecules/charts/zoomable.tsx`, `molecules/data-table/data-table-options.tsx`, `lib/api/generated/*` (all six generated files), `lib/api/organization-wrapper.ts`, `lib/api/queries.ts`, `lib/free-email-domains.json`, `pages/authenticated.tsx`, `pages/main/v1/events/index.tsx`, managed-workers/tenant-settings/webhooks/workers/workflow-runs pages, and `router.tsx`.

**Covers:** `frontend/app/src/main.tsx`, `frontend/app/src/router.tsx`, `frontend/app/src/config.ts`, `frontend/app/src/query-client.tsx`, `frontend/app/src/lib/api/`, `frontend/app/src/lib/atoms.ts`, `frontend/app/src/lib/breadcrumbs.ts`, `frontend/app/src/contexts/`, `frontend/app/src/hooks/`, `frontend/app/src/pages/`, `frontend/app/src/components/`, `frontend/app/cypress/`, `frontend/app/vite.config.ts`, `frontend/app/package.json`, `frontend/app/components.json`, `frontend/docs/`, `frontend/snippets/generate.py`, `frontend/vscode-extension/`
