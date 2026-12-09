# During this phase, teams articulate user-facing

During this phase, teams articulate user-facing behavior
through user stories, scenarios, and acceptance criteria. They
define what success looks like using Given/When/Then format
or input-output examples. Business rules and constraints are
captured explicitly, and edge cases and error conditions are
identified upfront rather than discovered during implementation.

The quality of specifications directly determines the quality
of everything that follows. Good specs share several characteristics: they are behavior-focused, describing what happens
rather than how; they are testable, with each requirement being
verifiable; they are unambiguous, meaning different readers
reach the same interpretation; and they are complete enough to

_B._ _Phase_ _2:_ _Plan_

The plan phase answers a different question: _How_ _should_
_we_ _build_ _it?_ Given the functional spec, this phase produces a
technical plan covering architecture, data models, interfaces,
and technology choices. Where the spec declares intent, the
plan declares constraints on implementation.

Planning involves selecting technologies and frameworks
appropriate to the problem, defining component architecture
and boundaries, designing data models and schemas, specifying interfaces including APIs, messages, and contracts, and
identifying non-functional requirements around performance,
security, and scalability.

The plan phase bridges the “what” and the “how.” It encodes
constraints that the implementation must respect—for example, “use PostgreSQL for persistence” or “all API endpoints
require authentication.” When using AI coding assistants, the
plan provides crucial context: the AI learns not just what to
build but how the system is structured and what conventions it
should follow. Without this context, even a perfect functional
spec may yield code that contradicts organizational standards
or architectural decisions.

_C._ _Phase_ _3:_ _Implement_

The implement phase produces working code that realizes
the spec according to the plan. In traditional development, this
is where most effort concentrates. In SDD, particularly with
AI assistance, this phase may be substantially automated—but
it still requires human oversight.

Implementation begins by breaking the plan into discrete,
reviewable tasks. Each task is then implemented, whether by
human developers, AI assistants, or a hybrid approach. Code is
reviewed against both spec and plan to verify alignment. Unit
tests are written to encode spec requirements as executable
assertions.

A key SDD principle is working in small, validated increments. Rather than implementing the entire spec at once, teams
break work into tasks where each delivers a testable piece of
functionality. This enables frequent checkpoints where humans
verify alignment, catching drift early before it compounds.
Specifications act as “super-prompts” that break down complex problems into modular components aligned with agents’
context windows, enabling AI systems to handle complexity
that would overwhelm single-shot prompts.

_D._ _Phase_ _4:_ _Validate_

The validate phase answers the crucial closing question:
_Does_ _the_ _code_ _actually_ _meet_ _the_ _spec?_ Validation closes the
loop, ensuring that what was specified is what was built. This
phase combines automated verification with human judgment.

Validation encompasses running automated tests at unit,
integration, and acceptance levels, executing BDD scenarios
against the implementation, reviewing for adherence to nonfunctional requirements, and conducting stakeholder acceptance testing where appropriate.

If validation reveals gaps—the code doesn’t meet the spec—
the team faces a decision: fix the code or revise the spec. If the
original spec was wrong or incomplete, updating it is the right
choice. If the code simply doesn’t meet a valid spec, fixing the
code is required. Either way, the spec remains the authority.
This discipline ensures that specifications stay trustworthy—
teams can rely on them because violations are detected and
addressed, not ignored.

IV. HOW SDD BOOSTS AI CODING AGENTS

Large language models like GPT-4 or Claude, when used
as coding agents, benefit immensely from SDD by receiving
optimized, context-rich inputs. Specifications act as superprompts that break down complex problems into modular
components aligned with agents’ context windows. AI agents
can generate code from specs while self-verifying against
checklists for requirements adherence.

Empirical studies [5], [6], though nascent, suggest that
human-refined specs significantly improve LLM-generated
code quality, with controlled studies showing error reductions
of up to 50%. This boosting effect is particularly evident
in scalable scenarios: specifications enable parallel agent
execution on non-overlapping tasks, with orchestration for
dependencies. Teams can partition work at the spec level, allowing multiple AI agents to implement different components
simultaneously without interference.

Challenges remain, including LLM non-determinism—even
structured specs can lead to varying outputs. Techniques like
property-based testing (PBT) address this by automatically
verifying that invariants from specs are satisfied regardless

of implementation variation. In embedded systems and other
safety-critical domains, SDD combines LLM generation with
formal verification to ensure compliance with standards like
ISO 26262 [25]. Overall, SDD transforms AI agents from
reactive tools into proactive collaborators, enhancing efficiency
particularly in brownfield projects where legacy constraints are
encoded in specifications.

An emerging approach involves “self-spec” methods where
LLMs author their own specifications before generating code.
The agent first produces a spec from a high-level prompt,
which is then reviewed and refined by humans before the
same or another agent implements against it. This creates an
explicit separation between planning and execution, catching
requirement misunderstandings before code is written.

V. TOOLS AND FRAMEWORKS

A variety of tools support spec-driven development, from
traditional testing frameworks to modern AI-assisted toolkits.
Table I summarizes key categories. Common approaches include phased workflows (specify, plan, tasks, implement) and
tools ranging from Kiro for VS Code-based specs to spec-kit
for CLI-driven projects to Tessl for spec-as-source models.

_A._ _Behavior-Driven_ _Development_ _(BDD)_ _Frameworks_

BDD frameworks allow teams to write specifications in
near-natural language that can be executed as tests. The canonical format is Gherkin [16], which uses structured scenarios
with Given/When/Then clauses:

Feature: Shopping Cart

Scenario: Adding item to empty cart

Given the cart is empty

When I add item "Widget" to the cart

Then the cart should contain 1 item

And the item should be "Widget"

These scenarios serve dual purposes: documentation that
stakeholders can read and automated tests that verify
code. Tools like Cucumber [7] (Ruby, Java, JavaScript),
SpecFlow [21] (.NET), and Behave [22] (Python) execute
these scenarios against the application, bridging the gap between business requirements and technical implementation.

_B._ _API_ _Specification_ _Tools_

In API development, spec-driven approaches have been
standard practice under the names “design-first” or “APIfirst” [23] for years. OpenAPI [8] (formerly Swagger) enables teams to define REST APIs with complete endpoint
specifications, request/response schemas, and examples, then
generate server stubs, client SDKs, and documentation from

TABLE I
TOOLS AND FRAMEWORKS SUPPORTING SPEC-DRIVEN DEVELOPMENT

**Category** **Examples** **Role** **in** **SDD**

BDD Frameworks Cucumber, SpecFlow, Behave Write executable specs in plain language (Gherkin)
TDD Frameworks RSpec, JUnit, pytest Encode specifications as unit tests
API Specification OpenAPI/Swagger, GraphQL SDL, Protocol Buffers Define contracts; generate code and tests
Contract Testing Pact, Specmatic Verify implementations match specs
AI-Assisted SDD GitHub Spec Kit, Amazon Kiro, Tessl Structured AI workflows from spec to code
Model-Based Design [26] Simulink, SCADE Visual specs that generate embedded code

the spec. GraphQL SDL [17] allows teams to define types,
queries, and mutations in a schema that becomes the contract
between frontend and backend, enabling parallel development.
For event-driven architectures, AsyncAPI [27] provides similar
specification capabilities. Protocol Buffers [18] and gRPC [19]
enable definition of service interfaces and message types with
automatic generation of strongly-typed client and server code.

The benefit of API specification tools is clear: once the
API spec is agreed upon, frontend and backend teams can
work in parallel with confidence. The spec is the contract;
any implementation that matches the spec is valid by definition. Contract testing tools like Pact [20] and Specmatic [9]
automate verification that implementations actually match their
specs.

_C._ _AI-Assisted_ _SDD_ _Tools_

Emerging tools structure AI coding workflows explicitly
around specifications, recognizing that multi-step prompting
with explicit artifacts yields better results than single-shot “just
code this” prompts.

GitHub Spec Kit [1] is an open-source toolkit providing
commands for spec-driven AI development. The workflow
follows four explicit phases: /specify generates a detailed
spec from a prompt, /plan creates technical architecture,
/tasks breaks the plan into implementation tasks, and finally
implementation generates code task by task. At each phase,
humans review and refine before proceeding, maintaining
alignment between intent and implementation.

Amazon Kiro [13] guides users through requirements, design, and task creation stages before any code generation
begins. Kiro emphasizes structured requirements capture and
iterative refinement, ensuring AI has clear context before
attempting implementation. The explicit staging prevents the
AI from guessing at requirements that were never specified.

Tessl [14] takes the most radical approach: spec-as-source
where the specification is the maintained artifact and code is
regenerated from it. Tessl represents the emerging vision of
“specs as the new source code,” where developers never edit
generated code—they edit specs and regenerate.

These tools share a common insight: separating planning
from implementation allows agents to focus on execution
within defined boundaries, reducing the non-determinism that
plagues loosely-prompted AI coding.

VI. CASE STUDIES

_A._ _Case_ _Study_ _1:_ _API-First_ _Microservices_

An enterprise software team found that developers and
product managers frequently disagreed on what “done” meant
for features. Developers would implement something they
believed met requirements, QA would find it didn’t match
product expectations, and arguments ensued about whose
interpretation was correct. The lack of a shared, authoritative
definition of expected behavior caused friction and rework.

The team adopted Cucumber for all user-facing features
as their solution. Product managers wrote Gherkin scenarios
describing expected behavior in plain language. Developers

A financial services company struggled with what they
called “integration hell”—microservices frequently failed
when deployed together because teams made incompatible
assumptions about API contracts. Each team implemented
their service in isolation, and incompatibilities only surfaced
during integration testing, requiring expensive rework.

The company mandated API-first development as their solution. Before implementing any service, teams wrote OpenAPI
specifications defining endpoints, request/response schemas,
and error conditions. Consumer teams reviewed these specs
and provided feedback before any coding began. This frontloaded the integration discussions that previously happened
too late.
