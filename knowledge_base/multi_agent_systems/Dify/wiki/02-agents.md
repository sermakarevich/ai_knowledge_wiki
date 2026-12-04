[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .agents
**In one sentence:** `.agents/` is agent scaffolding that provides review, testing, and component-authoring skills with topic routing to bundled rule packs for backend, frontend, and E2E work.
## Key points
- `.agents/` contains 5 skills across 25 source files: `backend-code-review`, `e2e-cucumber-playwright`, `frontend-code-review`, `frontend-testing`, and `how-to-write-component` (`.agents/skills/backend-code-review/SKILL.md:2`, `.agents/skills/e2e-cucumber-playwright/SKILL.md:2`, `.agents/skills/frontend-code-review/SKILL.md:2`, `.agents/skills/frontend-testing/SKILL.md:2`, `.agents/skills/how-to-write-component/SKILL.md:2`).
- `backend-code-review` reviews only backend code under `api/`, supporting pending-change, file-focused, and pasted-diff reviews, and refuses implementation-only, frontend, or non-`api/` work (`.agents/skills/backend-code-review/SKILL.md:3`).
- `backend-code-review` routes by diff to four packs — `db-schema-rule.md`, `architecture-rule.md`, `repositories-rule.md`, `sqlalchemy-rule.md` — and falls back to direct correctness/security review when no pack applies (`.agents/skills/backend-code-review/SKILL.md:27-34`).
- `e2e-cucumber-playwright` owns only Cucumber/Playwright tests under `e2e/` (feature files, step definitions, support code, tags, locators, assertions) and defers suite architecture to `e2e/AGENTS.md` (`.agents/skills/e2e-cucumber-playwright/SKILL.md:3-9`).
- `frontend-code-review` reviews only frontend code under `web/` or `packages/dify-ui/` and routes by diff to eight packs (accessibility, dify-ui, component-architecture, data-query, testing, performance, dify-invariants, code-quality) (`.agents/skills/frontend-code-review/SKILL.md:3-11`).
- `frontend-testing` adds no parallel policy and defers entirely to the owning package's testing policy: `web/docs/test.md` for `web/` and `packages/dify-ui/docs/testing.md` for Dify UI (`.agents/skills/frontend-testing/SKILL.md:7-9`).
- `how-to-write-component` is an implementation router (not for review-only or test-only work) that sends ownership, state, data, interaction, and runtime questions to `references/ownership.md`, `state.md`, `data.md`, `interactions.md`, and `runtime.md` respectively (`.agents/skills/how-to-write-component/SKILL.md:3-13`).

---
## Skills inventory
All five skills declare `name:` frontmatter and a scoped `description:` trigger (`.agents/skills/backend-code-review/SKILL.md:2-3`, `.agents/skills/e2e-cucumber-playwright/SKILL.md:2-3`, `.agents/skills/frontend-code-review/SKILL.md:2-3`, `.agents/skills/frontend-testing/SKILL.md:2-3`, `.agents/skills/how-to-write-component/SKILL.md:2-3`):

| Skill | Directory | Scope |
|---|---|---|
| `backend-code-review` | `.agents/skills/backend-code-review/` | Reviews under `api/` only |
| `e2e-cucumber-playwright` | `.agents/skills/e2e-cucumber-playwright/` | Tests under `e2e/` only |
| `frontend-code-review` | `.agents/skills/frontend-code-review/` | Reviews under `web/`, `packages/dify-ui/` |
| `frontend-testing` | `.agents/skills/frontend-testing/` | Vitest/RTL tests under `web/`, `packages/dify-ui/` |
| `how-to-write-component` | `.agents/skills/how-to-write-component/` | React/TypeScript component implementation decisions |

Verbatim trigger lines:

```md
name: backend-code-review
description: Use only when the user explicitly requests a review or audit of backend code under `api/`. Supports pending-change, file-focused, and pasted-diff reviews. Do not use for implementation-only requests, diagnosis without review intent, frontend code, or backend code outside `api/`.
```
(`.agents/skills/backend-code-review/SKILL.md:2-3`)

```md
name: e2e-cucumber-playwright
description: Use when writing, changing, or reviewing Cucumber and Playwright tests under `e2e/`, including feature files, step definitions, support code, scenario tags, locators, and assertions. Do not use for Vitest, React Testing Library, backend tests, or generic browser automation outside the E2E suite.
```
(`.agents/skills/e2e-cucumber-playwright/SKILL.md:2-3`)

```md
name: frontend-code-review
description: Use only when the user explicitly requests a review or audit of frontend code under `web/` or `packages/dify-ui/`. Supports pending-change, file-focused, and pasted-diff reviews. Do not use for implementation-only requests, diagnosis without review intent, or backend-only code.
```
(`.agents/skills/frontend-code-review/SKILL.md:2-3`)

```md
name: frontend-testing
description: Use when writing or changing Vitest or React Testing Library tests under `web/` or `packages/dify-ui/`, or when the user explicitly requests frontend test strategy, including evaluation of an existing strategy. Do not use for frontend code-review-only requests, general testability discussion, Python tests, or Cucumber/Playwright E2E.
```
(`.agents/skills/frontend-testing/SKILL.md:2-3`)

```md
name: how-to-write-component
description: Use when implementing or refactoring React/TypeScript components and the task requires decisions about component ownership, feature boundaries, state, data flow, effects, or interaction ownership. Do not use for review-only requests, test-only work, copy-only edits, or styling-only changes.
```
(`.agents/skills/how-to-write-component/SKILL.md:2-3`)

## backend-code-review
Evidence-first workflow: establish scope and inspect diff/files, read changed lines plus behavior owner/tests/contracts, trace callers/persistence/auth/schemas/I-O only when correctness-deciding, and report only findings tied to observable failure, violated contract, security boundary, data-integrity risk, or demonstrated maintenance problem (`.agents/skills/backend-code-review/SKILL.md:7-13`).

Topic routing — read only matched packs (`.agents/skills/backend-code-review/SKILL.md:17-24`):

| Diff touches | Pack |
|---|---|
| Models or migrations | `references/db-schema-rule.md` |
| Controller, service, core/domain, library, or model dependency direction | `references/architecture-rule.md` |
| Table access outside an established repository boundary | `references/repositories-rule.md` |
| SQLAlchemy sessions, queries, transactions, CRUD, concurrency, raw SQL | `references/sqlalchemy-rule.md` |

Severity and output contract (`.agents/skills/backend-code-review/SKILL.md:28-33`):

| Level | Meaning |
|---|---|
| **P0** | security or privacy exposure, data loss, or a production-wide outage |
| **P1** | user-visible regression, broken authorization or tenant isolation, invalid public contract, or failed primary workflow |
| **P2** | concrete correctness, performance, maintainability, or test defect likely to cause incorrect behavior |
| **P3** | minor actionable cleanup; omit unless the user requested a thorough audit |

Lead with findings ordered by severity with tight file/line reference, failing contract/reproduction path, impact, and concrete fix direction; with no findings say `No issues found.` plus material verification gaps, and never add praise sections, speculative risks, or unsolicited fix offers (`.agents/skills/backend-code-review/SKILL.md:33`).

### architecture-rule
The API agent guide `api/AGENTS.md` owns package boundaries; `api/core/` is migration-only and new files or extracted implementations there must not be proposed (`.agents/skills/backend-code-review/references/architecture-rule.md:3`).

Controllers own request parsing, service calls, and response serialization; business decisions are traced to their service/domain owner, and controller policy duplicating or bypassing that owner is flagged (`.agents/skills/backend-code-review/references/architecture-rule.md:7`). Transport may depend on services/domain contracts, but domain code must not import controller or request context — pass validated actor, tenant, and resource data explicitly (`.agents/skills/backend-code-review/references/architecture-rule.md:11`). `api/libs/` must not own product policy or orchestration; only reusable infrastructure stays in `libs/` (`.agents/skills/backend-code-review/references/architecture-rule.md:15`).

### db-schema-rule
Scope covers model/base inheritance, schema boundaries in model properties, tenant-aware schema design, index redundancy, dialect portability in models, and cross-database migration compatibility; session lifecycle, transactions, and query execution belong to `sqlalchemy-rule.md` (`.agents/skills/backend-code-review/references/db-schema-rule.md:3-5`).

| Rule | Claim |
|---|---|
| No queries in `@property` | A model `@property` must not open sessions or query other tables (N+1/coupling risk); keep properties pure and move cross-table fetch to service/repository with explicit join/preload/bulk reads (`.agents/skills/backend-code-review/references/db-schema-rule.md:8-14`) |
| Prefer `tenant_id` | Tenant-owned entities should include `tenant_id` with tenant-dimensioned unique/index constraints and tenant-aware service/repository contracts, unless explicitly documented global metadata (`.agents/skills/backend-code-review/references/db-schema-rule.md:40-46`) |
| No redundant indexes | Check leftmost-prefix redundancy (e.g. `(a,b)` covered by `(a,b,c)`) in both `__table_args__` and migration DDL before adding an index (`.agents/skills/backend-code-review/references/db-schema-rule.md:70-74`) |
| Dialect portability | Avoid PostgreSQL-only constructs in business models; encapsulate in `models.types` (e.g. `AdjustedJSON`, `LongText`, `BinaryData`) with PostgreSQL and MySQL implementations (`.agents/skills/backend-code-review/references/db-schema-rule.md:93-98`) |
| Migration guards | Migrations under `api/migrations/versions/` must branch on `conn.dialect.name == "postgresql"` for dialect-sensitive DDL/defaults and prefer `models.types` wrappers (`.agents/skills/backend-code-review/references/db-schema-rule.md:122-127`) |

Verbatim bad/good pair for properties (`.agents/skills/backend-code-review/references/db-schema-rule.md:17-30`):

```python
# Bad: queries another table inside @property
@property
def app_name(self) -> str:
    with Session(db.engine, expire_on_commit=False) as session:
        app = session.execute(select(App).where(App.id == self.app_id)).scalar_one()
        return app.name

# Good: pure local property; service layer batch-fetches related rows
@property
def display_title(self) -> str:
    return self.name or "Untitled"
```

### repositories-rule
Scope covers when to reuse existing repository abstractions, when to introduce new ones, and dependency direction between service/core and infrastructure; session/query specifics and schema design are out of scope (`.agents/skills/backend-code-review/references/repositories-rule.md:3-5`).

If a table already has a repository under `api/repositories`, `api/core/repositories`, or `api/extensions/*/repositories/`, all reads/writes/queries must go through it (extend it rather than bypassing with ad-hoc SQLAlchemy); introduce a new repository only when complexity justifies it — large/high-volume tables, repeated complex queries, or likely storage-strategy variation (`.agents/skills/backend-code-review/references/repositories-rule.md:9-14`). New abstractions go outside migration-only `api/core/`, with services/domain depending on abstractions and infrastructure providing implementations (`.agents/skills/backend-code-review/references/repositories-rule.md:14`).

### sqlalchemy-rule
Scope covers session/transaction lifecycle, query construction, tenant scoping, raw-SQL boundaries, and write-path concurrency; schema/migration design belongs to `db-schema-rule.md` (`.agents/skills/backend-code-review/references/sqlalchemy-rule.md:3-5`).

| Rule | Claim |
|---|---|
| Explicit transactions | Bound write paths with explicit `session.commit()` or `session.begin()`; keep windows short with no network I/O or heavy work inside (`.agents/skills/backend-code-review/references/sqlalchemy-rule.md:9-14`) |
| `tenant_id` scoping | Scope reads/writes on shared tables by `tenant_id` and propagate tenant context through service/repository interfaces (`.agents/skills/backend-code-review/references/sqlalchemy-rule.md:42-44`) |
| Expressions over raw SQL | Rewrite straightforward raw SQL into `select/update/delete` expressions; keep raw SQL only for clear technical constraints (`.agents/skills/backend-code-review/references/sqlalchemy-rule.md:61-63`) |
| Concurrency safeguards | Choose optimistic locking (low contention + `version` guard, `rowcount == 0` means conflict), Redis distributed lock (multi-step/cross-worker sections), or `SELECT ... FOR UPDATE` (high contention, short transactions), always scoped by `tenant_id` with rowcount verification (`.agents/skills/backend-code-review/references/sqlalchemy-rule.md:82-89`) |

## e2e-cucumber-playwright
`e2e/AGENTS.md` owns suite architecture, lifecycle, commands, tags, generated-client boundaries, fixtures, and cleanup; the nearest feature-scoped `AGENTS.md` is read when present, and this skill adds no parallel package policy (`.agents/skills/e2e-cucumber-playwright/SKILL.md:7`). Cucumber owns scenario/hook execution and reporting while Playwright provides browser automation (contexts, pages, locators, actions, assertions, request, tracing); their timeout domains stay separate and importing `@playwright/test` does not apply Playwright Test runner/fixtures/retries config (`.agents/skills/e2e-cucumber-playwright/SKILL.md:9`).

Topic routing — read only the required reference (`.agents/skills/e2e-cucumber-playwright/SKILL.md:13-16`):

| Change | Reference |
|---|---|
| Locator, assertion, isolation, waiting | `references/playwright-best-practices.md` |
| Scenario wording, step granularity, expressions, World state, hook visibility, tag design | `references/cucumber-best-practices.md` |

Workflow: cover only critical cross-boundary user journeys that cheaper owner-level tests do not prove; start from real product defaults/actor roles; reuse existing steps when wording and behavior match; keep browser actions/assertions at the public user boundary with setup/seed/polling/cleanup at package owners; run the narrowest tagged scenario first (`.agents/skills/e2e-cucumber-playwright/SKILL.md:20-25`).

Agent descriptor `.agents/skills/e2e-cucumber-playwright/agents/openai.yaml` (5 lines) exposes (`.agents/skills/e2e-cucumber-playwright/agents/openai.yaml:1-4`):

```yaml
interface:
  display_name: "E2E Cucumber + Playwright"
  short_description: "Write and review Dify E2E scenarios."
  default_prompt: "Use $e2e-cucumber-playwright to write or review a Dify E2E scenario under e2e/."
```

### cucumber-best-practices
Treat scenarios as declarative executable specifications (what the user does and what happens), avoiding selector/DOM/component wording unless the interaction mechanism itself is under test (`.agents/skills/e2e-cucumber-playwright/references/cucumber-best-practices.md:15-24`). Keep one scenario to one business rule/outcome with `Given`/`When`/`Then`, short `Background` only for shared reader context, and `Rule` for multiple examples of one rule (`.agents/skills/e2e-cucumber-playwright/references/cucumber-best-practices.md:28-32`). Reuse steps only when action, outcome, wording, and domain parameter truly match; step definitions share one global matching namespace, so organize by domain capability and avoid overlapping expressions (`.agents/skills/e2e-cucumber-playwright/references/cucumber-best-practices.md:36-53`). Prefer Cucumber Expressions (`{string}`, `{int}`, `{float}`, single-token `{word}`) over regex, reserving regex for bounded natural-language alternatives like `/(Web app|Backend service API)/` (`.agents/skills/e2e-cucumber-playwright/references/cucumber-best-practices.md:57-68`). Step definitions stay thin glue with per-scenario state in a new-per-scenario World (typed `async function (this: DifyWorld, ...)`), and hooks stay invisible (browser lifecycle, cleanup, diagnostics) (`.agents/skills/e2e-cucumber-playwright/references/cucumber-best-practices.md:72-76`). Tags communicate only stable grouping/selection/fixture/hook intent owned by a runner, seed profile, or hook (`.agents/skills/e2e-cucumber-playwright/references/cucumber-best-practices.md:80`).

### playwright-best-practices
Keep scenarios isolated in clean browser contexts with per-scenario fixtures, never depending on another scenario's run or on module globals (`.agents/skills/e2e-cucumber-playwright/references/playwright-best-practices.md:15-23`). Select locators by user contract (role+accessible name for interactive controls, label/placeholder for forms, visible text for content, intentional test id otherwise); avoid raw CSS/XPath and treat `.first()/.last()/.nth()` as a review signal (`.agents/skills/e2e-cucumber-playwright/references/playwright-best-practices.md:27-38`). Prefer web-first retrying assertions (`toHaveURL`, `toBeVisible`, `toBeHidden`, `toBeEnabled`, `toHaveText`) over `isVisible()`-then-assert or custom polling/`waitForTimeout`; use `expect.poll` for non-DOM truth (API state, eventual consistency) and keep Cucumber, Playwright-action, and Playwright-assertion timeouts as separate budgets (`.agents/skills/e2e-cucumber-playwright/references/playwright-best-practices.md:42-62`). Let locator actions wait for actionability without stacked waits or `force: true`; register one-shot event waits (popup, download, request/response) before triggering the action (`.agents/skills/e2e-cucumber-playwright/references/playwright-best-practices.md:66-78`). Configure traces/screenshots/snapshots/logs in Cucumber hooks via `browserContext.tracing`, not via Playwright Test `trace: 'on-first-retry'`/projects/workers/fixtures/reporters/retries (`.agents/skills/e2e-cucumber-playwright/references/playwright-best-practices.md:82`).

## frontend-code-review
Evidence-first: establish scope from files/diff, read changed lines plus behavior owner and nearest scoped `AGENTS.md`, trace public consumers/generated contracts/primitive APIs/runtime config only when correctness-deciding, and treat explicit team conventions as contracts without inventing user impact (`.agents/skills/frontend-code-review/SKILL.md:7-11`).

Rule routing — read only matched packs (`.agents/skills/frontend-code-review/SKILL.md:15-24`):

| Diff touches | Pack |
|---|---|
| DOM semantics, focus, keyboard, forms, disabled, visible interaction | `references/accessibility-ui.md` |
| Dify UI imports, Base UI wrappers, overlays, tokens, primitive contracts | `references/dify-ui.md` |
| Component ownership, props, state, Effects, navigation, module boundaries | `references/component-architecture.md` |
| Generated clients, Query, mutations, auth, SSR, URL state, persistence | `references/data-query-contracts.md` |
| Test files / missing-regression-test | `references/testing.md` |
| Bundle, waterfall, rendering, subscription cost with evidence | `references/performance.md` |
| Stable Dify runtime invariants in named paths | `references/dify-invariants.md` |
| General TypeScript/styling quality not owned above | `references/code-quality.md` |

Read `packages/dify-ui/README.md`, `packages/dify-ui/AGENTS.md`, `packages/dify-ui/docs/overlays.md`, or `web/docs/test.md` only when the reviewed code falls under that contract (`.agents/skills/frontend-code-review/SKILL.md:26`). Severity mirrors backend with frontend additions: P0 adds production crash/inaccessible critical workflow; P1 adds hydration failure/broken primary interaction (`.agents/skills/frontend-code-review/SKILL.md:30-33`).

### accessibility-ui
Accessibility findings are correctness bugs: broken keyboard access, missing accessible names, focus loss, and unreachable popup content (`.agents/skills/frontend-code-review/references/accessibility-ui.md:3`). Flags clickable `div`/`span`, router navigation that should be `Link`/`<a>`, icon-only controls without accessible names, decorative icons missing `aria-hidden="true"`, images without `alt`, and skipped heading levels, preferring semantic HTML before ARIA (`.agents/skills/frontend-code-review/references/accessibility-ui.md:16-24`). Keyboard/focus flags missing `focus-visible` treatment, `outline-none` without equivalent ring, custom elements without keyboard handling, and focus trapped/lost/misdirected after overlay close (`.agents/skills/frontend-code-review/references/accessibility-ui.md:47-56`). Form flags include unlabeled controls, missing stable `name`, wrong `type`/`inputMode`/`autoComplete`/`spellCheck`, non-submit buttons missing `type="button"`, unassociated errors, `onPaste` blocking, placeholder-as-label, and wrong autocomplete triggering password managers (`.agents/skills/frontend-code-review/references/accessibility-ui.md:60-72`). Overlay rule: Popover for explanatory/rich help; Tooltip only as short visual label for an already-named trigger (`.agents/skills/frontend-code-review/references/accessibility-ui.md:98-104`). Layout chain for long content is container width constraints plus `min-w-0 flex-1 truncate` text region plus `shrink-0` adornments (`.agents/skills/frontend-code-review/references/accessibility-ui.md:117`).

### code-quality
Flags scope creep (repo-wide cleanup in targeted fixes, unrequired compat shims, premature shared abstractions, business components moved to generic shared locations) (`.agents/skills/frontend-code-review/references/code-quality.md:5-11`). TypeScript flags `any`/`Record<string, any>` where generated/domain types exist, re-declared API shapes, and weak route/query typing leaking `string | string[] | undefined` into components (`.agents/skills/frontend-code-review/references/code-quality.md:15-20`). Styling requires `cn(...)` for class composition (never string concatenation/template/array-join/custom combiners), incoming `className` last so call-sites override, Dify semantic tokens plus Tailwind v4 utilities over CSS modules/plain `.css`/magic values/`!` overrides, and barrel-import bans on `@langgenius/dify-ui` in favor of subpath exports (`.agents/skills/frontend-code-review/references/code-quality.md:28-50`). i18n flags hardcoded user-facing strings in `web/`, keys missing in any supported locale for the touched namespace, namespace drift, generic `Continue` labels, and failure-only error messages; `pnpm i18n:check --file <name>` must pass (`.agents/skills/frontend-code-review/references/code-quality.md:56-64`).

### component-architecture / data-query / dify-invariants / dify-ui / performance / testing
`component-architecture.md` routes vertical modules/entrypoints/props/state/effects/navigation to `how-to-write-component` Ownership, State, Runtime, and Interactions references without activating that skill's workflow (`.agents/skills/frontend-code-review/references/component-architecture.md:3-10`). `data-query-contracts.md` assigns generated-client/Query/mutation/imperative/SSR/auth/tenant rules to the `data.md` reference and URL/persistence to the `state.md` reference, enforcing `skipToken` for missing required input and same-key/client-consumer dehydration for Server Components (`.agents/skills/frontend-code-review/references/data-query-contracts.md:3-17`). `dify-invariants.md` keeps only stable cross-feature runtime invariants and flags workflow nodes under `web/app/components/workflow/nodes/[nodeName]/node.tsx` reading unavailable `workflowStore` hooks in RAG Pipe template rendering, preferring React Flow `useNodes`/`useEdges` (`.agents/skills/frontend-code-review/references/dify-invariants.md:5-18`). `dify-ui.md` is routing-only to `packages/dify-ui/AGENTS.md` plus per-area owners (`authoring.md`, `button/README.md`, `forms.md`, `overlays.md`, `styling.md`, `testing.md`) and reports only reproducible contract violations (`.agents/skills/frontend-code-review/references/dify-ui.md:3-20`). `performance.md` reviews performance only with realistic impact — flagging async waterfalls (prefer `Promise.all`), barrel/heavy eager imports (use direct imports and `next/dynamic`), SSR module-scope mutable state, and render loops — and `testing.md` requests tests only when risk justifies it while flagging state/DOM-structure/cosmetic assertions and contract-mismatched mocks (`.agents/skills/frontend-code-review/references/performance.md:3-24`, `.agents/skills/frontend-code-review/references/testing.md:5-20`).

## frontend-testing
Read the owning package's testing policy and follow its requirements including validation commands: `web/` follows `web/docs/test.md`, `packages/dify-ui/` follows `packages/dify-ui/docs/testing.md` (`.agents/skills/frontend-testing/SKILL.md:7-9`). Recommend deleting low-value tests as readily as adding missing behavior coverage, and report the contract verified plus material verification gaps (`.agents/skills/frontend-testing/SKILL.md:9`).

## how-to-write-component
Topic routing — read only required references (`.agents/skills/how-to-write-component/SKILL.md:9-14`):

| Decision | Reference |
|---|---|
| Moves, module boundaries, props, types, owner placement | `references/ownership.md` |
| Dify UI wrappers, primitive state styling | `packages/dify-ui/docs/authoring.md`, `packages/dify-ui/docs/styling.md` |
| Jotai, form drafts, route identity, URL state, persistence | `references/state.md` |
| Generated contracts, nullable API data, Query, mutations, SSR, auth, workspace | `references/data.md` |
| Hotkeys, focus, dialogs, menus, popovers, secondary surfaces | `references/interactions.md` (+ `state.md` when the surface owns a draft) |
| Effects, navigation, memoization, preloading, render cost | `references/runtime.md` |

Tailwind v4 canonical forms required: `w-105` not `w-[420px]`, `px-2.25` not `px-[9px]`, `bg-linear-to-b` not `bg-gradient-to-b`, `wrap-break-word` not `break-words`, `field-sizing-content` not `[field-sizing:content]` (`.agents/skills/how-to-write-component/SKILL.md:20-24`).

### data / interactions / ownership / runtime / state
`data.md` treats generated contracts as authoritative (`packages/contracts/generated/*`, `{ params, query?, body? }` input shape), uses generated options directly (`consoleQuery.xxx.queryOptions(...)`, `mutationOptions()`), branches missing required input with `skipToken`, forbids `useInvalid`/`useReset` and hand-written DTO mirrors, and isolates workspace state by identity with server-switch-plus-reload as a tenant boundary (`.agents/skills/how-to-write-component/references/data.md:6-28`). `interactions.md` keeps focus indicators, native button/link semantics, and widget/dialog/editor commands in their local primitive or owner, following `packages/dify-ui/docs/overlays.md` and `web/docs/hotkeys.md` (`.agents/skills/how-to-write-component/references/interactions.md:5-14`). `ownership.md` organizes by product workflow/route/behavior owner with imports only via explicit public entrypoints, places state/handlers in the lowest lifetime-matching owner, and reserves skeletons for page/section loading with spinners only for small inline busy indicators (`.agents/skills/how-to-write-component/references/ownership.md:5-32`). `runtime.md` keeps render pure (no `ref.current` read/write except null-guarded lazy init), restricts Effects to named external systems (browser API, subscription, timer, analytics, non-React widget, imperative DOM), uses `Link` for ordinary navigation and router APIs for command-flow side effects, and avoids `memo`/`useMemo`/`useCallback` without a demonstrated consumer or measurable cost (`.agents/skills/how-to-write-component/references/runtime.md:5-20`). `state.md` keeps dialog/menu/draft state local, uses feature-scoped Jotai for shared sources of truth, TanStack Query for server/cache state, `createLocalStorageState` modules for low-frequency preferences, and `useParams`/route-args/`nuqs` as URL identity owners with shareable filters/tabs/pagination/search in the URL (`.agents/skills/how-to-write-component/references/state.md:5-24`).

No truncated files were noted in this chunk.

**Covers:** `.agents/skills/backend-code-review/SKILL.md`, `.agents/skills/backend-code-review/references/architecture-rule.md`, `.agents/skills/backend-code-review/references/db-schema-rule.md`, `.agents/skills/backend-code-review/references/repositories-rule.md`, `.agents/skills/backend-code-review/references/sqlalchemy-rule.md`, `.agents/skills/e2e-cucumber-playwright/SKILL.md`, `.agents/skills/e2e-cucumber-playwright/agents/openai.yaml`, `.agents/skills/e2e-cucumber-playwright/references/cucumber-best-practices.md`, `.agents/skills/e2e-cucumber-playwright/references/playwright-best-practices.md`, `.agents/skills/frontend-code-review/SKILL.md`, `.agents/skills/frontend-code-review/references/accessibility-ui.md`, `.agents/skills/frontend-code-review/references/code-quality.md`, `.agents/skills/frontend-code-review/references/component-architecture.md`, `.agents/skills/frontend-code-review/references/data-query-contracts.md`, `.agents/skills/frontend-code-review/references/dify-invariants.md`, `.agents/skills/frontend-code-review/references/dify-ui.md`, `.agents/skills/frontend-code-review/references/performance.md`, `.agents/skills/frontend-code-review/references/testing.md`, `.agents/skills/frontend-testing/SKILL.md`, `.agents/skills/how-to-write-component/SKILL.md`, `.agents/skills/how-to-write-component/references/data.md`, `.agents/skills/how-to-write-component/references/interactions.md`, `.agents/skills/how-to-write-component/references/ownership.md`, `.agents/skills/how-to-write-component/references/runtime.md`, `.agents/skills/how-to-write-component/references/state.md`
