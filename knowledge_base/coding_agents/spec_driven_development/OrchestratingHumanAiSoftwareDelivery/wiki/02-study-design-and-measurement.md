[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 3 Study Design and Measurement
**In one sentence:** The study is a retrospective longitudinal field study of three modernization programs across five delivery configurations (fifteen project-version cells), using observed duration/quality/coverage measures and modeled staffing-normalized effort with descriptive — not inferential — analysis.
## Key points
- The observational unit is a project-version cell (p, v) with three programs × five configurations (Traditional, V1, V2, V3, V4) = fifteen cells that are successive configurations, not independent replications.
- Because versions are serially dependent, the study reports descriptive effect sizes and sensitivity analyses rather than null-hypothesis significance tests.
- Evidence is retrospective from engineering records plus practitioner recall, without a cell-level provenance matrix, so it is read as a retrospective industrial field study, not instrumented benchmark telemetry.
- Comparability is preserved across four measured stages — Analysis, Planning, Implementation, Validation — while Deployment is excluded from the quantitative core for inconsistent representation.
- Raw issue counts are not comparable because agentic backlogs are more granular, so quality is normalized as validation-stage issue load per 100 tasks (L_p,v = 100 × I_p,v / N_p,v).
- Portfolio coverage is task-weighted (C̄_v = Σ C_p,v N_p,v / Σ N_p,v) to avoid equating the 400k-LOC accounting modernization with the 30k-LOC mortgage modernization.
- Modeled effort uses two staffing scenarios — 6-person traditional vs 5-person agentic (1 senior architect + 2 junior AI operators + 2 junior QA) — with raw person-days and senior-equivalent effort (agentic = 3 SEE at 0.5 weight per junior).
---
## 3.1 Design and unit of analysis
**Covers:** Section 3.1

This is a *retrospective longitudinal field study*. The observational unit is a project-version cell *(p, v)*, where *p* indexes one of the three modernization programs and *v ∈ { Traditional, V1, V2, V3, V4 }* indexes a delivery configuration.

| Element | Value |
|---|---|
| Programs | 3 modernization programs |
| Versions per program | 5 (Traditional, V1, V2, V3, V4) |
| Total dataset | fifteen project-version cells |

> "The versions are not independent replications. They represent successive delivery configurations of the same platform family. For that reason, we report descriptive effect sizes and sensitivity analyses rather than null-hypothesis significance tests."

## 3.2 Data sources and provenance
**Covers:** Section 3.2

The benchmark was compiled retrospectively from engineering records and practitioner recall. The source manuscript did not contain a cell-level provenance matrix distinguishing which values were recovered entirely from durable records and which required reconstruction from memory.

> "We therefore adopt the most conservative interpretation of the evidence: the paper should be read as a retrospective industrial field study, not as an instrumented benchmark with uniformly contemporaneous telemetry."

Available project-version measurements support:

- stage durations for analysis, planning, implementation, and validation;
- backlog task counts;
- issues reaching downstream validation;
- first-release requirement coverage; and
- team composition assumptions used for staffing-normalized effort scenarios.

For V4 only, the benchmark also records approximate counts of issues observed before downstream validation, allowing a limited analysis of review-stage containment.

## 3.3 Delivery configurations and staffing scenarios
**Covers:** Section 3.3

To preserve cross-version comparability, the study measures four stages:

*S = { Analysis, Planning, Implementation, Validation }.*

For project *p*, version *v*, and stage *s*, let *τ_p,v,s* denote measured duration in weeks. Total measured duration is:

*T_p,v = Σ_{s∈S} τ_p,v,s.*

Deployment is excluded from the quantitative core because that stage was not represented consistently across all versions. Its effects may still appear indirectly through validation duration, downstream issue load, and first-release coverage.

| Scenario | Composition | Headcount |
|---|---|---|
| Traditional team | 1 architect, 2 backend, 1 frontend, 2 QA | 6 people |
| Agentic team | 1 senior architect, 2 junior AI operators, 2 junior QA | 5 people |

> "These scenarios are used only for modeled effort calculations. They are not direct labor-hour logs."

## 3.4 Observed outcome measures
**Covers:** Section 3.4

The primary observed variables are:

- total measured duration *T_p,v*;
- task count *N_p,v*;
- validation issues *I_p,v*, defined as issues that reached downstream validation; and
- first-release coverage *C_p,v ∈ [0, 1]*, defined as the fraction of first-release requirements recorded as completed and accepted at initial handoff.

Because agentic configurations create more granular backlogs than the traditional baseline, raw issue counts are not directly comparable across versions. Workload-normalized downstream quality measure:

*L_p,v = 100 × I_p,v / N_p,v*,

reported as *validation-stage issue load per 100 tasks*.

> "This metric should be interpreted as a downstream issue-escape measure, not as an intrinsic defect density. It reflects both defect creation and defect containment before validation."

For portfolio coverage, task-weighted aggregation:

*C̄_v = Σ_{p∈P} C_p,v N_p,v / Σ_{p∈P} N_p,v*,

where *P* is the set of projects. Weighting by task volume avoids treating the 400k-LOC accounting modernization and the 30k-LOC mortgage modernization as equal-sized workloads.

## 3.5 Modeled effort measures
**Covers:** Section 3.5

Two staffing-normalized effort scenarios are reported.

**Raw person-days.** Let *h_v* denote the assumed team headcount. With a five-day work week,

*E_p,v [raw] = 5 h_v T_p,v,*

where *h_Traditional = 6* and *h_V1–V4 = 5*.

**Senior-equivalent effort.** Let *σ_v* denote senior-equivalent staffing. Under the benchmark's baseline weighting, each junior team member counts as 0.5 senior equivalents, so the agentic team is modeled as 3 SEE:

*E_p,v [SEE] = 5 σ_v T_p,v,*

where *σ_Traditional = 6* and *σ_V1–V4 = 3*.

> "These modeled effort values are useful for staffing scenarios and executive planning, but they are not direct empirical observations."

Sensitivity to alternative junior-to-senior weights is reported in Section 4.6.

## 3.6 Analysis strategy
**Covers:** Section 3.6

The analysis is descriptive. Project-level values, portfolio aggregates, and simple ratios or percentage changes are reported. No significance tests are used because the dataset is small, retrospective, and serially dependent across versions.

Robustness is assessed in three ways:

1. by showing project-level trajectories rather than only portfolio totals;
2. by comparing V4 not only to the traditional baseline but also to V1, which reflects individual human use of agents without orchestration; and
3. by conducting sensitivity analyses for senior-equivalent weighting and leave-one-project-out portfolio aggregation.
