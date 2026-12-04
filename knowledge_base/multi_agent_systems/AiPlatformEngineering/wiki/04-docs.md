[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** The `docs/` component is the Docusaurus 3 static site (sourced at `docs/docs/`, `docs/blog/`, `docs/releases/`, plus `docusaurus.config.ts`/`sidebars.ts`/`scripts/`) that documents installing, configuring, operating, and extending CAIPE.
## Key points
- Is a Docusaurus site built with `npm install` then `npm run start` / `npm run build` / `npm run serve`, with static output in `build/` (docs/README.md:1-38).
- Declares site identity as `title: 'CAIPE'`, `url: 'https://caipe.io'`, `organizationName: 'cnoe-io'`, `projectName: 'ai-platform-engineering'` with `onBrokenLinks: 'throw'` and `future: { v4: true }` (docs/docusaurus.config.ts:1-327).
- Organizes navigation in `sidebars.ts` via an explicit `docsSidebar` starting with Getting Started → Setup (Docker/KinD/Helm) → Chart Reference sub-charts (docs/sidebars.ts:1-415).
- Documents install paths (Docker Compose / KinD / Helm / EKS) with prerequisites of an OpenAI-compatible LLM endpoint, Kubernetes 1.27+ or Compose v2, and `kubectl`/`helm` 3.x (docs/docs/installation/index.md:1-66).
- Documents runtime request flow as User → UI/Bot → Dynamic Agents → AgentGateway → MCP Server → External API, with AgentGateway enforcing OpenFGA authorization (docs/docs/agents/README.md:1-49, docs/docs/architecture/index.md:1-32).
- Documents the API surface as Next.js UI Backend (`/api/*`, NextAuth) plus FastAPI RAG/Dynamic-Agents services and Slack Bolt, with `successResponse`/`paginatedResponse`/`ApiError` shapes and per-domain pages plus OpenAPI YAMLs (docs/docs/api/index.md:1-79).
- Documents layered security (BFF session → Dynamic Agents bearer → AgentGateway jwtAuth+extAuthz → OpenFGA ReBAC, plus agent-context HMAC and audit service) and RBAC role/permission workflows (docs/docs/security/index.md:1-62).
---
## Site scaffold and build
Docusaurus toolchain and local workflow (docs/README.md:1-38, docs/package.json:1-70):

```bash
npm install
npm run start   # local dev server with auto-reload
npm run build   # static content into build/
npm run serve
```

`package.json` scripts verbatim (docs/package.json:1-70):

```json
"docusaurus": "docusaurus",
"start": "docusaurus start",
"build": "docusaurus build",
"serve": "docusaurus serve",
"typecheck": "tsc"
```

| Item | Value |
|---|---|
| `@docusaurus/core` / `preset-classic` / `plugin-client-redirects` | `3.10.2` |
| `react` / `react-dom` | `19.2.8` |
| `docusaurus-lunr-search` | `3.6.0` |
| `engines.node` | `>=24.11.0 <25` |

`docusaurus.config.ts` excerpts (docs/docusaurus.config.ts:1-327):

```ts
title: 'CAIPE',
tagline: 'AI-powered Platform Engineering — deploy intelligent agents for your platform stack.',
url: 'https://caipe.io',
baseUrl: '/',
organizationName: 'cnoe-io',
projectName: 'ai-platform-engineering',
clientModules: ['./src/clientModules/mermaidFullscreen.js'],
onBrokenLinks: 'throw',
future: { v4: true }
```

It also builds versioned-docs support (`versions-config.json` fallback to current-docs-only) and release redirects from retired per-patch/migration slugs to surviving `release-0.4.0` / `release-0.5.0` posts (docs/docusaurus.config.ts:1-327). Generated version snapshots (`/versioned_docs`, `/versioned_sidebars`, `/versions.json`, `/versions-config.json`) plus `/node_modules`, `/build`, `.docusaurus` are git-ignored and never committed (docs/.gitignore:1-28).

## Getting started and installation
`getting-started/index.md` frames CAIPE as governable agents over existing tools/knowledge/workflows, linking Agent Builder, MCP servers, Knowledge Bases, Workflows, and web UI/Slack/Webex/CLI clients (docs/docs/getting-started/index.md:1-33). Per-environment setup pages exist for Docker Compose, KinD, Helm, EKS, and `idpbuilder`, e.g. `getting-started/docker-compose/setup.md`, `getting-started/kind/setup.md`, `getting-started/helm/setup.md`, `getting-started/eks/setup.md` (docs/docs/getting-started/docker-compose/setup.md:1-208, docs/docs/getting-started/kind/setup.md:1-269, docs/docs/getting-started/helm/setup.md:1-266, docs/docs/getting-started/eks/setup.md:1-393).

`installation/index.md` path table (docs/docs/installation/index.md:1-66):

| Environment | Best for | Guide |
|---|---|---|
| Docker Compose | Local development and quick evaluation | `installation/docker-compose.md` |
| KinD | Local Kubernetes cluster (CI / laptop) | `installation/kind.md` |
| Helm (production) | Any Kubernetes cluster — EKS, GKE, AKS, on-prem | `installation/helm.md` |
| EKS | AWS-managed Kubernetes | `installation/eks.md` |

Quickest paths quoted verbatim (docs/docs/installation/index.md:1-66):

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/caipe-io/ai-platform-engineering/main/setup-caipe.sh)
```

```bash
helm upgrade --install ai-platform-engineering \
    oci://ghcr.io/cnoe-io/charts/ai-platform-engineering \
    --version 1.0.0 -f your-values.yaml
```

Full stack listed is `caipe-ui`, MongoDB, `dynamic-agents`, `mcp-*` servers, optional RAG stack and Slack/Webex bots; minimal install is UI + Dynamic Agents + MongoDB (docs/docs/installation/index.md:1-66). Helm chart reference pages live under `installation/helm-charts/ai-platform-engineering/` (`agentgateway`, `audit-service`, `autonomous-agents`, `caipe-ui`, `caipe-ui-mongodb`, `dynamic-agents`, `keycloak`, `mcp-server`, `openfga`, `openfga-authz-bridge`, `scheduler`, `skill-scanner`, `slack-bot`, `webex-bot`) and `installation/helm-charts/rag-stack/` (`agent-ontology`, `rag-ingestors`, `rag-redis`, `rag-server`) (docs/docs/installation/helm-charts/ai-platform-engineering/index.md:1-812, docs/docs/installation/helm-charts/rag-stack/index.md:1-275). Istio port exclusions are documented per component via `podAnnotations` / `annotations` (`traffic.sidecar.istio.io/excludeInboundPorts`, `traffic.sidecar.istio.io/excludeOutboundPorts`), with a manual `kubectl patch deployment caipe-milvus-streamingnode` required and a port reference (15020 Istio, 6379 Redis, 7474/7687 Neo4j, 8098 ontology, 8099 RAG, 9000 MinIO, 9091 Milvus metrics, 9446 RAG server, 2379/2380 etcd, 19530/21123/21124/22222/53100 Milvus roles) (docs/ISTIO.md:1-114).

## Architecture
`architecture/index.md` states users reach CAIPE through Slack, Webex, UI, or CLI; Keycloak authenticates every path and AgentGateway routes MCP tool calls after OpenFGA authorization (docs/docs/architecture/index.md:1-32). Sub-pages cover autonomous agents, enterprise identity federation, gateway, scheduler, Slack-bot authorization, Slack IO guardrails, and streaming architecture (docs/docs/architecture/autonomous-agents.md:1-336, docs/docs/architecture/enterprise-identity-federation.md:1-1151, docs/docs/architecture/gateway.md:1-153, docs/docs/architecture/scheduler.md:1-461, docs/docs/architecture/slack-bot-authorization.md:1-527, docs/docs/architecture/slack-io-guardrails.md:1-447, docs/docs/architecture/streaming_architecture.md:1-109).

## API reference
`api/index.md` service table (docs/docs/api/index.md:1-79):

| Service | Technology | Typical base | Authentication |
|---|---|---|---|
| UI Backend API | Next.js API Routes | `/api/*` | NextAuth session; optional Bearer on selected routes |
| RAG Server | FastAPI | `RAG_SERVER_URL` / `NEXT_PUBLIC_RAG_URL` | Bearer JWT (proxied from UI session) |
| Dynamic Agents | FastAPI | `DYNAMIC_AGENTS_URL` | Bearer JWT (proxied from UI for writes) |
| Slack Bot | Slack Bolt | Socket Mode | Slack signing secret; OBO JWT to CAIPE |

Response shapes verbatim (docs/docs/api/index.md:1-79, docs/docs/api/admin-user-management.md:1-1658):

```json
{ "success": true, "data": { } }
{ "success": true, "data": { "items": [], "total": 150, "page": 1, "page_size": 20, "has_more": true } }
{ "success": false, "error": "Error message", "code": "ERROR_CODE" }
```

Domain pages are `admin-user-management.md`, `rbac-roles.md`, `chat-conversations.md`, `rag-knowledge-bases.md`, `dynamic-agents-mcp.md`, `slack-integration.md`, `platform.md`, plus machine-readable `openapi/ui-backend-api.yaml`, `openapi/rag-server.yaml`, `openapi/dynamic-agents.yaml` (docs/docs/api/index.md:1-79). Auth notes: most handlers use `withAuth` (NextAuth session); some require Keycloak UMA (`requireRbacPermission` on `admin_ui`) and many writes require `requireAdmin`; base path is the CAIPE UI origin (docs/docs/api/admin-user-management.md:1-1658). Example query params on `GET /api/admin/users` are `search`, `role`, `team`, `idp`, `slackStatus`, `enabled`, `page` (default `1`), `pageSize` (default `20`, 1–100) (docs/docs/api/admin-user-management.md:1-1658).

## Security and RBAC
Controls table from `security/index.md` (docs/docs/security/index.md:1-62):

| Control | Purpose |
|---|---|
| NextAuth / OIDC | Browser session authentication |
| Keycloak | Identity provider, service accounts, token exchange |
| OpenFGA | Relationship and scope authorization (ReBAC) |
| AgentGateway | MCP route enforcement — jwtAuth + extAuthz |
| Agent Context HMAC | Per-agent tool policy via signed request headers |
| Audit service | Central audit log ingestion and querying |

Flows table points to `auth-flow.md` (login/session), `architecture/gateway.md` (jwtAuth+extAuthz+MCP proxy), `agent-context-hmac.md`, `rbac/workflows.md`, `architecture/enterprise-identity-federation.md`, `architecture/slack-bot-authorization.md` (docs/docs/security/index.md:1-62). The `security/rbac/` subtree holds the OpenFGA model, role/scope comparisons, CAS coverage, PDP audits, migration, secrets bootstrap, usage, workflows, and Helm install/upgrade guidance (docs/docs/security/rbac/index.md:1-165, docs/docs/security/rbac/feature-guide.md:1-947, docs/docs/security/rbac/helm-install-upgrade.md:1-656, docs/docs/security/rbac/secrets-bootstrap.md:1-1260, docs/docs/security/rbac/usage.md:1-1183, docs/docs/security/rbac/workflows.md:1-1673). Other pages cover OAuth audit, supply chain, and RBAC access API (docs/docs/security/security-audit-oauth.md:1-273, docs/docs/security/supply-chain.md:1-218, docs/docs/security/rbac/access-api.md:1-96).

## Knowledge bases, features, agents
`knowledge_bases/index.md` describes governed hybrid retrieval with optional graph reasoning, collections, and resource-level access control; workflow is add source → confirm search/metadata → create collection → share → attach in Agent Builder Knowledge step (docs/docs/knowledge_bases/index.md:1-324). Companion pages are `architecture.md`, `ingestors.md`, `mcp-tools.md`, `authentication-overview.md`, `ontology-agent.md`, `api-reference.md` (docs/docs/knowledge_bases/architecture.md:1-218, docs/docs/knowledge_bases/ingestors.md:1-205, docs/docs/knowledge_bases/mcp-tools.md:1-269, docs/docs/knowledge_bases/authentication-overview.md:1-226, docs/docs/knowledge_bases/ontology-agent.md:1-151, docs/docs/knowledge_bases/api-reference.md:1-378).

`features/index.md` task map includes Agent Builder, Knowledge Bases, Workflows, Skills, External Apps, MCP Servers, Settings/Admin, Security (docs/docs/features/index.md:1-69). Detail pages are `agent-builder.md`, `workflows.md`, `skills/README.md`, `agentic-apps.md`, `admin-settings.md` (docs/docs/features/agent-builder.md:1-172, docs/docs/features/workflows.md:1-165, docs/docs/features/skills/README.md:1-94, docs/docs/features/agentic-apps.md:1-278, docs/docs/features/admin-settings.md:1-138).

`agents/README.md` packaged-integration table (docs/docs/agents/README.md:1-49):

| Alias | Purpose |
|---|---|
| `mcp-argocd` | ArgoCD and GitOps operations |
| `mcp-backstage` | Backstage catalog access |
| `mcp-confluence` | Confluence content access |
| `mcp-github` | GitHub repository operations |
| `mcp-gitlab` | GitLab repository operations |
| `mcp-jira` | Jira issue operations |
| `mcp-komodor` | Kubernetes troubleshooting |
| `mcp-pagerduty` | PagerDuty incident data |
| `mcp-sharepoint` | Read-only SharePoint site, document-library, and list access |
| `mcp-slack` | Slack workspace operations |
| `mcp-splunk` | Splunk search and observability |
| `mcp-victorops` | VictorOps incident data |
| `mcp-webex` | Webex workspace operations |
| `mcp-netutils` | Network utility tools |

Runtime flow verbatim (docs/docs/agents/README.md:1-49):

```mermaid
flowchart LR
  User[User] --> UI[CAIPE UI or Bot]
  UI --> DA[Dynamic Agents]
  DA --> AG[AgentGateway]
  AG --> MCP[MCP Server]
  MCP --> API[External API]
```

`agent-ops/index.md` build-artifact and validation tables (docs/docs/agent-ops/index.md:1-32):

| Component | Image family |
|---|---|
| UI/BFF | `ghcr.io/caipe-io/caipe-ui` |
| Dynamic Agents | `ghcr.io/caipe-io/caipe-dynamic-agents` |
| MCP servers | `ghcr.io/caipe-io/mcp-<name>` or external MCP image |
| Slack bot | `ghcr.io/caipe-io/caipe-slack-bot` |
| Webex bot | `ghcr.io/caipe-io/caipe-webex-bot` |
| Audit service | `ghcr.io/caipe-io/caipe-audit-service` |

| Area | Typical checks |
|---|---|
| Python | `uv run ruff check`, `uv run pytest` |
| UI | `npm run lint`, `npm run build` |
| Helm | `helm lint`, `helm template` |
| Compose | `docker compose config --quiet` |

## Development, integrations, UI, community
`development/index.md` lists spec-driven development, environment setup, creating an agent, creating an MCP server, CI/CD and releases; prerequisites are Python 3.14, async/await, REST, Git/Docker, and an LLM API key (docs/docs/development/index.md:1-80). Related pages include `advanced/ci-infrastructure.md`, `ci-cd-and-releases.md`, `creating-an-agent.md`, `creating-mcp-server.md`, `development-environment.md`, `iteration-loop.md`, `prebuild-flow.md`, `spec-driven-development.md` (docs/docs/development/creating-an-agent.md:1-42, docs/docs/development/creating-mcp-server.md:1-973, docs/docs/development/spec-driven-development.md:1-273). Repo-ops, contributing, and evaluations live alongside (`repo-ops/ci.md`, `repo-ops/code-review.md`, `repo-ops/releases.md`, `repo-ops/skills/`, `contributing/index.md`, `evaluations/`) (docs/docs/repo-ops/ci.md:1-71, docs/docs/contributing/index.md:1-69, docs/docs/evaluations/index.md:1-10).

Integrations document the CLI (`caipe config set server.url https://your-caipe-server.example.com`, install via `curl .../cli/install.sh | sh` with `CAIPE_INSTALL_DIR` / `CAIPE_VERSION` overrides or `npm install -g caipe` or `bun install` + `npm run compile`), Slack bot, Slack manifest, Webex bot, and Webex Meetings MCP (docs/docs/integrations/cli.md:1-133, docs/docs/integrations/slack-bot.md:1-77, docs/docs/integrations/slack-manifest.md:1-80, docs/docs/integrations/webex-bot.md:1-268, docs/docs/integrations/webex-meetings-mcp.md:1-241). UI docs cover api-reference, configuration, customization, development, features, selection-controls, skills-live-skills, startup-guide, troubleshooting (docs/docs/ui/index.md:1-41, docs/docs/ui/configuration.md:1-55, docs/docs/ui/troubleshooting.md:1-56). Community (`community/index.md`, `caipe-community-meeting.ics`, `meeting-recordings.md`), use cases (`usecases/incident-engineer.md`, `platform-engineer.md`, `product-owner.md`), prompt library, and tools-utils (`agent-chat-cli.md`, `jira-mcp-implementations-comparison.md`, `openapi-mcp-codegen.md`) round out the non-spec tree (docs/docs/community/index.md:1-15, docs/docs/usecases/platform-engineer.md:1-52, docs/docs/prompt-library/index.md:1-154, docs/docs/tools-utils/agent-chat-cli.md:1-6).

## Specs, releases/blog, versioning scripts
`docs/docs/specs/` is a large dated archive (`001-*` through `015-*` plus `2026-05-*` through `2026-09-*`) each with `spec.md` / `plan.md` / `tasks.md` / `research.md` / `contracts/` / `data-model.md` variants, indexed by `specs/index.md` (docs/docs/specs/index.md:1-50). Examples include `001-a2a-intermediate-states`, `008-platform-engineer-streaming-architecture`, `2026-05-11-identity-group-rebac`, `2026-06-05-service-accounts`, `shared-conversation-api/plan.md` (server-owned UUID v4, `client_type: "webui" | "slack"`, upsert on `metadata.thread_ts` + `owner_id`) (docs/docs/specs/001-a2a-intermediate-states/spec.md:1-132, docs/docs/specs/008-platform-engineer-streaming-architecture/spec.md:1-286, docs/docs/specs/2026-05-11-identity-group-rebac/spec.md:1-335, docs/docs/specs/shared-conversation-api/plan.md:1-178).

Release/blog content includes `blog/whats-new-in-0-5.md` (workflow engine, scheduled agents via `scheduler.enabled: true`, BYO credentials via `CAIPE_CREDENTIALS_ENABLED`/`CREDENTIAL_KEY_PROVIDER`, OpenFGA CAS, Webex bot via `tags.webex-bot: true`, AgentGateway `routingMode: static` default), per-release posts `releases/2026-*-release-*.md`, `blog/2025-07-04-migrate-to-monorepo.md` (`git filter-repo --to-subdirectory-filter ai_platform_engineering/agents/$AGENT_NAME`), `blog/2025-07-08-agent-vs-mcp-server/index.md`, `blog/2026-03-04-cncf-sandbox-application.md`, with `blog/authors.yml` (`sriaradhyula`) and `blog/tags.yml` (`release`/`articles`/`faqs`/`platform-engineering`/`mcp`/`security`) (docs/blog/whats-new-in-0-5.md:1-230, docs/releases/2026-05-26-release-0-5-0.md:1-220, docs/blog/2025-07-04-migrate-to-monorepo.md:1-70, docs/blog/authors.yml:1-8, docs/blog/tags.yml:1-29).

Versioning/build scripts: `scripts/generate-versioned-docs.js` materializes `versioned_docs/` per tag in `published-versions.json` (currently `["1.2.0","1.1.1","1.0.0"]`) via `git worktree add` + `docusaurus docs:version X.Y.Z` with link/MDX sanitizers; `scripts/update-published-versions.js` applies patch-retention policy; `scripts/patch-gray-matter-js-yaml.mjs` rewrites `yaml.safeLoad/safeDump` to `yaml.load/yaml.dump`; `scripts/add-change-titles.py` adds change titles (docs/scripts/generate-versioned-docs.js:1-358, docs/published-versions.json:1-6, docs/scripts/update-published-versions.js:1-92, docs/scripts/patch-gray-matter-js-yaml.mjs:1-29, docs/scripts/add-change-titles.py:1-66). Site code/assets are `src/pages/index.tsx`, `features.tsx`, `community.tsx`, `roadmap.tsx`, `src/css/custom.css`, `src/clientModules/mermaidFullscreen.js`, `static/CNAME`, `static/triage/open-issues.html`, `excalidraw/caipe-rbac-identity-and-tool-authorization.excalidraw` (docs/src/pages/index.tsx:1-598, docs/src/clientModules/mermaidFullscreen.js:1-41, docs/static/CNAME:1-2, docs/tsconfig.json:1-10).

Note on chunk truncation: the source chunk marks most files over ~100 lines as truncated (e.g. `docs/docs/api/*`, `docs/docs/api/openapi/*.yaml`, `docs/docs/security/rbac/*`, `docs/docs/specs/*`, `docs/docs/architecture/enterprise-identity-federation.md`, `docs/blog/2026-03-04-cncf-sandbox-application.md`, `docs/blog/whats-new-in-0-5.md`, `docs/docs/development/creating-mcp-server.md`, `docs/docs/evaluations/ui-performance-benchmark-results.md`); claims above use only the visible portions and do not guess cut contents.

**Covers:** `docs/` (Docusaurus site: `README.md`, `.gitignore`, `ISTIO.md`, `docusaurus.config.ts`, `package.json`, `sidebars.ts`, `tsconfig.json`, `published-versions.json`, `scripts/`, `src/`, `static/`, `excalidraw/`, `docs/getting-started/`, `docs/installation/`, `docs/architecture/`, `docs/api/` + `docs/api/openapi/`, `docs/security/` + `docs/security/rbac/`, `docs/knowledge_bases/`, `docs/features/`, `docs/agents/`, `docs/agent-ops/`, `docs/development/`, `docs/repo-ops/`, `docs/contributing/`, `docs/evaluations/`, `docs/integrations/`, `docs/ui/`, `docs/community/`, `docs/usecases/`, `docs/prompt-library/`, `docs/tools-utils/`, `docs/specs/`, `docs/changes/`, `blog/`, `releases/`)
