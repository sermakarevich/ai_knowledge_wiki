# Technical Analysis: BUPT-GAMMA/MASFactory

**Repository:** https://github.com/BUPT-GAMMA/MASFactory
**Version analyzed:** 1.0.2
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: building multi-agent systems (MAS) requires wiring agent roles, dependencies, message flow, iteration, branching, memory/RAG/tool context, and runtime observability. Code frameworks offer flexibility at high entry cost (DSL learning, manual orchestration); low-code workflow platforms lower the barrier but still require manual node dragging and configuration (01-overview.md:83-89).

MASFactory addresses this with a graph-centric framework plus Vibe Graphing: natural-language intent is drafted into a graph design, previewed and refined visually, compiled into an executable workflow, and traced at node/message/shared-state granularity at runtime (01-overview.md:44-46). Design converges iteratively from intent to a reusable executable workflow (01-overview.md:58-59). Graph composition uses explicit `Node` / `Edge` contracts with subgraphs, loops, branches, and composite components (01-overview.md:60-61). The MASFactory Visualizer supplies topology preview, runtime tracing, and human-in-the-loop interaction (01-overview.md:62-63). A context protocol (`ContextBlock`) structures Memory / RAG / MCP sources with automatic injection and on-demand retrieval (01-overview.md:64-65).

Primary user: Python developers and MAS researchers who build, reproduce (DMAD, AgentVerse, CAMEL, ChatDev, LATS, MapCoder, MetaGPT), and operate multi-agent workflows from code, visual editing, or natural-language intent.

## 2. High-Level Architecture

```
User intent / Python code / AML / JSON
  │ (VibeGraph compile_aml / declarative nodes+edges / static parse)
  ▼
Graph skeleton (Node / Edge / Gate / BaseGraph)
  │ Node.pull_keys / push_keys, Edge single-message buffer
  ▼
Component layer (Agent / Graph / Loop / Switch / Human / ComposedGraph)
  │ Model + ContextProvider + Memory + Retrieval + MCP + Tools
  ▼
Protocol layer (Message Adapter / Context Adapter: Composer + Policy + Renderer)
  │ invoke() ► CONTENT / TOOL_CALL ► formatted messages
  ▼
Interaction layer (Vibe Graphing / Declarative / Imperative / Visualizer)
  │ WebSocket runtime events + debug-PID tracking ► webview
  ▼
Executable RootGraph.invoke(input, attributes) ► outputs + attributes
```

Data-flow narrative:

1. Authoring: intent text, declarative `(name, NodeTemplate)` node plus `(from, to[, keys])` edge lists, imperative `create_node()` / `create_edge()` calls, or `.aml` / `.graph_design.json` documents enter one system; all forms resolve to the same graph structure for preview, tracing, and intervention (01-overview.md:128-134).
2. Compilation: `VibeGraph`, a `Graph` subclass (`masfactory/components/vibe/vibe_graph.py:49`), compiles demand via `compile_aml` (`masfactory/components/vibe/vibe_graph.py:11`) through the `VibeWorkflow` role-assigner → planner → profile-designer chain (`masfactory/components/vibe/vibe_workflow/main.py:10-24`) into versioned AML 0.2 documents (`masfactory/aml/v0_2/document.py:9`, `masfactory/aml/versions.py:13-14`).
3. Construction: `Graph` nests declarative nodes/edges (`masfactory/components/graphs/graph.py:12`); `Loop` adds internal `Controller` / `TerminateNode` iteration with `max_iterations: int = 10` (`masfactory/components/graphs/loop.py:36`); `RootGraph.invoke(input, attributes)` is the top-level entry (`masfactory/components/graphs/root_graph.py:5-25`).
4. Execution: `Node` pulls outer-scope attributes via `pull_keys` and pushes results via `push_keys` (`masfactory/core/node.py:27-33`); `Edge` forwards only listed `keys` (default `{"message": ""}`, `masfactory/core/edge.py:22-34`); switches close non-selected edges to avoid blocking (`masfactory/components/controls/base_switch.py:13`).
5. Observation: the `masfactory/visualizer/` client (raw-socket WebSocket: `WsFrame`, `ws_handshake`, `masfactory/visualizer/ws.py:11-24`) streams to the VS Code extension `RuntimeHub` (`src/runtime/runtimeHub.ts:51`), which keeps session snapshots and bounded node/flow/log histories (`nodeEventHistoryMax = 1500`, `flowHistoryMax = 2000`, `programLogHistoryMax = 800`; `src/runtime/runtimeHub.ts:56`), plus debug-PID promotion (`src/runtime/runtimeHub.ts:122`).

Persistent state lives in: `HistoryMemory` (`memory_size=1000`, `masfactory/adapters/memory.py:62-66`) and `VectorMemory` (`memory_size=20`, `masfactory/adapters/memory.py:156-162`) backends; `RootGraph` outer-scope `attributes` threaded through `pull_keys` / `push_keys`; `.aml` build caches (`VibeGraph` caches builds only to `.aml` files); legacy `.graph_design.json` caches bridged to `.aml` siblings (`masfactory/components/vibe/legacy_vibe_graph.py:6-12`); and Visualizer-side session snapshots plus per-URI loop/condition/template state (`masfactory-visualizer.loopIterationsByUri`, `src/webview/controlFlowStateStore.ts:12`).

## 3. The Graph Skeleton: Nodes, Edges, and Composable Graphs

Representation: everything executable is a `Node` that consumes outer-scope attributes, runs `_forward`, and pushes selected outputs back; directed `Edge` channels carry at most one in-flight message each, gated `OPEN` / `CLOSED`; `BaseGraph` is simultaneously a `Node` and a container of child nodes/edges (`masfactory/core/node.py:27-33`, `masfactory/core/edge.py:12-21`, `masfactory/core/gate.py:3-11`, `masfactory/components/graphs/base_graph.py:12-16`).

Named kinds/types:

- Core: `Node` (`masfactory/core/node.py:27`), `Edge` (`masfactory/core/edge.py:12-21`), `Gate` (`OPEN` / `CLOSED`, `masfactory/core/gate.py:3-11`), `NodeTemplate` (`masfactory/core/node_template.py:250`) with `Shared` (`masfactory/core/node_template.py:17-24`) and `Factory` (`masfactory/core/node_template.py:28`) instantiation markers.
- Containers: `BaseGraph` (`masfactory/components/graphs/base_graph.py:12-16`), `Graph` with internal entry/exit ports (`masfactory/components/graphs/graph.py:12`), `RootGraph` (`masfactory/components/graphs/root_graph.py:5`), `Loop` with internal `Controller` / `TerminateNode` (`masfactory/components/graphs/loop.py:16-17`, `masfactory/components/graphs/loop.py:102-125`).
- Execution units: `Agent` (`masfactory/components/agents/agent.py:103-121`), `SingleAgent` (`masfactory/components/agents/single_agent.py:11`), `DynamicAgent` overriding `instructions` at runtime from `instruction_key="instructions"` (`masfactory/components/agents/dynamic_agent.py:12-47`), `CustomNode` with six `forward` signatures (`masfactory/components/custom_node.py:9-30`).
- Routing: `BaseSwitch` (`masfactory/components/controls/base_switch.py:13`), `AgentSwitch` LLM-evaluated conditions (`masfactory/components/controls/agent_switch.py:7`), `LogicSwitch` boolean callables (`masfactory/components/controls/logic_switch.py:7`).
- Reuse: `ComposedGraph` and `NodeTemplate` plus built-ins `InstructorAssistantGraph` and `BrainstormingGraph` (01-overview.md:118); eleven ready-made topologies subclassing `Graph` (fan-out/sequential: `Vertical`, `VerticalSolverFirstDecision`, `AdjacencyMatrix`, `Horizontal`, `Brainstorming`) or `Loop` (iterative: `GeneratorVerifier`, `Hub`, `Mesh`, `InstructorAssistant`, `PingPong`, `VerticalDecision`) (`masfactory/components/composed_graph/vertical_graph.py:8`, `masfactory/components/composed_graph/horizontal_graph.py:8`, `masfactory/components/composed_graph/mesh_graph.py:21`, `masfactory/components/composed_graph/hub_graph.py:21`).
- Humans: `HumanChat` (`masfactory/components/human/human_chat.py:10`) and `HumanFileEdit` (`masfactory/components/human/human_file_edit.py:15`), each with a `*Visual` subclass (`masfactory/components/human/human_chat_visual.py:9`, `masfactory/components/human/human_file_edit_visual.py:11`).

Key queries over the abstraction (hook surface and scope plumbing), verbatim:

```python
class Node(ABC):
    """Base node type for MASFactory graphs.

    A node consumes attributes from an outer graph scope (via `pull_keys`), executes its core
    logic, and can push selected outputs back to the outer scope (via `push_keys`).

    Nodes also own inbound/outbound edges and expose a hook surface for instrumentation.
    """
```

```python
class BaseSwitch(Node, Generic[ConditionType]):
    """Base class for routing switches.

    A switch routes a message to selected out edges, and *closes* non-selected
    edges to avoid downstream nodes being blocked by open-but-unsent in-edges.
    ```

Node hook stages are `EXECUTE`, `FORWARD`, `BUILD`, `MESSAGE_AGGREGATE_IN` (`masfactory/core/node.py:36-40`); edge hooks are `SEND_MESSAGE` / `RECEIVE_MESSAGE` (`masfactory/core/edge.py:19-21`); message merging extends lists, updates dicts, appends scalars, and pairs conflicting scalars (`masfactory/core/node.py:11`).

## 4. LLM / External Service Integration

All provider access goes through the `Model` ABC whose `invoke()` returns `CONTENT` or `TOOL_CALL` plus an optional normalized `assistant_message`, validated against `ModelCapabilities` (`masfactory/adapters/model/base.py:11-32`).

| Adapter | Class | Notes |
|---|---|---|
| OpenAI | `OpenAIModel` | retries via `max_retries = kwargs.pop("max_retries", 3)` (`masfactory/adapters/model/openai.py:219`) |
| Legacy OpenAI | `LegacyOpenAIModel` | same retry default (`masfactory/adapters/model/legacy_openai.py:143`) |
| Anthropic | `AnthropicModel` (`masfactory/adapters/model/anthropic.py:81`) | system parts joined with `"\n\n"`; `generate_images` raises `NotImplementedError` (`masfactory/adapters/model/anthropic.py:290-294`) |
| Gemini | `GeminiModel` | image+pdf input (`masfactory/adapters/model/gemini.py:36-37`) |
| Atlas | `AtlasModel(LegacyOpenAIModel)` (`masfactory/adapters/model/atlas.py:6`) | `BASE_URL = "https://api.atlascloud.ai/v1"`, `DEFAULT_MODEL = "Qwen/Qwen3-235B-A22B-Instruct-2507"` (`masfactory/adapters/model/atlas.py:9-10`) |
| LiteLLM | `LiteLLMModel` | probes `supports_vision` / `supports_pdf_input` (`masfactory/adapters/model/litellm.py:80-90`); same retry default (`masfactory/adapters/model/litellm.py:248`) |

Required vs optional calls: no LLM call is required to install or import the package; every agent/model invocation is user-triggered. `Agent` defaults to `max_retries: int | None = 3` (`masfactory/components/agents/agent.py:121-233`); Atlas forces constructor `max_retries = 0` and uses `max_retries = 1` in `invoke` (`masfactory/adapters/model/atlas.py:21-38`). Optional extras: `pip install "masfactory[litellm]"` reaches 100+ providers through one LiteLLM adapter; Dify workflows import with `DifyCompileOptions(model_factory=litellm_model_from_dify)` from `masfactory.compatibility` (01-overview.md:215-232). Embedding and retrieval backends are also optional: seven `BaseEmbedder` implementations (`Tfidf`, `BagOfWords`, `SentenceTransformer`, `OpenAI`, `Anthropic`, `Hybrid`, `Simple`; `masfactory/utils/embedding.py:15-268`); integrations inject callables instead of hard dependencies (`MemoryOSMemory`, `masfactory/integrations/memoryos.py:10`; `UltraRAGRetriever`, `masfactory/integrations/ultrarag.py:10`).

| Env var | Used by |
|---|---|
| `OPENAI_API_KEY` | `OpenAIModel(api_key=...)` default `""` (01-overview.md:181-184; `applications/DMAD_MAS/model.py:1`) |
| `OPENAI_BASE_URL` / `BASE_URL` | `OpenAIModel(base_url=...)` fallback chain (01-overview.md:181-184) |
| `OPENAI_MODEL_NAME` | `OpenAIModel(model_name=...)` default `gpt-4o-mini` (01-overview.md:181-184) |
| `ATLASCLOUD_API_KEY` | `AtlasModel(api_key=os.environ["ATLASCLOUD_API_KEY"])` (01-overview.md:181-184) |
| `MASFACTORY_VISUALIZER_PORT` / `MASFACTORY_VISUALIZER_MODE` | injected into terminals and Python debug configs (`src/extension.ts:27`, `src/extension.ts:33`) |

Invoke settings merge `settings` over `_default_invoke_settings`, drop `None`, validate/coerce types, and rescale numerics (`masfactory/adapters/model/base.py:89-176`). Anthropic mapping is exact: `temperature: float [0.0, 1.0]`, `max_tokens: int`, `top_p: float [0.0, 1.0]`, `stop: list[str]`, `tool_choice: dict` (`masfactory/adapters/model/anthropic.py:128-134`).

## 5. The Vibe Graphing and Graph Execution Pipeline

Primary workflow: natural-language intent → AML document → compiled executable graph → invoked run with tracing (plus the equivalent declarative/imperative shortcut that skips intent compilation).

1. `VibeGraph.__init__` — `VibeGraph(Graph)` declares the intent-driven graph node (`masfactory/components/vibe/vibe_graph.py:49`).
2. `VibeWorkflow.build` — `VibeWorkflow`, a `NodeTemplate(Graph, ...)` chaining `role-assigner-graph` → `planner-graph` / `profile-graph` with `role_list` handoff edges (`masfactory/components/vibe/vibe_workflow/main.py:10-24`), assigns roles, plans topology, and designs agent profiles.
3. `compile_aml.compile` — `from .compiler import compile_aml` (`masfactory/components/vibe/vibe_graph.py:11`) lowers the AML 0.2 `AmlEdge(source, target, condition, condition_kind, keys)` / `AmlNode` documents (`masfactory/aml/v0_2/document.py:15-20`, `masfactory/aml/v0_2/document.py:24`; `SUPPORTED_AML_VERSIONS = ("0.2",)`, `masfactory/aml/versions.py:13-14`) into executable nodes/edges; `LegacyVibeGraph(VibeGraph)` (`masfactory/components/vibe/legacy_vibe_graph.py:56`) first converts legacy `.graph_design.json` caches to `.aml` siblings (`masfactory/components/vibe/legacy_vibe_graph.py:6-12`).
4. `Graph.build` / `RootGraph.__init__` — declarative `(name, NodeTemplate)` nodes and `(from, to[, keys])` edges materialize (`masfactory/components/graphs/graph.py:12`); imperative alternative uses `create_node()` / `create_edge()` plus `edge_from_entry` / `edge_to_exit` / `edge_from_controller` / `edge_to_controller` / `edge_to_terminate_node` construction commands (`src/parser/chainedCallParser.ts:8` documents the edge-creation method set the parser recognizes).
5. `RootGraph.invoke` — `RootGraph.invoke(input, attributes)` runs the top level (`masfactory/components/graphs/root_graph.py:5-25`); minimal form is `g.build()` then `out, _attrs = g.invoke({"query": ...})` (01-overview.md:177-205).
6. `Agent._forward` / `Model.invoke` — `Agent(Node)` (`masfactory/components/agents/agent.py:103`) wires model, tools, memories, retrievers, skills, and `RequestAssembler` (`masfactory/components/agents/request_context.py:32-33`), producing frozen `RequestContext(system_prompt, user_prompt, user_payload, messages, history_messages, selected_provider_blocks, tool_adapter)` (`masfactory/components/agents/request_context.py:16-29`); `Model.invoke()` returns `CONTENT` or `TOOL_CALL` (`masfactory/adapters/model/base.py:11-15`).
7. `ContextComposer.compose` — `ContextProvider.get_blocks()` / `HistoryProvider.get_messages()` → `ContextComposer(providers, history_providers, policy, renderer)` (`masfactory/adapters/context/composer.py:12-20`) → `DefaultContextPolicy` (provider order dominates, score sorts only within provider, cross-provider dedupe; `masfactory/adapters/context/policy.py:20`) → `DefaultContextRenderer` (single injected `CONTEXT` field as `[Context]` lines prefixed with `(provider_label)`; `masfactory/adapters/context/renderer.py:17-40`).
8. `RuntimeHub.publish` / `WebviewProvider.update` — runtime client emits node/flow/log events over the localhost WebSocket hub (`src/runtime/runtimeHub.ts:51`, `src/runtime/wsServer.ts:206`); `WebviewProvider` routes Python docs to `updateGraph` and JSON/JSONC/AML docs to `updateVibeDocument` (`src/documents/documentTracker.ts:14`, `src/webview/webviewProvider.ts:53`).

Compatibility branch: external ChatDev / Dify / LangFlow workflows are discovered as `ExternalNode(id, kind, label, raw)` / `ExternalEdge` into a `GraphBlueprint` framed by `ENTRY_TOKEN = "__masf_compat_entry__"` / `EXIT_TOKEN` sentinels (`masfactory/compatibility/common/blueprint.py:6-32`), then built and invoked with unchanged `build()` + `invoke()` semantics.

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `masfactory/__init__.py` | 62 | Declares `__version__ = "1.0.2"` (`masfactory/__init__.py:59`) and re-exports graphs, switches, agents, nodes, edges, templates, formatters, memories, retrievers, embedders, human nodes, skills (`masfactory/__init__.py:1-57`) |
| `masfactory/core/node.py` | head visible | Abstract `Node` base, `merge_message`, hook stages `EXECUTE` / `FORWARD` / `BUILD` / `MESSAGE_AGGREGATE_IN` (`masfactory/core/node.py:27`, `masfactory/core/node.py:11`, `masfactory/core/node.py:36-40`) |
| `masfactory/core/edge.py` | head visible | Single-message gated channel, `keys` default `{"message": ""}`, `SEND_MESSAGE` / `RECEIVE_MESSAGE` hooks (`masfactory/core/edge.py:12-21`, `masfactory/core/edge.py:22-34`) |
| `masfactory/core/gate.py` | short | `Gate` enum `OPEN` / `CLOSED` (`masfactory/core/gate.py:3-11`) |
| `masfactory/components/graphs/root_graph.py` | short | Top-level `RootGraph.invoke(input, attributes)` entry point (`masfactory/components/graphs/root_graph.py:5-25`) |
| `masfactory/components/graphs/loop.py` | head visible | Iterative container with `Controller` / `TerminateNode` and `max_iterations: int = 10` (`masfactory/components/graphs/loop.py:16-17`, `masfactory/components/graphs/loop.py:36`) |
| `masfactory/components/agents/agent.py` | head visible | Full graph-node agent wiring model/tools/memories/retrievers/skills/`RequestAssembler`, `max_retries=3` (`masfactory/components/agents/agent.py:103-121`) |
| `masfactory/adapters/model/base.py` | head visible | `Model` ABC, `CONTENT` / `TOOL_CALL` variants, capability flags, settings merge (`masfactory/adapters/model/base.py:11-32`, `masfactory/adapters/model/base.py:89-176`) |
| `masfactory/adapters/memory.py` | head visible | Stateful `Memory` (`insert`/`update`/`delete`/`reset`/`get_blocks`); `HistoryMemory` (`top_k=10`, `memory_size=1000`) vs `VectorMemory` (`query_threshold=0.8`) (`masfactory/adapters/memory.py:13-22`, `masfactory/adapters/memory.py:55-83`, `masfactory/adapters/memory.py:150-162`) |
| `masfactory/adapters/context/composer.py` | short | `ContextComposer(providers, history_providers, policy, renderer)` pipeline (`masfactory/adapters/context/composer.py:12-20`) |
| `masfactory/components/vibe/vibe_graph.py` | short | `VibeGraph(Graph)` intent-to-graph node with `compile_aml` (`masfactory/components/vibe/vibe_graph.py:11-49`) |
| `masfactory/aml/v0_2/document.py` | short | AML 0.2 `AmlEdge` / `AmlNode` document schema (`masfactory/aml/v0_2/document.py:9-24`) |
| `masfactory/compatibility/common/blueprint.py` | short | `ExternalNode` / `ExternalEdge` / `GraphBlueprint` with entry/exit sentinels (`masfactory/compatibility/common/blueprint.py:6-32`) |
| `masfactory/visualizer/ws.py` | short | Minimal raw-socket WebSocket (`WsFrame`, `ws_handshake`) to the VS Code extension (`masfactory/visualizer/ws.py:11-24`) |
| `masfactory-visualizer/src/extension.ts` | head visible | Extension activation: Tree-sitter init, `RuntimeHub` start, env injection, command/view registration (`src/extension.ts:17`, `src/extension.ts:33`, `src/extension.ts:52-96`) |
| `masfactory-visualizer/src/runtime/runtimeHub.ts` | head visible | Localhost WebSocket hub, session snapshots, bounded histories, debug-PID promotion (`src/runtime/runtimeHub.ts:51`, `src/runtime/runtimeHub.ts:56`, `src/runtime/runtimeHub.ts:122`) |
| `masfactory-visualizer/src/parser/parser.ts` | head visible | `GraphParser` static Python-graph parser with component cache (`src/parser/parser.ts:113-120`) |
| `masfactory-visualizer/src/webview/webviewProvider.ts` | head visible | Webview host multiplexing panel/sidebar/editor surfaces, `updateGraph` / `updateVibeDocument` routing (`src/webview/webviewProvider.ts:37-97`) |
| `docs/src/api_reference.md` | 2058 | Complete v1.0.2 class/method reference (`docs/src/api_reference.md:1`, `docs/src/api_reference.md:906`) |
| `requirements.txt` | 101 | Pinned `==` Python dependency set including model clients and transport (`requirements.txt:1-101`) |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `openai` | `==1.98.0` | OpenAI / compatible-endpoint model client (`requirements.txt:50-51`) |
| `anthropic` | `==0.60.0` | Anthropic model client (`requirements.txt:6`) |
| `google-genai` | `==1.28.0` | Gemini model client |
| `pydantic` | `==2.11.7` | Data validation |
| `pydantic-core` | `==2.33.2` | Pydantic runtime core |
| `tiktoken` | `==0.12.0` | Tokenization / token accounting |
| `websockets` | `==15.0.1` | Visualizer runtime bridge transport |
| `aiohttp` | `==3.13.3` | Async HTTP transport |
| `typer` | `==0.24.1` | CLI construction |
| `fire` | `==0.7.1` | CLI construction |
| `spacy` | `==3.8.11` | NLP pipeline |
| `numpy` | `==2.2.6` (`python_full_version < '3.11'`), `==2.3.2` (`>= '3.11'`) | Numeric compute, version-conditional pins |
| `pandas` | `==2.3.3` / `==3.0.1` | Tabular data, version-conditional pins |
| `vitepress` | `^2.0.0-alpha.12` | Docs site generator, devDependency with scripts `docs:dev`, `docs:build`, `docs:preview` (`docs/package.json:2`, `docs/package.json:5`) |

Python runtime pin: `3.10` (`.python-version:1`); README requirement is Python `>= 3.10` (`README.zh.md:148-149`). VS Code engine for the extension: `engines.vscode: ^1.75.0`, extension `version: 1.0.4` (`package.json:14`).

## 8. CLI / Usage Surface

Entry points:

- Python package: `pip install -U masfactory`, then `python -c "from importlib.metadata import version; print('masfactory version:', version('masfactory'))"` and `python -c "from masfactory import RootGraph, Graph, Loop, Agent, CustomNode; print('import ok')"` (01-overview.md:142-151; `README.zh.md:146-159`).
- VS Code extension: search Marketplace for `MASFactory Visualizer`, then Activity Bar → **MASFactory Visualizer** → **Graph Preview**, or Command Palette `MASFactory Visualizer: Start Graph Preview` / `MASFactory Visualizer: Open Graph in Editor Tab` (01-overview.md:159-169), backed by commands `masfactory-visualizer.start` and `masfactory-visualizer.openInEditor` plus Activity Bar container `masfactoryVisualizer` with `Graph Preview` webview (`package.json:28`, `package.json:74`, `package.json:83`).
- Application runners (representative): `python -m applications.chatdev.workflow.main --task "Develop a basic Gomoku game." --name "Gomoku"`; `python -m applications.chatdev_lite.workflow.main ...`; `python -m applications.chatdev_lite_vibegraph.main --task "Write a Ping-Pong (Pong) game." --name "PingPong"`; `python -m applications.vibegraph_demo.main`; `python applications/agentverse/tasksolving/pythoncalculator/run.py --task "..."`; `python applications/camel/main.py "Create a sample adder by using python"` (`README.zh.md:300-320`).

Selected application commands:

| Command | Key flags |
|---|---|
| `applications/DMAD_MAS/main.py` | `--dataset` (default `ScienceQA`), `--num_items` (default `-1` = all) (`applications/DMAD_MAS/main.py:15-16`) |
| `applications/chatdev/workflow/main.py` | `--org` (`DefaultOrganization`), `--task`, `--name`, `--model` (`gpt-4o-mini`), `--api_key` / `--base_url` (`applications/chatdev/workflow/main.py:13`) |
| `applications/lats/main.py` | `--dataset`, `--max_iters`, `--number_of_tests`, `--limit` (`0` = all), `--print-code`, `--log` (`applications/lats/main.py:54`) |
| `applications/mapcoder/main.py` | `--dataset` (required), `--limit` (`10`), `--k` (`3`), `--t` (`3`), `--language` (`Python3`), `--verbose` (`applications/mapcoder/main.py:58`) |
| `applications/hugggpt2/main.py` | positional `user_input` + `--config` (default `config.yaml`) (`applications/hugggpt2/main.py:33`) |
| `applications/vibegraph_demo/main.py` | `--task`, `--name` (`VibeGraphDemo`), `--org`, `--model`, `--api_key` / `--base_url`, `--build_model` / `--build_api_key` / `--build_base_url` (`applications/vibegraph_demo/main.py:30`) |

| Env var | Required? | Meaning |
|---|---|---|
| `OPENAI_API_KEY` | Yes for OpenAI paths (default `""`) | Model authentication |
| `OPENAI_BASE_URL` / `BASE_URL` | No | Endpoint override |
| `OPENAI_MODEL_NAME` | No (default `gpt-4o-mini`) | Model selection |
| `ATLASCLOUD_API_KEY` | Yes for Atlas paths | Atlas authentication |
| `MASFACTORY_VISUALIZER_PORT` / `MASFACTORY_VISUALIZER_MODE` | No (auto-injected) | Runtime-to-extension routing; `MODE=debug` under debuggers |

| Config surface | Format | Role |
|---|---|---|
| `PhaseConfig.json` / `RoleConfig.json` / `ChatChainConfig.json` | JSON | ChatDev-family phase/role/chain definitions (`applications/chatdev/assets/config/PhaseConfig.json:1`) |
| `assets/build_instructions/*.txt` | text | VibeGraph phase briefs consumed by `workflow.py` (`applications/chatdev_lite_vibegraph/assets/build_instructions/coding_phase.txt:1`) |
| `assets/cache/*.aml` / `*.graph_design.json` | AML / JSON | Build caches; legacy JSON bridged to `.aml` siblings |
| `agentverse/assets/configs/*.yaml` | YAML | AgentVerse task configs, e.g. `cnt_agents=4`, `max_turn=3`, `decision_maker.type=brainstorming` (`applications/agentverse/assets/configs/brainstorming.yaml:1`) |
| `.aml` language | XML-ish | AML graph documents with `<!-- -->` block comments (`language-configuration-aml.json:2`) |

## 9. Extensibility Points

- New execution logic: subclass `Node` (`masfactory/core/node.py:27`) or wrap a callable in `CustomNode` supporting six `forward` signatures (`masfactory/components/custom_node.py:9-30`); reuse via `NodeTemplate` with `Shared` / `Factory` markers (`masfactory/core/node_template.py:17-28`).
- New topology: subclass `Graph` (`masfactory/components/graphs/graph.py:12`) for fan-out/sequential patterns or `Loop` (`masfactory/components/graphs/loop.py:16`) for iterative patterns; see `VerticalGraph` (`masfactory/components/composed_graph/vertical_graph.py:8`) and `MeshGraph`/`HubGraph` composites (`masfactory/components/composed_graph/mesh_graph.py:12-21`, `masfactory/components/composed_graph/hub_graph.py:21`).
- New routing: subclass `BaseSwitch` (`masfactory/components/controls/base_switch.py:13`); use `AgentSwitch` (`masfactory/components/controls/agent_switch.py:7`) for LLM-judged branches or `LogicSwitch` (`masfactory/components/controls/logic_switch.py:7`) for predicate branches.
- New model provider: subclass `Model` and implement `invoke()` returning `CONTENT` / `TOOL_CALL` (`masfactory/adapters/model/base.py:11-32`); declare `image_input` / `pdf_input` capabilities (`masfactory/adapters/model/base.py:22-23`).
- New memory: subclass `Memory` implementing `insert` / `update` / `delete` / `reset` plus `get_blocks` (`masfactory/adapters/memory.py:13-22`); history-style state should implement `HistoryProvider.get_messages()` instead since `HistoryMemory.get_blocks()` returns `[]` (`masfactory/adapters/memory.py:79-83`).
- New retrieval: subclass `Retrieval` (`masfactory/adapters/retrieval.py:16`); variants are `VectorRetriever` (`masfactory/adapters/retrieval.py:37`), `FileSystemRetriever` (`masfactory/adapters/retrieval.py:99`), `SimpleKeywordRetriever` (`masfactory/adapters/retrieval.py:206`).
- External context/tools: wrap a `call(query, top_k)` function in `MCP` with per-field key mapping (`masfactory/adapters/mcp.py:19-52`); expose callables through `ToolAdapter.call(name, arguments)` (`masfactory/adapters/tool_adapter.py:6-28`).
- Agent variants: extend `Agent` (`masfactory/components/agents/agent.py:103`) for in-graph agents, `SingleAgent` (`masfactory/components/agents/single_agent.py:11`) for direct invocation, or `DynamicAgent` (`masfactory/components/agents/dynamic_agent.py:12-47`) for per-message instruction override.
- Skills: author Anthropic-style `SKILL.md` packages loaded via `load_skill(path)` (`masfactory/skills/loader.py:74`) / `load_skills(paths)` (`masfactory/skills/loader.py:141`) into `Skill` / `SkillSet` (`masfactory/skills/skill_set.py:9`).
- Instrumentation: register/dispatch via `HookManager` keyed by `hook_key` and `HookStage` with the `masf_hook(stage_obj)` decorator (`masfactory/utils/hook.py:7`, `masfactory/utils/hook.py:41-54`); token accounting via `TokenCounter` / `TokenUsageTracker` (`masfactory/adapters/token_usage_tracker.py:20-318`).
- External workflow support: add importers under `masfactory/compatibility/` emitting `ExternalNode` / `ExternalEdge` / `GraphBlueprint` (`masfactory/compatibility/common/blueprint.py:6-32`); existing coverage is ChatDev (`masfactory/compatibility/chatdev/`), Dify (`masfactory/compatibility/dify/`), LangFlow (`masfactory/compatibility/langflow/`).
- Visualizer: extend the static parser via feature flags `builderFunctions`, `declarativeGraphs`, `nodeTemplates`, `composedGraphInstances` (`src/parser/features.ts:20`) or add `GraphType` entries (`src/parser/types.ts:8`); add runtime/webview message types in `src/shared/runtimeProtocol.ts:1` and `src/shared/webviewProtocol.ts:6`.

## 10. Limitations and Gotchas

- **AML is version-locked to 0.2.** `SUPPORTED_AML_VERSIONS = ("0.2",)` (`masfactory/aml/versions.py:13-14`); documents outside 0.2 have no supported path in the analyzed tree.
- **`HistoryMemory.get_blocks()` returns `[]` by design.** History travels via `HistoryProvider.get_messages()`, not injected blocks (`masfactory/adapters/memory.py:79-83`); code that only reads `get_blocks()` silently misses conversation history.
- **`Agent` defaults `pull_keys` / `push_keys` to `{}` / `{}`, unlike other nodes.** The guides explicitly warn about this asymmetry (`docs/src/examples/attributes.md:17`, `docs/src/examples/attributes.md:27`); agents inherit no outer attributes unless configured.
- **`Edge` congests on a second in-flight message.** An `Edge` buffers at most one message (`masfactory/core/edge.py:12-21`) and the reference documents `RuntimeError` on congested send / uncongested receive plus `KeyError` on missing keys (`docs/src/api_reference.md:106`, `docs/src/api_reference.md:131`).
- **Atlas retry behavior differs from other adapters.** Atlas forces constructor `max_retries = 0` and uses `max_retries = 1` in `invoke` (`masfactory/adapters/model/atlas.py:21-38`) versus the `max_retries = 3` default elsewhere (`masfactory/adapters/model/openai.py:219`).
- **Visualizer protocol rejects newer versions.** Missing or `<=1` accepted; newer `protocolVersion` throws `Unsupported protocolVersion` (`src/shared/protocolVersion.ts:1`).
- **Static preview only understands a fixed edge-construction vocabulary.** Recognized methods are `create_edge`, `edge_from_entry`, `edge_to_exit`, `edge_from_controller`, `edge_to_controller`, `edge_to_terminate_node` (`src/parser/chainedCallParser.ts:8`); non-standard construction helpers need `builderFunctions` expansion or they will not render.
- **Chunk-truncated tails limit claims.** Twenty-three `masfactory/` source tails and most large Visualizer UI bodies are elided in the wiki chunks; statements above use only visible heads (02-masfactory.md truncation note; `src` UI truncation note).

## 11. How It Compares to Alternatives

- **LangGraph:** code framework for complex multi-agent systems with high flexibility and extensibility but higher entry barrier, DSL learning, and development cost — the same category MASFactory is placed in (01-overview.md:83-89). MASFactory adds Vibe Graphing intent-to-graph generation and a unified Visualizer on top of comparable `Node` / `Edge` composition.
- **AutoGen:** same code-framework trade-off (flexible, costly to learn and build) in the wiki comparison (01-overview.md:83-89). MASFactory differentiates with declarative-plus-imperative authoring, reusable `ComposedGraph` / `NodeTemplate` blocks, and AML serialization for portability.
- **Dify:** low-code workflow platform that lowers the development barrier but still relies on manual orchestration (01-overview.md:83-89). MASFactory both competes in this space and absorbs it: Dify workflows can be imported via `DifyCompileOptions` and compiled like native graphs.
- **ChatDev2 (DevAll) / Coze:** ChatDev2 appears in both the code-framework and low-code rows; Coze appears in the low-code row (01-overview.md:83-89). MASFactory reproduces ChatDev-style phased software-company pipelines as native applications (`applications/chatdev/`, `applications/chatdev_lite/`, `applications/chatdev_lite_vibegraph/`) while `chatdev_lite_vibegraph` replaces hand-wired phases with build-instruction-driven generation (`applications/chatdev/workflow/main.py:8`, `applications/chatdev_lite_vibegraph/workflow.py:1`).

Positioning: MASFactory is the only entry the wiki places in all three rows — code framework, low-code platform, and Vibe Graphing orchestration — with the claim that humans describe needs and refine designs through dialogue rather than coding or dragging nodes (01-overview.md:83-89).

## Appendix: Selected Code Snippets

1. Execution skeleton — `Node` base (`masfactory/core/node.py:27-44`):

```python
class Node(ABC):
    """Base node type for MASFactory graphs.

    A node consumes attributes from an outer graph scope (via `pull_keys`), executes its core
    logic, and can push selected outputs back to the outer scope (via `push_keys`).

    Nodes also own inbound/outbound edges and expose a hook surface for instrumentation.
    """
```

2. Message channel — `Edge` (`masfactory/core/edge.py:12-21`):

```python
class Edge:
    """Directed message channel between two nodes.

    An `Edge` buffers at most one in-flight message at a time. It can be opened/closed via a
    gate, and it becomes *congested* when a message is pending consumption by the receiver.
    """
```

3. Minimal two-stage workflow — `RootGraph` construction and invocation (01-overview.md:177-205):

```python
g = RootGraph(
    name="qa_two_stage",
    nodes=[
        ("analyze", BaseAgent(instructions="You are a problem analysis expert.", prompt_template="User question: {query}")),
        ("answer", BaseAgent(instructions="You are a solution expert. Provide the final answer based on the analysis.", prompt_template="Question: {query}\nAnalysis: {analysis}")),
    ],
    edges=[
        ("entry", "analyze", {"query": "User question"}),
        ("analyze", "answer", {"query": "Original question", "analysis": "Analysis result"}),
        ("answer", "exit", {"answer": "Final answer"}),
    ],
)
g.build()
out, _attrs = g.invoke({"query": "I want to learn Python. Where should I start?"})
print(out["answer"])
```

4. Extension host wiring — `RuntimeHub` start and env injection (`src/extension.ts:66-75`):

```ts
const treeSitterInitPromise = initTreeSitter(context.extensionPath);
const runtimeHub = new RuntimeHub();
context.subscriptions.push(runtimeHub);
void runtimeHub.start().then(() => {
    const port = runtimeHub.getPort();
    if (port) {
        context.environmentVariableCollection.replace('MASFACTORY_VISUALIZER_PORT', String(port));
    }
});
```
