[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Candidate Pool and Tree Depth
**In one sentence:** With a fixed verification budget, the default five-candidate library covering all five recurring roles and depth-three partition is reliably supported, since three candidates lose 1.9 F1 points, eight add only 0.3, depth two loses 2.1 and depth four loses 0.4 with leaves below the certification threshold, while the accuracy–cost weight λ = 0.1 cuts normalized cost 11.6% with F1 preserved.
## Key points
- With three candidates, two default functional roles have no counterpart: three leaves change to another strategy or ∅, costing 1.9 F1 points.
- Eight candidates add 0.3 F1 points, within reported seed variation, and change one leaf; six candidates are deployed and two occupy no certified region.
- The default five-candidate library covers all five recurring roles.
- Under maximum-overlap matching, depth two changes two labels, merges low-coverage regions R3, R4, R5 with different deployment decisions, leaves one of four regions at ∅, and loses 2.1 F1 points despite larger per-leaf samples.
- Depth four changes three matched labels, yields 16 leaves, loses 0.4 F1 points, and lowers coverage: roughly 125 certification pairs per leaf leave three leaves below the 120-pair threshold despite positive point estimates.
- Depth three is the largest tested partition reliably supported by this budget.
- Including the cost term at λ = 0.1 reduces normalized cost from 0.666 to 0.589 (11.6%), with F1 increasing from 0.523 to 0.528; across positive weights F1 ranges 0.523–0.528 and cost 0.575–0.602.
- Deployment requires a positive lower bound on the paired utility gain, where Gλ(w) = ∆F1 − λ∆C, so when ∆F1 = 0 and ∆C < 0 every λ > 0 assigns positive expected utility to the cost saving.
---
## Candidate pool and tree depth
**Covers:** chunk section "Candidate pool and tree depth" through "Accuracy–cost weight" and Tables 22–25 (C.5.1–C.5.5 fragment)

> "With three candidates, two default functional roles have no counterpart: three leaves change to another strategy or ∅, costing 1.9 F1 points."

> "Eight candidates add 0.3 F1 points, within the reported seed variation, and change one leaf; six candidates are deployed and two occupy no certified region. The default five-candidate library covers all five recurring roles."

> "Under maximum-overlap matching, depth two changes two labels and merges low-coverage regions R3, R4, R5 with different deployment decisions, leaves one of four regions at ∅, and loses 2.1 F1 points despite larger per-leaf samples."

> "Depth four changes three matched labels, yields 16 leaves, loses 0.4 F1 points, and lowers coverage: roughly 125 certification pairs per leaf leave three leaves below the 120-pair threshold despite positive point estimates."

> "Depth three is the largest tested partition reliably supported by this budget."

## Accuracy–cost weight
For a fixed region and workflow:

Gλ(w) = ∆F1 − λ∆C.

> "When expected accuracy is equal and the workflow reduces cost, ∆F1 = 0 and ∆C < 0, every λ > 0 assigns positive expected utility to the cost saving. Deployment requires a positive lower bound on the paired utility gain."

Sensitivity setup from the chunk: frozen Qwen3-8B setting on NQ, HotpotQA, and 2WikiMultiHopQA; five workflows and eight fixed regions, with independent growing, certification, and evaluation records; regional assignments reselected and independently certified as the weight changes. The default row repeats F1, cost, and utility at λ = 0.1.

> "In this comparison, including the cost term at λ = 0.1 reduces normalized cost from 0.666 to 0.589 (11.6%), with F1 increasing from 0.523 to 0.528."

> "Across positive weights, F1 ranges from 0.523 to 0.528 and cost from 0.575 to 0.602. The results show that including efficiency in verification favors lower-cost deployment while preserving similar accuracy across positive weights."

Table 22: **Accuracy–cost sensitivity** (utility uses the weight in each row):

| λ | F1 ↑ | C ↓ | U |
|---|---|---|---|
| 0 | 0.523 | 0.666 | 0.523 |
| 0.05 | 0.526 | 0.602 | 0.496 |
| 0.1 (default) | **0.528** | **0.589** | **0.469** |
| 0.2 | 0.527 | 0.583 | 0.410 |
| 0.4 | 0.523 | 0.575 | 0.293 |

## Additional workflow-structure analysis (C.5.1): component and routing ablations
Setup: NQ, HotpotQA, and 2WikiMultiHopQA with frozen Qwen3-8B unless stated otherwise; all variants receive and are charged for the same probe, five candidates, and verification budget.

Action access and discovery:

- The bare protocol keeps probe context and the full registry but removes the map and workflow assignment, losing 8.0 F1 and 0.099 utility.
- The format-only control retains the bare protocol and eight-operation registry, adds demonstrations of the action-call schema and response fields, and omits workflow-specific instructions, region routing, and action masks; format-only demonstrations recover 1.0 F1, leaving 7.0 F1 and 0.088 utility gaps.
- At the same candidate and verification budgets, a one-shot library reaches 0.489 F1 and 0.420 utility, 3.9 and 4.9 points below Discover; only three candidates survive and cover 61.2% of questions, versus five and 75.7%.
- Point-estimate and simultaneous-LCB routing differ in R1 and R4.

Global verification and conditional deployment:

- Independent global certification retains the fixed single workflow because its global mean utility gain has a positive lower confidence bound.
- Matched control: a single candidate w[⋆] is selected by mean paired utility on the growing fold and frozen before certification; global and region-gated single-workflow controls must use this same exact candidate, including guidance, action mask, and stopping rules; global control compares w[⋆] with the bare protocol on 2,000 independent certification questions, using four matched continuations per arm and the same executor, initial evidence, deployment decoding, and execution budgets; a positive one-sided 95% lower bound on the global mean gain permits deployment on every question, otherwise no intervention everywhere.
- The globally certified strategy scores 0.470 F1, 0.650 normalized cost, and 0.405 balanced utility.
- Relative to this global baseline, region-gated single scores of 0.503 F1 and 0.443 utility correspond to gains of 3.3 F1 points and approximately 0.038 utility while holding workflow content fixed.
- Allowing different regions to select different workflows reaches 0.528 F1 and 0.469 utility, adding 2.5 F1 points and approximately 0.026 utility under regional certification.

Query-side realizability: replacing e0 with a four-dimensional frozen E5 query projection, under the same tree depth, folds, paired data, and simultaneous test, gives 0.491 F1, 0.428 utility, and 70.8% coverage: gaps of 3.7 F1 and 4.1 utility points.

## Guidance and masking with fixed deployment (C.5.2)
Contrast jointly changes guidance and registry: GUIDANCE + MASK versus NO GUIDANCE + NO MASK. All four cells use the Full method's frozen per-question route and admission decision, plus the same executor, context, decoding, and budget; guidance-only and mask-only variants are not re-certified.

- Guidance adds 5.5 F1 points without masking (95% CI [4.24, 6.79]) and 4.7 with masking ([3.40, 6.02]).
- Masking adds 3.3 without guidance ([2.00, 4.62]) and 2.5 with guidance ([1.23, 3.81]).
- Combined gain is 8.0 ([6.72, 9.32]); F1-scale interaction is −0.8 ([−2.64, 1.04]); intervals use 10,000 dataset-stratified paired resamples of 3,000 questions.

Table 23: **Guidance and masking under fixed deployment** (observed macro token-level F1 over NQ, HotpotQA, and 2WikiMultiHopQA; same 75.7% intervention coverage and same per-question assignments):

|  | No Guidance | Guidance |
|---|---|---|
| No Mask | 0.448 | 0.503 |
| Mask | 0.481 | **0.528** |

## Capacity-strengthened query-only controls (C.5.3)
Beyond E5-4D: E5-MLP uses a three-layer nonlinear classifier on the full frozen embedding; QUERY-TO-STATE predicts e(q) for the frozen tree M; QWEN-QUERY predicts M(e) through a small head on frozen Qwen3-8B question representations. All share library, executor, downstream top-3 evidence, budgets, decoding, and test questions; routers receive no retrieved passages or retrieval-derived features; no predictor is fitted on certification or test questions.

Table 24: **Query-only routing comparisons** (differences are Full REMEDY-RAG minus each control, with paired 95% bootstrap intervals):

| Router | F1 ↑ | C ↓ | U | ∆F1 ↑ (95% CI) | ∆U (95% CI) |
|---|---|---|---|---|---|
| Query-only: E5-4D | 0.491 | 0.632 | 0.428 | 0.037 [0.030, 0.045] | 0.041 [0.033, 0.050] |
| Query-only: full E5 + MLP | 0.500 | 0.630 | 0.437 | 0.028 [0.020, 0.035] | 0.032 [0.024, 0.040] |
| Query-only: E5 → e → M | 0.505 | 0.618 | 0.443 | 0.023 [0.016, 0.031] | 0.026 [0.018, 0.033] |
| Query-only: frozen Qwen3-8B | 0.508 | 0.612 | 0.447 | 0.020 [0.013, 0.026] | 0.022 [0.015, 0.030] |
| Full REMEDY-RAG | 0.528 | 0.589 | 0.469 | - | - |

> "With the shared workflow library and verification protocol, evidence-state routing reaches 52.8 F1, compared with 50.0 for the query-only E5-MLP. The paired gain is 2.8 F1 points (95% CI [2.02, 3.51]). Normalized cost decreases from 0.630 to 0.589, a 6.5% reduction, while balanced utility increases from 0.4370 to 0.4695. The paired utility gain is 0.0325 (95% CI [0.0236, 0.0404])."

> "Greater query-only capacity improves F1 from 49.1 for E5-4D to 50.0 for E5-MLP and 50.8 for the frozen Qwen3-8B query controller. The latter still trails evidence-state routing by 2.0 points (95% CI [1.34, 2.62])."

## Joint accuracy and cost decomposition (C.5.4)
Table 25 separates accuracy and cost on the deployment-policy certification fold; ∆acc is paired change in token-level F1 and −λ∆C is the trajectory-cost contribution, summing to G[r]; shares are certification-fold leaf proportions:

| Region | Assigned strategy | Share | ∆acc | −λ∆C | G[r] |
|---|---|---|---|---|---|
| R2 | Contradiction resolution | 7.55% | 0.113 | 0.026 | 0.139 |
| R3 | Query repair | 11.40% | 0.136 | 0.025 | 0.161 |
| R5 | Multi-hop completion | 19.05% | 0.178 | 0.027 | 0.205 |
| R6 | Evidence denoising | 15.35% | 0.146 | 0.030 | 0.176 |
| R7 | Contradiction resolution | 12.70% | 0.165 | 0.026 | 0.191 |
| R8 | Lightweight confirmation | 9.30% | 0.129 | 0.024 | 0.153 |
| Coverage-weighted contribution |  | 75.35% | 0.1133 | 0.0201 | 0.1334 |
| Certification-fold mean among intervened questions |  |  | 0.1770 |  |  |

> "Accuracy gain is positive in every deployed region and contributes 0.1133 of the 0.1334 coverage-weighted advantage (about 85%); none has a positive mean solely from saving cost."

## Frequency-matched counterfactual control (C.5.5, fragment in chunk)
Held-out validation traces estimate each verified region's operation marginals p_val(o|r) and trace-length distribution; at test time a scheduler receives the same probe state and region and samples valid operations from these distributions, preserving regional preferences and expected length while removing learned transition dependencies, evidence-dependent ordering, and adaptive stopping. Executor, retriever, interface, probe, and budget are matched across three fixed execution streams. The chunk truncates mid-sentence at: matching marginals improves mean F1 from 0.4477 to ... (value not present in chunk).
