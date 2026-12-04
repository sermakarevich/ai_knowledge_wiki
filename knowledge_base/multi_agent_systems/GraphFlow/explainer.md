> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# GraphFlow: An Architecture for Formally Verifiable Visual Workflows Enabling Reliable Agentic AI Automation — In Plain Language

## What is this about?

Think of GraphFlow as "flowcharts you can actually run — and check."

Instead of letting an AI assistant improvise a multi-step task one tool
call at a time, a team draws the whole process as a diagram: what happens
first, what happens next, who or what does each step, and what data each
step needs. That diagram is not just documentation. It is the program.

The runtime executes the diagram directly, and a restricted core of simple
diagrams can also be mathematically checked before anyone is allowed to
reuse them.

In short: draw the process once, check it carefully, then let the agent
pick that approved drawing instead of inventing its own plan each time.

## Why does it matter?

Small mistakes add up fast in long automated processes.

The paper uses a simple illustration: if each of 10 steps is 90% reliable,
the whole 10-step chain succeeds only about 35% of the time. To reach 90%
overall success, every single step must be roughly 99% reliable.

That matters in hospitals, customer service, logistics, and anywhere an AI
agent touches real records, orders, money, or patient care. A chatbot that
gives one wrong refund answer can create legal liability. A clinical helper
that misplaces one order can disrupt care.

Existing workflow tools are good at the plumbing — retries, waiting,
restarting after crashes — but they rarely prove the process itself is
correct. AI agents are flexible, but their behavior shifts with wording,
randomness, and hidden assumptions, which makes them hard to audit.

GraphFlow tries to combine the two strengths: the stability and reviewability
of a visible diagram plus the flexibility of an AI helper working inside it.

## How does it work?

There are two complementary halves: checking before running, and recording while running.

**1. The diagram is the specification.**

A diagram says which steps exist, how they connect, what data flows between
them, who is responsible for each step, and what should be monitored. Code,
tests, and dashboard queries are generated from that diagram, so changing
behavior means changing the diagram first. Nothing silently drifts apart.

**2. A small verified core is checked at compile time.**

Only simple diagrams qualify: no loops, straight-line flow, with checkable
steps in approved lanes. Each step declares a contract — "what must be true
before I run" and "what I promise afterward." A checker confirms the pieces
fit together: the promise of one step must satisfy the requirement of the
next. Only checked diagrams enter the shared library of reusable automations.

The AI may suggest diagrams, contracts, or fixes, but it cannot admit its own
work. Admission needs mechanical checks and, when enabled, machine-checked
proofs. Humans still decide whether the contracts describe the right real-world
intent.

**3. The full process runs on a durable runtime.**

Real processes need waiting, retries, approvals, and occasional loops back to
an earlier step. The runtime supports all of that and writes every outside
result into an append-only event log. If the system crashes, it replays from
the log instead of repeating side effects. That gives deterministic replay:
the same log plus the same starting point reproduces the same run for audit
and debugging.

**4. Swimlanes mark trust boundaries.**

Every node belongs to a lane such as runtime, external system, human, or AI.
Lanes inside the system can be reasoned about in advance. Lanes outside it —
hospital records, a doctor's approval, an AI judgment call — are treated as
assumptions: recorded, optionally guarded by runtime checks, and audited.
That makes it visible where certainty ends and judgment or outside systems begin.

**5. Agents select and launch, not improvise.**

The agent's job shrinks to: find a suitable approved diagram, fill in
parameters such as a patient group or threshold, and launch it. Even a one-off
request like "send a proposal to customer X" is matched to an approved diagram
and run as a durable, logged, replayable execution. The agent does not decide
each next step unless the diagram explicitly contains an AI decision node.

## Where can this be used?

The paper's main example is clinical care coordination.

In a year-long pilot across three clinics, 8,728 enrolled patients each
triggered one workflow run, with 97.08% reaching completion. The failures
were almost all at the boundary with the outside records system — missing
permissions or duplicated and deleted records — not broken diagram logic.

That pattern generalizes to any mission-critical, multi-step automation:

- Hospital order and screening pipelines where handoffs cross departments.
- Customer operations where agents issue refunds, proposals, or tickets.
- Regulated back-office jobs needing approvals, audit trails, and replay.
- Data and monitoring loops with daily counts such as "ordered vs. completed."
- Anywhere retries, human review, and external software meet in one process.

What is already running today is the diagram language, the durable runtime
with replay, cohort search, dashboards, and boundary logging. The proof-checked
verified core is specified and under development, with production rollout and
a follow-up evaluation planned.

## Conclusions & takeaways

- Make the diagram the program, so reviewers see the same artifact the machine runs.
- Check the simple reusable core in advance with explicit contracts, rather than validating everything at runtime.
- Log everything outside your control, so failures point at a visible boundary instead of silent drift.
- Treat AI as a helpful proposer, not the final authority: suggestions in, mechanical checks required.
- Expect most real failures at organizational and system boundaries — permissions, stale data, third-party behavior — and design those boundaries to be explicit, guarded, and auditable.
- Reproducibility is not correctness: replay tells you what happened, while contracts and proofs say whether it was supposed to happen.
- The pilot supports the plumbing half of the story, not yet the proof half; the verification results are still to come.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Executable specification | The diagram itself runs the process, so the picture and the program cannot disagree. |
| Verified core | A small set of simple, loop-free diagrams eligible for advance mathematical checking. |
| Precondition / postcondition | "What must be true before this step" and "what this step promises afterward." |
| Composition obligation | The check that one step's promise satisfies the next step's requirement. |
| Durable execution | The run survives crashes, waits, and retries without losing its place. |
| Append-only event log | A write-once history of outside results used to replay a run exactly. |
| Deterministic replay | Re-running from the same log reproduces the same behavior for audit and debugging. |
| Swimlane | A labeled row showing who is responsible: the system, an outside service, a human, or AI. |
| Boundary node | A step that depends on the outside world, recorded as an assumption rather than a proven fact. |
| Trust boundary | The line between the checked machinery you trust and the outside inputs you only audit. |
