# They used Specmatic [9] to generate

They used Specmatic [9] to generate mock servers from
specs, allowing frontend development to proceed in parallel
with backend work. More critically, Specmatic validated that
implemented services matched their specs in CI. Any deviation
caused the build to fail, preventing drift from accumulating.

Integration failures dropped dramatically after adoption.
Teams reported a 75% reduction in cycle time for API changes
because incompatibilities were caught at the spec review stage
rather than in production. The specs became the contract that
all parties trusted, eliminating the ambiguity that had caused
so much rework.

_B._ _Case_ _Study_ _2:_ _BDD_ _for_ _Enterprise_ _Features_

implemented step definitions to automate these scenarios as
executable tests. A feature was only considered “done” when
all its scenarios passed, providing an objective, verifiable
definition of completion.

The Gherkin scenarios became a shared language that both
business and technical stakeholders could read and validate.
Product managers could verify that scenarios captured their
intent. When disputes arose, the scenario was the authority—if
the scenario was wrong, it was updated with explicit agreement
from stakeholders; if the code was wrong, developers fixed it.
This eliminated the ambiguity that had caused so much rework
and conflict.

_C._ _Case_ _Study_ _3:_ _Model-Based_ _Embedded_ _Development_

An automotive supplier needed to develop engine control
software that met ISO 26262 safety certification requirements.
Manual coding was error-prone, and certification required
tracing every line of code to specific requirements—a laborintensive process when code was hand-written.

The team used MathWorks Simulink [10] to model control
algorithms as block diagrams with state machines. The model
was the specification: engineers simulated and verified behavior at the model level, catching algorithmic errors before any
code existed. Once the model was verified through simulation,
code was auto-generated from the model using a certified code
generator.

The model-to-code generation was itself certified, meaning
the generated C code was guaranteed to behave as the model
specified. Engineers never edited generated code; if control
logic needed changing, they changed the model and regenerated. This ensured the verified model and deployed code
remained perfectly aligned by construction.

This approach embodies spec-as-source at its most rigorous:
the specification (Simulink model) is the only artifact humans
modify, and the implementation (C code) is entirely generated. SDD in embedded systems combines LLM generation
with formal verification to ensure safety-critical compliance,
demonstrating how specs ensure precision in domains like
automotive and aerospace where errors can be catastrophic.

VII. THE REDEFINITION OF DEVELOPER WORK

SDD fundamentally reshapes what it means to be a software
developer. Work is being redefined as developers shift from
manual coding to orchestrating specifications, reviewing AI
outputs, and focusing on high-level design. This transition
potentially increases efficiency but introduces new challenges
around spec maintenance, tool mastery, and the judgment
required to know when AI outputs are correct.

In greenfield projects, developers become architects who
design systems through specifications rather than code. They
focus on requirements elicitation, constraint definition, and
acceptance criteria—the “what” rather than the “how.” AI

agents handle the translation from spec to implementation, but
humans remain responsible for ensuring specs capture actual
requirements.

In brownfield projects and legacy systems, SDD enables a
different kind of work: encoding existing behavior as specifications before making changes. By extracting specs from
legacy code, teams can verify that modernization efforts preserve required functionality while eliminating undocumented
behaviors. The spec becomes the bridge between old and new
implementations.

Use-cases span the development spectrum: greenfield
projects where specs guide initial development, feature additions to legacy systems where specs document existing
behavior before modification, and embedded software where
specs ensure precision in safety-critical domains. In each case,
the developer’s role shifts from code producer to spec author
and AI orchestrator.

VIII. WHEN TO USE SDD

Spec-driven development is not universally applicable. Like
any practice, it has costs—upfront spec effort, tooling investment, and discipline requirements—and benefits—clarity,
quality, and maintainability. The decision framework in Figure 3 helps practitioners determine when SDD adds value.

Fig. 3. Decision framework for selecting SDD approach. Start with the level
of rigor that matches your needs.

SDD adds clear value when using AI coding assistants, as
specifications dramatically improve output quality by removing the ambiguity that forces AI to guess. Complex requirements benefit from SDD because stakeholders can validate that
the system meets their needs before code is written. Systems
with multiple maintainers benefit because specs serve as
documentation that survives team turnover. Integration-heavy
systems gain from API specs that enable parallel development
and prevent integration failures. Regulated domains often mandate traceability from requirements to implementation, which
SDD provides naturally. Legacy modernization efforts benefit
because extracting a spec from existing behavior enables clean
reimplementation with confidence.

However, SDD may be overkill in certain situations. Throwaway prototypes don’t justify spec investment that will be
discarded. Solo, short-lived projects may find the overhead
exceeds benefits when there’s only one developer and no longterm maintenance. Exploratory coding suffers from premature
specification that constrains learning when you don’t yet know
what you’re building. Simple CRUD applications with obvious
requirements need minimal spec—if requirements are unlikely
to be misinterpreted, elaborate specifications add cost without
value.

IX. COMMON PITFALLS

Teams adopting SDD often encounter predictable challenges
that can undermine the approach’s benefits if not addressed.

Over-specification occurs when teams write specs that are
too detailed, essentially becoming pseudo-code. This defeats
the purpose of SDD, which is to separate “what” from “how.”
If your spec reads like code, you’ve gone too far—you’ve constrained implementation unnecessarily and lost the abstraction
benefit that makes specs valuable.

Specification rot affects spec-anchored approaches when
teams fail to update specs as code changes. The spec drifts
from reality, losing its value as documentation and eroding
trust. The solution is automated enforcement through tests
that fail when spec and code diverge, making drift visible and
painful rather than silent and accumulating.

Specification as bureaucracy emerges when specs become
forms to fill out rather than tools for clarity. If the specification
process adds overhead without improving understanding or
quality, teams will game the system or abandon it. Specs
should be the minimum needed to remove ambiguity, not
comprehensive documentation exercises.

Tooling complexity can overwhelm teams, particularly with
AI-assisted tools that generate elaborate artifacts. Teams may
drown in generated plans, task lists, and intermediate documents. The solution is to start simple and add tooling
complexity only when it demonstrably helps—avoid cargoculting elaborate workflows that add process without value.

False confidence is perhaps the subtlest pitfall. A passing
spec test doesn’t guarantee correct software—it only guarantees that the software matches the spec. If the spec is
wrong, the code will faithfully implement the wrong thing.
Specifications require the same careful review as code; they are
not a silver bullet that eliminates the need for human judgment
about requirements.

X. SDD VS TRADITIONAL DESIGN DOCUMENTS

A natural question arises: how is SDD different from
traditional High-Level Design (HLD) and Low-Level Design

What SDD actually adds is threefold. First, executable
specifications: traditional specs are read by humans, while
SDD specs are executed as BDD scenarios, API contract
tests, or model simulations—if code doesn’t match, the build
fails. Second, CI/CD integration: modern SDD embeds spec
validation into continuous integration, checking every commit
against the spec so drift is caught immediately rather than
during quarterly reviews. Third, AI consumption: traditional
design docs were written for human readers, while SDD specs
are structured so AI coding assistants can consume them,
generating code and tests from specs rather than guessing from
vague prompts.

SDD is not a revolution—it’s an evolution. The core insight (write specs first, let code derive from them) has been
agile wisdom for decades. What’s new is better tooling that
makes executable specs practical, CI/CD maturity that enables
automated enforcement, and AI as consumer where spec
quality directly determines output quality. As Bryan Finster
observed [3]: “SDD is not a revolution... it’s just BDD with
branding.” But the branding serves a purpose: it reminds
practitioners that specs should be authoritative, not advisory,
and that modern tooling can enforce what was previously left
to human discipline.

XI. RELATIONSHIP TO EXISTING PRACTICES

SDD is not a replacement for existing development
practices—it builds on and extends them in the context of
AI-assisted development.

Test-Driven Development (TDD) [11] is SDD at the unit
level. Writing a test first is writing a micro-specification

(LLD) documents that software engineering has always used?
After all, HLD describes architecture, LLD details implementation, and requirements documents specify functionality.
Aren’t these already specifications?

The answer is nuanced. Traditional design documents are
specifications—the difference lies not in what is written, but
in how it is used and whether it stays aligned with code.
Traditional software engineering produces many specificationlike artifacts: Software Requirements Specifications (SRS)
for functional and non-functional requirements, High-Level
Design documents for architecture and components, LowLevel Design documents for class diagrams and algorithms,
and interface specifications for API contracts and IDL.

The problem is not the absence of specs—it’s that they
drift. By Sprint 3, the HLD is outdated. By release 2, the
SRS no longer matches the product. The code becomes the de
facto truth, and the documents become historical artifacts that
nobody trusts or updates.

that defines expected behavior before implementation. SDD
extends this thinking to higher levels—features, systems, and
architectures—applying the same “specify first” discipline at
broader scope.

Behavior-Driven Development (BDD) [12] is the most
direct ancestor of modern SDD. Gherkin scenarios are executable specifications that bridge business requirements and
technical implementation. What AI-assisted SDD tools add is
assistance in generating code from those specs, accelerating
the path from scenario to working software.

Domain-Driven Design (DDD) aligns well with SDD
through its emphasis on ubiquitous language—specs written
in domain terms that both developers and stakeholders understand. The shared vocabulary that DDD advocates becomes the
foundation for specifications that are meaningful to all parties.

Agile methodologies are compatible with SDD. User stories
with acceptance criteria are specifications; the Definition of
Done is a form of spec. The difference is emphasis: SDD
treats these artifacts as authoritative rather than advisory, and
enforces alignment through automation rather than relying on
human discipline alone.

XII. CONCLUSION
