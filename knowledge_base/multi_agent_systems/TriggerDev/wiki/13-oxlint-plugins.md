[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# oxlint-plugins
**In one sentence:** Custom oxlint/ESLint plugins that lint Remix async-redirect throws, Prisma `in`/`notIn` prepared-statement churn, run-ops DB residency leaks, and unversioned Zod imports.
## Key points
- Enforces `throw await helper()` or `return helper()` for five async redirect helpers so a pending `Promise` is never thrown instead of a `Response` (oxlint-plugins/no-thrown-unawaited-redirect.mjs:20).
- Auto-fixes `throw helper(...)` to `throw await helper(...)` only inside an async function, detected by walking ancestors for the nearest `ArrowFunctionExpression`/`FunctionDeclaration`/`FunctionExpression` (oxlint-plugins/no-thrown-unawaited-redirect.mjs:34).
- Flags unbounded Prisma `in:`/`notIn:` list filters under `where:`/`having:`/`cursor:` because each distinct list length mints a separate prepared statement and evicts the pooler cache (oxlint-plugins/prisma-in-filter.mjs:20).
- Accepts a list filter only when its arity is fixed — an inline array literal with no `SpreadElement`, or a `boundedIn()` call, unwrapping `TSAsExpression`/`TSSatisfiesExpression`/`TSNonNullExpression` (oxlint-plugins/prisma-in-filter.mjs:84).
- Adds a second rule for bare filter objects passed to where-building helpers (`targetFindManyArgs` plus `/(?:FindMany|FindFirst|FindUnique|Count|DeleteMany|UpdateMany)Args$/`) that the `where:`-keyed rule cannot see (oxlint-plugins/prisma-in-filter.mjs:53).
- Ports the `runOpsLegacyGuard.ts --check` DB-split fences to fast name-based lint: blocks the 16 run-graph delegates via `prisma`/`$replica`, and blocks assigning a control-plane client into five run-ops read-through slots (oxlint-plugins/runops-residency.mjs:11).
- Requires an explicit `zod/v4` import source and auto-fixes `"zod"` to `"zod/v4"` on `ImportDeclaration`, `ExportAllDeclaration`, and `ExportNamedDeclaration` (oxlint-plugins/zod-imports.mjs:18).
---
## No-thrown-unawaited-redirect (`trigger`)
Rule `no-thrown-unawaited-redirect` catches `throw someRedirectHelper(...)` where the helper is async and returns `Promise<Response>`; throwing un-awaited throws a pending `Promise`, so Remix renders the error boundary instead of redirecting (oxlint-plugins/no-thrown-unawaited-redirect.mjs:1).

Watched helpers (oxlint-plugins/no-thrown-unawaited-redirect.mjs:20):

| Helper | Returns |
|---|---|
| `redirectWithSuccessMessage` | `Promise<Response>` |
| `redirectWithErrorMessage` | `Promise<Response>` |
| `redirectBackWithErrorMessage` | `Promise<Response>` |
| `redirectBackWithSuccessMessage` | `Promise<Response>` |
| `redirectWithImpersonation` | `Promise<Response>` |

Verbatim scope (oxlint-plugins/no-thrown-unawaited-redirect.mjs:20):
```js
const ASYNC_REDIRECT_HELPERS = new Set([
  "redirectWithSuccessMessage",
  "redirectWithErrorMessage",
  "redirectBackWithErrorMessage",
  "redirectBackWithSuccessMessage",
  "redirectWithImpersonation",
]);
```

Behavior (oxlint-plugins/no-thrown-unawaited-redirect.mjs:65):
- `ThrowStatement(node)` reads `node.argument`; returns early when missing or `AwaitExpression` (`throw await helper()` is fine) (oxlint-plugins/no-thrown-unawaited-redirect.mjs:69).
- Only direct calls `throw helper(...)` are checked: `argument.type !== "CallExpression"` or `callee.type !== "Identifier"` returns early (oxlint-plugins/no-thrown-unawaited-redirect.mjs:74).
- Plain synchronous `redirect(...)` from `remix-typedjson` returns `Response` directly and is intentionally not flagged (oxlint-plugins/no-thrown-unawaited-redirect.mjs:13).
- `isInsideAsyncFunction(node, sourceCode)` walks `sourceCode.getAncestors(node)` for the nearest member of `FUNCTION_TYPES` (`ArrowFunctionExpression`, `FunctionDeclaration`, `FunctionExpression`) and returns its `async` flag (oxlint-plugins/no-thrown-unawaited-redirect.mjs:34).
- `canAutofix` gates the fixer `fixer.insertTextBefore(argument, "await ")`; outside an async function the report has no fix (oxlint-plugins/no-thrown-unawaited-redirect.mjs:83).
- Rule `meta` is `type: "problem"`, `fixable: "code"`, `messages.unawaited` with `data: { name: callee.name }`, registered under plugin `meta: { name: "trigger" }` as `"no-thrown-unawaited-redirect"` (oxlint-plugins/no-thrown-unawaited-redirect.mjs:51).

## Prisma in-filter (`trigger-prisma`)
Plugin flags `in:`/`notIn:` list filters because Prisma expands them to one bind parameter per element, so list length tracks data volume and each distinct length is a separate prepared statement (oxlint-plugins/prisma-in-filter.mjs:1).

Scope constants (oxlint-plugins/prisma-in-filter.mjs:20):
```js
const FILTER_ROOTS = new Set(["where", "having", "cursor"]);
const LIST_FILTERS = new Set(["in", "notIn"]);
const BOUNDING_HELPER = "boundedIn";
```

| Set | Members | Role |
|---|---|---|
| `FILTER_ROOTS` (oxlint-plugins/prisma-in-filter.mjs:20) | `where`, `having`, `cursor` | Subtrees that hold predicates; only these are descended |
| `VALUE_POSITION` (oxlint-plugins/prisma-in-filter.mjs:26) | `data`, `create`, `update`, `set`, `equals`, `connect`, `connectOrCreate`, `select`, `include`, `_count` | Stored/compared verbatim; never descended, even inside `where` |
| `LIST_FILTERS` (oxlint-plugins/prisma-in-filter.mjs:45) | `in`, `notIn` | Only these expand per element; `hasSome`/`hasEvery` compile to `&& $1` / `@> $1` and are excluded |
| `FILTER_ARG_HELPERS` (oxlint-plugins/prisma-in-filter.mjs:53) | `targetFindManyArgs` | Helpers whose first argument is a bare `where` clause |

Verbatim helper detection (oxlint-plugins/prisma-in-filter.mjs:56):
```js
const FILTER_ARG_HELPER_PATTERN =
  /(?:FindMany|FindFirst|FindUnique|Count|DeleteMany|UpdateMany)Args$/;
```
`isFilterArgHelper(callee)` accepts an `Identifier` or non-computed `MemberExpression` property name matching the set or pattern (oxlint-plugins/prisma-in-filter.mjs:59).

Bounding rule `isBounded(node)` (oxlint-plugins/prisma-in-filter.mjs:84):
- Unwraps `TSAsExpression` / `TSSatisfiesExpression` / `TSNonNullExpression`, so `boundedIn(ids) as string[]` still counts (oxlint-plugins/prisma-in-filter.mjs:84).
- `ArrayExpression` counts only when every element is not a `SpreadElement`; `[...new Set(ids)]` has runtime length and is not bounded (oxlint-plugins/prisma-in-filter.mjs:96).
- `CallExpression` counts when callee is `Identifier` named `boundedIn` or non-computed `MemberExpression` with property `boundedIn` (oxlint-plugins/prisma-in-filter.mjs:101).

Walker `reportListFilters(node, context, depth, messageId = "listFilter", extra = {})` (oxlint-plugins/prisma-in-filter.mjs:132):
- Bails when `depth > 12` (oxlint-plugins/prisma-in-filter.mjs:133).
- Descends through `TSAsExpression`/`TSSatisfiesExpression`/`TSNonNullExpression`, `ConditionalExpression` (`cond ? { … } : {}`), `LogicalExpression` (`cond && { … }`), `ArrayExpression`, `SpreadElement`, and `CallExpression` arguments, plus spreads `...(cond ? { … } : {})` inside `ObjectExpression` (oxlint-plugins/prisma-in-filter.mjs:134).
- Skips `VALUE_POSITION` keys, reports non-`isBounded` `in`/`notIn` via `context.report({ node: property, messageId, data: { filter: name, ...extra } })`, and descends through unreadable/computed keys as predicate territory (oxlint-plugins/prisma-in-filter.mjs:176).

Rules (oxlint-plugins/prisma-in-filter.mjs:194):
- `no-unbounded-list-filter` visits `Property(node)`, keys off `FILTER_ROOTS` via `propertyKeyName(node)`, and calls `reportListFilters(node.value, context, 0)` (oxlint-plugins/prisma-in-filter.mjs:194).
- `no-unbounded-list-filter-in-args-helper` visits `CallExpression(node)`, requires `isFilterArgHelper(node.callee)` and a first argument of type `ObjectExpression`, then calls `reportListFilters(first, context, 0, "listFilter", { helper })` (oxlint-plugins/prisma-in-filter.mjs:219).
- Plugin `meta: { name: "trigger-prisma" }` registers both rules (oxlint-plugins/prisma-in-filter.mjs:250).

## Run-ops residency (`trigger-runops`)
Name-based ports of `apps/webapp/scripts/runOpsLegacyGuard.ts` (`--check` in CI), scoped to `apps/webapp/app` via `.oxlintrc.json` overrides (oxlint-plugins/runops-residency.mjs:1).

Verbatim delegate list (oxlint-plugins/runops-residency.mjs:11):
```js
const RUN_GRAPH_DELEGATES = new Set([
  "taskRun",
  "taskRunExecutionSnapshot",
  "taskRunCheckpoint",
  "waitpoint",
  "taskRunWaitpoint",
  "waitpointRunConnection",
  "completedWaitpoint",
  "waitpointTag",
  "taskRunTag",
  "taskRunDependency",
  "taskRunAttempt",
  "batchTaskRun",
  "batchTaskRunItem",
  "batchTaskRunError",
  "checkpoint",
  "checkpointRestoreEvent",
]);
```

| Constant | Value | Source note |
|---|---|---|
| `CONTROL_PLANE_GLOBALS` (oxlint-plugins/runops-residency.mjs:31) | `prisma`, `$replica` | Global control-plane client exports from `~/db.server` |
| `RUN_OPS_READTHROUGH_SLOTS` (oxlint-plugins/runops-residency.mjs:36) | `newClient`, `newReplica`, `runOpsNew`, `legacyReplica`, `runOpsLegacyReplica` | Must carry a run-ops client; `controlPlaneReplica` intentionally absent |
| `CONTROL_PLANE_CLIENT_IDENTIFIERS` (oxlint-plugins/runops-residency.mjs:43) | `$replica`, `prisma` | Recognized control-plane value identifiers |
| `CONTROL_PLANE_THIS_FIELDS` (oxlint-plugins/runops-residency.mjs:43) | `_replica`, `_prisma` | Recognized `this._replica` / `this._prisma` fields |

Helpers (oxlint-plugins/runops-residency.mjs:47):
- `unwrap(node)` strips only type-only wrappers `TSAsExpression` / `TSSatisfiesExpression` / `TSNonNullExpression` (parentheses are not nodes in oxlint ESTree) (oxlint-plugins/runops-residency.mjs:47).
- `valueIsControlPlaneClient(node)` returns true for an `Identifier` in `CONTROL_PLANE_CLIENT_IDENTIFIERS` or `this.<field>` with non-computed `MemberExpression` on `ThisExpression` in `CONTROL_PLANE_THIS_FIELDS` (oxlint-plugins/runops-residency.mjs:60).
- `propertyKeyName(property)` reads non-computed `Identifier` keys and string `Literal` keys (oxlint-plugins/runops-residency.mjs:75).

Rules (oxlint-plugins/runops-residency.mjs:84):
- `no-control-plane-run-graph-access` visits `MemberExpression(node)`; requires non-computed `Identifier` property in `RUN_GRAPH_DELEGATES` and object `Identifier` in `CONTROL_PLANE_GLOBALS` (e.g. `prisma.taskRun`); reports `leak` with `data: { delegate, client }` (oxlint-plugins/runops-residency.mjs:84).
- `no-control-plane-in-runops-slot` visits `Property(node)`; requires slot in `RUN_OPS_READTHROUGH_SLOTS`, skips shorthand `{ legacyReplica }`, requires `valueIsControlPlaneClient(node.value)`; reports `misroute` with `data: { slot, client }` on `node.value` (oxlint-plugins/runops-residency.mjs:115).
- Plugin uses distinct `meta: { name: "trigger-runops" }` because oxlint keys plugins by `meta.name` and reusing `"trigger"` would clobber the redirect rule (oxlint-plugins/runops-residency.mjs:149).

## Zod imports (`trigger-zod`)
Rule `require-versioned-import` requires an explicit Zod major-version import in packages supporting Zod 3 and 4 (oxlint-plugins/zod-imports.mjs:2).

Verbatim check (oxlint-plugins/zod-imports.mjs:18):
```js
function checkSource(node) {
  if (node.source?.value !== "zod") return;
  context.report({
    node: node.source,
    messageId: "unversioned",
    fix: (fixer) => fixer.replaceText(node.source, '"zod/v4"'),
  });
}
```
- Single `checkSource(node)` handler is wired to `ImportDeclaration`, `ExportAllDeclaration`, and `ExportNamedDeclaration` (oxlint-plugins/zod-imports.mjs:28).
- Rule `meta` is `type: "problem"`, `fixable: "code"`, message `unversioned: 'Import Zod 4 from "zod/v4" rather than "zod"...'` (oxlint-plugins/zod-imports.mjs:3).
- Plugin `meta: { name: "trigger-zod" }` registers `"require-versioned-import"` (oxlint-plugins/zod-imports.mjs:37).

**Covers:** `oxlint-plugins/no-thrown-unawaited-redirect.mjs`, `oxlint-plugins/prisma-in-filter.mjs`, `oxlint-plugins/runops-residency.mjs`, `oxlint-plugins/zod-imports.mjs`
