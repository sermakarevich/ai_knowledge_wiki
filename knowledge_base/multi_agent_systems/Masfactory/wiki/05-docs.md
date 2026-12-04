> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** `docs/` is the VitePress documentation site that teaches MASFactory through quick-start pages, progressive ChatDev tutorials, development guides, runnable examples, and a full API reference, published in English and Chinese.
## Key points
- The site is configured by `docs/.vitepress/config.mts`, which sets `title: "MASFactory"`, `srcDir: 'src'`, a local-search provider with `zh` translations, top `nav` (Quick Start / Progressive Tutorials / API Documentation), four sidebar groups, and `locales` for `root` (English) and `zh` (docs/.vitepress/config.mts:11, docs/.vitepress/config.mts:25, docs/.vitepress/config.mts:56, docs/.vitepress/config.mts:130).
- The custom theme registers a `ThemedDiagram` Vue component that swaps `light`/`dark` image sources via `withBase()` and a `MutationObserver` on the `dark` class, and loads `custom.css` for branding, navbar, sidebar, hero, and code-block styling (docs/.vitepress/theme/components/ThemedDiagram.vue:1, docs/.vitepress/theme/index.js:1, docs/.vitepress/theme/custom.css:1).
- `docs/package.json` pins only `vitepress: ^2.0.0-alpha.12` as a devDependency and exposes exactly three scripts: `docs:dev`, `docs:build`, `docs:preview` (docs/package.json:2, docs/package.json:5).
- The landing page `docs/src/index.md` uses `layout: home` with a hero (`name: "MASFactory"`, Get Started / API Docs / Paper / Source Code actions) and four feature blocks: Vibe Graphing, graph building blocks, visualization/white-box debugging, and context protocol adapters (docs/src/index.md:3, docs/src/index.md:12, docs/src/index.md:34).
- `docs/src/api_reference.md` documents the full framework API (Node, Edge, MessageFormatter, Agent, BaseGraph and more) with constructor-parameter tables, `execute()` / `_forward()` / `send_message()` / `format()` / `dump()` signatures, and `model_settings` (`temperature`, `max_tokens`, `top_p`, `stop`, `tool_choice`) for MASFactory v1.0.2 (docs/src/api_reference.md:1, docs/src/api_reference.md:906, docs/src/api_reference.md:1155, docs/src/api_reference.md:1206).
- `docs/src/guide/` holds 16 development-guide pages covering concepts, components, message passing, model/context adapters, agent runtime, NodeTemplate, composite components, VibeGraphing, compatibility imports, tools, skills, multimodal inputs, visualizer, and runtime hooks (docs/src/guide/components.md:1, docs/src/guide/agent_runtime.md:1, docs/src/guide/compatibility.md:1).
- `docs/src/examples/`, `docs/src/progressive/`, and `docs/src/start/` teach by runnable code in declarative-plus-imperative pairs: 10 workflow examples, a 3-part ChatDev Lite progression (declarative / imperative / VibeGraph), and 6 quick-start pages from installation to first code (docs/src/examples/sequential_workflow.md:1, docs/src/progressive/chatdev_declarative.md:1, docs/src/start/the_first_code.md:1).
- Every English page under `docs/src/` is mirrored under `docs/src/zh/` (same filenames, translated nav/sidebar labels), and `docs/src/public/CNAME` pins the published host to `docs.masfactory.dev` (docs/.vitepress/config.mts:135, docs/src/public/CNAME:1).
---
## Site config and build scripts
VitePress site definition (docs/.vitepress/config.mts:9):
```
export default defineConfig({
  title: "MASFactory",
  description: "Documentation for MASFactory",
  base: "/",
  srcDir: 'src',
```
Top nav plus search (docs/.vitepress/config.mts:25, docs/.vitepress/config.mts:56):
```
    search: {
      provider: 'local',
```
```
    nav: [
      { text: 'Quick Start', link: '/start/introduction' },
      { text: 'Progressive Tutorials', link: '/progressive/' },
      { text: 'API Documentation', link: '/api_reference' },
    ],
```
Sidebar groups, English (docs/.vitepress/config.mts:62):
```
    sidebar: [
      { text: 'Quick Start', ... },
      { text: 'Progressive Tutorials', ... },
      { text: 'Development Guide', ... },
      { text: 'Examples', ... },
      { text: 'API Documentation', link: '/api_reference' }
    ],
```
Chinese locale mirrors the same structure with translated labels (`快速入门` / `渐进式教程` / `开发指南` / `示例` / `API 文档`) under the `/zh/` prefix (docs/.vitepress/config.mts:135).

| File | Purpose |
|---|---|
| `docs/package.json` | Pins `vitepress: ^2.0.0-alpha.12`; scripts `docs:dev` (`vitepress dev`), `docs:build` (`vitepress build`), `docs:preview` (`vitepress preview`) (docs/package.json:2, docs/package.json:5) |
| `docs/package-lock.json` | Pinned npm lockfile for the docs site (2231 lines; content truncated in chunk, see note below) (docs/package-lock.json:1) |
| `docs/src/public/CNAME` | Custom domain for the published site (docs/src/public/CNAME:1) |
| `docs/src/public/CNAME` | Verbatim content: `docs.masfactory.dev` |

## Theme (branding + diagrams)
Theme entry (docs/.vitepress/theme/index.js:1):
```
import DefaultTheme from 'vitepress/theme'
import ThemedDiagram from './components/ThemedDiagram.vue'
import './custom.css'
export default {
  ...DefaultTheme,
  enhanceApp({ app }) {
    app.component('ThemedDiagram', ThemedDiagram)
  },
}
```
`ThemedDiagram.vue` takes required `light` / `dark` props plus optional `alt`, tracks dark mode via `useData()` plus a `MutationObserver` on `document.documentElement` class `dark`, and renders `<img class="tutorial-diagram" :src="src" :alt="alt" loading="lazy">` with `src = withBase(dark ? props.dark : props.light)` (docs/.vitepress/theme/components/ThemedDiagram.vue:4, docs/.vitepress/theme/components/ThemedDiagram.vue:18, docs/.vitepress/theme/components/ThemedDiagram.vue:28).
`custom.css` defines brand tokens (`--vp-c-brand-1: #4f6ef7` light / `#8ea2ff` dark), nav logo height 40px, sidebar scrollbar styling, the two-tone `.mf-site-title` (`.mf-mas` cyan gradient, `.mf-factory` theme text), hero heading sizes, and `pre-wrap` code blocks (docs/.vitepress/theme/custom.css:4, docs/.vitepress/theme/custom.css:27, docs/.vitepress/theme/custom.css:364).

## Landing page
`docs/src/index.md` front-matter hero (docs/src/index.md:6):
```
hero:
  name: "MASFactory"
  text: "A Graph-Centric Framework for Orchestrating Multi-Agent Systems with Vibe Graphing"
  tagline: "Vibe Graphing: From Natural-Language Intent to Executable MAS Workflows"
```
Actions link to `/start/introduction`, `/api_reference`, the arXiv paper, and GitHub; the four `features` entries are Vibe Graphing design, atomic/composite graph building blocks, Visualizer white-box debugging, and unified context protocol adapters (docs/src/index.md:14, docs/src/index.md:27).

## API reference
`docs/src/api_reference.md` (2058 lines; tail truncated in chunk) is the complete class/method reference for MASFactory v1.0.2 (docs/src/api_reference.md:1, docs/src/api_reference.md:12).
Core `Node` constructor (docs/src/api_reference.md:28):
```python
class Node(ABC):
    def __init__(self,
                name: str,
                pull_keys: dict[str,dict|str] | None = None,
                push_keys: dict[str,dict|str] | None = None,
                attributes: dict[str,object] | None = None)
```
Execution contract: `execute(outer_env)` runs update-attributes → aggregate inputs → `_forward(input)` → distribute outputs → update attributes; `pull_keys=None` inherits all outer attributes, `{}` inherits none (docs/src/api_reference.md:60, docs/src/api_reference.md:90). `Edge(sender, receiver, keys=None)` defaults to `{"message": ""}` and raises `RuntimeError` on congested send / uncongested receive plus `KeyError` on missing keys (docs/src/api_reference.md:106, docs/src/api_reference.md:131). `MessageFormatter` exposes abstract `format(message: str) -> dict` and `dump(message: dict) -> str`; `JsonMessageFormatter` strips code fences, extracts the outermost JSON substring, applies limited repair, and always returns a `dict` (docs/src/api_reference.md:160, docs/src/api_reference.md:216, docs/src/api_reference.md:231). `Agent.__init__` exact parameters (docs/src/api_reference.md:275):
```
name, instructions, *, model, formatters=None, max_retries=3, retry_delay=1,
retry_backoff=2, prompt_template=None, tools=None, memories=None,
retrievers=None, skills=None, pull_keys={}, push_keys={}, model_settings=None,
role_name=None, attributes=None, hide_unused_fields=False, reuse_attachment_tags=True
```

| `model_settings` key | Type / range | Meaning (docs/src/api_reference.md:325) |
|---|---|---|
| `temperature` | `float` [0.0, 2.0] | output randomness |
| `max_tokens` | `int` | max output tokens |
| `stop` | `list[str]` | stop-generation tokens |
| `top_p` | `float` [0.0, 1.0] | nucleus sampling |
| `tool_choice` | `str \| dict` | provider-specific tool routing |

## Development guides (`docs/src/guide/`)
16 pages, each narrowly scoped (docs/src/guide/components.md:1, docs/src/guide/concepts.md:1, docs/src/guide/context_adapters.md:1):

| Page | Covers |
|---|---|
| `concepts.md` | core concepts incl. node variables |
| `components.md` | `RootGraph` / `SingleAgent` top-level components; `create_node`, `create_edge`, `edge_from_entry`, `edge_to_exit`, `build` (docs/src/guide/components.md:16) |
| `message_passing.md` | horizontal (Edge keys) vs vertical (attributes) passing |
| `model_adapter.md` | model adapters |
| `context_adapters.md` | Memory / RAG / MCP as `get_blocks(query, top_k=8) -> list[ContextBlock]` |
| `agent_runtime.md` | Observe → Think → Act; `Agent.observe(input_dict)` returns `(system_prompt, user_prompt, messages)`; four semantic layers (directive / conversation / resource-context `CONTEXT` / action tools); default formatters `ParagraphMessageFormatter` in + `JsonMessageFormatter` out; passive (`CONTEXT` injection) vs active (`list_context_sources` / `retrieve_context`) providers (docs/src/guide/agent_runtime.md:12, docs/src/guide/agent_runtime.md:20, docs/src/guide/agent_runtime.md:44, docs/src/guide/agent_runtime.md:85) |
| `node_template.md` | NodeTemplate reuse |
| `composite_components.md` | composite components |
| `declarative_vs_imperative_advanced.md` | authoring-style trade-offs |
| `vibegraphing.md` | intent → AML → compile → run; `VibeGraph` + `.aml` cache + `build_workflow` (default `VibeWorkflow`) + compiler + `LegacyVibeGraph`; cache-miss generates, cache-hit loads, then compiles and executes like a normal `Graph` (docs/src/guide/vibegraphing.md:14, docs/src/guide/vibegraphing.md:27) |
| `compatibility.md` | importing Dify / ChatDev / Langflow workflows via `load_graph_from_dify_yaml`, `load_graph_from_dify_dict`, `load_graph_from_chatdev_yaml`, `load_graph_from_langflow_json` with `build()` + `invoke()` unchanged; `DifyCompileOptions` / `ChatDevCompileOptions` / `LangflowCompileOptions` (`use_stub_llm`, `use_placeholder`); AML preview export via `aml_path` under `masfactory/compatibility/out/` (docs/src/guide/compatibility.md:11, docs/src/guide/compatibility.md:26, docs/src/guide/compatibility.md:40) |
| `tools.md` | tool calling |
| `skills.md` | skills |
| `multimodal.md` | multimodal inputs |
| `visualizer.md` | Visualizer entry points (Activity Bar sidebar vs Command Palette `Start Graph Preview` / `Open Graph in Editor Tab`), four-region layout (top bar, main canvas, bottom info bar in Run/Debug), and Preview / Debug / Run / Vibe tabs with double-click-to-source navigation (docs/src/guide/visualizer.md:10, docs/src/guide/visualizer.md:22, docs/src/guide/visualizer.md:54) |
| `runtime_hooks.md` | runtime hooks |

## Examples (`docs/src/examples/`)
10 runnable workflow pages, every pattern shown in both declarative (recommended) and imperative (alternative) styles unless noted (docs/src/examples/sequential_workflow.md:12, docs/src/examples/parallel_branching.md:24):

| Page | Pattern taught |
|---|---|
| `sequential_workflow.md` | `entry → analyser → coder → exit`; `RootGraph.invoke` returns `(output_dict, attributes_dict)` |
| `parallel_branching.md` | fan-out planner → legal + economic analysts, fan-in join at `final_reporter` |
| `conditional_branching.md` | `LogicSwitch` predicate routing (`routes={"high","mid","low"}`) vs `AgentSwitch` LLM YES/NO routing (docs/src/examples/conditional_branching.md:3) |
| `subgraphs.md` | `Graph` as a `Node`; `DocumentPreprocessing` + `ContentAnalysis` templates embedded in a main `RootGraph` (docs/src/examples/subgraphs.md:3) |
| `looping.md` | `Loop(max_iterations=50, terminate_condition_function=...)` with `edge_from_controller` / `edge_to_controller`; minimal demo counts to `{'count': 3}` (docs/src/examples/looping.md:14, docs/src/examples/looping.md:32) |
| `custom_node.md` | `CustomNode` `stats_node` (word/char/sentence counts) joined with an `Agent` analyzer via multi-input aggregation |
| `agents.md` | `SingleAgent.invoke(dict)` standalone (cannot embed in graphs) vs `Agent` in-graph vs `DynamicAgent` with `instruction_key="instructions"` runtime override; `agent.last_prompt` debug tip (docs/src/examples/agents.md:3, docs/src/examples/agents.md:41, docs/src/examples/agents.md:117) |
| `attributes.md` | `attributes` / `pull_keys(None=all, {}=none)` / `push_keys`; warns `Agent` defaults to `{}`/`{}` unlike other nodes (docs/src/examples/attributes.md:17, docs/src/examples/attributes.md:27) |
| `vibegraphing.md` | `VibeGraph(invoke_model, build_model, build_instructions, build_cache_path=Path("assets/cache/example_workflow.aml"))` generate-cache-compile-run, iterated via the Visualizer Vibe tab (docs/src/examples/vibegraphing.md:5, docs/src/examples/vibegraphing.md:13) |
| `extensions.md` | extension skeletons: `Model.invoke(messages, tools, settings)` returning `CONTENT` or `TOOL_CALL`; context adapters via `get_blocks(query, top_k=8)`; `MCP(name, call, passive=True, active=False)`; `MessageFormatter` with `_is_input_formatter` / `_is_output_formatter` / `_agent_introducer`; offline `CounterMemory` demo + `Agent.observe()` context-injection check (docs/src/examples/extensions.md:13, docs/src/examples/extensions.md:21, docs/src/examples/extensions.md:44, docs/src/examples/extensions.md:121) |

## Progressive tutorials (`docs/src/progressive/`)
A three-paradigm ChatDev Lite build plus overview (docs/src/progressive/index.md:1):
- `chatdev_declarative.md` (646 lines; tail truncated): Instructor↔Assistant phases, `ENTRY/CONTROLLER/EXIT` wiring, `Loop(max_iterations=4)` with `initial_messages`, horizontal `Edge.keys` contracts shifting to vertical `RootGraph attributes` + `pull_keys/push_keys` from Step 3, `NodeTemplate` + `template_overrides_for()` for 6 phases (docs/src/progressive/chatdev_declarative.md:1, docs/src/progressive/chatdev_declarative.md:12).
- `chatdev_imperative.md` (592 lines; tail truncated): the same workflow via `create_node()` / `create_edge()` construction commands.
- `chatdev_vibegraph.md` (153 lines): the same workflow generated from natural-language intent through VibeGraphing.
Each step renders `<ThemedDiagram light="...-light.svg" dark="...-dark.svg">` pipeline figures (docs/src/progressive/chatdev_declarative.md:26).

## Quick start (`docs/src/start/`)
Ordered onboarding path (docs/src/start/introduction.md:9):
1. `introduction.md` — MASFactory as VibeGraphing-first orchestration: intent → draft → runnable/traceable MAS; why-cards (VibeGraphing, composable graphs, visualization/tracing, context adapters) (docs/src/start/introduction.md:3, docs/src/start/introduction.md:13).
2. `installation.md` — Python `>= 3.10`, venv recommended; `python -m pip install -U pip`, `pip install -U masfactory`, version check via `importlib.metadata.version("masfactory")`, import check `from masfactory import RootGraph, Graph, Loop, Agent, CustomNode`, then VS Code Marketplace `MASFactory Visualizer` install + `Start Graph Preview` verification; no API keys needed for install check (docs/src/start/installation.md:5, docs/src/start/installation.md:10, docs/src/start/installation.md:30, docs/src/start/installation.md:51).
3. `the_first_code.md` — first runnable workflow; `dict` as message carrier, horizontal vs vertical passing, `RootGraph.invoke(...)` returns `(output_dict, attributes_dict)` (docs/src/start/the_first_code.md:3, docs/src/start/the_first_code.md:9).
4. `declarative_vs_imperative.md` — declare topology up front in `RootGraph/Graph/Loop` + `build()` materialization vs incremental `create_node()` / `create_edge()`; static → declarative, runtime-determined → imperative (docs/src/start/declarative_vs_imperative.md:3).
5. `vibegraphing.md` — intent-to-AML first taste.
6. `visualizer.md` — Visualizer first taste.

## Chinese mirror (`docs/src/zh/`)
Full `zh` locale duplicating every English content page (same relative paths under `docs/src/zh/`: `api_reference.md`, `guide/` ×16, `examples/` ×10, `progressive/` ×4, `start/` ×6, `index.md`), wired by the `zh` locale `nav`/`sidebar` in `config.mts` (docs/.vitepress/config.mts:135).

> Chunk truncation note: the chunk truncates the bodies of `docs/package-lock.json`, `docs/src/api_reference.md`, `docs/src/guide/components.md`, `docs/src/guide/concepts.md`, `docs/src/guide/context_adapters.md`, `docs/src/progressive/chatdev_declarative.md`, `docs/src/progressive/chatdev_imperative.md`, `docs/src/zh/api_reference.md`, `docs/src/zh/guide/context_adapters.md`, `docs/src/zh/progressive/chatdev_declarative.md`, and `docs/src/zh/progressive/chatdev_imperative.md`; claims about their cut-off tails are omitted rather than guessed.

**Covers:** `docs/.vitepress/config.mts`, `docs/.vitepress/theme/components/ThemedDiagram.vue`, `docs/.vitepress/theme/custom.css`, `docs/.vitepress/theme/index.js`, `docs/package-lock.json`, `docs/package.json`, `docs/src/api_reference.md`, `docs/src/examples/agents.md`, `docs/src/examples/attributes.md`, `docs/src/examples/conditional_branching.md`, `docs/src/examples/custom_node.md`, `docs/src/examples/extensions.md`, `docs/src/examples/looping.md`, `docs/src/examples/parallel_branching.md`, `docs/src/examples/sequential_workflow.md`, `docs/src/examples/subgraphs.md`, `docs/src/examples/vibegraphing.md`, `docs/src/guide/agent_runtime.md`, `docs/src/guide/compatibility.md`, `docs/src/guide/components.md`, `docs/src/guide/composite_components.md`, `docs/src/guide/concepts.md`, `docs/src/guide/context_adapters.md`, `docs/src/guide/declarative_vs_imperative_advanced.md`, `docs/src/guide/message_passing.md`, `docs/src/guide/model_adapter.md`, `docs/src/guide/multimodal.md`, `docs/src/guide/node_template.md`, `docs/src/guide/runtime_hooks.md`, `docs/src/guide/skills.md`, `docs/src/guide/tools.md`, `docs/src/guide/vibegraphing.md`, `docs/src/guide/visualizer.md`, `docs/src/index.md`, `docs/src/progressive/chatdev_declarative.md`, `docs/src/progressive/chatdev_imperative.md`, `docs/src/progressive/chatdev_vibegraph.md`, `docs/src/progressive/index.md`, `docs/src/public/CNAME`, `docs/src/start/declarative_vs_imperative.md`, `docs/src/start/installation.md`, `docs/src/start/introduction.md`, `docs/src/start/the_first_code.md`, `docs/src/start/vibegraphing.md`, `docs/src/start/visualizer.md`, and the full `docs/src/zh/` mirror tree
