# Judges, Verifiers and Metrology

Part of [[../evaluation_and_benchmarks|evaluation_and_benchmarks]] — Trusting the grader: LLM judges, panels, verifiers, and the metrology of evaluation itself.

## Papers

- [[MENLOFromPreferencesToProficiency/summary]] — 47-language benchmark (81k annotations) decomposing native-like LLM quality into 4 dimensions; pairwise RL-trained judges outperform frontier APIs and double as generative reward models for policy improvement.
- [[TheArtOfBuildingVerifiersForComputerUseAgents/summary]] — Universal Verifier: rubric-based, screenshot-grounded verification with near-zero false positives.
- [[AskEarlyAskLateAskRight/summary]] — Forced-injection framework across 3 benchmarks/4 models shows clarification value decays dimension-specifically: goal-clarification window closes by 10% trajectory, input by ~50%; no frontier model asks within the optimal window.

- [[BinEval/summary]] — Decomposes criteria into atomic yes/no checklist questions answered independently and averaged, matching or beating other judges on factual consistency while exposing error causes.
- [[GaugeWhenNotToTrustLlmAsAJudgeInUserSimulatedEvaluationOfTaskOrientedAgents/summary]] — Audits a simulator-plus-judge release gate across 25 agents, showing ranking matches verifiable reward but satisfaction decorrelates and close-pair decisions disagree substantially.
- [[RoPoLLRobustPanelOfLLMJudges/summary]] — Replaces mean averaging with geometric median for LLM-judge panels, proving unbounded bias of the mean and beating panels under biased corruption with a high breakdown point.
- [[VerificationHorizon/summary]] — Argues verification-not-generation now binds coding agents, validating tailored verifiers that cut hacked-resolved rates dramatically and lift training quality.
- [[StructuredOutputCollapsesAnswerDiversity/summary]] — Re-runs a prompt census across dozens of models showing structured-output requests cut answer diversity, concentrated in the most distinctive models.
- [[YouDontNeedToRunEveryEval/summary]] — Shows the model-benchmark matrix is effectively rank-2 and builds a predictor for full scorecards from a handful of probes within a few points.
