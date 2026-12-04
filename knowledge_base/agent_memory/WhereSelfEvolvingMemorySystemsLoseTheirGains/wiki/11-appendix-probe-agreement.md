[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Agreement of the Probe (Table 13)
**In one sentence:** The failure-stage probe labels are stable under repetition, a second solver, and manual checking, and the round-level bottleneck stage is more stable than record-level labels.
## Key points
- Repeated probing reproduces 90% of labels on EvolveMem (293 records) and 90% on ARC (175 records).
- On MemPro under a looser boundary, only 10/20 individual labels and 12/20 four-way labels reproduce, which is why the MemPro/GEPA probe starts S3 at the final answer interface.
- Under that boundary, all three probe runs agree on 86% of MemPro records (1,234) and 91% of GEPA records (1,575).
- With GPT-4o-mini as second probe solver vs Qwen3-max: on LoCoMo 739 sampled records agree at 0.704, rising to 0.883 on the 145 records attributable under both solvers; bottleneck stage per round matches in 14/16 rounds.
- On Mem-Gallery with the second solver: 319 records agree at 0.871, rising to 1.000 on the 68 records attributable under both solvers; bottleneck stage matches in 5/5 rounds.
- Manual annotation of 92 EvolveMem and ARC failures matches the probe stage on 86% of failures where both assign a stage, with each probe label weighted by its share of all failures.
- Repeating stage readings with the released LoCoMo judge (Liu et al., 2026e), with and without the two added interventions, preserves all four Section 4 readings, so the main text keeps the F1 verdict with both interventions since F1 is what the loops optimize.
---
## Table 13: agreement numbers
**Covers:** Table 13 caption and rows

Table 13 checks agreement of the probe labels under repeated probing, a second probe solver, and manual annotation. Bottleneck-stage rows compare the stage that holds most attributable failures per round.

| Check | Records | Agreement |
|---|---|---|
| Repeated probe labels, EvolveMem | 293 | 0.90 |
| Repeated probe labels, ARC | 175 | 0.90 |
| Repeated probe labels, MemPro under the looser boundary | 20 | 10/20 individual, 12/20 four-way |
| Three-run probe agreement, MemPro / GEPA | 1,234 / 1,575 | 0.86 / 0.91 |
| GPT-4o-mini probe solver against Qwen3-max, LoCoMo | 739 sampled | 0.704 |
| records attributable under both solvers | 145 | 0.883 |
| bottleneck stage per round | 16 rounds | 14/16 |
| GPT-4o-mini probe solver against Qwen3-max, Mem-Gallery | 319 | 0.871 |
| records attributable under both solvers | 68 | 1.000 |
| bottleneck stage per round | 5 rounds | 5/5 |
| Manual annotation against the probe, EvolveMem and ARC | 92 | 0.86 |

## Repeated labels and a second solver
**Covers:** "Repeated labels and a second solver" paragraph

- Probing the same failures again reproduces 90% of the labels on EvolveMem and ARC.
- On MemPro, "a looser boundary that lets the probe rerun integration and the research loop reproduces only half of the individual labels, which is why the MemPro and GEPA probe starts S3 at the final answer interface."
- Under that boundary, all three probe runs agree on 86% of MemPro and 91% of GEPA records.
- "With GPT-4o-mini as probe solver, the two solvers often attribute different records but name the same bottleneck stage in 14 of 16 LoCoMo rounds and in all 5 Mem-Gallery rounds."
- "Record-level agreement is therefore lower than round-level agreement, and the bottleneck stage, which the main text uses, is the more stable of the two."

## Manual annotation
**Covers:** "Manual annotation" paragraph

- "Repeated probes show that the labels are stable, not that they name the stage a reader would name."
- 92 EvolveMem and ARC failures annotated by hand, drawn at random within each probe label.
- The annotator sees "the question, the gold answer and its turns, the conversation, the stored memory without provenance, and the prompts and outputs of the answer model, but no probe result."
- For each failure, the annotator decides "whether the memory holds the needed fact and whether the answer context holds it."
- "The probe stage matches the manual stage on 86% of the failures to which both assign a stage, with each probe label weighted by its share of all failures."

## Verdict rule (F1 vs judge, Table 14)
**Covers:** "Verdict rule" paragraph and Table 14 header/rows

- "The F1 threshold decides both which loop answers count as failures and which probe answers count as correct."
- Stage readings repeated "with the released LoCoMo judge (Liu et al., 2026e) in both places, with and without the two added interventions (Table 14)."
- "Since the judge passes answers that match the gold answer in meaning, fewer failures stop at the gold-evidence probe and the S1 share falls."
- "We find that every variant preserves the four readings of Section 4. Aligned edits repair more of their parents' failures than misaligned ones, nearly all gains beyond noise are aligned, S2 is the bottleneck of the root in all ten conversations, and most EvolveMem proposals miss the bottleneck stage."
- "The main text uses the F1 verdict with both interventions, since F1 is the metric that the loops optimize."
- Table 14 (stage readings of EvolveMem, ARC closed/r0, and ARC open/inc under F1 and judge verdicts; shares give S1/S2/S3 among attributable failures pooled over distinct question–version instances; root ϕ gives S2 share at EvolveMem's round 0; repair gives mean repair rate of aligned vs misaligned edits as range over three systems; gains count aligned gains beyond noise among all such gains; missed counts EvolveMem proposals out of 67 missing the bottleneck stage; judge rows use judge for failures, probes, repairs, regressions):

| Verdict | Interventions | Shares | Root ϕ | Repair (%) | Gains | Missed |
|---|---|---|---|---|---|---|
| F1 | original | .32/.55/.14 | 0.68 | 35–41 / 9–20 | 26/26 | 53 |
| F1 | added (main text) | .26/.62/.12 | 0.76 | 34–41 / 8–20 | 26/26 | 56 |
| Judge | original | .25/.60/.15 | 0.74 | 33–43 / 8–18 | 27/29 | 51 |
| Judge | added | .18/.68/.14 | 0.82 | 28–42 / 0–23 | 26/29 | 46 |

## Stage maps for claims, proposals, and edits (C.3)
**Covers:** Section C.3 paragraphs in chunk

- "Section 4 compares the claim, the proposal, and the executed action of each round with the bottleneck stage."
- ARC's diagnosis output names a stage directly; EvolveMem's claim is read from free-text root causes by an LLM annotator (qwen3.8-max, two samples), and a claim naming all three stages is not scored.
- Operator-table mapping: "Extraction templates and re-extraction map to S1, retrieval and context settings to S2, and answer prompts, answer-format flags, and verification to S3"; multi-stage fields map to sets; change to memory alone counts as S1; MemPro/GEPA diffs annotated by same model against the boundary starting S3 at final answer interface.
- Map checks: qwen3.8-max "agrees with the table on every field it labels and abstains on four"; replacing table leaves stage of all 47 EvolveMem and 24 ARC executed actions unchanged; proposal reading agrees in 62 of 67 rounds (five differences read S2 as S2+S3); ARC diagnosis reading matches loop-stated stage in all 57 rounds; for MemPro/GEPA two samples agree on 112 of 119 edits and match rule baseline on same 112, remaining seven unresolved.

## Verified feedback, repair rounds, and paired acceptance (C.4 + Algorithm 1)
**Covers:** Section C.4 paragraphs and Algorithm 1 lines in chunk

- Harness evaluates every version twice and replays failures of first evaluation at temperature 0; labels: fragile (two evaluations disagree), stable-correct (both succeed), replay-correct (both fail but replay succeeds), stable-wrong otherwise.
- "E1 and E2 show these labels to the agent in its ledger, whereas in E0 they are computed for measurement only"; gate threshold z ≥ 1 is a design choice, not a significance test.
- Algorithm 1 inputs: incumbent R, revision/repair child R′, development questions Q; computes AV, BV (two evaluations), TV (temperature-0 replay of questions wrong in AV); f = stable repairs, b = stable regressions excluding fragile q; z = (f − b) / sqrt(f + b); R′ passes iff f − b ≥ 1 and z ≥ 1, keeping largest f − b among passing.
- Repair sessions (E1+repair, E2+repair): revision with ≥1 stable repair and ≥1 stable regression gets one repair session seeing repaired/regressed dev questions and changed files, asked to keep repairs while narrowing/reverting regression cause; question- or gold-answer-specific special cases prohibited and diff-checked; repair prompt adds no stage labels; E2+repair keeps E2 stage note.

## Prompts — provenance contract (D, D.1)
**Covers:** Section D intro and D.1 contracts in chunk

- "This section prints, verbatim, the prompts that our measurements and the intervention arms add to the released systems"; released loop prompts unchanged and not repeated; "MemPro's answer judge is the released prompt of Liu et al. (2026e)."
- EvolveMem provenance contract: every dialogue turn of extraction window prefixed with turn ID; reply without valid identifiers rejected and regenerated; every memory object must include "source_dgids" from [DGID=...] labels, nonempty unique exact IDs, not from previous-window memory, invented IDs, or labels copied into other fields.
- ARC harness on Omni-SimpleMem appends same-form contract with its own wording and example shape.
