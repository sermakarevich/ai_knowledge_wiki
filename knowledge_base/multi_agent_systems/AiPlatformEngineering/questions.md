---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: caipe-io/ai-platform-engineering

### Q1. What is CAIPE, and how does its community meet and chat?

> [!tip]- Answer
> > CAIPE (pronounced like *cape*) is an open-source AI platform for building, deploying, governing, and operating AI agents and agentic workflows for platform engineering and beyond. The community meets every Monday 19:00–20:00 CET via Webex with Google Calendar and .ics links, and chats in CNCF Slack through a join-first link plus the CAIPE channel. Entry points are the Getting Started guide, Meeting Recordings, Governance repo, and Roadmap links. See [[wiki/01-overview|Overview]].

### Q2. How does the audit service ingest, store, and serve events, and what bounds its reads?

> [!tip]- Answer
> > It ingests at `POST /v1/audit/events` through a bounded in-memory queue with an async batch flusher, writes to local NDJSON or S3 Parquet, and serves filtered history at `GET /v1/audit/events` with exact `total`, newest-first ordering, and `truncated` when matches exceed the limit. Reads are bounded by `AUDIT_SERVICE_READ_MAX_CONCURRENT` (default 2, HTTP 503 when exhausted) and `AUDIT_SERVICE_READ_TIMEOUT_SECONDS` (default 30, HTTP 504 on expiry). Verbosity presets (`minimal`, `standard`, `verbose`, `il2`, `il5`, `soc2`) filter ingest by event type before queueing. See [[wiki/02-ai-platform-engineering|ai_platform_engineering]].

### Q3. What is the UI's BFF boundary, and what is its 5-step chat flow?

> [!tip]- Answer
> > The UI is a Next.js BFF plus web UI where all browser chat traffic goes through BFF routes under `/api/v1/chat/stream/*` and never calls the Dynamic Agents service directly. The flow is: select/open conversation, BFF validates auth/RBAC and forwards the stream request, Dynamic Agents streams AG-UI/SSE events back, UI stores messages in MongoDB-backed state, and MCP tools are reached via configured rows usually through AgentGateway. Behavior is gated by flags such as `NEXT_PUBLIC_SSO_ENABLED`, `NEXT_PUBLIC_ENABLE_SUBAGENT_CARDS`, and `ENABLE_AUTONOMOUS_AGENTS`. See [[wiki/03-ui|UI]].

### Q4. What is the docs site, and what runtime and security flow does it document?

> [!tip]- Answer
> > It is a Docusaurus 3 static site (sources in `docs/docs/`, `docs/blog/`, `docs/releases/`) built with `npm install` then `npm run start` / `build` / `serve`, with identity `title: 'CAIPE'` at `https://caipe.io` and `onBrokenLinks: 'throw'`. It documents install paths (Docker Compose, KinD, Helm, EKS) and the runtime flow User → UI/Bot → Dynamic Agents → AgentGateway → MCP Server → External API with AgentGateway enforcing OpenFGA authorization. Security is layered as BFF session → Dynamic Agents bearer → AgentGateway jwtAuth plus extAuthz → OpenFGA ReBAC, plus agent-context HMAC and the audit service. See [[wiki/04-docs|docs]].

### Q5. How is the Helm deployment plane organized, and which services are mandatory?

> [!tip]- Answer
> > A parent `ai-platform-engineering` chart declares one reusable `mcp-server` subchart instantiated ~16 times via aliases plus per-service subcharts and a separate `rag-stack` parent chart. Audit-service, dynamic-agents, autonomous-agents, and keycloak install without opt-out, while scheduler, mongodb, skill-scanner, openfga, openfga-authz-bridge, and agentgateway are gated by `condition:` flags. The 1733-line umbrella `values.yaml` defaults every feature tag to `false` and centralises image tag, S3 storage, scheduler, agentgateway, and VPA overrides. See [[wiki/05-charts|Charts]].

### Q6. How does the standalone AgentGateway validate identity and enforce authorization on MCP routes?

> [!tip]- Answer
> > Each listener binds port 4000 with `jwtAuth mode: strict` against Keycloak JWKS for audiences `caipe-platform` and `agentgateway`, differing only by local versus hosted issuer. Every `/mcp/<server>` route delegates to `openfga-authz-bridge:9100` via `extAuthz` with `denyWithStatus: 403`, full-body inspection, and `caipe.auth` gRPC metadata carrying `sub` and `preferred_username`. Provider-token routes for confluence, gitlab, jira, and knowledge-base additionally rewrite `X-CAIPE-Provider-Token` into an `authorization: Bearer` header. See [[wiki/06-deploy|deploy]].

### Q7. What does "config-driven" mean in `config/`, and how do local developers override the seed?

> [!tip]- Answer
> > Entities in `config/app-config.yaml` are upserted into MongoDB on every restart with `config_driven=true`, cannot be edited or deleted via the UI, and stale entries removed from the file are cleaned up. Local developers copy the template to gitignored `config/app-config.local.yaml` and set `CAIPE_APP_CONFIG_FILE` to point at it, while in Kubernetes Helm resolves the `appConfig.*` values block into the mounted ConfigMap instead. At least one `models` entry is required for AI Assist, and the default seed ships four models, one `wf-movie-guessing` workflow, and empty MCP server, agent, and RAG source lists. See [[wiki/07-config|config]].

### Q8. What must pass before merging streaming changes, and what is the RBAC suite's source of truth?

> [!tip]- Answer
> > Any change touching the files in the Scope table of `tests/STREAMING_CONFORMANCE.md` must pass `PYTHONPATH=. uv run python tests/simulate_slack_stream.py --suite` with exit code 0, covering 4 scenarios and 22 checks plus 6 invariants where any violation is a critical regression. The `tests/rbac/` spec-102 suite treats `rbac-matrix.yaml` as the single source of truth for every gate × every persona across pytest, Jest, and Playwright lanes. The cheap no-Docker lane must finish inside 10 minutes and the full Docker lane inside 30 minutes. See [[wiki/08-tests|tests]].

### Q9. What do the OpenFGA backfill and team-membership migration scripts do, and how are they applied safely?

> [!tip]- Answer
> > `backfill-agent-tool-openfga.ts` derives agent-scoped `caller` tuples from `dynamic_agents.allowed_tools` and diffs them for idempotent writes, while `backfill-universal-rebac.ts` derives team-membership, resource-grant, and default-agent plans with dry-run, apply, force, and migration-record tracking. `migrate-canonical-team-membership.ts` moves legacy embedded `teams.members[]` into canonical `team_membership_sources` rows then `$unset`s the array via a pure planning function. Related validators generate and check the RBAC matrix against live `requireRbacPermission` call sites and realm config, and reconcile slug-keyed Keycloak roles from Mongo. See [[wiki/09-scripts|Scripts]].

### Q10. Who owns review by default, and how does the release train ship versions?

> [!tip]- Answer
> > `CODEOWNERS` assigns default review to `@caipe-io/caipe-maintainers` with per-path teams for agents, RAG, charts, and chat bots, and structured bug and feature forms route to `bug`/`enhancement` plus `triage` labels. The release chain auto-tags `release/**` pushes with the next `rc.N`/`hotfix.N`, validates monotonicity, and dispatches the manual release on `main` merges through `auto-tag`, `pr-version-bump`, `release-prerelease`, `release-manual`, `release-finalize`, and `sync-release-branches`. Registry hygiene deletes untagged versions older than `min_age_hours` (default 48) and branch-tagged prebuild manifests on PR close. See [[wiki/10-github|.github]].

### Q11. What skill library lives in `.claude`, and what do the persistence and quality-gates skills do?

> [!tip]- Answer
> > `.claude` holds 28 skill source files covering persistence backends, integration testing, compose first-install, streaming comparison, quality gates, release and docs maintenance, UI benchmarks, and spec-driven development. The `persistence` skill manages LangGraph checkpoint/store backends (Redis, Postgres, MongoDB, mixed MongoDB plus Redis) via `switch_backend.sh` and checkpoint validators, with mixed MongoDB checkpointer plus Redis store recommended for production. The `quality-gates` skill runs `make lint` (Ruff), `make test` (pytest), and `make caipe-ui-tests` (Jest) in one command with an optional `--fix`. See [[wiki/11-claude|.claude]].

### Q12. What slash-commands and git guard does `.cursor` provide?

> [!tip]- Answer
> > Nine `speckit.*` slash-commands cover the lifecycle `specify → clarify → plan → tasks → checklist → analyze → implement → taskstoissues` plus `constitution`, where `analyze` is strictly read-only after `tasks.md` and `clarify` asks at most 5 sequential questions. `speckit.implement` gates on checklist completion and `speckit.specify` caps `[NEEDS CLARIFICATION]` markers at 3 after confirming branch creation. A `beforeShellExecution` hook runs `guard-git-branch-ops.sh`, which fails open but prompts on branch-pointer mutations, deletes, renames, force-pushes, and pushes to `main`/`master`. See [[wiki/12-cursor|.cursor]].

### Q13. What is `.specify`, and what constitution and workflow govern it?

> [!tip]- Answer
> > It is the Spec-Driven Development source of truth where specifications are the source and code is the output, with feature specs under `docs/docs/specs/<YYYY-MM-DD-feature-name>/` reached via the `.specify/specs` symlink. The constitution sets 7 principles (Worse is Better, YAGNI, Rule of Three, composition, specs-first, CI gates, security-by-default) plus coding, docs, and git conventions. The workflow runs `/speckit.specify` → `/speckit.plan` → `/speckit.tasks` → `/speckit.implement` with optional clarify, analyze, and checklist steps, enforced by 7 quality gates and bash scaffolding scripts. See [[wiki/13-specify|.specify]].

### Q14. What does the `.opencode` component pin, and what are its exact versions?

> [!tip]- Answer
> > It is a single 116-line file, `.opencode/package-lock.json` with `lockfileVersion: 3`, that pins the OpenCode agent plugin stack. The only direct dependency is `@opencode-ai/plugin@1.3.17`, which depends on `@opencode-ai/sdk@1.3.17` and `zod@4.1.8` with optional peers on `@opentui/core` and `@opentui/solid`. Transitive process-spawning support is pinned via `cross-spawn@7.0.6`, `path-key@3.1.1`, `shebang-command@2.0.0`, `shebang-regex@3.0.0`, `which@2.0.2`, and `isexe@2.0.0`. See [[wiki/14-opencode|.opencode]].

### Q15. What review posture and Compose entry points do the top-level files define?

> [!tip]- Answer
> > CodeRabbit is configured advisory-only with auto-review on and all code-writing fix-ups (docstrings, unit tests, autofix, CI fixes) disabled, while `AGENTS.md`/`CLAUDE.md` is the agent source of truth for layout, DCO, Conventional Commits, and quality gates. The OSS first-install path stays on `docker-compose.yaml` plus `.env.example` with `COMPOSE_PROFILES` defaulting to `mcp-servers,caipe-ui-prod,rbac,dynamic-agents,rag,caipe-mongodb,web_ingestor`, and `deploy.sh` maps `ENABLE_*` flags to profiles. Security reports go to `caipe-security@googlegroups.com`, and the root Node toolchain pins `pnpm 11.11.0` with `node >=24.11.0 <25`. See [[wiki/15-top-level-files|Top Level Files]].

### Q16. Evaluation: Should a platform team adopt CAIPE as its agent platform today, and what should it verify first?

> [!tip]- Answer
> > Recommend a scoped pilot, not a full rollout. CAIPE offers a complete governed stack — spec-driven development, BFF plus Dynamic Agents runtime, AgentGateway with Keycloak JWT and OpenFGA authorization, Helm and Compose deploy paths, and executable streaming, RBAC, and chart tests — but it carries real operational weight across MongoDB, Keycloak, OpenFGA, RAG, and many MCP servers. First verify SSO and RBAC behavior on your personas, the audit and allow-rollup posture, and the first-install Compose or Helm path in your environment before committing. See [[wiki/01-overview|Overview]] and [[wiki/06-deploy|deploy]].
