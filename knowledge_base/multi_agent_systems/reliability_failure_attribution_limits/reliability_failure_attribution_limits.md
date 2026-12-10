# Reliability, Failure Attribution and Limits

Part of [[../multi_agent_systems|multi_agent_systems]] — Where multi-agent breaks: failure lifecycles, causal attribution, reliability ceilings, and single-vs-multi limits.

## Papers

- [[AutomaticFailureAttributionAndCriticalStepPredictionMethodForMultiAgentSystemsBasedOnCausalInference/summary]] — Causal method traces multi-agent failures back to the responsible agent and decisive step, beating correlation baselines and substantially raising repair success rates.
- [[CraftGroundedMultiAgentCoordinationUnderPartialInformation/summary]] — CRAFT benchmark: frontier models underperform 7B models on 3D reconstruction due to over-correction.
- [[DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary]] — Study of 307 low-code agentic workflow failures finds most originate in AI reasoning and surface later; root-cause location plus type sharply improves repair.
- [[OnTheReliabilityLimitsOfLlmBasedMultiAgentPlanning/summary]] — Formal proof: multi-agent delegation always dominated by centralized agent with same info; 90%→22% over 5-agent chain.
- [[RethinkingFailureAttributionInMultiAgentSystems/summary]] — MP-Bench shows LLMs are actually good at MAS failure attribution given multiple valid causes.
- [[SingleAgentLlmsOutperformMultiAgentSystemsOnMultiHopReasoning/summary]] — Single agents match/beat multi-agent systems on multi-hop reasoning at equal compute.
- [[TheSpecificationGapCoordinationFailureUnderPartialKnowledgeInCodeAgents/summary]] — Persistent 30-35pp "coordination tax" vs. single-agent when specs are partial.
- [[WhichAgentCausesTaskFailuresAndWhenOnAutomatedFailureAttributionOfLlmMultiAgentSystems/summary]] — Benchmark attributes multi-agent failures to the responsible agent and error step across 127 systems; best judges reach only 53.5% agent and 14.2% step accuracy.

- [[CoFailureCeiling/summary]] — Proves selection policies cap at 1 minus all-wrong rate, shows pairwise correlation cannot identify it, and finds calibrated models underprice tail risk ~2.5x across frontier models.
