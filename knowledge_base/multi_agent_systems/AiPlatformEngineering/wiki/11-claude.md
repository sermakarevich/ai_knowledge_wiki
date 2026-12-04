> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# .claude

**In one sentence:** The `.claude` component is the Claude-agent skill library that codifies validated shell/Python workflows for persistence backends, integration testing, compose first-install, streaming comparison, quality gates, release/docs maintenance, UI benchmarks, and spec-driven development.

## Key points

- Provides 28 source files under `.claude/` organized as reusable skills invoked from CI/CD, dev workflows, docs, or automation (`.claude/skills/README.md:5`, `02-claude.md:138-144`).
- The `persistence` skill manages LangGraph checkpoint/store backends (Redis, Postgres, MongoDB, mixed MongoDB+Redis) via `switch_backend.sh`, `test_persistence_all_backends.sh`, `test_langgraph_persistence.py`, and `validate_agent_checkpoints.sh` (`.claude/skills/persistence/README.md:799-807`, `02-claude.md:542-552`).
- The `integration-testing` skill (`name: local-integration-testing`) runs end-to-end tests with all 15 agents plus supervisor in `docker-compose.dev.yaml`, including per-agent checkpoint isolation, multi-agent routing, restart persistence, and cross-contamination checks (`.claude/skills/integration-testing/SKILL.md:318-324`, `02-claude.md:386-398`).
- The `docker-compose-first-install` skill protects the plain OSS `docker-compose.yaml` + `.env.example` first-launch path with a fixed 8-profile set and required Keycloak/OpenFGA/RAG defaults, validated by `docker compose config --quiet` (`.claude/skills/docker-compose-first-install/SKILL.md:158-164`, `02-claude.md:192-200`).
- The `streaming-testing` skill compares A2A SSE streaming across supervisor versions (0.3.0 on port 8000 vs 0.2.41 on port 8041) via `run_comparison.sh` plus five stdlib-only Python scripts (`.claude/skills/streaming-testing/SKILL.md:4123-4129`, `02-claude.md:4147-4158`).
- The `quality-gates` skill runs three gates in one command — `make lint` (Ruff), `make test` (pytest), `make caipe-ui-tests` (Jest) — with optional `--fix` (`.claude/skills/quality-gates/run_all.sh:1901-1904`, `02-claude.md:1925-1951`).
- The `speckit.*` family (analyze, checklist, clarify, constitution, implement, plan, specify, sync-template, tasks, taskstoissues) auto-generates from `.specify/templates/commands/*` via `make generate-agent-files` and implements spec → plan → tasks → implement with prerequisite-script checks (`.claude/skills/speckit.analyze/SKILL.md:2481-2485`, `02-claude.md:2513-2519`).

---

## Skills index

Skill catalog root is `.claude/skills/README.md:8-12` (144 lines):

```
skills/
├── persistence/          # LangGraph persistence testing (Redis, Postgres, MongoDB)
├── integration-testing/  # End-to-end multi-agent integration testing
├── quality-gates/        # Pre-commit validation (lint, test, UI tests)
├── streaming-testing/    # A2A streaming comparison across supervisor versions
├── ui-performance-benchmark/ # Locust UI/BFF load testing and benchmark docs
├── debugging/            # (future) Debugging and troubleshooting tools
├── monitoring/           # (future) Observability and metrics tools
└── deployment/           # (future) Deployment and infrastructure helpers
```

Available skills and quick starts (`.claude/skills/README.md:28-125`):

| Skill | Invoke | Purpose |
|---|---|---|
| `update-docs` | `/update-docs` | Audit/sync docs surfaces after release/feature (`.claude/skills/README.md:30-39`) |
| `persistence` | `./skills/persistence/validate_agent_checkpoints.sh` | Per-agent checkpoint isolation, all 15 agents (`.claude/skills/README.md:44-55`) |
| `integration-testing` | `IMAGE_TAG=latest docker compose -f docker-compose.dev.yaml up -d` then `docker restart caipe-supervisor` | Full-stack 15-agent validation (`.claude/skills/README.md:60-68`) |
| `docker-compose-first-install` | `docker compose --env-file .env.example -f docker-compose.yaml config --quiet` with `COMPOSE_PROFILES="mcp-servers,caipe-ui-prod,rbac,caipe-supervisor,dynamic-agents,rag,caipe-mongodb"` | Plain OSS first-install validation (`.claude/skills/README.md:72-85`) |
| `streaming-testing` | `./skills/streaming-testing/run_comparison.sh "what can you do?"` | A2A streaming comparison 0.3.0 vs 0.2.41 (`.claude/skills/README.md:87-100`) |
| `ui-performance-benchmark` | `locust -f scripts/locustfile.py --host http://localhost:3000 --users 300 --spawn-rate 20 --run-time 10m --headless` | Locust UI/BFF load test (`.claude/skills/README.md:102-113`) |
| `quality-gates` | `./skills/quality-gates/run_all.sh [--fix]` | Lint + Python + UI tests (`.claude/skills/README.md:115-125`) |

Conventions: lowercase-with-hyphens names, `chmod +x skills/<category>/*.sh`, always include `README.md`, add `QUICKSTART.md` for common commands (`.claude/skills/README.md:146-152`).

## Persistence

Covers `persistence/QUICKSTART.md` (253 lines), `persistence/README.md` (284 lines), `switch_backend.sh` (101 lines), `test_langgraph_persistence.py` (270 lines), `test_persistence_all_backends.sh` (268+ lines), `validate_agent_checkpoints.sh` (163 lines) (`02-claude.md:535-535`, `02-claude.md:792-792`, `02-claude.md:1080-1080`, `02-claude.md:1185-1185`, `02-claude.md:1459-1459`, `02-claude.md:1731-1731`).

Backend switch (`.claude/skills/persistence/QUICKSTART.md:542-552`):

```bash
./skills/persistence/switch_backend.sh redis
./skills/persistence/switch_backend.sh postgres
./skills/persistence/switch_backend.sh mongodb
```

Backend env configuration (`.claude/skills/persistence/README.md:908-930`):

| Backend | `LANGGRAPH_CHECKPOINT_TYPE` | Checkpoint URL/DSN | `LANGGRAPH_STORE_TYPE` |
|---|---|---|---|
| Redis | `redis` | `LANGGRAPH_CHECKPOINT_REDIS_URL=redis://langgraph-redis:6379` | `redis` |
| PostgreSQL | `postgres` | `LANGGRAPH_CHECKPOINT_POSTGRES_DSN=postgresql://langgraph:langgraph@langgraph-postgres:5432/langgraph` | `postgres` |
| MongoDB | `mongodb` | `LANGGRAPH_CHECKPOINT_MONGODB_URI=mongodb://langgraph-mongodb:27017` | `mongodb` |

Recommended mixed production config is MongoDB checkpointer + Redis store (`.claude/skills/persistence/QUICKSTART.md:689-714`):

```bash
LANGGRAPH_CHECKPOINT_TYPE=mongodb
LANGGRAPH_CHECKPOINT_MONGODB_URI=mongodb://admin:changeme@caipe-mongodb:27017/caipe?authSource=admin
LANGGRAPH_CHECKPOINT_MONGODB_DB_NAME=caipe
LANGGRAPH_CHECKPOINT_MONGODB_COLLECTION=checkpoints_conversation
LANGGRAPH_CHECKPOINT_MONGODB_WRITES_COLLECTION=checkpoint_writes_conversation
LANGGRAPH_STORE_TYPE=redis
LANGGRAPH_STORE_REDIS_URL=redis://langgraph-redis:6379
```

`switch_backend.sh` behavior (`02-claude.md:1128-1177`): stops `docker-compose.dev.yaml`, `sed`-updates `LANGGRAPH_CHECKPOINT_TYPE` / `LANGGRAPH_STORE_TYPE` plus backend URL vars in `.env`, restarts with `IMAGE_TAG=0.2.38 COMPOSE_PROFILES="slack-bot,argocd,aws,github,pagerduty,jira,netutils,caipe-ui-mongodb,rag,${PROFILE}"`, waits 15s, then runs `test_persistence_all_backends.sh $BACKEND`. Selects `PROFILE=langgraph-redis|langgraph-postgres|langgraph-mongodb` per `BACKEND` (`02-claude.md:1102-1120`).

`test_langgraph_persistence.py` is `PersistenceBackendTester` with `test_redis()` (pings `redis://localhost:6380`, scans `checkpoint:*` and `store:*`, parses `JSON.GET` facts with `memories` prefix), `test_postgres()` (connects `localhost:5433` as `langgraph/langgraph`, counts `checkpoints`, queries `store WHERE prefix LIKE 'memories.%'`), `test_mongodb()` (connects `mongodb://localhost:27018`, counts `checkpoints`, finds `store` where `namespace.0=memoories`), then prints `Checkpoints / Extracted Facts / Users with facts` (`02-claude.md:1222-1231`, `02-claude.md:1233-1289`, `02-claude.md:1291-1359`, `02-claude.md:1361-1408`).

`validate_agent_checkpoints.sh` validates supervisor (`caipe-supervisor`, prefix `caipe_supervisor`) plus 15 agents `ALL_AGENTS=(argocd aws backstage confluence github gitlab jira komodor netutils pagerduty slack splunk victorops weather webex)` (`02-claude.md:1755-1756`, `02-claude.md:1825-1836`). Per agent it checks `docker inspect` running status, `auto-prefixed collections with '<prefix>'` log, `checkpoints_<prefix>` / `checkpoint_writes_<prefix>` doc counts, and `InMemorySaver` fallback (`02-claude.md:1776-1823`). Shared `thread_id` across collections is expected because the supervisor forwards `context_id` as subagent `thread_id` (`02-claude.md:460-460`, `02-claude.md:1875-1877`).

Fact extraction is gated by `ENABLE_FACT_EXTRACTION=true` (optional `FACT_EXTRACTION_MODEL=gpt-4o-mini`) and extracts infrastructure details, user preferences, team/project context, and recurring patterns (`02-claude.md:949-965`).

## Integration testing

Skill frontmatter is `name: local-integration-testing` for all 15 agents + supervisor in local Docker Compose dev (`02-claude.md:318-319`). Prerequisites: Docker Desktop 16GB+, `docker-compose.dev.yaml`, `.env` with API keys + agent flags, `caipe-mongodb-dev` running (`02-claude.md:326-331`).

Phases (`02-claude.md:335-460`):

1. Enable all agents: `ENABLE_ARGOCD=true ... ENABLE_WEBEX=true` (15 flags) and `LANGGRAPH_CHECKPOINT_TYPE=mongodb` (`02-claude.md:339-360`).
2. Start: `IMAGE_TAG=latest docker compose -f docker-compose.dev.yaml up -d`, wait 15–30s, `docker restart caipe-supervisor`, expect `Deep agent updated with 15 tools and 15 subagents` (`02-claude.md:364-384`).
3. Validate: `./skills/persistence/validate_agent_checkpoints.sh` (`02-claude.md:390-391`).
4. Routing tests via UI `http://localhost:3000` with per-query checkpoint collections (`02-claude.md:404-412`):

| Test | Query | Checkpoint collection |
|---|---|---|
| AWS | `list EKS clusters` | `checkpoints_aws` |
| ArgoCD | `show argocd version` | `checkpoints_argocd` |
| Jira | `show recent Jira issues` | `checkpoints_jira` |
| Splunk | `check latest splunk logs` | `checkpoints_splunk` |
| Weather | `what's the weather in San Jose?` | `checkpoints_weather` |
| Multi-agent | `list EKS clusters and show ArgoCD version` | both grow |

5. Restart persistence: restart `caipe-supervisor agent-aws agent-argocd agent-jira`, then follow-up `Where were you working on?` must recall from MongoDB without re-calling subagents (`02-claude.md:422-431`).
6. Cross-contamination mongosh script over `checkpoints_*` collections mapping shared `thread_id` values (`02-claude.md:436-460`).

Known race: supervisor starting before agents marks them OFFLINE; fix is `sleep 30; docker restart caipe-supervisor` (`02-claude.md:492-498`).

## Docker-compose first install

Frontmatter `name: docker-compose-first-install` for `docker-compose.yaml`, `docker-compose.dev.yaml`, `.env.example`, release tags, profiles, Keycloak/OpenFGA/RAG defaults (`02-claude.md:158-163`). Plain OSS flow must work without Cisco-only systems, Slack/Webex bots, local image suffix overrides, or hidden operator knowledge (`02-claude.md:176-177`).

Minimal profile set (`02-claude.md:195-197):

```bash
mcp-servers,caipe-ui-prod,rbac,caipe-supervisor,dynamic-agents,rag,caipe-mongodb,web_ingestor
```

Do not add `slack-bot` or `webex-bot` to default all-in-one path (`02-claude.md:199-199`). Required defaults include `IMAGE_TAG` = latest stable, `caipe-ui` image `ghcr.io/cnoe-io/caipe-ui:<version>` without `-prod` suffix, `OPENFGA_HTTP=http://openfga:8080`, `OPENFGA_STORE_NAME=caipe-openfga`, `dynamic-agents AUTHZ_SERVICE_URL=http://caipe-ui:3000`, Keycloak `KEYCLOAK_URL=http://keycloak:7080`, `KEYCLOAK_REALM=caipe`, `KEYCLOAK_RESOURCE_SERVER_ID=caipe-platform`, `KEYCLOAK_CLIENT_SECRET=caipe-platform-dev-secret`, `KEYCLOAK_ADMIN_CLIENT_ID=caipe-platform`, `KEYCLOAK_ADMIN_CLIENT_SECRET=caipe-platform-dev-secret`, matching `KEYCLOAK_UI_CLIENT_SECRET` / `KEYCLOAK_PLATFORM_CLIENT_SECRET` on `keycloak-init`, and in-container UI healthchecks using `127.0.0.1` not `localhost` (`02-claude.md:201-217`).

Validation before commit (`02-claude.md:223-278`):

```bash
COMPOSE_PROFILES="mcp-servers,caipe-ui-prod,rbac,caipe-supervisor,dynamic-agents,rag,caipe-mongodb,web_ingestor" \
NEXTAUTH_SECRET=test \
docker compose --env-file .env.example -f docker-compose.yaml config --quiet
```

plus `config --format json | jq` inspections of `caipe-ui.environment`, `dynamic-agents.environment | {AUTHZ_SERVICE_URL}`, `keycloak-init.environment`, and `config --images | sort`. Guardrails: no AI attribution comments, conventional commit titles, only explicit human DCO trailer, keep `.env.example` runnable and independent of proprietary providers (`02-claude.md:305-311`).

## Streaming testing

Compares 0.3.0 (port 8000, `caipe-supervisor`) vs 0.2.41 (port 8041, `caipe-supervisor-041`) with stdlib-only scripts, no pip install (`02-claude.md:4131-4136`). One-command flow (`02-claude.md:4141-4144):

```bash
./skills/streaming-testing/run_comparison.sh "what can you do?"
# Output: /tmp/streaming-comparison-<timestamp>.md
```

Script table (`02-claude.md:4151-4158`):

| Script | Purpose | Usage |
|---|---|---|
| `trace_a2a_streaming.py` | SSE timeline + summary | `python3 scripts/trace_a2a_streaming.py 8000 "query"` |
| `capture_a2a_events.py` | Save raw A2A events to JSON | `python3 scripts/capture_a2a_events.py http://localhost:8000/ "query" /tmp/out.json` |
| `analyze_a2a_metadata.py` | Validate metadata flags | `python3 scripts/analyze_a2a_metadata.py /tmp/out.json` |
| `compare_a2a_events.py` | Side-by-side compare | `python3 scripts/compare_a2a_events.py /tmp/a.json /tmp/b.json` |
| `analyze_accumulation_flow.py` | Accumulation + duplicates | `python3 scripts/analyze_accumulation_flow.py "query" --port 8000` |
| `validate_artifacts.py` | Parse/validate artifacts | `python3 scripts/validate_artifacts.py --query "query" --port 8000` |

Metadata checks: `is_final_answer` on `streaming_result`, no `[FINAL ANSWER]` leak, no `is_task_complete=` / `Returning structured response` leak, `is_narration` vs `is_final_answer` mutually exclusive, `final_result` or `partial_result` exists, non-empty content (`02-claude.md:4176-4182`). Good values: time-to-first-content `< 5s`, total `< 20s` simple / `< 120s` RAG, marker/metadata leaks `0` (`02-claude.md:4209-4216`). Notes: 0.3.0 has dead gap from `generate_structured_response` JSON preamble; 0.2.41 may flush pre-marker thinking text; `is_narration` exists only in 0.3.0 (`02-claude.md:4220-4223`).

`run_comparison.sh` defaults `QUERY="what can you do?"`, `PORT_A=8000`, `PORT_B=8041`, overridable via `PORT_A`/`PORT_B`/`LABEL_A`/`LABEL_B` env, and runs health-check → capture → analyze → compare (`02-claude.md:4300-4311`, `02-claude.md:4329-4384`).

## Quality gates and integration-test orchestration

`quality-gates/run_all.sh` usage `run_all.sh [--fix]` with `set -euo pipefail` (`02-claude.md:1901-1906`). Steps (`02-claude.md:1925-1951): Step 1/3 Lint `make lint` (after optional `make lint-fix`), Step 2/3 Python `make test`, Step 3/3 UI `make caipe-ui-tests`; summary prints `Pass/Fail/Total`, exits 1 with `Quality gates FAILED — do not push` on failure.

`run-caipe-integration-tests/SKILL.md` routes `$ARGUMENTS`: empty/`all` → streaming + agent validation; `streaming`/`stream` → streaming only; `agents`/`agent` → checkpoint validation; `metadata`/`analyze` → analyze existing capture; quoted query → streaming with that query (`02-claude.md:2336-2342`). Preflight `docker info` plus `curl -sf http://localhost:8000/.well-known/agent.json` and `:8041`, then `./skills/streaming-testing/run_comparison.sh`, `./skills/persistence/validate_agent_checkpoints.sh`, and always `PYTHONPATH=. uv run pytest tests/test_slack_narration_typing_status.py tests/test_streaming_e2e.py -v -m "not integration"` (`02-claude.md:2346-2389`).

## Release-docs and update-docs

`release-docs/SKILL.md` (`name: release-docs`) generates combined `docs/releases/YYYY-MM-DD-release-X-Y-Z.md` with release-notes narrative plus inline upgrade guide, published via Docusaurus `releases` blog at `/blog/releases/release-X.Y.Z` (`02-claude.md:1975-1993`). Modes: coding agent (runs `git`/`helm`) vs chat-only (fenced markdown to copy), detected by `Bash`/shell availability (`02-claude.md:1999-2006`). Inputs table requires To/From versions, optional `values.yaml` and environment (`02-claude.md:2014-2019`). Data collection: `git log <from>..<to> --oneline --no-merges`, `gh pr view <number> --json title,body,author,labels,files,mergedAt`, `helm show values oci://ghcr.io/caipe-io/charts/ai-platform-engineering --version <from|to>` + `diff -u`, `helm show chart`, `sed -n '/^## <to>/,/^## <from>/p' CHANGELOG.md` (`02-claude.md:2035-2072`). Commit types Feature/Fix/Security/Breaking/Chore and Helm categories Breaking/New-required/New-optional/Deprecated/Default-changed drive classification (`02-claude.md:2080-2096`). Post-snapshot: `NEW_VERSION=<to> node docs/scripts/snapshot-and-prune-versions.js` keeps latest 5 of current minor plus highest of each prior minor, then `git commit -s -m "docs: release <to> — blog post, docs snapshot, version prune"` (`02-claude.md:2253-2277`).

`update-docs/SKILL.md` (`name: update-docs`) audits 8 surfaces (`02-claude.md:4557-4566`):

| # | Surface | Stale when |
|---|---|---|
| 1 | Release blog posts | tag with no `docs/releases/` file |
| 2 | Homepage version | Helm `--version` in `docs/src/pages/index.tsx` ≠ latest tag |
| 3 | Docusaurus config | `lastVersion` in `docusaurus.config.ts` ≠ latest tag |
| 4 | Version snapshot | tag with no `versioned_docs/version-X.Y.Z/` |
| 5 | Features page | `docs/src/pages/features.tsx` tiles miss `docs/docs/features/` |
| 6 | Agent docs | `ai_platform_engineering/agents/*` with no `docs/docs/agents/<name>.md` |
| 7 | Sidebar | `docs/docs/*/` dir not in `docs/sidebars.ts` |
| 8 | Navbar label | `0.4.X (Latest)` behind latest tag |

Ground-truth commands use `git tag --sort=-version:refname`, `ls docs/releases/*.md`, `grep lastVersion docs/docusaurus.config.ts`, `ls docs/versioned_docs/`, `ls ai_platform_engineering/agents/`, `ls docs/docs/agents/*.md` (`02-claude.md:4583-4619`). Fixes scaffold missing agent docs via `cp docs/docs/agents/template.md docs/docs/agents/<agent-name>.md` and missing snapshots via `npm run docusaurus -- docs:version $LATEST`; never auto-write features-page tiles without human copy approval (`02-claude.md:4704-4709`, `02-claude.md:4777-4778`).

## Speckit command family

All `speckit.*` skills are `AUTO-GENERATED — DO NOT EDIT` from `.specify/templates/commands/*`, regenerated by `make generate-agent-files` (`02-claude.md:2414-2416`, `02-claude.md:2676-2679`). Each takes `$ARGUMENTS` as `User Input` text and must consider it (`02-claude.md:2491-2497`).

| Skill | Description / entry |
|---|---|
| `speckit.analyze` | Read-only cross-artifact consistency over `spec.md`/`plan.md`/`tasks.md` vs constitution; max 50 findings; severity CRITICAL/HIGH/MEDIUM/LOW (`02-claude.md:2488-2488`, `02-claude.md:2564-2608`) |
| `speckit.checklist` | Requirements-quality checklists (`FEATURE_DIR/checklists/[domain].md`, IDs `CHK001…`); tests requirements, not implementation (`02-claude.md:2683-2689`, `02-claude.md:2771-2777`) |
| `speckit.clarify` | ≤5 sequential clarification questions; writes `## Clarifications` + `### Session YYYY-MM-DD` with `- Q: … → A: …` (`02-claude.md:2889-2894`, `02-claude.md:2975-3028`) |
| `speckit.constitution` | Creates/amends `docs/plans/CONSTITUTION.md` symlinked at `.specify/memory/constitution.md` (`02-claude.md:3100-3100`, `02-claude.md:3141-3145`) |
| `speckit.implement` | Executes `tasks.md` phases with checklist gating, ignore-file setup, and `before/after_implement` hooks (`02-claude.md:3219-3221`, `02-claude.md:3271-3296`) |
| `speckit.plan` | `setup-plan.sh --json` → research.md → data-model.md/contracts/quickstart.md + agent context update (`02-claude.md:3439-3444`, `02-claude.md:3457-3471`) |
| `speckit.specify` | `create-new-feature.sh --json --short-name` branch flow with ≤3 `[NEEDS CLARIFICATION]` markers (`02-claude.md:3550-3552`, `02-claude.md:3610-3616`) |
| `speckit.sync-template` | Syncs upstream `cisco-eti/repo-template` via `sync-template.sh`, manifest `semver_bump`, overrides in `.specify/upstream.yml` (`02-claude.md:3761-3761`, `02-claude.md:3778-3804`) |
| `speckit.tasks` | Generates `tasks.md` in `- [ ] T001 [P] [US1] Description with file path` format, Setup → Foundational → per-story → Polish (`02-claude.md:3862-3869`, `02-claude.md:4014-4042`) |
| `speckit.taskstoissues` | Converts tasks to GitHub issues via `github/github-mcp-server/issue_write`, only on GitHub remotes (`02-claude.md:4089-4089`, `02-claude.md:4103-4116`) |
| `skills` (Grid) | Browses/installs Outshift Grid catalog via `scripts/bash/outshift-skills.sh "{ARGS}"`, key from `~/.config/grid/config.json` or `CAIPE_CATALOG_KEY`, installs to `.specify/templates/commands/`, `.claude/skills/`, `.agents/skills/` (`02-claude.md:2419-2421`, `02-claude.md:2436-2466`) |

## UI performance benchmark

`ui-performance-benchmark` skill runs Locust against Docker Compose UI/BFF including audit-service, OpenFGA, MongoDB, Keycloak, RAG, dynamic-agents health context (`02-claude.md:4407-4407`). Primary files: `scripts/locustfile.py`, `ui/mint-test-session.mjs`, `docs/docs/evaluations/ui-performance-benchmark-results.md`, `docs/docs/security/rbac/audit-log-performance.md` (`02-claude.md:4416-4421`). Preflight inspects harness/docs with `sed -n '1,220p'`, starts `docker compose -f docker-compose.dev.yaml --profile caipe-ui-prod up -d`, checks `curl -sS http://localhost:3000/api/health`, exports `NEXTAUTH_SECRET` from `caipe-ui-prod` container inspect (`02-claude.md:4427-4449`). Default run (`02-claude.md:4463-4473`):

```bash
mkdir -p reports
locust -f scripts/locustfile.py --host http://localhost:3000 \
  --users 300 --spawn-rate 20 --run-time 10m --headless \
  --html "reports/300u-ui-benchmark-${ts}.html" --csv "reports/300u-ui-benchmark-${ts}"
```

Sweeps at `5, 10, 50, 100, 300, 500, 1000` users; captures RPS, p50/p95/p99, error rate, slowest endpoints, container health/logs; `reports/` is git-ignored (`02-claude.md:4489-4524`). Agent alias `ui-performance-benchmark/agents/openai.yaml` exposes `display_name: "UI Performance Benchmark"` with `default_prompt: "Use $ui-performance-benchmark to run the local CAIPE UI benchmark and summarize the results."` (`02-claude.md:4530-4533`).

Truncated in chunk — contents not fully visible, do not infer beyond excerpts: `.claude/skills/release-docs/SKILL.md` (446 chars truncated at `02-claude.md:2312`), `.claude/skills/speckit.checklist/SKILL.md` (5159 chars truncated at `02-claude.md:2877`), `.claude/skills/speckit.specify/SKILL.md` (2288 chars truncated at `02-claude.md:3747`).

**Covers:** `.claude/skills/README.md`, `.claude/skills/docker-compose-first-install/SKILL.md`, `.claude/skills/integration-testing/SKILL.md`, `.claude/skills/persistence/QUICKSTART.md`, `.claude/skills/persistence/README.md`, `.claude/skills/persistence/switch_backend.sh`, `.claude/skills/persistence/test_langgraph_persistence.py`, `.claude/skills/persistence/test_persistence_all_backends.sh`, `.claude/skills/persistence/validate_agent_checkpoints.sh`, `.claude/skills/quality-gates/run_all.sh`, `.claude/skills/release-docs/SKILL.md`, `.claude/skills/run-caipe-integration-tests/SKILL.md`, `.claude/skills/skills/SKILL.md`, `.claude/skills/speckit.analyze/SKILL.md`, `.claude/skills/speckit.checklist/SKILL.md`, `.claude/skills/speckit.clarify/SKILL.md`, `.claude/skills/speckit.constitution/SKILL.md`, `.claude/skills/speckit.implement/SKILL.md`, `.claude/skills/speckit.plan/SKILL.md`, `.claude/skills/speckit.specify/SKILL.md`, `.claude/skills/speckit.sync-template/SKILL.md`, `.claude/skills/speckit.tasks/SKILL.md`, `.claude/skills/speckit.taskstoissues/SKILL.md`, `.claude/skills/streaming-testing/SKILL.md`, `.claude/skills/streaming-testing/run_comparison.sh`, `.claude/skills/ui-performance-benchmark/SKILL.md`, `.claude/skills/ui-performance-benchmark/agents/openai.yaml`, `.claude/skills/update-docs/SKILL.md`
