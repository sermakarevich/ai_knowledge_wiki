# Distill plan — Do We Still Need Reinforcement Learning When We Can Read the World Model?

Source chunks: 20 (from chunks.json; chunk bodies not read per instructions).
Wiki target: `<research_dir>/wiki/` as `NN-<kebab-topic>.md`.

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-d-o-w-e-s-till | 01-introduction-and-research-question.md | Title, abstract, and introduction: RL limits and the readable-world-model policy-synthesis question. |
| 02-world-models-provide-representations-of-environm | 02-related-work-world-models-and-llms.md | Related work: world models for decision-making and LLMs for decision-making. |
| 03-we-consider-an-autonomous-llm-based-coding | 03-policy-synthesis-method.md | Method: problem formulation, readable world model definition, construction and online/offline refinement. |
| 04-we-first-investigate-whether-policies-synthesize | 04-overall-policy-performance.md | Overall results: online (SMAC/MPE/MiniGrid/Box2D) and offline (D4RL/BabyAI) performance vs RL baselines. |
| 05-we-further-investigate-how-much-experience | 05-sample-and-data-efficiency.md | Sample/data efficiency: interaction budgets online and dataset-size ablations offline. |
| 06-while-the-preceding-results-demonstrate-the | 06-policy-decision-logic-analysis.md | Analysis of synthesized decision logic: interpretability and how rules evolve with feedback. |
| 07-listing-1-local-decision-rules-for | 07-synthesized-policy-code-examples.md | Policy code examples: local decision rules translated from environment source. |
| 08-1-bipedalwalker-2-initial-policy-3 | 08-case-study-bipedalwalker-policies.md | Case study: BipedalWalker initial vs refined policies and continuous-control behavior. |
| 09-as-shown-in-table-8-access | 09-ablation-source-code-access.md | Ablation: policies synthesized with vs without environment source-code access. |
| 10-ps-rwm-benchmark-scenario-observation-rl-baselin | 10-evaluation-setup-benchmarks-and-baselines.md | Evaluation setup: benchmarks, PS-RWM configuration, RL baselines, selection protocol. |
| 11-these-findings-demonstrate-that-readable-world | 11-robustness-and-special-settings.md | Extended findings: partial observability, sparse reward, and generalization settings. |
| 12-9-vladimir-feinberg-alvin-wan-ion | 12-references-part-1.md | References batch 1 (early world-model / RL citations). |
| 13-40-shunyu-yao-jeffrey-zhao-dian | 13-references-part-2.md | References batch 2 (LLM-agent / planning citations). |
| 14-72-scott-fujimoto-and-shixiang-shane | 14-references-part-3.md | References batch 3 (offline RL / remaining citations). |
| 15-full-data-comparisons-each-of-the-six | 15-appendix-full-data-comparisons.md | Appendix: full-data comparison tables across tasks. |
| 16-babyai-we-evaluate-the-six-tasks | 16-appendix-babyai-details.md | Appendix: BabyAI instruction-following setup and demonstration budgets. |
| 17-c-3-offline-experiments-table-21-reports | 17-appendix-offline-experiments.md | Appendix: offline experiment details and per-task tables. |
| 18-selection-criterion-for-the-final-selection | 18-appendix-selection-criterion-and-prompts.md | Appendix: final-policy selection criterion and task prompts. |
| 19-last-context-get-last-action-prior-action | 19-appendix-policy-code-context-snippet.md | Appendix code: policy snippet using context/last-action memory. |
| 20-r-min-enemies-key-lambda-ir-ir-1-1-1-def-reinfor | 20-appendix-policy-code-smac-snippet.md | Appendix code: SMAC-style target-selection and reinforce snippet. |
