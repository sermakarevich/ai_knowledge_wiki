# Agreements: agentic factories survey 202610

Scope: `topics/*/digest.md` (01-agentic_factories, 02-dynamic_graph_orchestration, 03-autonomous_workflow_automation) and the `[[research_topics/multi_agent_systems/<Name>/summary|...]]` summaries they link. No wiki pages, raw sources, or web.

## Durable execution with checkpoint/resume/retry is mandatory beyond prototypes

Backed by:

- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/Conductor/summary|Conductor]] (server-side deterministic engine, persisted definition/state/queue snapshots, restart/rerun/retry/pause/resume)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/TriggerDev/summary|Trigger.dev]] (TypeScript durable tasks, checkpointed resume, queues, run-store recovery)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/OpenAIAgentsSdkTemporal/summary|Temporal × OpenAI Agents]] (Agents SDK invocations as Temporal Activities with retry/state/crash recovery, zero-code-change migration)
- [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/LangGraph/summary|LangGraph]] (per-thread checkpoint savers, resume, time-travel; in-memory only for testing)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/ApacheBurr/summary|Burr]] (explicit state machine, pluggable persisters by partition/app/sequence, resume)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/Julep/summary|Julep]] (durable dataflows compiling to frozen IR, Temporal backend, safe retries)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/GraphFlow/summary|GraphFlow]] (durable runtime with append-only event log, retries/waits, deterministic replay)

Strength: strongest. Independent engine families (JVM/Spring, TypeScript/FaaS, Python graph, Python state machine, Temporal platform) document the same executable contract in repo code with file/line grounding; two papers add controlled measurements (FAME short/long workloads; POLARIS/GraphFlow pilots). They do not measure the same metric — engines assert capability contracts, papers measure cost/completion — but the capability claim (persist state, survive crash/restart/rate-limit, resume/replay) is identical across implementations.

Holds: for any multi-step workflow with side effects, long waits, or crash/restart exposure. Not claimed for single-turn or in-memory demos.

## Human approvals, audit/event logs, and observability are the governance minimum before side effects

Backed by:

- [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/OpenaiAgentsPython/summary|AgentsPython]] and [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/OpenaiAgentsJs/summary|AgentsJS]] (approval pause/resume via serialized RunState, input/tool/output guardrails, tracing spans)
- [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/LangGraph/summary|LangGraph]] plus JS/JVM ports pattern (interrupts, `Command({resume})`, halt_before/after, state inspection) — counted once as one family
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/ApacheBurr/summary|Burr]] (halt/entry-exit sentinels, tracking UI)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/Conductor/summary|Conductor]], [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/TriggerDev/summary|Trigger.dev]], [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/Activepieces/summary|Activepieces]], [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/Julep/summary|Julep]] (human gates/waitpoints, idempotent retries, audit trails)
- [[research_topics/multi_agent_systems/research_scientific_deep_research_agents/MultiAgentResearchSystem/summary|AnthropicMAS]] (durable resumable execution, full tracing with privacy-preserving monitoring, rainbow deployments)
- [[research_topics/multi_agent_systems/surveys_production_landscape/LlmOpsInProductionAnother419CaseStudies/summary|LLMOps419]] (supervisor-agent decomposition only pays off with eval-driven ops, human approvals, observability across 419 production cases)
- [[research_topics/multi_agent_systems/surveys_production_landscape/AutoGenVsCrewAIVsLangGraphVsOpenAIAgentsFramework/summary|FrameworkCompare]] (observability/recovery as first-class selection criteria across four philosophies)

Strength: strong. Combines first-party engineering reports (Anthropic), a broad secondary production corpus (419 cases), executable SDK/engine contracts (approvals, guardrails, tracing), and vendor-adjacent comparison guidance. Same governance surface recurs; measurement differs (Anthropic reports operational necessity, ZenML reports cross-case convergence, repos document interfaces without comparative evaluation).

Holds: in production or any run with external writes, regulated data, or long-horizon state. In controlled demos without side effects the minimum is routinely skipped.

## Work is represented as graphs/nodes plus edges with shared state, not chains

Backed by:

- [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/LangGraph/summary|LangGraph]] (Pregel StateGraph, channels/reducers, compiled graph)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/ApacheBurr/summary|Burr]] (explicit Python state machine with declared reads/writes)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/Graphai/summary|GraphAI]] (YAML/JSON dataflow graphs, TaskManager concurrency)
- [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/Haystack/summary|Haystack]] (typed component sockets, Pipeline DAGs, SuperComponent nesting)
- [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/Masfactory/summary|MASFactory]] (Node/Edge graphs with Loop/Switch routing, AML serialization)
- [[research_topics/multi_agent_systems/scaling_collective_dynamics_optimization/FlowModularizedAgenticWorkflowAutomation/summary|Flow paper]] (activity-on-vertex graph with precedence edges)
- [[research_topics/multi_agent_systems/research_scientific_deep_research_agents/VerifiedMultiAgentOrchestration/summary|VMAO]] (typed sub-question DAG with dependencies/priorities)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/Conductor/summary|Conductor]] (versioned JSON graphs with branches, fan-out, dynamic forks, sub-workflows)

Strength: strong on representation, moderate on measurement. Eight independent implementations converge on nodes+edges+shared-state with different channel/state-machine/socket/AOV encodings; all are repo-documented executable contracts with file/line grounding. They do not run the same benchmark; agreement is architectural, not quantitative.

Holds: for multi-step orchestration with branching, parallelism, or cycles. Single-action loops (e.g. fixed browser-agent step) are the explicit exception.

## Multi-agent parallelism buys completeness/breadth at steep token/latency cost, justified only for high-value decomposable work

Backed by:

- [[research_topics/multi_agent_systems/research_scientific_deep_research_agents/MultiAgentResearchSystem/summary|AnthropicMAS]] (+90.2% over single-agent at ~15× token cost; 3–5 parallel subagents cut time up to 90% on complex queries)
- [[research_topics/multi_agent_systems/research_scientific_deep_research_agents/VerifiedMultiAgentOrchestration/summary|VMAO]] (completeness 4.2 vs 3.1 and source quality 4.1 vs 2.6 on 25 expert queries; 850K vs 100K tokens, 8.5× cost; most queries stop on resource limits)
- [[research_topics/multi_agent_systems/scaling_collective_dynamics_optimization/FlowModularizedAgenticWorkflowAutomation/summary|Flow paper]] (93% success, 3.54/4 rating vs AutoGen/MetaGPT/CAMEL; updates add overhead in every model-task cell)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/FameQosAwareAsyncServiceOrchestrationForAgenticWorkflows/summary|FAME]] (8–43% overall savings on short workloads despite 8–12× platform savings because LLM tokens dominate; 3–8× cheaper than Durable/Step Functions on long ML workloads)
- [[research_topics/multi_agent_systems/surveys_production_landscape/LlmOpsInProductionAnother419CaseStudies/summary|LLMOps419]] (cost-aware serving/tiering and context reduction as production pattern)

Strength: strong quantitative agreement across independent controlled evaluations. Settings differ (internal research eval, 25 market-research queries with two-stage LLM-plus-expert judging, website/slides/game builds with human ratings, AWS cost/latency baselines) and metrics differ (win rate, completeness score, success/rating, cents/latency), but the direction and magnitude pattern repeats: material quality/breadth gain with multiples-higher tokens/time. Samples are modest (25 queries; 3 tasks × 2 models) and single-model-family in VMAO/Flow.

Holds: in controlled tasks where work decomposes into parallel searchable/buildable subtasks and information exceeds a single window. Fails where agents must share one context or coordinate tightly (e.g. most coding tasks per Anthropic).

## Static plans are insufficient; runs need runtime replanning or offline workflow search

Backed by:

- [[research_topics/multi_agent_systems/research_scientific_deep_research_agents/VerifiedMultiAgentOrchestration/summary|VMAO]] (verify collective completeness with independent judge; adaptive retry/add sub-questions until stop conditions)
- [[research_topics/multi_agent_systems/scaling_collective_dynamics_optimization/FlowModularizedAgenticWorkflowAutomation/summary|Flow paper]] (LLM global inspector regenerates candidates, selects for parallelism/low dependency complexity; masking ablations isolate the updater)
- [[research_topics/multi_agent_systems/scaling_collective_dynamics_optimization/AFlow/summary|AFlow]] (LLM-driven MCTS over code-represented Workflows with benchmark-scored rounds, convergence stopping, frozen per-dataset winner)
- [[research_topics/multi_agent_systems/scaling_collective_dynamics_optimization/EvoAgentX/summary|EvoAgentX]] (unified TextGrad/MIPRO prompt plus SEW/AFlow topology optimization driven by evaluation feedback; HotPotQA/MBPP/MATH/GAIA gains)

Strength: moderate-strong. Two online-replanning papers (live DAG mutation from global progress) and two offline-search systems (structure search over repeated benchmark evals, winner frozen to file) independently assume the initial decomposition will be wrong. Both paper pairs report controlled comparisons with numbers, but on modest query sets, single model families, and completeness/accuracy judges rather than shared benchmarks. Agreement is on the mechanism need, not on online vs offline choice.

Holds: for open-ended, information-rich work where decomposition misses aspects or execution variance creates gaps. Less relevant for fixed short pipelines with well-defined sources.

## Delegation reduces to handoff (transfer control) vs agents-as-tools/sub-agents (retain ownership), with tools, guardrails, and persistence as companions

Backed by:

- [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/OpenaiAgentsPython/summary|AgentsPython]] (Agent + Runner turn loop; handoffs vs agents-as-tools; guardrails, HITL approvals, sessions, tracing)
- [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/OpenaiAgentsJs/summary|AgentsJS]] (same core engine with provider-agnostic core plus OpenAI default)
- [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/Swarm/summary|Swarm]] (minimal stateless handoff reference, caller-owned replay; explicitly superseded by Agents SDKs — predecessor, not second vote on novelty)
- [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/AgencySwarm/summary|AgencySwarm]] (org-chart communication flows enforced through send-message/handoff tools, run-scoped shared context over the SDK)

Strength: moderate. Two independent SDK implementations (Python, JS) plus one orchestration layer (Agency Swarm) document the same two-mechanism split with matching companions (tools, guardrails, sessions/threads, tracing). Swarm corroborates the primitive but is the acknowledged experimental predecessor, so it does not add independent production weight. No shared benchmark; agreement is on API/runtime contracts.

Holds: for SDK-loop orchestration (code-first turn loops). Ticket/Kanban, YAML-declarative, and protocol-resource systems use different control vocabularies.

## Unconstrained agent loops are treated as unreliable; autonomy is bounded by typed I/O, frozen surfaces, or approved plans

Backed by:

- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/PolarisTypedPlanningAndGovernedExecution/summary|POLARIS]] (typed, policy-tagged agent library; type-checked DAG plans; rubric selection; validator-gated execution; 160-invoice synthetic suite + SROIE)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/GraphFlow/summary|GraphFlow]] (agents select/parameterize pre-approved diagrams; proof-checked verified core + durable runtime; 8,728-run clinical pilot of unverified prototype)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/Julep/summary|Julep]] (define-by-construction flows compiling to frozen IR; closed decision vocabulary; write-only vault; MCP surface pinning)
- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/ControlFlow/summary|ControlFlow]] (observable typed tasks with validators; declared tools; closed outputs; archived into Marvin)

Strength: moderate. One controlled paper eval (POLARIS precision/recall), one real-world pilot without verified-core evaluation (GraphFlow), and two repo contracts (frozen IR, typed tasks) converge on the same constraint direction from different enforcement points (compile-time verification vs frozen artifacts vs task validators). They do not measure the same thing; agreement is on design rule, not on where governance should live.

Holds: for back-office, clinical, or any auditable automation with side effects. For exploratory research/cooding loops the bound is looser (bounded loops over declared tasks/tools).

## LLM tokens and I/O waits dominate cost/latency, not orchestration overhead; payload reduction and caching are first-order

Backed by:

- [[research_topics/multi_agent_systems/durable_workflow_execution_platforms/FameQosAwareAsyncServiceOrchestrationForAgenticWorkflows/summary|FAME]] (input tokens ~61–94% of short-tool cost; S3 handle passing + caching cut input tokens ~85%, total cost up to ~9×, latency up to 17× on Reflexion; orchestration overhead secondary)
- [[research_topics/multi_agent_systems/protocols_discovery_communication_shared_context/ADeclarativeLanguageForBuildingAndOrchestratingLlmPoweredAgentWorkflows/summary|Declarative Agent DSL]] (PayPal scale; sub-100ms orchestration overhead; P95 185ms vs 240ms)
- [[research_topics/multi_agent_systems/surveys_production_landscape/AiAgentOrchestrationForProductionSystems/summary|Redis orchestration guide]] (retrieval 40–50% of execution time; sliding-window/vector memory, summarization, semantic caching as first-order; vendor-claimed 70% cost cut — marketing-grade)
- [[research_topics/multi_agent_systems/scaling_collective_dynamics_optimization/FlowModularizedAgenticWorkflowAutomation/summary|Flow paper]] (Flow without updates fastest in all cells; updates add overhead in every cell but still beat baselines)

Strength: moderate, downgraded by source mix. FAME provides reproducible AWS measurements (26 short tasks over 10 MCP servers + 2 MLZero workloads); the DSL paper provides a single industrial case study; the Redis guide provides undisclosed-methodology vendor claims; the Flow paper provides time-cost tables. Direction agrees; magnitudes are not comparable.

Holds: for retrieval- and tool-heavy agentic workloads with large payloads. For payload-light lookups caching helps little and orchestration choice matters less.

## Production outcomes track evals, prompt/tool design, and operational hardening more than framework novelty or model upgrades

Backed by:

- [[research_topics/multi_agent_systems/research_scientific_deep_research_agents/MultiAgentResearchSystem/summary|AnthropicMAS]] (heuristic prompt engineering primary fix lever; outcome evals from ~20 real queries with LLM-judge + human review; token/model-choice variance analysis)
- [[research_topics/multi_agent_systems/surveys_production_landscape/LlmOpsInProductionAnother419CaseStudies/summary|LLMOps419]] (419-case convergence: retrieval grounding, supervisor orchestration with guardrails, tiered models, continuous eval/observability; careful setup/testing/HITL matter more than bigger/newer model)
- [[research_topics/multi_agent_systems/surveys_production_landscape/AutoGenVsCrewAIVsLangGraphVsOpenAIAgentsFramework/summary|FrameworkCompare]] (selection by auditability/recovery/velocity rather than model power; consistent with repo evidence but without independent measurements)
- [[research_topics/multi_agent_systems/scaling_collective_dynamics_optimization/EvoAgentX/summary|EvoAgentX]] and [[research_topics/multi_agent_systems/scaling_collective_dynamics_optimization/AFlow/summary|AFlow]] (evaluation-feedback-driven prompt/topology gains on HotPotQA/MBPP/MATH/GAIA)

Strength: weak-moderate. Anthropic is a first-party measured report; ZenML is a broad but secondary-summary corpus; Galileo is vendor-adjacent guidance; EvoAgentX/AFlow are optimizer benchmarks on modest sets. All point the same way but none isolates framework novelty vs ops rigor in a shared controlled test.

Holds: for production deployment and last-mile reliability work. For benchmark-peak chasing, model choice still moves variance substantially (per Anthropic token/model analysis).

## The field lacks a shared standard; architectures, protocols, and data formats are fragmented

Backed by:

- [[research_topics/multi_agent_systems/surveys_production_landscape/AgentWorkflowSurvey/summary|Agent Workflow Survey]] (20+ systems classified; explicit diagnosis: disparate architectures, interface standards, protocols, data formats block interoperability)
- [[research_topics/multi_agent_systems/agent_frameworks_multi_agent_sdks/AgentOrchestra/summary|AgentOrchestra]] (A2A/MCP credited but faulted for treating agents/tools as isolated endpoints and overlooking environments; motivates versioned TEA lifecycle layer)

Strength: weak (diagnostic agreement, not measured). One comprehensive snapshot survey (already dated relative to 2025–2026 systems) plus one paper's motivation section independently diagnose the same fragmentation from different angles (ecosystem survey vs protocol-gap analysis). No common metric.

Holds: as a field-level characterization at survey time. Does not preclude pairwise interop (A2A/MCP adapters) in specific stacks.
