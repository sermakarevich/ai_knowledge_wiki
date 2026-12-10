> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation — In Plain Language

This is a plain-language guide to POLARIS, a system for letting AI agents handle
office paperwork safely, written only from the digest and wiki.

## What is this about?

POLARIS stands for Policy-Aware LLM Agentic Reasoning for Integrated Systems. It automates
back-office jobs like invoice processing, where messy inputs must turn into trustworthy decisions.
Think of it like this: instead of asking one AI chatbot to "just handle it," POLARIS breaks
the job into small specialist agents that pass clearly labeled work to each other, checks
the plan before running it, and keeps a full receipt of everything that happened.

The whole loop has three steps, called plan–select–act:

1. Plan: draw up several different ways to do the job.
2. Select: pick the one that best follows the rules.
3. Act: run it carefully, with checks that stop risky actions before they happen.

The end result is not just an answer. It is a validated record, an approval or rejection
with reasons, plus an audit trail showing what ran, why it was chosen, and what was fixed.
In the reported tests, this reached 0.81 micro-F1 on the SROIE receipt-extraction set
and 0.95–1.00 precision for anomaly routing on a controlled synthetic suite.

## Why does it matter?

Office work in finance and accounting has strict requirements. Every action must be:

- auditable: you can replay what happened;
- predictable: it runs the same reliable way each time;
- policy-aligned: it follows spending limits, currency rules, and approval rules;
- governed before side effects: nothing irreversible happens without a check;
- measurable: you can score it with repeatable numbers.

Ordinary multi-agent setups often fail here because they:

- pass untyped free-form text between agents, so mistakes slip through;
- generate many similar plans by re-prompting, without guaranteeing real variety;
- lack compiled policy checks that block bad actions in advance;
- do not reuse past experience in a reviewable way.

POLARIS is an attempt to fix that gap: make the planning typed, the choice
rule-based and reviewable, and the execution guarded and repairable.

## How does it work?

Step 0 — Clean up the input.

Everything starts messy: PDFs, scans, emails, chat messages, or system events. An InputNormalizer
agent converts each raw input into one canonical JSON record called tau. That record says what
kind of task it is, where it came from, and what instruction came with it.

Step 1 — Propose several different plans.

A Chain-of-Action planner looks at the tidy record and proposes K candidate plans, usually 5.
Each plan is a DAG: a map of agent steps with arrows showing what must finish before what starts.

Two rules keep plans sound:

- Type checking: an arrow is only allowed if the output type of one agent
  matches the input type the next agent expects.
- Compliance ordering: some orders are mandatory, such as parse, then validate,
  then risk check or approval. Month-end jobs must schedule before reporting.

Variety is enforced during generation, not after. Candidates must differ in their core chain
of steps or wiring, so the system compares real alternatives instead of near-copies.

Step 2 — Pick one plan with a scorecard.

A ReasoningAgent scores each candidate and picks the winner. It uses a simple weighted score
over compliance, safe sequencing, parsimony (keep it short), and prior plausibility.
Any plan that breaks a hard policy or type rule is thrown out before scoring.
The choice is emitted as small JSON, like `{ chosen_index, reason }`. It does not invent
new steps or change types. That JSON becomes part of the audit trail.

Step 3 — Run the plan with guards and repairs.

A scheduler runs the chosen map. A step becomes ready only when all its parents finished.
In practice: DocumentParser first, then middle checks in parallel (policy, risk, anomaly,
matching), then Approval and ReportGenerator last as sinks.

Two safety nets sit around execution:

- Bounded repair loop: parsing is the most fragile part. If fields are missing, confidence
  is low, or validation fails, the system re-asks only for the broken fields, with hints
  like "look again at this region for the date." At most 2–3 tries, then it accepts the fix
  or escalates to a human or a safe no-approval path.
- Policy and anomaly layer: before any external action, compiled checks run. Unknown vendor,
  over-limit spending without approval, or wrong currency counts as a violation. Hard violations
  halt; soft ones escalate with a machine-readable reason. Odd amounts are flagged with a robust
  vendor-wise score plus a rule that future dates are anomalous.

A concrete trace helps: a blurry emailed invoice is normalized, the plan DocumentParser →
DataValidator → PolicyRetrieval → Approval is selected, the repair loop asks three times about
invoice number, date, and vendor, and when fields stay missing the system safely returns
"approved: false" for parsing error instead of approving blindly.

## Where can this be used?

The motivating use is document-centered finance work:

- accounts payable and invoice processing;
- contract checks and vendor onboarding;
- month-end batches that must schedule before reporting;
- anomaly triage: enrich, score severity, route to hold, ticket, or human;
- any regulated workflow that needs validated records and audit-ready reports.

The pattern generalizes to any back-office flow where inputs are heterogeneous but outputs
must be decision-grade: clean record, reasoned decision, alerts, and a complete trace.

## Conclusions & takeaways

- Typed plans beat free-form chat chains for regulated work: declared inputs and outputs
  catch wiring mistakes early.
- Diversity plus a rubric beats best-of-N guessing: compare genuinely different options,
  then pick with explicit compliance, sequencing, and simplicity rules.
- Guard before acting: validators, policy checks, and anomaly scores sit in front of
  side effects, not behind them.
- Repair narrowly and bound the retries: fix only failing fields, at most a few tries,
  then escalate safely with a full log.
- Logs are a feature: plans, choices, repairs, and timings feed future examples and
  baselines without editing hidden prompts, keeping improvement reviewable.
- Measured behavior matches the design: strong extraction, high precision on unknown-vendor
  violations, near-perfect anomaly precision, graceful refusal when parsing fails.

## Jargon decoder

| Term | What it means in plain language |
| --- | --- |
| Typed agent | A specialist AI step that declares exactly what inputs it needs and what outputs it produces. |
| I/O contract | That declaration of input and output types, used to check that two steps fit together. |
| DAG plan | A work map of steps and arrows with no loops; a step runs only after its parents finish. |
| Chain-of-Action planner | The component that drafts several different work maps for the same task. |
| ReasoningAgent / selector | The judge that scores the candidate maps on rules and picks one, with a written reason. |
| Validator-gated repair loop | A short retry cycle: check the parse, re-ask only for broken fields, stop after 2–3 tries. |
| Policy guardrail | A pre-compiled business rule, like a spending limit, that blocks or reroutes risky actions. |
| Anomaly score (zMAD) | A robust check for "this amount looks odd for this vendor," tolerant of outliers. |
| Audit trail / decision object | The full receipt: which plan ran, why, what failed, what was fixed, and the final decision. |
| Parsimony | A preference for the shortest plan that still does the job, with no extra steps. |
