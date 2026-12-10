[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Positioning and Scope: What GraphFlow Does Not Claim
**In one sentence:** GraphFlow claims no novelty in durable execution, retries, timers, human-in-the-loop steps, or visual workflow modeling, and instead contributes diagrams-as-executable-specifications that generate reviewable artifacts plus machine-checkable proof obligations so workflows are simultaneously operational and verifiable.
## Key points
- GraphFlow explicitly disclaims novelty in durable execution, retries, timers, human-in-the-loop steps, and visual workflow modeling.
- The claimed contribution is treating diagrams as executable specifications that generate both reviewable artifacts and machine-checkable proof obligations.
- Correctness is split into two modes: compile-time verification for reusable automations and runtime enforcement through durable execution with deterministic replay.
- A restricted subset of diagrams compiles into proof-carrying workflow automations with explicit requires/ensures, generated code and tests, and proof obligations that must be satisfied before admission to the automation library [22].
- Composition is treated as a compile-time correctness problem where postconditions must imply downstream preconditions, preserving assumptions across reuse instead of informal handoffs.
- Swimlanes are verification-relevant metadata marking which nodes are eligible for compile-time reasoning versus external/human assumptions subject to runtime enforcement and audit, formally a labeling function λ : V → L from diagram nodes to lanes (see Appendix D.3).
- Deterministic replay/durability and formal verification are complementary: determinism supports debugging and auditability/reproducibility, while verification provides semantic guarantees relative to contracts, semantics, and proof obligations.
---
## What is not claimed
**Covers:** Section 1.2.2, opening statement

Verbatim scope delimiter from the chunk:

> "We do not claim novelty in durable execution, retries, timers, human-in-the-loop steps, or visual workflow modeling."

The contribution is instead framed as:

> "GraphFlow's contribution is treating diagrams as executable specifications that generate both reviewable artifacts and machine-checkable proof obligations, making workflows simultaneously operational and verifiable."

## Concrete contributions
**Covers:** Section 1.2.2, "Concretely, GraphFlow contributes" list

- **Diagram-as-specification:** a single source of truth for workflow structure, execution semantics, and monitoring, reducing diagram-code drift.
- **Two modes of correctness guarantees:** compile-time verification for reusable automations, and runtime enforcement through durable execution with deterministic replay.
- **Generated artifacts:** reviewable, versioned code and tests suitable for standard engineering workflows, enabling code review and integration with existing development practices.
- **Proof artifacts:** machine-checkable proof obligations for each automation, validated by a proof assistant, ensuring correctness claims are backed by formal verification.
- **Contract-first composition:** requires/ensures and composition checking as first-class workflow constructs, enabling safe reuse and composition of verified automations.
- **Agentic workflow grounding:** workflows are first-class executable artifacts that agents select and execute, reducing prompt-level variability by moving process structure into diagrams, contracts, and durable semantics.

## Three shifts in the comparison axis
**Covers:** Section 1.2.2, "GraphFlow differs from existing workflow systems..."

GraphFlow differs from existing workflow systems primarily in what is treated as authoritative, what is verified, and how boundary assumptions are modeled:

- **Proof-carrying workflow automations [22]:** a restricted subset of diagrams compiles into reusable workflow automations with explicit requires/ensures, generated code and tests, and machine-checkable proof obligations that must be satisfied before admission to the automation library.
- **Contract-checked composition:** composition is treated as a compile-time correctness problem, where postconditions must imply downstream preconditions, enabling reuse with preserved assumptions rather than informal handoffs.
- **Explicit boundary modeling:** swimlanes act as verification-relevant metadata, marking which nodes are eligible for compile-time reasoning and which interactions are external or human assumptions subject to runtime enforcement and audit. Formally, swimlanes are represented by a labeling function λ : V → L from diagram nodes to lanes (see Appendix D.3).

## Comparison table
**Covers:** Section 1.2.2, "Comparison Table"

| System | Execution | Verification |
|---|---|---|
| Temporal [14] | Durable replay | Reproducibility + durability |
| AWS Step Functions [17] | Managed state machine | Operational guarantees |
| Apache Airflow [18] | Scheduled DAG runs | Testing/monitoring culture |
| BPMN engines [19], [20] | Token-flow/state | Governance + auditability |
| GraphFlow (this paper) | Verified generation + durable runtime | Formal specifications + formal verification |

## Determinism vs. verification
**Covers:** Section 1.2.2, closing paragraph

- Deterministic replay and durability provide reproducibility and strong operational behavior.
- Formal verification provides semantic guarantees relative to a specification (contracts, semantics, and proof obligations).
- GraphFlow treats these as complementary: determinism supports debugging and auditability, while verification supports correctness claims.
