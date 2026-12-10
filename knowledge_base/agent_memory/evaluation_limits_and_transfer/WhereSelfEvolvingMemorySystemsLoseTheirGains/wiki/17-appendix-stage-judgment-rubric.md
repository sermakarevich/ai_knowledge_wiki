[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# ARC Diagnosis Funnels, Gold-Evidence Probe and Judge Sensitivity
**In one sentence:** ARC rounds mostly fail at the wrong stage (L1/L2) so only 10–11 rounds reach a gain, most loop failures are not fixed by gold memory alone, and small held-out gains depend on the judge and selection metric rather than only on the memory.
## Key points
- In closed/r0, 55 of 57 rounds are scorable and 52 pass L1 because the agent claims retrieval in 54 rounds and retrieval is the bottleneck of the root in all ten conversations.
- In closed/r0, 28 of the remaining rounds first fail at L2 (stale reference), 10 fail at L3 as blocked or empty edits, 0 fail at L4, 4 fail at L5 within noise, leaving 10 rounds with a gain.
- In closed/inc, 24 of 48 scorable rounds first fail at L1: the agent claims retrieval in 44 and answer generation in 10 (never extraction), while the read version's bottleneck is extraction in 12 and answer generation in 10 of those 24.
- Reading the incumbent moves failures from L2 to L1 but barely raises gains (10 rounds in closed/r0 vs 11 in closed/inc); the summary removes the stale reference but does not carry provenance to recognize extraction or answer-generation bottlenecks.
- Counts are ordered first-failures, not causal decomposition: an earlier failure can mask a later one; applied to EvolveMem with proposal in place of claim, 56 of 67 rounds sit at L1 and none at L2 though Rseen differs from Rapplied in 39 rounds.
- On LoCoMo, 117 root failures split into 36 replay-correct, 40 gold-recovered and 40 gold-unresolved; of the 40 gold-unresolved, at least one of four answer models answers 27 correctly and 13 stay wrong under all four, 6 of them open-domain.
- Fixed-answer rejudging over 11,405 zero-F1 pairs shows Qwen and GPT judges agree on 95.5%, but GPT-4o-mini rejudging lowers every selected version's gain and flips seed 2029's gain sign; F1-selection gives +5.70 F1 but only +0.29 pp judge accuracy, vs judge-selection +3.17 F1 and +5.56 pp.
- Re-evaluation flips come mostly from answer generation, not the judge: rejudging fixed answers flips 0.43% dev / 0.31% held-out, vs 7.47% generating from stored memory and 7.79% rebuilding memory; judge changes verdict on 9.83% of 21,098 pairs (9.67% with changed text, 0.16% identical text).
---
## Figure 4: diagnosis funnels of ARC closed/r0 and closed/inc
**Covers:** Figure 4 caption and funnel rows L1–L5

> "Figure 4: Diagnosis funnels of ARC closed/r0 and closed/inc, with the claim as the stage of each diagnosis. Widths and internal counts show the rounds remaining after each check on a shared count scale, and the numbers at right show the rounds that first fail that check. Unscorable rounds are excluded before L1."

Funnel rows as printed:

| Stage | closed/r0 remaining | closed/r0 first-fail | closed/inc remaining | closed/inc first-fail |
|---|---|---|---|---|
| L1 Stage judgment | 52 | −3 | 24 | −24 |
| L2 Reference validity | 24 | −28 | 24 | 0 |
| L3 Execution / coverage | 14 | −10 | 19 | −5 |
| L4 Action alignment | 14 | 0 | 19 | 0 |
| L5 Outcome validation | 10 | −4 | 11 | −8 |

## Results: closed/r0 vs closed/inc
**Covers:** Results paragraph, Figure 4 findings

In closed/r0, 55 of 57 rounds are scorable and 52 pass L1. The loop edits an evolved incumbent in 47 rounds, and in 28 the parent's bottleneck has moved away from retrieval, so these first fail at L2. Of the remaining 24 rounds, 10 are blocked or empty edits (L3), none miss the parent's bottleneck stage (L4), and 4 change the score within noise (L5), leaving 10 rounds with a gain.

In closed/inc, Rseen equals Rapplied in all 54 rounds, so L2 cannot fail. Instead 24 of 48 scorable rounds first fail at L1. Five further rounds fail at L3, none at L4, and 8 at L5, leaving 11 rounds with a gain.

> "We find that reading the incumbent moves the failures from L2 to L1 while barely raising the number of rounds that reach a gain. The incumbent's summary removes the stale reference, but it does not carry the provenance that would let the agent recognize a bottleneck in extraction or answer generation."

## Reading the counts
**Covers:** Ordered first-failure counts note

> "These are ordered counts of first failures rather than a decomposition of causal effects, since an earlier failure can mask a later one."

Applied to EvolveMem with the proposal in place of the claim, the same sequence places 56 of 67 rounds at L1 and none at L2, although Rseen differs from Rapplied in 39 rounds. Those 56 rounds fail on the stage of the proposal, and Table 24 scores the claims of the same loop separately.

## E.5 Gold evidence on observed MemPro failures
**Covers:** E.5 gold-evidence probe, Table 20

Method: for failures of each root and every failed question–version record, replay the failure at temperature 0 with the version's own integration and answer prompts; gold evidence is supplied only when the replay fails.

Table 20 — probes on failures MemPro's loop actually receives:

| Set | Failures | Replay correct | Gold correct | Gold wrong | No evidence |
|---|---|---|---|---|---|
| LoCoMo root seed 2027 | 35 | 3 | 18 | 14 | 0 |
| LoCoMo root seed 2028 | 42 | 21 | 7 | 14 | 0 |
| LoCoMo root seed 2029 | 40 | 12 | 15 | 12 | 1 |
| LoCoMo root total | 117 | 36 | 40 | 40 | 1 |
| LoCoMo all 48 versions (records) | 1,234 | 368 | 475 | 381 | 10 |
| Mem-Gallery root seed 2026 | 27 | 6 | 9 | 8 | 4 |
| Mem-Gallery root seed 2027 | 43 | 11 | 10 | 15 | 7 |
| Mem-Gallery root seed 2028 | 41 | 4 | 15 | 18 | 4 |
| Mem-Gallery root seed 2029 | 25 | 7 | 1 | 11 | 6 |
| Mem-Gallery root total | 136 | 28 | 35 | 52 | 21 |
| Mem-Gallery all 64 versions (records) | 1,453 | 318 | 612 | 338 | 185 |

LoCoMo detail: 117 root failures split 36 / 40 / 40. Answering once from annotated gold under a neutral prompt, at least one of four models (Qwen3-max, Qwen3-30B-A3B, GPT-4o, GPT-4o-mini) answers 27 of the 40 correctly; 13 stay wrong under all four, 6 of them open-domain. Mem-Gallery: a fifth of 136 root failures are replay-correct, a quarter gold-recovered, 21 adversarial questions have no evidence; of 52 gold-unresolved, 36 answered correctly by at least one of four models, 16 by none.

> "Reading the counts. Gold-unresolved failures cannot be attributed to memory extraction or retrieval."

## E.5 Judge and selection metric
**Covers:** Judge sensitivity, Table 21, F1 vs judge selection

Fixed-answer rejudging over 11,405 unique zero-F1 question–prediction pairs: Qwen and GPT judges each accept some nominally failed answers and agree on 95.5%.

Table 21 — same held-out answers rejudged with GPT-4o-mini (Qwen gain vs GPT gain, pp):

| Seed | Qwen gain (pp) | GPT gain (pp) |
|---|---|---|
| 2027 | +5.55 | +1.87 |
| 2028 | +5.27 | +4.04 |
| 2029 | +2.74 | −0.15 |

Rejudging lowers the gain of every selected version; seed 2029 changes sign. A MemPro run on seed-2028 split selecting by category 1–4 F1 for fifteen rounds (no judge in feedback/selection), on 1,386 held-out questions ends +5.70 F1 points above root but only +0.29 pp judge accuracy; the judge-selected round-15 version of the same split gains +3.17 F1 and +5.56 pp. Re-evaluated with its own F1 evaluator, the F1-selected run flips 6.1% of outcomes with 2σ of 3.2 pts; of 9 steps on the selected version's lineage, 7 fall within 2σ.

## Sources of re-evaluation flips (Table 22)
**Covers:** Repeated-evaluation experiment on MemPro LoCoMo root v0000 seed 2028

| Operation repeated | Questions | Accuracy (%) | Pairwise flip rate (%) |
|---|---|---|---|
| Judge fixed answers | Dev (154) | 82.14 ± 0.38 | 0.43 ± 0.34 |
| Judge fixed answers | Held-out (1,386) | 79.30 ± 0.10 | 0.31 ± 0.06 |
| Answer from fixed memory | Dev (154) | 82.63 ± 1.44 | 7.47 ± 0.90 |
| Rebuild memory and answer | Dev (154) | 81.82 ± 2.83 | 7.79 ± 1.72 |

Fixed answers rejudged three more times at temperature zero; other conditions generate three more times from stored memory or do three fresh builds then answer. Also: 21,098 same-version MemPro answer pairs scored under both metrics — judge changes verdict on 9.83% (9.67% where answer text also changes, 0.16% identical text), token F1 flips on 8.12% at F1 > 0 and 11.48% at F1 ≥ 0.5.

> "Nearly all re-evaluation flips on MemPro's root thus originate in answer generation rather than in the judge or memory rebuilding."

> "A held-out gain of a few points therefore has to be reported together with the judge and the selection metric that produced it."

## E.6 Resolution of the development set (opening)
**Covers:** E.6 intro + 154-question noise floor start

The development set decides every acceptance, so it must resolve accepted steps. Noise floor near 6 pp from two sources: (1) drawing 154 from 1,540 LoCoMo questions gives sampling spread 2σ = 6.3 pp over 20,000 bootstrap draws (95% interval [72.08, 84.42]%; four random splits span 75.97–82.47% around 78.64% full-pool); (2) five re-evaluations of unchanged seed-2028 root span 74.03–81.82%, a 2σ band of 5.76 pp (~7.1 pp with the loop's 72.73% initial evaluation). Accepted steps of rounds 6–10 move only 1–2 questions (0.65–1.3 pp). Scaling rule: at flip rates 8.7–13.2%, separating 0.65–1.3 pp steps needs ~2,000–12,500 development questions, more than the 1,540-question LoCoMo pool.
