[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Threats to Validity and Scope Conditions
**In one sentence:** The large V4 gains reported across three modernization programs must be read as descriptive, practically important but non-causal signals constrained by retrospective provenance, single-organization scope, evolving delivery configurations, shifting task granularity, escape-only quality metrics, and scenario-dependent effort models, with an explicit executive conflict of interest.
## Key points
- Retrospective reconstruction without a cell-by-cell provenance table means some measurements may be more durable than others, affecting interpretability and uncertainty rather than the arithmetic of the reported tables.
- All three programs come from one organization and one platform family, so results may reflect organization-specific practices, review culture, or project mix, and external validity is limited.
- Versions are successive delivery configurations rather than isolated ablations, so improvements may reflect cumulative workflow learning, integration, or model/prompt changes, supporting platform-evolution evaluation but not component-level attribution.
- Agentic configurations produce more granular backlogs (e.g., Bank 400 to 800 tasks; ACAS 2,500 to 4,500; Mortgage 300 to 550), and per-100-task normalization only partially addresses non-equivalence of tasks across configurations.
- The quality metric counts issues reaching validation (defect escape to validation), not total defects, and V4's repository-native review likely diverts some issues out of that channel — operationally valuable but not total defect generation.
- First-release coverage captures what ships at initial handoff, not post-release convergence, maintainability, or total lifecycle cost.
- Raw person-days and SEE-days are derived from staffing assumptions rather than direct labor-hour logs, so sensitivity analysis reduces but does not eliminate that limitation.
- Both authors hold executive roles at Taller Technologies, the company that developed Chiron, with no independent external audit or blinded adjudication; the paper is to be read as an industrial field report with explicit disclosure.
---
## Threats to validity and scope conditions
**Covers:** Section 6

The chunk states: "The principal threats to validity are structural rather than cosmetic, and they should be taken seriously."

- **Retrospective reconstruction and provenance heterogeneity.** The benchmark was compiled retrospectively from engineering records and practitioner recall; without a cell-by-cell provenance table, some measurements may be more durable than others, affecting interpretability and uncertainty, not table arithmetic.
- **Single-organization setting and project selection.** All three programs come from one organization and one platform family; results may reflect organization-specific engineering practices, review culture, or project mix, so external validity is limited.
- **Longitudinal platform evolution.** Versions are successive delivery configurations, not isolated ablations; improvements may reflect cumulative workflow learning, improved integration, or changes in underlying models and prompts — appropriate for evaluating platform evolution, not component-level attribution.
- **Task-granularity denominator drift.** Agentic configurations produce more granular backlogs than the traditional baseline; the issue-load metric (per 100 tasks) partially normalizes this, but a task in one configuration is not necessarily semantically equivalent to one in another.
- **Observed downstream issues are not total defects.** The metric counts issues reaching validation; V4's repository-native review likely diverts some issues out of that channel, so it captures "defect escape to validation rather than total defect generation."
- **Coverage is a release-readiness metric.** First-release coverage captures what ships at initial handoff, not post-release convergence, maintainability, or total lifecycle cost.
- **Modeled effort is scenario-dependent.** Raw person-days and SEE-days derive from staffing assumptions rather than direct labor-hour logs; sensitivity analysis reduces but does not eliminate that limitation.

## Conflict of interest and author positionality
**Covers:** Section 7

Both authors hold executive roles at Taller Technologies, the company that developed Chiron, creating "clear incentives toward favorable interpretation." Mitigations reported in the chunk: reporting all project-version tables available in the source material, separating observed from modeled metrics, avoiding causal language, and including sensitivity analyses. The chunk states: "No independent external audit or blinded adjudication was performed in the present study. Readers should interpret the paper as an industrial field report with explicit conflict-of-interest disclosure."

## Conclusion
**Covers:** Section 8

The paper reports "a retrospective longitudinal field study of an industrial human-AI software delivery platform across three real modernization programs and five delivery configurations." Its core claim is that "the largest gains appear when agents are embedded in a structured delivery workflow that combines decomposition, acceptance-criteria validation, repository-native review, and hybrid human-agent execution," not merely faster local coding.

Within the observed portfolio, the mature V4 configuration is associated with shorter measured delivery time, lower downstream validation-stage issue load, higher first-release coverage, and lower modeled staffing burden than both the traditional baseline and the early tool-centric agentic configuration V1 — "large enough to be practically important even under a conservative descriptive interpretation."

The stated caveat: "retrospective provenance, single-organization scope, changing task granularity, and the absence of post-release defect data all constrain what can be claimed," but "do not erase the central empirical signal." If replicated with stronger instrumentation and broader coverage, the findings would support evaluating "orchestrated delivery systems" rather than "isolated code-generation events."

## Complete benchmark tables
**Covers:** Appendix A, Tables 6–9

Table 6 — Bank application benchmark across delivery configurations (Analysis, Planning, Impl., Val., Total, Tasks, Issues, Coverage):

| Version | Analysis | Planning | Impl. | Val. | Total | Tasks | Issues | Coverage |
|---|---|---|---|---|---|---|---|---|
| Traditional | 2.0 | 2.0 | 4.0 | 2.0 | 10.0 | 400 | 35 | 80% |
| V1 | 1.0 | 0.4 | 3.0 | 3.0 | 7.4 | 800 | 80 | 55% |
| V2 | 0.8 | 0.4 | 2.5 | 3.0 | 6.7 | 800 | 76 | 60% |
| V3 | 0.6 | 0.3 | 1.5 | 1.5 | 3.9 | 800 | 40 | 85% |
| V4 | 0.2 | 0.2 | 1.0 | 1.0 | 2.4 | 800 | 20 | 90% |

Table 7 — ACAS accounting benchmark across delivery configurations:

| Version | Analysis | Planning | Impl. | Val. | Total | Tasks | Issues | Coverage |
|---|---|---|---|---|---|---|---|---|
| Traditional | 5.0 | 3.0 | 8.0 | 4.0 | 20.0 | 2500 | 200 | 75% |
| V1 | 2.5 | 1.0 | 6.0 | 7.0 | 16.5 | 4500 | 380 | 50% |
| V2 | 2.2 | 0.9 | 5.2 | 7.0 | 15.3 | 4500 | 360 | 55% |
| V3 | 1.5 | 0.6 | 3.2 | 2.0 | 7.3 | 4500 | 180 | 82% |
| V4 | 0.8 | 0.6 | 2.0 | 1.5 | 4.9 | 4500 | 90 | 90% |

Table 8 — Mortgage application benchmark across delivery configurations:

| Version | Analysis | Planning | Impl. | Val. | Total | Tasks | Issues | Coverage |
|---|---|---|---|---|---|---|---|---|
| Traditional | 1.5 | 1.0 | 2.0 | 1.5 | 6.0 | 300 | 22 | 90% |
| V1 | 0.8 | 0.4 | 1.5 | 2.0 | 4.7 | 550 | 45 | 70% |
| V2 | 0.7 | 0.4 | 1.3 | 2.0 | 4.4 | 550 | 42 | 75% |
| V3 | 0.4 | 0.2 | 1.0 | 1.0 | 2.6 | 550 | 25 | 92% |
| V4 | 0.2 | 0.2 | 0.8 | 0.8 | 2.0 | 550 | 12 | 95% |

Table 9 — Modeled effort and observed validation-stage issue load by project and version (Raw person-days, SEE-days, Issue load / 100 tasks):

| Project | Version | Raw person-days | SEE-days | Issue load / 100 tasks |
|---|---|---|---|---|
| Bank | Traditional | 300.0 | 300.0 | 8.75 |
| Bank | V1 | 185.0 | 111.0 | 10.00 |
| Bank | V2 | 167.5 | 100.5 | 9.50 |
| Bank | V3 | 97.5 | 58.5 | 5.00 |
| Bank | V4 | 60.0 | 36.0 | 2.50 |
| ACAS | Traditional | 600.0 | 600.0 | 8.00 |
| ACAS | V1 | 412.5 | 247.5 | 8.44 |
| ACAS | V2 | 382.5 | 229.5 | 8.00 |
| ACAS | V3 | 182.5 | 109.5 | 4.00 |
| ACAS | V4 | 122.5 | 73.5 | 2.00 |
| Mortgage | Traditional | 180.0 | 180.0 | 7.33 |
| Mortgage | V1 | 117.5 | 70.5 | 8.18 |
| Mortgage | V2 | 110.0 | 66.0 | 7.64 |
| Mortgage | V3 | 65.0 | 39.0 | 4.55 |
| Mortgage | V4 | 50.0 | 30.0 | 2.18 |

## Additional robustness and interpretation tables
**Covers:** Appendix B, Tables 10–12

Table 10 — Metric taxonomy used in the paper:

| Metric | Type | Definition | Interpretation caveat |
|---|---|---|---|
| Total duration _T(p,v)_ | Observed | Sum of measured analysis, planning, implementation, and validation durations. | Excludes deployment because that stage was not represented consistently across versions. |
| Task count _N(p,v)_ | Observed | Number of recorded work items in the project backlog for the project-version cell. | Task granularity changes materially across delivery configurations. |
| Validation issues _I(p,v)_ | Observed | Issues reaching downstream validation. | Captures defect escape to validation, not total defects created anywhere in the pipeline. |
| Validation-stage issue load _L(p,v)_ | Derived from observed measures: 100 × _I(p,v)/N(p,v)_, reported as issues per 100 tasks. | Workload-normalized escape metric. | Not equivalent to intrinsic defect density because the denominator is intervention-sensitive. |
| First-release coverage _C(p,v)_ | Observed: fraction of first-release requirements recorded as completed and accepted at initial handoff. | Release-readiness measure. | Sensitive to requirement scoping and adjudication practices. |
| Raw person-days _E(p,v)_ [raw] | Modeled: 5 × _h_ _T(p,v)_ under full-time staffing with _h_ Traditional = 6 and _h_ Agentic = 5. | Scenario-based effort estimate, not directly logged labor-hours. | — |
| SEE-days _E(p,v)_ [SEE] | Modeled: 5 × _σ(v)_ _T(p,v)_ with _σ_ Traditional = 6 and _σ_ Agentic = 3 under the baseline weighting. | Useful for staffing scenarios, but dependent on the chosen junior-to-senior weighting. | — |

Table 11 — Leave-one-project-out sensitivity for the V4 versus traditional portfolio comparison (duration ratio is V4 divided by traditional; issue-load ratio is the same ratio for validation-stage issue load):

| Subset | Duration ratio | Issue-load ratio | Coverage change |
|---|---|---|---|
| All projects | 0.258 | 0.260 | +13.4 pp |
| Exclude Bank | 0.265 | 0.255 | +13.9 pp |
| Exclude ACAS | 0.275 | 0.291 | +7.8 pp |
| Exclude Mortgage | 0.243 | 0.256 | +14.3 pp |

Table 12 — Approximate V4 review containment (pre-review issues are the benchmark's recorded issues observed before downstream validation):

| Project | Pre-review issues | Validation issues | Containment rate |
|---|---|---|---|
| Bank | 40 | 20 | 50.0% |
| ACAS | 188 | 90 | 52.1% |
| Mortgage | 23 | 12 | 47.8% |
