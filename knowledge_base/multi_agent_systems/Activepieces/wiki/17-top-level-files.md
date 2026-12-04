> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-level-files
**In one sentence:** The repository root defines workspace-wide ignores, editor/lint/format baselines, dev/prod environment defaults, container entrypoints, TypeScript path aliases, and the Turbo task pipeline plus agent/security/contributor guides.
## Key points
- Secret-ignore files `.agentignore`, `.claudeignore`, and `.cursorignore` each exclude only `.env` and `.env.*` (`.agentignore:1`, `.claudeignore:1`, `.cursorignore:1`).
- Local dev defaults in `.env.dev` select `AP_DB_TYPE=PGLITE`, `AP_QUEUE_MODE=MEMORY`, `AP_PIECES_SYNC_MODE=NONE`, `AP_DEV_PIECES="google-sheets,store"`, and a `dev-secret-please-change-in-production` JWT secret (`.env.dev:4`, `.env.dev:5`, `.env.dev:14`, `.env.dev:17`).
- Production template `.env.example` leaves `AP_API_KEY`, `AP_ENCRYPTION_KEY`, `AP_JWT_SECRET`, and `AP_POSTGRES_PASSWORD` blank, defaults `AP_EXECUTION_MODE=UNSANDBOXED`, and gates `AP_OPENAI_API_KEY` behind `AP_TOOL_SEARCH_ENABLED=false` (`.env.example:5`, `.env.example:21`, `.env.example:29`, `.env.example:33`).
- Lint baselines ban `lodash`/`lodash/*` imports via `no-restricted-imports` error in `.eslintrc.json`, warn on unused imports and `any`, and ignore `node_modules` plus `deploy` (`.eslintrc.json:4`, `.eslintrc.json:11`, `.eslintignore:1`).
- The container entrypoint `docker-entrypoint.sh` defaults `AP_CONTAINER_TYPE=WORKER_AND_APP` and `AP_PORT=80`, auto-generates a 100-year `WORKER`-type `AP_WORKER_TOKEN` with `jsonwebtoken` when `AP_JWT_SECRET` is set, and runs `packages/server/api/dist/src/bootstrap.js` and/or `packages/server/worker/dist/src/bootstrap.js` per mode (`docker-entrypoint.sh:7`, `docker-entrypoint.sh:14`, `docker-entrypoint.sh:28`).
- `Dockerfile.worker` builds a minimal one-worker image from `node:24.14.0-bullseye-slim` with `bun v1.4.0`, `deno v2.9.3`, esbuild-bundled `worker.js`, `AP_CONTAINER_TYPE=WORKER`, and `AP_DENO_PATH=/usr/local/bin/deno` (`Dockerfile.worker:9`, `Dockerfile.worker:41`, `Dockerfile.worker:58`).
- `turbo.json` runs uncached `build`/`lint`/`test` tasks with `dependsOn: ["^build"]`, per-package `web#build`, `api#build`, `@activepieces/engine#build` outputs, and persistent `dev`/`serve` tasks (`turbo.json:31`, `turbo.json:44`, `turbo.json:110`).
- Truncated in the chunk and not fully covered here: `.all-contributorsrc` (2264 lines), `AGENTS.md` (267 lines), `CLAUDE.md` (273 lines), and `tsconfig.base.json` (2184 lines) — only their visible heads are cited below (chunk `17-top-level-files.md:455`, `:1007`, `:1125`, `:1843`).
---
## Ignore files
Covers `.agentignore`, `.claudeignore`, `.cursorignore`, `.dockerignore`, `.gcloudignore`, `.gitignore`, `.eslintignore`, `.prettierignore`.

Secret ignores, verbatim (`.agentignore:1`):
```
.env
.env.*
```
`.claudeignore:1` and `.cursorignore:1` contain the identical two lines.

`.dockerignore:1` excludes build/VCS/IDE artifacts:
```
.angular
.dockerignore
**/.env
.git
.gitattributes
.github
.history
.idea
*.log
*.md
.vscode
builds
deploy
dev
Dockerfile
dist
**/dist
docs
**/node_modules
```
`.gcloudignore:1` is the same list minus dotfiles plus `benchmark`. `.eslintignore:1` contains only `node_modules` and `deploy`. `.prettierignore:1` excludes `/dist`, `/coverage`, `.angular`, `/.nx/cache`, `/.nx/workspace-data`.

`.gitignore:1` (110 lines) additionally excludes `.claude/worktrees/`, `.zap/reports/`, `pieces-cache-db-*.sqlite`, `.evlog/`, dev artifacts (`.firecrawl/`, `.claude/launch.json`, `CONTEXT.md`), `dist`, `tmp`, `.turbo/`, `builds`, `node_modules`, IDE files (with `!.vscode/settings.json`, `!.vscode/tasks.json`, `!.vscode/launch.json`, `!.vscode/extensions.json` allow-listed), `.DS_Store`, `.pnpm-store`, `.npm-cache`, `scratch.md`, `.env*`, `.chat-eval/`, `.security-triage/`, `.turbo`, Playwright outputs (`/test-results/`, `/playwright-report/`), and `deploy/terraform/**/.terraform/` plus `*.tfstate` files.

## Editor and formatter baselines
Covers `.editorconfig`, `.prettierrc`.

`.editorconfig:1`:
```
root = true
[*]
charset = utf-8
indent_style = space
insert_final_newline = true
trim_trailing_whitespace = true
[*.md]
max_line_length = off
trim_trailing_whitespace = false
```
`.prettierrc:1` sets exactly one option: `{ "singleQuote": true }` (`.prettierrc:2`).

## Environment defaults
Covers `.env.dev`, `.env.example`.

`.env.dev:1` dev stack:
```
AP_API_KEY="api-key"
AP_CACHE_PATH="./dev/cache"
AP_CONFIG_PATH="./dev/config"
AP_DB_TYPE=PGLITE
AP_DEV_PIECES="google-sheets,store"
AP_ENVIRONMENT="dev"
AP_FRONTEND_URL="http://localhost:4200"
AP_LOG_LEVEL=debug
AP_LOG_PRETTY=true
AP_QUEUE_MODE=MEMORY
AP_TELEMETRY_ENABLED=false
AP_TRIGGER_DEFAULT_POLL_INTERVAL=1
AP_WEBHOOK_TIMEOUT_SECONDS=30
AP_PIECES_SYNC_MODE=NONE
AP_WEBHOOK_URL="http://localhost:3000"
AP_LOAD_TRANSLATIONS_FOR_DEV_PIECES=false
AP_JWT_SECRET=dev-secret-please-change-in-production
AP_QUEUE_UI_ENABLED=true
AP_QUEUE_UI_USERNAME=admin
AP_QUEUE_UI_PASSWORD=admin
```
Plus a hardcoded `AP_WORKER_TOKEN` JWT marked `## Test Local Only` (`.env.dev:23`).

| `.env.example` variable | Default | Notes (`.env.example:1`) |
|---|---|---|
| `AP_ENGINE_EXECUTABLE_PATH` | `dist/packages/engine/main.js` | (`.env.example:3`) |
| `AP_API_KEY` | empty, `## Random Long Password (Optional for community edition)` | (`.env.example:5`) |
| `AP_ENCRYPTION_KEY` | empty, `## 256 bit encryption key, 32 hex character` | (`.env.example:8`) |
| `AP_JWT_SECRET` | empty, `## JWT Secret` | (`.env.example:11`) |
| `AP_ENVIRONMENT` / `AP_FRONTEND_URL` | `prod` / `http://localhost:8080` | (`.env.example:13`) |
| `AP_POSTGRES_DATABASE/HOST/PORT/USERNAME` | `activepieces` / `postgres` / `5432` / `postgres` | (`.env.example:17`) |
| `AP_EXECUTION_MODE` | `UNSANDBOXED` | (`.env.example:21`) |
| `AP_REDIS_HOST` / `AP_REDIS_PORT` | `redis` / `6379` | (`.env.example:22`) |
| `AP_FLOW_TIMEOUT_SECONDS` / `AP_TELEMETRY_ENABLED` | `600` / `true` | (`.env.example:24`) |
| `AP_TEMPLATES_SOURCE_URL` | `https://cloud.activepieces.com/api/v1/flow-templates` | (`.env.example:26`) |
| `AP_TOOL_SEARCH_ENABLED` / `AP_OPENAI_API_KEY` | `false` / empty; key funds catalog backfill, reindex, and queries, else falls back to platform key then keyword-only | (`.env.example:29`) |

## Lint configuration
Covers `.eslintrc.base.json`, `.eslintrc.json`.

`.eslintrc.base.json:1` sets `"root": true`, `"ignorePatterns": ["**/*"]`, empty rules for `*.ts/*.tsx/*.js/*.jsx`, `plugin:@typescript-eslint/recommended` plus `unused-imports/no-unused-imports: warn` for TS, with `varsIgnorePattern`/`argsIgnorePattern: "^_"` and `no-explicit-any: warn`. `.eslintrc.json:1` extends that and adds an `error` on `no-restricted-imports` with `patterns: ["lodash", "lodash/*"]` (`.eslintrc.json:4`), `no-extra-semi: error` handling split between `@typescript-eslint` and base rules, and a `jest: true` env for `*.spec.*` files (`.eslintrc.json:43`).

## Toolchain and registry pins
Covers `.npmrc`, `.nvmrc`, `bunfig.toml`, `commitlint.config.js`, `depot.json`, `.mcp.json`, `crowdin.yml`, `.typos.toml`, `knip.json`, `skills-lock.json`.

```ini
@activepieces:registry=https://registry.npmjs.org/
//registry.npmjs.org/:_authToken=${NPM_TOKEN}
legacy-peer-deps=true
save-exact=true
```
(`.npmrc:1`). `.nvmrc:1` pins `v24.14.0`. `bunfig.toml:1` sets `linker = "isolated"` and `minimumReleaseAge = 259200 # 3 days, in seconds` (`bunfig.toml:3`). `commitlint.config.js:1` is `module.exports = { extends: ['@commitlint/config-conventional'] }`. `depot.json:1` is `{"id":"du7O4b0e8P"}`. `.mcp.json:1` registers one HTTP server `craftspace-activepieces` at `https://craftspace.app/mcp/activepieces` (`.mcp.json:4`).

`crowdin.yml:1` maps `packages/web/public/locales/en/translation.json` to `/packages/web/public/locales/%two_letters_code%/translation.json` as `i18next_json`, and `packages/pieces/**/**/src/i18n/translation.json` to `%two_letters_code%.json` as `json`, with `preserve_hierarchy: 1` and `commit_message: New Crowdin translations %original_file_name% (%language%)`.

`.typos.toml:1` sets `extend-exclude` to `.git/`, `**/database/**`, `packages/ui/core/src/locale/`, `packages/pieces/community/wedof/src/`, `ignore-hidden = false`, extends ignore regexes for 34-char tokens and the `referal`/`FO Language` literals, and maps identifiers `crazyTweek`, `optin_ip`, `Github -> GitHub` (`.typos.toml:20`).

`knip.json:1` scopes to workspace `packages/web` with entries `src/polyfills.ts`, `src/features/*/index.ts`, `vite-plugins/**`, `scripts/**`, `test/**`; ignores `src/components/ui/**`, `src/components/prompt-kit/**`, dependencies `tw-animate-css`/`tailwindcss`, binaries `dwebp`/`sips`/`cwebp`; and ignores workspaces `packages/pieces/**`, `packages/cli`, `packages/tests-e2e`, `packages/ee/embed-sdk`, `packages/server/**`, `packages/core/**` with `ignoreExportsUsedInFile: true`.

`skills-lock.json:1` pins four skills: `analyze-logs`, `build-audit-logs`, `review-logging-patterns` from `evlog.dev` (`well-known`) and `mcp-builder` from `anthropics/skills` (`github`, `skills/mcp-builder/SKILL.md`), each with `version: 1` and a `computedHash`.

## Local compose stacks
Covers `docker-compose.dev.yml`, `docker-compose.test.yml`.

`docker-compose.dev.yml:1` defines `db` as `postgres:14.4` (`POSTGRES_DB: activepieces`, user `postgres`, password `A79Vm5D4p2VQHOp2gd5`, volume `postgres_data:/var/lib/postgresql/data`, port `5432:5432`) and `redis` as `redis:7.0.7` (volume `redis_data:/data`, port `6379:6379`). `docker-compose.test.yml:1` reuses those via `extends: file: docker-compose.dev.yml` for `postgres`/`redis`, and defines `app` extending `service: app` with `user: "${UID}:${GID}"` running `npm_config_cache=/usr/src/app/.npm-cache turbo run test --filter=api` (`.docker-compose.test.yml:2`).

## Container runtime
Covers `docker-entrypoint.sh`, `Dockerfile.worker`.

`docker-entrypoint.sh:1` behavior: passes through args with `exec "$@"` when `$# > 0`; defaults `AP_CONTAINER_TYPE="${AP_CONTAINER_TYPE:-WORKER_AND_APP}"` and `AP_PORT="${AP_PORT:-80}"` (`docker-entrypoint.sh:7`); auto-generates `AP_WORKER_TOKEN` via `node -e` signing `{ id: crypto.randomUUID(), type: 'WORKER' }` with `HS256`, `keyid: '1'`, `issuer: 'activepieces'`, `expiresIn: '100y'` when unset and `AP_JWT_SECRET` exists (`docker-entrypoint.sh:14`); sets `APP_SCRIPT="packages/server/api/dist/src/bootstrap.js"` and `WORKER_SCRIPT="packages/server/worker/dist/src/bootstrap.js"` (`docker-entrypoint.sh:28`); `case "$AP_CONTAINER_TYPE"` runs `APP` (app only), `WORKER` (worker only), or `WORKER_AND_APP` (both with `trap ... TERM INT` and a `kill -0` supervision loop), else exits `Unknown AP_CONTAINER_TYPE` (`docker-entrypoint.sh:33`).

`Dockerfile.worker:1` header states the unified-worker model: one worker = one sandbox = one job at a time, engine child forked in-process (`SANDBOX_CODE_ONLY`: node child + `isolated-vm`), horizontal scaling at 0.5 CPU / 1 GB, esbuild-bundled single file, no workspace `node_modules`, lazy AI-SDK graph via dynamic import. Stage 1 pins `bullseye` apt to `snapshot.debian.org` `20260825T000000Z`, installs `python3 g++ build-essential curl ca-certificates unzip git`, fetches `bun v1.4.0` (x64-baseline / aarch64) and `deno v2.9.3`, installs `node-gyp typescript@4.9.4 esbuild@0.25.0` globally, runs `bun install --frozen-lockfile`, then bundles `packages/server/worker/src/bootstrap.ts` with `--bundle --platform=node --format=cjs --target=node20 --external:isolated-vm --external:bufferutil --external:utf-8-validate --external:esbuild --outfile=/out/worker.js` (`Dockerfile.worker:52`). Stage 2 installs only `ca-certificates procps`, sets `AP_CONTAINER_TYPE=WORKER`, `AP_CACHE_BASE_PATH=/tmp/cache`, `AP_DENO_PATH=/usr/local/bin/deno`, and ships `/node_modules/isolated-vm`, `worker.js`, `dist/packages/engine`, and `package.json` (for `apVersionUtil` version gate) with `ENTRYPOINT ["node", "worker.js"]` (`Dockerfile.worker:64`).

## Agent and contributor guides (partially truncated)
Covers `AGENTS.md`, `CLAUDE.md`, `.all-contributorsrc`.

Visible heads of `AGENTS.md:1` and `CLAUDE.md:1` both describe Activepieces as an open-source AI-first workflow automation platform (400+ pieces, MCP support) and state non-obvious rules: multi-tenant filtering by `projectId`/`platformId` (`AGENTS.md:5`), editions `ce`/`ee`/`cloud` via `AP_EDITION` with EE extending CE via `hooksFactory` and never importing `src/app/ee/` in CE (`AGENTS.md:6`), `POST`-for-mutations/never-`PUT`/`PATCH` HTTP, per-endpoint `securityAccess`, `*-side-effects.ts` separation, `distributedLock`/BullMQ/`FOR UPDATE SKIP LOCKED` for multi-server, `sanitizeObjectForPostgresql()`, and thin-vs-thick `packages/core/*` boundaries (`AGENTS.md:12`). Coding-convention excerpts pin workspace-local npm deps (root `dependencies` only `jsonwebtoken`, exact pins, `bun install` for lockfile sync), no `any`/casts/deprecated APIs, `tryCatch` Go-style errors, Zod-i18n messages, and turbo-only commands (`npm start`, `npm run dev`, `npm run lint-dev`; never `nx`) (`AGENTS.md:42`). Full bodies beyond the visible heads are cut in the chunk (chunk `:1007`, `:1125`); claims above use only the visible portion.

`.all-contributorsrc:1` (2264 lines, body cut at chunk `:455`) configures `projectName: activepieces`, `repoType: github`, `contributorsPerLine: 7`, `imageSize: 100`, `commit: false`, `skipCi: true`, `commitConvention: angular`, files `["README.md"]`, with per-contributor `login`/`name`/`avatar_url`/`profile`/`contributions` entries (e.g. `ShahedAlMashni: plugin`, `AbdulTheActivePiecer/maintenance`, `mabumusa1/projectManagement`).

## TypeScript path aliases (truncated)
Covers `tsconfig.base.json`.

`tsconfig.base.json:1` (2184 lines, body cut at chunk `:1843`) sets `compileOnSave: false`, `target: es2015`, `module: esnext`, `lib: ["es2022", "dom"]`, `moduleResolution: node`, `experimentalDecorators` + `emitDecoratorMetadata`, `baseUrl: "."`, and a `paths` map starting with `@activepieces/core-utils -> packages/core/utils/src/index.ts`, `@activepieces/core-formula`, `@activepieces/core-piece-types`, `@activepieces/core-execution`, `@activepieces/ee-auth`, `@activepieces/engine -> packages/server/engine/src/main.ts`, then per-piece aliases such as `@activepieces/piece-0codekit -> packages/pieces/community/0codekit/src/index.ts` and `@activepieces/piece-approval -> packages/pieces/core/approval/src/index.ts` (`tsconfig.base.json:18`).

## Turbo pipeline
Covers `turbo.json`.

`turbo.json:1` passes through `AP_EDITION`, `AP_DB_TYPE`, Postgres/Redis hosts/ports/credentials, `LOG_*`/`AP_LOG_*`, SMTP vars, `AP_TOOL_SEARCH_ENABLED`, `AP_OPENAI_API_KEY`, `AP_PIECES_SYNC_MODE` via `globalPassThroughEnv`.

| Task | `dependsOn` / outputs | Notes (`turbo.json:31`) |
|---|---|---|
| `build` | `^build`, no cache | inputs `src/**`, `tsconfig*.json`, `package.json`, excludes `*.spec.ts`/`*.test.ts`/`vitest.config.*` |
| `web#build` | `^build`, outputs `../../dist/packages/web/**`, no cache | adds `vite.config.*` inputs |
| `api#build` | `^build`, outputs `dist/**`, no cache | same spec/test exclusions |
| `@activepieces/engine#build` | no deps, outputs `../../../dist/packages/engine/**` | adds `esbuild.config.mjs` |
| `ee-embed-sdk#bundle` | no deps, outputs `../../../dist/packages/ee/embed-sdk/**` | inputs include `webpack.config.js` |
| `bundle` | `build` + `@activepieces/cli#build`, outputs `dist/index.bundle.js`, `dist/package.json` | — |
| `@activepieces/engine#test` | `build` + piece builds (`piece-http`, `piece-data-mapper`, `piece-approval`, `piece-webhook`, `piece-delay`) | outputs `coverage/**` |
| `lint` | `^build` | inputs `src/**`, `test/**`, `scripts/**`, both `.eslintrc.json` files |
| `test` / `test-unit` / `test-ce` / `test-ee` / `test-cloud` / `check-migrations` / `db-migration` | `build` (`test*` uncached) | — |
| `dev` / `serve` | no deps, `cache: false`, `persistent: true` | `serve` also `dependsOn: ^build` |

## Security policy
Covers `SECURITY.md`.

`SECURITY.md:1` asks for private reports via the GitHub **Security** tab (`Report a vulnerability`), no automated scanners without a sandbox (`security@activepieces.com`), own-account testing, and coordinated disclosure via the Security Advisory Response playbook; promises a 7-business-day response, no legal action when rules are followed, and confidential handling with reporter credit (`SECURITY.md:31`). Out-of-scope list (`SECURITY.md:7`) includes clickjacking without sensitive actions, unauthenticated/logout/login CSRF, MITM/physical-access attacks, DoS, content spoofing without an attack vector, email spoofing, missing DNSSEC/CAA/CSP headers, non-sensitive cookie flags, deadlinks, `UNSANDBOXED` mode in trusted-operator deployments, special-character inputs without an exploitable sink, capability-token URLs (webhook/resume/signed file) without a demonstrated disclosure path, and high-entropy-identifier guessing such as `nanoid` without a disclosure source.

**Covers:** `.agentignore`, `.all-contributorsrc` (truncated in chunk after ~30 contributor entries — remaining content not covered), `.claudeignore`, `.cursorignore`, `.dockerignore`, `.editorconfig`, `.env.dev`, `.env.example`, `.eslintignore`, `.eslintrc.base.json`, `.eslintrc.json`, `.gcloudignore`, `.gitignore`, `.mcp.json`, `.npmrc`, `.nvmrc`, `.prettierignore`, `.prettierrc`, `.typos.toml`, `AGENTS.md` (truncated in chunk — only visible head covered), `bunfig.toml`, `CLAUDE.md` (truncated in chunk — only visible head covered), `commitlint.config.js`, `crowdin.yml`, `depot.json`, `docker-compose.dev.yml`, `docker-compose.test.yml`, `docker-entrypoint.sh`, `Dockerfile.worker`, `knip.json`, `SECURITY.md`, `skills-lock.json`, `tsconfig.base.json` (truncated in chunk after per-piece alias heads — remaining ~68000 chars not covered), `turbo.json`
