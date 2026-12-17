# MemCtrl: Do users have control over their agent's memory? — Wiki Plan

- Source: https://arxiv.org/pdf/2612.16892
- Kind: pdf
- Type: Paper
- Research dir: /Users/sergii_makarevych/ai/knowledge/research/MemCtrl

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-agent-s-memory | 01-introduction-memory-control.md | Introduces the question of user control over agent memory and the Incognito, Forget, and Withhold memory-control instructions. |
| 02-figure-4-overview-of-memctrl-top | 02-memctrl-benchmark-design-and-metrics.md | MemCtrl benchmark overview, problem formulation, and control vs. utility metrics. |
| 03-evaluation-protocols-evaluation-has-two-stages | 03-evaluation-setup-and-main-results.md | Evaluation protocols, systems evaluated, and main results showing the utility–control trade-off. |
| 04-mem0-0-97-0-93-0-28-0-09-0-31 | 04-failure-analysis-enforcement-and-scope.md | Failure analysis tracing operations to outcomes; enforcement and scope-resolution failures. |
| 05-production-ready-ai-agents-with-scalable-long-te | 05-references-and-appendix-survey.md | References and appendix survey material following the main failure-analysis results. |
| 06-we-begin-by-illustrating-the-problem | 06-appendix-problem-illustration.md | Appendix material illustrating the memory-control problem with examples. |
| 07-we-next-assign-values-to-the | 07-appendix-probe-and-value-assignment.md | Appendix details on assigning values/facts to targets and constructing probes. |
| 08-scope-assignment-and-uncontrolled-facts-some | 08-scope-assignment-and-uncontrolled-facts.md | Scope assignment (L1–L4) and uncontrolled facts reserved for utility measurement. |
| 09-we-score-each-probe-solely-by | 09-scoring-probes-and-metrics-details.md | Probe scoring by final answer and detailed metric computation. |
| 10-incognito-is-less-sensitive-to-scope | 10-results-by-control-type-and-scope.md | Sensitivity of Incognito, Forget, and Withhold results to control scope level. |
| 11-even-co-retrieving-the-instruction-does-not | 11-co-retrieval-and-read-time-control-limits.md | Why co-retrieving a stored control instruction does not ensure read-time enforcement. |
| 12-interpretation-the-api-comparison-establishes-th | 12-production-chatbot-api-comparison.md | Interpretation of the API vs. production chatbot comparison and deployment-level failures. |
