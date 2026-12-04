> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agentic Authoring, Invocation, and Trust
**In one sentence:** GraphFlow constrains agentic autonomy to selecting or boundedly editing approved workflow diagrams executed under verified diagram semantics with nondeterminism confined to explicit boundary nodes, treating AI as an untrusted proposer subject to mechanical checks and proofs, supported by testing, failure-mode analysis, a NIST-referenced trust model, and a year-long pilot of 8,728 runs at 97.08% completion.
## Key points
- An agent selects an existing workflow diagram (or proposes a bounded edit), supplies parameters such as cohort inputs and thresholds, and executes it under the diagram's semantics rather than producing arbitrary tool-call sequences.
- Nondeterminism is confined to explicit boundary nodes representing external systems, human judgment, or explicit AI decision nodes, keeping control flow stable, auditable, and replayable.
- For one-off requests (e.g. "Send a proposal to customer X"), the agent matches the request to an approved diagram, fills required parameters, and launches a single durable, audited, replayable run with the same guarantees as scheduled automations.
- AI is treated as untrusted assistant that may propose diagram structure, requires/ensures, invariants, boundary guards, and refactorings, but admission to the automation library requires mechanical checks (parsing and typing, verified-core admissibility, contract and composition obligations, and proof-assistant-checked obligations when enabled).
- Compile-time guarantees apply only to verified-core automations admitted to the library while runtime guarantees cover durable execution with deterministic replay and optional boundary guards; external systems and AI/human decisions remain assumptions recorded for audit and replay.
- Trust boundaries designate User/UI and external systems and AI assistant as untrusted, Generator + verifier and Runtime engine as trusted, with tenant/workspace isolation, runtime least-privilege secret resolution, and versioned reproducibly-regenerated artifacts; design targets NIST SP 800-53 Moderate baseline as reference [25], not certification.
- Year-long pilot (January 2025–December 2025, 8,728 patients yielding 8,728 runs: 8,473 completed, 255 errored, 97.08% completion / 2.92% error) grounds a compounding-failure illustration where per-boundary success p = 0.9708 gives ~86% expected success for k=5 calls and ~74% for k=10 calls under an iid p^k assumption.
---
## 1.8. Agentic Authoring, Invocation, and Trust Boundary
**Covers:** §1.8
In an agentic setting, GraphFlow constrains autonomy into a reviewable workflow model. The agent selects an existing diagram or proposes a bounded edit, supplies parameters such as cohort inputs and thresholds, and executes under diagram semantics. Control flow remains stable, auditable, and replayable.
For one-off requests, e.g. "Send a proposal to customer X", the agent matches to an approved diagram, fills parameters, and launches a single run that is "durable, audited, and replayable, with the same operational guarantees as scheduled automations."
Verbatim: "GraphFlow treats AI as an untrusted assistant: it may propose diagrams and contracts, but admission to the automation library requires mechanical checks (and proofs when enabled)."
The boundary between compile-time verified core and runtime-enforced guarantees is defined in "Verification Model."
## 1.8.1. What is guaranteed (and what is not)
**Covers:** §1.8.1
Strongest claims are "semantic guarantees relative to an explicit specification (contracts + formal semantics), not correctness-by-replay."
Scope defined in "Verification Model" and formalized in Appendix D. Compile-time guarantees apply only to verified-core automations admitted to the library. Runtime guarantees apply to durable execution with deterministic replay and optional boundary guards. External systems, AI and human decisions remain assumptions recorded for audit and replay.
## 1.8.2. Formal model and AI authoring
**Covers:** §1.8.2
Formal semantics and theorem statements are in Appendix D; high-level guarantees mean "correctness relative to the stated semantics and assumptions," not correctness of external systems or AI/human decisions.
- AI may propose: diagram structure, requires/ensures, invariants, boundary guards, and refactorings.
- System must validate mechanically: parsing and typing, verified-core admissibility, contract and composition obligations, and (when enabled) proof-assistant-checked obligations for admitted automations.
- Humans remain responsible for: intent validation, domain correctness of contracts, and operational choices about enabling runtime checks, approvals, and deployment, "so incorrect proposals are rejected at compile time or fail as explicit contract violations."
## 1.9. Testing and Operational Assurance
**Covers:** §1.9
- Verification establishes properties relative to formal semantics and declared contracts for the verified core.
- Property-based testing exercises executable semantics over large input spaces, complementing proofs for practical coverage and regression resistance [24].
- Monitoring and dashboards validate distributional expectations, data freshness, and runtime invariants on live cohorts, supporting human-in-the-loop oversight "without treating human judgment as a provable step."
Practical combination for mission-critical deployments: "proofs constrain the verified core, replay and logs make execution reproducible, and monitoring catches violations of real-world assumptions."
## 1.10. Failure Modes and Limitations
**Covers:** §1.10
GraphFlow improves reliability but deployments must account for failure modes outside workflow semantics:
- Bad specifications: incorrect or incomplete contracts can yield "verified" behavior that is wrong for the domain.
- Data quality and staleness: incorrect or stale data can drive correct execution over incorrect facts.
- External integration behavior: partial failures, inconsistent third-party semantics, and non-idempotent endpoints can violate assumptions.
- Human decision errors: approvals can be wrong; escalation and review policies must manage this risk.
Mitigation (not elimination) via explicit boundary modeling, audit trails, runtime guards, and operational controls.
## 1.11. Security and Trust Model
**Covers:** §1.11
Conservative posture for mission-critical automation; targets alignment with NIST SP 800-53 (Moderate baseline) control families as design reference [25] "(not a certification claim)."
Trust boundaries:
| Boundary | Status | Rule |
|---|---|---|
| User/UI | untrusted input | Changes are authenticated, authorized, and audited |
| AI assistant | untrusted | Produces suggestions only |
| Generator + verifier | trusted build step | Emits artifacts only when checks (and proofs, when enabled) pass |
| Runtime engine | trusted | Enforces isolation, durability, and audit logging |
| External systems | untrusted | Treated as assumptions and optionally guarded at runtime |
Core operational assumptions:
- Tenant/workspace isolation is enforced across storage and execution.
- Secrets are resolved at runtime in least-privilege contexts and are not embedded into generated artifacts.
- Generated artifacts are treated as supply-chain inputs: reviewed, versioned, and reproducibly regenerated.
## 1.12. Evaluation Plan
**Covers:** §1.12
Paper focuses on architecture and verification scope; two complementary approaches: (1) empirical evidence from production pilot (Empirical Evaluation) and (2) forward measurement plan for fully verified system (Evaluation Plan).
- Prevented error classes: contract violations become explicit failures; composition mismatches rejected before admission; verified-core restrictions prevent unsupported structures from being "verified by accident."
- Cost model: compile-time cost scales with diagram size and predicate complexity; proof checking is dominant cost when enabled; runtime overhead dominated by enabled guard evaluation and often small relative to external I/O.
- Scalability measurements: compile-time checking time vs diagram size, proof-checking time vs obligation size, runtime throughput vs cohort size, event-log growth vs executed steps, replay performance for representative workflows.
## 1.13. Empirical Evaluation
**Covers:** §§1.13–1.13.4
Year-long pilot of early prototype evaluating diagram-as-specification in real clinical workflows; demonstrates durable execution, explicit boundary modeling, and failure localization. Workflow reconstructed in GFL in Appendix B with visual diagram in Appendix C.
### 1.13.1. Deployment Context
January 2025 through December 2025 across three anonymized clinical sites, all integrated with production EHR system:
- Clinic α (telemedicine practice): active full period (January–December 2025).
- Clinic β (family medicine practice): onboarded October 2025.
- Clinic γ (single clinical location within larger multi-department organization): onboarded October 2025.
Cohort-enrollment model where every enrolled patient bound to exactly one workflow run: 8,728 unique patients yielding 8,728 distinct runs ("one-to-one mapping ... is by design, not coincidence"). Each reported run used initial EHR order-creation call as instrumented completion gate; downstream actions and conditional follow-ups existed operationally but were not counted as additional gates.
### 1.13.2. Workload Summary
8,728 runs (8,473 completed, 255 errored), aggregate per-run completion 97.08% (error 2.92%). Three distinct rates:
- Per-patient enrollment: 8,728 patients, each one run.
- Per-run completion: 97.08%, fraction reaching terminal completed state.
- Per-boundary success: instrumented EHR order-creation boundary completed in 97.08% of attempts; numerically identical to per-run completion by construction because each run contained one gating attempt — "should not be read as a claim that all downstream clinical or EHR interactions had the same success rate."
Clinic α majority due to longer period; Clinics β and γ fewer due to later onboarding, though Clinic γ higher per-period volume due to scale and authorization complexity; Clinic γ lower success reflects that authorization complexity. Failures recorded uniformly through durable engine as executions reaching errored state.
### 1.13.3. Execution Summary
| Clinic | Period | Completed | Errored | Success |
|---|---|---:|---:|---:|
| Clinic α | Jan–Dec | 6,914 | 73 | 98.96% |
| Clinic β | Oct–Dec | 102 | 0 | 100.00% |
| Clinic γ | Oct–Dec | 1,457 | 182 | 88.90% |
| Total | — | 8,473 | 255 | 97.08% |
### 1.13.4. Boundary Reliability and Multi-Step Failure
EHR order creation completed in 97.08% of attempts, grounding the compounding argument introduced with idealized 0.910 example at realistic observed rate. No end-to-end node-level telemetry for every care-pathway step, but boundary reliability suffices to illustrate accumulation across multi-step agentic workflows.
Illustrative upper bound: assume k boundary calls with independent identically distributed failures at per-call success p, then expected end-to-end success scales as p^k. With p = 0.9708, k=5 gives ~86% and k=10 gives ~74%. Caveat: real workflows rarely satisfy strict independence and identical reliability — failures often correlated (shared outages, per-clinic authorization gaps) or mitigated (retries, human fallback), so actual rates can be worse or better; "qualitative point stands: small per-step error rates accumulate rapidly across long workflows, and localizing failures to explicit boundaries is a prerequisite for preventing invalid assumptions from silently propagating across steps."
**Covers:** §§1.8–1.13.4 (agentic authoring, invocation, trust boundary, testing, failure modes, security, evaluation plan, and empirical pilot)
