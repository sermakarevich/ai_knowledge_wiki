> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# GPT-4o Diagnoser Agreement Comparison
**In one sentence:** Substituting GPT-4o / GPT-4o-mini into the diagnoser, answer model, and ARC agent changes which stage the loop edits and how early it finds the semantic-retrieval upgrade, but the three main readings (flipping feedback, aligned repairs vs unaligned regressions, decaying repairs) still hold on every run.
## Key points
- The GPT-4o EvolveMem diagnoser agrees with the bottleneck more often than Qwen3-max (0.30 against 0.16) and gains +11.9 pts rather than +7.9 pts, proposing semantic retrieval in round 0 of all ten conversations and ending close to the stage-guided proposer's +12.3 pts.
- The GPT-4o-mini diagnoser agrees most often (0.69) but gains only +2.9 pts, because it changes a retrieval fusion setting without enabling semantic retrieval, so only three of its conversations reach the upgrade (rounds 4 to 7) compared with seven for Qwen3-max.
- With GPT-4o-mini as the answer model, the answer stage becomes the bottleneck in 32 of 69 rounds (against none of 67 with Qwen3-max); the GPT-4o diagnoser's proposals match the bottleneck in 40 of 69 rounds, yet the loop gains the same +7.9 pts as the Qwen loop.
- As the ARC agent on LoCoMo, GPT-4o claims retrieval in 62 of 66 diagnoses, agrees with the bottleneck more often than Qwen (0.68 against 0.50), has all 67 claims executed (guard stops edits behind 26 of Qwen's 43 diagnoses), and doubles the in-sample gain (+11.0 against +5.5 pts).
- On Mem-Gallery, nearly every attributable round bottlenecks at retrieval: as EvolveMem diagnoser GPT-4o agrees slightly more often than Qwen3-max but gains less (+8.0 against +11.0 pts), while as ARC agent it claims retrieval in all 23 attributable rounds and gains +13.8 pts against +6.6 for Qwen on the same 17 scenarios.
- Feedback flips carry over to every substitution: the three GPT EvolveMem runs flip 3.1–3.6% of category 1–4 outcomes (Qwen loop 2.8%); 10 of 20, 15 of 25, and 8 of 15 accepted steps change the score by less than 2σ; GPT-4o-mini answers flip 48 of 1,540 (3.1%) against 53 (3.4%) for Qwen3-max.
- Per Table 18, aligned edits repair 26–31% of parent failures vs 13% for misaligned ones (GPT-4o-mini diagnoser lower on both sides, 11% against 9%); of 52 gains beyond noise in the four substituted runs, 48 are aligned; regressions barely depend on alignment.
- Per Table 19, repair volume falls early-to-late on LoCoMo in every substituted run (e.g. GPT-4o diagnoser 8.8 to 1.8 pp; GPT-4o ARC agent 9.6 to 2.9 pp) while regression volume stays or rises, so late revisions regress at least as many questions as they repair; across the seven substituted runs 5–19% of new repairs fail again at the next update (7–12% for Qwen runs).
---
## Model substitution: who edits what, and when
**Covers:** Appendix model-substitution runs (LoCoMo and Mem-Gallery, Tables 17–19)

GPT-4o diagnoser agrees more often than Qwen3-max (0.30 against 0.16) and gains +11.9 rather than +7.9 pts. The GPT-4o-mini diagnoser agrees most often (0.69) and gains only +2.9 pts. GPT-4o proposes semantic retrieval in round 0 of all ten conversations and ends close to the stage-guided proposer's +12.3 pts (Table 26). GPT-4o-mini instead changes a retrieval fusion setting without enabling semantic retrieval, so only three of its conversations reach the upgrade, in rounds 4 to 7, compared with seven for Qwen3-max.

With GPT-4o-mini as the answer model, the answer stage becomes the bottleneck in 32 of 69 rounds, against none of 67 with Qwen3-max. The proposals of the GPT-4o diagnoser match the bottleneck stage in 40 of the 69 rounds, yet the loop gains the same +7.9 pts as the Qwen loop.

The GPT-4o ARC agent claims retrieval in 62 of its 66 diagnoses and agrees with the bottleneck more often than the Qwen agent (0.68 against 0.50). Since its edits stay within the retrieval settings, all 67 claims in these diagnoses are executed, whereas the guard stops the edits behind 26 of the Qwen agent's 43 diagnoses. The GPT-4o agent thus doubles the in-sample gain (+11.0 against +5.5 pts).

On Mem-Gallery, nearly every attributable round has its bottleneck at retrieval. As the EvolveMem diagnoser, GPT-4o agrees with it slightly more often than Qwen3-max but gains less (+8.0 against +11.0 pts). As the ARC agent, it claims retrieval in all 23 attributable rounds and gains +13.8 pts, against +6.6 for the Qwen agent on the same 17 scenarios.

> "Across these runs, the substituted model changes which stage the loop keeps editing and how early it finds the one upgrade that pays, which is the result of Table 26 seen from another side."

## Feedback variability
**Covers:** Same appendix section, feedback-variability paragraph

The flips carry over to every substitution. Pooling each loop's own same-configuration re-evaluations with a re-evaluation of its round 0: the three GPT EvolveMem runs flip 3.1–3.6% of category 1–4 outcomes, compared with 2.8% for the Qwen loop. Of their accepted steps, 10 of 20, 15 of 25, and 8 of 15 change the score by less than 2σ of this variation. The GPT-4o ARC agent records no such pair; under the 2σ of its Qwen counterpart, 20 of its 38 accepted steps fall within the band, against 9 of 16 for that counterpart. On a same-input re-evaluation of round 0, GPT-4o-mini answers flip 48 of 1,540 category 1–4 outcomes (3.1%), against 53 (3.4%) for Qwen3-max. The label checks also cover a GPT-4o-mini probe solver.

## Alignment ledger (Table 18)
**Covers:** Table 18: alignment ledger under model substitution (LoCoMo runs of Table 17, Qwen runs repeated for reference)

As shown in Table 18, the per-edit picture holds under every substitution. Aligned edits repair 26–31% of their parents' failures, compared with 13% for misaligned ones, and the GPT-4o-mini diagnoser is lower on both sides (11% against 9%). Of the 52 gains beyond noise in the four substituted runs, 48 are aligned. Regressions again barely depend on alignment: in the three substituted EvolveMem runs, aligned and misaligned edits differ by at most 1.2 pp in regression rate. The GPT-4o ARC agent regresses more on its aligned edits (7.3% against 4.4%), which are its larger retrieval changes.

| Run | Aligned | n | Repair rate (%) | Regression rate (%) |
|---|---|---|---|---|
| EvolveMem, Qwen3-max | yes | 14 | 33.7 | 5.7 |
| EvolveMem, Qwen3-max | no | 33 | 8.4 | 4.7 |
| GPT-4o diagnoser | yes | 27 | 27.3 | 4.5 |
| GPT-4o diagnoser | no | 20 | 12.9 | 5.7 |
| GPT-4o-mini diagnoser | yes | 44 | 11.3 | 5.0 |
| GPT-4o-mini diagnoser | no | 16 | 8.9 | 5.6 |
| GPT-4o-mini answer model | yes | 20 | 30.5 | 7.7 |
| GPT-4o-mini answer model | no | 32 | 12.7 | 8.4 |
| ARC, Qwen3-max agent | yes | 10 | 40.6 | 7.1 |
| ARC, Qwen3-max agent | no | 4 | 19.7 | 16.2 |
| ARC, GPT-4o agent | yes | 41 | 25.8 | 7.3 |
| ARC, GPT-4o agent | no | 19 | 12.6 | 4.4 |

Note from source: columns as in Table 2; edits without a change or with fewer than five attributable parent failures are excluded. The noise band of the GPT-4o ARC agent, whose run records a single same-configuration re-evaluation, is that of the Qwen run with the same harness and evaluation models.

The gains sit where the main text places them, on parents that have not yet enabled semantic retrieval: 10 of 11 gains with the GPT-4o diagnoser, 10 of 11 with the GPT-4o-mini answer model, and all 9 with the GPT-4o-mini diagnoser. The GPT-4o ARC agent is the one run that keeps gaining after the upgrade, with 12 gains before it and 9 after, 7 of them aligned. It goes on enlarging retrieval settings, whereas the Qwen agent turns to the extraction and answer prompts that the guard then stops.

## Retention: repair and regression volumes (Table 19)
**Covers:** Table 19: repair and regression volumes under model substitution (Table 3 measurement on Table 17 runs, F1>0; Mem-Gallery ARC rows use the 17 scenarios of the GPT-4o run)

On LoCoMo, repair volume falls from early (E) to late (L) revisions in every substituted run. With the GPT-4o diagnoser it falls from 8.8 to 1.8 pp, and with the GPT-4o ARC agent from 9.6 to 2.9 pp. Regression volume stays or rises, so late revisions regress at least as many questions as they repair in all four runs, and late repairs approach the 1.2–1.7 pp that the unchanged systems flip.

| Run | Repair E | Repair L | Regression E | Regression L | Unchanged Rep. | Unchanged Reg. |
|---|---|---|---|---|---|---|
| LoCoMo — EvolveMem, Qwen3-max | 5.0 | 2.9 | 2.4 | 3.3 | 1.0 | 1.0 |
| LoCoMo — GPT-4o diagnoser | 8.8 | 1.8 | 3.4 | 3.2 | 1.5 | 1.6 |
| LoCoMo — GPT-4o-mini diagnoser | 4.2 | 3.2 | 3.0 | 3.5 | 1.4 | 1.2 |
| LoCoMo — GPT-4o-mini answer model | 8.8 | 2.6 | 5.5 | 4.2 | 1.5 | 1.7 |
| LoCoMo — ARC open/inc, Qwen3-max agent | 7.6 | 2.2 | 3.7 | 3.0 | 1.2 | 1.9 |
| LoCoMo — GPT-4o agent | 9.6 | 2.9 | 3.4 | 5.3 | 1.2 (§) | 2.5 (§) |
| Mem-Gallery — EvolveMem, Qwen3-max | 3.5 | 2.2 | 1.3 | 2.7 | 1.0 | 0.7 |
| Mem-Gallery — GPT-4o diagnoser | 2.3 | 2.8 | 1.5 | 2.1 | 1.7 | 1.1 |
| Mem-Gallery — GPT-4o-mini answer model | 1.8 | 2.6 | 1.6 | 2.7 | 0.5 | 1.3 |
| Mem-Gallery — ARC open/inc, Qwen3-max agent | 5.2 | 1.9 | 1.4 | 2.7 | 0.6 | 0.4 |
| Mem-Gallery — GPT-4o agent | 7.7 | 2.4 | 2.5 | 3.1 | – | – |

(§: fewer than five unchanged-configuration pairs; –: the run never evaluates an unchanged configuration. E/L are early and late revisions; Unchanged gives the flips of the same configuration and memory evaluated twice.)

On Mem-Gallery, the GPT-4o ARC agent shows the same profile, whereas the two GPT EvolveMem runs have no early peak to lose. Their repairs stay between 1.8 and 2.8 pp throughout, close to the flips of the unchanged system, matching their smaller gains. Their early-to-late differences of 0.5 and 0.8 pp lie within the spread across revisions (permutation p = 0.34 and 0.06, against 0.04 for the 1.3-pp fall of the Qwen run). Their regressions still rise, from 1.5 to 2.1 pp and from 1.6 to 2.7 pp, and only in the GPT-4o diagnoser run do late repairs stay above regressions. Across the seven substituted runs, 5–19% of the repairs that a step newly makes fail again at the next update, against 7–12% for the Qwen runs.

> "Overall, the substituted model changes which stage the loop keeps editing, how early it reaches the retrieval upgrade, and with it the in-sample gain. The three readings of the main text hold on every run. The feedback flips on the scale of single-step gains, repairs concentrate on aligned edits while regressions do not, and repairs decay toward the flips of an unchanged system. The conclusions of Sections 3–5 therefore do not rest on the Qwen family."

## E.4 Diagnosis funnel (beginning only — chunk truncated)
**Covers:** E.4 Diagnosis funnel intro, checks L1–L5, funnel header (chunk ends mid-table)

This experiment orders the stage checks into a sequence and records, for every round, the first check that fails, so that the rounds surviving each check can be counted. It runs on the two closed ARC configurations, closed/r0 and closed/inc. In closed/r0 (the released loop) the diagnoser reads the summary of the root in every round; in closed/inc it reads the summary of the incumbent the loop currently keeps. Both use the same ten LoCoMo conversations, the same editable action space, and the claim as the stage of the diagnosis, so the version the diagnoser reads is the only difference.

Checks: rounds whose read version has fewer than five attributable failures are unscorable and excluded before the first check. L1 compares the claim with the bottleneck stage of the version the diagnoser read (Rseen). L2 asks whether that claim still holds for the parent being edited (Rapplied), and can fail only when the two versions differ. L3 requires the proposal to be executed and non-empty (blocked and no-op edits fail here). L4 requires the executed action to cover the parent's bottleneck stage. L5 requires a change in the raw score above the 0.011 noise floor.

Funnel header in chunk: closed/r0 (diagnoser reads the root), 57 rounds with 2 unscorable; closed/inc (diagnoser reads the incumbent), 54 rounds with 6 unscorable; eligible rounds 55 and 48 respectively. The chunk ends mid-table, so no funnel counts are recorded on this page.
