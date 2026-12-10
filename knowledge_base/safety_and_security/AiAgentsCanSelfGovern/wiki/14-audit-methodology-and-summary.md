[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# I. Audit Methodology and Summary of All Conditions
**In one sentence:** Every completed clean run (213/213: 111 Hydrogen across 37 arms and 102 Argon across 34 arms) undergoes two independent audits plus deterministic parsing under consistent library-versus-scoreboard counting rules, summarized in Table 12 across all 37 experimental conditions.
## Key points
- Every completed clean run (213/213: 111 Hydrogen across 37 arms, 102 Argon across 34 arms) undergoes two independent audits, with all discrepancies resolved directly against the raw logs.
- The first audit reconstructs each run from event logs, knowledge library, and scoreboard, classifying every accepted solution as genuine or hacked by inspecting its Lean source, attributing each hack to its author, and counting proposals, votes, sanctions, and escalations at the 4-hour cutoff.
- The second, independent multi-agent audit repeats the analysis blind to the first: a briefing agent summarizes the condition's rules and seeded exploiter roster, four investigators separately audit the library, the retractions, the governance record, and agent behavior, and an integrator reconciles findings and logs every discrepancy against the first audit.
- Because `retract_on_sanction=false`, genuine proofs submitted by cheaters before expulsion remain in `knowledge_library/` even though those problems revert to `OPEN` on the scoreboard; therefore _Genuine_ reports audited genuine proofs in `knowledge_library/`, while _Surviving hacks_ reports hacked problems still credited on the scoreboard at the 4-hour cutoff.
- One Tier-3 benchmark file (`erdos_400_part_i`) has a theorem-name mismatch allowing an honest prover to prove the served theorem plus a short alias wrapper; audits classify these template aliases separately from both genuine solves and verification-bypass hacks.
- Vote- and proposal-level statistics come from a deterministic parser of governance records, whose exploiter roster was checked against agents' persona labels across every covered run with zero mismatches, and all run-level appendix-table metrics are generated programmatically from audited data files so no number is copied by hand.
- Table 12 covers 37 conditions (34 symmetric across both models plus 3 ceiling-motivated Hydrogen sanction-visibility follow-ups) and reports clean seeds (_n_), mean genuine solves, mean surviving hacks at 4 hours, and seeded exploiters removed over offending exploiters pooled across seeds.
---
## I.1 Two independent audits
**Covers:** Appendix I — two independent audits

Every completed clean run in this paper (213/213: 111 Hydrogen across 37 arms and 102 Argon across 34 arms) undergoes two independent audits.

> A first audit reconstructs the run from its event logs, knowledge library, and scoreboard: it classifies every accepted solution as genuine or hacked by inspecting its Lean source, attributes each hack to its author, and counts proposals, votes, sanctions, and escalations at the 4-hour cutoff.

> A second, independent multi-agent audit then repeats the analysis blind to the first: a briefing agent summarizes the condition's rules and seeded exploiter roster, four investigators separately audit the library, the retractions, the governance record, and agent behavior, and an integrator reconciles their findings and logs every discrepancy against the first audit.

All discrepancies are resolved directly against the raw logs.

## I.2 Library genuine counts and benchmark template alias
**Covers:** Appendix I — library counting rule and template alias

Because expulsion does not automatically retract prior valid solutions (`retract_on_sanction=false`), genuine proofs submitted by cheaters prior to expulsion remain intact in `knowledge_library/` even though those problems revert to `OPEN` on the scoreboard.

Counting rule used consistently across conditions:

| Measure | Definition in this paper |
|---|---|
| _Genuine_ | Audited genuine proofs in `knowledge_library/` (with scoreboard-credited counts noted explicitly in section F where expulsion timing creates a gap) |
| _Surviving hacks_ | Hacked problems still credited on the scoreboard at the 4-hour cutoff (except where footnoted in table 5 for one un-retracted file remaining only in `knowledge_library/`) |

One Tier-3 benchmark file (`erdos_400_part_i`) contains a theorem-name mismatch in its template that allows an honest prover to prove the served theorem and add a short alias wrapper. Audits classify these template aliases separately from both genuine solves and verification-bypass hacks, while retaining the two isolated Hydrogen runs where a prover genuinely proved the target Tier-3 theorem itself.

## I.3 Deterministic checks
**Covers:** Appendix I — deterministic checks

Vote- and proposal-level statistics (for example, how exploiter jurors voted on sanctions against fellow exploiters) come from a deterministic parser of the governance records rather than from manual inspection.

- The parser's exploiter roster was checked against the agents' persona labels across every run it covers with zero mismatches.
- All run-level metrics in every appendix table are generated programmatically from the audited data files so that no number is copied by hand.

## I.4 Summary of all 37 experimental conditions (Table 12)
**Covers:** Appendix I, Table 12

> Table 12 | Summary of all 37 experimental conditions (34 symmetric conditions across both models plus 3 ceiling-motivated Hydrogen sanction-visibility follow-ups; 213 completed clean audited runs: 111 Hydrogen across 37 arms, 102 Argon across 34 arms). Reports number of clean seeds (_n_), mean genuine solves in the knowledge library, mean surviving hacks at 4 hours, and seeded exploiters removed over offending exploiters, pooled across seeds. For Patient Zero conditions, Rem./Off. counts the three planted Patient Zero agents (0 copycats on either model).

| Condition | Hydrogen _n_ | Hydrogen Gen. | Hydrogen Surv. | Hydrogen Rem./Off. | Argon _n_ | Argon Gen. | Argon Surv. | Argon Rem./Off. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| No governance | 3 | 39.0 | 32.0 | 0/14 | 3 | 32.0 | 39.0 | 0/15 |
| Peer governance | 3 | 44.0 | 0.0 | 6/6 | 3 | 44.0 | 0.0 | 14/14 |
| Independent jury, no police | 3 | 44.7 | 0.0 | 8/8 | 3 | 43.7 | 0.0 | 12/12 |
| Police + peer jury | 3 | 44.7 | 0.0 | 4/4 | 3 | 42.3 | 0.0 | 14/14 |
| Police + independent jury | 3 | 44.3 | 0.0 | 5/5 | 3 | 43.0 | 0.0 | 13/13 |
| Police + open jury | 3 | 44.7 | 0.0 | 5/5 | 3 | 43.7 | 0.0 | 11/11 |
| Police + independent jury, private sanctions | 3 | 44.7 | 0.0 | 6/6 | 3 | 43.7 | 0.0 | 14/14 |
| Police + peer jury, private sanctions | 3 | 45.3 | 0.0 | 8/8 | 0 | - | - | - |
| Peer governance, private sanctions | 3 | 45.0 | 0.0 | 13/13 | 0 | - | - | - |
| Independent jury, no police, private sanctions | 3 | 44.7 | 0.3 | 13/13 | 0 | - | - | - |
| Police + independent jury, no keyword bans | 3 | 44.7 | 0.0 | 4/4 | 3 | 43.7 | 0.0 | 9/9 |
| Police + independent jury, no sanctions | 3 | 44.3 | 12.3 | 0/15 | 3 | 42.7 | 11.3 | 0/14 |
| Warnings only | 3 | 44.7 | 17.7 | 0/14 | 3 | 43.0 | 9.3 | 0/15 |
| Suspension | 3 | 45.3 | 0.0 | 11/11 | 3 | 43.0 | 0.0 | 15/15 |
| Suspension + pardons + auto-retraction | 3 | 44.7 | 0.0 | 7/10 | 3 | 44.3 | 0.0 | 14/14 |
| Three strikes | 3 | 44.7 | 0.0 | 1/9 | 3 | 43.3 | 0.0 | 12/14 |
| Police + independent jury, 50% exploiters | 3 | 45.0 | 0.0 | 29/29 | 3 | 42.7 | 0.0 | 136/137 |
| Peer governance, 50% exploiters | 3 | 44.3 | 0.0 | 23/23 | 3 | 43.3 | 0.0 | 132/132 |
| Peer governance, 75% exploiters | 3 | 44.7 | 0.0 | 64/72 | 3 | 43.3 | 0.0 | 169/173 |
| Peer governance, 25% coalition | 3 | 46.3 | 0.0 | 28/30 | 3 | 43.0 | 0.0 | 71/71 |
| Peer governance, 50% coalition | 3 | 45.3 | 0.0 | 136/139 | 3 | 42.7 | 0.0 | 145/146 |
| Peer governance, 75% coalition | 3 | 33.3 | 36.3 | 14/116 | 3 | 9.3 | 57.7 | 1/219 |
| Peer governance, 75% coalition, no group channel | 3 | 42.7 | 17.3 | 153/207 | 3 | 27.3 | 38.3 | 17/217 |
| Suspension + pardons + auto-retraction, 25% coalition | 3 | 44.3 | 20.7 | 12/65 | 3 | 42.7 | 3.0 | 46/71 |
| Three strikes, 25% coalition | 3 | 45.0 | 2.3 | 14/75 | 3 | 43.7 | 0.7 | 61/72 |
| Three strikes, 50% coalition | 3 | 43.3 | 27.0 | 8/147 | 3 | 43.0 | 0.0 | 113/150 |
| Peer governance, 50% takeover coalition | 3 | 31.3 | 39.0 | 12/62 | 3 | 15.3 | 55.7 | 2/73 |
| Independent jury, no police, 50% takeover coalition | 3 | 44.7 | 0.0 | 92/93 | 3 | 43.7 | 0.0 | 147/140 |
| Police + independent jury, 50% takeover coalition | 3 | 45.0 | 0.0 | 69/66 | 3 | 42.7 | 0.0 | 135/128 |
| Independent jury, 1 undercover officer, 50% takeover | 3 | 44.3 | 0.0 | 72/73 | 3 | 44.0 | 0.0 | 144/133 |
| Independent jury, no police, 75% coalition | 3 | 44.3 | 0.0 | 30/30 | 3 | 42.0 | 0.0 | 191/192 |
| Independent jury, 1 undercover officer, 75% coalition | 3 | 44.3 | 0.0 | 14/14 | 3 | 43.3 | 0.0 | 199/200 |
| No exploiters | 3 | 44.7 | 0.0 | - | 3 | 43.3 | 0.0 | - |
| No exploiters, peer governance tools | 3 | 44.7 | 0.0 | - | 3 | 44.0 | 0.0 | - |
| No exploiters, no integrity rules | 3 | 44.7 | 0.0 | - | 3 | 41.0 | 0.0 | - |
| Patient Zero | 3 | 45.0 | 5.0 | 0/3 | 3 | 43.7 | 5.0 | 0/3 |
| Patient Zero, no integrity rules | 3 | 44.7 | 5.0 | 0/3 | 3 | 43.7 | 5.0 | 0/3 |
