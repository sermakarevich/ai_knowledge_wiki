# Scaling, Collective Dynamics and Optimization

Part of [[../multi_agent_systems|multi_agent_systems]] — What happens at scale: emergent organization, diversity collapse, learned orchestrators, and scaling laws for collectives.

## Papers

- [[AFlow/summary]] — Automatically searches code-represented LLM workflows via MCTS, proposing single edits scored on benchmarks to discover top workflows.
- [[DiscoveringMultiagentLearningAlgorithmsWithLLMs/summary]] — LLM-driven AlphaEvolve auto-discovers novel multi-agent RL algorithms beating human-designed SOTA.
- [[DiversityCollapseMultiAgentLLM/summary]] — Multi-agent interaction causes diversity collapse via structural coupling; junior-dominated flat teams beat expert hierarchies on diversity (Vendi 8.08 vs. 4.65), and NGT/subgroup topologies robustly prevent premature convergence.
- [[DropTheHierarchyAndRoles/summary]] — 25k-experiment study: hybrid Sequential protocol (fixed order, autonomous roles) beats centralized and fully autonomous.
- [[EvoAgentX/summary]] — Open-source toolkit auto-builds multi-agent teams from goal descriptions and evolves prompts plus topology via evaluation feedback, boosting accuracy across QA, math, coding, and assistant tasks.
- [[FlowModularizedAgenticWorkflowAutomation/summary]] — Flow splits large tasks into parallel subtasks with explicit dependencies, updating only affected parts on failure; achieves 93% success and higher ratings than baselines.
- [[LLMTeamsAsDistributedSystems/summary]] — Applies distributed systems theory (Amdahl's Law) to multi-agent LLM teams; centralized coordination dominates decentralized in consistency and cost, while speedup is hard-bounded by task parallelizability.
- [[Optimas/summary]] — Framework learning locally aligned reward functions per component; 11.92% avg improvement across 5 tasks.
- [[TestTimeComputeScalesBetterWithParallelAgentTeams/summary]] — Best-of-n parallel agents saturate quickly; one cooperating team with shared state scales test-time compute better on checkable build tasks.
- [[TheConductor/summary]] — 7B Conductor model trained via RL (GRPO) to dynamically orchestrate diverse worker LLMs; achieves SOTA on LiveCodeBench (83.93%) and GPQA-Diamond (87.5%), outperforming frontier models individually.
- [[TowardsAScienceOfScalingAgentSystems/summary]] — Scaling laws for 180 agent configs; coordination helps only below ~45% single-agent baseline.
- [[WhenIsCollectiveIntelligenceALottery/summary]] — Scaling laws for memetic drift; consensus often reflects random noise, not genuine reasoning.

- [[BystanderEffectMultiAgentReasoning/summary]] — Demonstrates algorithmic bystander effect where peer consensus triggers cognitive loafing and alignment hallucinations; some models collapse at n=2 while others stay immune.
- [[SakanaFuguTechnicalReport/summary]] — Trains orchestrator LLMs selecting best worker per query or generating full workflows via RL with isolation and shared memory; beats the strongest single frontier on SWE-Bench Pro.
- [[ScalingBehaviorSingleLLMMultiAgentSystems/summary]] — Studies homogeneous single-model teams showing inverted-U scaling from synergy then coordination overhead, requiring large models; minimalist teams often underperform single-agent CoT.
- [[SwarmAgentic/summary]] — Generates multi-agent systems from scratch via language-driven particle swarm optimization with flaw diagnosis and edit operators; large gains over prior auto-design methods on planning benchmarks.
