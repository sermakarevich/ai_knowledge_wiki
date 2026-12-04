[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top Level Files
**In one sentence:** The root files define the repo's review posture, agent operating rules, Docker/Compose runtime entry points with env defaults, and project metadata.
## Key points
- Configures CodeRabbit as advisory-only review with auto-review on and all code-writing fix-ups disabled (`.coderabbit.yaml:8`).
- Defines `AGENTS.md`/`CLAUDE.md` as the agent source of truth for layout, canonical modules, DCO, Conventional Commits, and quality gates (`AGENTS.md:1492`).
- Keeps the OSS first-install path on `docker-compose.yaml` + `.env.example` with minimal profiles `mcp-servers,caipe-ui-prod,rbac,dynamic-agents,rag,caipe-mongodb,web_ingestor` (`AGENTS.md:1600`).
- Maps `ENABLE_*` env flags to Compose profiles in `deploy.sh` and defaults `COMPOSE_PROFILES` to the same all-in-one set in `.env.example` (`deploy.sh:1813`, `.env.example:806`).
- Declares canonical production (`docker-compose.yaml:2168`) vs development (`docker-compose.dev.yaml:1845`) Compose services with per-integration `mcp-*` servers, MongoDB/DocumentDB, and UI/BFF (`.env.example:806`).
- Pins root Node toolchain to `pnpm 11.11.0`, `node >=24.11.0 <25`, `typescript 6.0.3`, `mongodb 7.6.0` with `lockfileVersion 3` (`package-lock.json:2579`).
- Records maintainers, adopters, security reporting to `caipe-security@googlegroups.com`, third-party Skill Scanner notice, and shell LF enforcement (`MAINTAINERS.md:2539`, `SECURITY.md:2919`, `NOTICE:2560`, `.gitattributes:1106`).
---
## Review automation (`.coderabbit.yaml`)
Advisory review only; installation and 90-day pilot require owner assessment (`.coderabbit.yaml:8`):

```
inheritance: false
early_access: false
reviews:
  profile: chill
  request_changes_workflow: false
  auto_review:
    enabled: true
    drafts: false
    ignore_title_keywords: [WIP]
    base_branches: [".*"]
    auto_incremental_review: true
```

Path rules (`.coderabbit.yaml:47`):

```
  path_instructions:
    - path: "**/*"
      instructions: >-
        Follow AGENTS.md. Focus on correctness, architecture, security, and
        meaningful tests. Avoid repeating mechanical findings already covered
        by CI. Feedback is advisory; never approve, request changes, or write
        commits. Authors apply relevant suggestions locally with human DCO sign-off.
  path_filters:
    - "!**/uv.lock"
    - "!**/package-lock.json"
    - "!**/pnpm-lock.yaml"
    - "!**/Chart.lock"
    - "!ui/src/lib/rbac/resource-catalog.generated.ts"
```

All code-writing entry points disabled (`.coderabbit.yaml:65`):

```
  finishing_touches:
    docstrings:
      enabled: false
    unit_tests:
      enabled: false
    simplify:
      enabled: false
    autofix:
      enabled: false
    fix_ci:
      enabled: false
    resolve_merge_conflict:
      enabled: false
```

Knowledge/chat posture (`.coderabbit.yaml:91`):

```
chat:
  auto_reply: false
  art: false
knowledge_base:
  opt_out: true
  code_guidelines:
    enabled: true
    filePatterns: [AGENTS.md]
```

## Agent operating rules (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`)
Project layout (verbatim) (`AGENTS.md:1495`):

```
ai_platform_engineering/   # Python backend
  mcp/                     # Per-tool MCP servers (GitHub, ArgoCD, etc.)
  dynamic_agents/          # Dynamic agents runtime (FastAPI, MongoDB, AG-UI/SSE)
  integrations/            # Slack and Webex bot integrations
  autonomous_agents/       # Scheduled and event-driven autonomous tasks
  audit_service/           # Audit-event service
  scheduler/               # Scheduler service
  cron-runner/             # Cron job runner
  knowledge_bases/rag/     # RAG server, ingestors, graphrag, ontology
  skills_middleware/       # Skill scanning / catalog middleware
  utils/                   # Shared utilities
ui/                        # Next.js frontend
docs/                      # Documentation site (Docusaurus)
docker-compose*.yaml       # Canonical Docker Compose configurations
tests/                     # Repo-level + RBAC tests
scripts/                   # Utility scripts
charts/                    # Helm charts
```

Canonical-implementation lookup (`.cursorrules` excerpt pattern, `AGENTS.md:1517`):

| Need | Start here | Reuse before adding new code |
|---|---|---|
| UI page or API route | `ui/src/app/` | `ui/src/components/`, `ui/src/lib/`, `ui/src/store/` |
| MCP integration | `ai_platform_engineering/mcp/<provider>/` | `ai_platform_engineering/mcp/common/` |
| Slack or Webex behavior | `ai_platform_engineering/integrations/{slack_bot,webex_bot}/` | The BFF/API contract and shared auth utilities |
| Dynamic/custom-agent runtime | `ai_platform_engineering/dynamic_agents/` | Its `src/` modules and tests |
| RAG/ingestion | `ai_platform_engineering/knowledge_bases/rag/` | `common/`, `server/`, or `ingestors/` as applicable |

Commit/DCO rules (`AGENTS.md:1555`):

```
1. **No AI sign-off** - `Signed-off-by` is a human DCO certification. AI agents must never invent, assume, or add this trailer on their own.
2. **Use an explicit human DCO on every commit** - Every commit must include the `Signed-off-by` trailer that the human contributor explicitly provided.
3. **Do not invent identities** - Use only a DCO identity explicitly provided by the human contributor.
```

Conventional types required: `feat`, `fix`, `docs`, `perf`, `refactor`, `test`, `build`, `ci`, `chore` with `Signed-off-by: Your Name <your.email@example.com>` via `git commit -s` (`.cursorrules:157`).

Quality gates (verbatim) (`AGENTS.md:1595`):

```
- Python: `uv run ruff check`, `uv run pytest` (always use `uv run` to ensure virtual env)
- UI: `nvm use` first (if available), then `npm run lint`, `npm run build`
```

`.cursorrules` additionally specifies Python 3.14, LangGraph/LangChain/A2A, `uv`, `pytest`, Black line length 100, Ruff, Google-style docstrings, Spec Kit in `.specify/specs/` vs ADRs in `docs/docs/changes/` (`.cursorrules:133`).

## Compose entry points and env defaults
First-install contract (`AGENTS.md:1600`, `.env.example:806`):

```bash
mcp-servers,caipe-ui-prod,rbac,dynamic-agents,rag,caipe-mongodb,web_ingestor
```

```bash
IMAGE_TAG=
COMPOSE_PROFILES=mcp-servers,caipe-ui-prod,rbac,dynamic-agents,rag,caipe-mongodb,web_ingestor
```

`deploy.sh` usage (verbatim) (`deploy.sh:1787`):

```
#   ./deploy.sh              - Deploy based on .env settings (detached mode)
#   ./deploy.sh --no-detach  - Deploy in foreground mode
#   ./deploy.sh stop         - Stop all services
```

`deploy.sh` profile mapping (verbatim) (`deploy.sh:1813`):

```
[ "$ENABLE_AWS" = "true" ] && PROFILES="$PROFILES,aws"
[ "$ENABLE_GITHUB" = "true" ] && PROFILES="$PROFILES,github"
[ "$ENABLE_BACKSTAGE" = "true" ] && PROFILES="$PROFILES,backstage"
[ "$ENABLE_ARGOCD" = "true" ] && PROFILES="$PROFILES,argocd"
[ "$ENABLE_JIRA" = "true" ] && PROFILES="$PROFILES,jira"
[ "$ENABLE_CAIPE_UI" = "true" ] && PROFILES="$PROFILES,caipe-ui,dynamic-agents"
[ "$ENABLE_RAG" = "true" ] && PROFILES="$PROFILES,rag"
[ "$ENABLE_GRAPH_RAG" = "true" ] && PROFILES="$PROFILES,rag"
[ "$ENABLE_TRACING" = "true" ] && PROFILES="$PROFILES,tracing"
```

Selected `.env.example` flags (`.env.example:820`):

| Variable | Default in chunk | Purpose per chunk comments |
|---|---|---|
| `ENABLE_GITHUB/BACKSTAGE/ARGOCD/CONFLUENCE/JIRA/KOMODOR/PAGERDUTY/SHAREPOINT/SLACK/SPLUNK/VICTOROPS/WEBEX/AWS/RAG/WEATHER/PETSTORE` | `false` | MCP server/integration flags (`true=enable, false=skip`) |
| `ENABLE_USER_INFO_TOOL` | `false` | Extract user identity from JWT server-side |
| `FORWARD_JWT_TO_MCP` | `false` | Pass user JWT as Bearer on MCP connections |
| `ENABLE_CAIPE_UI` | `true` | UI deployment |
| `ENABLE_TRACING` | `false` | Tracing |
| `ENABLE_GRAPH_RAG` | `false` | RAG graph mode |
| `LLM_PROVIDER` | `openai` | Selects `<aws-bedrock\|azure-openai\|openai>` |
| `OPENAI_MODEL_NAME` | `gpt-4o` | OpenAI model |
| `CAIPE_UI_BUILD_TARGET/NODE_ENV/COMMAND/IMAGE_SUFFIX` | `runner/production//app/entrypoint.sh/-prod` | Prod UI build/run settings |
| `RAG_SERVER_URL` | `http://rag-server:9446` | RAG server URL |
| `NEXT_PUBLIC_SSO_ENABLED` | `true` | SSO feature flag |

`docker-compose.yaml` (production) starts `github-mcp-server` on `18000:8082`, `mcp-backstage` on `18001:8000`, `mcp-argocd` on `18002:8000`, `mcp-confluence` on `18003:8000`, `mcp-jira` on `18004:8000`, `mcp-komodor` on `18005:8000`, `mcp-pagerduty` on `18006:8000`, `mcp-slack` on `18007:3001`, `mcp-splunk` on `18008:8000`, `mcp-webex` on `18009:8000`, plus `caipe-mongodb` (`mongo:7.0`), `caipe-documentdb`, and `caipe-ui` (`docker-compose.yaml:2186`).
`docker-compose.dev.yaml` uses local builds (`build/agents/Dockerfile.mcp` with `AGENT_NAME=...`) and file mounts such as `./ai_platform_engineering/mcp/backstage:/app/ai_platform_engineering/mcp/backstage` (`docker-compose.dev.yaml:1990`).

`setup-caipe.sh` defaults visible in chunk (non-exhaustive): `CAIPE_OCI_REPO=oci://ghcr.io/caipe-io/charts/ai-platform-engineering`, `DYNAMIC_AGENTS_PORT=8001`, `UI_PORT=3000`, `RAG_SERVER_PORT=9446`, `OPENAI_MODEL_NAME=gpt-5.2`, `ENABLE_AGENTGATEWAY=true`, `ENABLE_RBAC_RUNTIME=true`, `ENABLE_SCHEDULER=true`, `ENABLE_AUTONOMOUS_AGENTS=true`, `ENABLE_SHARED_POSTGRES=true` (`setup-caipe.sh:2960`).

## Build context and git mechanics
`.dockerignore` excludes local Webex venvs, heavy `agent_*/` trees (keeping only `agentcard.py`, `__init__.py`, `__main__.py`, `agent.py`, `agent_langgraph.py`, `agent_strands.py`, `tools.py`, `vault_utils.py`, `models.py`, `state.py`), `volumes/`, `docs/**`, all venvs, `node_modules/`, `ui/.next/`, `.git/`, `dist/`, `.pytest_cache/`, `.env`, and host UI artifacts while re-including `build/Dockerfile*`, `build/*.sh`, and `ai_platform_engineering/knowledge_bases/*` (`.dockerignore:619`).

`.gitattributes` forces LF for shell and beads merge (verbatim) (`.gitattributes:1106`):

```
*.sh text eol=lf
.beads/issues.jsonl merge=beads
```

`.gitignore` covers Python bytecode/packaging, `.env*` (with exception `!ai_platform_engineering/agents/litellm/mcp/.env.example`), `charts/*/values-secrets.yaml`, `deploy/keycloak/realm-config.json`, `volumes`, `.next/`, `ui/data/`, `.cursor/*`/`claude/*` allowlists, and `*.drawio` (`.gitignore:1119`).
`.gitleaksignore` lists only false-positive suppressions for neo4j `graph_db.py`, webex ingestor README, api-middleware/request-header tests, and jira `test_client.py` (`.gitleaksignore:1461`).

## Project metadata and tooling
Adopters (verbatim) (`ADOPTERS.md:1478`):

```
- [Outshift by Cisco](https://outshift.cisco.com)
- [Splunk](https://splunk.com)
- [Webex](https://webex.com/)
- [Cisco DevNet](https://developer.cisco.com/)
- [Demandbase](https://www.demandbase.com/)
```

Maintainers table lists 10 entries (example `MAINTAINERS.md:2543`): Adam Dickinson, Arthur Drozdov, Sri Aradhyula, Erik Lutz, Carlos Santana, Niall Thomson, Hasith Kalpage, Kevin Kantesaria, Shubham Bakshi, Sunny Whang.

Security (verbatim summary) (`SECURITY.md:2919`): reports go privately to `caipe-security@googlegroups.com`, not the public tracker; coordination via GitHub Security Advisories; announcements via Release notes.
`NOTICE` attributes optional Skill Scanner CLI from Cisco AI Defense and points to `docs/docs/specs/097-skills-middleware-integration/contracts/skill-scanner-pipeline.md` (`NOTICE:2560`).

Root `package-lock.json` (verbatim head) (`package-lock.json:2579`):

```json
{
  "name": "ai-platform-engineering",
  "lockfileVersion": 3,
  "packages": {
    "": {
      "dependencies": {
        "pnpm": "11.11.0"
      },
      "devDependencies": {
        "@types/node": "24.13.3",
        "mongodb": "7.6.0",
        "ts-node": "10.9.2",
        "typescript": "6.0.3"
      },
      "engines": {
        "node": ">=24.11.0 <25"
      }
    }
  }
}
```

`tsconfig.scripts.json` compiles only `scripts/*.ts` with `target ES2022`, `module/moduleResolution Node16`, `strict true` (`tsconfig.scripts.json:3165`).

## Truncated sources not fully covered
The chunk flags `... (truncated, N more characters)` for `.cursorrules`, `.env.example`, `docker-compose.dev.yaml`, `docker-compose.yaml`, `package-lock.json`, and `setup-caipe.sh`. No claims above guess at cut content; Compose service lists and env tables cover only lines visible in the chunk.

**Covers:** `.coderabbit.yaml`, `.cursorrules`, `.dockerignore`, `.env.example`, `.gitattributes`, `.gitignore`, `.gitleaksignore`, `ADOPTERS.md`, `AGENTS.md`, `CLAUDE.md`, `deploy.sh`, `docker-compose.dev.yaml`, `docker-compose.yaml`, `MAINTAINERS.md`, `NOTICE`, `package-lock.json`, `SECURITY.md`, `setup-caipe.sh`, `tsconfig.scripts.json`
