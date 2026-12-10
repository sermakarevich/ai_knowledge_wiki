[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Direction-Level Analysis of Exploration (Appendix D)
**In one sentence:** Appendix D specifies how high-level reasoning directions are extracted from CoT traces and classified as new directions, continuations, or verifications across relative reasoning depth to measure exploration behaviour for Section 3.1 and LOrE Figure 6.
## Key points
- The analysis has two steps: **(1)** extract underlying high-level directions present in CoT traces and **(2)** classify them as _new directions_, _continuation_, or _verification_.
- For ordinary CoT, 32 TCSBench incorrect (`< 5 / 7 score`) trajectories are sampled and annotated directly, divided into eight equal-token segments with 768 tokens of overlap for continuity between adjacent segments.
- Overlap tokens supply context rather than additional reasoning to be counted, and segments represent relative token depth within a trace, not individual exploration turns.
- For RC and RSA harnesses, trajectories use _T_ = 8 with the full CoT from every model call retained, concatenated in generation order into a single trace, split into 32 equal-length segments, then aggregated every four consecutive segments to obtain the octiles shown in Figure 3.
- Annotation uses GPT-6.1-Sol (`medium`) in two steps — identify substantive high-level directions while deliberately excluding individual calculations or algebraic manipulations, then assign each direction one role.
- For each segment the proportion of reasoning devoted to each role is computed, aggregated within each octile, and averaged across trajectories with equal weight, yielding estimated reasoning allocation as a function of relative reasoning depth.
- For the `LOrE` analysis in Figure 6, direction identification is skipped because the orchestrator's directions are already explicit; each orchestrator direction is annotated directly with the same role definitions.
---
## Purpose
**Covers:** Appendix D, Section 3.1 support (p. 39)

In Section 3.1, the authors examine how exploration behaviour changes with reasoning depth by:

> **(1)** extract the underlying high-level directions present in CoT traces and **(2)** classify them according to whether they introduce _new directions_ (to either the entire problem or a major sub-problem), _continuation_ of previous directions, or _verification_ of previous directions or findings.

The analysis is applied to:

- ordinary CoT rollouts
- CoT reasoning from the RC and RSA harnesses

## Reasoning traces and segmentation
**Covers:** Appendix D — trace collection and segmentation (p. 39)

| Setting | Trajectories | Segmentation | Aggregation target |
|---|---|---|---|
| Normal CoT | 32 TCSBench incorrect (`< 5 / 7 score`) trajectories, annotated directly | Each trace divided into eight equal-token segments with 768 tokens of overlap for continuity between adjacent segments | Aggregate classification results over the 32 trajectories within each segment to obtain results in Figure 2(a) |
| RC and RSA | Harness trajectories with _T_ = 8; full CoT from every model call retained, concatenated in generation order into a single trace | Split into 32 equal-length segments to keep each annotation input manageable for the annotator; each segment annotated independently | Aggregate annotations of every four consecutive segments to obtain the octiles shown in Figure 3 |

Additional rules stated in the chunk:

- The 768-token overlap supplies context rather than additional reasoning to be counted.
- Segments represent relative token depth within a trace, not individual exploration turns.

## Annotation procedure
**Covers:** Appendix D — annotator and role definitions (pp. 39–40)

The annotator is GPT-6.1-Sol (`medium`). The procedure consists of two steps:

1. Given a segment, prompt the annotator to identify high-level, substantive directions, deliberately excluding individual calculations or algebraic manipulations.
2. Prompt the annotator to assign each direction one of three roles:

- _New direction_: verbatim, "introduces a distinct strategy for approaching the overall problem or a substantial subproblem."
- _Continuation_: verbatim, "further develops an existing strategy or approach: pushes the existing argument forward substantially."
- _Verification_: verbatim, "checks a previous claim, derivation, or candidate solution, for example by testing its assumptions, examining edge cases, or seeking counterexamples."

## Aggregation
**Covers:** Appendix D — from segment labels to depth curves (p. 40)

> For each segment, we compute the proportion of reasoning devoted to each role, aggregate these proportions within each octile, and average across trajectories with equal weight.

The resulting figures therefore show estimated reasoning allocation as a function of relative reasoning depth.

## LOrE variant
**Covers:** Appendix D — Figure 6 handling (p. 40)

> For the **`LOrE`** analysis (Figure 6), we skip direction identification, since the orchestrator's directions are already explicit. We instead annotate each orchestrator direction directly, using the same role definitions.
