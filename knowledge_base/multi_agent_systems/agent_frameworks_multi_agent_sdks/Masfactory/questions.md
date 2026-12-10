---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: BUPT-GAMMA/MASFactory

### Q1. What is Vibe Graphing and what workflow does it follow from intent to execution?
> [!tip]- Answer
> Vibe Graphing turns natural-language intent into a draft graph design, which is previewed and refined visually before being compiled into an executable, reusable workflow. It shifts effort from manual wiring to describing needs and iterating through dialogue. See [[wiki/01-overview|Overview]].

### Q2. What are the four architecture layers of MASFactory and what sits in the component layer?
> [!tip]- Answer
> The four layers are graph skeleton, component, protocol, and interaction layers. The component layer packages Node and Edge into reusable units: Agent, Graph, Loop, Switch, Human, plus ComposedGraph and NodeTemplate patterns such as InstructorAssistant and Brainstorming. See [[wiki/01-overview|Overview]].

### Q3. How do Node, Edge, Gate, and BaseGraph work together as the execution skeleton?
> [!tip]- Answer
> Node consumes outer-scope attributes via pull_keys and pushes results back via push_keys, while Edge buffers at most one in-flight message and can be opened or closed via a Gate. BaseGraph acts as both a Node and a container of child nodes and edges, with Graph adding entry and exit ports and RootGraph.invoke as the entry point. See [[wiki/02-masfactory|masfactory]].

### Q4. How does the context pipeline combine Memory, Retrieval, and MCP sources into an agent request?
> [!tip]- Answer
> ContextProvider.get_blocks and HistoryProvider.get_messages feed a ContextComposer with a policy and renderer, where DefaultContextPolicy orders by provider and dedupes across providers. DefaultContextRenderer injects the result as a single CONTEXT field of [Context] lines prefixed by provider label, while HistoryMemory travels via get_messages and VectorMemory filters by embedding similarity. See [[wiki/02-masfactory|masfactory]].

### Q5. How does the masfactory-visualizer extension parse Python workflows and trace live runs?
> [!tip]- Answer
> It parses Python statically with web-tree-sitter plus a GraphParser governed by builderFunctions, declarativeGraphs, nodeTemplates, and composedGraphInstances flags, routing Python documents to updateGraph and JSON/AML documents to updateVibeDocument. Live runs are traced over a localhost WebSocket RuntimeHub that keeps session snapshots with bounded node, flow, and log histories plus debug-PID promotion. See [[wiki/03-masfactory-visualizer|masfactory-visualizer]].

### Q6. How do the DMAD_MAS and CAMEL applications structure their multi-agent workflows?
> [!tip]- Answer
> DMAD_MAS debates three vision strategies (IO, CCoT, DDCoT) inside a Loop with max_iterations=3 under a RootGraph named DMAD, switching LoopD versus LoopD_MMVET by dataset. CAMEL builds an AI-User and AI-Assistant role-play loop via create_camel_role_playing_workflow with task-specify, role-generation, assistant, and user prompts, ending with <CAMEL_TASK_DONE>. See [[wiki/04-applications|Applications]].

### Q7. How is the docs site organized to teach MASFactory in English and Chinese?
> [!tip]- Answer
> The VitePress site configured in config.mts offers Quick Start, Progressive Tutorials, Development Guide, Examples, and API Documentation sections, with 10 examples, a 3-part ChatDev Lite progression, 6 quick-start pages, and 16 guide pages. Every English page under docs/src/ is mirrored under docs/src/zh/ with translated nav labels, published at docs.masfactory.dev. See [[wiki/05-docs|Docs]].

### Q8. What runtime, dependency, and quickstart facts do the top-level files establish?
> [!tip]- Answer
> The runtime is pinned to Python 3.10 with 101 pinned requirements including openai==1.98.0, anthropic==0.60.0, pydantic==2.11.7, and websockets==15.0.1. README.zh.md defines install via pip install -U masfactory plus import checks, and a minimal ENTRY to analyze to answer to EXIT RootGraph built with g.build() and g.invoke({"query": ...}). See [[wiki/06-top-level-files|Top-level-files]].

### Q9. Should the team keep the three release workflows on manual and tag triggers, or switch them to automatic push deploys?
> [!tip]- Answer
> Keep manual workflow_dispatch for the docs site and visualizer plus v* tags for PyPI, because each publishes to a public surface (Pages, marketplaces, PyPI) where unreviewed pushes could ship breakage. Automatic deploys are only worth adding for preview builds from pull requests, leaving the existing gated publishes as the release path. See [[wiki/07-github|.github]].
