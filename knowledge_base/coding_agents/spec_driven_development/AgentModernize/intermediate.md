> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# AgentModernize: Preserving Business Logic in Legacy Modernization with Multi-Agent LLMs and Behavioral Specification Graphs — Intermediate
## The problem
Legacy modernization fails most often at behavior, not syntax. Core telecom, finance, and healthcare systems
still run on decades-old COBOL batch jobs, PL/SQL contract logic, and shell provisioning workflows that have
absorbed years of production fixes, regulatory patches, and operator workarounds. The business rules that keep
those systems correct rarely live in a specification document. They live in conditional branches, exception
handlers, default values, and cross-module ordering assumptions that were added by engineers who have since
retired.
A line-by-line translation can therefore compile cleanly and still be wrong. The paper's motivating example is
a telecom provisioning workflow where a syntactically correct translation passed compilation yet silently
dropped a suspended-account exemption that had been in production for well over a decade, letting disconnect
orders through while blocking everything else. The modernized service looked finished and behaved differently.
That is the failure mode AgentModernize is built for: undocumented edge cases, validation thresholds,
exemption branches, and cross-field invariants that no compiler checks.
Single-prompt LLM conversion is brittle here for several related reasons. A single context window cannot hold an
entire legacy codebase with its configuration and schema context, a single generation pass provides no
independent check that behavior survived, and a monolithic prompt forces one model call to do understanding,
specification, transformation, and validation at once. Prior transpiler and model-driven tooling handles
syntactic translation but publishes no behavioral equivalence metric, while prior multi-agent coding systems
target greenfield construction from scratch rather than extraction and preservation of undocumented legacy
behavior. The gap is an inspectable middle layer that makes extracted logic explicit before code is written
and then tests the new code against that layer.
## Main ideas
**1. Four-agent decomposition with shared pipeline state:** instead of asking one model call to modernize everything, AgentModernize splits the job into Legacy Analyzer, Specification Generator, Modernization Transformer, and Equivalence Validator agents, compared with a single monolithic single-prompt call that conflates all four concerns. The agents are orchestrated through a shared state object holding the artifact bundle, rule inventory, specification graph, generated code, equivalence report, and iteration status, so every downstream step can trace back to its source. All agents use zero-shot prompting with off-the-shelf models and fixed templates plus current state, compared with fine-tuned or retrieval-augmented setups that would need extra training data, and the Validator feeds specific failing tests back to the Transformer for targeted correction over a small bounded iteration budget, compared with blind full re-generation.
**2. Behavioral Specification Graph as an inspectable trust boundary:** the Behavioral Specification Graph is a directed acyclic graph of business operations annotated with inputs, outputs, source rule identifiers, error behavior, preconditions, postconditions, and global invariants, compared with an opaque natural-language summary that downstream generation cannot test against. Edges carry exactly one of a small closed label set for sequence, conditional, parallel, and error flow, compared with unlabeled control-flow edges that leave orchestration intent ambiguous, and each label maps directly to a generation pattern such as straight-line calls, guarded transitions, concurrent blocks, and exception handlers. The graph distinguishes explicit rules stated in conditionals and comments from implicit rules inferred from defaults, handlers, and cross-module dependencies, compared with flat rule lists that hide extraction confidence, and every rule carries confidence and source traceability so reviewers can inspect the graph before any modern code exists.
**3. Oracle-from-specification equivalence validation:** instead of testing a translation against itself, the Validator derives test oracles from the specification graph through per-node contract checks, constraint-driven boundary tests, and end-to-end differential traces, compared with ad-hoc manual tests written after generation that reuse the same misunderstandings. Each node receives a passing, failing, or partial status plus an overall equivalence rate, failed cases with root-cause analysis, and remediation recommendations, compared with a bare pass-or-fail build signal that says nothing about which rule broke. Evaluation itself is kept fair by synthesizing gold-standard tests fresh from the human-reviewed specification plus each method's own API surface and executing them deterministically, compared with reusing one method's endpoint names and schemas to judge all methods, so a method is not penalized for naming an endpoint differently when the behavior is right.
## How it works
The pipeline starts from a Legacy Artifact Bundle of source files, configuration files, database schemas, and
optional documentation, compared with a source-only input that would miss operational constraints from job
control and schema definitions. The Legacy Analyzer first parses structure such as entry points, call
hierarchies, file operations, and database interactions, then extracts conditional logic, validation rules,
formulas, state transitions, and handler patterns into a JSON Business Rule Inventory with natural-language
descriptions, source locations, input and output effects, and confidence levels, and finally surfaces implicit
constraints such as ranges, referential integrity, ordering requirements, and cross-field invariants. That
inventory is the raw material; it is thorough but not yet executable.
The Specification Generator then converts the inventory into the Behavioral Specification Graph, where each
operation node becomes a discrete business step with typed inputs and outputs and linked rule identifiers.
Control flow goes on labeled edges while data dependencies stay at the node level through input and output
annotations, so reviewers and downstream agents can inspect ordering and data needs independently, compared
with mixing both concerns on the same edges. A concrete telecom example is the disconnect-order validation
node that explicitly permits suspended accounts to proceed for disconnect orders while rejecting them
otherwise, a long-standing exemption that direct syntax translation had previously dropped. Because the graph
is inspectable, a domain reviewer can correct a precondition or add a missing invariant before generation,
which is far cheaper than debugging the deployed service.
The Modernization Transformer maps each graph operation to a function or API endpoint under contract
preservation, data-model derivation, and flow preservation principles, compared with free-form generation that
invents its own decomposition. Preconditions and postconditions become input validation, output assertions,
and error handling in Python with FastAPI-style services and derived data models, while edge labels dictate
orchestration. The Equivalence Validator then generates contract tests per node, boundary tests from
constraints such as minima, empty inputs, and null handling, and full workflow traces whose actual outputs are
compared with graph-specified expected outputs. When divergences appear, the pipeline re-invokes the
Transformer with the failing cases and expected behaviors for targeted patching over a bounded retry budget,
compared with accepting first-pass code as final, and the shared state records which iteration produced which
result for audit.
## Evidence
Evaluation uses a synthetic eight-scenario benchmark covering order validation, billing disputes, service
activation, circuit inventory, fault escalation, contract renewal, account migration, and held-out banking
transactions, compared with single-file toy translation tasks that contain no implicit rules or multi-step
orchestration. Each scenario bundles legacy code with a human-reviewed gold rule list and reference
implementation, and every method is judged by freshly synthesized gold tests adapted to its own API surface,
compared with reusing pipeline-internal tests that would favor the pipeline. The headline result on the
default compact model is a mean behavioral equivalence rate around the low twenties for the full pipeline
compared with the low teens for single-prompt generation and the low single digits for chain-of-thought
single-call generation, with the pipeline variant without feedback scoring essentially the same mean as the
variant with feedback. In practical terms the structured pipeline roughly doubles preserved behavior compared
with asking for a rewrite in one step, while chain-of-thought reasoning alone does not close the gap.
Breadth matters as much as the mean. The full pipeline produces non-zero scores on about five of the eight
scenarios compared with only two of eight for each baseline, while the no-feedback pipeline variant is non-
zero on about four of eight scenarios compared with the same two-of-eight baseline breadth. Feedback is
selective rather than uniformly helpful. It lifts circuit inventory from zero to roughly a quarter preserved
compared with its own first-pass output, lifts contract renewal from zero to over half preserved compared with
its own first pass, and lifts account migration from zero to over four-tenths preserved compared with its own
first pass, all cases where first-pass code had the right endpoint shape but localized constant or branch
errors. The same feedback loop degrades billing disputes from roughly three-quarters preserved without
feedback to just over one-tenth preserved with feedback, compared with keeping the strong first pass, and
degrades banking transactions from nearly three-tenths preserved without feedback to zero with feedback,
compared with keeping the initial version, because fixing a small number of rules broke a larger number of
previously passing ones. Service activation remains at zero for every method compared with every other method,
because generated code implements isolated validators but never wires the multi-step orchestration.
Baselines still win locally, which is why per-scenario routing matters. Single-prompt generation peaks near
one-half preserved on the held-out banking scenario compared with zero for the full pipeline on that same
scenario, where self-contained transaction types suit direct generation and feedback destabilizes one
transaction type while fixing another. Chain-of-thought generation reaches three-tenths preserved on contract
pricing compared with zero for single-prompt generation on that same scenario, showing structured reasoning
can help isolated calculations even though its mean remains the lowest overall. Residual failure counts mirror
the equivalence pattern: the feedback pipeline leaves the fewest failures on inventory, contracts, and
migration compared with all other methods on those scenarios, while the no-feedback pipeline leaves the fewest
on validation, billing, fault, and banking compared with the feedback variant on those scenarios.
The extraction-versus-generation split locates the bottleneck. The specification graph captures just over
nine-tenths of gold rules by recall at about nine-tenths precision compared with only about one-quarter end-
to-end behavioral equivalence for the generated code, so understanding is strong while executable preservation
lags by roughly two-thirds. Transfer from rule inventory to graph is lossless, compared with lossy handoffs
that drop rules between stages, and held-out banking extraction reaches full recall at well over nine-tenths
precision compared with telecom-only extraction quality, so the graph approach is not limited to the
development domain. Per-scenario extraction varies informatively: two scenarios reach full recall but lower
precision near one-half and four-fifths respectively compared with perfect precision elsewhere, because the
analyzer added plausible rules the annotator had omitted, while fault management has the lowest recall near
three-quarters compared with the high nineties elsewhere, missing threshold rules buried in nested
conditionals.
Model comparison shows the pipeline advantage is inversely correlated with capability. On the compact default
model the pipeline at just over two-tenths mean equivalence beats single-prompt generation at just over one-
tenth, compared with the reversed ordering on larger models. On the mid-tier model single-prompt generation
near two-tenths beats the pipeline near one-and-a-half-tenths, compared with the compact-model ordering where
the pipeline led, and on the frontier code-specialized model single-prompt generation near one-sixth beats the
pipeline below one-tenth with non-zero scores on only two scenarios, compared with four non-zero scenarios for
the pipeline on the compact model. Costs follow the same ladder at a handful of dollars for the compact run
compared with roughly double for the mid-tier run and roughly triple-plus for the frontier run. Even when
single-prompt generation wins on equivalence alone, only the pipeline yields a rule inventory, specification
graph, and equivalence report that regulated review can audit, compared with bare code output that offers no
trace from legacy source to modern behavior.
## How to apply it
Use this pattern when modernization risk sits in undocumented behavior rather than language syntax: telecom
provisioning, billing and contract engines, claims and policy administration, or any batch-plus-database
workflow where an exemption or threshold has survived longer than anyone on the current team. Start by
assembling the full artifact bundle including configuration and schema context, not just source files, because
implicit rules hide in defaults and ordering. Run extraction and demand the inventory with source locations
and confidence levels, then review the specification graph before allowing generation, treating preconditions,
postconditions, invariants, and error edges as the review gate. A graph that looks wrong will only produce
wrong code faster.
Generate behind contracts so every precondition becomes validation and every postcondition becomes an
assertion, keep the mapping from graph node to endpoint explicit for traceability, and validate with oracles
derived from the graph rather than from the generated code. Run the bounded correction loop but retain the
best iteration rather than always accepting the latest patch, because the evidence shows feedback fixes
localized constant and branch errors yet can introduce cascading regressions that turn a strong first pass
into a weak final result. Log per-node pass, fail, and partial status as the acceptance record. For larger
systems beyond pilot-scale workflows, plan hierarchical graphs and incremental validation per
subsystem rather than one flat graph, route scenarios by shape so self-contained transaction processors and
pricing calculators get lighter handling while stateful multi-step orchestrations keep the full pipeline, and
consider stronger generation models for first-pass quality while keeping the graph and equivalence report for
audit even when a single prompt scores higher on raw equivalence.
