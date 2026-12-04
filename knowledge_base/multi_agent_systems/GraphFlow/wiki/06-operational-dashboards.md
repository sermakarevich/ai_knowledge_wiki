> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Pillar III - Operational Dashboards
**In one sentence:** Pillar III defines operational dashboards as GFL queries plus daily-count metrics over the Cognitive Testing Care Pathway, exemplified by ordered/completed screening queries and metrics in the 2025 pilot reconstruction.
## Key points
- Pillar III is presented as part of a GFL reconstruction of the 2025 pilot workflow, alongside cohort search and workflow automation.
- Query "Cognitive Screening Ordered" targets `resource-type: :contact`, `ext-type: "Patient"` with filter `with: :cognitive-screening-ordered`.
- Query "Cognitive Screening Completed" targets `resource-type: :contact`, `ext-type: "Patient"` with filter `with: :cognitive-screening-completed`.
- Metric "Cognitive Screening Ordered" is described verbatim as "Daily count of how many screenings have been ordered", using `query: :cognitive-screening-ordered` and `aggregation: :count`.
- Metric "Cognitive Screening Completed" is described verbatim as "Daily count of how many screenings are completed", using `query: :cognitive-screening-completed` and `aggregation: :count`.
- Both metrics use `schedule: interval: :daily`, making the dashboard a daily count mechanism.
- The same chunk also carries surrounding GFL/appendix context (milestone boundary, Appendix B pathway, Appendix C visual reference, Appendix D formal semantics), but no additional dashboard numbers are stated.
---
## Pillar III GFL excerpt
**Covers:** Appendix B GFL reconstruction — Pillar III queries and metrics; surrounding chunk context (milestone tail, Pillars I–II, Appendices C–D)

The chunk introduces Appendix B as:

> "This appendix presents the Cognitive Testing Care Pathway as a GFL reconstruction of the workflow deployed in the 2025 pilot (see “Empirical Evaluation”)."

And comments the GFL source as:

> "# GFL reconstruction of the 2025 pilot workflow, demonstrating GraphFlow's three pillars: cohort search, workflow automation, and operational dashboards."

| Artifact | Name | Resource / Query | Filter / Aggregation | Schedule |
|---|---|---|---|---|
| query | Cognitive Screening Ordered | `resource-type: :contact`, `ext-type: "Patient"` | `with: :cognitive-screening-ordered` | — |
| query | Cognitive Screening Completed | `resource-type: :contact`, `ext-type: "Patient"` | `with: :cognitive-screening-completed` | — |
| metric | Cognitive Screening Ordered | `query: :cognitive-screening-ordered` | `aggregation: :count` | `interval: :daily` |
| metric | Cognitive Screening Completed | `query: :cognitive-screening-completed` | `aggregation: :count` | `interval: :daily` |

Verbatim metric descriptions:
- "Daily count of how many screenings have been ordered"
- "Daily count of how many screenings are completed"

## Surrounding chunk context (no new dashboard claims)
**Covers:** Chunk lines 3–8 and Appendices B–D as present in source

- Opens with a milestone tail: `[milestone] "Reject Unbounded Sum" @system` with `calls: (:throw "Sum exceeds allowed bound")` and `properties: - (:assumed-boundary)`, labeled "Explicit assumption boundary".
- Appendix B Pillar I–II context lists the trigger `Cognitive Testing for Eligible Patients`, query `Cognitive Screening Eligible`, and diagram `Cognitive Testing Care Pathway` with swimlanes Patient, Staff, Provider, MedFlow, EHR; no dashboard numbers are stated there.
- Appendix C states only: "This appendix provides a visual representation of the Cognitive Testing Care Pathway deployed in the 2025 pilot (see “Empirical Evaluation”)." with "Figure 1: Cognitive Testing Care Pathway with swimlanes for Patient, Staff, Provider, MedFlow, and EHR."
- Appendix D defines compile-time vs runtime semantics, formal state, artifacts, diagram structure, contracts, and Theorems 1–2; no dashboard mechanism is added there.
