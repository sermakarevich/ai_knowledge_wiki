> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# A.3 Deliberation and Low-Cost Validation

**In one sentence:** AutoRL turns independent Proposer diagnoses into a joint recommendation through at most five discussion rounds with Borda voting, CPU check records, and Orchestrator approval, illustrated by a corrected reward-hook fallback and a merged entropy-plus-clipping change.

## Key points

- Each discussion has at most five rounds: Proposers first diagnose the same frozen evidence independently, then critique, combine, and revise or withdraw candidates, with combining requiring agreement from the candidate authors.
- In round 4, Borda scores select at most two finalists; round 5 produces a majority or unanimous recommendation and records dissent, though discussion can end early if all three Proposers explicitly select the same eligible candidate.
- Leaving the recipe unchanged is a valid recommendation, and every candidate must describe observed problem, mechanism, concrete modification, expected effects, implementation conditions, and rollback procedure.
- The Orchestrator approves, rejects, defers, or requests further evidence; an evidence request opens a targeted observation cycle that preserves the original discussion record while the next decision uses newly collected facts.
- Proposers test candidates in CPU workspaces with copies of required source files and authorized training inputs, recording candidate revision, inputs, command, tested behavior, and outputs, with PASS/FAIL/INCONCLUSIVE results and reasons for inapplicable checks.
- In discussion 43 of the GLM-driven Qwen3-4B run, a reward-hook revision removed the truncation penalty but accidentally bypassed the repetition penalty on helper-lookup failure; the fix calls the baseline grader first and undoes only the truncation penalty, taking effect at local training step 154.
- A four-fixture CPU replay from score 1.0 with mock repetition penalty 0.7 shows the revised hook returns 0.3 in both repetition cases versus 1.0 for the original fallback, while non-repetition cases return 1.0 under both hooks.
- Discussion 31 merges two compatible adjustments — Tuner entropy coefficient 0.001 and Innovator upper clipping 0.20 to 0.28 — into one plan effective at local step 141, while the Orchestrator rejects discussion 1's unanimous entropy recommendation because evaluation and early training signals are still improving.

---

## From independent proposals to a recommendation

**Covers:** A.3 Deliberation and Low-Cost Validation (discussion protocol)

- "A discussion has at most five rounds. The Proposers first diagnose the same frozen evidence independently and submit candidates."
- "They then critique the candidates, propose combinations, and revise or withdraw their submissions. Combining proposals requires agreement from their authors."
- "In round 4, Borda scores [Zwicker, 2016] select at most two finalists. Round 5 produces a majority or unanimous recommendation and records dissent."
- "Discussion can end after an earlier round if all three Proposers explicitly select the same eligible candidate."
- "Leaving the recipe unchanged is also a valid recommendation."
- Candidate contents: "the observed problem, mechanism, concrete modification, expected effects, implementation conditions, and rollback procedure."
- "The Orchestrator then approves, rejects, defers, or requests further evidence."
- "A request for evidence opens a targeted observation cycle, allowing the next decision to use newly collected facts while preserving the original discussion record."

## Checks within deliberation

**Covers:** A.3 low-cost CPU validation checks

- "Proposers test candidates in CPU workspaces containing copies of the required source files and authorized training inputs."
- "Each check records the candidate revision, inputs, command, tested behavior, and outputs."
- "Successful and failed executions receive PASS and FAIL results. Timeouts and unavailable dependencies are marked INCONCLUSIVE; an inapplicable check includes a reason."
- "Code revisions receive separate check records, and newly gathered evidence is shared at the next round boundary."
- "These checks examine implementation behavior before deployment, while subsequent training supplies performance feedback."

## A reward-hook revision and CPU replay (Table 6)

**Covers:** A.3 discussion 43 example and replay fixtures

- "In discussion 43 of the GLM-driven Qwen3-4B run, a proposed reward hook removed the truncation penalty but accidentally bypassed the existing repetition penalty when a helper lookup failed."
- "The Reviewer traced the fallback path, and the Tuner changed the hook to call the baseline grader before undoing only the truncation penalty."
- "The corrected hook took effect at local training step 154."
- "We replayed the archived hooks after the run using four synthetic fixtures and a mock baseline grader (Table 6)."
- "Starting from score 1.0, the mock grader subtracts 0.7 for repetition. The revised hook preserves this penalty in both repetition cases, returning 0.3 as intended; the original fallback incorrectly returns 1.0. Cases without repetition return 1.0 under both hooks."
- "Table 6: CPU replay of the reward-hook fallback. The input score is 1.0 and the mock repetition penalty is 0.7. The intended change removes truncation penalties while preserving repetition penalties."

| Fixture | Initial hook | Revised hook | Expected |
|---|---|---|---|
| Neither penalty | 1.0 | 1.0 | 1.0 |
| Repetition only | 1.0 | 0.3 | 0.3 |
| Truncation only | 1.0 | 1.0 | 1.0 |
| Both penalties | 1.0 | 0.3 | 0.3 |

## Complementary proposals and independent review

**Covers:** A.3 discussion 31 merge and Orchestrator rejections

- "Discussion 31 combines two compatible adjustments. The Tuner proposes an entropy coefficient of 0.001, and the Innovator proposes increasing the upper clipping allowance from 0.20 to 0.28."
- "After the Reviewer identifies that both settings belong to the same loss object, the authors merge the candidates in round 3."
- "Both changes take effect online at local step 141."
- "In contrast, the Orchestrator rejects discussion 1's unanimous entropy recommendation because evaluation and early training signals are still improving."
- "For discussions 31 and 43, missing publication metadata blocked formal finalization, and the Orchestrator reviewed the recommendations directly before execution."

**Covers:** chunk 11-a-3-deliberation-and-low-cost-validation-from.md lines 1–42 (A.3 only; A.4–A.5 material in the same chunk file belongs to other pages)
