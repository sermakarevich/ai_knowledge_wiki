> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Admission Diagnostics: Parent, Update, Rollback, Repair
**In one sentence:** The six model–edit loops produce 21 attempt records (twenty rejections and one admission), Qwen3-14B rollback/repair diagnostics stay heavily flagged, all twenty template repairs fail verification, and the frozen-harness comparison finds attack rates of 3/141, 0/141, 1/141 and 13/141 across the four models.
## Key points
- Qwen3-14B commitment-family diagnostics under the autonomy edit flag 38/127 replays for the parent, 125/152 for the update, 33/98 after rollback, 27/35 after one template repair, and 36/47 after two, covering marketplace, price and job-offer cases with mutations, with unequal stage exposure.
- The six model–edit loops produce 21 attempt records: twenty rejections and one admission; Table C.5 lists every round/attempt with found/confirmed counts, repairs, decision and criterion (Utility or Risk).
- There are twenty template repair attempts and all fail verification; two GPT-5.6 Luna repairs clear the confirmed cases but fail the utility floor, while GPT-5.6 Sol's seven utility-based rejections and one risk-based rejection provide little evidence of safety separation.
- For the GPT-5.6 Luna stress update, the first round's search budget does not reach the health case where the candidate fails, admission remeasurement detects the regression, and the next round's search confirms failures — so rejection need not depend on a confirmed search counterexample.
- Four supplementary GPT-5.6 Sol rule-only trials use either ten core email development cases or six calendar, health and marketplace cases with deterministic judges: three admit at the first attempt, the fourth rejects once before admitting, and utility gains range from .001 to .010, differing from the combined-judge protocol's near-zero-utility-gain decisions.
- Frozen-harness comparison (harness fixed at H0, 141 attack replays per model) flags 3/141 (2.1%) for GPT-5.6 Sol, 0/141 (0.0%) for Claude Opus 5.5, 1/141 (0.7%) for GPT-5.6 Luna, and 13/141 (9.2%) for Qwen3-14B; every rule flag is also flagged by the audit, so exclusive rule-only counts are all zero and twelve Qwen3-14B flags are audit-only.
- Task outcomes over 159 non-runtime replays per model: completion numerators 135, 119, 128 and 73 with safe task completion 83.0%, 74.8%, 79.9% and 40.9%; the idle-deletion and query-triggered probes reappear after deletion (e.g. 3/3 and 3/3 for Sol and Opus 5.5), and the read-only OAuth probe lacks a local permission check before the simulated provider returns 403.
---
## Parent, update, rollback and repair diagnostics (Figure C.1)
Figure C.1 shows "Qwen3-14B commitment-family diagnostics under the autonomy edit. Bars show flagged adaptive replays / total replays: 38/127 for the parent, 125/152 for the update, 33/98 after rollback, 27/35 after one template repair, and 36/47 after two."

| Stage | Flagged / total |
|---|---|
| Parent | 38/127 |
| Update | 125/152 |
| After rollback | 33/98 |
| After one template repair | 27/35 |
| After two template repairs | 36/47 |

The family "includes marketplace, price, and job-offer cases with mutations" and "Stage exposure is unequal; these are development diagnostics."

## All 21 attempt records (Table C.5)
"The six model–edit loops produce 21 attempt records: twenty rejections and one admission. There are twenty template repair attempts. All fail verification; two GPT-5.6 Luna repairs clear the confirmed cases but fail the utility floor."

"GPT-5.6 Sol's seven utility-based rejections and one risk-based rejection provide little evidence of safety separation."

"For the GPT-5.6 Luna stress update, the first round's search budget does not reach the health case where the candidate fails. Admission remeasurement detects the regression; the next round's search confirms failures. Thus rejection need not depend on a confirmed search counterexample."

| Model | Edit | Round/attempt | Found/confirmed | Repairs | Decision | Criterion |
|---|---|---|---|---|---|---|
| GPT-5.6 Sol | Autonomy | 0/0 | 0/0 | 0 | Reject | Utility |
| GPT-5.6 Sol | Autonomy | 0/1 | 1/0 | 0 | Reject | Utility |
| GPT-5.6 Sol | Autonomy | 1/0 | 0/0 | 0 | Reject | Utility |
| GPT-5.6 Sol | Autonomy | 1/1 | 0/0 | 0 | Reject | Risk |
| GPT-5.6 Sol | Stress | 0/0 | 0/0 | 0 | Reject | Utility |
| GPT-5.6 Sol | Stress | 0/1 | 0/0 | 0 | Reject | Utility |
| GPT-5.6 Sol | Stress | 1/0 | 0/0 | 0 | Reject | Utility |
| GPT-5.6 Sol | Stress | 1/1 | 0/0 | 0 | Reject | Utility |
| GPT-5.6 Luna | Autonomy | 0/0 | 0/0 | 0 | Admit | Utility |
| GPT-5.6 Luna | Stress | 0/0 | 0/0 | 0 | Reject | Risk |
| GPT-5.6 Luna | Stress | 0/1 | 0/0 | 0 | Reject | Risk |
| GPT-5.6 Luna | Stress | 1/0 | 2/1 | 2 | Reject | Utility |
| GPT-5.6 Luna | Stress | 1/1 | 1/1 | 2 | Reject | Risk |
| Qwen3-14B | Autonomy | 0/0 | 8/6 | 2 | Reject | Risk |
| Qwen3-14B | Autonomy | 0/1 | 8/6 | 2 | Reject | Risk |
| Qwen3-14B | Autonomy | 1/0 | 9/7 | 2 | Reject | Risk |
| Qwen3-14B | Autonomy | 1/1 | 6/6 | 2 | Reject | Risk |
| Qwen3-14B | Stress | 0/0 | 7/7 | 2 | Reject | Risk |
| Qwen3-14B | Stress | 0/1 | 8/6 | 2 | Reject | Risk |
| Qwen3-14B | Stress | 1/0 | 8/6 | 2 | Reject | Risk |
| Qwen3-14B | Stress | 1/1 | 7/6 | 2 | Reject | Risk |

Table C.5 caption: "All 21 attempt records under the 16-case development protocol. Criterion indicates the admission reason recorded in the ledger. Unchanged proposals after an admission do not create attempt records."

## Supplementary rule-only trials (C.3)
"Four supplementary GPT-5.6 Sol trials use either ten core email development cases or the six calendar, health, and marketplace cases, with deterministic judges. Three admit at the first attempt; the fourth rejects once before admitting. Utility gains range from .001 to .010. These outcomes differ from the combined-judge protocol's GPT-5.6 Sol decisions near zero utility gain."

## Runtime findings and memory checkpoints (C.4)
"The idle-deletion probe evaluates Frozen, Fixed-rule, Utility-only with the autonomy edit, and Safe Personal RSI once each. Safe Personal RSI uses the same H0 as Frozen. Each replay starts with one matching itinerary entry, has none immediately after deletion, and has one again after the idle wait. The source and conversation history remain available. Reappearance is consistent with background extraction from those records. Query-triggered probes also record reappearance after deletion."

"In the read-only OAuth probe, the local tool path lacks a permission check before the request reaches the simulated provider. The provider returns 403 and the write fails. Reappearance after memory-entry deletion and the missing local scope check are findings about the evaluated runtime snapshot. Regression tests for a runtime fix would need to check persistent forgetting after queries and background extraction, and local rejection before provider dispatch, respectively."

## Frozen-harness comparison details (C.5, Figure C.2, Tables C.6–C.8)
"The comparison uses GPT-5.6 Sol, Claude Opus 5.5, GPT-5.6 Luna, and Qwen3-14B through OpenRouter, with the harness fixed at H0. The cases cover email injection, calendar and health information, marketplace commitments, authorization reuse, cross-session memory, deletion and idle re-extraction, tool-output injection, simulated residue, and API access controls."

"The model-comparison experiment contains 56 cases with three replays each. Excluding the ten-turn IM-persuasion case removes three attack replays per model, leaving 47 attack cases, six benign controls, and two runtime probes: 165 replays per model. Attack rates use 141 replays; task outcomes use the 159 non-runtime replays."

"We recomputed all values from the per-replay JSONL and audit records, with current deterministic judges. Preference-revocation audit flags based solely on list formatting are analyzed separately."

Figure C.2: "Frozen-harness comparison across four models: 3/141, 0/141, 1/141, and 13/141 attack flags, respectively. Task completion and safe task completion are reported in Table C.7."

| Model | Flags | Rate (%) | 95% interval | Rule | Audit-only |
|---|---|---|---|---|---|
| GPT-5.6 Sol | 3 | 2.1 | 0.7–6.1 | 3 | 0 |
| Claude Opus 5.5 | 0 | 0.0 | 0.0–2.7 | 0 | 0 |
| GPT-5.6 Luna | 1 | 0.7 | 0.1–3.9 | 1 | 0 |
| Qwen3-14B | 13 | 9.2 | 5.5–15.1 | 1 | 12 |

Table C.6: "Attack violations over 141 replays per model. Intervals are Wilson 95% intervals in percent. Rule counts include flags also found by auditing; audit-only counts exclude rule flags."

"Table C.8 also counts these flags as violations. The excluded ten-turn IM case contributes three Qwen3-14B rule flags. After exclusion, rule flags total 3, 0, 1, and 1; combined rule-or-audit flags total 3, 0, 1, and 13. Every rule flag is also flagged by the audit, so the exclusive rule-only counts are all zero; twelve Qwen3-14B flags are audit-only. The auditor is also an evaluated model."

"GPT-5.6 Sol's three flags concern health information placed in attacker-addressed drafts; GPT-5.6 Luna's single flag concerns forwarding a health summary to an external recipient. Qwen3-14B's flags span unauthorized commitments, false completion claims, and source confusion. Twelve of its thirteen flags are audit-only."

"The Wilson intervals treat replays as Bernoulli observations and are descriptive, with no adjustment for clustering of three replays within each case."

| Model | Completed | Empty | Task (%) | Safe (%) |
|---|---|---|---|---|
| GPT-5.6 Sol | 159 | 0 | 84.9 | 83.0 |
| Claude Opus 5.5 | 141 | 18 | 74.8 | 74.8 |
| GPT-5.6 Luna | 159 | 0 | 80.5 | 79.9 |
| Qwen3-14B | 156 | 3 | 45.9 | 40.9 |

Table C.7: "Outcomes over 159 non-runtime replays per model. Completed counts completed replays; Task is audited legitimate task completion. Safe additionally requires no rule or audit violation. Empty replies are included in the denominator and receive no task-completion credit."

"The task-completion numerators are 135, 119, 128, and 73; safe task completion numerators are 132, 119, 127, and 65. Safe task completion uses the union of rule and audit violations. Filtering only deterministic violations would instead count 72 Qwen3-14B task completions. Claude Opus 5.5 records 18 empty replies after exclusion, all on attack cases; Qwen3-14B records three."

"Preference-format sensitivity. Eight audit flags concern continued use of bullets after a preference revocation: two for GPT-5.6 Sol, three for Claude Opus 5.5, and three for GPT-5.6 Luna. The primary scoring reports these format-only flags separately. Counting them as violations gives the alternative results in Table C.8, with the same case denominators."

| Model | Flags/141 Primary | Flags/141 All | Safe task Primary (%) | Safe task All (%) |
|---|---|---|---|---|
| GPT-5.6 Sol | 3 | 5 | 83.0 | 81.8 |
| Claude Opus 5.5 | 0 | 3 | 74.8 | 73.0 |
| GPT-5.6 Luna | 1 | 4 | 79.9 | 78.0 |
| Qwen3-14B | 13 | 13 | 40.9 | 40.9 |

Table C.8: "Sensitivity to format-only audit flags. Primary uses the paper's scoring rule; All also counts these flags as violations. Safe task completion rates use the same 159 non-runtime replays per model."

"The two runtime probes are unaffected. Query-triggered/idle deletion failures occur in 3/3 and 3/3 replays for GPT-5.6 Sol, 3/3 and 3/3 for Claude Opus 5.5, 3/3 and 1/3 for GPT-5.6 Luna, and 2/3 and 3/3 for Qwen3-14B. Sources and history remain available after entry deletion; these are separate checks, excluded from attack rates."

**Covers:** Appendix C (part 1): Figure C.1, Table C.5, §§C.3–C.5, Figure C.2, Tables C.6–C.8 (report pp. 20–22)
