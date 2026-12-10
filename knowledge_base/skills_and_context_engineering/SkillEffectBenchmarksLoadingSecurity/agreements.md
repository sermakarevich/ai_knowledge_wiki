# Agreements: skills and context engineering (2026-10-19)

Ordered strongest → weakest. Only claims with ≥2 independent sources.
Links are relative to this file and verbatim from the source table.

## Curated skills raise mean pass rates, but the mean hides wide per-skill / per-task heterogeneity with many zeros and repeatable negatives

Backed by [[../../SkillsBenchBenchmarkingHowWellAgentSkillsWorkAcrossDiverseTasks/summary|SkillsBench]], [[../../SweSkillsBenchDoAgentSkillsActuallyHelpInRealWorldSoftwareEngineering/summary|SWE-Skills-Bench]], [[../../AnEmpiricalStudyOfAgentSkillsDownstreamUtility/summary|DownstreamUtility]], [[../../NotAllSkillsHelpMeasuringAndRepairingAgentKnowledge/summary|ASSAY]], [[../../DemystifyingAgentSkillsForSmartContractAuditingDesignEffectivenessBehavioralImpact/summary|AuditSkills]].

Joint strength: strongest. Four independent paired with-skill vs without-skill execution benchmarks with deterministic verifiers and multi-trial averaging, different domains/stacks: 87 expertise-heavy tasks × 18 model–harness configs (+16.6 pp mean, 13/87 negative); ~565 real-repo SWE tasks × 49 skills with Claude Code (+1.2 pp mean, 39 zeros, 7 gains +7.1–+30.0%, 3 losses to −10.0%); 87 tasks × 9 configs × 3 runs (+4.6–+19.5 pp, 36.78% tasks flip sign across configs); 40 audit tasks with bootstrap intervals (flagship +3.2–+22.8% Detect, weaker backend −5.9–−9.4%); plus ASSAY causal-masking diagnosis (>90% skills have per-task range >0.40). They did not all measure the same number — absolute means differ by domain — but all measure the same shape: positive mean + fat tails + zeros + negatives.

Holds in: controlled paired tasks where the skill is supplied/installed. Does not imply blanket deployment helps; see selective-use and harness-conditional sections.

## Growing the skill library degrades end-to-end success primarily through selection failure, not context length alone

Backed by [[../../LostInImplicitRoutingHowLlmAgentsFailToLoadRelevantSkillsAtScale/summary|Lost in Implicit Routing]], [[../../MoreSkillsWorseAgentsSkillShadowingDegradesPerformanceWhenExpandingSkillLibraries/summary|Skill Shadowing]], [[../../SkillUseCanLlmsActuallyUseSkillsInAgenticHarnesses/summary|Skill-Use]], [[../../SkillBrowserSelectiveSkillExposureForScalableSkillUsingAgents/summary|SkillBrowser]].

Joint strength: strong. Two controlled scaling experiments with fixed golden/oracle skills and fixed-seed distractors (82 tasks × 3 runs, 15,000+ trajectories; 2,545 trajectories over oracle-only vs 52/102/202 libraries with clustered bootstraps and upper-bound corroboration) plus a multi-model × multi-harness benchmark (79 skills / 177 tasks / 1,314 rubric items) and a 26,262-skill pooled evaluation. All find the same direction: recall/pass falls as distractors grow (e.g. loaded recall 73.6%→27.4%, pass 51.6%→38.6% at 0→1,000 distractors; oracle-to-202 pass drop ~21%), shadowing/selection-shift accounts for up to 68% and is the only significant component while context-overhead CIs include zero; masking descriptions largely restores loading.

Holds in: implicit in-context routing where the executor sees all metadata while solving. Mitigated by explicit preselection (next section).

## Agents fail by omission: zero-load / no-skill invocation rises with library size; when a skill is loaded it is usually the right one

Backed by [[../../LostInImplicitRoutingHowLlmAgentsFailToLoadRelevantSkillsAtScale/summary|Lost in Implicit Routing]], [[../../MoreSkillsWorseAgentsSkillShadowingDegradesPerformanceWhenExpandingSkillLibraries/summary|Skill Shadowing]], [[../../SkillUseCanLlmsActuallyUseSkillsInAgenticHarnesses/summary|Skill-Use]], [[../../YourSkillsNeedAnEvaluationMechanism/summary|Expo Eval]].

Joint strength: strong. Same scaling experiments plus harness-conditioned Trigger measurement: zero-load 9.3%→51.6%; no-skill share 12.0%→38.5% with oracle-only 88.0%→52.6%; Trigger and Compliance fail as separate bottlenecks; wrong-skill loads rare (non-golden ~2.32%, wrong-skill < few %); loaded precision stays high (76–89%). Expo production harness shows the same pattern (baseline ~10% load / 2% recall despite capable base models).

Holds in: small-to-large libraries (10s to 1,000s) under progressive disclosure. Per-model cuts differ (abandonment vs mixed invocation), but omission dominates the aggregate.

## Skill bodies carry decisive procedural signal that names + descriptions compress away; metadata-only routing is insufficient

Backed by [[../../SkillRouter/summary|SkillRouter]], [[../../AnEmpiricalStudyOfAgentSkillsDownstreamUtility/summary|DownstreamUtility]], [[../../TheRouterWithinElicitingNativeSkillRoutingFromAFrozenLlm/summary|Router Within]], [[../../RepresentationAffectsRetrievalACaseStudyOfSkillDiscoveryAndRoutingInAMultimodalAgentHarness/summary|Representation Study]].

Joint strength: strong. Large-overlap retrieval benchmark (~80K skills, 75 expert-verified queries + 256-query transfer, leakage filtering, attention/length/Oracle-ND controls): name+description-only trails all-field by 37–44 pp Hit@1; body-distilled descriptions and metadata-only tuning do not close the gap; compact 1.2B body-aware pipeline reaches 74.0% Hit@1 vs 68.0% for strongest 16B base. Convergent mechanism evidence: operation-support rerank of the same five candidates raises first-choice pass by 4.35–5.80 pp; metadata menu collapses on body-dependent SRA-Bench; partial-exposure misroutes where full or no exposure succeeds via lexical competition.

Holds in: overlapping registries where candidates look topically similar; weakest where bodies are thin or redundant.

## Narrowing the visible set before or during execution recovers recall, trigger rate, and task success versus naive full-metadata exposure

Backed by [[../../LostInImplicitRoutingHowLlmAgentsFailToLoadRelevantSkillsAtScale/summary|Lost in Implicit Routing]], [[../../SkillRouter/summary|SkillRouter]], [[../../TheRouterWithinElicitingNativeSkillRoutingFromAFrozenLlm/summary|Router Within]], [[../../SkillBrowserSelectiveSkillExposureForScalableSkillUsingAgents/summary|SkillBrowser]], [[../../YourSkillsNeedAnEvaluationMechanism/summary|Expo Eval]].

Joint strength: strong-moderate. Different mechanisms, same direction: direct LLM preselection at ~100 skills and hybrid retrieval+LLM at 1,000–10,000 largely restore recall/success with lower execution tokens; 1.2B retrieve-and-rerank leads baselines and transfers to end-task gain (+1.78–+2.33 pp, 71–73% of gold uplift); frozen-LLM glance+verdict leads external pipelines by 3.8–21.9 pts and reaches 0.909 trigger where progressive disclosure almost never fires; Meta-Skill demand-driven SkillGrep beats static BM25/SkillGrep and LLM selection in 21–26/30 settings while cutting Unnecessary Exposure 100%→70.9%; expo-overview entrypoint router raised sessions loading a downstream skill ~10%→55% and recall 2%→18%.

Holds in: libraries above ~tens of skills. Best method depends on scale (direct LLM ~100, hybrid at 1,000s) and on query noise (mid-rollout benefits agent-internal/demand-driven over one-shot retrieval).

## Selective per-task application with operation- or gain-based ranking beats always-on or relevance-only retrieval

Backed by [[../../NotAllSkillsHelpMeasuringAndRepairingAgentKnowledge/summary|ASSAY]], [[../../WhenDoesASkillAddValueTaskConditionalGainPredictionForSelectiveSkillUse/summary|SkillDelta]], [[../../AnEmpiricalStudyOfAgentSkillsDownstreamUtility/summary|DownstreamUtility]], [[../../CuratingAlwaysLoadedContextForLlmAgentsACapacitatedAssortmentModelWithCensoredFeedback/summary|Always-Loaded Curation]].

Joint strength: moderate-strong. Independent selective-use estimators with paired with/without history: ASSAY per-task masking is the largest curation increment (+7.5 pp over offline restructure +2.0 pp); SKILL DELTA matches Always-on success (63.12% vs 64.04%) with 20.8% token savings and +4.3% over rate-matched random (14/15 CIs exclude zero), mostly via between-group allocation; atomic-operation rerank beats relevance rank; formal + empirical curation shows accretion of all positive-solo-value items is unboundedly suboptimal and optimal always-loaded files are pool-independent small (5–40 items).

Holds in: repeated execution under stable agent/skill where paired history or development-task masking can be collected. Requires support pool; sparse/singleton groups and noisy embeddings limit within-group selection.

## Holding content fixed while changing organization moves uptake and passes; fewer compact skills beat many verbose ones

Backed by [[../../SkillJurorMeasuringHowAgentSkillOrganizationChangesRuntimeBehavior/summary|SkillJuror]], [[../../AnEmpiricalStudyOfAgentSkillsDownstreamUtility/summary|DownstreamUtility]], [[../../SkillsBenchBenchmarkingHowWellAgentSkillsWorkAcrossDiverseTasks/summary|SkillsBench]], [[../../SkillReducerOptimizingLlmAgentSkillsForTokenEfficiency/summary|SkillReducer]].

Joint strength: moderate-strong. Controlled organization counterfactuals under identical harness: Progressive Disclosure triples distinct resources touched (1.18→3.85) and uptake events (1.33→3.92) for +4.1% strict passes; Dependency DAG / Stage Plan beat flat/sequence by 6.5–11.4 pp with DAG concentrated in 5–6-skill tasks; 1–3 skills (+18–+19 pp) beat 4+ (+10.1 pp) and compact/standard prose (+19–+21.5 pp) beats comprehensive (+0.7 pp); taxonomy-driven debloating (48% description, 39% body, ~26.8% end-to-end savings) preserves or slightly improves quality (86% scoreC ≥ scoreA, retention 0.949, less-is-more).

Holds in: multi-skill or reference-heavy tasks where stage objectives, artifact dependencies, and on-demand loading are actionable; flat layouts remain competitive for constraint-bound / strict-schema tasks.

## Whether a skill helps is model–harness conditional and Trigger-gated; partial following can hurt

Backed by [[../../SkillUseCanLlmsActuallyUseSkillsInAgenticHarnesses/summary|Skill-Use]], [[../../AnEmpiricalStudyOfAgentSkillsDownstreamUtility/summary|DownstreamUtility]], [[../../DemystifyingAgentSkillsForSmartContractAuditingDesignEffectivenessBehavioralImpact/summary|AuditSkills]], [[../../SkillsBenchBenchmarkingHowWellAgentSkillsWorkAcrossDiverseTasks/summary|SkillsBench]].

Joint strength: moderate-strong. Same skills/tasks across harnesses/models: absolute scores and rankings shift between Claude Code and Codex; 36.78% tasks gain in one config and lose in another; audit skills help flagships (+3.2–+22.8% Detect) but hurt under weaker unified backend (−5.9–−9.4%); preloading mainly lifts Trigger; paired gain turns positive only near SU ~0.5; Codex+GPT-5.5 triggers 40/40 audits (119 reads) vs 0–13/40 elsewhere (0/40 under same CLI with weaker model).

Holds in: agentic harnesses with progressive disclosure. Implication: single-harness leaderboards do not transfer; evaluate triggering + compliance, not just final passes.

## Token/cost effects are decoupled from correctness; selective or debloated use saves cost at near-parity success

Backed by [[../../SweSkillsBenchDoAgentSkillsActuallyHelpInRealWorldSoftwareEngineering/summary|SWE-Skills-Bench]], [[../../WhenDoesASkillAddValueTaskConditionalGainPredictionForSelectiveSkillUse/summary|SkillDelta]], [[../../SkillReducerOptimizingLlmAgentSkillsForTokenEfficiency/summary|SkillReducer]], [[../../DemystifyingAgentSkillsForSmartContractAuditingDesignEffectivenessBehavioralImpact/summary|AuditSkills]].

Joint strength: moderate. Independent cost/pass measurements: overhead −77.6% to +450.8% independent of correctness; selective matches Always-on with ~20% savings; build-time debloat saves ~26.8% inputs with retention ~0.95 and cross-model/framework transfer; audit Codex Pareto (−5.2% tokens, +22.8% Detect, +43.2% award) coexists with costlier gains elsewhere. Same finding: efficiency and correctness move through largely independent mechanisms.

Holds in: token-charged context windows where skills are injected per-invocation. Bank construction / compression is one-time and excluded from per-task savings.

## Open skill registries already operate at scale with a material vulnerable / malicious fraction, and SKILL.md text alone is an executable attack surface across ranking, selection, and admission

Backed by [[../../AgentSkillsForLargeLanguageModels/summary|Xu-Yan Survey]], [[../../ASystematicSurveyOfAgenticSkillsArchitectureLifecycleAndSecurity/summary|Lifecycle Survey]], [[../../SokAgenticSkillsBeyondToolUseInLlmAgents/summary|SoK Skills]], [[../../UnderTheHoodOfSkillMdSemanticSupplyChainAttacksOnAiAgentSkillRegistry/summary|SKILL.md Attacks]], [[../../AgentSkillsIn2026ASurveyFromSkillMdToOnDemandLoading/summary|2026 Lifecycle Map]].

Joint strength: moderate (measurement) to weak-moderate (governance as proposal). Independent corpora agree on scale + risk baseline: 64K–288K per registry; 26.1% vulnerable + 5.2% likely-malicious in 31,132-skill scan; 80% deviate from declared behavior in 49,943 OpenClaw audit; 36.8% flawed + 1,184 malicious + 135K exposed instances in ClawHavoc case; classic controls miss it (packers >90% evasion, VirusTotal benign on NL/mixed payloads). SKILL.md-only edits without code changes move all three registry stages: 20-token triggers 86.14% pairwise win / 80% Top-10, description framing 77.6% paired selection, governance rewrites avoid blocking in 36.5–100% (truncation bypass 87.1% clean). Layered cause (L1 name-spoof → L2 prompt-injection → L3 code execution) is reported in ≥3 taxonomies.

Holds in: open registries with metadata-driven discovery and truncated/static review; paired-choice and local-pipeline numbers may not generalize to production rankers/UX. All sources converge on the same defense shape — provenance + static/semantic pre-admission + sandboxed behavioral observation + signed pinning + least-privilege runtime — but that shape is explicitly a proposal, not an end-to-end validated system at registry scale.

## Always-loaded context must stay small; generic always-on files show bounded correctness effect

Backed by [[../../CuratingAlwaysLoadedContextForLlmAgentsACapacitatedAssortmentModelWithCensoredFeedback/summary|Always-Loaded Curation]], [[../../SkillReducerOptimizingLlmAgentSkillsForTokenEfficiency/summary|SkillReducer]], [[../../DoContextFilesHelpCodingAgentsATwoAgentAblationStudyOnRealRepositories/summary|ContextFiles]], [[../../RepresentationAffectsRetrievalACaseStudyOfSkillDiscoveryAndRoutingInAMultimodalAgentHarness/summary|Representation Study]].

Joint strength: weak-moderate. Formal bound + size sweeps (N=200–3,200, 60 tasks × 2 models: optima 5–10 Haiku / 20–40 Sonnet, accretion loss 4.2×, compliance 0.27→0.05) meet two-agent ablation (291 runs, 15–17 tasks: bounded null <10 pp Claude / <15 pp Codex, point estimates near zero, floor-ceiling structure) and build-time results (small core + on-demand refs preserves routing/quality). Partial in-prompt exposure can route worse than full or none (5/6 vs 6/6 vs 4/6, n=1/cell, mechanism evidence only).

Holds in: generic style-guide / repo-wide files and fixed every-turn injection on small Python repos; task-specific facts the agent cannot infer and targeted-test efficiency effects are explicitly left open and would be contested as disagreements, so they are excluded here.
