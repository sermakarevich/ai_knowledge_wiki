> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# AgentOrchestra Overview: TEA Protocol Motivation and Framework
**In one sentence:** The chunk introduces the Tool-Environment-Agent (TEA) protocol as a lifecycle-aware, versioned unification of tools, environments, and agents, and presents AgentOrchestra as a hierarchical multi-agent framework built on TEA with a central planner, specialized sub-agents, and self-evolution that achieves 89.04% on the GAIA Test set.
## Key points
- TEA models tools, environments, and agents as first-class, versioned resources with explicit lifecycles, end-to-end context and version management, and closed-loop evolution hooks driven by execution feedback.
- The chunk identifies three protocol-level gaps in A2A and MCP: fragmented lifecycle/context management, no protocol-level self-evolution, and environments not treated as first-class managed components with explicit boundaries and constraints.
- TEA is built around coroutine-based asynchronous execution with three layers — six Basic Managers, three Core Protocols (TCP, ECP, ACP), and bidirectional Protocol Transformations — plus a Self-Evolution Module.
- AgentOrchestra uses a central planner that decomposes user objectives and delegates sub-tasks to specialized sub-agents (research, web navigation, analysis, tool synthesis, reporting) via hierarchical delegation with localized tool ownership, keeping the orchestrator's decision scope bounded.
- The Self-Evolution Module wraps prompts, memory/tool/agent/environment code, and successful solutions as evolvable variables optimized via textgrad and self-reflection, registering improved versions through the version manager with history and rollback.
- Evaluated on four challenging benchmarks spanning expert-level agent tasks and scientific/mathematical reasoning, AgentOrchestra consistently outperforms strong baselines and reaches 89.04% on the GAIA Test set, claimed among the leading methods to the best of the authors' knowledge.
- TEA extends rather than replaces MCP and A2A, adding integrated lifecycle/version management and unifying tools, environments, and agents into a context-aware framework with six transformation pathways (A2T, T2A, E2T, T2E, A2E, E2A).
---
## Abstract and introduction
**Covers:** Title, authors, Abstract, Section 1 Introduction

Paper: `AgentOrchestra: Orchestrating Multi-Agent Intelligence with the Tool-Environment-Agent (TEA) Protocol` by Wentao Zhang, Liang Zeng, Yuzhen Xiao, Yongcong Li, Ce Cui, Yilei Zhao, Rui Hu, Yang Liu, Yahui Zhou, Bo An (Skywork AI, Nanyang Technological University).

Verbatim claims from Abstract:

> "Recent advances in LLM-based agent systems have shown promise on complex, long-horizon tasks, but existing agent protocols (e.g., A2A and MCP) do not adequately support lifecycle-aware coordination across agents, tools, and environments."

> "To address this limitation, we introduce the Tool-Environment-Agent (TEA) protocol, a unified abstraction that models these components as first-class, versioned resources with explicit lifecycles."

> "TEA supports end-to-end context and version management, improving traceability and reproducibility, while also enabling continual self-evolution of agent-associated components."

> "Building on TEA, we present AGENTORCHESTRA, a hierarchical multi-agent framework in which a central planner coordinates specialized sub-agents and dynamically extends capabilities during execution."

> "Experiments on four challenging benchmarks, spanning expert-level agent tasks and scientific/mathematical reasoning, show that AGENTORCHESTRA consistently outperforms strong baselines; in particular, it achieves 89.04% on the GAIA Test set, placing it among the leading methods to the best of our knowledge."

Footnote definition in chunk: unless otherwise specified, agent-associated components include prompts, memory/tool/agent/environment code, and agent outputs (solutions).

Introduction context: strong performance on general-purpose long-horizon tasks across web navigation, computer use, code execution, game playing, and research assistance; but context is scattered across prompts and logs, environment integration relies on brittle glue code, and agent-associated components are typically fixed rather than improved through execution feedback.

## Three protocol-level gaps and TEA comparison
**Covers:** Section 1 gap analysis, Table 1

Table 1 as given in chunk (TEA vs A2A vs MCP; ✓ Supported; ▲ Partial; × Not supported):

| Dimension | TEA (Ours) | A2A | MCP |
|---|---|---|---|
| Core Entities | Tool, Env, Agent | Agent, Tool | Model, Tool |
| Lifecycle & Versioning | ✓ | × | × |
| Entity Transformations | ✓ | × | × |
| Self-Evolution | ✓ | × | × |
| Open Ecosystem | ✓ | ▲ | ▲ |

Three gaps stated:

1. Lifecycle and context management are fragmented — neither A2A nor MCP standardizes primitives for maintaining consistent, versioned execution context across agent-associated components.
2. Self-evolution is not supported at the protocol level — prompts and resources are treated as externally maintained assets rather than components refined from execution feedback under traceable versioning.
3. Environments are not first-class — delegated to application-specific runtimes rather than managed components with explicit boundaries and constraints, so switching/reusing/isolating environments devolves into glue-code orchestration.

MCP credited with tool/resource schemas, discovery, and invocation; A2A with task-level collaboration and messaging; other efforts noted (ANP, SAFEFLOW) for interoperability and safety but treating agents/tools as isolated service endpoints and overlooking environments as dynamic first-class components.

## TEA unified layer and contributions
**Covers:** Section 1 TEA proposal, threefold contributions

TEA described as a unified layer treating environments, agents, and tools as explicitly managed components, standardizing component identifiers, version semantics, and run-scoped context so execution state and artifacts remain traceable across iterations, with environments modeled with explicit boundaries and constraints such as web sandboxes, file systems, and code execution runtimes.

Threefold contributions verbatim in structure:

- Introduce the TEA protocol, unifying environments, agents, and tools as first-class, versioned components with lifecycles to support context management and execution.
- Develop AGENTORCHESTRA, a hierarchical multi-agent system built on TEA, demonstrating scalable orchestration through tree-structured routing and feedback-driven self-evolution.
- Conduct extensive evaluations on four challenging benchmarks, including ablations to isolate the effects of key components.

TEA extends existing standards rather than replacing them; detailed motivations and formalization deferred in chunk to Appendix A, B, C.

## TEA architecture: managers, core protocols, transformations, self-evolution
**Covers:** Section 3–3.4, Figure 1

TEA is fundamentally designed around coroutine-based asynchronous execution, enabling concurrent task processing and parallel multi-agent coordination.

Three primary layers per Figure 1:

- Basic Managers (six): model manager (unified interface over heterogeneous LLM backends), prompt manager (prompt lifecycle/versioning), memory manager (session-based concurrency control for persistence), dynamic manager (runtime code execution and serialization), version manager (evolution histories for all components), tracer (execution trajectories and system-wide telemetry for audit, debugging, and dataset synthesis).
- Core Protocols: Tool Context Protocol (TCP), Environment Context Protocol (ECP), Agent Context Protocol (ACP), each via a context manager plus a server exposing standardized interfaces, each generating a unified contract document (analogous to Agent Skills) aggregating registered components' descriptions.
- Protocol Transformations: bidirectional conversion pathways (e.g., A2T, E2T, A2E) enabling dynamic role reconfiguration.

TCP extends MCP with integrated context engineering and lifecycle management via ToolContextManager + TCPServer; supports loading from local registries and persistent configurations; synthesizes function-calling schemas, natural-language descriptions, and type-safe argument schemas; includes versioning and vector-embedding semantic retrieval.

ECP formalizes computational environments as first-class components with distinct observation and action spaces via EnvironmentContextManager; auto-discovers/registers environment-specific actions into standardized action toolkits (e.g., browser Navigate/Click consolidated into a context-aware toolkit), enabling cross-domain operation without bespoke adaptations.

ACP provides registration, representation, and orchestration of autonomous agents via AgentContextManager, capturing roles, competencies, objectives, and cooperative/competitive/hierarchical dynamics with structured contextual descriptions and relationship representations.

Six transformation categories with chunk examples:

| Transformation | Meaning | Example in chunk |
|---|---|---|
| Agent-to-Tool (A2T) | Encapsulate agent capabilities/reasoning into a standardized tool interface | Deep researcher workflow packaged as general-purpose search tool |
| Tool-to-Agent (T2A) | Map agent goals into parameterized tool invocations | Data analysis agent invoking SQL tools |
| Environment-to-Tool (E2T) | Convert environment actions into standardized tool interfaces | Browser actions exposed as consistent tool calls |
| Tool-to-Environment (T2E) | Elevate tool collections into an environment with shared state | Development toolkit as programming environment for code-edit-compile-debug |
| Agent-to-Environment (A2E) | Expose agent decision rules/state dynamics as operational context | Market agent as trading environment |
| Environment-to-Agent (E2A) | Embed reasoning/decision-making into environment dynamics | Game environment elevated into adaptive opponent agent |

Self-Evolution Module: wraps evolvable components (prompts, tool/agent/environment/memory code, successful solutions) as variables for iterative optimization using textgrad for gradient-based refinement and self-reflection for strategic analysis; optimized components auto-registered as new versions via the version manager.

## AgentOrchestra hierarchical framework
**Covers:** Section 4 opening, Figure 2 (partial)

AgentOrchestra is a concrete instantiation of TEA as a hierarchical multi-agent framework integrating high-level planning with modular collaboration: a central planning agent decomposes complex objectives and delegates sub-tasks to specialized sub-agents for research, web navigation, analysis, tool synthesis, and reporting.

Contrast with flat coordination: orchestrator selecting from a growing global pool with accumulating irrelevant context; AgentOrchestra instead uses hierarchical delegation with localized tool ownership — planner routes each sub-task to a domain-specific sub-agent (or environment) exposing only a curated toolset and local context, turning global coordination into localized routing decisions and supporting tree-structured expansion while keeping decision scope bounded. Includes planning tool actions (create/update/delete/mark plans, track execution states) and handling of objective shifts and unexpected errors via plan updates and feedback.

**Covers:** Chunk 01 title through Section 4 opening (Abstract, Introduction, Related Work 2.1–2.2, TEA Protocol 3–3.4, AgentOrchestra intro, Figures 1–2 partial, Table 1).
