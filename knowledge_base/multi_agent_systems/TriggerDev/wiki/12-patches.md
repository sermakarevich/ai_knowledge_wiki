> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Patches
**In one sentence:** The `patches/` directory holds pnpm patches applied on install via `pnpm.patchedDependencies` in the root `package.json`, each a diff against a published package (`patches/README.md:675`).
## Key points
- `patches/` holds 13 source files applied via `pnpm.patchedDependencies` in the root `package.json`, each a diff against the published package (`patches/README.md:675`).
- The `@remix-run/router` patch memoizes static route-manifest work (`flattenRoutes` + `rankRouteBranches` per route-tree `WeakMap`, `decodePath` hoisting, `compilePath` regex cache, first-static-segment buckets) to cut per-request matching cost (`patches/README.md:688`).
- The `@ai-sdk/anthropic@3.0.125` patch changes the `"none"` tool-choice branch to `return { tools: anthropicTools2, toolChoice: { type: "none" }, toolWarnings, betas };` instead of dropping tools, preserving thinking blocks bound to the tool list (`patches/@ai-sdk__anthropic@3.0.125.patch:18`).
- The `@kubernetes/client-node@1.0.0` patch adds a `fieldSelector` parameter through `ListWatch` and `makeInformer`, serializes it into `queryParams.fieldSelector`, fixes `resourceVersion` tracking, and adds a `Watch.HEADERS_TIMEOUT_MS = 30000` headers abort timer (`patches/@kubernetes__client-node@1.0.0.patch:140`).
- The `@sentry/remix@9.46.0` patch replaces `params.request.clone()` with `params.request` and deletes the `clonedRequest.formData()` span-attribute block in `patchCallRouteAction` (`patches/@sentry__remix@9.46.0.patch:401`).
- The `@upstash/ratelimit` patch changes the token-bucket Lua guard from `if tokens == 0 then` to `if tokens < incrementBy then` in `dist/index.js` and `dist/index.mjs` (`patches/@upstash__ratelimit.patch:444`).
- The `@changesets/assemble-release-plan@5.2.4`, `@clickhouse/client-common@1.12.1`, `engine.io-parser@5.2.2`, `redlock@5.0.0-beta.2`, `antlr4ts@0.5.0-alpha.4`, `@window-splitter/state@1.1.3`, and `streamdown@2.5.0` patches are present but three are truncated in this chunk, so their full contents are not verifiable here (`patches/antlr4ts@0.5.0-alpha.4.patch:1058`).
---
## Patch mechanism
Applied via pnpm's patch workflow (`patches/README.md:675`):
> "This directory holds [pnpm patches](https://pnpm.io/cli/patch) applied on install via `pnpm.patchedDependencies` in the root `package.json`. Each `.patch` is a diff against the published package." (`patches/README.md:675`)

| Patch file | Target (from chunk) |
|---|---|
| `patches/@ai-sdk__anthropic@3.0.125.patch` | `dist/index.js`, `dist/index.mjs`, `dist/internal/index.js`, `dist/internal/index.mjs` (`patches/@ai-sdk__anthropic@3.0.125.patch:9`) |
| `patches/@changesets__assemble-release-plan@5.2.4.patch` | `dist/assemble-release-plan.cjs.dev.js`, `dist/assemble-release-plan.cjs.prod.js` (`patches/@changesets__assemble-release-plan@5.2.4.patch:66`) |
| `patches/@clickhouse__client-common@1.12.1.patch` | `dist/error/error.d.ts`, `dist/error/error.js` (`patches/@clickhouse__client-common@1.12.1.patch:97`) |
| `patches/@kubernetes__client-node@1.0.0.patch` | `dist/cache.js`, `dist/informer.d.ts`, `dist/informer.js`, `dist/watch.d.ts`, `dist/watch.js` (`patches/@kubernetes__client-node@1.0.0.patch:131`) |
| `patches/@remix-run__router@1.23.3.patch` | `dist/router.cjs.js` (`patches/@remix-run__router@1.23.3.patch:243`) |
| `patches/@sentry__remix@9.46.0.patch` | `build/cjs/vendor/instrumentation.js` (`patches/@sentry__remix@9.46.0.patch:392`) |
| `patches/@upstash__ratelimit.patch` | `dist/index.js`, `dist/index.mjs` (`patches/@upstash__ratelimit.patch:436`) |
| `patches/@window-splitter__state@1.1.3.patch` | `dist/commonjs/index.js`, `dist/esm/index.js` (`patches/@window-splitter__state@1.1.3.patch:466`) |
| `patches/antlr4ts@0.5.0-alpha.4.patch` | `ANTLRInputStream.js`, `BufferedTokenStream.js`, `CodePointBuffer.js`, `CodePointCharStream.js`, `atn/*.js` (`patches/antlr4ts@0.5.0-alpha.4.patch:819`) |
| `patches/engine.io-parser@5.2.2.patch` | `build/esm/index.d.ts` (`patches/engine.io-parser@5.2.2.patch:1064`) |
| `patches/redlock@5.0.0-beta.2.patch` | `CHANGELOG.md` (deleted), `package.json` (`patches/redlock@5.0.0-beta.2.patch:1081`) |
| `patches/streamdown@2.5.0.patch` | `dist/chunk-BO2N2NFS.js` (`patches/streamdown@2.5.0.patch:1101`) |

## Remix router route-matching memoization
README titles this `## @remix-run/router@1.23.2 — route-matching memoization` (`patches/README.md:682`) while the patch file in this chunk is `patches/@remix-run__router@1.23.3.patch` (`patches/@remix-run__router@1.23.3.patch:240`); both strings are reproduced as they appear. The file patches `dist/router.cjs.js` (`patches/README.md:684`).

Four changes to `matchRoutesImpl` / `compilePath`, all derived from work depending only on the static route manifest (`patches/README.md:688`):

1. Cache flattened + ranked branches per route-tree (`WeakMap` keyed by the `routes` ref); `flattenRoutes()` + `rankRouteBranches()` were recomputed on every `matchRoutes` call across ~436 webapp routes (`patches/README.md:691`).
2. Hoist `decodePath(pathname)` out of the branch-match loop (`patches/README.md:694`).
3. Memoize `compilePath` compiled regexes by `path|caseSensitive|end` (bounded `Map`, cap 2000) (`patches/README.md:696`).
4. Bucket ranked branches by first static path segment (`WeakMap` keyed by the branch array); branches indexed by lowercased leading segment plus an always-considered list for dynamic/splat/optional leading segments and root/pathless paths (`patches/README.md:698`).

Verbatim excerpts (`patches/@remix-run__router@1.23.3.patch:251`):

```js
// trigger.dev perf patch — memoize per-request route matching. See patches/README.md
let __branchCache = new WeakMap();
let __compileCache = new Map();
let __bucketCache = new WeakMap();
```

```js
function __firstStaticSegment(path) {
  if (!path || path === "/") return null;
  let start = path.charCodeAt(0) === 47 ? 1 : 0;
  let end = path.indexOf("/", start);
  let seg = end === -1 ? path.slice(start) : path.slice(start, end);
  if (seg === "") return null;
  if (seg.indexOf(":") !== -1 || seg.indexOf("*") !== -1 || seg.indexOf("(") !== -1 || seg.indexOf("?") !== -1) {
    return null;
  }
  return seg.toLowerCase();
}
```

```js
function compilePath(path, caseSensitive, end) {
  let __ck = path + "\0" + caseSensitive + "\0" + end;
  let __cc = __compileCache.get(__ck);
  if (__cc !== void 0) {
    return __cc;
  }
```

```js
  let __res = [matcher, params];
  // Bounded: route patterns are a static set; the cap guards any dynamic matchPath() use.
  if (__compileCache.size >= 2000) __compileCache.clear();
  __compileCache.set(__ck, __res);
  return __res;
```

Exact parameter names: `matchRoutes(routes, locationArg, basename)` and `matchRoutesImpl(routes, locationArg, basename, allowPartial)` (`patches/@remix-run__router@1.23.3.patch:296`); `compilePath(path, caseSensitive, end)` (`patches/@remix-run__router@1.23.3.patch:361`); `__firstStaticSegment(path)` and `__buildBuckets(branches)` (`patches/@remix-run__router@1.23.3.patch:267`).

Ordering guarantee: both bucket lists hold indexes into the already rank-sorted branch array and are walked in ascending-index order, so the first match equals the full scan's match; bucketing lowercases both sides and `caseSensitive: true` routes are still rejected by `matchPath` itself; unbucketable request leading segments fall back to the full scan (`patches/README.md:705`).

Reported measurements (same load, single instance, before vs after) (`patches/README.md:729`):

| metric | before | after |
|---|---|---|
| active CPU (self-time / window) | 28.3s | 18.5s (**−34%**) |
| route-matching self-time | 19.2s | 7.5s (**−61%**) |
| event-loop lag p99 | 322ms | 113ms (**−65%**) |
| idle headroom | 26% | 52% |

Profiling context: ~68% of webapp CPU in `matchRoutes` under 100 concurrent tag feeds (~425 req/s), not a dev artifact (`NODE_ENV=production` profile identical at 67.9% vs 68.3%) (`patches/README.md:719`). Later bucketing work took route-matching self-time from 3.6s to 1.3s (**−64%**) over 90s at ~300 req/s on engine-facing worker-action routes (`patches/README.md:741`). Equivalence verified over 20,050 pathnames and pinned by `apps/webapp/test/routeMatchingPatch.test.ts` (`patches/README.md:712`). Upstream: only partially fixed in React Router v7 (PR #14967 caches branches via `precomputedBranches`; `compilePath` cache never added upstream); fuller PR #14866 closed with maintainer endorsing patch-package until the Remix 3 route-pattern rewrite; drop the patch on RR7+/Remix 3 and re-profile (`patches/README.md:747`). Targets the CJS build `dist/router.cjs.js` loaded by the webapp server at runtime (`patches/README.md:790`).

## AI SDK Anthropic `tool_choice: none`
File: `patches/@ai-sdk__anthropic@3.0.125.patch`, patching `dist/index.*` and `dist/internal/index.*` (`patches/README.md:803`). The provider maps `toolChoice: "none"` to sending no tools at all, but the Messages API accepts `tool_choice: {"type": "none"}` with tools declared, and models with preserved thinking (Claude Sonnet 5.5, Opus 5.5, Fable 5.1) need that since thinking blocks are bound to the tool list they were produced with (`patches/README.md:805`).

Verbatim change applied in all four built files (`patches/@ai-sdk__anthropic@3.0.125.patch:18`):

```js
// before
return { tools: void 0, toolChoice: void 0, toolWarnings, betas };
// after
return { tools: anthropicTools2, toolChoice: { type: "none" }, toolWarnings, betas };
```

Dashboard agent wake turns rely on it; `@ai-sdk/amazon-bedrock/anthropic` reuses this model so Bedrock gets the same behavior; `internal-packages/dashboard-agent/src/provider-wire.test.ts` fails if the patch is lost; drop once the provider sends `none` upstream (`patches/README.md:809`).

## Kubernetes client extensions
`ListWatch` constructor gains `fieldSelector` (`patches/@kubernetes__client-node@1.0.0.patch:140`):

```js
constructor(path, watch, listFn, autoStart = true, labelSelector, fieldSelector) {
    this.labelSelector = labelSelector;
    this.fieldSelector = fieldSelector;
```

Serialized into watch query params (`patches/@kubernetes__client-node@1.0.0.patch:153`):

```js
if (this.fieldSelector !== undefined) {
    queryParams.fieldSelector = ObjectSerializer.serialize(this.fieldSelector, 'string');
}
```

`makeInformer` signature becomes `makeInformer(kubeconfig, path, listPromiseFn, labelSelector, fieldSelector)` and forwards `fieldSelector` to `ListWatch` (`patches/@kubernetes__client-node@1.0.0.patch:178`). Resource-version tracking changes from `watchObj.metadata` to only non-`ERROR` phases with `obj.metadata.resourceVersion` (`patches/@kubernetes__client-node@1.0.0.patch:163`):

```js
if (phase !== 'ERROR' && obj && obj.metadata && obj.metadata.resourceVersion) {
    this.resourceVersion = obj.metadata.resourceVersion;
}
```

`Watch` gains a headers timeout (`patches/@kubernetes__client-node@1.0.0.patch:204`):

```js
static HEADERS_TIMEOUT_MS;
Watch.HEADERS_TIMEOUT_MS = 30000;
const headersTimer = setTimeout(() => controller.abort(), Watch.HEADERS_TIMEOUT_MS);
```

with `clearTimeout(headersTimer)` after `fetch` resolves and in the `catch` path (`patches/@kubernetes__client-node@1.0.0.patch:221`).

## Sentry Remix instrumentation trim
In `build/cjs/vendor/instrumentation.js`, `patchCallRouteAction` no longer clones the request and the form-data span-attribute block is removed (`patches/@sentry__remix@9.46.0.patch:397`):

```js
// before
const clonedRequest = params.request.clone();
// after
const clonedRequest = params.request;
```

Deleted block (`patches/@sentry__remix@9.46.0.patch:409`):

```js
try {
  const formData = await clonedRequest.formData();
  const { actionFormDataAttributes: actionFormAttributes } = plugin.getConfig();
  formData.forEach((value, key) => {
    // ... sets span.setAttribute(`formData.${keyName}`, value.toString())
  });
} catch {
  // Silently continue on any error.
}
```

## Small dependency fixes
`@changesets/assemble-release-plan@5.2.4`: `shouldBumpMajor` drops the `semverSatisfies(incrementVersion(nextRelease, preInfo), versionRange)` out-of-range check so peer-dependency major bumps depend only on `!onlyUpdatePeerDependentsWhenOutOfRange` (`patches/@changesets__assemble-release-plan@5.2.4.patch:74`):

```js
// before
!onlyUpdatePeerDependentsWhenOutOfRange || !semverSatisfies__default['default'](incrementVersion(nextRelease, preInfo), versionRange))
// after
!onlyUpdatePeerDependentsWhenOutOfRange) &&
```

`@clickhouse/client-common@1.12.1`: adds optional `rawMessage?: string` to `ClickHouseError` and stores the full message non-enumerably only for `Cannot parse JSON object` errors (`patches/@clickhouse__client-common@1.12.1.patch:105`):

```js
const error = new ClickHouseError(groups);
if (!inputIsError && groups.message.startsWith("Cannot parse JSON object")) {
    Object.defineProperty(error, "rawMessage", { value: message, enumerable: false });
}
return error;
```

`@upstash/ratelimit`: token-bucket Lua guard changed in both `dist/index.js` and `dist/index.mjs` (`patches/@upstash__ratelimit.patch:444`):

```lua
-- before
if tokens == 0 then
-- after
if tokens < incrementBy then
```

`engine.io-parser@5.2.2`: removes `import type { TransformStream } from "node:stream/web";` from `build/esm/index.d.ts` (`patches/engine.io-parser@5.2.2.patch:1072`). `redlock@5.0.0-beta.2`: deletes `CHANGELOG.md` and adds `"types": "./dist/index.d.ts"` to the `exports["."]` map in `package.json` (`patches/redlock@5.0.0-beta.2.patch:1081`).

## Truncated in this chunk — contents not fully verifiable
The chunk explicitly truncates three patch bodies, so only the visible hunks are summarized and no claims are made about the cut remainder:

- `patches/@window-splitter__state@1.1.3.patch`: cut at `... (truncated, 1636 more characters)` after the `dist/esm/index.js` `lastKnownSize` hunk (`patches/@window-splitter__state@1.1.3.patch:666`). Visible portion: removes the drag-to-collapse block in `updateLayout` (panels clamp at `min` during drag), reworks `getDeltaForEvent` expand targeting (`storedPx ?? defaultPx ?? min`), guards `sizeBeforeCollapse` writes, ignores 0-measurements in `groupMachine`, and special-cases controlled expand before measurement with `makePixelUnit(-1)` (`patches/@window-splitter__state@1.1.3.patch:498`).
- `patches/antlr4ts@0.5.0-alpha.4.patch`: cut at `... (truncated, 12958 more characters)` (`patches/antlr4ts@0.5.0-alpha.4.patch:1057`). Visible portion is a mechanical `assert(cond)` → `assert.ok(cond)` rewrite across `ANTLRInputStream.js`, `BufferedTokenStream.js`, `CodePointBuffer.js`, `CodePointCharStream.js`, `atn/ATN.js`, `atn/ATNConfig.js`, `atn/ATNConfigSet.js`, `atn/LexerATNSimulator.js`, and `atn/ParserATNSimulator.js` (`patches/antlr4ts@0.5.0-alpha.4.patch:827`).
- `patches/streamdown@2.5.0.patch`: both minified `dist/chunk-BO2N2NFS.js` lines truncated to 2000 chars plus `... (truncated, 26140 more characters)` (`patches/streamdown@2.5.0.patch:1107`). Visible change only: the `react` import line gains `import { HighlightedCodeBlockBody as _HB } from './highlighted-body-OFNGDK62.js';`; the rest is not verifiable from the chunk.

**Covers:** `patches/@ai-sdk__anthropic@3.0.125.patch`, `patches/@changesets__assemble-release-plan@5.2.4.patch`, `patches/@clickhouse__client-common@1.12.1.patch`, `patches/@kubernetes__client-node@1.0.0.patch`, `patches/@remix-run__router@1.23.3.patch`, `patches/@sentry__remix@9.46.0.patch`, `patches/@upstash__ratelimit.patch`, `patches/@window-splitter__state@1.1.3.patch`, `patches/antlr4ts@0.5.0-alpha.4.patch`, `patches/engine.io-parser@5.2.2.patch`, `patches/redlock@5.0.0-beta.2.patch`, `patches/streamdown@2.5.0.patch`, `patches/README.md`
