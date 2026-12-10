> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level Files
**In one sentence:** The repository root defines checkout, ignore, formatting, lint, workspace, build, and test behavior plus contributor and security policy for the monorepo.
## Key points
- `* text=auto eol=lf` forces LF checkouts so fixture hashes and workflow tests stay stable on Windows (`.gitattributes:9-11`).
- `.gitignore` excludes logs, coverage, build output, dotenv files, and `packages/*/dist`, generated docs, `openai-agents-python`, `bundled/`, and `.vercel/` (`.gitignore:16-175`).
- `.prettierrc` sets `singleQuote: true`, `tabWidth: 2`, `useTabs: false`, with `proseWrap: never` for `*.md`/`*.mdx`, while `.prettierignore` exempts `packages/*/src/metadata.ts` and `*.yaml`/`*.yml` (`.prettierrc:187-201`, `.prettierignore:179-183`).
- `AGENTS.md`/`CLAUDE.md` are the contributor guide at the repo root, with mandatory skills, documentation tiers, work-status reporting, and worktree safety; both excerpts are truncated in the source chunk (`AGENTS.md:205-266`, `CLAUDE.md:271-332`).
- `pnpm-workspace.yaml` declares `packages/*`, `examples/*`, `docs` workspaces with `nodeLinker: hoisted`, explicit `allowBuilds`, dependency `overrides`, `minimumReleaseAge: 10080`, and one `patchedDependencies` entry (`pnpm-workspace.yaml:874-919`).
- `tsc-multi.json` emits dual `.js` (commonjs/node) and `.mjs` (esnext) targets for five `packages/*` projects, on top of root `tsconfig.json` strict settings (`tsc-multi.json:964-978`, `tsconfig.json:1005-1111`).
- `vitest.config.ts` builds per-package plus example/root projects with shared setup, review-profile excludes, `threads` pool, and v8 coverage limited to `packages/**/src/**/*.ts`, while `vitest.integration.config.ts` runs only `./integration-tests/*.test.ts` with a 120s hook timeout (`vitest.config.ts:1162-1330`, `vitest.integration.config.ts:1335-1347`).
- `SECURITY.md` requires private vulnerability reports via OpenAI's disclosure policy and lists the five in-scope `@openai/*` packages; `verdaccio-config.yml` defines the local registry storage, uplink, and `@openai/*` publish rules (`SECURITY.md:923-960`, `verdaccio-config.yml:1134-1157`).
---
## Line endings and ignores
Checkout normalization is a single rule (` .gitattributes:9-11`):

```
* text=auto eol=lf
```

The stated reason in the file comment is `Keep checkouts as LF so fixture hashes and workflow tests stay stable on Windows` (`.gitattributes:9`).

`.gitignore` (`.gitignore:16-175`) excludes, verbatim:

| Category | Entries |
|---|---|
| Logs/runtime | `logs`, `*.log`, `npm-debug.log*`, `pids`, `*.pid`, `report.[0-9]*.[0-9]*.[0-9]*.[0-9]*.json` |
| Build/coverage | `lib-cov`, `coverage`, `*.lcov`, `.nyc_output`, `dist`, `packages/*/dist`, `out`, `.next`, `.nuxt` |
| Deps/caches | `node_modules/`, `jspm_packages/`, `.npm`, `.eslintcache`, `.cache`, `.parcel-cache`, `.pnp.*` |
| Env/secrets | `.env`, `.env.development.local`, `.env.test.local`, `.env.production.local`, `.env.local`, `.dev.vars` |
| Generated docs | `docs/src/content/docs/@openai/*`, `docs/src/content/docs/openai/*` |
| Explicitly never published | `openai-agents-python` (`# Python reference implementation (never published with the JS repo)`) |
| Misc | `.DS_Store`, `bundled/`, `.wrangler/`, `.pnpm-store/`, `.vercel/`, `plans/` |

## Formatting and lint
`.prettierrc` verbatim (` .prettierrc:187-201`):

```json
{
  "singleQuote": true,
  "tabWidth": 2,
  "useTabs": false,
  "overrides": [
    {
      "files": ["*.md", "*.mdx"],
      "options": {
        "proseWrap": "never"
      }
    }
  ]
}
```

`.prettierignore` verbatim (`.prettierignore:179-183`):

```
packages/*/src/metadata.ts
*.yaml
*.yml
```

`eslint.config.mjs` (`eslint.config.mjs:349-393`) composes `eslint.configs.recommended`, `tseslint.configs.recommended`, and `prettierConfig`, with `globalIgnores` for:

```
**/dist/**, **/node_modules/**, **/.tmp/**, **/.cache/**, **/docs/.astro/**,
examples/realtime-next/**, examples/realtime-demo/**, examples/nextjs/**,
examples/ai-sdk-ui/**, integration-tests//**, tsc-multi.json
```

It disables `@typescript-eslint/no-explicit-any`, sets `@typescript-eslint/no-unused-vars` to `error` with `argsIgnorePattern`/`varsIgnorePattern`/`caughtErrorsIgnorePattern` of `^_` (`eslint.config.mjs:375-383`), and turns that rule `off` for `examples/docs/**` (`eslint.config.mjs:387-391`).

## Contributor guides, plans, and security policy
`AGENTS.md` and `CLAUDE.md` both open as `# Contributor Guide` covering repo structure, testing, utilities, file locations, and commit/PR guidelines (`AGENTS.md:206-210`, `CLAUDE.md:272-276`). Their visible sections are `Policies & Mandatory Rules`, `Security Requirements`, `Mandatory Skill Usage` (`$implementation-strategy`, `$implementation-final-review`, `$code-change-verification`, `$changeset-validation`, `$openai-knowledge`, `$pr-draft-summary`), `Documentation Change Verification Tiers` (Editorial/Content/Structural), `Work Status Reporting` (`RUNNING`/`COMPLETE`/`NEEDS_DECISION`), and `Git Worktree and Branch Safety` (`AGENTS.md:214-265`, `CLAUDE.md:278-331`).

`PLANS.md` defines an `ExecPlan` as a self-contained, living design document for a coding agent, with non-negotiable requirements (self-contained, living, novice-implementable, demonstrably working behavior, defined terms), strict single-fenced-`md` formatting, narrative milestones, and required `Progress` / `Surprises & Discoveries` / `Decision Log` / `Outcomes & Retrospective` sections (`PLANS.md:399-463`).

`SECURITY.md` requires reporting suspected vulnerabilities privately through OpenAI's Coordinated Vulnerability Disclosure Policy, never in public issues/PRs, with affected package/version, expected security property, synthetic reproduction, and sanitized logs (`SECURITY.md:926-939`). In-scope packages are `@openai/agents`, `@openai/agents-core`, `@openai/agents-openai`, `@openai/agents-realtime`, `@openai/agents-extensions`, plus repo-owned examples, dependencies, scripts, workflows, and publication (`SECURITY.md:943-951`).

## Workspace and lockfile
`pnpm-workspace.yaml` verbatim workspace list (`pnpm-workspace.yaml:874-879`):

```yaml
packages:
  - packages/*
  - examples/*
  - docs

nodeLinker: hoisted
```

Other exact settings (`pnpm-workspace.yaml:881-919`):

| Key | Value |
|---|---|
| `allowBuilds` | `@tailwindcss/oxide`, `cbor-extract`, `esbuild`, `protobufjs`, `sharp`, `better-sqlite3`, `@prisma/client`, `@prisma/engines`, `prisma` |
| `overrides` | `@types/node: 22.19.13`, `xcode@3.0.1>uuid: ^11.1.1`, `express@4.22.2>qs: ^6.16.0`, `body-parser@1.20.6>qs: ^6.16.0`, `@hey-api/json-schema-ref-parser@1.4.2>js-yaml: 4.3.2`, `@blaxel/core@0.2.82>toml: 4.2.0`, `prisma@7.10.0>mysql2: 3.23.1`, `@prisma/config@7.10.0>deepmerge-ts: 8.0.2` |
| `publishBranch` | `main` |
| `minimumReleaseAge` | `10080` |
| `minimumReleaseAgeExclude` | `openai@7.2.0` |
| `blockExoticSubdeps` / `strictDepBuilds` | `true` / `true` |
| `patchedDependencies` | `@prisma/adapter-better-sqlite3@7.10.0: patches/@prisma__adapter-better-sqlite3@7.10.0.patch` |

`pnpm-lock.yaml` (20599 lines) begins with `lockfileVersion: '9.0'`, a root `pnpm: 12.6.0` package-manager entry, per-platform `@pnpm/exe.*` entries, `settings: { autoInstallPeers: true, excludeLinksFromLockfile: false }`, and the same overrides/patch as the workspace file (`pnpm-lock.yaml:517-695`); the chunk truncates the bulk importer/snapshot listing (`pnpm-lock.yaml:867-868`).

## TypeScript configuration
`tsc-multi.json` verbatim (`tsc-multi.json:964-978`):

```json
{
  "targets": [
    { "extname": ".js", "module": "commonjs", "moduleResolution": "node" },
    { "extname": ".mjs", "module": "esnext" }
  ],
  "projects": [
    "packages/agents-core/tsconfig.json",
    "packages/agents-openai/tsconfig.json",
    "packages/agents-realtime/tsconfig.json",
    "packages/agents/tsconfig.json",
    "packages/agents-extensions/tsconfig.json"
  ]
}
```

Root `tsconfig.json` sets `target: ESNext`, `lib: [ES2018]`, `module: ESNext`, `moduleResolution: node`, `noUncheckedSideEffectImports: true`, `declaration: true`, `sourceMap: true`, `stripInternal: true`, `esModuleInterop: true`, `forceConsistentCasingInFileNames: true`, `strict: true`, `noUnusedLocals: true`, `skipLibCheck: true` (`tsconfig.json:1017-1107`).

`tsconfig.examples.json` sets `target: ES2017`, `lib: [ES2018, DOM]`, `module: ESNext`, `moduleResolution: node`, plus `declaration`, `sourceMap`, `stripInternal`, `esModuleInterop`, `forceConsistentCasingInFileNames`, `strict`, `noUnusedLocals`, `skipLibCheck` (`tsconfig.examples.json:984-998`). `tsconfig.test.json` maps `@openai/agents-core`, `@openai/agents-core/_shims`, and `@openai/agents-core/_shims/config` to `./src` shims, includes `src/**/*.ts` and `test/**/*.ts`, and excludes `dist/**` (`tsconfig.test.json:1118-1130`).

## Test and local-registry configuration
`vitest.config.ts` imports workspace helpers `assertReviewOptionalFilesExist`, `isReviewTestProfile`, `reviewOptionalFilesForRoot`, `recommendedTestWorkers`, `createWorkspacePackageAliases`, `readWorkspacePackages` (`vitest.config.ts:1166-1175`), wires `setupFiles: helpers/tests/console-guard.ts` and `globalSetup: helpers/tests/setup.ts` (`vitest.config.ts:1191-1194`), and defines projects for each workspace package plus `financial-research-agent-example`, `realtime-react-native-example`, `ai-sdk-ui-example`, and a root `workspace-test-config` project with an explicit `include` list of helper/script/docs/example tests (`vitest.config.ts:1214-1300`). The exported config sets `NODE_ENV=test`, maps `review`/`full`/`watch` modes to `OPENAI_AGENTS_TEST_PROFILE`, forces `CI=1` outside watch, uses `pool: threads` with computed `maxWorkers`, `allowOnly` in watch mode, and global v8 coverage with `include: ['packages/**/src/**/*.ts']` and `exclude: ['**/*.d.ts', 'packages/**/test/**', 'packages/**/dist/**']` (`vitest.config.ts:1302-1330`).

`vitest.integration.config.ts` verbatim (`vitest.integration.config.ts:1336-1346`):

```ts
import { defineConfig } from 'vitest/config';

process.env.NODE_ENV = 'test';

export default defineConfig({
  test: {
    include: ['./integration-tests/*.test.ts'],
    globalSetup: './integration-tests/_helpers/setup.ts',
    hookTimeout: 120_000,
  },
});
```

`verdaccio-config.yml` verbatim (`verdaccio-config.yml:1134-1157`):

```yaml
storage: .cache/verdaccio/storage
auth:
  htpasswd:
    file: .cache/verdaccio/htpasswd
uplinks:
  npmjs:
    url: https://registry.npmjs.org/
packages:
  '@openai/codex-sdk':
    access: $all
    publish: $all
    proxy: npmjs
  '@openai/codex':
    access: $all
    publish: $all
    proxy: npmjs
  '@openai/*':
    access: $all
    publish: $all
  '**':
    proxy: npmjs
log: { type: stdout, format: pretty, level: http }
```

Truncated in the source chunk: `AGENTS.md` after chunk line 266 (27478 more characters noted), `CLAUDE.md` after chunk line 332 (27478 more characters noted), `PLANS.md` after chunk line 512 (2213 more characters noted), `pnpm-lock.yaml` at chunk lines 867-868 (710366 more characters noted), and `tsconfig.json` at chunk lines 1111-1112 (827 more characters noted); only the visible excerpts above are claimed.

**Covers:** `.gitattributes`, `.gitignore`, `.prettierignore`, `.prettierrc`, `AGENTS.md`, `CLAUDE.md`, `eslint.config.mjs`, `PLANS.md`, `pnpm-lock.yaml`, `pnpm-workspace.yaml`, `SECURITY.md`, `tsc-multi.json`, `tsconfig.examples.json`, `tsconfig.json`, `tsconfig.test.json`, `verdaccio-config.yml`, `vitest.config.ts`, `vitest.integration.config.ts`
