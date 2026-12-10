# AgentModernize: Preserving Business Logic in Legacy Modernization with Multi-Agent LLMs and Behavioral Specification Graphs
Source: https://arxiv.org/abs/2605.17535
Kind: pdf
Fetched: 2026-12-10T17:48:11.625353+00:00
Tool: pdfparse

# AgentModernize: Preserving Business Logic in Legacy Modernization with Multi-Agent LLMs and Behavioral Specification Graphs



Sheikh Nazib Ahmed
University of Texas at Arlington

Arlington, TX, USA
sxa5256@mavs.uta.edu


_**Abstract**_ **—Legacy** **modernization** **breaks** **business** **logic** **more**
**often** **than** **most** **teams** **expect.** **Most** **tools** **and** **LLM-based**
**approaches** **treat** **modernization** **as** **syntax** **translation:** **convert**
**COBOL** **to** **Java,** **swap** **PL/SQL** **for** **Python,** **ship** **it.** **Implicit**
**rules, edge-case handling, and cross-module constraints that keep**
**production** **systems** **running** **are** **lost,** **and** **nobody** **notices** **until**
**something** **fails** **in** **production.**

**We** **present** _**AgentModernize**_ **,** **a** **multi-agent** **framework** **that**
**treats** **modernization** **as** **a** **behavioral** **preservation** **problem.** **Four**
**agents** **handle** **extraction,** **specification,** **code** **generation,** **and** **val-**
**idation.** **The** **key** **intermediate** **artifact,** **a** _**Behavioral**_ _**Specification**_
_**Graph**_ _**(BSG)**_ **,** **forces** **extracted** **business** **logic** **to** **be** **explicit** **and**
**inspectable** **before** **any** **code** **is** **generated.**

**We evaluated on LegacyModernize-8, eight synthetic scenarios**
**spanning** **telecom** **and** **banking,** **under** **a** **fair** **protocol** **where** **each**
**method’s** **tests** **are** **generated** **from** **its** **own** **API** **surface** **(3** **trials,**
**temperature 0.0). With GPT-4o-mini, AgentModernize with feed-**
**back achieves 23.0% mean BER (non-zero on 5/8 scenarios, up to**
**53.3%),** **while** **AgentModernize** **without** **feedback** **reaches** **23.8%.**
**SP-LLM** **scores** **12.4%** **(non-zero** **on** **2/8)** **and** **CoT-LLM** **4.5%**
**(2/8).** **No** **single** **method** **dominates** **all** **scenarios.** **The** **feedback**
**loop** **is** **decisive** **for** **scenarios** **requiring** **iterative** **correction** **(S4,**
**S6,** **S7)** **but** **can** **regress** **code** **in** **others** **(S2,** **S8).** **The** **BSG**
**captures** **92.3%** **of** **gold-standard** **rules** **with** **90.2%** **precision;** **the**
**bottleneck is code generation, not extraction. A cross-model study**
**(GPT-4o, GPT-5.3-codex) reveals the pipeline’s benefit is inversely**
**correlated with model capability: stronger models achieve higher**
**BER** **with** **single-prompt** **methods** **than** **with** **the** **pipeline.** **For**
**regulated** **industries,** **the** **pipeline’s** **traceable** **artifacts** **(business**
**rule** **inventory,** **BSG,** **equivalence** **reports)** **provide** **an** **audit** **trail**
**that** **no** **single-prompt** **approach** **can** **match.**

_**Index Terms**_ **—legacy modernization, multi-agent systems, large**
**language** **models,** **business** **logic** **preservation,** **behavioral** **equiva-**
**lence,** **software** **engineering**


I. INTRODUCTION


Telecommunications carriers, financial institutions, and
healthcare providers run their core operations on systems built
twenty or thirty years ago. COBOL batch jobs process billing.
PL/SQL procedures enforce contract logic. Shell scripts orchestrate provisioning workflows. These systems work, and
the business rules encoded in them have been refined through
years of production experience, bug fixes, and regulatory
adaptation [1]. They are also expensive to maintain, difficult



Marnim Galib
University of Texas at Arlington

Arlington, TX, USA
marnim.galib@uta.edu


to integrate with modern platforms, and increasingly fragile as
the engineers who wrote them retire [2].


Modernization is the standard response, but most modernization efforts destroy the thing they should preserve: behavioral semantics. Business rules in legacy systems are rarely
documented; they live in control flow patterns, conditional
branches, exception handlers, and configuration files [3]. A
line-by-line COBOL-to-Java translation can compile and run
yet silently break edge-case handling, alter validation logic,
or drop constraints that were never written down [4]. We saw
this firsthand in a telecom provisioning workflow where a
syntactically correct translation passed compilation but silently
dropped a suspended-account exemption that had been in
production for fifteen years. The system looked modern and
behaved differently.


Large Language Models can parse legacy code, reason about
intent, and generate modern equivalents [5], [6], but prompting
one to “convert this legacy code to a modern API” is brittle.
Context windows cannot hold an entire legacy codebase; a
single generation pass provides no way to verify behavior was
preserved; and a monolithic prompt conflates understanding,
specification, transformation, and validation, tasks that benefit
from separation [7].


Our approach, _AgentModernize_, decomposes legacy modernization into four agent-handled phases:


1) A **Legacy** **Analyzer** that extracts both explicit and
implicit business rules, along with control flows and
operational constraints, from legacy artifacts.
2) A **Specification** **Generator** that encodes the extracted
logic into _Behavioral_ _Specification_ _Graphs_ _(BSGs)_, a
structured intermediate representation with preconditions, postconditions, and invariants.
3) A **Modernization** **Transformer** that generates modern
service implementations from the BSG, preserving behavioral contracts.
4) An **Equivalence** **Validator** that checks the generated
code against the BSG through automated test generation
and differential trace analysis, feeding failures back for
iterative correction.

The BSG acts as a “glass box” between legacy understanding and modern generation: extracted business logic is
explicit and inspectable before any code is written. When the
Validator detects a behavioral divergence, it triggers a targeted
correction loop rather than a full re-generation. As our ablation
shows (Table VI), the multi-agent decomposition consistently
outperforms single-prompt baselines, and the feedback loop
adds value on scenarios with localized, correctable errors.

We evaluate on LegacyModernize-8, a benchmark of eight
synthetic scenarios covering telecom and banking modernization, measuring behavioral equivalence rate and business
rule preservation against single-prompt and chain-of-thought
LLM baselines. With GPT-4o-mini, AgentModernize achieves
23.0% mean BER with feedback and 23.8% without, compared
to 12.4% for SP-LLM and 4.5% for CoT-LLM. No method
dominates all scenarios; the feedback loop helps on some and
regresses others, a nuance prior single-pass evaluations would
miss.


_A._ _Contributions_


Our contributions are:


_•_ A **multi-agent framework** that decomposes legacy modernization into extraction, specification, transformation,
and validation, with a feedback loop for iterative correction.

_•_ **Behavioral Specification Graphs**, an intermediate representation that captures business rules, pre/post-conditions,
data constraints, and control flow dependencies in an
inspectable, verifiable form.

_•_ An **automated** **equivalence** **checking** **approach** based
on test oracle generation from BSG specifications, combined with differential trace analysis.

_•_ An **empirical evaluation** on an eight-scenario benchmark
(including a held-out banking scenario) with ablation
and model comparison, showing that the multi-agent
pipeline with feedback achieves the highest BER on
scenarios requiring iterative correction, while revealing
that feedback can regress code in other scenarios.


II. RELATED WORK


_A._ _Legacy_ _System_ _Modernization_


Early frameworks catalogued modernization strategies ranging from wrapping to full re-engineering [1] and formalized
the process as iterative abstraction, transformation, and refinement (the horseshoe model [3]). Model-driven approaches
like MoDisco [8] formalize legacy knowledge using KDM and
ADM standards, but constructing the models requires manual
effort that often rivals the cost of the modernization itself.

Industry tools (IBM Rational Asset Analyzer, Micro Focus
Enterprise Analyzer, COBOL-to-Java transpilers) handle syntactic translation competently [9], but “compile-and-run” is
not behavioral equivalence. None of these tools verify that the
translated system _behaves_ the same as the original, and none
publish behavioral equivalence metrics we could compare
against. As Section V shows, even LLM-based approaches fail
to preserve behavior without an explicit feedback mechanism.



**Design/Workflow** **Recovery** **and** **Code** **Summarization.**
Adjacent literatures on program comprehension have long
addressed pieces of the modernization problem under different
names. Zou and Hung [26] extract workflow structure from ecommerce applications; the recent survey by Zhang et al. [25]
covers automatic source code summarization techniques that
produce natural-language descriptions of code behavior. Our
Legacy Analyzer is closest in spirit to workflow recovery, and
the BSG plays a role analogous to a structured code-level
summary. What separates AgentModernize from this line of
work is the closed loop with a code-generation and verification
stage: recovery/summarization systems traditionally stop at the
human-readable artifact, whereas the BSG must be executableenough for downstream synthesis and differential testing.

**Comparison** **to** **Established** **IRs.** The Knowledge Discovery Metamodel (KDM) [22] and Architecture-Driven Modernization (ADM) standards from OMG provide formal representations of legacy system semantics. Behavioral interface
specification languages such as JML [20] and Eiffel [21]
encode pre/post/invariants per method. BSG draws from both
but differs in three respects: it is designed for LLM-mediated
extraction with per-rule confidence scoring and source traceability; it distinguishes explicit from implicit rules (a categorization absent from KDM/JML); and it serves as an
inspectable trust boundary between LLM extraction and LLM
generation, which had no analog in pre-LLM workflows. BSG
adapts the graph-IR-with-contracts paradigm to LLM-driven
modernization rather than introducing a new representation.


_B._ _LLMs_ _for_ _Software_ _Engineering_


LLMs have shown strong results in code generation [5], bug
detection [10], code review [11], and program repair [12]. The
work most relevant to ours is Pan et al. [13], who found that
GPT-4 produces syntactically correct cross-language translations but introduces semantic bugs in complex control flows.
This is consistent with our own experiments (Section V):
single-prompt baselines compiled and ran but achieved low
BER (12.4% SP-LLM, 4.5% CoT-LLM mean) compared to
the multi-agent pipeline.

The common thread in all of these studies is that they treat
modernization as a single-pass task. One model, one prompt,
one output. No intermediate representation, no verification,
no feedback. For a self-contained utility function, that might
work. For a 280-line COBOL provisioning workflow with
thirteen interacting business rules and implicit logic buried in
exception handlers, it does not. Our results in Table III confirm
this empirically.


_C._ _Multi-Agent_ _LLM_ _Systems_


MetaGPT [14] partitions software development across architect, engineer, and tester agents. ChatDev [15] models
an entire software company through multi-agent dialogue.
AgentCoder [16] pairs a code generator with an adversarial test
generator. Self-Refine [23] and Reflexion [24] show that LLM
agents can improve their own outputs through self-generated
feedback, a principle our feedback loop shares.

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

_•_ **RQ3** **(Effort** **Reduction):** How does the manual effort required for AgentModernize-assisted modernization
compare to single-prompt LLM baselines?

_•_ **RQ4** **(Agent** **Contribution):** What is the individual
contribution of each agent to the overall modernization
quality?

_•_ **RQ5** **(BSG** **Quality):** How accurately does the Behavioral Specification Graph capture the gold-standard
business rules?

_•_ **RQ6 (Model Sensitivity):** How does modernization quality vary across LLM model sizes?


_B._ _Benchmark:_ _LegacyModernize-8_


**All** **eight** **scenarios** **in** **LegacyModernize-8** **are** **synthetic**,
hand-authored to reflect realistic legacy patterns (COBOL/PLSQL procedures with embedded business logic, multi-step
workflows, and implicit rules in exception handlers and default
values) rather than sampled from production codebases. Seven



scenarios are drawn from telecommunications and one from
banking (S8) to test generalization beyond telecom. Each scenario is a legacy artifact bundle plus a gold-standard behavioral
specification curated by a domain expert (AI-assisted drafting,
human-reviewed). Table I summarizes them.


TABLE I
LEGACYMODERNIZE-8 BENCHMARK SCENARIOS


**ID** **Scenario** **Domain** **Complexity** **Rules** **LOC**


S1 Order Validation Orders Medium 12 248
S2 Billing Disputes Billing High 12 195
S3 Service Activation Provisioning High 14 245
S4 Circuit Inventory Inventory High 13 280
S5 Fault Escalation Fault Mgmt High 13 230
S6 Contract Renewal Contracts High 12 210
S7 Account Migration Accounts Very High 15 280
S8 Bank Transactions Banking Very High 15 310


**Scenario** **Design.** Each scenario contains explicitly documented rules and at least three implicit rules inferable only
from code patterns. Complexity reflects the number of conditional branches, external dependencies, and state transitions.
Scenarios S1–S7 cover telecom-domain challenges: multi-step
validation (S1), tier-based conditional logic (S2), capacity
management with exemptions (S3), lifecycle management with
parent-child dependencies (S4), SLA tracking with tiered
escalation (S5), stacking discount calculations (S6), and multiphase migration with rollback semantics (S7). S8 is a COBOL
banking transaction processor with multi-type transactions,
tier-based withdrawal limits, overdraft protection, transfer fees,
fraud detection, and dormant account handling.

**Gold-Standard** **Construction.** For each scenario we produced three artifacts before any pipeline run: the legacy code,
a specification listing every business rule the scenario is
intended to encode, and a reference Python implementation
used later by the fair-evaluation test generator. The rule list
was drafted by the primary annotator with LLM assistance
(GPT-4o enumerated candidate rules from the legacy code),
then manually reviewed, edited, and filtered. Each retained rule
is labeled explicit or implicit. We treat rule authorship
as a single-annotator ground truth (Section VII). To avoid
inflating preservation scores, we excluded tautological rules:
generic input sanitization, rules trivially implied by the target
type system, and pure field-presence assertions unless presence
is itself a business decision. A rule was retained only if a naive
translation could plausibly get it wrong (thresholds, exemptions, state-dependent branches, ordering constraints, crossfield invariants, error-handling policies). Filtering removed 4–9
candidate rules per scenario, roughly one third of the LLMdrafted set.


_C._ _Metrics_


Both metrics are computed against a **gold-standard** **test**
**suite** withheld from the pipeline. _Test_ _cases_ _are_ _not_ _derived_
_from_ _the_ _BSG._ They are synthesized fresh at evaluation time
by GPT-4o-mini from two inputs: the gold-standard scenario

specification (human-authored, AI-assisted drafting, humanreviewed) and the method’s own modernized code. Each
method receives tests generated from its own API surface
(endpoint names, request schemas), ensuring fair comparison:
a method that names its endpoint /process instead of
/validate is not penalized for a naming choice. The same
gold-standard business rules are tested for every method; only
the HTTP-level test harness differs. Assertions are executed
deterministically by pytest, so BER depends on the testgeneration prompt but not on any pipeline artifact.

**M1 — Behavioral Equivalence Rate (BER):** The percentage of gold-standard test cases that pass against the generated
code: _BER_ = _|passing_ _tests|/|total_ _tests|_ .

**M2** **—** **Business** **Rule** **Preservation** **Score** **(BRPS):** The
percentage of gold-standard business rules correctly represented in the modernized output. A rule is preserved
if it appears in the BSG and the modernized code enforces it, as verified by targeted test cases: _BRPS_ =
_|preserved_ _rules|/|total_ _rules|_ .


_D._ _Baselines_


**B1** **—** **Single-Prompt** **LLM** **(SP-LLM):** A single GPT4o-mini prompt that receives the entire legacy artifact bundle
and instructions to produce a modernized implementation. No
intermediate representation, no verification.

**B2** **—** **Chain-of-Thought** **LLM** **(CoT-LLM):** A single
GPT-4o-mini prompt with chain-of-thought instructions: “First
analyze the business logic, then design the modern API, then
implement it.” Still a single model call, but with structured
reasoning.

**B3** **—** **AgentModernize** **(No** **Feedback):** The full AgentModernize pipeline with the feedback loop disabled, measuring the contribution of iterative refinement.


_E._ _Implementation_ _Details_


All agents use GPT-4o-mini (OpenAI) as the default LLM
backend, with GPT-4o used for the model comparison study
and GPT-5.3-codex for the frontier model study (Section V-G).
The pipeline is orchestrated using LangGraph (Python) for
stateful execution. Test cases are executed using pytest. Legacy
artifacts are written in COBOL/PL-SQL; modernized output
targets Python (FastAPI). Temperature is set to 0.2 for extraction/specification agents and 0.0 for code generation. The
feedback loop runs for a maximum of 3 iterations. The model
override is implemented at the pipeline level, allowing any
OpenAI-compatible model to be substituted without architectural changes.


V. RESULTS


_A._ _RQ1:_ _Behavioral_ _Equivalence_


Table III compares behavioral equivalence rates across all
scenarios and methods.

No single method dominates all scenarios. AgentModernize
with feedback (AM) achieves the highest BER on S4 (25.0%),
S6 (53.3%), and S7 (43.6%), where iterative correction fixes
localized errors. AM without feedback (AM-NoFB) leads on



TABLE II
REPRODUCIBILITY DETAILS


**Item** **Details**


Repository _[anonymized_ _for_ _double-blind_ _review]_
Python 3.11
Core libraries LangGraph, pytest, OpenAI SDK
Models GPT-4o-mini, GPT-4o, GPT-5.3-codex
Temperature 0.2 (extraction), 0.0 (generation/eval)
Trials 3 per scenario per method
Random seed N/A (temperature 0.0 for generation)
Run command python run_fair_eval_existing.py
--model all --trials 3
Output fair_eval_summary.json, per-scenario folders
Total API cost _<_ $15 for full evaluation suite


TABLE III
BEHAVIORAL EQUIVALENCE RATE (%) — FAIR EVALUATION
(GPT-4O-MINI). CELLS REPORT THE MEAN OF 3 TRIALS. NON-ZERO _σ_
VALUES: AM ON S2 (10.5), S6 (5.8), S7 (4.4); AM-NOFB ON S2 (10.5),

S5 (48.1), S8 (3.8); COT ON S2 (5.2), S6 (17.3); SP-LLM ON S8 (3.8).

ALL OTHER CELLS _σ_ = 0 _._ 0.


**Scenario** **SP-LLM** **CoT-LLM** **AM** **(No** **FB)** **AM**


S1 50.0 0.0 **58.3** 50.0
S2 0.0 6.1 **75.8** 12.1
S3 0.0 0.0 0.0 0.0
S4 0.0 0.0 0.0 **25.0**
S5 0.0 0.0 **27.8** 0.0
S6 0.0 30.0 0.0 **53.3**
S7 0.0 0.0 0.0 **43.6**
S8 **48.9** 0.0 28.9 0.0


**Avg** 12.4 4.5 **23.9** 23.0


S1 (58.3%), S2 (75.8%), S5 (27.8%), and S8 (28.9%). SPLLM achieves 48.9% on S8, the highest single-cell BER
for any baseline, demonstrating that a well-shaped single
prompt can sometimes outperform the full pipeline on specific
scenarios. CoT-LLM scores 30.0% on S6.

The feedback loop is not universally beneficial: on S2,
feedback degrades BER from 75.8% (no feedback) to 12.1%,
and on S8 from 28.9% to 0.0%. In these cases the Validator’s
corrections introduced regressions. On S4, S6, and S7 the
pattern reverses: feedback raises BER from 0.0% to 25.0%,
53.3%, and 43.6% respectively. Section VI-B analyzes when
feedback helps versus hurts. S3 remains at 0.0% across all
methods, indicating a structural complexity that no configuration handles.


_B._ _RQ2:_ _Business_ _Rule_ _Preservation_


Table IV lists each scenario’s gold-standard rule composition (total, explicit, implicit) alongside its preservation score.

AgentModernize with feedback preserves rules in S1, S2,
S4, S6, and S7, achieving the highest BRPS on S4, S6, and
S7. SP-LLM preserves 48.9% of rules on S8 (banking), the
highest single-scenario preservation for any baseline. CoTLLM preserves 30.0% on S6 (pricing). The feedback loop adds
value on scenarios where the initial code has correctable point
errors (S4, S6, S7) but can regress preservation on S2 and S8.
Table IV shows the explicit/implicit composition per scenario.

TABLE IV
RULE COMPOSITION AND PRESERVATION   - FAIR EVALUATION.
EXPLICIT/IMPLICIT COLUMNS COUNT RULES IN THE GOLD STANDARD;
BRPS IS THE FRACTION OF GOLD-STANDARD RULES PRESERVED. EACH

GOLD-STANDARD RULE IS EXERCISED BY EXACTLY ONE TEST, SO
NUMERICALLY BRPS EQUALS BER ON A PER-SCENARIO BASIS; THE TWO

TABLES DIFFER IN WHAT THEY MEASURE (TEST-LEVEL VS. RULE-LEVEL

VIEW OF THE SAME EVALUATION).


**ID** **Rules** **Expl.** **Impl.** **SP** **CoT** **AM**


S1 12 7 5 50.0 0.0 50.0
S2 12 8 4 0.0 6.1 12.1
S3 14 8 6 0.0 0.0 0.0
S4 13 9 4 0.0 0.0 **25.0**
S5 13 8 5 0.0 0.0 0.0
S6 12 7 5 0.0 **30.0** **53.3**
S7 15 9 6 0.0 0.0 **43.6**
S8 15 8 7 **48.9** 0.0 0.0


Across the benchmark, 64 of 106 gold-standard rules (60%)
are explicit and 42 (40%) are implicit. Because each rule
maps to exactly one test, the per-scenario BRPS breakdown by
category follows directly from which tests pass: for example,
in S6 where AM preserves 53.3% (5–6 of 10 rules preserved
across trials), the passing set includes both explicit pricing-tier
thresholds and implicit discount-stacking constraints.


_C._ _RQ3:_ _Residual_ _Behavioral_ _Failures_


A framework that preserves more behavior automatically
should leave fewer behavioral failures for engineers to address.
Table V reports failing test counts as a proxy for residual work.


TABLE V
RESIDUAL BEHAVIORAL FAILURES — FAIR EVALUATION


**ID** **Tests** **SP-LLM** **CoT-LLM** **AM** **(No** **FB)** **AM**


S1 12 **6/12** 12/12 **5/12** **6/12**
S2 11 11/11 10/11 **3/11** 10/11
S3 10 10/10 10/10 10/10 10/10
S4 12 12/12 12/12 12/12 **9/12**
S5 12 12/12 12/12 **9/12** 12/12
S6 10 10/10 **7/10** 10/10 **5/10**
S7 13 13/13 13/13 13/13 **7/13**
S8 15 **8/15** 15/15 **11/15** 15/15


The residual failure pattern mirrors Table III. AM with
feedback produces the fewest failures on S4, S6, and S7
(the scenarios where iterative correction works). AM without
feedback achieves the best results on S1, S2, S5, and S8. SPLLM reduces failures significantly on S1 (6/12) and S8 (8/15).
Only S3 shows universal failure across all methods; the multistep validation wiring required exceeds what any configuration
produces correctly.


_D._ _RQ4:_ _Ablation_ _Study_


We compare four configurations to isolate the contribution
of each component. Table VI reports summary results.

The ablation under fair evaluation reveals several findings:
**The** **multi-agent** **decomposition** **helps.** AM without feedback (23.8%) outperforms both SP-LLM (12.4%) and CoTLLM (4.5%) on average, with non-zero BER on 4/8 scenarios



TABLE VI
ABLATION STUDY — BER (%) BY CONFIGURATION (FAIR EVALUATION)


**Config** **SP-LLM** **CoT** **AM** **(No** **FB)** **Full** **AM**


Avg BER 12.4 4.5 **23.8** 23.0
Non-zero scenarios 2/8 2/8 **4/8** **5/8**


(NoFB) and 5/8 (AM) vs. 2/8. The extraction-BSG-generation
pipeline produces better initial code than single-prompt approaches even before feedback.

**Feedback** **helps** **selectively.** Adding feedback raises BER
on S4 (0 to 25%), S6 (0 to 53.3%), and S7 (0 to 43.6%), where
iteration 1 code had the correct endpoint shape but localized
errors (a wrong constant, a missing branch). On S2 (75.8 to
12.1%) and S8 (28.9 to 0%), feedback degrades performance:
the Validator’s corrections introduced cascading regressions.
This motivates regression-aware patching that reverts to the
best iteration rather than always applying the latest patch.

**Baselines are not uniformly zero.** SP-LLM achieves 48.9%
on S8 (banking), where the scenario’s self-contained transaction types align well with single-prompt generation. CoT-LLM
achieves 30.0% on S6 (pricing). The gold-standard tests are
not too strict; they are scenario-specific, generated from each
method’s own API surface, and test for specific business rules
that any correct implementation must satisfy.


_E._ _RQ5:_ _BSG_ _Quality_


Table VII evaluates the Behavioral Specification Graph as
an intermediate representation by measuring how many goldstandard business rules are captured (recall) and what fraction
of extracted rules correspond to real rules (precision).

**Matching Protocol.** Extracted BSG rules and gold-standard
rules use different phrasings, so matching was manual. For
each scenario the primary annotator compared the extracted
rule list against the gold-standard list side by side. A rule
was a true positive if it referred to the same behavioral
decision (same trigger, same effect) as a gold-standard rule
regardless of wording. Gold-standard rules with no match
were misses; extras with no match were classified as _plausible_
(a real business decision the annotator did not include) or
_hallucinated_ (unsupported by the legacy source). A second
annotator spot-checked S1, S5, and S8 with full agreement on
true-positive judgments; inter-rater kappa is not reported due
to the small spot-check sample. Single-annotator matching is
a threat to validity (Section VII).

The BSG achieves 92.3% mean recall and 90.2% precision
across the benchmark: the extraction pipeline captures most
gold-standard business rules even though downstream code
generation fails to preserve many in executable form. The gap
between BSG recall (92.3%) and end-to-end BER (23.0% for
AM with feedback) locates the bottleneck in code generation
and structural alignment, not extraction. S8 (banking) achieves
100% recall with 93.8% precision (one plausible extra rule),
so extraction quality is not restricted to the telecom scenarios
used during development.

TABLE VII
BSG RULE EXTRACTION QUALITY  - PRECISION AND RECALL (%)


**ID** **Gold** **Rules** **BSG** **Rules** **Precision** **Recall** **Missed**


S1 12 25 48.0 **100.0** 0
S2 12 10 **100.0** 83.3 2
S3 14 13 **100.0** 92.9 1
S4 13 12 **100.0** 92.3 1
S5 13 10 **100.0** 76.9 3
S6 12 15 80.0 **100.0** 0
S7 15 14 **100.0** 93.3 1
S8 15 16 93.8 **100.0** 0


**Avg** 13.3 14.4 **90.2** **92.3** 1.0


S1 and S6 have 100% recall but lower precision (48%
and 80%): the Legacy Analyzer extracted additional plausible
business rules the human annotator did not include. S5 has the
lowest recall (76.9%), missing 3 rules related to SLA tracking
thresholds buried in nested conditional logic.

The BRI-to-BSG transfer is lossless: every rule extracted
by Agent 1 is represented in Agent 2’s BSG output. For
practitioners: if the BSG looks right after Agent 2, the problem
is downstream in code generation, not upstream in extraction.


_F._ _Qualitative_ _Analysis_


**Implicit** **Rule** **Preservation** **(S1).** The Legacy Analyzer
correctly identified a suspended-account exemption (BR-004)
implicit in COBOL control flow; the BSG encoded it and the
Transformer preserved it. S1 scores 50.0% for both AM and
SP-LLM.

**Held-Out** **Scenario** **(S8).** SP-LLM achieves 48.9% on
this banking scenario (authored post-freeze), outperforming
AM (0.0%). S8’s self-contained transaction types suit singleprompt generation; feedback corrections to one type destabilize another. A single scenario is not a generalization claim.

**Failure** **(S3).** All methods score 0.0%: generated code
implements individual validators but fails to wire multi-step
orchestration.

**Feedback** **Success** **(S6).** AM with feedback: 53.3%; without: 0.0%. Three iterations fixed localized pricing-tier errors.

**Feedback Regression (S2).** AM-NoFB: 75.8% (9/11 rules).
With feedback: 12.1% - fixing 2 rules broke 7 others.


_G._ _RQ6:_ _Model_ _Comparison_


To evaluate how model capability affects modernization
quality, we ran the full AgentModernize pipeline with GPT4o and GPT-5.3-codex (a code-specialized frontier model) on
all eight scenarios under the same per-method fair evaluation
protocol. Table VIII shows the results.

**The** **pipeline** **architecture** **is** **model-agnostic**, but whether
the pipeline actually helps depends on the model. Mini benefits: AM (23.0%) beats SP-LLM (12.4%). GPT-4o does not:
SP-LLM (19.6%) beats AM (15.3%). Codex is worse still:
SP-LLM 16.0%, AM only 7.8% (non-zero on 2/8 scenarios).
Weaker models need the structure; stronger models produce
good enough initial code that feedback-loop corrections introduce regressions.



TABLE VIII
MODEL COMPARISON — AGENTMODERNIZE BER (%) FAIR

EVALUATION


**Scenario** **GPT-4o-mini** **GPT-4o** **GPT-5.3-codex**


S1 **50.0** 0.0 33.3
S2 12.1 18.2 0.0
S3 0.0 **40.0** 0.0
S4 **25.0** 0.0 0.0
S5 0.0 0.0 0.0
S6 **53.3** 0.0 0.0
S7 43.6 30.8 0.0
S8 0.0 33.3 28.9


**Avg** **23.0** 15.3 7.8
Non-zero 4/8 4/8 2/8


Codex SP-LLM scores 100% on S5, the only perfect BER;
codex AM scores 0% on the same scenario. No model dominates.


_H._ _RQ6b:_ _Frontier_ _Model_ _Study_


For both GPT-4o and codex, SP-LLM alone outperforms
AM (19.6% vs. 15.3% and 16.0% vs. 7.8%). Stronger models
make the pipeline unnecessary for BER alone. But no single
configuration wins everywhere, and SP-LLM produces no
intermediate artifacts. In regulated domains, the audit trail
(rule inventory, BSG, equivalence report) matters regardless
of BER. Cost: mini $5, GPT-4o $12, codex $18.


VI. DISCUSSION


_A._ _BSGs_ _as_ _a_ _Trust_ _Boundary_


The BSG creates a trust boundary: upstream is extraction
(noisy, confidence-scored); downstream is generation under
contract (verifiable). The 67–69-point gap between BSG recall
(92.3%) and end-to-end BER (23.0%) confirms that Agent 3
(code generation), not extraction, is the bottleneck.


_B._ _Why_ _the_ _Feedback_ _Loop_ _Is_ _Decisive_


AM with feedback (23.0%) and without (23.8%) achieve
similar averages on different scenario subsets. Feedback helps
on S4, S6, S7 (localized errors: wrong constants, missing
branches) but degrades S2 ( _−_ 63.7pp) and S8 ( _−_ 28.9pp)
through cascading regressions. This motivates regressionaware feedback that retains the best iteration. S3 remains 0.0%
everywhere, confirming structural mismatches resist pointerror patching.


_C._ _The_ _Implicit_ _Rule_ _Problem_


We use _implicit_ _rule_ for behavioral requirements inferable
from code patterns (default values, error handlers doubling as
constraints, cross-module dependencies) rather than stated in
source. This is distinct from _data constraints_ (type restrictions,
value ranges), which the BSG captures as node annotations.
We separate these categories because the gap between explicit
and implicit preservation rates reveals where LLM-based extraction struggles.

_D._ _Statistical_ _Power_


With _N_ = 8 scenarios and 3 trials we cannot make
strong statistical claims. Of 32 scenario-method cells, 20 yield
_σ_ = 0 _._ 0; the largest _σ_ is 48.1 (AM-NoFB on S5). A larger
benchmark would strengthen confidence.


_E._ _Comparison_ _Scope_


We compare against LLM baselines, not commercial tools
(IBM Rational, Micro Focus) or agentic coding systems.
Commercial tools do not publish BER metrics; agentic systems
target different problems (e.g., resolving GitHub issues). A
missing baseline is “LLM + feedback without BSG”: our
ablation shows BSG-based decomposition produces better
initial code, but does not prove BSG is required in addition to
feedback.


_F._ _Limitations_


We evaluated on 100–310 line scenarios; real legacy systems
are orders of magnitude larger and would require hierarchical
BSGs and incremental validation. The pipeline’s benefit is
inversely correlated with model capability: AM outperforms
SP-LLM only with GPT-4o-mini (23.0% vs. 12.4%); with
GPT-4o and codex, SP-LLM wins because stronger models
produce initial code good enough that feedback introduces
regressions.


VII. THREATS TO VALIDITY


**Internal** **validity.** All eight scenarios are synthetic and authored by a single annotator. They reflect realistic complexity
but lack the messiness of production code.

**External** **validity.** Seven telecom and one banking scenario
in COBOL/PL-SQL. Healthcare, government, and other domains remain untested.

**Construct** **validity.** Test-based verification covers tested
paths only; untested edge cases may harbor regressions.

**Reliability.** We use temperature 0.0 for generation and 3
trials. Of 32 cells, 20 yield _σ_ = 0 _._ 0; the largest is 48.1 (AMNoFB on S5). Five cells report 0% BER due to non-executable
code (prose output or Pydantic v1/v2 incompatibility). GPT5.3-codex has restricted availability; results may not transfer
to other model families.

**Selection** **bias.** The primary annotator designed scenarios
and gold-standard rules. S8 (banking, authored after pipeline
freeze) acts as a held-out probe but does not eliminate authoring bias; an independent benchmark would strengthen validity.

**LLM-as-evaluator.** Gold-standard tests are synthesized by
GPT-4o-mini from each method’s own code and the specification, then executed deterministically by pytest. BER depends
on the test-generation prompt but not on any pipeline artifact.

**Artifact** **availability.** Framework implementation, benchmark scenarios, BSG schemas, evaluation scripts, and prompts
are available at _[anonymized_ _for_ _double-blind_ _review]_ . AI
tools (GPT-4o) were used only for grammar editing during
manuscript preparation; all research content was produced by
the authors.



VIII. CONCLUSION


We started by treating legacy modernization as a translation
problem, and it did not work. AgentModernize reframes it as
behavioral preservation, decomposing the task into extraction,
specification, code generation, and validation, linked by Behavioral Specification Graphs.

With GPT-4o-mini, BSG-guided generation (23.9%) nearly
doubles the best baseline (SP-LLM, 12.4%). With stronger
models, SP-LLM wins—the pipeline’s benefit is inversely
correlated with model capability. The BSG captures 92.3% of
gold-standard rules at 90.2% precision; code generation, not
extraction, is the bottleneck. Even when SP-LLM beats the
pipeline on BER, only the pipeline produces inspectable artifacts that regulated industries require. Future work: regressionaware feedback, per-scenario model selection, and human trust
studies of BSG-inspectable modernization.


REFERENCES


[1] S. Comella-Dorda, K. Wallnau, R. Seacord, and J. Robert, “A survey

of legacy system modernization approaches,” Software Engineering
Institute, Carnegie Mellon University, Tech. Rep. CMU/SEI-2000-TN003, 2000.

[2] H. P. Breivold, I. Crnkovic, and M. Larsson, “A systematic
review of software architecture evolution research,” _Information_
_and_ _Software_ _Technology_, vol. 54, no. 1, pp. 16–40, 2012.
doi:10.1016/j.infsof.2011.08.002

[3] R. Kazman, S. G. Woods, and S. J. Carri`ere, “Requirements for

integrating software architecture and reengineering models: CORUM II,”
in _Proc._ _Working_ _Conference_ _on_ _Reverse_ _Engineering_ _(WCRE)_, 1998.
doi:10.1109/WCRE.1998.723185

[4] S. Rugaber and K. Stirewalt, “Model-driven reverse engineering,” _IEEE_ _Software_, vol. 21, no. 4, pp. 45–53, 2004.
doi:10.1109/MS.2004.23

[5] M. Chen _et_ _al._, “Evaluating large language models trained on code,”

_arXiv_ _preprint_ _arXiv:2107.03374_, 2021.

[6] R. Li _et_ _al._, “StarCoder: may the source be with you!” _arXiv_ _preprint_

_arXiv:2305.06161_, 2023.

[7] C. Hou _et_ _al._, “Large language models for software engineering: A sys
tematic literature review,” _ACM_ _Transactions_ _on_ _Software_ _Engineering_
_and_ _Methodology_, 2024. doi:10.1145/3695988

[8] H. Bruneli`ere, J. Cabot, G. Dup´e, and F. Madiot, “MoDisco:
A model driven reverse engineering framework,” _Information_ _and_
_Software_ _Technology_, vol. 56, no. 8, pp. 1012–1032, 2014.
doi:10.1016/j.infsof.2014.04.007

[9] A. De Lucia, A. R. Fasolino, and M. Napoli, “An approach for

reverse engineering of COBOL-based applications,” in _Proc._ _Euro-_
_pean_ _Conference_ _on_ _Software_ _Maintenance_ _and_ _Reengineering_, 2001.
doi:10.1109/CSMR.2001.914982

[10] Z. Li _et_ _al._, “Large language models for code analysis: Do LLMs really

do their job?” _arXiv_ _preprint_ _arXiv:2310.12357_, 2023.

[11] Z. Li _et_ _al._, “Automating code review activities by large-scale pre
training,” in _Proc._ _30th_ _ACM_ _Joint_ _European_ _Software_ _Engineering_
_Conference (ESEC/FSE)_, 2022. doi:10.1145/3540250.3549081

[12] C. S. Xia and L. Zhang, “Less training, more repairing please: revisiting

automated program repair via zero-shot learning,” in _Proc._ _30th_ _ACM_
_Joint_ _European_ _Software_ _Engineering_ _Conference_ _(ESEC/FSE)_, 2022.
doi:10.1145/3540250.3549101

[13] R. Pan _et_ _al._, “Lost in translation: A study of bugs introduced by

large language models while translating code,” in _Proc._ _IEEE/ACM_
_International_ _Conference_ _on_ _Software_ _Engineering_ _(ICSE)_, 2024.
doi:10.1145/3597503.3639226

[14] S. Hong _et_ _al._, “MetaGPT: Meta programming for a multi-agent collab
orative framework,” in _ICLR_, 2024.

[15] C. Qian _et_ _al._, “ChatDev: Communicative agents for software develop
ment,” in _ACL_, 2024. doi:10.18653/v1/2024.acl-long.810

[16] K. Huang _et_ _al._, “AgentCoder: Multi-agent-based code generation with

iterative testing and optimisation,” _arXiv_ _preprint_ _arXiv:2312.13010_,
2023.

[17] R. Milner, _Communication_ _and_ _Concurrency_ . Prentice Hall, 1989.
ISBN: 978-0-13-115007-2.

[18] W. McKeeman, “Differential testing for software,” _Digital_ _Technical_

_Journal_, vol. 10, no. 1, pp. 100–107, 1998.

[19] T. Y. Chen, S. C. Cheung, and S. M. Yiu, “Metamorphic testing: A new

approach for generating next test cases,” Tech. Rep. HKUST-CS98-01,
1998.

[20] G. T. Leavens, A. L. Baker, and C. Ruby, “JML: A notation for

detailed design,” in _Behavioral Specifications of Businesses and Systems_,
H. Kilov, B. Rumpe, and I. Simmonds, Eds. Springer, pp. 175–188,
1999. doi:10.1007/978-1-4615-5229-1_12

[21] B. Meyer, “Applying design by contract,” _IEEE_ _Computer_, vol. 25,

no. 10, pp. 40–51, 1992. doi:10.1109/2.161279

[22] Object Management Group, “Architecture-Driven Modernization:
Knowledge Discovery Meta-Model (KDM), v1.4,” OMG Standard
[formal/2016-02-01, 2016. Available: https://www.omg.org/spec/KDM/1.](https://www.omg.org/spec/KDM/1.4)
[4](https://www.omg.org/spec/KDM/1.4)

[23] A. Madaan _et al._, “Self-Refine: Iterative refinement with self-feedback,”

in _Advances in Neural Information Processing Systems (NeurIPS)_, 2023.

[24] N. Shinn _et_ _al._, “Reflexion: Language agents with verbal reinforce
ment learning,” in _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_
_(NeurIPS)_, 2023.

[25] X. Zhang, X. Hou, X. Qiao _et_ _al._, “A review of automatic source code

summarization,” _Empirical Software Engineering_, vol. 29, art. 162, 2024.
doi:10.1007/s10664-024-10553-6

[26] Y. Zou and M. Hung, “An approach for extracting workflows from

e-commerce applications,” in _Proc._ _14th_ _IEEE_ _International_ _Con-_
_ference_ _on_ _Program_ _Comprehension_ _(ICPC)_, 2006, pp. 127–136.
doi:10.1109/ICPC.2006.9

