[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# System Architecture: Separating Specification, Verification, Execution, and Interaction
**In one sentence:** GraphFlow separates specification, verification, execution, and user interaction into distinct components so that a compile-time verified core of acyclic sequential automations and a runtime-enforced durable engine with event-log replay together support reviewable agentic automation.
## Key points
- GraphFlow separates specification (GFL semantics + contracts), verification (proof-checked obligations for library admission), execution (event-log replay + operational enforcement), and user interaction to keep compile-time assurance independent from runtime durability.
- Verified-core automations are a restricted subset — acyclic and sequential, with verified nodes in lanes for static reasoning — admitted to the automation library only after requires/ensures, generated code and tests, and accepted proof obligations under formal semantics and stated action assumptions.
- Durable runtime workflows may include long-running behavior, retries, waits, and controlled cycles, executing under a durable engine with an append-only event log that guarantees deterministic replay when all nondeterministic outcomes used by workflow logic are recorded (replay reads from the log, not nondeterministic sources).
- Swimlane assignment `λ : V → L` is the explicit mode boundary: nodes crossing into "external", "human", or "AI" lanes are effect boundaries whose outcomes are recorded assumptions, optionally validated by runtime guards, with idempotency protocols where available.
- The agent loop observes `(o_t, m_t)`, acts via `a_t = π(o_t, m_t)` with `a_t ∈ {retrieve, author, edit, bind, launch, deploy}`, updates memory `m_{t+1} = U(m_t, o_t, a_t)`, operates over workflow artifacts (not arbitrary tool-call sequences), and does not decide each step unless an explicit AI node is in the diagram.
- The diagram is the execution specification: code generation (verified automations → generated code + proof obligations, diagram remains source of truth) and durable runtime execution (event-log semantics for cycles/retries/checkpointing) are orthogonal to the compile-time vs runtime guarantee modes; deployment is local (small-scale developer tool) or cloud (multi-tenant service with dashboards and tenant/workspace isolation).
- Verification cost scales with diagram size and predicate complexity (proof checking dominates when enabled); runtime cost is dominated by external I/O and event-log growth roughly proportional to executed steps, with limits set by CI timeouts/memory budgets and large deployments requiring backpressure plus append-only logs, checkpointing, retries, and idempotency-key skipping.
---
## 1.4. System Architecture
GraphFlow "separates specification, verification, execution, and user interaction into distinct components to keep compile-time assurance and runtime durability independent."

| Term | Definition in chunk |
|---|---|
| formal specification | GFL semantics + contracts |
| formal verification | proof-checked obligations for library admission |
| durable execution | event-log replay + operational enforcement |

**Covers:** 1.4. System Architecture
## 1.5. Verification Model: Compile-Time and Runtime Guarantees
- "GraphFlow separates compile-time verification from runtime enforcement."
- Verified-core automations (compile-time verified): restricted subset of diagrams that are "acyclic and sequential" with verified nodes in lanes for static reasoning; compile into reusable automations with "explicit requires/ensures, generated code and tests, and proof obligations that must be accepted before admission to the automation library"; each admitted automation is "formally verified with respect to its declared contracts under the formal semantics and stated action assumptions (Appendix D)."
- Durable runtime workflows (runtime enforced): full production diagrams "may include long-running behavior, retries, waits, and controlled cycles"; execute under a durable engine recording nondeterministic outcomes in an "append-only event log" and enforcing contracts at boundaries "when enabled"; "GraphFlow guarantees deterministic replay when all nondeterministic outcomes used by workflow logic are recorded in the event log. Replay reads from the log rather than consulting nondeterministic sources."
- Boundary: "nodes that cross into 'external', 'human', or 'AI' lanes are treated as effect boundaries whose outcomes are assumptions recorded for replay and optionally validated by runtime guards"; external APIs, human and AI decisions modeled as assumptions via "explicit contracts and, where available, idempotency protocols."
- Two modes reused throughout the paper: "a compile-time verified core and runtime-enforced guarantees" — reusable specification-backed capabilities an agent may invoke vs. workflows requiring monitoring/governance due to effectful systems and human judgment.

**Covers:** 1.5. Verification Model
## 1.5.1. Guarantees
"GraphFlow's guarantees are semantic guarantees relative to explicit contracts and formal semantics, not correctness-by-replay."

| Scope | Guarantees |
|---|---|
| Compile-time (library admission) | contract soundness for workflow-automation semantics (Appendix D); composition compatibility (postconditions imply downstream preconditions); structural admissibility (e.g., rejects cycles); verified-core admission requires verified lane assignment, structural restrictions, accepted proof obligations |
| Runtime (durable execution) | deterministic replay for fixed initial state + event log (Appendix D); retry safety under stated idempotency assumptions; optional boundary guards for contracts and invariants |

Non-goals: "determinism improves auditability but does not imply domain truth. External systems, AI and human judgments remain assumptions."

**Covers:** 1.5.1. Guarantees
## 1.6. Human-in-the-Loop and Boundary Modeling
- Swimlanes classify each node as "runtime, external system, AI or human", determining "(1) what can be verified, (2) what must be recorded for replay, and (3) where approvals or checkpoints are required."
- "humans validate intent and approve boundary actions, while the runtime executes the diagram deterministically and produces auditable traces."
- "Escalation is a first-class behavior (pause/approve/route), so failures or contract violations become reviewable events rather than silent drift."

**Covers:** 1.6. Human-in-the-Loop and Boundary Modeling
## 1.7.1. Agent Loop
- Agent defined as iterative decision process: environment state `s_t`, observation `o_t = Obs(s_t)`, memory `m_t`, policy `a_t = π(o_t, m_t)`, memory update `m_{t+1} = U(m_t, o_t, a_t)`.
- In GraphFlow actions operate "over workflow artifacts, not over arbitrary tool-call sequences": at each turn the agent may "(1) retrieve relevant blueprints from the repository, (2) propose a new diagram or a bounded edit, (3) bind a cohort and parameters, and (4) launch a run (one-off) or deploy a scheduled/background automation."
- "Execution of nodes is performed by the GraphFlow runtime under the selected diagram. The agent is not called to decide each next step unless an explicit AI node is part of the diagram."
- Action set: `a_t ∈ {retrieve, author, edit, bind, launch, deploy}`.
- "Control flow is therefore defined by the selected diagram, while nondeterminism is confined to explicit boundary nodes (external systems, AI and human judgment) whose outcomes are recorded for audit and replay."

**Covers:** 1.7.–1.7.1. Agent Loop
## 1.7.2.–1.7.3. Agent Modes and Integration
- Same loop in two modes: authoring mode (consultant: draft/refine diagrams, recommend pre-approved automations, define cohort and dashboard checks for safe operation) vs invocation mode (resolve natural-language request to existing approved diagram, bind parameters, launch one-off run); in both modes freedom constrained to "repository-backed workflows and bounded edits" with the runtime engine executing the workflow.
- "agents do not synthesize workflows ad hoc. Instead, they select existing diagrams or propose bounded modifications, bind inputs, and execute under formal semantics"; this "reduces behavioral variance by stabilizing control flow, isolating nondeterminism at explicit boundaries, and producing replayable execution traces suitable for audit and human review."

**Covers:** 1.7.2. Agent modes – 1.7.3. Agent Integration: Process Selection vs Process Synthesis
## 1.7.4. Diagram-as-Specification Architecture
- "The visual diagram is the execution specification: generated artifacts and durable runtime behavior are mechanically derived from it."
- Design goals: reduce drift and improve reviewability via mechanically derived artifacts; runtime executes diagram semantics directly for long-running instances; humans review diagrams as first-class artifact "rather than relying solely on AI-generated workflow structure."
- Canonical artifact and execution modes (orthogonal to compile-time vs runtime guarantee modes): code generation for verified automations ("The diagram remains the source of truth. Any change to behavior requires regenerating artifacts from the updated diagram.") vs durable runtime execution for long-running instances (runtime cycles, retries, checkpointing via event log; "prioritizes durability and observability over minimal runtime footprint").
- Deployment modes: local (small scale, developer tool for small-scale workflows and validation) vs cloud (large scale, multi-tenant service with "durable execution, operational dashboards, and tenant/workspace isolation").
- Formal graph model: "Diagrams are directed graphs G = (V, E) equipped with assignment functions (Appendix D), such as the swimlane assignment λ : V → L"; swimlanes are semantic classifications (e.g., runtime, external system, human) determining verification eligibility and audit requirements; verified-lane nodes interpreted by verifier, boundary-lane nodes treated as effectful steps recorded for replay and optionally validated by runtime guards.

| Node type | runtime · compile-time meaning |
|---|---|
| task | work item · local computation |
| meeting | coordination · external system call |
| report | information artifact · in-memory value |
| object | physical entity/material · persistent storage |
| decision | decision point · conditional branch |
| queue | ordered queue · iteration/loop |
| milestone | phase marker · return/final output |
| wait | delay/interrupt · delay/event listener |
| diagram | run another diagram · module call |

- Nodes may contain subdiagrams (nested models) for decomposition/iteration; all nodes assigned to swimlanes determining verification eligibility and responsibility.
- Edge types: sequential flow `to`; control flow `yes, no, maybe`.
- "Because the diagram is the authoritative execution specification, generated code and runtime behavior remain mechanically synchronized with the visual model."

**Covers:** 1.7.4. Diagram-as-Specification Architecture – 1.7.4.2. Deployment Modes
## 1.7.5. Scalability and Execution
- "Verification cost scales with diagram size and predicate complexity. Proof checking dominates when enabled."
- "Runtime cost is dominated by external I/O and event-log growth (roughly proportional to executed steps)."
- "Practical limits are set by CI timeouts and memory budgets. Large deployments require backpressure (concurrency and rate limits) and observability."
- Runtime provides "append-only event logs, checkpointing, retries, and deterministic replay, skipping previously executed effects via idempotency keys."

**Covers:** 1.7.5. Scalability and Execution
