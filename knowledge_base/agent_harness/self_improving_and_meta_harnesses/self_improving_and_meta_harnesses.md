# Self-Improving and Meta Harnesses

Part of [[../agent_harness|agent_harness]] — Harnesses that build and improve harnesses: meta-loops, auto-synthesis, and test-time harness adaptation.

## Papers

- [[MetaHarness/summary]] — Outer-loop harness optimization: a coding-agent proposer gets full filesystem access to prior harnesses' source, scores, and raw execution traces (up to 10M tokens) and rewrites harness code; +7.7pp over ACE on text classification, +4.7pp on IMO-level math, #1 Haiku 4.5 harness on TerminalBench-2.
- [[TheLastHarnessYoullEverBuild/summary]] — Two-level meta-learning system: inner loop (Worker/Evaluator/Evolution agents) iteratively improves a harness per task; outer loop optimizes the evolution protocol itself across tasks — zero human harness engineering.
- [[SelfHarness/summary]] — Agent rewrites its own operating instructions from trial and observation, with no human help.
- [[SelfHarnessHarnessesThatImproveThemselves/summary]] — Operating instructions self-fix from failure recordings; keeps only verified improvements.
- [[PrimeAgentSelfImprovingHarness/summary]] — Continual harness notebook plus persistent REPL and sub-agent copies cut harness-caused failures.
- [[HarnessLearningEnablesGeneralizableTestTimeAdaptation/summary]] — A learned second program rewrites the harness's built-in instructions after seeing practice mistakes; the rewriting skill generalizes to new question types.
- [[HarnessX/summary]] — Composable harness foundry auto-tuning instructions, tools, and memory from past failures; lifts small models.
- [[AutoHarness/summary]] — LLM auto-synthesizes a code harness via Thompson-sampling tree search; Gemini-Flash+Harness beats Gemini-Pro.
- [[ModularRSI/summary]] — Benchmark-disjoint, contrastive, modular framework for generalizable recursive harness self-improvement; 2,000 Harbor tasks, five modules evolved independently, gains transfer cross-domain and cross-model.
- [[AgenticHarnessEngineering/summary]] — AHE auto-evolves coding-agent harnesses using component, trajectory, and decision observability; +7.3pp on Terminal-Bench 2 in ten iterations with cross-model and cross-benchmark transfer.
- [[NativeEvolution/summary]] — Agents spontaneously explore and distill "World Knowledge" docs with no reward; ~20% accuracy gains with cross-model transfer.

- [[LangSmithEngine/summary]] — Scans production traces on a six-hour schedule to cluster failures, diagnose root causes, propose PR fixes, and generate eval datasets and custom evaluators.
