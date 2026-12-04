[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Contextual Execution Environments and Protocol Transformations
**In one sentence:** The TEA Protocol provides unified contextual management for tools (TCP), environments (ECP), and agents (ACP) plus six typed transformations between them and a self-evolution module, all formalized as tuples with versioned configs, semantic retrieval, and contract generation.
## Key points
- Environment Context Protocol (ECP) uses two core components — EnvironmentContextManager and ECPServer — mirroring TCP architecture to manage environments rather than standalone tools.
- Each environment exposes a set of invocable actions plus state (observation) via state queries, where actions modify state and ECP maintains state coherence through standardized action interfaces.
- Agent Context Protocol (ACP) uses AgentContextManager and ACPServer, managing agents via semantically enriched metadata capturing roles, competencies, and objectives, with cooperative, competitive, and hierarchical relationship representations.
- Six protocol transformations enable dynamic role reconfiguration: Agent-to-Tool (A2T), Environment-to-Tool (E2T), Agent-to-Environment (A2E), Tool-to-Environment (T2E), Tool-to-Agent (T2A), and Environment-to-Agent (E2A).
- Self-Evolution Module wraps prompts, tool code, agent code, memory code, environment code, and execution solutions as evolvable variables, optimized by textgrad (Yuksekgonul et al., 2025) and self-reflection, with accepted versions registered via the version manager with lineage and rollback support.
- Formal TEA definition: `TEA = ⟨TCP, ECP, ACP, M, PTEA⟩` where M includes model, prompt, memory, dynamic, version managers and tracer, and PTEA requires interface consistency and closure/compositionality.
- All three context protocols (TCP/ECP/ACP) support loading from local registries and persistent configurations, version management, semantic retrieval via vector database (embedding service ξ), and contract generation.
---
## Environment Context Protocol (ECP)
**Covers:** ECP definition and motivation

To overcome limitations of ad-hoc environment handling that complicate "consistent state maintenance and coordination in multi-agent scenarios," ECP "establishes unified interfaces and contextual management across diverse computational environments."

- Core components: EnvironmentContextManager and ECPServer.
- Model: "each environment provides a set of actions that agents can invoke, where each action represents an operation that agents can perform to interact with the environment."
- "Each environment maintains its own state (observation) accessible through state queries, while actions provide the means for agents to interact with and modify this state."
- Capabilities: loading from local registries and persistent configurations; automatic discovery and registration of all actions in each environment; version management; semantic retrieval; contract generation.
- Key distinction: "ECP manages environments (which encapsulate observation and action spaces) rather than standalone tools."

## Agent Context Protocol (ACP) — C.2.3
**Covers:** C.2.3 Agent Context Protocol

Existing frameworks "such as A2A (Google, 2025), typically rely on ad-hoc strategies" with three limitations cited: (1) lack of standardized representations of agent attributes (roles, competencies, objectives) causing poor interoperability; (2) insufficient formalization of inter-agent interactions (delegation, collaboration, hierarchical organization); (3) failure to encode contextual relationships between agents and environments/tools.

ACP response:

- Components: AgentContextManager and ACPServer, "similar architecture to TCP and ECP."
- Supports loading from local registries and persistent configurations; version management; semantic retrieval; contract generation.
- Key distinction: "ACP manages agents (autonomous components with reasoning capabilities) rather than tools or environments."
- "establishes a unified schema for representing agents through semantically enriched metadata that captures agents' roles, competencies, and objectives."
- "formalizes the modeling of inter-agent dynamics, allowing for cooperative, competitive, and hierarchical configurations through structured relationship representations."
- "enables persistent state tracking across tasks and sessions, ensuring continuity and context preservation."

## Protocol Transformations — C.3
**Covers:** C.3 Protocol Transformations

> "While TCP, ECP, and ACP provide independent specifications for tools, environments, and agents, practical deployment requires interoperability across these protocols."

| Transformation | Direction | Mechanism in chunk |
|---|---|---|
| Agent-to-Tool (A2T) | Agent → Tool | Encapsulates agent capabilities and reasoning into standardized tool interface; example deep-researcher workflow (generate queries → extract insights → produce summaries) for internet-scale retrieval |
| Tool-to-Agent (T2A) | Tool → Agent | Designates tools as operational actuators; agent reasons at higher level, delegates execution (e.g., SQL tools for data analysis, image editing tools for design agent) |
| Environment-to-Tool (E2T) | Environment → Tool | Converts environment actions into tool interfaces; example browser Navigate, GoBack, Click consolidated into context-aware toolkit |
| Tool-to-Environment (T2E) | Tools → Environment | Elevates tool collection into environment abstraction with coherent action space under shared state and contextual rules; example programming toolkit (editing, compilation, debugging) |
| Agent-to-Environment (A2E) | Agent → Environment | Encapsulates agent as interactive environment exposing decision rules and state dynamics; examples market agent with trading rules, human agent modeled as environment |
| Environment-to-Agent (E2A) | Environment → Agent | Embeds reasoning into state dynamics; example adversarial-game environment becoming opponent agent that adjusts difficulty and interaction patterns |

> "These six transformation categories establish a comprehensive framework for dynamic resource orchestration within the TEA Protocol."

## Self-Evolution Module — C.4
**Covers:** C.4 Self-Evolution Module

Evolvable variables: prompts; tool code; agent code; memory code; environment code; agent execution solutions (successful task completion strategies).

Two algorithms:

- **TextGrad (Yuksekgonul et al., 2025):** treats target component "as an optimizable variable and uses feedback from execution to drive iterative updates" from task outcomes, trace data, constraint violations, tool errors, intermediate checks, and scalar scores; runs component, collects trace via tracer, prompts LLM to attribute errors to spans and produce edit directions, applies edits, validates on held-out traces, keeps update only if improved; repeats for "a small number of iterations," then registers new version "with its lineage and associated trace."
- **Self-reflection:** summarizes trace into compact diagnosis (failure points, missing information, incorrect assumptions, unsafe actions), selects variables by causal contribution, proposes targeted changes (rewrite prompt, refine tool schema, adjust planning heuristic, patch tool), re-executes under same boundaries, verifies via tracer, commits with "rollback support."

> "When components are optimized during task execution, the optimized versions are automatically registered as new versions through the version manager."

## Formalization — C.5 (Definitions 1–10)
**Covers:** C.5 Formalization, Definitions 1–10

- Definition 1: `TEA = ⟨TCP, ECP, ACP, M, PTEA⟩` with `{A2T, E2T, T2E, T2A, A2E, E2A} ⊆ PTEA` satisfying (i) interface consistency and (ii) closure/compositionality.
- Definition 2 (Tool): `T = ⟨nT, dT, mT, gT, ϕT⟩` where `gT ∈ {True, False}` is self-evolution flag and `ϕT : IT → OT`.
- Definition 3: `ToolConfig = ⟨T, vT, CT, FT⟩` with version string, source code, and `FT = {Ffc,T, Ftext,T, Fschema,T}`.
- Definition 4: `TCP = ⟨T, C, S, I⟩` with state mappings ρ (active registry) and η (version history), embedding service `ξ : (dT, mT) → Rd`, and interfaces init, register, get, info, retrieve, list, update, copy, unregister, restore, vars, setvars, invoke, contract, save, load; supports A2T via `ιA : A ↦ T` and E2T via `Λ : E ↦ (SE, KE)`.
- Definition 5 (Environment): `E = ⟨nE, dE, mE, gE, AE, σE, τE⟩` with action space AE, state retrieval `σE : ⊥ → SE`, action execution `τE : S × D → Oa`.
- Definition 6: `EnvironmentConfig = ⟨E, vE, CE, AE, RE⟩` with rules string RE.
- Definition 7: `ECP = ⟨E, C, S, I⟩` with embedding `ξ : (dE, mE, AE) → Rd` and interfaces including state and invoke by (env_name, action_name, action_args); supports A2E via `ΩA : A ↦ E` and T2E via `Γ : (S, K) ↦ E`.
- Definition 8 (Agent): `A = ⟨nA, dA, mA, gA⟩`.
- Definition 9: `AgentConfig = ⟨A, vA, CA, FA⟩` with function-calling schemas, natural-language descriptions, and Pydantic BaseModel argument schemas.
- Definition 10: `ACP = ⟨A, C, S, I⟩` with embedding `ξ : (dA, mA) → Rd` and interfaces including invoke by (agent_name, input); supports T2A via `κT : T ↦ A` and E2A via `ΨE : E ↦ A`.
