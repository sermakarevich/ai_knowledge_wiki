> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# top-level-files

**In one sentence:** The repository root files define how Langflow is configured, reviewed, built, tested, released, and deployed — not what it does at runtime.

## Key points

- `.env.example` (221 lines) is the template for every `LANGFLOW_*` runtime setting, covering database URL, cache type, auth, rate limiting, and SSRF protection (`.env.example:234`) — copy it to `.env` and never commit `.env` (`.env.example:237`).
- `.pre-commit-config.yaml` (126 lines) enforces ruff, biome, secret detection, migration validation, and custom guards (no `os.environ` writes in components, no leaked exception text, extension router trust) on every commit (`.pre-commit-config.yaml:918`).
- `.coderabbit.yaml` (207 lines) configures automated review with `profile: chill`, pre-merge test-coverage checks, and per-path test instructions for backend pytest, frontend Jest, and Playwright (`.coderabbit.yaml:6`).
- `AGENTS.md` (244 lines) is the authoritative agent guide: Python 3.10–3.14 with `uv >=0.4`, Node >=20.19.0, and `make` orchestration, plus the `langflow → langflow-core → langflow-base → lfx` dependency direction (`AGENTS.md:1729`).
- `BUNDLE_API.md` (569 lines) freezes the stable extension-bundle contract (`BUNDLE_API_VERSION = 1`) with a CI gate requiring a `## Changelog` entry on any in-scope surface change (`BUNDLE_API.md:1977`).
- `RELEASE.md` (192 lines) defines the release-when-ready cadence with `main` + temporary `release-X.Y.Z` RC branches, squash-and-merge, `v`-prefixed SemVer tags, and LFX major.minor compatibility (`RELEASE.md:3793`).
- `render.yaml` (25 lines) pins the one-click Render deployment to `./docker/render.Dockerfile` on branch `main` with a `/health_check` probe and SQLite-on-disk defaults (`render.yaml:3990`).

---

## Review, lint, and secret-scanning automation

`.coderabbit.yaml` (207 lines, `.coderabbit.yaml:6`) sets `language: en-US`, `reviews.profile: chill`, and `auto_review.enabled: true` limited to `release-.*` base branches (`.coderabbit.yaml:9`, `.coderabbit.yaml:41`):

```yaml
reviews:
  profile: chill
  request_changes_workflow: false
  high_level_summary: true
```

Its `pre_merge_checks.custom_checks` (`.coderabbit.yaml:54`) define four gates — "Test Coverage for New Implementations" (`mode: "error"`) plus "Test Quality and Coverage", "Test File Naming and Structure", and "Excessive Mock Usage Warning" (`mode: "warning"`) (`.coderabbit.yaml:56`, `.coderabbit.yaml:65`, `.coderabbit.yaml:74`, `.coderabbit.yaml:85`). Test-path conventions are explicit: `test_*.py` for backend, `*.test.ts(x)` under `src/frontend/src` for Jest + React Testing Library, `*.spec.ts` under `src/frontend/tests` for Playwright (`.coderabbit.yaml:62`, `.coderabbit.yaml:206`).

`.pre-commit-config.yaml` (126 lines, `.pre-commit-config.yaml:918`) runs `ruff check`/`ruff format` on Python, `biome check` on frontend sources, and `detect-secrets --baseline .secrets.baseline` (`.pre-commit-config.yaml:936`, `.pre-commit-config.yaml:1018`, `.pre-commit-config.yaml:1008`). Backend-specific guards include Alembic expand-contract validation, bare-name uniqueness and append-only checks for the extension migration table, the `BUNDLE_API.md` changelog gate, extension router-trust scanning, a ban on `os.environ` writes in components, and a ban on rendering caught exceptions in log calls on the flow execution path (`.pre-commit-config.yaml:950`, `.pre-commit-config.yaml:965`, `.pre-commit-config.yaml:971`, `.pre-commit-config.yaml:977`, `.pre-commit-config.yaml:983`, `.pre-commit-config.yaml:989`, `.pre-commit-config.yaml:995`).

`.secrets.baseline` (7388 lines, `.secrets.baseline:1048`) records `detect-secrets` v1.5.0 plugin/filter configuration and known-false-positive hashes; **the chunk truncates this file after the first entries (`.secrets.baseline:1430`), so per-secret entries beyond Alembic/flow JSON hashes are not covered here.**

## Ignore, exclusion, and line-ending rules

`.dockerignore` (12 lines, `.dockerignore:217`) excludes `src/frontend/node_modules`, `src/frontend/build`, coverage/test-results/playwright-report artifacts, and Python caches/venvs from the Docker context (`.dockerignore:220`, `.dockerignore:228`).

`.gitattributes` (36 lines, `.gitattributes:555`) normalizes text to `eol=lf`, forces CRLF only for `*.sln`, and marks image/audio/vector extensions as binary (`.gitattributes:559`, `.gitattributes:582`, `.gitattributes:585`).

`.gitignore` (318 lines, `.gitignore:596`) excludes `.env`/`.env.test`, Node/Python build outputs, coverage, editor caches, `langflow.db`, `*.db*`, `*.mcp.json`, `sso-config.yaml`, and local-only `AGENTS.md`/`CLAUDE.local.md` files (`.gitignore:685`, `.gitignore:855`, `.gitignore:883`, `.gitignore:895`, `.gitignore:897`).

## Runtime configuration template (.env.example)

`.env.example` (221 lines, `.env.example:234`) is explicitly "do not change" / "do not commit `.env`" guidance (`.env.example:237`). Key settings:

| Variable | Default / example in template | Chunk ref |
|---|---|---|
| `LANGFLOW_DATABASE_URL` | `sqlite:///./langflow.db` | `.env.example:259` |
| `LANGFLOW_CACHE_TYPE` | `async` \| `memory` \| `redis` (plus `LANGFLOW_REDIS_*`) | `.env.example:326` |
| `LANGFLOW_API_KEY_SOURCE` | `db` (default) \| `env` via `LANGFLOW_API_KEY` | `.env.example:354` |
| `LANGFLOW_RATE_LIMIT_PER_MINUTE` | positive int, default 5 | `.env.example:369` |
| `LANGFLOW_PUBLIC_FLOW_RATE_LIMIT_PER_MINUTE` | positive int, default 20 | `.env.example:376` |
| `LANGFLOW_RATE_LIMIT_STORAGE_URI` | `memory://` default, `redis://host:port` for multi-server | `.env.example:382` |
| `LANGFLOW_RATE_LIMIT_TRUST_PROXY` | `false` default; warns it also flips uvicorn proxy-header trust | `.env.example:389` |
| `LANGFLOW_SSRF_PROTECTION_ENABLED` | `false` default; `LANGFLOW_SSRF_ALLOWED_HOSTS` allowlist applies only when true | `.env.example:407` |
| `LANGFLOW_MCP_COMPOSER_ENABLED` | `true` default | `.env.example:421` |
| `LANGFLOW_AUTO_LOGIN` / `LANGFLOW_SUPERUSER(_PASSWORD)` / `LANGFLOW_ENABLE_SUPERUSER_CLI` | login and superuser bootstrap controls | `.env.example:336` |
| `LANGFLOW_HOST` / `LANGFLOW_PORT` / `LANGFLOW_WORKERS` / `LANGFLOW_LOG_*` / `LANGFLOW_FRONTEND_PATH` / `LANGFLOW_OPEN_BROWSER` / `LANGFLOW_REMOVE_API_KEYS` / `LANGFLOW_STORE_ENVIRONMENT_VARIABLES` | server, logging, and packaging toggles | `.env.example:288` |
| MCP session tuning (`LANGFLOW_MCP_SESSION_CLEANUP_INTERVAL` default 120, `IDLE_TIMEOUT` default 400, `MAX_SESSIONS_PER_SERVER` default 10) | commented tuning block | `.env.example:426` |

## Frontend lint config (.eslintrc.json)

`.eslintrc.json` (91 lines, `.eslintrc.json:459`) extends `eslint:recommended`, `react/recommended`, `prettier/recommended`, and `storybook/recommended` with `@typescript-eslint/parser` over `tsconfig.json` + `tsconfig.node.json` (`.eslintrc.json:463`, `.eslintrc.json:474`). Enforced rules include `complexity` max 15, 2-space `indent`, `no-await-in-loop`, and `react/react-in-jsx-scope: 0` (`.eslintrc.json:500`, `.eslintrc.json:506`, `.eslintrc.json:519`, `.eslintrc.json:520`).

## Coverage policy (codecov.yml)

`codecov.yml` (115 lines, `codecov.yml:2635`) sets `require_ci_to_pass: false` and per-flag aspirational targets: backend 55% (threshold 5%), frontend 10% (threshold 1%), lfx 60% (threshold 5%), patch default 40% (threshold 5%) (`codecov.yml:2638`, `codecov.yml:2656`, `codecov.yml:2665`, `codecov.yml:2676`, `codecov.yml:2687`). Flags map to `src/backend/`, `src/frontend/`, `src/lfx/` with `carryforward: true`, and migrations/tests/build artifacts/`__init__.py`/LFX components are ignored (`codecov.yml:2702`, `codecov.yml:2732`).

Coverage table (verbatim targets):

| Scope | `target` | `threshold` |
|---|---|---|
| backend | 55% | 5% |
| frontend | 10% | 1% |
| lfx | 60% | 5% |
| patch default | 40% | 5% |

## Agent and contributor guides

`AGENTS.md` (244 lines, `AGENTS.md:1729`) requires Python 3.10–3.14, `uv >=0.4`, Node.js >=20.19.0 with npm v10.9+, and `make` (`AGENTS.md:1740`). Core commands (verbatim, `AGENTS.md:1748`):

```bash
make init              # Install all dependencies + pre-commit hooks
make run_cli           # Build and run Langflow (http://localhost:7860)
make run_clic          # Clean build and run (use when frontend issues occur)
make backend           # FastAPI on port 7860 (terminal 1)
make frontend          # Vite dev server on port 3000 (terminal 2)
```

Component development uses `LFX_DEV=1 make backend` (all modules) or `LFX_DEV=mistral,openai make backend` (subset), and version bumps go through `make patch v=1.5.0` touching `pyproject.toml`, `src/backend/base/pyproject.toml`, and `src/frontend/package.json` (`AGENTS.md:1763`, `AGENTS.md:1944`). The monorepo map (`src/backend/base/langflow`, `src/frontend`, `src/langflow-core`, `src/bundles`, `src/lfx`) and the `langflow → langflow-core → langflow-base → lfx` dependency direction are stated at `AGENTS.md:1795`. The authorization/RBAC plugin design (OSS pass-through default-off via `LANGFLOW_AUTHZ_ENABLED=false`, `ensure_*_permission` guards, `(subject, domain, object, action)` enforcement shape) is documented at `AGENTS.md:1836`.

`CLAUDE.md` (7 lines, `CLAUDE.md:2624`) only re-exports `@AGENTS.md` and `@.claude/CLAUDE.md` and notes the repo uses `AGENTS.md` as the agent-context standard (`CLAUDE.md:2627`).

`DEVELOPMENT.md` (279 lines, `DEVELOPMENT.md:3235`) walks through fork/clone/upstream setup, `make init` (`install_backend` + `install_frontend` + `uvx pre-commit install`), `make backend` (port 7860, `/health` → `{ "status": "ok" }`) plus `make frontend` (Vite port 3000), and Docusaurus docs on port 3001 (`DEVELOPMENT.md:3247`, `DEVELOPMENT.md:3297`, `DEVELOPMENT.md:3343`, `DEVELOPMENT.md:3417`). **The chunk truncates the end of this file (`DEVELOPMENT.md:3488`), so closing commit/rebase guidance is not covered here.**

`AGENTS-example.md` (493 lines) and `DESIGN.md` (753 lines) are both present but **truncated in the chunk** (`AGENTS-example.md:1726`, `DESIGN.md:3232`): only the example guide's philosophy/SOLID/file-structure/error-handling headings and the design token system's color/typography/component sections (e.g. `primary: "#000000"`, Inter/JetBrains Mono/Chivo type scale, button/card/badge/dialog/select/tab/checkbox/switch/alert tokens at `DESIGN.md:2754`) are visible, so their full contents are not covered here.

## Extension contract (BUNDLE_API.md)

`BUNDLE_API.md` (569 lines, `BUNDLE_API.md:1977`) declares the stable bundle surface paired with integer `BUNDLE_API_VERSION` in `lfx.extension.manifest`, where manifests list compat via `lfx.compat: ["1"]` and mismatches fail install with `version-constraint-unsatisfied` (`BUNDLE_API.md:1986`). The v0 surface tables cover the `Component` base class, `lfx.io` inputs/`Output`, `Data`/`DataFrame`/`Message` schema types, manifest/loader/discovery/reload symbols (`load_extension`, `load_extension_bundles`, `BundleRegistry`, `POST /api/v1/extensions/{id}/bundles/{name}/reload`), typed errors (`ExtensionError`, `ERROR_CODES`), authoring CLIs (`lfx extension validate|schema|init|dev|list|reload`), and migration symbols (`MigrationEntry`, `MigrationTable`, `migrate_flow_payload`) (`BUNDLE_API.md:2001`). Out of scope for v0 are `services`, `routes`, `hooks`, `starter_projects`, `userConfig`, and multi-bundle manifests (`BUNDLE_API.md:2123`). **The chunk truncates the changelog section (`BUNDLE_API.md:2235`), so only the visible v0 freeze note (`BUNDLE_API_VERSION = 1`) and pilot-bundle notes are covered here.**

## Release process and CI analysis

`RELEASE.md` (192 lines, `RELEASE.md:3793`) sets a 4–6 week release-when-ready cadence: OSS QA RC (~1 week) → Desktop QA RC (~1 week) → coordinated release with 24h post-release monitoring, with PyPI (`langflow`, `langflow-base`, `lfx`, `langflow-sdk`) and Docker (`langflow`, `langflow-backend`, `langflow-frontend`, `langflow-ep`, `langflow-base`) artifacts published by workflow (`RELEASE.md:3798`, `RELEASE.md:3808`, `RELEASE.md:3840`). Branch rules are `main` (squash-and-merge) plus temporary `release-X.Y.Z` RC branches rebased onto `main` and merged back `--ff-only`, with regressions reviewed in `regressions/X.Y.x.yaml` before tagging (`RELEASE.md:3859`, `RELEASE.md:3866`, `RELEASE.md:3883`, `RELEASE.md:3898`). Tags must be SemVer with a `v` prefix, RCs as `vX.Y.Z-rc.N` (`RELEASE.md:3921`). LFX shares the `X.Y` line with Langflow per the "LFX X.Y.N ↔ Flow from Langflow X.Y.M" contract, bumped together via `make patch v=X.Y.Z`, with LFX-only patches cut by `scripts/release-lfx.sh` and users advised to pin `lfx~=X.Y.0` (`RELEASE.md:3930`, `RELEASE.md:3939`, `RELEASE.md:3949`, `RELEASE.md:3955`).

`ci-skip-analysis.md` (381 lines, `ci-skip-analysis.md:2238`) analyzes whether pre-release builds can skip the 45–60 min CI suite: it recommends an opt-in `skip_ci` workflow input (default `false`, justification required) because cross-platform install/start tests already catch critical failures, while production releases must never skip (`ci-skip-analysis.md:2241`, `ci-skip-analysis.md:2425`, `ci-skip-analysis.md:2527`).

## Frontend build and packaging stubs

`Makefile.frontend` (304 lines, `Makefile.frontend:3491`) defines `FRONTEND_DIR = src/frontend` with install (`install_frontend`, `install_frontendci`, `install_frontendc`), build (Vite build copied into `src/backend/base/langflow/frontend`), dev (`run_frontend` on port 3000), Jest unit-test, Playwright e2e/a11y, Storybook, and `help_frontend` targets (`Makefile.frontend:3497`, `Makefile.frontend:3508`, `Makefile.frontend:3529`, `Makefile.frontend:3546`, `Makefile.frontend:3597`, `Makefile.frontend:3726`, `Makefile.frontend:3747`). **The chunk truncates the help-text tail (`Makefile.frontend:3756`), so trailing help lines are not covered here.**

`package-lock.json` (30 lines, `package-lock.json:3759`) is a root `lockfileVersion: 3` stub naming the package `langflow` with a single dev dependency `@types/node ^25.5.0` (`package-lock.json:3762`).

## Deploy, supply-chain, and security disclosures

`render.yaml` (25 lines, `render.yaml:3990`):

```yaml
services:
  - type: web
    name: langflow
    runtime: docker
    dockerfilePath: ./docker/render.Dockerfile
    healthCheckPath: /health_check
```

It tracks `main` with `autoDeploy: false`, serves port 10000, persists `/app/data`, and defaults `LANGFLOW_DATABASE_URL` to `sqlite:////app/data/.cache/langflow/langflow.db` (`render.yaml:4000`, `render.yaml:4002`, `render.yaml:4005`, `render.yaml:4014`).

`SECURITY.md` (15 lines, `SECURITY.md:4019`) scopes the policy to all public `langflow-ai` projects, ships fixes in the next minor or an on-demand patch, forbids public-issue disclosure, and routes reports to HackerOne (`https://hackerone.com/ibm`) with a 7-business-day response target (`SECURITY.md:4022`, `SECURITY.md:4026`, `SECURITY.md:4031`).

`.whitesource` (13 lines, `.whitesource:1433`) inherits `whitesource-config/whitesource-config@master` and scans only the `prod` scope on `main` and `release-*` (`.whitesource:1437`). `wss-generated.config` (20 lines, `wss-generated.config:4039`) sets `fileSystemScan=false`, `failErrorLevel=ALL`, excludes coverage/build/venv/docs paths, includes npm dev dependencies, and points the Python resolver at `pip3` with `requirements-mend.txt,requirements-gp-mend.txt` (`wss-generated.config:4046`, `wss-generated.config:4050`, `wss-generated.config:4052`, `wss-generated.config:4055`).

**Covers:** `.coderabbit.yaml`, `.dockerignore`, `.env.example`, `.eslintrc.json`, `.gitattributes`, `.gitignore`, `.pre-commit-config.yaml`, `.secrets.baseline` (truncated), `.whitesource`, `AGENTS-example.md` (truncated), `AGENTS.md`, `BUNDLE_API.md` (truncated), `ci-skip-analysis.md`, `CLAUDE.md`, `codecov.yml`, `DESIGN.md` (truncated), `DEVELOPMENT.md` (truncated), `Makefile.frontend` (truncated), `package-lock.json`, `RELEASE.md`, `render.yaml`, `SECURITY.md`, `wss-generated.config`
