[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** `docs/` is the Mintlify site that documents how to use, embed, extend, and self-host Activepieces.
## Key points
- `docs/` is a Mintlify starter-kit site previewed with `mint dev` at `http://localhost:3000` and deployed automatically after pushing to the default branch (`docs/README.md:35-67`).
- Site identity and navigation live in `docs/docs.json`, which sets `"name": "Activepieces"`, `"theme": "mint"`, `"colors"` to `"#9675FF"`, plus `navbar`, `redirects`, and tabbed `navigation` (`docs/docs.json:1-7`).
- Reusable callouts live in `docs/_snippets/`, including the enterprise crown note, the embed enterprise note, the `AP_EXECUTION_MODE` matrix, and the OAuth2-apps tip (`docs/_snippets/enterprise-feature.mdx:1-4`, `docs/_snippets/execution-mode.mdx:1-7`).
- Product documentation covers admin guides (pieces, connections, releases, SCIM, secret managers, SSO, concurrency), flows, agents, tables, and AI chat (`docs/admin-guide/overview.mdx:1-68`, `docs/agents/overview.mdx:1-48`, `docs/flows/building-flows.mdx:1-19`).
- Piece-authoring documentation walks from `npm run cli pieces create` (`Piece Name`, `Package Name`, `Piece Type`) through `createPiece`/`PieceAuth` examples to publishing, bundling, versioning, and AI metadata (`docs/build-pieces/building-pieces/piece-definition.mdx:1-54`, `docs/build-pieces/piece-reference/ai-metadata.mdx:1-75`).
- Install/operate documentation spans `curl -fsSL https://get.activepieces.com | sh` quick install, Docker Compose/Helm/AWS/GCP/Railway options, production setup, worker groups, S3/SSL/OpenTelemetry, architecture (benchmark, waitpoints, sandboxing, network security), and the exhaustive `AP_*` environment-variable reference (`docs/install/overview.mdx:1-16`, `docs/install/reference/environment-variables.mdx:1-60`).
- Embedding and MCP documentation specifies RS256 JWT provisioning claims (`externalUserId`, `externalProjectId`, `role`, `version`, `pieceSet`, `concurrencyPoolKey`, `concurrencyPoolLimit`) and the MCP discovery→inspect→execute workflow (`ap_search_actions`/`ap_search_triggers` → `ap_get_piece_props` → `ap_run_action`/`ap_build_flow`) gated by `AP_TOOL_SEARCH_ENABLED` (`docs/embedding/provision-users.mdx:1-118`, `docs/mcp/tool-search.mdx:1-50`).
- API endpoint pages are thin OpenAPI bindings (`openapi: POST /v1/pieces`, `openapi-schema: piece`) with seek pagination via `limit`/`cursor` returning `{ "data": [], "next": "string", "previous": "string" }` under `Authorization: Bearer {API_KEY}` (`docs/endpoints/overview.mdx:1-39`, `docs/endpoints/pieces/install.mdx:1-4`).
---
## Site scaffold (`docs.json`, `README.md`, `custom.css`, `_snippets/`)
Mintlify starter kit verbatim (`docs/README.md:35-55`):

```
npm i -g mint
mint dev
```

> View your local preview at `http://localhost:3000`.

Publishing: install the GitHub app from the dashboard; changes deploy to production automatically after pushing to the default branch (`docs/README.md:65-67`).

Site header verbatim (`docs/docs.json:1-7`):

```json
{
   "$schema": "https://mintlify.com/docs.json",
   "theme": "mint",
   "name": "Activepieces",
   "colors": {
      "primary": "#9675FF",
      "light": "#9675FF",
      "dark": "#9675FF"
   }
}
```

Navigation tabs include `Get Started` (Overview, Agents, Flows, Tables, Build with AI, About+Handbook), `Install Activepieces`, plus build-pieces, embedding, endpoints, admin, MCP groups (`docs/docs.json:33-120`). `redirects` map legacy paths, e.g. `/getting-started/introduction` → `/overview/welcome` and `/install/configuration/environment-variables` → `/install/reference/environment-variables` (`docs/docs.json:64-90`).

`docs/custom.css:1-13` scopes live property previews under `.pp` to avoid touching Mintlify styles:

```css
.pp {
  --pp-primary: hsl(257 74% 57%);
  box-sizing: border-box;
  border: 1px solid var(--pp-border);
  border-radius: 12px;
  max-width: 560px;
}
```

Snippets verbatim:

```mdx
<Note icon="crown">
This is a paid feature. See [plans and pricing](https://www.activepieces.com/pricing), or [talk to sales](https://www.activepieces.com/sales) about an enterprise plan.
</Note>
```
(`docs/_snippets/enterprise-feature.mdx:1-4`)

```mdx
<Tip>
If you would like your users to use your own OAuth2 apps, we recommend you check [this](/admin-guide/guides/manage-oauth2).
</Tip>
```
(`docs/_snippets/replace-oauth2-apps.mdx:1-3`)

Execution-mode matrix (`docs/_snippets/execution-mode.mdx:1-7`):

| Name | Supports NPM in Code Piece | Requires Docker to be Privileged | Performance | Secure for Multi Tenant | Reusable Workers | Environment Variable |
|---|---|---|---|---|---|---|
| V8/Code Sandboxing | ❌ | No | Fast & Lightweight | ✅ | ✅ | Set `AP_EXECUTION_MODE` to `SANDBOX_CODE_ONLY` |
| No Sandboxing | ✅ | No | Fast & Lightweight | ❌ | ✅ | Set `AP_EXECUTION_MODE` to `UNSANDBOXED` |
| Kernel Namespaces Sandboxing | ✅ | Yes | Slow & CPU Intensive | ✅ | ❌ | Set `AP_EXECUTION_MODE` to `SANDBOX_PROCESS` |
| Combined Sandboxing | ❌ | Yes | Medium & CPU Intensive | ✅ | ✅ | Set `AP_EXECUTION_MODE` to `SANDBOX_CODE_AND_PROCESS` |

## Product guides (admin, flows, agents, tables)
`docs/admin-guide/overview.mdx` frames platform administration; guides include AI Capabilities (Web Search, Web Scraping, Image Generation via Platform Admin → Catalogue → AI Center → Capabilities) (`docs/admin-guide/guides/ai-capabilities.mdx:1-53`), Connections vs Global Connections (per-project account vs shared account; filters by name, status, piece, project, owner) (`docs/admin-guide/guides/connections.mdx:1-45`, `docs/admin-guide/guides/global-connections.mdx:1-75`), Pieces two-level model (Platform Level install/remove; Piece Sets per-project visibility plus Required actions publishing rule `At least one` vs `All required actions`) (`docs/admin-guide/guides/manage-pieces.mdx:1-140`), and Project Releases sources `Git` / `Project` / `Rollback` with `Write Project Release` permission (`docs/admin-guide/guides/project-releases.mdx:1-60`).

Concurrency verbatim rule (`docs/admin-guide/guides/manage-concurrency.mdx:1-43`): `Max Concurrent Jobs` in Project Settings > General; over-limit runs queue and retry with exponential backoff; embedding groups pools via JWT `concurrencyPoolKey` + `concurrencyPoolLimit` claims.

RBAC table (`docs/admin-guide/guides/permissions.mdx:1-104`):

| Permission | Admin | Editor | Operator | Viewer |
|---|---|---|---|---|
| View Flows | ✓ | ✓ | ✓ | ✓ |
| Edit Flows | ✓ | ✓ | | |
| Publish / Toggle Flows | ✓ | ✓ | ✓ | |
| View Runs | ✓ | ✓ | ✓ | ✓ |
| Retry Runs | ✓ | ✓ | ✓ | |
| Edit Connections | ✓ | ✓ | ✓ | |
| Add/Remove Project Members | ✓ | | | |
| Configure Git Repo / Pull / Push | ✓ | | | |

Event Streaming sends every audit event as OTLP log records (`service.name` = `activepieces`, `scope.name` = `activepieces.event-streaming`, `severityText`/`severityNumber` = `INFO`/`9`, `body` = full event JSON) or Raw JSON to a webhook, with write-only encrypted headers rebound to the URL (`docs/admin-guide/guides/event-streaming.mdx:1-171`).

Secret managers: AWS (IAM `secretsmanager:GetSecretValue`, `ListSecrets`, `DescribeSecret`; fields Access Key, Secret Key, Region; reference via `Secret Name` + `Secret Json key`) (`docs/admin-guide/guides/secret-managers/aws.mdx:1-76`), CyberArk Conjur (host/API-key auth, `host/`-prefixed Login ID, secret key form `policy_id/variable_id`) (`docs/admin-guide/guides/secret-managers/cyberark-conjur.mdx:1-139`), HashiCorp Vault (KV v2 + AppRole; path form `mount/data/path/to/secret/key`) (`docs/admin-guide/guides/secret-managers/hashicorp.mdx:1-80`).

Flows/agents/tables: `docs/flows/building-flows.mdx`, `passing-data.mdx`, `using-formulas.mdx`, `formula-reference.mdx`, `project-variables.mdx`, `flow-approvals.mdx`; `docs/agents/overview.mdx`, `create.mdx`, `manage.mdx`, `tools.mdx`, `knowledge.mdx`, `in-flows.mdx`; `docs/tables/overview.mdx`, `fields.mdx`, `in-flows.mdx`, `with-agents.mdx`, `import-export.mdx`; `docs/ai/chat.mdx`.

## Piece development (`build-pieces/`)
Recommended path is Build with AI via the piece-builder skill; manual path scaffolds with `npm run cli pieces create` asking `Piece Name`, `Package Name`, `Piece Type` (custom vs community) and generating `packages/pieces/community/gelato/` (`docs/build-pieces/building-pieces/overview.mdx:1-36`, `docs/build-pieces/building-pieces/piece-definition.mdx:1-54`).

Auth example verbatim (`docs/build-pieces/building-pieces/piece-authentication.mdx:1-39`):

```ts
import { PieceAuth, createPiece } from '@activepieces/pieces-framework';

export const gelatoAuth = PieceAuth.SecretText({
  displayName: 'API Key',
  required: true,
  description: 'Please use **test-key** as value for API Key',
});
```

Piece skeleton verbatim (`docs/build-pieces/building-pieces/piece-definition.mdx:39-52`):

```ts
export const gelato = createPiece({
  displayName: 'Gelato',
  description: '',
  logoUrl: 'https://cdn.activepieces.com/pieces/gelato.png',
  auth: PieceAuth.None(),
  minimumSupportedRelease: '0.36.1',
  authors: [],
  actions: [],
  triggers: [],
});
```

Reference covers actions, triggers (polling vs webhook), `Property`, validation, authentication variants, custom API calls, files, flow-control, i18n, large-file streaming, output schema, persistent storage, versioning, `aiMetadata`/audience, plus sharing (community/contribute/private) and ops (bundling, private fork, publish, testing, CI/CD, `npm run pieces -- build --name=your-piece-name` tarball upload) (`docs/build-pieces/piece-reference/properties.mdx`, `docs/build-pieces/piece-reference/ai-metadata.mdx:1-75`, `docs/build-pieces/misc/bundling-pieces.mdx:1-72`, `docs/admin-guide/guides/manage-pieces.mdx:96-102`).

## Deploy and operate (`install/`)
Quick install verbatim (`docs/install/overview.mdx:1-16`):

```bash
curl -fsSL https://get.activepieces.com | sh
```

Options: recommended Docker Compose (PostgreSQL + Redis), Helm (only with an existing cluster), Cloud (fastest/managed), plus community templates AWS (Pulumi), GCP (VM), Railway, Elestio, Easypanel, PikaPods, RepoCloud, Zeabur (`docs/install/overview.mdx:16-108`, `docs/install/options/docker-compose.mdx:1-267`, `docs/install/options/helm.mdx:1-258`).

Configure/operate: `production-setup.mdx`, `separate-workers.mdx`, `sandboxing.mdx`, `setup-ssl.mdx`, `setup-s3.mdx`, `setup-app-webhooks.mdx`, `setup-opentelemetry.mdx`, `telemetry.mdx`, `rollback.mdx`, `worker-groups.mdx`, `enterprise-license.mdx`. Architecture: `overview.mdx`, `autoscaling.mdx`, `benchmark.mdx`, `durable-execution.mdx`, `latency.mdx`, `network-security.mdx` (`AP_NETWORK_MODE=STRICT`, allow-list `AP_SSRF_ALLOW_LIST`), `piece-syncing.mdx` (hourly npm auto-sync, pinned step versions), `sandboxing.mdx`, `waitpoints.mdx` (webhook + delay, survives restarts), `workers.mdx`. Guarantees: crash-recovery, disaster-recovery, execution-isolation, reserved-resources (`0.5 vCPU / 1 GB` per single-flow worker per changelog). Troubleshooting: bullboard, reset-password, truncated-logs (25 MB cap, inputs truncated to `(truncated)`, outputs never truncated, overflow fails `LOG_SIZE_EXCEEDED`), websocket-issues.

Environment-variable reference (`docs/install/reference/environment-variables.mdx:1-371`) groups Core (`AP_FRONTEND_URL` ❗, `AP_ENCRYPTION_KEY` ❗, `AP_JWT_SECRET` ❗, `AP_CONFIG_PATH`=`~/.activepieces`, `AP_MCP_URL`, `AP_INTERNAL_URL`, `AP_TELEMETRY_ENABLED`=`true`), Database, Redis & queue, Execution & sandboxing (`AP_EXECUTION_MODE`, `AP_WORKER_CONCURRENCY`, `AP_MAX_FILE_SIZE_MB`), Limits & retention, S3, SMTP, Auth & SSO, Pieces & flows, Tool search (`AP_TOOL_SEARCH_ENABLED`, `AP_OPENAI_API_KEY`). Breaking-changes log (`docs/install/reference/breaking-changes.mdx:1-975`) and limits (`docs/install/reference/limits.mdx:1-147`) accompany it.

## Embedding and MCP
Provisioning is RS256 JWT via Platform Settings → Signing Keys; header `{"alg":"RS256","typ":"JWT","kid":"SIGNING_KEY_ID"}` and payload claims `version` (`v3` legacy `piecesTags`/`piecesFilterType` vs `v4` `pieceSet`), `externalUserId`, `externalProjectId`, `projectDisplayName`, `firstName`, `lastName`, `role` (`EDITOR`/`VIEWER`/`ADMIN`), `exp`, `tasks`, `aiCredits`, `concurrencyPoolKey`, `concurrencyPoolLimit` (`docs/embedding/provision-users.mdx:86-118`). SDK (`embed/0.16.0.js` etc.) exposes `configure()`, `navigate()`, `authorizeMcp({ authRequestId })`, `mcpSettings()`, `embedding.initialRoute`, `hideTables`, `hideGlobalSearch`, `formulasDocsUrl` (`docs/embedding/sdk-changelog.mdx:1-162`, `docs/embedding/embed-builder.mdx:1-103`).

MCP quick start: Settings → MCP Server on → copy Server URL `https://your-instance.com/mcp`; OAuth in Cursor/Claude Desktop/Windsurf/Claude.ai; categories Discovery (always on) + Flow Management/Building, Router & Branching, Annotations, Tables, Testing & Runs (`docs/mcp/overview.mdx:1-84`). Tool-search workflow is Discover (`ap_search_actions`/`ap_search_triggers`, params `query` required, `limit` default 5 max 20, optional `pieceName`) → Inspect (`ap_get_piece_props`, params `pieceName`, `actionOrTriggerName`, `type`, optional `auth`/`flowId`/`input`) → Execute (`ap_run_action` costs 1 credit, `ap_build_flow`); modes `semantic` (embedding configured) vs `keyword` (fallback); every response includes active `mode` (`docs/mcp/tool-search.mdx:1-50`, `docs/mcp/tools.mdx:1-140`).

## Endpoints reference (`endpoints/`)
Auth and pagination verbatim (`docs/endpoints/overview.mdx:47-74`):

```
Authorization: Bearer {API_KEY}
```

```json
{
    "data": [],
    "next": "string",
    "previous": "string"
}
```

Seek pagination uses `limit` + `cursor` query parameters. Each resource page is a 4–5 line front-matter binding, e.g. `openapi: POST /v1/pieces` (`docs/endpoints/pieces/install.mdx:1-4`), `openapi-schema: piece` (`docs/endpoints/pieces/schema.mdx:1-5`), `openapi: DELETE /v1/project-members/{id}` (`docs/endpoints/project-members/delete.mdx:1-4`), covering connections, embedding, flow-runs, flows, folders, git-repos, global-connections, pieces, project-members, project-releases, projects, sample-data, templates, user-invitations, users, variables, worker-machines.

## Changelog, handbook, and truncation note
`docs/about/changelog.mdx:1-240` logs September 2026 (reusable/chat agents), August 2026 (`ap_search_actions`/`ap_search_triggers`, `aiMetadata`, audience, `AP_TOOL_SEARCH_ENABLED`), June 2026 (lightweight workers, bundled pieces, 1:10 app-to-worker scaling), April 2026 (waitpoints, `AP_NETWORK_MODE=STRICT`, concurrency pools with `concurrencyPoolKey`/`concurrencyPoolLimit`), March 2026 (worker v2, race/benchmark/smoke tests). `docs/handbook/*` holds customer-support, engineering onboarding/playbooks/postmortems, hiring, people, product guidance.

Truncated in the chunk — do not infer beyond excerpts: `docs/about/changelog.mdx`, `docs/admin-guide/guides/event-streaming.mdx`, `docs/admin-guide/guides/project-replace-cli.mdx`, `docs/build-pieces/piece-reference/properties.mdx`, `docs/custom.css`, `docs/docs.json`, `docs/flows/formula-reference.mdx`, `docs/handbook/engineering/playbooks/e2e-tests.mdx`, `docs/install/architecture/benchmark.mdx`, `docs/install/options/helm.mdx`, `docs/install/reference/breaking-changes.mdx`, `docs/install/reference/environment-variables.mdx`, `docs/mcp/tools.mdx`, `docs/overview/welcome.mdx`, `docs/resources/diagrams/*`, `docs/snippets/prop-previews.jsx`.

**Covers:** `docs/README.md`, `docs/docs.json`, `docs/custom.css`, `docs/_snippets/`, `docs/about/`, `docs/admin-guide/`, `docs/agents/`, `docs/ai/`, `docs/build-pieces/`, `docs/embedding/`, `docs/endpoints/`, `docs/flows/`, `docs/handbook/`, `docs/install/`, `docs/mcp/`, `docs/overview/`, `docs/resources/diagrams/`, `docs/snippets/prop-previews.jsx`, `docs/tables/`
