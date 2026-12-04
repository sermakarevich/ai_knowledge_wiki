---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: openai/openai-agents-js

### Q1. What is the OpenAI Agents SDK for JavaScript in one sentence, and what are its nine core concepts plus supported runtimes and install?

> [!tip]- Answer
> The SDK is a lightweight yet powerful provider-agnostic framework for building multi-agent workflows in JavaScript/TypeScript. Its nine concepts are Agents, Sandbox Agents, Realtime Agents, agents-as-tools/handoffs, Tools, Guardrails, human-in-the-loop, Sessions, and Tracing. It installs via `npm install @openai/agents zod`, runs on Node.js 22+, Deno, and Bun with experimental Cloudflare Workers (`nodejs_compat`), using `OPENAI_API_KEY` for text/sandbox and an ephemeral token for browser realtime. See [[wiki/01-overview|Overview]].

### Q2. How is the `packages/` tree split across its five npm packages, and what does the `@openai/agents` facade wire by default?

> [!tip]- Answer
> The tree ships `@openai/agents` (facade), `@openai/agents-core` (provider-agnostic engine), `@openai/agents-openai` (OpenAI transport), `@openai/agents-realtime` (voice), and `@openai/agents-extensions` (vendor transports and hosted sandboxes). The facade installs an `OpenAIProvider` default with `cacheResponsesWebSocketModels: false`, enables the default OpenAI tracing exporter, then re-exports core, OpenAI, and realtime behind seven subpaths with sandbox kept out of the root export. Test doubles live behind `testing` subpaths (`ScriptedModel`, `scriptedSandboxSession`, `ScriptedRealtimeTransport`). See [[wiki/02-packages|Packages]].

### Q3. What is the `docs/` site, how is its API reference generated, and what guides and localization does it cover?

> [!tip]- Answer
> It is an Astro Starlight app run with `pnpm docs:dev` and built with `pnpm docs:build`, generating API reference with six `createStarlightTypeDocPlugin()` instances (one per package entry `src/index.ts`) plus shared `typeDocConfig` with zod/frontmatter plugins. The sidebar covers Overview, Quickstart, Configuration, a Guides group (Agents, Models, Tools, Handoffs, Running Agents, Sessions, Tracing, MCP, HITL, and more), Troubleshooting, and per-package API Reference. Every English guide is mirrored under `ja/`, `ko/`, and `zh/` with canonical heading IDs preserved by `rehypeCanonicalHeadingIds`. See [[wiki/03-docs|Docs]].

### Q4. How are the `examples/` demos organized, and which patterns do the agent-patterns, research, MCP, sandbox, and realtime demos exercise?

> [!tip]- Answer
> They are runnable per-package CLI scripts, Next.js/Vite/Expo UIs, and servers exercising agent patterns, tools, handoffs, guardrails, sessions, MCP, sandbox, and realtime wiring. `agent-patterns/` shows agents-as-tools, routing, parallelization, guardrails, streaming, and human-in-the-loop; `research-bot/` and `financial-research-agent/` run planner→parallel-search→writer pipelines with `webSearchTool()`; `mcp/` wires stdio/SSE/streamable-HTTP servers; `sandbox/` runs `SandboxAgent` with local/Docker clients; realtime demos use ephemeral tokens, Next.js stream helpers, and Twilio/SIP bridges. See [[wiki/04-examples|Examples]].

### Q5. What does `integration-tests/` validate, how is it run, and which runtimes and profiles does it cover?

> [!tip]- Answer
> It validates the published packages from a local Verdaccio registry rather than the workspace, canonically via `pnpm test:integration:managed` which starts its own registry, builds, publishes, runs the suite, and writes logs under `.tmp/integration-tests-managed/`. Fixtures run with `NODE_ENV=development` so real-model runs keep tracing while Vitest uses `test`, defaulting to `gpt-5.6` (hosted `gpt-5.6-sol`, DeepWiki MCP URL). Coverage spans Node, Bun, Deno, Cloudflare Workers, Vite React, and React Native plus `sdk-core`/`sdk-capabilities` semantic profiles and a released-API-contract check. See [[wiki/05-integration-tests|integration-tests]].

### Q6. What guardrails and tooling live in `helpers/`, and how do the stdio guard, test bootstrap, and Vitest helpers behave?

> [!tip]- Answer
> It provides test-only stdio/tracing guards and Vitest/CI helpers: `installStdioGuard({ scope })` patches seven console methods plus `stdout`/`stderr` writes to throw `Unexpected stdout/stderr during <scope>`, with `TEST_STDIO_MODE` `error`/`warn`/`off` behaviors and per-test `beforeEach`/`afterEach` assertion. Global setup wraps through `guardGlobalSetup` and `setupTests()` only calls `setTracingDisabled(true)`. Vitest helpers add the `OPENAI_AGENTS_TEST_PROFILE` review subset, `recommendedTestWorkers()` capped at 8, source-mapped workspace aliases, and a `test.yml` classifier policy test. See [[wiki/06-helpers|helpers]].

### Q7. What build and CI jobs do `scripts/` own, from changesets and API contracts to example and integration runners?

> [!tip]- Answer
> The layer validates `.changeset/*.md` presence for `packages/*` changes, enforces the `released-api-contract` source/dist/package/promote checks over `PUBLIC_PACKAGES` against the `v0.14.3` baseline, and regenerates `src/metadata.ts` via `embedMeta.mts`. It formats only changed `packages/`/`examples/`/`integration-tests/` files, runs every `start*` example script with filter/server/audio/external flags, and drives managed integration via an owned Verdaccio on port 4873 gated on `OPENAI_API_KEY_SOURCE=service-account`. A separate updater pins rclone past a 7-day cooldown into `inContainerMounts.ts`. See [[wiki/07-scripts|Scripts]].

### Q8. What automation does `.github/` own for ownership, issue/PR intake, dependencies, and CI/CD workflows?

> [!tip]- Answer
> All paths are owned by `@openai/sdks-team` via one `CODEOWNERS` rule, with four issue templates (bug, feature, model-provider, question) and a PR checklist requiring `pnpm test`, `pnpm test:examples`, conditional integration, `run.sh` verification, `/review`, and a changeset. Dependabot groups monthly npm and Actions updates with a 7-day cooldown, while workflows cover fork-safe changeset validation plus label sync, zero-finding CodeQL gates, docs deploy, stale-issue cleanup, and changeset-driven release plus tag creation. See [[wiki/08-github-workflows|.github]].

### Q9. What do the `.agents/` references and skills store, and what rules govern reviews, kickoff, and evidence?

> [!tip]- Answer
> `references/` holds background-only maintainer contracts with one owning document per boundary (public API, agent/run context, runner, items/streams, schema/Zod, conversation, sessions, RunState, tools, MCP, models, tracing, realtime, sandbox, extensions), kept to current architecture with source-anchored paths. `skills/` automates changeset validation (`{ok, errors, warnings, required_bump}`), code-change verification, tiered final review (Lightweight/Ordinary/High-risk with one or two reviewers), and worktree-based kickoff with a single-commit handoff. Skills never substitute for evidence: docs-sync, maintainer-review, logging-audit, and behavior-probe skills all require demonstrated need or explicit approval. See [[wiki/09-agents-config|.agents]].

### Q10. Which root-level files define checkout, formatting, workspace, build, test, and security behavior?

> [!tip]- Answer
> `* text=auto eol=lf` forces LF checkouts for stable fixture hashes, `.gitignore` excludes logs, coverage, `dist`, dotenv, generated docs, and `openai-agents-python`, and `.prettierrc` sets single-quote/2-space with `proseWrap: never` for markdown. `pnpm-workspace.yaml` declares `packages/*`, `examples/*`, `docs` with hoisted linking and pinned overrides, `tsc-multi.json` emits dual `.js`/`.mjs` for the five packages, and `vitest.config.ts` builds per-package projects with stdio-guard setup and v8 coverage over `packages/**/src/**/*.ts`. `SECURITY.md` routes vuln reports privately and `verdaccio-config.yml` defines the local `@openai/*` registry. See [[wiki/10-top-level-files|Top-Level Files]].

### Q11. What release state does `.changeset/` hold, and how do its config and pending files shape the next version?

> [!tip]- Answer
> The auto-generated Changesets state holds `config.json` plus one markdown file per unreleased change with a package/bump front-matter header and one-line `fix:` summary. `config.json` pins all five `@openai/agents*` packages in a single `fixed` group so they version together, with no commits, public access, `baseBranch: main`, and `updateInternalDependencies: patch`. Pending files are mostly `patch` bumps to `@openai/agents-core` (MCP, computer tools, sessions) plus three `minor` bumps (MCP page limit, turn-budget counting, Vercel resume-auth) and one dual-package sticky-permissions fix. See [[wiki/11-changeset|.changeset]].

### Q12. What single fix does `patches/` vendor, and what exactly changes in rollback and transaction start?

> [!tip]- Answer
> It carries one 77-line patch for `@prisma/adapter-better-sqlite3@7.10.0` fixing transaction handling, applied identically to `dist/index.js` and `dist/index.mjs`. `BetterSQLite3Transaction.rollback()` changes from a sync no-op unlock to `async rollback()` that conditionally issues `ROLLBACK` via `executeRaw({ sql, args, argTypes })` when `inTransaction`, always releasing the parent lock in `finally`. Transaction start switches from `BEGIN` to `BEGIN IMMEDIATE` with the mutex `release` hoisted above `try` and released in `catch` before `onError`. See [[wiki/12-patches|Patches]].

### Q13. What four jobs does the `.husky/pre-commit` hook run in sequence, and how do its conditional and secrets steps behave?

> [!tip]- Answer
> The single hook formats staged `ACMR` files with Prettier `--write --ignore-unknown`, auto-fixes them with ESLint `--fix`, re-staging after each step via `git update-index --again`. Changeset-validation fixtures run only when staged paths match `^\.agents/skills/changeset-validation/`, preferring `rg -q` with a `grep -Eq` fallback. The trufflehog secrets scan is skipped under CI, aborts with `exit 1` plus an install hint when trufflehog is missing, and otherwise scans staged blobs materialized via `git checkout-index` into a `mktemp -d` directory. See [[wiki/13-husky|.husky]].

### Q14. Evaluation: a team shipping a TypeScript multi-agent product with tools, handoffs, sandbox execution, and voice asks whether to adopt openai/openai-agents-js — what should you recommend?

> [!tip]- Answer
> Recommend adopting it when the team targets Node 22+/Deno/Bun with OpenAI as the default but wants provider-swappable models, since one versioned family covers text, sandbox-workspace, and realtime-voice agents plus guardrails, sessions, and tracing with runnable examples and published-package integration coverage. First verify their runtime matrix (Workers is experimental, Unix-local sandbox has no OS isolation), their tolerance for facade side effects (importing `@openai/agents` installs the OpenAI provider, so neutral libraries should use core), and their release/CI fit (changesets, API-contract gates, and stdio-guarded tests). See [[wiki/01-overview|Overview]].
