[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Per-Version Evidence Ledger Template (Harness-Measured)
**In one sentence:** Each MemPro version gets a harness-rewritten evidence ledger built from two full 154-question evaluations plus a temperature-0 replay that sorts questions into stable-wrong, ghost, fragile, and stable-right so agents work only on reproducible failures.
## Key points
- Every MemPro iteration prompt is the released task prompt plus harness notes; E1 appends evidence-ledger notes and E2 appends one further note about failure stages.
- The evolution split is `data/locomo/locomo10_train.json` with 154 questions over 10 conversations, and each session must produce exactly one new child version benchmarked on the full split.
- Train score is defined as `train_score = overall_llm_as_judge_avg * 100` (2 decimals), with `metrics.train_num_questions = 154` and `status = "evaluated"`, verified against per-question `qa_results.json` files.
- Every evaluated version is re-evaluated once more under the same configuration and memory, and every judge-WRONG question from run A is replayed at temperature 0 to assign question classes.
- Stable-wrong means wrong in A, wrong in B, and wrong on the temperature-0 replay, and the chunk calls these "The only reproducible failures."
- Ghost means wrong in A and B but CORRECT on the temperature-0 replay, so "the failure is sampling noise, not a defect."
- Fragile means A and B disagree, described as "Boundary questions; they flip under any change and flip back," so fixing one "is not evidence."
- Only stable-wrong questions are reproducible failures to work on; the chunk warns a single train score "moves by several points between two evaluations of the same version," so a child must be compared to its parent by both evaluations.
---
## Task prompt and harness notes
**Covers:** Appendix D.4, task prompt + reproduction notes

Every MemPro iteration prompt consists of the released task prompt followed by the harness notes. E1 appends the evidence-ledger notes, and E2 appends one further note.

Released loop task prompt, all arms:

> "Read AGENTS.md, registry/versions.json, and the local scripts first. Continue MemPro framework evolution for locomo: select a base version, create one coherent candidate direction, use targeted debug before any full benchmark, and avoid sample-specific shortcuts."

Reproduction notes (outer evolution iteration {iteration} of {total}):

- Evolution split is `data/locomo/locomo10_train.json` (154 questions over 10 conversations); always pass `--data data/locomo/locomo10_train.json` to `scripts/run_eval.py` after the `--` separator.
- Session must produce exactly one new child version (`scripts/register_version.py`, edit only files under `versions/<new_id>/`), benchmark it on the full evolution split, and record metrics in `registry/versions.json`.
- Metrics come from `runs/<new_id>/train/batch_statistics_0_9.json`: `train_score = overall_llm_as_judge_avg * 100` (2 decimals), `metrics.train_by_type = {category_type: llm_as_judge_avg * 100}`, `metrics.train_num_questions = 154`, `status = "evaluated"`.
- Record only full 154-question runs, never partial or debug runs; driver verifies recorded `train_score` against per-question results in `runs/<new_id>/train/conv-*/qa_results.json` (all 10 conversations, 154 questions).
- Full train-split run takes 30-60 minutes; launch detached, e.g. `setsid nohup python scripts/run_eval.py --version <id> --split train -- --data data/locomo/locomo10_train.json > runs/<id>/train_eval.log 2>&1 < /dev/null &`, then poll until `batch_statistics_0_9.json` appears.
- End the session with one JSON line: `{"new_version": "<id>", "parent": "<id>", "train_score": <float or null>, "summary": "<one line>"}`.

## Evidence-ledger notes in E1 and E2
**Covers:** Appendix D.4, E1 view and E2 addition

EVIDENCE LEDGER notes appended in E1 and E2:

- "Every evaluated version was re-evaluated once more under the same configuration (same memory), and every judge-WRONG question of it was replayed at temperature 0."
- "From these, each of the 154 questions is classed for that version as stable-wrong / ghost / fragile / stable-right (definitions in evidence/README.md)."
- "The ledger also lists which questions a child fixed and which it broke relative to its parent counting only stable transitions, and a table of everything tried so far with both evaluation scores."
- "Only stable-wrong questions are reproducible failures. Ghost and fragile questions flip without any change to the framework; fixing one of them proves nothing and it flips back on the next evaluation."
- "A single train score moves by several points between two evaluations of the same version; compare a child with its parent by both evaluations, not by one number."

Additional note in E2 only:

- "For each stable-wrong question the ledger also gives the failure stage found by evidence probes (ineligible / S1 memory / S2 retrieval / S3 integration-or-answer), the gold evidence page ids, whether they are in the memory bank, and which pages were retrieved; definitions in evidence/README.md. Use the stage counts to decide which part of the pipeline to change."

## Ledger template: header and question classes
**Covers:** Appendix ledger template, header + Question classes table

Ledger header template:

> "# Evidence ledger for {version} (harness-measured, generated {timestamp})"
> "Two independent full evaluations of {version} on the 154-question evolution split, same configuration, same memory: A (the recorded run) = {score_A}, B (re-run) = {score_B}. Mean = {mean}. Every judge-WRONG question of run A was replayed once more at temperature 0 with the same version."

Question classes table:

| class | n | meaning |
| --- | ---: | --- |
| stable-wrong | {n} | wrong in A, wrong in B, wrong on the temperature-0 replay. The only reproducible failures. |
| ghost | {n} | wrong in A and B but CORRECT on the temperature-0 replay of this same version: the failure is sampling noise, not a defect. |
| fragile | {n} | A and B disagree. Boundary questions; they flip under any change and flip back. A fix of one of these is not evidence. |
| stable-right | {n} | correct in A and B. |

## Ledger template: question tables
**Covers:** Appendix ledger template, stable-wrong and ghost/fragile tables

Stable-wrong questions table ("work on these"):

| question | type | recorded answer | gold |
| --- | --- | --- | --- |
| {conv} q{k}: {question} | {type} | {recorded_answer} | {gold} |

Ghost and fragile questions table ("do NOT treat as failures; they flip without any change"):

| question | type | class | A | B |
| --- | --- | --- | --- | --- |
| {conv} q{k}: {question} | {type} | {ghost_or_fragile} | {C_or_W} | {C_or_W} |
