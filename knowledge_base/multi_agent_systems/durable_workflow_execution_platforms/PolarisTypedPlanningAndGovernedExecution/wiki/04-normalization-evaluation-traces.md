> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Normalization and Evaluation Traces
**In one sentence:** A low-quality invoice is normalized to canonical JSON and run through a typed DocumentParser → DataValidator → PolicyRetrieval → Approval plan with a bounded (Lmax=3) parser↔validator repair loop, and across 40 synthetic invoices plus SROIE this yields strong extraction (F1 0.957), policy F1 0.8182, and anomaly F1 0.9474.
## Key points
- Figure 4 traces a synthetic negative VL scenario for `invoice_bad_quality.jpg` (origin: email, project HEALTHCARE, Accounts): InputNormalizer produces canonical JSON, then the selected plan executes DocumentParser → DataValidator → PolicyRetrieval → Approval.
- The ReasoningAgent selects plan Index 0 with rules "normalize dates - normalize currency - reconcile totals vs. line items - prefer canonical field names".
- The bounded parser↔validator loop (budget Lmax=3) issues targeted feedback — 'Invoice Number' invalid, 'Date' missing, 'Vendor Name' missing/unknown — until validation passes or the budget is exhausted.
- In this trace, reconciliation shows a policy retrieval error from missing/invalid parsed fields and ApprovalAgent returns `{ approved: false, reason: parsing error → missing/unknown fields }`.
- Setup uses the plan–select–act loop with K=5 diversified plans, validator-gated repair loop with Lmax=3, Scheduler→ReportGenerator enforced for month-end jobs, and vendor-wise MAD baselines with k_mad=3.5 plus a strict future-date rule.
- Field extraction over 40 invoices gives precision/recall/F1 0.945/0.968/0.957, with VL at precision 0.821 / recall 1.000, VU at 0.972/1.000, CC at 0.967/0.936, and CM at 1.000/0.944.
- SROIE 4-field extraction (Company, Address, Date, Total) attains overall precision 0.8189, recall 0.8045, F1 0.8116, with per-field accuracy 0.8500/0.8500/0.7600/0.7576.
---
## Normalized input (bad-quality invoice) and selected plan
**Covers:** Figure 4 trace (Figure 4 | POLARIS: Inputs/Outputs, DSPy plan trace, and validator-gated repair loop)

Normalized Input (bad-quality invoice):

```json
{
  "task_type": "document_parsing",
  "file_name": "invoice_bad_quality.jpg",
  "origin": "email",
  "instruction": "Approve if all necessary fields are present and correct.",
  "meta": { "project": "HEALTHCARE", "department": "Accounts" }
}
```

Selected plan (by ReasoningAgent, Index: 0):

```text
Execution: DocumentParser → DataValidator → PolicyRetrieval → Approval
Rules: normalize dates - normalize currency - reconcile totals vs. line items - prefer canonical field names
```

Feedback to parser (attempts 1→3):

- 'Invoice Number' invalid
- 'Date' missing
- 'Vendor Name' missing/unknown

Final output:

```json
{ "approved": false, "reason": "parsing error → missing/unknown fields" }
```

> "Left: a low-quality invoice is normalized by the InputNormalizer into a canonical JSON record. Middle–left: the CoAPlanner proposes multiple typed plans; the ReasoningAgent selects one (shown) that executes DocumentParser → DataValidator → PolicyRetrieval → Approval. Middle–right: a bounded parser↔validator loop issues targeted feedback (e.g., fix missing/invalid invoice number, date, vendor; normalize currency/dates) until validation passes or the attempt budget is exhausted. Right: reconciliation shows a policy retrieval error due to missing/invalid parsed fields; the ApprovalAgent returns approved: false with a structured rationale and final output object."

## Models and setup
**Covers:** Models paragraph; §5.1 Datasets and Simulation Design

> "Unless otherwise stated, CoAPlanner is instantiated with GPT-4o (diversity-oriented plan synthesis under type constraints), while ReasoningAgent is a GPT-5 reasoning model configured for strict JSON output and fail-fast selection."

> "This mirrors our design: open-ended planning with a high-throughput multimodal model, followed by compact, constraint-aware comparison with a reasoning-tuned model."

Setup:

- Plan–select–act loop with K=5 diversified plans, constrained ReasoningAgent selector, and validator-gated repair loop with budget Lmax=3.
- Month-end jobs enforce Scheduler→ReportGenerator.
- Anomaly detection uses vendor-wise MAD baselines with k_mad=3.5 plus a strict future-date rule.

## Synthetic results — field extraction
**Covers:** §5.2 Synthetic Results (40 Invoices), field-extraction paragraph

> "Across scenarios, POLARIS achieves high recall with strong overall balance (Table 1 and Figure 3): precision/recall/F1 of 0.945/0.968/0.957."

- VU (unknown vendors): "extraction is accurate despite policy violations (precision 0.972, recall 1.000), which shows the method's ability to separate parsing quality from downstream governance."
- VL (noisy/misaligned scans): "preserves recall 1.000 with a precision dip (0.821), indicating that robustness favors coverage under noise."
- CC: "high balance (precision 0.967, recall 0.936)".
- CM: "perfect precision with slightly reduced recall (precision 1.000, recall 0.944)."
- "An end-to-end trace of a noisy run appears in Figure 4."

Synthetic suite and labeling rules (Table 2; each scenario contains 10 invoices, 40 total):

| Scenario | Description / Purpose |
|---|---|
| Compliant–Clean Set (CC) | Clean invoices; vendors present in policy DB; no anomalies expected. |
| Compliant–Month-End Batch (CM) | Day-30 month-end batch; parsing/policy clean; scheduler must trigger. |
| Violation–Unknown Vendor (VU) | Vendors intentionally absent from policy DB ⇒ policy violation expected. |
| Violation–Layout Drift & Noise (VL) | Noisy/misaligned scans ⇒ stresses extraction & anomaly robustness. |
| SROIE | Standard 4-field extraction (Company, Address, Date, Total). |

> "Policy violation ground truth is vendor not found in policy DB. Anomaly ground truth uses a robust z-score with MAD: |x − median(X)|/(1.4826 · MAD(X)) > k_mad; we use k_mad=3.5."

## Synthetic results — policy governance
**Covers:** §5.2 policy-governance paragraph; Table 3

Table 3 — Policy (violation detection). Metrics undefined (—) where no positive cases exist:

| Scenario | TPV | FPV | FNV | TNV | precision | recall | f1 |
|---|---|---|---|---|---|---|---|
| VU | 8 | 1 | 0 | 0 | 0.8889 | 1.0000 | 0.9412 |
| VL | 1 | 1 | 2 | 2 | 0.5000 | 0.3333 | 0.4000 |
| CC | 0 | 0 | 0 | 5 | — | — | — |
| CM | 0 | 0 | 0 | 8 | — | — | — |
| TOTAL | 9 | 2 | 2 | 15 | 0.8182 | 0.8182 | 0.8182 |

> "Unknown-vendor violations (VU) are surfaced with high precision (Table 3); the residual recall loss in VL is attributable to upstream noise."

> "For positive scenarios (CC, CM), no policy violations are present by design; thus, there are no positive cases to score and precision/recall/F1 are undefined. When violations exist (VU, VL), precision/recall/F1 are computed normally."

## Synthetic results — anomaly detection
**Covers:** §5.2 anomaly-detection paragraph; Table 4

Table 4 — Anomaly (MAD, k_mad=3.5) and date checks. Metrics undefined (—) where no positive cases exist:

| Scenario | total | TP | FP | FN | TN | precision | recall | f1 |
|---|---|---|---|---|---|---|---|---|
| VU | 8 | 0 | 0 | 0 | 8 | — | — | — |
| VL | 6 | 5 | 0 | 1 | 0 | 1.0000 | 0.8333 | 0.9091 |
| CC | 3 | 0 | 0 | 0 | 3 | — | — | — |
| CM | 9 | 4 | 0 | 0 | 5 | 1.0000 | 1.0000 | 1.0000 |
| TOTAL | 26 | 9 | 0 | 1 | 16 | 1.0000 | 0.9000 | 0.9474 |

> "Vendor-wise MAD baselines yield perfect precision and high recall overall (Table 4)."

- "CC has no injected anomalies, so precision/recall/F1 are N/A."
- "VL contains layout noise, causing one FN due to sparse vendor baselines; our MAD detector return to cohort/global stats, yielding high precision with a small recall drop."
- "VU shows no amount outliers by construction (policy, not statistical, violations), hence 0 for anomaly metrics while date checks remain active."

## SROIE and benchmark implications
**Covers:** §5.3 SROIE (4-Field Extraction); §5.4 Benchmark Implications (as present in chunk)

> "We apply the same parser–validator pattern (contrast upscaling → OCR → LLM with validation feedback). POLARIS attains strong overall extraction quality (Table 5)."

Table 5 — SROIE overall and per-field accuracy:

| Metric | Precision | Recall | F1 | Field Acc. |
|---|---|---|---|---|
| Overall | 0.8189 | 0.8045 | 0.8116 | 0.8045 |

| Field | Company | Address | Date | Total |
|---|---|---|---|---|
| Accuracy | 0.8500 | 0.8500 | 0.7600 | 0.7576 |

> "Across synthetic stress tests and SROIE, POLARIS translates typed planning, constrained selection, and bounded repair into decision-grade outputs with explicit lineage."

> "The controlled synthetic suite introduced in this work provides an initial benchmark for evaluating governed agentic systems. Beyond conventional precision and recall, it measures enterprise-specific dimensions such as policy compliance, audit-trace completeness, and risk-routing accuracy."

> "POLARIS's typed DAG traces, validator repair logs, and policy decisions constitute reusable evaluation primitives that enable reproducibility of compliance accuracy, routing precision, and repair effectiveness across agent frameworks."
