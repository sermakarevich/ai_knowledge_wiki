# Skill Routing, Discovery and Loading

Part of [[../skills_and_context_engineering|skills_and_context_engineering]] — Getting the right skill at the right time: routing, discovery, exposure control, and loading at scale.

## Papers

- [[LostInImplicitRoutingHowLlmAgentsFailToLoadRelevantSkillsAtScale/summary]] — Agents reliably open needed skill files with few skills, but with hundreds of distractors they open nothing and fail; preselecting relevant skills restores performance.
- [[SkillBrowserSelectiveSkillExposureForScalableSkillUsingAgents/summary]] — Agents request skills on demand with focused capability queries instead of browsing full lists, improving accuracy while reducing disruption to already-correct answers.
- [[RepresentationAffectsRetrievalACaseStudyOfSkillDiscoveryAndRoutingInAMultimodalAgentHarness/summary]] — Partial skill descriptions can misroute a video agent to the wrong ability; full or minimal exposure sometimes works better than the in-between default.
- [[SkillRouter/summary]] — Compact two-step router reads full skill bodies to pick helpers, matching larger systems while running several times faster and improving task success.
- [[TheRouterWithinElicitingNativeSkillRoutingFromAFrozenLlm/summary]] — Frozen LLM already knows which skill it needs; tiny add-on reads that signal to route skills with no extra context.
- [[SkillRetrievalAugmentation/summary]] — Formalizes Skill Retrieval Augmentation (SRA) for agents over a 26K-skill corpus; SRA-Bench reveals the bottleneck is need-aware and relevance-aware skill loading, not retrieval quality.
- [[SkillTextToSkillStructure/summary]] — SSL three-layer structured encoding for agent skills (scheduling/structure/logic); LLM normalizer converts free-text docs to SSL; improves skill discovery MRR 0.573→0.707 and risk-assessment F1 0.744→0.787.
- [[MoreSkillsWorseAgentsSkillShadowingDegradesPerformanceWhenExpandingSkillLibraries/summary]] — Expanding skill libraries degrades agent success up to 21% at 202 skills, mainly because agents select wrong skills, not from longer context.
- [[SkillJurorMeasuringHowAgentSkillOrganizationChangesRuntimeBehavior/summary]] — Lean index linking on-demand files drives more rereading and verify-repair steps than one long file; gains are small and task-dependent.
- [[SkillReducerOptimizingLlmAgentSkillsForTokenEfficiency/summary]] — Compresses bloated agent skill packs by shortening summaries and deferring examples/background to on-demand files, cutting tokens read by a third to half with no quality loss.
- [[EfficientSkillTokenEfficientAgents/summary]] — Learn the skill first, then compress it under an accuracy floor: guarded pruning cuts output tokens on 11 of 12 model-benchmark pairs while raising accuracy.

- [[ProgressiveDisclosureAgents/summary]] — Compares raw, flat, and hierarchical disclosure showing flat rescues weak navigators and holds up at scale while hierarchy never helps.
