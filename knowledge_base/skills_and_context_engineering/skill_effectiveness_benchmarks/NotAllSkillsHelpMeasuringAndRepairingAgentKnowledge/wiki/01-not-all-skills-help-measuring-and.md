> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Not All Skills Help: Measuring and Repairing Agent Knowledge
**In one sentence:** LLM judgment alone is insufficient for curating natural-language skill libraries because skills exhibit causal heterogeneity — helping on some tasks while hurting on others — so the authors propose ASSAY, which separates creative skill generation (by judgment) from empirical curation (by randomized-masking causal attribution, offline restructuring, and per-task suppression).
## Key points
- Current skill-based agents distill successful trajectories into natural-language skills (rules, heuristics, procedural templates) injected into context, gaining double-digit improvements on AppWorld, but delegate generation, retention, and retrieval entirely to LLM judgment with no check of whether a skill helps.
- Per-skill causal attribution via randomized masking reveals pervasive causal heterogeneity: individual skills routinely help on some task types while hurting on others, yet opposing effects cancel in aggregate and stay invisible to global curation methods.
- ASSAY separates the two roles — judgment generates, measurement curates — in three stages: measure per-skill causal effects on a held-out set via randomized masking, restructure the library offline, and personalize per test task by suppressing skills with negative predicted effect.
- Across seven base models spanning four providers and two benchmarks (AppWorld and τ-bench), ASSAY consistently improves over prior skill-curation approaches.
- On AppWorld's hardest split, DeepSeek-V3 achieves 69.3% task-goal completion (47.4% relative improvement), a new state of the art among all published methods including weight-tuned approaches.
- On τ-bench retail, GPT-4.1 improves by 8.7% relative, advancing past o4-mini, o1, and GPT-4.5 on the public leaderboard without any weight modification.
- Ablation traces the dominant gain to per-task masking, confirming the bottleneck is matching skills to tasks at inference time, not removing bad skills globally.
---
## Abstract: unchecked accumulation hurts
**Covers:** Abstract (arXiv:2606.15390v1 [cs.CL] 13 Jun 2026)

LLM agents improve without weight updates by accumulating natural-language skills from experience, but current systems "entrust every decision about which skills to keep and how to apply them to LLM judgment alone."

The paper's distinction:

> "generating a skill from experience is a creative act that judgment handles well, while deciding whether that skill actually helps requires empirical evidence across many tasks."

Findings and method claimed in abstract:

| Claim | Detail |
|---|---|
| Measurement | per-skill causal contributions via randomized masking |
| Finding | pervasive causal heterogeneity; opposing effects cancel in aggregate, invisible to global curation |
| Method | ASSAY: per-skill causal attribution on a small development set, offline restructuring, per-test-task suppression of negative-predicted-effect skills |
| AppWorld hardest split (DeepSeek-V3) | 69.3% task-goal completion, 47.4% relative improvement; new SOTA including weight-tuned methods |
| τ-bench retail (GPT-4.1) | 8.7% relative improvement, past o4-mini, o1, GPT-4.5 without weight modification |
| Ablation | dominant gain from per-task masking |

Code: https://github.com/aiming-lab/assay.

Authors: Yixuan Wang*, Yiyang Zhou*, Yiming Liang, Congyu Zhang, Fuxiao Liu, Jiawei Zhou, Huaxiu Yao (UNC Chapel Hill, Purdue, NVIDIA; * equal contribution).

## Introduction: judgment is not enough
**Covers:** §1 Introduction

Recipe of prior work: attempt tasks, distill successful trajectories into skills (short rules, heuristics, procedural templates), inject into context for future tasks; on AppWorld this rivaled weight fine-tuning.

Running assumption criticized:

> "LLM judgment is a sufficient supervisory signal for the entire skill lifecycle. Generation, retention, and retrieval are all delegated to the same LLM, and nothing ever checks whether a retained skill actually helps."

Failure mode: "skills essential on the tasks from which they were learned become pure overhead on tasks where they do not apply" — on AppWorld, multi-step purchase rules exhaust the step budget on simple single-action tasks; on τ-bench retail, complex-exchange rules derail straightforward cancellations.

Figure 1 example (coffee grinder fitting 6.3×6.3-inch countertop, seller rating ≥4.5): bare agent fails the size constraint; full library is worse because off-topic rules — Spotify playback verification rule (vc-00043) and side-effect checking rule (vc-00021b) — distract from the dimensional requirement; per-task masking suppresses both and the agent succeeds. Causal effect of vc-00043 averages −0.067 across development tasks, "confirming consistent harm."

Broader trace: "a small set of skills accounts for a disproportionate share of regressions, and ... the same skill can help on one task type while hurting on another."

## ASSAY overview and preliminaries
**Covers:** §2 ASSAY: Attribution-Based Skill Selection and Assembly (intro + Preliminaries)

Core object: "a per-skill, per-task causal attribution matrix C ∈ R^{N×M}, computed once on a small held-out set, from which all curation decisions derive."

Three stages (Figure 2):

1. Stage 1 — randomized masking produces C; each cell records whether a skill helps (green) or hurts (red) on a given task.
2. Stage 2 — three operations driven by C (split, retire, merge) restructure the library offline, subject to a development gate.
3. Stage 3 — at inference time, per-task masking suppresses skills with negative predicted causal effect, with fallback to the full library.

Setup assumptions:

- Skill library S = {s1, ..., sN} from an existing curation pipeline; held-out development set D = {d1, ..., dM} disjoint from training and test.
- Difficulty-aware ordering during upstream curation: each training task run twice with the bare agent to estimate difficulty, sorted hardest-first so the curator meets high-signal failures early.
- Five hand-written operational templates (prefix `tpl-`) for pagination, data validation, cross-app identity resolution; derived from benchmark documentation and training-split failure analysis; marked protected — exempt from modification and masking (full text in Appendix B).

## Measuring causal effects: randomized masking
**Covers:** §2.1 Measuring Causal Effects (protocol setup)

Motivation: a skill's effect depends on co-present skills (e.g., a verification rule harmless alone but harmful beside a pagination rule doing the same check), so "we turn to the simplest tool in causal inference: a randomized experiment."

Protocol: for each of K independent trials, construct random mask mk ⊆ S including each skill independently with probability f (Bernoulli sampling); 1[sj ∈ mk] is the inclusion indicator; ok(di) ∈ {0,1} is the binary outcome on development task di under mask mk; M⁺_j = {k : sj ∈ mk}, M⁻_j = {k : sj ∉ mk}.

Causal score (difference-in-means estimator, Eq. 1):

> C[j,i] = (1/|M⁺_j|) Σ_{k∈M⁺_j} ok(di) − (1/|M⁻_j|) Σ_{k∈M⁻_j} ok(di).

**Covers:** paper framing — not all skills help, measuring and repairing agent knowledge.
