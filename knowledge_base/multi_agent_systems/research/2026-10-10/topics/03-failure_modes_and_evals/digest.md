> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Failure modes, failure attribution and evaluation of agentic workflows

**In one sentence:** The sources jointly establish that agentic failures are mostly non-local reasoning/coordination breakdowns best defined as the earliest counterfactually decisive agent-step, that LLM-judge attribution without causal/counterfactual verification is weak, and that attribution plus semantic root-cause knowledge sharply improves repair success.

## Key points
- Platform-orchestrated failures originate mostly in LLM/Agent reasoning nodes (over half of root causes), with 32% surfacing away from their origin and over 10% propagating more than 40% of workflow length, making non-local propagation the central difficulty ([[../../../../DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary|AgentFail]]).
- A repair-oriented agent/structure/platform taxonomy plus joint location-and-taxonomy guidance lifts root-cause identification from 9.6% to 45.6% and repair success from 16.3% (13.9% new failures) to 66.8% (2.8% new failures), while deterministic code/template nodes repair trivially and LLM/agent and tool-integration nodes remain high-risk ([[../../../../DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary|AgentFail]]).
- Attribution is formalized as the earliest decisive agent-step pair whose counterfactual correction flips failure to success, operationalized in the Who&When benchmark of 184 annotated failures from 127 systems and reused as the evaluation substrate for causal methods ([[../../../../WhichAgentCausesTaskFailuresAndWhenOnAutomatedFailureAttributionOfLlmMultiAgentSystems/summary|WhoWhen]]).
- LLM-as-judge baselines are weak in absolute terms (best ~53.5% agent-level, ~14.2% step-level, down to ~8.77% on hand-crafted decisive steps), with all-at-once best for who, step-by-step best for when, all degrading toward zero on long logs and stronger reasoning models alone not fixing the gap ([[../../../../WhichAgentCausesTaskFailuresAndWhenOnAutomatedFailureAttributionOfLlmMultiAgentSystems/summary|WhoWhen]]).
- Correlation-based and one-shot attribution confuses downstream symptoms with upstream causes; counterfactual re-rollout verification raises attribution from 46.3% to 65.8%, and the same lesson recurs in causal inversion tracing symptoms back to upstream pathogens ([[../../../../DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary|AgentFail]], [[../../../../AutomaticFailureAttributionAndCriticalStepPredictionMethodForMultiAgentSystemsBasedOnCausalInference/summary|CausalAttribution]]).
- A causal pipeline (performance causal inversion plus Shapley bottleneck scoring plus CDC-MAS deconfounded step ranking with counterfactual validation) consistently beats judge baselines, notably 18.2% vs 7.02% step accuracy on long hand-crafted trajectories and 44.6%/14.3% on TRAIL GAIA/SWE-Bench, and lifts closed-loop repair from 15.4% to 37.8% ([[../../../../AutomaticFailureAttributionAndCriticalStepPredictionMethodForMultiAgentSystemsBasedOnCausalInference/summary|CausalAttribution]]).
- Human attribution itself is costly and uncertain (23–31 hours per annotator, 15–30% uncertain cases), so near-term value lies in hybrid pipelines and statistical aggregation: an all-at-once-for-who plus step-by-step-for-when hybrid tops both metrics (57.02%/12.28%) at ~9x token cost and dataset-level votes still recover the most error-prone agents ([[../../../../WhichAgentCausesTaskFailuresAndWhenOnAutomatedFailureAttributionOfLlmMultiAgentSystems/summary|WhoWhen]]).

---
## What the sources agree on
- Failures are systemic and emergent: upstream planning, decomposition, query, and coordination errors propagate through dependencies and surface downstream, so symptom location is a poor proxy for root cause.
- Attribution needs a causal, counterfactual definition (the earliest decisive agent-step whose fix flips the outcome), not correlation, log proximity, or single-pass LLM judgment.
- Plain LLM judges are insufficient for exact step localization, especially on long trajectories; verification by re-rollout, intervention, or counterfactual simulation is required.
- More complete diagnostic guidance (location plus semantic root cause) monotonically improves repair success and reduces new-failure risk.

## Where they differ
- Scope differs: one source studies low-code platform-orchestrated workflows (Dify/Coze) with a repair taxonomy, one benchmarks attribution methods on general LLM multi-agent systems, and one proposes a causal attribution and critical-step method.
- Datasets and numbers are not directly comparable: AgentFail (307 trajectories, 10 workflows) vs Who&When (184 failures, 127 systems) vs Who&When plus TRAIL for the causal evaluation, each with different accuracy definitions and splits.
- Repair demonstrations differ in mechanism and scale: a staged four-expert analyst/architect/implementer/validator team over AgentFail vs a GPT-4o optimizer re-executing 50 Who&When trajectories, so the 66.8% and 15.4%-to-37.8% gains should not be read as head-to-head.
- Prescriptions differ in emphasis: taxonomy-constrained prompting and workflow-design guardrails vs hybrid broad-then-narrow judging with tolerance/statistical use vs explicit causal-graph, Shapley, and deconfounding machinery.

## Evidence quality
- AgentFail offers 307 full failure trajectories with multi-round expert lifecycle annotations across two platforms and ten workflows, with counterfactual re-rollout checks and guidance ablations; limits are two-platform coverage, a 45.6% root-cause ceiling showing the task remains hard, and platform-specific repair constraints.
- Who&When offers 184 expert-annotated agent/step/reason labels across 127 algo-generated and hand-crafted systems with systematic method, model, context-length, tolerance, cost, and reasoning-ablation comparisons; limits are high annotation cost with 15–30% uncertainty and near-zero step accuracy at maximum log lengths.
- The causal method reports consistent gains with significance tests (p < 0.05), five-run means, and ablations confirming inversion, Shapley, context conditioning, and counterfactual components; limits are reliance on acyclicity and causal Markov/faithfulness/contextual-sufficiency assumptions, a learned confounder proxy, and a small 50-trajectory closed-loop repair demo.

## Sources in this sub-topic
| source | kind | what it contributes |
|---|---|---|
| [[../../../../DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary\|AgentFail]] | paper | Failure-lifecycle framing, AgentFail dataset, repair-oriented taxonomy, re-rollout attribution and four-expert repair with guidance ablations |
| [[../../../../AutomaticFailureAttributionAndCriticalStepPredictionMethodForMultiAgentSystemsBasedOnCausalInference/summary\|CausalAttribution]] | paper | Causal who/when pipeline (SBSLocator with inversion and Shapley plus CPIdentifier/CDC-MAS), Who&When and TRAIL gains, closed-loop repair lift |
| [[../../../../WhichAgentCausesTaskFailuresAndWhenOnAutomatedFailureAttributionOfLlmMultiAgentSystems/summary\|WhoWhen]] | paper | Decisive-error formalism, Who&When benchmark, three LLM-judge methods with accuracy, context-length, tolerance, cost, and reasoning findings |
