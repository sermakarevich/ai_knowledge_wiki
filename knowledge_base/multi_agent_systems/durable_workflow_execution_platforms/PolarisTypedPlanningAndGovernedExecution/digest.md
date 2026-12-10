> [[index|Wiki]] | [[summary|Summary]]
# POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation — Digest
## 1. [[wiki/01-polaris-typed-planning-governed-execution|POLARIS: Typed Planning and Governed Execution]]
**In one sentence:** POLARIS treats enterprise back-office automation as typed plan synthesis and validated execution over LLM agents — a Chain-of-Action planner proposes structurally diverse type-checked DAGs, a rubric-guided selector picks one compliant plan, and validator-gated execution with compiled policy guardrails produces auditable decision objects while reaching 0.81 micro-F1 on SROIE and 0.95–1.00 anomaly-routing precision on a synthetic suite.
## Key points
- POLARIS stands for Policy-Aware LLM Agentic Reasoning for Integrated Systems, a modular orchestration framework that casts automation as typed plan synthesis plus validated execution over LLM agents.
- The plan–select–act loop is: (1) a Chain-of-Action planner proposes a small set of structurally diverse, type-checked DAGs; (2) a lightweight rubric-guided reasoning selector chooses a single compliant plan on compliance, safe sequencing, and parsimony; (3) execution is guarded by validator-gated checks, a bounded/targeted parser–validator repair loop, and compiled policy guardrails.
- Compiled policy guardrails (e.g., thresholds, currency rules, segregation-of-duties) block, route, or annotate actions prior to external side effects, and validator checks gate side effects before they occur.
- Output is decision-grade artifacts (validated records, approvals, audit reports) plus a full execution trace / auditable decision object suited to regulated environments, with reduced human intervention.
- Empirically reported in this chunk: micro-F1 of 0.81 on the SROIE dataset and 0.95–1.00 precision for anomaly routing on a controlled synthetic suite with preserved audit trails.
- Enterprise requirement framing: actions must be auditable, operationally predictable, policy-aligned, governed before any side effects, and reliably evaluable against reproducible metrics; generic stacks fail via untyped I/O in free-form messages, best-of-N prompting without structural-diversity guarantees, missing compiled policy checks, and no reuse of past experience.
- Claimed differentiation versus prior multi-agent DAG systems: (i) type-sound composition with first-class diversity constraints at generation, not just prompt sampling; (ii) policy-aware rubric selector emitting auditable JSON decisions; (iii) validator-gated repair loop targeting only failing fields before external side effects, bounding latency and cost.
## 2. [[wiki/02-typed-agents-io-contracts|Typed Agents and I/O Contracts (POLARIS)]]
**In one sentence:** POLARIS builds back-office workflows as type-checked DAGs over a library of typed, policy-tagged agents — normalized inputs, diversified candidate plans, and rubric-scored selection — with compliance ordering and anomaly primitives enforced before execution.
## Key points
- POLARIS maintains a library A = {A1, ..., An} of GPT-backed components, each declaring a capability description, typed I/O schemas, pre/postconditions, and policy/risk tags (eligibility, side effects, segregation-of-duties).
- Agents are grouped as Normalizer (InputNormalizer); Planning & Selection (CoAPlanner, ReasoningAgent); Data Extractors (DocumentParser, DataValidator); Data Processors (RecordMatcher, PolicyRetrieval, AnomalyDetection, RiskControl, APIAccess, Scheduler); and Reconciliation (Approval, ReportGenerator).
- A plan p is a DAG G_p = (V_p, E_p) of agent invocations whose edges are type-checked against declared I/O contracts; feasibility requires input compatibility, compliance ordering (e.g., parse→validate→risk/approval), and adherence toConcurrency limits.
- Execution uses completion-based semantics — nodes become eligible when all parents finish — allowing safe fan-out and aggregation of partial evidence.
- Compliance checks detect unknown vendors, threshold breaches, and currency mismatches; anomalies use vendor-wise zMAD = |x − median_v| / (1.4826 · MAD_v), flagged if zMAD > k_mad (default 3.5), with cohort/global fallback and date-sanity validation.
- CoAPlanner proposes K typed, feasible, pairwise-diverse DAG hypotheses Π(τ) = {p1, ..., pK}, enforcing diversity during generation (distinct ordered "core chain"/dependency structure) and maximizing Σ s_θ(p; τ) subject to p ∈ F(τ) and p_i ≁ p_j.
- ReasoningAgent selects p̂ = arg max U(p; τ) with U = w1·compliance + w2·sequencing + w3·parsimony + w4·prior, discarding hard-constraint violators and emitting {chosen_index, reason} without altering types or adding actions.
## 3. [[wiki/03-guarded-execution-scheduler-repair|Guarded Execution Scheduler and Repair]]
**In one sentence:** POLARIS executes typed DAGs via a readiness-set scheduler with enforced dependency invariants and dynamic runtime edges, fronted by a bounded validator-gated repair loop for parsing and governed by policy, anomaly, and audit layers.
## Key points
- Scheduler maintains a readiness set R of nodes whose predecessors completed successfully, dispatches all nodes in R subject to resource limits, and refreshes R on each completion to expose parallelism.
- Enforced invariants order execution as parser-first (consumers of extracted fields wait for DocumentParser), middle parallelization (PolicyRetrieval, RiskControl, AnomalyDetector, RecordMatcher run concurrently after parsing), and aggregate-sinks-last (Approval and ReportGenerator run only after all upstream checks succeed).
- Dynamic prerequisite edges are injected at runtime: a high AnomalyDetector score adds a prerequisite edge to an ExtraVerification node, while low risk may bypass optional reconciliation, preserving safety while minimizing latency.
- Validator-gated repair loop runs at most Lmax iterations (typically 2 ∼ 3) and terminates when V(ẑ) = pass or the budget is exhausted, escalating on budget exhaustion to human review or a safe lower-coverage path with no approvals and full audit trace.
- Repair is triggered by missing required fields, field confidence < τc, or V(ẑ) = fail, and issues localized additive repairs (ROI hints, OCR/layout cues, schema prompts, string normalization) re-requesting only implicated fields.
- Policy layer defines violations as unknown vendor (¬E(v)), unapproved threshold breach (E(v) ∧ a(i) > τ(v) without approval artifact), or currency mismatch (E(v) ∧ c(i) ≠ c*(v)), with RiskControl halting on hard violations and escalating soft ones with machine-readable justifications.
- Anomaly signal uses zMAD(x;v) = |x − median_v|/(1.4826·MAD_v) with anomaly if zMAD > k_mad (default 3.5), substituting cohort/global statistics when MAD_v = 0 or sparse, plus a date rule that any issue/due/payment date strictly after "today" is anomalous.
- Extraction totals across 160 invoices are 121 TP, 7 FP, 4 FN, 28 TN with precision 0.9453, recall 0.9680, F1 0.9565, seeding downstream execution while skipping redundant DocumentParser/DataValidator stages.
## 4. [[wiki/04-normalization-evaluation-traces|Normalization and Evaluation Traces]]
**In one sentence:** A low-quality invoice is normalized to canonical JSON and run through a typed DocumentParser → DataValidator → PolicyRetrieval → Approval plan with a bounded (Lmax=3) parser↔validator repair loop, and across 40 synthetic invoices plus SROIE this yields strong extraction (F1 0.957), policy F1 0.8182, and anomaly F1 0.9474.
## Key points
- Figure 4 traces a synthetic negative VL scenario for `invoice_bad_quality.jpg` (origin: email, project HEALTHCARE, Accounts): InputNormalizer produces canonical JSON, then the selected plan executes DocumentParser → DataValidator → PolicyRetrieval → Approval.
- The ReasoningAgent selects plan Index 0 with rules "normalize dates - normalize currency - reconcile totals vs. line items - prefer canonical field names".
- The bounded parser↔validator loop (budget Lmax=3) issues targeted feedback — 'Invoice Number' invalid, 'Date' missing, 'Vendor Name' missing/unknown — until validation passes or the budget is exhausted.
- In this trace, reconciliation shows a policy retrieval error from missing/invalid parsed fields and ApprovalAgent returns `{ approved: false, reason: parsing error → missing/unknown fields }`.
- Setup uses the plan–select–act loop with K=5 diversified plans, validator-gated repair loop with Lmax=3, Scheduler→ReportGenerator enforced for month-end jobs, and vendor-wise MAD baselines with k_mad=3.5 plus a strict future-date rule.
- Field extraction over 40 invoices gives precision/recall/F1 0.945/0.968/0.957, with VL at precision 0.821 / recall 1.000, VU at 0.972/1.000, CC at 0.967/0.936, and CM at 1.000/0.944.
- SROIE 4-field extraction (Company, Address, Date, Total) attains overall precision 0.8189, recall 0.8045, F1 0.8116, with per-field accuracy 0.8500/0.8500/0.7600/0.7576.
## 5. [[wiki/05-conclusion-references|References and Expanded Preliminaries]]
**In one sentence:** This chunk lists POLARIS references and expands preliminaries with document-centric task setting, typed agent I/O contracts, typed-DAG plans, and compliance/anomaly formulas.
## Key points
- Document-centric workflows transform heterogeneous inputs (PDFs, scans, email threads, prompts, API events) into validated records, approvals/rejections, anomaly alerts, and audit-ready reports, with raw inputs X and normalized task record τ ∈ T.
- Each GPT-backed component (Autogen ConversableAgent) A declares capability description, typed I/O contracts with optional confidences, preconditions/postconditions, and policy/risk tags for eligibility, side effects, and segregation constraints.
- Agent roles are Normalizer, Planning/Selection, Data Extraction, Data Processing, and Reconciliation, with Table 6 defining Data Processor and Reconciliation roles (RiskControl, RecordMatcher, APIAccess, Approval, ReportGenerator, Scheduler).
- A plan p is a typed DAG G_p = (V_p, E_p) of agent invocations (A, ι, σ) requiring type-compatible edges, compliance-order sequencing, and concurrency limits, executed with completion-based semantics enabling safe partial fan-out and aggregation.
- Compliance checks cover unknown vendor, threshold breach without approval, and currency mismatch, with violation defined as ¬ E(v) ∨ (E(v) ∧ a(i) > τ(v)) ∨ (E(v) ∧ c(i) ≠ c*(v)).
- Anomaly detection uses vendor-wise MAD-based score zMAD(x;v) = |x − median_v| / (1.4826 · MAD_v), triggering when zMAD > k_mad (default 3.5), with fallback to cohort/global baselines and date-sanity rules for impossible timestamps.
- Scheduler is a dependency-aware executor compiling ordered stages into a DAG for safe parallelism, where a node is eligible once all predecessors finish.
## The argument in five moves
1. Enterprise back-office automation requires auditable, predictable, policy-governed execution, which generic untyped multi-agent stacks cannot guarantee.
2. POLARIS therefore recasts automation as typed plan synthesis over a library of policy-tagged agents, with heterogeneous inputs normalized to a canonical task record τ.
3. The CoAPlanner synthesizes K structurally diverse type-checked DAGs and the rubric-scored ReasoningAgent selects one compliant, safely sequenced, parsimonious plan.
4. The chosen DAG executes under a readiness-set scheduler with parser-first, parallel-middle, sinks-last invariants, fronted by a bounded validator-gated repair loop and governed by compiled policy, zMAD anomaly, and audit layers.
5. End-to-end traces and evaluations on a controlled synthetic suite and SROIE show strong extraction with governed policy/anomaly routing and complete audit trails, establishing typed governed planning as a reusable benchmark for enterprise agentic AI.
