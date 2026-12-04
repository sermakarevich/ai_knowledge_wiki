> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-level-files
**In one sentence:** The repository root files define line-ending and ignore rules, multi-language pre-commit quality gates, agent operating instructions, governance roles, licensing, FAQ entry points, and docs-site deployment.
## Key points
- `.gitattributes` forces LF line endings for all shell scripts via `*.sh text eol=lf` (.gitattributes:2).
- `.gitignore` (253 lines) excludes IDE state (`.vscode/`, `.idea/`), build outputs (`build/`, `dist/`, `out/`), secrets (`.env*`, `*.pem`, `*.key`), and caches (`.mypy_cache/`, `.pytest_cache/`, `.ruff_cache/`) (.gitignore:16, .gitignore:90-91, .gitignore:156-160, .gitignore:247-248).
- `.pre-commit-config.yaml` (324 lines) runs in check-only mode with `black --check`, per-module `isort --check-only`, `flake8`, `mypy`, `pylint`, plus Prettier/ESLint for `console/frontend`, `gofmt`/`goimports`/`go vet`/`golangci-lint` for `core/tenant`, and `spotless:check` for Java (.pre-commit-config.yaml:23, .pre-commit-config.yaml:320, .pre-commit-config.yaml:492, .pre-commit-config.yaml:511, .pre-commit-config.yaml:542).
- `AGENTS.md` (100 lines) and `CLAUDE.md` (104 lines) describe the same console/core/docs/docker/helm layout, the Frontend -> Backend -> Core Services communication flows, and the autonomous publish-merge/build/deploy/acceptance/CI loop (AGENTS.md:60-62, AGENTS.md:607-609, AGENTS.md:640-646).
- `CLAUDE.md` adds a Git commit-signature rule forbidding any `Co-Authored-By: Claude` trailer while keeping `Signed-off-by:` when required (CLAUDE.md:742).
- `GOVERNANCE.md` / `GOVERNANCE-zh.md` (44 lines each) assign BDFLs (`yjlu12`, `dongjiang1989`), core maintainers for backend (`vsxd`), core (`cumthxy`), frontend (`slqcode`), architecture (`hygao1024`), and module maintainers per `console/`, `core/`, `docker/`, `helm/`, `docs/` path (GOVERNANCE.md:842-846, GOVERNANCE.md:852-866).
- `NOTICE` (21 lines) records copyright `Copyright 2025 iFlytek Co., Ltd.` and the Apache-2.0 license grant with its `http://www.apache.org/licenses/LICENSE-2.0` reference (NOTICE:2, NOTICE:11-13).
- `vercel.json` (9 lines) deploys the VitePress docs site with `buildCommand` `npm --prefix docs install && npm --prefix docs run docs:build` and `outputDirectory` `docs/.vitepress/dist` (vercel.json:3-4).
---
## Line endings and ignore rules
`.gitattributes` is 2 lines:
```text
# Shell scripts must always use LF line endings
*.sh text eol=lf
```
`.gitignore` is 253 lines, grouped by language build files, build/output directories, IDEs, OS files, runtime config, secrets, and caches. Representative entries (verbatim):

| Group | Entries |
|---|---|
| Go build files | `*.exe`, `*.so`, `*.dylib`, `bin/`, `vendor/` (.gitignore:30-41) |
| Python artifacts | `__pycache__/`, `*.py[cod]`, `dist/`, `*.egg-info/`, `venv/`, `.venv/` (.gitignore:61-82, .gitignore:223-229) |
| IDE / tooling | `.vscode/`, `.idea/`, `.cursor/`, `.claude/`, `.serena/`, `.superpowers/` (.gitignore:100-123) |
| Runtime config | `.env`, `.env.local`, `.env.production`, `*.log`, `logs/`, `.local/` (.gitignore:156-181) |
| Secrets | `*.db`, `*.pem`, `*.key`, `*.crt`, `config.local.*`, `secrets.yml` (.gitignore:188-200) |

Notable negations keep whitelisted paths checkable: `!console/.claude/` (.gitignore:117), `!console/frontend/.env.production`, `!console/frontend/.env.development`, `!console/frontend/.env.test` (.gitignore:162-164).

## Pre-commit quality gates
`.pre-commit-config.yaml` (324 lines) declares `default_language_version: python: python3.11, node: 20.0.0` (.pre-commit-config.yaml:292-294) and states `Mode: CHECK ONLY - Reports issues without auto-fixing` (.pre-commit-config.yaml:284). Hooks:

| Repo / hook id | Command / args | File scope |
|---|---|---|
| `pre-commit-hooks@v4.5.0` / `check-yaml`, `check-json`, `check-added-large-files`, `check-merge-conflict` | `args: ['--maxkb=1000']` for large files | excludes `console/frontend/node_modules`, `helm/` (.pre-commit-config.yaml:300-309) |
| `psf/black@24.4.2` / `black` | `args: ['--check']`, `language_version: python3.11` | `^(core/agent\|core/workflow\|core/knowledge\|core/plugin\|core/memory/database)/.*\.py$` (.pre-commit-config.yaml:314-321) |
| local / `isort-knowledge`, `isort-workflow`, `isort-agent`, `isort-plugin` | `python3 -m isort --check-only --profile black .` per module dir | `^core/<module>/.*\.py$` (.pre-commit-config.yaml:325-351) |
| local / `flake8-agent`, `flake8-workflow`, `flake8-knowledge`, `flake8-plugin` | `python3 -m flake8 .` (workflow/knowledge add `--max-line-length 88 --ignore=E203,W503,E501 --max-complexity 10`) | `^core/<module>/.*\.py$` (.pre-commit-config.yaml:355-381) |
| local / `mypy-agent`, `mypy-workflow`, `mypy-knowledge`, `mypy-database`, `mypy-aitools`, `mypy-link`, `mypy-rpa` | `python3 -m mypy --disallow-untyped-defs --disallow-incomplete-defs --check-untyped-defs --no-implicit-optional --ignore-missing-imports --explicit-package-bases .` | per `core/<module>` path (.pre-commit-config.yaml:385-432) |
| local / `pylint-*` (agent, workflow, knowledge, database, aitools, link, rpa) | `python3 -m pylint --disable=import-error --max-line-length=88 --max-args=7 --max-locals=15 --max-returns=6 --max-branches=12 --max-statements=50 --fail-under=8.0 *.py` | per `core/<module>` path (.pre-commit-config.yaml:436-483) |
| local / `prettier-check` | `npx prettier --check "src/**/*.{ts,tsx,js,jsx,json,md}"` in `console/frontend` | `^console/frontend/src/.*\.(ts\|tsx\|js\|jsx\|json\|md)$` (.pre-commit-config.yaml:490-495) |
| local / `eslint-check` | `npx eslint "src/**/*.{ts,tsx}" --quiet` in `console/frontend` | `^console/frontend/src/.*\.(ts\|tsx)$` (.pre-commit-config.yaml:497-502) |
| local / `golangci-lint`, `go-fmt-check`, `go-imports-check`, `go-vet` | `golangci-lint run --timeout=5m ./...`, `gofmt -l .`, `goimports -l .`, `go vet ./...` in `core/tenant` | `^core/tenant/.*\.go$` (.pre-commit-config.yaml:509-535) |
| local / `spotless-check` | Java `mvn spotless:apply` / check path (requires local Maven) | chunk truncates this entry at `.pre-commit-config.yaml:542` — remaining 1756 characters not available |

Truncation note: the chunk states `.pre-commit-config.yaml` was truncated after line 543 (`n` at `.pre-commit-config.yaml:543` with `... (truncated, 1756 more characters)`); contents past the `spotless-check` header are not in evidence and are not described here.

## Agent instructions (AGENTS.md, CLAUDE.md)
Both files state the project overview verbatim: `Astron Agent is an enterprise-grade Agentic Workflow development platform. It includes the console frontend and backend, multiple core microservices, a plugin system, and deployment and infrastructure configuration.` (AGENTS.md:554, CLAUDE.md:658) with primary languages `TypeScript, Java, Python, and Go` (AGENTS.md:554, CLAUDE.md:658).

Repository structure (identical in both files):

- `console/frontend` — React 18 + TypeScript + Vite; console UI, agent creation, chat, workflow visualization, model management, plugin marketplace (AGENTS.md:560-562).
- `console/backend` — Java Spring Boot; REST APIs, SSE, authentication, management, business aggregation; submodules `hub`, `toolkit`, `commons` (AGENTS.md:563-569).
- `core/agent` — Python FastAPI; agent execution engine, Chat/CoT/CoT Process Agent, plugin invocation, session context (AGENTS.md:573-575).
- `core/workflow` — Python FastAPI; orchestration, execution, debugging, versioning, events (AGENTS.md:576-578).
- `core/knowledge` — Python FastAPI; knowledge base, document processing, vectorization, retrieval, RAG (AGENTS.md:579-581).
- `core/memory` — Python module; conversation history, short/long-term memory, session persistence (AGENTS.md:582-584).
- `core/tenant` — Go service; multi-tenancy, space isolation, org management, quotas (AGENTS.md:585-587).
- `core/plugin` — plugin directory with `aitools`, `rpa`, `link` (AGENTS.md:588-590).
- `core/common` — Python shared module; auth, logging, observability, databases, cache, queues, object storage (AGENTS.md:591-593).
- `docs` (refer first to `docs/zh/PROJECT_MODULES.md`), `docker` (Compose), `helm` (Charts/K8s) (AGENTS.md:597-603).

Communication flows (verbatim): `Frontend -> Console Backend: HTTP/REST, SSE`, `Console Backend -> Core Services: HTTP/REST`, `Core Services -> Core Services: Kafka event-driven communication` (AGENTS.md:607-609).

Rules: identify target module plus full call chain and upstream/downstream dependencies before changing anything; no direct shared-layer changes without impact assessment; assess Kafka/Redis/MinIO/auth impact first; prefer official frameworks/SDKs/APIs and justify any custom fallback; add troubleshooting logs at key points without excess (AGENTS.md:613-616). Mandatory Context7 (`resolve-library-id` + `query-docs`) for library API usage, version migrations, config/installation, library-specific errors, and new/niche libraries (AGENTS.md:622-626).

Release-and-acceptance loop (both files, skill paths differ): publish/merge via `astron-agent-pr-publish` skill, wait ~16 min image build on `.github/workflows/build-push.yml` polling with `gh run list` / `gh run watch -R iflytek/astron-agent`, deploy via `astron-agent-server-deploy`, acceptance via `astron-agent-e2e-acceptance`, close with `astron-agent-remote-ci-check` (AGENTS.md:640-646). `AGENTS.md` uses `.codex/skills/` (AGENTS.md:638) and Chrome-plugin testing subagent (AGENTS.md:643); `CLAUDE.md` uses `.claude/skills/` (CLAUDE.md:746) and Playwright-MCP testing subagent (CLAUDE.md:751). `CLAUDE.md`-only rule: `Do NOT add any AI co-author signature to git commits. Never append a Co-Authored-By: Claude ... trailer` (CLAUDE.md:742).

## FAQ entry point (FAQ.md)
`FAQ.md` (12 lines) is a Chinese-language hub: `本 FAQ 汇总自 Issue、PR 评审和讨论的高频问题，每个子页保持短答与操作步骤，便于快速落地。` (FAQ.md:4) linking `faq/setup.md`, `faq/config.md`, `faq/features.md`, `faq/troubleshooting.md`, `faq/models.md` (FAQ.md:6-10). The linked sub-pages are not in this chunk.

## Governance (GOVERNANCE.md, GOVERNANCE-zh.md)
Both files (44 lines each) state the same model in English/Chinese: enterprise-grade, open/inclusive, ready-to-use values (GOVERNANCE.md:830-832). Governance table (verbatim roles):

| Role | Scope / path | GitHub ID |
|---|---|---|
| BDFL | Entire project / `-` | `yjlu12` (GOVERNANCE.md:842) |
| BDFL | Entire project / `-` | `dongjiang1989` (GOVERNANCE.md:842) |
| Core Maintainer | Overall Architecture / `-` | `hygao1024` (GOVERNANCE.md:843) |
| Core Maintainer | Backend Services / `console/backend/` | `vsxd` (GOVERNANCE.md:844) |
| Core Maintainer | Core Services / `core/` | `cumthxy` (GOVERNANCE.md:845) |
| Core Maintainer | Frontend Architecture / `console/frontend/` | `slqcode` (GOVERNANCE.md:846) |
| Community Moderator | Entire project / `-` | `FenjuFu` (GOVERNANCE.md:847) |

Module maintainers cover `console/frontend/`, `console/backend/`, `core/agent/`, `core/workflow/`, `core/knowledge/`, `core/memory/`, `core/tenant/`, `core/common/`, `core/plugin/aitools/`, `core/plugin/rpa/`, `core/plugin/link/`, `docker/`, `helm/`, `docs/` — all plugin/core rows assigned to `cumthxy`, docker/helm/docs to `yjlu12` (GOVERNANCE.md:852-866).

## License notice (NOTICE)
`NOTICE` (21 lines, verbatim core):
```text
Astron Agent
Copyright 2025 iFlytek Co., Ltd.
...
Licensed under the Apache License, Version 2.0 (the "License");
```
(NOTICE:1, NOTICE:2, NOTICE:6, NOTICE:13, NOTICE:17-20).

## Docs deployment (vercel.json)
`vercel.json` (9 lines, verbatim):
```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "framework": null,
  "buildCommand": "npm --prefix docs install && npm --prefix docs run docs:build",
  "cleanUrls": true,
  "trailingSlash": false,
  "outputDirectory": "docs/.vitepress/dist"
}
```
(vercel.json:1-8).

**Covers:** `.gitattributes`, `.gitignore`, `.pre-commit-config.yaml` (truncated at the `spotless-check` entry), `AGENTS.md`, `CLAUDE.md`, `FAQ.md`, `GOVERNANCE.md`, `GOVERNANCE-zh.md`, `NOTICE`, `vercel.json`
