> [[index|Wiki]] | [[summary|Summary]]

# openai/openai-agents-js — Digest

## 1. [[wiki/01-overview|Overview]]

**In one sentence:** The OpenAI Agents SDK is a lightweight yet powerful provider-agnostic framework for building multi-agent workflows in JavaScript/TypeScript (README.md:11).

- The SDK is a lightweight yet powerful framework for building multi-agent workflows in JavaScript/TypeScript, provider-agnostic and supporting OpenAI APIs and more (README.md:11).
- Agents are LLMs configured with `instructions`, tools, guardrails, and handoffs, with Sandbox Agents adding a filesystem workspace and sandbox environment and Realtime Agents providing low-latency spoken interaction with tools, guardrails, handoffs, and conversation history (README.md:19-21).
- Delegation is done via agents-as-tools and handoffs, actions via Tools (functions, MCP, hosted tools), safety via configurable input/output Guardrails, and human involvement via built-in human-in-the-loop mechanisms (README.md:22-25).
- Conversation history and run observability are built in via Sessions for automatic history management across runs and Tracing for viewing, debugging, and optimizing workflows (README.md:26-27).
- Supported runtimes are Node.js 22 or later, Deno, and Bun, with experimental support for Cloudflare Workers with `nodejs_compat` enabled (README.md:35-41).
- Installation is `npm install @openai/agents zod`, text/sandbox agents use `OPENAI_API_KEY` while browser realtime agents use a short-lived ephemeral client token passed to `session.connect(...)` (README.md:50, README.md:122).
- The `examples/` directory demonstrates the SDK in action and the repo top level is split into `.agents/`, `.changeset/`, `.github/`, `.husky/`, `docs/`, `examples/`, `helpers/`, `integration-tests/`, `packages/`, `patches/`, `scripts/`, and top-level files (README.md:29, README.md:128-140).

## 2. [[wiki/02-packages|Packages]]

**In one sentence:** The `packages/` tree ships the SDK as five versioned npm packages — a `@openai/agents` facade over provider-agnostic `@openai/agents-core`, OpenAI transport `@openai/agents-openai`, voice `@openai/agents-realtime`, and vendor `@openai/agents-extensions` — plus each package's tests and configs.

- `@openai/agents` (v0.19.0) is a thin facade: it installs an `OpenAIProvider` default with `cacheResponsesWebSocketModels: false`, enables the default OpenAI tracing exporter, then re-exports core, OpenAI, and realtime (`packages/agents/src/index.ts:1`, `packages/agents/src/index.ts:5`, `packages/agents/src/index.ts:10`, `packages/agents/src/index.ts:23`).
- The facade exposes seven subpaths (`.`, `./testing`, `./sandbox`, `./sandbox/local`, `./realtime`, `./realtime/testing`, `./utils`), each a 2-line re-export of the underlying package, and sandbox symbols are deliberately absent from the root export (`packages/agents/package.json:10`, `packages/agents/src/sandbox/index.ts:1`, `packages/agents/test/index.test.ts:87`).
- `@openai/agents-core` (v0.19.0) is the provider-agnostic engine — agents, tools, handoffs, guardrails, sessions, tracing, sandbox, runner — with subpaths for `model`, `testing`, `utils`, `extensions`, `sandbox/*`, `types`, and per-platform `_shims` / `_shims/config` (`packages/agents-core/package.json:2`, `packages/agents-core/package.json:16`, `packages/agents-core/src/index.ts:1`).
- `@openai/agents-openai` binds core to the OpenAI API via `OpenAIProvider` with `useResponses` / `useResponsesWebSocket` options, Responses and Chat Completions models, hosted tools, and OpenAI-backed sessions (`packages/agents-openai/src/index.ts:1`, `packages/agents-openai/src/openaiProvider.ts:20`, `packages/agents-openai/src/defaults.ts:5`).
- `@openai/agents-realtime` provides `RealtimeAgent` / `RealtimeSession` over WebRTC, WebSocket, and SIP transports, and its `RealtimeAgentConfiguration` omits text-run fields such as `model`, `handoffs`, `modelSettings`, and `outputType` (`packages/agents-realtime/src/index.ts:3`, `packages/agents-realtime/src/realtimeAgent.ts:10`).
- `@openai/agents-extensions` (`v0.19.0`) adds vendor transports (`CloudflareRealtimeTransport`, `TwilioRealtimeTransport`), AI-SDK adapters, Codex support, and hosted sandbox backends (Blaxel, Cloudflare, Daytona, E2B, Modal, Runloop, Vercel) (`packages/agents-extensions/src/index.ts:1`, `packages/agents-extensions/src/metadata.ts:3`).
- Test doubles live behind `testing` subpaths: core's `ScriptedModel` / `scriptedSandboxSession` helpers and realtime's `ScriptedRealtimeTransport`, each re-exported by the facade without cross-mixing (`packages/agents-core/src/testing/index.ts:1`, `packages/agents/test/testing.test.ts:11`).
- Supported runtimes are Node.js 22+, Deno, and Bun (Cloudflare Workers with `nodejs_compat` experimental), installed via `npm install @openai/agents zod` with `zod ^4.0.0` as peer (`packages/agents/README.md:30`, `packages/agents/README.md:43`, `packages/agents/package.json:57`).

## 3. [[wiki/03-docs|Docs]]

**In one sentence:** The `docs/` component is the Astro Starlight documentation site that builds the guides, extension pages, generated TypeDoc API reference, and translated (ja/zh/ko) content for the SDK.

- The site is an Astro Starlight app run with `pnpm docs:dev` and built with `pnpm docs:build`, with Japanese translation via `pnpm docs:translate` (`docs/README.md:8`, `docs/README.md:16`, `docs/README.md:22`).
- `docs/astro.config.mjs:78` creates six `createStarlightTypeDocPlugin()` instances (main, main-realtime, core, openai, realtime, extensions) whose `entryPoints` point at each package's `src/index.ts` and whose `output` paths are `openai/agents`, `openai/agents-core`, and peers (`docs/astro.config.mjs:104`, `docs/astro.config.mjs:122`, `docs/astro.config.mjs:140`).
- The shared `typeDocConfig` sets `useCodeBlocks: true`, `parametersFormat: 'htmlTable'`, `propertyMembersFormat: 'htmlTable'`, `disableSources: true` and plugins `typedoc-plugin-zod`, `typedoc-plugin-frontmatter`, `./src/plugins/typedoc-frontmatter.js` (`docs/astro.config.mjs:91`).
- The sidebar defines `Overview`, `Quickstart`, `Configuration`, a `Guides` group (Agents, Sandbox agents, Voice agents, Models, Tools, Guardrails, Running Agents, Streaming, Orchestration, Handoffs, Results, Schemas, HITL, Sessions, Context, MCP, Tracing, Testing, Extensions), plus `Troubleshooting`, `Maintainers: release process`, and a collapsed `API Reference` per package (`docs/astro.config.mjs:164`, `docs/astro.config.mjs:200`, `docs/astro.config.mjs:504`).
- English guides cover the full agent lifecycle: `Agent` definition/composition (`docs/src/content/docs/guides/agents.mdx:1`), model/provider selection (`docs/src/content/docs/guides/models.mdx:1`), seven tool categories (`docs/src/content/docs/guides/tools.mdx:1`), handoff delegation (`docs/src/content/docs/guides/handoffs.mdx:1`), `Runner.run()` loop and memory strategies (`docs/src/content/docs/guides/running-agents.mdx:1`), `Session` persistence (`docs/src/content/docs/guides/sessions.mdx:1`), and tracing (`docs/src/content/docs/guides/tracing.mdx:1`).
- Sandbox and voice content is split into dedicated pages: sandbox `concepts`, `clients`, `memory`, and quickstart (`docs/src/content/docs/guides/sandbox-agents/concepts.mdx:1`, `docs/src/content/docs/guides/sandbox-agents/clients.mdx:1`), and voice `overview`, `quickstart`, `build`, `transport` (`docs/src/content/docs/guides/voice-agents.mdx:1`, `docs/src/content/docs/guides/voice-agents/build.mdx:1`, `docs/src/content/docs/guides/voice-agents/transport.mdx:1`).
- Every English guide is mirrored under `ja/`, `ko/`, and `zh/` locales, with canonical heading IDs preserved by `rehypeCanonicalHeadingIds` and `headingAnchors.ts` so translated anchors stay stable (`docs/src/plugins/rehypeCanonicalHeadingIds.ts:1`, `docs/src/scripts/headingAnchors.ts:1`, `docs/src/content.config.ts:8`).
- UI chrome is customized with `Hero.astro`, `Logo.astro`, `PageTitle.astro`, `Sidebar.astro`, `SocialIcons.astro`, `MobileFooter.astro`, plus `global.css` and `tailwind.config.mjs` (`docs/src/components/Hero.astro:1`, `docs/src/components/Sidebar.astro:1`, `docs/src/styles/global.css:1`).

## 4. [[wiki/04-examples|Examples]]

**In one sentence:** The `examples/` tree is a set of runnable per-package demo apps (CLI scripts, Next.js/Vite/Expo UIs, servers) that exercise every major SDK feature — agent patterns, tools, handoffs, guardrails, sessions/memory, MCP, sandbox, realtime/voice, and third-party model wiring.

- `examples/agent-patterns/` holds small `Agent`/`run`/`withTrace` pattern scripts (agents-as-tools, routing, parallelization, deterministic, LLM-as-judge, guardrails, streaming, human-in-the-loop, tool-use forcing) each with a `pnpm` start script (examples/agent-patterns/README.md:15-82).
- `examples/basic/` holds minimal feature scripts (hello-world haiku, chat with handoff, `stream-text`/`stream-items`/`stream-ws`, lifecycle hooks, image/file tool output, `previousResponseId`, retry, JSON-schema output, `tool-use-behavior`) run via `pnpm -F basic start:<name>` on Node 22.18+/24.x/26+ (examples/basic/README.md:4020-4099).
- `examples/customer-service/` and `examples/handoffs/` are triage/handoff demos: airline FAQ/seat-booking agents under a triage agent with `AirlineAgentContext`, and a first/second/Spanish-assistant chain using `handoff(spanishAgent, { inputFilter })` (examples/customer-service/index.ts:6038-6145, examples/handoffs/index.ts:12331-12386).
- `examples/research-bot/` and `examples/financial-research-agent/` are planner→parallel-search→writer(+verifier) pipelines: planner emits 5–20 (research-bot) or 5–`MAX_SEARCHES=15` (financial) search items, search agents summarize with `webSearchTool()`, writer returns markdown plus follow-ups (examples/research-bot/agents.ts:29184-29252, examples/financial-research-agent/README.md:11639-11652, examples/financial-research-agent/agents.ts:11689-11745).
- `examples/tools/` demos hosted tools (`computer-use`, `fileSearchTool`, `tool_search`, programmatic tool calling, `codex`, `webSearchTool`, `codeInterpreterTool`, `imageGenerationTool`, `shellTool` local/container, `applyPatchTool`) each with an `examples:tools-*` command (examples/tools/README.md:33184-33270).
- `examples/mcp/` wires MCP servers (`MCPServerStdio`, `getAllMcpTools`, `MCPServers`, tool-filter, hosted MCP approval/HITL, SSE/streamable-HTTP) against `sample_files/books.txt` + `favorite_songs.txt` (examples/mcp/README.md:14252-14287, examples/mcp/filesystem-example.ts:14297-14317).
- `examples/sandbox/` shows `Manifest` + `SandboxAgent` over local/Docker clients with filesystem/shell/image/patch/compaction/lazy-skill capabilities, handoffs, snapshots, memory stores, and shared workdirs; Unix-local runs without OS isolation (examples/sandbox/README.md:29415-29447).
- Realtime/voice/UI demos span `realtime-demo` (Vite + ephemeral token), `realtime-next`/`nextjs`/`ai-sdk-ui` (Next.js routes with `createAiSdkUiMessageStreamResponse`/`createAiSdkTextStreamResponse` + cookie-bound `OpenAIConversationsSession`), `live` (GPT Live Responses-delegation to an order specialist), `realtime-server-controlled`, `realtime-twilio(-sip)`, and `realtime-react-native` (examples/realtime-demo/README.md:19699-19715, examples/ai-sdk-ui/README.md:2541-2562, examples/live/README.md:12691-12745).

## 5. [[wiki/05-integration-tests|integration-tests]]

**In one sentence:** The `integration-tests` component validates the published SDK packages from a local Verdaccio registry across Node, Bun, Deno, Cloudflare Workers, Vite React, and React Native runtimes plus real-model behavior and API-contract profiles.

- It is intentionally not part of the `pnpm` workspace and instead installs packages from a local registry using verdaccio (09-integration-tests.md:13).
- The canonical entrypoint `pnpm test:integration:managed` validates credential provenance, starts its own registry, builds/resets/publishes, runs the full suite with storage-mount coverage, and writes `pipeline.log`/`verdaccio.log` under `.tmp/integration-tests-managed/` (09-integration-tests.md:29-37).
- Fixture subprocesses run with `NODE_ENV=development` via `createIntegrationSubprocessEnv()` so real-model examples keep server-runtime tracing while Vitest runs with `NODE_ENV=test` (09-integration-tests.md:23, 09-integration-tests.md:115-131).
- The Node published-SDK behavior fixture uses `OPENAI_AGENTS_INTEGRATION_MODEL` (default `gpt-5.6`); hosted multi-agent uses `OPENAI_AGENTS_INTEGRATION_HOSTED_MODEL` (default `gpt-5.6-sol`); hosted MCP uses `OPENAI_AGENTS_INTEGRATION_MCP_SERVER_URL` (default DeepWiki endpoint) (09-integration-tests.md:24-25, 09-integration-tests.md:4102-4110).
- Two semantic profiles can run independently as `pnpm test:integration:sdk-core` and `pnpm test:integration:sdk-capabilities`, mapped to `node-sdk-behavior/test/core/*.test.mjs` and `test/capabilities/*.test.mjs` (09-integration-tests.md:63-68, 09-integration-tests.md:2819-2829).
- The released API contract uses `scripts/released-api-contract.json` versions/integrity hashes as immutable baseline with `pnpm api-contract:source`, `pnpm build:ci`, `pnpm api-contract:dist` checks and `pnpm api-contract:promote -- --version <version>` promotion (09-integration-tests.md:70-78, 09-integration-tests.md:101-107).
- Gated coverage is skipped unless opted in: storage mounts require `OPENAI_AGENTS_RUN_STORAGE_MOUNT_INTEGRATION=1` with Docker+FUSE plus Azurite/MinIO containers, and React Native live Realtime requires `OPENAI_AGENTS_RUN_REACT_NATIVE_LIVE=1` with emulator+`adb` (09-integration-tests.md:26-27, 09-integration-tests.md:4674-4696, 09-integration-tests.md:4797-4803).

## 6. [[wiki/06-helpers|helpers]]

**In one sentence:** The `helpers/` component provides test-only guardrails and Vitest/CI tooling that forbid unexpected stdout/stderr, bootstrap tracing-disabled tests, and map workspace packages, test concurrency, and review/CI profiles.

- `installStdioGuard({ scope })` patches all seven console methods and both `process.stdout/write` and `process.stderr.write` to throw `Unexpected stdout/stderr during <scope>`, with `warn` only printing and `off` disabling the patch entirely (`helpers/tests/stdioGuard.ts:518`, `helpers/tests/stdioGuard.ts:521`, `helpers/tests/stdioGuard.ts:534`).
- Every test file installs the guard scoped to the current test name and re-asserts after each test via `beforeEach(install)` / `afterEach(assertNoStdioViolations)` so even caught writes or file-scoped fixture-cleanup writes still fail the run (`helpers/tests/console-guard.ts:12`, `helpers/tests/console-guard.ts:21`, `helpers/tests/console-guard.ts:26`).
- `guardGlobalSetup(setup)` wraps global setup/teardown with `scope: () => 'global setup'` / `'global teardown'`, always asserting violations and restoring patches, and the repo `setup()` uses it to dynamically import `setupTests()` (`helpers/tests/stdioGuard.ts:603`, `helpers/tests/stdioGuard.ts:606`, `helpers/tests/setup.ts:391`).
- `setupTests()` only calls `setTracingDisabled(true)` imported from `../../packages/agents-core/src/tracing` (`helpers/tests/setupTests.ts:402`, `helpers/tests/setupTests.ts:404`).
- `reviewTestProfile.ts` defines `REVIEW_TEST_PROFILE_ENV = 'OPENAI_AGENTS_TEST_PROFILE'` and a fixed 5-file `reviewOptionalTestFiles` list, where `isReviewTestProfile()` returns `true` only for `'review'`, `false` for unset/`'full'`, and throws otherwise (`helpers/vitest/reviewTestProfile.ts:1035`, `helpers/vitest/reviewTestProfile.ts:1037`, `helpers/vitest/reviewTestProfile.ts:1045`).
- `recommendedTestWorkers(availableWorkers)` returns `Math.max(1, Math.min(MAX_TEST_WORKERS, availableWorkers - 1))` with `MAX_TEST_WORKERS = 8` (`helpers/vitest/testConcurrency.ts:1112`, `helpers/vitest/testConcurrency.ts:1114`).
- `createWorkspacePackageAliases()` maps each `package.json` `exports` `dist/*.mjs|js` target to a `src/*.ts` source path, requires a `./dist/` prefix and an existing source file, and sorts longer subpath aliases before package roots (`helpers/vitest/workspacePackageAliases.ts:1257`, `helpers/vitest/workspacePackageAliases.ts:1312`, `helpers/vitest/workspacePackageAliases.ts:1326`).
- `codeChangeVerificationPolicy.test.ts` executes the live `test.yml` classifier `script: |` block in `node:vm` via `runFilter(eventName, options)` to lock sandbox policy, docs-vs-SDK routing, and required job identities (`helpers/vitest/codeChangeVerificationPolicy.test.ts:646`, `helpers/vitest/codeChangeVerificationPolicy.test.ts:851`, `helpers/vitest/codeChangeVerificationPolicy.test.ts:865`).

## 7. [[wiki/07-scripts|Scripts]]

**In one sentence:** The `scripts/` directory is the repo's build/CI tooling layer that validates changesets, enforces the released API contract, runs examples and managed integration tests, and pins runtime dependencies.

- `changeset-validation-lite.mjs` requires a `.changeset/*.md` file whenever non-release-generated `packages/*` changes exist, ignoring version-only `package.json` diffs via `stripReleaseOnlyPackageJsonFields` (scripts/changeset-validation-lite.mjs:106).
- `clean-package-dists.mjs` deletes every `packages/<name>/dist` directory and `embedMeta.mts` regenerates `src/metadata.ts` with `METADATA = { name, version, versions }` including `@openai/` deps (scripts/clean-package-dists.mjs:395, scripts/embedMeta.mts:420).
- `prettier-changed.mjs` formats only changed/untracked `packages/`, `examples/`, `integration-tests/` `*.ts` files via `git diff --name-only --diff-filter=ACMR` plus `ls-files --others`, with `--check` mode (scripts/prettier-changed.mjs:460).
- `released-api-contract` surface, execution, and CLI modules implement `source|dist|package|promote` checks over `PUBLIC_PACKAGES`, comparing export condition trees, declaration surfaces, and runtime bindings for `import`/`require` (scripts/released-api-contract.mjs:2101).
- `released-api-contract.json` pins the `v0.14.3` baseline (`schemaVersion: 1`) with per-package `exports`, `optionalPeers`, and `selectedPublic*` policies (scripts/released-api-contract.json:1393).
- `run-example-starts.mjs` discovers and runs every `start*` script with `--dry-run/--filter/--include-interactive/--include-server/--include-audio/--include-external/--fail-fast/--print-auto-skip` plus `DEFAULT_AUTO_SKIP` and `CODEX_SANDBOX_AUTO_SKIP` lists (scripts/run-example-starts.mjs:2533).
- `run-integration-tests-managed.mjs` gates on `OPENAI_API_KEY_SOURCE=service-account`, starts an owned Verdaccio on port `4873`, and runs the 5-step `INTEGRATION_PIPELINE_STEPS`; `run-examples-workflow.sh` wraps example runs with `start|stop|status|logs|tail` and token-owned pid files (scripts/run-integration-tests-managed.mjs:3386, scripts/run-examples-workflow.sh:3331).
- `update-rclone-pin.mjs` fetches the latest stable rclone release past a 7-day cooldown, verifies `SHA256SUMS` against GitHub digests for 6 linux arches, and rewrites the `// BEGIN RCLONE RELEASE PIN` block in `inContainerMounts.ts` (scripts/update-rclone-pin.mjs:4743).

## 8. [[wiki/08-github-workflows|.github]]

**In one sentence:** The `.github` component owns repo automation — issue/PR templates, code ownership, Dependabot policy, Codex prompts/schemas, and the CI/CD workflows for test, docs, CodeQL, changesets, releases, and stale-issue cleanup.

- Assigns all paths to `@openai/sdks-team` via a single `CODEOWNERS` rule `.github/CODEOWNERS:1`.
- Provides four issue templates — `bug_report.md`, `feature_request.md`, `model_provider.md`, `question.md` — that gate reports on docs search and collect SDK/runtime/OS/model debug fields `.github/ISSUE_TEMPLATE/bug_report.md:1`, `.github/ISSUE_TEMPLATE/model_provider.md:1`.
- Enforces a PR checklist in `pull_request_template.md` requiring `pnpm test`, `pnpm test:examples`, conditional `pnpm test:integration`, `run.sh` verification, `/review`, and `pnpm changeset` `.github/PULL_REQUEST_TEMPLATE/pull_request_template.md:12`.
- Pins toolchain automation via `.github/codex/prompts/pnpm-upgrade.md:1` and validates changesets against the JSON schema requiring `ok`, `errors`, `warnings`, `required_bump` with `patch|minor|major|none` `.github/codex/schemas/changeset-validation.json:3`.
- Groups monthly npm and GitHub Actions updates with a 7-day ordinary-update cooldown in `dependabot.yml` `.github/dependabot.yml:1`.
- Runs fork-safe changeset validation plus package/documentation/project label sync on `pull_request_target` in `changeset.yml` `.github/workflows/changeset.yml:1`.
- Gates merges on zero CodeQL findings for `actions` and `javascript-typescript` with SARIF rejected as errors in `codeql.yml` `.github/workflows/codeql.yml:41`.
- Chains release automation from CI-gated `release.yml` to version-bump tag creation from `packages/agents/package.json` in `release-tag.yml` `.github/workflows/release.yml:1`, `.github/workflows/release-tag.yml:44`.

## 9. [[wiki/09-agents-config|.agents]]

**In one sentence:** The `.agents` tree stores long-lived SDK implementation contracts (`references/`) and contributor automation skills (`skills/`) that govern changes and reviews without replacing source, tests, or docs evidence.

- `references/README.md` defines the directory as background-only maintainer contracts and requires verifying every claim against current source, tests, docs, and release boundary (`.agents/references/README.md:11-15`).
- The reference map assigns one owning document per boundary (public API, agent/run context, runner, items/streams, schema/Zod, conversation, sessions, RunState, tool identity/execution, MCP, model/provider, tracing, realtime x2, sandbox, extensions) (`.agents/references/README.md:27-45`).
- Maintenance rule keeps each rule in one owning reference, describes current architecture not bug chronology, and anchors to repository-relative source/test/doc paths (`.agents/references/README.md:49`).
- `changeset-validation` validates changesets against git diffs via `pnpm changeset:validate-prompt` and a shared `references/validation-prompt.md`, returning JSON `{ok, errors, warnings, required_bump}` (`.agents/skills/changeset-validation/SKILL.md:6-15`; `.agents/skills/changeset-validation/references/validation-prompt.md:4-9`).
- `code-change-verification` is the post-review final gate running install, build, type, lint, test, and format checks, with `scripts/run.sh` / `run.ps1` / `run.mjs` entry points (`.agents/skills/code-change-verification/SKILL.md:2-6,34-40`).
- `implementation-final-review` tiers changes as Lightweight / Ordinary / High risk and requires one (ordinary) or two (high-risk) independent reviewers plus fingerprint/packet protocol for high risk (`.agents/skills/implementation-final-review/SKILL.md:15-27,31-47`).
- `implementation-kickoff` runs implementation in a detached worktree from `origin/main`, keeps the diff uncommitted until final review/verification, then creates exactly one commit plus a `validate_handoff.py` check (`.agents/skills/implementation-kickoff/SKILL.md:5-11,28-55`).
- Skills never substitute for evidence: `docs-sync` maps topic/diff features to `docs/src/content/docs`, `maintainer-review` gates on demonstrated need, `sensitive-logging-audit` requires sentinel repro before fixing, and `runtime-behavior-probe` requires explicit approval before executing any probe (`.agents/skills/docs-sync/SKILL.md:7-18`; `.agents/skills/maintainer-review/SKILL.md:46-62`; `.agents/skills/sensitive-logging-audit/SKILL.md:22-32`; `.agents/skills/runtime-behavior-probe/SKILL.md:8-15`).

## 10. [[wiki/10-top-level-files|Top-Level Files]]

**In one sentence:** The repository root defines checkout, ignore, formatting, lint, workspace, build, and test behavior plus contributor and security policy for the monorepo.

- `* text=auto eol=lf` forces LF checkouts so fixture hashes and workflow tests stay stable on Windows (`.gitattributes:9-11`).
- `.gitignore` excludes logs, coverage, build output, dotenv files, and `packages/*/dist`, generated docs, `openai-agents-python`, `bundled/`, and `.vercel/` (`.gitignore:16-175`).
- `.prettierrc` sets `singleQuote: true`, `tabWidth: 2`, `useTabs: false`, with `proseWrap: never` for `*.md`/`*.mdx`, while `.prettierignore` exempts `packages/*/src/metadata.ts` and `*.yaml`/`*.yml` (`.prettierrc:187-201`, `.prettierignore:179-183`).
- `AGENTS.md`/`CLAUDE.md` are the contributor guide at the repo root, with mandatory skills, documentation tiers, work-status reporting, and worktree safety; both excerpts are truncated in the source chunk (`AGENTS.md:205-266`, `CLAUDE.md:271-332`).
- `pnpm-workspace.yaml` declares `packages/*`, `examples/*`, `docs` workspaces with `nodeLinker: hoisted`, explicit `allowBuilds`, dependency `overrides`, `minimumReleaseAge: 10080`, and one `patchedDependencies` entry (`pnpm-workspace.yaml:874-919`).
- `tsc-multi.json` emits dual `.js` (commonjs/node) and `.mjs` (esnext) targets for five `packages/*` projects, on top of root `tsconfig.json` strict settings (`tsc-multi.json:964-978`, `tsconfig.json:1005-1111`).
- `vitest.config.ts` builds per-package plus example/root projects with shared setup, review-profile excludes, `threads` pool, and v8 coverage limited to `packages/**/src/**/*.ts`, while `vitest.integration.config.ts` runs only `./integration-tests/*.test.ts` with a 120s hook timeout (`vitest.config.ts:1162-1330`, `vitest.integration.config.ts:1335-1347`).
- `SECURITY.md` requires private vulnerability reports via OpenAI's disclosure policy and lists the five in-scope `@openai/*` packages; `verdaccio-config.yml` defines the local registry storage, uplink, and `@openai/*` publish rules (`SECURITY.md:923-960`, `verdaccio-config.yml:1134-1157`).

## 11. [[wiki/11-changeset|.changeset]]

**In one sentence:** The `.changeset` directory holds the Changesets release workflow state — a `config.json` plus one pending markdown file per unreleased change describing package, bump type, and fix summary.

- The folder is auto-generated by `@changesets/cli` for versioning multi-package repos (`.changeset/README.md:1-3`).
- `config.json` pins all five `@openai/agents*` packages in a single `fixed` group so they version together (`.changeset/config.json:7-13`).
- `config.json` disables commits, allows non-private packages, sets public access, `baseBranch: main`, and `updateInternalDependencies: patch` (`.changeset/config.json:4-6,15-17`).
- Each pending file uses a front-matter header naming the package and bump (`patch`/`minor`) plus a one-line `fix:` summary (`.changeset/calm-tools-wait.md:2-6`).
- Nine of the twelve pending files target `@openai/agents-core` with `patch`, covering MCP discovery, computer tools, permissions, and session handling (`.changeset/fair-mcp-discovery.md:2-6`, `.changeset/tidy-mcp-cleanup.md:2-6`).
- Three pending files carry `minor` bumps: MCP page-limit default and turn-budget counting in core, and Vercel resume-auth in extensions (`.changeset/default-mcp-page-limit.md:2-6`, `.changeset/tidy-turn-budget.md:2-6`, `.changeset/tidy-vercel-resume-auth.md:2-6`).
- One pending file bumps two packages at once (`@openai/agents-core` and `@openai/agents-extensions`) for sticky-permission preservation (`.changeset/tidy-sticky-permissions.md:2-6`).

## 12. [[wiki/12-patches|Patches]]

**In one sentence:** The `patches` component carries a single vendored patch that fixes transaction handling in the upstream Prisma better-sqlite3 adapter by making rollback actually issue `ROLLBACK` and by switching transaction start to `BEGIN IMMEDIATE` with correct mutex handling.

- The component consists of exactly one source file, `patches/@prisma__adapter-better-sqlite3@7.10.0.patch` (77 lines) (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:6).
- The patch rewrites `BetterSQLite3Transaction.rollback()` from a synchronous no-op unlock into an `async rollback()` that conditionally executes `ROLLBACK` (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:17-29).
- The new `rollback()` guards the raw `ROLLBACK` with `if (this.client.inTransaction)` and always releases the parent lock in a `finally { this.#unlockParent(); }` block (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:22-28).
- The patch changes transaction start from `this.client.prepare("BEGIN").run()` to `this.client.prepare("BEGIN IMMEDIATE").run()` (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:36-41).
- The patch hoists `const release = await this.#mutex.acquire()` above the `try` block so the mutex is acquired before `BEGIN IMMEDIATE` and released via `release()` in the `catch` path before `this.onError(e)` (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:36-45).
- The same two hunks are applied identically to both built outputs, `dist/index.js` and `dist/index.mjs`, of the patched package (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:9-46).
- No other files were present in the chunk and no files were noted as truncated; all claims above are grounded only in the single patch file (patches/@prisma__adapter-better-sqlite3@7.10.0.patch:5-6).

## 13. [[wiki/13-husky|.husky]]

**In one sentence:** The `.husky` component is a single `pre-commit` hook that formats staged files with Prettier, auto-fixes them with ESLint, conditionally runs changeset-validation fixtures, and scans staged content for secrets with trufflehog.

- The hook runs Prettier in write mode over staged `ACMR`-filtered files with `--write --ignore-unknown`, then re-stages with `git update-index --again` (`.husky/pre-commit:10`, `.husky/pre-commit:11`).
- The hook runs ESLint with `--fix` over the same staged file list and re-stages the fixes with `git update-index --again` (`.husky/pre-commit:14`, `.husky/pre-commit:15`).
- Staged-file enumeration uses `git diff --cached --name-only --diff-filter=ACMR` with space-escaping via `sed 's| |\\ |g'` (`.husky/pre-commit:10`, `.husky/pre-commit:14`).
- Changeset-validation fixtures run only when staged paths match `^\.agents/skills/changeset-validation/`, via `bash .agents/skills/changeset-validation/scripts/run-fixtures.sh` (`.husky/pre-commit:18`, `.husky/pre-commit:20`, `.husky/pre-commit:23`).
- The changeset path check prefers `rg -q` when `rg` is installed and falls back to `grep -Eq` otherwise (`.husky/pre-commit:22`, `.husky/pre-commit:27`).
- The secrets check is skipped under CI by testing `[ -z "$CI" ]` and `[ -z "$GITHUB_ACTIONS" ]` (`.husky/pre-commit:33`).
- When trufflehog is missing locally the hook prints an install hint and aborts with `exit 1` instead of silently skipping (`.husky/pre-commit:34`, `.husky/pre-commit:39`).
- The trufflehog scan materializes staged blobs via `git checkout-index` into a `mktemp -d` directory with cleanup `trap`, then runs `trufflehog --no-update --fail filesystem --max-symlink-depth=0` (`.husky/pre-commit:41`, `.husky/pre-commit:45`).

## The system in five moves

1. Define provider-agnostic text, sandbox, and realtime agents with tools, handoffs, guardrails, sessions, and tracing, then ship them as five versioned npm packages behind a default-wired facade.
2. Document the full agent lifecycle in Starlight guides with generated TypeDoc API reference and translated content, and demonstrate every feature in runnable per-package examples.
3. Validate the published packages from a local registry across Node, Bun, Deno, Workers, Vite, and React Native runtimes with real-model behavior and API-contract profiles.
4. Guard development with test-only stdio/tracing tooling, build scripts for changesets, API contracts, examples, and integration pipelines, plus repo automation for CI, releases, and issue hygiene.
5. Encode long-lived implementation contracts and review skills, pin checkout/workspace/build/test behavior at the root with Changesets state, a single vendored patch, and a formatting/lint/secrets pre-commit hook.
