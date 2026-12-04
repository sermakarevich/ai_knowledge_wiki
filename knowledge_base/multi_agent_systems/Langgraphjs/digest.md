> [[index|Wiki]] | [[summary|Summary]]

# langchain-ai/langgraphjs — Digest

## 1. [[wiki/01-overview|Overview]]
**In one sentence:** LangGraph.js is a low-level orchestration framework for building controllable, stateful, long-running agents and workflows.
- LangGraph.js is a low-level orchestration framework for building controllable agents, positioned as agent orchestration complementing LangChain's integrations and composable components (01-overview.md:28).
- The install entry point is `npm install @langchain/langgraph @langchain/core` (01-overview.md:31).
- Durable execution lets agents persist through failures and resume from exactly where they left off for extended runs (01-overview.md:45).
- Human-in-the-loop support allows inspecting and modifying agent state at any point during execution (01-overview.md:46).
- Comprehensive memory provides short-term working memory for ongoing reasoning plus long-term persistent memory across sessions (01-overview.md:47).
- Debugging uses LangSmith tracing of execution paths, state transitions, and runtime metrics, with production-ready deployment for stateful long-running workflows (01-overview.md:48-49).
- The repo layout's macro components are `.changeset/`, `.devcontainer/`, `.github/`, `.yarn/`, `docs/`, `examples/`, `internal/`, `libs/`, `scripts/`, `top-level-files/` (01-overview.md:76-85).

## 2. [[wiki/02-libs|Libs]]
**In one sentence:** `libs/` holds every publishable package of the repo — the LangGraph graph runtime, the checkpoint/store persistence layer and its database backends, prebuilt and multi-agent libraries, the client SDKs, and the deploy/server CLI tooling.
- `libs/` contains the publishable npm packages: `@langchain/langgraph` (source dir `libs/langgraph-core`) (09-libs.md:47313), `@langchain/langgraph-checkpoint` (09-libs.md:405), the `checkpoint-mongodb`/`postgres`/`redis`/`sqlite` backends (09-libs.md:6222, 09-libs.md:9004, 09-libs.md:13488, 09-libs.md:17301), `checkpoint-validation` (09-libs.md:18582), `supervisor`/`swarm` (09-libs.md:92798, 09-libs.md:94990), `sdk` (09-libs.md:99392), `langgraph-api` (09-libs.md:23715) and `langgraph-cli` (09-libs.md:40730).
- `BaseCheckpointSaver` is the abstract persistence contract with `getTuple`, `list`, `put`, `putWrites`, `deleteThread` plus a default `getDeltaChannelHistory` ancestor walk for `DeltaChannel` reconstruction (09-libs.md:585, 09-libs.md:605-635, 09-libs.md:665).
- `MemorySaver` is the in-memory saver whose `storage`/`writes` use null-prototype objects and an `assertSafeStorageKey` guard rejecting `__proto__`/`constructor`/`prototype` keys (CWE-1321) (09-libs.md:1102, 09-libs.md:1026, 09-libs.md:1058).
- Long-term memory lives in `BaseStore` with `batch`/`get`/`put`/`delete`/`search` semantics, implemented in-memory by `InMemoryStore`, and all payloads go through the `SerializerProtocol` (`dumpsTyped`/`loadsTyped`), defaulting to `JsonPlusSerializer` (09-libs.md:2784, 09-libs.md:3082, 09-libs.md:1340).
- The runtime core in `libs/langgraph-core` is channels (`BaseChannel`, `DeltaChannel`), `StateGraph`, the Pregel executor (`Channel`, stream modes, `Durability`), and prebuilt agents (`createReactAgent`, `ToolNode`, `toolsCondition`) (09-libs.md:48727, 09-libs.md:49272, 09-libs.md:56045, 09-libs.md:58730, 09-libs.md:64541-64551).
- Multi-agent composition is `createSupervisor` (`agents`, `llm`, `prompt`, `responseFormat`, `outputMode`) and `createSwarm` over a `SwarmState` carrying `activeAgent`, wired with handoff tools (09-libs.md:93147, 09-libs.md:95492, 09-libs.md:95581).
- The `Client` SDK exposes `assistants`, `threads`, `runs`, `crons`, `store` sub-clients, while `langgraph-cli` (`dev`, `deploy`, `up`, `docker`) and `langgraph-api` provide local development, deployment and the serving protocol; `langgraph` itself is a re-export shim (09-libs.md:102068, 09-libs.md:41749, 09-libs.md:23254).

## 3. [[wiki/03-docs|docs]]
**In one sentence:** The `docs/` component is the MkDocs/Notebook-driven documentation system that builds, converts, and publishes usage guides, concepts, API references, and deployment docs for LangGraph.js.
- `docs/` holds 91 source files spanning guides (`docs/docs/agents/`, `docs/docs/concepts/`, `docs/docs/how-tos/`, `docs/docs/tutorials/`), build scripts (`docs/_scripts/`), site config (`docs/mkdocs.yml`), and troubleshooting notebooks (`docs/docs/troubleshooting/errors/`) (docs/.gitignore:6, docs/Makefile:25, docs/mkdocs.yml:9751, docs/docs/how-tos/index.md:7957, docs/docs/troubleshooting/errors/index.md:8944).
- `docs/Makefile` orchestrates the doc build via `build-docs`, `serve-docs`, `serve-clean-docs`, `generate-prebuilt-page`, and `llms-text` targets (docs/Makefile:28).
- `docs/_scripts/copy_notebooks.py` copies `.ipynb`/`.png`/`.jpg` from `examples/` into `docs/docs/how-tos` or `docs/docs/tutorials`, with manual overrides, hide-lists, and hidden dirs (docs/_scripts/copy_notebooks.py:78).
- `docs/_scripts/notebook_hooks.py` defines a large `REDIRECT_MAP` that redirects legacy `cloud/`, `how-tos/`, and `tutorials/` pages to `docs.langchain.com` URLs (docs/_scripts/notebook_hooks.py:519).
- `docs/_scripts/third_party/` auto-generates the Community Agents page from `packages.yml` plus live npm download stats (docs/_scripts/third_party/packages.yml:917, docs/_scripts/third_party/create_third_party_page.py:640, docs/_scripts/third_party/get_download_stats.py:803).
- Agent guides document `createReactAgent({ llm, tools, prompt, checkpointer, responseFormat, stateSchema })` patterns for prompts, memory, structured output, human-in-the-loop, MCP, evals, and deployment (docs/docs/agents/agents.md:966, docs/docs/agents/context.md:1209, docs/docs/agents/deployment.md:1544).
- Site publishing is configured in `docs/mkdocs.yml` (Material theme, `site_url: https://langchain-ai.github.io/langgraphjs/`) with TypeDoc API-reference plugins (`docs/typedoc.jsonc`, `docs/plugins/typedoc/`) (docs/mkdocs.yml:9754, docs/typedoc.jsonc:10705, docs/plugins/typedoc/google_analytics/index.js:10652).

## 4. [[wiki/04-examples|Examples]]
**In one sentence:** `examples/` is the runnable-demo layer of langgraphjs, with notebooks, standalone agents, streaming harnesses, and framework UI frontends wired to local graphs via `langgraph.json`.
- The chunk covers 372 source files under `examples/` (07-examples.md:5).
- Notebook starters build tool-calling agent executors from scratch with `Annotation.Root`, `ToolNode`, `ChatAnthropic.bindTools(tools)`, `shouldContinue`, and `StateGraph` cycling `callModel` ↔ `executeTools` (07-examples.md:13, 07-examples.md:94, 07-examples.md:123, 07-examples.md:174, 07-examples.md:177, 07-examples.md:218).
- The `how-tos/` set is the largest notebook group, with per-topic notebooks for persistence, streaming, subgraphs, human-in-the-loop, and multi-agent patterns plus a shared `@examples/how-tos` package (07-examples.md:13243, 07-examples.md:14384, 07-examples.md:17943, 07-examples.md:20683, 07-examples.md:15052).
- `sql-agent/sql_agent.ts` builds a ReAct-style SQL agent with dedicated `sql_db_list_tables` / `sql_db_schema` / `sql_db_query` tools, `ToolNode` nodes, and human-in-the-loop review over a downloaded Chinook.db (07-examples.md:25764, 07-examples.md:25860).
- `streaming/` demonstrates `graph.streamEvents(..., { version: "v3" })` in-process and remote `ThreadStream`/`subscribe` pairs, with `GraphRunStream` projections `messages`, `subgraphs`, `values`, `extensions`, and interrupt/resume via `Command({ resume })` (07-examples.md:26168, 07-examples.md:30624, 07-examples.md:30664).
- UI examples serve local graphs through `langgraph.json` (`node_version: 22`, `graphs`, `env: .env`) and render them with `@langchain/react`/`vue` `useStream`, AI Elements, or assistant-ui bridges (07-examples.md:899, 07-examples.md:5463, 07-examples.md:36264, 07-examples.md:5364).
- `ui-multimodal/src/agent.ts` replaces a `createDeepAgent` coordinator with a `StateGraph` (`storyteller` → six parallel `visualizer_*`/`narrator_*` workers) using per-node checkpoint namespaces for per-page media slots (07-examples.md:34669).

## 5. [[wiki/05-internal|internal]]
**In one sentence:** `internal/` holds non-shipped developer tooling — a vitest graph benchmark suite (`internal/bench`) and a Docker-driven export-compatibility matrix (`internal/environment_tests`) that verify `StateGraph`/`createReactAgent` work across module systems and runtimes.
- `internal/bench` is a private (`"private": true`) vitest benchmark package `@langchain/langgraph-benchmark` with `bench`, `bench:memory`, and `bench:throughput` scripts (internal/bench/package.json:1-12).
- `createSequential(numberNodes: number)` builds a linear chain of `node_0…node_N` no-op nodes from `__start__` to `__end__` on `MessagesAnnotation` for throughput/scale tests (internal/bench/src/sequential.ts:494-518).
- `reactAgent(nTools: number, checkpointer?: MemorySaver)` builds a `createReactAgent({ llm: model, tools: [testTool], checkpointSaver: checkpointer })` agent backed by `FakeToolCallingChatModel` with `nTools` canned tool-call `AIMessage`s plus a final answer (internal/bench/src/react_agent.ts:400-443).
- `internal/bench/src/utils.ts` provides `runGraph(graph, input)`, `runFirstEventLatency(graph, input)`, `gatherIterator(i)`, `takeMemorySnapshot()`, `measureMemory(fn)`, `formatBytes(bytes)`, and `runMultiTurnMemoryProfile(graphFactory, turnInputs, options?)` plus `FakeToolCallingChatModel` with `sleep`, `responses`, `thrownErrorString`, `toolStyle`, `structuredResponse` fields (internal/bench/src/utils.ts:574-585,598-631,770-816,823-855).
- `memory.bench.test.ts` measures heap deltas via `heapDelta(fn)` and `takeMemorySnapshot()` across sequential steps (50/200/500), slow-checkpointer delays (1/5/10 ms via `SlowMemorySaver.delayMs`), multi-turn same-thread growth (10/30 turns), and scaling (10–500 steps), explicitly skipping react-agent memory tests over a `bindTools` issue (internal/bench/src/memory.bench.test.ts:231-245,261-267,343-345).
- `internal/environment_tests` defines seven Docker services (`test-exports-esbuild`, `-esm`, `-tsc`, `-cjs`, `-cf`, `-vercel`, `-vite`) plus a `success` gate depending on all seven completing successfully, each mounting `libs/langgraph`, `langgraph-core`, `checkpoint`, `sdk`, `sdk-react`, `sdk-vue`, `sdk-svelte`, `sdk-angular` (internal/environment_tests/docker-compose.yml:909-1040).
- Every export-test app exercises the same surface — `StateGraph({ channels: graphState })` with `messages: { value: (x, y) => x.concat(y), default: () => [] }` plus `START → test → END` and `createReactAgent({ llm: model, tools })` with `FakeListChatModel` and `SanFranciscoWeatherTool (name = "current_weather")` — via ESM `import`, CJS `require`, dynamic `import()`, `tsc`, `esbuild`, Vite, Next.js, and Cloudflare Worker harnesses (internal/environment_tests/test-exports-cjs/src/index.mjs:1530-1549,internal/environment_tests/test-exports-cjs/src/require.js:1655-1674,internal/environment_tests/test-exports-cf/src/index.ts:1310-1336).

## 6. [[wiki/06-top-level-files|Top Level Files]]
**In one sentence:** The repository root files define the pnpm/turbo monorepo packaging, formatting, linting, TypeScript, task-runner, supply-chain, Deno, and integration-test configuration for langgraphjs.
- `.gitignore` excludes build outputs (`index.cjs`, `index.js`, `index.d.ts`, `dist`, `dist-cjs`), dependencies (`node_modules`), and secrets (`.env`, `.env.*`, `*.pem`, `*.key`, `*.crt`, `credentials.json`) (`.gitignore:10`, `.gitignore:20`, `.gitignore:34`) 
- `.oxfmtrc.jsonc` configures the oxfmt formatter with `printWidth: 80`, `tabWidth: 2`, `semi: true`, `singleQuote: false`, `trailingComma: "es5"`, `endOfLine: "lf"` (`.oxfmtrc.jsonc:96`, `.oxfmtrc.jsonc:100`, `.oxfmtrc.jsonc:102`)
- `.oxlintrc.jsonc` enables `eslint`, `typescript`, `unicorn`, `oxc`, `import` plugins, turns `correctness` category `off`, and promotes rules such as `no-debugger`, `no-fallthrough`, and `require-yield` to `"error"` (`.oxlintrc.jsonc:112`, `.oxlintrc.jsonc:114`, `.oxlintrc.jsonc:140`)
- `pnpm-workspace.yaml` declares the monorepo members as `docs`, `examples/*`, `libs/*`, and `internal/*` (`pnpm-workspace.yaml:652`)
- `pnpm-lock.yaml` pins `lockfileVersion: '9.0'`, sets `autoInstallPeers: true`, and overrides `@langchain/core`, `zod`, `cheerio`, `semver`, and many transitive dependencies; the chunk excerpt is truncated after the `examples/assistant-ui-claude` importer section (`pnpm-lock.yaml:326`, `pnpm-lock.yaml:329`, `pnpm-lock.yaml:333`)
- `tsconfig.json` extends `@tsconfig/recommended` with `target: ES2021`, `module/moduleResolution: NodeNext/nodenext`, `strict: true`, and `include: ["libs/*/src/**/*"]` (`tsconfig.json:698`, `tsconfig.json:700`, `tsconfig.json:714`)
- `turbo.json` defines `build`, `build:internal`, `test`, `test:single`, `test:int`, `test:integration`, `clean`, `precommit`, and `start` tasks with `build` depending on `^build` and `test` depending on `build:internal` (`turbo.json:729`, `turbo.json:738`, `turbo.json:745`)
- `socket.yml` enables the Socket GitHub app with `malware`, `installScripts`, `telemetry`, `troll`, `gitDependency`, `httpDependency`, `hasNativeCode`, and related issue rules set to `true` (`socket.yml:674`)

## 7. [[wiki/07-scripts|scripts]]
**In one sentence:** The `scripts/` component provides standalone maintenance automation for running TypeScript notebook examples and for verifying dependency version sync between Deno and npm manifests.
- `scripts/run_notebook.py` implements an extract-compile-run pipeline that extracts TypeScript from a notebook file, compiles it with `tsc`, and executes the output with `node` (`scripts/run_notebook.py:153-156`).
- `extract_code_blocks(content, title)` finds fenced ````typescript` blocks with a regex, filters by `title` metadata, hoists `import` lines, and drops empty `;` lines (`scripts/run_notebook.py:15-53`).
- `extract_ts_code(file_path, title, strip_env)` reads `.ipynb` files via `jupytext` (`fmt="ipynb"` → `fmt="py:percent"`) and other files via `extract_code_blocks`, then strips `#`-prefixed lines and rewrites `process.env.X = "..."` from the environment (`scripts/run_notebook.py:56-84`).
- `get_tsconfig_options(tsconfig_path)` reads `tsconfig.json` `compilerOptions` and converts each entry to `--key value` CLI flags, skipping values for booleans and joining lists with commas (`scripts/run_notebook.py:87-105`).
- `compile_ts_code(ts_code, tsconfig_options)` writes `temp.ts`, runs `npx tsc temp.ts` plus tsconfig options plus `--skipLibCheck`, and reads back `dist/temp.js` (`scripts/run_notebook.py:108-126`).
- `run_js_code(js_code_path)` executes `npx node <path>` with `subprocess.Popen`, returning stdout and raising `RuntimeError` on non-zero exit (`scripts/run_notebook.py:129-140`).
- The script CLI takes positional `filename` plus optional `--title` and `--keep-env` (which preserves env assignments via `strip_env=not args.keep_env`) (`scripts/run_notebook.py:145-153`).
- `scripts/validate_deps_sync.ts` `main()` parses `deno.json` `imports` and `examples/package.json` `devDependencies`, normalizes `npm:` versions, and throws on invalid semver, missing entries, or `package.json < deno.json` mismatches while skipping `latest` (`scripts/validate_deps_sync.ts:13-62`).

## 8. [[wiki/08-github|.github]]
**In one sentence:** The `.github/` component defines all repository automation for langgraphjs — issue intake, shared CI setup, dependency updates, lint/release/test workflows, and contribution templates.
- `ISSUE_TEMPLATE/bug-report.yml` enforces a structured bug intake with required checkboxes, reproduction code, description, and system info, and labels new reports `02 Bug Report` (`.github/ISSUE_TEMPLATE/bug-report.yml:11`, `.github/ISSUE_TEMPLATE/bug-report.yml:32-47`, `.github/ISSUE_TEMPLATE/bug-report.yml:48-82`, `.github/ISSUE_TEMPLATE/bug-report.yml:107-132`).
- `ISSUE_TEMPLATE/config.yml` disables blank issues (`blank_issues_enabled: false`) and routes docs issues and general support to the docs repo and LangChain Forum (`.github/ISSUE_TEMPLATE/config.yml:1-9`).
- `ISSUE_TEMPLATE/privileged.yml` restricts a free-form issue path to maintainers or maintainer-invited reporters via a required confirmation checkbox (`.github/ISSUE_TEMPLATE/privileged.yml:1-26`).
- `actions/setup-and-build/action.yml` provides a reusable composite action with `node-version` (default `22.14.0`) and `artifact-name` inputs that installs pnpm/Node, runs `pnpm install --frozen-lockfile`, and either restores a `build-artifacts.tar.gz` or runs `pnpm build` (`.github/actions/setup-and-build/action.yml:5-13`, `.github/actions/setup-and-build/action.yml:15-41`).
- `dependabot.yml` schedules monthly `npm`, `github-actions`, and `docker` updates with named groups (`langchain`, `angular`, `svelte`, `vue`, `react`, `vite-vitest`, `typescript-eslint`, `database`, `hono`, `zod`, `openai`, `cli-tools`, `types`, `minor-and-patch`, `major`) and splits non-grouped updates into `minor-and-patch` vs `major` (`.github/dependabot.yml:31-60`, `.github/dependabot.yml:348-376`, `.github/dependabot.yml:378-399`).
- `workflows/ci.yml` implements a two-stage pipeline on `push: main` / `pull_request` / `workflow_dispatch` where `lint`, `format`, and `build` run in parallel, `build` publishes a 1-day `build-artifacts` archive plus `pkg.pr.new` previews, and `test`, `browser-tests`, and `environment-tests` all require the first stage (`.github/workflows/ci.yml:29-33`, `.github/workflows/ci.yml:451-454`, `.github/workflows/ci.yml:495-529`, `.github/workflows/ci.yml:533-590`).
- `workflows/dependabot-auto-merge.yml` auto-approves only guarded Dependabot PRs (`pull_request_target`, non-draft, same-repo) by classifying semver type, dependency type, ecosystem, group, maintainer changes, sensitive package terms, changed-file count (>40 denied), and sensitive paths before `gh pr review --approve` + `gh pr merge --auto --squash` (`.github/workflows/dependabot-auto-merge.yml:598-614`, `.github/workflows/dependabot-auto-merge.yml:665-706`, `.github/workflows/dependabot-auto-merge.yml:710-786`, `.github/workflows/dependabot-auto-merge.yml:812-832`).
- `workflows/release.yml`, `pr_lint.yml`, `deploy_docs.yml`, `test-browser.yml`, and `test-exports.yml` cover changesets npm publishing, Conventional Commits PR-title lint, GitHub Pages docs redirects, path-filtered framework browser tests, and Docker-based export-matrix tests respectively (`.github/workflows/release.yml:1059-1070`, `.github/workflows/pr_lint.yml:952-1006`, `.github/workflows/deploy_docs.yml:895-915`, `.github/workflows/test-browser.yml:1101-1144`, `.github/workflows/test-exports.yml:1221-1289`).

## 9. [[wiki/09-changeset|.changeset]]
**In one sentence:** The `.changeset` component configures `@changesets/cli` versioning and publishing for the langgraphjs monorepo.
- The folder is auto-generated by `@changesets/cli`, a build tool for versioning and publishing multi-package or single-package repos (`.changeset/README.md:9-11`).
- Full changesets documentation is linked externally to `github.com/changesets/changesets` (`.changeset/README.md:13`).
- Common usage questions are linked to `docs/common-questions.md` in the changesets repo (`.changeset/README.md:15-16`).
- Changelog entries use the `@changesets/changelog-github` generator pointed at repo `langchain-ai/langgraphjs` (`.changeset/config.json:25-29`).
- Output formatting is set to `oxfmt` via the `format` field (`.changeset/config.json:24`).
- The packages `@langchain/langgraph-api`, `@langchain/langgraph-cli`, and `@langchain/langgraph-ui` are versioned together via `fixed` (`.changeset/config.json:32-38`).
- Automatic commits are disabled with `"commit": false`, and no `linked` groups are defined (`.changeset/config.json:31`, `.changeset/config.json:39`).
- Release scope is controlled by `access: public`, `baseBranch: main`, `updateInternalDependencies: patch`, and an `ignore` list covering benchmarks, `langgraph`, and example packages (`.changeset/config.json:40-48`).

## 10. [[wiki/10-devcontainer|.devcontainer]]
**In one sentence:** The `.devcontainer` component defines a ready-made Node.js & TypeScript dev-container image plus VS Code customizations for this repo.
- The component consists of a single source file, `.devcontainer/devcontainer.json` (`.devcontainer/devcontainer.json:1`).
- It names the container `"Node.js & TypeScript"` via the `name` field (`.devcontainer/devcontainer.json:12`).
- It pins the container image to `mcr.microsoft.com/devcontainers/typescript-node:0-20` via the `image` field (`.devcontainer/devcontainer.json:14`).
- It installs the `ms-vscode.vscode-typescript-next` VS Code extension inside the container via `customizations.vscode.extensions` (`.devcontainer/devcontainer.json:15-21`).
- It leaves `features`, `forwardPorts`, `postCreateCommand`, and `remoteUser` as commented-out optional settings rather than active configuration (`.devcontainer/devcontainer.json:23-36`).
- It performs no build, install, or port-forwarding step of its own: the commented `postCreateCommand` example is `"yarn install"` and stays disabled (`.devcontainer/devcontainer.json:30`).

## 11. [[wiki/11-yarn|.yarn]]
**In one sentence:** The `.yarn` component vendors a single Yarn patch that customizes the installed TypeDoc 0.28.11 renderer so API docs collapse `index`, group deprecated symbols, strip `@langchain/` URL prefixes, and resolve entry points to TypeScript sources.
- The component consists of exactly one source file, `.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch` (120 lines) (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:6`).
- The patch rewrites package entry points to TypeScript sources by loading `langchain.config.js` with `createRequire` and mapping each entry to `resolve(lcRootDir, "src", lcEntryPoint + ".ts")` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:85-107`).
- The patch normalizes the `index` entry display name to `"."` / `"index"` so its URL can be collapsed to the root module (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:118-124`).
- The patch flattens the `index` entry into the root module by passing `false` instead of `createModuleReflections` when `entry.displayName === "index"` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:18-19`).
- The patch adds a separate `"Deprecated"` group for any reflection where `reflection.isDeprecated()` is true (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:31-34`).
- The patch strips the `@langchain/` scope prefix from generated URLs in `KindRouter` and drops a dummy `_langchain`/`@langchain` leading path segment in `StructureRouter` (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:46-47`, `.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:55-56`).
- The patch restricts sidebar navigation grouping to an explicit `includeGroups` allowlist and inlines all other groups' children directly (`.yarn/patches/typedoc-npm-0.28.11-18b71eb2e0.patch:70-73`).

## The system in five moves
1. LangGraph.js frames itself as low-level orchestration for controllable, stateful, long-running agents, complementing LangChain components with durable execution, human-in-the-loop, and memory.
2. The `libs/` runtime implements that promise — StateGraph/Pregel channels plus checkpoint/store persistence and database backends, prebuilt ReAct/supervisor/swarm agents, and the SDK/API/CLI serving layer.
3. Runnable demos in `examples/` and notebook-driven guides in `docs/` show the patterns in action — persistence, streaming, subgraphs, interrupts — and publish them as tutorials, concepts, and API references.
4. `internal/` benches and Docker export-matrix harnesses plus `scripts/` notebook-runner and dep-sync checks verify the runtime stays fast and importable across module systems and runtimes.
5. Repo-wide automation carries it to release — root pnpm/turbo/TypeScript/lint config, `.github/` CI/test/release pipelines with Dependabot guards, `.changeset/` versioning, `.devcontainer/` dev image, and the `.yarn/` TypeDoc patch for docs rendering.
