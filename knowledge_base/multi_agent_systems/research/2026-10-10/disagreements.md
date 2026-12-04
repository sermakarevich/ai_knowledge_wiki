# Disagreements — 2026-10-10 extension (agentic factories survey)

Scope: `research/2026-10-10` fresh sources only (14 succeeded; src-07 skipped).
Method: read the three `topics/*/digest.md` files and the 14 linked
`summary.md` files; looked for direct contradictions (A says X, B says
not-X about the same object), not differences of emphasis, scope, or
dataset.

## None found

No real contradictions were found.

Reason: the sources describe different objects or non-overlapping
settings, and where numbers look different the digests already show they
are not comparable:

- The seven durable-execution summaries each describe a different runtime
  ([[../../Hatchet/summary|Hatchet]], [[../../Temporal/summary|Temporal]],
  [[../../Inngest/summary|Inngest]], [[../../Restate/summary|Restate]],
  [[../../Dagster/summary|Dagster]], [[../../Prefect/summary|Prefect]],
  [[../../ApacheAirflow/summary|Airflow]]). They agree the core runtimes
  are LLM-free, converge on persisted-progress plus scheduler/dispatcher
  plus durable store plus UI, and differ only in substrate, trigger style,
  workload, and state model — i.e. different designs, not conflicting
  claims about the same design. Repo-stated limits (e.g. Inngest payload
  ceilings, Hatchet 10k tasks/s load-test config) appear in only one
  source each and are not disputed by any other source.
- The four agent-SDK summaries describe different frameworks
  ([[../../ClaudeAgentSdkPython/summary|ClaudeAgentSdkPython]],
  [[../../MicrosoftAutogen/summary|MicrosoftAutogen]],
  [[../../PydanticAi/summary|PydanticAi]], [[../../Mastra/summary|Mastra]]).
  Apparent tensions (single-provider CLI-coupled vs multi-provider;
  maintenance-mode AutoGen vs active others; Mastra Temporal-run
  `start()`/`startAsync()`-only vs Pydantic AI durable-model restrictions)
  are scope or layering differences, not A-vs-not-A claims.
- The three failure-mode summaries agree on the causal/counterfactual
  definition of attribution, the weakness of plain LLM judges on long
  trajectories, and that fuller diagnostic guidance improves repair
  ([[../../DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary|AgentFail]],
  [[../../WhichAgentCausesTaskFailuresAndWhenOnAutomatedFailureAttributionOfLlmMultiAgentSystems/summary|WhoWhen]],
  [[../../AutomaticFailureAttributionAndCriticalStepPredictionMethodForMultiAgentSystemsBasedOnCausalInference/summary|CausalAttribution]]).
  Accuracy and repair-lift numbers (e.g. 46.3%-to-65.8% re-rollout gain vs
  53.5%/14.2% judge best vs 18.2%-vs-7.02% causal gain vs 66.8% vs
  15.4%-to-37.8% repairs) come from different datasets (AgentFail: 307
  trajectories / 10 workflows; Who&When: 184 failures / 127 systems; plus
  TRAIL), different accuracy definitions and splits, and different repair
  mechanisms/scales, so they do not contradict each other. The later
  causal method outperforming earlier judge baselines is succession, not
  contradiction.
