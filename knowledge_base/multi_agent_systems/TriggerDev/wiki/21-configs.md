> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .configs
**In one sentence:** `.configs` provides the shared base TypeScript compiler preset (`tsconfig.base.json`) for the trigger.dev monorepo.
## Key points
- The component consists of a single file, `.configs/tsconfig.base.json` (36 lines), containing only a top-level `compilerOptions` object (`.configs/tsconfig.base.json:1-2`).
- It targets modern Node with `"target": "es2022"` and `"lib": ["ES2022", "DOM", "DOM.Iterable", "DOM.AsyncIterable"]` (`.configs/tsconfig.base.json:3-4`).
- It enforces NodeNext module semantics via `"module": "NodeNext"`, `"moduleResolution": "NodeNext"`, and `"moduleDetection": "force"` (`.configs/tsconfig.base.json:5-7`).
- It sets JSX and import syntax behavior with `"jsx": "react"`, `"verbatimModuleSyntax": false`, `"esModuleInterop": true`, and `"isolatedModules": true` (`.configs/tsconfig.base.json:9`, `.configs/tsconfig.base.json:26`, `.configs/tsconfig.base.json:29`).
- It enables strict type-checking with `"strict": true`, `"alwaysStrict": true`, `"strictPropertyInitialization": true`, `"noImplicitAny": true`, `"noImplicitReturns": true`, `"noImplicitThis": true`, and `"noUncheckedIndexedAccess": true` (`.configs/tsconfig.base.json:11-13`, `.configs/tsconfig.base.json:18-20`, `.configs/tsconfig.base.json:30`).
- It relaxes or tunes selected checks with `"skipLibCheck": true`, `"noUnusedLocals": false`, `"noUnusedParameters": false`, plus `"noFallthroughCasesInSwitch": true` and `"resolveJsonModule": true` (`.configs/tsconfig.base.json:14-17`, `.configs/tsconfig.base.json:22-23`).
- It disables decorator support and comment stripping via `"emitDecoratorMetadata": false`, `"experimentalDecorators": false`, and `"removeComments": false`, while enabling `"pretty": true` and `"customConditions": ["@triggerdotdev/source"]` (`.configs/tsconfig.base.json:25-28`, `.configs/tsconfig.base.json:32-33`).
---
## tsconfig.base.json
The whole file is one `compilerOptions` preset (`.configs/tsconfig.base.json:2-34`):
```json
{
  "compilerOptions": {
    "target": "es2022",
    "lib": ["ES2022", "DOM", "DOM.Iterable", "DOM.AsyncIterable"],
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "moduleDetection": "force",
    "verbatimModuleSyntax": false,
    "jsx": "react",

    "strict": true,
    "alwaysStrict": true,
    "strictPropertyInitialization": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "noUnusedLocals": false,
    "noUnusedParameters": false,
    "noImplicitAny": true,
    "noImplicitReturns": true,
    "noImplicitThis": true,

    "noFallthroughCasesInSwitch": true,
    "resolveJsonModule": true,

    "removeComments": false,
    "esModuleInterop": true,
    "emitDecoratorMetadata": false,
    "experimentalDecorators": false,
    "isolatedModules": true,
    "noUncheckedIndexedAccess": true,

    "pretty": true,
    "customConditions": ["@triggerdotdev/source"]
  }
}
```
Config/flag reference (all keys verbatim from `.configs/tsconfig.base.json:3-33`):
| Parameter | Value | Group |
|---|---|---|
| `target` | `"es2022"` | Language / runtime |
| `lib` | `["ES2022", "DOM", "DOM.Iterable", "DOM.AsyncIterable"]` | Language / runtime |
| `module` | `"NodeNext"` | Modules |
| `moduleResolution` | `"NodeNext"` | Modules |
| `moduleDetection` | `"force"` | Modules |
| `verbatimModuleSyntax` | `false` | Syntax / interop |
| `jsx` | `"react"` | Syntax / interop |
| `esModuleInterop` | `true` | Syntax / interop |
| `isolatedModules` | `true` | Syntax / interop |
| `resolveJsonModule` | `true` | Syntax / interop |
| `strict` | `true` | Strictness |
| `alwaysStrict` | `true` | Strictness |
| `strictPropertyInitialization` | `true` | Strictness |
| `noImplicitAny` | `true` | Strictness |
| `noImplicitReturns` | `true` | Strictness |
| `noImplicitThis` | `true` | Strictness |
| `noUncheckedIndexedAccess` | `true` | Strictness |
| `noFallthroughCasesInSwitch` | `true` | Strictness |
| `forceConsistentCasingInFileNames` | `true` | Strictness |
| `skipLibCheck` | `true` | Loosened check |
| `noUnusedLocals` | `false` | Loosened check |
| `noUnusedParameters` | `false` | Loosened check |
| `removeComments` | `false` | Emit |
| `emitDecoratorMetadata` | `false` | Emit / decorators |
| `experimentalDecorators` | `false` | Emit / decorators |
| `pretty` | `true` | Diagnostics |
| `customConditions` | `["@triggerdotdev/source"]` | Resolution |
No truncated files were noted in the chunk; the page is grounded in the single complete file above.
**Covers:** `.configs/tsconfig.base.json`
