> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Agentic factories: multi-agent orchestration frameworks and production systems

**In one sentence:** The sources jointly establish that production multi-agent systems converge on a small set of orchestration primitives (agents, handoffs/delegation, tools, guardrails, sessions, tracing) with the choice between lightweight SDK runtimes, role/org-chart crews, stateful graphs, event-mesh hosting, and BEAM-native supervision driven by auditability, recovery, and scale needs rather than model power alone.

## Key points
- OpenAI's Python and JS Agents SDKs standardize the same minimal runtime — Agent plus Runner turn loop with handoffs, agents-as-tools, guardrails, HITL approvals, sessions, and tracing — provider-agnostic at the core with an OpenAI default, and the older Swarm repo is the explicitly experimental, stateless, single-provider predecessor now superseded by those SDKs [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/OpenaiAgentsPython/summary|AgentsPython]], [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/OpenaiAgentsJs/summary|AgentsJS]], [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/Swarm/summary|Swarm]].
- Role- and org-chart-style frameworks layer opinionated collaboration over that loop: CrewAI pairs autonomous role-based Crews (sequential/hierarchical) with event-driven Flows plus checkpointing and a commercial deployment plane, while Agency Swarm models the automation as an organization with directional communication flows enforced through send-message/handoff tools and run-scoped shared context [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/CrewAI/summary|CrewAI]], [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/AgencySwarm/summary|AgencySwarm]].
- Independent comparison and production evidence agree on the selection logic: LangGraph-style stateful graphs give deterministic checkpointing and replay for auditable workflows, conversational frameworks give flexible repair at loop risk, and lightweight SDKs win on velocity — while Anthropic's orchestrator-worker research system (+90.2% over single-agent at ~15x token cost) and 419 ZenML production cases show supervisor-agent decomposition only pays off with eval-driven ops, human approvals, and observability [[research_topics/multi_agent_systems/surveys_production_landscape/AutoGenVsCrewAIVsLangGraphVsOpenAIAgentsFramework/summary|FrameworkCompare]], [[research_topics/multi_agent_systems/research_scientific_deep_research_agents/MultiAgentResearchSystem/summary|AnthropicMAS]], [[research_topics/multi_agent_systems/surveys_production_landscape/LlmOpsInProductionAnother419CaseStudies/summary|LLMOps419]].
- Enterprise hosting takes two distinct paths: Solace Agent Mesh runs ADK agents as discoverable A2A services over a Solace event broker with YAML configuration (now deprecated and read-only), whereas Microsoft Agent Framework is a multi-language (Python/.NET/Go) production substrate with builder-composed workflows, checkpointing, streaming, HITL, declarative YAML agents, and protocol adapters [[research_topics/multi_agent_systems/protocols_discovery_communication_shared_context/SolaceAgentMesh/summary|SolaceMesh]], [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/MicrosoftAgentFramework/summary|MSAgentFramework]].
- Swarms offers the broadest prebuilt topology catalog (sequential, concurrent, rearrange/flow-DSL, graph, mixture-of-agents, voting/council) with LiteLLM provider abstraction and bidirectional MCP serving, trading larger API surface for fast assembly of batch multi-agent pipelines [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/Swarms/summary|Swarms]].
- The BEAM/Elixir line argues runtime matters: Jido formalizes agents as immutable structs with pure `cmd/2` plus runtime-executed directives over OTP supervision (AI kept in optional companion packages), Jido 2.0 is a simplification rewrite after 1.0's overengineering, and Hephaestus builds semi-structured coding factories on top — Kanban-ticketed phases with discovery-driven branching, per-agent git worktrees, and Guardian/Conductor monitoring [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/Jido/summary|Jido]], [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/Jido20/summary|Jido2]], [[research_topics/multi_agent_systems/coding_agent_orchestration/Hephaestus/summary|Hephaestus]].
- The research frontier pushes orchestration into the protocol layer: AgentOrchestra's Tool-Environment-Agent protocol versions tools, environments, and agents as first-class resources with self-evolution from execution feedback, reaching 89.04% on GAIA Test with hierarchical planner plus specialist sub-agents [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/AgentOrchestra/summary|AgentOrchestra]].

---
## What the sources agree on
- Delegation reduces to two mechanisms (transfer control via handoff vs keep ownership via agents/sub-agents-as-tools), with tools, guardrails, and conversation persistence as mandatory companions.
- Prompt design, evaluation on real queries, and operational hardening (durable execution, tracing, staged deployment, human approvals) matter more for production outcomes than framework novelty or model upgrades.
- Multi-agent parallelism buys breadth and coverage at steep token/latency cost, so it is only justified for high-value, decomposable, information-rich work.

## Where they differ
- State ownership: caller-owned replay (Swarm), SDK session backends (Agents SDKs, CrewAI checkpoints), broker/SQL persistence (Solace, Hephaestus), OTP process state (Jido).
- Control model: code-first SDK loops vs YAML-declarative agents (Solace, Microsoft) vs flow DSLs (Swarms rearrange, CrewAI Flows) vs ticket/Kanban branching (Hephaestus) vs versioned protocol resources (AgentOrchestra).
- Scope of the framework: minimal loop reference (Swarm), focused orchestration layer over a vendor SDK (Agency Swarm), catalog of topologies (Swarms), full enterprise plane (CrewAI AMP, Microsoft hosting adapters), or runtime-first supervision (Jido).

## Evidence quality
- Strongest: first-party engineering reports with measured deltas (Anthropic orchestrator-worker gains and cost multipliers; AgentOrchestra benchmark ablations) and large repo-level technical analyses with file/line grounding.
- Moderate: framework comparison guidance (vendor-adjacent Galileo piece, consistent with repo evidence but without independent measurements) and the ZenML 419-case corpus (broad production signal, but secondary summaries rather than primary data).
- Weakest: release-announcement material (Jido 2.0 post) and the skipped Medium comparison (src-23), which contributes nothing.

## Sources in this sub-topic
| source | kind | what it contributes |
| src-04 | repo | Swarms topology catalog, LiteLLM abstraction, MCP serving |
| src-05 | repo | Agency Swarm org-chart flows over OpenAI Agents SDK |
| src-08 | article | Anthropic orchestrator-worker architecture, evals, production hardening |
| src-11 | article | AutoGen vs CrewAI vs LangGraph vs OpenAI framework selection guidance |
| src-12 | repo | Solace event-mesh A2A hosting (deprecated) |
| src-13 | repo | CrewAI Crews + Flows, checkpointing, AMP deployment plane |
| src-14 | repo | Microsoft multi-language production agent framework |
| src-23 | skipped | Child Workflow execution failed |
| src-24 | repo | OpenAI Agents SDK for JS/TS runtime |
| src-28 | repo | OpenAI Agents SDK for Python runtime |
| src-32 | article | 419 production LLMOps cases incl. supervisor-agent patterns |
| src-40 | article | Jido 2.0 BEAM-first simplification rationale |
| src-44 | repo | Swarm minimal handoff reference (superseded by Agents SDK) |
| src-47 | article | Hephaestus ticketed-phase coding orchestration |
| src-48 | repo | Jido OTP-native agent coordination layer |
| src-50 | paper | AgentOrchestra TEA protocol and benchmark results |
