# Harness Theory and Taxonomy

Part of [[../agent_harness|agent_harness]] — What a harness is: layer models, taxonomies, failure modes, scaling laws, and the bitter lessons of scaffolding.

## Papers

- [[AI_Harness_Engineering/summary]] — Seven-layer harness model (Instruction, Tools, Memory, Execution, Policy, Observability, Evaluation) for production-grade agents.
- [[AgentHarnessEngineering/summary-alt]] / [[AgentHarnessEngineering/summary]] — Two practitioners converge on: Agent = Model + Harness. Harness quality is the new competitive moat.
- [[HarnessEngineering/summary]] — Frames all LLM infrastructure as a deterministic 'harness' via R.E.S.T. + PPAF; treats the harness — not the model — as the differentiating production-grade engineering surface.
- [[LLMHarness/summary]] — Survey companion site with ETCLOVG seven-layer harness taxonomy and open-source harness catalog.
- [[ExternalizationInLLMAgents/summary-alt]] / [[ExternalizationInLLMAgents/summary]] — Survey: agent progress comes from externalizing memory, skills, and protocols into persistent runtime.
- [[TheEvolutionOfToolUseInLLMAgents/summary]] — Survey unifying single→multi-tool orchestration across six dimensions; topology-aware planning is the frontier.
- [[CodeAsAgentHarness/summary]] — Survey of code as the agent's living control room for grounding, organization, and verification.
- [[ModelOrHarnessFailureTaxonomy/summary]] — 41-way map pinning each agent failure on model, harness, tool, instruction, or environment.
- [[HarnessUpdatingIsNotHarnessBenefit/summary]] — Any model writes good harness manuals, but only mid-tier models reliably benefit from reading them.
- [[ScalingLawsAgentHarnesses/summary]] — EFC (Effective Feedback Compute) credits harness feedback only when informative, valid, non-redundant, and retained; EFC/D_task hits R² = 0.99 vs 0.33–0.42 for raw tokens/tool calls as a scaling coordinate.
- [[ScalingTheHarnessInAgenticAI/summary]] — System scaling over model scaling: memory, context, tools, and verification are the bottleneck.
- [[TheHarnessEffect/summary]] — Orchestration layer matters more than model choice for cost: 41% cheaper on same models and tasks.
- [[TheAnatomyOfAnAgentHarness/summary]] — Agent = model + harness; filesystem, bash, sandboxes, memory, and anti-context-rot defenses derived from model limits; Terminal-Bench gains from harness alone.
- [[FreehandTheBitterLessonComesToAgentHarnesses/summary]] — Minimal harness (work tool, own history, time/cost counter) beats heavy scaffolding for frontier models; scaffolding helps weak models and holds strong ones back.
- [[distill-predev-harness/summary]] — Frontier labs need compute burned but good harnesses cut tokens per job; why incentives work against efficient agent scaffolding.
- [[HarnessingAgenticEvolution/summary]] — Meta-loop fixes how the team improves instead of the output; head chef over trial-and-error cooks.
- [[OsmaniHarness/summary]] — Agent quality is the kitchen, not the chef; fix every failure permanently in the harness.
- [[AmuxHarnessGuide/summary]] — Fix every agent mistake once in the harness, never in the output; model is commodity, harness is the moat.
- [[SmallLanguageModelsAreTheFutureOfAgenticAi/summary]] — SLMs (<10B) match 30–70B LLMs on agent sub-tasks at 10–30x lower cost; 6-step migration algorithm.
- [[HowMuchLlmDoesASelfRevisingAgentActuallyNeed/summary]] — Decomposing agent competence shows explicit world-model planning matters most; LLM's marginal contribution is small.

- [[AIAgents2026LocalPhysicalResponsible/summary]] — Surveys 2026 agent infrastructure across memory, scheduling, skill engineering, local models, robotics, and responsible-AI controls.
