# Multi-Agent Systems

Research on **multi-agent coordination, workflow orchestration, and collective intelligence** across LLM-based agents. Covers cooperation vs. competition, failure attribution, scaling laws, and the specification gap between roles.

## Papers

- [[S3SimpleScalingSwarms/summary]] — N copies of one shared policy learn organization from a team reward and free messaging — no leaders, roles or turn order; org emerges from cooperative RL.
- [[AgenshScalingOrganizationalIntelligenceTo1024Agents/summary]] — Self-organized multi-agent harness with no central orchestrator: 1,024 equal workers rebuild complex software from scratch via shared workspace and self-assignment.
- [[AIRA2OvercomingBottlenecksInAIResearchAgents/summary-alt]] / [[AIRA2OvercomingBottlenecksInAIResearchAgents/summary]] — Async multi-GPU workers + tamper-proof evaluation + ReAct operators; 76% percentile on MLE-bench-30.
- [[ASurveyOfWorkflowOptimizationForLlmAgents/summary]] — Unifies 77 works via the Agentic Computation Graph abstraction; graph-level optimization beats prompt tuning.
- [[AgenticAiAndTheNextIntelligenceExplosion/summary]] — Argues the next intelligence explosion will be plural/social — communities of agents, not a monolithic ASI.
- [[AgenticRsArchitecture/summary]] — AutoModel: three cooperating evolution agents automate the full recommender system lifecycle.
- [[AutogenesisAgentProtocol/summary]] — AGP adds versioned lifecycle + closed-loop self-evolution on top of A2A/MCP protocols.
- [[BeliefDrivenMultiAgentCollaborationViaApproximatePerfectBayesianEquilibrium/summary]] — BEACOF: agents switch cooperation↔competition via Bayesian belief estimates; +24 accuracy on medical QA.
- [[BrainInspiredGraphMultiAgentSystemsForLLMReasoning/summary]] — BIGMAS: task-specific agent graphs with a shared workspace; up to +36 reasoning accuracy on GPT-5.
- [[ClaudeCodeAgentFarm/summary]] — Orchestrates N parallel Claude Code sessions in tmux panes to drain mypy/ruff backlogs autonomously; monitors agent health, clears context, and auto-restarts stalled workers.
- [[ClaudeSwarm/summary]] — CLI tool that decomposes coding tasks into a dependency DAG, executes subtasks via parallel Haiku agents, and quality-gates results with Opus; strategic model-split minimizes cost.
- [[CraftGroundedMultiAgentCoordinationUnderPartialInformation/summary]] — CRAFT benchmark: frontier models underperform 7B models on 3D reconstruction due to over-correction.
- [[DiscoveringMultiagentLearningAlgorithmsWithLLMs/summary]] — LLM-driven AlphaEvolve auto-discovers novel multi-agent RL algorithms beating human-designed SOTA.
- [[DiversityCollapseMultiAgentLLM/summary]] — Multi-agent interaction causes diversity collapse via structural coupling; junior-dominated flat teams beat expert hierarchies on diversity (Vendi 8.08 vs. 4.65), and NGT/subgroup topologies robustly prevent premature convergence.
- [[DropTheHierarchyAndRoles/summary]] — 25k-experiment study: hybrid Sequential protocol (fixed order, autonomous roles) beats centralized and fully autonomous.
- [[EffectiveStrategiesForAsynchronousSoftwareEngineeringAgents/summary]] — CAID: git worktree isolation + branch-merge integration for async multi-agent coding; +26.7% on PaperBench.
- [[FromSkillsToTalent/summary]] — OMC decouples agent identity (Talent) from runtime (Container) to orchestrate heterogeneous agents as a company; E2R tree search + DAG tasks achieves 84.67% on PRDBench, +15.48 pp over SOTA.
- [[LLMTeamsAsDistributedSystems/summary]] — Applies distributed systems theory (Amdahl's Law) to multi-agent LLM teams; centralized coordination dominates decentralized in consistency and cost, while speedup is hard-bounded by task parallelizability.
- [[MarchMultiAgentReinforcedSelfCheckForLlmHallucination/summary]] — Multi-agent RL with blinded checker enforcing information asymmetry; reduces RAG hallucination ~20pp.
- [[MassRag/summary]] — MASS-RAG: three role-specialized filter agents (Summarizer, Extractor, Reasoner) + synthesizer; +27% over single-filter.
- [[MultiAgentSelfEvolvedABC/summary]] — Multi-agent LLM system autonomously improves ABC EDA's 1.2M-line C codebase by ~8.3% QoR.
- [[OnTheReliabilityLimitsOfLlmBasedMultiAgentPlanning/summary]] — Formal proof: multi-agent delegation always dominated by centralized agent with same info; 90%→22% over 5-agent chain.
- [[Optimas/summary]] — Framework learning locally aligned reward functions per component; 11.92% avg improvement across 5 tasks.
- [[PaperOrchestraAutomatedAiResearchPaperWriting/summary]] — Multi-agent pipeline turns research notes into LaTeX papers; 84% simulated CVPR acceptance.
- [[Raven/summary]] — Producer-style meta-agent that writes a plan naming which specialist handles which step and verifies it; composable agentic intelligence over a roster of sub-agents.
- [[RecursiveMultiAgentSystems/summary]] — RecursiveMAS replaces inter-agent text communication with latent-space thought sharing via RecursiveLink; achieves +8.3% accuracy, 2.4× speedup, and 75.6% token reduction over text-based baselines.
- [[RethinkingFailureAttributionInMultiAgentSystems/summary]] — MP-Bench shows LLMs are actually good at MAS failure attribution given multiple valid causes.
- [[Ruflo/summary]] — Multi-agent coordination layer for Claude Code: 15-agent hierarchical mesh swarm with HNSW-backed vector memory, capability-matched routing, and native MCP/plugin integration.
- [[SelfOptimizingMultiAgentDeepResearch/summary]] — GEPA applied to 4-agent Deep Research surpasses a year of expert-crafted prompts from one-liners.
- [[SingleAgentLlmsOutperformMultiAgentSystemsOnMultiHopReasoning/summary]] — Single agents match/beat multi-agent systems on multi-hop reasoning at equal compute.
- [[TestTimeComputeScalesBetterWithParallelAgentTeams/summary]] — Best-of-n parallel agents saturate quickly; one cooperating team with shared state scales test-time compute better on checkable build tasks.
- [[TheConductor/summary]] — 7B Conductor model trained via RL (GRPO) to dynamically orchestrate diverse worker LLMs; achieves SOTA on LiveCodeBench (83.93%) and GPQA-Diamond (87.5%), outperforming frontier models individually.
- [[TheSpecificationGapCoordinationFailureUnderPartialKnowledgeInCodeAgents/summary]] — Persistent 30-35pp "coordination tax" vs. single-agent when specs are partial.
- [[TowardsAScienceOfScalingAgentSystems/summary]] — Scaling laws for 180 agent configs; coordination helps only below ~45% single-agent baseline.
- [[TrizAgents/summary]] — Supervised multi-agent system (LangGraph + GPT-4o) automates 6-step TRIZ innovation workflow via specialized domain-expert agents; exactly reproduced human physical-contradiction derivations on a gantry crane case study.
- [[UsableAgentDiscovery/summary]] — Compares Kademlia DHT vs. gossip overlays for decentralized agent discovery under dual churn; introduces U_Δ useful-availability metric; Kademlia wins except under heavy agent cooling.
- [[WhenIsCollectiveIntelligenceALottery/summary]] — Scaling laws for memetic drift; consensus often reflects random noise, not genuine reasoning.
- [[LangGraph/summary]] — Low-level orchestration framework for durable, stateful agents with checkpointed execution, persistent memory, and human-in-the-loop oversight.
- [[AgentWorkflowSurvey/summary]] — Survey of 20+ agent workflow systems covering planning, roles, tools, and memory; no shared standard exists yet for independent, safe systems.
- [[TrpcAgentGo/summary]] — Go-native agent framework covering LLM agents, graph workflows, multi-agent orchestration, tools, memory, and protocol servers for production services.
- [[Swarms/summary]] — Production multi-agent framework with Agent primitive, prebuilt topologies, and LiteLLM provider abstraction plus bidirectional MCP interop.
- [[AgencySwarm/summary]] — Org-chart multi-agent orchestration over OpenAI Agents SDK with directional flows, shared context, and FastAPI/MCP serving.
- [[Conductor/summary]] — Conductor is an open-source durable execution platform for microservices, AI agents, and adaptive workflow graphs that turns runtime choices into durable, inspectable execution.
- [[MultiAgentResearchSystem/summary]] — Orchestrator-worker research system splits hard questions across parallel subagents for broader coverage than single agents, at much higher token cost.
- [[Langgraphjs/summary]] — TypeScript orchestration framework for stateful, durable agents via StateGraph, checkpointed Pregel execution, and supervisor/swarm multi-agent patterns.
- [[DeerWorkflow/summary]] — Dynamic Workflow runtime splitting deterministic TypeScript orchestration from node-scoped coding-agent loops, with observable execution and replaceable agents.
- [[AutoGenVsCrewAIVsLangGraphVsOpenAIAgentsFramework/summary]] — Compares AutoGen, CrewAI, LangGraph, and OpenAI Agents on communication, memory, and recovery; pick by auditability versus speed and monitor in production.
- [[Graphai/summary]] — TypeScript dataflow engine running agentic workflows as declarative YAML/JSON graphs with concurrent scheduling and uniform LLM agents.
- [[SolaceAgentMesh/summary]] — Event-mesh-hosted runtime binding Google ADK agents to Solace messaging via YAML config and A2A delegation; Python version deprecated, read-only.
- [[CrewAI/summary]] — Python framework pairing autonomous role-based Crews with event-driven Flows for production multi-agent workflows, plus CLI scaffolding and AMP deployment plane.
- [[MicrosoftAgentFramework/summary]] — Multi-language framework for production agents with graph orchestration, checkpointing, and observability across Python, .NET, and Go.
- [[Julep/summary]] — Durable agent dataflows with frozen capability-gated bundles on Temporal/DBOS; crash-and-resume execution with auditability.
- [[ApacheBurr/summary]] — State-machine framework for stateful agents and workflows in plain Python with persistence, branching, and tracking UI.
- [[TriggerDev/summary]] — Open-source TypeScript platform for durable long-running tasks with retries, queues, observability, and elastic scaling for AI workflows.
- [[VerifiedMultiAgentOrchestration/summary]] — Splits complex queries across specialized agents, verifies coverage, and replans until complete.
- [[Flow/summary]] — Vision-grounded browser agent automating web tasks via LLM-selected Playwright actions from annotated screenshots.
- [[AstronAgent/summary]] — Self-hosted enterprise agent platform combining workflow DSL, ReAct agents, RAG, MCP/RPA tools, and team governance.
- [[Masfactory/summary]] — Graph-centric framework for orchestrating multi-agent systems with Vibe Graphing, from natural-language intent to executable, traceable workflows.
- [[OpenaiAgentsJs/summary]] — TypeScript-native multi-agent runtime with provider-agnostic core, handoffs, guardrails, sessions, sandbox execution, and realtime voice.
- [[ADeclarativeLanguageForBuildingAndOrchestratingLlmPoweredAgentWorkflows/summary]] — Declarative language separates agent workflow plans from implementation, enabling reuse across languages and easy updates.
- [[FlowModularizedAgenticWorkflowAutomation/summary]] — Flow splits large tasks into parallel subtasks with explicit dependencies, updating only affected parts on failure; achieves 93% success and higher ratings than baselines.
- [[EvoAgentX/summary]] — Open-source toolkit auto-builds multi-agent teams from goal descriptions and evolves prompts plus topology via evaluation feedback, boosting accuracy across QA, math, coding, and assistant tasks.
- [[OpenaiAgentsPython/summary]] — Python SDK for multi-turn, multi-agent LLM workflows with tools, handoffs, guardrails, sessions, and tracing.
- [[Haystack/summary]] — Typed pipeline-graph framework wiring modular components for RAG plus tool-using agents with shared state and hooks.
- [[RillFlow/summary]] — Distributed workflow engine compiling YAML/JSON flows into validated DAGs dispatched to HTTP executors, LLM plugins, and sub-flows.
- [[Dify/summary]] — Self-hosted LLM app platform with visual workflow builder, RAG pipeline, sandboxed agents, and multi-model LLMOps APIs.
- [[LlmOpsInProductionAnother419CaseStudies/summary]] — 419 new production cases show RAG, multi-agent orchestration with human oversight, and evals deliver major savings.
- [[AiPlatformEngineering/summary]] — Self-hosted governance-first agent platform coupling UI-configurable Dynamic Agents with MCP tool federation, Keycloak/OpenFGA authorization, and audit.
- [[FameQosAwareAsyncServiceOrchestrationForAgenticWorkflows/summary]] — Serverless orchestration runs agentic steps on demand, reuses workflow state, and pauses free during long tools — cutting cost and latency while completing jobs others cannot.
- [[GraphFlow/summary]] — Visual workflow diagrams as executable specs constrain agents to approved charts; clinical pilot completed 97.08% of 8,728 patient cases.
- [[Langgraph4j/summary]] — Java port of LangGraph for stateful, cyclical agent workflows with checkpointed persistence, human-in-the-loop, and LangChain4j/Spring AI adapters.
- [[AiAgentOrchestrationForProductionSystems/summary]] — Getting agents to cooperate needs shared state, fast messaging, and the right orchestration pattern for production.
- [[OpenAIAgentsSdkTemporal/summary]] — OpenAI Agents SDK plus Temporal lets developers write normal agent code while durable execution handles retries, waiting, and crash recovery.
- [[Jido20/summary]] — Jido 2.0 is a simpler BEAM-first rewrite of the Elixir agent toolkit after 1.0 proved overengineered.
- [[PolarisTypedPlanningAndGovernedExecution/summary]] — Typed DAG planning plus policy-governed execution automates invoices with auditable, rule-compliant decisions.
- [[AFlow/summary]] — Automatically searches code-represented LLM workflows via MCTS, proposing single edits scored on benchmarks to discover top workflows.
- [[Activepieces/summary]] — Self-hostable automation platform with versioned TypeScript pieces, durable flow execution, and MCP/agent doors.
- [[Swarm/summary]] — Experimental stateless orchestration layer coordinating lightweight Agents via handoffs on Chat Completions; superseded by OpenAI Agents SDK.
- [[ControlFlow/summary]] — Task-centric Python framework for typed agentic workflows with specialized agents, turn-strategy orchestration, and Prefect observability; archived into Marvin.
- [[Flyte/summary]] — Kubernetes-native backend orchestrating typed ML pipelines, models, and agents via Postgres runs, TaskAction CRs, and cached execution.
- [[Hephaestus/summary]] — Self-branching coding backend where agents spawn tasks in any phase, coordinated via Kanban tickets with Guardian/Conductor monitoring.
- [[Jido/summary]] — Elixir agent framework where immutable agents implement cmd/2; GenServer runtime routes signals and executes directives.
- [[Langflow/summary]] — Visual low-code builder for RAG and multi-agent flows; every flow serves as REST API and MCP tool.
- [[AgentOrchestra/summary]] — Hierarchical planner dispatches specialist sub-agents under versioned TEA protocol with self-evolution; scores ~89% on GAIA test.
- [[DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary]] — Study of 307 low-code agentic workflow failures finds most originate in AI reasoning and surface later; root-cause location plus type sharply improves repair.
- [[Temporal/summary]] — Durable execution server running event-sourced workflows with automatic retries, sharded history, and partitioned task dispatch.
- [[Hatchet/summary]] — Self-hostable orchestration engine for background tasks, AI agents, and durable workflows with Postgres durability.
- [[Inngest/summary]] — Inngest is a durable-functions platform: events in over HTTP, retryable step functions out, with queue, state, and scheduling handled by the server.
- [[MicrosoftAutogen/summary]] — Event-driven multi-agent framework with AgentChat teams, Core runtime, and Studio GUI; now in maintenance mode favoring Microsoft Agent Framework.
- [[ClaudeAgentSdkPython/summary]] — Python SDK wrapping the Claude Code CLI with one-shot query(), stateful ClaudeSDKClient, in-process MCP tools, hooks, and session stores.
- [[Restate/summary]] — Durable-execution runtime persisting journals and state for exactly-once services, objects, and workflows with retries and suspension.
- [[PydanticAi/summary]] — Typed Python agent framework with provider-agnostic loop, graph orchestration, evals, and harness capabilities for production LLM apps.
- [[Prefect/summary]] — Prefect turns Python @flow/@task functions into scheduled, retried, observable production workflows via server or Cloud.
- [[Dagster/summary]] — Asset-centric Python data orchestrator with schedule-sense-launch-observe loop, GraphQL control plane, and Helm deployment.
- [[Mastra/summary]] — TypeScript agent/workflow framework combining agent loops, durable workflows, memory, storage, and streaming UI adapters for production apps.
- [[AutomaticFailureAttributionAndCriticalStepPredictionMethodForMultiAgentSystemsBasedOnCausalInference/summary]] — Causal method traces multi-agent failures back to the responsible agent and decisive step, beating correlation baselines and substantially raising repair success rates.
- [[WhichAgentCausesTaskFailuresAndWhenOnAutomatedFailureAttributionOfLlmMultiAgentSystems/summary]] — Benchmark attributes multi-agent failures to the responsible agent and error step across 127 systems; best judges reach only 53.5% agent and 14.2% step accuracy.
- [[ApacheAirflow/summary]] — Batch workflow platform authoring static DAGs as Python code, scheduled over Local/Celery/Kubernetes executors with 90+ provider integrations.

## Research

- [[AgenticFactoriesSurvey/index|agentic_factories_survey_202610]] — Survey of fully autonomous multi-step agentic workflows with dynamic task graphs: production applications, open-source orchestration frameworks, and practitioner automation patterns.
- [[DurableExecutionEnginesAgentSDKsFailureModes/index|2026-10-10]] — Extension of the 2026-10-08 agentic factories survey with the sources it missed: durable execution engines, uncovered agent SDKs, and measured failure modes with numbers.

## Media

- [[../../media/2026-10-10-agentic-factory-overview/index|Agents that run while nobody watches]] — article: one measured 985-job run as a receipt, each line compared with the field's published systems and numbers.
- [[../../media/2026-10-07-agentic-factory/index|How to build your own agentic factory]] — article: how one such runtime is built from harness calls, with Temporal last.

## Articles
- [[../../media/2026-12-04-dec-priority-papers/index|December 2026 priority papers (2026-12-04)]] — 21 papers on self-improving memory, agentic RAG, lighter harnesses and cheaper training, each with its distilled wiki summary.
