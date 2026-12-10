[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top Level Files
**In one sentence:** The repository root files define the pnpm/turbo monorepo packaging, formatting, linting, TypeScript, task-runner, supply-chain, Deno, and integration-test configuration for langgraphjs.
## Key points
- `.gitignore` excludes build outputs (`index.cjs`, `index.js`, `index.d.ts`, `dist`, `dist-cjs`), dependencies (`node_modules`), and secrets (`.env`, `.env.*`, `*.pem`, `*.key`, `*.crt`, `credentials.json`) (`.gitignore:10`, `.gitignore:20`, `.gitignore:34`) 
- `.oxfmtrc.jsonc` configures the oxfmt formatter with `printWidth: 80`, `tabWidth: 2`, `semi: true`, `singleQuote: false`, `trailingComma: "es5"`, `endOfLine: "lf"` (`.oxfmtrc.jsonc:96`, `.oxfmtrc.jsonc:100`, `.oxfmtrc.jsonc:102`)
- `.oxlintrc.jsonc` enables `eslint`, `typescript`, `unicorn`, `oxc`, `import` plugins, turns `correctness` category `off`, and promotes rules such as `no-debugger`, `no-fallthrough`, and `require-yield` to `"error"` (`.oxlintrc.jsonc:112`, `.oxlintrc.jsonc:114`, `.oxlintrc.jsonc:140`)
- `pnpm-workspace.yaml` declares the monorepo members as `docs`, `examples/*`, `libs/*`, and `internal/*` (`pnpm-workspace.yaml:652`)
- `pnpm-lock.yaml` pins `lockfileVersion: '9.0'`, sets `autoInstallPeers: true`, and overrides `@langchain/core`, `zod`, `cheerio`, `semver`, and many transitive dependencies; the chunk excerpt is truncated after the `examples/assistant-ui-claude` importer section (`pnpm-lock.yaml:326`, `pnpm-lock.yaml:329`, `pnpm-lock.yaml:333`)
- `tsconfig.json` extends `@tsconfig/recommended` with `target: ES2021`, `module/moduleResolution: NodeNext/nodenext`, `strict: true`, and `include: ["libs/*/src/**/*"]` (`tsconfig.json:698`, `tsconfig.json:700`, `tsconfig.json:714`)
- `turbo.json` defines `build`, `build:internal`, `test`, `test:single`, `test:int`, `test:integration`, `clean`, `precommit`, and `start` tasks with `build` depending on `^build` and `test` depending on `build:internal` (`turbo.json:729`, `turbo.json:738`, `turbo.json:745`)
- `socket.yml` enables the Socket GitHub app with `malware`, `installScripts`, `telemetry`, `troll`, `gitDependency`, `httpDependency`, `hasNativeCode`, and related issue rules set to `true` (`socket.yml:674`)
---
## Build ignores (.gitignore)
Excludes generated outputs, package-manager state, secrets, and scratch directories:

```gitignore
index.cjs
index.js
index.d.ts
*.d.ts
!vite-env.d.ts
node_modules
dist
coverage/
.turbo
.env
.env.*
*.pem
*.key
*.crt
credentials.json
dist-cjs
tmp/
```

Notable exact rules (`.gitignore:10`, `.gitignore:20`, `.gitignore:30`, `.gitignore:41`):

| Pattern | Meaning |
|---|---|
| `index.cjs` / `index.js` / `index.d.ts` | Ignores root build outputs |
| `!vite-env.d.ts` | Negation: keeps `vite-env.d.ts` despite `*.d.ts` |
| `!.yarn/patches`, `!.yarn/plugins`, `!.yarn/releases`, `!.yarn/sdks`, `!.yarn/versions` | Keeps checked-in Yarn state |
| `**/.turbo`, `**/.eslintcache` | Ignores Turbo cache and ESLint cache anywhere |
| `*_*.md` | Ignores chunk-style `*_*.md` files |

## Formatter (.oxfmtrc.jsonc)
Verbatim core settings (`.oxfmtrc.jsonc:62`, `.oxfmtrc.jsonc:96`):

```jsonc
{
  "arrowParens": "always",
  "bracketSameLine": false,
  "bracketSpacing": true,
  "endOfLine": "lf",
  "jsxSingleQuote": false,
  "printWidth": 80,
  "quoteProps": "as-needed",
  "semi": true,
  "singleQuote": false,
  "sortPackageJson": false,
  "tabWidth": 2,
  "trailingComma": "es5",
  "useTabs": false
}
```

`ignorePatterns` excludes Markdown/MDX, fixtures, snapshots, `tsconfig*.json`, `turbo.json`, YAML, HTML, JSON, `*.test.*` files, `tests/`, `vitest.config.*`, `.changeset/`, `.devcontainer/`, `.github/`, `.vscode/`, `docs/`, `examples/`, `internal/`, and `libs/langgraph-api/src/graph/parser/schema/types.mts` (`.oxfmtrc.jsonc:66`).

## Linter (.oxlintrc.jsonc)
Verbatim header (`.oxlintrc.jsonc:112`):

```jsonc
{
  "plugins": ["eslint", "typescript", "unicorn", "oxc", "import"],
  "categories": { "correctness": "off" },
  "env": { "builtin": true },
  "ignorePatterns": ["**/dist", "**/dist-cjs", "**/node_modules", "**/*.js", "**/*.cjs", "**/*.d.ts", "**/scripts", "docs", "internal/environment_tests"]
}
```

Per-file overrides (`.oxlintrc.jsonc:188`):

| `files` glob | Effect |
|---|---|
| `**/*.ts`, `**/*.tsx`, `**/*.mts`, `**/*.cts` | Disables `constructor-super`; enforces `no-var`, `prefer-const`, `prefer-rest-params`, `prefer-spread` |
| `**/*.{ts,tsx}` | Turns `@typescript-eslint/no-explicit-any` and `no-empty-object-type` `off`; enforces `no-instanceof/no-instanceof` and `no-unused-vars` with `args: none`, `argsIgnorePattern: ^_`, `varsIgnorePattern: ^_` |
| `**/*.test.ts`, `**/tests/**/*.ts`, `examples/**/*.{ts,tsx}`, `internal/**/*.{ts,tsx}`, `libs/create-langgraph/**/*.{ts,tsx}` | Turns `no-instanceof/no-instanceof` `off` |
| `**/*.template.mts`, `**/*.template.ts` | Turns `@typescript-eslint/ban-ts-comment` `off` |
| `**/*.{mts,cts}` | Relaxes `no-empty`, `no-constant-condition`, `no-async-promise-executor`, `prefer-rest-params`, and related rules |

## Repo instructions (AGENTS.md)
Entire file is 10 lines (`.gitignore`-adjacent `AGENTS.md:261`):

```md
# Repository instructions

<corridor>

## Corridor security analysis

When Corridor's `analyzePlan` tool is available, create a plan and use the tool to analyze it before generating or modifying code. Apply the resulting security guidance before writing code.

</corridor>
```

## Deno imports (deno.json)
Maps bare specifiers to npm packages for Deno runs (`.deno.json`-equivalent `deno.json:276`):

```json
{
  "imports": {
    "langchain/": "npm:/langchain@0.2.8/",
    "@langchain/openai": "npm:@langchain/openai@0.0.33",
    "@langchain/core/": "npm:/@langchain/core@latest/",
    "@langchain/langgraph": "npm:/@langchain/langgraph@0.1.1",
    "uuid": "npm:/uuid",
    "zod": "npm:/zod",
    "d3": "npm:/d3",
    "chromadb": "npm:/chromadb",
    "cheerio": "npm:/cheerio",
    "tslab": "npm:/tslab"
  }
}
```

Full map also includes `@langchain/community/`, `@langchain/cloudflare`, `@langchain/groq`, `@langchain/mistralai`, `@langchain/anthropic@latest`, `@xenova/transformers`, `dotenv/`, `zod-to-json-schema`, and `d3` (`deno.json:277`).

## Integration-test database (int-test-deps-docker-compose.yml)
Defines a single `postgres` service on `pgvector/pgvector:pg16` named `langgraphjs-postgres-test`, mounting `./tmp/integration_tests/pgvector` to `/var/lib/postgresql/data`, with `POSTGRES_USER: user`, `POSTGRES_PASSWORD: password`, `POSTGRES_DB: testdb`, connection/disconnection logging on, and host mapping `"5434:5432"` (`int-test-deps-docker-compose.yml:306`, `int-test-deps-docker-compose.yml:312`, `int-test-deps-docker-compose.yml:320`).

## Workspace and lockfile (pnpm-workspace.yaml, pnpm-lock.yaml)
`pnpm-workspace.yaml` in full (6 lines, `pnpm-workspace.yaml:652`):

```yaml
packages:
  - "docs"
  - "examples/*"
  - "libs/*"
  - "internal/*"
```

`pnpm-lock.yaml` header (truncated file — chunk notes `... (truncated, 883207 more characters)` at `pnpm-lock.yaml:646`):

```yaml
lockfileVersion: '9.0'

settings:
  autoInstallPeers: true
  excludeLinksFromLockfile: false

overrides:
  '@langchain/core': ^1.2.9
  '@langchain/langgraph-sdk': workspace:*
  '@langchain/langgraph-checkpoint': workspace:*
  cheerio: ^1.0.0-rc.12
  semver: ^7.0.0
  zod: ^4.3.5
```

The visible excerpt covers root devDependencies (`@changesets/cli`, `@swc/core`, `oxfmt`, `oxlint`, `turbo`, `typescript`, `tsx`) and per-package importers starting with `docs`, `examples/agent_executor`, `examples/ai-elements`, and `examples/assistant-ui-claude`; the remainder of the lockfile was cut in the chunk, so versions beyond that point are not covered here.

## Supply-chain scanning (socket.yml)
Verbatim trigger and rules (`socket.yml:665`, `socket.yml:674`, `socket.yml:686`):

```yaml
version: 2
triggerPaths:
  - "package.json"
  - "pnpm-lock.yaml"
  - "**/package.json"
  - "**/pnpm-lock.yaml"
issueRules:
  malware: true
  installScripts: true
  telemetry: true
  troll: true
  gitDependency: true
  httpDependency: true
  hasNativeCode: true
  shellScriptOverride: true
  invalidPackageJSON: true
  unresolvedRequire: true
githubApp:
  enabled: true
  dependencyOverviewEnabled: true
  ignoreUsers:
    - "dependabot[bot]"
    - "github-actions[bot]"
```

## TypeScript (tsconfig.json)
Verbatim config (25 lines, `tsconfig.json:697`):

```json
{
  "extends": "@tsconfig/recommended",
  "compilerOptions": {
    "target": "ES2021",
    "lib": ["ES2021", "ES2022.Array", "ES2022.Object", "ES2022.Error", "DOM", "DOM.Iterable"],
    "module": "NodeNext",
    "moduleResolution": "nodenext",
    "esModuleInterop": true,
    "declaration": true,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "useDefineForClassFields": true,
    "strictPropertyInitialization": false,
    "resolveJsonModule": true,
    "allowJs": true,
    "strict": true,
    "jsx": "react-jsx",
    "outDir": "dist"
  },
  "include": ["libs/*/src/**/*", "libs/*/*.d.ts", "libs/langgraph/*.d.ts"],
  "exclude": ["node_modules", "**/dist/"]
}
```

## Task runner (turbo.json)
Verbatim tasks (35 lines, `turbo.json:725`):

```json
{
  "$schema": "https://turbo.build/schema.json",
  "globalDependencies": ["**/.env"],
  "tasks": {
    "build": { "dependsOn": ["^build"], "outputs": ["dist/**"] },
    "build:internal": { "dependsOn": ["^build:internal"], "outputs": ["dist/**"] },
    "test": { "cache": false, "dependsOn": ["^build:internal", "build:internal"] },
    "test:single": { "dependsOn": ["^build:internal", "build:internal"] },
    "test:int": { "dependsOn": ["^build:internal", "build:internal"] },
    "test:integration": { "dependsOn": ["^build:internal", "build:internal", "test:int"] },
    "clean": { "dependsOn": ["^clean"] },
    "precommit": {},
    "start": { "cache": false }
  }
}
```

**Covers:** `.gitignore`, `.oxfmtrc.jsonc`, `.oxlintrc.jsonc`, `AGENTS.md`, `deno.json`, `int-test-deps-docker-compose.yml`, `pnpm-lock.yaml` (truncated in chunk), `pnpm-workspace.yaml`, `socket.yml`, `tsconfig.json`, `turbo.json`
