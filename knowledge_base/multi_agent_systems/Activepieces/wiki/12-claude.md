[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .claude
**In one sentence:** The `.claude` directory is the repo-scoped Claude assistant configuration that provides specialized subagents, guardrail rules, and tool/plugin settings for AI-assisted development on Activepieces.
## Key points
- Defines a `changelog` subagent (`model: sonnet`) that writes enterprise-grade, end-user-focused release notes in Mintlify `<Update>` format into `docs/about/changelog.mdx` (`.claude/agents/changelog.md:2-4`, `.claude/agents/changelog.md:15-21`).
- Defines a `server` backend subagent scoped to `packages/server/api` for Fastify endpoints, database operations, and job queues, requiring `packages/server/AGENTS.md` plus per-module `brain/<area>/<name>.md` reads before edits (`.claude/agents/server.md:2-3`, `.claude/agents/server.md:15-17`).
- Defines a `web` frontend subagent scoped to `packages/web` for React components, flow builder, and frontend architecture, requiring `packages/web/CLAUDE.md` patterns (`.claude/agents/web.md:2-3`, `.claude/agents/web.md:15`).
- Encodes backend guardrails as rules: multi-tenant query filtering by `projectId`/`platformId`, TypeORM entity/migration registration steps, and CE/EE edition separation via `hooksFactory.create<T>(ceDefault)` + `.set(eeImpl)` (`.claude/rules/data-isolation.md:1-2`, `.claude/rules/entity-registration.md:1-4`, `.claude/rules/edition-safety.md:1-2`).
- Encodes outbound-HTTP and packaging guardrails: `safeHttp.axios` / `safeHttp.createAxios({ ... })` with `request-filtering-agent` SSRF protection (opt-out via `AP_SSRF_ALLOW_LIST`), and the thin-vs-thick `packages/core/*` import boundary (`.claude/rules/safe-http.md:1-3`, `.claude/rules/core-packages.md:3-7`).
- Encodes a self-hosting default of zero setup for any feature needing a new env var, secret, key, piece auth method, or DB extension (`.claude/rules/self-hosting.md:1`).
- Locks tool behavior in `.claude/settings.json` by denying `Read(**/.env*)`, enabling three plugins, adding two extra marketplaces, and registering a `context7` MCP server over `npx -y @upstash/context7-mcp` (`.claude/settings.json:2-4`, `.claude/settings.json:5-9`, `.claude/settings.json:26-33`).
---
## Agents
Covers `.claude/agents/changelog.md` (`.claude/agents/changelog.md:1-55`), `.claude/agents/server.md` (`.claude/agents/server.md:1-26`), `.claude/agents/web.md` (`.claude/agents/web.md:1-27`).

All three agents declare frontmatter `model: sonnet` with tools `Read`, `Edit`, `Write`, `Glob`, `Grep`, `Bash` (`.claude/agents/changelog.md:4-12`, `.claude/agents/server.md:4-12`, `.claude/agents/web.md:4-12`); `server` and `web` additionally list `Agent` (`.claude/agents/server.md:12`, `.claude/agents/web.md:12`), while `changelog` lists `WebSearch` instead (`.claude/agents/changelog.md:12`).

Changelog agent (`name: changelog`):

```md
description: Writes changelog entries for Activepieces releases. Produces enterprise-grade, end-user-focused update notes in Mintlify format.
```

Target file is `docs/about/changelog.mdx` (`.claude/agents/changelog.md:21`), using Mintlify's `<Update>` component format (`.claude/agents/changelog.md:25-33`):

```mdx
<Update label="Month Year" description="Title of the Update">
  Description of changes here. Focus on what users can now do.

  [Read more](/docs/relevant-page)
</Update>
```

Writing guidelines are end-user outcomes only: professional trustworthy tone, no internal workflow/CI-CD detail, `Read more` links when a docs page exists, grouped related changes, concise few-sentence entries, new entries at the top before existing ones with the GitHub Releases link kept at the bottom (`.claude/agents/changelog.md:35-47`).

Server agent (`name: server`):

```md
description: Backend agent for the Activepieces server API (packages/server/api). Specializes in Fastify endpoints, database operations, job queues, and backend architecture.
```

Key non-obvious rules, verbatim (`.claude/agents/server.md:18-24`):

- Register new entities in `getEntities()` in `database-connection.ts`
- Register new migrations in `getMigrations()` in `postgres-connection.ts`
- Use `FastifyPluginAsyncZod` (NOT Typebox) for controllers
- EE code in `src/app/ee/` only — never import EE from CE
- Every endpoint needs `securityAccess` config
- Filter all queries by `projectId` or `platformId`

Web agent (`name: web`):

```md
description: Frontend agent for the Activepieces web application (packages/web). Specializes in React components, UI features, flow builder, and frontend architecture.
```

Key non-obvious rules, verbatim (`.claude/agents/web.md:18-24`):

- Reset forms via `key` prop, not `form.reset()`
- Server errors to `root.serverError` (FormMessage auto-translates)
- Check `EmbeddingState` for components that may be embedded
- Feature flags via `flagsHooks.useFlag()` and `<FlagGuard>`
- Routes need 4 wrappers: `React.lazy()` + `ProjectRouterWrapper` + `RoutePermissionGuard` + `SuspenseWrapper`
- Translations: add to `en/translation.json` only
- Use `cn()` from `@/lib/utils` for className composition

## Rules
Covers `.claude/rules/core-packages.md` (`.claude/rules/core-packages.md:1-8`), `.claude/rules/data-isolation.md` (`.claude/rules/data-isolation.md:1-3`), `.claude/rules/edition-safety.md` (`.claude/rules/edition-safety.md:1-3`), `.claude/rules/entity-registration.md` (`.claude/rules/entity-registration.md:1-5`), `.claude/rules/safe-http.md` (`.claude/rules/safe-http.md:1-4`), `.claude/rules/self-hosting.md` (`.claude/rules/self-hosting.md:1-2`).

| Rule file | Constraint |
|---|---|
| `core-packages.md` | `packages/core/<name>` maps to `@activepieces/core-<name`, except `packages/core/shared` keeps `@activepieces/shared` (`.claude/rules/core-packages.md:1-2`) |
| `core-packages.md` | Thin members `core-utils`, `core-piece-types`, `core-formula`, `core-execution` MUST NOT import `@activepieces/shared`, `@activepieces/server-*`, piece, or web/React packages; dual-format CJS + ESM with `"sideEffects": false` (`.claude/rules/core-packages.md:5-6`) |
| `core-packages.md` | Pieces/engine may import `@activepieces/core-utils \| core-piece-types \| core-formula \| core-execution` but never `@activepieces/shared`; pieces get symbols re-exported via `@activepieces/pieces-framework` (`.claude/rules/core-packages.md:7`) |
| `data-isolation.md` | ALL database queries MUST filter by `projectId` or `platformId`; multi-project connections use `ArrayContains([projectId])` on `projectIds` (`.claude/rules/data-isolation.md:1-2`) |
| `edition-safety.md` | Never import from `src/app/ee/` in CE code; extend CE in EE via `hooksFactory.create<T>(ceDefault)` in CE then `.set(eeImpl)` in `app.ts` edition switch (`.claude/rules/edition-safety.md:1-2`) |
| `entity-registration.md` | New TypeORM entity requires: add to `getEntities()` in `packages/server/api/src/app/database/database-connection.ts`, plus create migration + import in `postgres-connection.ts` + add to `getMigrations()`; no auto-discovery (`.claude/rules/entity-registration.md:1-4`) |
| `safe-http.md` | Outbound HTTP in `packages/server/{api,worker,utils}` must use `safeHttp.axios` or `safeHttp.createAxios({ ... })` from `@activepieces/server-utils`; never raw `fetch(...)` / `axios.create(...)` for user-input, admin-config, OAuth, or integration URLs (`.claude/rules/safe-http.md:1-2`) |
| `safe-http.md` | Hardcoded calls to `api.activepieces.com` / `secrets.activepieces.com` use `apAxios`, itself built on `safeHttp`; SSRF allow-list via `AP_SSRF_ALLOW_LIST` (`.claude/rules/safe-http.md:2-3`) |
| `self-hosting.md` | New env var / secret / key / piece auth / DB extension must default to zero setup; see `docs/handbook/engineering/playbooks/building-for-self-hosting.mdx` (`.claude/rules/self-hosting.md:1`) |

## Settings
Covers `.claude/settings.json` (`.claude/settings.json:1-37`).

```json
{
  "permissions": {
    "deny": [
      "Read(**/.env*)"
    ]
  },
  "enabledPlugins": {
    "frontend-design@claude-plugins-official": true,
    "ponytail@ponytail": true,
    "craftspace@craftspace": true
  },
  "extraKnownMarketplaces": {
    "ponytail": {
      "source": {
        "source": "github",
        "repo": "DietrichGebert/ponytail",
        "ref": "v4.8.4"
      }
    },
    "craftspace": {
      "source": {
        "source": "github",
        "repo": "abuaboud/craftspace-plugin"
      }
    }
  },
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": [
        "-y",
        "@upstash/context7-mcp"
      ]
    }
  }
}
```

Permissions deny exactly one pattern, `Read(**/.env*)` (`.claude/settings.json:2-4`). Three plugins are enabled: `frontend-design@claude-plugins-official`, `ponytail@ponytail`, `craftspace@craftspace` (`.claude/settings.json:5-9`). Two extra marketplaces are pinned by GitHub source: `DietrichGebert/ponytail` at `ref v4.8.4` and `abuaboud/craftspace-plugin` with no ref (`.claude/settings.json:10-21`). One MCP server `context7` runs `npx -y @upstash/context7-mcp` (`.claude/settings.json:26-33`).

**Covers:** `.claude/agents/changelog.md`, `.claude/agents/server.md`, `.claude/agents/web.md`, `.claude/rules/core-packages.md`, `.claude/rules/data-isolation.md`, `.claude/rules/edition-safety.md`, `.claude/rules/entity-registration.md`, `.claude/rules/safe-http.md`, `.claude/rules/self-hosting.md`, `.claude/settings.json`
