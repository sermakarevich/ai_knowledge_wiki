[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** The `docs/` collection is the Mintlify-based MDX source for the published Trigger.dev documentation site, covering authoring conventions, navigation config, and conceptual/how-to/reference pages for tasks, agents, realtime, and operations.
## Key points
- `docs/` is a Mintlify documentation site whose main config is `docs.json`, with navigation defined via `navigation.dropdowns` → groups → pages (`docs/CLAUDE.md`, chunk 13-docs.md:15-22).
- New pages are added by creating an MDX file and registering its path in `docs.json` navigation under the correct group (`docs/CLAUDE.md`, chunk 13-docs.md:36-39).
- Pages are MDX with `title`, `description`, and optional `sidebarTitle` frontmatter, and use Mintlify components `<Note>`, `<Warning>`, `<Info>`, `<Tip>`, `<CodeGroup>`, `<Expandable>`, `<Steps>`/`<Step>`, `<Card>`/`<CardGroup>` (`docs/CLAUDE.md`, chunk 13-docs.md:26-52).
- Code examples must import from `@trigger.dev/sdk` (never `@trigger.dev/sdk/v3`) and use language tags `typescript`, `bash`, `json` (`docs/CLAUDE.md`, chunk 13-docs.md:54-58).
- Local development runs `pnpm install` then `pnpm run dev --filter docs` and serves the site at `http://localhost:3050` (`docs/README.md`, chunk 13-docs.md:75-88).
- The `docs.json` site definition sets `"theme": "maple"`, `"name": "Trigger.dev"`, `favicon`, `colors.primary "#A8FF53"`, and a `navigation.dropdowns` tree starting with a `Documentation` dropdown (`docs/docs.json`, chunk 13-docs.md:16471-16490).
- The collection spans 397 source files across `ai/`, `ai-chat/`, `guides/`, `config/`, `deployment/`, `tasks/`, `realtime/`, `runs/`, `management/`, `snippets/`, and `images/` (`docs/CLAUDE.md` directory list, chunk 13-docs.md:60-70; file inventory, chunk 13-docs.md:5).
---
## Site scaffolding and authoring conventions
Authoring rules are defined in `docs/CLAUDE.md` (chunk 13-docs.md:12-70):

```yaml
---
title: "Page Title"
description: "Brief description for SEO and previews"
sidebarTitle: "Short Title"  # Optional, shown in sidebar if different from title
---
```

Supported structured components (chunk 13-docs.md:43-52):

| Component | Use |
|---|---|
| `<Note>` / `<Warning>` / `<Info>` / `<Tip>` | Callouts |
| `<CodeGroup>` | Multi-language/multi-file code examples |
| `<Expandable>` | Collapsible sections |
| `<Steps>` / `<Step>` | Step-by-step instructions |
| `<Card>` / `<CardGroup>` | Navigation layouts |

Directory map stated in `docs/CLAUDE.md` (chunk 13-docs.md:60-70):

| Directory | Contents per CLAUDE.md |
|---|---|
| `documentation/` | Core conceptual docs |
| `guides/` | How-to guides |
| `config/` | Configuration reference |
| `deployment/` | Deployment guides |
| `tasks/` | Task documentation |
| `realtime/` | Real-time features |
| `runs/` | Run management |
| `images/` | Image assets |

Dev workflow (`docs/README.md`, chunk 13-docs.md:75-88; `docs/package.json`, chunk 13-docs.md:35984-35998):

```
pnpm install
pnpm run dev --filter docs
# view at http://localhost:3050
```

```json
{
  "name": "docs",
  "version": "2.0.0",
  "description": "Trigger.dev documentation",
  "private": true,
  "scripts": { "dev": "npx mintlify@latest dev --port 3050" },
  "engines": { "node": ">=18.0.0" }
}
```

## Navigation config (`docs/docs.json`)
`docs/docs.json` (962 lines, chunk 13-docs.md:16468) defines the site header and dropdown tree (chunk 13-docs.md:16471-16490):

```json
{
  "$schema": "https://mintlify.com/docs.json",
  "theme": "maple",
  "name": "Trigger.dev",
  "colors": { "primary": "#A8FF53", "light": "#A8FF53", "dark": "#A8FF53" },
  "favicon": "/images/favicon.png",
  "contextual": { "options": ["copy", "view", "claude"] },
  "navigation": { "dropdowns": [{ "dropdown": "Documentation", "groups": [...] }] }
}
```

Top-level groups visible in the chunk excerpt (chunk 13-docs.md:16491-16556) include `Getting started` (`introduction`, `quick-start`, `manual-setup`, `video-walkthrough`, `how-it-works`, `limits`, `migrating-from-v3`), `Fundamentals` (nested `Tasks` group with `tasks/overview`, `tasks/schemaTask`, `tasks/scheduled`, plus `triggering`, `runs`, `apikeys`), `Building with AI` (`building-with-ai`, `MCP Server` group, `skills`, `mcp-agent-rules`), `Writing tasks` (`logging`, `errors-retrying`, `Wait` group with `wait`, `wait-for`, `wait-until`, `wait-for-token`, plus `queues`, `concurrency`, `versioning`, `machines`, `idempotency`, `runs/max-duration`, `runs/heartbeats`, `tags`, `runs/metadata`, `tasks/streams`, `run-usage`, `context`, `runs/priority`, `hidden-tasks`, `runs/bulk-actions`), and `Agents` (`ai-chat/overview`, `ai-chat/quick-start`, `Building agents` and `Features` groups).

## AI docs (`docs/ai/`, `docs/ai-chat/`)
`docs/ai/observability.mdx` (chunk 13-docs.md:91-268) documents opt-in LLM observability: set `experimental_telemetry: { isEnabled: true }` on Vercel AI SDK calls (`generateText`, `streamText`, `generateObject`), which renders each call as a span with model, provider, tokens, cost, and latency in the run trace (chunk 13-docs.md:100-131). AI SDK 7 requires installing `@ai-sdk/otel` and calling `registerTelemetry(new OpenTelemetry())`, while a `chat.agent()` run registers the adapter automatically (chunk 13-docs.md:133-144). Calls can be linked to prompt versions via `...resolved.toAISDKTelemetry()`, and usage is queryable from the `llm_metrics` table with TRQL (`response_model`, `gen_ai_system`, `total_tokens`, `total_cost`, `prompt_slug`, `prompt_version`) (chunk 13-docs.md:156-256).

`docs/ai/prompts.mdx` (chunk 13-docs.md:270-679) documents `prompts.define({ id, description, model, config, variables, content })` with Mustache `{{variable}}` / `{{#conditionalVar}}` syntax, resolution via handle `.resolve()` or `prompts.resolve<typeof handle>(slug, variables, { version | label })` (default: override if active, else `current`), AI SDK integration via `toAISDKTelemetry()`, `chat.prompt.set()` / `chat.toStreamTextOptions()`, and the management table `prompts.list()`, `prompts.versions(slug)`, `prompts.resolve()`, `prompts.promote()`, `prompts.createOverride()`, `prompts.updateOverride()`, `prompts.removeOverride()`, `prompts.reactivateOverride()` (chunk 13-docs.md:291-636).

`docs/ai-chat/` covers chat agents: `actions.mdx` (`actionSchema` + `onAction` with `chat.history` mutations, `chat.turn()` continuation, `trigger: "action-turn"`, chunk 13-docs.md:690-763), `anatomy.mdx` (three parts: agent task turn loop, durable session `.in`/`.out` keyed on `chatId`, frontend transport `useTriggerChatTransport`, chunk 13-docs.md:838-870), `backend.mdx` (three levels `chat.agent()` vs `chat.createSession()` vs raw primitives with lifecycle hooks, managed `streamText`, `chat.pipe()`, `chat.stream`, chunk 13-docs.md:930-1125), and `background-injection.mdx` (`chat.inject()` trusted `system` vs conversational lanes, `chat.defer()` vs `chat.deferBeforeOutput()`, chunk 13-docs.md:1182-1407).

## Guides, config, and deployment
`docs/guides/` holds `ai-agents/`, `community/`, `example-projects/`, `examples/`, `frameworks/` (bun, drizzle, nango, nextjs, nodejs, prisma, remix, sequin, supabase), `python/`, `use-cases/`, and `introduction.mdx` (file inventory, chunk 13-docs.md inventory lines). `docs/config/` holds `config-file.mdx` plus `extensions/` (`additionalFiles`, `additionalPackages`, `aptGet`, `audioWaveform`, `custom`, `emitDecoratorMetadata`, `esbuildPlugin`, `ffmpeg`, `lightpanda`, `overview`, `playwright`, `prismaExtension`, `puppeteer`, `pythonExtension`, `syncEnvVars`). `docs/deployment/` holds `overview.mdx`, `atomic-deployment.mdx`, `dev-branches.mdx`, `preview-branches.mdx`; `docs/self-hosting/` holds `docker.mdx`, `kubernetes.mdx`, `overview.mdx`, `security.mdx`, and `env/` (`supervisor.mdx`, `webapp.mdx`).

## Tasks, runs, realtime, observability
`docs/realtime/overview.mdx` (chunk 13-docs.md:38064-38130) defines Realtime as run-state updates plus continuous streaming, both served through `@trigger.dev/react-hooks` with `useRealtimeRun` (status/metadata/tags, Electric SQL, no task-code setup) vs `useRealtimeStream` (typed data via `streams.define()`), with combined use supported (chunk 13-docs.md:38073-38088). `docs/management/overview.mdx` (chunk 13-docs.md:32438-32497) shows the management API ships in `@trigger.dev/sdk` (`configure({ secretKey })`, `runs.list({ limit, status })`, multi-project via `new TriggerClient({ accessToken })`) (chunk 13-docs.md:32447-32497).

## Truncation note
Many file bodies in the chunk are cut with `... (truncated, N more characters)` markers instead of full text, so only the excerpted portions above are grounded; affected files include `docs/ai/prompts.mdx` (chunk 13-docs.md:678), `docs/ai-chat/backend.mdx` (chunk 13-docs.md:1170), `docs/ai-chat/background-injection.mdx` (chunk 13-docs.md:1451), `docs/ai-chat/changelog.mdx` (chunk 13-docs.md:1642), `docs/ai-chat/client-protocol.mdx` (chunk 13-docs.md:2065), `docs/ai-chat/compaction.mdx` (chunk 13-docs.md:2395), and dozens more flagged by the same marker through `docs/wait-for-token.mdx` (chunk 13-docs.md:19925).

**Covers:** `docs/CLAUDE.md`, `docs/README.md`, `docs/package.json`, `docs/docs.json`, `docs/ai/`, `docs/ai-chat/`, `docs/guides/`, `docs/config/`, `docs/deployment/`, `docs/self-hosting/`, `docs/tasks/`, `docs/realtime/`, `docs/runs/`, `docs/management/`, `docs/observability/`, `docs/snippets/`
