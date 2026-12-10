---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: GraphFlow: An Architecture for Formally Verifiable Visual Workflows Enabling Reliable Agentic AI Automation

### Q1. What compounding-error math motivates GraphFlow, and what caveat does the paper state about its idealized assumptions?

> [!tip]- Answer
> Under an idealized independent identical-step model, 10 steps at 90% per-step reliability yield only ~35% end-to-end success (0.9^10 ≈ 0.35, ~65% fail), and reaching 90% overall requires ~99% per-step reliability (0.99^10 ≈ 0.90). The paper cautions these assumptions rarely hold exactly since real workflows have correlated failures like shared upstream outages and mitigations like retries and human fallback, so actual rates can be worse or better, though small per-step errors still accumulate rapidly. See [[wiki/01-graphflow-architecture|GraphFlow Architecture]].

### Q2. What is admitted to GraphFlow's verified core, and what must happen before admission to the shared library?

> [!tip]- Answer
> The verified core admits only a restricted class of diagrams that are acyclic and sequential with verified nodes confined to lanes intended for static reasoning. Their contracts (preconditions, postconditions, and composition obligations) must be proof-checked before admission to the shared automation library. Every verified-core automation is also runnable under the durable engine, but only acyclic sequential diagrams are eligible for verified-core admission. See [[wiki/01-graphflow-architecture|GraphFlow Architecture]].

### Q3. What does GraphFlow explicitly disclaim as novel, and what does it claim as its contribution instead?

> [!tip]- Answer
> GraphFlow disclaims novelty in durable execution, retries, timers, human-in-the-loop steps, and visual workflow modeling. Its claimed contribution is treating diagrams as executable specifications that generate both reviewable artifacts and machine-checkable proof obligations, making workflows simultaneously operational and verifiable. Concretely this means a single source of truth for structure, execution semantics, and monitoring plus generated versioned code, tests, and proof artifacts. See [[wiki/02-positioning-scope|Positioning and Scope]].

### Q4. How does GraphFlow treat composition and swimlanes as correctness constructs?

> [!tip]- Answer
> Composition is treated as a compile-time correctness problem where downstream preconditions must be implied by upstream postconditions, so assumptions are preserved across reuse instead of informal handoffs. Swimlanes are verification-relevant metadata formalized as a labeling function λ : V → L from diagram nodes to lanes, marking which nodes are eligible for compile-time reasoning versus external or human assumptions subject to runtime enforcement and audit. See [[wiki/02-positioning-scope|Positioning and Scope]].

### Q5. How does GraphFlow separate specification, verification, execution, and interaction, and what guarantees belong to each mode?

> [!tip]- Answer
> GraphFlow separates specification (GFL semantics plus contracts), verification (proof-checked obligations for library admission), execution (event-log replay plus operational enforcement), and user interaction to keep compile-time assurance independent from runtime durability. Compile-time guarantees cover contract soundness, composition compatibility, and structural admissibility, while runtime guarantees cover deterministic replay for a fixed initial state plus event log, retry safety under stated idempotency assumptions, and optional boundary guards. Determinism improves auditability but does not imply domain truth, since external systems and AI or human judgments remain assumptions. See [[wiki/03-system-architecture|System Architecture]].

### Q6. What actions can the GraphFlow agent loop take, and how is nondeterminism contained?

> [!tip]- Answer
> The agent observes (o_t, m_t), acts via a_t = π(o_t, m_t) with a_t ∈ {retrieve, author, edit, bind, launch, deploy}, and updates memory m_{t+1} = U(m_t, o_t, a_t), operating over workflow artifacts rather than arbitrary tool-call sequences. Control flow is defined by the selected diagram and the runtime executes nodes, so the agent is not called to decide each step unless an explicit AI node is in the diagram. Nondeterminism is confined to explicit boundary nodes for external systems, AI, and human judgment whose outcomes are recorded for audit and replay. See [[wiki/03-system-architecture|System Architecture]].

### Q7. How does GraphFlow treat AI as an author, and what trust boundaries and failure modes constrain it?

> [!tip]- Answer
> GraphFlow treats AI as an untrusted assistant that may propose diagram structure, requires/ensures, invariants, boundary guards, and refactorings, but library admission requires mechanical checks for parsing and typing, verified-core admissibility, contract and composition obligations, and proof-assistant-checked obligations when enabled. Trust boundaries mark User/UI, external systems, and the AI assistant as untrusted and the generator plus verifier and runtime engine as trusted, with tenant isolation, least-privilege secret resolution, and versioned regenerated artifacts targeting the NIST SP 800-53 Moderate baseline as a reference rather than a certification. Residual failure modes the paper names are bad specifications, stale or incorrect data, non-idempotent or partially failing external integrations, and wrong human approvals. See [[wiki/04-agentic-authoring-invocation-trust|Agentic Authoring, Invocation, and Trust]].

### Q8. What did the year-long pilot measure, and why do its numbers reflect only an instrumented boundary rather than end-to-end care?

> [!tip]- Answer
> From January 2025 through December 2025 across three clinical sites, the early prototype ran 8,728 cohort-enrolled runs (8,473 completed, 255 errored) for 97.08% completion and 2.92% error, with Clinic α at 98.96%, Clinic β at 100%, and Clinic γ at 88.90%. Per-run completion is numerically identical to per-boundary success by construction because each run contained one gating EHR order-creation attempt, while clinician actions and background tagging jobs ran operationally but were not recorded as GraphFlow node-level events. The paper grounds an illustration on p = 0.9708, giving ~86% expected success for k = 5 calls and ~74% for k = 10 under an iid p^k assumption with an explicit non-independence caveat. See [[wiki/05-failure-analysis|Failure Analysis]].

### Q9. What are the Pillar III dashboard queries and metrics in the GFL reconstruction, and what do they compute?

> [!tip]- Answer
> Pillar III defines a "Cognitive Screening Ordered" query and a "Cognitive Screening Completed" query, each targeting resource-type :contact with ext-type "Patient" and filtered with :cognitive-screening-ordered or :cognitive-screening-completed respectively. Each has a matching metric described verbatim as "Daily count of how many screenings have been ordered" or "completed", using the corresponding query with aggregation :count on a daily schedule (interval: :daily). They sit alongside the Pillar I–II cohort trigger, eligibility query, and care-pathway diagram with Patient, Staff, Provider, MedFlow, and EHR swimlanes, with no additional dashboard numbers stated. See [[wiki/06-operational-dashboards|Operational Dashboards]].

### Q10. Should a clinical team adopt GraphFlow's verified core today on the strength of the 97.08% pilot result?

> [!tip]- Answer
> No, not on that number alone, because the pilot ran on an early prototype predating formal semantics, proof obligations, and verified composition, so its results support only diagram-as-specification practicality and durable event-logged failure localization rather than the verification layer. A sound recommendation is to adopt the durable runtime and dashboard layers operationally while treating the verified core as specified and under active development pending its planned 2026 deployment, follow-up evaluation, and scalability measurements. Correctness claims should therefore be read as architectural and semantic claims relative to contracts, not as empirical claims about a deployed verified core. See [[wiki/05-failure-analysis|Failure Analysis]].
