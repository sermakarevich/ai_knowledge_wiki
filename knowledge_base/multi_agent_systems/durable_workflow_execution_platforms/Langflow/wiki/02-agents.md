> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .agents
**In one sentence:** The `.agents` directory is Langflow's agent-skill scaffolding — frontmatter-gated `SKILL.md` playbooks plus `references/` rule catalogs that tell coding agents how to review, refactor, test, query, and audit backend and frontend code.

## Key points
- `.agents` holds 37 source files organized as `skills/<skill>/SKILL.md` plus `references/` rule catalogs, `assets/` test templates, and report templates (02-agents.md:5).
- `backend-code-review` fires only for `.py` under `src/backend/`, with three review modes (pending-change, snippet, file-focused) and four checklist rule files dispatched by scope (02-agents.md:11, 02-agents.md:18, 02-agents.md:44).
- `frontend-code-review` is the mirror gate for `.tsx`/`.ts`/`.js` under `src/frontend/`, dispatching to `code-quality.md`, `performance.md`, `business-logic.md`, and the `frontend-i18n` skill for any UI-text diff (02-agents.md:3598, 02-agents.md:3625).
- `component-refactoring` triggers on manual complexity > 50 or `lineCount > 300` and prescribes six extraction patterns with an assess → plan → execute-incrementally workflow (02-agents.md:1106, 02-agents.md:1151, 02-agents.md:1437).
- `e2e-testing` standardizes Playwright (v1.59.1, Chromium-only) with mandatory `@release` tagging, `tests/fixtures.ts` error-detection imports, and `getByTestId`-first selectors (02-agents.md:2881, 02-agents.md:3027, 02-agents.md:3051, 02-agents.md:3076).
- `frontend-query-mutation` fixes the data-layer shape as Component → API hook (`controllers/API/queries/{domain}/`) → `UseRequestProcessor` → `useQuery`/`useMutation` → Axios `api`, with hook-name-first query keys and `onSettled` invalidation (02-agents.md:4636, 02-agents.md:4668, 02-agents.md:5026).
- `frontend-testing` (Jest 30.x + RTL 16.x) and `frontend-i18n` (i18next, 7 locale files) plus four `ibm-a11y-*` skills enforce unit-test conventions, no-hardcoded-strings, and dual-engine (axe + IBM Equal Access) accessibility gates (02-agents.md:5543, 02-agents.md:4557, 02-agents.md:9327).
- Chunk excerpts are truncated in 13 places, so rule bodies beyond the cut points are not covered on this page (see Truncated sources below) (02-agents.md:155, 02-agents.md:649, 02-agents.md:1473, 02-agents.md:1965, 02-agents.md:2410, 02-agents.md:2852, 02-agents.md:3194, 02-agents.md:4274, 02-agents.md:5125, 02-agents.md:5524, 02-agents.md:7809, 02-agents.md:8877, 02-agents.md:9442).

---
## backend-code-review
Gated backend review playbook with four reference rule files.

Frontmatter trigger (verbatim, 02-agents.md:10):

```
name: backend-code-review
description: Review backend code for quality, security, maintainability, and best practices based on established checklist rules. Use when the user requests a review, analysis, or improvement of backend files (e.g., `.py`) under the `src/backend/` directory. Do NOT use for frontend files (e.g., `.tsx`, `.ts`, `.js`). Supports pending-change review, code snippets review, and file-focused review.
```

Modes (02-agents.md:18): `Pending-change review` (staged/working-tree files), `Code snippets review` (pasted excerpt), `File-focused review` (explicit file set, e.g. `src/backend/base/langflow/api/v1/flows.py`). Non-use cases: frontend code, non-review requests, scope outside `src/backend/` (02-agents.md:24).

| Checklist trigger | Reference file |
|---|---|
| `src/backend/base/langflow/services/database/models/` or `alembic/versions/` in scope | `references/db-schema-rule.md` (02-agents.md:44) |
| route/service/model layering or responsibility moves | `references/architecture-rule.md` (02-agents.md:45) |
| table ops (`select(...)`, `session.execute(...)`, CRUD) outside `services/` | `references/repositories-rule.md` (02-agents.md:46) |
| session/query/`session_scope()`/raw SQL usage | `references/sqlalchemy-rule.md` (02-agents.md:47) |

Key rules (verbatim names): `Keep business logic out of route handlers` (02-agents.md:174); dependency flow `Routes -> Services -> Models (never reverse)` (02-agents.md:218); `Keep helpers business-agnostic` under `helpers/` (02-agents.md:241); domain layer must never import `Request`, `Response`, `HTTPException`, `APIRouter`, `Depends` — raise `FlowNotFoundError`/`PermissionDeniedError` and translate in routes (02-agents.md:279); `Components are leaf nodes` — no cross-component imports, class renames are breaking (02-agents.md:317); async logger `from lfx.log.logger` with `adebug/ainfo/awarning/aerror/aexception`, never `print()`/stdlib logging, `{e!s}` for exceptions, zero PII except `user_id`/`flow_id`/`session_id` (02-agents.md:350, 02-agents.md:130); `X | Y` / `X | None` syntax, `TYPE_CHECKING` guards, `CurrentActiveUser`/`DbSession`/`DbSessionReadOnly` DI aliases (02-agents.md:375); DB: no cross-table queries in `@property` (02-agents.md:420), scope by `user_id` not `tenant_id` (02-agents.md:463), drop leftmost-prefix redundant indexes (02-agents.md:491), portable `SQLModel JSON` over `postgresql.JSONB` (02-agents.md:519), `op.batch_alter_table()` + dialect branch in migrations (02-agents.md:547); services: route via existing service/CRUD, `ServiceFactory` + `ServiceManager` + `ServiceType` + `get_xxx_service()` in `deps` (02-agents.md:671, 02-agents.md:704), access via `get_service()`/getters never direct instantiation (02-agents.md:796); sessions: `session_scope()` (writes, auto-commit) vs `session_scope_readonly()` (reads) vs `injectable_session_scope[_readonly]` in routes, import from `langflow.services.deps` (02-agents.md:892); every user-owned query carries a `user_id` predicate (02-agents.md:930); prefer `sqlmodel.select()` over `text()` raw SQL (02-agents.md:951); no blocking I/O inside scopes, no long transactions, guard writes with optimistic (`updated_at` guard + `rowcount == 0` → conflict) or `SELECT ... FOR UPDATE` (02-agents.md:978, 02-agents.md:1012, 02-agents.md:1058).

Pre-commit verification (02-agents.md:141): `make format_backend`, `make lint` (MyPy), `make unit_tests` (pytest).

## component-refactoring
Frontend decomposition playbook for components with complexity > 50 or > 300 lines (02-agents.md:1106, 02-agents.md:1113).

Commands from `src/frontend/` (02-agents.md:1119): `npm run lint`, `npm run type-check`, `npm test`.

| Score | Level | Action (02-agents.md:1144) |
|---|---|---|
| 0-25 | Simple | Ready for testing |
| 26-50 | Medium | Consider minor refactoring |
| 51-75 | Complex | Refactor before testing |
| 76-100 | Very Complex | Must refactor |

Six patterns (02-agents.md:1151): 1. Extract Custom Hooks (`hooks/use-<feature>.ts`, kebab-case); 2. Extract Sub-Components (`components/ui/`, `components/core/`, `components/common/`); 3. Simplify Conditional Logic (lookup tables + early returns); 4. Extract API/Data Logic (defer to `frontend-query-mutation`, hooks in `controllers/API/queries/{domain}/`); 5. Extract Modal/Dialog Management (single `activeModal` state); 6. Extract Form Logic.

Langflow specifics (02-agents.md:1371): Zustand individual selectors (`useFlowStore((state) => state.nodes)`); `CustomNodes/GenericNode/` keeps `generic-node.tsx` orchestration + `components/`; canvas is `@xyflow/react` v12 with `useFlowStore`/`useFlowsManagerStore`; query keys like `["useGetGlobalVariables"]` with invalidation in mutation `onSettled`. Plan table (02-agents.md:1450): 5+ `useState` → custom hook; API calls in body → query hook; 3+ handlers → hook; 300+ lines → split; nesting > 3 → simplify; multiple modals → modal manager. References: `complexity-patterns.md` (lookup tables, early returns, `BUILD_STATUS_ICONS` maps, flattened loops), `component-splitting.md` (section/conditional/modal/list-item splits; never `index.tsx`, kebab-case names), `hook-extraction.md` (`UseCanvasStateParams`/`UseCanvasStateReturn`, `useModalState`, `useToggle`, `useFlowShortcuts`; test via `renderHook` from `@testing-library/react`).

## e2e-testing
Playwright E2E conventions; not for Jest unit or pytest backend tests (02-agents.md:2873).

| Tool | Version | Purpose (02-agents.md:2879) |
|---|---|---|
| Playwright | 1.59.1 | runner + automation |
| Chromium | bundled | default browser (Firefox/Safari disabled) |
| Custom fixtures | `tests/fixtures.ts` | auto-detects API/flow errors |

Config `src/frontend/playwright.config.ts` (02-agents.md:2911): `fullyParallel: true`, timeout 5 min, retries 3 local / 2 CI, `workers: 2`, `actionTimeout: 20s`, `trace: on-first-retry`, `baseURL: http://localhost:3000`; auto-starts backend (uvicorn 7860) + frontend (3000). Layout `tests/{fixtures.ts, globalTeardown.ts, core/{features,integrations,regression,unit}, extended/{...}, utils/}` (02-agents.md:2927). Files are kebab-case `.spec.ts` (never `.test.tsx`) (02-agents.md:2945).

Tags — every test MUST carry `@release` plus domain tags; only six allowed (02-agents.md:3025):

| Tag | Use |
|---|---|
| `@release` | required on every spec |
| `@workspace` | flow management |
| `@api` | backend-endpoint features |
| `@database` | persistence |
| `@components` | component behavior |
| `@starter-projects` | templates |

```typescript
import { expect, test } from "../../fixtures"; // never @playwright/test (02-agents.md:3051)
test("...", { tag: ["@release", "@workspace"] }, async ({ page }) => { ... });
await awaitBootstrapTest(page); // start of EVERY test (02-agents.md:3122)
```

Fixture fails on `/api/` 400/404/422/500 and streamed `error: true`/tracebacks; opt out per-test with `page.allowFlowErrors()` (flow errors only, not HTTP 500) (02-agents.md:3227, 02-agents.md:3247). Selector priority: `getByTestId` > `getByRole` > `getByText` > `waitForSelector` > `locator` (02-agents.md:3076); `data-testid` prefixes `input-`, `button-`/`button_`, `icon-`, `popover-anchor-input-`, `add-component-button-`, `card-`, `title-`, `handle-`, `show` (02-agents.md:3481). Helpers in `src/frontend/tests/utils/` (02-agents.md:3118): `awaitBootstrapTest`, `initialGPTsetup` (6-step OpenAI pipeline), `adjustScreenView`, `zoomOut`, `selectGptModel` (gpt-4o-mini), `addOpenAiInputKey`, `enableInspectPanel` (mandatory before `edit-fields-button`), `updateOldComponents`, `unselectNodes`, `renameFlow`, `uploadFile`, `withEventDeliveryModes` (streaming/polling/direct ×3). Global-variable badge caveat: `load_from_db: true` renders a badge, so `popover-anchor-input-{name}` does not exist in DOM (02-agents.md:3111, 02-agents.md:3517). `withEventDeliveryModes` config-route interception covers all three delivery modes (02-agents.md:3424).

## frontend-code-review
```yaml
name: frontend-code-review  # reviews .tsx/.ts/.js under src/frontend/, pending-change or file-targeted (02-agents.md:3590, 02-agents.md:3598)
```
Stack pinned in-skill (02-agents.md:3621): React 19, TypeScript 5.4, Vite 7 + SWC, Zustand, TanStack React Query, `@xyflow/react` v12, Radix + shadcn-ui, Tailwind v3, Biome. Checklist routes to `code-quality.md`, `performance.md`, `business-logic.md`, and `../frontend-i18n/SKILL.md` for any user-facing text (all locale files required) (02-agents.md:3625). Output templates: Template A (urgent issues + suggestions, cap 10 each, then ask to apply fixes) vs Template B (`No issues found.`) (02-agents.md:3681). Pending-change gate: `npm run format`, `npm run lint`, `npm test` (02-agents.md:3672).

Business-logic rules: node components in `CustomNodes/GenericNode/` must not take provider-bound store hooks — use props or `getState()` (02-agents.md:3742); active-flow state only via `useFlowStore` in `stores/flowStore.ts` (02-agents.md:3772); all REST via configured Axios in `controllers/API/` — never raw `fetch()` or new `axios.create()` (02-agents.md:3792); `data-testid` required (`popover-anchor-input-{name}`, `edit-fields-button`, `sidebar-nav-{item}`, `title-{display_name}`) (02-agents.md:3819); `load_from_db` + `value` badge pattern + affected templates (Market Research, Price Deal Finder, Research Agent) (02-agents.md:3845); `enableInspectPanel` before panel elements, `openAdvancedOptions` deprecated, `editNode` always `false` (02-agents.md:3877); canvas vs inspection visibility via `isCanvasVisible()` / `shouldRenderInspectionPanelField()` in `CustomNodes/helpers/parameter-filtering.ts`, `showNode: false` → `hidden` class (02-agents.md:3893); customization layer in `customization/`; forms via React Hook Form + Zod `zodResolver` (02-agents.md:3930, 02-agents.md:3939).

Code-quality rules: `cn()` from `@/utils` for all conditional classes (02-agents.md:4000); interactive boundaries use `border-control` (`--control-boundary`, WCAG 1.4.11 3:1, guarded by `style/__tests__/control-boundary-contrast.test.ts`), never `border-border`/`border-input` for controls (02-agents.md:4024); Tailwind-first, no new CSS modules (02-agents.md:4030); design tokens over raw colors (`text-destructive` not `text-red-500`; full token tables for semantic/status/accent/datatype/note/canvas tokens) (02-agents.md:4052); `className` last inside `cn()` (02-agents.md:4151); never `any` — `unknown` + guards (02-agents.md:4176); Biome (double quotes, 2-space, trailing commas; no ESLint/Prettier) (02-agents.md:4200); Radix via `components/ui/` (02-agents.md:4225); Zustand for client state + React Query for server state, never crossed (02-agents.md:4260).

Performance rules: `useNodes()`/`useEdges()` for render, `useReactFlow()`/`useStoreApi()` for imperative callbacks (02-agents.md:4284); `useMemo` complex props, `React.memo` + `useCallback` for canvas nodes (02-agents.md:4317, 02-agents.md:4349); `React.lazy()` + `<Suspense>` route splitting (02-agents.md:4384); no expensive work in render bodies (02-agents.md:4407); Zustand single-slice selectors or `useShallow` (02-agents.md:4444); per-query `staleTime`/`gcTime` (02-agents.md:4478); no inline object/array literals in JSX props (02-agents.md:4504).

## frontend-i18n and frontend-query-mutation
i18n (02-agents.md:4547): stack i18next + react-i18next; locales `src/frontend/src/locales/` = `en, de, es, fr, ja, pt, zh-Hans`. Two rules (02-agents.md:4559): every user-facing string through `t(...)`; every new key in ALL locale files in the same PR (`fallbackLng: "en"` hides misses). Config `src/frontend/src/i18n.ts` (`loadLanguage()` lazy-loads non-`en`, `localStorage.getItem("languagePreference")`, `zh-CN` → `zh-Hans`) (02-agents.md:4564); flat dot-namespaced keys (`deleteModal.title`, `errors.fileTooLarge`, `crash.restartButton`); interpolation `{{variable}}` (02-agents.md:4567). Pattern (02-agents.md:4570): `const { t } = useTranslation(); <span>{t("deleteModal.title")}</span>` plus per-locale `"errors.fileTooLarge": "... {{maxSizeMB}}."`; untranslated-but-present beats missing. Forbids fragment concatenation, JSX-in-strings, manual plurals (`_one`/`_other`), hardcoded `Intl` formats (02-agents.md:4589). Check command (02-agents.md:4605): `for f in src/frontend/src/locales/*.json; do grep -L '"my.new.key"' "$f"; done` (expect no output).

Query/mutation (02-agents.md:4614): hooks live in `controllers/API/queries/{domain}/` (`use-get-*.ts`, `use-post-*.ts`, `use-patch-*.ts`, `use-delete-*.ts`), `UseRequestProcessor` in `controllers/API/services/request-processor.ts`, Axios `api` in `controllers/API/api.tsx`, URLs in `controllers/API/helpers/constants.ts` with `getURL()`, types `useQueryFunctionType`/`useMutationFunctionType` in `types/api/index.ts` (02-agents.md:4645, 02-agents.md:4673, 02-agents.md:4756). Query keys are `[hookName]` or `[hookName, params]` (02-agents.md:5024, 02-agents.md:5276); some `use-get-*` names are actually mutations when triggered imperatively (02-agents.md:4833). Store side-effects happen inside the query/mutation fn, never the component (02-agents.md:4837). Anti-patterns: no direct `useQuery`/`useMutation`, no raw axios/`fetch`, no hardcoded `/api/v1/...` paths, no duplicate key strings, no component-side invalidation (02-agents.md:5073). Runtime: `enabled` gating (`enabled: isAuthenticated && (options?.enabled ?? true)`, `enabled: !!params.id ...`) (02-agents.md:5143); invalidation in hook `onSettled` (hook options BEFORE `...options`), components add only toasts/navigation (02-agents.md:5203); `mutate` default, `mutateAsync` only with `try/catch` for sequential flows (02-agents.md:5302); 401/403 auto-refresh + auto-logout after 3+ auth errors and 500 build-state clearing handled by `ApiInterceptor` (02-agents.md:5342); streaming via `performStreamingRequest()` (fetch+SSE, `onData`/`onDataBatch`/`onError`/`onNetworkError`, `AbortController` cancel) for build/chat only, Axios for the rest (02-agents.md:5391); query retry 5 / mutation retry 3 with `Math.min(1000 * 2 ** attemptIndex, 30000)` backoff, `retry: false` for non-idempotent creates/updates/deletes (02-agents.md:5449); polling hooks (e.g. `useGetMessagesPolling`) for build/message refresh.

## frontend-testing, ibm-a11y-*, and truncated sources
`frontend-testing` (02-agents.md:5527): Jest 30.x / ts-jest 29.x / RTL 16.x / user-event 14.x / jest-dom 6.x / jsdom + React 19 / TS 5.4 / Zustand 4 / Router 6 / React Query 5 / Axios 1. Config `src/frontend/jest.config.js`, setups `jest.setup.js` + `src/setupTests.ts`, alias `@/` → `src/`, match `src/**/__tests__/**/*.{test,spec}.{ts,tsx}` and `src/**/*.{test,spec}.{ts,tsx}`, `transform-import-meta.js` for `import.meta` (02-agents.md:5558). Commands `npm test`, `npm test -- path`, `--testPathPattern`, `test:watch`, `test:coverage` (02-agents.md:5567). Layout: `__tests__/` dir preferred, co-located file acceptable; `.test.tsx`/`.test.ts`, never `.spec.tsx` (02-agents.md:5589). Templates in `assets/` (`component-test.template.tsx`, `hook-test.template.ts`, `utility-test.template.ts`); references `async-testing.md`, `checklist.md`, `common-patterns.md`, `domain-components.md`, `mocking.md`, `workflow.md` (phases Discovery → Per-file → Directory verification → Cleanup).

`ibm-a11y-*` (02-agents.md:8478): `ibm-a11y-level1-audit` (scoped Level-1 audit + report), `ibm-a11y-pr-remediation` (collect changed files → map to surfaces → dual-engine scan → fix → re-scan), `ibm-a11y-route-scan` (Python scanner `scripts/a11y/a11y_scan.py`, output `results[].requestFailures/diagnostics/issues[].ruleId`, reports Markdown/HTML; reports only, hands fixes to the other two), `ibm-a11y-testing-guide` (how-to-test reference: POUR checklist, axe-vs-IBM gap table e.g. `element_tabbable_role_valid`, `aria_child_valid`, AG Grid/Radix gotchas, `RUN_A11Y=true RUN_A11Y_ASSERT=true` gate — both engines must report zero).

Truncated sources — bodies cut in the chunk; contents beyond the cut are not claimed here: `backend-code-review/SKILL.md` Template A/B tails (02-agents.md:155); `db-schema-rule.md` Base→Table→Create→Read→Update tail (02-agents.md:649); `component-refactoring/SKILL.md` execution loop tail (02-agents.md:1473); `complexity-patterns.md` `SORT_COMPA...` tail (02-agents.md:1965); `component-splitting.md` Pattern D onward (02-agents.md:2410); `hook-extraction.md` anti-patterns tail (02-agents.md:2852); `e2e-testing/SKILL.md` Don'ts tail (02-agents.md:3194); `code-quality.md` Zustand-snippet tail (02-agents.md:4274); `query-patterns.md` component-invalidation tail (02-agents.md:5125); `runtime-rules.md` polling tail (02-agents.md:5524); `domain-components.md` tail (02-agents.md:7809); `ibm-level1-criteria.md` tail (02-agents.md:8877); `ibm-a11y-testing-guide` best-practices tail (02-agents.md:9442).

**Covers:** `.agents/skills/backend-code-review/` (`SKILL.md`, `references/architecture-rule.md`, `references/db-schema-rule.md`, `references/repositories-rule.md`, `references/sqlalchemy-rule.md`); `.agents/skills/component-refactoring/` (`SKILL.md`, `references/complexity-patterns.md`, `references/component-splitting.md`, `references/hook-extraction.md`); `.agents/skills/e2e-testing/` (`SKILL.md`, `references/fixtures.md`, `references/helpers.md`, `references/selectors.md`); `.agents/skills/frontend-code-review/` (`SKILL.md`, `references/business-logic.md`, `references/code-quality.md`, `references/performance.md`); `.agents/skills/frontend-i18n/SKILL.md`; `.agents/skills/frontend-query-mutation/` (`SKILL.md`, `references/query-patterns.md`, `references/runtime-rules.md`); `.agents/skills/frontend-testing/` (`SKILL.md`, `assets/`, `references/async-testing.md`, `references/checklist.md`, `references/common-patterns.md`, `references/domain-components.md`, `references/mocking.md`, `references/workflow.md`); `.agents/skills/ibm-a11y-level1-audit/`, `.agents/skills/ibm-a11y-pr-remediation/`, `.agents/skills/ibm-a11y-route-scan/`, `.agents/skills/ibm-a11y-testing-guide/`
