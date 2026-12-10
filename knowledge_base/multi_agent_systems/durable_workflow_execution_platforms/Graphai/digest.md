> [[index|Wiki]] | [[summary|Summary]]
# receptron/graphai — Digest
## 1. [[wiki/01-overview|Overview]]

**In one sentence:** GraphAI is an asynchronous data flow execution engine for building agentic applications as declarative agent-workflow graphs in YAML or JSON.

- GraphAI is an asynchronous data flow execution engine for building agentic applications by describing agent workflows as declarative data flow graphs in YAML or JSON (`README.md:18`).
- The repo points developers to a tutorial, a developer samples document, and an end-user samples repo for applications (`README.md:23-25`).
- The stated use case is Mulmocast, a CLI tool that generates podcast and video content from MulmoScript files by automating audio, image, and video creation (`README.md:30-31`).
- Mulmocast grounds GraphAI usage in a GraphAI agent directory, GraphData sources, three `tools/` scripts, and four `actions/` scripts (`README.md:32-42`).
- Distribution is via the `graphai` npm package, the `graphai` and `receptron` npm orgs, plus a web demo repo and the Grapys GUI tool repo (`README.md:46-47`, `README.md:51-52`, `README.md:56-57`, `README.md:61-62`, `README.md:66-67`).
- The repo is laid out as 11 macro components from `.github/` through `top-level-files/` (`01-overview.md:69-82`).

## 2. [[wiki/02-packages|Packages]]

**In one sentence:** `packages/` holds the GraphAI runtime itself — the `graphai` async dataflow engine plus its agent bundles, filter bundle, doc generator, CLI, lite client, samples, and test utilities.

- `packages/graphai` (version `2.0.18`) is the asynchronous dataflow execution engine: the `GraphAI` class validates graph data, builds `StaticNode`/`ComputedNode` objects, and schedules work through a `TaskManager` (`packages/graphai/package.json:2-4`, `packages/graphai/src/graphai.ts:158-161`).
- The engine defaults to `defaultConcurrency = 8` and `graphDataLatestVersion = 0.5`, warns on a missing version number, and validates before constructing the `TaskManager` so users see a `ValidationError` instead of an internal guard message (`packages/graphai/src/graphai.ts:29-30`, `packages/graphai/src/graphai.ts:146-161`).
- `GraphAI.run(all)` seeds static-node results, rejects valueless static nodes, pushes ready nodes into the queue, and resolves with `results(all)` or rejects with the first node error (`packages/graphai/src/graphai.ts:269-304`).
- Node readiness, data references (`:nodeId.prop`), and result plumbing are resolved through `DataSource` parsing (`parseNodeName`), `inputs2dataSources`, `resultsOf`/`resultOf`, and the `propFunctions` chain for `length()`, `toJSON()`, `jsonParse()`, `add()`, and similar suffix calls (`packages/graphai/src/utils/utils.ts:10`, `packages/graphai/src/utils/nodeUtils.ts:5`, `packages/graphai/src/utils/result.ts:49-86`, `packages/graphai/src/utils/prop_function.ts:157`).
- `TaskManager` enforces a global concurrency limit plus optional per-label limits, dispatches queued tasks by descending priority with head-of-line skip, and grants nested graphs a per-parent bypass slot to avoid label deadlocks (`packages/graphai/src/task_manager.ts:46-161`).
- `validateGraphData` runs the node, graph-data, per-node, agent, and relation validators in sequence, and `relationValidator` additionally rejects unknown references, bad `update` targets, graphs with no initial runnable node, and cyclic graphs (`packages/graphai/src/validator.ts:12-32`, `packages/graphai/src/validators/relation_validator.ts:6`).
- The surrounding bundles are thin compositions: `@graphai/agents` re-exports six agent libraries, `@graphai/agent_filters` re-exports nine filter utilities, `@receptron/agentdoc` generates READMEs and per-agent docs, `@receptron/graphai_cli` runs graph files from the shell, `@receptron/graphai_lite` offers a minimal promise-based `Conductor`, and `@receptron/test_utils` provides YAML/JSON graph test runners (`packages/agents/src/index.ts:1-8`, `packages/agent_filters/src/index.ts:9-19`, `packages/agentdoc/src/agentdoc.ts:123`, `packages/cli/src/args.ts:4-6`, `packages/lite/src/index.ts:1-31`, `packages/test_utils/src/test_runner.ts:17-45`).

## 3. [[wiki/03-agents|Agents]]

**In one sentence:** The `agents/` tree is GraphAI's built-in agent library — dependency-free vanilla agents plus data, input, service, sleeper, LLM-bundling, and Node-only packages that implement the actual node functions graphs execute.

- `agents/` holds the core agent library, split into `vanilla_agents` (no outside npm deps) and an `llm_agent` meta-package whose implementation lives elsewhere (agents/README.md:9-23).
- `@graphai/agent_utils` standardises shared `namedInputs`/result shapes (`GraphAIArray`, `GraphAIText`, `GraphAIMessage`, `GraphAIOnError`, `GraphAIFlatResponse`) and validators (`isNamedInputs`, `arrayValidate`, `isNull`) (agents/agent_utils/src/type.ts:437-523, agents/agent_utils/src/index.ts:382-434).
- `data_agents` merges objects with `deepmerge` over `namedInputs.array`, returning the raw object when `params.flatResponse` is true and `{ data }` otherwise (agents/data_agents/src/data_object_merge_template_agent.ts:1070-1091).
- `input_agents` prompts a human via `@inquirer/input` with `params.message`/`required`/`role` and returns `{ text, message: { role, content } }` (agents/input_agents/src/text_input_agent.ts:1478-1504).
- `llm_agents` is a re-export bundle over per-provider packages (`anthropic`, `gemini`, `groq`, `openai`, `openai_fetch`, `replicate`) with a Stream/Tools/Web/History capability matrix in its README (agents/llm_agents/src/index.ts:1841-1853, agents/llm_agents/README.md:1586-1607).
- `service_agents` covers the network edge: `fetchAgent` (`url`, `method`, `queryParams`, `headers`, `body` + `supressError`/`debug`/`type`) and `wikipediaAgent` (`query` + `lang`/`summary`) (agents/service_agents/src/fetch_agent.ts:2584-2676, agents/service_agents/src/wikipedia_agent.ts:2791-2818).
- `vanilla_agents` (pure JS, no external npm modules) plus `sleeper_agents` and `vanilla_node_agents` supply data/string/array/graph/matrix utilities, timing/debug merge agents (`duration`, `value`, `fail`), and Node-only file agents (`baseDir`, `outputType`) (agents/vanilla_agents/src/index.ts:13925-13946, agents/sleeper_agents/src/sleep_and_merge_agent.ts:3302-3314, agents/vanilla_node_agents/src/node_file_agents/file_read_agent.ts:18266-18312).

## 4. [[wiki/04-llm-agents|llm_agents]]

**In one sentence:** `llm_agents/` provides one uniform GraphAI agent interface per LLM provider (OpenAI, Anthropic, Gemini, Groq, Replicate, fetch-based OpenAI, plus tool-loop, token-budget and legacy SlashGPT helpers) that resolves `config`/`params`/`inputs`, builds provider requests, normalizes every response to a shared `{ text, tool, tool_calls, message, messages }` shape, and streams tokens only via Agent Filters.

- Every LLM agent resolves settings from three layers with precedence `inputs` > `params` > `config`, while transport/credential keys (`apiKey`, `baseURL`, `apiVersion`, `stream`, `dataStream`, `forWeb`) are read from `config`/`params` only and never from `inputs` (llm_agents/README.md:08-llm-agents.md:31-56).
- All agents accept OpenAI-format tool data on input and convert internally to the target provider's format, but always return tool results in the GraphAI canonical `{ id, name, arguments }[]` shape with parsed object `arguments`, never OpenAI's string-arguments shape (llm_agents/README.md:08-llm-agents.md:119-186).
- Streaming never happens inside the agent alone: agents emit `response.created` / `response.in_progress` / `response.completed` events through `filterParams.streamTokenCallback`, consumed by `streamAgentFilterGenerator` filters (llm_agents/README.md:08-llm-agents.md:28-29,93-116).
- Shared prompt/message plumbing (`flatString`, `getMergeValue`, `getMessages`) and timing metadata (`initLLMMetaData`, `llmMetaDataFirstTokenTime`, `llmMetaDataEndTime`, `convertMeta`) live in `@graphai/llm_utils` and are used by every provider agent (llm_agents/llm_utils/src/index.ts:08-llm-agents.md:4595-4653).
- `openAIAgent` (default model `gpt-4o`) also handles Azure endpoints (`*.openai.azure.com` → `AzureOpenAI`, default apiVersion `2025-04-01-preview`), local Ollama via `baseURL`, `images[]` vision input, and reasoning-model handling that sets `temperature` only for `gpt-4*` models (llm_agents/openai_agent/src/openai_agent.ts:08-llm-agents.md:5809-5840).
- `anthropicAgent` (default `claude-sonnet-4-5`, `temperature ?? 0.7`, `max_tokens ?? 8192`) maps OpenAI tool schemas to `input_schema`, converts replies back via `convOpenAIToolsToAnthropicToolMessage` / `anthoropicTool2OpenAITool`, and emulates `response_format` JSON by appending a schema instruction to the system prompt (llm_agents/anthropic_agent/src/anthropic_agent.ts:08-llm-agents.md:763-836).
- `geminiAgent` (default `gemini-2.5-flash`) rewrites `assistant`→`model` roles and `system` messages to `user` parts, maps `tool_choice` (`auto`/`any`/`none`/`validated`) to `FunctionCallingConfigMode`, and maps `response_format.type` `schema`/`json_schema` to `responseMimeType`/`responseSchema`/`responseJsonSchema` (llm_agents/gemini_agent/src/gemini_agent.ts:08-llm-agents.md:2788-2850).
- `toolsAgent` / `toolsSequentialAgent` are not LLM callers but `nestedAgentGenerator` loops that call a named `llmAgent`, dispatch each `tool_calls[]` entry to the `<agent>--<func>` agent, append `role: tool` messages, re-query the LLM, and merge results keyed by tool name (llm_agents/tools_agent/src/tools_agent.ts:08-llm-agents.md:11264-11416).

## 5. [[wiki/05-agent-filters|agent_filters]]

**In one sentence:** `agent_filters/` is the set of `AgentFilterFunction(context, next)` middleware packages that wrap every agent call to add caching, server offload, input validation, streaming callbacks, and step-by-step debugging.

- The whole component is middleware with signature `(context, next) => Promise<ResultData>`: each filter either returns early or calls `next(context)` to run the next filter/agent, as shown by the chain runner in `agent_filters/utils/src/runner.ts:1100` (`agentFilterRunnerBuilder` at `agent_filters/utils/src/runner.ts:2100`).
- `cache_agent_filter` transparently memoizes `pureAgent` (or unset `cacheType`) nodes via injected `getCache`/`setCache` plus an optional `getCacheKey`, and for `impureAgent` nodes it only injects a `filterParams.cache` helper and lets the agent do its own caching (`agent_filters/cache_agent_filter/src/cache.ts:254`).
- `http_client_agent_filter` bypasses local execution whenever `filterParams.server` is set, POSTing `{ params, debugInfo, filterParams, namedInputs, inputs }` to `[baseUrl, agentId]` (or a per-agent `serverAgentUrlDictionary[agentId]` override) and otherwise delegating to `next(context)` (`agent_filters/http_client_agent_filter/src/http_client.ts:791`).
- `namedinput_validator_agent_filter` validates `namedInputs` against the agent's `inputSchema` with Ajv before execution, throwing `` `${nodeId}(${agentId ?? "func"}) schema not matched` `` and skipping schemas whose `type === "array"` (`agent_filters/namedinput_validator_agent_filter/src/namedinput_validator.ts:1029`).
- `stream_agent_filter` does not execute anything itself: its `streamAgentFilterGenerator(callback)` installs `context.filterParams.streamTokenCallback` only on `isResult` nodes while `state === NodeState.Executing`, so streaming agents can push tokens to server/client/console sinks (`agent_filters/stream_agent_filter/src/stream.ts:1847`).
- `step_runner_agent_filter` runs the agent first and then pauses via a caller-supplied `StepRunnerAwaitFunction(context, result)`; the bundled `consoleStepRunner` logs `{ nodeId, agentId, params, namedInputs, result, state, retry }` and waits on `@inquirer/input` (`agent_filters/step_runner_agent_filter/src/step_runner_generator.ts:1415`, `agent_filters/step_runner_agent_filter/src/console_step_runner.ts:1389`).
- The streaming HTTP path uses a `___END___`-delimited SSE protocol: `streamingRequest` forwards each token to `filterParams.streamTokenCallback` until `___END___` appears, then `JSON.parse`s the payload after the marker (`agent_filters/http_client_agent_filter/src/http_client.ts:760`).

## 6. [[wiki/06-docs|Docs]]

**In one sentence:** The `docs/` component is the GraphAI VitePress website — site config, theme, guides/tutorials, generated agent catalog, Typedoc API reference, and runnable YAML examples.

- `docs/` holds 186 source files spanning VitePress config/theme, guides, `agentDocs/`, `apiDoc/` + `apiDocMd/`, examples, and localized `ja/` pages (docs: chunk header).
- `docs/.vitepress/config.mts` defines the site as `title: "GraphAI - Declarative AI Workflow Engine"` served from `HOST_NAME = "https://graphai.info"`, with `lastUpdated: true`, `ignoreDeadLinks: true`, and `srcExclude` for redirect stubs and templates (docs/.vitepress/config.mts:4, docs/.vitepress/config.mts:10-14, docs/.vitepress/config.mts:38-53).
- `docs/.vitepress/helpers/generateSidebar.ts` builds the Agents/API sidebars by scanning `agentDocs`/`apiDocMd` directories with `generateSidebar(dirRelativePath, sidebarTitle)`, grouping subdirectories into collapsed categories plus an `Others` bucket for root files (docs/.vitepress/helpers/generateSidebar.ts:5, docs/.vitepress/helpers/generateSidebar.ts:10, docs/.vitepress/helpers/generateSidebar.ts:118-122).
- The theme in `docs/.vitepress/theme/index.mts` extends `DefaultTheme`, injects `HeroImage` into the `home-hero-image` slot, and registers the `CommunityArticles` component, whose loader fetches `zenn.dev/topics/graphai`, drops `EXCLUDE_ARTICLES`, and sorts by `publishedAt` (docs/.vitepress/theme/index.mts:6-13, docs/.vitepress/theme/components/CommunityArticles/article.data.mts:3-5, docs/.vitepress/theme/components/CommunityArticles/article.data.mts:52-68).
- `docs/guide/` carries the real content (`tutorial.md`, `inputs.md`, `Async.md`, `Streaming.md`, `Paper.md`) while root `Async.md`, `Streaming.md`, `Paper.md`, `inputs.md`, and `Tutorial.md` are 2-line redirect stubs, and `docs/NamedInputs.md` documents the array-inputs to named-inputs migration (docs/Async.md:1, docs/guide/Async.md:1, docs/NamedInputs.md:1-13).
- `docs/agentDocs/README.md` indexes every agent by category and each `docs/agentDocs/*/*.md` page repeats the same generated shape: `Package`, `Source`, `Description`, `Schema` (`inputs`/`output`), `Samples`, `Author`, `Repository`, `License` (docs/agentDocs/README.md:1-10, docs/agentDocs/array/arrayFlatAgent.md:1-30).
- `docs/package.json` names the site `@graphai/website` with scripts `dev: vitepress dev`, `build: vitepress build`, `preview: vitepress preview`, `deploy: yarn build && firebase deploy --only hosting`, deployed via `docs/firebase.json` (`public: ./.vitepress/dist`) under the `graphai-web` project in `docs/.firebaserc` (docs/package.json:15-19, docs/firebase.json:3, docs/.firebaserc:3).

## 7. [[wiki/07-config|Config]]

**In one sentence:** The `config/` component provides the shared ESLint and TypeScript base configurations inherited by every package in the monorepo.

- The component consists of exactly 2 source files: `config/eslint.config.base.mjs` and `config/tsconfig.base.json` (config: chunk header).
- `config/eslint.config.base.mjs` composes `eslint.configs.recommended` with `...tseslint.configs.recommended` and appends `eslintConfigPrettier` last (config/eslint.config.base.mjs:14-16, config/eslint.config.base.mjs:43).
- The ESLint base sets `ecmaVersion: "latest"` with `sourceType: "module"` and merges `globals.es2021` plus `globals.node` into `languageOptions.globals` (config/eslint.config.base.mjs:18-25).
- The ESLint base enforces `indent: ["error", 2]`, `quotes: ["error", "double"]`, `semi: ["error", "always"]`, and `linebreak-style: ["error", "unix"]` (config/eslint.config.base.mjs:27, config/eslint.config.base.mjs:38-40).
- The ESLint base disables `@typescript-eslint/no-unused-expressions` and `@typescript-eslint/no-explicit-any`, while promoting `@typescript-eslint/no-unused-vars` to error with `argsIgnorePattern`, `varsIgnorePattern`, and `caughtErrorsIgnorePattern` all set to `"^__"` (config/eslint.config.base.mjs:28-37).
- `config/tsconfig.base.json` sets `target: "es2022"`, `module: "commonjs"`, `strict: true`, `skipLibCheck: true`, and `types: ["node"]` (config/tsconfig.base.json:63, config/tsconfig.base.json:77, config/tsconfig.base.json:131, config/tsconfig.base.json:153).
- `config/tsconfig.base.json` enables `declaration: true` with `outDir: "./lib"`, plus `esModuleInterop: true` and `forceConsistentCasingInFileNames: true`, and scopes compilation with `include: ["src"]` (config/tsconfig.base.json:98, config/tsconfig.base.json:104, config/tsconfig.base.json:126, config/tsconfig.base.json:128, config/tsconfig.base.json:155).

## 8. [[wiki/08-src|Src]]

**In one sentence:** The `src/` directory holds two monorepo doc-generation scripts — one that expands `${...}` template includes into finished markdown docs and one that generates agent docs for all packages.

- `src/` contains exactly 2 source files, `src/markdown.ts` and `src/monoRepoAgentDocs.ts`, both doc-generation tooling rather than runtime code (src/markdown.ts:1, src/monoRepoAgentDocs.ts:1).
- `src/markdown.ts` imports only `writeFileSync, readFileSync, existsSync` from `fs` for file template expansion (src/markdown.ts:1).
- `readYaml(filename: string)` resolves `__dirname + "/simple/" + filename` and parses it with `parse(yamlStr)` (src/markdown.ts:3–7).
- `rewrite(fromFile: string, toFile: string)` reads a template at `__dirname + "/../" + fromFile`, extracts every `${...}` tag with regex `/\${([^}]+)}/g`, and deduplicates tags via `Set` (src/markdown.ts:13–19).
- `rewrite` loads each referenced tag path with `existsSync`/`readFileSync` into a `files` map and substitutes them with `replaceAll("${" + tag + "}", files[tag])` before `writeFileSync` to `__dirname + "/../" + toFile` (src/markdown.ts:21–32).
- `src/markdown.ts` executes three fixed rewrites at load time: `docs/Tutorial.template.md` → `docs/guide/Tutorial.md`, `docs/Tutorial.ja.template.md` → `docs/ja/guide/Tutorial.md`, and `packages/graphai/README.template.md` → `packages/graphai/README.md` (src/markdown.ts:35–37).
- `src/monoRepoAgentDocs.ts` aggregates `* as packages` from `@graphai/agents` plus `fileReadAgent` from `@graphai/vanilla_node_agents` and calls `generateMonoDoc(base_path, { ...packages, fileReadAgent })` with `base_path` set to `__dirname + "/../docs/agentDocs/"` (src/monoRepoAgentDocs.ts:1–7).

## 9. [[wiki/09-plans|Plans]]

**In one sentence:** The `plans/` component holds implementation planning notes that specify publish-flow standardization, per-label concurrency, docs 404 fixes, and LLM-agent input-schema fixes before code changes.

- Standardizes the publish flow so `npm publish` / `yarn npm publish` rebuilds `lib/` via `"prepack": "yarn build"` and scoped packages publish public via `"publishConfig": {"access": "public"}` without `--access public` (plans/chore-prepack-publishconfig.md:37-46).
- Applies that publish change to all 33 workspace packages under `packages/*`, `agents/*`, `agent_filters/*`, and `llm_agents/*` while keeping the `lib/` output path and leaving `main`, `types`, `files`, and `directories` untouched (plans/chore-prepack-publishconfig.md:28-48).
- Extends `TaskManager` with per-label concurrency limits (`global` plus `labels` map) using head-of-line skip dequeue that runs the first queued task satisfying both global and label capacity, while keeping existing `concurrency: number` and label-less nodes backward compatible (plans/feat-concurrency-per-label.md:85-89).
- Fixes 404s on generated `apiDocMd/README.html` and `agentDocs/README.html` by narrowing `docs/.vitepress/config.mts:46` `srcExclude` from `"**/README.md"` to only `"./README.md"` and `"./examples/tutorial/README.md"` (plans/fix-docs-readme-404.md:199-215).
- Resolves LLM-agent `inputs` schema versus implementation mismatch where `model` and `apiKey` declared in `inputs` were ignored because connection settings were read only from `{ ...params, ...(config || {}) }`, by redefining `config` / `params` / `inputs` precedence as `inputs` > `params` > `config` (plans/fix-llm-agent-inputs-schema.md:247-294).
- Documents explicit non-goals and follow-ups instead of implementing them, e.g. no `dist/` migration (plans/chore-prepack-publishconfig.md:50-54), no nav or `globals.html` rewrite (plans/fix-docs-readme-404.md:232-235), and deferred aging / weight / RPM tickets #1311–#1313 (plans/feat-concurrency-per-label.md:177-181).
- Validates each plan with `yarn format`, `yarn eslint`, `yarn build`, plus targeted checks such as `yarn test` for `packages/graphai`, VitePress dist HTML existence checks, and `tests/test_model_resolution.ts` fetch-mock model-resolution tests (plans/feat-concurrency-per-label.md:170-175).

## 10. [[wiki/10-top-level-files|top-level-files]]

**In one sentence:** Root-level ignore rules, formatter config, and entry docs define what stays out of version control, how code is formatted, what the `GraphAI` class API does, and how to set up, test, and contribute to the repo.

- `.gitignore` excludes editor, log, dependency, env, and IDE artifacts including `node_modules`, `.env`, `.DS_Store`, `*.log`, and `.idea` (`.gitignore:6-10`).
- `.gitignore` excludes test/sample log outputs at `/tests/logs`, `/packages/graphai/tests/logs`, and `/packages/samples/src/logs` (`.gitignore:3-5`).
- `.prettierrc` sets a single formatter rule `"printWidth": 160` (`.prettierrc:2-4`).
- `APIDocument.md` documents the `GraphAI` class constructor `constructor(data: GraphData, callbackDictionary: AgentFunctionInfoDictionary)` with `data` and `callbackDictionary` parameters (`APIDocument.md:3-8`).
- `APIDocument.md` documents async execution via `run(): Promise<ResultDataDictionary<ResultData>>`, result/error accessors `results()` and `errors()`, plus `transactionLogs()` and `injectValue(nodeId: string, result: ResultData)` (`APIDocument.md:9-32`).
- `Collaboration.md` prescribes the setup chain Git + Node.js (>=20.x) + Yarn, `git clone git@github.com:receptron/graphai.git`, `yarn install`, `.env` with `OPENAI_API_KEY` (and `ANTHROPIC_API_KEY` for Claude), `yarn run build`, `yarn run test`, and the sample entry `cd packages/samples/` + `yarn run sample ./src/tools/home.ts` (`Collaboration.md:3-36`).
- `Collaboration.md` states contribution rules — run `yarn run format`, exclude `/lib` build files, base PRs on `main`, keep PRs small/focused with clear descriptions, follow ESLint/Prettier with no `any`, prefer `const` over `let`, minimize casting, no `--force` (use `merge`), and per-package vs root `package.json` dependency placement — alongside three core principles and pointers to external agent/tool/demo/GUI/template/IDE repos (`Collaboration.md:38-99`).

## 11. [[wiki/11-github|.github]]

**In one sentence:** The `.github` component automates build, documentation regeneration, and cross-platform testing of the GraphAI monorepo via two GitHub Actions workflows.

- The `Update Build` workflow triggers only on `push` to the `main` branch (`.github/workflows/build.yml:11-14`).
- The `Update Build` workflow requests `contents: write` permission so it can push regenerated files back to `main` (`.github/workflows/build.yml:16-17`).
- The `Update Build` job runs on `ubuntu-latest` with a Node.js `22.x` matrix and only executes when `github.repository_owner == 'receptron'` (`.github/workflows/build.yml:20-25`).
- Its steps reinstall, rebuild, reformat, and regenerate docs with `yarn install`, `yarn run build`, `yarn run format`, `yarn run doc`, `yarn run markdown`, and `yarn run monoRepoAgentDoc` (`.github/workflows/build.yml:33-38`).
- It stages and conditionally commits regenerated `packages/*/lib/*`, `docs/agentDocs/*`, `docs/apiDoc/*`, and package/agent `README.md` files, pushing only when the staged diff is non-empty (`.github/workflows/build.yml:39-50`).
- It performs a second conditional commit of any remaining working-tree diff with message `format`, otherwise logging `No change format` (`.github/workflows/build.yml:51-58`).
- The `Node.js CI` workflow triggers on `pull_request` with read-only `contents: read` permission (`.github/workflows/node.js.yml:69-73`).
- The `Node.js CI` job tests a matrix of `os: [ubuntu-latest, macos-latest, windows-latest]` by `node-version: [24.x, 22.x]` with `fail-fast: false` and `bash` shell, then runs install, build, background test servers, `yarn run test`, `http_test`, and `eslint` (`.github/workflows/node.js.yml:78-102`).

## 12. [[wiki/12-memo|.memo]]

**In one sentence:** The `.memo` note records how static-node data flows from graph-data `value` into `node.value`/`node.result` at initialization and is refreshed from prior results via `update` during loops.

- Graph-data `value` is set into `node.value`, and when an `update` exists the prior result is used to refresh it at loop time (`.memo/static_node.md:11-12`).
- At GraphAI initialization the constructor calls `createNode` to store `value` on the node instance as a static node (`.memo/static_node.md:16-17`).
- `initializeGraphAI` also calls `createNode`, and the note marks this as the loop-time refresh path (`.memo/static_node.md:18`).
- `initializeStaticNodes` calls `injectValue` only when `node.value` is not `undefined`, which in practice changes status, sets `node.result`, logs, and processes the queue (`.memo/static_node.md:25`).
- `run` errors when `result` or `update` is `undefined`, where `result` is what `injectValue` keeps updated (`.memo/static_node.md:29`).
- At loop time `processLoopIfNecessary` calls `updateStaticNodes` to refresh the prior result from result plus `update` for the loop decision, then on `ok` re-runs `initializeGraphAI` (`createNodes`, `initializeStaticNodes`) followed by `updateStaticNodes` injecting from `node.update` with the prior result (`.memo/static_node.md:34-40`).
- Only the constructor copies data from `graphData` into `node.value`, so an `injectValue`-written `node.value` becomes the initial value used at loop time (`.memo/static_node.md:47-48`).

## The system in five moves

1. Declare agent workflows as dataflow graphs in YAML/JSON executed by the async `GraphAI` engine with validation, `TaskManager` scheduling, and `DataSource` plumbing.
2. Execute node functions from the built-in agent library spanning vanilla, data, input, service, sleeper, and Node-only file agents.
3. Call LLMs through one uniform per-provider interface that normalizes responses, resolves `inputs` > `params` > `config`, and streams only via filters, with tool loops fanning out to agents.
4. Wrap every agent call in filter middleware for caching, HTTP offload, schema validation, streaming callbacks, and step debugging, documented by generated agent catalogs, VitePress guides, and runnable examples.
5. Standardize the monorepo with shared configs, doc-generation scripts, pre-change plans, contribution rules, CI/build automation, and static-node loop semantics that carry values across iterations.
