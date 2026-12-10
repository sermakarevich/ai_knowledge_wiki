# All of these target _greenfield_ development.

All of these target _greenfield_ development. Building new
code from scratch is a different problem than modernizing
existing code with undocumented business rules; none extract
implicit logic from decades-old COBOL, represent it in a
verifiable form, or confirm that generated code preserves undocumented behavior. AgentModernize’s BSG is task-specific
to modernization (not applicable to code review or refactoring
in general), but it is not tied to any application domain: it
captures business rules, control/data flow, and constraints in a
form that applies equally to telecom, banking, healthcare, or
government legacy systems, as our S8 result begins to show.

_D._ _Behavioral_ _Equivalence_

Formal program equivalence (bisimulation, trace equivalence, observational equivalence) provides the theoretical
grounding for our verification approach [17]. Full formal
verification is intractable for most real-world systems. Practitioners rely on lighter alternatives: differential testing [18]
compares outputs across system versions; metamorphic testing [19] checks whether known input transformations produce
expected output transformations.

Our Equivalence Validator combines both ideas but generates test oracles from the BSG specification, not from the
legacy code directly. This avoids the circularity of testing a
translation against itself. We do not claim formal guarantees;
Section V shows the approach catches a class of behavioral
regressions that single-pass methods miss.

III. THE AGENTMODERNIZE FRAMEWORK

_A._ _Overview_

The framework takes a bundle of legacy artifacts (source
code, configuration files, database schemas, and any available
documentation) and produces a modernized service implementation with a report on how faithfully the original behavior was
preserved. Four agents handle this in sequence, each reading
from and writing to a shared pipeline state. Fig. 1 shows the
architecture.

The pipeline is not purely feed-forward: when the Equivalence Validator (Agent 4) detects behavioral divergences, it
feeds specific failure information back to the Modernization
Transformer (Agent 3) for targeted correction. This loop runs
up to three iterations.

**LLM** **Interaction** **Model.** All four agents use zero-shot
prompting with off-the-shelf models via their public APIs. We
do not fine-tune, do not use RAG, and do not include few-shot
in-context examples. Each agent’s prompt is a fixed instruction
template plus the current pipeline state. The scenarios in
Section IV-B were used during development to iterate on
prompt templates, but no model weights are updated and
no scenario-specific examples are embedded in prompts at
inference time.

_B._ _Legacy_ _Artifact_ _Bundle_

The input to the framework is a _Legacy_ _Artifact_ _Bundle_
_L_ = _{S, C, D, N_ _}_ where:

![](../images/source-p3-1.png)

trust boundary

Fig. 1. AgentModernize Pipeline Architecture. Solid arrows show the forward
pipeline; the dashed red arrow shows the feedback loop from the Validator
to the Transformer. The BSG (dotted box) acts as a trust boundary between
extraction and generation.

_•_ _S_ = Source code files (e.g., COBOL programs, PL/SQL
procedures, shell scripts)

_•_ _C_ = Configuration files (e.g., JCL, parameter files, cron
schedules)

_•_ _D_ = Database schemas (e.g., DDL statements, copybook
layouts, data dictionaries)

_•_ _N_ = Natural language documentation (optional; e.g.,
runbooks, comments, requirement documents)

_C._ _Agent_ _1:_ _Legacy_ _Analyzer_

The Legacy Analyzer extracts both explicit business rules
(stated directly in conditionals, guards, or comments) and implicit rules (inferable from code patterns, default values, exception handlers, or cross-module dependencies). Each extracted
rule is tagged with its category (explicit or implicit)
and a confidence score in the Business Rule Inventory. The
agent operates in three sub-phases:

**Phase** **1a** **—** **Structural** **Parsing:** The agent identifies
program entry points, module boundaries, data flows, and external dependencies. For procedural legacy code, this involves
identifying PERFORM/CALL hierarchies, file I/O operations,
and database interactions.

**Phase** **1b** **—** **Business** **Rule** **Extraction:** The agent identifies conditional logic, validation rules, computation formulas,
state transitions, and exception handling patterns. Each extracted rule is annotated with: a natural language description,
the source location (file, line range), input variables and output

effects, and a confidence score (high/medium/low) based on
extraction clarity.

**Phase** **1c** **—** **Constraint** **Discovery:** The agent identifies
implicit constraints including data type restrictions, value
ranges, referential integrity rules, temporal ordering requirements, and business-specific invariants (e.g., “order total must
equal sum of line items”).

**Output:** A _Business_ _Rule_ _Inventory_ _(BRI)_, a JSON document containing all extracted rules, constraints, and metadata.

_D._ _Agent_ _2:_ _Specification_ _Generator_

The Specification Generator transforms the Business Rule
Inventory into a _Behavioral_ _Specification_ _Graph_ _(BSG)_, the
core intermediate representation of AgentModernize.

**Definition** **1** **(Behavioral** **Specification** **Graph).** A BSG is
a directed acyclic graph _G_ = ( _V, E, Pre, Post, Inv_ ) where:

_•_ _V_ is a set of _operation nodes_, each representing a discrete
business operation (e.g., “validate order”, “calculate tax”).

_•_ _E_ _⊆_ _V_ _×_ _V_ _×_ _L_ is a set of _labeled_
_edges_ representing control flow, where _L_ =
_{sequence, conditional, parallel, error}_ is the label
set. Data dependencies live at the node level through
the _inputs_ ( _v_ ) and _outputs_ ( _v_ ) annotations below;
a data dependency from _u_ to _v_ is implicit when
_outputs_ ( _u_ ) _∩_ _inputs_ ( _v_ ) = _∅_ . Keeping control flow on
edges and data flow on nodes lets downstream agents
and human reviewers inspect each independently.

_•_ _Pre_ : _V_ _→P_ maps each node to a set of _preconditions_,
logical predicates that must hold before the operation
executes.

_•_ _Post_ : _V_ _→P_ maps each node to a set of _postconditions_,
predicates that must hold after it completes.

_•_ _Inv_ : _G →P_ is a set of _global_ _invariants_ that must hold
throughout the workflow.

Each operation node _v_ _∈_ _V_ is further annotated with:
_inputs_ ( _v_ ) (required input data fields with types), _outputs_ ( _v_ )
(produced output data fields with types), _rules_ ( _v_ ) (set of
business rule IDs from the BRI), and _error_ _behavior_ ( _v_ )
(expected behavior under error conditions).

**Edge** **Label** **Taxonomy.** The four edge labels map to
distinct code-generation patterns: sequence is unconditional
next-step ordering ( _v_ always executes after _u_, generated as
a straight-line call); conditional is a guarded transition where the guard is stored as a _Pre_ ( _v_ ) clause (typically paired with a sibling conditional or error edge);
parallel means _u_ and _v_ have no data dependency and
can run concurrently (generated as an async/gather block);
error is an exception-triggered transition matched against
_error_ _behavior_ ( _u_ ) (generated as an except/catch handler).
Every edge carries exactly one label; patterns outside this set
(e.g., cooperative coroutines) are out of scope for the current
BSG.

**Concrete Example (S1, Order Validation).** The BSG node
below, extracted from S1’s COBOL order validation program,
illustrates the representation:

{

"operation": "ValidateDisconnectOrder",
"source_rule": "BR-004",
"source_location": "ORDER_VALIDATION.cob:118-142",
"preconditions": [

"account_status in [’ACTIVE’, ’SUSPENDED’]",
"order_type == ’DISCONNECT’"
],
"postconditions": [

"suspended accounts proceed for disconnect

orders",
"non-disconnect orders rejected for suspended"
],
"invariants": ["order_total == sum(line_items)"],
"confidence": "high"
}

Listing 1. BSG Node     - S1 Disconnect Order Validation

This node captures an implicit rule (suspended accounts are
normally blocked, but disconnect orders are exempted) that
would be lost in a direct syntax translation. The BSG makes
it explicit before code generation begins.

_E._ _Agent_ _3:_ _Modernization_ _Transformer_

The Modernization Transformer generates a modern
service-oriented implementation from the BSG. It operates
under four transformation principles:

**Principle** **1** **—** **Operation-to-Endpoint** **Mapping:** Each
BSG operation node maps to a discrete function or API
endpoint in the modernized system.

**Principle** **2** **—** **Contract** **Preservation:** Pre/postconditions
from the BSG are translated into input validation, output
assertions, and error handling in the generated code.

**Principle** **3** **—** **Data** **Model** **Derivation:** Input/output annotations from BSG nodes are aggregated to derive modern
data models (e.g., Pydantic models, dataclasses) with type
constraints.

**Principle** **4** **—** **Flow** **Preservation:** BSG edge labels (sequence, conditional, parallel, error) determine the orchestration
pattern in the modernized implementation.

**Output:** A _Modernized Service_ _Package_ with API endpoint
implementations (Python/FastAPI), data models with validation rules, orchestration logic preserving the BSG control
flow, error handling matching the BSG error behaviors, and
documentation mapping each endpoint to its source BSG node.

_F._ _Agent_ _4:_ _Equivalence_ _Validator_

The Equivalence Validator verifies that the modernized
implementation matches the behavioral contract specified by
the BSG, using three validation types:

**Type** **1** **—** **Contract** **Verification:** For each BSG node,
the agent generates test cases that exercise the corresponding modernized endpoint, verifying that preconditions are
enforced, postconditions hold, and invariants are maintained
across multi-step workflows.

**Type** **2** **—** **Boundary** **Testing:** The agent generates boundary test cases based on BSG constraints (e.g., minimum/maximum values, empty inputs, null handling, type boundaries).

**Type** **3** **—** **Differential** **Trace** **Analysis:** The agent constructs end-to-end workflow traces from the BSG and executes

them against the modernized implementation, comparing actual outputs against expected BSG-specified outputs.

**Output:** A _Behavioral_ _Equivalence_ _Report_ _(BER)_ containing: per-node equivalence status (PASS/FAIL/PARTIAL),
overall behavioral equivalence rate, failed test cases with root
cause analysis, and recommendations for remediation.

**Feedback Loop:** When the BER identifies behavioral divergences, the pipeline re-invokes the Modernization Transformer
with targeted correction instructions, including the failing test
cases and expected behaviors. This feedback loop runs for a
configurable maximum number of iterations (default: 3).

_G._ _Orchestration_ _and_ _State_ _Management_

The four agents are orchestrated by a directed-graph execution engine (LangGraph). A shared state object accumulates
artifacts across phases:

State = {

legacy_bundle: LegacyArtifactBundle,
business_rules: BusinessRuleInventory,
bsg: BehavioralSpecificationGraph,
modern_code: ModernizedServicePackage,
equiv_report: BehavioralEquivalenceReport,
iteration: int,
status: RUNNING | COMPLETED | FAILED
}

Listing 2. Pipeline State Object

Each agent reads from and writes to this state, giving full
traceability from legacy artifacts to modernized output.

IV. EVALUATION DESIGN

_A._ _Research_ _Questions_

We evaluate AgentModernize with respect to the following
research questions:

_•_ **RQ1** **(Behavioral** **Equivalence):** To what extent does
AgentModernize preserve the behavioral semantics of
legacy systems in modernized implementations?

_•_ **RQ2** **(Business** **Rule** **Preservation):** How effectively
does the framework extract and preserve individual business rules through the modernization pipeline?
