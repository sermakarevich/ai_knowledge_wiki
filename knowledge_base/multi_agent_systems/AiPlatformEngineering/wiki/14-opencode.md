[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .opencode
**In one sentence:** The `.opencode` component pins the OpenCode agent plugin stack to `@opencode-ai/plugin@1.3.17` via an npm lockfile.
## Key points
- The component consists of a single source file, `.opencode/package-lock.json` (116 lines) (05-opencode.md:6).
- The lockfile declares the package identity as `"name": ".opencode"` with `"lockfileVersion": 3` and `"requires": true` (.opencode/package-lock.json:2-4).
- The root package declares exactly one direct dependency, `"@opencode-ai/plugin": "1.3.17"` (.opencode/package-lock.json:7-8).
- The locked `@opencode-ai/plugin@1.3.17` entry records its tarball `resolved` URL, `integrity` hash, and `"license": "MIT"` (.opencode/package-lock.json:11-15).
- The plugin entry depends on `"@opencode-ai/sdk": "1.3.17"` and `"zod": "4.1.8"`, with optional peer dependencies on `"@opentui/core": ">=0.1.96"` and `"@opentui/solid": ">=0.1.96"` (.opencode/package-lock.json:16-22).
- The locked `@opencode-ai/sdk@1.3.17` entry depends only on `"cross-spawn": "7.0.6"` and is MIT licensed (.opencode/package-lock.json:33-39).
- Transitive process-spawning support is pinned via `cross-spawn@7.0.6`, `path-key@3.1.1`, `shebang-command@2.0.0`, `shebang-regex@3.0.0`, `which@2.0.2`, and `isexe@2.0.0` with their `engines` and `bin` metadata (.opencode/package-lock.json:42-105).
---
## Package identity and lockfile header
The lockfile header identifies the scope and format version (.opencode/package-lock.json:1-5):

```json
{
  "name": ".opencode",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
```

No truncation was noted for this file; the chunk presents `.opencode/package-lock.json` as 1 source file (05-opencode.md:5-6).

## Root dependency declaration
The root `""` package entry declares the component's only direct dependency (.opencode/package-lock.json:6-10):

```json
"": {
  "dependencies": {
    "@opencode-ai/plugin": "1.3.17"
  }
}
```

| Parameter | Value (.opencode/package-lock.json:7-8) |
|---|---|
| `@opencode-ai/plugin` | `1.3.17` |

## Locked plugin entry
The `node_modules/@opencode-ai/plugin` entry pins version `1.3.17` with registry metadata (.opencode/package-lock.json:11-15):

```json
"node_modules/@opencode-ai/plugin": {
  "version": "1.3.17",
  "resolved": "https://registry.npmjs.org/@opencode-ai/plugin/-/plugin-1.3.17.tgz",
  "integrity": "sha512-N5lckFtYvEu2R8K1um//MIOTHsJHniF2kHoPIWPCrxKG5Jpismt1ISGzIiU3aKI2ht/9VgcqKPC5oZFLdmpxPw==",
  "license": "MIT",
```

Its runtime and optional UI dependencies are (.opencode/package-lock.json:16-31):

```json
"dependencies": {
  "@opencode-ai/sdk": "1.3.17",
  "zod": "4.1.8"
},
"peerDependencies": {
  "@opentui/core": ">=0.1.96",
  "@opentui/solid": ">=0.1.96"
},
"peerDependenciesMeta": {
  "@opentui/core": {
    "optional": true
  },
  "@opentui/solid": {
    "optional": true
  }
}
```

| Parameter | Value (.opencode/package-lock.json:16-30) |
|---|---|
| `@opencode-ai/sdk` | `1.3.17` |
| `zod` | `4.1.8` |
| `@opentui/core` (peer, optional) | `>=0.1.96` |
| `@opentui/solid` (peer, optional) | `>=0.1.96` |

## Locked SDK and transitive dependencies
The `node_modules/@opencode-ai/sdk` entry pins `1.3.17` and depends only on `cross-spawn` (.opencode/package-lock.json:33-40):

```json
"node_modules/@opencode-ai/sdk": {
  "version": "1.3.17",
  "resolved": "https://registry.npmjs.org/@opencode-ai/sdk/-/sdk-1.3.17.tgz",
  "integrity": "sha512-2+MGgu7wynqTBwxezR01VAGhILXlpcHDY/pF7SWB87WOgLt3kD55HjKHNj6PWxyY8n575AZolR95VUC3gtwfmA==",
  "license": "MIT",
  "dependencies": {
    "cross-spawn": "7.0.6"
  }
}
```

Remaining locked transitive entries (.opencode/package-lock.json:42-113):

| Locked package | Version | License | Notes (.opencode/package-lock.json:42-113) |
|---|---|---|---|
| `cross-spawn` | `7.0.6` | `MIT` | depends on `path-key ^3.1.0`, `shebang-command ^2.0.0`, `which ^2.0.1`; `engines.node >= 8` |
| `path-key` | `3.1.1` | `MIT` | `engines.node >=8` |
| `shebang-command` | `2.0.0` | `MIT` | depends on `shebang-regex ^3.0.0`; `engines.node >=8` |
| `shebang-regex` | `3.0.0` | `MIT` | `engines.node >=8` |
| `which` | `2.0.2` | `ISC` | depends on `isexe ^2.0.0`; `bin.node-which: bin/node-which`; `engines.node >= 8` |
| `isexe` | `2.0.0` | `ISC` | no dependencies |
| `zod` | `4.1.8` | `MIT` | `funding.url: https://github.com/sponsors/colinhacks` |

**Covers:** `.opencode/package-lock.json`
