[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Config
**In one sentence:** The `config/` component provides the shared ESLint and TypeScript base configurations inherited by every package in the monorepo.
## Key points
- The component consists of exactly 2 source files: `config/eslint.config.base.mjs` and `config/tsconfig.base.json` (config: chunk header).
- `config/eslint.config.base.mjs` composes `eslint.configs.recommended` with `...tseslint.configs.recommended` and appends `eslintConfigPrettier` last (config/eslint.config.base.mjs:14-16, config/eslint.config.base.mjs:43).
- The ESLint base sets `ecmaVersion: "latest"` with `sourceType: "module"` and merges `globals.es2021` plus `globals.node` into `languageOptions.globals` (config/eslint.config.base.mjs:18-25).
- The ESLint base enforces `indent: ["error", 2]`, `quotes: ["error", "double"]`, `semi: ["error", "always"]`, and `linebreak-style: ["error", "unix"]` (config/eslint.config.base.mjs:27, config/eslint.config.base.mjs:38-40).
- The ESLint base disables `@typescript-eslint/no-unused-expressions` and `@typescript-eslint/no-explicit-any`, while promoting `@typescript-eslint/no-unused-vars` to error with `argsIgnorePattern`, `varsIgnorePattern`, and `caughtErrorsIgnorePattern` all set to `"^__"` (config/eslint.config.base.mjs:28-37).
- `config/tsconfig.base.json` sets `target: "es2022"`, `module: "commonjs"`, `strict: true`, `skipLibCheck: true`, and `types: ["node"]` (config/tsconfig.base.json:63, config/tsconfig.base.json:77, config/tsconfig.base.json:131, config/tsconfig.base.json:153).
- `config/tsconfig.base.json` enables `declaration: true` with `outDir: "./lib"`, plus `esModuleInterop: true` and `forceConsistentCasingInFileNames: true`, and scopes compilation with `include: ["src"]` (config/tsconfig.base.json:98, config/tsconfig.base.json:104, config/tsconfig.base.json:126, config/tsconfig.base.json:128, config/tsconfig.base.json:155).
---
## ESLint base configuration
Base flat-config array exported from `config/eslint.config.base.mjs` (config/eslint.config.base.mjs:14):

```js
export default [
  eslint.configs.recommended,
  ...tseslint.configs.recommended,
  {
    languageOptions: {
      globals: {
        ...globals.es2021,
        ...globals.node,
      },
      ecmaVersion: "latest",
      sourceType: "module",
    },
    rules: {
      indent: ["error", 2],
      "@typescript-eslint/no-unused-expressions": "off",
      "@typescript-eslint/no-explicit-any": "off",
      "@typescript-eslint/no-unused-vars": [
        "error",
        {
          argsIgnorePattern: "^__",
          varsIgnorePattern: "^__",
          caughtErrorsIgnorePattern: "^__",
        },
      ],
      "linebreak-style": ["error", "unix"],
      quotes: ["error", "double"],
      semi: ["error", "always"],
    },
  },
  eslintConfigPrettier,
];
```

| Setting | Value |
|---|---|
| `eslint.configs.recommended` | included first (config/eslint.config.base.mjs:15) |
| `...tseslint.configs.recommended` | spread second (config/eslint.config.base.mjs:16) |
| `languageOptions.globals` | `...globals.es2021`, `...globals.node` (config/eslint.config.base.mjs:19-22) |
| `languageOptions.ecmaVersion` | `"latest"` (config/eslint.config.base.mjs:23) |
| `languageOptions.sourceType` | `"module"` (config/eslint.config.base.mjs:24) |
| `rules.indent` | `["error", 2]` (config/eslint.config.base.mjs:27) |
| `rules."@typescript-eslint/no-unused-expressions"` | `"off"` (config/eslint.config.base.mjs:28) |
| `rules."@typescript-eslint/no-explicit-any"` | `"off"` (config/eslint.config.base.mjs:29) |
| `rules."@typescript-eslint/no-unused-vars"` | `["error", { argsIgnorePattern: "^__", varsIgnorePattern: "^__", caughtErrorsIgnorePattern: "^__" }]` (config/eslint.config.base.mjs:30-37) |
| `rules.linebreak-style` | `["error", "unix"]` (config/eslint.config.base.mjs:38) |
| `rules.quotes` | `["error", "double"]` (config/eslint.config.base.mjs:39) |
| `rules.semi` | `["error", "always"]` (config/eslint.config.base.mjs:40) |
| `eslintConfigPrettier` | appended last to disable stylistic conflicts (config/eslint.config.base.mjs:43) |

## TypeScript base configuration
Shared compiler options from `config/tsconfig.base.json` (config/tsconfig.base.json:51-156); all other options in the file are commented out:

```json
{
  "compilerOptions": {
    "target": "es2022",
    "module": "commonjs",
    "types": ["node"],
    "declaration": true,
    "outDir": "./lib",
    "esModuleInterop": true,
    "forceConsistentCasingInFileNames": true,
    "strict": true,
    "skipLibCheck": true
  },
  "include": ["src"]
}
```

| Setting | Value |
|---|---|
| `compilerOptions.target` | `"es2022"` (config/tsconfig.base.json:63) |
| `compilerOptions.module` | `"commonjs"` (config/tsconfig.base.json:77) |
| `compilerOptions.types` | `["node"]` (config/tsconfig.base.json:81) |
| `compilerOptions.declaration` | `true` (config/tsconfig.base.json:98) |
| `compilerOptions.outDir` | `"./lib"` (config/tsconfig.base.json:104) |
| `compilerOptions.esModuleInterop` | `true` (config/tsconfig.base.json:126) |
| `compilerOptions.forceConsistentCasingInFileNames` | `true` (config/tsconfig.base.json:128) |
| `compilerOptions.strict` | `true` (config/tsconfig.base.json:131) |
| `compilerOptions.skipLibCheck` | `true` (config/tsconfig.base.json:153) |
| `include` | `["src"]` (config/tsconfig.base.json:155) |

No truncated files are noted in the chunk; both files above are shown in full.
**Covers:** `config/eslint.config.base.mjs`, `config/tsconfig.base.json`
