[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Retrieval Diagnostics and Memory Use (RQ4)
**In one sentence:** Retrieval volume alone does not indicate effective memory use — conditional on successful retrieval, Mem0 has the highest answer overlap and marked usage, Hindsight is intermediate, and Acontext retrieves the most but uses the least.
## Key points
- Non-contradiction is near ceiling for all systems (Mem0 0.998, Hindsight ~1.000, Acontext 1.000), so the heuristic rarely detects conflict and does not prove records are correct or relevant.
- Conditional on successful retrieval, Mem0 has the highest answer overlap (0.111) and marked usage (0.842), plus the highest mean progress among memory systems (0.316), but absolute overlap remains low.
- All six task-level contrasts for answer overlap and marked usage are significant after Holm correction (n=40 tasks each), with ordering Mem0 > Hindsight > Acontext.
- Acontext retrieves the most records per run (14.675) versus Hindsight (14.536) and Mem0 (11.408), yet has the lowest answer overlap (0.039) and marked usage (0.148).
- Failure labels differ by system: Mem0 has 283 cross-step inconsistency, 45 model-reasoning error, 27 failed retrieval, 5 no-label; Hindsight has 318 cross-step inconsistency, 38 reasoning errors, 1 incorrect-use, 3 no-label; Acontext has 327 incorrect-use, 30 cross-step inconsistency, 3 reasoning-error labels.
- Progress associations are modest and not causal: Mem0 progress with answer overlap (r=0.345, Holm p<0.001) and retrieved count (r=0.237, Holm p<0.001); Acontext progress with marked usage (r=0.232, Holm p<0.001) and retrieved count (r=0.162, Holm p=0.030).
- Mem0 diagnostic means use only 333 runs with successful retrieval (27 failed-retrieval runs excluded from diagnostics but included in counts and progress), so its advantage is conditional on successful retrieval.
---
## RQ4 setup: diagnostics are operational proxies
RQ4 characterizes observable retrieval and application behavior using automatically derived diagnostics, including only memory-enabled systems because the stateless baseline neither writes nor retrieves external memory. Table 4 reports retrieval volume, answer overlap, non-contradiction, marked usage, failure labels, and task progress; Table 5 reports task-level paired differences.

> "These diagnostics are operational proxies rather than independently validated measures of memory quality."

**Covers:** Section 4.4 intro (RQ4 setup)

## Table 4: retrieval volume, overlap, usage, failures, progress

| Memory system | Diagnostic runs | Retrieved per run | Written per run | Answer overlap | Non-contradiction | Marked usage | Failed retrieval | Incorrect-use label | Mean progress |
|---|---|---|---|---|---|---|---|---|---|
| Mem0 | 333 | 11.408 (4.319) | 6.000 (0.000) | 0.111 (0.036) | 0.998 (0.017) | 0.842 (0.138) | 27 | 0 | 0.316 |
| Hindsight | 360 | 14.536 (1.184) | 6.000 (0.000) | 0.098 (0.031) | 1.000 (0.006) | 0.712 (0.151) | 0 | 1 | 0.311 |
| Acontext | 360 | 14.675 (2.470) | 6.000 (0.000) | 0.039 (0.014) | 1.000 (0.000) | 0.148 (0.138) | 0 | 327 | 0.261 |

> "Note. Values in parentheses are run-level standard deviations. Counts and mean progress use all 360 runs per system. Mem0 diagnostic means use the 333 runs with successful retrieval because its 27 failed-retrieval runs have undefined diagnostic values. The incorrect-use count reports assignments of the harness-derived incorrect_use_of_retrieved_memory label, not independently verified errors. Written-memory count is fixed at six per run by design."

**Covers:** Table 4 and table note

## Contradictions are rare and non-discriminating
Mean non-contradiction is 0.998 for Mem0 and approximately 1.000 for Hindsight and Acontext, so the implemented heuristic rarely detects conflict with the task fact ledger.

> "These values do not establish that the retrieved records are correct, relevant, or optimal."

**Covers:** Section 4.4, detected-contradictions paragraph

## Mem0 leads overlap and marked usage, but overlap stays low
Among runs with defined diagnostics, Mem0 obtains the highest answer overlap (0.111) and marked usage (0.842), together with the highest mean progress_score among memory-enabled systems (0.316), though absolute answer overlap nevertheless remains low. Mem0's diagnostic means exclude 27 failed-retrieval runs while retrieval count and progress include all 360 runs, so its diagnostic advantage is conditional on successful retrieval.

**Covers:** Section 4.4, Mem0-overlap paragraph

## Table 5: task-level paired differences separate the systems

| Metric | Contrast | n | Mean diff. | Holm p | dz |
|---|---|---|---|---|---|
| Marked usage | Mem0 vs Hindsight | 40 | 0.123 | < 0.001 | 1.55 |
| Marked usage | Mem0 vs Acontext | 40 | 0.682 | < 0.001 | 8.14 |
| Marked usage | Hindsight vs Acontext | 40 | 0.564 | < 0.001 | 7.81 |
| Answer overlap | Mem0 vs Hindsight | 40 | 0.015 | < 0.001 | 1.07 |
| Answer overlap | Mem0 vs Acontext | 40 | 0.072 | < 0.001 | 5.46 |
| Answer overlap | Hindsight vs Acontext | 40 | 0.059 | < 0.001 | 5.53 |

> "Note. For each contrast, differences are first computed within available matched LLM–task–execution cells and then averaged within each task, producing 40 task-level differences. Mean difference is the first system minus the second. Two-sided paired t-tests are Holm-corrected across the six contrasts. Effect sizes are paired-difference dz values computed from the task-level differences."

All six contrasts remain significant after Holm correction: Mem0 exceeds Hindsight and Acontext on both diagnostics, while Hindsight exceeds Acontext. Excluding the fallback-affected Hindsight and GPT-5.5 condition changes Hindsight's mean answer overlap from 0.098 to 0.089 and marked usage from 0.712 to 0.751, but does not change this ordering.

**Covers:** Table 5, note, and ordering paragraph

## Volume vs use: different bottlenecks
Acontext retrieves slightly more records per run than Hindsight and substantially more than Mem0, but has the lowest answer overlap (0.039) and marked usage (0.148). Failure-label counts reflect the harness's ordered classification logic rather than independent manual verification: Mem0 is primarily cross-step inconsistency (283), then model-reasoning error (45), failed retrieval (27), no failure label (5); Hindsight has 318 cross-step inconsistency, 38 model-reasoning errors, one incorrect-use label, three runs without a failure label; Acontext has 327 incorrect-use labels, 30 cross-step inconsistency, three model-reasoning-error labels.

**Covers:** Section 4.4, retrieval-volume and failure-labels paragraph

## Diagnostics-progress associations
Using complete-case task-demeaned observations, inference adjusted for the 40 task effects, and Holm correction across 11 estimable correlations: Mem0 progress is associated with answer overlap (r = 0.345, Holm p < 0.001) and retrieved-record count (r = 0.237, Holm p < 0.001); Acontext progress is associated with marked usage (r = 0.232, Holm p < 0.001) and retrieved-record count (r = 0.162, Holm p = 0.030); the Hindsight marked-usage association does not remain significant (r = 0.139, Holm p = 0.089).

> "These modest associations do not establish that the diagnostics caused the observed progress differences."

**Covers:** Section 4.4, diagnostics-progress paragraph

## Answer to RQ4 (verbatim)
> "Answer to RQ4: Retrieval volume alone does not indicate effective memory application. Conditional on successful retrieval, Mem0 achieves the highest measured answer overlap and marked usage, while Hindsight shows intermediate values. Acontext retrieves slightly more records than Hindsight but has substantially lower answer overlap and marked usage. Non-contradiction remains near the ceiling for all three systems and provides little discrimination. Overall, retrieval reliability, answer overlap, and marked usage capture distinct aspects of memory behavior, none of which alone explains task progress."

**Covers:** RQ4 answer box
