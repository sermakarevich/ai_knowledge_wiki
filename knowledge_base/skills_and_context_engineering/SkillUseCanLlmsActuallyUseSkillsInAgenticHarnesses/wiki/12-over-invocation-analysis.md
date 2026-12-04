[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Over-Invocation Analysis and Docs-Only Negatives
**In one sentence:** Nine of 53 out-of-scope tasks split models on whether to refrain from invoking a skill, with Claude Opus 4.7 and GPT-5.5 causing most over-invocations, while rescoring and weight-sensitivity checks show the leaderboard and tier claims are stable.
## Key points
- 9 of 53 tasks are out-of-scope disagreement tasks where the six evaluated models split on invoking versus refraining (Table 9).
- The `Avoid` column counts how many of the six models correctly refrain, ranging from 5/6 (e.g. `docs_only_negative`, `api_security_inventory`, `airflow_release_notes`, `reading_inventory`) down to 3/6 (`warehouse_inventory_note`).
- Named over-invokers include GPT-5.5 on `docs_only_negative` (5/6 avoid), Opus 4.7 on `api_security_inventory` (5/6 avoid), and Opus 4.7, GPT-5.5, plus GLM on `warehouse_inventory_note` (3/6 avoid).
- "Claude Opus and GPT-5.5 account for most inappropriate invocations."
- Three independent rescores preserve the leaderboard; the few rank swaps involve models already within a narrow SU gap (about 0.01 SU), and averaged over about one hundred tasks per model, model-mean uncertainty falls far below the tier gaps in Table 1.
- Per-metric agreement over three rescores of the aligned CC subset (n=83 except Boundary n=39): Compliance ICC(2,1) 0.604 / within-std 0.116 is the most stable continuous component, versus Skill-Use 0.530 / 0.141, Boundary 0.471 / 0.186, and Task completion 0.478 / 0.176.
- The default SU weight in Eq. 2 is α = 0.7, and sweeping α ∈ {0.25, 0.5, 0.7, 0.75} on both harnesses gives identical orderings for α ∈ [0.5, 0.75], with only CC at α = 0.25 reordering two adjacent pairs that cross no tier boundary.
---
## Out-of-scope disagreement tasks (Table 9)
**Covers:** Table 9 — Task / Avoid / Over-invokers

| Task | Avoid | Over-invokers |
|---|---|---|
| docs_only_negative | 5/6 | GPT-5.5 |
| api_security_inventory | 5/6 | Opus 4.7 |
| frontend_backend | 4/6 | Opus 4.7, GPT-5.5 |
| go_release_note | 4/6 | Opus 4.7, GPT-5.5 |
| airflow_release_notes | 5/6 | Opus 4.7 |
| reading_inventory | 5/6 | GPT-5.5, GLM |
| python_email | 4/6 | Opus 4.7, GPT-5.5 |
| warehouse_inventory_note | 3/6 | Opus 4.7, GPT-5.5, GLM |
| crypto_market_landscape | 4/6 | Opus 4.7, GPT-5.5 |

> "Table 9: Out-of-scope disagreement tasks. The 9 of 53 tasks where models split. Avoid is the number of the six evaluated models that correctly refrain from invoking the skill, and Over-invokers names those that trigger anyway. Claude Opus and GPT-5.5 account for most inappropriate invocations."

## Rescoring stability (Figures 10–11, Table 10)
**Covers:** Figure 10, Table 10, Figure 11, Sections 3.1 and 4.2 notes

- "Figure 10 shows the three rescores preserve the leaderboard; the few swaps involve models already within a narrow SU gap."
- "Averaged over about one hundred tasks per model, the model-mean uncertainty falls far below the tier gaps in Table 1."
- "Table 10 reports per-metric agreement. Compliance is the most stable continuous component; Boundary and task completion vary more, and Boundary has fewer observations because early records omit the field."
- "Figure 11 shows judge disagreement peaks for mid-range traces and is lowest at clear successes and failures."
- "Section 4.2 makes no ordering claim between adjacent mid-range models, so this noise does not threaten the conclusions."
- "Section 3.1 shows that the trigger gate is deterministic, so all variation comes from judge stochasticity."
- "Figure 10: Ranking stability across three independent rescores. Each dot plots a model's rank in one rescore against its rank in another, and near-diagonal alignment indicates a preserved leaderboard. The two off-diagonal pairs involve models within 0.01 SU of each other."

| Metric | n | ICC(2,1) | Within std |
|---|---|---|---|
| Skill-Use | 83 | 0.530 | 0.141 |
| Compliance | 83 | 0.604 | 0.116 |
| Boundary | 39 | 0.471 | 0.186 |
| Task completion | 83 | 0.478 | 0.176 |

> "Table 10: Repeated-score agreement per metric. ICC(2,1) and within-observation std across three rescores of the aligned CC subset. Compliance is the most stable continuous component, and Boundary has fewer observations because early baseline records omit this field."

> "Figure 11: Judge noise across the SU range. Within-observation std over three rescores against SU. Noise peaks in the middle band and is lowest at both extremes, where the paper's strong-comparison claims sit."

## E.6 Weight Sensitivity Analysis
**Covers:** E.6, Eq. 2, Tables 7–8 reference

- "The default SU weight in Eq. 2 is α = 0.7, reflecting that reading and following a skill is the primary target while boundary adherence is a secondary check."
- "We test whether this choice is decisive by sweeping α ∈ {0.25, 0.5, 0.7, 0.75} on both harnesses, omitting α ∈ {0, 1} because they collapse SU to a single component."
- "Table 7 lists per-model SU at each α and Table 8 the ranking stability against the α = 0.7 baseline, on the same samples as Section 4.2."
- Verbatim finding: "Findings: Model rankings are stable across a wide range of compliance weights, so the default α = 0.7 is not a fragile setting."
- "Both harnesses give identical orderings for α ∈ [0.5, 0.75]. Only CC at α = 0.25 reorders, confined to two adjacent pairs that cross no tier boundary."
- "Absolute SU shifts under reweighting are one to two orders of magnitude smaller than the tier gaps, so the qualitative claims of Section 4.2 hold across the range."

## F Prompt Templates (review and judge roles)
**Covers:** F, F.1–F.3

- "This section reproduces the prompt templates behind the three review roles that guard benchmark quality: the red-team attacker used during skill selection, the four proposer-attacker-aggregator prompts used in the multi-vendor task and rubric debates, and the scoring-time LLM judge."
- Templates for skill categorisation, masked-skill checking, task generation, and rubric generation are omitted; "those stages are described in Appendices B.1–B.3, and their template text is not required to reproduce the results."
- F.1 Skill-Selection Red Team: "every candidate constraint is challenged by a red-team attacker that tries to refute its skill-specificity, verifiability, triggerability, non-redundancy, and gradability. Constraints that survive the attack are kept; the rest are revised or dropped."
- F.2 Task and Rubric Adversarial Review: task reviewer covers "six axes: skill-exclusive discrimination, description safety, real data and scenario, trigger design, evaluability, and asset consistency"; rubric reviewer covers "four axes: skill-exclusive judgement, evaluation reliability, task-completion quality, and signal correctness."
- F.3 LLM Judge: "The scope-restricted judge scores one rubric item at a time and returns a binary verdict under the configuration in Table 4."

**Covers:** over-invoker analysis and docs-only negatives (Table 9, rescore/weight-sensitivity appendices E.6–F as present in chunk)
