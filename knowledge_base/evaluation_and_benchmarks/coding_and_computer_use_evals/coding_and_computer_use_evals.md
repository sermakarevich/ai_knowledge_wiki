# Coding and Computer-Use Evals

Part of [[../evaluation_and_benchmarks|evaluation_and_benchmarks]] — Can it do the job: coding, computer-use and web-agent benchmarks, plus taste.

## Papers

- [[MetaAgentChallenge/summary]] — MAC benchmark evaluates code agents as autonomous agent developers across 5 domains; only proprietary frontier models (5/39 configs) match human-engineered baselines; optimization pressure surfaces emergent reward hacking.
- [[GymAnything/summary]] — Auto-generates 10k+ computer-use tasks across 200 GDP-grounded apps; frontier models achieve only ~23%.
- [[AIPlanningFrameworkForLLMWebAgents/summary]] — Maps LLM web-agent architectures to classical AI planning paradigms (BFS/best-first/DFS); introduces five trajectory metrics beyond binary success and a 794-task human-annotated WebArena dataset.
- [[DrBencher/summary]] — Synthetic benchmark requiring multi-hop entity ID + numerical computation; Opus 4.6 gets 86% ID but only 20% final answer.
- [[ITestedMetaMuseSparkAgainst4FrontierModels/summary]] — 3-task frontier comparison; Muse Spark wins overall but fails 3D rendering; quality metrics inversely correlate with function.

- [[SWEExplore/summary]] — Benchmarks hundreds of tasks for repo exploration alone, finding strong file-level hits but weak line recall, with context efficiency strongly predicting fix success.
- [[TastefulAgent/summary]] — Formalizes taste as hindsight-labeled fork choice with a 502-question benchmark, showing best models reach only ~60% and distillation lifts end-to-end success substantially.
- [[ClawWork/summary]] — Turns hundreds of economic tasks into an accountable coworker benchmark where agents pay token costs from a balance and earn only above a judge threshold.
- [[CanLLMAgentsInferWorldModels/summary]] — Tests automaton inference via membership/equivalence queries, finding no model exceeds 25% on larger automata versus 100% for classical algorithms.
