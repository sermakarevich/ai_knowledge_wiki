> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .yarn
**In one sentence:** The `.yarn` component vendors a single Yarn patch that customizes the installed TypeDoc 0.28.11 renderer so API docs collapse `index`, group deprecated symbols, strip `@langchain/` URL prefixes, and resolve entry points to TypeScript sources.
## Key points
- The component consists of exactly one source file, `.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch` (120 lines) (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:6`).
- The patch rewrites package entry points to TypeScript sources by loading `langchain.config.js` with `createRequire` and mapping each entry to `resolve(lcRootDir, "src", lcEntryPoint + ".ts")` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:85-107`).
- The patch normalizes the `index` entry display name to `"."` / `"index"` so its URL can be collapsed to the root module (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:118-124`).
- The patch flattens the `index` entry into the root module by passing `false` instead of `createModuleReflections` when `entry.displayName === "index"` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:18-19`).
- The patch adds a separate `"Deprecated"` group for any reflection where `reflection.isDeprecated()` is true (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:31-34`).
- The patch strips the `@langchain/` scope prefix from generated URLs in `KindRouter` and drops a dummy `_langchain`/`@langchain` leading path segment in `StructureRouter` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:46-47`, `.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:55-56`).
- The patch restricts sidebar navigation grouping to an explicit `includeGroups` allowlist and inlines all other groups' children directly (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:70-73`).
---
## Converter entry handling
Flattens the `index` entry into the root module instead of creating module reflections for it (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:9-19`):

```js
// Hack 3, make sure that we flatten `index` into the root module
this.convertExports(entryContext, entry, entry.displayName === "index" ? false : createModuleReflections);
```

Original call preserved for non-`index` entries via the third parameter `createModuleReflections` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:17-19`).

## GroupPlugin deprecated grouping
Adds a `"Deprecated"` group alongside any frontmatter-derived `group` when the reflection is deprecated (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:23-34`):

```js
// Hack: we want to group deprecated items in a separate group
if (reflection.isDeprecated()) {
    groups.add("Deprecated");
}
```

Operates on the `groups` set after `groups.delete("")` and before the `groups.size === 0` fallback (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:30-35`).

## Router URL normalization
Two router hacks remove the `@langchain` scope from output paths (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:38-59`):

| Patched class | Verbatim excerpt | Effect |
|---|---|---|
| `KindRouter` | `const prefix = createNormalizedUrl("@langchain/");` / `if (parts[0].startsWith(prefix)) parts[0] = parts[0].slice(prefix.length);` | Strips `@langchain/` prefix from `parts[0]` before `parts.join(".")` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:46-48`) |
| `StructureRouter` | `if (parts[0] === createNormalizedUrl("@langchain")) parts.shift()` | Drops a leading `@langchain` segment with comment `// Hack: Make sure that we're not creating a dummy _langchain folder` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:55-56`) |

## DefaultTheme navigation filtering
Replaces unconditional grouped navigation with an allowlist-only grouping (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:60-76`):

```js
// Hack: We want to group only certain groups, not all
const includeGroups = ["Interfaces", "Type Aliases", "Deprecated", "Errors", "Graphs", "Functional API", "Pregel", "Constants", "Storage"];
const grouped = parent.groups.filter(g => includeGroups.includes(g.title))
const notGrouped = parent.groups.filter(g => !includeGroups.includes(g.title))
return [...filterMap(notGrouped.flatMap(g => g.children), toNavigation), ...filterMapWithNoneCollection(grouped)];
```

Replaces the single line `return filterMapWithNoneCollection(parent.groups);` and only applies when `parent.groups && shouldShowGroups(parent, opts)` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:67-73`).

## Entry-point source rewriting
Rewrites `inferEntryPoints(logger, options, programs)` to prefer `src/*.ts` sources declared in `langchain.config.js` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:77-127`):

```js
import { createRequire } from "node:module";
```

```js
let pathEntries = inferPackageEntryPointPaths(packageJson.file);
```

```js
// Hack 1: see if we can rewrite to source files
try {
    const lcRootDir = getCommonDirectory(pathEntries.map((p) => p[1]));
    const lcConfig = createRequire(import.meta.url)(join(lcRootDir, "langchain.config.js"));

    pathEntries = pathEntries.map(([origName, origPath]) => {
        let lcName = origName;
        if (lcName.startsWith("./")) lcName = lcName.slice(2);
        if (lcName.startsWith(".")) lcName = "index";

        const lcEntryPoint = lcConfig.config.entrypoints[lcName];
        if (lcEntryPoint) return [origName, resolve(lcRootDir, "src", lcEntryPoint + ".ts")];
        return [origName, origPath];
    });
} catch {
    // pass
}
```

Exact parameter names in the patched function signature are `logger, options, programs` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:89`).

Display-name normalization for the `index` collapse (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:118-124`):

```js
// Hack 2: make sure we resolve displayName to "." for "index"
// That will allow us to collapse the URL
displayName ||= "index"
```

with the preceding line `let displayName = name.replace(/^\.\/?/, "");` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:121-124`).

**Covers:** `.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch`
