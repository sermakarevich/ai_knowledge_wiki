> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# masfactory
**In one sentence:** `masfactory/` is the core Python package (v1.0.2) that implements the Node/Edge graph runtime, LLM agents, composable multi-agent graphs, model/memory/retrieval adapters, AML graph serialization, and Visualizer tracing in one import surface.
## Key points
- `masfactory/__init__.py` declares `__version__ = "1.0.2"` and re-exports the whole framework surface — graphs, switches, `Loop`, model adapters, `Agent`/`SingleAgent`/`DynamicAgent`, `Node`/`Edge`, templates, message formatters, memories, retrievers, embedders, human nodes, and skills — through a single `__all__` list (`masfactory/__init__.py:59`, `masfactory/__init__.py:1-57`, `masfactory/__init__.py:61`).
- The execution skeleton is `Node` (pulls outer-scope attributes via `pull_keys`, pushes results back via `push_keys`), `Edge` (buffers at most one in-flight message, gated, with congestion), `Gate` (`OPEN`/`CLOSED`), and `BaseGraph` (both a `Node` and a container of child nodes/edges); `Graph` adds internal entry/exit ports, and `RootGraph.invoke(input, attributes)` is the user-facing entry point (`masfactory/core/node.py:27-33`, `masfactory/core/edge.py:12-21`, `masfactory/core/gate.py:3-11`, `masfactory/components/graphs/base_graph.py:12-16`, `masfactory/components/graphs/graph.py:12`, `masfactory/components/graphs/root_graph.py:5`, `masfactory/components/graphs/root_graph.py:30`).
- All provider access goes through the `Model` ABC whose `invoke()` returns `CONTENT` or `TOOL_CALL` plus an optional normalized `assistant_message`, validated against `ModelCapabilities` (`image_input`/`pdf_input` plus per-modality source sets); six adapters ship — OpenAI, LegacyOpenAI, Anthropic, Gemini, Atlas, LiteLLM — with Atlas pinning `https://api.atlascloud.ai/v1` and default model `Qwen/Qwen3-235B-A22B-Instruct-2507` (`masfactory/adapters/model/base.py:11-32`, `masfactory/adapters/model/__init__.py:1-7`, `masfactory/adapters/model/atlas.py:6-10`).
- Context flows through one pipeline — `ContextProvider.get_blocks()` / `HistoryProvider.get_messages()` → `ContextComposer` (`providers`, `history_providers`, `policy`, `renderer`) → `DefaultContextPolicy` (provider order dominates, score sorts only within a provider, cross-provider dedupe) → `DefaultContextRenderer` (injects a single `CONTEXT` field rendered as `[Context]` lines prefixed with `(provider_label)`) — without introducing a new chat-message class (`masfactory/adapters/context/provider.py:8-21`, `masfactory/adapters/context/composer.py:12-20`, `masfactory/adapters/context/policy.py:20`, `masfactory/adapters/context/renderer.py:17-40`, `masfactory/adapters/context/__init__.py:1`).
- `Memory` is the stateful read/write side (`insert`/`update`/`delete`/`reset` plus `get_blocks`, with `passive`/`active` flags): `HistoryMemory` (`CONVERSATION_HISTORY`, `top_k=10`, `memory_size=1000`) travels via `get_messages()` and returns `[]` from `get_blocks()`, while `VectorMemory` (`SEMANTIC_KNOWLEDGE`, `query_threshold=0.8`) filters embedding cosine-similarity matches; read-only `Retrieval` has `VectorRetriever`/`FileSystemRetriever`/`SimpleKeywordRetriever` variants and `MCP`/`ToolAdapter` wrap user-supplied callables (`masfactory/adapters/memory.py:13-22`, `masfactory/adapters/memory.py:55-83`, `masfactory/adapters/memory.py:150-162`, `masfactory/adapters/retrieval.py:16-20`, `masfactory/adapters/mcp.py:9-32`, `masfactory/adapters/tool_adapter.py:6-28`).
- `Agent` (a `Node` wiring model, tools, memories, retrievers, skills, and `RequestAssembler`, default `max_retries=3`) comes in three flavors — full `Agent`, directly-invokable `SingleAgent`, and `DynamicAgent` which overrides `instructions` at runtime from the `instruction_key="instructions"` input field — while routing uses `BaseSwitch` (closes non-selected edges), `AgentSwitch` (LLM-evaluated conditions), and `LogicSwitch` (boolean callables) (`masfactory/components/agents/agent.py:103-121`, `masfactory/components/agents/single_agent.py:11`, `masfactory/components/agents/dynamic_agent.py:12-47`, `masfactory/components/controls/base_switch.py:13`, `masfactory/components/controls/agent_switch.py:7`, `masfactory/components/controls/logic_switch.py:7`).
- Eleven ready-made topologies subclass `Graph` (fan-out/sequential: `Vertical`, `VerticalSolverFirstDecision`, `AdjacencyMatrix`, `Horizontal`, `Brainstorming`) or `Loop` (iterative: `GeneratorVerifier`, `Hub`, `Mesh`, `InstructorAssistant`, `PingPong`, `VerticalDecision`), with `Loop` contributing an internal `Controller`/`TerminateNode` pair and `max_iterations=10` (`masfactory/components/composed_graph/vertical_graph.py:8`, `masfactory/components/composed_graph/horizontal_graph.py:8`, `masfactory/components/composed_graph/mesh_graph.py:21`, `masfactory/components/composed_graph/hub_graph.py:21`, `masfactory/components/composed_graph/adjacency_matrix_graph.py:10`, `masfactory/components/composed_graph/brainstorming_graph.py:9`, `masfactory/components/composed_graph/generator_verifier_graph.py:13`, `masfactory/components/composed_graph/instructor_assistant_graph.py:11`, `masfactory/components/composed_graph/ping_pong_graph.py:9`, `masfactory/components/composed_graph/vertical_decision_graph.py:9`, `masfactory/components/composed_graph/vertical_solver_first_decision_graph.py:9`, `masfactory/components/graphs/loop.py:16` with `max_iterations: int = 10` default (`masfactory/components/graphs/loop.py:36`).
- Intent-to-graph runs on AML 0.2 only (`SUPPORTED_AML_VERSIONS = ("0.2",)` with `AmlEdge`/`AmlNode` documents): `VibeGraph` (a `Graph`) compiles natural language through `compile_aml` plus the `VibeWorkflow` role-assigner → planner → profile-designer chain, `LegacyVibeGraph` bridges legacy `.graph_design.json` caches to `.aml`, and ChatDev/Dify/LangFlow importers funnel external workflows through `ExternalNode`/`ExternalEdge`/`GraphBlueprint` (`masfactory/aml/versions.py:13-14`, `masfactory/aml/v0_2/document.py:9-24`, `masfactory/components/vibe/vibe_graph.py:11-49`, `masfactory/components/vibe/legacy_vibe_graph.py:12`, `masfactory/components/vibe/legacy_vibe_graph.py:56`, `masfactory/components/vibe/vibe_workflow/main.py:10`, `masfactory/compatibility/common/blueprint.py:6-32`).
---
## Package entry point
`masfactory/__init__.py` (62 lines, `__version__ = "1.0.2"` at `masfactory/__init__.py:59`) re-exports the graph skeleton, components, and protocol adapters (`masfactory/__init__.py:1-57`):

```
from .components.graphs.base_graph import BaseGraph
from .components.graphs.graph import Graph
from .components.controls.logic_switch import LogicSwitch
from .components.controls.base_switch import BaseSwitch
from .components.graphs.loop import Loop
from .components.controls.agent_switch import AgentSwitch
from .components.custom_node import CustomNode
from .components.agents.agent import Agent
from .components.agents.single_agent import SingleAgent
from .core.node import Node
from .core.edge import Edge
```

The adapters subpackage describes itself as `"""MASFactory model/memory/tool adapters."""` (`masfactory/adapters/__init__.py:1`).

## Core runtime: Node, Edge, Gate, templates
`Node` is the abstract base of everything executable (`masfactory/core/node.py:27`):

```
class Node(ABC):
    """Base node type for MASFactory graphs.

    A node consumes attributes from an outer graph scope (via `pull_keys`), executes its core
    logic, and can push selected outputs back to the outer scope (via `push_keys`).

    Nodes also own inbound/outbound edges and expose a hook surface for instrumentation.
    """
```

`merge_message(input, message)` (`masfactory/core/node.py:11`) merges incoming messages by extending lists, updating dicts, appending scalars to lists, and pairing conflicting scalars into `[input_val, message_val]`. Node hook stages are `EXECUTE`, `FORWARD`, `BUILD`, `MESSAGE_AGGREGATE_IN` (`masfactory/core/node.py:36-40`).

`Edge` is the directed channel (`masfactory/core/edge.py:12-21`):

```
class Edge:
    """Directed message channel between two nodes.

    An `Edge` buffers at most one in-flight message at a time. It can be opened/closed via a
    gate, and it becomes *congested* when a message is pending consumption by the receiver.
    """
```

`Edge.__init__(sender, receiver, keys=None)` defaults `keys` to `{"message": ""}` — only listed fields are forwarded (`masfactory/core/edge.py:22-34`). Edge hooks are `SEND_MESSAGE` / `RECEIVE_MESSAGE` (`masfactory/core/edge.py:19-21`).

`Gate` is a two-state enum (`masfactory/core/gate.py:3-11):

```
class Gate(Enum):
    """
    Execution gate state for nodes and edges.

    - `CLOSED`: excluded from current execution.
    - `OPEN`: participates in current execution.
    """
```

`NodeTemplate` (`masfactory/core/node_template.py:250`) instantiates nodes from declarative configs, with `Shared` (share one dependency instance across node instances, `masfactory/core/node_template.py:17-24`) and `Factory` (fresh object per instantiation, `masfactory/core/node_template.py:28`) marker wrappers plus `template_defaults` / `template_overrides` (and `_for` variants) scoping helpers (`masfactory/__init__.py:28-36`).

## Core messages and multimodal fields
Six formatters are exported (`masfactory/core/message/__init__.py:1-17`):

| Formatter | Base | Source |
|---|---|---|
| `JsonMessageFormatter` | `StatelessFormatter` | `masfactory/core/message/json.py:70` |
| `LenientJsonMessageFormatter` | (json module) | `masfactory/core/message/__init__.py:2` |
| `MarkdownMessageFormatter` | `StatelessFormatter` | `masfactory/core/message/markdown.py:7` |
| `ParagraphMessageFormatter` | `StatelessFormatter` | `masfactory/core/message/paragraph.py:5` |
| `TaggedFieldMessageFormatter` | `StatefulFormatter` | `masfactory/core/message/tagged.py:10` |
| `TwinsFieldTextFormatter` | `StatefulFormatter` | `masfactory/core/message/twins.py:6` |

The formatter base is `MessageFormatter(ABC)` (`masfactory/core/message/base.py:71`). Multimodal payloads use `FieldSpec` declarations (`masfactory/core/multimodal.py:32`) carried as `MediaMessageBlock` / `TextMessageBlock` (`masfactory/core/multimodal.py:215`), re-exported with `ImageAsset`, `PdfAsset`, `FieldModality` (`masfactory/__init__.py:57`).

## Model adapters
`Model` wraps a provider client behind one `invoke()` API (`masfactory/adapters/model/base.py:32`):

```
class Model(ABC):
    """Base interface for model adapters.

    A `Model` wraps a provider client (OpenAI / Anthropic / Gemini) and exposes a unified
    `invoke()` API for chat-style requests with optional tool calling.
    """
```

Response variants are `CONTENT = "content"` and `TOOL_CALL = "tool_call"` (`masfactory/adapters/model/base.py:11-15`); adapters also return an optional provider-normalized `assistant_message` to append before tool results (`masfactory/adapters/model/base.py:198-219`). Capabilities default to no multimodal input (`image_input: bool = False`, `pdf_input: bool = False`, `masfactory/adapters/model/base.py:22-23`); per-provider declarations override them, e.g. Anthropic and OpenAI declare `image_input=True, pdf_input=True` (`masfactory/adapters/model/anthropic.py:95-96`, `masfactory/adapters/model/openai.py:39-40`), LegacyOpenAI declares `image_input=True, pdf_input=False` (`masfactory/adapters/model/legacy_openai.py:37-38`), and LiteLLM probes `supports_vision` / `supports_pdf_input` from model info (`masfactory/adapters/model/litellm.py:80-90`).

| Adapter | Class | Notes |
|---|---|---|
| OpenAI | `OpenAIModel` | retries via `max_retries = kwargs.pop("max_retries", 3)` (`masfactory/adapters/model/openai.py:219`) |
| Legacy OpenAI | `LegacyOpenAIModel` | same retry default (`masfactory/adapters/model/legacy_openai.py:143`) |
| Anthropic | `AnthropicModel` (`masfactory/adapters/model/anthropic.py:81`) | official SDK; system parts joined with `"\n\n"`; `generate_images` raises `NotImplementedError` (`masfactory/adapters/model/anthropic.py:290-294`) |
| Gemini | `GeminiModel` | image+pdf input (`masfactory/adapters/model/gemini.py:36-37`) |
| Atlas | `AtlasModel(LegacyOpenAIModel)` (`masfactory/adapters/model/atlas.py:6`) | `BASE_URL = "https://api.atlascloud.ai/v1"`, `DEFAULT_MODEL = "Qwen/Qwen3-235B-A22B-Instruct-2507"` (`masfactory/adapters/model/atlas.py:9-10`); constructor forces `max_retries = 0`, `invoke` uses `max_retries = 1` (`masfactory/adapters/model/atlas.py:21-38`) |
| LiteLLM | `LiteLLMModel` | same retry default (`masfactory/adapters/model/litellm.py:248`) |

Invoke settings are merged (`settings` over `_default_invoke_settings`), `None` values dropped, types validated/coerced, and numeric values rescaled from the default section to the provider section (`masfactory/adapters/model/base.py:89-176`). The Anthropic mapping is exact (`masfactory/adapters/model/anthropic.py:128-134`):

| Setting | Type | Section |
|---|---|---|
| `temperature` | `float` | `[0.0, 1.0]` |
| `max_tokens` | `int` | — |
| `top_p` | `float` | `[0.0, 1.0]` |
| `stop` | `list[str]` | — |
| `tool_choice` | `dict` | — |

## Memory, retrieval, and the context pipeline
`Memory` is long-lived and stateful (`masfactory/adapters/memory.py:13-22`):

```
class Memory(ContextProvider, ABC):
    """Base interface for memory backends.

    Memory is a long-lived stateful adapter that can both:
    - write: record information during a run (insert/update/delete/reset)
    - read: provide structured context blocks via `get_blocks(...)`
    """
```

| Backend | Class | Defaults |
|---|---|---|
| Conversation history | `HistoryMemory(Memory, HistoryProvider)` (`masfactory/adapters/memory.py:55-58`) | `top_k=10`, `memory_size=1000`, `context_label="CONVERSATION_HISTORY"`, `merge_historical_media=True` (`masfactory/adapters/memory.py:62-66`) |
| Semantic memory | `VectorMemory(Memory)` (`masfactory/adapters/memory.py:150`) | `top_k=10`, `query_threshold=0.8`, `memory_size=20`, `context_label="SEMANTIC_KNOWLEDGE"`, `passive=True, active=False` (`masfactory/adapters/memory.py:156-162`) |

`HistoryMemory.get_blocks()` returns `[]` — history travels via `HistoryProvider.get_messages()`, not injected blocks (`masfactory/adapters/memory.py:79-83`).

`Retrieval` is the read-only RAG side (`masfactory/adapters/retrieval.py:16`): `"""Read-only retrieval interface for external context (RAG)."""` with `VectorRetriever` (`masfactory/adapters/retrieval.py:37`, label `VECTOR_RETRIEVER`, `masfactory/adapters/retrieval.py:46`), `FileSystemRetriever` (`masfactory/adapters/retrieval.py:99`, label `FILESYSTEM_RETRIEVER`, `masfactory/adapters/retrieval.py:110`), and `SimpleKeywordRetriever` (`masfactory/adapters/retrieval.py:206`, label `KEYWORD_RETRIEVER`, `masfactory/adapters/retrieval.py:213`).

`MCP` maps foreign items into `ContextBlock` through a user-supplied `call(query, top_k)` plus per-field key mapping (`text_key`, `uri_key`, `chunk_id_key`, `score_key`, `title_key`, `metadata_key`, `dedupe_key_key`; `masfactory/adapters/mcp.py:19-52`). `ToolAdapter` exposes Python callables as LLM tool definitions with `call(name, arguments)` dispatch (`masfactory/adapters/tool_adapter.py:6-22`). Token accounting lives in `TokenCounter(ABC)` / `TokenUsageTracker` (`masfactory/adapters/token_usage_tracker.py:20-318`).

## Graphs, loops, and switches
`BaseGraph` is both container and node (`masfactory/components/graphs/base_graph.py:12-16`); `Graph` nests with declarative `(name, NodeTemplate)` nodes and `(from, to[, keys])` edges (`masfactory/components/graphs/graph.py:12`); `RootGraph.invoke(input, attributes)` runs the top level (`masfactory/components/graphs/root_graph.py:5-25`); `Loop` iterates through internal `Controller`/`TerminateNode` nodes (`masfactory/components/graphs/loop.py:16-17`, defined at `masfactory/components/graphs/loop.py:102-125`) with `max_iterations: int = 10` (`masfactory/components/graphs/loop.py:36`); `InternalGraphNode` backs `EntryNode`, `ExitNode`, `Controller`, `TerminateNode` (`masfactory/components/graphs/internal_nodes.py:4`).

Routing switches (`masfactory/components/controls/base_switch.py:13`):

```
class BaseSwitch(Node, Generic[ConditionType]):
    """Base class for routing switches.

    A switch routes a message to selected out edges, and *closes* non-selected
    edges to avoid downstream nodes being blocked by open-but-unsent in-edges.
    ```

`AgentSwitch(BaseSwitch[str])` binds each out-edge to a natural-language condition evaluated by a model (`masfactory/components/controls/agent_switch.py:7`); `LogicSwitch` routes on `receiver_node_name -> predicate` callables of signature `(dict, dict[str, object]) -> bool` (`masfactory/components/controls/logic_switch.py:7`).

`CustomNode` wraps a user callable with six supported `forward` signatures from `(input)` up to `(input, attributes, memories, tools, retrievers, node)` (`masfactory/components/custom_node.py:9-30`).

## Agents
`Agent(Node)` (`masfactory/components/agents/agent.py:103`) wires `model`, `tools`, `memories`, `retrievers`, `formatters`, `skills`, and a `RequestAssembler`, retrying model calls with `max_retries: int | None = 3` (`masfactory/components/agents/agent.py:121-233`). `RequestAssembler` keeps request semantics layered (`masfactory/components/agents/request_context.py:32-33`): `"""Assemble one Agent request while keeping semantic layers separate."""` producing `system_prompt`, `user_prompt`, `user_payload`, `messages`, `history_messages`, `selected_provider_blocks`, and the `tool_adapter` in one frozen `RequestContext` (`masfactory/components/agents/request_context.py:16-29`).

| Variant | Class | Distinction |
|---|---|---|
| `Agent` | `masfactory/components/agents/agent.py:103` | full graph node agent |
| `SingleAgent` | `masfactory/components/agents/single_agent.py:11` | `"""Convenience agent that can be invoked directly without graph wiring."""` |
| `DynamicAgent` | `masfactory/components/agents/dynamic_agent.py:12` | `"""Agent variant that updates instructions from each input message."""` via `instruction_key: str = "instructions"` (`masfactory/components/agents/dynamic_agent.py:25-47`) |

## Composed topologies
`VerticalGraph` fans out (`masfactory/components/composed_graph/vertical_graph.py:8`): `"""Fan-out graph. Runs multiple nodes in parallel (fan-out). Optionally, an aggregator node can merge all branch outputs before the graph exits."""` `HorizontalGraph` chains `ENTRY -> node[0] -> ... -> node[-1] -> EXIT` from `node_args_list` with `edge_keys_list` between nodes (`masfactory/components/composed_graph/horizontal_graph.py:8`). `MeshGraph` and `HubGraph` are `Loop` + `LogicSwitch` + `Agent` composites for round-robin discussion and hub-and-spoke handoff respectively (`masfactory/components/composed_graph/mesh_graph.py:12-21`, `masfactory/components/composed_graph/hub_graph.py:21`).

## Human-in-the-loop
`HumanChat(Node)` (`masfactory/components/human/human_chat.py:10`) and `HumanFileEdit(Node)` (`masfactory/components/human/human_file_edit.py:15`) pause execution for user input/edits, each with a `*Visual` subclass wired to the Visualizer UI (`HumanChatVisual(HumanChat)`, `masfactory/components/human/human_chat_visual.py:9`; `HumanFileEditVisual(HumanFileEdit)`, `masfactory/components/human/human_file_edit_visual.py:11`).

## Vibe graphing and AML
`VibeGraph(Graph)` (`masfactory/components/vibe/vibe_graph.py:49`) compiles natural-language demand via `from .compiler import compile_aml` (`masfactory/components/vibe/vibe_graph.py:11`), caches builds only to `.aml` files, and runs `VibeWorkflow` — a `NodeTemplate(Graph, ...)` chaining `role-assigner-graph` → `planner-graph` / `profile-graph` with `role_list` handoff edges (`masfactory/components/vibe/vibe_workflow/main.py:10-24`). `LegacyVibeGraph(VibeGraph)` (`masfactory/components/vibe/legacy_vibe_graph.py:56`) converts legacy `.graph_design.json` caches to `.aml` siblings (`graph_design_to_aml_document` import and `_legacy_aml_cache_sibling`, `masfactory/components/vibe/legacy_vibe_graph.py:6-12`). AML documents are version `0.2` (`masfactory/aml/v0_2/document.py:9`, `masfactory/aml/versions.py:13-14`) with `AmlEdge(source, target, condition, condition_kind, keys)` (`masfactory/aml/v0_2/document.py:15-20`) and `AmlNode` (`masfactory/aml/v0_2/document.py:24`).

## Compatibility importers
External workflows are discovered as `ExternalNode(id, kind, label, raw)` / `ExternalEdge` and built into a `GraphBlueprint` framed by `ENTRY_TOKEN = "__masf_compat_entry__"` / `EXIT_TOKEN` sentinels (`masfactory/compatibility/common/blueprint.py:6-32`). Importers cover ChatDev (`masfactory/compatibility/chatdev/`), Dify (`masfactory/compatibility/dify/`, including `extra_nodes` and a Dify `root_graph` with its own `invoke(input, attributes)` at `masfactory/compatibility/dify/root_graph.py:11`), and LangFlow (`masfactory/compatibility/langflow/`), sharing `builder`, `loops`, `wire_loops`, `aml_export`, and `graph_design_export` helpers (`masfactory/compatibility/common/`).

## Skills, utils, integrations, visualizer
Skills are Anthropic-style `SKILL.md` packages: `Skill` (`masfactory/skills/skill.py`), `SkillSet` (`masfactory/skills/skill_set.py:9`), `load_skill(path)` (`masfactory/skills/loader.py:74`), `load_skills(paths)` (`masfactory/skills/loader.py:141`). Instrumentation is `HookManager.register/dispatch` keyed by arbitrary `hook_key` (`masfactory/utils/hook.py:7`), `HookStage` with `masf_hook(stage_obj)` decorator (`masfactory/utils/hook.py:41-54`). Embeddings come from seven `BaseEmbedder` implementations — `Tfidf`, `BagOfWords`, `SentenceTransformer`, `OpenAI`, `Anthropic`, `Hybrid`, `Simple` (`masfactory/utils/embedding.py:15-268`) — plus `Selector` (`masfactory/utils/selector.py:26`) and naming/path-filter helpers. Integrations inject callables instead of hard dependencies: `MemoryOSMemory(Memory)` (`masfactory/integrations/memoryos.py:10`) and `UltraRAGRetriever(Retrieval)` (`masfactory/integrations/ultrarag.py:10`). The in-package visualizer client speaks to the VS Code extension over a minimal raw-socket WebSocket (`WsFrame`, `ws_handshake`, `WebSocketError`, `masfactory/visualizer/ws.py:11-24`) with `client` / `runtime` / `runtime_hooks` / `serialize` layers (`masfactory/visualizer/`).

Chunk-truncation note: the source chunk elides the tail of 23 files, so claims above use only their visible heads — `adapters/model/gemini.py`, `adapters/model/litellm.py`, `adapters/token_usage_tracker.py`, `aml/v0_2/document.py`, `aml/v0_2/graph_design.py`, `compatibility/chatdev/materialize.py`, `compatibility/chatdev/parse.py`, `compatibility/common/aml_export.py`, `compatibility/common/graph_design_export.py`, `compatibility/dify/extra_nodes.py`, `compatibility/dify/materialize.py`, `components/agents/agent.py`, `components/graphs/base_graph.py`, `components/graphs/loop.py`, `components/vibe/compiler.py`, `components/vibe/vibe_workflow/planner/diagnose_node.py`, `core/multimodal.py`, `core/node.py`, `core/node_template.py`, `visualizer/client.py`, `visualizer/runtime.py`, `visualizer/runtime_hooks.py`, `visualizer/serialize.py`.

**Covers:** `masfactory/__init__.py`, `masfactory/adapters/` (context, memory, model ×7, retrieval, token tracker, tool adapter, MCP), `masfactory/aml/` (v0_2 document + graph_design, versions), `masfactory/compatibility/` (chatdev, common, dify, langflow, errors, paths), `masfactory/components/` (agents ×4, composed_graph ×11, controls ×3, custom_node, graphs ×5, human ×4, vibe compiler/graphs/workflow), `masfactory/core/` (edge, gate, message ×6, multimodal, node, node_template), `masfactory/integrations/` (memoryos, ultrarag), `masfactory/skills/` (loader, parser, skill, skill_set, errors), `masfactory/utils/` (embedding, hook, naming, path_filter, selector), `masfactory/visualizer/` (client, runtime, runtime_hooks, serialize, ws) — 154 source files
