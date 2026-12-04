> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Task–Skill Structure and Support Coverage
**In one sentence:** Task–skill inventories create sparse within-group support — e.g. BigCodeBench's 86 focal groups have median size three including 29 singletons — which zeroes out within-group selection and limits reusable evidence, while frozen Qwen-Turbo predictors still post prospective success gains on unseen tasks even as ranking falls to chance under natural distribution shift.
## Key points
- All three agents share the audited task IDs and supplied conditions, so the task–skill structure counted once covers every agent; Table 1 lists the task and skill inventories.
- Single-skill families give fixed per-skill support: ToolQA has 100 tasks for each of 13 skills and 130 for one, MedCalc-Bench has 20 tasks per skill, and LogicBench has 40, with analysis groups matching the supplied skills.
- BigCodeBench injects all annotated skills together to form 575 distinct bundles, with 3,140 annotation edges giving each task two to six supplied skills; the edges record membership, not separate skill interventions.
- The 86 BigCodeBench focal analysis groups have median size three including 29 singletons, so a large inventory still offers little support within a particular group and group size limits available support for within-family predictors.
- A singleton has no within-group support after target exclusion and its within-group selection term is exactly zero since its action equals the group's use rate (likewise for any uniform-action group), and eligible neighbors can receive different skill combinations because group membership does not fix the injected bundle.
- SpreadsheetBench uses one shared skill for 274 cell-level and 125 sheet-level tasks, so its two analysis groups distinguish task types rather than different skills.
- Prospective Qwen-Turbo stress tests on unseen/shifted tasks retain success gains over Always-off (+20.00%, +16.21%, +2.00%, +7.00%) but the natural-distribution BigCode panel's AUROC falls to .502, showing improvement over skipping and gain ranking must be assessed separately under shift.
---
## C. Task–skill structure and support coverage
Table 1 lists the task and skill inventories. All three agents share the audited task IDs and supplied conditions, so their task–skill structure is counted once.
**Covers:** Sections C–D (appendix, pp. 21–22)
## Single-skill families
- ToolQA has 100 tasks for each of 13 skills and 130 for one; MedCalc-Bench has 20 tasks per skill and LogicBench has 40.
- Their analysis groups correspond to the supplied skills.
- For the within-family predictors, group size limits the available support.
## Bundles and sparse groups
- BigCodeBench injects all annotated skills together, forming 575 distinct bundles.
- Its 3,140 annotation edges give each task two to six supplied skills; these edges record membership, not separate skill interventions.
- The 86 focal analysis groups have median size three, including 29 singletons.
- Verbatim: "Consequently, a large inventory can still offer little support within a particular group."
- Verbatim on selection: "A singleton has no within-group support after target exclusion. Its within-group selection term is also exactly zero, since its action equals the group's use rate; the same holds for any group whose tasks all receive the same action."
- Small groups therefore limit both reusable evidence and opportunities for within-group selection.
- Group membership also does not fix the entire injected bundle, so eligible neighbors can receive different skill combinations.
- Verbatim: "These features are consistent with the weak within-group results, but the present comparison does not isolate sparsity from bundle heterogeneity or representation."
## One artifact across task types
- SpreadsheetBench uses one shared skill for 274 cell-level and 125 sheet-level tasks.
- The two analysis groups distinguish task types, not different skills.
## Observed help and harm
- As an example, the ToolQA profiles contain 265 helpful and 35 harmful Qwen pairs, and 177 helpful and 86 harmful GLM pairs; the remainder are ties.
- These single-pair observations include execution noise, as discussed in Section A.2.
## D. Generalization stress tests
- These Qwen-Turbo panels evaluate unseen tasks and shifted task mixtures, complementing the main retrospective inventories.
- All predictions were serialized before the corresponding target outcomes were collected.
- They retain their historical configurations, distinct from the current k = 6, zero-threshold main analysis.
- Table 7 distinguishes the target constructions and sequential follow-ups.
- Success gain is the absolute difference between SKILL DELTA and Always-off; tokens saved are relative to Always-on.
| Transfer axis | Known | Target | AUROC | Balanced accuracy | Success gain | Tokens saved |
|---|---|---|---|---|---|---|
| ToolQA, unseen tasks within 8 families | 96 | 160 | .753 | .689 | +20.00% | 3.62% |
| MedCalc, new tasks across 55 families | 440 | 660 | .719 | .667 | +16.21% | 32.35% |
| BigCode, scale follow-up (20/family) | 200 | 150 | .716 | .663 | +2.00% | 64.43% |
| BigCode, natural remaining distribution | 350 | 200 | .502 | .572 | +7.00% | 32.88% |
- Note: Known is the number of paired support tasks used to freeze the predictor; Target is the outcome-unseen audit panel. BigCode scale is a sequential follow-up after a 12-task/family pilot; the natural panel is a later remaining-population extension.
## Frozen predictor settings
- All four panels use question-only text-embedding-3-small vectors and nonnegative-cosine-weighted signed gains.
- ToolQA and MedCalc use same-family k = 3 neighbors, with thresholds 0.25 and 150/440 ≈ 0.341.
- BigCode scale averages all 20 supports per focal family, with threshold 0.105.
- The natural panel uses all 35 supports in an available focal family, otherwise the global 240 nearest supports, with threshold −0.0258794.
- The first three thresholds are the support positive-gain prevalences; the last maximizes leave-one-out balanced accuracy on support tasks, breaking ties toward fewer skill uses.
- Each threshold was fixed before target execution.
## Matched and broader task mixtures
- ToolQA retains the support families; its success gain is positive, while the token-saving interval crosses zero.
- MedCalc changes the task inventory and calculator-family mixture under the same agent.
- Both provide prospective evidence within supported task mixtures.
## Support expansion and distribution shift
- The BigCode scale panel follows a pilot, so its evidence is sequential.
- The natural-distribution extension retains a success gain over Always-off while task-level ranking falls to chance.
- Verbatim: "This shows why improvement over skipping and gain ranking must be assessed separately under shift."
- The archived ToolQA frozen-action re-execution concerns trajectory stability on reused tasks and is kept separate from these new-task panels.
- None of these panels evaluates unseen skills.
**Covers:** Sections C–D (appendix, pp. 21–22)
