# StackEvolve — Source Plan

- Title: StackEvolve: Autonomous Optimization of AI Systems with Coding Agents
- Source: https://arxiv.org/pdf/2612.16914
- Kind: pdf
- Type: Paper
- Research dir: /Users/sergii_makarevych/ai/knowledge/research/StackEvolve
- Slug: StackEvolve

Provenance check: no existing `Source: https://arxiv.org/pdf/2612.16914` line was found under `knowledge/research/*/source/source.md` or `knowledge/investment/*/source/source.md`, and no existing `StackEvolve` folder (case-insensitive) was present, so this is a new research entry (not an investment topic, not an epic hub).

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-stackevolve-autonomous-optimization-of-ai-system | 01-overview-and-problem.md | Title, Figure 1 speedups, introduction: why live distributed stacks lack a cheap oracle, three failure modes, and the StackEvolve contributions. |
| 02-reward-model-stages-when-present-while-our | 02-measurement-and-confounding-model.md | Two-plane architecture, confounding model T_wall = T_ctrl + T_ext, fixed-work normalization, and balanced same-node AB/BA measurement. |
| 03-under-a-closed-world-rubric-forbidding-stylistic | 03-verification-gates-and-evidence-isolation.md | Conservative Empirical-Bayes gating, four-gate harness (AST, paired bench, evidence-only fidelity/SLO review), failure-mode enforcement, and post-merge rollback. |
| 04-outliers-clamped-shaded-quadrants-mark-order-fli | 04-verification-audit-471-proposals.md | Offline audit of 471 proposals across verl/vLLM/Slime, Gate-1/2/3 disposition counts, and Gate-2 rule comparison on 239 multi-block runs. |
| 05-all-four-paired-whole-step-executions-passed | 05-verl-262k-rl-primary-evaluation.md | Primary 8-GPU verl 262k coding-agent RL evaluation: end-to-end speedups, layer-by-layer attribution, kernel/scheduling patches, MTP and selective MoE-FP8. |
| 06-in-our-same-node-paired-ablation-identical | 06-paired-ablation-and-discoveries.md | Same-node paired ablation vs cross-time snapshots, sandbox boundary, and autonomous systems discoveries (lockstep FSDP, GEMV cliff, zero-copy views). |
| 07-col1-col2-step-0-120-200 | 07-transfer-step-progression-tables.md | Step-progression and transfer tables (e.g. 200-step math RL, Slime and vLLM serving) with per-stage measured speedups. |
| 08-forward-backward-skipping-runtime-microbatch-reg | 08-optimizations-and-related-context.md | Further optimisation mechanisms (forward/backward skipping, runtime microbatch regrouping) and related-work context. |
| 09-son-kernelagent-hardware-guided-gpu-kernel-optim | 09-references-kernel-optimization.md | Bibliography entries for kernel-optimisation / coding-agent related work (chunk fragment title: KernelAgent). |
| 10-mays-benjamin-kinsella-wyatt-thompson-johannes | 10-references-continued.md | Continuation of the bibliography (author-list fragment). |
| 11-9b-bf16-mtp-k | 11-appendix-transfer-and-serving-tables.md | Appendix tables for transfer/serving configurations (9B BF16 + MTP fragment) and their measured settings. |
| 12-sanitized-core-diff-segmented-fsdp | 12-appendix-sanitized-core-diff-fsdp.md | Appendix sanitized core diff: segmented FSDP implementation example. |
| 13-4-outcome-shared-context-writeback-converted | 13-appendix-outcome-shared-context-writeback.md | Closing appendix note: outcome handling and shared-context writeback back to workers via the read-only mirror. |
