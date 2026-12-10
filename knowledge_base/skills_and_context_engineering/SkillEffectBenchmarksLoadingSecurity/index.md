---
type: Research
title: Skills and Context Engineering — Research Index (2026-10-19)
description: Hub index for the 2026-10-19 run on whether agent skills improve outcomes, which loading mode works, and how safe shared skills are.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T00:00:00Z
focus: "Do agent skills (reusable SKILL.md-style instruction files for coding and task agents) measurably improve agent outcomes, and under which loading mode: always injected, header-in-prompt with body loaded on demand, or zero-footprint discoverable instructions? Also: what is known about the quality, testing and security of shared/marketplace skills (ClawHub, SkillsMP, awesome-skills repos), and about agents' ability to decide when to load an instruction. For engineers who run coding agents and the leads who decide whether to adopt shared skills."
topics:
  - skill-effect-benchmarks
  - skill-loading-and-discovery
  - skill-sharing-security-and-provenance
lenses:
  - tech
  - ai
sources:
  processed: 24
  in_kb: 3
  unreachable: 0
runs:
  - at: 2026-10-19
    added: 24
tags:
  - agent-skills
  - context-engineering
  - skill-routing
  - supply-chain
---

# Skills and Context Engineering — Research Index (2026-10-19)

## How to work through this

1. [[overview]] — snapshot of what the run found and how to read the folder.
2. [[digest]] — consolidated findings across all three sub-topics.
3. [[agreements]] — claims backed by two or more independent sources.
4. [[disagreements]] — apparent tensions checked, with the verdict none found.
5. [[open_questions]] — unanswered questions that seed the next run.

## Cross-cutting

- Curated skills raise mean pass rates but the mean misleads: most skills are zero-effect, a few specialized ones help a lot, and some repeatably hurt depending on model–harness fit and per-task selection ([[topics/01-skill-effect-benchmarks/digest]]).
- Scaling the library breaks implicit in-context routing through under-loading and shadowing rather than context length alone, with recall collapsing as distractors grow ([[topics/02-skill-loading-and-discovery/digest]]).
- Skill bodies carry decisive procedural signal that names and descriptions compress away, so metadata-only routing and tuning cannot close the gap ([[topics/02-skill-loading-and-discovery/digest]]).
- Recovery comes from narrowing the visible set before or during execution: explicit preselection, body-aware or agent-internal routing, demand-driven exposure, and entrypoint router skills ([[topics/02-skill-loading-and-discovery/digest]]).
- Selective per-task application with operation- or gain-based ranking beats always-on or relevance-only loading, matching always-on success with ~20% token savings ([[topics/01-skill-effect-benchmarks/digest]]).
- Open registries already operate as a live semantic supply chain (~26% vulnerable, ~5% likely malicious) where SKILL.md text alone steers discovery, selection, and governance, so sources converge on tiered trust with signed provenance and least-privilege runtime ([[topics/03-skill-sharing-security-and-provenance/digest]]).

## Lenses

| lens | for |
|---|---|
| [[lenses/tech\|tech]] | Software engineers and platform/tooling teams who write, ship, and maintain agent skills and decide how a harness loads and vets them |
| [[lenses/ai\|ai]] | AI/ML engineers and researchers who build and evaluate LLM agents and want the measured evidence on skill effect, routing at scale, and registry security |

## Sub-topics

| sub-topic | in one sentence | sources |
|---|---|---|
| [[topics/01-skill-effect-benchmarks/digest\|Do Skills Actually Help? Benchmarks of Skill Effect]] | Paired with-skill vs without-skill benchmarks find small positive average gains that hide strong heterogeneity across skills, tasks, and model–harness configurations. | 9 |
| [[topics/02-skill-loading-and-discovery/digest\|How Agents Find and Load Skills: Routing, Discovery and Progressive Disclosure]] | Scaling skill libraries breaks implicit in-context routing through under-loading, and recovery comes from explicit preselection, body-aware or agent-internal routing, and demand-driven exposure. | 10 |
| [[topics/03-skill-sharing-security-and-provenance/digest\|Sharing Skills Safely: Registries, Supply-Chain Attacks, Signing and Governance]] | Open registries already operate at scale with a material vulnerable and malicious fraction, requiring tiered trust, signed provenance, and least-privilege runtime rather than scan-then-trust. | 5 |

## Sources

| source | kind | folder |
|---|---|---|
| [An Empirical Study of Agent Skills' Downstream Utility](https://arxiv.org/abs/2610.08875v2) | primary-research | [[../../AnEmpiricalStudyOfAgentSkillsDownstreamUtility/summary]] |
| [Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward](https://arxiv.org/abs/2602.12430v4) | survey | [[../../AgentSkillsForLargeLanguageModels/summary]] |
| [SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?](https://arxiv.org/abs/2603.15401v1) | primary-research | [[../../SweSkillsBenchDoAgentSkillsActuallyHelpInRealWorldSoftwareEngineering/summary]] |
| [Lost in Implicit Routing: How LLM Agents Fail to Load Relevant Skills at Scale](https://arxiv.org/abs/2610.18522v1) | primary-research | [[../../LostInImplicitRoutingHowLlmAgentsFailToLoadRelevantSkillsAtScale/summary]] |
| [SkillReducer: Optimizing LLM Agent Skills for Token Efficiency](https://arxiv.org/abs/2603.29919v2) | primary-research | [[../../SkillReducerOptimizingLlmAgentSkillsForTokenEfficiency/summary]] |
| [Skill-Use: Can LLMs Actually Use Skills in Agentic Harnesses?](https://arxiv.org/abs/2608.04828v1) | primary-research | [[../../SkillUseCanLlmsActuallyUseSkillsInAgenticHarnesses/summary]] |
| [SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents](https://arxiv.org/abs/2610.23554v1) | primary-research | [[../../SkillBrowserSelectiveSkillExposureForScalableSkillUsingAgents/summary]] |
| [Representation Affects Retrieval: A Case Study of Skill Discovery and Routing in a Multimodal Agent Harness](https://arxiv.org/abs/2608.20389v1) | primary-research | [[../../RepresentationAffectsRetrievalACaseStudyOfSkillDiscoveryAndRoutingInAMultimodalAgentHarness/summary]] |
| [A Systematic Survey of Agentic Skills: Architecture, Lifecycle, and Security](https://arxiv.org/abs/2608.29596v2) | survey | [[../../ASystematicSurveyOfAgenticSkillsArchitectureLifecycleAndSecurity/summary]] |
| [Not All Skills Help: Measuring and Repairing Agent Knowledge](https://arxiv.org/abs/2606.15390v1) | primary-research | [[../../NotAllSkillsHelpMeasuringAndRepairingAgentKnowledge/summary]] |
| [SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior](https://arxiv.org/abs/2606.11543v1) | primary-research | [[../../SkillJurorMeasuringHowAgentSkillOrganizationChangesRuntimeBehavior/summary]] |
| [Agent Skills in 2026: A Survey from SKILL.md to On-Demand Loading, Training, Acceptance Gates, and Signing](https://redreamality.com/blog/agent-skills-2026-survey-lifecycle-map/) | survey | [[../../AgentSkillsIn2026ASurveyFromSkillMdToOnDemandLoading/summary]] |
| [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/abs/2602.12670) | primary-research | [[../../SkillsBenchBenchmarkingHowWellAgentSkillsWorkAcrossDiverseTasks/summary]] |
| [Your skills need an evaluation mechanism](https://expo.dev/blog/your-skills-need-an-evaluation-mechanism) | primary-research | [[../../YourSkillsNeedAnEvaluationMechanism/summary]] |
| [SkillRouter: Skill Routing for LLM Agents at Scale](https://arxiv.org/abs/2603.22455v5) | primary-research | [[../../SkillRouter/summary]] |
| [Show HN: Agent-skills-eval – Test whether Agent Skills improve outputs](https://github.com/darkrishabh/agent-skills-eval) | announcement | [[../../AgentSkillsEval/summary]] |
| [The Router Within: Eliciting Native Skill Routing from a Frozen LLM](https://arxiv.org/abs/2609.15982v2) | primary-research | [[../../TheRouterWithinElicitingNativeSkillRoutingFromAFrozenLlm/summary]] |
| [SoK: Agentic Skills -- Beyond Tool Use in LLM Agents](https://arxiv.org/abs/2602.20867v1) | survey | [[../../SokAgenticSkillsBeyondToolUseInLlmAgents/summary]] |
| [When Does a Skill Add Value? Task-Conditional Gain Prediction for Selective Skill Use](https://arxiv.org/abs/2609.32274v1) | primary-research | [[../../WhenDoesASkillAddValueTaskConditionalGainPredictionForSelectiveSkillUse/summary]] |
| [Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback](https://arxiv.org/abs/2610.11007v1) | primary-research | [[../../CuratingAlwaysLoadedContextForLlmAgentsACapacitatedAssortmentModelWithCensoredFeedback/summary]] |
| [Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact](https://arxiv.org/abs/2609.29454v1) | primary-research | [[../../DemystifyingAgentSkillsForSmartContractAuditingDesignEffectivenessBehavioralImpact/summary]] |
| [More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries](https://arxiv.org/abs/2605.24050v2) | primary-research | [[../../MoreSkillsWorseAgentsSkillShadowingDegradesPerformanceWhenExpandingSkillLibraries/summary]] |
| [Under the Hood of SKILL.md: Semantic Supply-chain Attacks on AI Agent Skill Registry](https://arxiv.org/abs/2605.11418v1) | primary-research | [[../../UnderTheHoodOfSkillMdSemanticSupplyChainAttacksOnAiAgentSkillRegistry/summary]] |
| [Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories](https://arxiv.org/abs/2607.27250v1) | primary-research | [[../../DoContextFilesHelpCodingAgentsATwoAgentAblationStudyOnRealRepositories/summary]] |
| [Signal or Noise? A Benchmark Study of Agent Skills in Web Development](https://arxiv.org/abs/2608.23067v1) | paper | [[knowledge/research_topics/skills_and_context_engineering/SignalOrNoiseAgentSkills/summary]] |
| [Is Progressive Disclosure All You Need for Long-Context Agents?](https://arxiv.org/abs/2607.17598v1) | paper | [[knowledge/research_topics/skills_and_context_engineering/ProgressiveDisclosureAgents/summary]] |
| [Skill Retrieval Augmentation for Agentic AI](https://arxiv.org/abs/2604.24594v3) | paper | [[knowledge/research_topics/skills_and_context_engineering/SkillRetrievalAugmentation/summary]] |
