[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Failure Analysis — Observed Failures Were External-System Failures
**In one sentence:** Observed failures were overwhelmingly attributable to external-system behavior and organizational constraints at explicit system boundaries rather than workflow control logic, diagram structure, or execution semantics, as recorded by durable execution and event logging in an early pre-verification prototype.
## Key points
- Observed failures were "overwhelmingly attributable to external-system behavior rather than workflow control logic."
- Common causes were authorization failures (e.g., providers lacking permission to place orders within specific departments) and upstream data integrity issues (e.g., duplicated or deleted patient records).
- Failures "occurred at explicit external-system boundaries and were recorded as such in the execution log."
- "No failures were attributed to incorrect diagram structure or execution semantics."
- The pilot reflects an early prototype predating the formal specification and verification framework: automations were generated from diagrams, but "proof obligations, formal semantics, and verified composition were not yet implemented."
- Reported success and failure rates reflect only the instrumented external integration boundary, not the full end-to-end clinical process, because clinician actions and background tagging jobs were executed operationally but not recorded as GraphFlow node-level events.
- The results are interpreted as evidence for (1) diagrams as executable specifications in real-world multi-tenant clinical workflows, (2) durable execution and event logging localizing failures at system boundaries, and (3) reliability failures tending to originate from external integrations and organizational constraints.
- Correctness claims are about the architecture and its formal semantics, not about a production-deployed verified core; the pilot numbers reflect the pre-verification prototype, motivating explicit specification, verification, and durable execution since even modest per-boundary failure rates erode multi-step success.
---
## 1.13.5. Failure Analysis
Observed failures were overwhelmingly attributable to external-system behavior rather than workflow control logic. Common causes included:
- Authorization failures — for example, providers lacking permission to place orders within specific departments.
- Upstream data integrity issues — such as duplicated or deleted patient records.

> "These failures occurred at explicit external-system boundaries and were recorded as such in the execution log. No failures were attributed to incorrect diagram structure or execution semantics."

## 1.13.6. Interpretation and Limitations
This pilot reflects an early GraphFlow prototype that predated the formal specification and verification framework described in the paper. Workflow automations were generated from diagrams, but proof obligations, formal semantics, and verified composition were not yet implemented.

Accordingly, these results should be interpreted as evidence of:
1. The practicality of treating diagrams as executable specifications in real-world, multi-tenant clinical workflows.
2. The effectiveness of durable execution and event logging in localizing failures at system boundaries.
3. The tendency of reliability failures in agentic workflows to originate from external integrations and organizational constraints rather than internal control flow.

Limitation on scope of rates: several steps in the deployed care pathway (including clinician actions and background tagging jobs) were executed operationally but not recorded as GraphFlow node-level events. As a result, reported success and failure rates reflect only the instrumented external integration boundary rather than the full end-to-end clinical process. Nevertheless, the chunk states these observations highlight where reliability failures actually surface in practice: at explicit system and organizational boundaries.

Future empirical evaluation will measure the impact of the verified core on end-to-end reliability, verification cost, and operational overhead once contract-checked generation and composition are deployed. The chunk closes this section: "even modest per-boundary failure rates can significantly erode overall success in multi-step workflows, motivating the need for explicit specification, verification, and durable execution."

## 2. Status and Roadmap
The paper describes the GraphFlow architecture as it exists today: "a specified design with a partially implemented runtime, a deployed clinical pilot, and a formal verification framework under active development."

### 2.1. Implemented today
- GraphFlow Language (GFL) for authoring diagrams, queries, metrics, and triggers.
- Durable runtime execution with an append-only event log, deterministic replay, retries, and idempotent execution.
- Cohort search and operational dashboards backed by the same query infrastructure.
- Swimlane-based boundary modeling at runtime, with outcomes at external, human, and AI boundaries recorded as audit-quality events.
- A year-long, multi-tenant clinical pilot whose results are reported in "Empirical Evaluation."

### 2.2. Specified and in active development
- Formal semantics for the compile-time subset (Appendix D).
- requires/ensures contract checking and composition obligations along diagram edges.
- Proof-checked admission for verified-core automations.
- Generator that emits code and proof obligations from admissible diagrams.
- Proof-assistant integration for discharging obligations.

### 2.3. Forthcoming
- Production deployment of the verified core at pilot sites, planned for 2026.
- End-to-end empirical evaluation comparing verified-core automations against the unverified prototype measured in this paper.
- Scalability measurements of verification time, proof-checking cost, and runtime overhead as a function of diagram size and predicate complexity.
- A follow-up paper with these empirical results incorporated.

Caution stated in chunk: "the correctness claims in this paper should be read as claims about the architecture and its formal semantics, not as empirical claims about a production-deployed verified core. The pilot numbers reported here reflect the pre-verification prototype and should be interpreted as evidence for the practicality of the diagram-as-specification and durable-execution layers, not as evidence for the verification layer, which is not yet in production."

## 3. Conclusion (as present in chunk)
GraphFlow improves reliability by shifting planning from ad hoc tool-call sequences into a diagram-as-specification artifact with explicit scope, semantics, and assumptions. A formal specification (GFL semantics and contracts) enables verified generation of reusable automations, so agents primarily select and parameterize pre-approved processes from a repository rather than synthesizing multi-step plans on the fly. At runtime, durable execution provides deterministic replay and auditable traces, while swimlanes make trust boundaries explicit by separating verified logic from external, human, and AI judgment — keeping humans in the loop at the right points, localizing nondeterminism at clear boundary nodes, and grounding reliability in explicit specifications, checkable assumptions, and durable execution.

**Covers:** Sections 1.13.5–1.13.6, 2–3 as present in chunk 05-1-13-5-failure-analysis-observed-failures-were.md
