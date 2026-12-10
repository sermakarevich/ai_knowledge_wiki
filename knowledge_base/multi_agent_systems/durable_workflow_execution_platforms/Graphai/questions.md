---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: receptron/graphai

### Q1. What is GraphAI in one sentence, and what is its documented end-to-end use case?

> [!tip]- Answer
> GraphAI is an asynchronous data flow execution engine for building agentic applications as declarative agent-workflow graphs in YAML or JSON. Its stated use case is Mulmocast, a CLI tool that generates podcast and video content from MulmoScript files by automating audio, image, and video creation. Mulmocast grounds this in a GraphAI agent directory, GraphData sources, three `tools/` scripts, and four `actions/` scripts. See [[wiki/01-overview|Overview]].

### Q2. What does `packages/graphai` do during construction and `run()`, and what are its defaults?

> [!tip]- Answer
> `packages/graphai` (version `2.0.18`) validates graph data, builds `StaticNode`/`ComputedNode` objects, and schedules work through a `TaskManager`. Construction validates before creating the `TaskManager` so users see a `ValidationError`, defaulting to `defaultConcurrency = 8` and `graphDataLatestVersion = 0.5`. `GraphAI.run(all)` seeds static-node results, rejects valueless static nodes, pushes ready nodes into the queue, and resolves with `results(all)` or rejects with the first node error. See [[wiki/02-packages|Packages]].

### Q3. How does `TaskManager` dispatch work, and what does `validateGraphData` reject?

> [!tip]- Answer
> `TaskManager` enforces a global concurrency limit plus optional per-label limits, dispatching queued tasks by descending priority with head-of-line skip and granting nested graphs a per-parent bypass slot to avoid label deadlocks. `validateGraphData` runs node, graph-data, per-node, agent, and relation validators in sequence. The relation validator additionally rejects unknown references, bad `update` targets, graphs with no initial runnable node, and cyclic graphs. See [[wiki/02-packages|Packages]].

### Q4. How is the `agents/` tree organized, and what do `data_agents` and `input_agents` do?

> [!tip]- Answer
> `agents/` holds the core agent library, split into dependency-free `vanilla_agents` and an `llm_agent` meta-package whose implementation lives elsewhere, plus `agent_utils`, `data`, `input`, `service`, `sleeper`, and Node-only packages. `data_agents` merges objects with `deepmerge` over `namedInputs.array`, returning the raw object when `params.flatResponse` is true and `{ data }` otherwise. `input_agents` prompts a human via `@inquirer/input` with `params.message`/`required`/`role` and returns `{ text, message: { role, content } }`. See [[wiki/03-agents|Agents]].

### Q5. What distinguishes `vanilla_agents`, `sleeper_agents`, `service_agents`, and `vanilla_node_agents`?

> [!tip]- Answer
> `vanilla_agents` are pure-JS agents with no external npm modules, covering data, string, array, graph, and matrix utilities such as `mapAgent` fan-out over nested graphs. `sleeper_agents` supply timing and retry debugging via `duration`, `value`, and `fail` params. `service_agents` cover the network edge with `fetchAgent` and `wikipediaAgent`. `vanilla_node_agents` are Node-only file agents requiring `baseDir` with `outputType` selection of raw, text, base64, or stream. See [[wiki/03-agents|Agents]].

### Q6. What is the shared contract of every LLM agent for settings, tools, and streaming?

> [!tip]- Answer
> Every LLM agent resolves settings with precedence `inputs` > `params` > `config`, while transport and credential keys (`apiKey`, `baseURL`, `apiVersion`, `stream`, `dataStream`, `forWeb`) are read from `config`/`params` only and never from `inputs`. All agents accept OpenAI-format tool data but always return the GraphAI canonical `{ id, name, arguments }[]` shape with parsed object arguments. Streaming never happens inside the agent alone: agents emit `response.created`/`in_progress`/`completed` events through `filterParams.streamTokenCallback` for stream-filter sinks. See [[wiki/04-llm-agents|llm_agents]].

### Q7. How do the OpenAI, Anthropic, and Gemini agents adapt provider specifics?

> [!tip]- Answer
> `openAIAgent` (default `gpt-4o`) routes `*.openai.azure.com` baseURLs to `AzureOpenAI` with default apiVersion `2025-04-01-preview`, supports local Ollama via `baseURL` and `images[]` vision input, and sets `temperature` only for `gpt-4*` models. `anthropicAgent` (default `claude-sonnet-4-5`) maps OpenAI tool schemas to `input_schema` and emulates `response_format` JSON by appending a schema instruction to the system prompt. `geminiAgent` (default `gemini-2.5-flash`) rewrites `assistant` to `model` roles and `system` messages to `user` parts, and maps `tool_choice` and `response_format` types to Gemini config modes. See [[wiki/04-llm-agents|llm_agents]].

### Q8. What is the agent-filter middleware signature, and what do the cache and HTTP filters do?

> [!tip]- Answer
> Every filter has signature `(context, next) => Promise<ResultData>`: each filter either returns early or calls `next(context)` to run the next filter or agent, composed by `agentFilterRunnerBuilder`. `cache_agent_filter` memoizes `pureAgent` (or unset `cacheType`) nodes via injected `getCache`/`setCache`, and for `impureAgent` nodes only injects a `filterParams.cache` helper for agent-managed caching. `http_client_agent_filter` bypasses local execution whenever `filterParams.server` is set, POSTing params, debug info, and inputs to `[baseUrl, agentId]` or a per-agent URL override. See [[wiki/05-agent-filters|agent_filters]].

### Q9. What do the validator, stream, and step-runner filters do?

> [!tip]- Answer
> `namedinput_validator_agent_filter` validates `namedInputs` against the agent's `inputSchema` with Ajv before execution, throwing a `<nodeId>(<agentId>) schema not matched` error and skipping `type === "array"` schemas. `stream_agent_filter` installs `filterParams.streamTokenCallback` only on `isResult` nodes while state is `Executing`, using a `___END___`-delimited SSE protocol over HTTP. `step_runner_agent_filter` runs the agent first and then pauses via a caller-supplied await function, with the bundled `consoleStepRunner` logging node context and waiting on `@inquirer/input`. See [[wiki/05-agent-filters|agent_filters]].

### Q10. What is the `docs/` VitePress site made of, and how are sidebars and agent pages generated?

> [!tip]- Answer
> `docs/` holds 186 source files spanning VitePress config and theme, guides, `agentDocs/`, `apiDoc/` plus `apiDocMd/`, examples, and localized `ja/` pages, titled `GraphAI - Declarative AI Workflow Engine` and served from `https://graphai.info`. `generateSidebar` builds the Agents and API sidebars by scanning `agentDocs`/`apiDocMd` directories, grouping subdirectories into collapsed categories plus an `Others` bucket. Each generated agent page repeats the shape `Package`, `Source`, `Description`, `Schema`, `Samples`, `Author`, `Repository`, `License`, and `guide/` holds canonical pages while root stubs redirect to them. See [[wiki/06-docs|Docs]].

### Q11. What exactly does the `config/` component enforce for ESLint and TypeScript?

> [!tip]- Answer
> The component consists of exactly two files: `config/eslint.config.base.mjs` and `config/tsconfig.base.json`. The ESLint base composes `eslint.configs.recommended` with `tseslint.configs.recommended` plus trailing `eslintConfigPrettier`, sets `ecmaVersion: "latest"` with `sourceType: "module"`, and enforces 2-space indent, double quotes, semicolons, and unix linebreaks. The TypeScript base sets `target: "es2022"`, `module: "commonjs"`, `strict: true`, `skipLibCheck: true`, `declaration: true` with `outDir: "./lib"`, and scopes compilation with `include: ["src"]`. See [[wiki/07-config|Config]].

### Q12. What do the two scripts in `src/` do?

> [!tip]- Answer
> `src/` contains exactly `src/markdown.ts` and `src/monoRepoAgentDocs.ts`, both doc-generation tooling rather than runtime code. `markdown.ts` extracts every `${...}` tag with regex `/\${([^}]+)}/g`, loads each referenced path into a map, substitutes them with `replaceAll`, and executes three fixed rewrites: tutorial templates to English and Japanese guides plus the `graphai` README. `monoRepoAgentDocs.ts` aggregates all `@graphai/agents` exports plus `fileReadAgent` and calls `generateMonoDoc` with output dir `__dirname + "/../docs/agentDocs/"`. See [[wiki/08-src|Src]].

### Q13. What do the `plans/` notes specify for publish flow, per-label concurrency, docs 404s, and LLM input schemas?

> [!tip]- Answer
> The publish plan standardizes `prepack: yarn build` plus public `publishConfig` across all 33 workspace packages while keeping the `lib/` output path. The concurrency plan extends `TaskManager` with `global` plus `labels` limits using head-of-line skip dequeue while keeping numeric concurrency and label-less nodes backward compatible. The docs plan fixes `apiDocMd`/`agentDocs` README 404s by narrowing `srcExclude` from `"**/README.md"` to two private paths. The LLM-inputs plan adopts `inputs` > `params` > `config` precedence so `model` from inputs is honored while credentials stay in `config`/`params` only. See [[wiki/09-plans|Plans]].

### Q14. What do the root `.gitignore`, `.prettierrc`, `APIDocument.md`, and `Collaboration.md` define?

> [!tip]- Answer
> `.gitignore` excludes editor, log, dependency, env, and IDE artifacts including `node_modules`, `.env`, `.DS_Store`, `*.log`, `.idea`, plus test and sample log outputs. `.prettierrc` sets a single rule `"printWidth": 160`. `APIDocument.md` documents the `GraphAI` constructor, async `run()`, `results()` and `errors()` accessors, `transactionLogs()`, and `injectValue(nodeId, result)`. `Collaboration.md` prescribes the Git plus Node.js 20-plus plus Yarn setup chain with `.env` keys, build and test commands, small `main`-based PRs, no `any`, `const` over `let`, and no `--force`. See [[wiki/10-top-level-files|top-level-files]].

### Q15. What do the two `.github` workflows trigger on and execute?

> [!tip]- Answer
> The `Update Build` workflow triggers only on `push` to `main` with `contents: write` permission, runs on `ubuntu-latest` with Node.js `22.x` only for `receptron` owner, and reinstalls, rebuilds, reformats, and regenerates docs before conditionally committing `lib/`, agent docs, API docs, and READMEs. The `Node.js CI` workflow triggers on `pull_request` with read-only contents, and tests a matrix of three OSes by Node `24.x`/`22.x` with install, build, background test servers, `yarn run test`, HTTP tests, and eslint. Both use `actions/checkout@v6` and `actions/setup-node@v6`. See [[wiki/11-github|.github]].

### Q16. How does static-node data flow at initialization and loop time according to `.memo`?

> [!tip]- Answer
> Graph-data `value` is set into `node.value` at construction via `createNode`, and `initializeStaticNodes` calls `injectValue` only when `node.value` is not `undefined`, which sets `node.result`, changes status, logs, and processes the queue. `run` errors when `result` or `update` is `undefined`, while `undefined` values pass validation. At loop time `processLoopIfNecessary` calls `updateStaticNodes` to refresh the prior result via `update`, then on `ok` re-runs `initializeGraphAI` followed by `updateStaticNodes` injecting from `node.update`, so only the constructor copies from graph data and an injected value becomes the loop-time initial value. See [[wiki/12-memo|.memo]].

### Q17. Evaluation: A team building multi-provider LLM workflows with rate limits and server offload asks whether to adopt GraphAI — what do you recommend and why?

> [!tip]- Answer
> Recommend a pilot for declarative multi-provider graphs with per-label concurrency and filter-based caching, streaming, and HTTP offload, since those are GraphAI's differentiators over ad-hoc `await` chains. Condition it on testing provider quirks (uneven streaming and tool support, Gemini and Anthropic mappings), the credentials-from-`inputs` restriction, and static-node `undefined` failing only at `run` time. Staff the pilot around YAML graph authoring, custom agents and filters, and the VitePress plus generated agent docs for onboarding. See [[wiki/04-llm-agents|llm_agents]].
