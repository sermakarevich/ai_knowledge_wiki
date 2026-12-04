[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Measuring the Loop: Stages, Bottleneck, and Repairs
**In one sentence:** The chunk defines the loop's round (proposal vs executed action vs incumbent), defines failure stages S1/S2/S3 and bottleneck stage by intervention, defines repairs/regressions whose difference equals accuracy change, and shows evaluation feedback is unstable with only a minority of failures attributable to memory.
## Key points
- The executor A applies a proposal to a parent version R_applied to return revision R′, and the action — the difference between R_applied and R′ — can differ from the proposal due to guards, no-ops, and execution deviations.
- An acceptance decision selects the version the next round builds on (the incumbent), while the version the diagnoser reads (R_seen) need not be the parent; ARC records both choices, editing only configuration under closed and also extraction and answer prompts under open, reading root under r0 and incumbent under inc.
- Every loop evaluates each version once and accepts a revision on net score change, so diagnosis and acceptance rarely see whether an outcome holds across evaluations or which questions were repaired versus broken.
- Attributable failures are defined by intervention: replay-correct (correct on replay), gold-unresolved (still wrong with gold evidence), otherwise S1 if no memory was extracted or extracted memories do not answer, S3 if retrieved-context memories already answer, S2 if only injecting all memories answers; the bottleneck stage is s*(R) = arg max over S1,S2,S3 of failures at that stage.
- On the same N questions, accuracy change equals (|F| − |B|)/N where F = repairs and B = regressions, so the net-change acceptance signal shows only the difference; re-evaluations of unchanged versions give the noise reference.
- Re-evaluating a fixed version flips about 3% of outcomes in F1-selected loops and about a tenth in judge-selected loops, with 50–96% of accepted steps changing score by less than 2σ of re-evaluation variation.
- Only a minority of MemPro root failures are attributable to memory: 34% (40/117) on LoCoMo, 26% (35/136) on Mem-Gallery, and 40% (10/25) on LongMemEval, with 31%/21% replay-correct and 34%/38% gold-unresolved on LoCoMo/Mem-Gallery.
---
## Round structure: proposal, action, incumbent
**Covers:** Section 2 round definitions through ARC labels

The executor A applies the proposal to a parent version R_applied and returns the revision R′. Verbatim:

> "The executor A applies the proposal to a parent version Rapplied and returns the revision R′. The action, the difference between Rapplied and R′, is the edit that the loop actually executes. Guards, no-ops, and execution deviations can make it differ from the proposal."

> "An acceptance decision then selects the version that the next round builds on, which we call the incumbent. Note that the version the diagnoser reads, Rseen, need not be the parent."

ARC details from the chunk:

- "Under closed, ARC edits only the configuration, and under open it also edits the extraction and answer prompts."
- "Its diagnoser reads the root under r0 and the incumbent under inc."
- "E can record every outcome yq, every loop evaluates each version once and accepts a revision on its net change in score."
- "The diagnosis and the acceptance decision therefore rarely see whether an outcome yq holds across evaluations, or which questions an edit has repaired and which it has broken."

## Failure stages S1/S2/S3 and bottleneck stage (Eq. 2)
**Covers:** Section 2 "Failure stages"

Stages are defined by intervention rather than the system's own account:

> "To judge whether a claim, a proposal, or an action targets the right stage, we need a reference that does not come from the diagnosis itself. We therefore define stages by intervention rather than by the system's own account"

Procedure: "Each failure is first replayed on the same version and then answered from its annotated gold evidence."

- "A failure that turns correct on replay is replay-correct, and one that stays wrong even with the gold evidence is gold-unresolved."
- "If no memory was extracted from the evidence, or the extracted memories do not answer the question, the failure belongs to memory extraction (S1)."
- "If the memories already in the retrieved context answer it, it belongs to answer generation (S3), and if only injecting all of them does, to memory retrieval (S2)."
- "We call these failures attributable and define the bottleneck stage of a version as the stage with the most attributable failures"

Equation (2) verbatim:

> "s∗ (R) = arg max {q : yq (R) = 0, stage(q) = s} , (2)"

Provenance note:

> "Separating S1 from S2 requires provenance, the turns each memory was extracted from. As shown in Appendix E.1, recording it causes no measurable loss in accuracy."

## Repairs and regressions (Eq. 3)
**Covers:** Section 2 "Repairs and regressions"

> "To measure it, we pair each revision R′ with the parent it actually modifies, R = Rapplied, and count its repairs and regressions"

Equation (3) verbatim:

> "F = {q : yq (R) = 0, yq (R′) = 1}, B = {q : yq (R) = 1, yq (R′) = 0}. (3)"

- "On the same N questions, the change in accuracy is then exactly (|F| − |B|)/N."
- "The net change on which the loop accepts a revision thus shows only the difference between the two counts."
- "Re-evaluations of unchanged versions give the noise reference for both counts (Appendix B.5)."

## Failure Mode I: evaluation gives unstable feedback
**Covers:** Section 3 opening through Table 1 and rerun analysis

Opening claim:

> "Every later decision of the loop builds on the evaluation E. From each evaluation, the loop takes two signals, the failed questions that say what to repair and the score that says which version to keep"

Stability requirement:

> "Evaluation must therefore be stable and attributable. Evaluated again, a version should fail on the same questions with the same score, and each failure should expose a defect of the memory system whose cause can be located."

Table 1 as given in the chunk (LoCoMo; LongMemEval version is in Appendix Table 10):

Table 1: Variation of the feedback under repetition on LoCoMo. (a) The version each loop selected, evaluated three more times. (b) The whole loop, rerun four times from the same root. Scores are the loops' own, mixed F1 for EvolveMem and ARC in points (pts) and judge accuracy for MemPro and GEPA in pp.

| System | Selection metric | (a) Flip rate (%) | (a) 2σ of score | (a) Steps within 2σ k/n | (a) Steps within 2σ (%) | (b) Rounds | (b) Dev. gain Mean | (b) Dev. gain SD | (b) Held-out gain Mean | (b) Held-out gain SD |
|---|---|---|---|---|---|---|---|---|---|---|
| EvolveMem | F1 | 2.7 | 1.4 | 7/14 | 50 | 7 | +8.2 | 1.0 | +9.5 | 0.9 |
| ARC closed/r0 | F1 | 2.7 | 2.7 | 21/31 | 68 | 10 | +10.8 | 0.8 | +10.5 | 0.7 |
| ARC closed/inc | F1 | 3.2 | 1.6 | 15/27 | 56 | 10 | +11.3 | 0.5 | +10.9 | 0.8 |
| ARC open/r0 | F1 | 2.7 | 1.5 | 9/17 | 53 | 10 | +6.2 | 0.6 | +0.9 | 1.9 |
| ARC open/inc | F1 | 2.4 | 1.6 | 9/16 | 56 | 10 | +6.6 | 1.6 | +7.2 | 4.9 |
| MemPro | Judge | 8.7 | 4.7 | 22/23 | 96 | 10 | +16.2 | 0.5 | +3.8 | 2.0 |
| GEPA | Judge | 10.8 | 5.3 | 15/17 | 88 | 29 | +5.7 | 1.4 | +0.2 | 1.0 |

Reruns change the failure set and gain size:

- "Measured by the flip rate, the share of questions whose outcome yq changes between two evaluations, about 3% of outcomes flip in the F1-selected loops, and about a tenth in the judge-selected ones."
- "Most of this variation comes from regenerating answers rather than from the judge. On MemPro's root, rejudging fixed answers flips 0.4% of outcomes, whereas regenerating from fixed memory flips 7.5% and rebuilding memory first flips 7.8% (Appendix E.5, Table 22)."
- "Re-evaluating MemPro's roots, for instance, turns a third of their failures correct, while the net score moves by under 4 pp."
- "Compared against twice the standard deviation (2σ) of score differences between evaluations, 50–96% of the accepted steps change the score by less than 2σ of this variation."
- "Such gains need not be spurious, but a loop that evaluates each revision once cannot tell them from a re-evaluation of its parent (Shawn, 2026)."
- "To test whether this single-step noise averages out across rounds, we run each loop four times from the same root and report, on the development and on the held-out questions, the gain of its best version over the root."
- "As shown in Table 1b, reruns reproduce the direction of the gain but not its size."
- "Every F1-selected loop gains in every run, yet the spread of the selected versions across runs is several times that of the root."
- "The two open ARC variants also end some runs on a version identical to their root."
- "Among the judge-selected loops, MemPro's development gain is stable across runs, whereas its held-out gain varies with an SD of 2.0 pp, and GEPA's held-out gain changes sign."
- "Moreover, the four runs in Table 1b share one extracted memory, whereas rebuilding EvolveMem's memory with unchanged code alone flips 17% of outcomes, five times the flips of answering twice from the same memory (Appendix E.1)."
- "Even the spreads in Table 1b still understate the variation of a full rerun."
- "Because a single run of a loop is only one draw (cf. Bouthillier et al., 2021), Section 6 compares each intervention across multiple runs."

## Only a subset of failures can be attributed
**Covers:** Section 3 "Only a subset of observed failures can be attributed" (cut off at Mem-Gallery adversarial rate)

- "Only failures that recover with gold evidence can be traced to memory extraction, memory retrieval, or answer generation."
- Attributable root failures are a minority: "accounting for 34% (40/117) on LoCoMo, 26% (35/136) on Mem-Gallery, and 40% (10/25) on LongMemEval (Appendix B.4)."
- "On LoCoMo, another 31% turn correct on replay alone and 34% stay wrong even with gold evidence."
- "On Mem-Gallery, 21% turn correct on replay, 38% stay wrong with gold evidence, and 15% are adversarial questions without gold evidence" — sentence truncated in chunk.
