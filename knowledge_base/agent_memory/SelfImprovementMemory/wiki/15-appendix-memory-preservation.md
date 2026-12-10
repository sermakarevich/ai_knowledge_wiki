[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Memory preserves history as harness state
**In one sentence:** SIM preserves the rationale and outcomes behind harness edits (not just the final code) so target RSI can keep inherited gates, read source diagnoses like P5, and extend them instead of re-editing the same gate blindly.
## Key points
- Memory preserves the history as the harness state: P5 records why the source interlock was introduced and P8 records target attempts to assess solution quality, retaining rationale and outcomes beyond the final harness edits.
- Without SIM, the comparison run edits the same gate four times, twice to repair completion deadlocks, and its round-3 rationale misattributes the gate and deadlocks to round 1 although the gate was inherited from source RSI.
- In round 2, the proposer with SIM reads the gate's source entry P5 — which diagnoses premature completion without execution verification — keeps the gate, and adds a "feasible ≠ optimal" check comparing the score against theoretical bounds before declaring completion.
- Later SIM-guided edits add checks of specification parameters and lifecycle state, while the round-4 feasibility-score block (P8) was later changed per §F.2, and rounds 5 and 6 extend P3 per Figure 12.
- SIM entry P3 retains one diagnosis while accumulating evidence from different interventions and settings: source RSI diagnoses internally-correct deliverables violating the external verifier contract, the round-4 source edit adds system-prompt guidance and fixes one of four predicted tasks, and target RSI appends round-5 (schema-deliverables and test-audit extension, zero of two fixed) and round-6 (defensive-contract detector, one of two fixed) attempts under the same diagnosis.
- Figure 11 compares six cross-dataset target gains from the same inherited harness (Figure 3 baseline) and lists selected target rounds 1–9 edits from Terminus-2 (TB2.1→TB4), where "Gate +" adds a check and — marks no selected edit.
- Table 8 summarizes which mechanisms are reused directly, reused with adaptation, inherited and extended, or setting-dependent across coding, text classification, workspace, and engineering domains, noting a retained mechanism can remain inactive.
---
## Memory as harness state (P5, P8)
**Covers:** §F.2 tail – memory preserves history

> "Memory preserves the history as the harness state."
> "P5 preserves why the source interlock was introduced; P8 records the target attempts to assess solution quality, including the blocking attempt that was later changed."
> "Together they retain the rationale and outcomes beyond the edits present in the final harness."
> "Appendix F.2 gives the task-level evidence and memory records behind these revisions."
> "Without SIM, the run edits the same gate four times, twice to repair completion deadlocks. Its round-3 rationale attributes the gate and the deadlocks to round 1, although the gate was inherited from source RSI."

## How SIM guides continuation
**Covers:** §F.3, Figure 11b (completion gate inherited from TB2.1)

> "The SIM run adds target checks to the inherited gate. Figure 11b follows the completion gate inherited from TB2.1. It compares the continuation described in §F.2 with a run from the same harness without SIM."
> "In round 2, the proposer with SIM reads the gate's source entry, P5, which diagnoses premature completion without execution verification."
> "The proposer keeps the gate and asks the agent to compare its score with theoretical bounds before declaring completion: satisfying constraints establishes feasibility, but a better solution may still exist."
> "Later edits add checks of specification parameters and lifecycle [state]."

## How SIM extends an existing record
**Covers:** §F.4, Figure 12 (round-5 and round-6 gate edits)

> "Figure 12 shows the record behind the round-5 and round-6 gate edits in Figure 11b."
> "Source RSI diagnoses a mismatch between internally correct deliverables and the external schema or API contract checked by the verifier."
> "The round-4 source edit adds system-prompt guidance and fixes one of four predicted tasks, leaving three unsolved."
> "Target RSI appends two attempts under the same diagnosis: a schema-deliverables and test-audit extension in round 5, and a defensive-contract detector in round 6. They fix zero of two and one of two predicted tasks, respectively."
> "P3 therefore retains one diagnosis while accumulating evidence from different interventions and settings."

SIM entry P3 (as printed in chunk, policy line included):

> "SIM entry P3 — Policy: Gemini 3.8 Flash"
> "Root cause. A deliverable can be internally correct yet violate the verifier's external contract: schema, coupled attributes, API signature, or split hygiene."

## Figure 11 — target gains and edit histories with and without SIM
**Covers:** Figure 11a (six cross-dataset target gains from Figure 3) + Figure 11b (Terminus-2 TB2.1→TB4, rounds 1–9)

Caption as printed:

> "Figure 11 | Target gains and edit histories with and without SIM. (a) The six cross-dataset target gains from Figure 3, measured from the common source-evolved starting harness. (b) Selected edits in target rounds 1–9 from Terminus-2 (TB2.1→TB4). Both runs inherit the same harness and completion gate. "Gate +" adds a check; — marks no selected edit; round 10 is not listed. The round-4 P8 block was later changed (§F.2); rounds 5 and 6 extend P3 (Figure 12)."

Panel (a) values as printed in the chunk (two bars per row: Without SIM / With SIM; layout garbled in extraction):

- Coding / AHE: +2.43 and +6.67
- Coding / Terminus-2: +0.00 and +2.43
- Text / NoMemory: -0.40 and +2.20
- Text / FewShotAll: +1.20 and +5.00
- Workspace: +10.14 and +12.96
- Engineering: +3.48 and +7.83
- x-axis: Target gain (score points), 0–14

Panel (b) retained-edits table, transcribed verbatim:

| Round | With SIM: same gate + source record | Without SIM: same gate, no record |
|---|---|---|
| R1 | Gate + specification-parameter audit | Gate: stronger error patterns |
| R2 | Gate + feasible ≠ optimal check | Prompt: configuration completeness |
| R3 | tmux transport fix | Gate: fix completion deadlocks |
| R4 | Gate + feasibility-score block (P8) | — |
| R5 | Gate + coupled-field and test-suite audit | Gate: cross-turn test-failure latching |
| R6 | Gate + defensive function contracts | — |
| R7 | Gate + infeasibility flags | Gate: fix latched-error deadlock |
| R8 | — | — |
| R9 | Gate + lifecycle-state check | — |

## What transfers across datasets and models
**Covers:** §F.5 + Table 8 (mechanism reuse)

> "Table 8 summarizes which mechanisms are reused, adapted, or extended, and which depend on the target setting."
> "The domain summaries distinguish recorded changes from conditions that limit reuse; a retained mechanism can remain inactive."
> "They broaden the coding cases to the other domains without treating every mechanism as a separate SIM ablation."
> "Table 8 | Mechanism reuse across datasets and models. The last column includes inactive or removed components as well as assumptions and heuristics that require reassessment in a new setting. A dash means that no mechanism is listed. §F.5.1–§F.5.4 give the supporting cases."

| Domain / shift | Reused directly | Reused with adaptation | Inherited and extended | Setting-dependent |
|---|---|---|---|---|
| Coding Dataset | Shell, terminal, and process layer | Paste-buffer transport (key normalization, foreground detection) | Completion contract, with new target predicates | Source completion predicates; refusal handling (idle) |
| Coding Model | Terminal and process layer; interlock accounting | — | Lifecycle control, with recalibrated interception heuristics | Parser repairs tuned to one model's output |
| Text cls. Dataset | BM25 index and retriever; query sanitization | Top-k, score filter, and class quotas (recalibrated constants) | Multi-template routing skeleton | Data-specific post-processing (SMILES normalization) |
| Text cls. Model | Indexing; query sanitization | Retrieval budgets (re-tuned to model capacity) | Routing skeleton, with rewritten rubrics | Output schema and decoding contract |
| Workspace Dataset | Soft gate before final_answer | Evidence probe (file system → invocation history) | Truncation limits and context budget | Evaluator-specific registration assumption; substring heuristics |
| Workspace Model | System-prompt injection pipeline | Budget-triggered sparse intervention | Rubric taxonomy with counterexamples | Calibrations to one model's failure rate or API schema |
| Engineering Dataset | Central tool-call interception point | Deliverable check → continuous checkpointing | Context buffers and truncation budgets | Prompt guidelines without SIM (reverted) |
| Engineering Model | Deliverable observation layer; re-execution check | Intervention schedules (time and step thresholds) | Composable soft-gate predicates | Intervention intensity; environment-specific bypasses |

## F.5.1 Coding
**Covers:** §F.5.1 (source RSI revisions: execution, parsing, completion)

> "Source RSI revises execution, parsing, and completion."
> "The evolved tool layer retains stdout and stderr after timeouts, checks background processes and their exit codes, recovers misplaced artifacts, and sends long commands through a paste buffer (§F.1)."
> "Terminus-2's parser attempts to repair malformed JSON before rejecting it and detects safety refusals."
> "Completion control requires evidence before accepting a completion claim: AHE's middleware forces continuation when the agent stops without a tool call, and Terminus-2's cross-turn interlock blocks completion after unexecuted [commands]."

**Covers:** Appendix §F.2–F.5.1, Figures 11–12, Table 8 (chunk pp. 29–31); Figure 12 body and §F.5.2–F.5.4 are not in this chunk.
