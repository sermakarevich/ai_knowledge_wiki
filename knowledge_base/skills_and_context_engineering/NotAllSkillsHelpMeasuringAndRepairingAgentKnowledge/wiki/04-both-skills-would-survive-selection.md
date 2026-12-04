> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Both Skills Would Survive Any Global Curation Threshold
**In one sentence:** Conditionally harmful skills pass any global filter so only per-task causal measurement and per-task masking can reveal and suppress them, which motivates ASSAY's separation of skill generation from empirical curation.
## Key points
- Both example skills would survive any global curation threshold, so global filtering cannot remove them.
- Only per-task measurement reveals their conditional nature and only per-task masking can suppress them selectively.
- Skills encode assumptions about the task context, and when those assumptions are violated the skill becomes harmful.
- ASSAY separates skill generation from skill curation by measuring per-skill causal effects via randomized masking.
- On AppWorld, all seven models improve across four providers, with DeepSeek-V3 reaching 69.3% (47.4% relative improvement), a new state of the art.
- On τ-bench, GPT-4.1 advances past o4-mini, o1, and GPT-4.5 without weight modification, while GPT-5.1 and Sonnet 4.5 are null results showing diminishing returns as base-model competence strengthens.
- Ablation confirms the bottleneck is matching skills to tasks at inference time, not removing bad skills globally.
---
## Why global thresholds fail
> "Both skills would survive any global curation threshold. Only per-task measurement reveals their conditional nature, and only per-task masking can suppress them selectively."

> "causal heterogeneity is concrete and interpretable: skills encode assumptions about the task context, and when those assumptions are violated, the skill becomes harmful."

Additional examples are in Appendix D.

## Related work — skill generation and curation
Existing pipelines accumulate experience into context rather than weights, but every lifecycle decision is made by LLM judgment within individual tasks:

| Method | Mechanism stated in chunk |
|---|---|
| Reflexion [9] | Verbal self-reflections in an episodic memory buffer |
| ExpeL [23] | Reusable insights by comparing successful and failed trajectories |
| ACE [22] | Evolving playbooks through a modular generate-reflect-curate loop |
| CUGA [8] | Hierarchical planner-executor architecture with context enrichment |
| SkillNet [5] | End-to-end tooling to create, evaluate, and connect skills within a unified ontology |
| CoEvoSkills [20] | Co-evolves a skill generator and surrogate verifier without ground-truth tests |

> "No method aggregates evidence across tasks to verify that a retained skill actually helps. Our work treats the output of any such pipeline as raw material for a second, empirical curation stage."

## Related work — skill retrieval and application
Retrieval-augmented generation [4] and agent-oriented variants [21] select context by embedding similarity, equating topical relevance with helpfulness; Gupta et al. [3] extend BERTScore-Recall to set-level demonstration selection and Su et al. [10] study skill retrieval augmentation at scale as libraries grow to thousands of entries.

> "a skill about 'verifying list contents before iteration' is semantically close to a single-record lookup yet hurts on such tasks by inducing unnecessary verification steps."

Per-task filtering addresses this by conditioning on predicted causal effect rather than similarity.

## Related work — skill optimization beyond judgment
| Method | Limitation / property stated in chunk |
|---|---|
| Voyager [12] | Only adds skills, never removing or conditioning them |
| SkillRL [15] | RL to recursively refine skills through failure analysis; library co-evolves with agent policy |
| EvolveR [14] | Closes an experience-driven evolution loop |
| Agentic Memory [19] | Optimizes memory management with GRPO |
| SkillClaw [7] | Collective skill evolution by aggregating trajectories across users |
| GraSP [16] | Compiles flat skill sets into typed directed acyclic graphs; more skills does not monotonically improve performance |
| SAGE [13], FireAct [1] | Weight-based internalisation via RL or trajectory fine-tuning; avoids context-window limits but requires retraining per base model |

This work is complementary: it operates at inference time, requires no weight updates, and layers on any skill-generation pipeline. The key distinction is measuring per-skill causal effects via randomized masking, following Shapley-value attribution [6] and randomized ablation [2], applied to natural-language skill instructions rather than model components.

## Conclusion — ASSAY results and limits
ASSAY's causal attribution reveals pervasive heterogeneity in skill libraries, and per-task masking resolves it:

- AppWorld: all seven models improve across four providers; DeepSeek-V3 achieves a new state of the art at 69.3% (47.4% relative improvement).
- τ-bench: GPT-4.1 advances past o4-mini, o1, and GPT-4.5 without weight modification.
- Ablation: the bottleneck is matching skills to tasks at inference time, not removing bad skills globally.
- Boundary: two null results (GPT-5.1, Sonnet 4.5 on τ-bench) show prompt-time skill injection yields diminishing returns as base-model competence strengthens.
- Future direction: extending the framework to online settings where skills are continuously added.

**Covers:** skill survival under selection — why weak/harmful skills pass naive filters.
