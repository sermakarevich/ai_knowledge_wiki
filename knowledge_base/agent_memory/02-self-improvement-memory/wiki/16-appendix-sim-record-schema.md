> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SIM Record Schema: Stage, Selected Modification, Recorded Outcome, Source (Entry P3)
**In one sentence:** SIM entry P3 shows how one root-cause hypothesis retains its stage, selected modification, recorded outcome, and source across source and target RSI — realizing 1 of 4 fixes on the source and 0 of 2 then 1 of 2 on the target — including unresolved predictions with full provenance.
## Key points
- Source attempt (TB2.1, round 4) modified the system prompt "Execution and Verification Guidelines" to require deliverable integrity, schema conformance, defensive API compatibility, evaluation hygiene, and invariant checks instead of silent suppression.
- Source outcome was 1 of 4 fixed: gpt2-codegolf fixed, while protein-assembly, torch-pipeline-parallelism, and train-fasttext remained unresolved.
- First target attempt (TB4, round 5, appended) added a schema-deliverables clause to the completion interlock and prompt templates, extending the checklist to programmatic assertions and a test-suite audit, with 0 of 2 fixed (neither atrx-vep-crispr nor intrastat-meldung fixed).
- Second target attempt (TB4, round 6, appended) added a defensive-contract detector to the completion checklist, with 1 of 2 fixed: embedding-drift-monitor fixed, biped-contact-dynamics unresolved.
- All attempts retain their outcomes and provenance under the same root-cause hypothesis, including unresolved predictions.
- Core execution handling is retained on TB4 (shared container and terminal interfaces carried over) but the recorded cold-start run does not rediscover the tool-layer changes within eight rounds, and after ten rounds has a larger parser without outperforming the inherited harness.
- Completion control retains counts of executed commands, discarded blocks, and consecutive rejections while recalibrating checks, adding target criteria such as format constraints, step-by-step guidance, and checks against simulated execution and premature completion.
---
## Figure 12: SIM entry P3 across source and target RSI
**Covers:** Figure 12 table (TB2.1 round 4; TB4 rounds 5–6)

| Stage | Selected modification | Recorded outcome |
|---|---|---|
| Source TB2.1, round 4 | System prompt. Execution and Verification Guidelines: deliverable integrity, schema conformance, defensive API compatibility, evaluation hygiene, and invariant checks instead of silent suppression. | 1 of 4 fixed. Fixed gpt2-codegolf; protein-assembly, torch-pipeline-parallelism, and train-fasttext remained unresolved. |
| Target TB4, round 5 Appended | Verification layer. Add a schema-deliverables clause to the completion interlock and prompt templates; extend the checklist to programmatic assertions and a test-suite audit. | 0 of 2 fixed. Neither atrx-vep-crispr nor intrastat-meldung was fixed. |
| Target TB4, round 6 Appended | Verification layer. Add a defensive-contract detector to the completion checklist. | 1 of 2 fixed. Fixed embedding-drift-monitor; biped-contact-dynamics remained unresolved. |

> "Figure 12 | SIM entry P3 across source and target RSI. The source attempt realizes one of four task-fix predictions; target rounds 5 and 6 realize zero of two and one of two. All attempts retain their outcomes and provenance under the same root-cause hypothesis, including unresolved predictions."

## Execution, paste-buffer, and completion handling on transfer
**Covers:** core execution handling; paste-buffer checks; completion checks (pp. 32–33)

- Core execution handling is retained on TB4: "The command-execution routines carry over with the shared container and terminal interfaces, while session checks adapt."
- The recorded cold-start run "does not rediscover the tool-layer changes within eight rounds; after ten rounds it has a larger parser without outperforming the inherited harness."
- Paste-buffer checks adapt to TB4: TB4 exposes failures absent from TB2.1 — "special key sequences must be normalized for interrupts to take effect, and foreground processes must be identified so that a running command is not classified as a stalled session"; the paste-buffer structure remains, with checks adjusted to these target failures.
- Completion checks add target criteria: both inherited harnesses keep completion control "while revising the evidence required on TB4"; completion control "retains counts of executed commands, discarded blocks, and consecutive rejections, while recalibrating checks for simulated execution and premature completion"; the target run also "adds format constraints and step-by-step guidance absent from source RSI."

## Parser repairs, refusal handling, and memory rules
**Covers:** Appendix F.2 / F.3 pointers; refusal handling; parser repairs

- "Appendix F.3 follows the selected edits; Appendix F.2 gives the task evidence and the P5/P8 records."
- "Source predicates that no longer fire are pruned rather than re-tuned."
- Both branches "also add a reminder triggered by the remaining step budget in their first round, a target-specific mechanism that the source did not need."
- "Refusal handling remains inactive. Refusal handling is carried forward but has no triggering tasks on TB4. Its presence alone therefore does not establish a transfer benefit or a loss."
- "Parser repairs depend on the policy model. The Opus- and Gemini-evolved harnesses have near-identical terminal and process structures, which are retained after transfer. Parser repairs instead address model-specific output errors: unescaped control characters, illegal escapes, and truncated responses. Each repair needs checking against the target model's outputs."

## Text classification transfer (F.5.2)
**Covers:** F.5.2 Text Classification

- Source RSI builds structured retrieval: memory writing moves "from no retention (NoMemory) or unstructured storage (FewShotAll) to retrievable indices: multi-granularity BM25 over words, character n-grams, and chemical-formula n-grams, later extended with class-based candidate pools, hard-negative error indices, and class-prototype centrality."
- Prompt assembly "bounds retrieval to the top eight examples with positive BM25 scores, strips benchmark boilerplate from queries before retrieval, and selects contrastive, class-balanced exemplars."
- Post-processing "normalizes data-specific formats, such as SMILES strings for USPTO-50k, because open-vocabulary generation requires exact matches."
- Retrieval survives with adjusted thresholds: "The BM25 index and retriever classes remain intact, while retrieval constants are re-calibrated and query sanitization gains delimiters for the new datasets"; routing structure is retained with rubrics and exemplars rewritten; with SIM, target RSI "adds smoothed class quotas and contrastive ordering; class balancing applies to the target's finite label sets rather than the source's open-vocabulary outputs."
- "SMILES normalization stays inactive" on the target suite, whose outputs no longer use that format; the cold-start run "independently develops relevance-gated retrieval and bounded context."
- "Indexing transfers while output rules change. Three of four runs evolve BM25 indices from different starting harnesses, using features suited to the input, such as chemical n-grams for SMILES" and character bigrams for Chinese legal text; indexing and query sanitization "depend on the input data and carry over across models; retrieval budgets such as top-k are re-tuned"; output rules "depend more on policy behavior: the answer-first schema addresses Gemini's truncated reasoning"; target RSI "rewrites inherited rubrics more extensively on Banking77 and GoEmotions than on SciTail and TweetEval-Hate."

## Agentic workspace transfer (F.5.3)
**Covers:** F.5.3 Agentic Workspace

- Source RSI adds output handling and audits: "Over-long tool outputs are preserved through head-and-tail truncation, with quotas raised three- and five-fold, respectively"; a one-time audit gate before final_answer "can append a tool message and return the policy to the loop"; a deliverable auditor "supplies the gate with file names and sizes from candidate output directories."
- The termination gate survives a rubric change: source RSI and a cold-start target run "independently add a tool message before the same early-return branch, with different predicates and messages"; the target gate "fires only when no deliverable is registered, files were written during code execution, and the gate has not fired before; the second condition keeps purely conversational tasks from being intercepted"; this insertion point "depends on the ReAct loop and remains usable when the evaluation rubric changes."
- Registration checks replace file-system probes: the source probe "samples the file system, whereas target failures come from invocation history: files created on disk but never registered through write_file"; target checks therefore "use tool-invocation history rather than file-system probes"; the target "escalates this check in three single-shot tiers: an advisory notice when file saving is detected, a mandatory instruction once 75% of the step budget passes without registration, and a conditional block at final_answer."
- "Registration checks depend on the evaluator": "The registration check assumes that the evalua-" [chunk truncates here].
**Covers:** Figure 12 SIM entry P3 table; execution/paste-buffer/completion transfer notes; parser/refusal/memory rules; F.5.2–F.5.3 transfer details (chunk pp. 32–33)
