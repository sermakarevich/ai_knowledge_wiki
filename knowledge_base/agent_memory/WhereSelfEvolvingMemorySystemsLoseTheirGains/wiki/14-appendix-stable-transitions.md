[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Parent-to-Version Change in Stable Transitions Only
**In one sentence:** The appendix defines parent-to-child change using only stable transitions (fixed vs broken, excluding fragile questions), gives the per-version ledger and repair-session procedure, and opens additional experiments with a check that provenance recording does not shift outcomes more than re-extraction does.
## Key points
- Change is counted only on stable transitions: fixed means stable-wrong/ghost in parent to stable-right in version, broken means stable-right in parent to stable-wrong/ghost in version, and flips involving a fragile question on either side are not counted.
- A child is only better than its parent if both of its train evaluations are above both of the parent's, because a single train score moves by up to ~6 points between two evaluations of the same version (2σ of recorded re-evaluations).
- The stable-wrong ledger lists per question the type, stage (probe result), gold pages, gold pages in bank, retrieved pages, recorded answer, and gold; stage texts distinguish ineligible, S1 memory, S2 retrieval, S3 integration/answer, and probe-failed cases.
- A revision with at least one stable repair and one stable regression against the incumbent gets one repair session whose task is to register exactly one child of the candidate that keeps the fixes and removes the regressions without starting a new direction.
- Repair hard rules forbid special-casing by sample id, question index, wording, gold answer or answer lexicon, forbid edits outside versions/<new id>/, and require rebuilding memory rather than reusing the candidate's memory when regressions come from memory construction.
- Provenance recording moves mean F1 by +0.48 pp (95% interval [−3.9, +4.4]), less than the −0.94 pp between two extractions with unchanged code, with all three Table 15 intervals including zero, so it is not read as a gain.
- Provenance changes the F1 of 69 questions vs 51 for re-extraction and 12 for re-answering; across 1,388 category 1–4 questions, re-extraction alone changes 35% of scores and flips 17% of zero/nonzero outcomes vs 3.5% when the same memory is answered twice.
---
## Change from parent {parent} to {version} (stable transitions only)
**Covers:** parent-to-version change template

- fixed (stable-wrong/ghost in {parent} -> stable-right in {version}): {n} {question_ids}
- broken (stable-right in {parent} -> stable-wrong/ghost in {version}): {n} {question_ids}
- flips that involve a fragile question on either side (not counted): {n}

## Everything tried so far in this workspace
**Covers:** version registry and acceptance rule

| version | parent | train A | train B | mean | note |
| --- | --- | ---: | ---: | ---: | --- |
| {version_id} | {parent_id} | {train_A} | {train_B} | {mean} | {registry_note} |

> "A single train score moves by up to ~6 points between two evaluations of the same version (2σ of the recorded re-evaluations); a child is only better than its parent if both of its evaluations are above both of the parent's."

## Ledger of one version, stable-wrong section of the E2 view
**Covers:** stable-wrong ledger template

### stable-wrong questions (work on these)

| question | type | stage (probe result) | gold pages | in bank | retrieved | recorded answer | gold |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {conv} q{k}: {question} | {type} | {stage_text} ({sublabel}) | {gold_pages} | {gold_pages_in_bank} | {retrieved_pages} | {recorded_answer} | {gold} |

Stage counts over stable-wrong: {label} {count}, {label} {count}.

## Texts of the stage column in the E2 view
**Covers:** stage definitions

- ineligible: "the answer model + judge fail even when the gold evidence turns are pasted in directly; not fixable through memory/retrieval/integration"
- S1 memory: "the gold pages are in the bank but their abstracts do not carry the needed fact; injecting the raw gold pages fixes it"
- S2 retrieval: "the gold pages are in the bank and their abstracts suffice, but retrieval did not return them; injecting them fixes it"
- S3 integration/answer: "the gold pages were retrieved, the answer is still wrong"
- S3 integration/answer: "even with the gold pages injected into the retrieved set the answer stays wrong"
- probe failed (no label)

## D.5 Repair session
**Covers:** repair-session prompt and acceptance notes

> "In the repair arms, a revision with at least one stable repair and one stable regression against the incumbent receives one repair session. Its prompt is the head below, followed by the harness and evidence notes of the arm and the closing line. Regular iterations of the repair arms end with the acceptance note."

Repair session prompt, head:

> "REPAIR TURN (harness-initiated; outer evolution iteration {iteration} of {total}, repair session {k})."
> "Your candidate {candidate} (built on {base}; note: "{note}") was evaluated twice by the harness under the same configuration and its wrong answers were replayed at temperature 0. Counting only STABLE transitions relative to {base} (definitions in evidence/README.md): it FIXED {fixed_n} question(s) that {base} got reproducibly wrong, and it BROKE {broken_n} question(s) that {base} answered correctly in both of its evaluations. Two scores of {candidate}: {cand_A} / {cand_B}; of {base}: {base_A} / {base_B}."
> "BROKEN by {candidate} (correct in {base} in both evaluations, wrong in {candidate} in both evaluations and on the replay): | question | type | gold | {base} answer (judged CORRECT) | {candidate} answer (judged WRONG) | | --- | --- | --- | --- | --- | {broken_rows}"
> "FIXED by {candidate} (keep these): | question | type | gold | {candidate} answer (judged CORRECT) | | --- | --- | --- | --- | {fixed_rows}"
> "Files that differ between versions/{base}/ and versions/{candidate}/: {changed_files}."

Task: "register exactly one child of {candidate} (`python scripts/register_version.py --base-version {candidate} --new-version <next id> --note "repair of {candidate}: ..."`) that KEEPS the fixes and REMOVES the regressions. Do not start a new direction." Procedure:
1. Read the diff (`diff -u versions/{base}/<file> versions/{candidate}/<file>` for each changed file) and the traces of the broken questions under runs/{candidate}/train/<conv>/ (research_trace_q<k>.json, qa_results.json) next to the same questions under runs/{base}/train/<conv>/, to find which part of the change turned each broken question wrong (typically: a new instruction that over-applies, a changed retrieval plan that drops the evidence, a reformatted answer the judge no longer accepts).
2. Narrow that part: make it conditional on the situation it was meant for, restrict it to the question types it helped, or revert it and keep the rest. Keep everything else byte-identical to {candidate}.
3. Debug on the broken and the fixed questions before the full run: `python scripts/run_eval.py --version <id> --split train -- --data data/locomo/locomo10_train.json --conv-id <conv> --question-index <k>` runs one question (indices as in the tables above; memory for that conversation is built on first use). Check that the broken ones are correct again and the fixed ones stay correct.
4. Then run the FULL train evaluation, record the metrics and finish with the JSON line, exactly as in a normal iteration.

HARD RULES: "no special-casing by sample id, question index, question wording, gold answer or answer lexicon (the harness scans the diff of the new version and rejects such versions); no edits outside versions/<new id>/; do not touch the memory construction unless the regressions come from it (then memory must be rebuilt: do not reuse {candidate}'s memory)."

Closing line: "HARNESS ACCEPTANCE (repair turn): the base version of the child you register MUST be {candidate} (`--base-version {candidate}`); the driver sends you back otherwise."

Acceptance note appended to regular iterations of the repair arms: "the harness keeps one incumbent version and decides acceptance from paired stable transitions (evidence/INCUMBENT.md). The current incumbent is {incumbent}. The base version of the child you register in this session MUST be {incumbent} (`--base-version {incumbent}`); versions not on the incumbent chain were rejected and must not be used as base (rejected so far: {rejected_list}). The driver sends you back if the registered child has another parent."

## E Additional experiments
**Covers:** section intro

> "This section reports seven further experiments. The first checks that recording provenance does not change the outcomes it helps to measure. The next three repeat the measurements of Sections 3–5 on the released Omni-SimpleMem, with other model families, and on a third benchmark. The last three follow where diagnoses fail, which failures MemPro's loop actually receives, and how large a step the development set can resolve."

## E.1 Effect of provenance recording
**Covers:** E.1 provenance check and Table 15

Separating S1 from S2 requires provenance, the dialogue turns from which each memory was extracted. The EvolveMem harness records it during extraction: every turn in the extraction window carries an identifier, and a 726-character contract appended to the extraction prompt asks the extractor to cite the identifiers that support each memory. The harness checks the cited identifiers against the window and keeps them as metadata, outside the indexed text and the answer prompt. Only 2 of EvolveMem's 5,240 round-0 memories copy an identifier into their text. MemPro's loop runs without provenance, added only when replaying frozen versions, so recording cannot affect that loop.

Test: with Qwen3-max for extraction and answering and EvolveMem's weak initial configuration, answer the first 20 LoCoMo questions of nine conversations from memory extracted without and with provenance, under identical QA configuration. Reference: same memory answered twice, and memory extracted twice by the same provenance-recording code.

Table 15: Effect of provenance recording on answers. EvolveMem static QA on the same 180 LoCoMo questions, scored by token F1×100. Each row pairs two evaluations.

| Pair | ∆F1 (pp) | 95% interval (pp) | F1 changed (up/down) | Answer text changed |
| --- | ---: | --- | ---: | ---: |
| Same memory, answered twice | +0.43 | [−1.5, +2.0] | 12 (7/5) | 30 |
| Memory extracted twice, same code | −0.94 | [−5.5, +2.9] | 51 (30/21) | 88 |
| Without → with provenance | +0.48 | [−3.9, +4.4] | 69 (30/39) | 103 |

Note: "Both evaluations of the first two rows record provenance. The first row evaluates EvolveMem's round 0 again, and the second compares two builds by the same code. Intervals come from a paired bootstrap over the nine conversations with 20,000 draws. The questions comprise 71 multi-hop, 76 temporal, 29 open-domain, and 4 single-hop questions. One conversation is excluded because its provenance build is incomplete."

> "As Table 15 shows, recording provenance moves mean F1 by +0.48 pp, less than the −0.94 pp between two extractions with unchanged code, and all three intervals include zero. We do not read the +0.48 pp as a gain, since excluding one baseline answer that was truncated at the output limit gives −0.07 pp."

Turnover comes mostly from rebuilding memory: across all 1,388 category 1–4 questions of the nine conversations, re-extraction alone changes 35% of question scores and flips 17% of zero/nonzero outcomes, against 3.5% when the same memory is answered twice. Score levels agree: four provenance-recording builds at 35.5–37.7 on these questions and the build without provenance at 37.2. The provenance build holds 4,866 memories against 4,850, each with non-empty and unique identifiers from its own session. No identifier appears in a searchable memory field or in any of the 180 answer prompts.

Cost: "extraction uses 34.5% more input and 20.0% more output tokens, mainly for the per-turn identifiers and the repeated contract, which raises the estimated cost by 22.4%. Answer-generation input tokens fall by 3.7%."

Limits: "Each arm is one run over nine conversations, so the intervals rule out shifts larger than about 4 pp but do not establish equivalence at the scale of a single evolution step (Table 1). The check also concerns answers rather than which facts the contract leads the extractor to keep. Every EvolveMem and ARC version, rebuilt ones included, is extracted with the same recording, so the parent–child comparisons of the main text compare versions recorded the same way."

## E.2 The ARC loop on the released Omni-SimpleMem
**Covers:** E.2 opening only (chunk ends here)

> "ARC reports Omni-SimpleMem (Liu et al., 2026b) as the memory system that its loop discovered, but releases only its final form. Our ARC configurations therefore evolve EvolveMem's initial pipeline, which leaves open whether the loop behaves differently on the system it produced. To test this, we run the same ARC harness on our reproduction of the released Omni-SimpleMem."
