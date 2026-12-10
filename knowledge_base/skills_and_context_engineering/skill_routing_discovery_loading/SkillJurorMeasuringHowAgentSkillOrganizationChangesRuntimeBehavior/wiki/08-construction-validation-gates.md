> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Construction Validation Gates
**In one sentence:** All 88 Baseline and 88 Progressive Disclosure skill variants passed construction, style, behavior, semantic, and Harbor GPT-5.4 audits — with only 3/968 rubric checks requiring human adjudication — and the appendices define the strict-pass, cost, ERU, and layout-supplement rules used to interpret runtime results.
## Key points
- Baseline conversion materialized for all eligible tasks at 88/88 success, and Progressive Disclosure conversion likewise materialized for all eligible tasks at 88/88 success.
- Baseline style audit over 88 tasks found no affected tasks — "No archive, provenance, or style pollution found."
- Baseline behavior diff over 88 reports found no high-risk content loss from Origin to Baseline, and PD behavior diff over 88 reports found no high-risk content loss from Baseline to PD.
- Baseline semantic-drift rubric over 88 skills and PD structural + semantic rubric over 88 skills were both fully validated on evidence review under the drift rubric.
- Harbor GPT-5.4 audit covered 176 variants / 968 items with all items validated after review, including documented packaging-policy review of Baseline boundary cases.
- Only 3/968 policy-aware GPT-5.4 rubric checks required human-in-the-loop adjudication, and all were accepted after documented review when "source scope, helper contracts, trigger intent, and workflow obligations were preserved."
- Strict pass is defined as reward == 1 with per-pass metrics yield-normalized by strict passes, cost computed at GPT-5.4 standard rates (2.50 / 0.25 / 15.00 per 10^6), ERU treated as mechanism evidence only, and the 56-task layout supplement kept out of the 82-task primary estimate.
---
## Construction audit gates (Table 12)
**Covers:** Gate / Scope / Result / Audit interpretation table; Appendix C–E supplement in this chunk.

| Gate | Scope | Result | Audit interpretation |
|---|---|---|---|
| Baseline conversion | 88 tasks | 88/88 success | "Baseline materialized for all eligible tasks." |
| Progressive Disclosure conversion | 88 tasks | 88/88 success | "PD variant materialized for all eligible tasks." |
| Baseline style audit | 88 tasks | No affected tasks | "No archive, provenance, or style pollution found." |
| Baseline behavior diff | 88 reports | No high-risk content loss | "No high-risk behavior-unit loss from Origin to Baseline." |
| PD path hygiene | 88 tasks | All tasks compliant | "Path and support-file hygiene passed after review." |
| PD behavior diff | 88 reports | No high-risk content loss | "No high-risk behavior-unit loss from Baseline to PD." |
| Baseline semantic-drift rubric | 88 skills | All items validated | "Evidence review accepted Baseline semantics under the drift rubric." |
| PD structural + semantic rubric | 88 skills | All items validated | "Evidence review accepted PD structure and semantic preservation under the rubric." |
| Harbor GPT-5.4 audit | 176 variants / 968 items | All items validated after review | "Full audit covered all rubric items. Baseline boundary cases were reviewed under the documented packaging policy." |

> "Table 12: Policy-aware Harbor GPT-5.4 construction audit. Negative checks are cases that required human-in-the-loop adjudication before runtime evaluation."

## Policy-aware GPT-5.4 rubric audit and adjudication
| Audit stage | Scope | Result | Disposition |
|---|---|---|---|
| Policy-aware GPT-5.4 rubric audit | 176 variants / 968 items | 3/968 checks required review | "The final audit covered all Baseline and Progressive Disclosure variants under the documented semantic-preservation and packaging policy." |
| Human-in-the-loop adjudication | 3 negative checks required adjudication | All items validated | "The remaining cases were accepted after documented review when source scope, helper contracts, trigger intent, and workflow obligations were preserved." |

## Metric and Cost Computation (Appendix C)
- "Strict pass is defined as reward == 1. Broad acceptance and partial rewards are retained as diagnostics but are not counted in the main strict-pass numerator."
- "Per-pass metrics divide total resource use across all attempts by the number of strict passes in the same condition. They are yield-normalized resource burdens, not averages over successful trials only."
- Minutes/pass: sum(duration_i / 60000) divided by count(reward_i = 1).
- "Display tokens/pass excludes cached-read tokens" with definition: "display tokens = noncached input + cache creation input + output."
- "The runtime logs record cached-read tokens inside input_tokens" with separation: "noncached input = max(0, input_tokens − cache_creation_input_tokens − cache_read_input_tokens)."
- "Estimated cost is computed using GPT-5.4 standard-rate assumptions" at 2.50 per 10^6 for (noncached input + cache creation input), 0.25 per 10^6 for cache read input, and 15.00 per 10^6 for output; cost/pass is sum(cost_i) divided by count(reward_i = 1).
- "This cache-read separation yields the reported cost/pass values under the stated pricing assumptions."
- "Condition-level strict-pass intervals and paired PD–Baseline deltas are computed over the main 82-task set. The main text reports condition-level 95% half-widths and the paired task-clustered 95% half-width for the PD–Baseline strict-pass delta."

## ERU Protocol and Bridge Audits (Appendix D)
- "The main text defines ERU as the Resource Routing Quality metric."
- Positive labels "require observable use of a resource signal in the current task phase, such as applying a referenced contract, using helper output to patch or validate work, or treating an error signal as a credible blocker diagnosis."
- Negative labels "cover access without consumption, including directory browsing, failed path probes, alias checks, and generic background reads that do not change the local work."
- "Unknown labels are reserved for events whose trajectory context is insufficient to decide consumption."
- "These checks clarify the scope of the ERU and bridge analyses. The current manuscript treats ERU as mechanism evidence and leaves human-grounded reliability estimation to future audit work."
- Bridge schema for RQ4: "resource signal → consumed action → local effect → outcome/efficiency link."

Table 13 — ERU raw counts ("Mean columns divide by all 410 trajectories in each condition. The ERU-rate denominator excludes unknown events."):

| Condition | Traj. | Events | Yes | No | Unk. | ERU rate | Mean events | Mean yes |
|---|---|---|---|---|---|---|---|---|
| Baseline | 410 | 717 | 545 | 172 | 0 | 76.0% | 1.75 | 1.33 |
| Progressive Disclosure | 410 | 1902 | 1609 | 292 | 1 | 84.6% | 4.64 | 3.92 |

Table 14 — ERU-positive trajectory incidence ("Counts are trajectory counts out of 410 in the aggregation."):

| Condition | ≥1 yes traj. | ≥2 yes traj. | ≥5 yes traj. |
|---|---|---|---|
| Baseline | 332/410 | 95/410 | 11/410 |
| Progressive Disclosure | 386/410 | 335/410 | 118/410 |

Table 15 — ERU reliability and boundary checks:

| Audit check | Scope | Result | Claim boundary |
|---|---|---|---|
| Labeling coverage | ERU pass 807/807 non-empty calls | 807/807 | "Supports full-condition ERU coverage for the labeled event set." |
| Boundary-case check | Known routing-boundary cases, recorded checks | Passed | "Checks that ERU-positive labels require observable consumption rather than access-only events." |
| Bridge-example check | Representative bridge boundary cases | Recorded check | "Documents the prompt-slicing boundary used for bridge examples." |
| Human/advisor audit status | Human reliability annotation | Out of scope | "ERU is mechanism evidence; this version reports audit-boundary checks rather than a human-ground-truth reliability rate." |

## Layout Sensitivity and RQ4 Support — Source-Layout Supplement (Appendix E.1)
- "The layout supplement records the secondary diagnostic rows summarized in the RQ2 table. It is not part of the 82-task primary estimate."
- "The first audit view uses broad acceptance on the aligned 56-task multi-Skill subset. In this supplement, Origin and Origin-flat each reach 126/280 broad passes, only +2 over the comparable Baseline, while Progressive Disclosure reaches 141/280."
- "The strict column in Table 16 shows why the main text uses the stricter RQ2 denominator: the source-derived layouts tie the comparable Baseline under strict reward."

Table 16 — "Layout-sensitivity supplement for the aligned 56-task multi-Skill subset. Broad acceptance is retained as a diagnostic view; strict reward remains the RQ2 primary outcome.":

| Condition | Broad pass | Broad rate | Strict pass | Runtime success | Interpretation |
|---|---|---|---|---|---|
| Baseline | 124/280 | 44.3% | 112/280 | 219/280 | "Comparable controlled anchor on the same 56 tasks." |
| Origin | 126/280 | 45.0% | 112/280 | 246/280 | "Original SkillsBench source layout." |
| Origin-flat | 126/280 | 45.0% | 112/280 | 235/280 | "Flattened original source layout." |
| Progressive Disclosure | 141/280 | 50.4% | 126/280 | 228/280 | "Controlled PD layout on the same subset." |

**Covers:** construction validation gates, audit results, and interpretation (chunk 08-gate-scope-result-audit-interpretation-baseline; Table 12 through Appendix E.1 Table 16 in this chunk).
