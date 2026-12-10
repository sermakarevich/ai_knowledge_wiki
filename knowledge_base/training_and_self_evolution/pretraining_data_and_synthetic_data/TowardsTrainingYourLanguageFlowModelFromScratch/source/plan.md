# Plan — Towards Training Your Language Flow Model from Scratch

Source: https://arxiv.org/pdf/2612.06003
Kind: pdf → Type: Paper
Research dir: /Users/sergii_makarevych/ai/knowledge/research/TowardsTrainingYourLanguageFlowModelFromScratch

| Chunk slug | Wiki page | Covers |
|---|---|---|
| 01-towards-training-your-language-flow-model-from-s | 01-overview-flung-recipe-and-claims.md | Paper overview, FLUNG 8B recipe, 1T-token open-source setup and headline results. |
| 02-representation-space-using-a-learned-embedding | 02-vfm-background-and-model-setup.md | VFM background: learned embeddings, rectified-flow noising, categorical denoising and mean velocity. |
| 03-self-flow-we-also-adopt-self-flow-chefer | 03-embedding-scale-schedule-and-self-flow.md | Decodability boundary t-star, small-radius embeddings, t-star-aligned noise schedule and Self-Flow. |
| 04-mt-bench-1-10-5-7-chat-judge | 04-scaling-distillation-rl-and-results.md | 1B matched comparison, 8B pre/mid-training, SFT, guidance and flow-map distillation, DPO/GRPO and benchmarks. |
| 05-lipman-y-chen-r-t-q | 05-limitations-references-and-related-work.md | Limitations, related work on continuous/discrete diffusion, and cited references. |
| 06-our-vocabulary-size-setting-1 | 06-appendix-decodability-proofs-and-schedules.md | Appendix derivations: vocabulary-size setting, decodability proofs and schedule hyperparameters. |
| 07-and-sum-over-blocks-conditioning-each | 07-appendix-training-evaluation-and-rl-details.md | Appendix training/evaluation setup, semi-AR block training, distillation trajectories and RL environments. |
