[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-level-files
**In one sentence:** Root-level metadata, environment defaults, ignore rules, formatter/linter/hook configs, and monorepo orchestration files define how the Trigger.dev repo is checked out, configured, built, tested, and released.
## Key points
- Local dev defaults live in `.env.schema` (201 lines) with `SESSION_SECRET`, `DATABASE_URL`, `REDIS_HOST/PORT`, `CLICKHOUSE_URL`, and `APP_ORIGIN` presets, while `.env.example` only documents optional local overrides (22-top-level-files.md:72, 22-top-level-files.md:98).
- Build ignores are split across `.dockerignore`, `.gitignore`, and `.gitattributes`, excluding `node_modules`, `dist`, `.turbo`, generated Prisma/tailwind output, and marking `pnpm-lock.yaml` and drizzle meta JSON as generated (22-top-level-files.md:17, 22-top-level-files.md:313, 22-top-level-files.md:303).
- Code quality is enforced by `.oxfmtrc.json` (printWidth 100, 2-space, no tabs), `.oxlintrc.json` (correctness plus custom `trigger/*` and `trigger-prisma/*` rules with per-path overrides), `lefthook.yml` (pre-push `oxfmt --check`, `oxlint`, `knip`), and `knip.ts` per-workspace entries (22-top-level-files.md:434, 22-top-level-files.md:472, 22-top-level-files.md:1347, 22-top-level-files.md:1240).
- Workspace membership and toolchain are pinned by `pnpm-workspace.yaml` (`packages/*`, `internal-packages/*`, `apps/**`, `docs`), `pnpm-lock.yaml` (lockfileVersion 9.0), `.nvmrc` (`v24.18.0`), and `turbo.json` pipeline (`build`, `dev`, `test`, `typecheck`) (22-top-level-files.md:2026, 22-top-level-files.md:1653, 22-top-level-files.md:428, 22-top-level-files.md:2388).
- Test orchestration spans `playwright.config.ts` (e2e dir `tests/e2e`, baseURL `http://localhost:3030`), `vitest.internal.config.ts` / `vitest.internal-reports.config.mjs`, `internal-test-projects.mts` (discovers `@internal/*` packages with `vitest` test scripts), and `test-timings.json` duration data (22-top-level-files.md:1588, 22-top-level-files.md:2517, 22-top-level-files.md:1198, 22-top-level-files.md:2202).
- Contributor and release rules live in `AGENTS.md` (pnpm 10.33.2 + Turborepo commands, vitest/testcontainers, changesets policy), `CHANGESETS.md` / `RELEASE.md` (changesets vs `.server-changes/` routing and CI release flow), `CLAUDE.md` (`@AGENTS.md`), `SECURITY.md`, and `DOCKER_INSTALLATION.md` (22-top-level-files.md:696, 22-top-level-files.md:965, 22-top-level-files.md:2058, 22-top-level-files.md:1044, 22-top-level-files.md:2099, 22-top-level-files.md:1058).
- Truncated in this chunk, contents not fully verified here: `AGENTS.md`, `ONBOARDING.md`, `pnpm-lock.yaml`, and `test-timings.json` (22-top-level-files.md:962, 22-top-level-files.md:1584, 22-top-level-files.md:2023, 22-top-level-files.md:2385).
---
## Environment defaults
Quoted verbatim from the chunk (22-top-level-files.md:72, 22-top-level-files.md:98):

`.env.example` (22 lines) is override-only documentation:
```bash
# Optional local overrides. Copy this file to .env.local, not .env.schema.
# Local defaults and configuration documentation live in .env.schema.
# Existing .env files still load; exported variables take precedence over files.
```

`.env.schema` (201 lines) holds local defaults plus sensitivity/type annotations:
```bash
SESSION_SECRET=abcdef1234
MAGIC_LINK_SECRET=abcdef1234
ENCRYPTION_KEY=ae13021afef0819c3a307ad487071c06 # Must be a random 16 byte hex string. You can generate an encryption key by running `openssl rand -hex 16` in your terminal
MANAGED_WORKER_SECRET=abcdef1234 # Must match the supervisor's MANAGED_WORKER_SECRET
LOGIN_ORIGIN=${APP_ORIGIN}
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/postgres?schema=public
DIRECT_URL=${DATABASE_URL}
```

| Variable | Default / note (verbatim) | Citation |
|---|---|---|
| `REMIX_APP_PORT` | `3030` | 22-top-level-files.md:123 |
| `APP_ORIGIN` | `http://localhost:${REMIX_APP_PORT}` | 22-top-level-files.md:129 |
| `ELECTRIC_ORIGIN` | `http://localhost:3060` | 22-top-level-files.md:131 |
| `CLICKHOUSE_URL` | `http://default:password@localhost:8123` | 22-top-level-files.md:137 |
| `EVENT_REPOSITORY_DEFAULT_STORE` | `clickhouse_v2` | 22-top-level-files.md:149 |
| `REDIS_HOST` / `REDIS_PORT` / `REDIS_TLS_DISABLED` | `"localhost"` / `"6379"` / `"true"` | 22-top-level-files.md:157 |
| `REALTIME_STREAMS_S2_BASIN` | `trigger-local` | 22-top-level-files.md:174 |
| `REALTIME_STREAMS_S2_ENDPOINT` | `http://localhost:4566/v1` | 22-top-level-files.md:177 |
| `DEPLOY_REGISTRY_HOST` | `localhost:5000` | 22-top-level-files.md:220 |
| `TZ` | `"UTC"` | 22-top-level-files.md:153 |

Second-stack offsets are documented as commented `COMPOSE_PROJECT_NAME`, `CONTAINER_PREFIX`, `POSTGRES_HOST_PORT`, `REDIS_HOST_PORT`, and matching URL/PORT vars (22-top-level-files.md:183).

## Ignore, attributes, and checkout metadata
- `.cursorignore` (6 lines) excludes `apps/proxy/`, `packages/rsc/`, `.changeset`, `.zed`, `.env`, and re-includes `!.env.example` (22-top-level-files.md:6).
- `.dockerignore` (51 lines) excludes `**/*.log`, `**/*.pem`, `**/.env*`, `**/dist`, `**/node_modules`, `apps/webapp/build`, `CHANGESETS.md`, `CONTRIBUTING.md`, `README.md`, `LICENSE`, and similar build/secret artifacts (22-top-level-files.md:17).
- `.gitignore` (97 lines) excludes `node_modules`, `.next/`, `dist`, vendored `packages/**/src/**/vendor`, generated tailwind CSS, local `.env*` (except `!.env.example` and `!.env.schema`), `.turbo`, `.worktrees/`, `.bench/`, and `observability-map.json` (22-top-level-files.md:313).
- `.gitattributes` (6 lines) marks drizzle meta JSON, `__snapshots__/*.snap`, and `pnpm-lock.yaml` as `linguist-generated=true` (22-top-level-files.md:303).
- `.gitmodules` (4 lines) registers submodule `internal-packages/otlp-importer/protos` at `https://github.com/open-telemetry/opentelemetry-proto.git` (22-top-level-files.md:414).
- `.nvmrc` pins `v24.18.0` (22-top-level-files.md:428); `.infisical.json` contains `{ "workspaceId": "63e5e42daf9a537ba8d9503c" }` (22-top-level-files.md:422); `depot.json` contains `{ "id": "g2k5ln95n6" }` (22-top-level-files.md:1050); `.vouch.yml` lists `edosrecki`, `GautamBytes`, `ConProgramming` (22-top-level-files.md:687).

## Format, lint, hooks, and dead code
- `.oxfmtrc.json` (34 lines): `"semi": true`, `"singleQuote": false`, `"printWidth": 100`, `"tabWidth": 2`, `"useTabs": false`, `"trailingComma": "es5"`, plus `ignorePatterns` for `pnpm-lock.yaml`, `tailwind.css`, `**/dist/`, `**/*.md`, and others (22-top-level-files.md:434).
- `.oxlintrc.json` (211 lines): `"correctness": "error"`, plugins `typescript`, `import`, `react`, `jsx-a11y`, custom `jsPlugins` `no-thrown-unawaited-redirect.mjs`, `runops-residency.mjs`, `prisma-in-filter.mjs`, `zod-imports.mjs`, and rules including `trigger/no-thrown-unawaited-redirect` and `trigger-prisma/no-unbounded-list-filter` with overrides for `apps/webapp/app/**`, `packages/core/src/**`, tests, and `internal-packages/tsql/**` (22-top-level-files.md:472).
- `lefthook.yml` (51 lines): `pre-commit` rejects `main` branch commits; `pre-push` runs `pnpm exec oxfmt --check .`, `pnpm exec oxlint .`, and `pnpm run knip` in parallel (22-top-level-files.md:1347).
- `knip.ts` (103 lines): `export default { tags: ["-knipignore"], treatConfigHintsAsErrors: true, ... } satisfies KnipConfig` with per-workspace `entry`, `ignoreDependencies`, `ignoreFiles`, and `ignoreBinaries` for root, `apps/webapp`, `packages/*`, and `internal-packages/*` (22-top-level-files.md:1240).

## Workspace, build, and test orchestration
- `pnpm-workspace.yaml` (28 lines) verbatim membership (22-top-level-files.md:2026):
```yaml
packages:
  - "packages/*"
  - "internal-packages/*"
  - "apps/**"
  - "docs"
  - "!packages/cli-v3/e2e/**"
```
with `catalog: typescript: 7.0.2`, `minimumReleaseAge: 4320`, `linkWorkspacePackages: false`, `preferWorkspacePackages: true` (22-top-level-files.md:2036).
- `pnpm-lock.yaml` (31381 lines, body truncated in chunk): `lockfileVersion: '9.0'`, `autoInstallPeers: true`, pinned `zod: 4.5.4`, catalog `typescript 7.0.2`, and `patchedDependencies` entries (22-top-level-files.md:1653).
- `turbo.json` (117 lines): `build.dependsOn: ["^build"]`, `dev`/`typecheck`/`test` tasks with `cache: false` where listed, and `globalEnv` including `DATABASE_URL`, `APP_ORIGIN`, `SESSION_SECRET`, `MAGIC_LINK_SECRET` (22-top-level-files.md:2388).
- `playwright.config.ts` (61 lines): `testDir: "./tests/e2e"`, `baseURL: "http://localhost:3030"`, chromium/firefox/webkit projects, `globalSetup: require.resolve("./tests/global.setup.ts")`, and `webServer` command `pnpm run --filter webapp dev` (22-top-level-files.md:1588).
- `internal-test-projects.mts` (38 lines) exports `getInternalTestProjects(monorepoRoot)` scanning `internal-packages` for `@internal/` manifests with a `test` script, and `getInternalTestReportConfig(monorepoRoot)` mapping them to `{ extends: false, configFile: false, test: { root, name } }` (22-top-level-files.md:1198).
- `vitest.internal.config.ts` (19 lines) builds projects via `getInternalTestProjects(__dirname)` with `DurationShardingSequencer`, `fileParallelism: false`, `maxWorkers: 1` (22-top-level-files.md:2517); `vitest.internal-reports.config.mjs` (4 lines) returns `getInternalTestReportConfig(import.meta.dirname)` (22-top-level-files.md:2509).
- `test-timings.json` (974 lines, body truncated in chunk) maps test file paths to durations, e.g. `"apps/webapp/app/components/code/StreamdownRenderer.test.ts": 172` (22-top-level-files.md:2202).
- `server.json` (32 lines) is the MCP server manifest: `"name": "io.github.triggerdotdev/trigger.dev"`, repository `subfolder: "packages/cli-v3"`, npm identifier `trigger.dev` version `4.0.3` with positional arg `mcp` (22-top-level-files.md:2166).

## Contributor guides and release policy
- `AGENTS.md` (302 lines, body truncated in chunk): pnpm 10.33.2 monorepo via Turborepo, `pnpm run docker` / `db:migrate` / `db:seed`, `typecheck` for `apps/*` and `internal-packages/*` vs `build` for `packages/*`, vitest with testcontainers and no mocks, `pnpm run format` / `lint:fix` / `knip`, single-version Zod pinning, and request-flow overview (22-top-level-files.md:696).
- `CLAUDE.md` (2 lines) contains only `@AGENTS.md` (22-top-level-files.md:1044).
- `CHANGESETS.md` (75 lines) and `RELEASE.md` (37 lines): package changes use `pnpm run changeset:add`; server-only changes use `.server-changes/` with `area: webapp | supervisor` and `type: feature | fix | improvement | breaking`; mixed PRs are covered by the changeset; CI `changesets-pr.yml` and `release.yml` automate versioning, npm publish, and unified GitHub releases (22-top-level-files.md:965, 22-top-level-files.md:2058).
- `SECURITY.md` (63 lines): report via GitHub Security tab or `security@trigger.dev`, CVSS 3.1 severity targets, 90-day coordinated-disclosure window, patches on latest release line only (22-top-level-files.md:2099).
- `DOCKER_INSTALLATION.md` (136 lines): Docker Compose plugin install for Linux/Windows/macOS and `docker compose version` verification before `pnpm run docker` (22-top-level-files.md:1058).
- `ONBOARDING.md` (222 lines, body truncated in chunk): design takeover for PR #4344 hosted webhooks, covering four dashboard surfaces under `/webhooks` and local setup via `feat/hosted-webhook-ingress` (22-top-level-files.md:1402).

**Covers:** `.cursorignore`, `.dockerignore`, `.env.example`, `.env.schema`, `.gitattributes`, `.gitignore`, `.gitmodules`, `.infisical.json`, `.nvmrc`, `.oxfmtrc.json`, `.oxlintrc.json`, `.vouch.yml`, `AGENTS.md`, `CHANGESETS.md`, `CLAUDE.md`, `depot.json`, `DOCKER_INSTALLATION.md`, `internal-test-projects.mts`, `knip.ts`, `lefthook.yml`, `ONBOARDING.md`, `playwright.config.ts`, `pnpm-lock.yaml`, `pnpm-workspace.yaml`, `RELEASE.md`, `SECURITY.md`, `server.json`, `test-timings.json`, `turbo.json`, `vitest.internal-reports.config.mjs`, `vitest.internal.config.ts`
