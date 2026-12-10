[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# GraphFlow: An Architecture for Formally Verifiable Visual Workflows
**In one sentence:** GraphFlow treats visual workflow diagrams as the executable specification — with compile-time proof-checked contracts for a restricted acyclic verified core plus a durable append-only-log runtime with explicit swimlane trust boundaries — to stop per-step errors from compounding in mission-critical agentic AI automation.
## Key points
- Compounding-error math motivates the design: under an idealized independent identical-step model, 10 steps at 90% per-step reliability yields only ~35% end-to-end success (0.9^10 ≈ 0.35, ~65% fail), and reaching 90% overall requires ~99% per-step reliability (0.99^10 ≈ 0.90).
- Workflow diagrams are the single executable artifact defining data scope, execution semantics, and monitoring, shifting agentic work from ad hoc tool-call planning to authoring, selecting, parameterizing, and launching pre-approved workflows executed by the runtime.
- Verified core (compile-time) admits only a restricted class — acyclic, sequential diagrams with verified nodes confined to statically-reasoned lanes — whose contracts (preconditions, postconditions, composition obligations) must be proof-checked before admission to a shared library.
- Durable runtime executes full production diagrams including long-running behavior, retries, waits, and controlled cycles (e.g. decision-to-earlier-step retry loop), recording nondeterministic outcomes in an append-only event log for deterministic replay and optional boundary contract enforcement.
- Swimlanes make trust boundaries explicit (runtime vs. external systems vs. AI and humans), separating verified logic from external systems, human judgment, and AI decisions so the workflow is reviewable as an end-to-end system.
- A year-long pilot across three clinical sites executed 8,728 cohort-enrolled workflow runs with 97.08% completion under an early prototype without the verified-core subsystem, with observed failures localized to external integrations.
- The formal semantics and proof-checked admission described in this chunk are specified and under active development; evaluation of the verified core is reserved for a follow-up paper.
---
## Abstract
**Covers:** Title block, authorship, Abstract

Title: "GraphFlow: An Architecture for Formally Verifiable Visual Workflows Enabling Reliable Agentic AI Automation" by Drewry H. Morris V, Luis Valles MBA, and Reza Hosseini Ghomi, MD, MSE (MedFlow, Inc.), dated January 16, 2026.

Core claims (verbatim logic):
- "GraphFlow is a visual workflow system designed to improve the reliability of agentic AI automation in multi-step, mission-critical processes."
- Idealized model: "a ten-step process with 90% per-step reliability completes successfully only 35% of the time."
- Diagnosis: "Existing workflow platforms deliver durable execution and observability but offer few semantic correctness guarantees, and agentic systems plan at inference time, making behavior sensitive to prompt variation and difficult to audit."
- Mechanism: "treating workflow diagrams as the executable specification, a single artifact defining data scope, execution semantics, and monitoring."
- Compile time: "a restricted class of diagrams is specified to produce reusable automations whose contracts (preconditions, postconditions, and composition obligations) are required to be proof-checked before admission to a shared library."
- Runtime: "a durable engine records outcomes in an append-only event log and can enforce contracts at system boundaries, supporting replay, retries, and audit."
- Boundaries: "Swimlanes make trust boundaries explicit, separating verified logic from external systems, human judgment, and AI decisions."

Pilot results (exact numbers):

| Metric | Value |
|---|---|
| Duration / sites | Year-long pilot across three clinical sites |
| Cohort-enrolled runs | 8,728 workflow runs |
| Completion rate | 97.08% |
| Prototype scope | Early prototype without the verified-core subsystem |
| Failure localization | Observed failures localized to external integrations |

Status qualifier (verbatim): "The formal semantics and proof-checked admission described here are specified and under active development. Evaluation of the verified core is reserved for a follow-up paper."

## 1. Introduction — the compounding-reliability problem
**Covers:** Section 1, error-compounding model through systems-thinking framing

Error-compounding model (exact):
- Assumption stated as idealized: step failures independent, identical per-step reliability.
- 10 steps × 90% per-step → ~35% overall (0.9^10 ≈ 0.35), so roughly 65% of workflows would fail.
- 90% overall under the same model requires each step ≈99% reliable (0.99^10 ≈ 0.90).
- Caveat given in source: "These assumptions rarely hold exactly in practice: real workflows exhibit correlated failures (shared upstream outages) and mitigating behavior (retries, human fallback), so end-to-end rates can be worse or better than the iid bound predicts." Qualitative point retained: "small per-step error rates accumulate rapidly across long workflows."

Mission-critical evidence cited (no new facts added):
- Healthcare: IBM Watson for Oncology failed to reach meaningful clinical deployment after substantial investment, MD Anderson terminating its flagship partnership over integration problems and misalignment with real clinical data [1], [2].
- Raji et al.: many deployed AI systems do not work outside controlled environments, with a taxonomy of functionality failures; burden of proof for functionality should rest with deployers [3].
- Medical AI trust requires specialized expertise; failures risk eroding public confidence [4].
- Cancer-Myth benchmark: LLMs frequently fail to correct dangerous false presuppositions in patient questions, unreliable for unsupervised clinical use [5].
- Healthcare chatbots need human-AI interaction design and transparency, not just accuracy [6].
- Cross-domain recurrence (customer service, manufacturing, logistics) [3], including airline chatbot misinformation producing legal liability when a tribunal held the carrier responsible for incorrect refund statements [7].

Non-determinism vs. determinism:
- "many agentic workflows are non-deterministic: given the same inputs, they may produce different outputs due to AI model variability, prompting inconsistencies, or stochastic decision-making," making verification, debugging, and reliability assurance extremely difficult.
- "Determinism improves reproducibility and debugging, but it does not by itself imply semantic correctness or domain validity."
- "Traditional low-code platforms validate workflows at runtime, creating additional risks when deploying AI-generated workflows in critical domains."

Planning gap (agent role constraint):
- "For agentic AI, the reliability gap is often a planning gap. Agents must infer multi-step processes from natural language, choose tools, sequence actions, and recover from failures, making behavior sensitive to prompt variation, model stochasticity, and implicit assumptions."
- Constraint: "agent actions are constrained to authoring, selecting, parameterizing, and launching pre-approved workflows, while execution is performed by the workflow runtime."
- Shift: "from ad hoc tool-call planning to workflow authoring and invocation: the agent proposes or selects a diagram, binds a cohort and parameters, and launches execution under the diagram's semantics."

Three pillars / human-AI complementarity:
- "humans excel at strategic judgment, contextual understanding, and noticing when something is wrong at a system level, while modern models excel at pattern-heavy transformation, synthesis, and anomaly detection in large datasets [8], [9], [10]."
- Failure mode: automation bias — "people over-trust machine output and disengage from critical review [11], [12]."
- Design response: "humans validate intent, scope, and process structure by reviewing diagrams, contracts, and boundaries, while the runtime executes those diagrams deterministically and produces auditable traces."

Systems-thinking boundary claim:
- "reliability failures often originate at boundaries between tools, teams, and handoffs when responsibilities and assumptions are implicit."
- Fix: "making responsibility explicit via swimlanes (runtime, external systems, AI and humans), the workflow becomes reviewable as an end-to-end system rather than a collection of isolated steps [13]."

## 1.1 Two Execution Modes at a Glance
**Covers:** Section 1.1, verified core vs. durable runtime

| Mode | Scope | Mechanisms |
|---|---|---|
| Verified core (compile-time) | Restricted class: acyclic and sequential diagrams, verified nodes confined to lanes intended for static reasoning | Compiles into reusable automations whose contracts (preconditions, postconditions, composition obligations) must be proof-checked before shared-library admission |
| Durable runtime | Full production diagrams: long-running behavior, retries, waits, controlled cycles (e.g. retry loop from a decision back to an earlier step) | Durable engine records nondeterministic outcomes in append-only event log, supporting deterministic replay and optional runtime contract enforcement at boundaries |

Subset relation (verbatim logic): "The verified core is a subset of what the runtime can execute: every verified-core automation is also runnable under the durable engine, but only acyclic, sequential diagrams are eligible for verified-core admission."
Labeling convention: "Examples in this paper are labeled accordingly" so readers can tell at a glance which mode they illustrate; "Full semantics for both modes are given in Appendix D."

## 1.2 Related Work — 1.2.1 Prior Art
**Covers:** Sections 1.2–1.2.1, prior-art survey only

Framing: "GraphFlow builds on substantial prior work in workflow orchestration, durable execution, formal methods, and process modeling."

| Lineage | System / reference | What source says it provides (and lacks) |
|---|---|---|
| Durable execution engines | Temporal [14] | Workflows as code against append-only event log; survives restarts, retries, long waits via deterministic replay from log; yields reproducibility and operational robustness but "does not by itself establish semantic correctness for a given domain" |
| Workflow reference models and patterns | WfMC reference model [15]; workflow patterns catalog [16] | Control-flow vocabulary (sequence, parallel split, deferred choice, exception handling); useful taxonomy for what a runtime must support |
| Cloud state machines and DAG schedulers | AWS Step Functions [17]; Apache Airflow [18] | Managed state-machine service with retries, timeouts, error handling (Step Functions); DAG pattern for scheduled data pipelines with testing/monitoring ecosystems (Airflow); both target operational execution rather than formal verification |
| BPMN and enterprise process modeling | BPMN 2.0 [19]; Camunda [20] | Standardized graphical notation readable by domain experts and engineers; widely used in regulated industries; emphasizes governance and auditability but "does not produce machine-checkable correctness proofs" |
| Contracts and proof-carrying code | Hoare logic [21]; proof-carrying code [22] | Preconditions, postconditions, composition reasoning for proving correctness (Hoare); machine-checkable proofs attached to compiled artifacts so consumer verifies without trusting producer (PCC); GraphFlow applies same pattern — "each one carries proof obligations that must be discharged before admission to a shared library" |
| Agentic AI reliability | Compounding error rate of multi-step agent workflows [23]; automation bias / over-trust [11], [12] | Documents compounding errors and erosion of human-in-the-loop safeguards when reviewers disengage |

**Covers:** Abstract through §1.2.1 Prior Art (title/authors/date, compounding model, mission-critical motivation, non-determinism, planning gap, pillars/swimlanes, two execution modes, prior-art survey); later sections not in this chunk.
