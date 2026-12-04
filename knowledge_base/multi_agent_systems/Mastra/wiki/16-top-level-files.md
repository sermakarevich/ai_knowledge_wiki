[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-level-files
**In one sentence:** Root-level files define the monorepo's review automation, ignore rules, workspace/dependency policy, formatting/lint, TypeScript build, and test orchestration.
## Key points
- `.coderabbit.yaml` enables automatic reviews with assertive profile, ELI5 summary header, and per-path instructions for changesets, schema validation, and connect-provider smoke tests (`.coderabbit.yaml:87-88`, `.coderabbit.yaml:20-21`, `.coderabbit.yaml:44-84`).
- `AGENTS.md` / `CLAUDE.md` set repository guidance: Turborepo pnpm workspace, strict TypeScript, colocated Vitest tests, schema-vs-`execute` validation split, and narrowest `pnpm --filter` builds (`AGENTS.md:5-12`).
- `.gitignore` excludes build outputs, env files, local DBs, `.turbo`/`.next`, `.mastra`/`.factory`, `.mastracode` plans, `.worktrees`, and throwaway `*.local.*` probes (`.gitignore:1-7`, `.gitignore:31-51`, `.gitignore:286-313`).
- `pnpm-workspace.yaml` declares workspace globs, shared `catalog`, `patchedDependencies`, `packageExtensions`, supply-chain gates (`blockExoticSubdeps`, `trustPolicy: no-downgrade`, `minimumReleaseAge`), and overrides (`pnpm-workspace.yaml:1-35`, `pnpm-workspace.yaml:1240-1254`, `pnpm-workspace.yaml:1364-1367`).
- `renovate.json` centralizes dependency automation with `rangeStrategy: bump`, weekday schedule, lock-file maintenance, path ignores, and grouped/automerge package rules (`renovate.json:3-6`, `renovate.json:22-30`, `renovate.json:45-48`).
- `turbo.json` plus root `vitest.config.ts` orchestrate builds/tests: `build` depends on `^build` with `dist/**` outputs, and root Vitest discovers per-package configs via `PROJECT_GLOBS` with `EXCLUDED_DIRS` and nested-project expansion (`turbo.json:7-13`, `vitest.config.ts:8-18`, `vitest.config.ts:21-41`).
- Formatting/lint/TS roots pin conventions: `oxfmt`/`prettier` (`printWidth: 120`, LF, single quotes), `stylelint-config-standard-scss`, `oxlint.config.ts` plugin/category rules, and strict root `tsconfig.json` vs emit-only `tsconfig.build.json` (` .oxfmtrc.json:3-11`, `.prettierrc:1-9`, `tsconfig.json:4-24`, `tsconfig.build.json:3-12`).
---
## Review automation — `.coderabbit.yaml`
Auto-review, summaries, and tool gates for PRs:

```yaml
language: en-US
early_access: false
enable_free_tier: true
reviews:
  profile: assertive
  high_level_summary: true
  high_level_summary_instructions: |
    Start the summary with an "ELI5" (Explain Like I'm 5) section at the very top ...
```

| Key | Value / behavior |
|---|---|
| `reviews.auto_review.enabled` | `true` with `auto_incremental_review: true` (`.coderabbit.yaml:87-89`) |
| `reviews.auto_review.ignore_usernames` | `daneatmastra`, `dane-ai-mastra[bot]` (`.coderabbit.yaml:94-96`) |
| `reviews.abort_on_close` | `true` (`.coderabbit.yaml:85`) |
| `reviews.path_instructions[0].path` | `.changeset/*.md` — changeset style, frontmatter, user-outcome rules (`.coderabbit.yaml:44-60`) |
| `reviews.path_instructions[1].path` | `**/*.{ts,tsx}` — schema-backed contract validation in `inputSchema`/`outputSchema`, not inline `execute` (`.coderabbit.yaml:63-69`) |
| `reviews.path_instructions[2].path` | `packages/connect/src/providers/**` — requires smoke-test scenario, alphabetical registration, full tool coverage, `runId` lifecycle, `try/catch` cleanup with `log.error`, `probeTool()` justification, live pass count (`.coderabbit.yaml:70-84`) |
| `finishing_touches` | `docstrings.enabled: true`, `unit_tests.enabled: true` (`.coderabbit.yaml:97-101`) |
| `pre_merge_checks` | `docstrings`/`title`/`description`/`issue_assessment` in `warning` mode (`.coderabbit.yaml:102-112`) |
| `tools` | `shellcheck`, `markdownlint`, `biome`, `yamllint`, `gitleaks`, `checkov`, `eslint`, `actionlint`, `semgrep`, `oxc`, `checkmake`, `osvScanner`, etc. all `enabled: true` (`.coderabbit.yaml:114-164`) |
| `chat.integrations.linear.usage` / `knowledge_base` | `auto` usage; web search, code guidelines (`**/AGENTS.md`, `**/CLAUDE.md`), learnings/issues/PRs/MCP scopes (`.coderabbit.yaml:165-191`) |

## Git behavior — `.gitattributes`, `.gitignore`
```text
patches/*.patch -text
```
`.gitattributes:1` forces patches to stay text (no CRLF normalization).

`.gitignore` groups (`.gitignore:1-103`):

| Group | Entries |
|---|---|
| Build/test output | `node_modules`, `dist/`, `.turbo`, `.next`, `**/*.d.ts.map`, `test-output.log`, `**/coverage/**`-adjacent `test-outputs/` |
| Env/secrets | `.env`, `.env.local`, `.env.*.local`, `.secrets`, `.npmrc`, `serviceAccount.json` |
| Local state/DBs | `.mastra`, `*.db*`, `*.duckdb*`, `*.sqlite*`, `memory.db*`, `.dev/db/*`, `.factory/`, `.local/` |
| IDE/scratch | `.vscode/`, `.idea/`, `.history/`, `.worktrees/`, `*.local.mjs`, `*.local.ts` |
| MastraCode plans | `.mastracode/*` ignored except `plans/`, `commands/gh-*.md`, `skills/*/SKILL.md`, `shared/`, `resources/` allowlist |

## Project identity — `.mastra-project.json`
```json
{
  "projectId": "ae68feda-c5e2-4637-a148-4d0a020b5de5",
  "projectName": "shipyard",
  "projectSlug": "shipyard",
  "organizationId": "org_01KPRK1TA1J73YAV6ARRZYFM66"
}
```
(`.mastra-project.json:1-7`)

## Repo guidance — `AGENTS.md`, `CLAUDE.md`
`CLAUDE.md:1` is a single indirection:

```text
@AGENTS.md
```

`AGENTS.md:1-18` verbatim essentials:
- `Unless asked, don't inspect reference or modify examples.`
- `Use the most-specific AGENTS.md; for package work, read packages/<name>/AGENTS.md first.`
- `Turborepo pnpm workspace; packages use strict TypeScript; Vitest tests are colocated.`
- Schema rule: `put deterministic input/output constraints ... in schemas, not execute. Keep runtime/external checks ... in execute.`
- `Use literal model names/IDs from docs/src/plugins/remark-model-tokens/models.ts`
- `Prefer targeted pnpm --filter or pnpm turbo build --filter commands`
- `Fresh clone: pnpm install, then build relevant dependencies.`
- `Features/new packages need docs ... After code changes, read @.mastracode/commands/changeset.md.`
- `Architecture: packages/core/src; mastra/ config/DI; agent/, tools/, memory/, workflows/, storage/`

## Contributor workflow — `DEVELOPMENT.md`
Prerequisites: Node `v22.19.0+` (or `v24.11.0+`), pnpm `v11.21.0+`, optional Docker (`DEVELOPMENT.md:7-9`). Setup (`DEVELOPMENT.md:15-24`):

```bash
git clone https://github.com/mastra-ai/mastra.git
cd mastra
corepack enable
pnpm run setup
```

| Command group | Commands |
|---|---|
| OOM fallback | `NODE_OPTIONS="--max-old-space-size=4096" pnpm build` (`DEVELOPMENT.md:42-46`) |
| Build groups | `pnpm build`, `build:packages`, `build:deployers`, `build:combined-stores`, `build:speech`, `build:clients` (`DEVELOPMENT.md:50-56`) |
| Build singles | `build:core`, `build:cli`, `build:deployer`, `build:rag`, `build:memory`, `build:evals`, `build:docs-mcp` (`DEVELOPMENT.md:58-64`) |
| Iterate | `pnpm turbo watch build --filter="@mastra/core"`; test in `examples/agent` with `pnpm install --ignore-workspace` then `pnpm mastra:dev` (`DEVELOPMENT.md:76-111`) |
| Test | `pnpm test`, `test:core`, `test:cli`, `test:rag`, `test:memory`, `test:evals`, `test:clients`, `test:combined-stores`, `test:watch` (`DEVELOPMENT.md:116-136`) |
| Test env | `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`/`GOOGLE_GENERATIVE_AI_API_KEY`, `COHERE_API_KEY`/`PINECONE_API_KEY`, `CLOUDFLARE_ACCOUNT_ID`/`CLOUDFLARE_API_TOKEN`, `DB_URL=postgresql://postgres:postgres@localhost:5432/mastra` + `pnpm run dev:services:up` (`DEVELOPMENT.md:138-162`) |
| Contribute | branch, `pnpm test`, `pnpm changeset`, PR with `Fixes #1234`, address Coderabbit/Mastra Platform comments (`DEVELOPMENT.md:165-190`) |

## Formatting and lint — `.oxfmtrc.json`, `.prettierrc`, `.stylelintrc.json`, `oxlint.config.ts`
Shared print config (`.oxfmtrc.json:3-11`, `.prettierrc:1-9`):

| Option | Value |
|---|---|
| `endOfLine` | `lf` |
| `semi` | `true` |
| `singleQuote` | `true` |
| `tabWidth` / `useTabs` | `2` / `false` |
| `trailingComma` | `all` |
| `bracketSpacing` | `true` |
| `printWidth` | `120` |
| `arrowParens` | `avoid` |
| `sortTailwindcss` (oxfmt only) | `true` |

`.stylelintrc.json:1-12` extends `stylelint-config-standard-scss` and ignores Tailwind/at-rules `source, theme, import, plugin, custom-variant, layer, apply, utility` under `scss/at-rule-no-unknown`.

`oxlint.config.ts` (`oxlint.config.ts:1-218`):

```ts
import { defineConfig } from 'oxlint';
export default defineConfig({
  plugins: ['import', 'unicorn', 'react', 'typescript', 'vitest'],
  categories: { correctness: 'off' },
  env: { builtin: true, browser: true, node: true },
```

| Rule | Setting |
|---|---|
| `no-restricted-globals` | `['error', 'global']` (`oxlint.config.ts:39`) |
| `no-warning-comments` | `error` on `FIXME` anywhere (`oxlint.config.ts:41-47`) |
| `import/no-duplicates` | `error`, `prefer-inline: false` (`oxlint.config.ts:48-53`) |
| `unicorn/prefer-node-protocol` | `error` (`oxlint.config.ts:54`) |
| `no-console` (ts/js) | `error`, allow `warn, error, info, table, time, timeEnd, dir` (`oxlint.config.ts:61-68`) |
| `typescript/consistent-type-imports` | `prefer: type-imports`, `separate-type-imports` (`oxlint.config.ts:102-109`) |
| `no-restricted-imports` | source files may not import `tests/__tests__/*.test.*/*.spec.*` (`oxlint.config.ts:127-138`) |
| test override | relaxes ~40 `typescript/*` rules; turns `no-console`/`no-debugger` off; `vitest/no-focused-tests: error` (`oxlint.config.ts:140-215`) |

Ignore list includes `dist`, `coverage`, `node_modules`, `examples`, `docs`, `explorations`, `e2e-tests`, `templates`, `ee` (`oxlint.config.ts:22-36`).

## Workspace and dependencies — `pnpm-workspace.yaml`, `pnpm-lock.yaml`
Workspace globs (`pnpm-workspace.yaml:1-35`): `mastracode/*`, `docs`, `packages/*`, `packages/_vendored/*`, `packages/_internals/*`, `embedders/*`, `agent-sdks/*`, `deployers/*`, `stores/*`, `browser/*`, `code-mode/*`, `voice/*`, `workflows/*`, `workspaces/*`, `signals/*`, `server-adapters/*`, `pubsub/*`, `client-sdks/*`, `integrations/*`, `auth/*`, `observability/*`, `channels/*`, plus explorations/e2e fixtures. Also `enableGlobalVirtualStore: true` (`pnpm-workspace.yaml:38`).

Shared `catalog` pins (`pnpm-workspace.yaml:40-54`): `typescript ^7.0.2`, `zod ^4.6.4`, `vitest 4.1.11`, `react/react-dom ^19.2.5`, `tsx ^4.23.1`, `oxfmt 0.59.0`, plus `catalogs.ts6.typescript ^6.0.3`.

Supply-chain gates (`pnpm-workspace.yaml:1364-1367`):

```yaml
blockExoticSubdeps: true
trustPolicy: no-downgrade
trustPolicyIgnoreAfter: 43200 # 30 days
minimumReleaseAge: 1440 # 1 day
```

`minimumReleaseAgeExclude` allowlists immediate install of `@mastra/*`, `@internal/*`, `mastra`, `create-mastra`, `mastracode`, and pinned security bumps (`pnpm-workspace.yaml:1368-1487`). `overrides` pin `bson 7.2.0`, `@types/node 22.19.15`, `cookie >=1.1.1 <2`, `better-auth ^1.6.26`, and long security floors for `axios`, `tar`, `hono`, `undici`, `zod`, etc. (`pnpm-workspace.yaml:1509-1553`). `packageExtensions` make undeclared runtime imports explicit (e.g. `zod` for server-filesystem, `typescript` for Stryker/Madge, `tslib` for Daytona SDK) (`pnpm-workspace.yaml:1277-1362`). `patchedDependencies` maps 11 packages to `patches/*.patch` (`pnpm-workspace.yaml:1264-1275`).

`pnpm-lock.yaml` header observed: `lockfileVersion: '9.0'`, `autoInstallPeers: true`, `catalogs` for `default`/`ts6`, large `overrides` block, `packageExtensionsChecksum`, `patchedDependencies` hashes, per-importer specs (`pnpm-lock.yaml:1-10`, `pnpm-lock.yaml:1155-1168`). Full importer/package snapshot was truncated in the chunk (see Covers note).

## Dependency automation — `renovate.json`
```json
{
  "$schema": "https://docs.renovatebot.com/renovate-schema.json",
  "gitAuthor": "Dane - AI (Mastra) <199639756+daneatmastra@users.noreply.github.com>",
  "rangeStrategy": "bump"
}
```
(`renovate.json:1-4`). Core policy (`renovate.json:5-33`): extends `dependencyDashboard`, `maintainLockFilesWeekly`, `semanticCommits`, `automergeDisabled`, `disablePeerDependencies`, `ignoreModulesAndTests`, `replacements:all`, `group:monorepos`, `group:recommended`; `prConcurrentLimit: 30`; `postUpdateOptions: [pnpmDedupe]`; `rebaseWhen: conflicted`; majors need dashboard approval; `schedule: before 6am every weekday`; vulnerability alerts grouped as `security updates`; weekly Wednesday lock maintenance with automerge.

`ignorePaths` (`renovate.json:36-44`): `docs/**`, `explorations/**`, `.github/scripts`, `templates/**`, `**/_examples/**`, `.claude/skills/**/assets/**/package.json`, `e2e-tests/**/template/package.json`.

Representative `packageRules` (`renovate.json:45-100+`): examples disabled except `zod` (catalog sync); `engines` disabled; npm `minimumReleaseAge: 3 days`; `@types/node` majors off / minor+patch automerge; GitHub Actions and Docker grouped with digest pinning; AI SDK majors disabled outside examples; React/Mastra/Build-tools/Schema/Cloudflare/AWS groups with scoped automerge; standalone `--ignore-workspace` projects (kitchen-sink, memory/agent-builder/MCP integration tests) get own branch prefix + `pnpmDedupe`. Remainder of the rules list was truncated in the chunk.

## TypeScript, Turbo, Vitest roots — `tsconfig*.json`, `turbo.json`, `vitest.*.ts`
Root `tsconfig.json:3-26` is strict, no-emit, for `eslint.config.js` only:

```json
{
  "compilerOptions": {
    "strict": true, "noEmit": true, "target": "ES2020",
    "module": "ES2022", "moduleResolution": "bundler",
    "noUnusedLocals": true, "noUnusedParameters": true,
    "noUncheckedIndexedAccess": true, "checkJs": true
  },
  "include": ["eslint.config.js"]
}
```

`tsconfig.build.json:3-13` flips to emit declarations only (`emitDeclarationOnly`, `declaration`, `declarationMap`, `module ESNext`, `target ES2022`). `tsconfig.node.json:3-32` targets `es2022`/`Preserve`/`noEmit` with `verbatimModuleSyntax`, `moduleDetection: force`, `lib: [ES2023]`, `types: [node]`.

`turbo.json:1-49`:

| Task | Config |
|---|---|
| `build` | `dependsOn: [^build]`, outputs `dist/**`, `.next/**` minus cache, `outputLogs: new-only` |
| `lint`, `lint:fix`, `//#lint:format`, `//#format:oxfmt` | no deps, no cache |
| `typecheck` | `dependsOn: [^build]` |
| `dev` / `@mastra/playground-ui#dev` | `cache: false`, `persistent: true`, depend on `^build` |
| `futureFlags.affectedUsingTaskInputs` | `true` |

`vitest.config.observability.ts:1-13` loads root `.env` and scopes to `projects: ['observability/*']`. Root `vitest.config.ts:1-41` discovers projects from `PROJECT_GLOBS` (packages, stores, deployers, voice, server-adapters, client-sdks, auth, observability, pubsub, signals, workflows, code-mode, integrations, channels, browser, workspaces, agent-sdks, mastracode), skips `EXCLUDED_DIRS` (`packages/_config`, `_types-builder`, `_vendored`, test-utils, `observability/_examples`, `mastracode/web`), throws on empty glob matches, treats `workspaces/*` as unit-only (excludes `*.integration.test.ts`), and expands nested `test.projects` via Vite's `loadConfigFromFile` with `./<projectDir>` root fallback.

**Covers:** `.coderabbit.yaml`, `.gitattributes`, `.gitignore`, `.mastra-project.json`, `.oxfmtrc.json`, `.prettierrc`, `.stylelintrc.json`, `AGENTS.md`, `CLAUDE.md`, `DEVELOPMENT.md`, `oxlint.config.ts`, `tsconfig.json`, `tsconfig.build.json`, `tsconfig.node.json`, `turbo.json`, `vitest.config.ts`, `vitest.config.observability.ts`, plus truncated `pnpm-lock.yaml` (61403 lines; chunk cuts after `overrides`/`patchedDependencies`/importer header, ~2.27M chars omitted), `pnpm-workspace.yaml` (606 lines; chunk cuts mid-`overrides` list, ~12.9k chars omitted), `renovate.json` (489 lines; chunk cuts mid-`packageRules`, ~5.4k chars omitted) — contents beyond the cut are not described.
