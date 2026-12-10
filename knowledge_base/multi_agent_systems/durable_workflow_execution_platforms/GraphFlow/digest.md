> [[index|Wiki]] | [[summary|Summary]]

# GraphFlow: An Architecture for Formally Verifiable Visual Workflows Enabling Reliable Agentic AI Automation — Digest

## 1. [[wiki/01-graphflow-architecture|GraphFlow: An Architecture for Formally Verifiable Visual Workflows]]

**In one sentence:** GraphFlow treats visual workflow diagrams as the executable specification — with compile-time proof-checked contracts for a restricted acyclic verified core plus a durable append-only-log runtime with explicit swimlane trust boundaries — to stop per-step errors from compounding in mission-critical agentic AI automation.

### Key points
- Compounding-error math motivates the design: under an idealized independent identical-step model, 10 steps at 90% per-step reliability yields only ~35% end-to-end success (0.9^10 ≈ 0.35, ~65% fail), and reaching 90% overall requires ~99% per-step reliability (0.99^10 ≈ 0.90).
- Workflow diagrams are the single executable artifact defining data scope, execution semantics, and monitoring, shifting agentic work from ad hoc tool-call planning to authoring, selecting, parameterizing, and launching pre-approved workflows executed by the runtime.
- Verified core (compile-time) admits only a restricted class — acyclic, sequential diagrams with verified nodes confined to statically-reasoned lanes — whose contracts (preconditions, postconditions, composition obligations) must be proof-checked before admission to a shared library.
- Durable runtime executes full production diagrams including long-running behavior, retries, waits, and controlled cycles (e.g. decision-to-earlier-step retry loop), recording nondeterministic outcomes in an append-only event log for deterministic replay and optional boundary contract enforcement.
- Swimlanes make trust boundaries explicit (runtime vs. external systems vs. AI and humans), separating verified logic from external systems, human judgment, and AI decisions so the workflow is reviewable as an end-to-end system.
- A year-long pilot across three clinical sites executed 8,728 cohort-enrolled workflow runs with 97.08% completion under an early prototype without the verified-core subsystem, with observed failures localized to external integrations.
- The formal semantics and proof-checked admission described in this chunk are specified and under active development; evaluation of the verified core is reserved for a follow-up paper.

## 2. [[wiki/02-positioning-scope|Positioning and Scope: What GraphFlow Does Not Claim]]

**In one sentence:** GraphFlow claims no novelty in durable execution, retries, timers, human-in-the-loop steps, or visual workflow modeling, and instead contributes diagrams-as-executable-specifications that generate reviewable artifacts plus machine-checkable proof obligations so workflows are simultaneously operational and verifiable.

### Key points
- GraphFlow explicitly disclaims novelty in durable execution, retries, timers, human-in-the-loop steps, and visual workflow modeling.
- The claimed contribution is treating diagrams as executable specifications that generate both reviewable artifacts and machine-checkable proof obligations.
- Correctness is split into two modes: compile-time verification for reusable automations and runtime enforcement through durable execution with deterministic replay.
- A restricted subset of diagrams compiles into proof-carrying workflow automations with explicit requires/ensures, generated code and tests, and proof obligations that must be satisfied before admission to the automation library [22].
- Composition is treated as a compile-time correctness problem where postconditions must imply downstream preconditions, preserving assumptions across reuse instead of informal handoffs.
- Swimlanes are verification-relevant metadata marking which nodes are eligible for compile-time reasoning versus external/human assumptions subject to runtime enforcement and audit, formally a labeling function λ : V → L from diagram nodes to lanes (see Appendix D.3).
- Deterministic replay/durability and formal verification are complementary: determinism supports debugging and auditability/reproducibility, while verification provides semantic guarantees relative to contracts, semantics, and proof obligations.

## 3. [[wiki/03-system-architecture|System Architecture: Separating Specification, Verification, Execution, and Interaction]]

**In one sentence:** GraphFlow separates specification, verification, execution, and user interaction into distinct components so that a compile-time verified core of acyclic sequential automations and a runtime-enforced durable engine with event-log replay together support reviewable agentic automation.

### Key points
- GraphFlow separates specification (GFL semantics + contracts), verification (proof-checked obligations for library admission), execution (event-log replay + operational enforcement), and user interaction to keep compile-time assurance independent from runtime durability.
- Verified-core automations are a restricted subset — acyclic and sequential, with verified nodes in lanes for static reasoning — admitted to the automation library only after requires/ensures, generated code and tests, and accepted proof obligations under formal semantics and stated action assumptions.
- Durable runtime workflows may include long-running behavior, retries, waits, and controlled cycles, executing under a durable engine with an append-only event log that guarantees deterministic replay when all nondeterministic outcomes used by workflow logic are recorded (replay reads from the log, not nondeterministic sources).
- Swimlane assignment `λ : V → L` is the explicit mode boundary: nodes crossing into "external", "human", or "AI" lanes are effect boundaries whose outcomes are recorded assumptions, optionally validated by runtime guards, with idempotency protocols where available.
- The agent loop observes `(o_t, m_t)`, acts via `a_t = π(o_t, m_t)` with `a_t ∈ {retrieve, author, edit, bind, launch, deploy}`, updates memory `m_{t+1} = U(m_t, o_t, a_t)`, operates over workflow artifacts (not arbitrary tool-call sequences), and does not decide each step unless an explicit AI node is in the diagram.
- The diagram is the execution specification: code generation (verified automations → generated code + proof obligations, diagram remains source of truth) and durable runtime execution (event-log semantics for cycles/retries/checkpointing) are orthogonal to the compile-time vs runtime guarantee modes; deployment is local (small-scale developer tool) or cloud (multi-tenant service with dashboards and tenant/workspace isolation).
- Verification cost scales with diagram size and predicate complexity (proof checking dominates when enabled); runtime cost is dominated by external I/O and event-log growth roughly proportional to executed steps, with limits set by CI timeouts/memory budgets and large deployments requiring backpressure plus append-only logs, checkpointing, retries, and idempotency-key skipping.

## 4. [[wiki/04-agentic-authoring-invocation-trust|Agentic Authoring, Invocation, and Trust]]

**In one sentence:** GraphFlow constrains agentic autonomy to selecting or boundedly editing approved workflow diagrams executed under verified diagram semantics with nondeterminism confined to explicit boundary nodes, treating AI as an untrusted proposer subject to mechanical checks and proofs, supported by testing, failure-mode analysis, a NIST-referenced trust model, and a year-long pilot of 8,728 runs at 97.08% completion.

### Key points
- An agent selects an existing workflow diagram (or proposes a bounded edit), supplies parameters such as cohort inputs and thresholds, and executes it under the diagram's semantics rather than producing arbitrary tool-call sequences.
- Nondeterminism is confined to explicit boundary nodes representing external systems, human judgment, or explicit AI decision nodes, keeping control flow stable, auditable, and replayable.
- For one-off requests (e.g. "Send a proposal to customer X"), the agent matches the request to an approved diagram, fills required parameters, and launches a single durable, audited, replayable run with the same guarantees as scheduled automations.
- AI is treated as untrusted assistant that may propose diagram structure, requires/ensures, invariants, boundary guards, and refactorings, but admission to the automation library requires mechanical checks (parsing and typing, verified-core admissibility, contract and composition obligations, and proof-assistant-checked obligations when enabled).
- Compile-time guarantees apply only to verified-core automations admitted to the library while runtime guarantees cover durable execution with deterministic replay and optional boundary guards; external systems and AI/human decisions remain assumptions recorded for audit and replay.
- Trust boundaries designate User/UI and external systems and AI assistant as untrusted, Generator + verifier and Runtime engine as trusted, with tenant/workspace isolation, runtime least-privilege secret resolution, and versioned reproducibly-regenerated artifacts; design targets NIST SP 800-53 Moderate baseline as reference [25], not certification.
- Year-long pilot (January 2025–December 2025, 8,728 patients yielding 8,728 runs: 8,473 completed, 255 errored, 97.08% completion / 2.92% error) grounds a compounding-failure illustration where per-boundary success p = 0.9708 gives ~86% expected success for k=5 calls and ~74% for k=10 calls under an iid p^k assumption.

## 5. [[wiki/05-failure-analysis|Failure Analysis — Observed Failures Were External-System Failures]]

**In one sentence:** Observed failures were overwhelmingly attributable to external-system behavior and organizational constraints at explicit system boundaries rather than workflow control logic, diagram structure, or execution semantics, as recorded by durable execution and event logging in an early pre-verification prototype.

### Key points
- Observed failures were "overwhelmingly attributable to external-system behavior rather than workflow control logic."
- Common causes were authorization failures (e.g., providers lacking permission to place orders within specific departments) and upstream data integrity issues (e.g., duplicated or deleted patient records).
- Failures "occurred at explicit external-system boundaries and were recorded as such in the execution log."
- "No failures were attributed to incorrect diagram structure or execution semantics."
- The pilot reflects an early prototype predating the formal specification and verification framework: automations were generated from diagrams, but "proof obligations, formal semantics, and verified composition were not yet implemented."
- Reported success and failure rates reflect only the instrumented external integration boundary, not the full end-to-end clinical process, because clinician actions and background tagging jobs were executed operationally but not recorded as GraphFlow node-level events.
- The results are interpreted as evidence for (1) diagrams as executable specifications in real-world multi-tenant clinical workflows, (2) durable execution and event logging localizing failures at system boundaries, and (3) reliability failures tending to originate from external integrations and organizational constraints.
- Correctness claims are about the architecture and its formal semantics, not about a production-deployed verified core; the pilot numbers reflect the pre-verification prototype, motivating explicit specification, verification, and durable execution since even modest per-boundary failure rates erode multi-step success.

## 6. [[wiki/06-operational-dashboards|Pillar III - Operational Dashboards]]

**In one sentence:** Pillar III defines operational dashboards as GFL queries plus daily-count metrics over the Cognitive Testing Care Pathway, exemplified by ordered/completed screening queries and metrics in the 2025 pilot reconstruction.

### Key points
- Pillar III is presented as part of a GFL reconstruction of the 2025 pilot workflow, alongside cohort search and workflow automation.
- Query "Cognitive Screening Ordered" targets `resource-type: :contact`, `ext-type: "Patient"` with filter `with: :cognitive-screening-ordered`.
- Query "Cognitive Screening Completed" targets `resource-type: :contact`, `ext-type: "Patient"` with filter `with: :cognitive-screening-completed`.
- Metric "Cognitive Screening Ordered" is described verbatim as "Daily count of how many screenings have been ordered", using `query: :cognitive-screening-ordered` and `aggregation: :count`.
- Metric "Cognitive Screening Completed" is described verbatim as "Daily count of how many screenings are completed", using `query: :cognitive-screening-completed` and `aggregation: :count`.
- Both metrics use `schedule: interval: :daily`, making the dashboard a daily count mechanism.
- The same chunk also carries surrounding GFL/appendix context (milestone boundary, Appendix B pathway, Appendix C visual reference, Appendix D formal semantics), but no additional dashboard numbers are stated.

## The argument in five moves

1. Multi-step agentic automation fails by compounding per-step errors, so GraphFlow makes the visual workflow diagram the executable specification with explicit data scope, semantics, and monitoring.
2. It disclaims novelty in durable execution and visual modeling, contributing instead diagrams that generate both reviewable artifacts and machine-checkable proof obligations for simultaneous operability and verifiability.
3. It separates compile-time assurance from runtime durability: a restricted acyclic sequential verified core with proof-checked requires/ensures and composition obligations, plus a durable engine with append-only-log replay, retries, and swimlane (`λ : V → L`) trust boundaries.
4. It constrains agents to selecting or boundedly editing approved diagrams under diagram semantics with nondeterminism confined to explicit external/human/AI boundary nodes, treating AI as untrusted proposer subject to mechanical checks, testing, and a NIST-referenced trust model.
5. It validates the operational layers with a year-long three-site pilot of 8,728 runs at 97.08% completion, where failures localized to explicit external-system boundaries rather than diagram structure or execution semantics.
6. It therefore reads the pilot as evidence for diagrams-as-specification and durable event-logged execution while scoping correctness claims to the specified-but-undeployed verified core, with operational dashboards as daily-count GFL queries and metrics closing the monitoring loop.
