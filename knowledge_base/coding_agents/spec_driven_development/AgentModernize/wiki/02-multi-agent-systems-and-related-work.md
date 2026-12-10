> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Greenfield Gap, Behavioral Equivalence, and the AgentModernize Framework
**In one sentence:** Prior systems target greenfield development rather than extracting and preserving undocumented legacy business logic, so AgentModernize uses four zero-shot LLM agents around a Behavioral Specification Graph (BSG) trust boundary with a Validator-to-Transformer feedback loop of up to three iterations to produce a modernized service plus a fidelity report.
## Key points
- Prior multi-agent approaches target greenfield development — building new code from scratch — not modernizing existing code with undocumented business rules, and none extract implicit logic from decades-old COBOL, represent it verifiably, or confirm preservation of undocumented behavior.
- The BSG is task-specific to modernization (not general code review or refactoring) but domain-general, capturing business rules, control/data flow, and constraints equally for telecom, banking, healthcare, or government systems, as the S8 result begins to show.
- Full formal verification is intractable for most real systems, so the Equivalence Validator combines differential testing and metamorphic testing ideas but generates test oracles from the BSG specification, not from legacy code directly, avoiding circularity of testing a translation against itself.
- The framework takes a Legacy Artifact Bundle of source code, configuration files, database schemas, and optional documentation and produces a modernized service implementation plus a report on behavioral preservation, via four agents in sequence sharing pipeline state.
- When the Equivalence Validator (Agent 4) detects divergences, it feeds specific failure information back to the Modernization Transformer (Agent 3) for targeted correction, for up to three iterations (default maximum 3).
- All four agents use zero-shot prompting with off-the-shelf models via public APIs — no fine-tuning, no RAG, no few-shot in-context examples — using a fixed instruction template plus current pipeline state, with Section IV-B scenarios used only during development to iterate on prompt templates.
- Agent 1 extracts explicit and implicit rules tagged with category and high/medium/low confidence into a JSON Business Rule Inventory; Agent 2 converts it into the BSG directed acyclic graph G = (V, E, Pre, Post, Inv) with four edge labels and per-node inputs/outputs/rules/error-behavior annotations.
- Agent 3 maps each BSG operation node to a function/endpoint under four transformation principles, and Agent 4 checks it with three validation types (contract verification, boundary testing, differential trace analysis) into a Behavioral Equivalence Report with PASS/FAIL/PARTIAL per node, overall rate, failed cases with root-cause analysis, and remediation recommendations.
---
## Greenfield systems vs modernization
**Covers:** Related-work closing claim on greenfield development; BSG scope (task-specific, domain-general)

All of these target _greenfield_ development. Per the chunk:

> "Building new code from scratch is a different problem than modernizing existing code with undocumented business rules; none extract implicit logic from decades-old COBOL, represent it in a verifiable form, or confirm that generated code preserves undocumented behavior."

BSG scope claim:

- Task-specific to modernization (not applicable to code review or refactoring in general).
- Not tied to any application domain: it captures business rules, control/data flow, and constraints in a form that applies equally to telecom, banking, healthcare, or government legacy systems, as the S8 result begins to show.

## Behavioral equivalence grounding
**Covers:** Section II.D Behavioral Equivalence — formal grounding and lighter alternatives

Formal program equivalence — bisimulation, trace equivalence, observational equivalence — provides the theoretical grounding for the verification approach [17].

Full formal verification is intractable for most real-world systems. Practitioners rely on lighter alternatives:

| Approach | What it does |
|---|---|
| Differential testing [18] | Compares outputs across system versions |
| Metamorphic testing [19] | Checks whether known input transformations produce expected output transformations |

AgentModernize position, verbatim in substance:

> "Our Equivalence Validator combines both ideas but generates test oracles from the BSG specification, not from the legacy code directly. This avoids the circularity of testing a translation against itself. We do not claim formal guarantees; Section V shows the approach catches a class of behavioral regressions that single-pass methods miss."

## Framework overview
**Covers:** Section III.A Overview — inputs, outputs, four agents, feedback loop, LLM interaction model

The framework takes a bundle of legacy artifacts (source code, configuration files, database schemas, and any available documentation) and produces a modernized service implementation with a report on how faithfully the original behavior was preserved.

Four agents handle this in sequence, each reading from and writing to a shared pipeline state. Fig. 1 shows the architecture.

![AgentModernize Pipeline Architecture](images/source-p3-1.png)

> Fig. 1. AgentModernize Pipeline Architecture. Solid arrows show the forward pipeline; the dashed red arrow shows the feedback loop from the Validator to the Transformer. The BSG (dotted box) acts as a trust boundary between extraction and generation.

Additional detail from the figure OCR in the chunk: `trust boundary`.

Feedback loop:

> "The pipeline is not purely feed-forward: when the Equivalence Validator (Agent 4) detects behavioral divergences, it feeds specific failure information back to the Modernization Transformer (Agent 3) for targeted correction. This loop runs up to three iterations."

LLM interaction model:

- All four agents use zero-shot prompting with off-the-shelf models via their public APIs.
- No fine-tuning, no RAG, no few-shot in-context examples.
- Each agent's prompt is a fixed instruction template plus the current pipeline state.
- The scenarios in Section IV-B were used during development to iterate on prompt templates, but no model weights are updated and no scenario-specific examples are embedded in prompts at inference time.

## Legacy Artifact Bundle
**Covers:** Section III.B — input definition L = {S, C, D, N}

The input is a _Legacy Artifact Bundle_ _L_ = _{S, C, D, N}_ where:

| Symbol | Content | Examples from chunk |
|---|---|---|
| _S_ | Source code files | COBOL programs, PL/SQL procedures, shell scripts |
| _C_ | Configuration files | JCL, parameter files, cron schedules |
| _D_ | Database schemas | DDL statements, copybook layouts, data dictionaries |
| _N_ | Natural language documentation (optional) | Runbooks, comments, requirement documents |

## Agent 1: Legacy Analyzer
**Covers:** Section III.C — explicit/implicit extraction, three sub-phases, BRI output

The Legacy Analyzer extracts both:

- Explicit business rules (stated directly in conditionals, guards, or comments).
- Implicit rules (inferable from code patterns, default values, exception handlers, or cross-module dependencies).

Each extracted rule is tagged with its category (explicit or implicit) and a confidence score in the Business Rule Inventory.

Three sub-phases:

**Phase 1a — Structural Parsing:** identifies program entry points, module boundaries, data flows, and external dependencies. For procedural legacy code, this involves identifying PERFORM/CALL hierarchies, file I/O operations, and database interactions.

**Phase 1b — Business Rule Extraction:** identifies conditional logic, validation rules, computation formulas, state transitions, and exception handling patterns. Each extracted rule is annotated with: a natural language description, the source location (file, line range), input variables and output effects, and a confidence score (high/medium/low) based on extraction clarity.

**Phase 1c — Constraint Discovery:** identifies implicit constraints including data type restrictions, value ranges, referential integrity rules, temporal ordering requirements, and business-specific invariants (e.g., "order total must equal sum of line items").

**Output:** A _Business Rule Inventory (BRI)_, a JSON document containing all extracted rules, constraints, and metadata.

## Agent 2: Specification Generator and the BSG
**Covers:** Section III.D — BSG Definition 1, edge taxonomy, S1 concrete example (Listing 1)

The Specification Generator transforms the Business Rule Inventory into a _Behavioral Specification Graph (BSG)_, the core intermediate representation of AgentModernize.

**Definition 1 (Behavioral Specification Graph).** A BSG is a directed acyclic graph _G_ = (_V, E, Pre, Post, Inv_) where:

- _V_ is a set of _operation nodes_, each representing a discrete business operation (e.g., "validate order", "calculate tax").
- _E_ _⊆_ _V_ _×_ _V_ _×_ _L_ is a set of _labeled edges_ representing control flow, where _L_ = _{sequence, conditional, parallel, error}_ is the label set. Data dependencies live at the node level through the _inputs_(_v_) and _outputs_(_v_) annotations; a data dependency from _u_ to _v_ is implicit when _outputs_(_u_) _∩_ _inputs_(_v_) = _∅_. Keeping control flow on edges and data flow on nodes lets downstream agents and human reviewers inspect each independently.
- _Pre_ : _V_ _→P_ maps each node to a set of _preconditions_, logical predicates that must hold before the operation executes.
- _Post_ : _V_ _→P_ maps each node to a set of _postconditions_, predicates that must hold after it completes.
- _Inv_ : _G →P_ is a set of _global invariants_ that must hold throughout the workflow.

Each operation node _v_ _∈_ _V_ is further annotated with: _inputs_(_v_) (required input data fields with types), _outputs_(_v_) (produced output data fields with types), _rules_(_v_) (set of business rule IDs from the BRI), and _error behavior_(_v_) (expected behavior under error conditions).

Edge label taxonomy — the four edge labels map to distinct code-generation patterns:

| Label | Meaning / generation pattern |
|---|---|
| sequence | Unconditional next-step ordering (_v_ always executes after _u_, generated as a straight-line call) |
| conditional | Guarded transition where the guard is stored as a _Pre_(_v_) clause (typically paired with a sibling conditional or error edge) |
| parallel | _u_ and _v_ have no data dependency and can run concurrently (generated as an async/gather block) |
| error | Exception-triggered transition matched against _error behavior_(_u_) (generated as an except/catch handler) |

Every edge carries exactly one label; patterns outside this set (e.g., cooperative coroutines) are out of scope for the current BSG.

Concrete example (S1, Order Validation) — BSG node extracted from S1's COBOL order validation program:

```json
{
  "operation": "ValidateDisconnectOrder",
  "source_rule": "BR-004",
  "source_location": "ORDER_VALIDATION.cob:118-142",
  "preconditions": [
    "account_status in ['ACTIVE', 'SUSPENDED']",
    "order_type == 'DISCONNECT'"
  ],
  "postconditions": [
    "suspended accounts proceed for disconnect orders",
    "non-disconnect orders rejected for suspended"
  ],
  "invariants": ["order_total == sum(line_items)"],
  "confidence": "high"
}
```

> Listing 1. BSG Node — S1 Disconnect Order Validation

Per the chunk, this node captures an implicit rule (suspended accounts are normally blocked, but disconnect orders are exempted) that would be lost in a direct syntax translation. The BSG makes it explicit before code generation begins.

## Agent 3: Modernization Transformer
**Covers:** Section III.E — four transformation principles and Modernized Service Package output

The Modernization Transformer generates a modern service-oriented implementation from the BSG under four transformation principles:

| Principle | Rule |
|---|---|
| Principle 1 — Operation-to-Endpoint Mapping | Each BSG operation node maps to a discrete function or API endpoint in the modernized system |
| Principle 2 — Contract Preservation | Pre/postconditions from the BSG are translated into input validation, output assertions, and error handling in the generated code |
| Principle 3 — Data Model Derivation | Input/output annotations from BSG nodes are aggregated to derive modern data models (e.g., Pydantic models, dataclasses) with type constraints |
| Principle 4 — Flow Preservation | BSG edge labels (sequence, conditional, parallel, error) determine the orchestration pattern in the modernized implementation |

**Output:** A _Modernized Service Package_ with API endpoint implementations (Python/FastAPI), data models with validation rules, orchestration logic preserving the BSG control flow, error handling matching the BSG error behaviors, and documentation mapping each endpoint to its source BSG node.

## Agent 4: Equivalence Validator
**Covers:** Section III.F — three validation types, BER output, feedback loop (default 3)

The Equivalence Validator verifies that the modernized implementation matches the behavioral contract specified by the BSG, using three validation types:

| Type | What it generates / checks |
|---|---|
| Type 1 — Contract Verification | For each BSG node, generates test cases exercising the corresponding modernized endpoint, verifying preconditions are enforced, postconditions hold, and invariants are maintained across multi-step workflows |
| Type 2 — Boundary Testing | Generates boundary test cases based on BSG constraints (e.g., minimum/maximum values, empty inputs, null handling, type boundaries) |
| Type 3 — Differential Trace Analysis | Constructs end-to-end workflow traces from the BSG and executes them against the modernized implementation, comparing actual outputs against expected BSG-specified outputs |

**Output:** A _Behavioral Equivalence Report (BER)_ containing: per-node equivalence status (PASS/FAIL/PARTIAL), overall behavioral equivalence rate, failed test cases with root cause analysis, and recommendations for remediation.

**Feedback Loop:** When the BER identifies behavioral divergences, the pipeline re-invokes the Modernization Transformer with targeted correction instructions, including the failing test cases and expected behaviors. This feedback loop runs for a configurable maximum number of iterations (default: 3).

## Orchestration and state management
**Covers:** Section III.G — LangGraph execution engine and shared state object (Listing 2)

The four agents are orchestrated by a directed-graph execution engine (LangGraph). A shared state object accumulates artifacts across phases:

```json
State = {
  legacy_bundle: LegacyArtifactBundle,
  business_rules: BusinessRuleInventory,
  bsg: BehavioralSpecificationGraph,
  modern_code: ModernizedServicePackage,
  equiv_report: BehavioralEquivalenceReport,
  iteration: int,
  status: "RUNNING | COMPLETED | FAILED"
}
```

> Listing 2. Pipeline State Object

Each agent reads from and writes to this state, giving full traceability from legacy artifacts to modernized output.

## Evaluation design opening
**Covers:** Section IV.A start — research questions RQ1 and RQ2 as given in chunk

> "We evaluate AgentModernize with respect to the following research questions:"

- **RQ1 (Behavioral Equivalence):** To what extent does AgentModernize preserve the behavioral semantics of legacy systems in modernized implementations?
- **RQ2 (Business Rule Preservation):** How effectively does the framework extract and preserve individual business rules through the modernization pipeline?

Note: the chunk ends mid-list after RQ2; no further research questions, benchmark details, metrics, or results are in this chunk.
