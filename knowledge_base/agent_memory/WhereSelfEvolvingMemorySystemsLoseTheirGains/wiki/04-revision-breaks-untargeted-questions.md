> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Revisions Break Questions They Do Not Target (Failure Mode II)
**In one sentence:** Even when memory-system edits target the correct failure stage and repair more failures, they break previously correct questions at the same rate because every edit changes components shared by all questions, so net gains erode as the pool of bottleneck failures shrinks.
## Key points
- An edit is called aligned when it targets the bottleneck stage s* from Equation 2, evaluated on Rseen for the claim/proposal and on Rapplied for the executed action; otherwise it is misaligned.
- In EvolveMem, 56 of 67 proposals miss the bottleneck stage, and 18 of its 34 scored diagnoses give a retrieval explanation but propose an answer-stage change.
- ARC closed/r0 reads the root by design yet edits an evolved incumbent in 47 of 57 rounds, and in 28 of these rounds this stale reading is where the diagnosis first goes wrong.
- Aligned edits repair 34–41% of their parents' failures versus 8–20% for misaligned ones, and all 26 edits whose repairs and net change both exceed their own binomial 2σ band (Gain in Table 2) are aligned.
- Read against the loops' own noise floor, 17 of 28 aligned edits in EvolveMem and ARC closed/r0 (24 of 38 across all three loops) raise the score, versus 1 of 42 misaligned ones (1 of 46 overall).
- Aligned and misaligned edits both break 4–6% of previously correct questions in EvolveMem and ARC closed/r0, and 14 of 46 misaligned edits repair beyond noise yet have those repairs offset by regressions (Offset).
- Overall, 427 of 499 regressions fall on changed contexts, and ARC open/inc's two answer-prompt edits leave every context intact yet lose 12.5% of correct questions.
- At the common root S2 holds three quarters of attributable failures, but by each conversation's final version S2 failures fall by half or more in EvolveMem and ARC closed/r0 and by a third in ARC open/inc, while S1 and S3 failures barely change, so the repair term shrinks while regressions stay.
---
## Noisy scores carry into the revision step
**Covers:** end of Section 3 into Section 4 opening

The loop acts on noisy single-pass scores and a failure list that mixes replay-correct and gold-unresolved failures with attributable ones. Whether a gold-unresolved failure counts as wrong depends on the answer model, the prompt, and the judge — for example, rejudging fixed MemPro answers with a second judge moves the held-out gain of a selected version from +2.74 to −0.15 pp. The next two sections separate attributable failures: they read repairs and regressions against the flips of an unchanged system and compute s* from attributable failures only.

Section 4 asks two questions about the revision step, taking the feedback of Section 3 as given: whether the loop's diagnosis and executed edit actually target the primary failure stage, and whether targeting that stage prevents edits from breaking previously correct questions. It examines all executed revisions, accepted or rejected, in EvolveMem, ARC closed/r0, and ARC open/inc, which span fixed-root, last-revision, and incumbent reading as well as configuration-only and prompt-plus-configuration edits.

## Proposals often miss the bottleneck
**Covers:** Section 4, diagnosis–edit–reference agreement

The diagnosis, the edit, and the stage reference rarely agree, reflecting three recurring gaps in the loop:

1. The diagnoser lacks the provenance defining the stages.
2. Proposals drift from the diagnosis, and rejected recipes recur without an attempt history.
3. The diagnoser often inspects a version other than the parent being edited.

Exact numbers from the chunk:

| Loop | Finding |
|------|---------|
| EvolveMem | 56 of 67 proposals miss the bottleneck stage; 18 of 34 scored diagnoses give a retrieval explanation but propose an answer-stage change |
| ARC closed/r0 | reads the root by design, yet edits an evolved incumbent in 47 of 57 rounds; in 28 of these rounds this stale reading is where the diagnosis first goes wrong |

> "Many revisions are therefore misdirected before execution even begins."

## Aligned edits repair more, but regressions remain
**Covers:** Section 4, Table 2 / Figure 3a repair vs regression results

When each edit is paired with the parent it modified (Equation 3), alignment raises repairs without reliably reducing regressions:

| Metric | Aligned | Misaligned |
|--------|---------|------------|
| Repair rate (share of parent failures fixed) | 34–41% | 8–20% |
| Edits whose repairs and net change both exceed their own binomial 2σ band | all 26 Gain edits | none |
| Edits raising the score vs own noise floor (EvolveMem + ARC closed/r0) | 17 of 28 | 1 of 42 |
| Edits raising the score vs own noise floor (all three loops) | 24 of 38 | 1 of 46 |
| Regression rate in EvolveMem and ARC closed/r0 (share of parent-correct broken) | 4–6% | 4–6% |

Additional detail: 14 of the 46 misaligned edits repair beyond noise yet have those repairs offset by regressions (Offset). The two groups in Figure 3a separate mainly in repairs.

> "Targeting the bottleneck thus raises the chance of a gain while leaving its price, the broken questions, largely unchanged."

Figure 3 reading given in the chunk: (a) questions repaired and regressed per edit (% of evaluated) against the parent version, with the dashed line at zero net change and the grey band at unchanged-system flips; (b) regression rate among the parent's correct questions, split by whether the edit changes their retrieved context, with the share changed as labels and the dashed line at an unchanged system evaluated twice; (c) attributable failures of the root (R) and final versions (F), summed over ten conversations, with the S2 share ϕ as labels. ARC open/inc's unchanged-context regressions come from two answer-prompt edits.

## Shared components extend edits beyond their targets
**Covers:** Section 4, Figure 3b–3c and Equation 4

Every edit changes a component that all questions share — a retrieval knob, an extraction template, an answer prompt, or pipeline code — so after the edit most of the parent's correct questions receive a different retrieved context. These questions are lost at several times the rate of questions whose context did not change, which break about as often as under re-evaluation alone.

| Finding | Number |
|---------|--------|
| Regressions falling on changed contexts | 427 of 499 |
| Correct questions lost by ARC open/inc's two answer-prompt edits (contexts intact) | 12.5% |

Observed accuracy change of an edit (Equation 4), assuming repairs concentrate in the targeted pool:

```text
∆Acc_obs ≈ (1 − p)ϕr − ph + (ε+ − ε−)
             repairs    regressions  no-edit flips
```

where p is the parent's accuracy, ϕ the targeted share of its failures, r the repair rate within that share, h the regression rate among correct questions, and ε+, ε− the wrong-to-right and right-to-wrong flip rates of an unchanged version. Alignment raises ϕr, whereas h comes mainly from editing shared components and is not reliably reduced by alignment.

The repair pool shrinks over the loop: at the common root, S2 holds three quarters of the attributable failures, but by each conversation's final version S2 failures fall by half or more in EvolveMem and ARC closed/r0 and by a third in ARC open/inc, whereas S1 and S3 failures barely change (Figure 3c). The repair term thus shrinks with its pool while the regression term stays, requiring the loop to verify and curb regressions alongside repairs at the question level.

## Stage information reaches the retrieval upgrade earlier
**Covers:** Section 4, stage-guided proposer comparison (truncated in chunk)

Since loops often miss the bottleneck stage, the chunk tests whether giving the proposer accurate stage labels alone overcomes the plateau: it fixes EvolveMem's round 0, guard, acceptance rule, and menu of 12 recipes, and compares the upstream LLM proposer with two others — random orders of the menu and a proposer that probes the incumbent each round and takes the next menu item for its bottleneck stage. After seven rounds, the stage-guided proposer ends about 4 pts above — the chunk text cuts off at this point, so no further numbers are recorded here.
