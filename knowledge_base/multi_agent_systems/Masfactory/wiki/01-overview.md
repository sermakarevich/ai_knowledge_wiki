> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** MASFactory is a graph-centric framework for orchestrating Multi-Agent Systems with Vibe Graphing, going from natural-language intent to an executable, traceable graph workflow.
## Key points
- MASFactory is a graph-centric framework for orchestrating Multi-Agent Systems with **Vibe Graphing**: start from intent, generate a graph design, preview and refine it visually, compile it into an executable workflow, and trace node states, messages, and shared state at runtime (01-overview.md:44-46).
- Vibe Graphing turns natural-language intent into a structural design, then iteratively converges to an executable, reusable workflow (01-overview.md:58-59).
- Graph-style composition describes workflow and field contracts explicitly with `Node` / `Edge`, and supports subgraphs, loops, branches, and composite components (01-overview.md:60-61).
- The MASFactory Visualizer provides topology preview, runtime tracing, and human-in-the-loop interaction (01-overview.md:62-63).
- The context protocol (`ContextBlock`) organizes Memory / RAG / MCP context sources in a structured way, with automatic injection and on-demand retrieval (01-overview.md:64-65).
- The system is abstracted into four layers: graph skeleton, component, protocol, and interaction layers (01-overview.md:95-96, 01-overview.md:105-126).
- Code authoring, visual editing, and natural-language-driven orchestration coexist in the same project and enter the same Visualizer for preview, tracing, and human intervention (01-overview.md:128-134).
---
## Vision: intent to executable workflow
MASFactory aims to free people from tedious orchestration work: express the intent in natural language, let AI draft the collaboration structure, keep refining it with human corrections and confirmations, and finally compile the result into an executable graph workflow (01-overview.md:71-72). This shifts human effort away from low-level wiring and repetitive configuration, and back toward designing the multi-agent system itself (01-overview.md:81).
## Key Features
From `Key Features` (01-overview.md:56-65):
- `Vibe Graphing (intent → graph)` — turn natural-language intent into a structural design, then iteratively converge to an executable, reusable workflow.
- Graph-style composition with `Node` / `Edge`; supports subgraphs, loops, branches, and composite components.
- Visualization and observability via **MASFactory Visualizer** (topology preview, runtime tracing, human-in-the-loop interaction).
- Context protocol (`ContextBlock`) for Memory / RAG / MCP sources, with automatic injection and on-demand retrieval.
## Why MASFactory: framework comparison
Today's multi-agent development frameworks roughly fall into the following categories (01-overview.md:83-89):

| Platform | Products | Focus | Strength & Limits |
| --- | --- | --- | --- |
| **Code frameworks** | `MASFactory`, ChatDev2(DevAll), LangGraph, AutoGen | Build complex multi-agent systems | Offer extremely high flexibility and extensibility, but have a higher entry barrier, require learning a DSL, and usually involve substantial development cost |
| **Low-code workflow platforms** | `MASFactory`, ChatDev2(DevAll), Coze, Dify | Lower the barrier to building multi-agent systems with low-code workflows | Lower the development barrier, but still rely heavily on manual human orchestration |
| **Vibe Graphing orchestration frameworks** | `MASFactory` | Rapidly design and iterate multi-agent systems with lower human cost | Humans do not need to spend much effort on coding or dragging nodes, only on clearly describing needs and refining the design through dialogue |

## System Architecture: four layers
MASFactory adopts the widely used graph-centric approach to multi-agent orchestration and abstracts the system into four layers (01-overview.md:95-96):
- **Graph skeleton layer:** `Node` and `Edge` are the lowest-level abstractions, using graph structure to represent collaboration relationships, dependencies, and message flow among agents (01-overview.md:105).
- **Component layer:** packages `Node` and `Edge` into reusable collaboration units, so developers build multi-agent systems like reusable blocks instead of assembling workflows from scratch (01-overview.md:106):
  - `Agent` is the most basic execution unit: an agent node with roles, instructions, tools, Memory, RAG, and related capabilities, responsible for concrete analysis, generation, and tool-use tasks (01-overview.md:108).
  - `Graph` packages multiple nodes as a nestable subgraph, allowing complex workflows to be designed hierarchically and reused locally (01-overview.md:110).
  - `Loop` handles iterative tasks such as repeated discussion, continuous revision, or testing until success (01-overview.md:112).
  - `Switch` supports branching and dynamic routing, switching execution paths based on explicit conditions or model capabilities (01-overview.md:114).
  - `Human` brings human-in-the-loop steps such as confirmation, conversational input, file review, and editing into the graph (01-overview.md:116).
  - `ComposedGraph` and `NodeTemplate` provide two additional reuse mechanisms; built-in graph patterns include `InstructorAssistantGraph` and `BrainstormingGraph` (01-overview.md:118).
- **Protocol layer:** through `Message Adapter` and `Context Adapter`, unifies communication protocols together with Memory, RAG, MCP, and related context capabilities (01-overview.md:120).
- **Interaction layer:** supports three development paradigms (01-overview.md:122-126):
  - Natural-language workflow construction based on `Vibe Graphing`.
  - Two code-centric styles, `Declarative` and `Imperative`.
  - Manual workflow design through `MASFactory Visualizer`.
## Development modes and unified runtime tracing
MASFactory's advantage is not that it offers yet another way to build workflows, but that it unifies code authoring, visual editing, and natural-language-driven orchestration inside the same system (01-overview.md:128). Whether you start from code, drag-and-drop editing, or Vibe Graphing, the resulting graph structure can enter the same Visualizer for preview, tracing, and human intervention (01-overview.md:134).
## Install and Visualizer setup
Requirements: Python `>= 3.10` (01-overview.md:140). Install from PyPI (01-overview.md:142-144):
```bash
pip install -U masfactory
```
Verify installation (01-overview.md:146-151):
```bash
python -c "from importlib.metadata import version; print('masfactory version:', version('masfactory'))"
python -c "from masfactory import RootGraph, Graph, Loop, Agent, CustomNode; print('import ok')"
```
MASFactory Visualizer is used for graph preview, runtime tracing, and human-in-the-loop interaction (01-overview.md:157). Install from the VS Code Marketplace by searching for `MASFactory Visualizer`, then open via Activity Bar → **MASFactory Visualizer** → **Graph Preview**, or Command Palette `MASFactory Visualizer: Start Graph Preview` / `MASFactory Visualizer: Open Graph in Editor Tab` (01-overview.md:159-169).
## Minimal example: two-stage workflow
A minimal two-stage agent workflow: **ENTRY → analyze → answer → EXIT** (01-overview.md:175), verbatim (01-overview.md:177-205):
```python
import os
from masfactory import RootGraph, Agent, OpenAIModel, NodeTemplate

model = OpenAIModel(
    api_key=os.getenv("OPENAI_API_KEY", ""),
    base_url=os.getenv("OPENAI_BASE_URL") or os.getenv("BASE_URL") or None,
    model_name=os.getenv("OPENAI_MODEL_NAME", "gpt-4o-mini"),
)

BaseAgent = NodeTemplate(Agent, model=model)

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
Exact model/provider parameters from the chunk (01-overview.md:181-184, 01-overview.md:210-229):
```python
from masfactory import AtlasModel
model = AtlasModel(api_key=os.environ["ATLASCLOUD_API_KEY"])
```
```python
from masfactory import LiteLLMModel
model = LiteLLMModel(model_name="anthropic/claude-sonnet-4-5")
model = LiteLLMModel(model_name="bedrock/us.anthropic.claude-sonnet-4-5-20250929-v1:0")
model = LiteLLMModel(model_name="azure/my-gpt-4o-deployment", base_url="https://my-resource.openai.azure.com")
```
Optional extras noted in the chunk: `pip install "masfactory[litellm]"` reaches 100+ providers through one LiteLLM adapter, and Dify workflows can be imported with `DifyCompileOptions(model_factory=litellm_model_from_dify)` from `masfactory.compatibility` (01-overview.md:215-232). The chunk truncates the Reusable Skill section at `Skills are loaded expli` (01-overview.md:236-238), so skill-loading details are not covered here.
**Covers:** repo overview from `README` via `01-overview.md`: Vibe Graphing intent-to-graph vision, key features, framework comparison, four-layer architecture, Visualizer setup, and minimal `RootGraph` example; macro-component map (`.github/`, `applications/`, `docs/`, `masfactory/`, `masfactory-visualizer/`, top-level files) per 01-overview.md:240-247
