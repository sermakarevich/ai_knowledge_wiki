---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation

### Q1. What is POLARIS and what is its plan–select–act loop?

> [!tip]- Answer
> POLARIS (Policy-Aware LLM Agentic Reasoning for Integrated Systems) recasts back-office automation as typed plan synthesis plus validated execution over LLM agents. A Chain-of-Action planner proposes structurally diverse type-checked DAGs, a rubric-guided reasoning selector picks one compliant plan, and execution is guarded by validator checks, a bounded parser–validator repair loop, and compiled policy guardrails. Outputs are decision-grade artifacts with a full auditable decision object. See [[wiki/01-polaris-typed-planning-governed-execution|POLARIS: Typed Planning and Governed Execution]].

### Q2. Why do generic multi-agent stacks fail enterprise requirements, according to POLARIS?

> [!tip]- Answer
> Enterprise actions must be auditable, operationally predictable, policy-aligned, governed before side effects, and evaluable against reproducible metrics. Generic stacks fail by passing untyped I/O in free-form messages, treating planning as best-of-N prompting without structural-diversity guarantees, lacking compiled policy checks that gate side effects, and not reusing past experience. POLARIS claims to fix this with type-sound diverse generation, a policy-aware rubric selector emitting auditable JSON, and targeted pre-side-effect repair. See [[wiki/01-polaris-typed-planning-governed-execution|POLARIS: Typed Planning and Governed Execution]].

### Q3. What does each POLARIS agent declare, and what makes a typed DAG plan feasible?

> [!tip]- Answer
> Each GPT-backed agent in library A declares a capability description, typed I/O schemas, pre/postconditions, and policy/risk tags for eligibility, side effects, and segregation-of-duties. A plan is a DAG G_p = (V_p, E_p) of agent invocations with type-checked edges. Feasibility requires input compatibility, compliance ordering such as parse→validate→risk/approval, and adherence to concurrency limits, executed with completion-based semantics. See [[wiki/02-typed-agents-io-contracts|Typed Agents and I/O Contracts]].

### Q4. How does the CoAPlanner enforce diversity during generation?

> [!tip]- Answer
> Given normalized record τ, the CoAPlanner proposes K typed feasible hypotheses Π(τ) = {p1, …, pK} after interpreting intent, selecting agents, and sequencing calls. Rather than sampling duplicates and pruning, it enforces diversity during generation: DAGs sharing the same ordered core chain and dependency structure are equivalent, and candidates must satisfy p_i ≁ p_j. It maximizes Σ s_θ(p; τ) subject to p ∈ F(τ) with DSPy few-shot exemplars biasing toward sound chains. See [[wiki/02-typed-agents-io-contracts|Typed Agents and I/O Contracts]].

### Q5. How does the ReasoningAgent select a single plan?

> [!tip]- Answer
> The ReasoningAgent scores the pre-validated candidates with U = w1·compliance + w2·sequencing + w3·parsimony + w4·prior and picks p̂ = arg max U. Compliance checks eligibility, sequencing favors safe orders like parse→validate→risk/approval, parsimony prefers minimal steps, and prior is the planner self-consistency score. Hard-constraint violators are discarded first, and the selector emits only {chosen_index, reason} without altering types or adding actions. See [[wiki/02-typed-agents-io-contracts|Typed Agents and I/O Contracts]].

### Q6. How does the guarded scheduler execute the chosen DAG, and how does the repair loop work?

> [!tip]- Answer
> The scheduler maintains a readiness set R of nodes whose predecessors completed, dispatches all of R subject to resource limits, and refreshes R on completion, enforcing parser-first, parallel-middle, and sinks-last invariants with runtime-injected edges for high anomaly scores. The validator-gated repair loop runs at most Lmax iterations (typically 2–3), triggered by missing fields, confidence below τc, or V(ẑ) = fail, issuing localized additive re-parses of only implicated fields. On budget exhaustion it escalates to human review or a safe lower-coverage path with no approvals and full audit trace. See [[wiki/03-guarded-execution-scheduler-repair|Guarded Execution Scheduler and Repair]].

### Q7. What are the compiled policy violation rules and the zMAD anomaly rule?

> [!tip]- Answer
> With E(v) vendor existence, a(i) invoice total, τ(v) threshold, and c(i)/c*(v) inferred versus policy currency, a violation is ¬E(v) ∨ (E(v) ∧ a(i) > τ(v) without approval) ∨ (E(v) ∧ c(i) ≠ c*(v)). RiskControl halts on hard violations and escalates soft ones with machine-readable justifications, plus duplicate, blacklist, and graded-routing extensions. Anomalies use zMAD(x;v) = |x − median_v|/(1.4826·MAD_v) > k_mad (default 3.5) with cohort/global fallback, and any issue/due/payment date after today is anomalous. See [[wiki/03-guarded-execution-scheduler-repair|Guarded Execution Scheduler and Repair]].

### Q8. What happens in the Figure 4 bad-quality invoice trace?

> [!tip]- Answer
> The InputNormalizer converts invoice_bad_quality.jpg (origin email, HEALTHCARE/Accounts) into canonical JSON with task_type document_parsing, then the ReasoningAgent selects Index 0: DocumentParser → DataValidator → PolicyRetrieval → Approval with date/currency normalization and totals reconciliation rules. The bounded Lmax=3 parser↔validator loop reports invalid invoice number and missing date and vendor name until budget exhaustion. Policy retrieval then errors on missing fields and Approval returns {approved: false, reason: parsing error → missing/unknown fields}. See [[wiki/04-normalization-evaluation-traces|Normalization and Evaluation Traces]].

### Q9. What numbers do the synthetic and SROIE results report, and what is Table 6?

> [!tip]- Answer
> Over 40 synthetic invoices, field extraction reaches 0.945/0.968/0.957 precision/recall/F1, with VL preserving recall 1.000 at precision 0.821; policy totals give F1 0.8182 and anomaly detection gives precision 1.000 with F1 0.9474. On SROIE 4-field extraction, overall precision/recall/F1 are 0.8189/0.8045/0.8116 with Company and Address accuracy 0.85 and Date and Total near 0.76. Table 6 in the expanded preliminaries defines Data Processor and Reconciliation roles: RiskControl, RecordMatcher, APIAccess, Approval, ReportGenerator, and Scheduler. See [[wiki/05-conclusion-references|References and Expanded Preliminaries]].

### Q10. Evaluation: Should you deploy POLARIS as-is for regulated invoice approval?

> [!tip]- Answer
> Adopt it as a governed pilot, not full autonomy. Its typed DAGs, rubric selection, bounded repair, compiled policy checks, and complete audit traces directly address auditability and pre-side-effect governance, with strong extraction and perfect anomaly precision in the reported suites. But the key numbers come from a 40-invoice controlled synthetic suite plus SROIE extraction, and noisy VL inputs already show policy recall loss and approval-blocking parse failures, so validate thresholds, baselines, and human-escalation paths on your own ledgers first. See [[wiki/04-normalization-evaluation-traces|Normalization and Evaluation Traces]].
