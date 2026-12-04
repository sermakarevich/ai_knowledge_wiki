[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Frontend
**In one sentence:** The frontend macro-component is the operator-facing TypeScript surface of Hatchet: a Vite + React dashboard SPA in `frontend/app`, a Next.js/Fumadocs documentation site in `frontend/docs`, an SDK-example snippet generator in `frontend/snippets`, and a VS Code extension that visualizes workflow DAGs inline.
## Key points
- The operator dashboard is a React 18 + TypeScript + Vite SPA whose entry is `index.html` mounting `#root` with `/src/main.tsx` and whose dev/build scripts are `dev: vite`, `build: tsc -p tsconfig.build.json && vite build`, and `preview: vite preview` (frontend/app/index.html:5, frontend/app/package.json:8).
- The SPA boots through `src/main.tsx`, which wires `QueryClientProvider` around `Router`, initializes Sentry only when `import.meta.env.VITE_SENTRY_DSN` is set, and persists referral/UTM codes via `REFERRAL_CODE_KEY` and `captureUtmParams` (frontend/app/src/main.tsx:11, frontend/app/src/main.tsx:25).
- All backend access goes through three generated OpenAPI clients constructed in `src/lib/api/api.ts` — `api` (`Api`), `cloudApi` (`CloudApi`), and `controlPlaneApi` (`ControlPlaneApi`) — with `qs.stringify(params, { arrayFormat: 'repeat' })` serialization and a 15s control-plane timeout (`CONTROL_PLANE_REQUEST_TIMEOUT_MS = 15_000`) (frontend/app/src/lib/api/api.ts:60, frontend/app/src/lib/api/api.ts:73).
- Tenant onboarding is driven by small pure helpers plus saver forms: `generateTenantSlug(name)` lowercases, dash-collapses, trims, and appends a 5-char base-36 suffix, while `NewOrganizationSaverForm` creates the organization then the tenant with `slug: generateTenantSlug(tenantName)` and gates on `isControlPlaneEnabled` for `attribution`/`region` (frontend/app/src/components/forms/generate-tenant-slug.ts:1, frontend/app/src/components/forms/new-organization-saver-form.tsx:55).
- The v1 operator UI is a reusable molecule system (`data-table`, `search-bar-with-filters`, `nav-bar`, charts) plus full pages under `src/pages/main/v1/` (runs, events, workflows, workers, logs, billing, tenant-settings) routed by `src/router.tsx`, with auth, error, and tenant-forbidden routes covered by Cypress specs (frontend/app/src/router.tsx:1, frontend/app/cypress/e2e/errors/error-pages.cy.ts:23).
- Quality gates are Cypress E2E (`cypress/e2e/auth`, `layout`, `runs`, `errors`), whose `cypress.config.ts` defaults `baseUrl` to `https://app.dev.hatchet-tools.com` overridable by `CYPRESS_BASE_URL`, requires the generated `cypress/support/seeded-users.generated.ts`, and sets `defaultCommandTimeout: 15000`, `requestTimeout: 15000`, `responseTimeout: 30000` (frontend/app/cypress.config.ts:8, frontend/app/cypress.config.ts:42).
- The docs site (`frontend/docs`, package `hatchet-docs`) is Next.js + Fumadocs + shiki/mermaid whose `dev`/`build` pipelines run `generate-examples` (via `../snippets/generate.py`), `generate-llms` (`scripts/generate-llms.ts`), and `test-search` (`scripts/test-search-quality.ts`) before `next dev`/`next build` (frontend/docs/package.json:7, frontend/snippets/generate.py:9).
- The VS Code extension (`frontend/vscode-extension`, package `hatchet` v`0.2.3`) activates on TypeScript/Python/Ruby/Go (`onLanguage:typescript`, `onLanguage:python`, `onLanguage:ruby`, `onLanguage:go`), contributes the `hatchet.showDag` ("Hatchet: Show Workflow DAG") command, and parses workflows per language into a ReactFlow DAG panel (frontend/vscode-extension/package.json:18, frontend/vscode-extension/package.json:29).
---
## App shell, toolchain, and dev server
The dashboard template is "React + TypeScript + Vite" with HMR (frontend/app/README.md:1). The HTML shell is minimal and verbatim (frontend/app/index.html:1):

```html
<div id="root"></div>
<script type="module" src="/src/main.tsx"></script>
```

Boot is verbatim in structure (frontend/app/src/main.tsx:44):

```tsx
ReactDOM.createRoot(document.getElementById('root')!).render(
  <QueryClientProvider client={queryClient}>
    <Router />
  </QueryClientProvider>,
);
```

Sentry sampling is exact: `tracesSampleRate: 1.0`, `replaysSessionSampleRate: 0.1`, `replaysOnErrorSampleRate: 1.0`, `tracePropagationTargets: ['localhost']`, replay masked with `maskAllText: true, blockAllMedia: true` (frontend/app/src/main.tsx:11).

| Script / config | Value stated in chunk |
|---|---|
| `dev` | `vite` (frontend/app/package.json:8) |
| `build` | `tsc -p tsconfig.build.json && vite build` (frontend/app/package.json:8) |
| `preview` | `vite preview` (frontend/app/package.json:8) |
| `typecheck` / `typecheck:build` / `typecheck:cypress` | `tsc -p tsconfig.json` / `tsc -p tsconfig.build.json` / `tsc -p tsconfig.cypress.json` (frontend/app/package.json:8) |
| `test:unit` | `node --import tsx --test "src/**/*.test.ts"` (frontend/app/package.json:8) |
| `docs:gen` | `cd ../snippets && python3 -X utf8 generate.py` (frontend/app/package.json:8) |
| Vite `base` / `build.sourcemap` / dev `port` | `'./'` / `sourcemap: true` / `port: 5173`, `host: true` (frontend/app/vite.config.ts:14) |
| Vite `@` alias | `path.resolve(__dirname, './src')` (frontend/app/vite.config.ts:49) |
| Vite proxy defaults | `VITE_API_PROXY_TARGET ?? 'http://127.0.0.1:8080'`, `VITE_CONTROL_PLANE_API_PROXY_TARGET ?? 'http://127.0.0.1:8081'`; `/api` → API server, `/api/v1/control-plane` → control-plane target with unreachable-upstream mapped to 404 `control plane not available` (frontend/app/vite.config.ts:8) |
| Vite `allowedHosts` | `local.hatchet-tools.com`, `local-oss.hatchet-tools.com`, `local-cloud.hatchet-tools.com`, `app.dev.hatchet-tools.com`, `app.localtest.me`, `localhost`, `127.0.0.1` (frontend/app/vite.config.ts:64) |
| shadcn aliases | `components: @/components`, `utils: @/lib/utils`, style `new-york`, `baseColor: slate`, `cssVariables: true` (frontend/app/components.json:1) |
| ESLint | `root: true`, `env: { browser: true, es2020: true }`, React version `18.3.1`, `react-hooks/exhaustive-deps: error`, `curly: error`, `prettier/prettier: error` (frontend/app/.eslintrc.json:1) |
| Prettier | `singleQuote: true`, `trailingComma: all`, plugins `prettier-plugin-tailwindcss`, `@trivago/prettier-plugin-sort-imports` (frontend/app/.prettierrc:1) |

## API client layer
`src/lib/api/api.ts` constructs all three clients verbatim (frontend/app/src/lib/api/api.ts:60):

```ts
const api = new Api({
  paramsSerializer: (params) => qs.stringify(params, { arrayFormat: 'repeat' }),
});
export const cloudApi = new CloudApi({
  paramsSerializer: (params) => qs.stringify(params, { arrayFormat: 'repeat' }),
});
const CONTROL_PLANE_REQUEST_TIMEOUT_MS = 15_000;
export const controlPlaneApi = new ControlPlaneApi({
  paramsSerializer: (params) => qs.stringify(params, { arrayFormat: 'repeat' }),
  timeout: CONTROL_PLANE_REQUEST_TIMEOUT_MS,
});
```

Axios config is extended with exact fields `xResources?: string[]`, `xTenantId?: string`, `useExchangeToken?: boolean` on both `AxiosRequestConfig` and `InternalAxiosRequestConfig`, and `getApiErrorStatus(error)` reads `status ?? response?.status` returning a number or `undefined` (frontend/app/src/lib/api/api.ts:37). The generated clients (`src/lib/api/generated/Api.ts`, `cloud/Api.ts`, `control-plane/Api.ts`, plus three `data-contracts.ts` files), `organization-wrapper.ts`, `queries.ts`, and several large page components were truncated in the chunk, so their internals are not described here (frontend/app/src/lib/api/generated/Api.ts:1).

## Auth, tenant, and organization onboarding forms
Slug generation is verbatim (frontend/app/src/components/forms/generate-tenant-slug.ts:1):

```ts
export function generateTenantSlug(name: string): string {
  return (
    name
      .toLowerCase()
      .replace(/[^a-z0-9-]/g, '-')
      .replace(/-+/g, '-')
      .replace(/^-|-$/g, '') +
    '-' +
    Math.random().toString(36).substring(2, 7)
  );
}
```

`NewOrganizationInputForm` takes exact props `defaultOrganizationName`, `defaultTenantName`, `defaultRegion`, `isSaving`, `onSubmit({ organizationName, tenantName, region? })`, `showRegionSelect`, `availableShards`, `isShardsLoading`, `submitLabel = 'Get started'` and renders inputs with ids `organization-name` and `tenant-name` (frontend/app/src/components/forms/new-organization-input-form.tsx:10). `NewOrganizationSaverForm` takes `defaultOrganizationName?`, `defaultTenantName?`, `askAttribution = false`, `afterSave({ organization, tenant })`, `onLimitReached?`; its mutation creates the organization (`{ name: organizationName, attribution?, attributionOther? }`) then the tenant (`{ name: tenantName, slug: generateTenantSlug(tenantName), region? }`), invalidates the user universe, captures `onboarding_tenant_created` with `{ tenant_type: 'cloud', is_cloud: true }`, and stays pending through `afterSave` navigation (frontend/app/src/components/forms/new-organization-saver-form.tsx:8). Auth pages use `AuthLayout`/`HeroPanel`, legal links to `https://hatchet.run/policies/{terms,cookie,privacy}`, `input#email`/`input#password` login, and `hatchet:redirect_target` in `sessionStorage` for deep-link restoration (frontend/app/src/pages/auth/components/auth-layout.tsx:1, frontend/app/cypress/e2e/auth/09-redirect-target.cy.ts:65).

## Operator pages, routing, errors, and reusable v1 UI
Routing lives in `src/router.tsx` (1276 lines, truncated in chunk) fronting `src/pages/`: `auth/` (login, register, `no-auth`, social-auth, `use-api-meta`, `use-error-param`, `use-inactivity-detection`), `authenticated.tsx`, `error/` (`generic-error`, `not-found`, `resource-not-found`, `tenant-forbidden`), `organizations/$organization`, `redeem`, and `main/v1/` (`overview` dashboards, `events`, `filters`, `logs`, `managed-workers`, `scheduled`, `webhooks`, `workers`, `workflow-runs-v1`, `workflows`, `tenant-settings`) (frontend/app/src/router.tsx:1, frontend/app/src/pages/authenticated.tsx:1). Error-UI assertions in Cypress are literal: `Access denied` + `Requested Tenant`, `Workflow not found`, `Run not found`, `Worker not found`, `Page not found` (frontend/app/cypress/e2e/errors/error-pages.cy.ts:23). Reusable v1 molecules include `data-table` (column-header, options, pagination, row-actions, toolbar), `search-bar-with-filters` (time-range, multi-select, numeric-range filters per its README), `nav-bar` (`organization-selector`, `tenant-switcher`, `tenant-region-badge`), `charts/zoomable`, `empty-state`/`workflows-guard`, `confirm-dialog`, `combobox`, `relative-date`, `date-time-picker`, plus `ui/` primitives, `agent-prism` OTel-span trees, cloud `billing`/`logging`/`observability`, and `docs-button` (frontend/app/src/components/v1/molecules/data-table/data-table.tsx:1, frontend/app/src/components/v1/molecules/search-bar-with-filters/README.md:1). Large UI files (`data-table-options.tsx`, `usage-this-period.tsx`, `upgrade-gate-dialog.tsx`, `side-nav.tsx`, `log-viewer.tsx`, `subscription.tsx`, `convert-otel-spans-to-agent-prism-span-tree.ts`, invite modals) were truncated in the chunk (frontend/app/src/components/v1/molecules/data-table/data-table-options.tsx:1).

## Cypress E2E suite
Specs cover login (`input#email` + `input#password` → `Sign In` → `/tenants/` or `/onboarding/create-tenant`, asserting `[data-cy="v1-sidebar"]`), registration (`POST /api/v1/users/register` → `/onboarding/create-tenant` → `Create a new tenant`), tenant create (`POST /api/v1/tenants` → `/tenants/.+/overview`), invite accept/decline (`POST /api/v1/tenants/${tenantId}/invites`, `POST /api/v1/users/invites/accept|reject`), tenant switching persistence, deep-link restore, error pages, side-panel height, sidebar resize/collapse, viewport matrix (320×200 to 1280×800), and runs-table rows-per-page persisted as JSON `{ i, s }` in `pagination-runs-table-workflow-runs-main` (frontend/app/cypress/e2e/auth/01-login.cy.ts:1, frontend/app/cypress/e2e/runs/rows-per-page.cy.ts:1). Support code adds `cy.login(user: keyof typeof seededUsers)` backed by `loginSession(user)` using `cy.session(['user-session', email])` + `POST /api/v1/users/login` validated by `GET /api/v1/users/current`, and ignores only `[object Response]` loader throws and `CancelledError` rejections (frontend/app/cypress/support/commands.ts:1, frontend/app/cypress/support/e2e.ts:1, frontend/app/cypress/support/flows/auth.ts:1). Config table (frontend/app/cypress.config.ts:1):

| Setting | Value |
|---|---|
| `baseUrl` | `process.env.CYPRESS_BASE_URL \|\| 'https://app.dev.hatchet-tools.com'` |
| `specPattern` | `cypress/e2e/**/*.cy.{ts,tsx,js,jsx}` |
| `supportFile` | `cypress/support/e2e.ts` |
| `video` / `screenshotOnRunFailure` / `chromeWebSecurity` | `true` / `true` / `true` |
| `defaultCommandTimeout` / `requestTimeout` / `responseTimeout` | `15000` / `15000` / `30000` |
| Missing seed file | throws `Missing cypress/support/seeded-users.generated.ts`, suggesting `task seed-cypress` |

## Docs site (`frontend/docs`)
`hatchet-docs` v`0.0.1` depends on `next`, `fumadocs-core`, `fumadocs-mdx`, `fumadocs-ui`, `shiki`, `mermaid`, `minisearch`, `posthog-js`, `react-tweet`, `recharts`, `katex` (frontend/docs/package.json:19). Pipeline scripts are exact: `dev: pnpm run generate-llms && pnpm run test-search -- --warn && next dev`; `build: pnpm run generate-examples && pnpm run generate-llms && pnpm run test-search && NODE_OPTIONS=--max-old-space-size=8192 next build`; `generate-llms: tsx scripts/generate-llms.ts`; `test-search: tsx scripts/test-search-quality.ts`; `generate-examples: cd ../snippets/ && python -X utf8 generate.py`; `postinstall: fumadocs-mdx` (frontend/docs/package.json:6). Doc-app libs include `lib/source.ts`, `lib/search-config.ts`, `lib/seo.ts`, `lib/rss-feeds.ts` + `lib/feeds/{changelog,cookbooks,registry,rss}.ts`, `lib/docs-languages.ts`, `lib/snippet.ts`, `lib/attribution.ts`, `lib/consent.ts`, `app/api/mcp/route.ts`, `proxy.ts`, `source.config.ts`, flow-animation components (`BatchTasks`, `DurableExecution`, `DurableWaits`, `FairQueueing`, `HeadOfLineBlocking`, `HumanInLoop`, `QueueBackpressure`, `S3Pipeline`, `SlotCost`, `StreamingDemo`), and MDX reference/changelog content — several of which were truncated in the chunk (frontend/docs/app/api/mcp/route.ts:1, frontend/docs/scripts/generate-llms.ts:1).

## Snippet generator (`frontend/snippets`)
`generate.py` harvests fenced snippets from the four SDK example trees into `frontend/docs/lib/generated/snippets`, with constants verbatim (frontend/snippets/generate.py:9):

```python
ROOT = "../../"
BASE_SNIPPETS_DIR = os.path.join(ROOT, "frontend", "docs", "lib")
OUTPUT_DIR = os.path.join(BASE_SNIPPETS_DIR, "generated", "snippets")
OUTPUT_GITHUB_ORG = "hatchet-dev"
OUTPUT_GITHUB_REPO = "hatchet"
```

`SDKParsingContext` maps `PYTHON → sdks/python/examples (.py, #)`, `TYPESCRIPT → sdks/typescript/src/v1/examples (.ts, //)`, `GO → sdks/go/examples (.go, //)`, `RUBY → sdks/ruby/examples (.rb, #)`; ignored patterns include `__init__.py`, `test_*.py`, `*.test.ts`, `*.test-d.ts`, `test_*.go`, `_test.go`, `*.e2e.ts`, `test_*_spec.rb`, `spec_helper.rb`, `Gemfile`, `.rspec`, `README.md`; dataclasses are `ParsingContext{example_path, extension, comment_prefix}`, `Snippet{title, content, githubUrl, language, codePath}`, `ProcessedExample{context, filepath, snippets, raw_content, output_path}`, `DocumentationPage{title, href}` (frontend/snippets/generate.py:36).

## VS Code extension (`frontend/vscode-extension`)
The extension (v`0.2.3`, `engines.vscode ^1.85.0`, `main ./dist/extension.js`, category `Visualization`, icon `assets/icon.png`) is described as "Visualize Hatchet workflow DAGs inline in your editor" (frontend/vscode-extension/package.json:1). Activation and contribution are exact (frontend/vscode-extension/package.json:18):

```json
"activationEvents": ["onLanguage:typescript", "onLanguage:python", "onLanguage:ruby", "onLanguage:go"]
```

contributing command `{ "command": "hatchet.showDag", "title": "Hatchet: Show Workflow DAG", "icon": "$(graph)" }` (frontend/vscode-extension/package.json:28). Code modules are `src/extension.ts`, `src/panel/dag-panel.ts`, `src/dag-visualizer/` (`WorkflowVisualizer.tsx`, `StepNode.tsx`, `layout.ts` via `dagre`, `types.ts`), `src/analysis/` (`workflow-type-analyzer.ts`, `lsp-analyzer.ts`, `annotation-cache.ts`), `src/parser/` (`workflow-parser.ts` plus `go/jsdoc/python/ruby` parsers), `src/providers/codelens-provider.ts`, `src/webview/` (`App.tsx`, `index.tsx`, `styles.css`), built with `webpack` (`build: webpack --mode development`, `build:prod: webpack --mode production`, `vscode:prepublish: pnpm run build:prod`) and tested with `vitest` (frontend/vscode-extension/src/extension.ts:1, frontend/vscode-extension/src/parser/workflow-parser.ts:1).

## Truncated files (not guessed)
The chunk header reports 873 source files; 95 `... (truncated, N more characters)` markers cut long files, so claims above use only the visible portions. Cut files include, in `frontend/app`: `modals/create-tenant-invite-modal.tsx`, `modals/invite-modal.tsx`, `modals/organization-invite-member-modal.tsx`, `v1/agent-prism/convert-otel-spans-to-agent-prism-span-tree.ts` + `.test.ts`, `v1/cloud/billing/{subscription.tsx, upgrade-gate-dialog.tsx, usage-features.ts, usage-features.test.ts, usage-this-period.tsx}`, `v1/cloud/logging/log-viewer.tsx`, `v1/molecules/charts/zoomable.tsx`, `v1/molecules/data-table/data-table-options.tsx`, `v1/molecules/nav-bar/organization-selector.tsx`, `v1/molecules/search-bar-with-filters/search-bar-with-filters.tsx`, `v1/nav/side-nav.tsx`, `v1/ui/icons.tsx`, `hooks/use-organizations.ts`, `lib/api/generated/{Api.ts, data-contracts.ts, cloud/Api.ts, cloud/data-contracts.ts, control-plane/Api.ts, control-plane/data-contracts.ts}`, `lib/api/organization-wrapper.ts`, `lib/api/queries.ts`, `lib/free-email-domains.json`, `pages/authenticated.tsx`, most `pages/main/v1/**` detail forms/tables, and `router.tsx`; in `frontend/docs`: `app/api/mcp/route.ts`, `components/flow-animations/*`, large `content/docs/**` MDX files, `lib/management.openapi.yaml`, `next.config.mjs`, `scripts/{generate-llms.ts, test-search-quality.ts}`; in `frontend/vscode-extension`: `pnpm-lock.yaml`, `src/analysis/lsp-analyzer.ts`, `src/parser/workflow-parser.ts` (chunk lines 4330–120936).
**Covers:** frontend/app (Vite React dashboard: index.html, vite.config.ts, package.json, components.json, .eslintrc.json, .prettierrc, cypress/, src/main.tsx, src/router.tsx, src/components/forms, src/components/layout, src/components/modals, src/components/v1/, src/pages/, src/lib/api/); frontend/docs (Next.js/Fumadocs site: package.json, next.config.mjs, source.config.ts, app/api/mcp, components/flow-animations, content/docs, lib/, scripts/); frontend/snippets (generate.py); frontend/vscode-extension (package.json, src/extension.ts, src/parser/, src/analysis/, src/dag-visualizer/, src/panel/, src/providers/, src/webview/)
