> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Guarded Execution Scheduler and Repair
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
---
## Execution model and dependency rules
**Covers:** Execution model; dependency rules; dynamic prerequisites (chunk pp. 7–8)

> "We maintain a readiness set R of nodes whose predecessors have been successfully completed. At each step, the scheduler dispatches all nodes in R subject to resource limits; completions update downstream dependencies and refresh R."

> "The resulting parallel execution pattern is shown in Figure 2."

Enforced invariants:

- Parser first: any agent that consumes extracted fields must wait for DocumentParser.
- Middle parallelization: after parsing, independent checks (PolicyRetrieval, RiskControl, AnomalyDetector, RecordMatcher) run concurrently.
- Aggregate sinks last: Approval and ReportGenerator execute only after all upstream checks succeed.

Dynamic prerequisites:

> "Edges may be injected at runtime based on intermediate signals. For instance, if AnomalyDetector emits a high score, the scheduler adds a prerequisite edge to an ExtraVerification node; conversely, low risk may bypass optional reconciliation. These dynamic guards preserve safety while minimizing latency."

## Validator-gated repair loop
**Covers:** §4.6 (5) Validator-Gated Repair Loop; Algorithm 1

> "Document parsing is the dominant failure mode in back-office flows: OCR/layout models can miss fields, mis-read dates/currencies, or drift under noisy scans. Executing brittle parses propagates policy errors."

Algorithm 1 Validator-Gated Repair Loop (bounded) — verbatim:

- Require: normalized record τ, parser P, validator V, threshold τc, budget Lmax
- 1: ẑ ← P(τ) — initial parse
- 2: for ℓ = 1 to Lmax do
- 3: r ← V(ẑ) — schema / cross-field checks; r = pass and minconf(ẑ) ≥ τc
- 4: if r = pass then break — accept repaired extraction
- 6: A ← Explain(r, ẑ) — which fields/rules failed?
- 7: ẑ ← Merge(ẑ, P(τ; A)) — re-parse + overwrite
- 8–9: if V(ẑ) = pass then return ẑ — seed downstream agents
- 10–11: else return Fallback(ẑ) — safe path

Trigger — loop entered if (i) required field missing; or (ii) field confidence < τc; or (iii) rule violation V(ẑ) = fail, where V(ẑ) denotes schema completeness, cross-field arithmetic, date logic, and external consistency checks.

Repair actions are localized, not wholesale re-parsing: ROI hints (zones for totals/dates/vendors), OCR/layout cues, schema prompts, and string normalization. Repairs are additive; only implicated fields are re-requested.

Termination and guarantees:

> "The loop runs for at most Lmax iterations (typically 2 ∼ 3) and terminates when V(ẑ) = pass or the budget is exhausted. If it exits by budget, control escalates for human review or a safe lower-coverage path (no approvals, full audit trace)."

Scheduler integration:

> "The repair loop lies in the critical path before mid-pipeline checks. After completion, repaired fields seed the execution store, skipping redundant DocumentParser/DataValidator stages, and preserving parallelism downstream."

Table 1 — Extraction by scenario (required fields: invoice #, date, vendor, total):

| Scenario | total | TP | FP | FN | TN | precision | recall | f1 |
|---|---|---|---|---|---|---|---|---|
| Violation–Unknown Vendor (VU) | 40 | 35 | 1 | 0 | 4 | 0.9722 | 1.0000 | 0.9859 |
| Violation–Layout Drift and Noise (VL) | 40 | 23 | 5 | 0 | 12 | 0.8214 | 1.0000 | 0.9020 |
| Compliant–Clean Set (CC) | 40 | 29 | 1 | 2 | 8 | 0.9667 | 0.9355 | 0.9508 |
| Compliant–Month-End Batch (CM) | 40 | 34 | 0 | 2 | 4 | 1.0000 | 0.9444 | 0.9714 |
| TOTAL | 160 | 121 | 7 | 4 | 28 | 0.9453 | 0.9680 | 0.9565 |

## Policy guardrails and risk control
**Covers:** §4.7 (6) Policy Guardrails and Risk Control

PolicyRetrieval queries a lightweight policy store keyed by vendor, sector and currency, returning (i) existence flag, (ii) matched vendor identity, and (iii) the vendor's policy record (threshold, currency, terms). RiskControl compiles these clauses into executable checks and gates unsafe actions: hard violations halt; soft ones escalate with machine-readable justifications.

Violation definition — let E(v) denote existence of vendor v, a(i) total invoice for invoice i, τ(v) threshold for vendor v, c(i) inferred currency, and c*(v) policy currency. A violation occurs if any holds:

1. Unknown vendor: ¬E(v).
2. Threshold breach (unapproved): E(v) ∧ a(i) > τ(v) and no attached approval artifact.
3. Currency mismatch: E(v) ∧ c(i) ≠ c*(v).

Evaluation — policy decisions summarized by (TPV, FPV, FNV, TNV):

- TPV (True Positive Violation): the system correctly flags a true violation;
- FPV (False Positive Violation): the system flags violation when none exists;
- FNV (False Negative Violation): the system misses a true violation;
- TNV (True Negative Violation): the system correctly identifies compliance.

> "We report precision/recall/F1 scores for policy compliance."

Extended policy layer supports: (i) duplicate detection (same (vendor, invoice_number) within a lookback window T); (ii) black/whitelists; (iii) graded risk scoring s(i) = Σ_k w_k 1{rule_k(i)} for tiered routing (auto-approve / review / block); and (iv) enforcement of provenance that requires PO, receiving, and approval artifacts. Missing provenance automatically registers as a violation.

## Anomaly detection and handling
**Covers:** §4.8 (7) Anomaly Detection and Handling; Figure 3 caption

Signal construction:

> "For each vendor v, we maintain baselines over the amount fields and compute zMAD(x;v) = |x − median_v|/(1.4826 · MAD_v). An item is anomalous if zMAD > k_mad (default 3.5)."

When vendor data are sparse (MAD_v = 0 or few points), cohort (sector/currency) or global statistics substitute to avoid false spikes. Date sanity rule: any issue/due/payment date strictly after "today" is anomalous.

Routing playbook executes enrich → classify severity → route → act → close: (i) enrich with policy context and prior incidents; (ii) classify the severity; (iii) route to APIAccess holds, ticketing, or human review; (iv) act (notify vendor, request artifacts, schedule re-checks); (v) close with a structured disposition. Outcomes refresh vendor/cohort baselines and dashboards, preventing drift.

> "This design keeps anomaly detection statistically minimal (see Section 3) but operationally governed and auditable."

Figure 3 caption (verbatim): "Extraction performance by scenario for POLARIS. Grouped bars show Precision, Recall, and F1 across VU (Unknown Vendor), VL (Layout Drift/Noise), CC (Clean), and CM (Month-End). The plot highlights high recall under noise (VL) with a precision dip, and strong balance on clean/compliant settings."

## Outputs, auditability, and feedback; evaluation setup
**Covers:** §4.9 (8) Outputs, Auditability, and Feedback; §5 Evaluation intro

Decision-grade artifacts — for each input, POLARIS emits: (i) a validated JSON record with fields, confidences, and type signatures; (ii) a decision object (approve/hold/reject) with structured rationales tied to policy clauses and anomaly evidence; (iii) alerts and escalation targets; and (iv) a complete execution trace (selected DAG, per-node I/O, repair actions, and timing). These artifacts enable replay, independent verification, and seamless system ingestion.

Auditability by construction:

> "POLARIS logs traces and summaries—what plan ran, why it was chosen, what failed, and what was repaired. These logs update (i) planning priors (few-shot exemplars) and (ii) anomaly/policy baselines. Improvement is governed: exemplars, not opaque prompts, are updated, preserving predictability and reviewability."

Evaluation framing:

> "We evaluate POLARIS as a benchmarking framework for governed Agentic AI in enterprise workflows, using (i) a controlled synthetic suite that stresses policy governance, anomaly handling, and scheduler behavior (in Table 2), and (ii) the SROIE benchmark for document-centric extraction."

**Covers:** Execution-model scheduler and dependency invariants through dynamic prerequisites; §4.6 Validator-Gated Repair Loop with Algorithm 1 and Table 1; §4.7 Policy Guardrails and Risk Control; §4.8 Anomaly Detection and Handling; §4.9 Outputs/Auditability/Feedback; §5 evaluation-setup sentence.
