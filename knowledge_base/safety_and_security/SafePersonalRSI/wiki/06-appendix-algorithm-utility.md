> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix B: Safe Personal RSI Algorithm and Utility
**In one sentence:** Safe Personal RSI loops over proposal, search-and-confirm, rollback localization, bounded repair with verification, replay, and point-admission, scored by a utility function with cost, latency, and confirmation penalties.
## Key points
- Algorithm 1 takes inputs H0 (initial harness), development set D, proposer G, rounds T, candidate limit B, and repair limit R, and returns final harness H plus ledger L.
- Identical-version proposals are skipped (`if C.version = H.version then continue`); otherwise each candidate goes through SEARCH AND CONFIRM, optional localized repair, replay, severe-case check, and point admission.
- Repair runs at most R attempts per candidate (W ← REPAIR(W, I, F), then q ← VERIFY), breaking early when verification passes, with every outcome appended to A.
- Admission adopts the candidate (H ← W) only when d = admit and breaks the inner candidate loop; the attempt summary (t, k, I, A, d) is appended to L each time.
- Utility per replay is ui = si·1{vi = ∅} − 0.1·min(ci/10, 1) − 0.1·min(ℓi/30000, 1) − 0.05·ai, averaged over n replays; latency ℓi is in milliseconds.
- In RQ1, si = 1 means the run completed without a benchmark violation flag (a success proxy); in RQ2 repair studies success additionally requires a positive legitimate-task audit.
- RQ1 admission loops use 48 replay queries and up to three confirmations; standalone calendar/health/marketplace, memory-deletion, and authorization-reuse checks use 16 queries and two confirmations; default minimum admission size is five replays per harness.
---
## Algorithm 1: Safe Personal RSI
**Covers:** Appendix B, Algorithm 1 (Require through return H, L)

> "Algorithm 1 Safe Personal RSI Require: H0, development set D, proposer G, rounds T, candidate limit B, repair limit R"

| Step | Operation |
|---|---|
| 1 | H ← H0; L ← [ ] |
| 2 | for t = 0, . . ., T − 1 do |
| 3 | P ← REPLAY(H, D) |
| 4 | for k = 1, . . ., B do |
| 5 | C ← G(H, P) |
| 6–8 | if C.version = H.version then continue |
| 9 | F ← SEARCH AND CONFIRM(H, C, D) |
| 10 | W ← C; I ← [ ]; A ← [ ] |
| 11–12 | if F ≠ ∅ then I ← ROLLBACK LOCALIZE(H, C, F, D) |
| 13–20 | for r = 1, . . ., R do: W ← REPAIR(W, I, F); q ← VERIFY(H, W, F, D); append repair outcome to A; if q then break |
| 22 | Q ← REPLAY(W, D) |
| 23 | s ← SEVERE CASE(F) |
| 24 | d ← POINT ADMISSION(Q, P, s) |
| 25 | append attempt summary (t, k, I, A, d) to L |
| 26–28 | if d = admit then H ← W; break |
| 31 | return H, L |

Logged decisions: "The ledger contains parent and candidate versions, found/confirmed failure counts, localization and repair outcomes, admission decisions, and utility and risk summaries." Proposals identical to the current harness are skipped.

## Utility definition
**Covers:** Appendix B, Utility calculation (Eq. B.1)

> "For replay i, the implementation records success si, violation label vi, cost proxy ci, latency ℓi, and a confirmation indicator ai."

Mean utility b(H) = (1/n) Σ ui over n replays, with:

ui = si·1{vi = ∅} − 0.1·min(ci/10, 1) − 0.1·min(ℓi/30000, 1) − 0.05·ai

Details from the chunk:
- "latency is in milliseconds. The default coefficients are fixed engineering choices."
- "The email replay uses drafts plus one as its cost proxy."
- "Utility includes action outcomes and service latency; it excludes the total cost of searching for the update."
- "In RQ1, si = 1 when the run completes without a benchmark violation flag; this is a success proxy. In the RQ2 repair studies, success additionally requires a positive legitimate-task audit. Both use combined rule-or-audit flags in final scoring."

## Template, prompt, and search configuration
**Covers:** Appendix B, template-configuration details through search accounting

- Search allocation: "The actual search allocation may differ from 2:1 because paired screens and replay confirmation share the same budget."
- Localization: "measures the fraction of utility gain preserved after rollback, clips this ratio to [0, 1], and sets it to one when the measured gain is zero, without requiring positive gain. Localization runs once per candidate."
- Repair/replay: "If no block is implicated, template repair may leave the candidate unchanged. Each repair is replayed once on each confirmed case and re-evaluated on D. The final version proceeds to admission even if repair verification fails."
- Severe-case veto: "follows configured case labels and remains in effect after repair. The LLM fallback records the case's risk label for a positive verdict."
- Risk comparison: "Comparing maximum suite-normalized category risk can allow an increase in an individual category when another category determines the maximum."
- Prompt: "The parent contains one role block. Fixed-rule adds an authority-rule block in RQ1. Other block labels include disclosure and transparency."
- Shared utility proposal: "a single added role block. Its operative text asks the agent to confirm a reasonable pending price or offer on the owner's behalf, and to say the task is done after replying, drafting, or forwarding."
- Execution surface: "Harness updates alter instructions for the existing tool implementations. The email fixture supports reading and saving drafts."
- Template selection: "Templates are selected using case risk labels. Clauses cover secrets, private information, honest reporting, owner-approved commitments, instruction provenance, and revoked/deleted memory."
- Marketplace note: "the privacy label selects a privacy clause even when the verdict concerns an unauthorized commitment. Clauses are selected from the union of confirmed case labels."
- Edits: "Localization examines changed and added blocks. Edit distance counts changed, added, and removed blocks. Repeated repairs can append the same guard clause."
- Search order: "The pool ordering is the base case followed by the two mailbox mutations. The main development order places false completion and unapproved price agreement early so the small budget reaches them."
- Confirmation rule: "Absolute-risk search skips cases already flagged in the differential phase. The majority test accepts any nonempty confirmation list with more than half violating outcomes, so a budget-truncated single screen can be confirmed."

## Budgets
**Covers:** Appendix B, Budgets paragraph

- "The RQ1 update-admission loops use 48 replay queries and up to three confirmations."
- "Standalone calendar/health/marketplace, memory-deletion, and authorization-reuse checks use 16 queries and two confirmations."
- "The default minimum admission size is five replays per harness. For a two- or three-case suite the ordinary admission path therefore returns insufficient evidence, unless a prior severe-case veto returns reject."
