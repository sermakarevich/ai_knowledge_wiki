> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# Spec-Driven Development:From Code to Contract in the Age of AI Coding Assistants — Intermediate
## The problem
For decades code has been the de facto truth of most software systems while surrounding documents decay around it.
Requirements documents drift after the first release and design diagrams rot within a few sprints.
Tests are often written after the fact, so they record what was built rather than what was intended.
A new developer who asks what a function should do is told to read the code.
A stakeholder who asks whether requirements are met forces the team to reverse-engineer intent from implementation.
This code-first habit was wasteful before, and AI coding assistants turn it into an urgent bottleneck.
Models are excellent at pattern completion but poor at mind reading unstated intent.
A vague request such as adding photo sharing leaves format, permissions, size limits, storage, and compression unstated.
The assistant then fills each gap with a plausible guess, producing code that looks right but behaves wrong.
Practitioners call this loose-prompt habit vibe coding, and it yields inconsistent outputs built on dozens of hidden assumptions.
Spec-driven development answers by making the specification the authoritative artifact for humans and machines alike.
Teams write intended behavior clearly first, then generate, implement, or verify code against that statement.
Every downstream phase is therefore constrained by explicit intent and checked against it.
## Main ideas
1. **The specification spectrum from code-first to spec-as-source.** Practice is organized along increasing specification authority, from ad-hoc code-first work through spec-first, spec-anchored, and spec-as-source approaches.
Spec-first writes a user story with acceptance criteria, a Behavior-Driven Development scenario, or a requirements document before implementation.
That upfront spec guides the initial build and prevents an assistant from guessing at requirements.
Once the code passes its tests the spec may be discarded or allowed to drift, so maintenance cost stays low.
This lightness suits prototypes, one-off features, and AI-assisted first builds, but it does not protect a long-lived codebase from drift.
Spec-anchored keeps specification and code as equal partners that evolve together with tests enforcing alignment on every commit.
The spec becomes living documentation that stakeholders can trust because divergence fails the build.
That discipline makes it the sweet spot for most production systems, at the cost of tooling and steady maintenance.
Spec-as-source makes the specification the only human-edited artifact and regenerates code from it without direct manual edits except at defined extension points.
Drift is eliminated by construction because code is regenerated rather than patched by hand.
This rigor demands mature trusted generation, already routine for API server stubs and certified embedded code and now pursued for general software.
2. **A four-phase workflow with human checkpoints.** Each phase produces an artifact that constrains the next, with human review before proceeding.
Specify answers what the software should do through user-facing behavior, stories, acceptance criteria, illustrative examples, business rules, and edge cases.
It deliberately separates what the system does from how it is built, emphasizing behavior focus, testability, lack of ambiguity, and completeness.
Plan answers how the system should be built by turning the functional spec into architecture, component boundaries, data models, interfaces, and technology choices.
It also records non-functional requirements for performance, security, and scalability plus organizational constraints such as persistence and authentication conventions.
Without this structural context even a strong functional spec can yield code that contradicts architectural decisions.
Implement breaks the plan into small discrete reviewable tasks built by humans, AI assistants, or a hybrid of the two.
Code is reviewed against both spec and plan, with unit tests encoding spec requirements as executable assertions.
Validate closes the loop by asking whether the built code meets the spec through unit, integration, and acceptance tests.
Executable scenarios, contract checks, and stakeholder acceptance decide the outcome under a clear authority rule.
When the spec itself was wrong it is revised with agreement, while code that fails a valid spec is fixed.
3. **Specifications as super-prompts for AI coding agents.** Well-structured specs give agents modular context-sized inputs instead of a single vague request.
Execution is bounded by explicit requirements, so the agent focuses on building within limits rather than guessing intent.
Partitioning work at the spec level lets parallel agents implement non-overlapping components with orchestrated dependencies.
Self-spec methods extend the same idea by having a model draft its own specification for human refinement before implementation.
That separation of planning from execution surfaces misunderstandings before any code exists.
Property-based checks and formal verification further answer non-determinism and safety-critical compliance needs in regulated domains.
In brownfield work the same mechanism encodes legacy constraints and existing behavior before modernization begins.
New implementations then preserve required functionality while dropping undocumented behavior.
## How it works
Work starts by articulating user-facing behavior in testable form before any architecture is chosen.
Teams capture stories, scenarios, and acceptance criteria with concrete illustrations of success and failure.
Business rules and constraints are written explicitly, and edge cases plus error conditions are identified upfront.
Good specs describe observable behavior rather than implementation, so every requirement can be verified.
Different readers should reach the same interpretation, and the spec should be complete enough to support design.
Planning then converts that functional intent into buildable structure and explicit constraints.
Architects select technologies, define component boundaries, design data models and schemas, and specify interfaces and contracts.
Non-functional expectations for performance, security, and scalability are recorded alongside structural choices.
For AI-assisted teams this plan supplies the conventions and system shape that a functional spec alone cannot convey.
Implementation proceeds in small validated increments rather than as one large build.
Each task delivers a testable piece of functionality that a human can review against spec and plan.
Unit tests translate spec requirements into executable assertions that guard each increment.
Validation combines automated verification with human judgment to confirm that what was built matches what was specified.
Teams run unit, integration, and acceptance checks, execute plain-language scenarios, and review non-functional adherence.
Stakeholder acceptance provides the final confirmation, and the spec remains the authority for resolving disputes.
Tooling enforces this chain from everyday frameworks through AI-assisted toolkits and model-based design environments.
Behavior-Driven Development frameworks let teams write plain-language scenarios that run as automated tests on every commit.
API specification and contract-testing tools define service contracts, generate stubs and parallel-work mocks, and fail builds on deviation.
AI-assisted toolkits structure the same progression through explicit specify, plan, task breakdown, and task-by-task implementation stages with review gates.
Model-based environments carry the pattern furthest by simulating control models before generating certified code that is never hand-edited.
## Evidence
Controlled studies of human-refined specifications report error reductions of up to 50% compared with generating code directly from vague prompts without an explicit spec.
That comparison matters because it isolates the value of deliberate specification and review from raw model capability alone.
The improvement comes from removing ambiguity before generation, bounding agent context, and checking outputs against executable requirements.
Teams also use spec-level partitioning to run parallel agents on non-overlapping components compared with single-shot generation by one agent.
Orchestrated this way, multiple agents can proceed without interference because dependencies and boundaries are defined upfront.
The API-first case study shows the same front-loading effect in integration-heavy development.
Teams wrote service contracts with endpoints, schemas, and error conditions for consumer review before coding began.
They generated mock servers from those contracts so frontend and backend work could proceed in parallel compared with sequential handoff after backend completion.
They validated implemented services against the contracts in continuous integration, with any deviation failing the build compared with advisory documents reviewed only occasionally.
After that enforcement was adopted, integration failures dropped dramatically compared with the prior period of late-discovered incompatibilities.
Teams reported cycle time for API changes about 75% shorter compared with the previous workflow where integration disagreements surfaced during integration testing or in production.
The enterprise Behavior-Driven Development case study shows a parallel gain in shared definitions of done.
Product managers wrote plain-language scenarios, engineers automated them, and a feature counted as done only when all scenarios passed compared with developer-declared completion.
Disputes were settled by the scenario as authority, so ambiguity-driven rework declined compared with prior arguments over competing interpretations.
The automotive embedded case study shows the most rigorous form of the same alignment-by-construction pattern.
Engineers modeled control algorithms as block diagrams and state machines, then simulated and verified behavior before any implementation existed compared with manual coding followed by late testing.
Certified generation then produced code that was never hand-edited, keeping verified model and deployed code aligned by construction compared with manually maintained code that drifts from its documents.
That traceability from requirement to model to code is what regulated certification demands compared with after-the-fact documentation.
## How to apply it
Match rigor to need and adopt the minimum specification discipline that removes ambiguity for the task at hand.
Start with behavior-focused testable specs and executable checks that run whenever behavior changes.
Update the specification first or simultaneously with code, so tests can catch divergence immediately.
Add elaborate generated plans, task lists, and contract tooling only when they demonstrably help rather than as default ceremony.
Reserve spec-first work for prototypes, one-off features, and AI-assisted first builds where low maintenance cost matters most.
Use spec-anchored discipline for most production systems, especially those with multiple maintainers and integration-heavy dependencies.
Reserve spec-as-source generation for domains where trusted generation already exists or where certification and traceability justify the investment.
Apply the pattern especially strongly when using AI assistants, handling complex requirements, coordinating parallel agent work, or modernizing legacy systems.
Avoid it for throwaway prototypes, solo short-lived projects, exploratory coding, and simple applications with obvious requirements.
Guard against five recurring pitfalls that the paper highlights for working teams.
Do not over-specify behavior into pseudo-code that constrains implementation and destroys useful abstraction.
Do not let anchored specifications rot by changing code without changing the spec and its checks.
Do not turn specifications into bureaucracy where forms are gamed or abandoned instead of clarifying intent.
Do not adopt elaborate AI workflow artifacts through cargo-cult copying without evidence that they help.
Do not place false confidence in a passing suite when the spec itself is wrong, since faithful implementation of a wrong spec is still wrong.
Review specifications with the same care as code, because the specification is now the primary artifact.
