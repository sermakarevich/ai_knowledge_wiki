> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Subtask Position Effects (RQ2)
**In one sentence:** Memory-associated gains are position-specific — Mem0 and Hindsight gain reliably only at subtasks 1 and 3, Acontext gains nowhere, and rising retrieval volume alone does not explain when memory helps.
## Key points
- Mem0 vs stateless (n=120 per position): subtask 1 gap +0.100 (SD 0.325, t=3.37, p=0.001, Holm p=0.016, dz=0.31), subtask 3 gap +0.100 (SD 0.354, t=3.11, p=0.002, Holm p=0.033, dz=0.28), subtask 5 gap +0.098 (SD 0.319, t=3.36, p=0.001, Holm p=0.016, dz=0.31); subtasks 0, 2, 4 are not significant after Holm correction.
- Hindsight vs stateless (n=120 per position): subtask 1 gap +0.137 (SD 0.392, t=3.82, p<0.001, Holm p=0.004, dz=0.35), subtask 3 gap +0.138 (SD 0.359, t=4.19, p<0.001, Holm p<0.001, dz=0.38); subtasks 0, 2, 4, 5 are not significant after correction.
- Acontext vs stateless (n=120 per position) shows no reliable position-specific gain: largest gap is subtask 3 (+0.061, SD 0.303, t=2.21, p=0.029, Holm p=0.378, dz=0.20); all Holm p-values are 0.378–1.000.
- Retrieval volume grows across positions for Mem0 (0 records at subtask 0, mean 1.214 at subtask 1, 2.775 by subtask 5) and Hindsight (mean 2.636 at subtask 1, reaching the 3-record limit from subtask 3 onward), reflecting accumulation of within-task memory records.
- More retrieval does not mean higher performance: Hindsight retrieves 3 records at subtasks 3, 4 and 5 but only subtask 3 is significant among them; Mem0 retrieves progressively more yet subtasks 2 and 4 are not significant.
- Hindsight subtask-1 and subtask-3 gains do not remain significant after excluding the fallback-affected Hindsight + GPT-5.5 condition, and the Mem0 subtask-5 result is described as borderline (Holm p=0.056).
- Acontext retrieves 2 server-supplied records at subtask 0 before the harness writes any benchmark interaction, then stays flat (2.514 at subtask 1 to 2.544 at subtask 5) with sustained retrieval but no Holm-significant difference.
---
## Position-level paired contrasts (Table 2)
**Covers:** RQ2 position-level gaps, Table 2 contrasts, retrieval growth

Δ score is the paired difference between a memory-enabled condition and stateless within the same LLM, task, and subtask position. The three pooled scores are averaged within each cell, producing 120 matched LLM–task observations per position. Execution-specific trajectories cannot be reconstructed because the event logs do not preserve execution identifiers. Holm correction is applied jointly across the 18 contrasts. Subtasks are indexed from 0 to 5.

| Contrast | Subtask | n | Mean gap (Δ score) | SD of gap | t-statistic | p-value | Holm p-value | Effect size (dz) |
|---|---|---|---|---|---|---|---|---|
| Mem0 vs stateless | 0 | 120 | +0.018 | 0.233 | 0.84 | 0.404 | 1.000 | 0.08 |
| Mem0 vs stateless | 1 | 120 | +0.100 | 0.325 | 3.37 | 0.001 | 0.016 | 0.31 |
| Mem0 vs stateless | 2 | 120 | +0.047 | 0.364 | 1.41 | 0.161 | 1.000 | 0.13 |
| Mem0 vs stateless | 3 | 120 | +0.100 | 0.354 | 3.11 | 0.002 | 0.033 | 0.28 |
| Mem0 vs stateless | 4 | 120 | +0.056 | 0.335 | 1.82 | 0.071 | 0.778 | 0.17 |
| Mem0 vs stateless | 5 | 120 | +0.098 | 0.319 | 3.36 | 0.001 | 0.016 | 0.31 |
| Hindsight vs stateless | 0 | 120 | +0.025 | 0.198 | 1.40 | 0.164 | 1.000 | 0.13 |
| Hindsight vs stateless | 1 | 120 | +0.137 | 0.392 | 3.82 | < 0.001 | 0.004 | 0.35 |
| Hindsight vs stateless | 2 | 120 | +0.026 | 0.272 | 1.05 | 0.294 | 1.000 | 0.10 |
| Hindsight vs stateless | 3 | 120 | +0.138 | 0.359 | 4.19 | < 0.001 | < 0.001 | 0.38 |
| Hindsight vs stateless | 4 | 120 | +0.011 | 0.252 | 0.47 | 0.639 | 1.000 | 0.04 |
| Hindsight vs stateless | 5 | 120 | +0.027 | 0.341 | 0.86 | 0.393 | 1.000 | 0.08 |
| Acontext vs stateless | 0 | 120 | -0.033 | 0.288 | -1.24 | 0.219 | 1.000 | -0.11 |
| Acontext vs stateless | 1 | 120 | +0.046 | 0.271 | 1.87 | 0.063 | 0.762 | 0.17 |
| Acontext vs stateless | 2 | 120 | +0.005 | 0.236 | 0.23 | 0.817 | 1.000 | 0.02 |
| Acontext vs stateless | 3 | 120 | +0.061 | 0.303 | 2.21 | 0.029 | 0.378 | 0.20 |
| Acontext vs stateless | 4 | 120 | -0.001 | 0.290 | -0.03 | 0.975 | 1.000 | 0.00 |
| Acontext vs stateless | 5 | 120 | -0.010 | 0.231 | -0.49 | 0.627 | 1.000 | -0.04 |

Bold values remain significant after correction (per source note). The chunk also notes subtask-3 gains for both systems, while the Mem0 subtask-5 result becomes borderline (Holm p = 0.056).

## Retrieval volume across subtasks
**Covers:** RQ2 position-level gaps, Table 2 contrasts, retrieval growth

- Mem0 retrieves no records at subtask 0, an average of 1.214 at subtask 1, and 2.775 by subtask 5.
- Hindsight retrieves an average of 2.636 records at subtask 1 and reaches the limit of three records from subtask 3 onward.
- These patterns reflect the accumulation of within-task memory records.
- More retrieval does not consistently correspond to higher performance: Hindsight retrieves three records at subtasks 3, 4, and 5, but only its subtask-3 difference is significant among these positions.
- Mem0 also retrieves progressively more records, yet its differences are not significant at subtasks 2 and 4.
- The Hindsight gains at subtasks 1 and 3 also do not remain significant after excluding the fallback-affected Hindsight and GPT-5.5 condition.
- Acontext shows no reliable position-specific gain: Acontext retrieves two server-supplied records at subtask 0, before the harness writes any benchmark interaction. Its retrieval count subsequently remains stable, increasing from 2.514 at subtask 1 to 2.544 at subtask 5. Despite this sustained retrieval activity, none of its performance differences remains significant after Holm correction.

## Answer to RQ2 (verbatim)
**Covers:** RQ2 position-level gaps, Table 2 contrasts, retrieval growth

> Answer to RQ2: Memory-associated performance differences are position-specific. Mem0 achieves reliable gains at subtasks 1 and 3, with weaker evidence at subtask 5. Hindsight achieves gains at subtasks 1 and 3, although these results are sensitive to the fallback-affected GPT-5.5 condition. Acontext shows no reliable position-specific gain. Retrieval increases across later subtasks, but retrieval volume alone does not explain when memory improves performance.

## Overlapping fragment in chunk: LLM-specific memory effects (RQ3 start, Table 3 / Fig. 4)
**Covers:** RQ2 position-level gaps, Table 2 contrasts, retrieval growth (chunk also contains the start of RQ3; reproduced here without adding outside facts)

- Fig. 4 reports LLM-specific memory gains over stateless (difference in mean progress_score within the same LLM): GPT-5.5 Mem0 +0.165 / Hindsight +0.125; Claude Opus 4.8 Mem0 +0.072 / Hindsight +0.069 / Acontext +0.039; Gemini 3.5 Flash Hindsight +0.026 / Acontext +0.004 / Mem0 -0.001 (values as labelled in the chunk's figure text).
- Table 3 (LLM-specific effects): GPT-5.5 overall mean 0.257 (SD 0.243), success rate 1.3%, stateless mean 0.178, Mem0 0.343 / gain +0.165 (Holm p < 0.001), Hindsight 0.303 / gain +0.125 (Holm p 0.003), Acontext 0.204 / gain +0.026 (Holm p 0.363).
- Claude Opus 4.8 overall mean 0.351 (SD 0.219), success rate 0.4%, stateless 0.306, Mem0 0.378 / gain +0.072 (Holm p 0.033), Hindsight 0.375 / gain +0.069 (Holm p 0.04996, borderline, unrounded adjusted p 0.04996), Acontext 0.344 / gain +0.039 (Holm p 0.363).
- Gemini 3.5 Flash overall mean 0.236 (SD 0.182), success rate 0.0%, stateless 0.229, Mem0 0.228 / gain -0.001 (Holm p 1.000), Hindsight 0.256 / gain +0.026 (Holm p 0.802), Acontext 0.233 / gain +0.004 (Holm p 1.000).
- Table 3 note: overall means, SDs, success rates over 480 runs per LLM; memory-system-specific means over 120 runs per memory-system–LLM combination; gain is mean progress_score difference from stateless within same LLM; inference averages three repeated executions within each task (40 paired task-level observations per comparison); Holm correction jointly across nine comparisons.
- Overall progress differs across LLMs: Claude Opus 4.8 highest (0.351), then GPT-5.5 (0.257), then Gemini 3.5 Flash (0.236); task-blocked repeated-measures analysis: F(2,78)=13.71, p_GG < 0.001, partial ηp² = 0.260.
- GPT-5.5: Mem0 0.178 → 0.343 (gain +0.165, Holm p < 0.001, dz = 0.766); Hindsight → 0.303 (gain +0.125, Holm p = 0.003, dz = 0.620); Acontext gain +0.026 not significant. All Hindsight + GPT-5.5 observations invoked the adapter's local fallback at least once, so the Hindsight result is evidence about the evaluated configuration rather than an isolated effect of its native implementation.
- Claude Opus 4.8: stateless baseline 0.306; Mem0 → 0.378 (gain +0.072, Holm p = 0.033, dz = 0.473); Hindsight → 0.375 (gain +0.069, Holm p = 0.04996, dz = 0.440).
