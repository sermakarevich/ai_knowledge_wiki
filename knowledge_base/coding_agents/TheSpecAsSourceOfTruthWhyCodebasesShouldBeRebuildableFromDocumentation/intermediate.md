> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# The Spec as Source of Truth: Why Codebases Should Be Rebuildable from Documentation | Augment Code — Intermediate

## The problem

The working engineer already knows the failure by heart: a critical service breaks,
the person who built it left many months ago compared against the short time the team
still remembers the original tradeoffs, and the documentation describes a system that no longer exists.

What remains is the codebase itself, which records what the software does
without recording why it does it that way compared against a decision log that would explain the reasons,
so every fix becomes archaeology rather than engineering.

AI coding agents make this drift faster because they are stateless between sessions
compared against human engineers who carry at least partial memory of prior decisions,
and each fresh session starts from zero and fills gaps by guessing.

Every major tool loads context files at session start compared against the alternative
of starting cold with no project memory, including Cursor rules, CLAUDE files,
Copilot instructions, and a shared agents file, which means the spec is the only bridge across sessions.

Static specs add a second failure that engineers feel directly: an accurate initial spec
still produces code that fails continuous integration, duplicates existing work, or adds unwanted features
compared against the repository workflow the team actually enforces,
because the spec never absorbs the intermediate decisions made during implementation.

Teams then invert the dependency that matters most by carefully versioning agent-generated source code
compared against the loose versioning they apply to the specs that produced it,
so the derived artifact is treated as primary and the true source is left to rot.

## Main ideas

1. **The Rebuild Test as a completeness benchmark.** Delete the source directory, open a clean agent session pointed only at the specification files, and regenerate the codebase compared against the original implementation and its production behavior, where passing the existing suite means adequate coverage and divergence means gaps.

2. **Decisions plus rationale as the definition of source of truth.** Encode requirements together with the decisions and reasons behind them compared against requirements-only specs that regenerate differently every time, for example recording that authorization failures return an error for forbidden access rather than an error for missing resources to avoid identifier enumeration, with the security rationale attached.

3. **Three rigor levels for incremental adoption, compared against one another from lightweight to strict.** Level One writes the spec before code for parallelism but relies on social enforcement, Level Two anchors the spec in a shared repository with automated contract gates, and Level Three treats the spec as the maintained artifact while machines regenerate code, moving drift risk from high compared against low and then near-zero as friction rises.

4. **Generation-grade specs versus documentation-grade specs, compared against each other on machine readability.** Documentation-grade specs leave business rules in prose, rationale in separate documents, and security semantics implicit, while generation-grade specs make rules inline and executable, rationale co-located and linked, constraints expressed as enforceable expressions, and error and security behavior explicit with reason codes and retry semantics.

5. **The Constitution Pattern and the living spec, compared against static one-shot generation.** A separate versioned constitution carries non-negotiable security and compliance constraints so feature specs do not have to remember them, and the workflow becomes a loop where code production updates the spec and the next session inherits current state compared against the static flow where the spec never changes after planning.

## How it works

The rebuild test works as a diagnostic instrument rather than a ceremony:
remove the implementation, keep tests and specs,
regenerate from specs alone compared against the known-good implementation,
and read the failure mode as the location of the missing knowledge.

Structural gaps show first because the agent cannot start without stack, dependency, and folder information
compared against later failures that assume the program at least builds,
so the prescribed fix order is structure first, then cross-service integration gaps that cascade,
and finally business-logic gaps.

Integration failures point to missing cross-service contracts
compared against unit failures that point to missing business-rule rationale,
while passing contract tests mean behavioral contracts are covered
and the harder case of passing tests with differing behavior
means both spec and test coverage must be strengthened together.

Agents consume all of this through session-start context compared against just-in-time retrieval during the session,
where one file is dropped into context up front while navigation tools fetch the rest on demand,
so decisions that are not in that loaded context effectively do not exist for the agent.

That is why the guide insists on decisions plus rationale:
a requirement says what to build compared against a decision
that says why this implementation was chosen over the alternatives,
such as idempotent cancellation returning success on duplicates for retry safety on unreliable mobile networks
rather than a conflict status that would force clients to disambiguate retries themselves.

The living-spec loop closes the session-fidelity gap by writing implementation-time choices back into the spec
compared against leaving the spec frozen while code moves forward,
and platforms with shared persistent context and tenant memory preserve those choices beyond the producing session
so each new session inherits current conventions instead of rediscovering them.

Enforcement then scales with rigor:
social review for spec-first compared against automated build gates that fail on divergence for spec-anchored,
and finally generation where manual edits to produced code are prohibited or confined to extension points
and output is marked as generated and not to be edited
compared against hand-edited code that immediately reintroduces drift.

## Evidence

A bootstrapping study gives the mechanism its most direct support: starting from a 926-word specification compared against a from-scratch regeneration by a newly generated agent, the agent re-implemented the same specification correctly, showing that a sufficiently complete spec can carry an implementation across sessions.

The counter-evidence comes from an analysis of 600 rejected agentic pull requests compared against the accepted-PR baseline where workflow alignment is the norm, finding that rejections cluster around continuous-integration failures, duplicated work, and unwanted features because accurate-looking specs did not update to reflect intermediate implementation decisions.

Named production examples trace the same tradeoff at scale:
Stripe maintains versioned interface specifications that let consumers build against mocks before providers ship
compared against teams with no pre-implementation contract where consumers must wait,
gaining parallelism at the price of high drift because enforcement remains manual.

Netflix federated schemas and Shopify dependency and type-boundary enforcement
move enforcement into continuous integration compared against that manual Stripe-style discipline,
achieving low drift measured against frequent divergence under social enforcement,
but at the cost of medium organizational friction measured against the low friction of spec-first
because provider teams share ownership of the contract.

Full spec-as-source pushes the logic furthest at Uber, where 7 implementation stacks compared against a single Figma link used as the spec input are generated per design, and at Netflix where one domain model compared against many generated projections feeds schemas, tables, and mesh sources, reaching near-zero drift measured against low drift under contract gates but with high debugging complexity measured against the simpler tracing of hand-written code.

The diagnostic table behind the rebuild test carries the same comparative logic at small scale: cancellation returning a 200 success code on duplicates rather than a 409 conflict code encodes retry safety over strict idempotency, authorization returning 403 forbidden rather than 404 not found encodes enumeration resistance over naive resource hiding, and an order-cancellation window of 30 minutes after placement compared against a 45-minute warehouse-pick deadline encodes the fulfillment constraint directly in the spec.

## How to apply it

Start with one critical service compared against a broad rollout across many services at once,
especially the service where an implicit decision already caused an incident or confusing agent output,
because a narrow pilot makes the rebuild signal legible.

Write a machine-readable spec for its behavioral contracts first compared against prose documentation that agents cannot enforce,
covering endpoints, schemas, business rules with enforcement levels,
architectural rationale, security constraints, and generation provenance.

Add a lint gate with a specification linter or diff tool in report-only mode compared against an immediately blocking gate, observe violations for 1 to 2 sprints compared against zero sprints of calibration, and promote the gate to blocking only when violations prove to be real gaps rather than false positives from teams still iterating on the spec.

Add contract tests for consumer-provider compatibility compared against unit-only coverage that misses cross-service drift,
then run the rebuild test by deleting generated code, regenerating from the spec in a clean session,
and confirming that tests pass and production behavior matches.

Raise the spec to generation grade as failures dictate compared against rewriting everything up front,
moving business rules inline with identifiers and enforcement,
co-locating rationale with links to decision records, encoding constraints as executable expressions,
and making error semantics explicit with reason codes and retry behavior.

Separate non-negotiable security and compliance rules into a versioned constitution
compared against repeating them in every feature spec,
so feature work inherits authentication, authorization, and audit requirements structurally rather than by memory.

Repeat the loop on the next service only after the first service regenerates reliably
compared against scaling an unproven workflow,
because the rebuild failures themselves form the roadmap
and every uncaptured implicit decision is one the next session will make differently.
