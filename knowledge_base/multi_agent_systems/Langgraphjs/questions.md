---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: langchain-ai/langgraphjs

### Q1. What is LangGraph.js, how is it positioned relative to LangChain, and how do you install it?

> [!tip]- Answer
> LangGraph.js is a low-level orchestration framework for building controllable, stateful, long-running agents and workflows. It complements LangChain's integrations and composable components with agent orchestration: durable execution that resumes after failures, human-in-the-loop state inspection, short- and long-term memory, and LangSmith tracing. The install entry point is `npm install @langchain/langgraph @langchain/core`. See [[wiki/01-overview|Overview]].

### Q2. What is the `BaseCheckpointSaver` persistence contract and how does `MemorySaver` implement it?

> [!tip]- Answer
> `BaseCheckpointSaver` is the abstract persistence contract with `getTuple`, `list`, `put`, `putWrites`, and `deleteThread`, plus a concrete `getDeltaChannelHistory` that walks the ancestor chain to reconstruct `DeltaChannel` history. `MemorySaver` is its in-memory implementation whose `storage` and `writes` use null-prototype objects. It guards keys with `assertSafeStorageKey`, rejecting `__proto__`, `constructor`, and `prototype` keys against prototype pollution. See [[wiki/02-libs|Libs]].

### Q3. What makes up the runtime core in `libs/langgraph-core`, and how are prebuilt and multi-agent composition layered on it?

> [!tip]- Answer
> The runtime core is channels (`BaseChannel`, `DeltaChannel`), `StateGraph`, and the Pregel executor with stream modes and durability, with long-term memory in `BaseStore` (`batch`/`get`/`put`/`delete`/`search`) serialized through `SerializerProtocol`. Prebuilt agents layer on `createReactAgent`, `ToolNode`, and `toolsCondition`, while multi-agent composition uses `createSupervisor` and `createSwarm` over a `SwarmState` carrying `activeAgent` wired with handoff tools. Serving comes from the `Client` SDK (`assistants`, `threads`, `runs`, `crons`, `store`), `langgraph-api`, and `langgraph-cli`. See [[wiki/02-libs|Libs]].

### Q4. How does the `docs/` system build and publish the LangGraph.js documentation site?

> [!tip]- Answer
> `docs/Makefile` orchestrates the build with `build-docs`, `serve-docs`, `serve-clean-docs`, `generate-prebuilt-page`, and `llms-text` targets, copying notebooks from `examples/` via `copy_notebooks.py` with manual overrides and hide-lists. `notebook_hooks.py` keeps a large `REDIRECT_MAP` sending legacy `cloud/`, `how-tos/`, and `tutorials/` pages to `docs.langchain.com` URLs. Publishing uses `mkdocs.yml` with the Material theme and TypeDoc API-reference plugins, while `third_party/` scripts auto-generate the Community Agents page from `packages.yml` plus live npm download stats. See [[wiki/03-docs|docs]].

### Q5. What `createReactAgent` patterns do the agent guides document for prompts, context, and deployment?

> [!tip]- Answer
> The guides instantiate `createReactAgent({ llm, tools, prompt, checkpointer, responseFormat, stateSchema })`, with static-string versus dynamic-function prompts and `MemorySaver` plus `thread_id` for memory. Context comes in three types — per-run config, mutable state, and cross-conversation store — with state writes returned as `Command` updates and human-in-the-loop pauses via `interrupt` resumed with `Command({ resume })`. Deployment scaffolds with `create-langgraph`, serves locally at `http://localhost:2024` via `langgraph-cli dev`, and evaluates trajectories against LangSmith datasets. See [[wiki/03-docs|docs]].

### Q6. How do the starter notebooks build a tool-calling agent executor from scratch?

> [!tip]- Answer
> The starters define state with `Annotation.Root` and a message reducer, wrap tools in a `ToolNode`, and bind them to the model with `ChatAnthropic.bindTools(tools)`. A `shouldContinue` router cycles `callModel` and `executeTools` nodes in a `StateGraph` until no tool call remains. The `how-tos/` set extends this into the largest notebook group, covering persistence, streaming, subgraphs, human-in-the-loop, and multi-agent patterns. See [[wiki/04-examples|Examples]].

### Q7. What do the streaming, SQL-agent, and UI examples demonstrate?

> [!tip]- Answer
> The `streaming/` harnesses show in-process `graph.streamEvents(..., { version: "v3" })` and remote `ThreadStream`/`subscribe` pairs with `messages`, `subgraphs`, `values`, and `extensions` projections plus interrupt/resume via `Command({ resume })`. `sql-agent/sql_agent.ts` builds a ReAct-style SQL agent with `sql_db_list_tables`/`schema`/`query` tools and human-in-the-loop review over Chinook.db. UI examples serve local graphs through `langgraph.json` and render them with `useStream`, AI Elements, or assistant-ui bridges, including a multimodal storyteller-to-parallel-workers graph. See [[wiki/04-examples|Examples]].

### Q8. What does `internal/` verify and how?

> [!tip]- Answer
> `internal/bench` is a private vitest benchmark package with `bench`, `bench:memory`, and `bench:throughput` scripts measuring linear `createSequential` chains, `FakeToolCallingChatModel`-backed react agents, first-event latency, and heap deltas across steps, delays, and multi-turn runs. `internal/environment_tests` runs seven Docker services (esbuild, ESM, tsc, CJS, Cloudflare, Vercel, Vite) behind a `success` gate, each exercising the same `StateGraph` plus `createReactAgent` smoke surface across module systems and runtimes. See [[wiki/05-internal|internal]].

### Q9. How is the repo root configured as a pnpm/turbo monorepo?

> [!tip]- Answer
> `pnpm-workspace.yaml` declares `docs`, `examples/*`, `libs/*`, and `internal/*` members with a `lockfileVersion: '9.0'` pin and dependency overrides, while `turbo.json` chains `build` on `^build` and all test tasks on `build:internal`. `tsconfig.json` extends the shared base config with `ES2021`, `NodeNext` module resolution, and strict mode over `libs/*/src`. Formatting, linting, and supply-chain scanning come from `.oxfmtrc.jsonc`, `.oxlintrc.jsonc`, and `socket.yml`, with secrets and build outputs excluded by `.gitignore`. See [[wiki/06-top-level-files|Top Level Files]].

### Q10. What do the two `scripts/` maintenance tools do?

> [!tip]- Answer
> `scripts/run_notebook.py` runs an extract-compile-run pipeline: it extracts TypeScript from notebooks or fenced blocks, compiles with `tsc`, and executes the output with `node`, rewriting `process.env` assignments unless `--keep-env` is passed. `scripts/validate_deps_sync.ts` compares `deno.json` imports against `examples/package.json` devDependencies, throwing on invalid semver, missing entries, or npm versions older than Deno's while skipping `latest`. See [[wiki/07-scripts|scripts]].

### Q11. How do `.github/` automation and CI keep the repo releasable?

> [!tip]- Answer
> Structured intake comes from `bug-report.yml` (labeled `02 Bug Report`), a blank-issue ban routing docs and support elsewhere, and a maintainer-only privileged path, all built on a shared `setup-and-build` action pinned to Node 22. `ci.yml` runs `lint`, `format`, and `build` in parallel before unit, browser-SDK, and Docker export-matrix tests, while `dependabot.yml` schedules monthly grouped updates. Guarded Dependabot PRs auto-merge only after semver, group, sensitive-package, and file-count checks, with releases published via changesets. See [[wiki/08-github|.github]].

### Q12. How does `.changeset/` control versioning and publishing?

> [!tip]- Answer
> The folder is generated by `@changesets/cli` and uses the `@changesets/changelog-github` generator pointed at `langchain-ai/langgraphjs` with `oxfmt` output formatting. `@langchain/langgraph-api`, `-cli`, and `-ui` are versioned together via `fixed`, with no `linked` groups and automatic commits disabled. Public access, `main` base branch, `patch` internal-dependency updates, and an `ignore` list for benchmarks, the `langgraph` shim, and example packages set the release scope. See [[wiki/09-changeset|.changeset]].

### Q13. What development environment does `.devcontainer/` provide?

> [!tip]- Answer
> It provides a single-file, ready-made container definition named `Node.js & TypeScript` pinned to the `typescript-node:0-20` image. Inside, it installs the `ms-vscode.vscode-typescript-next` extension for VS Code. Features, port forwarding, `postCreateCommand`, and `remoteUser` appear only as commented-out optional settings, so the container performs no install or build step of its own. See [[wiki/10-devcontainer|.devcontainer]].

### Q14. What does the single `.yarn/` patch change about TypeDoc output?

> [!tip]- Answer
> The 120-line TypeDoc 0.28.11 patch rewrites package entry points to `src/*.ts` sources via `langchain.config.js`, collapses the `index` entry into the root module, and adds a separate `Deprecated` group for deprecated reflections. It strips the `@langchain/` scope prefix from `KindRouter` and `StructureRouter` URLs and restricts sidebar grouping to an explicit allowlist such as Interfaces, Graphs, Pregel, and Storage. See [[wiki/11-yarn|.yarn]].

### Q15. Evaluation: A team building stateful, long-running agents with human oversight is considering LangGraph.js; would you endorse a pilot and what should they verify first?

> [!tip]- Answer
> Endorse a scoped pilot, not a full commitment, since durable execution, checkpoint-backed interrupts, and the prebuilt-plus-supervisor/swarm layers fit that use case well. First verify the persistence backend and memory model against their failure-recovery needs, reproduce the streaming and human-in-the-loop flows from the examples, and confirm the docs, CI export matrix, and changeset release process support their target runtimes. If checkpointer behavior, deployment topology, or review ergonomics fall short in the pilot, reconsider before adopting widely. See [[wiki/02-libs|Libs]] and [[wiki/04-examples|Examples]].
