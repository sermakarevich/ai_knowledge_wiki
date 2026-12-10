# Skill Effectiveness Benchmarks

Part of [[../skills_and_context_engineering|skills_and_context_engineering]] — Do skills actually help: downstream utility benchmarks, ablations, and when to use which skill.

## Papers

- [[AnEmpiricalStudyOfAgentSkillsDownstreamUtility/summary]] — Same agent skills help some model–harness setups but hurt others; ranking by operation coverage beats topic relevance and goal- or artifact-based organization improves multi-skill tasks.
- [[SweSkillsBenchDoAgentSkillsActuallyHelpInRealWorldSoftwareEngineering/summary]] — Testing 49 coding-assistant instruction packs on real projects showed mostly no effect, a few specialized packs helped, and some hurt; use them selectively.
- [[SignalOrNoiseAgentSkills/summary]] — WebDev-Skills-Bench (31 Skills × 50 projects × 4 models) finds default Skill injection lowers mean Pass@2 on every model and helps only 17–36% of pairs; effect splits into length distraction vs. content misalignment and barely correlates across models — recommends per-task, per-model routing over always-on injection.
- [[SkillUseCanLlmsActuallyUseSkillsInAgenticHarnesses/summary]] — Benchmark of 79 skills and 177 tasks finds even best model-harness scores only 0.613; agents often miss relevant skills or drift from procedures.
- [[SkillsBenchBenchmarkingHowWellAgentSkillsWorkAcrossDiverseTasks/summary]] — SkillsBench tests 87 expert tasks with and without expert-written guides; guides lift success from one-third to one-half, with concise guides helping most.
- [[DemystifyingAgentSkillsForSmartContractAuditingDesignEffectivenessBehavioralImpact/summary]] — Tested 83 shared audit skill packs on 40 real reviews; gains occurred only when agents actually opened them, reliably for just one strong setup.
- [[WhenDoesASkillAddValueTaskConditionalGainPredictionForSelectiveSkillUse/summary]] — Extra skill instructions don't always help and can hurt while costing more. Predicting per-task gain from similar past paired runs enables selective use that beats always-on.
- [[DoContextFilesHelpCodingAgentsATwoAgentAblationStudyOnRealRepositories/summary]] — Controlled ablation finds repo context files barely change task success, though sometimes reducing wasteful testing; generic files matter less than task clarity and tooling.
- [[NotAllSkillsHelpMeasuringAndRepairingAgentKnowledge/summary]] — Written agent tips often help some tasks but hurt others; measuring each tip's effect lets rewriting, pruning, and per-task hiding sharply improve success.
- [[AgentSkillsEval/summary]] — TypeScript SDK + CLI that A/B-tests Agent Skills with vs without skill context, with LLM judge grading and side-by-side reports.
- [[YourSkillsNeedAnEvaluationMechanism/summary]] — Expo built task-based tests checking whether coding assistants find, use, and benefit from phone-app advice; a single entry guide sharply raised helper use.

- [[DemystifyingAgentSkills/summary]] — Compares matched raw, memory, and skill triples showing a clear gain driven by procedural anchoring, while retrieval precision collapses as the skill pool grows.
- [[BeyondDomainsWebSkills/summary]] — Introduces transferable interaction patterns pairing skills with page skeletons, cutting LLM actions on web benchmarks via layout-aware retrieval.
