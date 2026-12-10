[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** The `docs/` component is the MkDocs/Notebook-driven documentation system that builds, converts, and publishes usage guides, concepts, API references, and deployment docs for LangGraph.js.
## Key points
- `docs/` holds 91 source files spanning guides (`docs/docs/agents/`, `docs/docs/concepts/`, `docs/docs/how-tos/`, `docs/docs/tutorials/`), build scripts (`docs/_scripts/`), site config (`docs/mkdocs.yml`), and troubleshooting notebooks (`docs/docs/troubleshooting/errors/`) (docs/.gitignore:6, docs/Makefile:25, docs/mkdocs.yml:9751, docs/docs/how-tos/index.md:7957, docs/docs/troubleshooting/errors/index.md:8944).
- `docs/Makefile` orchestrates the doc build via `build-docs`, `serve-docs`, `serve-clean-docs`, `generate-prebuilt-page`, and `llms-text` targets (docs/Makefile:28).
- `docs/_scripts/copy_notebooks.py` copies `.ipynb`/`.png`/`.jpg` from `examples/` into `docs/docs/how-tos` or `docs/docs/tutorials`, with manual overrides, hide-lists, and hidden dirs (docs/_scripts/copy_notebooks.py:78).
- `docs/_scripts/notebook_hooks.py` defines a large `REDIRECT_MAP` that redirects legacy `cloud/`, `how-tos/`, and `tutorials/` pages to `docs.langchain.com` URLs (docs/_scripts/notebook_hooks.py:519).
- `docs/_scripts/third_party/` auto-generates the Community Agents page from `packages.yml` plus live npm download stats (docs/_scripts/third_party/packages.yml:917, docs/_scripts/third_party/create_third_party_page.py:640, docs/_scripts/third_party/get_download_stats.py:803).
- Agent guides document `createReactAgent({ llm, tools, prompt, checkpointer, responseFormat, stateSchema })` patterns for prompts, memory, structured output, human-in-the-loop, MCP, evals, and deployment (docs/docs/agents/agents.md:966, docs/docs/agents/context.md:1209, docs/docs/agents/deployment.md:1544).
- Site publishing is configured in `docs/mkdocs.yml` (Material theme, `site_url: https://langchain-ai.github.io/langgraphjs/`) with TypeDoc API-reference plugins (`docs/typedoc.jsonc`, `docs/plugins/typedoc/`) (docs/mkdocs.yml:9754, docs/typedoc.jsonc:10705, docs/plugins/typedoc/google_analytics/index.js:10652).
---
## Build tooling
`docs/Makefile` targets (docs/Makefile:28):
```make
.PHONY: clean build-docs serve-docs serve-clean-docs llms-text generate-prebuilt-page
build-docs: generate-prebuilt-page
	python _scripts/copy_notebooks.py
	mkdir -p docs/cloud
	python -m mkdocs build --clean -f mkdocs.yml --strict -d site
generate-prebuilt-page:
	python -m _scripts.third_party.get_download_stats stats.yml
	python -m _scripts.third_party.create_third_party_page stats.yml docs/agents/prebuilt.md --language js
serve-docs:
	python _scripts/copy_notebooks.py
	python -m mkdocs serve -f mkdocs.yml -w ../libs --dirty -o
clean:
	find ./docs -path "./docs/troubleshooting/errors" -prune -o -name "*.ipynb" -type f -exec rm {} \;
	rm -rf docs/cloud
	rm -rf site
llms-text:
	python _scripts/generate_llms_text.py docs/llms-full.txt
```
`docs/Makefile:33` fetches `docs/cloud/*.md` from the `langchain-ai/langgraph` tarball when `docs/cloud` is empty, and `docs/.gitignore:6` ignores `site/`, `docs/cloud/`, `stats.yml`, and `docs/prebuilt.md` except `docs/troubleshooting/errors/*.ipynb`.

`docs/_scripts/copy_notebooks.py` anchors on (docs/_scripts/copy_notebooks.py:78):
```python
root_dir = Path(__file__).resolve().parents[2]
examples_dir = root_dir / "examples"
docs_dir = root_dir / "docs/docs"
how_tos_dir = docs_dir / "how-tos"
tutorials_dir = docs_dir / "tutorials"
```
Key parameters: `_MANUAL` / `_MANUAL_INVERSE` override 2 how-tos + 7 tutorials (docs/_scripts/copy_notebooks.py:85), `_HOW_TOS = {"agent_executor", "chat_agent_executor_with_function_calling", "docs", "how-tos"}` routes to `how_tos_dir` else `tutorials_dir` (docs/_scripts/copy_notebooks.py:103), `_HIDE` skips 3 notebooks and `_HIDDEN_DIRS = {"advanced_agents"}` (docs/_scripts/copy_notebooks.py:110). `clean_notebooks()` deletes `.ipynb`/`.png` under how-tos/tutorials and prunes empty dirs (docs/_scripts/copy_notebooks.py:121); `copy_notebooks()` rewrites `(./img/` to `(../img/` in copied notebooks (docs/_scripts/copy_notebooks.py:176).

`docs/_scripts/generate_llms_text.py` consolidates `examples/quickstart/quickstart.ipynb`, `how-tos/*.md|ipynb`, `tutorials/*.md`, `concepts/*.md|ipynb`, and `examples/how-tos/*.ipynb` via `_on_page_markdown_with_config(..., add_api_references=False, remove_base64_images=True)` (docs/_scripts/generate_llms_text.py:222).

`docs/_scripts/notebook_convert.py` defines `EscapePreprocessor` (rewrites markdown links to `<a href>`, escapes ` ``` ` in code/outputs) and `ExtractAttachmentsPreprocessor` (inlines `image/png|jpeg|svg+xml`, `application/pdf` attachments as `data:...;base64,`), exported via `MarkdownExporter(..., template_name="mdoutput")` and `convert_notebook(notebook_path)` (docs/_scripts/notebook_convert.py:334).

`docs/_scripts/notebook_hooks.py` sets `DISABLED = os.getenv("DISABLE_NOTEBOOK_CONVERT") in ("1", "true", "True")` (docs/_scripts/notebook_hooks.py:517) and a large `REDIRECT_MAP`, e.g. (docs/_scripts/notebook_hooks.py:519):
```python
REDIRECT_MAP = {
    "cloud/how-tos/index.md": "https://docs.langchain.com/langsmith/home",
    "tutorials/quickstart.ipynb": "https://docs.langchain.com/oss/javascript/langgraph/quickstart",
    "how-tos/persistence.ipynb": "https://docs.langchain.com/oss/javascript/langgraph/persistence",
    "how-tos/stream-values.ipynb": "https://docs.langchain.com/oss/javascript/langgraph/streaming",
}
```
Note: this file was truncated in the chunk after ~line 636 (`... (truncated, 18857 more characters)`); only the `REDIRECT_MAP` head is visible, so hook logic beyond the map is not claimed here.

## Third-party Community Agents page
`docs/_scripts/third_party/packages.yml` lists (docs/_scripts/third_party/packages.yml:917):
```yaml
packages:
  - name: "@langchain/langgraph-supervisor"
    repo: "langchain-ai/langgraphjs"
    monorepo_path: "libs/langgraph-supervisor"
    description: "Build supervisor multi-agent systems with LangGraph"
  - name: "@langchain/langgraph-swarm"
    repo: "langchain-ai/langgraphjs"
    monorepo_path: "libs/langgraph-swarm"
    description: "Build multi-agent swarms with LangGraph"
  - name: "@langchain/langgraph-cua"
    repo: "langchain-ai/langgraphjs"
    monorepo_path: "libs/langgraph-cua"
    description: "Build computer use agents with LangGraph"
```
`docs/_scripts/third_party/get_download_stats.py` resolves `weekly_downloads` per package: checks `https://registry.npmjs.org/{name}`, reads `time.created`, and only queries `https://api.npmjs.org/downloads/point/last-week/{name}` when published ≥48h ago (docs/_scripts/third_party/get_download_stats.py:838). `main(output_file)` requires a `.yml` suffix and writes `# This file is auto-generated. Do not edit.` (docs/_scripts/third_party/get_download_stats.py:885). `docs/_scripts/third_party/create_third_party_page.py` renders `MARKDOWN` with `generate_markdown(resolved_packages, language)`; `language` is `"python"` or `"js"`, rows sorted by `weekly_downloads` descending with columns `| Name | GitHub URL | Description | Weekly Downloads | Stars |` (docs/_scripts/third_party/create_third_party_page.py:702).

## Agents guides (`docs/docs/agents/`)
`docs/docs/agents/agents.md` quickstart installs `langchain @langchain/langgraph @langchain/anthropic` and instantiates `createReactAgent({ llm, tools: [getWeather], prompt })` with `initChatModel("anthropic:claude-3-7-sonnet-latest")` (docs/docs/agents/agents.md:979). Prompt modes: static string as system message vs dynamic `(state: typeof MessagesAnnotation.State, config: RunnableConfig) => BaseMessageLike[]` reading `config.configurable?.userName` (docs/docs/agents/agents.md:1051). Memory: `new MemorySaver()` passed as `checkpointer` plus `{ configurable: { thread_id: "1" } }` at runtime (docs/docs/agents/agents.md:1124). Structured output: `responseFormat: WeatherResponse` (zod schema), surfaced via `response.structuredResponse` with an extra LLM post-processing call (docs/docs/agents/agents.md:1166).

`docs/docs/agents/context.md` defines three context types (docs/docs/agents/context.md:1222):
| Type | Description | Mutable? | Lifetime |
|---|---|---|---|
| Config | data passed at the start of a run | ❌ | per run |
| State | dynamic data that can change during execution | ✅ | per run or conversation |
| Long-term Memory (Store) | data shared between conversations | ✅ | across conversations |
Runtime context uses reserved key `"configurable"` e.g. `{ configurable: { userId: "user_123" } }` (docs/docs/agents/context.md:1240); mutable state via `Annotation.Root({ ...MessagesAnnotation.spec, userName: Annotation<string> })` + `stateSchema: CustomState` (docs/docs/agents/context.md:1256); tools read config via `RunnableConfig` or state via second-arg `ToolRuntime` / `runtime.state` (portable to browsers, unlike `getCurrentTaskInput()` + `AsyncLocalStorage`) (docs/docs/agents/context.md:1375); tools write state by returning `new Command({ update: { userName, messages: [new ToolMessage(...)] } })` (docs/docs/agents/context.md:1472).

`docs/docs/agents/deployment.md` scaffolds with `npm install -g create-langgraph` / `create-langgraph path/to/your/app`, edits `src/agent/graph.ts` exporting `graph = createReactAgent(...)`, sets `LANGSMITH_API_KEY` + `ANTHROPIC_API_KEY` in `.env`, and runs `npx @langchain/langgraph-cli dev` serving API at `http://localhost:2024` and Studio at `https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024` (docs/docs/agents/deployment.md:1544). `docs/docs/agents/evals.md` uses `createTrajectoryMatchEvaluator({ trajectoryMatchMode: "superset" })` and `createTrajectoryLLMAsJudge({ prompt: TRAJECTORY_ACCURACY_PROMPT_WITH_REFERENCE, model: "openai:o3-mini" })`, run via `evaluate(async (inputs) => await agent.invoke(inputs), { data, evaluators })` against a LangSmith dataset with `input: { messages: [...] }` / `output: { messages: [...] }` schema (docs/docs/agents/evals.md:1646). `docs/docs/agents/human-in-the-loop.md` pauses in tools via `interrupt(...)` (indefinite, checkpoint-backed) and resumes with `new Command({ resume: { type: "accept" } })` (or `{ type: "edit", args }`) under a `MemorySaver` checkpointer + `thread_id` config (docs/docs/agents/human-in-the-loop.md:1775). `docs/docs/agents/mcp.md` wires `new MultiServerMCPClient({ mcpServers: { math: { command, args, transport: "stdio" }, weather: { url, transport: "sse" } } })` and `tools: await client.getTools()`, closed with `await client.close()` (docs/docs/agents/mcp.md:1899). `docs/docs/agents/memory.md` covers short-term (per-session message history) vs long-term (cross-session store) memory (docs/docs/agents/memory.md:2007). Remaining agent pages: `models.md` (docs/docs/agents/models.md:2253), `multi-agent.md` (docs/docs/agents/multi-agent.md:2316), `overview.md` (docs/docs/agents/overview.md:2678), `prebuilt.md` auto-generated stub (docs/docs/agents/prebuilt.md:2868), `run_agents.md` (`.invoke()`/`.stream()`, `recursionLimit`, agent/tool progress streaming via `config.writer`) (docs/docs/agents/run_agents.md:2880), `streaming.md` (docs/docs/agents/streaming.md:3034), `tools.md` (`ToolNode`, `returnDirect`, parallel-tool caveats) (docs/docs/agents/tools.md:3180), `ui.md` (docs/docs/agents/ui.md:3524).

## Concepts (`docs/docs/concepts/`)
`docs/docs/concepts/index.md` frames Concepts as explanations (not step-by-step; those live in Tutorials/How-tos/API reference) and indexes High-Level (`high_level.md`), graph primitives (`low_level.md`), agentic patterns (`agentic_concepts.md`), multi-agent (`multi_agent.md`), breakpoints, human-in-the-loop, time-travel, persistence, memory, streaming, Functional API (`functional_api.md`, 821 lines), FAQ, plus Platform components (Server, Studio, CLI, SDK, RemoteGraph) and deployment options (Self-Hosted Lite/Enterprise, BYOC, Cloud SaaS; Developer/Plus/Enterprise plans) (docs/docs/concepts/index.md:5254). Notable pages: `application_structure.md` (docs/docs/concepts/application_structure.md:3690), `assistants.md` (docs/docs/concepts/assistants.md:3860), `auth.md` (396 lines) (docs/docs/concepts/auth.md:3902), `breakpoints.md` (docs/docs/concepts/breakpoints.md:4182), `deployment_options.md` (docs/docs/concepts/deployment_options.md:4392), `double_texting.md` (docs/docs/concepts/double_texting.md:4490), `functional_api.md` (docs/docs/concepts/functional_api.md:4562), `human_in_the_loop.md` (828 lines) (docs/docs/concepts/human_in_the_loop.md:4932), `low_level.md` (783 lines, StateGraph/glossary) (docs/docs/concepts/low_level.md:5782), `memory.md` (357 lines) (docs/docs/concepts/memory.md:5972), `persistence.md` (451 lines, checkpointers) (docs/docs/concepts/persistence.md:6443), `streaming.md` (docs/docs/concepts/streaming.md:6846), `time-travel.md` (docs/docs/concepts/time-travel.md:7019). CLI concept: `npx @langchain/langgraph-cli` with `build` (Docker image), `dev` (no-Docker, hot reload, in-memory+local persistence, dev-only), `up` (local Docker server, needs LangSmith/license key), `dockerfile` (regenerate after `langgraph.json` changes) (docs/docs/concepts/langgraph_cli.md:5335).

## How-tos, tutorials, troubleshooting
`docs/docs/how-tos/index.md` (271 lines) organizes goal-oriented guides: Installation, Controllability (branching, map-reduce, defer-node-execution, Command, recursion-limit), Persistence (thread/subgraph/cross-thread/Postgres + Functional API variants), Memory, Human-in-the-loop (`interrupt` recommended over static `breakpoints`/`NodeInterrupt`), Time Travel, Streaming (values/updates/tokens/custom/multiple/tool-events/final-node), Tool calling, Subgraphs, Multi-agent (+Functional variants), State management, Other (configuration, retries, caching, return-direct, structured format, agent steps), Prebuilt ReAct Agent, and LangGraph Platform (app structure, deployment, RemoteGraph, auth) (docs/docs/how-tos/index.md:7957). Spotlight files: `auth/custom_auth.md` (162 lines) (docs/docs/how-tos/auth/custom_auth.md:7498), `deploy-self-hosted.md` (docs/docs/how-tos/deploy-self-hosted.md:7664), `http/custom_middleware.md` (docs/docs/how-tos/http/custom_middleware.md:7803), `http/custom_routes.md` (docs/docs/how-tos/http/custom_routes.md:7881), `use-remote-graph.md` (244 lines) (docs/docs/how-tos/use-remote-graph.md:8191). Tutorials: `tutorials/index.md` (docs/docs/tutorials/index.md:8989), `tutorials/deployment.md` stub redirect (docs/docs/tutorials/deployment.md:8966), `tutorials/langgraph-platform/local-server.md` (235 lines) (docs/docs/tutorials/langgraph-platform/local-server.md:9042), `tutorials/workflows/index.md` (1272 lines) (docs/docs/tutorials/workflows/index.md:9281). Troubleshooting keeps per-error notebooks `GRAPH_RECURSION_LIMIT.ipynb`, `INVALID_CONCURRENT_GRAPH_UPDATE.ipynb`, `INVALID_GRAPH_NODE_RETURN_VALUE.ipynb`, `MULTIPLE_SUBGRAPHS.ipynb`, `UNREACHABLE_NODE.ipynb` plus `index.md` (docs/docs/troubleshooting/errors/GRAPH_RECURSION_LIMIT.ipynb:8640). `docs/docs/adopters.md` lists adopters (AirTop, AppFolio, Elastic, GitLab, LinkedIn, Replit, Uber, etc.) with use-case/reference columns (docs/docs/adopters.md:936). `docs/docs/llms.txt` (275 lines) and `llms-txt-overview.md` (52 lines) expose the LLM-consumable index (docs/docs/llms.txt:8506).

## Site config and publishing
`docs/mkdocs.yml` (381 lines): `site_url: https://langchain-ai.github.io/langgraphjs/`, `repo_url: https://github.com/langchain-ai/langgraphjs`, Material theme (`custom_dir: overrides`, fonts `Public Sans`/`Roboto Mono`, dark/light palettes), plugins `search` (custom separator), `autorefs`, `open-in-new-tab`, `exclude-search` (long redirect/noise exclusion list covering quickstart, deployment, cloud, and how-to notebooks) (docs/mkdocs.yml:9751). `docs/overrides/main.html` (231 lines) and `docs/overrides/partials/logo.html` (docs/overrides/main.html:10092). API docs: `docs/typedoc.jsonc` (43 lines) (docs/typedoc.jsonc:10705), `docs/package.json` (13 lines) (docs/package.json:10336), `docs/plugins/typedoc/google_analytics/client_script.js` (295 lines) + `index.js` (48 lines) (docs/plugins/typedoc/google_analytics/client_script.js:10353). Notebook template `docs/_scripts/notebook_convert_templates/mdoutput/index.md.j2` maps traceback/stream/text/html/jpg/png blocks to fenced `output`/`html` or base64-image markdown (docs/_scripts/notebook_convert_templates/mdoutput/index.md.j2:460) with `conf.json` enabling `text/markdown` (docs/_scripts/notebook_convert_templates/mdoutput/conf.json:450). Deps pinned in `docs/docs-requirements.txt` (12 lines) (docs/docs-requirements.txt:9735).

**Covers:** `docs/Makefile`, `docs/.gitignore`, `docs/.nojekyll`, `docs/_scripts/copy_notebooks.py`, `docs/_scripts/generate_llms_text.py`, `docs/_scripts/notebook_convert.py`, `docs/_scripts/notebook_hooks.py` (partially truncated), `docs/_scripts/notebook_convert_templates/mdoutput/`, `docs/_scripts/third_party/`, `docs/docs/agents/`, `docs/docs/concepts/`, `docs/docs/how-tos/`, `docs/docs/tutorials/`, `docs/docs/troubleshooting/errors/`, `docs/docs/adopters.md`, `docs/docs/llms.txt`, `docs/mkdocs.yml`, `docs/overrides/`, `docs/typedoc.jsonc`, `docs/package.json`, `docs/plugins/typedoc/`, `docs/docs-requirements.txt`
