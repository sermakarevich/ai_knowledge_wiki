> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Top-level-files

**In one sentence:** The repository-root files define monorepo-wide conventions for coverage, ignores, formatting, linting, dependency management, and contributor/security guidance.

## Key points

- `.coveragerc` excludes backend test and migration/vendor paths (`api/conftest.py`, `api/tests/*`, `api/migrations/*`, `api/core/rag/datasource/vdb/*`) from coverage measurement (`.coveragerc:9-14`).
- `.dockerignore` excludes build and cache artifacts (`**/node_modules`, `**/dist`, `**/.next`, `**/__pycache__`, `**/*.pyc`, `.git`, `.github`) while explicitly re-including `web/README.md` and `api/README.md` after ignoring `*.md` (`.dockerignore:20-34`).
- `AGENTS.md` defines the monorepo layout (`api/`, `web/`, `docker/`, `dify-agent/`, `cli/`, `e2e/`), requires backend commands via `uv run --project api <command>`, marks backend integration tests as CI-only, and restricts `docker/.env.example` to default-deploy variables with optional settings in `docker/envs/*.env.example` (`AGENTS.md:386-392`).
- `codecov.yml` tracks three flags (`web` → `web/`, `dify-ui` → `packages/dify-ui/`, `api` → `api/`) with `carryforward: true`, a 1% project threshold, and `removed_code_behavior: adjust_base` (`codecov.yml:409-433`).
- `eslint.config.mjs` restricts ESLint to non-code files (`globalIgnores([codeFiles])` with the note "code files are handled by Oxlint only"), scopes the project lint to `cli/`, `e2e/`, `packages/`, `sdks/nodejs-client`, `web/` plus root configs, and enforces JSON/YAML/TOML/Markdown/i18n rules (`eslint.config.mjs:636-667`, `eslint.config.mjs:698-893`).
- `lint.config.ts` is the explicit Oxlint baseline (`lintConfig` with `typeAware: true`, `typeCheck: true`, named `jsPlugins`, `jsxA11yRules`, and `hintContentRules`), with `ignorePatterns` excluding `api/**`, `docker/**`, `dify-agent/**`, `docs/**`, generated and vendor paths (`lint.config.ts:1122-1164`).
- `pnpm-workspace.yaml` defines a strict workspace (`catalogMode: strict`, `saveExact: true`, `engineStrict: true`, `trustPolicy: no-downgrade`, `verifyDepsBeforeRun: install`) over `web`, `e2e`, `sdks/nodejs-client`, `packages/*`, `cli`, with a pinned `catalog:` and `peerDependencyRules` allowing any `vite`/`vitest` (`pnpm-workspace.yaml:2316-2352`, `pnpm-workspace.yaml:2586-2592`).
- `vite.config.ts` wires `lintConfig` into `vite-plus`, defines staged hooks (Oxlint/ESLint/format for JS-TS-JSON-MD-YAML-TOML, `ruff format`/`ruff check` for `api/**` Python, `ruff` for `dify-agent/**` Python), and formatter options (`singleQuote: true`, `semi: false`, `sortPackageJson: true`) (`vite.config.ts:2639-2648`, `vite.config.ts:2701-2741`).

---

## Coverage, formatting and ignore rules

### `.coveragerc` (7 lines)

Verbatim excerpt (`.coveragerc:9-14`):

```ini
[run]
omit =
    api/conftest.py
    api/tests/*
    api/migrations/*
    api/core/rag/datasource/vdb/*
```

### `.editorconfig` (44 lines)

Sets `root = true` with LF endings, UTF-8, final newline, and trimmed trailing whitespace for `[*]` (`.editorconfig:43-50`). Per-language overrides (`.editorconfig:52-82`):

| Glob | Settings |
|---|---|
| `*.py` | `indent_size = 4`, `indent_style = space` |
| `*.{yml,yaml}` | `indent_style = space`, `indent_size = 2` |
| `*.toml` | `indent_size = 4`, `indent_style = space` |
| `*.{md,mdx}` | `trim_trailing_whitespace = false` |
| `*.{js,jsx,ts,tsx,mjs}` | `indent_style = space`, `indent_size = 2` |
| `package.json` | `indent_style = space`, `indent_size = 2` |
| `oxlint-suppressions.json` | `insert_final_newline = false` |

### `.gitattributes` (15 lines)

Forces LF line endings for shell scripts, generated TS, and skills (`.gitattributes:94-101`):

```gitattributes
*.sh      text eol=lf
*.generated.ts  text eol=lf
/skills/**      text=auto eol=lf
```

The comments state `.sh` scripts run from the container after `docker compose up -d` and CRLF would break Dash, while `*.generated.ts` must stay byte-identical so `pnpm tree:check` in CI does not trip (`.gitattributes:88-98`).

### `.gitignore` (273 lines)

Python bytecode/packaging/test artifacts (`__pycache__/`, `*.py[cod]`, `dist/`, `.coverage*`, `.pytest_cache/`) are ignored (`.gitignore:108-162`); environments (`.env`, `.venv`, `venv/`) are ignored with explicit negations keeping `!/cli/src/env/`, `!/cli/src/commands/env/` and `!/cli/scripts/lib/` (`.gitignore:216-229`); Docker runtime volumes (`docker/volumes/*`, `docker-legacy/volumes/*`), nginx/certs overrides, `sdks/python-client` build outputs, IDE/history caches, generated OpenAPI specs (`packages/contracts/openapi/`), and agent/benchmark attachments (`.roo/`, `/.claude/worktrees/`, `scripts/stress-test/reports/`, `.vitest-attachments/`, `web/.vitest-reports/`, `dify-agent-runtime/bin/`) are ignored (`.gitignore:266-378`).

## Repo guidance and security

### `AGENTS.md` (10 lines)

Verbatim layout claim (`AGENTS.md:386`):

> "Dify is an open-source platform for building LLM applications, agentic workflows, and RAG pipelines. This monorepo contains the backend API (`api/`), frontend application (`web/`), deployment assets (`docker/`), standalone agent backend (`dify-agent/`), CLI (`cli/`), and end-to-end suite (`e2e/`)."

Gotchas (`AGENTS.md:390-392`):

- Run backend commands through `uv run --project api <command>`.
- Backend integration tests are CI-only and are not expected to run locally.
- Keep `docker/.env.example` limited to variables required for a default Docker Compose deployment to start.

### `AUTHORS` (7 lines)

Lists six names with no roles or structure: `nite-knite`, `goocarlos`, `crazywoola`, `iamjoel`, `idsong`, `takatost` (`AUTHORS:398-403`).

### `SECURITY.md` (28 lines)

Vulnerability reports must go privately through `https://github.com/langgenius/dify/security/advisories/new`, never via public issues, discussions, or pull requests (`SECURITY.md:2602-2606`). Reports should include description, private reproduction steps, affected components/versions/configurations, impact, and suggested mitigation (`SECURITY.md:2608-2614`); public disclosure must wait until review and a fix/mitigation is available (`SECURITY.md:2620`); fixes ship through normal releases or appropriate channels (`SECURITY.md:2624`).

## Lint toolchain (ESLint / Oxlint / Knip)

### `eslint.config.mjs` (451 lines)

Migration tradeoff is explicit: "ESLint is intentionally restricted to non-code files" with the code-file glob `**/*.{js,cjs,mjs,jsx,ts,cts,mts,tsx}` ignored so Oxlint handles code (`eslint.config.mjs:459-667`). Project scope negates the global `**/*` ignore only for `cli/`, `e2e/`, `packages/`, `sdks/nodejs-client` (src/tests/package.json), `web/`, plus `eslint.config.mjs`, `lint.config.ts`, `package.json`, `pnpm-workspace.yaml`, `vite.config.ts` (`eslint.config.mjs:636-660`). Non-code rules enforced: strict `jsonc/*` checks, `package.json` `files` array sorting, `tsconfig` key/compiler-option ordering (`tsconfigCompilerOptionsOrder`), `pnpm/json-enforce-catalog` and `pnpm/json-prefer-workspace-settings`, YAML/TOML parsing and key-order rules, `pnpm-workspace.yaml` settings (`catalogMode: 'strict'`, `shellEmulator: true`, `trustPolicy: 'no-downgrade'`), Markdown heading/link/definition rules, and `web/i18n/locales/**/*.json` checks (`dify/consistent-placeholders`, `dify/i18n-flat-key`, `dify/no-extra-keys`, `jsonc/sort-keys`) (`eslint.config.mjs:698-893`).

### `lint.config.ts` (1588 lines, truncated in chunk)

Exports `hintContentRules` (shadcn `TooltipContent`/`InfotipContent` styling contracts for `^@langgenius/dify-ui/(tooltip|infotip)$`), `jsxA11yRules` (a11y rules as `error` with `anchor-ambiguous-text` and `control-has-associated-label` as `off`), and `lintConfig` (`categories.correctness: 'off'`, `env: { builtin, es2026, browser, node }`, `plugins: ['import', 'jsdoc', 'jsx-a11y', 'node', 'react', 'typescript', 'unicorn', 'vitest']`, `options: { typeAware: true, typeCheck: true }`) (`lint.config.ts:974-998`, `lint.config.ts:1032-1116`, `lint.config.ts:1122-1204`). Full rule bodies beyond chunk line ~1391 were truncated in the chunk (notably the `no-use-before-define` block onward), so remaining rule details are not covered here. Also reads `packages/dify-ui/package.json` and gates `better-tailwindcss` canonical-classes on `TAILWIND_CANONICAL_CLASSES === 'true'` (`lint.config.ts:970-972`).

### `knip.config.ts` (61 lines)

Knip workspace config targets only `web`, with `entry` covering `scripts/**`, `bin/**`, `tsslint.config.ts`, `dev-proxy.config.ts`, `plugins/eslint/index.js`, plus three Marketplace standalone files kept in production with the `!` suffix; `project` covers code/asset globs while excluding mocks, tests, stories, `.storybook`, `plugins`, `test`, and vitest setups; `ignore: ['public/**']`, `ignoreFiles: ['i18n/locale-resources/*.ts']`, `ignoreDependencies: ['@iconify-json/*', '@storybook/addon-onboarding']` (`knip.config.ts:909-936`). All rules are `error` except `binaries`/`devDependencies` at `warn` (`knip.config.ts:940-956`).

### `oxlint-suppressions.json` (4554 lines, truncated in chunk)

A per-file baseline mapping filenames to `{ "<rule>": { "count": N } }`, e.g. `packages/migrate-no-unchecked-indexed-access/.../migrate.ts` → `no-console: 11` and `web/__tests__/embedded-user-id-auth.test.tsx` → `typescript/no-explicit-any: 8` (`oxlint-suppressions.json:1399-1446`). Only the opening entries through `web/app/components/app/configuration/debug/types.ts` are visible in the chunk; the remainder (the bulk of the 4554 lines) was truncated, so no claims are made about entries beyond that point.

## Workspace, dependencies and build entry

### `pnpm-workspace.yaml` (285 lines)

Head settings (`pnpm-workspace.yaml:2309-2345`):

```yaml
autoDedupe: true
autoInstallPeers: false
blockExoticSubdeps: true
catalogMode: strict
catalogPrune: true
dedupeDirectDeps: true
engineStrict: true
resolutionMode: time-based
saveExact: true
shellEmulator: true
strictDepBuilds: true
trustPolicy: no-downgrade
verifyDepsBeforeRun: install
```

Workspace members are exactly `web`, `e2e`, `sdks/nodejs-client`, `packages/*`, `cli` (`pnpm-workspace.yaml:2346-2351`); `overrides:` pins vulnerable ranges (e.g. `esbuild@<0.28.1: ^0.28.2`, `ws@>=8.0.0 <8.20.1: ^8.22.0`, `solid-js: 1.9.15`) and the `catalog:` pins versions such as `next: 16.3.8`, `react: 19.3.0`, `typescript: npm:@typescript/typescript6@6.0.2`, `vite: npm:@voidzero-dev/vite-plus-core@1.1.0` (`pnpm-workspace.yaml:2352-2584`).

### `pnpm-lock.yaml` (18294 lines, truncated in chunk)

Shown portion records `lockfileVersion: '9.0'`, root `packageManagerDependencies` on `pnpm`/`@pnpm/exe` `12.6.0`, platform `snapshots:` for `@pnpm/exe`, `settings: { autoInstallPeers: false, excludeLinksFromLockfile: false }`, and the start of the `catalogs: default:` pin list (`pnpm-lock.yaml:1841-2033`). The chunk truncates after the early catalog entries (around `cn: 0.4.0`), so the remaining ~16k lines of resolved packages/snapshots are not covered here.

### `tsconfig.json` (5 lines)

Root config only extends and includes (verbatim, `tsconfig.json:2630-2633`):

```json
{
  "extends": "./packages/tsconfig/node.json",
  "include": ["*.ts"]
}
```

### `vite.config.ts` (105 lines)

Defines file-class variables `lintFiles`, `eslintFiles`, `formatOnlyFiles`, fix commands (`vp check --fix`, `vp fmt`, `eslint --fix`), `nonFrontendIgnores`, `generatedIgnores` (including `oxlint-suppressions.json` and vendored `web/public/emoji/emojibase-*/**`), and `formatterUnstableInputs = ['web/app/components/develop/template/*.mdx']` (`vite.config.ts:2642-2685`). The exported config sets `lint: lintConfig`, a cached `check:cached` task (`['vp check', 'eslint --concurrency=auto']` with cached env `CI`, `NODE_ENV`, `TAILWIND_CANONICAL_CLASSES`), per-pattern `staged` hooks, and `fmt` options (`singleQuote: true`, `semi: false`, grouped `sortImports` with `newlinesBetween: false`, `sortPackageJson: true`, Tailwind `sortTailwindcss` for `cn/clsx/cva/tw/twMerge` against `web/app/styles/globals.css`) (`vite.config.ts:2687-2741`).

### `codecov.yml` (26 lines) and `depot.json` (2 lines)

`codecov.yml` sets project status `target: auto`, `threshold: 1%`, `removed_code_behavior: adjust_base`, and the three `flags:` (`web`, `dify-ui`, `api`) each with `paths:` and `carryforward: true` (`codecov.yml:409-433`). `depot.json` is exactly `{"id":"smkxz53ddb"}` (`depot.json:439`).

**Covers:** `.coveragerc`, `.dockerignore`, `.editorconfig`, `.gitattributes`, `.gitignore`, `AGENTS.md`, `AUTHORS`, `codecov.yml`, `depot.json`, `eslint.config.mjs`, `knip.config.ts`, `lint.config.ts` (chunk-truncated), `oxlint-suppressions.json` (chunk-truncated), `pnpm-lock.yaml` (chunk-truncated), `pnpm-workspace.yaml`, `SECURITY.md`, `tsconfig.json`, `vite.config.ts`
