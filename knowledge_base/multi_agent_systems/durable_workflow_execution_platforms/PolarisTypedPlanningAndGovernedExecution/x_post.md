> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation — X post

## Post

Interesting read on invoice agents from a Jan 2026 arXiv paper: typed plans with policy checks before action.
Best of 5 plans, refix only bad fields in 2-3 tries.
Scaffold, not proof: policy F1 0.82, but 0.40 on noisy scans.
Gate real payments with it?
https://arxiv.org/abs/2601.11816

## Long version

Interesting read on invoice agents from a Jan 2026 arXiv paper: typed plans with policy checks before action.
Best of 5 plans, refix only bad fields in 2-3 tries.
Scaffold, not proof: policy F1 0.82, but 0.40 on noisy scans.
Gate real payments with it?

Plan in 3 steps:
- planner writes 5 different type-checked work plans
- selector picks the most compliant one, with reason saved
- validator refixes only bad fields in 2-3 tries, policy gate blocks bad payments before they go out

Numbers are narrow: extraction F1 0.957 on 40 synthetic invoices, 0.81 on SROIE receipts (a receipt reading test), anomaly precision 1.00. No cost, latency, or baseline comparison. Worth copying on one real flow and measuring escalation rate.
https://arxiv.org/abs/2601.11816

## Reply

POLARIS, arXiv Jan 2026 paper on governed invoice agents.

## Media

Figure 4 trace of invoice_bad_quality.jpg: normalized invoice through parser-validator repair loop ending in safe refusal (approved: false).

## Why this angle

The source says back-office agents should run as typed plans with policy gates before any side effect; the post carries it as "typed plans with policy checks before action". The scaffold-not-proof take was chosen because the headline averages hide noise fragility (policy F1 0.40 on layout-drift scans, Date/Total ~0.76 on SROIE) on only 40 synthetic invoices with no cost or baseline numbers. The bounded repair loop plus rubric selection was kept as the copyable pattern over the full agent list.
