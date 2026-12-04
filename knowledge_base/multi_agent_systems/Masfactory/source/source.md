# BUPT-GAMMA/MASFactory
PDF-Location: https://github.com/BUPT-GAMMA/MASFactory (no source.pdf in run dir; see repo URL as canonical location)
Source: https://github.com/BUPT-GAMMA/MASFactory
Kind: repo
Fetched: 2026-10-08T10:59:14.990708+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# BUPT-GAMMA/MASFactory

Commit: e7f7c32c0ed61a4c1c4958e7e421a79614b8b3ef

## README

<div align="center">
  <img
    src="docs/src/public/svg/logo-centered.svg#gh-light-mode-only"
    alt="MASFactory"
    width="620"
  />
  <img
    src="docs/src/public/svg/logo-dark-centered.svg#gh-dark-mode-only"
    alt="MASFactory"
    width="620"
  />
</div>
<p align="center">
  <a href="README.zh.md">
    <img alt="Chinese README" src="https://img.shields.io/badge/README-%E4%B8%AD%E6%96%87-5c7cfa" />
  </a>
  <a href="http://arxiv.org/abs/2603.06007">
    <img alt="Paper" src="https://img.shields.io/badge/Paper%20%7C%20-2603.06007-b31b1b?logo=arxiv&logoColor=white" />
  </a>
  <a href="https://www.youtube.com/watch?v=QFlQuX_cddk">
    <img alt="Video Vibe Graphing" src="https://img.shields.io/badge/Video%20%7C%20-Vibe%20Graphing-ff0000?logo=youtube&logoColor=white" />
  </a>
  <a href="https://www.youtube.com/watch?v=ANynzVfY32k">
    <img alt="Video Demonstration" src="https://img.shields.io/badge/Video%20%7C%20-Demo-d35400?logo=youtube&logoColor=white" />
  </a>
  <a href="LICENSE">
    <img alt="License" src="https://img.shields.io/badge/License-Apache%202.0-5b8c5a" />
  </a>
  <br />
  <a href="https://discord.gg/RWRYhWq7">
    <img alt="Discord" src="https://img.shields.io/badge/Contact-Discord-5865F2?logo=discord&logoColor=white" />
  </a>
  <a href="https://qm.qq.com/cgi-bin/qm/qr?k=jTn5-wNlUg2SZ0OfyMlA4h9eqBx4OX6x&amp;jump_from=webapi&amp;authKey=NDNs1xg1usRYTIuO7XsgQjJVYqwntJL6NX1pOmR9J15tAPoJ8B3NSAVTD1tnR2+m">
    <img alt="QQ" src="https://img.shields.io/badge/Contact-QQ-12B7F5?logo=qq&logoColor=white" />
  </a>
</p>

**MASFactory** is a graph-centric framework for orchestrating Multi-Agent Systems with **Vibe Graphing**:

Start from intent, generate a graph design, preview and refine it in a visual environment, compile it into an executable workflow, and trace node states, messages, and shared state at runtime.

- Paper: http://arxiv.org/abs/2603.06007
- Documentation: https://docs.masfactory.dev/
- Project Website: https://masfactory.dev
- Demonstration Video: https://www.youtube.com/watch?v=ANynzVfY32k
- Vibe Graphing explainer (Discover AI): https://www.youtube.com/watch?v=QFlQuX_cddk



## ✨ Key Features

- 🪄 **Vibe Graphing (intent → graph)**  
  Turn natural-language intent into a structural design, then iteratively converge to an executable, reusable workflow.
- 🧱 **Graph-style composition**  
  Describe workflow and field contracts explicitly with `Node` / `Edge`; supports subgraphs, loops, branches, and composite components.
- 👁️ **Visualization and observability**  
  **MASFactory Visualizer** provides topology preview, runtime tracing, and human-in-the-loop interaction.
- 🧠 **Context protocol (`ContextBlock`)**  
  Organize Memory / RAG / MCP context sources in a structured way, with automatic injection and on-demand retrieval.



## 🧭 Why Choose MASFactory

As multi-agent systems grow more capable, orchestration is still largely stuck in the age of manual assembly: either teams hand-write workflow code, or they drag and configure nodes one by one on a canvas. With Vibe Graphing, MASFactory aims to free people from tedious orchestration work: express the intent in natural language, let AI draft the collaboration structure, keep refining it with human corrections and confirmations, and finally compile the result into an executable graph workflow.

<p align="center">
  <img
    src="docs/src/public/imgs/readme/vibegraphing_diagram_en.png"
    alt="Vibe Graphing pipeline from intent to executable workflow"
    width="780"
  />
</p>

This shifts human effort away from low-level wiring and repetitive configuration, and back toward designing the multi-agent system itself.

Viewed more directly, today's multi-agent development frameworks roughly fall into the following categories:

| Platform | Products | Focus | Strength & Limits |
| --- | --- | --- | --- |
| **Code frameworks** | `MASFactory`, ChatDev2(DevAll), LangGraph, AutoGen | Build complex multi-agent systems | Offer extremely high flexibility and extensibility, but have a higher entry barrier, require learning a DSL, and usually involve substantial development cost |
| **Low-code workflow platforms** | `MASFactory`, ChatDev2(DevAll), Coze, Dify | Lower the barrier to building multi-agent systems with low-code workflows | Lower the development barrier, but still rely heavily on manual human orchestration |
| **Vibe Graphing orchestration frameworks** | `MASFactory` | Rapidly design and iterate multi-agent systems with lower human cost | Humans do not need to spend much effort on coding or dragging nodes, only on clearly describing needs and refining the design through dialogue |



## 🏗️ System Architecture

MASFactory adopts the widely used graph-centric approach to multi-agent orchestration and abstracts the system into four layers:

<p align="center">
  <img
    src="docs/src/public/imgs/readme/framework.png"
    alt="MASFactory framework layers"
    width="860"
  />
</p>

- **Graph skeleton layer:** `Node` and `Edge` are the lowest-level abstractions, using graph structure to represent collaboration relationships, dependencies, and message flow among agents.
- **Component layer:** this layer further packages `Node` and `Edge` into reusable collaboration units, so developers do not need to assemble workflows from scratch every time and can instead build multi-agent systems like reusable blocks:

> - `Agent` is the most basic execution unit: an agent node with roles, instructions, tools, Memory, RAG, and related capabilities, responsible for concrete analysis, generation, and tool-use tasks.
>
> - `Graph` packages multiple nodes as a nestable subgraph, allowing complex workflows to be designed hierarchically and reused locally. A single phase can itself become a node inside a larger graph.
>
> - `Loop` handles iterative tasks such as repeated discussion, continuous revision, or testing until success. It turns "repeat execution until a condition is met" into a standard component.
>
> - `Switch` supports branching and dynamic routing. It can switch execution paths based on explicit conditions or use model capabilities to decide where messages should go, enabling more flexible collaboration topologies.
>
> - `Human` brings human-in-the-loop steps such as confirmation, conversational input, file review, and editing into the graph, so the system is not limited to fully automated execution and can involve people at key stages.
>
> - `ComposedGraph` and `NodeTemplate` provide two additional reuse mechanisms on top of the components above. The former focuses on "declare a structure first, then instantiate and assemble it," while the latter packages common collaboration structures into reusable components. MASFactory includes built-in graph patterns such as `InstructorAssistantGraph` and `BrainstormingGraph` for out-of-the-box use.

  **Protocol layer:** through `Message Adapter` and `Context Adapter`, MASFactory unifies communication protocols together with Memory, RAG, MCP, and related context capabilities, making it easier to integrate external frameworks into the system.

- **Interaction layer:** MASFactory supports three development paradigms:

 > - Natural-language workflow construction based on `Vibe Graphing`, reducing the human cost of system development.
 > - Two code-centric styles, `Declarative` and `Imperative`, for developers who want more flexible control over workflow authoring.
 > - Manual workflow design through `MASFactory Visualizer`, preserving familiar low-code drag-and-drop habits.

MASFactory's advantage is not that it offers yet another way to build workflows, but that it unifies code authoring, visual editing, and natural-language-driven orchestration inside the same system. Developers can write workflows by hand, assemble them visually, or let AI draft the structure first and then compile it into an executable multi-agent workflow. These three modes are not isolated from one another; they can coexist inside the same project.



## 🎬 Flexible Combination of Three Development Modes with Unified Runtime Tracing

Whether you start from code, drag-and-drop editing, or Vibe Graphing, the resulting graph structure can enter the same Visualizer for preview, tracing, and human intervention.



### 1) Install MASFactory (PyPI)

Requirements: Python `>= 3.10`

```bash
pip install -U masfactory
```

Verify installation:

```bash
python -c "from importlib.metadata import version; print('masfactory version:', version('masfactory'))"
python -c "from masfactory import RootGraph, Graph, Loop, Agent, CustomNode; print('import ok')"
```



### 2) Install MASFactory Visualizer (VS Code Extension)

MASFactory Visualizer is used for graph preview, runtime tracing, and human-in-the-loop interaction.

Install from the VS Code Marketplace:

1. Open VS Code → Extensions
2. Search for `MASFactory Visualizer`
3. Install and reload

Open it via:
- Activity Bar → **MASFactory Visualizer** → **Graph Preview**, or
- Command Palette:
  - `MASFactory Visualizer: Start Graph Preview`
  - `MASFactory Visualizer: Open Graph in Editor Tab`



## 🧩 Simple Example (from "First Code")

A minimal two-stage agent workflow: **ENTRY → analyze → answer → EXIT**.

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

To use Atlas Cloud as an optional OpenAI-compatible provider:

```python
from masfactory import AtlasModel

model = AtlasModel(api_key=os.environ["ATLASCLOUD_API_KEY"])
```

To reach 100+ providers (Anthropic, Gemini, Vertex AI, Bedrock, Azure, Mistral, Ollama, ...) through one adapter with the [LiteLLM](https://github.com/BerriAI/litellm) SDK, install the optional extra with `pip install "masfactory[litellm]"`:

```python
from masfactory import LiteLLMModel



# Provider keys are read from their usual env vars (ANTHROPIC_API_KEY, GEMINI_API_KEY, AWS_*, ...)
model = LiteLLMModel(model_name="anthropic/claude-sonnet-4-5")
model = LiteLLMModel(model_name="bedrock/us.anthropic.claude-sonnet-4-5-20250929-v1:0")



# Routes that need an endpoint take it as base_url
model = LiteLLMModel(model_name="azure/my-gpt-4o-deployment", base_url="https://my-resource.openai.azure.com")
```

Dify workflows whose LLM nodes use Anthropic, Gemini, Bedrock, etc. can be imported with `DifyCompileOptions(model_factory=litellm_model_from_dify)` (from `masfactory.compatibility`).



## 🛠️ Reusable Skill Example

Skills are loaded expli

... (truncated, 6349 more characters)

## pyproject.toml

```
[project]
name = "masfactory"
version = "1.0.4"
description = "MASFactory is a graph-centric framework for orchestrating Multi-Agent Systems with Vibe Graphing."
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "anthropic>=0.58.2",
    "docstring-parser>=0.17.0",
    "google-genai>=1.26.0",
    "numpy>=2.2.6",
    "openai>=1.97.0",
    "tenacity>=8.0.0",
    "tiktoken>=0.7.0",
]
[build-system]                                                                                                                                                                                                           
requires = ["setuptools>=77", "wheel"]                                                                                                                                                                                   
build-backend = "setuptools.build_meta"

[project.optional-dependencies]
dev = [
    "ipykernel>=6.29.5",
]
embeddings = [
    "sentence-transformers>=2.7.0",
    "scikit-learn>=1.4.0",
    "transformers>=4.40.0",
    "tiktoken>=0.7.0",
]
litellm = [
    "litellm>=1.92.0,<1.101.1",
]
apps = [
    "colorama>=0.4.6",
    "datasets>=2.0.0",
    "diffusers>=0.30.0",
    "huggingface-hub>=0.24.0",
    "human-eval>=1.0.3",
    "markdown>=3.6",
    "pandas>=2.2.0",
    "pillow>=10.0.0",
    "psutil>=5.9.0",
    "pydub>=0.25.1",
    "pyyaml>=6.0.2",
    "requests>=2.31.0",
    "spacy>=3.7.0",
    "tqdm>=4.66.0",
]
[tool.setuptools.packages.find]
where = ["."] 
include = ["masfactory*"]
exclude = [
    "applications*",
    "docs*",
    "masfactory-visualizer*",
    "testfile*",
    "tests*",
    "dist*",
    "build*",
    "vibe_test*",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
markers = [
  "live: opt-in integration tests requiring network+credentials",
]

```

## Top-level layout

- .github/ (dir, 3 files, ~184 lines)
- .gitignore (~177 lines)
- .python-version (~1 lines)
- applications/ (dir, 573 files, ~102272 lines)
- docs/ (dir, 213 files, ~24415 lines)
- LICENSE (~201 lines)
- masfactory/ (dir, 154 files, ~24346 lines)
- masfactory-visualizer/ (dir, 130 files, ~41723 lines)
- package-lock.json (~6 lines)
- pyproject.toml (~67 lines)
- README.md (~407 lines)
- README.zh.md (~388 lines)
- requirements.txt (~100 lines)
- uv.lock (~4913 lines)

