---
type: Research
title: Agentic factories survey — autonomous multi-step workflows with dynamic task graphs
description: Survey of fully autonomous multi-step agentic workflows with dynamic task graphs covering production applications, open-source orchestration frameworks, and practitioner automation patterns.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T13:31:12Z
focus: Survey fully autonomous multi-step agentic workflows with dynamic task graphs (called agentic factories, agent fleets, swarms): (1) which production-grade practical applications actually work today and where the field stands, (2) which open-source frameworks exist for defining and running agentic workflows and graphs with full automation, and how they compare (orchestration model, state, retries/recovery, scheduling/triggering, evals/observability), (3) which recurring patterns practitioners share for running such workflows end-to-end and automating operational and personal routines. In scope: workflow and graph orchestration substrates of any kind. Out of scope: coder harnesses and coding-agent scaffolds — do not collect those.
topics:
  - agentic_factories
  - dynamic_graph_orchestration
  - autonomous_workflow_automation
lenses:
  - tech
  - ai
sources:
  processed: 47
  in_kb: 0
  unreachable: 3
runs:
  - { at: 2026-10-08, added: 47 }
tags:
  - multi-agent-systems
  - orchestration
  - workflow-graphs
  - durable-execution
---

# Agentic factories survey

## How to work through this

Start with `overview.md` for the TL;DR and field status, then `digest.md` for the five-move picture across the three layers. Use `agreements.md` for what the sources jointly establish, `disagreements.md` for checked tensions (none found — only design trade-offs), and `open_questions.md` for the 16 unresolved questions. Then go sub-topic by sub-topic via each `topics/*/digest.md` synthesis, tracing any claim back to the named source summary under `research_topics/`. Use the `lenses/` notes when choosing infrastructure (`tech`) or designing planning loops (`ai`).

## Cross-cutting

- Durable execution with checkpoint/resume/retry is mandatory beyond prototypes: every production-grade engine persists workflow and task state so runs survive crashes, restarts, rate limits, and network failures.
- Human approvals, audit/event logs, and observability are the governance minimum before side effects; `interrupt()` plus `Command({resume})`, approval-gated dispatch, guardrails, and tracing recur across all engine families.
- Work is represented as graphs/nodes plus edges with shared state, not chains — Pregel channels, state-machine transitions, typed pipeline sockets, or AOV precedence edges.
- Multi-agent parallelism buys completeness/breadth at steep token/latency cost (~8.5–15x tokens), justified only for high-value decomposable work.
- Static plans are insufficient; runs need runtime replanning (verify-and-replan DAG updates) or offline workflow search (MCTS/topology optimisation over benchmark evaluations).
- Delegation reduces to handoff (transfer control) vs agents-as-tools/sub-agents (retain ownership), with tools, guardrails, and persistence as companions.
- Unconstrained agent loops are treated as unreliable; autonomy is bounded by typed I/O, frozen surfaces, approved plans, or human gates.
- LLM tokens and I/O waits dominate cost/latency, not orchestration overhead; payload reduction, caching, externalized memory, and not billing idle waits are first-order.
- Production outcomes track evals, prompt/tool design, and operational hardening more than framework novelty or model upgrades.
- The field lacks a shared standard; architectures, protocols, and data formats are fragmented and block interoperability.

## Lenses

| lens | for |
| tech | Software and platform engineers choosing, building or operating agent orchestration and durable workflow infrastructure |
| ai | AI/ML engineers and researchers designing multi-agent systems, planning/replanning loops and automated workflow optimisation |

## Sub-topics

| sub-topic | in one sentence | sources |
| agentic_factories | Production multi-agent systems converge on a small set of orchestration primitives (agents, handoffs/delegation, tools, guardrails, sessions, tracing) with the choice between lightweight SDK runtimes, role/org-chart crews, stateful graphs, event-mesh hosting, and BEAM-native supervision driven by auditability, recovery, and scale needs rather than model power alone. | 16 (15 processed, 1 unreachable) |
| dynamic_graph_orchestration | Dynamic graph orchestration is checkpointed stateful graph execution (Pregel, state-machine, and pipeline variants) extended at runtime by verify-and-replan DAG updates and offline by search-based workflow optimisation, trading parallelism and completeness gains against substantial token and latency cost. | 15 (14 processed, 1 unreachable) |
| autonomous_workflow_automation | Durable execution (persisted state, retries, crash recovery) is the shared foundation for production agent workflows, with platforms diverging on how much autonomy to allow — from fully governed, type-checked and proof-carrying plans down to code-first durable tasks — and converging on human gates, audit trails, and cost/latency control as non-negotiable. | 19 (18 processed, 1 unreachable) |

## Sources

| source | kind | folder |
| A Survey on Agent Workflow -- Status and Future | survey | ~/ai/knowledge/research_topics/multi_agent_systems/AgentWorkflowSurvey |
| trpc-group/trpc-agent-go | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/TrpcAgentGo |
| langchain-ai/langgraph | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/LangGraph |
| kyegomez/swarms | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Swarms |
| VRSEN/agency-swarm | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/AgencySwarm/ |
| conductor-oss/conductor | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Conductor/ |
| langchain-ai/langgraphjs | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Langgraphjs |
| How we built our multi-agent research system | primary-research | ~/ai/knowledge/research_topics/multi_agent_systems/MultiAgentResearchSystem/ |
| deerwork-ai/deer-workflow | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/DeerWorkflow |
| receptron/graphai | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Graphai/ |
| AutoGen vs CrewAI vs LangGraph vs OpenAI Agents Framework | survey | ~/ai/knowledge/research_topics/multi_agent_systems/AutoGenVsCrewAIVsLangGraphVsOpenAIAgentsFramework |
| SolaceLabs/solace-agent-mesh | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/SolaceAgentMesh |
| crewAIInc/crewAI | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/CrewAI/ |
| microsoft/agent-framework | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/MicrosoftAgentFramework |
| julep-ai/julep | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Julep |
| apache/burr | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/ApacheBurr |
| triggerdotdev/trigger.dev | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/TriggerDev |
| hatchet-dev/hatchet | announcement | unreachable: the entry did not pass verification: verify: wiki page 08-contributing.md looks like site chrome (contributing) |
| Verified Multi-Agent Orchestration: A Plan-Execute-Verify-Replan Framework for Complex Query Resolution | primary-research | ~/ai/knowledge/research_topics/multi_agent_systems/VerifiedMultiAgentOrchestration |
| Show HN: Flow – A dynamic task engine for building AI agents | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Flow |
| BUPT-GAMMA/MASFactory | primary-research | ~/ai/knowledge/research_topics/multi_agent_systems/Masfactory |
| iflytek/astron-agent | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/AstronAgent/ |
| Comparing LLM Agent Frameworks Controllability and Convergence: LangGraph vs AutoGen vs CrewAI | survey | unreachable: Child Workflow execution failed |
| openai/openai-agents-js | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/OpenaiAgentsJs |
| A Declarative Language for Building And Orchestrating LLM-Powered Agent Workflows | primary-research | ~/ai/knowledge/research_topics/multi_agent_systems/ADeclarativeLanguageForBuildingAndOrchestratingLlmPoweredAgentWorkflows |
| Flow: Modularized Agentic Workflow Automation | primary-research | ~/ai/knowledge/research_topics/multi_agent_systems/FlowModularizedAgenticWorkflowAutomation |
| EvoAgentX: An Automated Framework for Evolving Agentic Workflows | primary-research | ~/ai/knowledge/research_topics/multi_agent_systems/EvoAgentX/ |
| openai/openai-agents-python | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/OpenaiAgentsPython |
| deepset-ai/haystack | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Haystack/ |
| weibocom/rill-flow | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/RillFlow |
| langgenius/dify | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Dify |
| LLMOps in Production: Another 419 Case Studies of What Actually Works | survey | ~/ai/knowledge/research_topics/multi_agent_systems/LlmOpsInProductionAnother419CaseStudies/ |
| caipe-io/ai-platform-engineering | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/AiPlatformEngineering/ |
| FAME: QoS-aware Async Service Orchestration for Agentic Workflows | primary-research | ~/ai/knowledge/research_topics/multi_agent_systems/FameQosAwareAsyncServiceOrchestrationForAgenticWorkflows |
| Language Agents as Optimizable Graphs | primary-research | unreachable: the entry did not pass verification: verify: wiki page 08-discussion-and-acknowledgments.md looks like site chrome (acknowledgment) |
| langgraph4j/langgraph4j | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Langgraph4j |
| GraphFlow: An Architecture for Formally Verifiable Visual Workflows Enabling Reliable Agentic AI Automation | primary-research | ~/ai/knowledge/research_topics/multi_agent_systems/GraphFlow |
| AI agent orchestration | tutorial | ~/ai/knowledge/research_topics/multi_agent_systems/AiAgentOrchestrationForProductionSystems |
| Production-ready agents with the OpenAI Agents SDK + Temporal | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/OpenAIAgentsSdkTemporal |
| Show HN: Jido 2.0, Elixir Agent Framework | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Jido20 |
| POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation | primary-research | ~/ai/knowledge/research_topics/multi_agent_systems/PolarisTypedPlanningAndGovernedExecution |
| FoundationAgents/AFlow | primary-research | ~/ai/knowledge/research_topics/multi_agent_systems/AFlow |
| activepieces/activepieces | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Activepieces |
| openai/swarm | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Swarm |
| Show HN: ControlFlow – open-source AI workflows | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/ControlFlow/ |
| flyteorg/flyte | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Flyte |
| Show HN: Hephaestus – Autonomous Multi-Agent Orchestration Framework | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Hephaestus |
| agentjido/jido | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Jido |
| langflow-ai/langflow | announcement | ~/ai/knowledge/research_topics/multi_agent_systems/Langflow |
| AgentOrchestra: Orchestrating Multi-Agent Intelligence with the Tool-Environment-Agent(TEA) Protocol | primary-research | ~/ai/knowledge/research_topics/multi_agent_systems/AgentOrchestra |
