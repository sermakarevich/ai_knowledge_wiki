[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** The `docs/` component is the VitePress documentation site plus its integration, deployment, configuration, observability, and contribution guides.
## Key points
- The site is a VitePress build rooted at `docs/` with scripts `docs:dev`, `docs:build`, `docs:preview` pinned to `vitepress ^1.6.4` (docs/package.json:3-9).
- Site navigation, sidebar, locales, search, and edit-links are defined centrally in `docs/.vitepress/config.mts`, which reads `process.env.DOCS_BASE || "/"` for `base` and sets `cleanUrls: true` (docs/.vitepress/config.mts:11-23).
- The custom theme registers `AstronCasesPage` and `ExamplesGallery` globally and extends `DefaultTheme` via `Layout` (docs/.vitepress/theme/index.ts:2-9).
- The public consumer contract is the gateway workflow API `POST <ASTRON_BASE_URL>/workflow/v1/chat/completions` with header `Authorization: Bearer <application-key>:<application-secret>`, requiring `flow_id` and `parameters` (docs/guide/integration.md:50-77).
- Streaming uses SSE `text/event-stream` with `data:` JSON frames, `choices[0].delta.content` accumulation, `finish_reason` values `stop`/`interrupt`/`ping`, and resume via `POST <ASTRON_BASE_URL>/workflow/v1/resume` with `event_id` (docs/guide/integration.md:224-285).
- Deployment is a two-phase Docker Compose then Helm story: quick-start copies `docker/astronAgent/.env.example` to `.env` and runs `docker compose -f docker-compose-with-auth.yaml up -d`, exposing frontend `http://localhost/` and Casdoor `http://localhost:8000` (docs/guide/quick-start.md:15-32).
- Observability exports OpenTelemetry traces to Langfuse v4 over OTLP/HTTP protobuf via an independent exporter gated by `LANGFUSE_ENABLED`, `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `LANGFUSE_HOST`, `LANGFUSE_ENVIRONMENT`, with content capture default `LANGFUSE_CAPTURE_INPUT_OUTPUT=false` (docs/guide/observability.md:14-80).
---
## VitePress site shell
Site entry is frontmatter-only `layout: astron-home` (docs/index.md:1-6). Build scripts (docs/package.json:3-9):

```json
"scripts": {
  "docs:dev": "vitepress dev .",
  "docs:build": "vitepress build .",
  "docs:preview": "vitepress preview ."
}
```

Config highlights (docs/.vitepress/config.mts:11-23,91-97):

```ts
const base = process.env.DOCS_BASE || "/";
const editLinkPattern = "https://github.com/iflytek/astron-agent/edit/main/docs/:path";
cleanUrls: true,
ignoreDeadLinks: true,
search: { provider: "local" },
editLink: { pattern: editLinkPattern, text: "Edit this page on GitHub" }
```

Root locale nav is Home, Quick Start (`/guide/quick-start`), Integration (`/guide/integration`), Deployment (`/guide/deploy`), Case Studies (`/cases/`), Examples (`/examples`), Architecture & Dev (`/PROJECT_MODULES`), Contributing (`/CONTRIBUTING`) (docs/.vitepress/config.mts:34-43); sidebar groups are Getting Started, Case Studies, Deployment Guides, Configuration And Development, Contribution (docs/.vitepress/config.mts:44-89). `zh` mirrors under `/zh/` and `ja` exposes only `/ja/README` (docs/.vitepress/config.mts:115-250).

## Theme components
Theme wiring (docs/.vitepress/theme/index.ts:2-9):

```ts
import AstronCasesPage from "./AstronCasesPage.vue";
import ExamplesGallery from "./ExamplesGallery.vue";
import Layout from "./Layout.vue";
```

`Layout.vue` renders `AstronHomePage` when `frontmatter.layout === 'astron-home'`, else `DefaultTheme.Layout` (docs/.vitepress/theme/Layout.vue:4-9). `custom.css` defines `--astron-*` tokens and `.astron-home*`, `.exg*`, plus a cases-page width override scoping `.VPDoc:has(.cases-page) .container` to `1280px` (docs/.vitepress/theme/custom.css:1-25,1670-1682).

`AstronCasesPage.vue` holds parallel `zhContent`/`enContent: CasesContent` with 10 cards each (company, scenario, delivery, outcome) and selects by `useData().lang` (docs/.vitepress/theme/AstronCasesPage.vue:45-90,389-391). `AstronHomePage.vue` holds parallel `zhContent`/`enContent` (hero, metrics, feature/architecture/quick-start/resource/community blocks) with `isEnglish = computed(() => lang.value === "en-US")` and `localizePath` prefixing `/zh` (docs/.vitepress/theme/AstronHomePage.vue:956-965).

`ExamplesGallery.vue` loads `data as examples` from `../examples.data`, builds category filter chips, shows `hasPreview` images, and links each card to `${REPO}/tree/main/${e.repoPath}` and `${REPO}/raw/main/${e.repoPath}/workflow.yml` (docs/.vitepress/theme/ExamplesGallery.vue:1008-1011,1049-1051,1110-1111). Data loader `examples.data.ts` watches `../../examples/*/README.md` and `preview.png`, parses frontmatter keys `id/title/description/category/features/author/sourceUrl/dslVersion/event`, skips `TEMPLATE`, and sorts by `category` then `title` (docs/.vitepress/examples.data.ts:281-336).

`cases/index.md` is `<AstronCasesPage />` with `sidebar: false, aside: false` (docs/cases/index.md:1-9); `examples.md` is `<ExamplesGallery />` with the same flags (docs/examples.md:1-16).

## Integration guide
Boundary is service-only: external apps call the gateway, never `core-workflow:7880`, `/internal/gateway/auth/**`, `core/agent|workflow|common` imports, `X-Consumer-Username`, or direct DB access (docs/guide/integration.md:5-6,34-35,298-306).

| Field | Type | Purpose |
|---|---|---|
| `flow_id` | string | Required; Flow ID from Publish-as-API |
| `parameters` | object | Required; keys from workflow Start node |
| `uid` | string | End-user id, up to 40 chars |
| `stream` | boolean | `true` SSE, `false` single JSON; defaults `true` |
| `chat_id` | string | Conversation id, up to 128 chars |
| `history` | array | `{role, content, content_type}` items |
| `ext` | object | Forwarded integration metadata |
| `version` | string | Published version when required |

Minimal body (docs/guide/integration.md:65-77):

```json
{ "flow_id": "<FLOW_ID>", "uid": "user-123", "stream": true, "parameters": { "query": "Summarize this support request" } }
```

Publish flow is console Create/debug → Publish → Publish as API → application → copy Service URL, Flow ID, API Key, API Secret; secret stays server-side (docs/guide/integration.md:36-48). Resume uses `event_data.event_id` with `{"event_id","event_type":"resume","content"}` (docs/guide/integration.md:263-285).

## Deployment and quick-start
Quick-start (docs/guide/quick-start.md:15-32):

```bash
git clone https://github.com/iflytek/astron-agent.git
cd astron-agent/docker/astronAgent
cp .env.example .env
docker compose -f docker-compose-with-auth.yaml up -d
```

Reading order is Deployment Overview → Configuration Overview → FAQ; deeper refs are Project README, Auth guide, Full guide (docs/guide/quick-start.md:29-39). `guide/deploy.md` splits Docker Compose (local eval) vs Helm/Kubernetes (production scale) and lists Auth, Auth+RPA, Full, FAQ, Configuration refs (docs/guide/deploy.md:6-35). `DEPLOYMENT_GUIDE.md` orders Casdoor (`docker-compose-auth.yml`, `http://localhost:8000`, admin `admin/123`) → optional RagFlow (`http://localhost:18080`) → `.env` (`HOST_BASE_ADDRESS`, `CONSOLE_CASDOOR_URL/ID/APP/ORG`) → `docker compose up -d` → Platform Account Management (docs/DEPLOYMENT_GUIDE.md:27-90,127-220). `DEPLOYMENT_FAQ.md` covers upgrade (`down`, `git pull`, `pull`, reconfigure), blank page recovery (`down -v`, `git restore docker`, pin `ASTRON_AGENT_VERSION`), image mirrors (`ghcr.nju.edu.cn`, domestic Docker mirrors), and `git clone` mirrors (docs/DEPLOYMENT_FAQ.md:7-54).

## Configuration and observability
`guide/config.md` groups Infrastructure, Models/AI, Platform (MCP/RPA/tenant), Auth/Security, pointing to Configuration Reference, Auth guide, Project Modules (docs/guide/config.md:9-39). `CONFIGURATION.md` marks items User Required / Use Default / Required / Optional / Conditional, defaults MinIO to `minioadmin`/`minioadmin123` on host loopback, and requires manual `CONSOLE_CASDOOR_URL/ID/APP/ORG` plus `HOST_BASE_ADDRESS` (docs/CONFIGURATION.md:8-35).

| Variable | Default | Purpose |
|---|---|---|
| `LANGFUSE_ENABLED` | `false` | Independent Langfuse exporter switch |
| `LANGFUSE_PUBLIC_KEY` / `LANGFUSE_SECRET_KEY` | empty | Project keys, required when enabled |
| `ASTRON_TRACE_CONTEXT_SECRET` | empty | Cross-service HMAC secret, shared by Agent+Workflow |
| `LANGFUSE_HOST` | `https://cloud.langfuse.com` | Base URL; endpoint derived as `<HOST>/api/public/otel/v1/traces` |
| `LANGFUSE_CAPTURE_INPUT_OUTPUT` | `false` | Allow prompt/response export |
| `LANGFUSE_MAX_ATTRIBUTE_LENGTH` | `8192` | String truncation bound |
| `LANGFUSE_ENVIRONMENT` | `default` | `[a-z0-9_-]`, ≤40 chars, not starting `langfuse` |
| `LANGFUSE_RELEASE` | empty | Release label |

Compose passes all settings to both services (`up -d --force-recreate core-workflow core-agent`); Helm requires `langfuse.existingSecret.name` with keys `public-key/secret-key/trace-context-secret` (docs/guide/observability.md:93-142). Verified matrix is Langfuse v4.x (v4.6.0 self-hosted), Python ≥3.11, OTel 1.25.x (Workflow) / 1.27.x (Agent), OTLP/HTTP only (docs/guide/observability.md:18-30).

## Contribution, safety, governance
`contribute-to-docs.md` mandates English at `docs/X.md` with Chinese mirror `docs/zh/X.md`, sidebar/nav registration in `config.mts` for both locales, images from `docs/imgs/`, `git commit -s -m "docs: ..."`, and CI `docs:build` before auto-deploy of the live site (docs/contribute-to-docs.md:26-66). Local preview is `cd docs; npm install; npm run docs:dev` with `docs:build` as CI gate (docs/contribute-to-docs.md:17-22; docs/faq.md:20-24). `faq.md` notes Pages builds `docs/` VitePress output, not legacy `website/`, with `GitHub Actions` as deployment source (docs/faq.md:6-14).

`CONTENT_SAFETY.md` (updated August 13, 2026) states audit is `AUDIT_ENABLE=0` by default, requires operator-configured iFLYTEK audit service, discloses audited text to that service, and leaves media audit unimplemented (docs/CONTENT_SAFETY.md:39-60). `CONTRIBUTING.md` requires Java 21+, Maven 3.8+, Node 18+, Python 3.9+, Go 1.21+, Docker/Compose, Conventional Commits, and `make dev-setup | format | test | build` flows (docs/CONTRIBUTING.md:28-60,148-160). `PROJECT_MODULES.md`, `Makefile-readme.md`, `PRE-COMMIT.md`, `PRIVACY_AND_DATA_GOVERNANCE.md`, `README.md` (plus `zh/` and `ja/` mirrors) carry module map, build, hooks, privacy, and overview content.

## Skill and helpers
`skills/astron-workflow-dsl/SKILL.md` targets console export format v1 (`flowMeta/flowData`, `dslVersion: v1`), with `advancedConfig` as JSON-encoded string, single-doc 2-space YAML, quoted `{{var}}`, execution type from `id` `::` prefix (e.g. `spark-llm::<UUID>`), `ref` vs `literal` bindings, `sourceHandle` as case/intent ID, no `variable-aggregation` for new flows, and `ifly-code` `def main(text)` convention (docs/skills/astron-workflow-dsl/SKILL.md:7-35,39-80). `xinghuo_rag_tool.html` is a standalone Chinese RAG-dataset creation page.

Truncated in chunk: `AstronCasesPage.vue`, `AstronHomePage.vue`, `CONFIGURATION.md`, `DEPLOYMENT_GUIDE.md`, `DEPLOYMENT_GUIDE_WITH_AUTH.md`, `DEPLOYMENT_GUIDE_WITH_AUTH_RPA.md`, `guide/integration.md` tail, `guide/observability.md` tail, `skills/.../SKILL.md` tail, `xinghuo_rag_tool.html`, `zh/CONFIGURATION.md`, and `zh/guide/observability.md` tail were cut; claims above use only visible lines.

**Covers:** `docs/.vitepress/config.mts`, `docs/.vitepress/examples.data.ts`, `docs/.vitepress/theme/AstronCasesPage.vue`, `docs/.vitepress/theme/AstronHomePage.vue`, `docs/.vitepress/theme/ExamplesGallery.vue`, `docs/.vitepress/theme/Layout.vue`, `docs/.vitepress/theme/custom.css`, `docs/.vitepress/theme/index.ts`, `docs/CONFIGURATION.md`, `docs/CONTENT_SAFETY.md`, `docs/CONTRIBUTING.md`, `docs/DEPLOYMENT_FAQ.md`, `docs/DEPLOYMENT_GUIDE*.md`, `docs/Makefile-readme.md`, `docs/PRE-COMMIT.md`, `docs/PRIVACY_AND_DATA_GOVERNANCE.md`, `docs/PROJECT_MODULES.md`, `docs/README.md`, `docs/cases/index.md`, `docs/contribute-to-docs.md`, `docs/examples.md`, `docs/faq.md`, `docs/guide/config.md`, `docs/guide/deploy.md`, `docs/guide/integration.md`, `docs/guide/observability.md`, `docs/guide/quick-start.md`, `docs/index.md`, `docs/ja/README.md`, `docs/package.json`, `docs/skills/astron-workflow-dsl/SKILL.md`, `docs/xinghuo_rag_tool.html`, and `docs/zh/` mirrors (54 source files)
