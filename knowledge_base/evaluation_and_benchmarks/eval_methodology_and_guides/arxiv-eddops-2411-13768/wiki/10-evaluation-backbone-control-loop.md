> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation Backbone and Control Loop (§6.3.1)
**In one sentence:** The Evaluation Backbone integrates lifecycle-wide evaluation evidence and routes it through a complementary offline improvement path (versioned, re-evaluated before redeployment) and an online adaptation path (governance-bounded runtime adjustment), both grounded in versioned, traceable evidence stores.
## Key points
- The Evaluation Backbone integrates evidence produced across the lifecycle and routes it through two complementary paths: offline improvement and online adaptation.
- Offline Improvement Path (development-time; D1, D2, D3, D5): batch evaluations such as benchmarks and curated suites produce evidence stored in Evaluation Results, which flows into Design/Development Artifacts.
- Offline changes cover system artifacts and pipelines — prompts, tool interfaces, planning logic, guardrails, and test/safety cases — and each change is versioned and linked to its originating evidence so re-evaluation closes the loop before redeployment.
- Online Adaptation Path (operation-time; D1, D2, D4, D6): runtime evaluations triggered by observability signals or scheduled probes deliver live feedback to AgentOps.
- Within predefined governance boundaries, online results can adjust prompts, routing policies, or guardrail thresholds without redeployment, while higher-impact changes are deferred to the offline path.
- Hybrid evaluation policies determine when automation suffices and when escalation to human review is required.
- Evidence Stores and Traceability (D2, D3, D5, D6): versioned Evaluation Results, Test Cases, and Safety Cases form the shared knowledge base for both paths, with schema IDs, slice tags, and workflow/tool identifiers enabling reproducible re-runs, targeted regression checks, and auditable evidence→change relationships.
---
## Offline Improvement Path (development-time)
Batch evaluations (e.g., benchmarks, curated suites) produce evidence stored in Evaluation Results. These results flow into Design/Development Artifacts, supporting updates to "prompts, tool interfaces, planning logic, guardrails, and test/safety cases." Each change is versioned and linked to its originating evidence so that "re-evaluation closes the loop before redeployment." Drivers: D1, D2, D3, D5.

## Online Adaptation Path (operation-time)
Runtime evaluations, "triggered by observability signals or scheduled probes, deliver live feedback to AgentOps." Within predefined governance boundaries, results can adjust "prompts, routing policies, or guardrail thresholds without redeployment; higher-impact changes are deferred to the offline path." "Hybrid evaluation policies determine when automation suffices and when escalation to human review is required." Drivers: D1, D2, D4, D6.

## Evidence Stores and Traceability
"Versioned Evaluation Results, Test Cases, and Safety Cases form the knowledge base that both paths rely on." Their structure — "schema IDs, slice tags, workflow/tool identifiers" — "enables reproducible re-runs, targeted regression checks, and auditable evidence→change relationships." Drivers: D2, D3, D5, D6.

**Covers:** §6.3.1 Evaluation (Backbone and Control Loop) — Offline Improvement Path, Online Adaptation Path, Evidence Stores and Traceability
