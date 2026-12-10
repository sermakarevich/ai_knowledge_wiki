# Plan — Training Language Models to Orchestrate Their Own Exploration

Source: https://arxiv.org/pdf/2612.13552 (pdf, Paper)
Run dir: /Users/sergii_makarevych/.local/share/agentic_factory/distill/dec-distill-22-1796920565
Research dir: /Users/sergii_makarevych/ai/knowledge/research/TrainingLanguageModelsToOrchestrateTheirOwnExploration

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-training-language-models-to-orchestrate-their-ow | 01-overview-lore-orchestration.md | Framing: exploration contraction in CoTs, LOrE orchestrator/executor harness, and headline 9B/27B scaling claims |
| 02-2-related-work | 02-related-work.md | Related work: test-time compute and reasoning harnesses, multi-agent RL/orchestration, and exploration on hard problems |
| 03-3-exploration-through-orchestration | 03-exploration-through-orchestration.md | Core analysis: CoT contraction evidence, RC/RSA harness checks, LOrE harness definition, and open-weight orchestrator pathologies |
| 04-4-learning-exploration-priors-via-synthetic-midt | 04-learning-exploration-priors-midtraining.md | Synthetic midtraining: direction propose/select/execute pipeline, forward-looking CoT synthesis, and MidT orchestration gains |
| 05-5-improving-the-orchestration-of-exploration-wit | 05-improving-orchestration-with-rl.md | Multi-turn RL: outcome reward plus exploration bonus and context buffer, main results, and test-time scaling past 1M tokens |
| 06-multi-turn-orchestration-rl-outperforms-standard | 06-orchestration-rl-vs-standard-reasoning.md | Comparison: multi-turn orchestration RL versus standard reasoning RL and existing multi-agent RL methods |
| 07-early-exploration-regularization-improves-rl-we | 07-early-exploration-regularization.md | Ablation: early exploration-bonus schedule and its effect on RL training |
| 08-6-the-dynamics-of-orchestrating-exploration | 08-dynamics-of-orchestrating-exploration.md | Dynamics analysis: how improved exploration/diversity of directions explains LOrE gains |
| 09-7-conclusion-and-future-work | 09-conclusion-and-future-work.md | Conclusion, limitations, and future work on orchestrated exploration |
| 10-references | 10-references.md | Bibliography entries backing the paper (reference list, minimal synthesis) |
| 11-a-tcsbench-and-tcstraining | 11-appendix-tcsbench-tcstraining.md | Appendix A: TCSBench and TCSTraining construction from recent TCS papers |
| 12-b-lore-midtraining-data-pipeline | 12-appendix-midtraining-pipeline.md | Appendix B: LOrE midtraining data pipeline details |
| 13-c-token-level-contraction-experiments | 13-appendix-token-level-contraction.md | Appendix C: token-level contraction experiments (entropy and context-omission setups) |
| 14-d-direction-level-analysis-of-exploration | 14-appendix-direction-level-analysis.md | Appendix D: direction-level analysis methodology for new/continuation/verification labels |
| 15-f-rc-and-rsa-baselines | 15-appendix-rc-rsa-baselines.md | Appendix F: RC and RSA baseline harness definitions and settings |
| 16-h-compute-use-for-harnesses | 16-appendix-compute-use.md | Appendix H: test-time compute/token accounting across harnesses |
| 17-m-sft-details-27b-n-rl-details-27b | 17-appendix-sft-rl-details-27b.md | Appendices M/N: SFT details (27B) and RL details (27B) |

Notes:
- Chunk bodies copied untouched to source/chunks/; images to source/images/ and wiki/images/; source.pdf (2,378,716 bytes > 2 MB) not vendored, pinned at top of source/source.md.
