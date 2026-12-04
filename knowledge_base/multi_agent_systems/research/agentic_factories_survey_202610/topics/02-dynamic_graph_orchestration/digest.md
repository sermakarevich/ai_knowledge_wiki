> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Dynamic graph orchestration: graph runtimes, DAG replanning and workflow optimisation

**In one sentence:** The sources jointly establish dynamic graph orchestration as checkpointed stateful graph execution (Pregel, state-machine, and pipeline variants) extended at runtime by verify-and-replan DAG updates and offline by search-based workflow optimisation, trading parallelism and completeness gains against substantial token and latency cost.

## Key points
- Pregel-style checkpointed runtimes are the dominant pattern: a `StateGraph` is defined with nodes, edges, and reducers, compiled, then invoked/streamed with per-thread checkpoint persistence, resume, and time-travel, with the model calls supplied by user code rather than the engine itself ([[research_topics/multi_agent_systems/LangGraph/summary|LangGraph]], [[research_topics/multi_agent_systems/Langgraphjs/summary|LangGraph.js]], [[research_topics/multi_agent_systems/Langgraph4j/summary|LangGraph4j]], [[research_topics/multi_agent_systems/TrpcAgentGo/summary|tRPC-Agent-Go]]).
- Declarative and state-machine variants cover the same niche with different trade-offs: GraphAI runs YAML/JSON dataflow graphs through a `TaskManager` with global plus per-label concurrency limits, Burr models work as an explicit Python state machine with declared reads/writes and pluggable persisters, Haystack wires typed `@component` sockets into `Pipeline` DAGs with sub-pipeline `SuperComponent` nodes, and MASFactory composes `Node`/`Edge` graphs with `Loop`/`Switch` routing and AML serialization ([[research_topics/multi_agent_systems/Graphai/summary|GraphAI]], [[research_topics/multi_agent_systems/ApacheBurr/summary|Burr]], [[research_topics/multi_agent_systems/Haystack/summary|Haystack]], [[research_topics/multi_agent_systems/Masfactory/summary|MASFactory]]).
- Runtime DAG replanning closes the loop between execution and planning: VMAO decomposes a query into a typed sub-question DAG executed in parallel batches, verifies collective completeness with an independent LLM judge, and adaptively retries or adds sub-questions until one of five stop conditions fires; the Flow paper does the same for AOV workflow graphs via an LLM global inspector that regenerates candidates and selects for parallelism and low dependency complexity ([[research_topics/multi_agent_systems/VerifiedMultiAgentOrchestration/summary|VMAO]], [[research_topics/multi_agent_systems/FlowModularizedAgenticWorkflowAutomation/summary|Flow paper]]).
- Code-first dynamic fan-out is the lightweight alternative to stored graphs: deer-workflow keeps orchestration in reviewable TypeScript (`phase`/`parallel`/`pipeline`) with node-scoped coding-agent loops and zero cross-run store, while the lmnr-ai Flow browser agent runs a fixed single-action-per-step vision loop over Playwright rather than a rewireable DAG ([[research_topics/multi_agent_systems/DeerWorkflow/summary|Deer-Workflow]], [[research_topics/multi_agent_systems/Flow/summary|lmnr Flow]]).
- Offline workflow optimisation searches structure instead of hand-designing it: AFlow runs LLM-driven MCTS over code-represented `Workflow` classes with benchmark-scored rounds and convergence stopping, and EvoAgentX unifies prompt optimizers (TextGrad, MIPRO) with topology optimizers (SEW, AFlow) driven by evaluation feedback, reporting consistent gains on HotPotQA, MBPP, MATH, and GAIA ([[research_topics/multi_agent_systems/AFlow/summary|AFlow]], [[research_topics/multi_agent_systems/EvoAgentX/summary|EvoAgentX]]).
- Human-in-the-loop control is built into the graph runtimes via interrupts and resume: `interrupt()` plus `Command({resume})`, `halt_before`/`halt_after` with entry/exit sentinels, and approval-gated tool dispatch let operators inspect and mutate state mid-run ([[research_topics/multi_agent_systems/Langgraphjs/summary|LangGraph.js]], [[research_topics/multi_agent_systems/ApacheBurr/summary|Burr]], [[research_topics/multi_agent_systems/Langgraph4j/summary|LangGraph4j]]).
- Quality gains come with steep resource costs and fragile defaults: VMAO costs 8.5x tokens of a single agent (850K vs 100K) with most queries stopping on resource limits, Flow updates add overhead in every model-task cell, and in-memory checkpointers lose all resume state on restart so durable runs require explicit Postgres/SQLite/Redis/Mongo/JDBC backends ([[research_topics/multi_agent_systems/VerifiedMultiAgentOrchestration/summary|VMAO]], [[research_topics/multi_agent_systems/FlowModularizedAgenticWorkflowAutomation/summary|Flow paper]], [[research_topics/multi_agent_systems/LangGraph/summary|LangGraph]]).

---
## What the sources agree on
- Graphs, not chains, are the right substrate: every runtime represents work as nodes plus edges with shared state, whether Pregel channels, state-machine transitions, typed pipeline sockets, or AOV precedence edges.
- Execution must be durable and resumable: checkpointing per step/thread, state snapshots, and replay or time-travel appear in LangGraph (all three ports), tRPC-Agent-Go, Burr, and LangGraph4j's saver matrix.
- Static plans are insufficient: VMAO, the Flow paper, deer-workflow, and the AFlow/EvoAgentX optimizers all assume the initial decomposition will be wrong and provide a replan, update, or evolution step.
- Modularity means parallelism plus local updates: high fan-out with minimal dependency complexity is both the selection metric (Flow paper) and the design goal (GraphAI concurrency, MASFactory switches, Haystack routers/joiners).
- Humans stay in the loop for oversight: interrupts, approvals, and state inspection are first-class, not add-ons.

## Where they differ
- Durable versus ephemeral state: LangGraph/Burr/LangGraph4j persist checkpoints across restarts, while GraphAI and deer-workflow are in-process only and delegate durability to files, caches, or caller artifacts.
- Online replanning versus offline search: VMAO and the Flow paper mutate the live DAG during execution from global progress, whereas AFlow and EvoAgentX search workflow structure offline over repeated benchmark evaluations and freeze the winner to a file.
- Who proposes the graph: MASFactory and deer-workflow generate structure from natural language (VibeGraph intent compilation, `workflow-creator` skill), LangGraph-family and Burr require hand-authored graphs, and AFlow/EvoAgentX discover structure by scored search.
- Scope of a step: lmnr-ai Flow constrains the agent to one browser action per vision step, while the other runtimes allow arbitrary node fan-out, subgraphs, and parallel branches.
- Cost posture: VMAO and Flow-paper updates explicitly trade tokens and time for completeness and error tolerance, while the engine-focused sources (LangGraph ports, Burr, GraphAI, Haystack) treat cost as the deployer's problem.

## Evidence quality
- Strongest: the three papers report controlled comparisons with numbers — VMAO (25 expert queries, 4.2 vs 3.1 completeness, ablated static pipeline, two-stage LLM-plus-expert judging), the Flow paper (93% success and 3.54/4 rating vs AutoGen/MetaGPT/CAMEL, masking ablations isolating the updater, time-cost tables), and EvoAgentX (HotPotQA/MBPP/MATH gains plus GAIA levels), though all use modest query sets, single model families, and completeness rather than accuracy judges.
- Solid: the repo sources document executable contracts (saver interfaces, channel reducers, retry/timeout policies, benchmark harnesses) with file-and-line-grounded summaries, making the runtime claims directly checkable in code.
- Weaker: several repo digests lean on truncated chunks (noted truncation in LangGraph.js internals, Haystack pipeline bodies, LangGraph4j saver tails) and archival or stub examples, so fine-grained internals beyond the visible excerpts are not asserted.
- Gap: src-35 (Language Agents as Optimizable Graphs) was skipped at verification and contributes nothing here.

## Sources in this sub-topic
| source | kind | what it contributes |
| src-02 | repo | Go-native graph runtime (GraphAgent, checkpoints, time travel) plus chain/parallel/cycle/team orchestration |
| src-03 | repo | Reference Pregel engine: StateGraph, channels, checkpoint savers, interrupts, deploy CLI and SDK |
| src-07 | repo | TypeScript port of the same model: Annotation state, BaseCheckpointSaver backends, supervisor/swarm prebuilts, useStream clients |
| src-09 | repo | Code-first dynamic orchestration: TypeScript phase/parallel/pipeline primitives with CLI-agent loops, no cross-run store |
| src-10 | repo | Declarative YAML/JSON dataflow engine with TaskManager concurrency, agent filters, and nested-graph fan-out |
| src-16 | repo | Explicit Python state machine with reads/writes enforcement, persisters, parallel subgraph tasks, and tracking UI |
| src-19 | paper | Plan-Execute-Verify-Replan over a sub-question DAG with stop conditions; 4.2 vs 3.1 completeness at 8.5x token cost |
| src-20 | article | Vision-grounded browser agent loop: one registered action per step over Playwright with structured output |
| src-21 | repo | Node/Edge graph skeleton with Loop/Switch, VibeGraph intent-to-AML compilation, and Visualizer tracing |
| src-26 | paper | AOV workflow graphs selected for parallelism/low dependency complexity with continuous LLM-driven dynamic refinement; 93% success |
| src-27 | paper | Five-layer evolve-workflows platform: TextGrad/MIPRO prompt plus SEW/AFlow topology optimization with HotPotQA/MBPP/MATH/GAIA gains |
| src-29 | repo | Typed Pipeline DAGs of components with routers/rankers/joiners, SuperComponent nesting, and tool-using Agent loop |
| src-35 | skipped | the entry did not pass verification: verify: wiki page 08-discussion-and-acknowledgments.md looks like site chrome (acknowledgment) |
| src-36 | repo | JVM port of LangGraph: StateGraph/CompiledGraph, channel reducers, hooks, subgraphs, and eight checkpoint saver backends |
| src-42 | repo | MCTS search over code-represented workflows with benchmark scoring, experience memory, and per-dataset frozen winners |
