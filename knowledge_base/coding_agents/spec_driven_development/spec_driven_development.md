# Spec-Driven Development

Part of [[../coding_agents|coding_agents]] — Specs as the source of truth: contract-first development, executable architecture, doc-driven loops, and multi-repo orchestration.

## Papers

- [[SpecDrivenDevelopment/summary]] — Framework making specs the source of truth; structured specs reduce LLM-generated code errors up to 50%.
- [[spec-driven-development-summary/summary]] — JetBrains/DeepLearning.AI course summary on SDD: markdown specs drive agentic coding.
- [[SpecDrivenDevelopmentWithAI/summary]] — Spec Kit makes specs the living source of truth; Specify→Plan→Tasks→Implement flow yields small reviewable changes with human verification.
- [[SpecDrivenDevelopmentWithCodingAgents/summary]] — DeepLearning.AI course teaches blueprint-style spec-driven AI coding: markdown constitution plus plan-implement-verify loop beats vibe coding.

- [[SpecDrivenDevelopmentFromCodeToContractInTheAgeOfAICodingAssistants/summary]] — Frames specs as authoritative artifacts with spec-first to spec-as-source rigor levels and a specify-plan-implement-validate workflow, cutting API change cycle time ~75%.
- [[SpecDrivenDevelopmentStopsTooEarly/summary]] — Adds a project tier of scope, architecture, and implementation plan atop feature-level SDD, joining at the plan with hash-sealed approvals to prevent cross-feature drift.
- [[SpecDrivenDevelopmentWhenArchitectureBecomesExecutable/summary]] — Defines SDD as a five-layer specification-to-runtime control loop with executable specs, generation, and continuous validation that makes architecture enforceable rather than advisory.
- [[SpecDrivenDevelopmentWhenTheSpecBecomesTheProduct/summary]] — Treats intent as the source of truth with a specify-plan-tasks-implement flow, binding regeneration to spec-derived tests and trading eager rebuilds against lazy partial updates.
- [[SpecificationDrivenDevelopmentAsTheFoundationOfAINativeEnterpriseSoftwareEngineering/summary]] — Proposes a specification governance reference model with four-part contracts and rejection-sampling generation, reporting 73% fewer security defects and halved delivery time.
- [[HowSpecDrivenDevelopmentChangesAIAssistedDevelopment/summary]] — Argues for maintaining agent-drafted, human-reviewed specs as the sole source of truth, validated by spec-derived black-box tests, with integrations and ETLs as the strongest fit.
- [[TheSpecAsSourceOfTruthWhyCodebasesShouldBeRebuildableFromDocumentation/summary]] — Proposes the rebuild test of deleting src/ and regenerating from specs, distinguishing decisions-plus-rationale generation-grade specs across three rigor levels.
- [[YourSpecsAreDisposableThatsWhyYoureLosingTheCodebase/summary]] — Diagnoses disposable write-once specs as quiet technical debt that erases edge cases and rationale, and pushes teams from spec-first toward spec-anchored maintenance.
- [[DesignDocsAreAllYouNeed/summary]] — Keeps ~50 worked-example design docs as the durable artifact and regenerates the full library via topological subagents in ~2 hours for ~$100 to round-off precision.
- [[hypothesis_ptomar_11step/summary]] — Prescribes an 11-step solo loop of loading PRD context, building one feature at a time with plan review and testing, then starting a fresh chat per feature.
- [[OneOrchestratingRepoSpecDrivenDevelopmentAcrossLiveMultiRepoProduct/summary]] — Layers one orchestrating repo with shared context and spec-to-verify pipelines over independent service repos, cutting onboarding to day one and multi-repo shipping to under a minute.
