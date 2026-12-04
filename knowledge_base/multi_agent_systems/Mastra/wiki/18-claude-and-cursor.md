[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Claude and Cursor
**In one sentence:** The `.claude` tree holds the repo's agent-skill library (19 skill directories covering smoke testing, docs, frontend, and PR workflows) plus a plugin pin, while `.cursor/mcp.json` registers a single `mastra` docs MCP server.
## Key points
- The `.claude` component contains 115 source files and the `.cursor` component contains 1 source file (`.claude/settings.json:1`, `.cursor/mcp.json:1`).
- `.claude/settings.json` enables exactly one plugin, `ralph-wiggum@claude-plugins-official` (`.claude/settings.json:2-3`).
- `builder-smoke-test` is the largest skill: its `SKILL.md` drives a 15-section Agent Builder QA run with `--test`/`--scope` selection against a hermetic scaffolded project (`.claude/skills/builder-smoke-test/SKILL.md:3`, `.claude/skills/builder-smoke-test/SKILL.md:18-34`).
- `mastra-smoke-test` covers release smoke testing (alpha versioning PR → publish → stable → targeted checks) with a 12-area mandatory checklist (`.claude/skills/mastra-smoke-test/SKILL.md:16-45`, `.claude/skills/mastra-smoke-test/SKILL.md:66-80`).
- Docs work is split across `mastra-docs` (authoring policy index), `docs-audit` (report-only audits ending in one `run-checks.sh` invocation), and `docs-diagrams` (image-to-Mermaid conversion triage) (`.claude/skills/mastra-docs/SKILL.md:11-19`, `.claude/skills/docs-audit/SKILL.md:9`, `.claude/skills/docs-diagrams/SKILL.md:16-30`).
- Frontend quality is governed by `mastra-frontend` (design-system look-vs-layout boundary), `react-best-practices` (27 rules across 9 impact-ordered categories), and `tailwind-v4` (CSS-first config and v3 rename table) (`.claude/skills/mastra-frontend/SKILL.md:11-16`, `.claude/skills/react-best-practices/SKILL.md:11`, `.claude/skills/tailwind-v4/SKILL.md:23-33`).
- Test strategy skills rank MSW + typed `client-js` fixtures above Playwright E2E for playground packages, require BDD `when`-grouped Playwright specs for Studio, and prescribe `MockLanguageModelV2` integration tests for core error processors (`.claude/skills/playground-msw-tests/SKILL.md:18`, `.claude/skills/e2e-tests-studio/SKILL.md:36-43`, `.claude/skills/testing-core-processors/SKILL.md:18-22`).
- `.cursor/mcp.json` registers one MCP server named `mastra` that runs `pnpx tsx ./packages/mcp-docs-server/src/stdio.ts` with `REBUILD_DOCS_ON_START=true` (`.cursor/mcp.json:2-8`).
---
## Settings
Verbatim excerpt of `.claude/settings.json`:

```json
{
  "enabledPlugins": {
    "ralph-wiggum@claude-plugins-official": true
  }
}
```

| Parameter | Value | Location |
|---|---|---|
| `enabledPlugins.ralph-wiggum@claude-plugins-official` | `true` | `.claude/settings.json:3` |

## builder-smoke-test
Branch-QA skill for the Agent Builder feature set. It scaffolds a hermetic project (default `~/mastra-builder-smoke-tests/builder-smoke`, overridable via `--dir` or `$BUILDER_SMOKE_TEST_DIR`) linked to the current worktree through `pnpm` `link:` overrides, then runs 15 sections selected by `--test`/`--scope` (`.claude/skills/builder-smoke-test/SKILL.md:8`, `.claude/skills/builder-smoke-test/SKILL.md:60-67`).

| Parameter | Description | Default | Location |
|---|---|---|---|
| `--test` | Comma-separated section names | all sections | `.claude/skills/builder-smoke-test/SKILL.md:104` |
| `--scope` | Named group (`rbac`, `skills`, `agents`, `infra`, `ui`, `quick`) | none | `.claude/skills/builder-smoke-test/SKILL.md:105` |
| `--auth` | `on`, `off`, or `auto` | `auto` | `.claude/skills/builder-smoke-test/SKILL.md:106` |
| `--role` | Expected WorkOS role (`owner`, `admin`, `member`, `viewer`) | `admin` | `.claude/skills/builder-smoke-test/SKILL.md:107` |
| `--clean` | Delete test entities at end of each section | `false` | `.claude/skills/builder-smoke-test/SKILL.md:108` |
| `--skip-browser` | API/`curl` checks only | `false` | `.claude/skills/builder-smoke-test/SKILL.md:109` |
| `--dir` | Project directory the skill scaffolds into | `~/mastra-builder-smoke-tests/builder-smoke` | `.claude/skills/builder-smoke-test/SKILL.md:110` |
| `--reuse` | Skip `pnpm install` when deps exist | `false` | `.claude/skills/builder-smoke-test/SKILL.md:111` |

The scaffold template pins every `@mastra/*` dep to a worktree `link:` path so package changes take effect on restart (`.claude/skills/builder-smoke-test/assets/template/package.json:33-45`):

```json
"pnpm": {
  "overrides": {
    "@mastra/core": "link:__WORKTREE_ROOT__/packages/core",
    "mastra": "link:__WORKTREE_ROOT__/packages/cli"
  }
}
```

The scaffolded `src/mastra/index.ts` wires `LibSQLStore`, a `builder-workspace` `Workspace`, `builderAgent` plus a `weather-agent`, and a builder config whose model allowlist is `[{ provider: 'openai' }, { provider: 'anthropic', modelId: 'claude-opus-4-7' }]` with default `openai / gpt-5.4` (`.claude/skills/builder-smoke-test/assets/template/src/mastra/index.ts:16-19`, `.claude/skills/builder-smoke-test/assets/template/src/mastra/index.ts:124-130`). Its `auth.ts` maps `admin` to `['*']`, `member` to `['*:read', '*:execute', 'stored-agents:write', 'stored-skills:write', 'stored-workspaces:write']`, and `viewer` to `['*:read']` (`.claude/skills/builder-smoke-test/assets/template/src/mastra/auth.ts:38-48`).

| Reference | What it pins down | Location |
|---|---|---|
| `references/agents.md` | Stored-agent model shape is `{ provider, name }`, not `{ provider, modelId }`; pagination is 0-indexed | `.claude/skills/builder-smoke-test/references/agents.md:7-9` |
| `references/auth.md` | Auth mode lives only in `$PROJECT_DIR/.env` (`AUTH_PROVIDER=workos` + `WORKOS_*`); the httpOnly session cookie is extracted via `GET /smoke-test/cookie` gated by `SMOKE_TEST_COOKIE_LEAK=1` | `.claude/skills/builder-smoke-test/references/auth.md:8-13`, `.claude/skills/builder-smoke-test/references/auth.md:53-57` |
| `references/channels.md` | `SlackProvider.isConfigured` filters the infrastructure `channels` list; unconfigured providers yield `providers: []` | `.claude/skills/builder-smoke-test/references/channels.md:9-16` |
| `references/defaults.md` | `applyBuilderDefaults()` fills workspace/memory/browser/model only for unset fields; explicit `browser: null` opts out but `memory: null` returns 400 | `.claude/skills/builder-smoke-test/references/defaults.md:3`, `.claude/skills/builder-smoke-test/references/defaults.md:66-68` |
| `references/favorites.md` | Toggle returns `{ favorited, favoriteCount }` while GET exposes `isFavorited`; favorites require auth (401/404 under `--auth off`) | `.claude/skills/builder-smoke-test/references/favorites.md:9-14` |
| `references/infrastructure.md` | `GET /editor/builder/infrastructure` returns `{ channels, browser, workspace, registries }` with `registries` as an object keyed by id | `.claude/skills/builder-smoke-test/references/infrastructure.md:7-11`, `.claude/skills/builder-smoke-test/references/infrastructure.md:25` |
| `references/model-policy.md` | Builder config uses `{ provider, modelId }` but the stored-agents API uses `{ provider, name }`; disallowed models are rejected with 422 | `.claude/skills/builder-smoke-test/references/model-policy.md:5`, `.claude/skills/builder-smoke-test/references/model-policy.md:78` |
| `references/permissions.md` | Role matrix: member create/PATCH-own returns 200 but DELETE and publish return 403; member PATCH on another author's row returns 404 | `.claude/skills/builder-smoke-test/references/permissions.md:38-53` |
| `references/picker-allowlist.md` | Resolved allowlists live under `.picker` as `visibleTools`/`visibleAgents`/`visibleWorkflows` (`string[] | null`, `null` = unrestricted) | `.claude/skills/builder-smoke-test/references/picker-allowlist.md:9-11` |
| `references/reconciliation.md` | `ensureBuilderWorkspaces()` snapshots config, upserts the stored workspace, and archives orphaned `metadata.source: "builder"` rows; only steps 1 and 5 run in smoke scope | `.claude/skills/builder-smoke-test/references/reconciliation.md:7`, `.claude/skills/builder-smoke-test/references/reconciliation.md:13-19` |
| `references/registry.md` | Two acquisition paths: skills.sh (opt-in via `builder.registries.skillsSh.enabled`) and Library Copy, which has no dedicated endpoint — it is a `POST /stored/skills` with `metadata.origin.type: 'library-copy'` | `.claude/skills/builder-smoke-test/references/registry.md:3-10`, `.claude/skills/builder-smoke-test/references/registry.md:107` |
| `references/setup.md` | `mastra dev` dotenv-loads `$PROJECT_DIR/.env` and overwrites `process.env`; `:4111` zombies must be killed or `mastra dev` port-bumps | `.claude/skills/builder-smoke-test/references/setup.md:50-52`, `.claude/skills/builder-smoke-test/references/setup.md:65-71` |
| `references/skills.md` | `name`, `description`, and `instructions` are all required on create; publish requires `skillPath` and rewrites the record from `SKILL.md` frontmatter | `.claude/skills/builder-smoke-test/references/skills.md:15-24`, `.claude/skills/builder-smoke-test/references/skills.md:48` |
| `references/ui.md` | Core steps 1–8 plus extended 9–15; the `Favorites` sidebar route is singular `/agent-builder/favorite`; role impersonation is UI-only frontend state | `.claude/skills/builder-smoke-test/references/ui.md:7-16`, `.claude/skills/builder-smoke-test/references/ui.md:41`, `.claude/skills/builder-smoke-test/references/ui.md:128` |
| `references/workspace.md` | Under `--auth off` visibility is coerced to `"public"`; under `--auth on` an omitted visibility stays `null` | `.claude/skills/builder-smoke-test/references/workspace.md:9` |

| Script | Contract | Location |
|---|---|---|
| `scripts/preflight.sh` | Wraps `scaffold.sh`, then asserts deps, `OPENAI_API_KEY`, and `--expect on\|off`; exit 0 pass, 1 failed check, 2 bad CLI usage | `.claude/skills/builder-smoke-test/scripts/preflight.sh:14-25`, `.claude/skills/builder-smoke-test/scripts/preflight.sh:32-35` |
| `scripts/scaffold.sh` | Resolves the worktree root four levels up, renders `__WORKTREE_ROOT__` into templates, and always rewrites `.env` fresh (stable `WORKOS_COOKIE_PASSWORD` + `SMOKE_TEST_COOKIE_LEAK=1` in auth-on mode) | `.claude/skills/builder-smoke-test/scripts/scaffold.sh:11-13`, `.claude/skills/builder-smoke-test/scripts/scaffold.sh:127-132`, `.claude/skills/builder-smoke-test/scripts/scaffold.sh:143-161` |
| `scripts/seed-multi-user.sh` | Idempotently inserts `smoke-seed-public-skill` and `smoke-seed-private-skill` owned by `user_seed_other` into `mastra.db` (tries `src/mastra/public/mastra.db` first) | `.claude/skills/builder-smoke-test/scripts/seed-multi-user.sh:6-8`, `.claude/skills/builder-smoke-test/scripts/seed-multi-user.sh:62-69` |
| `scripts/wait-for-server.sh` | Polls `/api/agents` (not `/`, which can 200 early) with `--budget`/`--port` flags and reports `:4112`–`:4114` port-bump fallthrough | `.claude/skills/builder-smoke-test/scripts/wait-for-server.sh:2-3`, `.claude/skills/builder-smoke-test/scripts/wait-for-server.sh:7-10` |

## mastra-smoke-test
Release smoke testing for local and cloud targets. Alpha runs branch on the versioning-PR state (open → `alpha-versioning-pr.md`, merged → `alpha-publish.md`, missing → stop); stable runs re-verify `latest` installs in a separate project because dist-tags and install paths differ from alpha (`.claude/skills/mastra-smoke-test/SKILL.md:16-45`, `.claude/skills/mastra-smoke-test/references/stable-release-smoke.md:37-45`).

| # | Test | Reference | Location |
|---|---|---|---|
| 1 | Setup | `references/tests/setup.md` | `.claude/skills/mastra-smoke-test/SKILL.md:68` |
| 2–4 | Agents, Tools, Workflows | `references/tests/agents.md`, `tools.md`, `workflows.md` | `.claude/skills/mastra-smoke-test/SKILL.md:69-70` |
| 5–7 | Traces, Scorers, Memory | `references/tests/traces.md`, `scorers.md`, `memory.md` | `.claude/skills/mastra-smoke-test/SKILL.md:71-73` |
| 8–10 | MCP, Errors, Experiments | `references/tests/mcp.md`, `errors.md`, `experiments.md` | `.claude/skills/mastra-smoke-test/SKILL.md:74-76` |
| 11–12 | Studio Deploy, Server Deploy | `references/tests/studio.md`, `server.md` (cloud only) | `.claude/skills/mastra-smoke-test/SKILL.md:77-78` |

| Parameter | Required | Default | Location |
|---|---|---|---|
| `--env` (`local`, `staging`, `production`) | Yes | — | `.claude/skills/mastra-smoke-test/SKILL.md:204` |
| `--directory` / `--name` or `--existing-project` | one of the two forms | `~/mastra-smoke-tests` | `.claude/skills/mastra-smoke-test/SKILL.md:205-207` |
| `--tag` | No | `latest` | `.claude/skills/mastra-smoke-test/SKILL.md:208` |
| `--db` (`libsql`, `pg`, `turso`) | No | `libsql` | `.claude/skills/mastra-smoke-test/SKILL.md:211` |
| `--skip-browser` | No | `false` | `.claude/skills/mastra-smoke-test/SKILL.md:214` |

Scope discovery groups merged PRs into 12 categories (core loop, tools, workflows, memory, server, CLI, Studio, Builder/auth, MCP/A2A, storage, Mastra Code, docs) and requires a Coverage-vs-Changes table proving each material change is exercised, not just nearby happy paths (`.claude/skills/mastra-smoke-test/references/release-scope-discovery.md:72-87`, `.claude/skills/mastra-smoke-test/references/release-scope-discovery.md:104-112`). Targeted patterns forbid vague substitutes (e.g. "agent chat works" for a streaming fix) and route storage-schema changes to the Docker-Postgres migration pattern (`.claude/skills/mastra-smoke-test/references/targeted-feature-smoke.md:8-15`, `.claude/skills/mastra-smoke-test/references/storage-provider-migration-smoke.md:10-16`). Cloud notes: custom routes must use `apiRoutes` (not `routes`), and multi-env deploys use `.mastra-project.json` for production vs `.mastra-project-staging.json` for staging (`.claude/skills/mastra-smoke-test/references/cloud-deploy.md:263-270`, `.claude/skills/mastra-smoke-test/references/cloud-deploy.md:16-19`).

## Docs skills
`mastra-docs` is the authoring-policy index: global `STYLEGUIDE.md`, `INFORMATION_ARCHITECTURE.md` (content families `/docs`, `/integrations`, `/reference`, `/models`), one page guide (`DOC.md`, `GUIDE_INTEGRATION.md`, `REFERENCE.md`), plus `COMPONENTS.md`, `DIAGRAM.md`, and `AUTHORING_WORKFLOW.md` (`.claude/skills/mastra-docs/SKILL.md:11-19`, `.claude/skills/mastra-docs/references/INFORMATION_ARCHITECTURE.md:6-15`). Moves and deletions go through `scripts/move-doc.ts` / `scripts/delete-doc.ts`, and `vercel.redirects.json` is the authored redirect source with `vercel.json` generated (`.claude/skills/mastra-docs/references/AUTHORING_WORKFLOW.md:18-21`, `.claude/skills/mastra-docs/references/AUTHORING_WORKFLOW.md:54-59`). `docs-audit` is autonomous and report-only: it classifies every changed authored page, source-checks claims against exports, and runs `run-checks.sh --docs` once, emitting `format-target`/`remark-target`/`vale-target`/`validate-target`/`repo-wide-failures` lines (`.claude/skills/docs-audit/SKILL.md:9`, `.claude/skills/docs-audit/SKILL.md:120-124`, `.claude/skills/docs-audit/scripts/run-checks.sh:295-299`). `docs-diagrams` converts only boxes-joined-by-arrows diagrams to Mermaid (UI screenshots and position-meaningful layouts stay images) and verifies each diagram in the browser in both light and dark modes (`.claude/skills/docs-diagrams/SKILL.md:16-30`, `.claude/skills/docs-diagrams/SKILL.md:63-77`).

## Testing skills
`playground-msw-tests` mandates driving the real `@mastra/client-js` + React Query stack and mocking only the network via MSW; it forbids `vi.mock` of own hooks/services, bespoke test-only types, and `as any` casts, with fixtures typed by SDK response types such as `ListStoredAgentsResponse` (`.claude/skills/playground-msw-tests/SKILL.md:18`, `.claude/skills/playground-msw-tests/SKILL.md:31-38`, `.claude/skills/playground-msw-tests/SKILL.md:47-62`). `e2e-tests-studio` requires one outer `test.describe` per file, one `when`-prefixed inner precondition group, and one outcome per `test`, asserting product behavior (e.g. provider actually used) rather than UI states (`.claude/skills/e2e-tests-studio/SKILL.md:36-43`, `.claude/skills/e2e-tests-studio/SKILL.md:16-32`). `testing-core-processors` requires `pnpm build:core` first, simulates API errors with `MockLanguageModelV2` (`doGenerate`/`doStream`), and demands happy-path, control, and selectivity tests per processor (`.claude/skills/testing-core-processors/SKILL.md:13-14`, `.claude/skills/testing-core-processors/SKILL.md:18-22`, `.claude/skills/testing-core-processors/SKILL.md:75-82`). `testing-mastracode-tui` builds with `pnpm build:mastracode`, configures providers in `~/.local/share/mastracode/settings.json`, exercises `/new`, `/threads`, `/clone`, `/models`, `/help`, and runs unit tests via `pnpm --filter mastracode exec vitest run src/tui/__tests__/` (`.claude/skills/testing-mastracode-tui/SKILL.md:19-22`, `.claude/skills/testing-mastracode-tui/SKILL.md:87-93`, `.claude/skills/testing-mastracode-tui/SKILL.md:139-141`).

## PR and debugging skills
`pr-explainer` writes one self-contained HTML page per PR into untracked `.pr-review/`, ordered problem → system context → before/after flow → walkthrough → verification → takeaway (`.claude/skills/pr-explainer/SKILL.md:40-43`, `.claude/skills/pr-explainer/SKILL.md:46-76`). `pr-splitter` snapshots `git branch backup/original-large-pr`, tracks the split in untracked `.notes/pr-split.md`, prefers stacked PRs for dependent work, and replaces each carried-over changeset with a scoped per-PR changeset (`.claude/skills/pr-splitter/SKILL.md:13-16`, `.claude/skills/pr-splitter/SKILL.md:22-30`, `.claude/skills/pr-splitter/SKILL.md:104-117`). `ralph-plan` builds `<background>`/`<setup>`/`<tasks>`/`<testing>` ralph commands ending in `<promise>COMPLETE</promise>`, forbidding `"` and backtick characters in the output (`.claude/skills/ralph-plan/SKILL.md:20-41`, `.claude/skills/ralph-plan/SKILL.md:142`). `label-core-bugs` labels an issue `@mastra/core` only when it reports broken existing behavior whose primary fix belongs in `packages/core`, verifying via `gh issue view`/`gh issue edit` and never removing labels (`.claude/skills/label-core-bugs/SKILL.md:17-24`, `.claude/skills/label-core-bugs/SKILL.md:59-62`). `debugging-difficult-bugs` requires unconditional append-only JSONL instrumentation in cwd, real-path reproduction, log analysis before fixing, and full instrumentation cleanup (`.claude/skills/debugging-difficult-bugs/SKILL.md:34-40`, `.claude/skills/debugging-difficult-bugs/SKILL.md:174-179`). `live-mastracode-instrumentation` tags every record with a unique build marker, drives the built TUI headlessly in tmux, and compares per-step spans across network/provider/engine/UI layers (`.claude/skills/live-mastracode-instrumentation/SKILL.md:52-57`, `.claude/skills/live-mastracode-instrumentation/SKILL.md:87-91`).

## Frontend skills
`mastra-frontend` splits look (design-system owned: colors, typography, radius, shadows) from layout (consumer owned: flex/grid, gaps, sizing), requires browsing `packages/playground-ui/src/ds/components/` before building, and merges classes with `cn()` rather than raw `twMerge` (`.claude/skills/mastra-frontend/SKILL.md:11-16`, `.claude/skills/mastra-frontend/SKILL.md:43`). `react-best-practices` orders 9 categories by impact (waterfall elimination and bundle size are CRITICAL; type safety is HIGH) across 27 canonical rule files under `references/rules/`, e.g. `async-parallel` (Promise.all), `bundle-barrel-imports`, `rerender-no-usememo-usecallback`, `testing-bdd-no-mocks`, `types-no-type-assertions` (`.claude/skills/react-best-practices/SKILL.md:27-37`, `.claude/skills/react-best-practices/SKILL.md:119-127`, `.claude/skills/react-best-practices/references/react-best-practices-reference.md:48-50`). `tailwind-v4` mandates CSS-first config (`@import 'tailwindcss'`, `@theme`, `@utility`, `@custom-variant`) over v3 `tailwind.config.ts`/`@tailwind` directives, documents one-step-down renames (`shadow` → `shadow-sm`, `bg-gradient-to-r` → `bg-linear-to-r`, `!bg-red-500` → `bg-red-500!`), and prefers scale utilities (`min-w-100`, `size-6`, `grid-cols-15`) over arbitrary values (`.claude/skills/tailwind-v4/SKILL.md:23-33`, `.claude/skills/tailwind-v4/SKILL.md:41-53`, `.claude/skills/tailwind-v4/SKILL.md:60-69`).

## smoke-test
Standalone skill (for Claude Code + Chrome MCP) that creates a project with `create-mastra@<tag>` and smoke-tests Studio in Chrome. Required params are `--directory`, `--name`, `--tag`; `--pm` defaults to `npm` and `--llm` to `openai` (`.claude/skills/smoke-test/SKILL.md:3-5`, `.claude/skills/smoke-test/SKILL.md:23-29`). Project creation uses non-interactive per-package-manager commands with `--no-git --llm <provider> --timeout 120000`, and only the one env key matching the selected provider is checked (`.claude/skills/smoke-test/SKILL.md:78-90`, `.claude/skills/smoke-test/SKILL.md:148-155`). Spot-checked Studio routes include `/agents`, `/workflows`, and `/tools` (`.claude/skills/smoke-test/SKILL.md:335-339`).

## Cursor
Verbatim excerpt of `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "mastra": {
      "command": "pnpx",
      "args": ["tsx", "./packages/mcp-docs-server/src/stdio.ts"],
      "env": {
        "REBUILD_DOCS_ON_START": "true"
      }
    }
  }
}
```

| Parameter | Value | Location |
|---|---|---|
| `mcpServers.mastra.command` | `pnpx` | `.cursor/mcp.json:4` |
| `mcpServers.mastra.args` | `["tsx", "./packages/mcp-docs-server/src/stdio.ts"]` | `.cursor/mcp.json:5` |
| `mcpServers.mastra.env.REBUILD_DOCS_ON_START` | `"true"` | `.cursor/mcp.json:7` |

Note: the chunk rendering truncates the middles of `builder-smoke-test/SKILL.md`, `builder-smoke-test/references/ui.md`, `e2e-tests-studio/SKILL.md`, `mastra-smoke-test/SKILL.md`, and `smoke-test/SKILL.md`; claims above use only the visible portions, and no content was inferred for the cut spans.

**Covers:** `.claude/settings.json`, `.claude/skills/builder-smoke-test/`, `.claude/skills/debugging-difficult-bugs/`, `.claude/skills/docs-audit/`, `.claude/skills/docs-diagrams/`, `.claude/skills/e2e-tests-studio/`, `.claude/skills/label-core-bugs/`, `.claude/skills/live-mastracode-instrumentation/`, `.claude/skills/mastra-docs/`, `.claude/skills/mastra-frontend/`, `.claude/skills/mastra-smoke-test/`, `.claude/skills/playground-msw-tests/`, `.claude/skills/pr-explainer/`, `.claude/skills/pr-splitter/`, `.claude/skills/ralph-plan/`, `.claude/skills/react-best-practices/`, `.claude/skills/smoke-test/`, `.claude/skills/tailwind-v4/`, `.claude/skills/testing-core-processors/`, `.claude/skills/testing-mastracode-tui/`, `.cursor/mcp.json`
